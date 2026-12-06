#!/usr/bin/env python3
"""
mockup.py – Werbebild des Buchs: Vorder- und Rückseite leicht gedreht, mit Schatten (pureSATZ ab 2.17).

Aus dem Lese-PDF (erste Seite = Vorderseite, letzte Seite = Rückseite) entsteht im Ausgabeordner
    <datei>_Mockup.jpg          quadratisch, 1600 × 1600 Pixel – für Webseite, Newsletter, Shop, Social Media
    <datei>_Vorderseite.jpg     nur die Vorderseite, gerade, mit Schatten (z. B. für die Startseite)

    <datei>_Shop-E-Book.jpg     Vorderseite auf einem Tablet (Shop-Bild E-Book), 1080 × 1080      (3.9.8)
    <datei>_Shop-PDF.jpg        Vorderseite als Blatt mit rotem «PDF» (Shop-Bild PDF)
    <datei>_Shop-Hoerbuch.jpg   Bild zum Hörbuch: Band-Foto oben, Porträt im Kreis, Titel, ▶ – Schablone
    <datei>_Shop-Hoerprobe.jpg  dasselbe mit «Hörprobe» und «Jetzt reinhören»
Entsteht automatisch bei «sh build.sh final» und «sh build.sh nur-pdf final»,
oder jederzeit aus dem vorhandenen PDF mit «sh build.sh mockup».
Variable «mockup-hintergrund: #E9EEF4, #C9D3DF» (oben, unten) ändert den Hintergrund.
Hörbuch-Bild: {shop-band}: Foto oben (z. B. Stadt, Landschaft) · {shop-portrait}: Foto im Kreis (beide aus bilder/);
ohne diese Fotos: oben Farbverlauf, im Kreis die Vorderseite. Unten {shop-website} (sonst {website}), Farbe {shop-farbe} (Standard #33609A).
"""
import os
import sys


def _seite(doc, i, breite):
    from PIL import Image
    s = doc[i]
    w, _ = s.get_size()
    im = s.render(scale=breite / w * 1.0).to_pil().convert("RGB")
    return im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS)


def _mit_schatten(seite, winkel, unschaerfe=26, versatz=(14, 22), deckkraft=95):
    """Seite drehen, darunter einen weichen Schatten. Gibt RGBA zurück."""
    from PIL import Image, ImageFilter
    rand = unschaerfe * 3
    w, h = seite.size
    maske = Image.new("L", (w, h), 255)
    gross = (w + 2 * rand, h + 2 * rand)
    schatten = Image.new("L", gross, 0)
    schatten.paste(Image.new("L", (w, h), deckkraft), (rand + versatz[0], rand + versatz[1]))
    schatten = schatten.filter(ImageFilter.GaussianBlur(unschaerfe))
    bild = Image.new("RGBA", gross, (0, 0, 0, 0))
    bild.paste(Image.merge("RGBA", (*Image.new("RGB", gross, (40, 50, 70)).split(), schatten)), (0, 0))
    bild.paste(seite.convert("RGBA"), (rand, rand), maske)
    return bild.rotate(winkel, resample=Image.BICUBIC, expand=True)


def _hintergrund(groesse, oben, unten):
    from PIL import Image
    spalte = Image.new("RGB", (1, groesse))
    for y in range(groesse):
        t = y / (groesse - 1)
        spalte.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(oben, unten)))
    return spalte.resize((groesse, groesse))


def _hex(h):
    h = h.strip().lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def erzeuge(pdf, hintergrund="#E9EEF4, #C9D3DF", groesse=1600):
    """Mockup und Vorderseite neben das PDF legen. Gibt die Pfade zurück."""
    import pypdfium2 as pdfium
    from PIL import Image
    doc = pdfium.PdfDocument(pdf)
    if len(doc) < 2:
        return []
    try:
        oben, unten = (_hex(x) for x in hintergrund.split(","))
    except ValueError:
        oben, unten = _hex("#E9EEF4"), _hex("#C9D3DF")
    breite = round(groesse * 0.42)
    vorne, hinten = _seite(doc, 0, breite), _seite(doc, len(doc) - 1, breite)

    bg = _hintergrund(groesse, oben, unten).convert("RGBA")
    h = _mit_schatten(hinten, 7)
    v = _mit_schatten(vorne, -3)
    xh = (groesse - round(h.width * 0.62) - v.width) // 2           # beide zusammen mittig
    bg.alpha_composite(h, (max(0, xh), max(0, (groesse - h.height) // 2 + round(groesse * 0.035))))
    bg.alpha_composite(v, (max(0, xh + round(h.width * 0.62)), max(0, (groesse - v.height) // 2 - round(groesse * 0.035))))
    stamm = os.path.splitext(pdf)[0]
    ziel = stamm + "_Mockup.jpg"
    bg.convert("RGB").save(ziel, quality=90, optimize=True)

    g2 = (round(breite * 1.5), round(vorne.height * 1.25))
    bg2 = _hintergrund(max(g2), oben, unten).crop((0, 0) + g2).convert("RGBA")
    v2 = _mit_schatten(vorne, 0)
    bg2.alpha_composite(v2, ((g2[0] - v2.width) // 2, (g2[1] - v2.height) // 2))
    ziel2 = stamm + "_Vorderseite.jpg"
    bg2.convert("RGB").save(ziel2, quality=90, optimize=True)
    return [ziel, ziel2]


FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def _schrift(name, groesse):
    from PIL import ImageFont
    try:
        return ImageFont.truetype(os.path.join(FONTS, name), groesse)
    except OSError:
        return ImageFont.load_default()


def _mitte(d, text, y, schrift, farbe, breite=1080, abstand=0):
    """Text waagrecht mittig (abstand = Sperrung in px pro Zeichen)"""
    w = sum(d.textlength(c, font=schrift) for c in text) + abstand * max(0, len(text) - 1)
    x = (breite - w) / 2
    for c in text:
        d.text((x, y), c, font=schrift, fill=farbe)
        x += d.textlength(c, font=schrift) + abstand


def _passend(d, text, schrift_name, groesse, max_breite):
    """Schriftgrösse verkleinern, bis der Text in max_breite passt"""
    while groesse > 20:
        f = _schrift(schrift_name, groesse)
        if d.textlength(text, font=f) <= max_breite:
            return f
        groesse -= 2
    return _schrift(schrift_name, groesse)


def _kreis(foto, d):
    from PIL import Image, ImageDraw, ImageOps
    f = ImageOps.fit(foto.convert("RGB"), (d, d), Image.LANCZOS, centering=(0.5, 0.4))
    m = Image.new("L", (d, d), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d - 1, d - 1), fill=255)
    return f, m


def shopbilder(pdf, angaben=None, hintergrund="#E9EEF4, #C9D3DF", bilder=None):
    """3.9.8: Shop-Bilder (E-Book, PDF, Hörbuch, Hörprobe), 1080 × 1080, neben das PDF. Gibt die Pfade zurück.
    angaben: titel, untertitel, autor, website, shop-band, shop-portrait, shop-farbe · bilder: Ordner bilder/ des Buchs"""
    import pypdfium2 as pdfium
    from PIL import Image, ImageDraw, ImageFilter
    a = angaben or {}
    doc = pdfium.PdfDocument(pdf)
    if len(doc) < 1:
        return []
    try:
        oben, unten = (_hex(x) for x in hintergrund.split(","))
    except ValueError:
        oben, unten = _hex("#E9EEF4"), _hex("#C9D3DF")
    try:
        blau = _hex(a.get("shop-farbe") or "#33609A")
    except ValueError:
        blau = _hex("#33609A")
    G, grau, gold, grund = 1600, (74, 85, 104), (181, 137, 61), (251, 249, 242)
    vorne = _seite(doc, 0, 760)
    stamm, fertig = os.path.splitext(pdf)[0], []

    def schatten(bild, box, r):
        sh = Image.new("L", bild.size, 0)
        x0, y0, x1, y1 = box
        ImageDraw.Draw(sh).rounded_rectangle([x0 + 14, y0 + 26, x1 + 14, y1 + 26], r, fill=110)
        bild.paste((140, 152, 178), (0, 0), sh.filter(ImageFilter.GaussianBlur(36)))

    def speichern(bild, name):
        z = stamm + name
        bild.resize((1080, 1080), Image.LANCZOS).save(z, quality=92, optimize=True)
        fertig.append(z)

    # E-Book: Tablet mit schwarzem Rahmen
    bg = _hintergrund(G, oben, unten)
    ch = 1020; cw = round(vorne.width * ch / vorne.height); c = vorne.resize((cw, ch), Image.LANCZOS)
    rand = 36; tw, th = cw + 2 * rand, ch + 2 * rand; x, y = (G - tw) // 2, 150
    schatten(bg, (x, y, x + tw, y + th), 70)
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([x, y, x + tw, y + th], 70, fill=(31, 33, 38))
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw, ch], 26, fill=255)
    bg.paste(c, (x + rand, y + rand), m)
    _mitte(d, "E-Book", y + th + 90, _schrift("Poppins-Regular.ttf", 66), grau, G)
    speichern(bg, "_Shop-E-Book.jpg")

    # PDF: Blatt mit rotem Etikett
    bg = _hintergrund(G, oben, unten)
    ch = 1000; cw = round(vorne.width * ch / vorne.height); c = vorne.resize((cw, ch), Image.LANCZOS)
    x, y = (G - cw) // 2, 170
    schatten(bg, (x, y, x + cw, y + ch), 6)
    bg.paste(c, (x, y))
    d = ImageDraw.Draw(bg); fb = _schrift("Poppins-Medium.ttf", 58)
    bw = d.textlength("PDF", font=fb) + 44; bx, by = x + cw - bw + 30, y + 40
    d.rectangle([bx, by, bx + bw, by + 78], fill=(200, 40, 40)); d.text((bx + 22, by + 4), "PDF", font=fb, fill="white")
    _mitte(d, "PDF", y + ch + 110, _schrift("Poppins-Regular.ttf", 66), grau, G)
    speichern(bg, "_Shop-PDF.jpg")

    # Hörbuch / Hörprobe: Band-Foto oben, Porträt im Kreis – ohne Fotos: Farbverlauf, Vorderseite im Kreis
    def foto(name):
        p = os.path.join(bilder or "", name or "")
        return Image.open(p) if name and bilder and os.path.isfile(p) else None
    band, portrait = foto(a.get("shop-band")), foto(a.get("shop-portrait"))
    for name, kap, knopf in (("_Shop-Hoerbuch.jpg", "HÖRBUCH", "Jetzt anhören"), ("_Shop-Hoerprobe.jpg", "HÖRPROBE", "Jetzt reinhören")):
        B = 1080
        bild = Image.new("RGB", (B, B), grund); d = ImageDraw.Draw(bild)
        if band is not None:
            from PIL import ImageOps
            bild.paste(ImageOps.fit(band.convert("RGB"), (B, 430), Image.LANCZOS, centering=(0.5, 0.35)), (0, 0))
        else:
            bild.paste(_hintergrund(B, oben, unten).crop((0, 0, B, 430)), (0, 0))
        if portrait is not None:
            k, m = _kreis(portrait, 308)
        else:                                               # Vorderseite statt Porträt
            k, m = _kreis(vorne.crop((0, 0, vorne.width, vorne.width)), 308)
        d.ellipse((B // 2 - 167, 268, B // 2 + 167, 268 + 334), fill=grund)        # heller Rand um den Kreis
        bild.paste(k, (B // 2 - 154, 281), m)
        d.ellipse((B // 2 - 167, 268, B // 2 + 167, 268 + 334), outline=gold, width=3)
        ziel_y = 640
        _mitte(d, kap, ziel_y, _schrift("Poppins-Medium.ttf", 22), gold, B, abstand=6)
        t = a.get("titel", "")
        ft = _passend(d, t, "Poppins-Medium.ttf", 72, 940)
        _mitte(d, t, ziel_y + 40, ft, blau, B)
        if a.get("untertitel"):
            _mitte(d, a["untertitel"], ziel_y + 130, _passend(d, a["untertitel"], "Lora-Italic.ttf", 30, 940), blau, B)
        if a.get("autor"):
            _mitte(d, a["autor"], ziel_y + 180, _schrift("Poppins-Regular.ttf", 26), (74, 69, 60), B)
        fk = _schrift("Poppins-Medium.ttf", 26); kw = d.textlength(knopf, font=fk) + 110
        kx, ky = (B - kw) / 2, ziel_y + 240
        d.rounded_rectangle([kx, ky, kx + kw, ky + 72], 36, outline=gold, width=3)
        d.ellipse([kx + 10, ky + 9, kx + 64, ky + 63], fill=blau)
        d.polygon([(kx + 30, ky + 22), (kx + 30, ky + 50), (kx + 52, ky + 36)], fill="white")
        d.text((kx + 82, ky + 18), knopf, font=fk, fill=blau)
        web = a.get("shop-website") or a.get("website", "")
        if web:
            _mitte(d, web.replace("https://", "").replace("www.", ""), ziel_y + 340, _schrift("Poppins-Medium.ttf", 24), gold, B, abstand=1)
        z = stamm + name
        bild.save(z, quality=92, optimize=True)
        fertig.append(z)
    return fertig


if __name__ == "__main__":
    # python3 motor/mockup.py <Lese-PDF>
    for p in erzeuge(sys.argv[1]) + shopbilder(sys.argv[1]):
        print("Mockup:", p)
