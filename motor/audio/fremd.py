#!/usr/bin/env python3
"""
fremd.py – Hörprüfung (3.9.16, früher «Fremdwörter fürs Hörbuch»): Fremdwörter und Abgehörtes finden und entscheiden (ab 2.73).
Im Ordner audio/:
  sh hb.sh fremd          Scan + Prüfseite fremdwoerter.html – Entscheide kopieren, in die Aussprache-Liste einfügen
  sh hb.sh fremd server   dasselbe mit kleinem Server: «💾 übernehmen» schreibt direkt, ▶ hört ein Wort (Menü hb → hu)
Abgehört (ab 3.9.9): Stellen aus hb → hk (abhoeren.py) oben als Liste und orange im Text.
Mithören (ab 2.74): ▶ beim Kapitel spielt die MP3, das gesprochene Wort leuchtet, die letzten verblassen langsam –
so ist ein falsch klingendes Wort auch nach ein paar Sekunden noch anklickbar. Genau mit <name>.zeiten.json
(entsteht beim Vertonen), sonst geschätzt aus der Textlänge.
Scan: Wörter, die das deutsche Wörterbuch nicht kennt, ein fremdes aber schon (hunspell, wie LibreOffice).
Entscheide landen in aussprache-<stimme>.txt: «Wort = {fr: Wort}», «Wort = Aussprache» oder «# deutsch: Wort».
"""
import difflib
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
try:                                                         # 4.5.11: Windows – Befehle in Meldungen für Windows
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import plattform as _pl  # noqa: E402
    _pl.windows_befehle()                                    # Linux/Mac: tut nichts
except ImportError:
    pass

DIR = os.path.dirname(os.path.abspath(__file__))
DATEN = os.environ.get("AUDIO_DIR") or os.getcwd()
PORT = 8766
# Sprache: Wörterbücher (erstes vorhandenes), Name, Farbe
SPRACHEN = {"fr": (("fr_CH", "fr_FR", "fr"), "französisch", "#2f6fb5"),
            "en": (("en_GB", "en_GB-ise", "en_GB-ize", "en_US", "en"), "englisch", "#2e8b57"),
            "es": (("es_ES", "es"), "spanisch", "#c0392b"),
            "it": (("it_IT", "it_CH", "it"), "italienisch", "#8e44ad")}
STANDARD = "de"                                                 # 4.0 (S): Standardsprache des Buchs – bleibt im Text unmarkiert
DEUTSCH = ("de_CH", "de_CH_frami", "de_DE", "de_DE_frami", "de_AT", "de")
ORTE = ("/usr/share/hunspell", "/opt/local/share/hunspell", "/usr/share/myspell", "/usr/share/myspell/dicts", "/Library/Spelling",
        os.path.expanduser("~/Library/Spelling"))
WIN_DIC = os.path.join(os.path.expanduser("~"), ".config", "pureSATZ", "hunspell")   # 4.5.14 (H1): Windows – hb → c lädt hierhin
if os.name == "nt":                                            # dazu die Wörterbücher einer LibreOffice-Installation
    ORTE = ORTE + (WIN_DIC,) + tuple(sorted(glob.glob(os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"),
                                                                  "LibreOffice", "share", "extensions", "dict-*"))))
# LibreOffice-Wörterbücher (GitHub, MPL/LGPL) – für Windows ohne Paketverwaltung
WIN_QUELLE = "https://raw.githubusercontent.com/LibreOffice/dictionaries/master/"
WIN_DATEIEN = ("de/de_CH_frami", "de/de_DE_frami", "en/en_GB", "fr_FR/dictionaries/fr", "es/es_ES", "it_IT/it_IT")
PARTIKEL = {"de", "la", "le", "les", "du", "des", "di", "del", "el", "y", "en", "et", "a", "au"}   # Chaux-de-Fonds bleibt fremd
WORT = re.compile(r"(?:\d+(?=[A-Za-zÀ-ÖØ-öø-ÿŒœ]))?[A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:['’-][A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")   # 3.9.37 (W): «8ung» = ein Wort
sys.path.insert(0, os.path.dirname(DIR))                       # motor/ (plattform.py)
import plattform  # noqa: E402
MACPORTS = plattform.mac_pakete() == "port"                     # Mac: fest pro Computer, sonst MacPorts zuerst (3.9.11)
INSTALL = (("brew install hunspell  (Wörterbücher .dic/.aff nach ~/Library/Spelling)" if not MACPORTS else
            "sudo port install hunspell hunspell-de_CH hunspell-en_GB_ise hunspell-dict-es_ES  (fr, it: .dic/.aff nach "
            "~/Library/Spelling)") if sys.platform == "darwin" else
           "Menü hb → c (lädt die LibreOffice-Wörterbücher und spylls)" if os.name == "nt" else
           "sudo apt install hunspell hunspell-de-ch hunspell-fr hunspell-es hunspell-it hunspell-en-gb")


def konf():
    conf = {}
    for z in open(os.path.join(DATEN, "audio.conf"), encoding="utf-8"):
        m = re.match(r'^([A-Z0-9_]+)="([^"]*)"', z.strip())
        if m:
            conf[m.group(1)] = m.group(2)
    return conf


def aussprache_datei():
    """Wie txt2mp3-azure.py: aussprache-<stimme>.txt, sonst AUSSPRACHE aus audio.conf."""
    c = konf()
    wahl = c.get("AZURE_STIMME", "1")
    stimme = c.get("AZURE_FAVORIT" + wahl, wahl) if wahl in ("1", "2") else wahl
    kurz = "-".join(stimme.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "").replace(":", "-").lower()
    n = f"aussprache-{kurz}.txt"
    return os.path.join(DATEN, n if os.path.exists(os.path.join(DATEN, n)) else c.get("AUSSPRACHE", "aussprache.txt"))


def regeln_lesen():
    """{original klein: zeile} der bestehenden Regeln und {wort klein} aus «# deutsch: Wort»."""
    regeln, deutsch, p = {}, set(), aussprache_datei()
    if os.path.exists(p):
        for z in open(p, encoding="utf-8"):
            m = re.match(r"^\s*#\s*deutsch\s*:\s*(.+?)\s*$", z, re.I)
            if m:
                deutsch.add(m.group(1).lower())
                continue
            m = re.match(r"^ *([^#].*[^ ]) *= *(.*[^ ]) *$", z.rstrip("\n"))
            if m:
                regeln[m.group(1).lower()] = z.strip()
    return regeln, deutsch


def woerterbuch(namen):
    for n in namen:
        for o in ORTE:
            if os.path.exists(os.path.join(o, n + ".dic")):
                return os.path.join(o, n)
    return None


_SPYLLS = {}


def pruefer():
    """Was die Wörter prüft: "hunspell" (Programm) · Windows ohne hunspell: "spylls" (Python-Paket) · sonst ""."""
    if shutil.which("hunspell"):
        return "hunspell"
    if os.name == "nt":                                         # 4.5.14 (H2)
        try:
            import spylls.hunspell  # noqa: F401
            return "spylls"
        except ImportError:
            pass
    return ""


def woerterbuecher_laden():
    """4.5.14 (H1): Windows – LibreOffice-Wörterbücher nach ~/.config/pureSATZ/hunspell (nur was fehlt). → Anzahl Fehler."""
    import urllib.request
    os.makedirs(WIN_DIC, exist_ok=True)
    fehler = 0
    for d in WIN_DATEIEN:
        for e in (".aff", ".dic"):
            ziel = os.path.join(WIN_DIC, os.path.basename(d) + e)
            if os.path.exists(ziel) and os.path.getsize(ziel) > 1000:
                continue
            print(f"  ↓ {os.path.basename(ziel)}", flush=True)
            try:
                urllib.request.urlretrieve(WIN_QUELLE + d + e, ziel + ".teil")
                os.replace(ziel + ".teil", ziel)
            except OSError as f:
                print(f"    Fehler: {f}")
                fehler += 1
    return fehler


def unbekannt(woerter, dic):
    """Wörter, die hunspell mit diesem Wörterbuch nicht kennt."""
    if not woerter:
        return set()
    if pruefer() == "spylls":                                  # 4.5.14 (H2): Windows ohne hunspell
        from spylls.hunspell import Dictionary
        if dic not in _SPYLLS:
            _SPYLLS[dic] = Dictionary.from_files(dic)
        return {w for w in woerter if not _SPYLLS[dic].lookup(w)}
    r = subprocess.run(["hunspell", "-d", dic, "-l", "-i", "UTF-8"], input="\n".join(woerter),
                       capture_output=True, text=True, encoding="utf-8")
    return set(r.stdout.split())


def texte():
    dateien = sorted(glob.glob(os.path.join(DATEN, "txt-md", "*.txt")))
    if not dateien:
        sys.exit("Noch keine Texte – zuerst:  sh hb.sh texte   (Menü hb → vt)")
    return [(os.path.splitext(os.path.basename(f))[0], open(f, encoding="utf-8").read()) for f in dateien]


def scan(kapitel, regeln, deutsch):
    """{wort oder wortgruppe: sprache} – vermutete Fremdwörter (ohne schon geregelte und «deutsch lassen»).
    Benachbarte Fremdwörter derselben Sprache werden eine Gruppe («Trance Healing», «La Chaux-de-Fonds»)."""
    woerter = sorted({w for _, t in kapitel for w in WORT.findall(t) if len(w) >= 2})
    teile = sorted({x for w in woerter if "-" in w for x in w.split("-") if len(x) >= 2})
    de = woerterbuch(DEUTSCH)
    hinweis, sprache = "", {}
    if not pruefer() or not de:
        hinweis = "Wörterbücher fehlen – Scan nur nach Akzenten (é, ñ …). Für den ganzen Scan einmal: " + INSTALL
        for w in woerter:
            if re.search(r"[ñ¿¡]", w, re.I):
                sprache[w] = "es"
            elif re.search(r"[àâçéèêëîïôûùÿœ]", w, re.I):
                sprache[w] = "fr"
    else:
        alle = sorted(set(woerter) | set(teile))
        un_de = unbekannt(alle, de)
        def kennt_de(w):                                   # 3.9.29 (D): Mini-Trampolin, VIP-Gäste, ur-ur-uralt = deutsch
            if w not in un_de:
                return True
            t = [x for x in w.split("-") if len(x) >= 2]
            if "-" not in w or not t:
                return False
            if all(x not in un_de for x in t):
                return True
            return (len(t[-1]) >= 3 and t[-1] not in un_de and not re.search(r"[àâçéèêëîïôûùÿœñ]", w, re.I)
                    and not any(x.lower() in PARTIKEL for x in w.split("-")))
        fremd = [w for w in alle if not kennt_de(w)]
        fehlen = []
        for l in ("fr", "es", "it", "en"):                 # Reihenfolge = Vorrang bei Wörtern, die mehrere kennen
            dic = woerterbuch(SPRACHEN[l][0])
            if not dic:
                fehlen.append(l)
                continue
            un = unbekannt(fremd, dic)
            for w in fremd:
                if w not in un or ("-" in w and all(x not in un for x in w.split("-") if len(x) >= 2)):
                    sprache.setdefault(w, l)
        for w in fremd:                                    # Akzente sind eindeutiger als das Wörterbuch
            if re.search(r"[ñ¿¡]", w, re.I):
                sprache[w] = "es"
            elif re.search(r"[âçèêëîïôûùÿœ]", w, re.I):       # 3.9.25: Neuchâtel, après = fr, nicht es
                sprache[w] = "fr"
            elif w not in sprache and re.search(r"[àé]", w, re.I):
                sprache[w] = "fr"
        if fehlen:
            hinweis = "Ohne Wörterbuch: " + ", ".join(SPRACHEN[l][1] for l in fehlen) + " – installieren: " + INSTALL
    # Gruppen: Fremdwörter derselben Sprache direkt hintereinander (nur Leerzeichen dazwischen)
    kand, in_gruppe, einzeln = {}, {}, {}
    for _, t in kapitel:
        treffer = list(WORT.finditer(t))
        i = 0
        while i < len(treffer):
            w = treffer[i].group(0); l = sprache.get(w)
            j = i
            while l and j + 1 < len(treffer) and sprache.get(treffer[j + 1].group(0)) == l \
                    and t[treffer[j].end():treffer[j + 1].start()] == " ":
                j += 1
            if l and j > i:
                g = t[treffer[i].start():treffer[j].end()]
                kand[g] = l
                for k in range(i, j + 1):
                    in_gruppe[treffer[k].group(0)] = in_gruppe.get(treffer[k].group(0), 0) + 1
            elif l:
                einzeln[w] = einzeln.get(w, 0) + 1
            i = j + 1
    for w, n in einzeln.items():                           # einzeln nur, wenn es auch allein vorkommt
        if len(w) >= 3:
            kand[w] = sprache[w]
    kand = {w: l for w, l in kand.items() if w.lower() not in regeln and w.lower() not in deutsch}
    return kand, hinweis


def mp3_ordner():
    """Der zuletzt geänderte MP3-Ordner (mp3-md-azure-…) mit MP3s, sonst ""."""
    alle = [d for d in glob.glob(os.path.join(DATEN, "mp3-md-azure-*")) if glob.glob(os.path.join(d, "*.mp3"))]
    return max(alle, key=os.path.getmtime) if alle else ""


def zeiten(name, text, ordner):
    """Sekunde für jedes Wort des Textes aus <name>.zeiten.json (Azure-Wortgrenzen); die gesprochenen Wörter
    (nach den Aussprache-Regeln) werden mit dem Text abgeglichen, Lücken dazwischen verteilt. None = keine Zeiten."""
    p = os.path.join(ordner, name + ".zeiten.json")
    if not ordner or not os.path.exists(p):
        return None
    gesprochen = json.load(open(p, encoding="utf-8"))
    orig = [w.lower() for w in WORT.findall(text)]
    if not gesprochen or not orig:
        return None
    t = [None] * len(orig)
    for b in difflib.SequenceMatcher(None, orig, [w.lower() for _, w in gesprochen], autojunk=False).get_matching_blocks():
        for k in range(b.size):
            t[b.a + k] = gesprochen[b.b + k][0]
    bekannt = [i for i, x in enumerate(t) if x is not None]
    if not bekannt:
        return None
    for i in range(len(t)):                                # Lücken: zwischen den Nachbarn verteilen
        if t[i] is None:
            vor = max((k for k in bekannt if k < i), default=None)
            nach = min((k for k in bekannt if k > i), default=None)
            if vor is None:
                t[i] = t[nach]
            elif nach is None:
                t[i] = t[vor]
            else:
                t[i] = round(t[vor] + (t[nach] - t[vor]) * (i - vor) / (nach - vor), 3)
    return t


def gut_lesen():
    """4.1 (L): Regeln der Wortliste, die Thomas als «gut» abgehakt hat (audio/wortliste-gut.txt, Original pro Zeile).
    Eigene Datei statt Umstellen in der Aussprache-Liste – dort zählt die Reihenfolge der Regeln."""
    p = os.path.join(DATEN, "wortliste-gut.txt")
    return set(open(p, encoding="utf-8").read().split("\n")) - {""} if os.path.exists(p) else set()


def gut_setzen(originale, ok):
    g = gut_lesen()
    g = g | set(originale) if ok else g - set(originale)
    open(os.path.join(DATEN, "wortliste-gut.txt"), "w", encoding="utf-8").write("".join(k + "\n" for k in sorted(g)))
    return {"ok": True, "anzahl": len(g)}


def merken_lesen():
    """4.1 (M): eigene Marken «muss ich noch machen» – audio/hoerpruefung-merken.txt, eine pro Zeile (K|Kapitel oder W|Kapitel|Nr|Wort)."""
    p = os.path.join(DATEN, "hoerpruefung-merken.txt")
    return set(open(p, encoding="utf-8").read().split("\n")) - {""} if os.path.exists(p) else set()


def merken_setzen(schluessel, ok):
    m = merken_lesen()
    m = m | {schluessel} if ok else m - {schluessel}
    open(os.path.join(DATEN, "hoerpruefung-merken.txt"), "w", encoding="utf-8").write("".join(k + "\n" for k in sorted(m)))
    return {"ok": True, "anzahl": len(m)}


def geprueft_lesen():
    """4.1 (A): Kapitel, die Thomas als geprüft markiert hat (audio/kapitel-geprueft.txt, ein Name pro Zeile)."""
    p = os.path.join(DATEN, "kapitel-geprueft.txt")
    return set(open(p, encoding="utf-8").read().split("\n")) - {""} if os.path.exists(p) else set()


def geprueft_setzen(kap, ok):
    g = geprueft_lesen()
    g = g | {kap} if ok else g - {kap}
    open(os.path.join(DATEN, "kapitel-geprueft.txt"), "w", encoding="utf-8").write("".join(k + "\n" for k in sorted(g)))
    return {"ok": True, "anzahl": len(g)}


def _norm(t):
    return re.sub(r"[^0-9a-zäöüàâçéèêëîïôûùñ]", "", t.lower())


def formate(kapitel):
    """4.2 (F): Gestaltung wie im Buch – {Kapitel: [(von, bis, klasse)]} im Hörtext: t1 = Titel (erste Zeile),
    fb = **fett**, fi = *kursiv* aus audio/_buch-hoerbuch.md (Abschnitt mit gleichem Titel). Fehlt etwas: nur der Titel."""
    p = os.path.join(DATEN, "_buch-hoerbuch.md")
    teile, akt = {}, None
    if os.path.exists(p):
        for z in open(p, encoding="utf-8"):
            m = re.match(r"^#{1,3} +([^@].*?)\s*$", z)
            if m:
                akt = teile.setdefault(_norm(m.group(1).replace("|", " ")), [])
            elif akt is not None and not z.startswith("#"):
                akt.append(z)
    out = {}
    for n, t in kapitel:
        r = []
        e = t.find("\n") if "\n" in t else len(t)
        if t[:e].strip():
            r.append((0, e, "t1"))
        md = "".join(teile.get(_norm(t[:e]), []))
        for muster, kl in ((r"\*\*(.+?)\*\*", "fb"), (r"(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)", "fi")):
            for x in sorted({m.group(1).strip(" *") for m in re.finditer(muster, md)}, key=len, reverse=True):
                ws = WORT.findall(x)
                if not ws:
                    continue
                for mm in re.finditer(r"(?<!\w)" + r"\W+".join(map(re.escape, ws)) + r"(?!\w)", t):
                    if not any(a < mm.end() and mm.start() < b for a, b, k in r if k != "t1"):
                        r.append((mm.start(), mm.end(), kl))
        out[n] = r
    return out


def espeak():
    """4.4.4 (V1): Pfad zu espeak-ng (IPA-Vorschläge) – Windows auch im Programmordner – oder ""."""
    for p in (shutil.which("espeak-ng"), shutil.which("espeak"),
              os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "eSpeak NG", "espeak-ng.exe") if os.name == "nt" else None):
        if p and os.path.exists(p):
            return p
    return ""


def ipa_vorschlag(wort):
    """4.4.4 (V1): Lautschrift für ein deutsches Wort von espeak-ng, aufgeräumt wie textvor (gültig für Azure) – sonst ""."""
    prog = espeak()
    if not prog or not wort.strip():
        return ""
    import textvor
    teile = []
    for w in re.split(r"[-\s]+", wort.strip()):                # 4.5.3 (I2): «Informatik-Ausbildung» = zwei Wörter, je ein Vorschlag
        if not w:
            continue
        try:
            r = subprocess.run([prog, "-v", "de", "-q", "--ipa"], input=w, capture_output=True, text=True,
                               encoding="utf-8", timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            return ""
        ph = textvor.ipa_sauber(" ".join(r.stdout.split()))
        if not ph or not textvor.IPA_OK.match(ph):
            return ""
        teile.append(ph)
    return " ".join(teile)


def vor_lesen():
    """4.2 (V): Vorhören – {"gehoert": {Kapitel: [[von, bis], …]}, "schlecht": {Kapitel: [[von, bis, 1|2], …]}} (Wortnummern wie abhoeren)."""
    try:
        d = json.load(open(os.path.join(DATEN, "vorhoeren.json"), encoding="utf-8"))
        return {"gehoert": d.get("gehoert") or {}, "schlecht": d.get("schlecht") or {}}
    except (OSError, ValueError):
        return {"gehoert": {}, "schlecht": {}}


def vor_schreiben(d):
    p = os.path.join(DATEN, "vorhoeren.json")
    d = {"gehoert": d.get("gehoert") or {}, "schlecht": d.get("schlecht") or {}}
    open(p + ".neu", "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False))
    os.replace(p + ".neu", p)
    return {"ok": True}


def _drin(bereiche, a, b):
    """Liegt [a, b) ganz in den gehörten Bereichen?"""
    return any(x <= a and b <= y + 1 for x, y in bereiche)


def vor_uebernehmen(d=None):
    """4.2 (V): Stellen in vorgehörten, nicht als schlecht markierten Sätzen = passt (hoerpruefung-ok.txt). Zahl zurück."""
    import abhoeren
    d = d or vor_lesen()
    n = 0
    for x in abhoeren.stellen():
        g, s = d["gehoert"].get(x["kap"], []), d["schlecht"].get(x["kap"], [])
        a, b = x["i"], x["i"] + x["n"]
        if g and _drin(g, a, b) and not any(v < b and a < bis for v, bis, *_ in s):
            abhoeren.passt(x["k"])
            n += 1
    return n


def vor_stand():
    """4.2 (V): (gehörte Kapitel, alle Kapitel, schlechte Sätze) fürs Menü – gehört = 90 % der Wörter."""
    d, n_ = vor_lesen(), 0
    o = mp3_ordner()                                            # 4.5.20 (Q1): nur Kapitel mit Ton (Version Probe!)
    kap = [f for f in glob.glob(os.path.join(DATEN, "txt-md", "*.txt"))
           if o and os.path.exists(os.path.join(o, os.path.splitext(os.path.basename(f))[0] + ".mp3"))]
    for f in kap:
        n = os.path.splitext(os.path.basename(f))[0]
        w = len(WORT.findall(open(f, encoding="utf-8").read()))
        h = sum(y - x + 1 for x, y in d["gehoert"].get(n, []))
        n_ += bool(w) and h >= 0.9 * w
    return n_, len(kap), sum(len(v) for v in d["schlecht"].values())


def kapitel_alter_ton(kapitel=None, regeln=None, ordner=None):
    """3.9.18: {Kapitel: {original klein: ersatz}} – Regeln, die im Kapitel greifen, aber noch nicht im Ton sind
    (regeln.json = Stand beim Vertonen, wie txt2mp3-azure.py). Nur Kapitel mit solchen Regeln."""
    kapitel = kapitel if kapitel is not None else texte()
    regeln = regeln if regeln is not None else regeln_lesen()[0]
    ordner = ordner if ordner is not None else mp3_ordner()
    teil = lambda z: re.match(r"^ *(.*[^ ]) *= *(.*[^ ]) *$", z)
    try:
        beim_vertonen = json.load(open(os.path.join(ordner, "regeln.json"), encoding="utf-8")) if ordner else {}
    except (OSError, ValueError):
        return {}
    out = {}
    for n, t in kapitel:
        if n not in beim_vertonen:
            continue
        alt = set(beim_vertonen[n])
        for z in regeln.values():
            m = teil(z)
            if m and "%s = %s" % m.groups() not in alt and re.search(r"(?<!\w)%s(?!\w)" % re.escape(m.group(1)), t, re.I):
                out.setdefault(n, {})[m.group(1).lower()] = m.group(2)
        for z in alt:                                      # 4.4.9 (C): Regel gelöscht → Ton sagt noch die alte Aussprache
            m = teil(z)
            if m and not z.startswith("#") and m.group(1).lower() not in regeln:
                out.setdefault(n, {})[m.group(1).lower()] = m.group(1)
    return out


def seite(kapitel, kand, regeln, deutsch, hinweis, server, vor=False):
    import urllib.parse
    import abhoeren                                        # 3.9.9: Stellen aus dem Abhören (hb → hk)
    ordner = mp3_ordner()
    vd = vor_lesen()                                       # 4.2 (V): Vorhören (Schritt 3)
    if server and not vor:
        n_ = vor_uebernehmen(vd)
        if n_:
            print(f"Vorhören: {n_} Stellen in gut gehörten Sätzen → passt")
    fmt = formate(kapitel)                                 # 4.2 (F)
    try:                                                   # 4.3 (N): alle Abhör-Stellen pro Kapitel (auch erledigte) für die Teile-Leiste
        alle_st = {}
        for x in json.load(open(os.path.join(DATEN, "hoerpruefung.json"), encoding="utf-8")):
            alle_st[x["kap"]] = alle_st.get(x["kap"], 0) + 1
    except (OSError, ValueError):
        alle_st = {}
    ab = abhoeren.stellen()
    kurz_ = {"anders": "anders", "fehlt": "fehlt", "unsicher": "unsicher", "pause": "Pause?"}
    tipp = {"anders": "falsch gesprochen → fr/en oder ✎ Lautschrift · Whisper verhört → ✓ passt",      # 3.9.12
            "fehlt": "anhören: fehlt wirklich → ✎ · ist da → ✓ passt",
            "unsicher": "anhören: holprig → ✎ Lautschrift · klingt gut → ✓ passt",
            "pause": "✎ übernimmt den Vorschlag «Wort. [pause] Wort»"}
    ok_knopf = '<button data-a="ok" title="passt – nicht mehr zeigen">✓ passt</button>' if server else ""
    neu_k = kapitel_alter_ton(kapitel, regeln, ordner)          # 3.9.17 (K1, V1)
    geprueft = geprueft_lesen()                                  # 4.1 (A)
    def korr(x):                                           # auch «Welt der Informatik» → Regel «Informatik»
        for o_, e_ in neu_k.get(x["kap"], {}).items():
            if re.search(r"(?<!\w)%s(?!\w)" % re.escape(o_), x["o"] + " " + x["text"], re.I):
                return e_
        return None
    kl = lambda x: ' class="korr"' if korr(x) else ""
    wl0 = {w.lower(): l for g, l in kand.items() for w in WORT.findall(g)}   # 3.9.24 (K4): Fremdwort-Sprache je Stelle
    def sprache(x):
        for w in WORT.findall(x["o"]):
            if w.lower() in wl0:
                return wl0[w.lower()]
            m = re.search(r"\{(fr|en|es|it)(?:-[A-Z]{2})?:", regeln.get(w.lower(), ""))
            if m:
                return m.group(1)
        m = re.search(r"\{(fr|en|es|it)(?:-[A-Z]{2})?:", x.get("regel") or "")
        return m.group(1) if m else "de"
    ab_zeilen = "".join(
        f'<tr data-o="{html.escape(x["o"])}" data-k="{html.escape(x["k"])}" data-nr="{x["nr"]}" data-art="{x["art"]}" data-sp="{sprache(x)}"{kl(x)}><td>{x["nr"]}.</td>'
        f'<td><button class="ab-play" data-kap="{html.escape(x["kap"])}" data-t="{x["t"]}" title="{html.escape(x["kap"])}">'
        f'▶ {abhoeren.zeit(x["t"])}</button></td><td><span class="ab-art ab-{x["art"]}">{kurz_[x["art"]]}</span></td>'
        f'<td>«{html.escape(x["text"])}» → {html.escape(x["gehoert"])}<br>'
        + (f'<small class="ab-korr">✎ korrigiert → {html.escape(korr(x))} · ▶ rechts = neu · wartet auf den Schlusslauf (hb → 5)</small>'
           if korr(x) else f'<small class="ab-tipp">{tipp[x["art"]]}</small>')
        + (f'<br><small>Regel: {html.escape(x["regel"])}</small>' if x.get("regel") else "") +
        f'</td><td>{ok_knopf}</td></tr>'
        for x in ab)
    vorschlag_js = json.dumps({x["o"]: x["v"] for x in ab if x.get("v")}, ensure_ascii=False).replace("</", "<\\/")
    wl = {x: l for g, l in kand.items() for x in WORT.findall(g)}      # Wörter in Kandidaten (auch in Gruppen)
    gruppen = [z for o, z in regeln.items() if " " in o and len(WORT.findall(o)) <= 4]   # 3.9.37: lange Zeilen-Regeln nicht auf jedes «und»
    # 4.1: ein Wort gehört nur dann zur Wortgruppe («Trance Healing»), wenn die ganze Gruppe an dieser Stelle steht – «Trance» allein bleibt «Trance»
    orig = lambda z: re.match(r"^ *(.*[^ ]) *= *", z).group(1)                               # Original einer Regel
    def markieren(text, ts, flag=None, fmt=()):
        fk = lambda pos: "".join(" " + k for a, b, k in fmt if a <= pos < b)   # 4.2 (F): Titel, fett, kursiv wie im Buch
        in_gruppe = [(mm.start(), mm.end(), z) for z in gruppen
                     for mm in re.finditer(r"(?<!\w)%s(?!\w)" % re.escape(orig(z)), text, re.I)]
        def span(m, i):
            if flag and i in flag:                                 # 3.9.9: Stelle aus dem Abhören (hb → hk)
                f_ = flag.pop(i)
                dj = f' data-j="{f_[5]}"' if len(f_) > 5 else ""        # 3.9.29: welche Stelle eines Fremdworts
                return (f'<mark class="ab ab-{f_[0]}{" korr" if f_[3] else ""}" data-nr="{f_[2]}" data-art="{f_[0]}"'
                        f' data-sp="{f_[4]}"{dj} title="{html.escape(f_[1])}">{span0(m, i)}</mark>')
            return span0(m, i)
        def span0(m, i):
            w = m.group(0); k = w.lower()
            zeit = (f' data-t="{ts[i]}"' if ts else f' data-p="{m.start() / max(len(text), 1):.4f}"')
            f_ = fk(m.start())
            titel = regeln.get(k) or next((z for a, e, z in in_gruppe if a <= m.start() < e), None)
            if titel:
                return (f'<span class="w r{f_}" data-regel="{html.escape(orig(titel))}" title="{html.escape(titel)}"{zeit}>'
                        f'{html.escape(w)}</span>')
            if k in deutsch:
                return f'<span class="w d{f_}" title="deutsch lassen"{zeit}>{html.escape(w)}</span>'
            if w in wl:
                return f'<span class="w c {wl[w]}{f_}"{zeit}>{html.escape(w)}</span>'
            return f'<span class="w{f_}"{zeit}>{html.escape(w)}</span>'
        def zahlen(stueck, start, i):                              # 3.9.37 (Z2): Zahlen anklickbar (zählen nicht als Wort)
            def z(mm):
                k = mm.group(0)
                zeit = (f' data-t="{ts[min(i, len(ts) - 1)]}"' if ts else f' data-p="{(start + mm.start()) / max(len(text), 1):.4f}"')
                f_ = fk(start + mm.start())                       # 4.2: z = Zahl (zählt nicht als Wort)
                if k in regeln:
                    return f'<span class="w z r{f_}" data-regel="{html.escape(orig(regeln[k]))}" title="{html.escape(regeln[k])}"{zeit}>{k}</span>'
                return f'<span class="w z{f_}"{zeit}>{k}</span>'
            teile_, p_ = [], 0
            for mm in re.finditer(r"\d+(?:[.,:/]\d+)*", stueck):
                teile_ += [html.escape(stueck[p_:mm.start()]), z(mm)]
                p_ = mm.end()
            return "".join(teile_ + [html.escape(stueck[p_:])])
        teile, pos = [], 0
        for i, m in enumerate(WORT.finditer(text)):
            teile += [zahlen(text[pos:m.start()], pos, i), span(m, i)]
            pos = m.end()
        return "".join(teile + [zahlen(text[pos:], pos, len(ts or []) - 1)]).replace("\n", "<br>")
    def kapitel_html(n, t):
        mp3 = os.path.join(ordner, n + ".mp3") if ordner else ""
        ts = zeiten(n, t, ordner) if mp3 and os.path.exists(mp3) else None
        knopf = ""
        if mp3 and os.path.exists(mp3):
            src = urllib.parse.quote(os.path.relpath(mp3, DATEN).replace(os.sep, "/")) + f"?v={int(os.path.getmtime(mp3))}"   # 4.0 (K): neuer Ton = neue Adresse · 4.5.18: Windows \ → /
            knopf = (f' <button class="play" data-kap="{html.escape(n)}" data-src="{src}" title="{"wortgenau" if ts else "ungefähr – genau nach neuem Vertonen"}">'
                     f'▶ mithören{"" if ts else " ≈"}</button>')
            if server:                                      # 4.0 (K): Kapitel neu sprechen (F0) und gleich abspielen
                knopf += (f' <button class="neu-sp" data-kap="{html.escape(n)}" title="dieses Kapitel neu sprechen – mit allen Korrekturen'
                          f' (Ungespeichertes wird zuerst gespeichert), danach spielt es ab · nur F0 (gratis)">🔊 neu sprechen</button>')
            if neu_k.get(n):                                # 3.9.17 (V1): Regel neuer als der Ton
                knopf += (f' <small class="alt-ton" title="{html.escape(", ".join(neu_k[n]))}">alter Ton – Schlusslauf hb → 5</small>')
        flag = {i: (x["art"], f"{x['nr']}. {x['art']}: {x['gehoert']}", x["nr"], bool(korr(x)), sprache(x))
                for x in ab if x["kap"] == n for i in range(x["i"], x["i"] + x["n"])}
        if fremd_l:                                        # 3.9.29 (E2): Fremdwörter im Text wie Abhör-Stellen
            st = {m.start(): i for i, m in enumerate(WORT.finditer(t))}
            for w, l in fremd_l:
                for mm in re.finditer(r"(?<!\w)%s(?!\w)" % re.escape(w), t):
                    i0 = st.get(mm.start())
                    if i0 is None:
                        continue
                    j = stelle[w] = stelle.get(w, 0) + 1
                    for i in range(i0, i0 + len(WORT.findall(w))):
                        flag.setdefault(i, ("fremd", f"fremd: {w} ({SPRACHEN[l][1]}?)", fnr[w], False, l, j))
        neu_ = html.escape(json.dumps(sorted(neu_k.get(n, {})), ensure_ascii=False))   # 3.9.29 (V4)
        if server:                                          # 4.1 (K): alle offenen Stellen des Kapitels = passt, Kapitel geprüft
            knopf += ' <button class="kap-merk" title="ganzes Kapitel merken: muss ich noch durchgehen">⚑ merken</button>'
            knopf += ' <button class="kap-ok" title="alle offenen Stellen dieses Kapitels auf passt setzen und das Kapitel als geprüft markieren">✓ Kapitel passt</button>'
        ok_ = ' data-ok="1"' if n in geprueft else ""
        return f'<h3 data-neu="{neu_}" data-kap="{html.escape(n)}"{ok_}>{html.escape(n)}{knopf}</h3><p>{markieren(t, ts, flag, fmt.get(n, ()))}</p>'
    zaehl = {g: sum(len(re.findall(r"(?<!\w)%s(?!\w)" % re.escape(g), t)) for _, t in kapitel) for g in kand}
    ab_o = " | ".join(x["o"] for x in ab)                  # 3.9.29 (E6): schon abgehört (auch in Wortgruppe) = keine zweite Zeile
    fremd_l = [(w, l) for w, l in sorted(kand.items(), key=lambda x: (x[1], x[0].lower()))
               if not re.search(r"(?<!\w)%s(?!\w)" % re.escape(w), ab_o, re.I)]
    fnr, stelle = {w: f"f{i}" for i, (w, _) in enumerate(fremd_l, 1)}, {}
    ab_zeilen += "".join(                                  # 3.9.29 (E1): Fremdwörter in dieselbe Liste
        f'<tr data-o="{html.escape(w)}" data-k="" data-nr="{fnr[w]}" data-art="fremd" data-sp="{l}"><td></td>'
        f'<td><button class="fr-play" title="springt zur Stelle im Text und spielt ab – nochmals = nächste Stelle">▶ {zaehl.get(w, 0)}×</button></td>'
        f'<td><span class="ab-art ab-fremd">fremd</span></td>'
        f'<td>«{html.escape(w)}» · {SPRACHEN[l][1]}?<br><small class="ab-tipp">falsch gesprochen → {l} oder ✎ · klingt gut → ✓ passt (= deutsch lassen)</small></td>'
        f'<td>{ok_knopf}</td></tr>' for w, l in fremd_l)
    buch = "".join(kapitel_html(n, t) for n, t in kapitel)
    farben = "".join(f".{l}{{background:{c}22;border-bottom:2px solid {c}}} .b-{l}{{border-color:{c};color:{c}}}"
                     f'.w[data-e="{l}"]{{background:{c}55;border-bottom:3px solid {c}}}'
                     for l, (_, _, c) in SPRACHEN.items())
    legende = " ".join(f'<span class="w c {l}">{n}</span>' for l, (_, n, _) in SPRACHEN.items())
    gut = gut_lesen()                                      # 4.1 (L)
    gut_attr = lambda z: ' data-gut="1"' if orig(z) in gut else ""
    bestehend = "".join(f'<li data-o="{html.escape(orig(z))}" data-regel="1"{gut_attr(z)}><input type="checkbox" class="rg-wahl">'
                        f'<span class="rg" title="anhören + bearbeiten">'   # 3.9.36 (L1, L2)
                        f'<code>{html.escape(z)}</code></span> <button class="rg-sp" title="zur Stelle im Text – nochmals = nächste"></button>'
                        f' <button class="rg-gut" title="klingt gut – abhaken (nochmals = wieder offen)"></button></li>'
                        for z in sorted(regeln.values(), key=str.lower))
    regeln_js = json.dumps({orig(z): z for z in regeln.values()}, ensure_ascii=False).replace("</", "<\\/")
    proben = proben_html()                                 # 4.0 (P): audio/probe*.txt im Browser anhören
    return SEITE.replace("{{FARBEN}}", farben).replace("{{LEGENDE}}", legende).replace("{{HINWEIS}}", html.escape(hinweis)) \
        .replace("{{BUCH}}", buch).replace("{{PROBEN}}", proben).replace("{{PAUSEN}}", json.dumps({"t": konf().get("AZURE_TRENNPAUSE", ""), "x": konf().get("AZURE_EXTRAPAUSE", "2000ms") or "2000ms"})).replace("{{BESTEHEND}}", bestehend).replace("{{DATEI}}", html.escape(os.path.basename(aussprache_datei()))) \
        .replace("{{SERVER}}", "true" if server else "false").replace("{{VOR}}", "true" if vor else "false").replace("{{EINFACH}}", "false" if abhoeren.an() else "true") \
        .replace("{{VD}}", json.dumps(vd, ensure_ascii=False).replace("</", "<\\/")).replace("{{ALLE_ST}}", json.dumps(alle_st, ensure_ascii=False)).replace("{{STANDARD}}", STANDARD) \
        .replace("{{REGELN}}", regeln_js).replace("{{MERKEN}}", json.dumps(sorted(merken_lesen()), ensure_ascii=False).replace("</", "<\\/")).replace("{{VORSCHLAG}}", vorschlag_js).replace("{{AB_ANZAHL}}", str(len(ab) + len(fremd_l))) \
        .replace("{{AB_ZEILEN}}", ab_zeilen or '<tr><td>Noch nichts abgehört oder alles passt – Menü hb → hk (abhören).</td></tr>')


def proben_html():
    """4.0 (P): audio/probe*.txt – je Block (Leerzeile dazwischen) ein ▶; Block mit {ipa: …|Wort} bekommt «✓ nehmen»."""
    aus = []
    for f in sorted(glob.glob(os.path.join(DATEN, "probe*.txt")), key=os.path.getmtime, reverse=True):
        titel, bloecke = "", []
        for b in re.split(r"\n\s*\n", open(f, encoding="utf-8").read()):
            zeilen = [z for z in b.strip().splitlines() if z.strip()]
            if not titel and zeilen and zeilen[0].startswith("#"):
                titel = zeilen[0].lstrip("# ").strip()
            text = " ".join(z.strip() for z in zeilen if not z.lstrip().startswith("#"))
            if text:
                bloecke.append(text)
        if not bloecke:
            continue
        li = []
        for t in bloecke:
            m = re.search(r"\{ipa:\s*([^{}|]+?)\s*\|\s*([^{}]+?)\s*\}", t)
            nehmen = (f' <button class="pr-ok" data-o="{html.escape(m.group(2))}" data-p="{html.escape(m.group(1))}"'
                      f' title="als Regel übernehmen: {html.escape(m.group(2))} = {{ipa: …}} – danach 💾 speichern">✓ nehmen</button>') if m else ""
            li.append(f'<li data-t="{html.escape(t)}"><button class="pr-sp" title="anhören – mit der Aussprache-Liste wie im Kapitel">▶</button>'
                      f'{nehmen} <span>{html.escape(t)}</span></li>')
        aus.append(f'<details><summary><b>{html.escape(os.path.basename(f))}</b> · {len(bloecke)} Varianten'
                   f'{" · " + html.escape(titel) if titel else ""}</summary><ul class="proben">{"".join(li)}</ul></details>')
    return "".join(aus) or "<small>Keine Proben – audio/probe-&lt;name&gt;.txt anlegen (Blöcke mit Leerzeile dazwischen).</small>"


def bauen(server=False, vor=False):
    regeln, deutsch = regeln_lesen()
    kapitel = texte()
    import abhoeren
    if not abhoeren.an():                                  # 4.4 (A, W): einfach – nur die eigenen Stellen aus dem Vorhören, kein Scan
        return seite(kapitel, {}, regeln, deutsch, "", server, vor)
    kand, hinweis = scan(kapitel, regeln, deutsch)
    print(f"Fremdwörter: {len(kand)} Kandidaten in {len(kapitel)} Kapiteln" + (f"  ({hinweis})" if hinweis else ""))
    return seite(kapitel, kand, regeln, deutsch, hinweis, server, vor)


BAK = set()                                                  # 4.4.9 (B): schon gesichert in dieser Sitzung


def speichern(eintraege):
    """Entscheide in die Aussprache-Liste: gleiche Originale ersetzen, neue unter «## KLINGEN FALSCH»."""
    p = aussprache_datei()
    zeilen = open(p, encoding="utf-8").read().splitlines() if os.path.exists(p) else ["## KLINGEN FALSCH", "## KLINGEN GUT"]
    if os.path.exists(p) and p not in BAK:                   # 4.4.9 (B): .bak = Stand vor dieser Hörprüfung (nicht bei jedem Autospeichern)
        shutil.copy(p, p + ".bak")
        BAK.add(p)
    weg = {e["o"].strip().lower() for e in eintraege}
    g = gut_lesen()                                          # 4.1 (L): geänderte Regel = wieder ungeprüft
    if any(x.lower() in weg for x in g):
        gut_setzen([x for x in g if x.lower() in weg], False)
    def original(z):
        m = re.match(r"^\s*#\s*deutsch\s*:\s*(.+?)\s*$", z, re.I) or re.match(r"^ *([^#].*[^ ]) *= *(.*[^ ]) *$", z)
        return m.group(1).lower() if m else None
    zeilen = [z for z in zeilen if original(z) not in weg]
    regel = [e["zeile"] for e in eintraege if not e["zeile"].startswith("#")]
    deutsch = [e["zeile"] for e in eintraege if e["zeile"].startswith("# deutsch")]       # «# löschen:» = nur weg
    i = next((k for k, z in enumerate(zeilen) if z.strip().upper().startswith("## KLINGEN FALSCH")), None)
    if i is None:
        zeilen += ["## KLINGEN FALSCH"]; i = len(zeilen) - 1
    zeilen[i + 1:i + 1] = regel
    if deutsch:
        if "# --- deutsch lassen (Fremdwörter-Scan) ---" not in zeilen:
            zeilen.append("# --- deutsch lassen (Fremdwörter-Scan) ---")
        zeilen += deutsch
    open(p, "w", encoding="utf-8").write("\n".join(zeilen) + "\n")
    return f"{len(regel)} Regel(n) unter «KLINGEN FALSCH», {len(deutsch)}× deutsch lassen → {os.path.basename(p)} (Sicherung .bak)"


import threading
AZURE_SPERRE = threading.Lock()                            # 3.9.29 (K1): Wort und Satz nie gleichzeitig (gleiche Arbeitsdateien)
JOB = {"p": None, "nochmal": False, "fertig": 0.0, "info": ""}   # 3.9.29 (V5): Nach-Vertonen im Hintergrund


def _vertonen_starten(*kuerzel):
    """hoerbuch.py vertonen [Kürzel] im Hintergrund – Ausgabe in audio/vertonen-hintergrund.log (job_stand liest sie)."""
    JOB["nochmal"], JOB["info"] = False, ""
    log = open(os.path.join(DATEN, "vertonen-hintergrund.log"), "w", encoding="utf-8")
    JOB["p"] = subprocess.Popen([sys.executable, os.path.join(DIR, "hoerbuch.py"), "vertonen", *kuerzel], stdin=subprocess.DEVNULL,
                                stdout=log, stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONUNBUFFERED="1"))


def nachvertonen():
    """3.9.29 (V5): nach 💾 die geänderten Kapitel neu vertonen – nur bei F0 (gratis); läuft schon eins: danach nochmals."""
    if konf().get("AZURE_STUFE", "F0").upper() == "S0":
        JOB["info"] = "S0 (bezahlt): neu vertonen im Menü (hb → vp)"
        return
    if JOB["p"] and JOB["p"].poll() is None:
        JOB["nochmal"] = True
        return
    _vertonen_starten()


def kapitel_neu(kap):
    """4.0 (K): ein Kapitel neu sprechen (F0, gratis) – im Hintergrund wie nachvertonen(), die Seite spielt es danach ab."""
    if konf().get("AZURE_STUFE", "F0").upper() == "S0":
        return {"fehler": "S0 (bezahlt): neu sprechen im Menü (hb → vp) – oder zuerst hb → fs auf F0"}
    if JOB["p"] and JOB["p"].poll() is None:
        return {"fehler": "es wird schon vertont – kurz warten, dann nochmals"}
    code = re.sub(r"\D", "", kap.split("_", 1)[0])
    if not code:
        return {"fehler": f"kein Kürzel in «{kap}»"}
    _vertonen_starten(code)
    return {"ok": True}


def job_stand():
    """{"laeuft": bool, "fertig": Zeit, "zeile": letzte Logzeile, "info": …} – startet bei Bedarf den nächsten Lauf."""
    p = JOB["p"]
    if p and p.poll() is not None:
        JOB["p"] = None
        JOB["fertig"] = time.time()
        if p.returncode:
            JOB["info"] = "✖ Vertonen mit Fehler – audio/vertonen-hintergrund.log"
        if JOB["nochmal"]:
            nachvertonen()
    zeile = ""
    try:
        z = [x.strip() for x in open(os.path.join(DATEN, "vertonen-hintergrund.log"), encoding="utf-8", errors="replace")
             .read().replace("\r", "\n").splitlines() if x.strip()]
        zeile = z[-1][:120] if z else ""
    except OSError:
        pass
    return {"laeuft": bool(JOB["p"]), "fertig": JOB["fertig"], "zeile": zeile, "info": JOB["info"]}


def hoeren(o, zeile):
    with AZURE_SPERRE:
        return _hoeren(o, zeile)


def satz(text, extra):
    with AZURE_SPERRE:
        return _satz(text, extra)


def _azure(text, regeln):
    """Text frisch sprechen (probe-azure.py, gleiche Regeln/Pausen wie das Kapitel) → MP3-Bytes. regeln = Zeilen der Aussprache-Liste."""
    pf = lambda n: os.path.join(DATEN, n)
    open(pf("_fremd-regeln.txt"), "w", encoding="utf-8").write("\n".join(regeln) + "\n")
    open(pf("_fremd-hoeren.txt"), "w", encoding="utf-8").write(text + "\n")
    for alt in glob.glob(pf("_fremd-hoeren-*.mp3")):
        os.remove(alt)
    r = subprocess.run([sys.executable, os.path.join(DIR, "probe-azure.py"), "_fremd-hoeren.txt"], cwd=DATEN, capture_output=True,
                       text=True, env=dict(os.environ, PROBE_REGELN="_fremd-regeln.txt", AUDIO_DIR=DATEN))
    mp3 = glob.glob(pf("_fremd-hoeren-*.mp3"))
    daten = open(mp3[0], "rb").read() if mp3 else None
    for f in mp3 + [pf("_fremd-hoeren.txt"), pf("_fremd-regeln.txt")]:
        os.path.exists(f) and os.remove(f)
    if daten is None:
        aus = r.stdout + r.stderr
        raise RuntimeError("Azure-Paket fehlt – im Menü hb → c" if "No module named 'azure" in aus else
                           "Azure-Schlüssel fehlt – hb → az" if "AZURE_SPEECH_KEY fehlt" in aus else aus.strip()[-300:] or "keine MP3")
    return daten


def _hoeren(o, zeile):
    """Nur den Entscheid sprechen (3.9.16 – das Original kennt man vom Anhören), ohne die Aussprache-Liste."""
    m = re.match(r"^ *(.*[^ ]) *= *(.*[^ ]) *$", zeile)
    return _azure(m.group(2) if m else o, [])


def _satz(text, extra):
    """3.9.26 (S1): einen Satz frisch sprechen – mit der Aussprache-Liste und den noch nicht gespeicherten Entscheiden (zuerst, 3.9.29 K2).
    4.0 (V): Zeilenenden bleiben (kurze Pause wie im Kapitel)."""
    teil = lambda z: re.match(r"^ *(.*[^ ]) *= *(.*[^ ]) *$", z)
    p = aussprache_datei()
    basis = open(p, encoding="utf-8").read().splitlines() if os.path.exists(p) else []
    neu_o = {teil(z).group(1).lower() for z in extra if teil(z)}
    zeilen = list(extra) + [z for z in basis if not teil(z) or teil(z).group(1).lower() not in neu_o]
    return _azure("\n".join(" ".join(z.split()) for z in text.splitlines() if z.strip()), zeilen)


def server(vor=False):
    import http.server
    import webbrowser

    import threading
    zustand = {"seite": time.time(), "weg": False}           # 3.9.18 (B1): Tab zu → Server beendet sich

    def weg_pruefen(seit):
        if zustand["seite"] < seit:                          # 3.9.21: keine Seite hat sich seither «da» gemeldet
            zustand["weg"] = True
            threading.Thread(target=srv.shutdown, daemon=True).start()

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def senden(self, body, typ="text/html; charset=utf-8", code=200):
            b = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code); self.send_header("Content-Type", typ)
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            import urllib.parse
            pfad = urllib.parse.unquote(self.path.split("?")[0])
            if pfad == "/":
                zustand["seite"] = time.time()
                return self.senden(bauen(server=True, vor="vor" in self.path.partition("?")[2]))
            if (pfad == "/hilfe.html" or re.fullmatch(r"/fonts/[\w.-]+\.(ttf|otf|woff2?)", pfad)) and ".." not in pfad:   # 4.5.7 (H2): Hilfe aus dem Buchordner
                p = os.path.join(DATEN, "..", pfad[1:])
                if os.path.isfile(p):
                    return self.senden(open(p, "rb").read(), "text/html; charset=utf-8" if pfad.endswith(".html") else "font/" + pfad.rsplit(".", 1)[1])
            if re.fullmatch(r"/mp3-[^/]+/[^/]+\.mp3", pfad) and ".." not in pfad:   # MP3 fürs Mithören, mit Spulen
                p = os.path.join(DATEN, pfad[1:])
                if os.path.isfile(p):
                    daten, von, bis = open(p, "rb").read(), 0, None
                    m = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
                    if m:
                        von = int(m.group(1) or 0); bis = int(m.group(2)) if m.group(2) else len(daten) - 1
                        self.send_response(206)
                        self.send_header("Content-Range", f"bytes {von}-{bis}/{len(daten)}")
                    else:
                        self.send_response(200)
                    teil = daten[von:(bis + 1) if bis is not None else None]
                    self.send_header("Content-Type", "audio/mpeg"); self.send_header("Accept-Ranges", "bytes")
                    self.send_header("Content-Length", str(len(teil))); self.end_headers()
                    return self.wfile.write(teil)
            self.senden("nicht gefunden", "text/plain; charset=utf-8", 404)

        def do_POST(self):
            if self.path == "/ende":                                   # 4.5.5 (E1): ⏹ beenden – Seite hat schon gespeichert
                self.rfile.read(int(self.headers.get("Content-Length", 0)))
                zustand["weg"] = True
                threading.Thread(target=srv.shutdown, daemon=True).start()
                return self.senden("ok", "text/plain")
            if self.path in ("/weg", "/da"):                           # 3.9.18 (B1): Seite geschlossen? · 3.9.21: «da» nach dem Laden
                self.rfile.read(int(self.headers.get("Content-Length", 0)))
                if self.path == "/da":
                    zustand["seite"] = time.time()
                else:
                    threading.Timer(6, weg_pruefen, args=(time.time(),)).start()
                return self.senden("ok", "text/plain")
            daten = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            try:
                if self.path == "/speichern":
                    ok = speichern(daten.get("eintraege", []))   # 3.9.37 (S1): nur speichern – vertont wird im Schlusslauf (hb → 5)
                    return self.senden(json.dumps({"ok": ok}), "application/json")
                if self.path == "/vorhoeren":                          # 4.2 (V)
                    return self.senden(json.dumps(vor_schreiben(daten)), "application/json")
                if self.path == "/ipa":                                # 4.4.4 (V1): Vorschlag von espeak-ng
                    return self.senden(json.dumps({"ipa": ipa_vorschlag(daten.get("o", ""))}, ensure_ascii=False), "application/json")
                if self.path == "/gut":                                # 4.1 (L)
                    return self.senden(json.dumps(gut_setzen(daten.get("o", []), bool(daten.get("ok")))), "application/json")
                if self.path == "/merken":                             # 4.1 (M)
                    return self.senden(json.dumps(merken_setzen(daten.get("k", ""), bool(daten.get("ok")))), "application/json")
                if self.path == "/geprueft":                           # 4.1 (A)
                    return self.senden(json.dumps(geprueft_setzen(daten.get("kap", ""), bool(daten.get("ok")))), "application/json")
                if self.path == "/kapitel":                            # 4.0 (K)
                    return self.senden(json.dumps(kapitel_neu(daten.get("kap", ""))), "application/json")
                if self.path == "/stand":                              # 3.9.29 (V5)
                    return self.senden(json.dumps(job_stand()), "application/json")
                if self.path == "/passt":                          # 3.9.9: Abhör-Stelle passt
                    import abhoeren
                    return self.senden(json.dumps({"ok": abhoeren.passt(daten["k"])}), "application/json")
                if self.path == "/hoeren":
                    return self.senden(hoeren(daten["o"], daten["zeile"]), "audio/mpeg")
                if self.path == "/satz":                                # 3.9.26 (S1)
                    return self.senden(satz(daten["text"], daten.get("extra", [])), "audio/mpeg")
            except Exception as e:                                     # Meldung zur Seite, Server läuft weiter
                return self.senden(json.dumps({"fehler": str(e)}), "application/json", 500)
            self.senden("nicht gefunden", "text/plain; charset=utf-8", 404)

    class Srv(http.server.ThreadingHTTPServer):                  # 4.5.13: Windows erlaubt sonst einen zweiten Server auf
        allow_reuse_address = os.name != "nt"                    # demselben Port (SO_REUSEADDR) – die alte bliebe unbemerkt

    try:
        srv = Srv(("127.0.0.1", PORT), H)
    except OSError:                                              # 4.1 (A): alte Hörprüfung läuft noch (Tab offen, anderes Fenster)
        try:
            ja = input("Es läuft schon eine Hörprüfung (alter Stand?). Alte beenden und neu starten? [J/n]: ").strip().lower() not in ("n", "nein", "q")
        except EOFError:
            ja = False
        if not ja:
            sys.exit(f"Hörprüfung läuft schon: http://localhost:{PORT}")
        if os.name == "nt":                                       # Windows: PID aus netstat, beenden mit taskkill
            netz = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True, errors="replace").stdout
            pids = sorted({t[-1] for t in map(str.split, netz.splitlines())     # Zustand sprachunabhängig: Gegenstelle :0
                           if len(t) >= 5 and t[1].endswith(f":{PORT}") and t[2].endswith(":0") and t[-1].isdigit()})
            for p in pids:
                subprocess.run(["taskkill", "/PID", p, "/F"], capture_output=True)
            pids = pids or ["-"]                                  # kein fuser-Versuch
        else:
            pids = subprocess.run(["lsof", "-ti", f"tcp:{PORT}"], capture_output=True, text=True).stdout.split() if shutil.which("lsof") else []
        for p in (pids if os.name != "nt" else []):
            try:
                os.kill(int(p), 15)
            except (ValueError, OSError):
                pass
        if not pids and shutil.which("fuser"):                    # Linux ohne lsof
            subprocess.run(["fuser", "-k", f"{PORT}/tcp"], capture_output=True)
        for _ in range(20):                                       # bis zu 4 s warten, bis der Port frei ist
            time.sleep(0.2)
            try:
                srv = Srv(("127.0.0.1", PORT), H)
                break
            except OSError:
                continue
        else:
            sys.exit(f"Port {PORT} bleibt belegt – im anderen Fenster Ctrl+C"
                     + ("" if os.name == "nt" else f" oder: lsof -ti tcp:{PORT} | xargs kill"))
        print("✓ alte Hörprüfung beendet")
    url = f"http://localhost:{PORT}" + ("/?vor" if vor else "")
    print(f"{'Vorhören' if vor else 'Hörprüfung'}: {url}   (beenden: Tab schliessen oder Ctrl+C)")
    if os.environ.get("BROWSER") != "true":
        webbrowser.open(url)
    try:
        srv.serve_forever()
        if zustand["weg"]:
            print("Hörprüfung beendet (Seite geschlossen).")
    except KeyboardInterrupt:
        print("\nHörprüfung beendet.")
    try:                                                         # 3.9.29 (V5): Nach-Vertonen fertig laufen lassen
        while job_stand()["laeuft"]:
            print("Warte, bis das Neu-Vertonen fertig ist … (audio/vertonen-hintergrund.log)", flush=True)
            JOB["p"].wait()
    except KeyboardInterrupt:
        if JOB["p"]:
            JOB["p"].terminate()
    return 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["server"]:
        return server("vor" in a[1:])
    ziel = os.path.join(DATEN, "fremdwoerter.html")
    open(ziel, "w", encoding="utf-8").write(bauen(server=False))
    print(f"Prüfseite: {os.path.relpath(ziel)}   (mit Speichern und ▶ hören: sh hb.sh fremd server · Menü hb → hu)")
    if "--nicht-oeffnen" not in a:
        import hoerbuch
        hoerbuch.oeffnen(ziel)                                  # xdg-open / open / Windows
    return 0


SEITE = r"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Hörprüfung – Hörbuch</title>
<style>
:root{--gold:#b98b2e;--bg:#fafaf7;--fg:#222;--line:#d0d0c8;--box:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--fg:#e8e8e8;--line:#444;--box:#2a2a2d}}
body{margin:0;padding:62px 16px 220px;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,system-ui,sans-serif;max-width:1000px}
h1{color:var(--gold);font-size:20px;margin:0 0 4px} h2{font-size:16px;margin:22px 0 6px;color:var(--gold)} h3{font-size:14px;margin:18px 0 4px;opacity:.7}
small,.hinweis{opacity:.75;font-size:13px} .hinweis{color:#c0392b}
table{border-collapse:collapse;width:100%} td{padding:3px 6px;border-bottom:1px solid var(--line);font-size:14px}
button{font:inherit;font-size:13px;padding:3px 8px;margin:1px;border:1px solid var(--line);border-radius:6px;background:var(--box);color:var(--fg);cursor:pointer}
button.an{background:var(--gold);color:#fff;border-color:var(--gold)}
.w{cursor:pointer;border-radius:3px} .w:hover{outline:1px dashed var(--gold)}
.r{border-bottom:2px dotted #888}   /* 4.0 (D2): «deutsch lassen» = normal, ohne Markierung */
.entschieden{outline:2px solid var(--gold);outline-offset:1px}
{{FARBEN}}
#pop .anz{opacity:.7} mark.ab.weg:not(.aus){background:#2e7d3218!important;border-bottom:2px solid #2e7d32!important}   /* 3.9.37 (P) */
#pop.zu .pop-inhalt{display:none} #pop .pop-zu::after{content:'▾'} #pop.zu .pop-zu::after{content:'▸'}   /* 4.1: offen ▾ · zu ▸ */ #pop.zu .pop-kopf{margin-bottom:-8px;border-bottom:none} #pop.leer #pop-kn{display:none}
#pop #zahl{font-size:13px;margin-right:6px} #pop #sp{background:var(--gold);color:#fff;border-color:var(--gold);font-weight:bold}
#pop #meldung{display:block;font-size:12px;margin-top:4px;opacity:.85} #pop .wort{cursor:pointer} #pop .wort:hover{color:var(--gold)}
#pop .vers{padding:2px 7px}#pop .vers-n{color:#888;margin:0 2px}   /* 4.5 (V2): ‹ 2/4 › Fassungen */
#pop button[data-a="okt"],#pop .neu-hoeren{font-weight:bold;background:#2e7d321f;border-color:#2e7d32;color:#2e7d32}   /* 4.1 (G): grün = neuer Ton */
#pop{position:fixed;top:90px;right:20px;z-index:9;width:380px;max-width:calc(100vw - 24px);max-height:calc(100vh - 100px);overflow:auto;box-sizing:border-box;
 background:var(--box);border:1px solid var(--line);border-radius:8px;box-shadow:0 4px 14px #0003;padding:8px}   /* 4.1 (S): Station, immer offen */
#pop b{display:block;margin-bottom:4px}
#pop .pop-kopf{display:flex;align-items:center;gap:6px;cursor:move;margin:-8px -8px 6px;padding:6px 8px;border-bottom:1px solid var(--line);border-radius:8px 8px 0 0;background:#9991;user-select:none}
#pop .pop-kopf b{margin:0;flex:1} #pop .pop-zu{border:none;background:none;font-size:26px;line-height:1;padding:0 6px;opacity:.7} #pop .pop-zu:hover{opacity:1}
#pop .pop-z{display:flex;flex-wrap:wrap;align-items:center;gap:2px;margin-top:6px} #pop .pop-z .rechts{margin-left:auto}
#pop .pop-gross button{font-size:14px;padding:5px 12px;font-weight:bold} #pop .pop-unten{border-top:1px solid var(--line);padding-top:8px;margin-top:10px;gap:6px} #pop .pop-unten .rechts{flex:1} #pop .pop-unten button{font-size:13px} #pop .pop-unten .weiter,#pop .pop-unten .satz{font-size:14px;padding:5px 12px;font-weight:bold} #pop .pop-unten .satz{background:var(--gold);color:#fff;border-color:var(--gold)} #pop .pop-unten #st-kap.ok{background:#2e7d32;color:#fff;border-color:#2e7d32} #pop .pop-unten button:empty{display:none}
.ipa-hilfe{flex-basis:100%;font-size:13px} .ipa-hilfe div{margin:3px 0} .ipa-hilfe button{font-size:13px;padding:1px 6px} .ipa-hilfe button i{font-style:normal;font-size:10px;opacity:.65} .ipa-hilfe .iv{display:flex;flex-wrap:wrap;align-items:center;gap:2px;margin:2px 0} .ipa-hilfe .iv b{font-weight:normal;opacity:.8;min-width:64px} .ipa-hilfe .iv u{color:var(--gold);font-weight:bold}   /* 4.1: weiter weg vom Bearbeiten */
#pop #mit{flex:1;display:flex;align-items:center;gap:6px;min-width:0} #pop #mit audio{width:100%;height:30px;min-width:0}
#pop #hoert{font-size:13px;font-weight:bold;cursor:help} #pop #mit{border-radius:22px;padding:2px 8px 2px 2px} #pop #mit.alt{background:#c0392b26} #pop #mit.neu{background:#2e7d3226}
#mit.alt audio::-webkit-media-controls-panel{background-color:#f4d3cf} #mit.neu audio::-webkit-media-controls-panel{background-color:#d3ecd4}   /* 4.1 (F): Chrome/Brave/Vivaldi färben auch den Balken */
#leiste{position:fixed;left:0;right:0;bottom:0;background:var(--box);border-top:3px solid var(--gold);padding:8px 16px;box-shadow:0 -4px 12px #0003}
#leiste pre{margin:4px 0;max-height:70px;overflow:auto;font-size:12px}
tr.korr{background:#2e7d3212} .ab-korr{color:#2e7d32;font-weight:bold} .alt-ton{color:#b0302a;font-size:12px;font-weight:normal}
#oben{position:fixed;left:0;right:0;top:0;z-index:10;background:var(--box);border-bottom:3px solid var(--gold);padding:6px 16px;box-shadow:0 4px 12px #0002;font-size:14px}
#oben b{color:var(--gold);margin-right:8px} #oben button.f{border-color:var(--ab,var(--gold))} #oben button.f.aus{opacity:.35;text-decoration:line-through}
#oben button.s.an{background:var(--gold);color:#fff} #oben button.s.leer{display:none} #oben .s .z{font-weight:bold}
.mal{font-weight:bold;color:var(--gold);margin-left:6px} #ab tr.dupl{display:none!important}
#oben .f .z{font-weight:bold;color:var(--ab,var(--gold))} #ab tr.weg{display:none} mark.ab.aus,mark.ab.weg{background:none;border-bottom:none}
mark.ab.ziel{outline:3px solid var(--ab);outline-offset:2px} #pop .stelle{display:block;margin:2px 0 4px;color:var(--ab)} #pop .pop-zeile{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:2px 0} #pop button.klein{font-size:12px;padding:1px 7px} #rg li[data-gut]{opacity:.5} #rg li[data-gut] code{text-decoration:line-through #2e7d32} .rg-gut{font-size:12px;margin-left:6px} #rg li[data-gut] .rg-gut{color:#2e7d32} .rg-wahl{margin-right:6px} .w.merk{background:#8e44ad2e;border-bottom:3px solid #8e44ad;border-radius:3px} .w.merk::before{content:'⚑';font-size:10px;color:#8e44ad;vertical-align:super} #pop .merk-kn.an,.buch h3[data-merk] .kap-merk{background:#8e44ad;color:#fff;border-color:#8e44ad} button.kap-merk{font-size:12px;margin-left:6px;vertical-align:1px} #pop .alle-ok{background:#2e7d321f;border-color:#2e7d32;color:#2e7d32;font-weight:bold}
#kap-liste{margin:8px 0} #kap-sprung{max-height:60vh;overflow:auto;columns:2;column-gap:24px;font-size:13px;padding:6px 0;border-top:1px solid var(--line)} #wo{cursor:pointer} #kap-inhalt{columns:2;column-gap:24px;font-size:13px} .kz{display:flex;gap:8px;align-items:center;break-inside:avoid;padding:1px 0} .kz a{flex:1;color:inherit} .kz span{color:#b0302a;font-size:12px} .kz.ok a{color:#2e7d32} .kz button{font-size:11px;padding:0 6px} .kz.ok button{background:#2e7d32;color:#fff;border-color:#2e7d32} #pop .teile button.teil{font-size:13px} #pop .teile button.teil i{font-style:normal;font-size:11px;color:var(--gold);font-weight:bold} #pop .teile button.gewaehlt{outline:2px solid var(--gold);background:#b98b2e22} #pop .teile small{opacity:.7} .pop-feld .ok.offen{background:var(--gold);color:#fff;border-color:var(--gold);font-weight:bold} .pop-feld .ok:not(.offen){opacity:.55} .pop-feld input.offen{outline:2px solid var(--gold)} .pop-feld{display:flex;flex-wrap:wrap;gap:4px;align-items:center} .pop-feld input{flex:1;min-width:180px;padding:4px 6px;font-size:15px} .pop-feld small{flex-basis:100%;opacity:.7}
#sp.offen{background:var(--gold);color:#fff;border-color:var(--gold);font-weight:bold} #zahl.offen{color:#b0302a;font-weight:bold} #zahl.gut{color:#2e7d32;font-weight:bold}
#hoert.alt{color:#b0302a;font-weight:bold} #hoert.neu{color:#2e7d32;font-weight:bold}
#leiste audio{height:30px;vertical-align:middle;width:min(420px,60vw)} #hoert{font-size:13px;opacity:.8}
.w[data-e="p"],.w[data-e="i"]{background:#b98b2e44;border-bottom:3px solid var(--gold)}
.w[data-e="l"]{text-decoration:line-through #c0392b 2px} .w[data-e="es-MX"]{background:#c0392b55;border-bottom:3px solid #c0392b} .b-de{border-color:#777;color:#555}
.w.gespeichert{outline:2px solid #2e7d32;outline-offset:1px;border-radius:3px}   /* 3.9.33 (G2): gespeichert, wartet auf Ton */
.w.entschieden{outline:2px solid #e67e22;outline-offset:1px;border-radius:3px}  /* 3.9.33 (O): noch nicht gespeichert */
.lg-o,.lg-g{outline:2px solid #e67e22;outline-offset:1px;border-radius:3px;padding:0 2px} .lg-g{outline-color:#2e7d32}
#ab tr.e-offen td:first-child{box-shadow:inset 4px 0 0 #e67e22}
.jetzt{outline:2px solid var(--gold);outline-offset:1px;font-weight:600}
button.play{font-size:12px;margin-left:8px;vertical-align:1px} button.kap-ok{font-size:12px;margin-left:6px;vertical-align:1px} .buch h3[data-ok] .kap-ok{background:#2e7d32;color:#fff;border-color:#2e7d32} #pop-weiter button{font-size:12px;padding:2px 7px;border-color:var(--ab,var(--line))} #pop-weiter b{font-size:12px;margin:0 4px 0 0;display:inline} #ab tr[data-nr]{cursor:pointer} #ab tr[data-nr]:hover td{background:#9991} #ab tr.aktiv td{background:#b98b2e22} #ab button.an,#pop button.an{background:var(--gold);color:#fff} .proben{list-style:none;padding-left:0} .proben li{margin:3px 0} .proben li.gewaehlt span{outline:2px solid #e67e22;outline-offset:1px;border-radius:3px} .pr-ok{font-size:12px} details{margin:4px 0} button.neu-sp{font-size:12px;margin-left:6px;vertical-align:1px}
#rg{list-style:none;padding-left:0} #rg li{margin:2px 0} #rg .rg{cursor:pointer} #rg .rg:hover code{color:var(--gold)}
#rg li.e-offen code{outline:2px solid #e67e22;outline-offset:1px;border-radius:3px} .rg-sp{font-size:12px;margin-left:6px}
.rg-sp.leer{opacity:.4} #rg-such{margin:6px 0;padding:4px 8px;width:min(320px,80vw)} .w.rg-ziel{outline:3px solid var(--gold);outline-offset:2px}
.buch p{margin:0 0 6px} mark.ab{background:#e67e2244;border-bottom:2px solid #e67e22;color:inherit;border-radius:3px}
.ab-anders{--ab:#d63031} .ab-fehlt{--ab:#8e44ad} .ab-unsicher{--ab:#e67e22} .ab-pause{--ab:#0984e3} .ab-fremd{--ab:#8d6e63}
mark.ab[class*="ab-"]{background:color-mix(in srgb,var(--ab) 25%,transparent);border-bottom:3px solid var(--ab)}
.ab-art{color:var(--ab);font-weight:600;white-space:nowrap} .ab-tipp{opacity:.7}
button.ab-play{font-size:12px;white-space:nowrap} #ab td{vertical-align:top}
#wo{display:none;margin-top:3px;font-size:12px;color:#888;align-items:center;gap:10px} #wo b{color:var(--gold);margin:0}   /* 3.9.37 (K1) */
#wo .bal{width:140px;height:5px;background:var(--line);border-radius:3px;overflow:hidden} #wo .bal i{display:block;height:100%;background:var(--gold)}
#wo #wo-ok{font-size:12px;padding:1px 8px} #wo #wo-ok.ok{background:#2e7d32;color:#fff;border-color:#2e7d32} .kz.akt{background:#b98b2e22;box-shadow:inset 3px 0 var(--gold);font-weight:bold} #wo .rechts{margin-left:auto;display:flex;align-items:center;gap:8px} .buch h3 .kn{font-size:11px;background:#9994;border-radius:4px;padding:1px 6px;margin-right:8px}
/* 4.2 (F): Gestaltung wie im Buch – Kapitel grösser, Titel, fett, kursiv */
.buch h3{font-size:16px;opacity:.85;margin:30px 0 6px;padding-top:8px;border-top:1px solid var(--line)} .buch p{font-size:16px;line-height:1.75}
.w.t1{font-size:1.35em;font-weight:700;color:var(--gold)} .w.fb{font-weight:700} .w.fi{font-style:italic}
/* 4.2 (V): im Vorhören als schlecht markierte Sätze */
.w.vs1{background:#e67e2233;box-shadow:inset 0 -3px #e67e22} .w.vs2{background:#c0392b33;box-shadow:inset 0 -3px #c0392b}
.w.vs-a::before{content:'⚠';font-size:11px;color:#c0392b;vertical-align:super;margin-right:1px}
body.vor{max-width:820px;margin:0 auto;padding-top:110px} body.vor>:not(#oben):not(.buch):not(script):not(#vpop){display:none!important}
body.vor #oben>:not(#vbar):not(#wo):not(#kap-sprung):not(#teile):not(#v-fertig){display:none} body.vor #wo-ok,body.vor #wo-fort{display:none!important}
body.vor mark.ab{background:none!important;border-bottom:none!important;outline:none!important} body.vor .buch h3 button,body.vor .buch h3 small{display:none}
body.vor .w.gh{opacity:.55} body.vor .buch p{font-size:18px}
#vbar{display:flex;flex-wrap:wrap;align-items:center;gap:6px} #vbar b{margin:0 4px 0 0} #vbar #mit{display:flex!important;align-items:center;gap:6px;flex:1;min-width:220px;max-width:360px}
#vbar #mit audio{height:30px;width:100%} #vbar button{font-size:14px;padding:4px 10px} #vbar .v1{border-color:#e67e22;color:#e67e22;font-weight:bold} #vbar .v2{border-color:#c0392b;color:#c0392b;font-weight:bold}
#vbar .v1.an{background:#e67e22;color:#fff} #vbar .v2.an{background:#c0392b;color:#fff} #vbar .tempo button{font-size:12px;padding:2px 7px} #v-stand{font-size:13px;opacity:.85} #vbar small{flex-basis:100%;opacity:.7}
#v-meld{font-size:13px;color:var(--gold);font-weight:bold}
#v-fertig{margin:6px 0 2px;padding:6px 10px;border-radius:6px;background:#2e7d321f;border:1px solid #2e7d32;color:#2e7d32;font-size:14px} #v-fertig button{margin-left:8px;background:#2e7d32;color:#fff;border-color:#2e7d32;font-weight:bold}   /* 4.5.24 (V5) */
/* 4.3 (N): Teile-Leiste */ #teile{display:flex;flex-wrap:wrap;gap:3px;margin-top:4px} #teile .tl{font-weight:bold;min-width:34px;padding:2px 6px;color:#fff;border:none;font-size:13px}
#teile .ro{background:#c0392b} #teile .or{background:#e67e22} #teile .gr{background:#2e7d32}
/* 4.4 (K1): hellgrün = gehört, ·Zahl = deine offenen Stellen · grau gestrichelt = noch nicht ganz gehört */
#teile .hg{background:#8bc34a} #teile .gy{background:none;color:var(--fg);border:2px dashed #999} #teile .tl.ug{border:2px dashed rgba(0,0,0,.5)}
body.einfach #wo-ok,body.einfach #st-kap,body.einfach .merk-kn,body.einfach .buch h3 .kap-merk,body.einfach .buch h3 .kap-ok,body.einfach .buch h3 .alt-ton,
body.einfach .filt,body.einfach #ab,body.einfach .l-kopf,body.einfach .hinweis,body.einfach #kap-liste,body.einfach #weiter-wahl,body.einfach #st-bis{display:none!important} #teile .tl.akt{box-shadow:0 0 0 2px var(--fg)}
/* 4.3 (H): Hinweis in der Station */ .vs-hinweis{margin:2px 0 4px;padding:2px 6px;border-radius:4px;font-size:12px} .vs-hinweis.vs1{background:#e67e2226} .vs-hinweis{display:block!important} .ipa-warn{font-size:12px;color:#c0392b;flex-basis:100%} .pop-feld input.falsch{border-color:#c0392b;background:#c0392b14}
body.einfach #pop-wort .pop-zeile button.klein{display:none} #st-fest{display:inline-flex;gap:4px;flex-wrap:wrap} #st-fest button[disabled]{opacity:.35;cursor:default}
.aus-z select{font:inherit;font-size:13px;padding:1px 4px;border-radius:6px;border:1px solid var(--line);background:var(--box);color:var(--fg);font-weight:bold;max-width:110px}
/* 4.4.6: Station kompakt (einfach) – Reihenfolge: Wort/Regel · Werkzeuge · Feld · Player · Meldung · feste Leiste; Grösse ziehbar */
body.einfach #pop{resize:both;overflow:auto;min-width:330px;min-height:220px}
body.einfach #pop .pop-inhalt{display:flex;flex-direction:column}
body.einfach #pop .pop-inhalt>#pop-wort{order:1} body.einfach #pop .pop-inhalt>.pop-gross{order:2} body.einfach #pop .pop-inhalt>.pop-feld{order:3}
body.einfach #pop .pop-inhalt>#pop-spieler{order:4} body.einfach #pop .pop-inhalt>.pop-unten{order:9}
body.einfach #pop-wort{order:1;display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:12px}
body.einfach #pop-wort .pop-zeile{margin:0} body.einfach #pop-wort .vs-hinweis{display:inline-block!important;margin:0}
body.einfach #pop .pop-gross{order:2} body.einfach #pop .pop-feld{order:3} body.einfach #pop #pop-spieler{order:4}
body.einfach #pop #pop-weiter{order:5} body.einfach #pop #pop-kn{order:6} body.einfach #pop #st-zahl{order:7;font-size:12px}
body.einfach #pop #st-meldung{order:8;font-size:12px} body.einfach #pop .pop-unten{order:9}
body.einfach .pop-feld>small,body.einfach .tipp-chrome{display:none!important} body.einfach #pop .pop-inhalt>*{order:8} body.einfach .pop-feld input{flex:1;min-width:120px}
body.einfach .ipa-warn button,body.einfach .ipa-vorschlag button{font-size:12px;padding:1px 6px}
body.einfach #pop .pop-inhalt>.pop-gross{order:1!important} body.einfach #pop .pop-inhalt>#pop-spieler{order:2!important} body.einfach #pop .pop-inhalt>#pop-wort{order:3!important}   /* 4.5.1: hören → einstellen */
body.einfach #pop .pop-inhalt>.pop-feld{order:4!important} body.einfach #pop .pop-inhalt>#pop-kn{order:5!important} body.einfach #pop #pop-spieler .satz{display:none}
body.einfach #pop-ok{display:block;width:100%} body.einfach #pop-ok .reihe{display:flex;flex-wrap:wrap;align-items:center;gap:4px}   /* 4.5.2 (Z1, Z5) */
body.einfach #pop-ok .einst{display:flex;align-items:center;gap:6px;margin-top:6px;font-size:14px} body.einfach #pop-ok .einst:empty{display:none}
body.einfach #pop-ok .einst button,body.einfach #pop-ok .einst input{font-weight:normal}
body.einfach #pop-ok:has(.pop-feld) .reihe button[data-a="p"]{background:var(--gold);color:#fff;border-color:var(--gold)} body.einfach #pop-wort .vs-hinweis{flex-basis:100%}
body.einfach #pop .pop-inhalt>#pop-wort{border-top:1px solid var(--line);padding-top:6px;margin-top:6px}
.feld-tipp{display:none} #hilfe-link{font-size:12px;color:#888;text-decoration:none;border:1px solid var(--line);border-radius:10px;padding:1px 7px;margin:0 6px} #hilfe-link:hover{color:var(--gold)}   /* 4.5.7 (H2) */ #juhui{position:absolute;right:16px;top:6px;text-align:right} #juhui small{display:block;font-size:11px;color:#888}   /* 4.5.5 */
#juhui .juhui{background:#2e7d32;color:#fff;border-color:#2e7d32;font-weight:bold;font-size:14px;padding:4px 12px} .ende{max-width:560px;margin:15vh auto;text-align:center;font-size:16px} body.beendet>*:not(.ende){display:none!important}
body.einfach #pop .beenden{margin-left:auto} body.einfach #pop .beenden~.zurueck{margin-left:4px} #pop .beenden{color:#888} #pop .pause-auf{border:none;background:none;padding:0 2px;font-size:11px;color:var(--gold);cursor:pointer}   /* 4.5.4 */
.pausen{flex-basis:100%;display:flex;flex-wrap:wrap;align-items:center;gap:3px} .pausen>small{color:#888;margin-right:2px} .pausen button{font-size:13px;padding:1px 6px} .pausen button i{font-style:normal;font-size:10px;opacity:.65}
body.einfach #pop.zu .pop-kopf b .wort{cursor:pointer} body.einfach #pop.zu .pop-inhalt{display:none} body.einfach #pop.zu{min-height:0;height:auto!important;resize:none;overflow:hidden} .pausen[hidden]{display:none}   /* 4.5.4: zu war im einfachen Modus wirkungslos */ .ipa-wort{border-top:1px dotted var(--line);margin-top:3px;padding-top:2px} .ipa-wort>small{font-weight:bold}   /* 4.5.3 */
.tastatur{flex-basis:100%;border:1px solid var(--line);border-radius:6px;padding:4px 6px;margin-top:4px} .tastatur .tg{display:flex;flex-wrap:wrap;align-items:center;gap:2px;margin:2px 0}
.tastatur .tg>small{min-width:72px;color:#888} .tastatur button{font-size:13px;padding:1px 6px} .tastatur button i{font-style:normal;font-size:10px;opacity:.65} .tastatur .t-kurz{display:block;color:#888;font-size:11px;margin-top:2px}
#pop .tast-kn.an{background:var(--gold);color:#fff;border-color:var(--gold)}   /* 4.5.2 (F1–F6): Feld in der Zeile, ohne Beschriftung und OK */
body.einfach #pop .einst .pop-feld{flex:1;display:flex;flex-wrap:wrap;align-items:center;gap:4px;margin:0;min-width:0}
body.einfach #pop .einst .pop-feld>b,body.einfach #pop .einst .pop-feld .ok{display:none!important} body.einfach #pop .einst .pop-feld{order:0!important}
body.einfach .einst .pop-feld .feld-tipp{display:block;flex-basis:100%;font-size:11px;font-style:normal;color:#888}
body.einfach .einst .pop-feld .ipa-hilfe,body.einfach .einst .pop-feld .ipa-warn,body.einfach .einst .pop-feld .ipa-vorschlag{flex-basis:100%} body.einfach #pop-ok .einst{flex-wrap:wrap;align-items:flex-start}
body.einfach #pop .pop-unten{flex-wrap:wrap;gap:4px 3px} body.einfach #st-fest{flex-basis:100%;flex-wrap:nowrap}
#pop .zurueck{display:none} body.einfach #pop .zurueck{display:inline-block;margin-left:auto;font-size:14px;padding:4px 10px} body.einfach #pop .pop-unten button{font-size:12px;padding:3px 7px;white-space:nowrap} body.einfach #pop .pop-unten .weiter{font-size:14px;padding:4px 10px}
.ipa-vorschlag{font-size:12px;flex-basis:100%} .ipa-vorschlag button{font-size:13px}
.az-fehler{background:#c0392b1f;color:#c0392b;font-weight:bold;font-size:13px;padding:3px 6px;border-radius:4px;margin:2px 0} .vs-hinweis b{display:inline!important} .vs-hinweis.vs2{background:#c0392b26}
#pop button.tipp{box-shadow:0 0 0 2px #e67e22;font-weight:bold}
/* 4.3 (W): Hinweis-Fenster im Vorhören */
#vpop{display:none;position:absolute;z-index:12;background:var(--box);border:1px solid var(--line);border-radius:8px;box-shadow:0 4px 14px #0003;padding:6px 8px;font-size:13px;width:390px}
#vpop .vp-k{display:flex;align-items:center;gap:6px;margin-bottom:4px} #vpop .vp-k b{flex:1;color:var(--gold)} #vpop .vp-x{border:none;background:none;font-size:16px}
#vpop .vp-z{display:flex;flex-wrap:wrap;gap:4px;margin:4px 0} #vpop button{font-size:13px;padding:3px 8px} #vpop .vp-art.an{background:var(--gold);color:#fff;border-color:var(--gold)}
#vpop .v1{border-color:#e67e22;color:#e67e22;font-weight:bold} #vpop .v2{border-color:#c0392b;color:#c0392b;font-weight:bold} .w.vp-ziel{outline:2px solid var(--gold);outline-offset:1px}
.w.vs-a[data-va="a"]::before{content:'⚠A'} .w.vs-a[data-va="b"]::before{content:'⚠B'} .w.vs-a[data-va="p"]::before{content:'⚠P'} .w.vs-a[data-va="f"]::before{content:'⚠F'}
/* 4.2 (P): Station kompakter und breiter – passt ohne Scrollen */
#pop{width:425px;font-size:13px;line-height:1.4;padding:6px 8px} #pop button{font-size:12px;padding:2px 7px} #pop .pop-gross button{font-size:13px;padding:3px 10px}
#pop .pop-z{margin-top:4px} #pop #mit audio{height:28px} #pop .pop-unten{padding-top:6px;margin-top:6px}
#pop .satz{background:var(--gold);color:#fff;border-color:var(--gold);font-weight:bold;font-size:13px;padding:3px 10px} #pop .vs-ok{background:#2e7d321f;border-color:#2e7d32;color:#2e7d32;font-weight:bold}
.ipa-hilfe{font-size:12px} .ipa-hilfe button{font-size:12px;padding:0 5px} .ipa-hilfe .iv{margin:1px 0} .ipa-hilfe div{margin:2px 0} .ipa-hilfe .iv b{min-width:56px}
.pop-feld input{font-size:14px;padding:3px 6px;min-width:150px} .pop-feld small{font-size:11px} #pop .pop-feld .feld-sp{font-size:14px;padding:2px 10px;background:#2e7d321f;border-color:#2e7d32;color:#2e7d32;font-weight:bold}
#weiter-wahl{font:inherit;font-size:12px;padding:2px 4px;border-radius:6px;border:1px solid var(--line);background:var(--box);color:var(--fg);cursor:pointer}
</style></head><body>
<div id="oben"><span id="juhui"></span><b>Hörprüfung</b> <a id="hilfe-link" href="/hilfe.html#Hörbuch-Die-Station" target="_blank" title="Hilfe zu dieser Seite (neuer Tab)">? Hilfe</a> <span id="offen"></span> <span class="filt">·
<button class="f ab-anders" data-f="anders">anders <span class="z"></span></button><button class="f ab-fehlt" data-f="fehlt">fehlt <span class="z"></span></button><button class="f ab-unsicher" data-f="unsicher">unsicher <span class="z"></span></button><button class="f ab-pause" data-f="pause">Pause <span class="z"></span></button><button class="f ab-fremd" data-f="fremd">fremd <span class="z"></span></button><button class="f" data-f="korr" style="--ab:#2e7d32">✎ korrigiert <span class="z"></span></button>
· <button class="s b-fr" data-s="fr">fr <span class="z"></span></button><button class="s b-en" data-s="en">en <span class="z"></span></button><button class="s b-es" data-s="es">es <span class="z"></span></button><button class="s b-it" data-s="it">it <span class="z"></span></button>
· <button onclick="document.getElementById('ab').scrollIntoView({behavior:'smooth'})">↑ Liste</button></span><button onclick="naechste()" title="nächste sichtbare Stelle im Text, spielt ab">↓ nächste Stelle</button><button onclick="kapSprung()" title="zu einem Kapitel springen (Taste k)">☰ Kapitel</button><button onclick="oben(document.getElementById('rg-such'))" title="zur Aussprache-Liste">☰ Wortliste</button>
<div id="teile" title="Teile des Buchs · Klick = hin"></div><div id="wo"></div><div id="kap-sprung" style="display:none"></div>
<small title="Tastatur" id="tasten">Klick auf ein Wort = ab hier bis Satzende · ␣ Pause/weiter · s Satz nochmals · → weiter · ↵ passt · e ✎ · n Satz · b bis hier passt · K Kapitel passt</small></div>
<h1>Hörprüfung</h1>
<small>Entscheide kommen in <b>{{DATEI}}</b> unter «KLINGEN FALSCH» – danach anhören mit <b>hb → hw</b>, die guten nach «KLINGEN GUT» schieben.
Legende: {{LEGENDE}} · <span class="w r">schon geregelt</span></small>
<div class="hinweis">{{HINWEIS}}</div>
<details id="kap-liste"><summary><b>Kapitel-Übersicht</b> – unwichtige Kapitel schnell abhaken</summary><div id="kap-inhalt"></div></details>
<h2 class="l-kopf">Liste ({{AB_ANZAHL}})</h2>
<small class="l-kopf"><span class="ab-art ab-anders">anders</span> · <span class="ab-art ab-fehlt">fehlt</span> · <span class="ab-art ab-unsicher">unsicher</span> · <span class="ab-art ab-pause">Pause?</span> · <span class="ab-art ab-fremd">fremd</span> (Fremdwort-Scan) · <span class="lg-o">orange</span> = noch speichern · <span class="lg-g">grün</span> = gespeichert, kommt beim Schlusslauf (hb → 5) in den Ton – im Text gleich gefärbt · ▶ springt hin · ✓ passt = kommt nicht wieder · Liste: audio/hoerpruefung.md · Player: <b style="color:#b0302a">alt</b> = Kapitel-Ton ohne neue Korrekturen, <b style="color:#2e7d32">neu</b> = frisch mit Korrektur</small>
<table id="ab">{{AB_ZEILEN}}</table>
<h2>Im Text – jedes Wort anklickbar, mehrere Wörter: mit der Maus markieren</h2>
<div class="buch">{{BUCH}}</div>
<h2>Schon in der Aussprache-Liste</h2>
<small>Klick auf einen Eintrag = anhören + bearbeiten · ×N = zur Stelle im Text · ✓ gut = abhaken (bleibt in der Liste und wirkt weiter)</small><br>
<input id="rg-such" placeholder="suchen …" autocomplete="off"> <label><input type="checkbox" id="rg-offen"> nur ungeprüfte</label>
<button id="rg-alle-gut" title="alle angekreuzten als gut abhaken">✓ ausgewählte gut</button> <span id="rg-zahl"></span><ul id="rg">{{BESTEHEND}}</ul>
<h2>Proben</h2>
<small>audio/probe-*.txt · ▶ = anhören wie im Kapitel · ✓ nehmen = als Regel übernehmen, dann 💾 speichern · Auswahl: im Text sichtbar, kommt beim Schlusslauf in den Ton</small>
{{PROBEN}}
<div id="pop" class="leer"><div class="pop-kopf" title="ziehen = verschieben · Klick = auf/zu · Doppelklick = zurück an den Standardplatz"><b id="pop-titel">Wort anklicken</b><button class="pop-zu" title="einklappen / aufklappen (Esc / q)"></button></div>
<div class="pop-inhalt"><div id="pop-wort"><small>Wort im Text anklicken – oder → weiter</small></div>
<div class="pop-z" id="pop-spieler"><span id="st-mit"></span></div>
<div class="pop-z pop-gross"><span id="pop-ok"></span></div>
<div class="pop-z" id="pop-weiter"></div>
<div id="pop-kn"></div><div class="pop-z" id="st-zahl"></div><span id="st-meldung"></span>
<div class="pop-z pop-unten"><button id="st-bis" onclick="bisHierPasst()" title="alle offenen Stellen dieses Kapitels bis zum gehörten Satz auf passt (Taste b)"></button><button id="st-kap" onclick="stKapPasst()" title="Taste K (gross)"></button><span id="st-fest"></span>
<span class="rechts"></span><button class="beenden" onclick="beenden()" title="speichern und Hörprüfung beenden – weiter im Menü">⏹ beenden</button><button class="zurueck" onclick="vsZurueck()" title="zurück zur letzten Stelle (←)">← zurück</button><button class="weiter" onclick="naechste()" title="nächste Stelle (→)">→ weiter</button><button class="satz" onclick="naechsterSatz()" title="nächsten Satz abspielen (Taste n)">⏭ Satz</button></div></div></div>
<div id="leiste"><span id="zahl">Noch nichts entschieden.</span>
<button onclick="kopieren()">📋 kopieren</button><button id="sp" onclick="speichern()" style="display:none">💾 in Aussprache-Liste übernehmen</button>
<span id="meldung"></span><pre id="zeilen"></pre>
<div id="mit" style="display:none"><audio id="spieler" controls preload="none"></audio> <span id="hoert"></span></div></div>
<script>
const EINFACH={{EINFACH}}&&!{{VOR}};if(EINFACH){document.body.classList.add('einfach');document.getElementById('tasten').textContent='→ weiter · ↵ gut, fertig · ␣ Pause · s Satz nochmals · e ✎ · , . Fassungen · Klick auf ein Wort = ab hier'}   // 4.4 (A): nur eigene Stellen aus dem Vorhören
const VOR={{VOR}},VD={{VD}},ALLE_ST={{ALLE_ST}},VART={a:'Aussprache',b:'Betonung',p:'Pause',f:'Fremdsprache'};   // 4.2 (V): Vorhören (Schritt 3) · Daten audio/vorhoeren.json
const PAUSEN={{PAUSEN}};   // 4.5.4 (P2): AZURE_TRENNPAUSE · AZURE_EXTRAPAUSE
const STD='{{STANDARD}}',SERVER={{SERVER}},REGELN={{REGELN}},VORSCHLAG={{VORSCHLAG}},ent={},MERK=new Set({{MERKEN}});if(!SERVER){const hl=document.getElementById('hilfe-link');if(hl)hl.remove()}   // 4.5.7 (H2): ohne Server keine Hilfe-Seite
function zeile(o,a,p){return a==='d'?'# deutsch: '+o:a==='l'?'# löschen: '+o:a==='p'?o+' = '+p:a==='i'?o+' = {ipa: '+p+'|'+o+'}':o+' = {'+a+': '+o+'}'}   // 3.9.37 (L): i = Lautschrift
// 4.4.5 (U6): Auswahl «Aussprache: [de ▾]» – zeigt, was gilt (Entscheid, sonst gespeicherte Regel)
const AUS_N={d:STD,fr:'fr',en:'en','es-MX':'es-MX',it:'it',i:'IPA',p:'✎ eigene'};
function ausJetzt(o){const e=ent[o];if(e)return e.a==='p'?(/^\{ipa:/.test(e.p)?'i':(e.p.match(/^\{(fr|en|es-MX|it):/)||[])[1]||'p'):(e.a in AUS_N?e.a:'d');
 const z=(REGELN[o]||'').split(' = ').slice(1).join(' = ').trim();if(!z)return 'd';if(/^\{ipa:/.test(z))return 'i';return (z.match(/^\{(fr|en|es-MX|it):/)||[])[1]||'p'}
function ausWahl(o){const j=ausJetzt(o);return '<span class="aus-z"><select class="aus-wahl" title="Aussprache: wie soll das Wort gesprochen werden? (de = normal)">'
 +Object.entries(AUS_N).filter(([k])=>k!==STD||k==='d').map(([k,n])=>'<option value="'+k+'"'+(k===j?' selected':'')+'>'+esc(n)+'</option>').join('')+'</select></span>'}
document.addEventListener('change',e=>{const s=e.target.closest('.aus-wahl');if(!s||!pop.dataset.o)return;const v=s.value;s.blur();setzen(pop.dataset.o,v)});
function sprachKn(){return `<button class="b-de" data-a="d" title="Standard (${STD}) – so lassen, nicht mehr vorschlagen">${STD}</button>`   // 4.0 (S T)
 +[['fr','fr'],['en','en'],['es-MX','es'],['it','it']].filter(([l])=>l!==STD).map(([l,c])=>`<button class="b-${c}" data-a="${l}" title="${l==='es-MX'?'spanisch (Lateinamerika)':l}">${l}</button>`).join('')}
function selberKn(){return '<button data-a="i" title="Lautschrift (IPA): Laut für Laut, z. B. la ˈbambɛlɛ">IPA</button>'}   // 4.1 (Z): 🗑 und ↶ stehen jetzt bei Regel bzw. Entscheid
async function setzen(o,a){if(teil!==null&&pop.dataset.o===o&&teile(o).length>1&&'d fr en es-MX it'.split(' ').includes(a)){teilSetzen(o,a);return}
 const f=pop.querySelector('.pop-feld');
 if(f&&f.dataset.o===o&&f.dataset.a==='p'&&'d fr en es-MX it'.split(' ').includes(a)){const i=f.querySelector('input');   // 4.1: ✎ offen + Sprache = eigener Text IN dieser Sprache
  const innen=i.value.trim().replace(/^\{[a-z]{2}(?:-[A-Z]{2})?:\s*(.*?)\s*\}$/,'$1')||o;i.value=a==='d'?innen:'{'+a+': '+innen+'}';f.querySelector('.ok').click();return}   // de = Sprache wieder weg
 if(a!=='p'&&a!=='i'&&f&&f.dataset.o===o)f.remove();   // 4.1: anderer Entscheid (↶, 🗑, Sprache ohne Feld) schliesst das Feld   // 4.1: anderer Entscheid (Sprache, ↶, 🗑) schliesst das Feld – kein veralteter Text
 if(a==='x'&&!ent[o]&&o in VORHER){const v=VORHER[o];ent[o]=v?{a:'p',p:v.split(' = ').slice(1).join(' = ')}:{a:'l'};a='zurück'}   // 4.4.9 (A): gespeicherte Änderung zurück
 else if(a==='x'){delete ent[o]}else if(a==='p'){const alt=(REGELN[o]||'').split(' = ').slice(1).join(' = ');   // 4.0 (F): Textfeld im Popup statt prompt()
 const spr_=ent[o]&&'fr en es-MX it'.split(' ').includes(ent[o].a);   // 4.1: Sprache gewählt → ✎ beginnt mit {en: Wort}
 feld(o,a,ent[o]&&ent[o].a==='p'?ent[o].p:spr_?'{'+ent[o].a+': '+o+'}':alt||VORSCHLAG[o]||o);return}else if(a==='i'){const m=(REGELN[o]||'').match(/\{ipa:\s*([^|}]+)/);   // 3.9.37 (L): Lautschrift
 feld(o,a,ent[o]&&ent[o].a==='i'?ent[o].p:m?m[1].trim():o.toLowerCase());return}else ent[o]={a};zeigen();
 if(pop.dataset.o===o&&popArgs)oeffnen(...popArgs);if(SERVER&&'p i fr en es es-MX it'.split(' ').includes(a)){const w=wortFuer(o);w?satzHoeren(w):hoeren(o)}}   // 3.9.29 (V2)
function naechsterSatz(){let w=letztesWort||(akt&&(akt.querySelector('.w')||akt));const alle=[...document.querySelectorAll('.buch .w')];   // 4.1 (S)
 let n=null;if(w){const b=satzBereich(w);n=b&&b.n;if(!n){const i=alle.indexOf((b&&b.a)||w);const p=w.closest('p');n=alle.slice(i+1).find(x=>x.closest('p')!==p)||null}}
 else n=alle[0];if(!n)return;letztesWort=n;const r=n.getBoundingClientRect();if(r.top<120||r.bottom>innerHeight-60)n.scrollIntoView({block:'center',behavior:'smooth'});
 gescrollt=Date.now()+9000;satzSpielen(n)}
let teil=null;   // 4.1: gewähltes Wort in einem Ausdruck («Trance Healing») – Sprache nur dafür
const teile=o=>o.trim().split(/\s+/);
function teilSprachen(o){const ws=teile(o),e=ent[o],L='fr en es-MX it'.split(' ');
 let t=e&&e.a==='p'?e.p:e&&L.includes(e.a)?'{'+e.a+': '+o+'}':e&&e.a==='d'?o:(REGELN[o]||'').split(' = ').slice(1).join(' = ')||o;
 const f=pop.querySelector('.pop-feld');if(f&&f.dataset.o===o&&f.dataset.a==='p')t=f.querySelector('input').value.trim()||t;
 const out=[],re=/\{([a-z]{2}(?:-[A-Z]{2})?):\s*([^{}]+?)\s*\}|([^\s{}]+)/g;let m;
 while((m=re.exec(t)))if(m[3])out.push([null,m[3]]);else m[2].split(/\s+/).forEach(x=>out.push([m[1],x]));
 return out.length===ws.length?out:ws.map(x=>[null,x])}
function teilText(arr){const g=[];arr.forEach(([l,x])=>{if(g.length&&g[g.length-1][0]===l)g[g.length-1][1]+=' '+x;else g.push([l,x])});
 return g.map(([l,x])=>l?'{'+l+': '+x+'}':x).join(' ')}
function teilSetzen(o,a){const arr=teilSprachen(o);arr[teil][0]=a==='d'?null:a;const p=teilText(arr);
 const f=pop.querySelector('.pop-feld');if(f&&f.dataset.o===o&&f.dataset.a==='p'){f.querySelector('input').value=p;f.querySelector('.ok').click();return}
 if(p===o)ent[o]={a:'d'};else ent[o]={a:'p',p};zeigen();oeffnen(...popArgs);
 if(SERVER){const w=wortFuer(o);w?satzHoeren(w):hoeren(o)}}
function neuHoeren(){const o=pop.dataset.o,w=(letztesWort&&o&&o.toLowerCase().includes(letztesWort.textContent.toLowerCase())&&letztesWort)||wortFuer(o);w?satzHoeren(w):hoeren(o)}   // 4.1 (G): grüner Ton
function feld(o,a,wert){   // 4.0 (F) · 4.1 (F W): Eingabe in der Station – ↵ = übernehmen + Satz hören, ⇧↵ = nur das Wort, Feld bleibt offen · Esc = fertig
 if(pop.dataset.o!==o)oeffnen(o);pop.classList.remove('zu');
 const alt=pop.querySelector('.pop-feld');if(alt)alt.remove();const d=document.createElement('div');d.className='pop-z pop-feld';
 d.dataset.o=o;d.dataset.a=a;d.dataset.start=wert;   // 4.1 (B)
 d.innerHTML='<b>'+(a==='i'?'IPA ':'✎ ')+esc(o)+':</b><input autocomplete="off" spellcheck="false">'   // 4.2 (P): ▶ direkt beim Feld
  +(SERVER?'<button class="feld-sp" title="so anhören – genau, was im Feld steht (nur das Wort, ⇧↵)">▶</button>':'')+(a==='i'?'<button class="tast-kn" title="alle Laute mit Beispielwort – Klick setzt den Laut beim Cursor ein">⌨ alle Laute</button>':'')+'<button class="ok">OK</button><small>'
  +(a==='i'?'ˈ Betonung · ə dumpf · ɛ offen · æ ä · ʃ sch · ç ich · x ach · ː lang':'z. B. Scha-le · Pause: Wort. [pause] Wort · Ausruf: {hoch: Huch!} · Sprache: en/fr … klicken')
  +' · ▶ anhören · ↵ OK = übernehmen + Satz · Esc fertig</small><i class="feld-tipp">↵ = übernehmen + Satz hören · ▶ = nur so anhören · Esc = zu'+(a==='p'?' · <button class="pause-auf">▸ Pause</button>':'')+'</i>'+(a==='p'?'<div class="pausen" hidden>'+pausenKn()+'</div>':'')+(a==='i'?'<div class="ipa-hilfe"></div><div class="tastatur" hidden>'+tastatur()+'</div>':'');
 document.getElementById('pop-wort').after(d);if(EINFACH&&SERVER)feldInZeile(d);const i=d.querySelector('input');i.value=wert;i.focus();i.select();
 if(a==='i'){const hd=d.querySelector('.ipa-hilfe'),neu=()=>{hd.innerHTML=ipaHilfe(ipaBereinigen(ipaLive(i.value,'i'),'i'))};neu();i.addEventListener('input',neu);   // 4.1 (I)
  const tk=d.querySelector('.tastatur'),tb=d.querySelector('.tast-kn');let ta=false;try{ta=localStorage.getItem('hp-tast')==='1'}catch(e){}   // 4.5.3 (B)
  tk.hidden=!ta;tb.classList.toggle('an',ta);tb.onclick=()=>{tk.hidden=!tk.hidden;tb.classList.toggle('an',!tk.hidden);try{localStorage.setItem('hp-tast',tk.hidden?'0':'1')}catch(e){}i.focus()};
  tk.addEventListener('mousedown',e=>e.preventDefault());tk.addEventListener('click',e=>{const b=e.target.closest('button[data-l]');if(!b)return;
   i.setRangeText(b.dataset.l,i.selectionStart,i.selectionEnd,'end');i.dispatchEvent(new Event('input'));i.focus()});
  hd.addEventListener('click',e=>{const b=e.target.closest('button[data-v]');if(!b)return;i.value=b.dataset.v;i.dispatchEvent(new Event('input'));i.focus();
   if(SERVER&&!ipaFalsch(i.value,a).length)hoeren(o,zeile(o,a,i.value.trim()))})}   // 4.2 (P): Klick = gleich so anhören
 const gespeichert=a==='p'?(REGELN[o]||'').split(' = ').slice(1).join(' = '):(((REGELN[o]||'').match(/\{ipa:\s*([^|}]+)/)||[])[1]||'').trim();   // 4.1: Text der gespeicherten Regel
 const pa=d.querySelector('.pausen'),pk=d.querySelector('.pause-auf');if(pa){let auf=false;try{auf=localStorage.getItem('hp-pause')==='1'}catch(e){}   // 4.5.4 (P1, P3)
  const zeig=z=>{pa.hidden=!z;pk.textContent=(z?'▾':'▸')+' Pause';try{localStorage.setItem('hp-pause',z?'1':'0')}catch(e){}};zeig(auf);pk.onclick=()=>{zeig(pa.hidden);i.focus()};
  pa.addEventListener('mousedown',e=>e.preventDefault());pa.addEventListener('click',e=>{const b=e.target.closest('button[data-p]');if(!b)return;
   i.setRangeText(b.dataset.p,i.selectionStart,i.selectionEnd,'end');const c=i.selectionStart,v=i.value,n=v.slice(0,c).replace(/ {2,}/g,' ').replace(/ ([,.])/g,'$1').length;
   i.value=v.replace(/ {2,}/g,' ').replace(/ ([,.])/g,'$1');i.setSelectionRange(n,n);i.dispatchEvent(new Event('input'));i.focus()})}
 const ok=d.querySelector('.ok'),stand=()=>{const neu=i.value.trim()!==(ent[o]&&ent[o].a===a?ent[o].p:ent[o]?'\u0000':gespeichert||'\u0000');   // 4.1 (K): OK gold = Neues zum Übernehmen · grau ✓ = schon übernommen
  ok.classList.toggle('offen',neu);ok.textContent=neu?'↵ OK':'✓';ok.title=neu?'übernehmen und Satz hören (↵)':'schon übernommen – nochmals hören (↵)';i.classList.toggle('offen',neu)};
 const warn=document.createElement('div');warn.className='ipa-warn';d.appendChild(warn);   // 4.4.2 (I1, I2)
 const pruefen=()=>{const v=ipaLive(i.value,a);if(v!==i.value){const c=i.selectionStart;i.value=v;i.setSelectionRange(c,c)}
  const f=ipaFalsch(i.value,a);i.classList.toggle('falsch',!!f.length);
  warn.innerHTML=f.length?'⚠ kein gültiges IPA: «'+esc(f.join(' '))+'» – Azure spricht das nicht. <button class="klein ipa-weg">✓ bereinigen</button>'
   +(a==='p'?' <button class="klein ipa-ohne">ohne IPA: '+esc(o)+'</button>':'')+' <button class="klein ipa-zurueck">↶ zurück zu '+esc(AUS_N[ausJetzt(o)])+'</button>':'';return !f.length};
 warn.addEventListener('click',e=>{if(e.target.closest('.ipa-zurueck')){d.remove();if(popArgs)oeffnen(...popArgs);return}   // 4.4.5 (U5): nie gefangen
  if(e.target.closest('.ipa-weg'))i.value=ipaBereinigen(i.value,a);else if(e.target.closest('.ipa-ohne'))i.value=o;else return;pruefen();stand();i.focus()});
 i.addEventListener('input',()=>{pruefen();stand()});pruefen();stand();
 if(a==='i'&&SERVER)fetch('/ipa',{method:'POST',body:JSON.stringify({o})}).then(r=>r.json()).then(j=>{if(!j.ipa||!d.isConnected||j.ipa===i.value.trim())return;   // 4.4.4 (V1)
  if(i.value.trim()===ipaLive(o.toLowerCase(),'i').trim()&&!REGELN[o]&&!ent[o]){i.value=j.ipa;i.dispatchEvent(new Event('input'));i.select();return}
  const v=document.createElement('div');v.className='ipa-vorschlag';v.innerHTML='Vorschlag: <button class="klein">'+esc(j.ipa)+'</button>';d.appendChild(v);
  v.querySelector('button').onclick=()=>{i.value=j.ipa;i.dispatchEvent(new Event('input'));i.focus();if(SERVER)hoeren(o,zeile(o,a,j.ipa))}}).catch(()=>{});
 const nimm=nurWort=>{const p=i.value.trim();if(!p)return;if(!pruefen()){i.focus();return}if(p===gespeichert)delete ent[o];else ent[o]={a,p};zeigen();if(popArgs&&pop.dataset.o===o)oeffnen(...popArgs);   // gleich wie gespeichert = kein neuer Entscheid, nur hören · Feld bleibt (liegt neben pop-wort)
  stand();if(SERVER){const w=!nurWort&&wortFuer(o);w?satzHoeren(w):hoeren(o)}i.focus()};
 i.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'){e.preventDefault();nimm(e.shiftKey)}else if(e.key==='Escape'){e.preventDefault();d.remove()}});
 ok.onclick=()=>nimm(false);const fs=d.querySelector('.feld-sp');if(fs)fs.onclick=()=>{const p=i.value.trim();if(p&&pruefen())hoeren(o,zeile(o,a,p));i.focus()}}
// 4.4.2 (I1, I2): Lautschrift prüfen – gleiche Regeln wie textvor.ipa_sauber / IPA_OK
const IPA_OK=/^[a-zæçðøħŋœɐɑɒɓɔɕɖɗɘəɚɛɜɞɟɠɡɢɣɤɥɦɧɨɪɫɬɭɮɯɰɱɲɳɴɵɶɸɹɺɻɼɽɾʀʁʂʃʄʈʉʊʋʌʍʎʏʐʑʒʔʕʘʙʛʜʝʞʟʡʢʤʧθχβˈˌːˑ\u0329\u032f\u0303\u0361\u0306‿. ]$/;
const ipaTeil=(v,a,fn)=>a==='i'?fn(v):v.replace(/(\{ipa:\s*)([^|}]*)/g,(m,k,x)=>k+fn(x));
const KURZ={N:'ŋ',S:'ʃ',C:'ç',X:'x',R:'ʁ',E:'ə',I:'ɪ',O:'ɔ',U:'ʊ',A:'ɐ'};   // 4.5.3 (D): Grossbuchstabe = Laut
const ipaLive=(v,a)=>ipaTeil(v,a,x=>x.replace(/[NSCXREIOUA]/g,c=>KURZ[c]).replace(/-/g,' ').toLowerCase().replace(/:/g,'ː').replace(/'/g,'ˈ').replace(/,/g,'ˌ').replace(/ː{2,}/g,'ː').replace(/ˈ{2,}/g,'ˈ').replace(/ä/g,'ɛ').replace(/ö/g,'ø').replace(/ü/g,'y').replace(/Ä/g,'ɛ').replace(/Ö/g,'ø').replace(/Ü/g,'y'));   // 4.4.5 (U4): Umlaute   // 4.4.3 (I4): doppelt = einmal
function ipaFalsch(v,a){const f=new Set();ipaTeil(v,a,x=>{[...x.trim()].forEach(c=>{if(!IPA_OK.test(c))f.add(c)});return x});return [...f]}
const ipaBereinigen=(v,a)=>ipaTeil(v,a,x=>[...x.toLowerCase()].filter(c=>IPA_OK.test(c)).join(''));
function azFehler(o,t){const pw=document.getElementById('pop-wort');if(!pw||pop.dataset.o!==o)return;const alt=pw.querySelector('.az-fehler');if(alt)alt.remove();   // 4.4.2 (I3)
 pw.insertAdjacentHTML('afterbegin','<div class="az-fehler">✖ '+(/fehlt/.test(t)?esc(t.slice(0,90)):'Azure kann das nicht sprechen'+(/ipa|phoneme/i.test(t)?' – Lautschrift prüfen':''))
  +(ent[o]?' <button class="klein" data-a="x" title="eigene Änderung zurücknehmen – wie vorher">↶ wie vorher</button>':'')
  +(REGELN[o]?' <button class="klein" data-a="l" title="Regel löschen – das Wort wird normal gesprochen (wirkt nach dem Speichern)">🗑 normales Wort</button>':'')+'</div>')}
// 4.1 (I): IPA-Hilfe zum Wort – Betonung zum Anklicken, Laute pro Vokal
const IPA_G=[['a','aː','æ','ɐ'],['e','eː','ɛ','ə'],['i','iː','ɪ'],['o','oː','ɔ'],['u','uː','ʊ'],['ɛ','ɛː','æ'],['ø','øː','œ'],['y','yː','ʏ']],IPA_V=/[aeiouyæɛəɪɔʊœʏɐø]ː?/g;
const IPA_T={a:'kurz',aː:'lang',æ:'wie ä',ɐ:'dunkles a',e:'geschlossen',eː:'lang',ɛ:'offen',ə:'dumpf',i:'kurz',iː:'lang',ɪ:'offen',o:'kurz',oː:'lang',ɔ:'offen',u:'kurz',uː:'lang',ʊ:'offen',ɛː:'lang',ø:'ö',øː:'ö lang',œ:'ö offen',y:'ü',yː:'ü lang',ʏ:'ü offen'};
const IPA_K=[['ŋ','ng'],['ʃ'],['ç','x'],['ʁ','r','ɐ'],['ts','z']],IPA_KB={sch:['sch','ʃ'],ch:['ch','ç','x']};   // 4.5.3 (I3): Mitlaute tauschen
const IPA_KT={ŋ:'wie Ding',ng:'n + g',ʃ:'wie Schule',sch:'Buchstaben',ç:'wie ich',x:'wie ach',ch:'Buchstaben',ʁ:'wie rot',r:'gerollt',ɐ:'wie Vater',ts:'wie Zeit',z:'wie Sonne'};
function ipaHilfe(v){v=v.trim().toLowerCase().replace(/ä/g,'ɛ').replace(/ö/g,'ø').replace(/ü/g,'y');if(!v)return '';
 const ws=v.split(/\s+/);if(ws.length===1)return ipaHilfe1(v,'','');   // 4.5.3 (I4): mehrere Wörter = Hilfe pro Wort
 return ws.map((w,k)=>{const h=ipaHilfe1(w,ws.slice(0,k).join(' ')+(k?' ':''),(k<ws.length-1?' ':'')+ws.slice(k+1).join(' '));
  return h?'<div class="ipa-wort"><small>'+esc(w)+'</small>'+h+'</div>':''}).join('')}
function ipaHilfe1(v,vor,nach){const ohne=v.replace(/ˈ/g,''),vs=[...ohne.matchAll(IPA_V)];if(!vs.length)return '';
 const kn=x=>esc(x),dv=x=>kn(vor+x+nach),bt=vs.map((m,k)=>{let p=m.index;if(k&&p>0&&!/[aeiouyæɛəɪɔʊœʏɐøː]/.test(ohne[p-1]))p--;if(!k)p=0;const t=ohne.slice(0,p)+'ˈ'+ohne.slice(p);
  return '<button data-v="'+dv(t)+'"'+(t===v?' class="an"':'')+'>'+kn(t)+'</button>'}).slice(0,4).join('');
 const zeile_=(m,g,T)=>'<span class="iv"><b>'+kn(v.slice(0,m.index))+'<u>'+kn(m[0])+'</u>'+kn(v.slice(m.index+m[0].length))+'</b> '+g.map(x=>'<button data-v="'+dv(v.slice(0,m.index)+x+v.slice(m.index+m[0].length))+'"'+(x===m[0]?' class="an"':'')+' title="'+(T[x]||'')+'">'+kn(x)+' <i>'+(T[x]||'')+'</i></button>').join('')+'</span>';
 const ls=[...v.matchAll(IPA_V)].map(m=>zeile_(m,IPA_G.find(g=>g.includes(m[0]))||IPA_G.find(g=>g.includes(m[0][0]))||[m[0]],IPA_T));
 const ks=[...v.matchAll(/sch|ch|ng|ŋ|ʃ|ç|x|ʁ|r|ts|z/g)].map(m=>zeile_(m,IPA_KB[m[0]]||IPA_K.find(g=>g.includes(m[0])),IPA_KT));
 let auf=false;try{auf=localStorage.getItem('hp-laute')==='1'}catch(e){}   // 4.4.6: Laute einklappbar (spart Platz)
 return '<div><small>Betonung:</small> '+bt+'</div><details class="laute"'+(auf?' open':'')+' ontoggle="try{localStorage.setItem(\'hp-laute\',this.open?\'1\':\'0\')}catch(e){}"><summary><small>Laute tauschen ('+(ls.length+ks.length)+')</small></summary>'+ls.join('')+ks.join('')+'</details>'}
// 4.5.3 (B): ⌨ alle Laute – erweitert, wenn die Hilfe zum Wort nicht reicht; Klick setzt den Laut beim Cursor ein
const TASTEN=[['Zeichen',[['ˈ','Betonung'],['ˌ','Neben­betonung'],['ː','lang'],[' ','Wortgrenze']]],
 ['Mitlaute',[['ŋ','Ding'],['ʃ','Schule'],['ʒ','Garage'],['ç','ich'],['x','ach'],['ʁ','rot'],['r','gerollt'],['ts','Zeit'],['pf','Pfau'],['tʃ','Matsch'],['v','Wald'],['z','Sonne'],['j','ja'],['ʔ','Ver-ein']]],
 ['Selbstlaute',[['iː','Biene'],['ɪ','Bild'],['eː','See'],['ɛ','Bett'],['ɛː','Käse'],['ə','Liebe'],['ɐ','Vater'],['aː','Tal'],['a','Hand'],['oː','Boot'],['ɔ','Sonne'],['uː','Hut'],['ʊ','Bund'],['yː','Tüte'],['ʏ','Hütte'],['øː','Höhle'],['œ','Hölle']]],
 ['Doppellaute',[['aɪ̯','Ei'],['aʊ̯','Haus'],['ɔʏ̯','neu']]]];
const msS=v=>{const m=String(v).match(/^([\d.]+)\s*(ms|s)?$/);if(!m)return v;const x=m[2]==='s'?+m[1]:+m[1]/1000;return String(Math.round(x*10)/10).replace('.',',')+' s'};
function pausenKn(){return '<small>Pause:</small>'+[[', ','≈ 0,2 s','Komma'],PAUSEN.t?[' · ',msS(PAUSEN.t),'Punkt in der Mitte (AZURE_TRENNPAUSE)']:null,['. ','≈ 0,5 s','Satzende'],[' [pause 1s] ','1 s','[pause 1s] – Zahl änderbar'],[' [pause] ',msS(PAUSEN.x),'[pause] (AZURE_EXTRAPAUSE)']]   // 4.5.4
 .filter(Boolean).map(([z,l,t])=>'<button data-p="'+z+'" title="'+t+'">'+esc(z.trim())+' <i>'+l+'</i></button>').join('')}
function tastatur(){return TASTEN.map(([g,ls])=>'<div class="tg"><small>'+g+'</small>'+ls.map(([l,b])=>'<button data-l="'+l+'" title="'+b+'">'+(l===' '?'␣':esc(l))+' <i>'+b+'</i></button>').join('')+'</div>').join('')
 +'<small class="t-kurz">Tippen: N ŋ · S ʃ · C ç · X x · R ʁ · E ə · I ɪ · O ɔ · U ʊ · A ɐ · - = zwei Wörter</small>'}
function wortFuer(o){const passt=x=>x&&o.toLowerCase().includes(x.textContent.toLowerCase());
 const anfang=w=>{const t=teile(o),ws=w.closest('p')?[...w.closest('p').querySelectorAll('.w')]:[w],i=ws.indexOf(w);   // 4.1: bei «Trance Healing» den Satz ab «Trance»
  for(let k=i;k>=0&&k>=i-t.length;k--)if(ws[k].textContent.toLowerCase()===t[0].toLowerCase())return ws[k];return w};
 if(passt(letztesWort))return anfang(letztesWort);
 const a=akt&&(akt.querySelector('.w')||akt);if(passt(a))return anfang(a);const f=o.split(/\s+/)[0].toLowerCase();
 return [...document.querySelectorAll('.buch .w')].find(x=>x.textContent.toLowerCase()===f)||null}
// 4.5 (V1–V7): ausprobierte Fassungen des Worts – ‹ › bzw. , . blättern, nur solange das Wort in der Station ist
const VERS={o:null,l:[],i:0};
const versJetzt=o=>{const e=ent[o],z=e?zeile(o,e.a,e.p):(REGELN[o]||'');return z.startsWith('#')?'':z};   // '' = normal (ohne Regel)
function versMerken(){const o=pop.dataset.o;if(!o)return;
 if(VERS.o!==o){VERS.o=o;VERS.l=[REGELN[o]||''];VERS.i=0}   // V4: anderes Wort = neue Liste, 1. Fassung = Stand beim Öffnen
 const z=versJetzt(o),e=ent[o],gl=x=>x.toLowerCase()===z.toLowerCase();if(gl(VERS.l[VERS.i]))return;let k=VERS.l.findIndex(gl);
 if(k<0){if(e&&(e.a==='i'||e.a==='p')&&ipaFalsch(e.p,e.a).length)return;   // V6: ungültiges IPA nicht merken
  VERS.l.push(z);if(VERS.l.length>10)VERS.l.splice(1,1);k=VERS.l.length-1}VERS.i=k}   // V7: höchstens 10
function versKn(){versMerken();const n=VERS.l.length;if(n<2)return '';const t=k=>esc(VERS.l[k]||VERS.o+' – normal (ohne Regel)').replace(/"/g,'&quot;');
 return '<button class="vers" data-v="-1" title="vorherige Fassung (Taste ,): '+t((VERS.i+n-1)%n)+'">‹</button><small class="vers-n" title="'+t(VERS.i)+'">'+(VERS.i+1)+'/'+n+'</small>'
  +'<button class="vers" data-v="1" title="nächste Fassung (Taste .): '+t((VERS.i+1)%n)+'">›</button>'}
function versGehe(d){const o=VERS.o,n=VERS.l.length;if(!o||o!==pop.dataset.o||n<2)return;VERS.i=(VERS.i+d+n)%n;const z=VERS.l[VERS.i];   // V3
 const f=pop.querySelector('.pop-feld');if(f)f.remove();
 if(z.toLowerCase()===(REGELN[o]||'').toLowerCase())delete ent[o];else ent[o]=z?{a:'p',p:z.split(' = ').slice(1).join(' = ')}:{a:'l'};
 zeigen();if(popArgs)oeffnen(...popArgs);if(SERVER){const w=wortFuer(o);w?satzHoeren(w):hoeren(o)}
 document.getElementById('meldung').textContent=' Fassung '+(VERS.i+1)+'/'+n+': '+(z||'normal')}
function zeigen(){versMerken();const z=Object.entries(ent).map(([o,e])=>zeile(o,e.a,e.p));document.getElementById('zeilen').textContent=z.join('\n');
 const zl=document.getElementById('zahl'),sp=document.getElementById('sp');   // 3.9.16: Ungespeichertes sichtbar
 zl.textContent=z.length?(SERVER?'● '+z.length+' noch nicht gespeichert':z.length+' entschieden'):'Noch nichts entschieden.';
 zl.className=z.length&&SERVER?'offen':'';sp.style.display=SERVER&&z.length?'':'none';autoPlanen();
 sp.textContent='💾 '+z.length+(z.length===1?' Änderung':' Änderungen')+' speichern';sp.classList.toggle('offen',z.length>0);
 document.querySelectorAll('.w').forEach(s=>{const e=ent[s.dataset.regel||s.textContent];s.classList.toggle('entschieden',!!e);s.dataset.e=e?e.a:''});
 document.querySelectorAll('#ab tr[data-o], li[data-regel]').forEach(tr=>tr.classList.toggle('e-offen',!!ent[tr.dataset.o]));   // 3.9.33 (O)
 if(window.FB)filtern()}   // 4.1 (W): Zähler sofort
function anwenden(o){let t=o;for(const k in REGELN){const i=REGELN[k].indexOf(' = ');if(i<0||k.toLowerCase()===o.toLowerCase())continue;
 const re=new RegExp('(^|[^\\p{L}\\p{N}])'+k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\p{L}\\p{N}])','giu');t=t.replace(re,(m,v)=>v+REGELN[k].slice(i+3))}
 return t===o?o:o+' = '+t}
async function hoeren(o,z0){const e=ent[o],m=document.getElementById('meldung');m.textContent=' ⏳ '+o+' …';
 const z=z0||(e?zeile(o,e.a,e.p):(REGELN[o]||anwenden(o)));   // 4.2 (P): z0 = was gerade im Feld steht   // ohne Entscheid: die bestehende Regel (3.9.17: auch in Wortgruppen)
 try{const r=await fetch('/hoeren',{method:'POST',body:JSON.stringify({o,zeile:z})});
 if(!r.ok){const t=(await r.json()).fehler||r.status;m.textContent=' ✖ '+String(t).slice(0,160);azFehler(o,String(t));return}neuSpielen(await r.blob(),o);m.textContent=' ▶ '+o}catch(x){m.textContent=' ✖ '+fehlerText(x)}}
document.addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;const o=b.closest('[data-o]').dataset.o;
 if(b.dataset.a==='ok'){passt(b.closest('tr'));return}
 if(b.dataset.a==='satz'){satzHoeren(letztesWort);return}
 if(b.dataset.a==='okt'){const tr=document.querySelector('#ab tr[data-nr="'+b.dataset.nr+'"]');if(tr)passt(tr,true);return}
 if(b.dataset.a==='h')hoeren(o);else setzen(o,b.dataset.a)});   // Station zeigt den neuen Stand (setzen → oeffnen)
const pop=document.getElementById('pop');
pop.addEventListener('click',e=>{const vb=e.target.closest('button.vers');if(vb){versGehe(+vb.dataset.v);return}const tb=e.target.closest('button[data-teil]');if(tb){const k=+tb.dataset.teil;teil=teil===k?null:k;oeffnen(...popArgs);return}
 if(Date.now()-popGezogen<300)return;if(e.target.closest('.pop-zu')){pop.classList.toggle('zu');return}   // 4.1 (E): ▁ = ein-/aufklappen
 if(e.target.closest('.wort')&&!pop.classList.contains('zu')){hoeren(pop.dataset.o);return}   // 4.5.4 (Z2): zu → Klick = auf   // 3.9.29 (K1): Wort oben = nur das Wort
 if(e.target.closest('.pop-kopf'))pop.classList.remove('zu')});
let popArgs=null;
let buchText=null;function stellen(o){   // 3.9.37 (N): wie viele Stellen eine Regel trifft
 buchText=buchText||document.querySelector('.buch').textContent;
 const n=(buchText.match(new RegExp('(^|[^\\p{L}\\p{N}])'+o.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\p{L}\\p{N}])','giu'))||[]).length;
 return n>1?'gilt für alle '+n+' Stellen im Buch':n===1?'gilt für 1 Stelle im Buch':'kommt im Buch nicht vor'}
const mit=document.getElementById('mit');   // 4.1 (S L V): eine Station – Player, Stand, 💾 und Meldungen darin, keine Leiste, keine Knöpfe rechts
let popPos=null,popGezogen=0;try{popPos=JSON.parse(localStorage.getItem('hp-pop'))}catch(e){}
if(SERVER){document.getElementById('st-mit').replaceWith(mit);mit.style.display='';document.getElementById('st-zahl').append(document.getElementById('zahl'),document.getElementById('sp'));
 document.getElementById('st-meldung').replaceWith(document.getElementById('meldung'));const zl=document.getElementById('zeilen');zl.hidden=true;pop.appendChild(zl);
 document.getElementById('leiste').remove();document.body.style.paddingBottom='40px';
 document.getElementById('pop-spieler').append(document.querySelector('#pop .pop-unten .satz'))}   // 4.2 (P): ⏭ Satz neben den Player
else document.getElementById('pop-spieler').style.display='none';   // 4.1 (R): ohne Server bleibt die Leiste mit 📋 kopieren
function zu(){pop.classList.add('zu')}
if(EINFACH){try{if(localStorage.getItem('hp-zu')==='1')pop.classList.add('zu')}catch(e){}   // 4.5.4 (Z3): zu/auf merken
 new MutationObserver(()=>{try{localStorage.setItem('hp-zu',pop.classList.contains('zu')?'1':'0')}catch(e){}}).observe(pop,{attributes:true,attributeFilter:['class']})}   // 4.1 (E): einklappen statt schliessen
const obenH=()=>document.getElementById('oben').offsetHeight;   // 4.2 (P): Station nie unter der Kopfzeile, nie höher als das Fenster
function platz(x,y){pop.style.right='auto';pop.style.left=Math.max(0,Math.min(x,innerWidth-pop.offsetWidth-8))+'px';pop.style.top=Math.max(obenH()+6,Math.min(y,innerHeight-40))+'px';popHoehe()}
function popHoehe(){if(!popPos)pop.style.top=(obenH()+8)+'px';pop.style.maxHeight=Math.max(200,innerHeight-pop.getBoundingClientRect().top-10)+'px'}
if(popPos)platz(popPos.x,popPos.y);else popHoehe();addEventListener('resize',()=>popPos?platz(popPos.x,popPos.y):popHoehe());
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function oeffnen(o,nr){setTimeout(stUnten,0);setTimeout(()=>popPos?platz(popPos.x,popPos.y):popHoehe(),0);const f0=pop.querySelector('.pop-feld');if(f0&&f0.dataset.o!==o){const v=f0.querySelector('input').value.trim();   // 4.1 (M): Feld wandert nicht mit –
  f0.remove();if(v&&v!==f0.dataset.start){ent[f0.dataset.o]={a:f0.dataset.a,p:v};zeigen()}}                                         // Ungetipptes nicht verlieren: als Entscheid übernehmen
 if(pop.dataset.o!==o)teil=null;
 popArgs=[o,nr];if(nr){try{localStorage.setItem('hp-wo',nr)}catch(e){}}   // 4.1 (S)
 pop.dataset.o=o;pop.classList.remove('leer');if(!EINFACH)pop.classList.remove('zu');   // 4.5.4 (Z1)const tr=nr&&document.querySelector('#ab tr[data-nr="'+nr+'"]');
 document.getElementById('pop-titel').innerHTML=SERVER?'<span class="wort" title="nur das Wort hören (mit Korrektur)">'+(EINFACH?'':'▶ ')+esc(o)+'</span>':esc(o);   // 4.5.1 (P1)
 if(EINFACH&&SERVER){station(o,nr);return}
 document.getElementById('pop-ok').innerHTML=(SERVER?'<button class="neu-hoeren" onclick="neuHoeren()" title="so klingt es nach dem Schlusslauf: Satz frisch gesprochen mit allen Korrekturen (Taste s)">▶ neu</button><button class="neu-hoeren" onclick="hoeren(pop.dataset.o)" title="nur das Wort bzw. den Ausdruck neu hören (⇧↵)">▶ Wort</button>':'')
  +'<button data-a="p" title="eigene Aussprache schreiben (Taste e)">✎</button>'+versKn()   // 4.1 (O): ✎ oben zwischen neu und passt
  +(SERVER?'<button class="merk-kn'+(letztesWort&&letztesWort.classList.contains('merk')?' an':'')+'" onclick="merken()" title="⚑ merken: muss ich noch machen · nochmals = erledigt">⚑</button>':'')
  +(tr&&SERVER?'<button data-a="okt" data-nr="'+nr+'" title="der neue Ton passt – Stelle erledigt, weiter zur nächsten (↵)">✓ passt</button>':'')
  +(SERVER&&!EINFACH&&letztesWort&&/\bvs[12]\b/.test(letztesWort.className)?'<button class="vs-ok" onclick="vsGut()" title="klingt jetzt gut – fertig: Markierung weg (alle Stellen dieses Wortes), Regel als gut abgehakt, weiter (↵)">✓ gut, fertig</button>':'');
 const tl=teile(o).length>1?teilSprachen(o):null;
 document.getElementById('pop-kn').innerHTML=(tl?'<div class="pop-z teile"><small>Teil:</small>'+tl.map(([l,x],k)=>'<button class="teil'+(teil===k?' gewaehlt':'')+'" data-teil="'+k+'" title="nur diesem Wort eine Sprache geben – nochmals klicken = wieder alle">'+esc(x)+(l?' <i>'+l+'</i>':'')+'</button>').join('')+'<small>'+(teil===null?'nichts gewählt = Sprache für alles':'Sprache gilt nur für dieses Wort')+'</small></div>':'')
  +(EINFACH&&!tl?'':'<div class="pop-z">'+sprachKn()+selberKn()+'</div>');   // 4.4.5 (U6): einfach = Auswahl oben statt Knopfreihe
 pop.querySelectorAll('button[data-a]').forEach(b=>b.classList.toggle('an',tl&&teil!==null?(tl[teil][0]||'d')===b.dataset.a:!!ent[o]&&(ent[o].a===b.dataset.a||(ent[o].a==='p'&&ent[o].p.startsWith('{'+b.dataset.a+':')))));
 document.querySelectorAll('#ab tr.aktiv').forEach(x=>x.classList.remove('aktiv'));const tz=tr&&((gruppe[tr.dataset.g]||[tr])[0]);if(tz)tz.classList.add('aktiv');   // 4.1 (H): Zeile der Stelle
 document.getElementById('pop-wort').innerHTML=(EINFACH&&SERVER&&teile(o).length===1?ausWahl(o):'')+(tr?'<small class="stelle ab-'+tr.dataset.art+'">'+nr+'. '+tr.children[3].firstChild.textContent.replace(/</g,'&lt;')+'</small>':'')+(ent[o]?'<div class="pop-zeile"><small style="color:var(--gold)">→ '+zeile(o,ent[o].a,ent[o].p).replace(/</g,'&lt;')+(REGELN[o]&&ent[o].a!=='l'?' (ersetzt die Regel unten)':'')+'</small><button class="klein" data-a="x" title="diesen Entscheid zurücknehmen (noch nicht gespeichert)">↶ zurück</button></div>':'')   // 4.1 (Z)
  +(REGELN[o]?'<div class="pop-zeile"><small>'+REGELN[o].replace(/</g,'&lt;')+'</small>'+(ent[o]&&ent[o].a==='l'?'':'<button class="klein" data-a="l" title="diese gespeicherte Regel aus der Wortliste löschen (wirkt nach 💾, mit ↶ zurücknehmbar)">🗑 Regel löschen</button>')+'</div>':'')+(ent[o]||REGELN[o]?'<small class="anz">'+stellen(o)+'</small>':'')+vsHinweis();vsWerkzeug();festLeiste()}
// 4.5.1 (P2–P6): Station einfach – ① Wort ② hören ③ einstellen ④ Stand ⑤ fertig/weiter (Whisper-Modus unverändert)
function satzKn(){const o=pop.dataset.o,w=(letztesWort&&o&&o.toLowerCase().includes(letztesWort.textContent.toLowerCase())&&letztesWort)||wortFuer(o);w?satzSpielen(w):hoeren(o)}   // wie Taste s
function feldInZeile(f){const r=f&&pop.querySelector('#pop-ok .einst');if(!r)return;const i=f.querySelector('input'),fo=document.activeElement===i,c=i.selectionStart;   // 4.5.2 (F1)
 r.insertBefore(f,r.querySelector('.vers'));if(fo){i.focus();try{i.setSelectionRange(c,c)}catch(e){}}}
function station(o,nr){const tl=teile(o).length>1?teilSprachen(o):null;const f0=pop.querySelector('.pop-feld');if(f0)f0.remove();
 document.getElementById('pop-ok').innerHTML='<div class="reihe"><button data-a="p" title="eigene Aussprache schreiben (Taste e)">✎</button>'   // 4.5.2 (Z1): eine Zeile ✎ · Wort · Sprache · Satz · nächster
  +'<button class="neu-hoeren" onclick="hoeren(pop.dataset.o)" title="nur das Wort bzw. den Ausdruck hören (mit Korrektur)">▶ Wort</button>'+(tl?'':ausWahl(o))
  +'<button class="neu-hoeren" onclick="satzKn()" title="Satz ab dem Wort hören – mit Korrektur neu (grün), sonst alter Ton (Taste s)">▶ Satz</button>'
  +'<button class="naechst" onclick="naechsterSatz()" title="nächsten Satz abspielen (Taste n)">⏭ nächster</button></div><div class="einst">'+versKn()+'</div>';   // Z2, Z3: Feld + ‹ › darunter
 document.getElementById('pop-kn').innerHTML=tl?'<div class="pop-z teile"><small>Teil:</small>'+tl.map(([l,x],k)=>'<button class="teil'+(teil===k?' gewaehlt':'')+'" data-teil="'+k+'" title="nur diesem Wort eine Sprache geben – nochmals klicken = wieder alle">'+esc(x)+(l?' <i>'+l+'</i>':'')+'</button>').join('')+'<small>'+(teil===null?'nichts gewählt = Sprache für alles':'Sprache gilt nur für dieses Wort')+'</small></div><div class="pop-z">'+sprachKn()+selberKn()+'</div>':'';
 pop.querySelectorAll('#pop-kn button[data-a]').forEach(b=>b.classList.toggle('an',tl&&teil!==null?(tl[teil][0]||'d')===b.dataset.a:!!ent[o]&&(ent[o].a===b.dataset.a||(ent[o].a==='p'&&ent[o].p.startsWith('{'+b.dataset.a+':')))));
 document.getElementById('pop-wort').innerHTML=vsHinweis()
  +(ent[o]?'<div class="pop-zeile"><small style="color:var(--gold)">→ '+zeile(o,ent[o].a,ent[o].p).replace(/</g,'&lt;')+(REGELN[o]&&ent[o].a!=='l'?' (ersetzt die Regel unten)':'')+'</small></div>':'')
  +(REGELN[o]?'<div class="pop-zeile"><small>'+REGELN[o].replace(/</g,'&lt;')+'</small></div>':'')+(ent[o]||REGELN[o]?'<small class="anz">'+stellen(o)+'</small>':'');
 if(f0&&f0.dataset.o===o)feldInZeile(f0);vsWerkzeug();festLeiste()}
pop.addEventListener('mousedown',e=>{if(!e.target.closest('.pop-kopf')||e.target.closest('button'))return;e.preventDefault();   // 4.0 (V): am Kopf ziehen
 const r=pop.getBoundingClientRect(),dx=e.clientX-r.left,dy=e.clientY-r.top,x0=e.clientX,y0=e.clientY;let zieh=false;
 const mv=ev=>{if(!zieh&&Math.abs(ev.clientX-x0)+Math.abs(ev.clientY-y0)<4)return;zieh=true;popPos={x:ev.clientX-dx,y:ev.clientY-dy};platz(popPos.x,popPos.y)};
 const up=()=>{removeEventListener('mousemove',mv);removeEventListener('mouseup',up);if(zieh){popGezogen=Date.now();try{localStorage.setItem('hp-pop',JSON.stringify(popPos))}catch(x){}}};
 addEventListener('mousemove',mv);addEventListener('mouseup',up)});
pop.addEventListener('dblclick',e=>{if(!e.target.closest('.pop-kopf')||e.target.closest('button,.wort'))return;popPos=null;try{localStorage.removeItem('hp-pop')}catch(x){}
 pop.style.left='';pop.style.right='';pop.style.top='';popHoehe()});   // Doppelklick = zurück an den Standardplatz (oben rechts)
document.querySelector('.buch').addEventListener('mouseup',e=>{if(e.detail>1)return;
 if(VOR){if(e.target.closest('#vpop'))return;const sel=getSelection();let w=e.target.closest('.w');
  if(sel.rangeCount&&sel.toString().trim()){const r=sel.getRangeAt(0),q=[...document.querySelectorAll('.buch .w')].find(x=>r.intersectsNode(x));if(q)w=q}
  if(w)vpopAuf(w);return}   // 4.3 (W): Klick = Hinweis-Fenster beim Wort, Ton läuft weiter
 const s=getSelection().toString().trim().replace(/\s+/g,' ');
 if(s&&s.includes(' ')){oeffnen(s);return}const w=e.target.closest('.w'),mk=e.target.closest('mark.ab:not(.weg)');letztesWort=w;
 if(w){oeffnen(w.dataset.regel||w.textContent,mk&&mk.dataset.nr);if(mk)akt=mk;satzSpielen(w)}});   // 3.9.29 (K1): Klick = Satz + Popup
document.querySelector('.buch').addEventListener('dblclick',e=>{const w=e.target.closest('.w');if(!w)return;   // 3.9.37: Doppelklick = nur dieses Wort
 if(VOR){getSelection().removeAllRanges();vpopZu();vorAb(w);return}   // 4.3: im Vorhören Doppelklick = ab hier
 getSelection().removeAllRanges();letztesWort=w;if(korrigiert(w)){hoeren(w.dataset.regel||w.textContent);return}
 const b=satzBereich(w);if(!b||!b.k)return;const ws=[...w.closest('p').querySelectorAll('.w')],n=ws[ws.indexOf(w)+1];
 altSpielen(b.k,()=>zeitVon(w)-.08,n?()=>zeitVon(n)-.02:null)});
// Mithören: ▶ beim Kapitel – das gesprochene Wort leuchtet, die letzten verblassen über SPUR Sekunden
const SPUR=VOR?8:20,sp=document.getElementById('spieler');let woerter=[],zeiten=[],an=new Set(),gescrollt=0;
addEventListener('wheel',()=>gescrollt=Date.now());addEventListener('touchmove',()=>gescrollt=Date.now());
document.querySelectorAll('button.play').forEach(b=>b.onclick=()=>altSpielen(b,()=>0,null));   // 3.9.29 (A1): ein Player
function leuchten(){requestAnimationFrame(leuchten);if(!zeiten.length)return;const t=sp.currentTime;
 let lo=0,hi=zeiten.length-1,i=-1;while(lo<=hi){const m=(lo+hi)>>1;if(zeiten[m]<=t){i=m;lo=m+1}else hi=m-1}
 jetztI=i;if(VOR&&i>=0&&!sp.paused&&!istNeu)vorSpur(i);
 const neu=new Set();for(let k=i;k>=0&&t-zeiten[k]<SPUR;k--){neu.add(k);const a=.6*(1-(t-zeiten[k])/SPUR);
  woerter[k].style.boxShadow='inset 0 -1.2em 0 rgba(236,190,60,'+a.toFixed(3)+')';woerter[k].classList.toggle('jetzt',k===i)}
 an.forEach(k=>{if(!neu.has(k)){woerter[k].style.boxShadow='';woerter[k].classList.remove('jetzt')}});an=neu;
 const w=woerter[i];if(w&&!sp.paused&&Date.now()-gescrollt>6000){const r=w.getBoundingClientRect();
  if(r.top<110||r.bottom>innerHeight-180)w.scrollIntoView({block:'center',behavior:'smooth'})}}
leuchten();
// 3.9.29 (A1, A2): EIN Player für alles – alter Ton (Kapitel-MP3) und neu (frisch gesprochen); ⏯ rechts = Pause/weiter
const hoert=document.getElementById('hoert');
let istNeu=false,neuText='',stopBei=null,altK=null,altW=null;
const zeitVon=x=>x.dataset.t!==undefined?+x.dataset.t:+x.dataset.p*sp.duration;
function anzeigen(){hoert.className=istNeu?'neu':'alt';hoert.textContent=istNeu?'neu':'alt';   // 4.1 (F T): Player rot = alter Ton, grün = neu gesprochen
 hoert.title=istNeu?'neuer Ton · '+neuText:'alter Ton (Kapitel-MP3, noch ohne neue Korrekturen) · '+(hoert.dataset.k||'');mit.classList.toggle('neu',istNeu);mit.classList.toggle('alt',!istNeu)}
sp.addEventListener('play',anzeigen);   // 4.1: ein Play-Knopf (der des Players) – Leertaste = Pause/weiter
sp.addEventListener('timeupdate',()=>{if(!istNeu&&stopBei!==null&&sp.currentTime>=stopBei){stopBei=null;sp.pause()}});   // Satzende
function hell(){an.forEach(k=>{if(woerter[k]){woerter[k].style.boxShadow='';woerter[k].classList.remove('jetzt')}});an=new Set()}
function altSpielen(k,tf,ef){istNeu=false;altK=k;gescrollt=Date.now();document.getElementById('mit').style.display='';
 hoert.dataset.k=k.parentElement.firstChild.textContent;const go=()=>{stopBei=ef?ef():null;sp.currentTime=Math.max(0,tf());sp.play().catch(()=>{})};
 if(sp.dataset.k===k.dataset.src&&sp.readyState>0){go();return}
 hell();woerter=[...k.parentElement.nextElementSibling.querySelectorAll('.w')];zeiten=[];sp.dataset.k=k.dataset.src;sp.preload='auto';sp.src=k.dataset.src;
 sp.addEventListener('loadedmetadata',()=>{zeiten=woerter.map(zeitVon);go()},{once:true});sp.load()}
function neuSpielen(blob,t){istNeu=true;neuText=t;stopBei=null;hell();zeiten=[];sp.dataset.k='';sp.src=URL.createObjectURL(blob);
 document.getElementById('mit').style.display='';sp.play().catch(()=>{})}
function toggle(){if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();
 if(VOR&&!sp.currentSrc){vorLos();return}
 if(!sp.currentSrc){satzSpielen(akt&&(akt.querySelector('.w')||akt)||letztesWort);return}
 if(!sp.paused){sp.pause();return}
 if(istNeu&&sp.ended&&altK&&altW){altSpielen(altK,()=>zeitVon(altW),null);return}   // nach dem neuen Satz: im Kapitel weiter
 sp.play()}
const ABK=new Set('dipl dr prof ing z b ca bzw usw nr st s u a d h inkl evtl ggf vgl bspw etc sog lic phil mag'.split(' '));   // 4.1: Abkürzungen – Punkt danach ist kein Satzende
const satzEnde=(t,i)=>{if(t[i]!=='.')return true;const m=t.slice(0,i).match(/([A-Za-zÄÖÜäöü]+)$/);return !(m&&ABK.has(m[1].toLowerCase()))};
function satzBereich(w){const p=w.closest('p');if(!p)return null;const h=p.previousElementSibling,k=h&&h.querySelector('button.play');   // Satzanfang/-ende
 const ws=[],gr=[];let zw='',erst=true;const tw=document.createTreeWalker(p,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT);
 for(let n=tw.nextNode();n;n=tw.nextNode()){if(n.nodeName==='BR')zw+='\n';
  else if(n.nodeType===1&&n.classList.contains('w')){const vor=ws[ws.length-1],abk=vor&&/^\.\s/.test(zw)&&!zw.includes('\n')&&ABK.has(vor.textContent.toLowerCase());   // 4.1: «Dipl. Techniker» = kein Satzende
   gr.push(erst||(!abk&&/[.!?…]["»”’')]*(\s|$)|\n/.test(zw)));ws.push(n);zw='';erst=false}
  else if(n.nodeType===3&&!(n.parentElement&&n.parentElement.classList.contains('w')))zw+=n.textContent}
 const i=ws.indexOf(w);if(i<0)return null;let a=i;while(a>0&&!gr[a])a--;let e=i+1;while(e<ws.length&&!gr[e])e++;return{k,a:ws[a],n:ws[e]||null}}
function satzSpielen(w){if(!w)return;letztesWort=w;stUnten();const b=satzBereich(w);if(!b)return;   // 3.9.29 (A3) · 3.9.34: ab dem Wort bis Satzende – Korrektur darin → neu, sonst alter Ton
 if(korrigiert(w)){satzHoeren(w);return}
 if(b.k)altSpielen(b.k,()=>zeitVon(w)-.15,b.n?()=>zeitVon(b.n)-.05:null)}   // 3.9.34: ab dem angeklickten Wort
// 3.9.33 (G2): grün = gespeichert, aber noch nicht im Ton (verschwindet nach dem Neu-Vertonen)
function gruen(p,neu){   // 4.4.8 (F3): auch nach dem automatischen Speichern
 const w_=new Set(neu.flatMap(o=>o.toLowerCase().split(/[^\p{L}\p{N}'’-]+/u).filter(Boolean)));
 if(p)p.querySelectorAll('.w').forEach(w=>{if(w_.has(w.textContent.toLowerCase()))w.classList.add('gespeichert')})}
document.querySelectorAll('.buch h3[data-neu]').forEach(h=>{let neu=[];try{neu=JSON.parse(h.dataset.neu)}catch(e){}if(neu.length)gruen(h.nextElementSibling,neu)});
// 3.9.36 (L1–L4): Aussprache-Liste – Klick = anhören + Popup, ×N = zur Stelle im Text, Suchfeld
document.querySelectorAll('#rg li').forEach(li=>{const o=li.dataset.o,erst=o.toLowerCase().split(/\s+/)[0];
 const st=[...document.querySelectorAll('.buch .w')].filter(w=>(w.dataset.regel||'').toLowerCase()===o.toLowerCase()&&w.textContent.toLowerCase()===erst);
 const b=li.querySelector('.rg-sp');b.textContent=st.length?'×'+st.length+' im Buch':'nicht im Buch';b.classList.toggle('leer',!st.length);
 li.querySelector('.rg').onclick=()=>{if(SERVER)hoeren(o);oeffnen(o)};
 b.onclick=()=>{if(!st.length)return;const i=((+b.dataset.i||0)%st.length)+1,w=st[i-1];b.dataset.i=i;b.textContent='▶ '+i+'/'+st.length;
  document.querySelectorAll('.w.rg-ziel').forEach(x=>x.classList.remove('rg-ziel'));w.classList.add('rg-ziel');
  w.scrollIntoView({block:'center',behavior:'smooth'});gescrollt=Date.now()+9000;satzSpielen(w)}});
function rgStand(){const ul=document.getElementById('rg'),ls=[...ul.querySelectorAll('li')],q=document.getElementById('rg-such').value.trim().toLowerCase(),nur=document.getElementById('rg-offen').checked;   // 4.1 (L, F)
 ls.sort((a,b)=>(a.dataset.gut?1:0)-(b.dataset.gut?1:0)).forEach(li=>{ul.appendChild(li);li.querySelector('.rg-gut').textContent=li.dataset.gut?'↺ offen':'✓ gut';
  li.style.display=(!q||li.textContent.toLowerCase().includes(q))&&!(nur&&li.dataset.gut)?'':'none'});
 document.getElementById('rg-zahl').textContent=ls.filter(l=>l.dataset.gut).length+' von '+ls.length+' gut'}
async function rgGut(lis,ok){if(!lis.length)return;if(SERVER){try{const j=await (await fetch('/gut',{method:'POST',body:JSON.stringify({o:lis.map(l=>l.dataset.o),ok})})).json();if(!j.ok)return}catch(x){document.getElementById('meldung').textContent=' ✖ '+fehlerText(x);return}}
 lis.forEach(l=>{if(ok)l.dataset.gut='1';else delete l.dataset.gut;l.querySelector('.rg-wahl').checked=false});rgStand()}
document.getElementById('rg').addEventListener('click',e=>{const b=e.target.closest('.rg-gut');if(b){const li=b.closest('li');rgGut([li],!li.dataset.gut)}});
document.getElementById('rg-alle-gut').onclick=()=>rgGut([...document.querySelectorAll('#rg li')].filter(l=>l.querySelector('.rg-wahl').checked),true);
document.getElementById('rg-such').oninput=rgStand;document.getElementById('rg-offen').onchange=rgStand;rgStand();
// 3.9.29 (V3): ▸ vor jedem Absatz entfernt – Klick auf ein Wort spielt den Satz
// 3.9.26 (S1–S3): ganzen Satz frisch sprechen – mit Aussprache-Liste und ungespeicherten Entscheiden
let letztesWort=null;
function satzVon(w,ab=true){const p=w.closest('p');/* 3.9.34: ab = erst ab diesem Wort */let txt='',pos=-1;const tw=document.createTreeWalker(p,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT);
 for(let n=tw.nextNode();n;n=tw.nextNode()){if(n===w)pos=txt.length;if(n.nodeName==='BR')txt+='\n';
  else if(n.nodeType===3)txt+=n.textContent}
 if(pos<0)return w.textContent;let a=pos;while(!ab&&a>0&&!(/[.!?…]/.test(txt[a-1])&&/\s/.test(txt[a]||' ')&&satzEnde(txt,a-1))&&txt[a-1]!=='\n')a--;
 let e=pos;while(e<txt.length&&txt[e]!=='\n'&&!(/[.!?…]/.test(txt[e])&&/\s/.test(txt[e+1]||' ')&&satzEnde(txt,e)))e++;return txt.slice(a,e+1).replace(/[ \t\u00a0]+/g,' ').replace(/ *\n */g,'\n').trim()}   // 4.0 (V): Zeilenenden bleiben
async function satzHoeren(w){if(!w||!SERVER)return;const m=document.getElementById('meldung'),t=satzVon(w);sp.pause();
 const sb=satzBereich(w);if(sb&&sb.k){altK=sb.k;altW=sb.n}
 m.textContent=' ⏳ Satz mit Korrekturen …';
 try{const r=await fetch('/satz',{method:'POST',body:JSON.stringify({text:t,extra:Object.entries(ent).map(([o,e])=>zeile(o,e.a,e.p))})});
  if(!r.ok){const t=(await r.json()).fehler||r.status;m.textContent=' ✖ '+String(t).slice(0,160);if(pop.dataset.o)azFehler(pop.dataset.o,String(t));return}neuSpielen(await r.blob(),'Satz mit Korrektur');
  m.textContent=' ▶ Satz (neu): '+t.slice(0,60)+(t.length>60?' …':'')}catch(x){m.textContent=' ✖ '+fehlerText(x)}}
function korrigiert(w){if(!SERVER||!w.closest('p'))return false;const h=w.closest('p').previousElementSibling,t=satzVon(w);   // 3.9.29 (V4)
 let neu=[];try{neu=JSON.parse(h&&h.dataset.neu||'[]')}catch(e){}
 return neu.concat(Object.keys(ent),[...GEAENDERT]).some(o=>new RegExp('(^|[^\\p{L}\\p{N}])'+o.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\p{L}\\p{N}])','iu').test(t))}
function hin(m){const tr=document.querySelector('#ab tr[data-nr="'+m.dataset.nr+'"]'),w=m.querySelector('.w')||m;   // 4.1 (Z): zur Stelle, Station, Satz
 document.querySelectorAll('mark.ab.ziel').forEach(x=>x.classList.remove('ziel'));akt=m;m.classList.add('ziel');letztesWort=w;
 m.scrollIntoView({block:'center',behavior:'smooth'});gescrollt=Date.now()+9000;oeffnen((tr&&tr.dataset.o)||w.dataset.regel||w.textContent,m.dataset.nr);satzSpielen(w)}
document.getElementById('ab').addEventListener('click',e=>{const tr=e.target.closest('tr[data-nr]');if(!tr||e.target.closest('button'))return;   // 4.1 (Z): ganze Zeile = ▶
 const b=tr.querySelector('button.ab-play,button.fr-play');if(b)b.click()});
// Abhören (3.9.9): ▶ spielt das Kapitel ab 2 s vor der Stelle, ✓ passt merkt sie sich
document.querySelectorAll('button.ab-play').forEach(b=>b.onclick=()=>{const k=document.querySelector('button.play[data-kap="'+CSS.escape(b.dataset.kap)+'"]');
 const tr=b.closest('tr'),m=tr&&document.querySelector('mark.ab[data-nr="'+tr.dataset.nr+'"]');   // 3.9.25: gleich im Text hin
 if(m){hin(m);return}   // 3.9.29 (A6): den Satz
 if(tr)oeffnen(tr.dataset.o,tr.dataset.nr);if(k){const t=+b.dataset.t;altSpielen(k,()=>t-2,null)}});   // Stelle nicht im Text markiert: Station + Ton ab 2 s davor
// 3.9.29 (E3): ▶ beim Fremdwort springt zur Stelle im Text – nochmals = nächste Stelle (2/9)
document.querySelectorAll('button.fr-play').forEach(b=>b.onclick=()=>{const tr=b.closest('tr');
 const ms=[...document.querySelectorAll('mark.ab[data-nr="'+tr.dataset.nr+'"]')].filter((m,i,a)=>!i||a[i-1].dataset.j!==m.dataset.j);
 if(!ms.length)return;const i=((+b.dataset.i||0)%ms.length)+1,m=ms[i-1];b.dataset.i=i;b.textContent='▶ '+i+'/'+ms.length;
 hin(m)});
// 3.9.24 (K2): gleiches Wort, gleiche Art = eine Zeile «×N»; ✓ passt gilt für alle
const gruppe={};document.querySelectorAll('#ab tr[data-nr]').forEach(tr=>{const g=tr.dataset.art+'|'+tr.dataset.o.toLowerCase();
 (gruppe[g]=gruppe[g]||[]).push(tr);tr.dataset.g=g});
Object.values(gruppe).forEach(l=>{if(l.length<2)return;l.slice(1).forEach(t=>t.classList.add('dupl'));
 const td=l[0].children[3];td.insertAdjacentHTML('afterbegin','');td.firstChild.after(Object.assign(document.createElement('span'),{className:'mal',textContent:'×'+l.length}))});
async function passt(tr,weiter){if(tr.dataset.art==='fremd'){setzen(tr.dataset.o,'d');tr.classList.add('weg');   // 3.9.29 (E4): passt = deutsch lassen
  document.querySelectorAll('mark.ab[data-nr="'+tr.dataset.nr+'"]').forEach(m=>m.classList.add('weg'));filtern();if(weiter)naechste();return}
 const alle=gruppe[tr.dataset.g]||[tr];
 for(const t of alle){const r=await fetch('/passt',{method:'POST',body:JSON.stringify({k:t.dataset.k})}),j=await r.json();
  if(!j.ok){alert('✖ '+j.fehler);return}t.classList.add('weg');document.querySelectorAll('mark.ab[data-nr="'+t.dataset.nr+'"]').forEach(m=>m.classList.add('weg'))}
 filtern();if(weiter)naechste()}
// 3.9.19 (F1–F3, T1–T3): Filter oben, nächste Stelle, ✓ passt direkt im Text
let aus=new Set(['korr']),spr=null;   // 4.1 (R): jede Hörprüfung startet mit allen Stellen – Filter gelten nur bis zum Schliessen
const erledigt=tr=>!tr||tr.classList.contains('weg')||!!ent[tr.dataset.o];   // 4.1 (W): passt oder entschieden = erledigt (auch vor 💾)
const zeileVon=m=>document.querySelector('#ab tr[data-nr="'+m.dataset.nr+'"]');
function filtern(){const z={anders:0,fehlt:0,unsicher:0,pause:0,fremd:0,korr:0},zs={fr:0,en:0,es:0,it:0};let offen=0;
 document.querySelectorAll('#ab tr[data-nr]').forEach(tr=>{if(tr.classList.contains('weg')||tr.classList.contains('dupl'))return;const k=tr.classList.contains('korr');
  if(!k&&ent[tr.dataset.o]){tr.style.display=aus.has(tr.dataset.art)||(spr&&tr.dataset.sp!==spr)?'none':'';return}   // 4.1 (W): entschieden zählt nicht mehr
  k?z.korr++:(z[tr.dataset.art]++,offen++);if(!k&&tr.dataset.sp in zs)zs[tr.dataset.sp]++;
  tr.style.display=aus.has(k?'korr':tr.dataset.art)||(spr&&tr.dataset.sp!==spr)?'none':''});
 document.querySelectorAll('mark.ab').forEach(m=>m.classList.toggle('aus',aus.has(m.classList.contains('korr')?'korr':m.dataset.art)||!!(spr&&m.dataset.sp!==spr)));
 document.querySelectorAll('#oben button.s').forEach(b=>{b.classList.toggle('an',spr===b.dataset.s);b.querySelector('.z').textContent=zs[b.dataset.s];
  b.classList.toggle('leer',!zs[b.dataset.s]&&spr!==b.dataset.s)});
 document.querySelectorAll('#oben button.f').forEach(b=>{b.classList.toggle('aus',aus.has(b.dataset.f));b.querySelector('.z').textContent=z[b.dataset.f]});
 const hs=document.querySelectorAll('.buch h3[data-kap]'),g=document.querySelectorAll('.buch h3[data-ok]').length;   // 4.1 (A)
 if(EINFACH){const vn_=document.querySelectorAll('.buch .w.vs-a').length,gh=[...hs].filter(h=>h.dataset.ok||kapGehoert(h)).length;   // 4.4 (A)
  document.getElementById('offen').textContent=(vn_?vn_+(vn_===1?' Stelle':' Stellen')+' von dir offen':'✓ nichts offen')+' · '+gh+'/'+hs.length+' Kapitel gehört'}
 else document.getElementById('offen').textContent=offen+' offen · '+g+'/'+hs.length+' Kapitel geprüft'+(document.querySelector('.buch .w.vs-a')?' · ⚠ '+document.querySelectorAll('.buch .w.vs-a').length+' schlecht':'');
 const nb=(t,n,c,f)=>n?'<option value="'+f+'">→ '+t+' '+n+'</option>':'';   // 4.1 (N) · 4.2 (P): Auswahl statt Knopfreihe
 const mn=document.querySelectorAll('.buch .w.merk, .buch h3[data-merk]').length,vn=document.querySelectorAll('.buch .w.vs-a').length;   // 4.1 (M) · 4.2 (V)
 document.getElementById('pop-weiter').innerHTML=(offen||mn||vn)?'<select id="weiter-wahl" title="nur eine Art durchgehen"><option value="">nur … ▾ ('+offen+' offen)</option>'+nb('⚠ schlecht',vn,0,"weiterSchlecht()")+nb('⚑ meine',mn,'#8e44ad',"weiterMeine()")+nb('alle',offen,'var(--gold)',"weiterNur()")
  +[['fehlt','#8e44ad'],['anders','#d63031'],['unsicher','#e67e22'],['pause','#0984e3'],['fremd','#8d6e63']].map(([a,c])=>nb(a==='pause'?'Pause':a,z[a],c,"weiterNur('"+a+"')")).join('')
  +[['en','#2e8b57'],['fr','#2f6fb5'],['es','#c0392b'],['it','#8e44ad']].map(([l,c])=>nb(l,zs[l],c,"weiterNur(null,'"+l+"')")).join('')+'</select>':'';
 const nur=aus.size===ARTEN.length-1?ARTEN.find(a=>!aus.has(a)):null;   // 4.1 (B): eine Art gewählt → alle auf einmal abhaken
 if(nur&&!spr&&z[nur]&&['anders','fehlt','unsicher','pause'].includes(nur))document.getElementById('pop-weiter').insertAdjacentHTML('beforeend','<button class="alle-ok" onclick="allePasst(\''+nur+'\')" title="alle offenen Stellen dieser Art auf passt setzen">✓ alle '+z[nur]+' '+(nur==='pause'?'Pause':nur)+' passt</button>');
 OFFEN=EINFACH?vn:offen;fortschritt();kapListe();teileZeigen();   // 4.5.5 (E2): alles erledigt → Juhui oben
 {const hs_=[...document.querySelectorAll('.buch h3[data-kap]')],fertig=EINFACH?!vn&&hs_.every(h=>h.dataset.ok||kapGehoert(h)):!offen&&!vn,j=document.getElementById('juhui');
  if(j)j.innerHTML=fertig&&SERVER?'<button class="juhui" onclick="beenden()">🎉 Juhui, geschafft – beenden</button><small>weiter im Menü: 5 Schlusslauf</small>':''}}
let OFFEN=0;
// 4.3 (N): Teile-Leiste V · T1 … – Vorhören: wie viel gehört · Hörprüfung: wie viel erledigt (rot wenig · orange halb · grün fertig)
var TEILE=null;
function teileBauen(){const g=[];document.querySelectorAll('.buch h3[data-kap]').forEach(h=>{const k=h.dataset.kap.slice(0,2);let t=g.find(x=>x.k===k);if(!t)g.push(t={k,hs:[]});t.hs.push(h)});
 g.forEach(t=>{const n=t.hs[0].dataset.kap,m=n.match(/Teil-(\d+)/i),nm=(n.split('_')[1]||n).replace(/-/g,' ');t.l=t.k==='00'?'V':m?'T'+m[1]:nm.slice(0,2);t.name=nm});return g}
function teilStand(t){let a=0,b=0;t.hs.forEach(h=>{const p=h.nextElementSibling;if(!p||(VOR&&!h.querySelector('button.play')))return;   // 4.5.20 (Q1): ohne Ton zählt nicht
  if(VOR){const n=p._n||0,g=(VD.gehoert[h.dataset.kap]||[]).reduce((s,[x,y])=>s+y-x+1,0);a+=Math.min(g,n);b+=n;return}
  const vs=p.querySelectorAll('.w.vs-a').length,off=h.dataset.ok?0:new Set([...p.querySelectorAll('mark.ab:not(.weg)')].filter(m=>!erledigt(zeileVon(m))).map(m=>m.dataset.nr)).size+vs;
  const tot=Math.max((ALLE_ST[h.dataset.kap]||0)+p.querySelectorAll('mark.ab[data-art="fremd"]').length+vs,off);a+=tot-off;b+=tot});return b?a/b:1}
function teilK1(t){let n=0,n2=0,ug=false;t.hs.forEach(h=>{(VD.schlecht[h.dataset.kap]||[]).forEach(x=>{n++;if(x[2]===2)n2++});if(!h.dataset.ok&&!kapGehoert(h))ug=true});
 return {c:n2?'ro':n?'hg':ug?'gy':'gr',n,ug}}
function teileZeigen(){const d=document.getElementById('teile');if(!d)return;TEILE=TEILE||teileBauen();
 const w=(VOR&&woerter[jetztI])||letztesWort||(akt&&akt.closest&&akt),ak=w?TEILE.findIndex(t=>t.hs.some(h=>h===w||(h.nextElementSibling&&h.nextElementSibling.contains(w)))):-1;
 d.innerHTML=TEILE.map((t,i)=>{if(EINFACH){const k=teilK1(t);   // 4.4 (K1)
   return '<button class="tl '+k.c+(k.ug&&k.c!=='gy'?' ug':'')+(i===ak?' akt':'')+'" data-t="'+i+'" title="'+esc(t.name)+' · '+(k.n?k.n+(k.n===1?' Stelle':' Stellen')+' von dir offen':'nichts offen')+(k.ug?' · noch nicht ganz gehört':'')+'">'+t.l+(k.n?'·'+k.n:'')+'</button>'}
  const q=teilStand(t),stumm=VOR&&!t.hs.some(h=>h.querySelector('button.play')),c=stumm?'gy':q>=(VOR?.9:.999)?'gr':q<.25?'ro':'or';   // 4.5.20 (Q1): Teil ohne Ton = grau gestrichelt
  return '<button class="tl '+c+(i===ak?' akt':'')+'" data-t="'+i+'" title="'+esc(t.name)+' · '+(stumm?'noch nicht vertont (Version Probe – ganzes Buch: hb → pb)':Math.round(q*100)+(VOR?' % gehört':' % erledigt'))+'">'+t.l+'</button>'}).join('')}
document.getElementById('teile').addEventListener('click',e=>{const b=e.target.closest('.tl');if(!b)return;const t=TEILE[+b.dataset.t];
 if(VOR){const h=t.hs.find(x=>!kapGehoert(x)&&x.querySelector('button.play'))||t.hs[0];oben(h);const w=h.nextElementSibling.querySelector('.w');if(w)vorAb(w);return}
 if(EINFACH){const v=t.hs.map(h=>h.nextElementSibling&&h.nextElementSibling.querySelector('.w.vs-a')).find(Boolean);if(v){vsGesehen.add(v);vsZeigen(v);return}}   // 4.4: Klick = erste offene Stelle
 oben(t.hs[0]);gescrollt=Date.now()+9000;akt=t.hs[0];letztesWort=null;teileZeigen()});
document.addEventListener('change',e=>{if(e.target.id!=='weiter-wahl')return;const f=e.target.value;e.target.value='';e.target.blur();if(f)(new Function(f))()});   // 4.2 (P): Auswahl «nur …»
async function allePasst(art){const trs=[...document.querySelectorAll('#ab tr[data-nr][data-art="'+art+'"]')].filter(tr=>!tr.classList.contains('dupl')&&!erledigt(tr));
 if(!trs.length||!confirm(trs.length+' Stellen «'+art+'» auf passt setzen? (vorher ein paar anhören – rückgängig nur über die Liste audio/hoerpruefung-ok.txt)'))return;
 const m=document.getElementById('meldung');let n=0;for(const tr of trs){await passt(tr,false);n++;if(n%10===0)m.textContent=' ⏳ '+n+'/'+trs.length}
 m.textContent=' ✓ '+n+' Stellen «'+art+'» passt';weiterNur()}
var VS_START=0;
function fortschritt(){const f=document.getElementById('wo-fort');if(!f)return;   // 4.1 (F): Fortschritt statt Scroll-Stelle
 if(EINFACH){const off=Object.values(VD.schlecht).flat().length;VS_START=Math.max(VS_START,off);const p=Math.round((VS_START-off)*100/Math.max(1,VS_START));   // 4.4.1 (A5)
  f.innerHTML='<span>'+(VS_START-off)+' von '+VS_START+' Stellen erledigt</span><span class="bal"><i style="width:'+p+'%;background:#2e7d32"></i></span><span>'+p+' %</span>';return}
 const hs=document.querySelectorAll('.buch h3[data-kap]'),g=EINFACH?[...hs].filter(h=>h.dataset.ok||kapGehoert(h)).length:document.querySelectorAll('.buch h3[data-ok]').length,p=Math.round(g*100/Math.max(1,hs.length));
 const mn=document.querySelectorAll('.buch .w.merk, .buch h3[data-merk]').length;
 f.innerHTML='<span>'+g+' / '+hs.length+(EINFACH?' Kapitel gehört · ':' Kapitel geprüft · ')+OFFEN+' offen'+(mn?' · ⚑ '+mn:'')+'</span><span class="bal"><i style="width:'+p+'%;background:#2e7d32"></i></span><span>'+p+' %</span>'}
function kapListe(){const d=document.getElementById('kap-liste'),sp=document.getElementById('kap-sprung');   // 4.1 (U, J): Kapitel-Übersicht und Sprungliste oben
 if(sp&&sp.style.display!=='none')sp.innerHTML=kapZeilen();if(d&&d.open)document.getElementById('kap-inhalt').innerHTML=kapZeilen();woKnopf()}
function oben(el){if(!el)return;scrollTo({top:el.getBoundingClientRect().top+scrollY-document.getElementById('oben').offsetHeight-12,behavior:'smooth'})}   // 4.1: unter die Kopfzeile, nicht dahinter
function kapSprung(){const sp=document.getElementById('kap-sprung');const auf=sp.style.display==='none';sp.style.display=auf?'':'none';if(auf){sp.innerHTML=kapZeilen();const a=sp.querySelector('.kz.akt');if(a)sp.scrollTop=a.offsetTop-sp.offsetTop-sp.clientHeight/3}}
let kapAkt=-1;   // 4.1 (A): Kapitel, in dem ich gerade bin
function kapOffen(h){const p=h.nextElementSibling;return new Set([...(p?p.querySelectorAll('mark.ab:not(.weg)'):[])].filter(m=>!erledigt(zeileVon(m))).map(m=>m.dataset.nr)).size}
function stKap(){const w=letztesWort||(akt&&(akt.querySelector('.w')||akt));if(w&&w.tagName==='H3'&&w.dataset.kap)return w;const p=w&&w.closest&&w.closest('.buch p, .buch div');let h=null;   // 4.1 (H, K): Kapitel der Station
 if(w)h=[...document.querySelectorAll('.buch h3[data-kap]')].filter(x=>x.compareDocumentPosition(w)&Node.DOCUMENT_POSITION_FOLLOWING).pop()||null;
 return h||document.querySelectorAll('.buch h3[data-kap]')[kapAkt]||null}
function bisHier(h){const w=letztesWort||(akt&&(akt.querySelector('.w')||akt));if(!h||!w||!h.nextElementSibling)return [];
 const ms=[...h.nextElementSibling.querySelectorAll('mark.ab:not(.weg)')].filter(m=>m.contains(w)||(m.compareDocumentPosition(w)&Node.DOCUMENT_POSITION_FOLLOWING));
 return [...new Set(ms.map(m=>zeileVon(m)))].filter(tr=>tr&&!tr.classList.contains('dupl')&&!erledigt(tr))}
function stUnten(){const h=stKap(),b=document.getElementById('st-bis'),k=document.getElementById('st-kap');if(!b||!k)return;
 if(!h){b.textContent=k.textContent='';return}const i=[...document.querySelectorAll('.buch h3[data-kap]')].indexOf(h),n=bisHier(h).length;
 b.textContent=n?'✓ bis hier passt ('+n+')':'';k.textContent=h.dataset.ok?'✓ K'+(i+1)+' geprüft':'✓ K'+(i+1)+' passt';k.classList.toggle('ok',!!h.dataset.ok);k.title=(h.dataset.ok?'Kapitel wieder öffnen':'Kapitel gut – offene Stellen auf passt, weiter zur nächsten offenen Stelle')+' (Taste K)'}
async function bisHierPasst(){const trs=bisHier(stKap());if(!trs.length)return;try{for(const tr of trs)await passt(tr,false)}catch(x){document.getElementById('meldung').textContent=' ✖ '+fehlerText(x);return}
 document.getElementById('meldung').textContent=' ✓ '+trs.length+(trs.length===1?' Stelle':' Stellen')+' bis hier auf passt';stUnten()}
function stKapPasst(){const h=stKap();if(h)kapitelPasst(h,!h.dataset.ok)}
function woKnopf(){stUnten();const b=document.getElementById('wo-ok'),h=document.querySelectorAll('.buch h3[data-kap]')[kapAkt];if(!b||!h)return;const n=kapOffen(h);   // 4.1 (B)
 b.textContent=h.dataset.ok?'✓ K'+(kapAkt+1)+' geprüft':'✓ K'+(kapAkt+1)+' passt'+(n?' ('+n+' offen)':'');b.classList.toggle('ok',!!h.dataset.ok)}
function kapZeilen(){const hs=[...document.querySelectorAll('.buch h3[data-kap]')];
 return hs.map((h,i)=>[h,i]).sort((a,b)=>(b[0].dataset.merk?1:0)-(a[0].dataset.merk?1:0)).map(([h,i])=>{const p=h.nextElementSibling;
  const n=new Set([...(p?p.querySelectorAll('mark.ab:not(.weg)'):[])].filter(m=>!erledigt(zeileVon(m))).map(m=>m.dataset.nr)).size;
  if(VOR){const g=(VD.gehoert[h.dataset.kap]||[]).reduce((s,[x,y])=>s+y-x+1,0),q=p&&p._n?Math.min(100,Math.round(g*100/p._n)):0;   // 4.2 (V): gehört statt offen
   return '<div class="kz'+(q>=90?' ok':'')+(i===kapAkt?' akt':'')+'"><a href="#" data-k="'+i+'">K'+(i+1)+' · '+esc(h.dataset.kap)+'</a><span style="color:'+(q>=90?'#2e7d32':'inherit')+'">'+(q>=90?'✓ gehört':q?q+' %':'')+'</span></div>'}
  return '<div class="kz'+(h.dataset.ok?' ok':'')+(i===kapAkt?' akt':'')+'"><a href="#" data-k="'+i+'">'+(h.dataset.merk?'⚑ ':'')+'K'+(i+1)+' · '+esc(h.dataset.kap)+'</a><span>'+(n?n+' offen':'')+'</span><button data-kok="'+i+'">'+(h.dataset.ok?'✓ geprüft':'✓ passt')+'</button></div>'}).join('')}
function weiterNur(art,sprache){aus=new Set(art?ARTEN.filter(a=>a!==art):['korr']);spr=sprache||null;filtern();naechste()}   // 4.1 (N, F): ohne Angabe = alle zeigen
const ARTEN=['anders','fehlt','unsicher','pause','fremd','korr'];   // 3.9.21: Klick = nur diese Art · nochmals = alle (ohne korrigierte)
document.querySelectorAll('#oben button.f').forEach(b=>b.onclick=()=>{const f=b.dataset.f,nur=ARTEN.every(a=>a===f?!aus.has(a):aus.has(a));
 aus=new Set(nur?['korr']:ARTEN.filter(a=>a!==f));filtern()});
document.querySelectorAll('#oben button.s').forEach(b=>b.onclick=()=>{spr=spr===b.dataset.s?null:b.dataset.s;filtern()});   // K4: nur diese Sprache
// 3.9.24 (K3): Tastatur – ↵ passt + weiter · Leertaste nochmals · e korrigieren · → nächste
document.addEventListener('keydown',e=>{if(e.target.closest('input,textarea')||e.metaKey||e.ctrlKey||e.altKey)return;
 const tr=akt&&document.querySelector('#ab tr[data-nr="'+akt.dataset.nr+'"]');
 if(e.key==='Enter'&&pop.querySelector('.vs-ok:not([disabled])')){e.preventDefault();vsGut();return}   // 4.2 (V)
 if(EINFACH&&e.key==='ArrowLeft'){e.preventDefault();vsZurueck();return}   // 4.4.7
 if((e.key===','||e.key==='.')&&VERS.o&&VERS.o===pop.dataset.o&&VERS.l.length>1){e.preventDefault();versGehe(e.key==='.'?1:-1);return}   // 4.5 (V5)
 if(e.key==='ArrowRight'||(e.key==='Enter'&&!tr)){e.preventDefault();naechste()}
 else if(e.key==='Enter'&&tr){e.preventDefault();passt(tr,true)}
 else if(e.key===' '){e.preventDefault();toggle()}   // 3.9.29 (A7): Leertaste = Pause/weiter
 else if(e.key==='e'&&(pop.dataset.o||tr)){e.preventDefault();setzen(pop.dataset.o||tr.dataset.o,'p')}
 else if(e.key==='k'){e.preventDefault();kapSprung()}   // 4.1 (J): Kapitel-Sprungliste
 else if(e.key==='n'){e.preventDefault();naechsterSatz()}   // 4.1 (N): nächster Satz
 else if(e.key==='b'){e.preventDefault();bisHierPasst()}   // 4.1 (T): bis hier passt
 else if(e.key==='K'){e.preventDefault();stKapPasst()}   // 4.1 (T): Kapitel passt
 else if(e.key==='s'&&(akt||letztesWort)){e.preventDefault();satzSpielen(letztesWort||akt.querySelector('.w')||akt)}});   // 4.1: s = der zuletzt gespielte Satz
let akt=null;                                    // zuletzt angesprungene Markierung (bleibt auch nach ✓ passt im Text)
const uebersprungen=new Set();
// 4.3 (H): Hinweis aus dem Vorhören in der Station – und das passende Werkzeug leuchtet
function vsInfo(w){if(!w||!/\bvs[12]\b/.test(w.className))return null;const p=w.closest('p'),kap=kapVon(p),e=(VD.schlecht[kap]||[]).find(x=>x[0]<=w._i&&w._i<x[1]);return e?{e,p}:null}
function vsText(w){const v=vsInfo(w);if(!v||!v.e[3])return '';return [...v.p.querySelectorAll('.w')].filter(x=>x._i>=v.e[0]&&x._i<v.e[1]&&x._i%1===0).map(x=>x.textContent).join(' ')}
function vsHinweis(){const v=vsInfo(letztesWort);if(!v)return '';const [a,b,st,art]=v.e;
 if(art==='p'){const o=pop.dataset.o;if(o&&!VORSCHLAG[o])VORSCHLAG[o]=o.includes(' ')?o.replace(' ','. [pause] '):o+' [pause]'}   // ✎ startet mit dem Pausen-Vorschlag
 return '<div class="vs-hinweis vs'+st+'">Vorhören: <b>'+(VART[art]||'ganzer Satz')+'</b> · '+(st===2?'sehr schlecht':'schlecht')+'</div>'}
function vsWerkzeug(){pop.querySelectorAll('.tipp').forEach(x=>x.classList.remove('tipp'));const v=vsInfo(letztesWort);if(!v)return;const art=v.e[3];
 const sel=art==='a'||art==='b'?'button[data-a="i"]':art==='p'?'button[data-a="p"]':art==='f'?'#pop-kn button[data-a="fr"],#pop-kn button[data-a="en"],#pop-kn button[data-a="es-MX"],#pop-kn button[data-a="it"]':'';
 if(sel)pop.querySelectorAll(sel).forEach(x=>x.classList.add('tipp'))}
let vsGesehen=new Set();   // 4.2 (V): schlecht markierte Sätze kommen zuerst dran
function weiterSchlecht(){vsGesehen=new Set();naechste()}
const VERLAUF=[];   // 4.4.7: besuchte Stellen – ← zurück
function vsZurueck(){if(AKT_VS&&VERLAUF[VERLAUF.length-1]===AKT_VS)VERLAUF.pop();const v=VERLAUF.pop();
 if(!v){document.getElementById('meldung').textContent=' ← keine frühere Stelle';return}vsZeigen(v)}
function vsZeigen(v){AKT_VS=v;if(VERLAUF[VERLAUF.length-1]!==v)VERLAUF.push(v);if(VERLAUF.length>200)VERLAUF.shift();document.querySelectorAll('mark.ab.ziel').forEach(x=>x.classList.remove('ziel'));letztesWort=v;v.scrollIntoView({block:'center',behavior:'smooth'});
 gescrollt=Date.now()+9000;const mk=v.closest('mark.ab:not(.weg)');oeffnen(vsText(v)||v.dataset.regel||v.textContent,mk&&mk.dataset.nr);satzSpielen(v)}
const GEAENDERT=new Set();   // 4.4.1 (G2): in dieser Sitzung korrigierte Wörter – bleiben es auch nach dem automatischen Speichern
const VORHER={};   // 4.4.9 (A): Regel vor dieser Sitzung (undefined = keine) – ↶ vorher geht auch nach dem Speichern
const zurueckGeht=o=>!!ent[o]||(o in VORHER&&(VORHER[o]||'')!==(REGELN[o]||''));
const vsWs=(p,e)=>[...p.querySelectorAll('.w')].filter(x=>x._i>=e[0]&&x._i<e[1]).map(x=>x.textContent.toLowerCase());
const deckt=(o,ws)=>teile(o).every(t=>ws.includes(t.toLowerCase()));
function vsKorrigiert(){const w=letztesWort,i=w&&vsInfo(w);if(!i)return false;   // 4.4 (A): Wort der Stelle korrigiert (✎, Sprache, IPA) = erledigt
 Object.keys(ent).forEach(o=>GEAENDERT.add(o));const ws=vsWs(i.p,i.e);
 if(![...GEAENDERT].some(o=>deckt(o,ws)))return false;const kap=kapVon(i.p);
 VD.schlecht[kap]=(VD.schlecht[kap]||[]).filter(x=>x!==i.e);vsZeichnen();vdSenden();filtern();return true}
let AKT_VS=null;   // 4.4.3 (U3): Stelle, an der ich gerade bin – gilt auch, wenn ein Wort daneben angeklickt ist
const vsAkt=()=>(letztesWort&&vsInfo(letztesWort)&&letztesWort)||(AKT_VS&&vsInfo(AKT_VS)&&AKT_VS)||null;
function festLeiste(){const f=document.getElementById('st-fest');if(!f||!EINFACH)return;const o=pop.dataset.o||'',v=vsAkt();   // 4.4.3 (U1): immer gleiche Knöpfe unten
 f.innerHTML='<button class="klein" data-a="x"'+(zurueckGeht(o)?'':' disabled')+' title="eigene Änderung zurücknehmen – wie vorher">↶ vorher</button>'
  +'<button class="klein" data-a="l"'+(REGELN[o]&&!(ent[o]&&ent[o].a==='l')?'':' disabled')+' title="Regel löschen – das Wort wird normal gesprochen">🗑 normal</button>'
  +'<button class="vs-ok"'+(v?'':' disabled')+' onclick="vsGut()" title="klingt gut – Stelle erledigt (alle Stellen dieses Wortes), Regel als gut abgehakt, weiter (↵)">✓ gut, fertig</button>'}
async function vsGut(){const f=pop.querySelector('.pop-feld');if(f){const v=f.querySelector('input').value.trim();   // 4.5.2 (F4): Feld zuerst übernehmen
  if(v&&v!==f.dataset.start&&!ipaFalsch(v,f.dataset.a).length){ent[f.dataset.o]={a:f.dataset.a,p:v};zeigen()}f.remove()}
 const w=vsAkt(),i=w&&vsInfo(w);if(!i){naechste();return}if(w!==letztesWort){letztesWort=w}   // 4.4.1 (G1, G3): gut, fertig
 const o=pop.dataset.o,ws=vsWs(i.p,i.e),wort=!!o&&deckt(o,ws);
 if(Object.keys(ent).length){try{await speichern(true)}catch(x){}}
 let n=0;document.querySelectorAll('.buch h3[data-kap]').forEach(h=>{const l=VD.schlecht[h.dataset.kap];if(!l||!l.length||!h.nextElementSibling)return;
  VD.schlecht[h.dataset.kap]=l.filter(e=>{const weg=e===i.e||(wort&&e[3]&&deckt(o,vsWs(h.nextElementSibling,e)));if(weg)n++;return !weg})});
 if(wort&&(REGELN[o]||GEAENDERT.has(o))){const li=document.querySelector('#rg li[data-o="'+CSS.escape(o)+'"]');
  if(li)rgGut([li],true);else if(SERVER)try{await fetch('/gut',{method:'POST',body:JSON.stringify({o:[o],ok:true})})}catch(x){}}
 vsZeichnen();vdSenden();filtern();document.getElementById('meldung').textContent=' ✓ '+(wort?o:'Satz')+' gut'+(n>1?' ('+n+' Stellen)':'');naechste()}
function naechste(){if(!VOR){if(EINFACH&&vsKorrigiert())document.getElementById('meldung').textContent=' ✓ korrigiert – kommt beim Schlusslauf in den Ton';
  let v=[...document.querySelectorAll('.buch .w.vs-a')].find(w=>!vsGesehen.has(w));
  if(!v&&EINFACH&&document.querySelector('.buch .w.vs-a')){vsGesehen=new Set();v=document.querySelector('.buch .w.vs-a');   // 4.4: Runde fertig – wieder von vorn
   document.getElementById('meldung').textContent=' ↻ wieder von vorn ('+document.querySelectorAll('.buch .w.vs-a').length+' offen)'}
  if(v){vsGesehen.add(v);vsZeigen(v);return}}
 const ms=[...document.querySelectorAll('mark.ab:not(.aus):not(.weg)')].filter(m=>!erledigt(zeileVon(m)));   // 4.1 (W)
 const kk=x=>x.dataset.nr+'|'+(x.dataset.j||''),amEnde=akt&&ms.length&&!ms.some(x=>kk(x)!==kk(akt)&&(akt.compareDocumentPosition(x)&Node.DOCUMENT_POSITION_FOLLOWING));
 if(!ms.length||amEnde){const r=[...document.querySelectorAll('#ab tr[data-nr]')].find(t=>t.style.display!=='none'&&!t.classList.contains('dupl')&&!t.classList.contains('korr')&&!erledigt(t)
   &&!uebersprungen.has(t.dataset.nr)&&!document.querySelector('mark.ab[data-nr="'+t.dataset.nr+'"]:not(.weg)'));   // 4.1: Stelle ohne Markierung im Text
  if(r){uebersprungen.add(r.dataset.nr);const b=r.querySelector('button.ab-play,button.fr-play');if(b){r.scrollIntoView({block:'center'});b.click();return}}
  if(amEnde){uebersprungen.clear();akt=null;document.getElementById('meldung').textContent=' ↻ Buchende – wieder von vorn ('+OFFEN+' offen)'}}   // 4.1: Runde fertig, sichtbar
 if(!ms.length){const m=document.getElementById('meldung');
  if(!OFFEN){const alt=document.querySelectorAll('.alt-ton').length,n=Object.keys(ent).length;   // 4.1 (E): alles geprüft
   m.innerHTML='<b style="color:#2e7d32">✓ alles geprüft</b>'+(alt?' · '+alt+' Kapitel warten auf neuen Ton':'')+(SERVER?' <button onclick="beenden()">⏹ beenden</button> → im Menü 5 Schlusslauf':' → im Menü 5 Schlusslauf')}   // 4.5.5 (E4)
  else m.innerHTML='Keine Stelle im Filter'+(spr?' ('+spr+')':'')+' · <button onclick="weiterNur()">alle zeigen ('+OFFEN+')</button>';   // 4.1 (F)
  pop.classList.remove('zu');return}
 const key=x=>x.dataset.nr+'|'+(x.dataset.j||''),m=(akt&&ms.find(x=>key(x)!==key(akt)&&(akt.compareDocumentPosition(x)&Node.DOCUMENT_POSITION_FOLLOWING)))||ms[0];
 document.querySelectorAll('mark.ab.ziel').forEach(x=>x.classList.remove('ziel'));akt=m;
 m.classList.add('ziel');m.scrollIntoView({block:'center',behavior:'smooth'});gescrollt=Date.now()+9000;   // 3.9.21: ~15 s ruhig
 {const w=m.querySelector('.w')||m,tr=document.querySelector('#ab tr[data-nr="'+m.dataset.nr+'"]');letztesWort=w;
  oeffnen((tr&&tr.dataset.o)||w.dataset.regel||w.textContent,m.dataset.nr)}   // Station zeigt die neue Stelle · 4.1 (W2): Wort der Stelle, nicht das erste Wort der Markierung
 if(m.dataset.art==='fremd'){satzSpielen(m.querySelector('.w')||m);return}
 const b=document.querySelector('#ab tr[data-nr="'+m.dataset.nr+'"] button.ab-play');if(!b)return;
 const k=document.querySelector('button.play[data-kap="'+CSS.escape(b.dataset.kap)+'"]'),t=+b.dataset.t;   // 3.9.25: läuft der Ton schon
 if(k&&!sp.paused&&!istNeu&&sp.dataset.k===k.dataset.src&&t>sp.currentTime-1&&t<sp.currentTime+25)return;      // und die Stelle kommt gleich: weiterlaufen
 b.click()}
// 4.2 (V): Vorhören – Wortnummern wie abhoeren (Zahlen zählen nicht), gehörte Bereiche und schlecht markierte Sätze
document.querySelectorAll('.buch p').forEach(p=>{let i=-1;p.querySelectorAll('.w').forEach(w=>{w._i=w.classList.contains('z')?i+.5:++i});p._n=i+1});
const kapVon=p=>p&&p.previousElementSibling&&p.previousElementSibling.dataset.kap;
const gehoert=(kap,a,b)=>(VD.gehoert[kap]||[]).some(([x,y])=>x<=a&&b<=y+1);
const schlecht=(kap,a,b)=>(VD.schlecht[kap]||[]).some(([v,bis])=>v<b&&a<bis);
function satzVonBis(w){const b=satzBereich(w);if(!b)return null;const p=w.closest('p');return {p,a:b.a,von:Math.ceil(b.a._i),bis:b.n?Math.ceil(b.n._i):p._n}}
function vsZeichnen(){document.querySelectorAll('.buch .w.vs1,.buch .w.vs2').forEach(w=>{w.classList.remove('vs1','vs2','vs-a');if(w.dataset.va!==undefined){delete w.dataset.va;w.removeAttribute('title')}});
 document.querySelectorAll('.buch h3[data-kap]').forEach(h=>{const l=VD.schlecht[h.dataset.kap];if(!l||!l.length)return;const ws=[...h.nextElementSibling.querySelectorAll('.w')];
  l.forEach(([a,b,st,art])=>{let erst=true;ws.forEach(w=>{if(w._i>=a&&w._i<b){w.classList.add('vs'+st);if(erst){w.classList.add('vs-a');erst=false;
   w.dataset.va=art||'';w.title='Vorhören: '+(VART[art]||'Satz')+' · '+(st===2?'sehr schlecht':'schlecht')}}})})})}
let vdNeu=false;
function vdSenden(beacon){vdNeu=true;if(!SERVER)return;const b=JSON.stringify(VD);if(beacon){navigator.sendBeacon('/vorhoeren',b);return}
 fetch('/vorhoeren',{method:'POST',body:b}).then(()=>{vdNeu=false}).catch(()=>{})}
setInterval(()=>{if(vdNeu)vdSenden()},4000);addEventListener('pagehide',()=>{if(vdNeu)vdSenden(true)});
function vsOk(){const w=letztesWort;if(!w)return;const kap=kapVon(w.closest('p'));VD.schlecht[kap]=(VD.schlecht[kap]||[]).filter(([a,b])=>!(a<=w._i&&w._i<b));
 vsZeichnen();vdSenden();filtern();document.getElementById('meldung').textContent=' ✓ Satz ok';naechste()}
vsZeichnen();
if(!VOR){   // Schritt 4: Fremdwörter in gut gehörten Sätzen nicht mehr zeigen (Abhör-Stellen erledigt der Server)
 document.querySelectorAll('mark.ab[data-art="fremd"]:not(.weg)').forEach(m=>{const ws=[...m.querySelectorAll('.w')].filter(w=>w._i%1===0);if(!ws.length)return;
  const kap=kapVon(m.closest('p')),a=ws[0]._i,b=ws[ws.length-1]._i+1;if(gehoert(kap,a,b)&&!schlecht(kap,a,b))m.classList.add('weg')});
 document.querySelectorAll('#ab tr[data-art="fremd"]').forEach(tr=>{if(document.querySelector('mark.ab[data-nr="'+tr.dataset.nr+'"]')&&!document.querySelector('mark.ab[data-nr="'+tr.dataset.nr+'"]:not(.weg)'))tr.classList.add('weg')})}
let vLetzt=null,vTempo=1;
function vorAb(w){const b=satzBereich(w);if(!b||!b.k){vMeld('kein Ton für dieses Kapitel – zuerst vertonen (2)');return}
 letztesWort=w;vLetzt=null;gescrollt=0;altSpielen(b.k,()=>Math.max(0,zeitVon(w)-.1),null);sp.playbackRate=vTempo;try{localStorage.setItem('hv-wo',kapVon(w.closest('p'))+'|'+w._i)}catch(e){}}
function vorSpur(i){const w=woerter[i];if(!w||w._i%1)return;const p=w.closest('p');
 if(vLetzt&&vLetzt.p===p&&w._i>vLetzt.w._i&&w._i-vLetzt.w._i<=4){const kap=kapVon(p),l=(VD.gehoert[kap]=VD.gehoert[kap]||[]);l.push([vLetzt.w._i,w._i]);
  l.sort((x,y)=>x[0]-y[0]);const m=[];for(const [x,y] of l){if(m.length&&x<=m[m.length-1][1]+1)m[m.length-1][1]=Math.max(m[m.length-1][1],y);else m.push([x,y])}
  VD.gehoert[kap]=m;vdNeu=true;for(let k=vLetzt.k;k<=i;k++)woerter[k].classList.add('gh');
  if(i%25===0){try{localStorage.setItem('hv-wo',kap+'|'+w._i)}catch(e){}vorStand()}}
 if(!vLetzt||vLetzt.w!==w)vLetzt={p,w,k:i}}
function kapGehoert(h){const p=h.nextElementSibling;return p&&p._n&&(VD.gehoert[h.dataset.kap]||[]).reduce((s,[x,y])=>s+y-x+1,0)>=.9*p._n}
function vorStand(){const e=document.getElementById('v-stand');if(!e)return;const alle=[...document.querySelectorAll('.buch h3[data-kap]')],hs=alle.filter(h=>h.querySelector('button.play'));   // 4.5.20 (Q1): nur Kapitel mit Ton
 const n1=Object.values(VD.schlecht).flat().filter(x=>x[2]===1).length,n2=Object.values(VD.schlecht).flat().filter(x=>x[2]===2).length;
 e.textContent='gehört '+hs.filter(kapGehoert).length+' / '+hs.length+' Kapitel · '+n1+' schlecht · '+n2+' sehr schlecht'+(alle.length>hs.length?' · '+(alle.length-hs.length)+' noch ohne Ton (Probe – ganzes Buch: hb → pb)':'');teileZeigen();vorFertig(hs,n1,n2)}
function vorFertig(hs,n1,n2){let f=document.getElementById('v-fertig');const ok=hs.length&&hs.every(kapGehoert);   // 4.5.24 (V5): alles gehört → Balken bleibt
 if(!ok){if(f)f.remove();return}
 if(!f){document.getElementById('vbar').insertAdjacentHTML('afterend','<div id="v-fertig"></div>');f=document.getElementById('v-fertig')}
 const n=n1+n2;f.innerHTML='<b>✓ Vorhören fertig</b> – '+hs.length+' / '+hs.length+' Kapitel gehört'+(n?' · '+n+(n===1?' Stelle':' Stellen')+' zum Korrigieren → im Menü <b>4 Hörprüfung</b>':' · nichts schlecht → im Menü weiter')
  +(SERVER?' <button onclick="vorBeenden()">⏹ fertig, schliessen</button>':' · Tab schliessen')}
async function vorBeenden(){try{if(SERVER){await fetch('/vorhoeren',{method:'POST',body:JSON.stringify(VD)});vdNeu=false;await fetch('/ende',{method:'POST',body:'{}'})}}catch(x){}
 sp.pause();document.body.classList.add('beendet');document.body.insertAdjacentHTML('beforeend','<div class="ende"><h2>✓ Vorhören fertig</h2><p>Alles gespeichert. Du kannst diesen Tab schliessen (⌘W bzw. Ctrl+W).</p><p>Weiter im Terminal: Hörbuch-Menü → <b>4 Hörprüfung</b>.</p></div>');scrollTo(0,0);
 document.title='Vorhören fertig';setTimeout(()=>{try{window.close()}catch(e){}},400)}
function vMeld(t){const e=document.getElementById('v-meld');if(e){e.textContent=t;clearTimeout(e._t);e._t=setTimeout(()=>e.textContent='',4000)}}
function vorMarke(st){const w=(!sp.paused&&woerter[jetztI])||letztesWort;if(!w||!w.closest('.buch p')){vMeld('zuerst ▶ abspielen');return}
 let b=satzVonBis(w);if(!b)return;
 if(!sp.paused&&zeitVon(w)-zeitVon(b.a)<1.3*vTempo){const ws=[...b.p.querySelectorAll('.w')],v=ws[ws.indexOf(b.a)-1];if(v){const b2=satzVonBis(v);if(b2)b=b2}}   // gerade neuer Satz: gemeint ist der davor
 const kap=kapVon(b.p),l=(VD.schlecht[kap]=VD.schlecht[kap]||[]),i=l.findIndex(x=>x[0]===b.von&&!x[3]);
 const weg=i>=0&&l[i][2]===st;if(weg)l.splice(i,1);else if(i>=0)l[i]=[b.von,b.bis,st];else l.push([b.von,b.bis,st]);
 vsZeichnen();vorStand();vdSenden();vMeld(weg?'Markierung weg':st===2?'⚠ sehr schlecht markiert':'⚠ schlecht markiert');
 const k=document.querySelector('#vbar .v'+st);if(k){k.classList.add('an');setTimeout(()=>k.classList.remove('an'),400)}}
// 4.3 (W, T): Hinweis-Fenster – nur sammeln, nichts ändern: Art (a b p f) + Stufe (1 2), mehrere Wörter = mit der Maus markieren
let vpopB=null,vpopArt='';
function vBereich(w){const sel=getSelection(),p=w.closest('p');let ws=[w];
 if(sel.rangeCount&&sel.toString().trim().includes(' ')){const r=sel.getRangeAt(0);ws=[...p.querySelectorAll('.w')].filter(x=>r.intersectsNode(x));if(!ws.length)ws=[w]}
 const echt=ws.filter(x=>x._i%1===0),a=echt.length?echt[0]._i:Math.ceil(w._i),b=echt.length?echt[echt.length-1]._i+1:a+1;
 return {p,kap:kapVon(p),a,b,text:ws.map(x=>x.textContent).join(' '),w:ws[0]}}
function vEintrag(kap,i){return (VD.schlecht[kap]||[]).find(x=>x[0]<=i&&i<x[1]&&x[3])}
function vpopAuf(w){const b=vBereich(w);getSelection().removeAllRanges();vpopB=b;const alt=vEintrag(b.kap,b.a);vpopArt=alt?alt[3]:'';
 let d=document.getElementById('vpop');if(!d){d=document.createElement('div');d.id='vpop';document.body.appendChild(d)}
 d.innerHTML='<div class="vp-k"><b>«'+esc(b.text)+'»</b><button class="vp-x" title="zu (Esc)">✕</button></div>'
  +'<div class="vp-z">'+Object.entries(VART).map(([k,t])=>'<button class="vp-art'+(vpopArt===k?' an':'')+'" data-art="'+k+'" title="Taste '+k+'"><u>'+t[0]+'</u>'+esc(t.slice(1))+'</button>').join('')+'</div>'
  +'<div class="vp-z"><button class="v1" data-st="1" title="Taste 1 – speichert und schliesst">1 schlecht</button><button class="v2" data-st="2" title="Taste 2 – speichert und schliesst">2 sehr schlecht</button>'
  +(alt?'<button class="vp-weg" title="Hinweis löschen">🗑</button>':'')+'</div>'
  +'<div class="vp-z"><button class="vp-pp" title="Pause / weiter (Leertaste)">'+(sp.paused?'▶ weiter':'⏸ anhalten')+'</button><button class="vp-ab" title="ab diesem Wort abspielen (↵ · Doppelklick aufs Wort)">▶ ab hier</button></div>';
 const r=b.w.getBoundingClientRect();d.style.display='block';d.style.top=(r.bottom+scrollY+6)+'px';d.style.left=Math.max(8,Math.min(r.left+scrollX,innerWidth-d.offsetWidth-16))+'px';
 gescrollt=Date.now()+600000;document.querySelectorAll('.w.vp-ziel').forEach(x=>x.classList.remove('vp-ziel'));
 [...b.p.querySelectorAll('.w')].filter(x=>x._i>=b.a&&x._i<b.b).forEach(x=>x.classList.add('vp-ziel'))}
function vpopZu(){const d=document.getElementById('vpop');if(d)d.style.display='none';vpopB=null;gescrollt=Date.now();document.querySelectorAll('.w.vp-ziel').forEach(x=>x.classList.remove('vp-ziel'))}
function vpopOffen(){const d=document.getElementById('vpop');return d&&d.style.display==='block'&&vpopB}
function vpopArtWahl(k){vpopArt=k;document.querySelectorAll('#vpop .vp-art').forEach(x=>x.classList.toggle('an',x.dataset.art===vpopArt))}
function vpopSpeichern(st){const b=vpopB;if(!b)return;const l=(VD.schlecht[b.kap]=VD.schlecht[b.kap]||[]);
 VD.schlecht[b.kap]=l.filter(x=>!(x[3]&&x[0]<b.b&&b.a<x[1]));if(st)VD.schlecht[b.kap].push([b.a,b.b,st,vpopArt||'a']);
 vsZeichnen();vorStand();vdSenden();vMeld(st?'⚠ '+b.text+': '+VART[vpopArt||'a']+' · '+(st===2?'sehr schlecht':'schlecht'):'Hinweis gelöscht');vpopZu()}
document.addEventListener('click',e=>{const d=e.target.closest('#vpop');if(!d)return;const t=e.target.closest('button');if(!t)return;
 if(t.classList.contains('vp-x'))vpopZu();else if(t.dataset.art)vpopArtWahl(t.dataset.art);else if(t.dataset.st)vpopSpeichern(+t.dataset.st);
 else if(t.classList.contains('vp-weg'))vpopSpeichern(0);else if(t.classList.contains('vp-pp')){toggle();t.textContent=sp.paused?'▶ weiter':'⏸ anhalten'}
 else if(t.classList.contains('vp-ab')){const w=vpopB.w;vpopZu();vorAb(w)}});
function vorLos(){let w=null;try{const [kap,i]=(localStorage.getItem('hv-wo')||'').split('|');const h=[...document.querySelectorAll('.buch h3[data-kap]')].find(x=>x.dataset.kap===kap);
  if(h)w=[...h.nextElementSibling.querySelectorAll('.w')].find(x=>x._i===+i)}catch(e){}
 if(!w){const h=[...document.querySelectorAll('.buch h3[data-kap]')].find(x=>!kapGehoert(x)&&x.querySelector('button.play'));w=h&&h.nextElementSibling.querySelector('.w')}
 if(w){w.scrollIntoView({block:'center'});vorAb(w)}else vMeld('✓ alles vorgehört – Tab schliessen, im Menü 4 Hörprüfung')}
function vorWeiterKapitel(){const hs=[...document.querySelectorAll('.buch h3[data-kap]')],i=hs.indexOf(altK.closest('h3'));
 const n=hs.slice(i+1).find(h=>h.querySelector('button.play'));if(!n){vMeld(hs.some(h=>!h.querySelector('button.play'))?'✓ alle vertonten Kapitel gehört (Probe – ganzes Buch: hb → pb) – Tab schliessen, im Menü 4':'✓ Buchende – Tab schliessen, im Menü 4 Hörprüfung');vdSenden();return}
 vLetzt=null;const w=n.nextElementSibling.querySelector('.w');if(w)vorAb(w)}
function vorSatz(r){const w=(!sp.paused&&woerter[jetztI])||letztesWort;if(!w)return vorLos();const b=satzBereich(w);if(!b)return;
 const ws=[...w.closest('p').querySelectorAll('.w')];let z;
 if(r>0)z=b.n;else{z=b.a;if(!sp.paused&&zeitVon(w)-zeitVon(b.a)<1.3*vTempo){const v=ws[ws.indexOf(b.a)-1];if(v)z=satzBereich(v).a}}
 if(z)vorAb(z);else if(r>0)vorWeiterKapitel()}
let jetztI=-1;
if(VOR){document.body.classList.add('vor');document.title='Vorhören – Hörbuch';document.getElementById('hilfe-link').href='/hilfe.html#Hörbuch-Ablauf';
 const o=document.getElementById('oben');o.insertAdjacentHTML('afterbegin','<div id="vbar"><b>Vorhören</b><button id="v-los" title="abspielen / Pause (Leertaste)">▶ / ⏸</button><span id="v-mit"></span>'
  +'<span class="tempo">'+[1,1.25,1.5,1.75,2].map(t=>'<button data-t="'+t+'"'+(t===1?' class="an"':'')+'>'+t+'×</button>').join('')+'</span>'
  +'<button class="v1" onclick="vorMarke(1)" title="Satz, der gerade läuft (oder eben fertig ist): schlecht – Taste 1 · nochmals = weg">1 schlecht</button>'
  +'<button class="v2" onclick="vorMarke(2)" title="Satz: sehr schlecht – Taste 2 · nochmals = weg">2 sehr schlecht</button>'
  +'<span id="v-stand"></span><span id="v-meld"></span>'
  +'<small>Klick auf ein Wort = Hinweis (Aussprache · Betonung · Pause · Fremdsprache, dann 1 / 2) · Doppelklick = ab hier · ␣ Pause · ← → Satz · 1 / 2 ohne Fenster = ganzer Satz · nichts = gut · k Kapitel · fertig: Tab zu</small></div>');
 [...o.childNodes].forEach(n=>{if(n.nodeType===3)n.remove()});document.getElementById('hoert').style.display='none';
 document.getElementById('v-mit').replaceWith(mit);mit.style.display='';document.getElementById('v-los').onclick=toggle;
 o.querySelectorAll('.tempo button').forEach(b=>b.onclick=()=>{vTempo=+b.dataset.t;sp.playbackRate=sp.defaultPlaybackRate=vTempo;
  o.querySelectorAll('.tempo button').forEach(x=>x.classList.toggle('an',x===b))});
 sp.addEventListener('play',()=>{sp.playbackRate=vTempo});
 document.querySelectorAll('.buch h3[data-kap]').forEach(h=>{const l=VD.gehoert[h.dataset.kap];if(!l)return;
  h.nextElementSibling.querySelectorAll('.w').forEach(w=>{if(l.some(([x,y])=>x<=w._i&&w._i<=y))w.classList.add('gh')})});
 vorStand();
 document.addEventListener('keydown',e=>{if(e.target.closest('input,textarea,select')||e.metaKey||e.ctrlKey||e.altKey)return;
  if(vpopOffen()){const g={'1':()=>vpopSpeichern(1),'2':()=>vpopSpeichern(2),'Escape':vpopZu,'q':vpopZu,'Enter':()=>{const w=vpopB.w;vpopZu();vorAb(w)},
    ' ':()=>{toggle();const t=document.querySelector('#vpop .vp-pp');if(t)t.textContent=sp.paused?'▶ weiter':'⏸ anhalten'}}[e.key]||(VART[e.key]&&(()=>vpopArtWahl(e.key)));
   if(g){e.preventDefault();e.stopImmediatePropagation();g()}return}
  const f={' ':toggle,'1':()=>vorMarke(1),'2':()=>vorMarke(2),'ArrowRight':()=>vorSatz(1),'ArrowLeft':()=>vorSatz(-1),'k':kapSprung}[e.key];
  if(e.key==='Escape'||e.key==='q'||f){e.preventDefault();e.stopImmediatePropagation();if(f)f()}},true)}
filtern();window.FB=true;
document.addEventListener('keydown',e=>{if(e.key==='Escape')zu();else if(e.key==='q'&&!e.target.closest('input,textarea')&&!e.metaKey&&!e.ctrlKey&&!e.altKey)pop.classList.toggle('zu')});   // 4.1 (E): Esc = einklappen · q = ein-/aufklappen
function kopieren(){const t=document.getElementById('zeilen').textContent;if(!t)return;const ok=()=>document.getElementById('meldung').textContent=' ✓ kopiert – in die Aussprache-Liste unter «KLINGEN FALSCH» einfügen (gleiche Wörter dort vorher löschen)';
 if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(ok);else{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();ok()}}
let autoT=null,autoLaeuft=false;   // 4.1 (A): automatisch speichern – 4 s nach dem letzten Entscheid, ohne Neuladen
function autoPlanen(){if(!SERVER)return;clearTimeout(autoT);if(Object.keys(ent).length)autoT=setTimeout(autoSpeichern,4000)}
async function autoSpeichern(){const f=document.activeElement;if(autoLaeuft||(f&&f.closest&&f.closest('.pop-feld'))){autoT=setTimeout(autoSpeichern,3000);return}
 autoLaeuft=true;try{await speichern(true)}catch(x){document.getElementById('meldung').textContent=' ✖ '+fehlerText(x)}autoLaeuft=false}
let speichernKette=Promise.resolve();   // 4.4.9 (E): alle Wege (auto, ✓ gut, 🔊 neu sprechen, 💾) speichern nacheinander
function speichern(still){const p=speichernKette.then(()=>speichernJetzt(still));speichernKette=p.catch(()=>{});return p}
async function speichernJetzt(still){if(still&&!Object.keys(ent).length)return;const snap=JSON.stringify(ent),eintraege=Object.entries(ent).map(([o,e])=>({o,zeile:zeile(o,e.a,e.p)}));
 const erl=new Set();document.querySelectorAll('#ab tr[data-nr]').forEach(tr=>{if(tr.dataset.art!=='fremd'&&tr.dataset.k&&!tr.classList.contains('weg')&&ent[tr.dataset.o])(gruppe[tr.dataset.g]||[tr]).forEach(t=>erl.add(t))});
 for(const t of erl)try{await fetch('/passt',{method:'POST',body:JSON.stringify({k:t.dataset.k})})}catch(x){}   // 4.1: entschiedene Stellen kommen nach dem Neuladen nicht wieder
 const r=await fetch('/speichern',{method:'POST',body:JSON.stringify({eintraege})}),j=await r.json();
 if(!j.ok){if(still)document.getElementById('meldung').textContent=' ✖ '+j.fehler;else alert('✖ '+j.fehler);return}
 if(!still){for(const k in ent)delete ent[k];sessionStorage.setItem('gespeichert',j.ok);neuLaden();return}
 const alt=JSON.parse(snap);for(const {o,zeile:z} of eintraege){GEAENDERT.add(o);if(!(o in VORHER))VORHER[o]=REGELN[o];   // 4.4.8 (F1): gespeichert = bleibt korrigiert bis zum Neu-Vertonen
 if(z.startsWith('#'))delete REGELN[o];else REGELN[o]=z;   // still: Seite bleibt, Stellen gelten als erledigt
  document.querySelectorAll('#ab tr[data-nr]').forEach(tr=>{if(tr.dataset.o===o){tr.classList.add('weg');document.querySelectorAll('mark.ab[data-nr="'+tr.dataset.nr+'"]').forEach(m=>m.classList.add('weg'))}});
  if(JSON.stringify(ent[o])===JSON.stringify(alt[o]))delete ent[o]}
 const gs=eintraege.filter(e=>!e.zeile.startsWith('#')).map(e=>e.o);if(gs.length)document.querySelectorAll('.buch h3+p').forEach(p=>gruen(p,gs));
 zeigen();filtern();if(popArgs)oeffnen(...popArgs);const zl=document.getElementById('zahl');zl.textContent='✓ automatisch gespeichert ('+eintraege.length+')';zl.className='gut'}
(()=>{const g=sessionStorage.getItem('gespeichert');if(g){sessionStorage.removeItem('gespeichert');const zl=document.getElementById('zahl');
 zl.textContent=g==="neu vertont"?"✓ neu vertont – die Korrekturen sind jetzt im Ton":"✓ gespeichert · s = anhören";zl.className='gut';zl.title=g}})();
async function stand(){if(!SERVER)return;try{const j=await (await fetch('/stand',{method:'POST',body:'{}'})).json(),m=document.getElementById('meldung');   // 3.9.29 (V5)
 if(j.laeuft){m.textContent=' ⏳ vertont neu (F0): '+j.zeile;setTimeout(stand,3000);return}
 if(j.info)m.textContent=' '+j.info;
 if(j.fertig&&sessionStorage.getItem('vertont')==='warte'&&(j.info||'').startsWith('✖')){sessionStorage.removeItem('vertont');sessionStorage.removeItem('spielen');return}   // 4.0 (K): Fehler stehen lassen
 if(j.fertig&&sessionStorage.getItem('vertont')==='warte'){sessionStorage.removeItem('vertont');
  if(Object.keys(ent).length)m.textContent=' ✓ neu vertont – Seite neu laden (F5), wenn du gespeichert hast';else{sessionStorage.setItem('gespeichert','neu vertont');neuLaden()}}}catch(e){}}
// 4.0 (P): Proben im Browser anhören · ✓ nehmen = Regel {ipa: …} wie ein Entscheid
document.querySelectorAll('button.pr-sp').forEach(b=>{if(!SERVER){b.style.display='none';return}b.onclick=async()=>{const li=b.closest('li'),t=li.dataset.t,m=document.getElementById('meldung');
 document.querySelectorAll('.proben li.jetzt').forEach(x=>x.classList.remove('jetzt'));li.classList.add('jetzt');m.textContent=' ⏳ Probe …';sp.pause();
 try{const r=await fetch('/satz',{method:'POST',body:JSON.stringify({text:t,extra:Object.entries(ent).map(([o,e])=>zeile(o,e.a,e.p))})});
  if(!r.ok){m.textContent=' ✖ '+((await r.json()).fehler||r.status);return}neuSpielen(await r.blob(),'Probe: '+t.slice(0,40));m.textContent=' ▶ Probe: '+t.slice(0,60)}catch(x){m.textContent=' ✖ '+fehlerText(x)}}});
document.querySelectorAll('button.pr-ok').forEach(b=>b.onclick=()=>{ent[b.dataset.o]={a:'i',p:b.dataset.p};zeigen();
 b.closest('ul').querySelectorAll('li').forEach(x=>x.classList.remove('gewaehlt'));b.closest('li').classList.add('gewaehlt');
 document.getElementById('meldung').textContent=' ✓ '+b.dataset.o+' übernommen – 💾 speichern'});
// 4.1 (K, A): ✓ Kapitel passt – offene Stellen des Kapitels auf passt, Kapitel als geprüft merken (nochmals = wieder offen)
document.getElementById('kap-liste').addEventListener('toggle',kapListe);
const kapKlick=e=>{const a=e.target.closest('a[data-k]'),b=e.target.closest('button[data-kok]');const hs=document.querySelectorAll('.buch h3[data-kap]');
 if(a){e.preventDefault();document.getElementById('kap-sprung').style.display='none';oben(hs[+a.dataset.k]);gescrollt=Date.now()+9000;
  if(VOR){const w=hs[+a.dataset.k].nextElementSibling.querySelector('.w');if(w)vorAb(w)}}
 if(b)kapitelPasst(hs[+b.dataset.kok]);if(a)document.getElementById('kap-sprung').style.display='none'};
document.getElementById('kap-inhalt').addEventListener('click',kapKlick);document.getElementById('kap-sprung').addEventListener('click',kapKlick);
document.getElementById('wo').addEventListener('click',e=>{const b=e.target.closest('#wo-ok');if(b){const h=document.querySelectorAll('.buch h3[data-kap]')[kapAkt];if(h)kapitelPasst(h,true);return}kapSprung()});   // Klick auf «K20 · Name» oben = Sprungliste
// 4.1 (M): eigene Marken «⚑ muss ich noch machen»
const wortKey=w=>{const p=w.closest('p'),h=p&&p.previousElementSibling;return h&&h.dataset.kap?'W|'+h.dataset.kap+'|'+[...p.querySelectorAll('.w')].indexOf(w)+'|'+w.textContent:null};
(()=>{for(const k of MERK){const t=k.split('|');const h=[...document.querySelectorAll('.buch h3[data-kap]')].find(x=>x.dataset.kap===t[1]);if(!h)continue;
 if(t[0]==='K'){h.dataset.merk='1';continue}const ws=[...h.nextElementSibling.querySelectorAll('.w')];
 const w=ws[+t[2]]&&ws[+t[2]].textContent===t[3]?ws[+t[2]]:ws.find(x=>x.textContent===t[3]);if(w){w.classList.add('merk');w.dataset.mk=k}}})();
document.querySelectorAll('.buch h3[data-merk] .kap-merk').forEach(b=>b.textContent='⚑ gemerkt');
async function merkSenden(k,ok){if(!SERVER)return true;try{return (await (await fetch('/merken',{method:'POST',body:JSON.stringify({k,ok})})).json()).ok}catch(x){document.getElementById('meldung').textContent=' ✖ '+fehlerText(x);return false}}
async function merken(){const w=letztesWort||wortFuer(pop.dataset.o||'');if(!w)return;const ok=!w.classList.contains('merk'),k=w.dataset.mk||wortKey(w);if(!k)return;
 if(!await merkSenden(k,ok))return;w.classList.toggle('merk',ok);if(ok){w.dataset.mk=k;MERK.add(k)}else{delete w.dataset.mk;MERK.delete(k)}
 document.getElementById('meldung').textContent=ok?' ⚑ gemerkt: '+w.textContent:' ✓ erledigt: '+w.textContent;if(popArgs)oeffnen(...popArgs);filtern()}
document.querySelectorAll('button.kap-merk').forEach(b=>b.onclick=async()=>{const h=b.closest('h3'),ok=!h.dataset.merk,k='K|'+h.dataset.kap;
 if(!await merkSenden(k,ok))return;if(ok){h.dataset.merk='1';b.textContent='⚑ gemerkt'}else{delete h.dataset.merk;b.textContent='⚑ merken'}filtern()});
function weiterMeine(){const ls=[...document.querySelectorAll('.buch .w.merk, .buch h3[data-merk]')];if(!ls.length)return;
 const ref=letztesWort,x=(ref&&ls.find(e=>e!==ref&&(ref.compareDocumentPosition(e)&Node.DOCUMENT_POSITION_FOLLOWING)))||ls[0];
 const w=x.tagName==='H3'?x.nextElementSibling.querySelector('.w'):x;if(!w)return;letztesWort=w;
 (x.tagName==='H3'?x:w).scrollIntoView({block:'center',behavior:'smooth'});gescrollt=Date.now()+9000;const mk=w.closest('mark.ab');
 oeffnen(w.dataset.regel||w.textContent,mk&&mk.dataset.nr);satzSpielen(w)}
async function kapitelPasst(h,weiter){const p=h.nextElementSibling,m=document.getElementById('meldung'),kap=h.dataset.kap;
 if(h.dataset.ok){if(!confirm('Kapitel «'+kap+'» wieder als offen markieren?'))return;
  const j=await (await fetch('/geprueft',{method:'POST',body:JSON.stringify({kap,ok:false})})).json();if(j.ok){delete h.dataset.ok;filtern()}return}
 const trs=[...new Set([...p.querySelectorAll('mark.ab:not(.weg)')].map(x=>document.querySelector('#ab tr[data-nr="'+x.dataset.nr+'"]'))
   .concat([...document.querySelectorAll('#ab tr[data-nr] button.ab-play')].filter(b=>b.dataset.kap===kap).map(b=>b.closest('tr'))))].filter(tr=>tr&&!tr.classList.contains('dupl')&&!erledigt(tr));
 if(trs.length&&!confirm(trs.length+(trs.length===1?' offene Stelle':' offene Stellen')+' in «'+kap+'» auf passt setzen?'))return;
 try{for(const tr of trs)await passt(tr,false);
  const j=await (await fetch('/geprueft',{method:'POST',body:JSON.stringify({kap,ok:true})})).json();
  if(j.ok){h.dataset.ok='1';if(VD.schlecht[kap]){delete VD.schlecht[kap];vsZeichnen();vdSenden()}filtern();m.textContent=' ✓ '+kap+' geprüft'+(Object.keys(ent).length?' · 💾 speichern nicht vergessen':'');
   if(weiter){akt=h;naechste()}}}catch(x){m.textContent=' ✖ '+fehlerText(x)}}   // 4.1 (C): weiter zur nächsten offenen Stelle
document.querySelectorAll('button.kap-ok').forEach(b=>b.onclick=()=>kapitelPasst(b.closest('h3')));
sp.addEventListener('ended',()=>{if(VOR&&!istNeu&&altK){vorWeiterKapitel();return}
 if(istNeu||!altK)return;const h=altK.closest('h3');if(!h||h.dataset.ok)return;   // 4.1 (D): Kapitel fertig gehört
 const m=document.getElementById('meldung');m.innerHTML='Kapitel fertig gehört – <button id="kap-ende">✓ Kapitel passt</button>';pop.classList.remove('zu');
 document.getElementById('kap-ende').onclick=()=>kapitelPasst(h,true)});
if(SERVER&&!window.chrome&&!sessionStorage.getItem('tipp-chrome')){sessionStorage.setItem('tipp-chrome','1');   // 4.1: anderer Browser
 document.getElementById('meldung').insertAdjacentHTML('afterend','<small class="tipp-chrome" style="display:block;opacity:.7">Tipp: Chrome, Brave oder Vivaldi zeigen den Player ganz farbig.</small>')}
addEventListener('load',()=>{let w=null;try{w=localStorage.getItem('hp-wo')}catch(e){}const mk=w&&document.querySelector('mark.ab[data-nr="'+CSS.escape(w)+'"]');if(mk&&!akt)akt=mk});   // 4.1: → weiter geht nach dem Neustart ab der letzten Stelle weiter, nicht wieder von vorn
// 4.1 (S): da weitermachen, wo ich war
addEventListener('load',()=>{let w=null;try{w=localStorage.getItem('hp-wo')}catch(e){}if(!w||sessionStorage.getItem('spielen'))return;
 const mk=document.querySelector('mark.ab[data-nr="'+CSS.escape(w)+'"]:not(.weg)');if(!mk||erledigt(zeileVon(mk)))return;
 const h=mk.closest('p')&&mk.closest('p').previousElementSibling,kn=h&&h.querySelector('.kn');
 const m=document.getElementById('meldung');m.innerHTML='<button id="da-weiter">↻ da weitermachen'+(kn?' ('+kn.textContent+' · '+w+')':'')+'</button>';
 document.getElementById('da-weiter').onclick=()=>hin(mk)});
// 4.0 (K): 🔊 neu sprechen – Ungespeichertes zuerst speichern, Kapitel neu (F0), danach Seite neu laden und abspielen
document.querySelectorAll('button.neu-sp').forEach(b=>b.onclick=async()=>{const m=document.getElementById('meldung');
 try{if(Object.keys(ent).length){await speichern(true);if(Object.keys(ent).length)return}   // 4.4.9 (E): gleicher Weg wie automatisch
  const j=await (await fetch('/kapitel',{method:'POST',body:JSON.stringify({kap:b.dataset.kap})})).json();
  if(j.fehler){m.textContent=' ✖ '+j.fehler;return}
  b.disabled=true;b.textContent='⏳ spricht …';sessionStorage.setItem('vertont','warte');sessionStorage.setItem('spielen',b.dataset.kap);stand()}catch(x){m.textContent=' ✖ '+fehlerText(x)}});
addEventListener('load',()=>{const sk=sessionStorage.getItem('spielen');if(!sk||sessionStorage.getItem('vertont'))return;sessionStorage.removeItem('spielen');
 const k=document.querySelector('button.play[data-kap="'+CSS.escape(sk)+'"]');if(!k)return;k.scrollIntoView({block:'center'});altSpielen(k,()=>0,null);
 setTimeout(()=>{if(sp.paused)document.getElementById('meldung').textContent=' ✓ neu gesprochen – ▶ mithören klicken'},1500)});
addEventListener('pagehide',()=>{if(SERVER)navigator.sendBeacon('/weg')});
async function beenden(){const m=document.getElementById('meldung');m.textContent=' ⏳ speichern und beenden …';   // 4.5.5 (E1–E3)
 try{if(Object.keys(ent).length)await speichern(true)}catch(x){}
 if(Object.keys(ent).length){m.textContent=' ✖ nicht gespeichert – nochmals ⏹ beenden';return}
 try{if(vdNeu&&SERVER)await fetch('/vorhoeren',{method:'POST',body:JSON.stringify(VD)});vdNeu=false;if(SERVER)await fetch('/ende',{method:'POST',body:'{}'})}catch(x){}
 const alt=document.querySelectorAll('.alt-ton').length;sp.pause();
 document.body.classList.add('beendet');document.body.insertAdjacentHTML('beforeend','<div class="ende"><h2>✓ Hörprüfung beendet</h2><p>Alles gespeichert. Du kannst diesen Tab schliessen (⌘W bzw. Ctrl+W).</p><p>Weiter im Terminal: Hörbuch-Menü'+(alt?' → <b>5 Schlusslauf</b> ('+alt+' Kapitel warten auf neuen Ton)':'')+'.</p></div>');scrollTo(0,0);
 document.title='Hörprüfung beendet';setTimeout(()=>{try{window.close()}catch(e){}},400)}
function neuLaden(){try{sessionStorage.setItem('hp-pos',JSON.stringify({y:scrollY,o:pop.dataset.o||'',nr:(popArgs&&popArgs[1])||''}));history.scrollRestoration='manual'}catch(e){}location.reload()}   // 4.1: nach 💾 am gleichen Ort bleiben
addEventListener('load',()=>{let p=null;try{p=JSON.parse(sessionStorage.getItem('hp-pos'));sessionStorage.removeItem('hp-pos')}catch(e){}if(!p)return;
 requestAnimationFrame(()=>{scrollTo(0,p.y);gescrollt=Date.now()+9000;try{history.scrollRestoration='auto'}catch(e){}});
 if(p.o)oeffnen(p.o,p.nr&&document.querySelector('#ab tr[data-nr="'+CSS.escape(p.nr)+'"]')?p.nr:null)});
function fehlerText(x){return String(x).includes('fetch')?'Hörprüfung läuft nicht mehr (Server aus) – im Hörbuch-Menü 4 neu starten, dann diesen Tab schliessen':x}   // 4.1
addEventListener('load',()=>{if(SERVER){fetch('/da',{method:'POST'});stand();setInterval(()=>fetch('/da',{method:'POST'}).catch(()=>{}),3000)}});   // 4.1: Puls alle 3 s – ein zweiter Tab zu beendet den Server nicht mehr   // 3.9.21: neu geladen = Server bleibt   // 3.9.18 (B1): Tab zu → Server aus
addEventListener('beforeunload',e=>{if(Object.keys(ent).length){e.preventDefault();e.returnValue=''}});   // 3.9.16: nichts verlieren
// 3.9.37 (K1): beim Scrollen oben zeigen, in welchem Kapitel man ist
(()=>{const hs=[...document.querySelectorAll('.buch h3')],wo=document.getElementById('wo');if(!hs.length)return;
 const nm=hs.map((h,i)=>{const t=(h.firstChild&&h.firstChild.textContent||'').trim();h.insertAdjacentHTML('afterbegin','<span class="kn">K'+(i+1)+'</span>');return t});
 let alt=-2;const zeig=()=>{const o=document.getElementById('oben').offsetHeight+10;let k=-1;
  hs.forEach((h,i)=>{if(h.getBoundingClientRect().top<o+40)k=i});
  const b=document.querySelector('.buch'),ende=b.getBoundingClientRect().bottom<o;if(ende)k=-1;
  if(k===alt)return;alt=k;if(k<0){wo.style.display='none';return}
  kapAkt=hs[k].dataset.kap?[...document.querySelectorAll('.buch h3[data-kap]')].indexOf(hs[k]):-1;
  wo.innerHTML='<b>K'+(k+1)+'</b><span>'+nm[k].replace(/[<&]/g,c=>c=='<'?'&lt;':'&amp;')+'</span>'+(kapAkt>=0?'<button id="wo-ok" title="dieses Kapitel ist gut – offene Stellen auf passt, dann weiter zum nächsten offenen Kapitel"></button>':'')+'<span class="rechts" id="wo-fort"></span>';fortschritt();kapListe();
  wo.style.display='flex';if(!popPos)popHoehe()};
 addEventListener('scroll',zeig,{passive:true});zeig()})();
</script></body></html>"""

if __name__ == "__main__":
    sys.exit(main())
