#!/usr/bin/env python3
"""Hörprüfung – Test ohne Azure und ohne Ton (pureSATZ 4.4.8 T · 4.4.9: ↶ vorher, gleichzeitig speichern, gelöschte Regel).

Prüft, ob die Seite nach einer Korrektur den NEUEN Satz verlangt (/satz) und nicht den alten Kapitel-Ton spielt –
vor dem Speichern, nach dem automatischen Speichern, nach dem Neuladen, mit Klick, s und Doppelklick.
Ein unkorrigierter Satz muss weiter den alten Ton spielen.

Läuft auf einer KOPIE des Buchs (schreibt in die Aussprache-Liste!):
  python3 test/hoerpruefung-test.py <kopie>/audio [<motor>/audio/fremd.py]
Braucht: pip install playwright · playwright install chromium · ffmpeg (für stille Platzhalter-MP3, falls Kapitel-MP3 fehlen).
"""
import glob
import os
import shutil
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

AUDIO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else sys.exit(__doc__)
FREMD = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "..", "motor", "audio", "fremd.py")
STILL = "/tmp/hp-still.mp3"
fehler = []


def ok(bed, text):
    print(("  ✓ " if bed else "  ✖ ") + text)
    if not bed:
        fehler.append(text)


def liste():
    """Aussprache-Liste der Kopie (wie fremd.aussprache_datei)."""
    r = subprocess.run([sys.executable, "-c", "import fremd;print(fremd.aussprache_datei())"], cwd=os.path.dirname(FREMD),
                       env=dict(os.environ, AUDIO_DIR=AUDIO), capture_output=True, text=True)
    return r.stdout.strip()


def platzhalter():
    """Fehlende Kapitel-MP3 als Stille anlegen (nur in der Kopie), damit ▶ und Wortzeiten da sind."""
    if not os.path.exists(STILL):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "1800",
                        "-b:a", "8k", STILL], check=True)
    for j in glob.glob(os.path.join(AUDIO, "mp3-*", "*.zeiten.json")):
        m = j[:-len(".zeiten.json")] + ".mp3"
        if not os.path.exists(m):
            shutil.copy(STILL, m)


def main():
    platzhalter()
    start_liste = open(liste(), encoding="utf-8").read()
    srv = subprocess.Popen([sys.executable, FREMD, "server"], cwd=AUDIO, env=dict(os.environ, AUDIO_DIR=AUDIO, BROWSER="true"),
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    time.sleep(3)
    rufe = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            s = b.new_page()
            s.on("pageerror", lambda e: fehler.append("JS-Fehler: " + str(e)))
            ton = open(STILL, "rb").read()[:20000]
            for weg in ("/satz", "/hoeren"):          # Azure ersetzen: kurzer stiller Ton, Aufruf merken
                s.route("**" + weg, lambda r, w=weg: (rufe.append(w), r.fulfill(status=200, body=ton, content_type="audio/mpeg")))

            def laden():
                s.goto("http://localhost:8766/")
                s.wait_for_function("typeof korrigiert==='function'")

            def neu_bei(js, warte=1.5):
                """js ausführen → True, wenn danach /satz oder /hoeren gerufen wurde (neu), False = alter Ton."""
                rufe.clear()
                s.evaluate(js)
                s.wait_for_timeout(int(warte * 1000))
                return bool(rufe)

            laden()
            # ein Wort im Buch, das noch keine Regel hat und dessen Satz nicht als korrigiert gilt
            o = s.evaluate("""(()=>{for(const w of document.querySelectorAll('.buch h3[data-kap] + p .w')){const t=w.textContent;
               if(t.length>6&&/^[A-Za-zÄÖÜäöü]+$/.test(t)&&!REGELN[t]&&!korrigiert(w)&&satzBereich(w)&&satzBereich(w).k){w.id='testwort';return t}}})()""")
            ok(bool(o), f"Testwort gefunden: {o}")
            s.evaluate("(()=>{const w=document.getElementById('testwort'),p=w.closest('p');"
                       "for(const x of document.querySelectorAll('.buch h3[data-kap] + p .w'))if(x.closest('p')!==p&&!korrigiert(x)&&satzBereich(x)&&satzBereich(x).k){x.id='anderes';break}})()")
            W, A = "document.getElementById('testwort')", "document.getElementById('anderes')"

            print("1 vor der Korrektur")
            ok(not neu_bei(f"satzSpielen({W})"), "Klick → alter Ton")
            print("2 korrigiert, noch nicht gespeichert")
            s.evaluate(f"setzen({o!r},'en')")
            s.wait_for_timeout(500)
            ok(neu_bei(f"satzSpielen({W})"), "Klick → neu")
            print("3 nach dem automatischen Speichern")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            ok("automatisch gespeichert" in s.inner_text("#zahl"), "«automatisch gespeichert» angezeigt")
            ok(neu_bei(f"satzSpielen({W})"), "Klick → neu (Fehler 4.4.7)")
            ok(neu_bei(f"letztesWort={W};document.body.dispatchEvent(new KeyboardEvent('keydown',{{key:'s',bubbles:true}}))"), "Taste s → neu")
            ok(neu_bei(f"{W}.dispatchEvent(new MouseEvent('dblclick',{{bubbles:true}}))"), "Doppelklick → neu")
            ok(s.evaluate(f"{W}.classList.contains('gespeichert')"), "Wort grün markiert")
            ok(not neu_bei(f"satzSpielen({A})"), "anderer Satz → weiter alter Ton")
            print("4 nach dem Neuladen")
            laden()
            s.evaluate(f"(()=>{{for(const w of document.querySelectorAll('.buch .w'))if(w.textContent==={o!r}){{w.id='testwort';break}}}})()")
            ok(neu_bei(f"satzSpielen({W})"), "Klick → neu")
            ok(s.evaluate(f"{W}.classList.contains('gespeichert')"), "Wort grün markiert")
            print("5 ↶ vorher nach dem Speichern (4.4.9 A)")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            s.evaluate(f"setzen({o!r},'fr')")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            ok(s.evaluate("festLeiste(),!!document.querySelector('#st-fest button[data-a=x]:not([disabled])')"), "↶ vorher geht nach dem Speichern")
            s.evaluate(f"setzen({o!r},'x')")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            ok(s.evaluate(f"(REGELN[{o!r}]||'').includes('{{en:')"), "zurück auf den Stand vor fr (en)")
            print("6 gleichzeitig speichern (4.4.9 E)")
            s.evaluate(f"ent[{o!r}]={{a:'it'}};Promise.all([speichern(true),speichern(true),speichern(true)])")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            s.wait_for_timeout(800)
            zl = [z for z in open(liste(), encoding="utf-8") if z.lower().startswith(o.lower() + " =")]
            ok(len(zl) == 1 and "{it:" in zl[0], f"Regel genau einmal in der Liste ({len(zl)}×)")
            ok("automatisch gespeichert" in s.inner_text("#zahl"), "Anzeige stimmt")
            print("7 gelöschte Regel = alter Ton (4.4.9 C)")
            k = s.evaluate("""(()=>{for(const w of document.querySelectorAll('.buch h3[data-kap] + p .w[data-regel]')){const k=w.dataset.regel;
               if(REGELN[k]&&!/\\s/.test(k)&&!korrigiert(w)&&satzBereich(w)&&satzBereich(w).k){w.id='regelwort';return k}}})()""")
            ok(bool(k), f"Wort mit Regel im Ton: {k}")
            if k:
                vor = s.evaluate(f"REGELN[{k!r}]")
                s.evaluate(f"setzen({k!r},'l')")
                s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
                laden()
                s.evaluate(f"(()=>{{for(const w of document.querySelectorAll('.buch .w'))if(w.dataset.regel==={k!r}||w.textContent==={k!r}){{w.id='regelwort';break}}}})()")
                ok(neu_bei("satzSpielen(document.getElementById('regelwort'))"), "nach dem Neuladen → neu")
                warten = subprocess.run([sys.executable, "-c", "import fremd,json;print(json.dumps(fremd.kapitel_alter_ton()))"],
                                        cwd=os.path.dirname(FREMD), env=dict(os.environ, AUDIO_DIR=AUDIO), capture_output=True, text=True).stdout
                ok(f'"{k.lower()}"' in warten, "Menü: Kapitel wartet auf Schlusslauf")
                s.evaluate(f"ent[{k!r}]={{a:'p',p:{vor!r}.split(' = ').slice(1).join(' = ')}};zeigen()")   # Regel zurück
                s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            # aufräumen: Testregel wieder löschen (nur Kopie)
            laden()
            s.evaluate(f"setzen({o!r},'l')")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            b.close()
        ok(open(liste() + ".bak", encoding="utf-8").read() == start_liste, ".bak = Stand vor der Hörprüfung (4.4.9 B)")
    finally:
        srv.terminate()
    print("✓ alles gut" if not fehler else "✖ " + str(len(fehler)) + " Fehler:\n  " + "\n  ".join(fehler))
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
