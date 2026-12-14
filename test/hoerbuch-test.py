#!/usr/bin/env python3
"""
hoerbuch-test.py – Hörbuch ohne Azure und ohne Ton (pureSATZ 4.5.11, läuft bei jedem «git push» auf Linux, Mac, Windows).

Legt ein Testbuch an, holt die Texte (hb texte), legt stille Kapitel-MP3 mit Wortzeiten dazu (statt Azure) und prüft:
  1 hb texte → txt-md/        2 Prüfseite fremdwoerter.html        3 Hörprüfung-Server: Seite, Wörter, MP3 mit Spulen
  4 zweite Hörprüfung beendet die alte (Port 8766 – Windows: netstat/taskkill)        5 ⏹ beenden
  6 Meldungen mit Windows-Befehlen (start "" …, .\\hb.bat)        7 Fremdwörter mit spylls (Windows)
Braucht nur Python (kein ffmpeg, kein Browser).   Von Hand (im Ordner pureSATZ):   python3 test/hoerbuch-test.py
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # Ordner pureSATZ
PORT = 8766
START = "TITEL = Hörbuchtest\nAUTOR = Vorname Nachname\nNAME = Hoerbuchtest\nFORMAT = a5\n"
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
fehler = []


def ok(bed, text):
    print(("  ✓ " if bed else "  ✖ ") + text, flush=True)
    if not bed:
        fehler.append(text)


def lauf(befehl, ordner, **kw):
    print("\n>>> " + " ".join(befehl), flush=True)
    r = subprocess.run(befehl, cwd=ordner, env=kw.pop("env", ENV), capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    print((r.stdout + r.stderr)[-1500:], flush=True)
    if r.returncode:
        sys.exit(f"FEHLER: «{' '.join(befehl)}» endete mit Code {r.returncode}")
    return r.stdout + r.stderr


def still_mp3(sek):
    """Stille als MP3 ohne ffmpeg: leere MPEG-1-Layer-3-Rahmen (128 kbit, 44.1 kHz, 417 Byte ≈ 26 ms)."""
    return (b"\xff\xfb\x90\x64" + bytes(413)) * int(sek / 0.026 + 1)


def holen(pfad, kopf=None, daten=None):
    q = urllib.request.Request(f"http://127.0.0.1:{PORT}{pfad}", data=daten, headers=kopf or {})
    with urllib.request.urlopen(q, timeout=10) as r:
        return r.status, r.read()


class Server:
    """fremd.py server im Hintergrund; Ausgabe wird mitgelesen."""
    def __init__(self, audio, fremd, eingabe=None):
        self.zeilen = []
        self.p = subprocess.Popen([sys.executable, fremd, "server"], cwd=audio, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                                  env=dict(ENV, AUDIO_DIR=audio, BROWSER="true", PYTHONUNBUFFERED="1"))
        if eingabe:
            self.p.stdin.write(eingabe)
            self.p.stdin.flush()
        threading.Thread(target=self._lesen, daemon=True).start()

    def _lesen(self):
        for z in self.p.stdout:
            self.zeilen.append(z.rstrip())
            print("    | " + z.rstrip(), flush=True)

    def warte_auf(self, text, sek=30):          # Mac-Runner: Server startet teils erst nach >30 s
        ende = time.time() + sek
        while time.time() < ende:
            if any(text in z for z in self.zeilen):
                return True
            time.sleep(0.2)
        return False

    def weg(self, sek=15):
        try:
            self.p.wait(sek)
            return True
        except subprocess.TimeoutExpired:
            return False

    def stopp(self):
        if self.p.poll() is None:
            self.p.kill()
            self.p.wait(10)


def main():
    for st in (sys.stdout, sys.stderr):                      # Windows-Konsole (cp1252): ✓ ✖ « » sonst Fehler
        try:
            st.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    tmp = tempfile.mkdtemp(prefix="pureSATZ-hb-")
    lb = os.path.join(tmp, "pureSATZ")
    shutil.copytree(HIER, lb, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "_backup"))
    with open(os.path.join(lb, "test-start.txt"), "w", encoding="utf-8") as f:
        f.write(START)
    lauf([sys.executable, os.path.join("setup", "setup.py"), "test-start.txt", "--ohne-venv"], lb)
    buch = os.path.join(tmp, "Hoerbuchtest")
    hb = os.path.join(buch, "motor", "audio", "hoerbuch.py")
    fremd = os.path.join(buch, "motor", "audio", "fremd.py")
    audio = os.path.join(buch, "audio")
    server = []
    try:
        print("\n1 hb texte")
        lauf([sys.executable, hb, "texte"], buch)
        texte = sorted(glob.glob(os.path.join(audio, "txt-md", "*.txt")))
        ok(len(texte) >= 2, f"Texte in audio/txt-md ({len(texte)})")

        print("\n   stille MP3 + Wortzeiten statt Azure")
        mp3 = os.path.join(audio, "mp3-md-azure-test-t0-k128")
        os.makedirs(mp3, exist_ok=True)
        wort = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+")
        langes = ""
        for t in texte:
            w = wort.findall(open(t, encoding="utf-8").read())
            langes = langes or next((x for x in w if len(x) > 6), "")
            name = os.path.splitext(os.path.basename(t))[0]
            json.dump([[round(i * 0.3, 2), x] for i, x in enumerate(w)],
                      open(os.path.join(mp3, name + ".zeiten.json"), "w", encoding="utf-8"), ensure_ascii=False)
            open(os.path.join(mp3, name + ".mp3"), "wb").write(still_mp3(max(1, len(w)) * 0.3))
        ok(bool(langes), f"Wort zum Suchen: {langes}")

        print("\n2 Prüfseite")
        lauf([sys.executable, fremd, "--nicht-oeffnen"], audio, env=dict(ENV, AUDIO_DIR=audio))
        seite = os.path.join(audio, "fremdwoerter.html")
        ok(os.path.exists(seite) and os.path.getsize(seite) > 1000, "fremdwoerter.html da")

        print("\n3 Hörprüfung-Server")
        a = Server(audio, fremd)
        server.append(a)
        ok(a.warte_auf(f"localhost:{PORT}", 120), "Server A läuft")
        code, html = holen("/")
        html = html.decode("utf-8", "replace")
        ok(code == 200 and "Hörprüfung" in html, "Seite / geladen")
        ok(langes in html, f"Buchtext auf der Seite («{langes}»)")
        m = re.search(r'data-src="([^"]+)"', html)            # 4.5.18 (P2): Adresse genau so, wie die Seite sie dem Player gibt
        ok(bool(m), "Seite hat ▶-Knöpfe mit MP3-Adresse")
        datei = "/" + (m.group(1) if m else "")
        ok("%5C" not in datei and "\\" not in datei, f"MP3-Adresse mit / (Windows: kein \\) – {datei[:60]}")
        try:
            code, teil = holen(datei, {"Range": "bytes=0-99"})
        except urllib.error.HTTPError as e:
            code, teil = e.code, b""
        ok(code == 206 and len(teil) == 100, f"MP3 mit Spulen (Range → {code}, {len(teil)} Byte)")

        print("\n4 zweite Hörprüfung beendet die alte (Port belegt)")
        b = Server(audio, fremd, eingabe="j\n")
        server.append(b)
        ok(b.warte_auf("alte Hörprüfung beendet", 120), "«✓ alte Hörprüfung beendet»")
        ok(a.weg(15), "Server A ist weg")
        ok(b.warte_auf(f"localhost:{PORT}", 120), "Server B läuft")
        code, _ = holen("/")
        ok(code == 200, "Seite von Server B")

        print("\n5 ⏹ beenden")
        code, _ = holen("/ende", {"Content-Length": "0"}, b"")
        ok(code == 200, "/ende angenommen")
        ok(b.weg(20), "Server B beendet sich selbst")

        print("\n6 Meldungen für Windows")
        aus = lauf([sys.executable, hb], buch, env=dict(ENV, PURESATZ_WINDOWS="1"))
        ok('start "" "probe-ollie-t-8.mp3"' in aus, 'afplay … → start "" "…"')
        ok(".\\hb.bat komplett" in aus, "sh hb.sh → .\\hb.bat")
        if os.name == "nt":
            ok("tail -30" not in aus and "02.01*" not in aus, "Windows-Hilfe ohne tail und * (W6)")
        print("\n8 Menü hb zeigt den Weg (4.5.21 – Fehler in 4.5.20 fiel keinem Test auf)")
        r = subprocess.run([sys.executable, os.path.join("motor", "menu.py")], cwd=buch, input="hb\nq\n\nj\n",
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, timeout=120)
        aus = r.stdout + r.stderr
        ok("Hörbuch: der Weg" in aus and "Traceback" not in aus, "Menü hb ohne Fehler")
        ok("alles vertont (Buch)" in aus, "Schritt 2: «alles vertont (Buch)»")
        if "Traceback" in aus:
            print(aus[aus.find("Traceback"):][:1500])
        print("\n7 Fremdwörter mit spylls (Windows ohne hunspell, 4.5.14)")
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "spylls"], env=ENV)
        mini = os.path.join(tmp, "mini")
        os.makedirs(mini)
        open(os.path.join(mini, "de_test.aff"), "w", encoding="utf-8").write("SET UTF-8\n")
        open(os.path.join(mini, "de_test.dic"), "w", encoding="utf-8").write("3\nHaus\nBaum\nGarten\n")
        code = ("import fremd; fremd.pruefer = lambda: 'spylls'; "
                f"print(sorted(fremd.unbekannt(['Haus', 'Healing', 'Garten'], {os.path.join(mini, 'de_test')!r})))")
        r = subprocess.run([sys.executable, "-c", code], cwd=os.path.dirname(fremd), env=dict(ENV, AUDIO_DIR=audio),
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(r.stdout + r.stderr[-800:])
        ok("['Healing']" in r.stdout, "spylls: «Healing» unbekannt, «Haus», «Garten» bekannt")
        if os.name == "nt":                                  # echte LibreOffice-Wörterbücher laden (hb → c) und prüfen
            heim = os.path.join(tmp, "heim")
            code = ("import fremd; print('fehler', fremd.woerterbuecher_laden()); print('pruefer', fremd.pruefer()); "
                    "d = fremd.woerterbuch(fremd.DEUTSCH); print('de', d); "
                    "print('unbekannt', sorted(fremd.unbekannt(['Haus', 'Papierkorb', 'Healing'], d)))")
            r = subprocess.run([sys.executable, "-c", code], cwd=os.path.dirname(fremd),
                               env=dict(ENV, AUDIO_DIR=audio, USERPROFILE=heim, HOME=heim),
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(r.stdout + r.stderr[-800:])
            ok("fehler 0" in r.stdout and "pruefer spylls" in r.stdout, "Wörterbücher geladen, Prüfer spylls")
            ok("unbekannt ['Healing']" in r.stdout, "de_CH: nur «Healing» unbekannt")
        if os.name != "nt":
            aus = lauf([sys.executable, hb], buch)
            ok("afplay probe-ollie-t-8.mp3" in aus and 'start ""' not in aus, "Linux/Mac: Meldungen unverändert")
    finally:
        for s in server:
            s.stopp()
        if not os.environ.get("SELBSTTEST_BEHALTEN"):
            shutil.rmtree(tmp, ignore_errors=True)
    if fehler:
        sys.exit("\nHÖRBUCH-TEST FEHLER:\n  " + "\n  ".join(fehler))
    print(f"\nHÖRBUCH-TEST IN ORDNUNG ({sys.platform}, Python {sys.version.split()[0]})")


if __name__ == "__main__":
    main()
