#!/usr/bin/env python3
# Hörbuch: liest mit einer Azure-Stimme vor (pureSATZ, Linux, Mac, Windows). Meist über hoerbuch.py / Menü «hb».
# Aufruf: python3 txt2mp3-azure.py [pdf|md]                 vertonen: was fehlt oder geändert ist (Text anders als beim
#                                                           Vertonen; Stufe S0: auch was noch mit F0 vertont ist)
#         python3 txt2mp3-azure.py [pdf|md] liste           Kapitel mit Kürzel und Zeichen anzeigen
#         python3 txt2mp3-azure.py [pdf|md] 050208,0406     nur diese (Kürzel), immer neu
#         python3 txt2mp3-azure.py [pdf|md] datei.txt ...   nur diese Dateien, immer neu
#         … stimme=2 …   einmalig andere Stimme (1, 2 oder ganzer Name), sonst AZURE_STIMME aus audio.conf
#         … tempo=-5% …  einmalig anderes Tempo, sonst AZURE_RATE aus audio.conf
# Ausgabe pro Stimme, Tempo und kbit: audio/mp3-<md|pdf>-azure-<stimme>-t<tempo>-k<kbit>/  (z. B. mp3-md-azure-ollie-t-8-k192)
# Jeder Lauf wird in einstellungen.txt angehängt (Zeit, Aufruf, Einstellungen, Aussprache-Liste).
# Ganzes Buch (ohne Auswahl): ZIP mit Textordner, Aussprache-Liste und audio.conf in audio/
# Braucht: AZURE_SPEECH_KEY und AZURE_SPEECH_REGION (hoerbuch.py holt sie aus ~/.config/pureSATZ/azure.conf)
import os, sys, glob, re, json, subprocess, zipfile, datetime, tempfile, shutil, hashlib
from xml.sax.saxutils import escape

SPRACHEN = {"fr": "fr-FR", "en": "en-GB", "es": "es-ES", "it": "it-IT", "de": "de-DE"}

def sprachen(text, haupt, rate, stimme=""):
    """SSML-Teil in <lang><prosody> (wie bisher). {fr: La Chaux-de-Fonds} aus der Aussprache-Liste wird ein eigener
    Teil in dieser Sprache (ab 2.72.4); lang bleibt direkt unter voice, wie Azure es verlangt.
    <lang> nur bei Multilingual-Stimmen (ab 2.74) – andere sprechen das Wort einfach in ihrer Sprache."""
    mehr = not stimme or "multilingual" in stimme.lower()
    text = re.sub(r"\{ipa:\s*([^{}|]+?)\s*(?:\|\s*([^{}]+?))?\s*\}",   # 3.9.37 (L): {ipa: la ˈbambələ|La Bambele} = Lautschrift
                  lambda m: '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (re.sub(r'<[^>]*>|"', '', m.group(1)), m.group(2) or "x"), text)
    teile = re.split(r"\{([a-z]{2}(?:-[A-Z]{2})?):\s*([^{}]+?)\s*\}", text)    # Text, Code, Wort, Text, …
    aus = []
    for i in range(0, len(teile), 3):
        for code, stueck in ((haupt, teile[i]),) + (((teile[i + 1], teile[i + 2]),) if i + 1 < len(teile) else ()):
            if not stueck:
                continue
            code = (SPRACHEN.get(code, code) if code else "") if mehr else ""
            p = '<prosody rate="%s">%s</prosody>' % (rate, stueck)
            aus.append('<lang xml:lang="%s">%s</lang>' % (code, p) if code else p)
    return "".join(aus)

DIR = os.path.dirname(os.path.abspath(__file__))              # Skripte (motor/audio)
DATEN = os.environ.get("AUDIO_DIR") or DIR                     # Buch: audio/ (audio.conf, Aussprache, Texte, MP3)
MAX_ZEICHEN = 4000              # pro Anfrage, sicher unter dem 10-Minuten-Limit von Azure
SATZPAUSE_MIN, SATZPAUSE_MAX = 600, 1500
ABKUERZUNGEN = {"dr", "z", "b", "ca", "bzw", "usw", "nr", "st", "s", "u", "a", "d", "h"}

# Einstellungen aus audio.conf
conf = {}
with open(os.path.join(DATEN, "audio.conf"), encoding="utf-8") as f:
    for zeile in f:
        m = re.match(r'^([A-Z0-9_]+)="([^"]*)"', zeile.strip())
        if m:
            conf[m.group(1)] = os.path.expandvars(m.group(2))

sprache   = conf.get("AZURE_SPRACHE", "de-CH")
rate      = conf.get("AZURE_RATE", "-15%")
pause     = conf.get("AZURE_PAUSE", "600ms")
titelpause = conf.get("AZURE_TITELPAUSE", "")
extrapause = conf.get("AZURE_EXTRAPAUSE", "2000ms")   # 3.9.5: [pause] in der Aussprache-Liste = diese Pause, [pause 3s] = eigene
kbit      = int(conf.get("MP3_KBIT", "128") or 128)
album     = conf.get("ALBUM") or os.environ.get("HB_TITEL", "")          # leer = {titel} des Buchs (hoerbuch.py)
artist    = conf.get("ARTIST") or os.environ.get("HB_AUTOR", "")         # leer = {autor}
cover     = conf.get("COVER") or os.environ.get("HB_COVER", "")          # leer = Umschlag vorne, falls gebaut
if cover and not os.path.isabs(cover):
    cover = os.path.join(DATEN, cover)
cover     = cover if cover and os.path.exists(cover) else ""
hoch      = kbit >= 192                         # Produktion: verlustfrei von Azure, 44,1 kHz, Lautstärke angeglichen
satzpause = int(conf.get("AZURE_SATZPAUSE", "0") or 0)   # 0 = aus, wie bisher
trennpause = conf.get("AZURE_TRENNPAUSE", "")    # 3.9.12: Pause nach «:», «;», «·», «–» im Satz – leer = aus, wie bisher
TRENN = re.compile(r"(&\w+;|\{[a-z]{2,3}(?:-[A-Z]{2})?:)|(?<=\w)([:;])\s+|\s+([·–—])\s+")
trenn_soll = lambda t: trennpause if trennpause and TRENN.search(re.sub(r"&\w+;|\{[a-z]{2,3}(?:-[A-Z]{2})?:", "", open(t, encoding="utf-8").read())) else ""

# Aufruf auswerten
args = sys.argv[1:]
wahl = conf.get("AZURE_STIMME", "1")
for a in list(args):
    if a.startswith("stimme="):
        wahl = a.split("=", 1)[1]
        args.remove(a)
    elif a.startswith("tempo="):
        rate = a.split("=", 1)[1].strip()
        rate = rate if rate.endswith("%") else rate + "%"
        args.remove(a)
stimme = conf.get("AZURE_FAVORIT" + wahl, wahl) if wahl in ("1", "2") else wahl   # 1/2 = Favorit
kurz = "-".join(stimme.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "").replace(":", "-").lower()
quelle = "md"
if args and args[0] in ("pdf", "md"):
    quelle = args.pop(0)
txt_dir = os.path.join(DATEN, "txt-" + quelle)
tk = "t%s-k%d" % (rate.replace("%", "").lstrip("+"), kbit)          # -8% → t-8 · +5% → t5 · 0% → t0
mp3_dir = os.path.join(DATEN, "mp3-%s-azure-%s-%s" % (quelle, kurz, tk))
aussprache = "aussprache-%s.txt" % kurz                    # eigene Liste pro Stimme, sonst die gemeinsame
if not os.path.exists(os.path.join(DATEN, aussprache)):
    aussprache = conf.get("AUSSPRACHE", "aussprache.txt")
alle_dateien = sorted(glob.glob(os.path.join(txt_dir, "*.txt")))

def kuerzel(datei):
    # "04.06.01_Seelen-aus…" → "040601"
    return re.sub(r"\D", "", os.path.basename(datei).split("_", 1)[0])

if args and args[0] in ("liste", "l"):
    total = 0
    for t in alle_dateien:
        with open(t, encoding="utf-8") as f:
            z = len(f.read())
        total += z
        print("%s  %-50s %6d Zeichen" % (kuerzel(t), os.path.basename(t), z))
    print("Total: %d Dateien, %d Zeichen" % (len(alle_dateien), total))
    sys.exit(0)

nur = []
for a in args:
    if os.path.isfile(a):
        nur.append(a)
        continue
    for code in a.split(","):
        code = code.replace(".", "").strip()
        if not code:
            continue
        treffer = [t for t in alle_dateien if kuerzel(t).startswith(code)]
        if not treffer:
            print("Nicht gefunden:", code)
        nur += treffer
nur = list(dict.fromkeys(nur))          # doppelte entfernen, Reihenfolge behalten
if args and not nur:
    print("Nichts ausgewählt. Kürzel anzeigen: python3 txt2mp3-azure.py %s liste" % quelle)
    sys.exit(1)

# was zu tun ist: Auswahl immer neu, sonst fehlende MP3 und solche mit anderem Text
mp3_von = lambda t: os.path.join(mp3_dir, os.path.splitext(os.path.basename(t))[0] + ".mp3")
# 3.9.9: Fingerabdruck des Textes und Azure-Stufe pro MP3 in texte.json – Datum nur noch für MP3 von vorher
stufe_jetzt = os.environ.get("AZURE_STUFE", "F0")
kenn_pfad = os.path.join(mp3_dir, "texte.json")
try:
    kenn = json.load(open(kenn_pfad, encoding="utf-8"))
except (OSError, ValueError):
    kenn = {}
text_kennung = lambda t: hashlib.sha1(open(t, "rb").read()).hexdigest()[:16]
name_von = lambda t: os.path.splitext(os.path.basename(t))[0]
def geaendert(t):
    k = kenn.get(name_von(t))
    return k["text"] != text_kennung(t) if k else os.path.getmtime(mp3_von(t)) < os.path.getmtime(t)
# 3.9.14: Version Probe (hb → pb) – nur die Kapitel der Leseprobe (HB_NUR_KAPITEL von hoerbuch.py); Auswahl geht vor
NUR_K = set(filter(None, os.environ.get("HB_NUR_KAPITEL", "").split("\n")))
im_umfang = lambda t: nur or not NUR_K or name_von(t) in NUR_K
todo = nur or [t for t in alle_dateien if im_umfang(t) and (not os.path.exists(mp3_von(t)) or geaendert(t))]
if os.path.isdir(mp3_dir):
    ausgang = [t for t in alle_dateien if t not in todo and os.path.exists(mp3_von(t)) and name_von(t) not in kenn]
    for t in ausgang:                           # MP3 von vor 3.9.9: Text gilt als vertont, Stufe unbekannt
        kenn[name_von(t)] = {"text": text_kennung(t), "stufe": "?"}
    if ausgang:
        json.dump(kenn, open(kenn_pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
# Aussprache geändert? Pro MP3 steht in regeln.json, welche Regeln in ihrem Text gegriffen haben (ab 2.73).
# Hat sich davon etwas geändert (neu, anders, gelöscht), wird das Kapitel neu vertont.
def regeln_lesen():
    p = os.path.join(DATEN, aussprache)
    zeilen = open(p, encoding="utf-8").read().splitlines() if os.path.exists(p) else []
    jahr = not any(re.match(r"^# *jahreszahlen *: *aus", z, re.I) for z in zeilen)
    return [m.groups() for z in zeilen if not z.lstrip().startswith("#")
            for m in [re.match(r"^ *(.*[^ ]) *= *(.*[^ ]) *$", z)] if m], jahr
REGELN, JAHR = regeln_lesen()
def abdruck(t):
    s = open(t, encoding="utf-8").read()
    fp = sorted({"%s = %s" % (o, e) for o, e in REGELN if re.search(r"(?<!\w)%s(?!\w)" % re.escape(o), s, re.I)})
    return fp + (["# jahreszahlen"] if JAHR and re.search(r"\b(1[1-9]\d\d|20\d\d)\b", s) else [])
regeln_pfad = os.path.join(mp3_dir, "regeln.json")
try:
    stand = json.load(open(regeln_pfad, encoding="utf-8"))
except (OSError, ValueError):
    stand = {}
stamm = lambda t: os.path.splitext(os.path.basename(t))[0]
if not nur and os.path.isdir(mp3_dir):
    neu_regel, woerter, erster = [], set(), False
    for t in alle_dateien:
        if t in todo or not os.path.exists(mp3_von(t)):
            continue
        fp = abdruck(t)
        if not im_umfang(t):                   # 3.9.14: ausserhalb der Probe – Stand bleibt, kommt bei «Buch»
            if stamm(t) not in stand:
                stand[stamm(t)], erster = fp, True
            continue
        if stamm(t) not in stand:              # MP3 von vor 2.73: heutige Regeln gelten als Ausgang
            stand[stamm(t)], erster = fp, True
        elif fp != stand[stamm(t)]:
            neu_regel.append(t); woerter |= {x.split(" = ")[0].replace("# jahreszahlen", "Jahreszahlen") for x in set(fp) ^ set(stand[stamm(t)])}
    if erster:
        json.dump(stand, open(regeln_pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    if neu_regel:
        w = sorted(woerter, key=str.lower)
        print("Aussprache geändert (%s%s) → %d Kapitel neu" % (", ".join(w[:6]), " …" if len(w) > 6 else "", len(neu_regel)))
        todo = [t for t in alle_dateien if t in todo or t in neu_regel]

# 3.9.12: Pause nach «:» «;» «·» «–» (AZURE_TRENNPAUSE) neu oder anders: betroffene Kapitel neu
if not nur and os.path.isdir(mp3_dir):
    trenn_neu = [t for t in alle_dateien if t not in todo and im_umfang(t) and os.path.exists(mp3_von(t))
                 and kenn.get(name_von(t), {}).get("trenn", "") != trenn_soll(t)]
    if trenn_neu:
        print("Pause nach : · – (AZURE_TRENNPAUSE=%s) → %d Kapitel neu" % (trennpause or "aus", len(trenn_neu)))
        todo = [t for t in alle_dateien if t in todo or t in trenn_neu]

# Stufe S0 (bezahlt = Verkaufsrecht): was noch mit F0 vertont ist, kommt dazu
if stufe_jetzt == "S0" and not nur:
    f0 = [t for t in alle_dateien if t not in todo and im_umfang(t) and os.path.exists(mp3_von(t))
          and kenn.get(name_von(t), {}).get("stufe") != "S0"]
    if f0:
        print("Stufe S0 (Verkauf): %d Kapitel noch mit F0 vertont → neu" % len(f0))
        todo = [t for t in alle_dateien if t in todo or t in f0]

ziel = os.path.relpath(mp3_dir)
namen = {os.path.splitext(os.path.basename(t))[0] for t in alle_dateien}
ohne = sorted(n for n in (os.listdir(mp3_dir) if os.path.isdir(mp3_dir) else [])
              if n.endswith(".mp3") and n[:-4] not in namen)
if ohne:
    print("MP3 ohne Text (Kapitel umbenannt oder entfernt?) in %s – von Hand löschen:" % ziel)
    for n in ohne:
        print("  " + n)
if not todo:
    print("Alles aktuell in %s%s – nichts zu vertonen." % (ziel, " (Version Probe: %d Kapitel)" % len(NUR_K) if NUR_K and not nur else ""))
    sys.exit(0)

# ab hier wird gesprochen
import azure.cognitiveservices.speech as speechsdk
key = os.environ.get("AZURE_SPEECH_KEY")
if not key:
    print("AZURE_SPEECH_KEY fehlt – eingeben: Menü hb → az  (sh hb.sh schluessel)"); sys.exit(1)
region = os.environ.get("AZURE_SPEECH_REGION", "switzerlandnorth")

os.makedirs(mp3_dir, exist_ok=True)
print("Stimme: %s · Tempo %s · %s → %s · %d Kapitel" % (stimme, rate, aussprache, ziel, len(todo)), flush=True)
jetzt = datetime.datetime.now()
aus_pfad = os.path.join(DATEN, aussprache)
zipname = ""
if not nur and len(todo) == len(alle_dateien):  # ganzes Buch: verwendete Texte sichern
    zipname = "%s_%s-%s_%s.zip" % (os.path.basename(txt_dir), kurz, tk, jetzt.strftime("%Y%m%d%H%M%S"))
    with zipfile.ZipFile(os.path.join(DATEN, zipname), "w", zipfile.ZIP_DEFLATED) as z:
        for t in alle_dateien:
            z.write(t, os.path.join(os.path.basename(txt_dir), os.path.basename(t)))
        for n in (aussprache, "audio.conf"):
            if os.path.exists(os.path.join(DATEN, n)):
                z.write(os.path.join(DATEN, n), n)
    print("Gesichert:", os.path.relpath(os.path.join(DATEN, zipname)), flush=True)
with open(os.path.join(mp3_dir, "einstellungen.txt"), "a", encoding="utf-8") as f:
    f.write("\n=== %s ===\nAUFRUF=python3 txt2mp3-azure.py %s\nTEXTORDNER=%s\nZIP=%s\n"
            % (jetzt.strftime("%d.%m.%Y %H:%M"), " ".join(sys.argv[1:]), os.path.basename(txt_dir), zipname or "-"))
    f.write("STIMME=%s\nSPRACHE=%s\nRATE=%s\nPAUSE=%s\nSATZPAUSE=%s\nTITELPAUSE=%s\nAUSSPRACHE=%s\nKBIT=%s\nCOVER=%s\nAZURE_STUFE=%s\n"
            % (stimme, sprache, rate, pause, satzpause, titelpause, aussprache, kbit, os.path.basename(cover) or "-",
               os.environ.get("AZURE_STUFE", "F0")))
    if os.path.exists(aus_pfad):
        f.write("--- %s ---\n%s\n" % (aussprache, open(aus_pfad, encoding="utf-8").read().rstrip()))

speech_config = speechsdk.SpeechConfig(subscription=key, region=region)
speech_config.set_speech_synthesis_output_format(
    speechsdk.SpeechSynthesisOutputFormat.Riff48Khz16BitMonoPcm if hoch
    else speechsdk.SpeechSynthesisOutputFormat.Audio24Khz96KBitRateMonoMp3)

def saetze_teilen(absatz):
    # trennt nach . ! ? … wenn danach ein Grossbuchstabe, « oder eine Zahl kommt
    # und das Wort davor keine Abkürzung ist (Dr., z. B., ca. …)
    saetze, start = [], 0
    for m in re.finditer(r'[.!?…]+\s+(?=[A-ZÄÖÜ«"\d])', absatz):
        davor = absatz[start:m.start()].split()
        if davor and davor[-1].lower().rstrip(".") in ABKUERZUNGEN:
            continue
        saetze.append(absatz[start:m.end()].strip())
        start = m.end()
    rest = absatz[start:].strip()
    if rest:
        saetze.append(rest)
    return saetze

def pause_fuer(satz):
    ms = round(satzpause * len(satz.split()) / 15)
    return max(SATZPAUSE_MIN, min(SATZPAUSE_MAX, ms))

def absatz_ssml(absatz):
    if satzpause <= 0:
        return escape(absatz)                       # wie bisher
    saetze = saetze_teilen(absatz)
    teile = []
    for i, s in enumerate(saetze):
        teile.append(escape(s))
        if i < len(saetze) - 1:                     # nach dem letzten Satz gilt die Absatzpause
            teile.append('<break time="%dms"/>' % pause_fuer(s))
    return " ".join(teile)

def ssml(absaetze, titel=False):
    teile = [absatz_ssml(a) for a in absaetze]
    inhalt = ('<break time="%s"/>' % pause).join(teile[1:] if titel else teile)
    if titel:                                       # erster Absatz = Kapitelname, längere Pause davor und danach
        tp = '<break time="%s"/>' % titelpause
        inhalt = tp + teile[0] + tp + inhalt
    inhalt = re.sub(r"\s*\[pause(?: (\d+) ?(ms|s))?\]\s*", lambda m: '<break time="%s"/>' % (m.group(1) + m.group(2) if m.group(1) else extrapause), inhalt, flags=re.I)   # 3.9.5: [pause] aus der Aussprache-Liste
    if trennpause:                                  # 3.9.12: kurze Pause nach «:», «;», «·», «–» im Satz
        inhalt = TRENN.sub(lambda m: m.group(1) or (m.group(2) + '<break time="%s"/>' % trennpause if m.group(2)
                           else ' %s<break time="%s"/>' % (m.group(3), trennpause)), inhalt)
    inhalt = sprachen(inhalt, sprache, rate, stimme)   # <lang><prosody>…, {fr: …} als eigener Teil
    return ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE">'
            '<voice name="%s">%s</voice></speak>' % (stimme, inhalt))

def stuecke(absaetze):
    # Absätze zu Stücken bis MAX_ZEICHEN bündeln
    teil, laenge = [], 0
    for a in absaetze:
        if teil and laenge + len(a) > MAX_ZEICHEN:
            yield teil
            teil, laenge = [], 0
        teil.append(a); laenge += len(a)
    if teil:
        yield teil

def sprechen(absaetze, datei, titel=False):
    """Spricht ein Stück; gibt die Wörter mit Zeit zurück [(sekunden, wort)] – für den Leuchtstift (ab 2.74)."""
    audio = speechsdk.audio.AudioOutputConfig(filename=datei)
    synth = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio)
    woerter = []
    def grenze(e):
        art = str(getattr(e, "boundary_type", "Word"))
        if art.endswith("Word"):
            woerter.append((round(e.audio_offset / 1e7, 3), e.text))
    synth.synthesis_word_boundary.connect(grenze)
    r = synth.speak_ssml_async(ssml(absaetze, titel)).get()
    if r.reason != speechsdk.ResultReason.SynthesizingAudioCompleted:
        raise RuntimeError(r.cancellation_details.error_details)
    return woerter

def dauer(datei):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", datei],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

sys.path.insert(0, DIR)
import textvor                                  # Text zum Vorlesen (früher text-vorbereiten.sh)
tmp_dir = tempfile.mkdtemp(prefix="tts-azure-")  # Zwischenstücke (früher /tmp/tts-azure-…)
erzeugt = []
# 3.9.13: Marke «vertonen.laeuft» mit den noch offenen Kapiteln – Abhören (hb → hk, hb → vp) nimmt nur fertige
MARKE = os.path.join(mp3_dir, "vertonen.laeuft")
import atexit
atexit.register(lambda: os.path.exists(MARKE) and os.remove(MARKE))
for nr_todo, t in enumerate(todo):
    json.dump({"offen": [name_von(x) for x in todo[nr_todo:]]}, open(MARKE, "w", encoding="utf-8"), ensure_ascii=False)
    name = os.path.splitext(os.path.basename(t))[0]
    mp3 = mp3_von(t)
    text = textvor.vorbereiten(t, DATEN, aussprache)
    absaetze = [z.strip() for z in text.splitlines() if z.strip()]
    if not absaetze:
        continue
    print("Lese:", name, flush=True)

    teile, zeiten, start = [], [], 0.0
    try:
        for i, st in enumerate(stuecke(absaetze)):
            tmp = os.path.join(tmp_dir, "tts-azure-%03d.%s" % (i, "wav" if hoch else "mp3"))
            zeiten += [(round(start + s, 3), w) for s, w in sprechen(st, tmp, titel=(i == 0 and bool(titelpause)))]
            start += dauer(tmp)
            teile.append(tmp)
    except RuntimeError as e:
        print("  Fehler:", e)
        continue

    liste = os.path.join(tmp_dir, "tts-azure-liste.txt")
    with open(liste, "w", encoding="utf-8") as f:
        for p in teile:
            f.write("file '%s'\n" % p.replace("\\", "/"))     # Windows: / statt \ (ffmpeg)
    nr = alle_dateien.index(t) + 1 if t in alle_dateien else 0      # Tracknummer: Reihenfolge im Textordner
    bild = ["-i", cover, "-map", "0:a", "-map", "1:v", "-c:v", "mjpeg", "-disposition:v", "attached_pic",
            "-metadata:s:v", "comment=Cover (front)"] if cover else []
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-f", "concat", "-safe", "0", "-i", liste, *bild,
                    *(["-ar", "44100", "-af", "loudnorm=I=-19:TP=-3:LRA=11"] if hoch else []),
                    "-b:a", "%dk" % kbit, "-id3v2_version", "3",
                    "-metadata", "title=" + name,
                    *(["-metadata", "track=%d/%d" % (nr, len(alle_dateien))] if nr else []),
                    "-metadata", "album=" + album,
                    "-metadata", "artist=" + artist, mp3], check=True)
    for p in teile:
        os.remove(p)
    erzeugt.append(os.path.basename(mp3))
    json.dump(zeiten, open(mp3[:-4] + ".zeiten.json", "w", encoding="utf-8"), ensure_ascii=False)   # Leuchtstift (hb → hu)
    stand[name] = abdruck(t)                    # welche Regeln jetzt drin sind (für den nächsten Vergleich)
    json.dump(stand, open(regeln_pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    kenn[name] = {"text": text_kennung(t), "stufe": stufe_jetzt, "trenn": trenn_soll(t)}   # 3.9.9: Text, Stufe · 3.9.12: Trennpause
    json.dump(kenn, open(kenn_pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
shutil.rmtree(tmp_dir, ignore_errors=True)
print("Fertig: %d neue Datei(en) in %s" % (len(erzeugt), ziel))
for n in erzeugt[:10]:
    print("  %s %s/%s" % ("afplay" if sys.platform == "darwin" else "mpv", ziel, n.replace(" ", "\\ ")))   # 3.9.37 (M): Mac = afplay
if len(erzeugt) > 10:
    print("  … und %d weitere" % (len(erzeugt) - 10))
