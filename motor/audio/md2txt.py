#!/usr/bin/env python3
"""md2txt.py – macht aus der Buch-MD je Kapitel eine vorlesbare txt-Datei (pureSATZ, Hörbuch, alle Systeme).
1:1-Nachbau von md2txt.sh (bash + awk, bis 3.8). Aufruf über hoerbuch.texte() oder von Hand mit denselben
Umgebungsvariablen wie früher:  MD=… ZIEL=… [TIEFE=3] [TABELLEN=lesen|kurz] [PLATZHALTER="{name}=Text;…"] python3 md2txt.py
"""
import os
import re
import sys

ENC = dict(encoding="utf-8", errors="surrogateescape")


def lies(pfad):
    """Zeilen wie awk: getrennt bei \\n, ohne leere Zeile nach dem letzten Zeilenende."""
    t = open(pfad, **ENC).read()
    z = t.split("\n")
    if t.endswith("\n"):
        z.pop()
    return z if t else []


def umwandeln(md, ziel, tiefe=3, tabellen="lesen", platzhalter=""):
    """Wie md2txt.sh. Gibt (Rückgabewert, Meldungszeilen) zurück."""
    if not os.path.isfile(md):
        return 1, [f"Nicht gefunden: {md}"]
    os.makedirs(ziel, exist_ok=True)
    if any(n.endswith(".txt") for n in os.listdir(ziel)):
        return 1, [f"{ziel} ist nicht leer – bitte leeren oder anderen Ordner angeben"]
    zr = ziel[:-1] if ziel.endswith("/") else ziel             # wie ${ZIEL%/}
    gesamt_pfad = f"{zr}/../buch.txt"
    entfernt_pfad = f"{zr}/../buch-entfernt.txt"
    maxt = int(tiefe)
    P = {}
    for a in (platzhalter.split(";") if platzhalter else []):
        q = a.find("=")
        if q >= 0:
            P[a[:q]] = a[q + 1:]
    zeilen = lies(md)

    # 1. Durchgang: tiefste Ebene (≤ TIEFE), die eine eigene Datei bekommt
    tief = 0
    for z in zeilen:
        if re.match(r"#+ ", z) and not re.match(r"#+ @", z):
            l = z.index(" ")
            if l <= maxt and l > tief:
                tief = l

    st = dict(datei="", fh=None, foto=False, ftitel="", ftxt="")
    c = {}
    oeffne = lambda p: open(p, "w", newline="\n", **ENC)
    gesamt = oeffne(gesamt_pfad)
    entfernt = oeffne(entfernt_pfad)

    def out(s):
        if st["fh"]:
            st["fh"].write(s + "\n")
        gesamt.write(s + "\n")

    def entf(nr, s):
        entfernt.write(f"{nr}: {s}\n")

    def punkt(s):
        return s if re.search(r"[.!?:;]$", s) else s + "."

    def ersetze(s):
        while True:                                             # Platzhalter
            m = re.search(r"\{[a-z-]+\}", s)
            if not m:
                break
            s = s[:m.start()] + P.get(m.group()[1:-1], "") + s[m.end():]
        while True:                                             # Bilder
            m = re.search(r"!\[[^\]]*\]\([^)]*\)", s)
            if not m:
                break
            t = re.sub(r"\].*$", "", m.group()[2:], count=1)
            s = s[:m.start()] + ("Bild: " + t + "." if t else "") + s[m.end():]
        while True:                                             # Links
            m = re.search(r"\[[^\]]*\]\([^)]*\)", s)
            if not m:
                break
            t = re.sub(r"\].*$", "", m.group()[1:], count=1)
            s = s[:m.start()] + t + s[m.end():]
        s = re.sub(r"\[\^[^\]]*\]", "", s)                       # Fussnoten-Verweise
        s = re.sub(r"<br */?>", " ", s)
        s = re.sub(r"<[^>]*>", "", s)
        return re.sub(r"\*\*|__|\*|`|\\", "", s)

    def zelle(s):
        s = re.sub(r"^ *\| *", "", s, count=1)
        s = re.sub(r" *\| *$", "", s, count=1)
        return re.split(r" *\| *", s) if s else []

    def neu(L, T, N):
        if st["fh"]:
            st["fh"].close()
        c[L] = c.get(L, 0) + 1
        for j in range(L + 1, 10):
            c[j] = 0
        fn = "%02d" % c.get(1, 0) + "".join(".%02d" % c.get(j, 0) for j in range(2, tief + 1))
        N = re.sub(r'[/:*?"<>|«»]', "", N)
        N = re.sub(r" +", "-", N)
        st["datei"] = f"{zr}/{fn}_{N}.txt"
        st["fh"] = oeffne(st["datei"])
        out(punkt(T)); out("")

    def fotoaus():
        if st["foto"] and st["datei"]:
            out("Bild: " + punkt(st["ftitel"]) + (" " + punkt(st["ftxt"]) if st["ftxt"] else "")); out("")
        st["foto"] = False; st["ftxt"] = ""

    yaml = code = kom = atsek = intab = False
    kopf = []
    for nr, z in enumerate(zeilen, 1):
        if nr == 1 and z == "---":
            yaml = True; continue
        if yaml:
            if z == "---":
                yaml = False
            continue
        if z.startswith("```"):
            code = not code; continue
        if code:
            continue
        if kom:
            if "-->" in z:
                kom = False
            continue
        if "<!--" in z and "-->" not in z:
            kom = True; continue
        z = re.sub(r"<!--[^>]*-->", "", z)

        # Bereich mit einem Satz
        if re.match(r"@DECORATE(-ABOVE)?-(REST|BOTTOM)[-A-Z0-9]* ", z):
            out(ersetze(re.sub(r"^[^ ]+ +", "", z, count=1))); continue

        # Bilder  #### @PICTURE-60 Titel  mit text: ...
        if re.match(r"#+ +@PICTURE([-0-9A-Z.]*)?( |$)", z) and "PICTURE-CREDITS" not in z:
            fotoaus()
            s = re.sub(r"^#+ +", "", z, count=1)
            ft = re.sub(r"^[^ ]+ *", "", s, count=1)
            st["ftitel"] = "" if ft == s else ft
            st["foto"] = True; continue
        if st["foto"] and re.match(r"[a-z]+: ", z):
            if z.startswith("text: "):
                st["ftxt"] = ersetze(re.sub(r"^text: *", "", z, count=1))
            continue
        if st["foto"]:
            fotoaus()

        # Überschriften
        if re.match(r"#+ ", z):
            l = z.index(" ")
            t = z[l + 1:]
            if t.startswith("@DEDICATION"):
                atsek = False; neu(l, "Widmung", "Widmung"); continue
            if t.startswith("@DECORATE-PAGE"):
                atsek = False
                s = re.sub(r"^@DECORATE-PAGE *", "", t, count=1)
                if st["datei"] and s:
                    out(punkt(ersetze(s))); out("")
                continue
            if t.startswith("@"):
                atsek = True; entf(nr, z); continue
            atsek = False
            t = re.sub(r" *\{[#.][^}]*\} *$", "", t, count=1)
            t = re.sub(r" *#+ *$", "", t, count=1)
            t = ersetze(t)
            teile = [p.strip(" ") for p in t.split("|")] if t else []
            teile = [p for p in teile if not re.fullmatch(r"[\w .-]+\.(jpe?g|png|gif|webp|svg|tiff?)", p, re.I)]   # 4.5.28 (P5): Teilbild ist kein Text
            t = ". ".join(p for p in teile if p)
            nm = " ".join(p for p in teile if p)
            intab = False
            if l > maxt:
                if st["datei"]:
                    out(""); out(punkt(t)); out("")
                continue
            neu(l, t, nm); continue
        if atsek:
            entf(nr, z); continue
        if not st["datei"]:
            continue                                            # Text vor 1. Überschrift

        # Steuerbefehle
        if re.match(r"@DECORATE-TEXT(-(UC|NORMAL|N|EBOOK|PRINT|SCREEN))? ", z):
            out(punkt(ersetze(re.sub(r"^[^ ]+ +", "", z, count=1)))); out(""); continue
        if re.match(r"@(DECORATE|ASIDE)(-(UC|NORMAL|N|EBOOK|PRINT|SCREEN))* ", z):
            out(ersetze(re.sub(r"^[^ ]+ +", "", z, count=1))); continue
        if z.startswith("@PORTRAIT"):
            s = re.sub(r"^[^|]*\| *", "", z, count=1)
            if s != z:
                out("Bild: " + punkt(ersetze(s))); out("")
            continue
        if z.startswith("@"):
            entf(nr, z); continue

        if re.match(r"\[\^[^\]]*\]:", z):
            continue                                            # Fussnoten-Text weglassen
        if re.match(r" *(---|\*\*\*|___) *$", z):
            out(""); continue

        # Zeitstrahl  "1974 | Text"  wird zu  "1974: Text."
        zi = z.find(" | ") + 1
        tabzeile = re.match(r" *\|", z) is not None
        if 1 < zi <= 25 and not tabzeile:
            out(punkt(ersetze(re.sub(r" *\| *", ": ", z, count=1)))); out(""); continue

        # Tabellen
        if not tabzeile:
            intab = False
        if tabzeile and re.fullmatch(r"[ |:-]+", z):
            continue
        if tabzeile:
            if not intab:
                intab = True; kopf = zelle(z)
                if tabellen == "kurz":
                    out("Tabelle.")
                continue
            if tabellen == "kurz":
                continue
            zz = zelle(z)
            s = ", ".join((kopf[i] if i < len(kopf) else "") + " " + zz[i] for i in range(len(zz)))
            out(punkt(ersetze(s))); out(""); continue

        # Normaler Text, Listen
        s, n = re.subn(r"^ *([-*+]|[0-9]+\.) +", "", z, count=1)
        if n:
            out(punkt(ersetze(s))); out(""); continue
        out(ersetze(s))
    fotoaus()
    for f in (st["fh"], gesamt, entfernt):
        if f:
            f.close()
    anzahl = sum(1 for n in os.listdir(ziel) if n.endswith(".txt"))
    return 0, [f"Fertig: {anzahl} Dateien in {ziel}", f"Prüfen: {gesamt_pfad} und {entfernt_pfad}"]


def main():
    e = os.environ.get
    rc, meldung = umwandeln(e("MD") or "../../buch.md", e("ZIEL") or "./txt-md", e("TIEFE") or "3",
                            e("TABELLEN") or "lesen", e("PLATZHALTER") or "")
    print("\n".join(meldung))
    return rc


if __name__ == "__main__":
    sys.exit(main())
