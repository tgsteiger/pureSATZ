#!/usr/bin/env python3
"""
leseprobe.py – Hörprobe aus der Leseprobe (pureSATZ ab 3.9.3): genau die Stellen der Leseprobe als ein Hörstück.
Aufruf über hoerbuch.py:  sh hb.sh leseprobe          (Menü hb → l)

Nimmt die fertigen Kapitel-MP3s (keine neuen Azure-Kosten) und die gebaute Leseprobe-PDF (sh build.sh leseprobe):
jedes Kapitel, das in der Leseprobe vorkommt, wird mit den Wortzeiten (….zeiten.json) genau beim letzten Wort der
Leseprobe abgeschnitten. Vorne die Ansage, hinten ein kurzer Abspann (HOERPROBE_ABSPANN in audio.conf, Azure, ein Satz).
Ergebnis in audio/verkauf/: <Buch>-Hoerprobe.mp3 (jeder Player, Qualität wie Paket «Standard») und <Buch>-Hoerprobe.m4b (mit Kapitelmarken).
"""
import difflib
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
try:                                                         # 4.5.11: Windows – Befehle in Meldungen für Windows
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import plattform as _pl  # noqa: E402
    _pl.windows_befehle()                                    # Linux/Mac: tut nichts
except ImportError:
    pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paket as P                                            # konf, quelle, titel, dauer, ffmpeg, cover, angaben

DATEN = P.DATEN
BASE = os.path.dirname(DATEN)
ABSPANN = "Ende der Hörprobe. {titel}. Von {autor}."           # Standard, eigener Text: HOERPROBE_ABSPANN in audio.conf


def wort(w):
    return re.sub(r"[^\w]", "", w.lower().replace("­", ""))


def seiten(pdf):
    """Text jeder Seite (pypdfium2, sonst pdftotext)."""
    try:
        import pypdfium2 as pdfium
        doc = pdfium.PdfDocument(pdf)
        out = [s.get_textpage().get_text_range() for s in doc]
        doc.close()
        return out
    except ImportError:
        pass
    if not shutil.which("pdftotext"):
        sys.exit("Zum Lesen der Leseprobe fehlt pypdfium2 (python3 motor/einrichten.py) oder pdftotext (poppler).")
    t = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True, text=True).stdout
    return t.split("\f")


def leseprobe_woerter(pdf):
    """Alle Wörter der Leseprobe bis «Ende der Leseprobe», ohne Inhaltsverzeichnis; Trennungen am Zeilenende verbunden."""
    woerter = []
    for t in seiten(pdf):
        if "Ende der Leseprobe" in t:
            break
        if len(re.findall(r"(?:\. ){4}", t)) >= 3:          # Inhaltsverzeichnis (Punktlinien)
            continue
        t = re.sub(r"[­\u0002]\s*", "", t)
        t = re.sub(r"(\w)-\s*\r?\n\s*(\w)", r"\1\2", t)     # Trenn-|strich am Zeilenende
        woerter += [w for w in map(wort, t.split()) if w]
    return woerter


def kapitel_woerter(zeiten):
    """(Wort, Zeit) aus …zeiten.json – Einträge mit mehreren Wörtern («im Jahr 1974») einzeln."""
    out = []
    for t, s in json.load(open(zeiten, encoding="utf-8")):
        out += [(w, t) for w in map(wort, str(s).split()) if w]
    return out


def ausschnitt(kw, lw):
    """(von, bis) = Index des ersten und letzten Kapitelworts, das in der Leseprobe steht – sonst None."""
    a = [w for w, _ in kw]
    if not a:
        return None
    m = difflib.SequenceMatcher(None, a, lw, autojunk=False)
    min_block = 4 if len(a) >= 12 else max(2, len(a) // 2)
    bloecke = [b for b in m.get_matching_blocks() if b.size >= min_block]
    treffer = sum(b.size for b in bloecke)
    if not bloecke or treffer < (25 if len(a) >= 60 else max(3, int(len(a) * 0.6))):
        return None
    von, bis = bloecke[0].a, bloecke[-1].a + bloecke[-1].size - 1
    return (0 if von <= 12 else von), bis


def abspann_mp3(conf, tmp):
    """Abspann-Satz mit der Buchstimme (probe-azure.py) – None, wenn Azure nicht geht."""
    text = (conf.get("HOERPROBE_ABSPANN") or ABSPANN).format(
        titel=os.environ.get("HB_TITEL", ""), autor=os.environ.get("HB_AUTOR", ""))
    if not os.environ.get("AZURE_SPEECH_KEY"):
        print("  (kein Azure-Schlüssel – ohne Abspann)")
        return None
    txt = os.path.join(tmp, "_hoerprobe-abspann.txt")
    saetze = re.split(r"(?<=[.!?])\s+(?=[A-ZÄÖÜ«])", text)       # jeder Satz eine Zeile = Absatzpause dazwischen
    open(txt, "w", encoding="utf-8").write("\n\n".join(saetze) + "\n")
    vorher = set(glob.glob(os.path.join(DATEN, "_hoerprobe-abspann-*.mp3")))
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe-azure.py"), txt],
                       cwd=DATEN, capture_output=True, text=True)
    neu = sorted(set(glob.glob(os.path.join(DATEN, "_hoerprobe-abspann-*.mp3"))) - vorher) or \
        sorted(glob.glob(os.path.join(DATEN, "_hoerprobe-abspann-*.mp3")), key=os.path.getmtime)
    if r.returncode or not neu:
        meldung = ((r.stdout + r.stderr).strip().splitlines() or [""])[-1][:100]
        print(f"  (Abspann ging nicht – ohne Abspann. {meldung})")
        return None
    ziel = os.path.join(tmp, "_abspann.mp3")
    shutil.move(neu[-1], ziel)
    for f in glob.glob(os.path.join(DATEN, "_hoerprobe-abspann-*.mp3")):
        os.remove(f)
    print(f"  Abspann: «{text}»")
    return ziel


def main():
    conf, src = P.konf(), P.quelle(None)
    pdfs = [p for p in glob.glob(os.path.join(BASE, "ausgabe-normal", "*_Leseprobe.pdf"))]
    if not pdfs:
        sys.exit("Keine Leseprobe gefunden – zuerst bauen:  sh build.sh leseprobe")
    pdf = max(pdfs, key=os.path.getmtime)
    lw = leseprobe_woerter(pdf)
    mp3s = sorted(glob.glob(os.path.join(src, "*.mp3")))
    print(f"Hörprobe aus {os.path.basename(pdf)} · Stimme aus {os.path.basename(src)}/")
    teile = []                                               # (mp3, von_s, bis_s, titel, gekürzt)
    for f in mp3s:
        stamm = os.path.splitext(f)[0]
        name = os.path.basename(stamm).split("_", 1)[-1]
        if name == "Abspann":
            continue
        if name == "Ansage":
            teile.append((f, 0, P.dauer(f), "Ansage", False)); continue
        if not os.path.exists(stamm + ".zeiten.json"):
            continue
        kw = kapitel_woerter(stamm + ".zeiten.json")
        r = ausschnitt(kw, lw)
        if not r:
            continue
        von, bis = r
        ganz = P.dauer(f)
        start = 0 if von == 0 else max(0, kw[von][1] - 0.15)
        gekuerzt = bis < len(kw) - 1
        ende = (kw[bis + 1][1] - 0.05) if gekuerzt else ganz
        teile.append((f, start, ende, P.titel(f), gekuerzt))
        print(f"  {P.titel(f)[:50]:<50} {(ende - start) / 60:4.1f} Min." + ("  (bis Seitenende)" if gekuerzt else ""))
    if len(teile) < 2:
        sys.exit("In der Leseprobe keine vertonten Kapitel gefunden – stimmen Texte und MP3 (hb → t, v)?")
    a, bild = P.angaben(conf), P.cover(conf)
    eigenes = os.path.join(DATEN, conf.get("HOERPROBE_COVER") or "cover-hoerprobe.jpg")   # eigenes Bild «HÖRPROBE»
    if os.path.exists(eigenes):
        bild = eigenes
    qual = P.variante((conf.get("PAKET_KBIT", "vbr").split() or ["vbr"])[0])[0]   # 3.9.7: wie das Paket «Standard» (vbr) – klein fürs Web
    os.makedirs(P.ZIEL, exist_ok=True)
    name = f"{os.path.basename(BASE)}-Hoerprobe"
    tmp = tempfile.mkdtemp(prefix="_hoerprobe-", dir=DATEN)
    try:
        ab = abspann_mp3(conf, tmp)
        if ab:
            teile.append((ab, 0, P.dauer(ab), "Abspann", False))
        ein, filt, kap, t0 = [], [], [], 0.0
        for i, (f, s, e, t, kurz) in enumerate(teile):
            ein += ["-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", f]
            d = e - s
            fx = f"[{i}:a]aresample=44100,aformat=channel_layouts=mono"
            if kurz:                                         # am Seitenende sanft ausblenden, dann kurze Stille
                fx += f",afade=t=out:st={max(0, d - 0.6):.3f}:d=0.6,apad=pad_dur=1.2"
                d += 1.2
            filt.append(fx + f"[a{i}]")
            kap.append((t0, t0 + d, t)); t0 += d
        filt.append("".join(f"[a{i}]" for i in range(len(teile))) + f"concat=n={len(teile)}:v=0:a=1[a]")
        wav = os.path.join(tmp, "_alles.wav")
        P.ffmpeg(*ein, "-filter_complex", ";".join(filt), "-map", "[a]", wav)
        mp3 = os.path.join(P.ZIEL, name + ".mp3")
        P.ffmpeg("-i", wav, *P.bild_args(bild, 1), "-ac", "1", *qual, "-id3v2_version", "3",
                 "-metadata", f"title=Hörprobe: {a['album']}", "-metadata", f"album={a['album']}",
                 "-metadata", f"artist={a['artist']}", "-metadata", "genre=Hörbuch",
                 "-metadata", "comment=Gelesen von einer KI-Stimme", mp3)
        meta = os.path.join(tmp, "_kapitel.txt")
        esc = lambda s: re.sub(r"([=;#\\\n])", r"\\\1", s)
        with open(meta, "w", encoding="utf-8") as m:
            m.write(f";FFMETADATA1\ntitle={esc('Hörprobe: ' + a['album'])}\nartist={esc(a['artist'])}\n"
                    f"album={esc(a['album'])}\ngenre=Hörbuch\ncomment=Gelesen von einer KI-Stimme\n")
            for s, e, t in kap:
                m.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(s * 1000)}\nEND={int(e * 1000)}\ntitle={esc(t)}\n")
        m4b = os.path.join(P.ZIEL, name + ".m4b")
        P.ffmpeg("-i", wav, "-i", meta, *(["-i", bild] if bild else []), "-map", "0:a",
                 *(["-map", "2:v", "-c:v", "mjpeg", "-disposition:v", "attached_pic"] if bild else []),
                 "-map_metadata", "1", "-map_chapters", "1", "-c:a", "aac", "-b:a", "96k", "-ac", "1", "-f", "mp4", m4b)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"Fertig ({t0 / 60:.1f} Min.):  verkauf/{name}.mp3  ({os.path.getsize(mp3) / 1e6:.1f} MB)  ·  "
          f"verkauf/{name}.m4b (mit Kapiteln)")
    print(f"  Anhören:  {'afplay' if sys.platform == 'darwin' else 'mpv'} verkauf/{name}.mp3")   # 4.5.11 (M1): Mac = afplay
    return 0


if __name__ == "__main__":
    sys.exit(main())
