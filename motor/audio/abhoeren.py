#!/usr/bin/env python3
"""
abhoeren.py – Hörbuch maschinell abhören (pureSATZ ab 3.9.9). Menü: hb → hk · im Ordner audio/: sh hb.sh abhoeren
Jede Kapitel-MP3 wird zurück in Text geschrieben (Whisper, lokal, gratis) und mit dem Buchtext verglichen:
  A anders    Whisper hört ein anderes Wort (z. B. «Neuchâtel» → «Neuschatel») – Aussprache prüfen
  F fehlt     ein Wort ist im Ton nicht zu hören
  U unsicher  Whisper ist sich bei einem Wort unsicher – oft holprig gesprochen
  P Pause     nach «·», «–», «:» oder einem Zeilenumbruch fast keine Stille (gemessen mit ffmpeg)
Ergebnis: hoerpruefung.md (nummerierte Liste) und orange Stellen auf der Prüfseite (hb → hu, oben «Abgehört»).
«✓ passt» auf der Prüfseite merkt sich eine Stelle in hoerpruefung-ok.txt – sie kommt nicht wieder.
Nur Neues: eine MP3 wird nur abgehört, wenn sie neu oder anders ist (Ergebnisse in mp3-…/abgehoert/).
  sh hb.sh abhoeren            was neu oder geändert ist, dann der Bericht (Ctrl+C = Pause, nächstes Mal geht es weiter)
  sh hb.sh abhoeren 0201,03    nur diese Kapitel, immer neu
  sh hb.sh abhoeren bericht    nur den Bericht neu (z. B. nach Änderungen in hoerpruefung-ok.txt)
  sh hb.sh abhoeren folgen     wartet auf vertonen (hb → vp) – läuft vertonen, folgt auch hb → hk von selbst (3.9.13)
Whisper: faster-whisper (pip – Linux, Windows) oder whisper.cpp (Mac: sudo port install whisper · brew install whisper.cpp).
Modell: ABHOEREN_MODELL in audio.conf – small (Standard, schnell), medium (genauer, langsamer).
Weniger Fehlalarme (3.9.12): Zahlen («14» = «vierzehn») und gleich Klingendes (Discos/Diskos) zählen nicht;
ab 3.9.24 auch, was nach Kölner Phonetik gleich klingt (House/Haus, Akne/Agne).
Tempo (3.9.11): ABHOEREN_THREADS (leer = alle echten Kerne) und ABHOEREN_PARALLEL (leer = ab 6 Kernen 2 Kapitel gleichzeitig).
"""
import datetime
import difflib
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

DIR = os.path.dirname(os.path.abspath(__file__))
DATEN = os.environ.get("AUDIO_DIR") or os.getcwd()
sys.path.insert(0, DIR)
import fremd  # noqa: E402  (WORT, konf, texte, mp3_ordner, regeln_lesen)

UNSICHER = 0.35                  # Whisper-Sicherheit darunter = «unsicher»
PAUSE_ZEICHEN = 0.25             # Sekunden Stille, die nach «·», «–», «:», «;» mindestens da sein sollten
PAUSE_ZEILE = 0.30               # … nach einem Zeilenumbruch im Absatz
TRENNER = re.compile(r"[·–—:;]")
GEHOERT = re.compile(r"\d+(?:[.,]\d+)?\.?[A-Za-z]*|" + fremd.WORT.pattern)   # Whisper-Wörter samt Ziffern (3.9.12)
ART = {"anders": "A", "fehlt": "F", "unsicher": "U", "pause": "P"}
BERICHT = "hoerpruefung.md"
STELLEN = "hoerpruefung.json"
OK = "hoerpruefung-ok.txt"


# ── Whisper ─────────────────────────────────────────────────────────────────────────────────────────────
def werkzeug():
    """faster-whisper (Python) oder whisper.cpp (Programm) – "" = keins da."""
    try:
        import faster_whisper  # noqa: F401
        return "faster-whisper"
    except ImportError:
        pass
    for p in ("whisper-cli", "whisper-cpp"):
        if shutil.which(p):
            return p
    for p in ("/opt/local/bin/whisper-cli", "/opt/local/bin/whisper"):     # MacPorts (Port «whisper»)
        if os.path.exists(p):
            return p
    return ""


def install_hinweis():
    if sys.platform == "darwin":                       # MacPorts zuerst (Intel-Mac), sonst Homebrew
        return "sudo port install whisper" if fremd.MACPORTS else "brew install whisper.cpp"
    return f"{os.path.basename(sys.executable)} -m pip install faster-whisper"


_modell = None
THREADS, PARALLEL = 4, 1                         # setzt main() aus audio.conf (3.9.11)


def tempo(conf):
    """(Threads gesamt, Kapitel gleichzeitig): leer = echte Kerne (logische / 2) und ab 6 Kernen 2 Kapitel."""
    kerne = max(1, (os.cpu_count() or 2) // 2)
    t = int(conf.get("ABHOEREN_THREADS") or kerne)
    p = int(conf.get("ABHOEREN_PARALLEL") or (2 if t >= 6 else 1))
    return max(1, t), max(1, min(p, t))


def hoeren_fw(mp3, modell):
    """faster-whisper → [[start, ende, wort, sicherheit], …]"""
    global _modell
    from faster_whisper import WhisperModel
    if _modell is None:
        print(f"  Modell «{modell}» laden (beim ersten Mal Download, einige 100 MB) …", flush=True)
        _modell = WhisperModel(modell, device="auto", compute_type="int8",
                               cpu_threads=max(1, THREADS // PARALLEL), num_workers=PARALLEL)
    segs, _ = _modell.transcribe(mp3, language="de", word_timestamps=True, beam_size=5,
                                 condition_on_previous_text=False)
    return [[round(w.start, 2), round(w.end, 2), w.word.strip(), round(w.probability, 3)]
            for s in segs for w in (s.words or []) if w.word.strip()]


def ggml(modell):
    """Modell-Datei für whisper.cpp (einmal laden nach ~/.cache/pureSATZ/)."""
    ordner = os.path.join(os.path.expanduser("~"), ".cache", "pureSATZ")
    p = os.path.join(ordner, f"ggml-{modell}.bin")
    if not os.path.exists(p):
        import urllib.request
        os.makedirs(ordner, exist_ok=True)
        url = f"https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-{modell}.bin"
        print(f"  Modell «{modell}» laden (einmal, einige 100 MB) …", flush=True)
        urllib.request.urlretrieve(url, p + ".teil")
        os.replace(p + ".teil", p)
    return p


def hoeren_cpp(prog, mp3, modell):
    """whisper.cpp (whisper-cli) → [[start, ende, wort, sicherheit], …]"""
    tmp = tempfile.mkdtemp(prefix="abhoeren-")
    try:
        wav = os.path.join(tmp, "a.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "16000", "-ac", "1", wav], check=True)
        r = subprocess.run([prog, "-m", ggml(modell), "-l", "de", "-t", str(max(1, THREADS // PARALLEL)), "-ml", "1", "-sow", "-ojf",
                            "-of", os.path.join(tmp, "a"), "-f", wav], capture_output=True, text=True, errors="replace")
        if r.returncode or not os.path.exists(os.path.join(tmp, "a.json")):
            raise RuntimeError((r.stderr or r.stdout).strip()[-300:] or f"{prog} ohne Ergebnis")
        j = json.load(open(os.path.join(tmp, "a.json"), encoding="utf-8", errors="replace"))
        aus = []
        for s in j.get("transcription", []):
            w = s.get("text", "").strip()
            if not w:
                continue
            p = [t.get("p", 1.0) for t in s.get("tokens", []) if not t.get("text", "").startswith("[")]
            aus.append([s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000, w, round(min(p), 3) if p else 1.0])
        return aus
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def stille(mp3):
    """Stille-Stellen [[von, bis], …] (ffmpeg silencedetect)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp3, "-af", "silencedetect=noise=-40dB:d=0.1",
                        "-f", "null", "-"], capture_output=True, text=True, errors="replace")
    aus, von = [], None
    for z in r.stderr.splitlines():
        m = re.search(r"silence_start: (-?[\d.]+)", z)
        if m:
            von = max(0.0, float(m.group(1)))
        m = re.search(r"silence_end: ([\d.]+)", z)
        if m and von is not None:
            aus.append([round(von, 3), round(float(m.group(1)), 3)])
            von = None
    return aus


def kennung(mp3):
    h = hashlib.sha1()
    with open(mp3, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


# ── Vergleich ───────────────────────────────────────────────────────────────────────────────────────────
def norm(w):
    w = unicodedata.normalize("NFD", w.lower().replace("ß", "ss"))
    w = re.sub(r"[-'’]", "", "".join(c for c in w if not unicodedata.combining(c)))
    z = zahl(w)
    return w if z is None else f"#{z:g}"


# 3.9.12: Zahlen – Whisper schreibt «14», «4.», «3,5», «4000er», im Buch steht «vierzehn», «vierten», «dreieinhalb»
_E = {"ein": 1, "eins": 1, "erst": 1, "zwei": 2, "drei": 3, "dritt": 3, "vier": 4, "funf": 5, "sechs": 6,
      "sieben": 7, "sieb": 7, "acht": 8, "neun": 9, "null": 0}
_Z = {"zehn": 10, "elf": 11, "zwolf": 12, "dreizehn": 13, "vierzehn": 14, "funfzehn": 15, "sechzehn": 16,
      "siebzehn": 17, "achtzehn": 18, "neunzehn": 19}
_T = {"zwanzig": 20, "dreissig": 30, "vierzig": 40, "funfzig": 50, "sechzig": 60, "siebzig": 70, "achtzig": 80,
      "neunzig": 90}
_R = "(?:(?:%s)und)?(?:%s)|%s|%s" % ("|".join(_E), "|".join(_T), "|".join(sorted(_Z, key=len, reverse=True)),
                                     "|".join(sorted(_E, key=len, reverse=True)))
_ZAHLWORT = re.compile(rf"(?:(?P<t>{_R})?(?P<tt>tausend))?(?:(?P<h>{_R})?(?P<hh>hundert))?(?P<r>{_R})?"
                       r"(?P<halb>einhalb)?(?:sten|ster|stes|stem|ste|ten|ter|tes|tem|te|ern|er|s)?")


def _unter100(s):
    if not s:
        return 0
    if s in _Z or s in _E:
        return _Z.get(s, _E.get(s))
    m = re.fullmatch("(?:(%s)und)?(%s)" % ("|".join(_E), "|".join(_T)), s)
    return _E.get(m.group(1), 0) + _T[m.group(2)] if m and m.group(1) else _T[m.group(2)]


def zahl(w):
    """Wert einer Zahl oder eines Zahlworts (norm), sonst None – «vierzehn» = «14», «vierten» = «4.», «dreieinhalb» = «3,5»."""
    m = re.fullmatch(r"(\d+)(?:[.,](\d+))?\.?[a-z]*", w)
    if m:
        return float(m.group(1) + "." + (m.group(2) or "0"))
    if w in ("ein", "einer", "einern", "erst", "erster", "ersten", "erste", "ersteres", "sieb", "dritt"):
        return None                                      # Artikel, «erst» (= nur) – keine Zahl
    m = _ZAHLWORT.fullmatch(w)
    if not m or not (m.group("tt") or m.group("hh") or m.group("r") or m.group("halb")):
        return None
    t = (_unter100(m.group("t")) or 1) if m.group("tt") else 0
    h = (_unter100(m.group("h")) or 1) if m.group("hh") else 0
    return t * 1000 + h * 100 + _unter100(m.group("r")) + (0.5 if m.group("halb") else 0)


def klang(s):
    """3.9.12: gleich klingende Schreibweisen von Whisper (Discos/Diskos, Cousine/Kusine, hold/holt) sind kein Fehler."""
    s = s.replace("ck", "k").replace("ch", "§").replace("c", "k").replace("§", "ch").replace("qu", "kw")
    s = s.replace("ph", "f").replace("th", "t").replace("dt", "t").replace("y", "i").replace("ou", "u")
    s = re.sub(r"([aeiou])h(?![aeiou])", r"\1", s)       # Dehnungs-h: sprühten = sprüten
    s = re.sub(r"(.)\1+", r"\1", s)                     # Doppelbuchstaben
    s = re.sub(r"ie$", "i", s)
    return re.sub(r"[bdg]$", lambda m: "ptk"["bdg".index(m.group(0))], s)


def koeln(w):
    """3.9.24 (K1): Kölner Phonetik – Klang-Code eines deutschen Worts (House = Haus, Akne = Agne, Dancefloor = Densfloor)."""
    w = unicodedata.normalize("NFKD", w.lower()); w = "".join(c for c in w if not unicodedata.combining(c))
    w = re.sub(r"[^a-z]", "", w.replace("ß", "s"))
    out = []
    for i, c in enumerate(w):
        v = w[i-1] if i else ""; n = w[i+1] if i+1 < len(w) else ""
        if c in "aeijouy": k = "0"
        elif c == "h": k = ""
        elif c == "b": k = "1"
        elif c == "p": k = "3" if n == "h" else "1"
        elif c in "dt": k = "8" if n in "csz" else "2"
        elif c in "fvw": k = "3"
        elif c in "gkq": k = "4"
        elif c == "c":
            if i == 0: k = "4" if n in "ahkloqrux" else "8"
            else: k = "8" if v in "sz" or n not in "ahkoqux" else "4"
        elif c == "x": k = "8" if v in "ckq" else "48"
        elif c == "l": k = "5"
        elif c in "mn": k = "6"
        elif c == "r": k = "7"
        elif c in "sz": k = "8"
        else: k = ""
        out.append(k)
    s = ""
    for k in out:
        if k and (not s or s[-1] != k[0]): s += k
    return s[0] + s[1:].replace("0", "") if s else s


def zeit(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def vergleichen(name, text, woerter, stillen, regeln=None):
    """Stellen eines Kapitels: [{kap, t, art, text, gehoert, i, n, o, v}] – i/n = Wortnummer/-anzahl im Text (Prüfseite)."""
    regeln = regeln or {}
    tt = list(fremd.WORT.finditer(text))
    a = [norm(m.group(0)) for m in tt]
    b, bw = [], []                                       # gehörte Wörter, je mit [start, ende, wort, sicherheit]
    ziffern = {norm(z) for z in re.findall(r"\d+(?:[.,]\d+)?", text)}   # steht im Buch auch als Ziffer: weglassen wie dort
    for w in woerter:
        for x in GEHOERT.findall(w[2].replace("%", " Prozent")):   # 3.9.12: auch Ziffern («14», «3,5», «4000er»), «%»
            if x[0].isdigit() and norm(x) in ziffern:
                continue
            b.append(norm(x)); bw.append([w[0], w[1], x, w[3]])
    stellen, zuordnung = [], {}

    def neu(art, i1, i2, j1, j2, t):
        o = text[tt[i1].start():tt[i2 - 1].end()] if i2 > i1 else ""
        g = " ".join(x[2] for x in bw[j1:j2])
        geregelt = [regeln[k] for k in (o.lower(), *(m.group(0).lower() for m in tt[i1:i2])) if k in regeln]
        stellen.append({"kap": name, "t": round(max(0.0, t), 2), "art": art, "text": o[:80], "gehoert": g[:80],
                        "i": i1, "n": max(1, i2 - i1), "o": o if len(o) <= 60 else tt[i1].group(0),
                        "regel": geregelt[0] if geregelt else ""})

    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        t = bw[j1][0] if j1 < len(bw) else (bw[-1][1] if bw else 0)
        if tag == "equal":
            for k in range(i2 - i1):
                zuordnung[i1 + k] = j1 + k
                if bw[j1 + k][3] < UNSICHER and len(a[i1 + k]) >= 4:
                    neu("unsicher", i1 + k, i1 + k + 1, j1 + k, j1 + k + 1, bw[j1 + k][0])
                    stellen[-1]["gehoert"] = f"{bw[j1 + k][2]} ({bw[j1 + k][3]:.0%} sicher)"
        elif tag == "replace":
            ta, tb = "".join(a[i1:i2]), "".join(b[j1:j2])
            if klang(ta) != klang(tb) and koeln(ta) != koeln(tb):   # Discos = Diskos · 3.9.24: klingt gleich = kein Fehler
                neu("anders", i1, i2, j1, j2, t)
        elif tag == "delete":
            neu("fehlt", i1, i2, j1, j1, bw[j1 - 1][1] if 0 < j1 <= len(bw) else t)
        # insert (Whisper hört mehr, z. B. Zahlen als Wörter) = kein Fehler
    for k in range(len(tt) - 1):                         # Pausen nach Trennzeichen und Zeilenumbruch
        zw = text[tt[k].end():tt[k + 1].start()]
        if "\n\n" in zw or re.search(r"[.!?…]", zw):
            continue                                     # Absatz und Satzende pausiert Azure selbst
        soll = PAUSE_ZEICHEN if TRENNER.search(zw) else PAUSE_ZEILE if "\n" in zw else 0
        if not soll or k not in zuordnung or k + 1 not in zuordnung:
            continue
        e, s = bw[zuordnung[k]][1], bw[zuordnung[k + 1]][0]
        lo, hi = e - 0.25, s + 0.25
        ist = max((min(bis, hi) - max(von, lo) for von, bis in stillen if bis > lo and von < hi), default=0.0)
        if ist < soll:
            o = text[tt[k].start():tt[k + 1].end()]
            neu("pause", k, k + 2, zuordnung[k], zuordnung[k + 1] + 1, e)
            stellen[-1]["text"] = " ".join(o.split())
            stellen[-1]["o"] = " ".join(o.split())
            stellen[-1]["gehoert"] = f"{ist:.2f} s Stille"
            stellen[-1]["v"] = f"{tt[k].group(0)}. [pause] {tt[k + 1].group(0)}"
    stellen.sort(key=lambda x: x["t"])
    return stellen


def schluessel(s):
    """Eine Zeile in hoerpruefung-ok.txt."""
    return f"{s['kap']} | {s['art']} | {s['text']}" + (f" → {s['gehoert']}" if s["art"] == "anders" else "")


def ok_lesen():
    p = os.path.join(DATEN, OK)
    return {z.strip() for z in open(p, encoding="utf-8")} if os.path.exists(p) else set()


def passt(zeile):
    """Stelle als «passt» merken (Prüfseite ✓)."""
    p = os.path.join(DATEN, OK)
    neu_ = not os.path.exists(p)
    with open(p, "a", encoding="utf-8") as f:
        if neu_:
            f.write("# Hörprüfung: Stellen, die passen – kommen im Bericht nicht wieder (Zeile löschen = wieder zeigen)\n")
        f.write(zeile.strip() + "\n")
    return "✓ gemerkt"


def an():
    """4.4 (W): Maschinen-Abhören (Whisper) nur mit ABHOEREN="an" in audio.conf – Standard aus (Menü hb → m → ab)."""
    return (fremd.konf().get("ABHOEREN") or "").strip().lower() in ("an", "ja", "1")


def laenge_pruefen(ordner=None):
    """4.4 (L): Längenprüfung ohne Whisper – Azure-Wörter (<kap>.zeiten.json) gegen Buchwörter und Stille am Schluss.
    Findet abgeschnittene oder verschluckte Kapitel. Zurück: [(kapitel, grund)] – leer = alles plausibel."""
    ordner = ordner or fremd.mp3_ordner()
    if not ordner:
        return []
    aus = []
    for n, t in fremd.texte():
        mp3 = os.path.join(ordner, n + ".mp3")
        if not os.path.exists(mp3):
            continue
        tw = len(fremd.WORT.findall(t))
        try:
            zw = json.load(open(os.path.join(ordner, n + ".zeiten.json"), encoding="utf-8"))
        except (OSError, ValueError):
            continue                                     # alter Ton ohne Zeiten: nicht prüfbar
        if tw >= 30 and len(zw) < 0.85 * tw:
            aus.append((n, f"nur {len(zw)} von {tw} Wörtern im Ton – abgeschnitten?"))
            continue
        if zw and shutil.which("ffprobe"):
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                               capture_output=True, text=True)
            try:
                if float(r.stdout) - zw[-1][0] > 10:
                    aus.append((n, f"{float(r.stdout) - zw[-1][0]:.0f} s still am Schluss"))
            except ValueError:
                pass
    return aus


def stellen():
    """Für die Prüfseite: Stellen aus hoerpruefung.json ohne die bestätigten (4.4: leer, solange das Abhören aus ist)."""
    p = os.path.join(DATEN, STELLEN)
    if not an() or not os.path.exists(p):
        return []
    ok = ok_lesen()
    return [s for s in json.load(open(p, encoding="utf-8")) if s.get("k") not in ok]


# ── Ablauf ──────────────────────────────────────────────────────────────────────────────────────────────
def kuerzel(name):
    return re.sub(r"\D", "", name.split("_", 1)[0])


def bericht(ordner, kapitel, werkzeug_name):
    regeln, _ = fremd.regeln_lesen()
    ok, alle, ohne = ok_lesen(), [], 0
    for name, text in kapitel:
        p = os.path.join(ordner, "abgehoert", name + ".json")
        if not os.path.exists(p):
            ohne += 1
            continue
        d = json.load(open(p, encoding="utf-8"))
        mp3 = os.path.join(ordner, name + ".mp3")
        if os.path.exists(mp3) and d.get("mp3") != kennung(mp3):   # 3.9.23: Ton neu, Abgehörtes veraltet → nicht zeigen
            ohne += 1
            continue
        for s in vergleichen(name, text, d["woerter"], d.get("stille", []), regeln):
            s["k"] = schluessel(s)
            if s["k"] not in ok:
                alle.append(s)
    for nr, s in enumerate(alle, 1):
        s["nr"] = nr
    json.dump(alle, open(os.path.join(DATEN, STELLEN), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    zahl = {a: sum(1 for s in alle if s["art"] == a) for a in ART}
    z = [f"# Hörprüfung – {datetime.datetime.now():%d.%m.%Y %H:%M}",
         f"{len(alle)} Stellen · " + " · ".join(f"{ART[a]} {a} {n}" for a, n in zahl.items())
         + f" · bestätigt (passt): {len(ok)}" + (f" · noch nicht abgehört: {ohne} Kapitel" if ohne else ""),
         f"MP3: {os.path.basename(ordner)}" + (f" · {werkzeug_name}" if werkzeug_name else ""),
         "Anhören und korrigieren: Menü hb → hu (Prüfseite, oben «Abgehört»: ▶ springt zur Stelle, ✓ passt = nicht mehr zeigen)", ""]
    kap = None
    for s in alle:
        if s["kap"] != kap:
            kap = s["kap"]
            z += ["", f"## {kap}"]
        z.append(f"- {s['nr']:>3}. {zeit(s['t'])} {ART[s['art']]} «{s['text']}» → {s['gehoert']}"
                 + (f"   (Regel: {s['regel']})" if s["regel"] else "") + (f"   Vorschlag: {s['v']}" if s.get("v") else ""))
    open(os.path.join(DATEN, BERICHT), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print(f"\nHörprüfung: {len(alle)} Stellen (" + ", ".join(f"{n} {a}" for a, n in zahl.items() if n) + ")"
          + f" → audio/{BERICHT}")
    if alle:
        print("Anhören und korrigieren: Menü hb → hu")
    return 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["selbsttest"]:
        return selbsttest()
    if a[:1] == ["laenge"]:                                 # 4.4 (L)
        l_ = laenge_pruefen()
        for n, g in l_:
            print(f"⚠ {n}: {g}")
        print("✓ Längenprüfung: alle Kapitel plausibel" if not l_ else f"Längenprüfung: {len(l_)} Kapitel anhören (hb → 3)")
        return 0
    if not an():                                            # 4.4 (W): Standard aus – Ollie spricht gut, Whisper meldete fast nur Pseudofehler
        print("Abhören (Whisper) ist aus – einschalten: Menü hb → m → ab")
        return 0
    nur_bericht = a[:1] == ["bericht"]
    ordner = fremd.mp3_ordner()
    if not ordner:
        sys.exit("Noch kein Hörbuch – zuerst vertonen (Menü hb → vf).")
    codes = [c.replace(".", "") for x in a if not nur_bericht and x != "folgen" for c in x.split(",") if c.strip()]
    nur_k = set(filter(None, os.environ.get("HB_NUR_KAPITEL", "").split("\n")))   # 3.9.14: Version Probe (hb → pb)
    im_umfang = lambda n: bool(codes) or not nur_k or n in nur_k                    # Kürzel gehen vor
    kapitel = [(n, t) for n, t in fremd.texte() if os.path.exists(os.path.join(ordner, n + ".mp3")) and im_umfang(n)]
    wahl = [n for n, _ in kapitel if any(kuerzel(n).startswith(c) for c in codes)]
    if codes and not wahl:
        sys.exit("Nicht gefunden: " + ", ".join(codes) + "  – Kürzel: sh hb.sh liste")
    global THREADS, PARALLEL
    modell = fremd.konf().get("ABHOEREN_MODELL", "small") or "small"
    THREADS, PARALLEL = tempo(fremd.konf())
    wz = werkzeug()
    cache = os.path.join(ordner, "abgehoert")
    os.makedirs(cache, exist_ok=True)

    def aktuell(n):
        p = os.path.join(cache, n + ".json")
        if not os.path.exists(p):
            return False
        d = json.load(open(p, encoding="utf-8"))
        return d.get("mp3") == kennung(os.path.join(ordner, n + ".mp3")) and d.get("modell", "").endswith(":" + modell)

    def vertonen_offen():                                # 3.9.13: läuft vertonen? → Kapitel, die noch kommen
        p = os.path.join(ordner, "vertonen.laeuft")
        if not os.path.exists(p) or time.time() - os.path.getmtime(p) > 30 * 60:   # alt = liegengeblieben
            return None
        try:
            return set(json.load(open(p, encoding="utf-8")).get("offen", []))
        except (OSError, ValueError):
            return set()                                 # gerade geschrieben – nächste Runde

    def bereit():
        alle = [(n, t) for n, t in fremd.texte() if os.path.exists(os.path.join(ordner, n + ".mp3")) and im_umfang(n)]
        kommt = vertonen_offen() or set()
        return alle, [n for n, _ in alle if n not in kommt and not aktuell(n)]

    folgen = a[:1] == ["folgen"]
    if folgen and vertonen_offen() is None:              # hb → vp: kurz warten, bis vertonen die Marke legt
        print("Warte auf vertonen …", flush=True)
        for _ in range(24):
            time.sleep(5)
            if vertonen_offen() is not None:
                break
    kapitel, offen = bereit()
    offen = wahl or ([] if nur_bericht else offen)
    folgen = not wahl and not nur_bericht and vertonen_offen() is not None
    if offen and not wz:
        print(f"Abhören braucht Whisper – einmal installieren:  {install_hinweis()}   (oder Menü hb → c)")
        if not glob.glob(os.path.join(cache, "*.json")):
            return 1
        print("Bericht aus dem, was schon abgehört ist:")
        offen, folgen = [], False
    if folgen:
        print("Vertonen läuft – ich höre jedes Kapitel ab, sobald es fertig ist (Ctrl+C = Pause).", flush=True)
    elif offen:
        print(f"Abhören: {len(offen)} von {len(kapitel)} Kapiteln · {wz} · Modell {modell} · "
              f"{PARALLEL} Kapitel gleichzeitig à {max(1, THREADS // PARALLEL)} Threads · Ctrl+C = Pause", flush=True)
    start, ton, fertig = time.time(), 0.0, 0
    laenge = {n: len(t) for n, t in fremd.texte()}       # 3.9.14 (R1): Restzeit nach Textlänge und reiner Rechenzeit
    arbeit, zeichen_fertig, erledigt = 0.0, 0, set()

    def eins(n):                                         # ein Kapitel: abhören, Stille messen, merken
        mp3 = os.path.join(ordner, n + ".mp3")
        t0 = time.time()
        w = hoeren_fw(mp3, modell) if wz == "faster-whisper" else hoeren_cpp(wz, mp3, modell)
        json.dump({"mp3": kennung(mp3), "modell": f"{wz}:{modell}", "woerter": w, "stille": stille(mp3)},
                  open(os.path.join(cache, n + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
        return w, time.time() - t0

    from concurrent.futures import ThreadPoolExecutor, as_completed
    pool = ThreadPoolExecutor(max_workers=PARALLEL)      # 3.9.11: mehrere Kapitel gleichzeitig
    try:
        while offen or folgen:                           # 3.9.23: auch warten, wenn noch nichts fertig vertont ist
            auftraege = {pool.submit(eins, n): n for n in offen}
            for i, f in enumerate(as_completed(auftraege), 1):
                n = auftraege[f]
                try:
                    w, dauer = f.result()
                except Exception as e:                   # ein Kapitel geht schief: melden, weiter
                    print(f"  [{i}/{len(offen)}] {n}  ✗ {e}", flush=True)
                    continue
                ton += w[-1][1] if w else 0
                fertig += 1
                arbeit, zeichen_fertig = arbeit + dauer, zeichen_fertig + laenge.get(n, 0)
                erledigt.add(n)
                rest_z = sum(laenge.get(x, 0) for x in offen if x not in erledigt)
                rest = arbeit / zeichen_fertig * rest_z / PARALLEL if zeichen_fertig else 0
                print(f"  [{fertig}] {n}  ✓ {len(w)} Wörter, {dauer:.0f} s"
                      + (f" · noch ca. {rest / 60:.0f} Min." if i < len(offen) and not folgen else ""), flush=True)
            offen = []
            while folgen:                                # 3.9.13: auf die nächsten fertig vertonten Kapitel warten
                kapitel, offen = bereit()
                if offen or vertonen_offen() is None:
                    kapitel, offen = bereit()
                    folgen = vertonen_offen() is not None
                    break
                time.sleep(10)
        pool.shutdown()
    except KeyboardInterrupt:
        pool.shutdown(wait=False, cancel_futures=True)
        print("\nPause – nächstes Mal geht es hier weiter (Fertiges bleibt).")
    if fertig and ton:
        print(f"Abgehört: {ton / 60:.0f} Min. Ton in {(time.time() - start) / 60:.0f} Min.")
    return bericht(ordner, kapitel, wz)


def selbsttest():
    """Vergleich ohne Whisper prüfen (läuft im Selbsttest von pureSATZ)."""
    text = ("Vorwort.\n\nIch wohnte ein Jahr in Neuchâtel, eine schöne Zeit zu Hause, mit vierzehn in den Discos,"
            " dreieinhalb Jahre im vierten Stock.\nLeben 1.0 der Suchende · Leben 2.0 im Aussen")
    gehoert = ["Vorwort", "Ich", "wohnte", "ein", "Jahr", "in", "Neuschatel", "eine", "schöne", "Zeit", "zuhause",
               "mit", "14", "in", "den", "Diskos,", "3,5", "Jahre", "im", "4.", "Stock.",
               "Leben", "1.0", "der", "Suchende", "Leben", "2.0", "Aussen"]
    woerter, t = [], 0.0
    for w in gehoert:
        woerter.append([t, t + 0.4, w, 0.2 if w == "wohnte" else 0.9])
        t += 0.45 if w != "Vorwort" else 1.5
    stillen = [[0.4, 1.5]]                               # nach dem Titel Stille, beim «·» keine
    s = vergleichen("test", text, woerter, stillen)
    arten = sorted(x["art"] for x in s)
    erwartet = ["anders", "fehlt", "pause", "unsicher"]
    if arten != erwartet:
        print("FEHLER abhoeren:", arten, "statt", erwartet, json.dumps(s, ensure_ascii=False, indent=1))
        return 1
    print("abhoeren: Selbsttest OK (" + ", ".join(f"{x['art']} «{x['text']}»" for x in s) + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())
