#!/usr/bin/env python3
# Hörproben mit Azure – Favoriten, Sprache, Tempo und Aussprache wie das Buch (pureSATZ, über hoerbuch.py / Menü hb)
# Im Ordner audio/:  sh hb.sh probe                 probe.txt mit der eingestellten Stimme
#                    sh hb.sh probe 2 -10%          Stimme 2, Tempo −10 %   ·   alle = alle Stimmen   ·   l = Liste
#                    sh hb.sh probe probe-namen.txt  anderer Probetext (im Ordner audio/)
#                    sh hb.sh woerter               «## KLINGEN FALSCH» anhören: Original, dann Aussprache
# Ergebnis im Ordner audio/: probe-<stimme>-t<tempo>.mp3 bzw. aussprache-<stimme>-t<tempo>.mp3 (z. B. probe-ollie-t-8.mp3)
import os, re, sys, subprocess, tempfile
from xml.sax.saxutils import escape
try:                                                         # 4.5.11: Windows – Befehle in Meldungen für Windows
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import plattform as _pl  # noqa: E402
    _pl.windows_befehle()                                    # Linux/Mac: tut nichts
except ImportError:
    pass

DIR = os.path.dirname(os.path.abspath(__file__))              # Skripte (motor/audio)
sys.path.insert(0, DIR)
import textvor                                                 # Text zum Vorlesen + SSML-Bausteine (4.1, wie txt2mp3-azure.py)
from textvor import sprachen
DATEN = os.environ.get("AUDIO_DIR") or DIR                     # Buch: audio/

# Probetext, falls audio/probe.txt fehlt (eigene Texte gehören in audio/probe.txt – bleiben bei Updates)
TEXT = "Mein erstes Buch, gelesen von einer KI-Stimme. Im Jahr 1974 kam ich in Bern zur Welt."

conf = {}
with open(os.path.join(DATEN, "audio.conf"), encoding="utf-8") as f:
    for zeile in f:
        m = re.match(r'^([A-Z0-9_]+)="([^"]*)"', zeile.strip()) 
        if m:
            conf[m.group(1)] = m.group(2)

STIMMEN = list(dict.fromkeys([
    conf.get("AZURE_FAVORIT1", "en-GB-OllieMultilingualNeural"),
    conf.get("AZURE_FAVORIT2", "de-DE-FlorianMultilingualNeural"),
    "de-DE-Florian:DragonHDLatestNeural",
    "de-DE-ConradNeural",
    "de-DE-ChristophNeural",
    "de-CH-JanNeural",
    "de-CH-LeniNeural",
]))
CACHE = os.path.join(DATEN, "_stimmen.txt")             # letzte Liste von Azure (hb → p → l), Nummern bleiben gleich
if os.path.exists(CACHE):
    STIMMEN = list(dict.fromkeys(STIMMEN[:2] + [z.split("|")[0] for z in open(CACHE, encoding="utf-8").read().split()]))

args = sys.argv[1:]
hoeren = any(a in ("aussprache", "woerter") for a in args)
quelle = next((a for a in args if a.endswith(".txt")), "probe.txt")
args = [a for a in args if a not in ("aussprache", "woerter") and not a.endswith(".txt")]
def stimmen_holen():
    """Alle deutschen und mehrsprachigen Stimmen von Azure, mit ♀/♂ – Frauen und Männer (ab 2.74)."""
    import azure.cognitiveservices.speech as sdk
    c = sdk.SpeechConfig(subscription=os.environ["AZURE_SPEECH_KEY"],
                         region=os.environ.get("AZURE_SPEECH_REGION", "switzerlandnorth"))
    r = sdk.SpeechSynthesizer(speech_config=c, audio_config=None).get_voices_async("").get()
    liste = [(v.short_name, "♀" if "Female" in str(v.gender) else "♂", v.locale) for v in r.voices
             if v.locale.startswith("de-") or "Multilingual" in v.short_name]
    reihe = {"de-CH": 0, "de-DE": 1, "de-AT": 2}
    return sorted(liste, key=lambda x: (reihe.get(x[2], 3), x[1] != "♀", x[0]))

if args and args[0] in ("liste", "l"):
    try:
        liste = stimmen_holen()
        open(CACHE, "w", encoding="utf-8").write("\n".join("|".join(x) for x in liste) + "\n")
        STIMMEN = list(dict.fromkeys(STIMMEN[:2] + [x[0] for x in liste]))
        art = {x[0]: x[1] for x in liste}
    except Exception as e:
        print(f"(Liste von Azure nicht erreichbar: {str(e)[:80]} – zeige die kurze Liste)")
        art = {}
        if not os.path.exists(CACHE):                  # damit die Nummern auch für «als Standard» stimmen
            open(CACHE, "w", encoding="utf-8").write("\n".join(STIMMEN[2:]) + "\n")
    breit = max(len(s) for s in STIMMEN) + 9
    zeilen = [f"{i:>3} {art.get(s, ' ')} {s}" + (" ★" if i <= 2 else "") for i, s in enumerate(STIMMEN, 1)]
    for i in range(0, len(zeilen), 2):
        print("".join(z.ljust(breit) for z in zeilen[i:i + 2]).rstrip())
    print("★ = Favorit · ♀ Frau · ♂ Mann · Multilingual = spricht Deutsch und kann {fr: …} usw.")
    print("Aufruf: sh hb.sh probe [NUMMER|NAME|alle] [TEMPO, z. B. -10%] [probe-xy.txt]")
    sys.exit(0)

wahl = conf.get("AZURE_STIMME", "1")
if args and (args[0] == "alle" or args[0].isdigit() or "Neural" in args[0]):
    wahl = args.pop(0)
if wahl == "alle":
    auswahl = STIMMEN
elif wahl.isdigit():
    auswahl = [STIMMEN[int(wahl) - 1]]
else:
    auswahl = [wahl]                                   # ganzer Name aus audio.conf
rate = next((a for a in args if re.match(r"^[+-]?\d+%$", a)), conf.get("AZURE_RATE", "-8%"))
TRENNPAUSE = conf.get("AZURE_TRENNPAUSE", "")             # 4.0 (V): Probe klingt wie das Kapitel (txt2mp3-azure.py)
sprache = conf.get("AZURE_SPRACHE", "")

import azure.cognitiveservices.speech as speechsdk
key = os.environ.get("AZURE_SPEECH_KEY")
if not key:
    print("AZURE_SPEECH_KEY fehlt – eingeben: Menü hb → s  (sh hb.sh schluessel)"); sys.exit(1)
speech_config = speechsdk.SpeechConfig(
    subscription=key, region=os.environ.get("AZURE_SPEECH_REGION", "switzerlandnorth"))
speech_config.set_speech_synthesis_output_format(
    speechsdk.SpeechSynthesisOutputFormat.Audio24Khz96KBitRateMonoMp3)

FEHLER = []                                                    # 4.5.14 (A2): Fehler → Exitcode 1 (Menü zeigt ✗)
for stimme in auswahl:
    kurz = "-".join(stimme.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "").replace(":", "-").lower()
    aus = f"aussprache-{kurz}.txt"                     # wie txt2mp3-azure.py
    if not os.path.exists(os.path.join(DATEN, aus)):
        aus = conf.get("AUSSPRACHE", "aussprache.txt")
    art = "aussprache" if hoeren else os.path.splitext(os.path.basename(quelle))[0]
    datei = os.path.join(DATEN, f"{art}-{kurz}-t{rate.replace('%', '').lstrip('+')}.mp3")   # wie die MP3-Ordner: t-8
    if hoeren:                                         # nur «## KLINGEN FALSCH» (bis zum nächsten ##)
        teile, drin = [], False
        for z in open(os.path.join(DATEN, aus), encoding="utf-8"):
            if z.startswith("##"):
                drin = "falsch" in z.lower()
                continue
            if drin and "=" in z and not z.lstrip().startswith("#"):
                o, e = (x.strip() for x in z.split("=", 1))
                teile.append(f'{escape(o)}<break time="600ms"/>{escape(e)}<break time="1500ms"/>')
        if not teile:
            print(f"Nichts zu hören: in {aus} fehlt «## KLINGEN FALSCH» oder ist leer."); continue
        text = "".join(teile)
    else:                                              # Probetext mit den Regeln des Buchs (# = aus, Leerzeile = Absatz)
        pfad = quelle if os.path.isabs(quelle) else os.path.join(DATEN, quelle)
        if not os.path.exists(pfad):
            if quelle != "probe.txt":
                sys.exit(f"Nicht gefunden: {quelle} (im Ordner audio/)")
            with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as t:
                t.write(TEXT + "\n")
            pfad = t.name
        zeilen = textvor.vorbereiten(pfad, DATEN, os.environ.get("PROBE_REGELN") or aus).splitlines()   # fremd.py: ohne Regeln
        text = ('<break time="%s"/>' % conf.get("AZURE_PAUSE", "1200ms")).join(escape(z.strip()) for z in zeilen if z.strip())
        if not text:
            print(f"Nichts zu hören: {quelle} ist leer (oder alles mit # auskommentiert)."); continue
    text = textvor.pausen(text, conf.get("AZURE_EXTRAPAUSE", "2000ms"), TRENNPAUSE)   # 3.9.4 [pause] · 4.0 (V) Trennpause – wie im Kapitel
    inhalt = sprachen(text, sprache, rate, stimme)      # <lang><prosody>…, {fr: …} als eigener Teil
    ssml = ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE">'
            f'<voice name="{stimme}">{inhalt}</voice></speak>')
    synth = speechsdk.SpeechSynthesizer(speech_config=speech_config,
                                        audio_config=speechsdk.audio.AudioOutputConfig(filename=datei))
    r = synth.speak_ssml_async(ssml).get()
    if r.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print(f"Fertig: {os.path.relpath(datei)}  ({stimme}, Tempo {rate}, {aus})")
        print(f"  {'afplay' if sys.platform == 'darwin' else 'mpv'} {os.path.relpath(datei)}")   # 4.1 (R5): Mac = afplay
    else:
        print(f"Fehler bei {stimme}:", r.cancellation_details.error_details)
        if textvor.azure_hinweis(r.cancellation_details.error_details):
            print("  " + textvor.azure_hinweis(r.cancellation_details.error_details))
        FEHLER.append(stimme)
        if "401" in str(r.cancellation_details.error_details):   # 4.5.16 (V1): bei falschem Schlüssel nicht alle Stimmen probieren
            break
if FEHLER:
    sys.exit(1)
