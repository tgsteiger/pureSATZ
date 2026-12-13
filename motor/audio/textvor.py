#!/usr/bin/env python3
"""textvor.py – bereitet einen Text zum Vorlesen auf, gleich für alle Stimmen (pureSATZ, Hörbuch, alle Systeme).
1:1-Nachbau von text-vorbereiten.sh (bis 3.8): Absätze je eine Zeile mit Satzpunkt, Aussprache-Regeln
(«Original = Aussprache», ganze Wörter, gross/klein egal), Jahreszahlen ausgeschrieben, « – » → «, ».
Im Code:  import textvor; textvor.vorbereiten(datei, daten, aussprache_datei)
Von Hand: AUDIO_DIR=… [AUSSPRACHE_DATEI=…] python3 textvor.py datei.txt
"""
import os
import re
import sys

ENC = dict(encoding="utf-8", errors="surrogateescape")
SATZENDE = re.compile(r"[.!?:;…\"»«)]$")
JAHRE = [(r"\b(1[1-9])00\b", r"\1 hundert"), (r"\b(1[1-9])0([1-9])\b", r"\1 hundert \2"),
         (r"\b(1[1-9])([1-9][0-9])\b", r"\1 hundert \2"), (r"\b2000\b", "zweitausend"),
         (r"\b200([1-9])\b", r"zweitausend \1"), (r"\b20([1-9][0-9])\b", r"zweitausend \1")]
WEB = re.compile(r"\b(?:https?://)?(?:[a-z0-9-]+\.)+(?:ch|com|de|org|net|info|at|eu|li)\b(?:/[\w/-]*\w)?", re.I)   # 3.9.37 (C)


def web(m):
    """Webadresse zum Vorlesen: «thomasgsteiger.ch/buch» → «thomasgsteiger Punkt c h Schrägstrich buch» (www, Endung buchstabiert)."""
    adr, _, pfad = re.sub(r"^https?://", "", m.group(0), flags=re.I).partition("/")
    teile = adr.split(".")
    teile = [" ".join(t) if t.lower() == "www" or i == len(teile) - 1 else t for i, t in enumerate(teile)]
    return " Punkt ".join(teile) + "".join(" Schrägstrich " + x for x in pfad.split("/") if x)


SPRACHTEIL = re.compile(r"(\{[a-z]{2,3}(?:-[A-Z]{2})?:[^{}]*\})")   # auch {ipa: …}
# 4.1 (R1): SSML-Bausteine für Kapitel (txt2mp3-azure.py) und Proben (probe-azure.py) – an EINEM Ort, damit beide gleich klingen
SPRACHEN = {"fr": "fr-FR", "en": "en-GB", "es": "es-ES", "it": "it-IT", "de": "de-DE"}
TRENN = re.compile(r"(&\w+;|\{[a-z]{2,4}(?:-[A-Z]{2})?:)|(?<=\w)([:;])\s+|\s+([·–—])\s+")


IPA_OK = re.compile("^[a-zæçðøħŋœɐɑɒɓɔɕɖɗɘəɚɛɜɞɟɠɡɢɣɤɥɦɧɨɪɫɬɭɮɯɰɱɲɳɴɵɶɸɹɺɻɼɽɾʀʁʂʃʄʈʉʊʋʌʍʎʏʐʑʒʔʕʘʙʛʜʝʞʟʡʢʤʧθχβ"
                    "ˈˌːˑ\u0329\u032f\u0303\u0361\u0306‿. ]*$")


def azure_hinweis(fehler):
    """4.5.14 (A1): verständlicher Hinweis zu einer Azure-Fehlermeldung, sonst ""."""
    f = str(fehler)
    if "401" in f or "Authentication" in f:
        return "→ Azure-Schlüssel oder Region stimmt nicht (neuer Computer? Schlüssel ganz kopiert?) – neu eintragen: Menü hb → m → az"
    if "429" in f or "quota" in f.lower():
        return "→ Azure-Kontingent aufgebraucht (F0 gratis: 0,5 Mio. Zeichen pro Monat) – auf S0 umschalten: Menü hb → fs"
    return ""


def ipa_sauber(ph):
    """4.4.2: Lautschrift aufräumen wie die Hörprüfung: : → ː · ' → ˈ · , → ˌ · klein · Bindestrich weg."""
    return re.sub(r'<[^>]*>|"|-', '', ph).replace(":", "ː").replace("'", "ˈ").replace(",", "ˌ").lower().strip().replace("ːː", "ː").replace("ä", "ɛ").replace("ö", "ø").replace("ü", "y")


def _ipa(m):
    """{ipa: …|Wort} → <phoneme>; ungültige Lautschrift → das Wort normal sprechen (Azure bricht sonst das ganze Kapitel ab)."""
    ph, wort = ipa_sauber(m.group(1)), m.group(2) or "x"
    return '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (ph, wort) if ph and IPA_OK.match(ph) else wort


def sprachen(text, haupt, rate, stimme=""):
    """SSML-Teil in <lang><prosody>. {fr: La Chaux-de-Fonds} aus der Aussprache-Liste wird ein eigener Teil in dieser Sprache
    (ab 2.72.4); <lang> nur bei Multilingual-Stimmen (ab 2.74). {ipa: la ˈbambələ|La Bambele} = Lautschrift (3.9.37).
    {hoch: Huch!} = höher und etwas langsamer – Ausruf, Überraschung (4.4.4)."""
    mehr = not stimme or "multilingual" in stimme.lower()
    text = re.sub(r"\{ipa:\s*([^{}|]+?)\s*(?:\|\s*([^{}]+?))?\s*\}", _ipa, text)
    text = re.sub(r"\{hoch:\s*([^{}]+?)\s*\}", r'<prosody pitch="+20%" rate="-10%">\1</prosody>', text)   # 4.4.4 (E2): Ausruf, Überraschung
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


def pausen(text, extrapause="2000ms", trennpause=""):
    """[pause] / [pause 3s] aus der Aussprache-Liste → <break>; trennpause: kurz nach «:», «;», «·», «–» im Satz (3.9.12)."""
    text = re.sub(r"\s*\[pause(?: (\d+) ?(ms|s))?\]\s*", lambda m: '<break time="%s"/>' % (m.group(1) + m.group(2) if m.group(1) else extrapause),
                  text, flags=re.I)
    if trennpause:
        text = TRENN.sub(lambda m: m.group(1) or (m.group(2) + '<break time="%s"/>' % trennpause if m.group(2)
                         else ' %s<break time="%s"/>' % (m.group(3), trennpause)), text)
    return text


KLASSEN = {"alpha": r"^\W\d_", "digit": r"\d", "alnum": r"^\W_", "space": r"\s", "upper": "A-ZÄÖÜ",
           "lower": "a-zäöüß", "punct": r"!-/:-@\[-`{-~", "blank": r" \t"}


def konf(daten):
    """audio.conf: NAME="wert" (wie hoerbuch.konf)."""
    conf = {}
    p = os.path.join(daten, "audio.conf")
    if os.path.exists(p):
        for z in open(p, encoding="utf-8"):
            m = re.match(r'^([A-Z0-9_]+)="([^"]*)"', z.strip())
            if m:
                conf[m.group(1)] = m.group(2)
    return conf


def bre(s):
    """Original aus der Aussprache-Liste (GNU-sed-Grundregex) → Python-Regex."""
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            n = s[i + 1]; i += 2
            if n in "(){}|+?":
                out.append(n)
            elif n.isdigit():
                out.append("\\" + n)
            elif n == "n":
                out.append("\n")
            elif n in "wWsSbB":
                out.append("\\" + n)
            elif n == "<":
                out.append(r"\b(?=\w)")
            elif n == ">":
                out.append(r"\b(?<=\w)")
            else:
                out.append(re.escape(n))
            continue
        if ch == "[":                                            # Klammerausdruck bis zum schliessenden ]
            j = i + 1
            if j < len(s) and s[j] == "^":
                j += 1
            if j < len(s) and s[j] == "]":
                j += 1
            while j < len(s) and s[j] != "]":
                j = s.index(":]", j) + 2 if s.startswith("[:", j) and ":]" in s[j:] else j + 1
            if j >= len(s):                                     # kein Ende: wörtlich
                out.append(re.escape(ch)); i += 1; continue
            innen = s[i + 1:j]
            neg = innen.startswith("^")
            innen = innen[1:] if neg else innen
            teile = re.split(r"(\[:[a-z]+:\])", innen)
            py = "".join(KLASSEN.get(t[2:-2], "") if t.startswith("[:") else
                         t.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]") for t in teile)
            out.append("[" + ("^" if neg else "") + py + "]")
            i = j + 1; continue
        if ch == "." :
            out.append(".")
        elif ch == "*" and out:
            out.append("*")
        else:
            out.append(re.escape(ch))
        i += 1
    return "".join(out)


def ersatz(s):
    """Aussprache aus der Liste (sed-Ersatz: & = Fundstelle, \\1 = Gruppe) → Funktion für re.sub."""
    teile, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            n = s[i + 1]; i += 2
            teile.append(int(n) if n.isdigit() else ("\n" if n == "n" else n))
            continue
        teile.append(0 if ch == "&" else ch)
        i += 1
    return lambda m: "".join(m.group(t) or "" if isinstance(t, int) else t for t in teile)


def regeln_lesen(pfad):
    """Wie sed -nE '/^[^#].*=/ s/^ *(.*[^ ]) *= *(.*[^ ]) *$/…/p' – (Regex, Ersatz) je Zeile."""
    regeln = []
    for z in open(pfad, **ENC).read().splitlines():
        if not re.match(r"[^#].*=", z):
            continue
        m = re.fullmatch(r" *(.*[^ ]) *= *(.*[^ ]) *", z)
        if m:
            try:
                regeln.append((re.compile(r"\b" + bre(m.group(1)) + r"\b", re.I), ersatz(m.group(2))))
            except re.error:
                pass
    return regeln


def absaetze(text):
    """sed '/^ *#/d' | awk 'BEGIN{RS=""} …': Absätze je eine Zeile, Satzpunkt am Ende."""
    strom = "".join(z + "\n" for z in text.split("\n")[:-1] if not re.match(r" *#", z))
    letzte = text.split("\n")[-1]
    if letzte and not re.match(r" *#", letzte):
        strom += letzte
    aus = []
    for r in re.split(r"\n\n+", strom.lstrip("\n")):
        r = r[:-1] if r.endswith("\n") else r
        if not r:
            continue
        r = re.sub(r"(?<![.!?:;…,\"»«)–—-])\n", ",\n", r).replace("\n", " ")   # 3.9.37 (Z): Zeilenende ohne Satzzeichen = kurze Pause
        aus.append(r if SATZENDE.search(r) else r + ".")
    return aus


def vorbereiten(datei, daten=None, aussprache_datei=None):
    """Text der Datei, fertig zum Vorlesen (Zeilen mit \\n, wie früher die Ausgabe von text-vorbereiten.sh)."""
    daten = daten or os.environ.get("AUDIO_DIR") or os.path.dirname(os.path.abspath(__file__))
    name = aussprache_datei or konf(daten).get("AUSSPRACHE", "")
    regeln_pfad = os.path.join(daten, name)
    if not os.path.exists(regeln_pfad):
        open(regeln_pfad, "a").close()                          # wie touch
    regeln = regeln_lesen(regeln_pfad)
    jahr = not re.search(r"^# *jahreszahlen *: *aus", open(regeln_pfad, **ENC).read(), re.I | re.M)
    zeilen = []
    for z in absaetze(open(datei, **ENC).read()):
        for rx, fn in regeln:                           # 3.9.37: Text in {en: …} bleibt, wie die Regel ihn gesetzt hat
            z = "".join(t if i % 2 else rx.sub(fn, t) for i, t in enumerate(SPRACHTEIL.split(z)))
        z = WEB.sub(web, z)                             # 3.9.37 (C): nach den Regeln – eigene Regeln für Adressen gehen vor
        z = re.sub(r"(\b[a-z] [a-z])/(?=\w)", r"\1, Schrägstrich ", z)   # «c h/buch» aus eigener Regel → «c h, Schrägstrich buch»
        z = re.sub(r"([.!?:;])\s*,(?=\s)", r"\1", z)    # «Vier., » → «Vier. » (Zeilenende-Komma nach Regel mit Punkt)
        if jahr:
            for rx, e in JAHRE:
                z = re.sub(rx, e, z)
        zeilen.append(re.sub(r" [–—] ", ", ", z))
    return "".join(z + "\n" for z in zeilen)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Aufruf: python3 textvor.py datei.txt")
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")
    sys.stdout.write(vorbereiten(sys.argv[1], None, os.environ.get("AUSSPRACHE_DATEI")))
