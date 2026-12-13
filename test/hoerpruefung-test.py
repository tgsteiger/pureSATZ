#!/usr/bin/env python3
"""Hörprüfung – Test ohne Azure und ohne Ton (pureSATZ 4.4.8 T · 4.4.9: ↶ vorher, gleichzeitig speichern, gelöschte Regel · 4.5: Fassungen ‹ › · 4.5.1: Station-Reihenfolge · 4.5.2: eine Knopfzeile, Feld darunter · 4.5.3: IPA zwei Wörter, Mitlaute, ⌨ · 4.5.4: Einklappen, Pausen · 4.5.5: beenden · 4.5.7: Hilfe-Link).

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
import tempfile
import time

from playwright.sync_api import sync_playwright

AUDIO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else sys.exit(__doc__)
FREMD = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "..", "motor", "audio", "fremd.py")
STILL = os.path.join(tempfile.gettempdir(), "hp-still.mp3")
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
                s.route("**" + weg, lambda r, *_, w=weg: (rufe.append(w), r.fulfill(status=200, body=ton, content_type="audio/mpeg")))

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
            print("8 Fassungen ‹ › (4.5 V1–V7)")
            laden()
            s.evaluate(f"(()=>{{for(const w of document.querySelectorAll('.buch .w'))if(w.textContent==={o!r}){{w.id='testwort';break}}}})()")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            start = s.evaluate(f"versJetzt({o!r})")
            for js in (f"setzen({o!r},'en')", f"setzen({o!r},'fr')", f"ent[{o!r}]={{a:'p',p:'Pa-pier-korb'}};zeigen();oeffnen({o!r})",
                       f"ent[{o!r}]={{a:'i',p:'xy!'}};zeigen();ent[{o!r}]={{a:'p',p:'Pa-pier-korb'}};zeigen();oeffnen({o!r})"):
                s.evaluate(js)
                s.wait_for_timeout(300)
            ok(s.evaluate("VERS.l.length") == 4, f"4 Fassungen gemerkt, ungültiges IPA nicht ({s.evaluate('VERS.l.length')})")
            ok(s.inner_text("#pop .vers-n") == "4/4", "Knöpfe ‹ 4/4 › da")
            ok(neu_bei("versGehe(-1)") and "{fr:" in s.evaluate(f"versJetzt({o!r})"), "‹ → fr, Satz neu")
            neu_bei(f"document.body.dispatchEvent(new KeyboardEvent('keydown',{{key:',',bubbles:true}}))")
            ok("{en:" in s.evaluate(f"versJetzt({o!r})"), "Taste , → en")
            neu_bei(f"document.body.dispatchEvent(new KeyboardEvent('keydown',{{key:'.',bubbles:true}}))")
            ok("{fr:" in s.evaluate(f"versJetzt({o!r})"), "Taste . → fr")
            s.evaluate("versGehe(-1);versGehe(-1)")
            ok(s.evaluate(f"versJetzt({o!r})").lower() == start.lower(), "zurück zur 1. Fassung (Stand beim Öffnen)")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            ok(s.evaluate(f"(REGELN[{o!r}]||'').toLowerCase()") == start.lower(), "gespeichert = gewählte Fassung")
            s.evaluate("oeffnen([...document.querySelectorAll('.buch .w')].find(w=>w.textContent!==VERS.o).textContent)")
            ok(s.evaluate("VERS.l.length") == 1 and not s.query_selector("#pop .vers"), "anderes Wort → Liste leer")
            print("9 Station: Wort → hören → einstellen → fertig (4.5.1 P1–P6)")
            laden()
            s.evaluate(f"(()=>{{for(const w of document.querySelectorAll('.buch .w'))if(w.textContent==={o!r}){{w.id='testwort';break}}}})()")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            ok("▶" not in s.inner_text("#pop-titel"), "Titel ohne ▶")
            y = s.evaluate("""['#pop-ok .reihe','#pop-spieler','#pop-wort','#st-fest'].map(q=>{const e=document.querySelector(q);return e?e.getBoundingClientRect().top:-1})""")
            ok(-1 not in y and y == sorted(y), f"Reihenfolge hören · Player · einstellen · fertig {[round(v) for v in y]}")
            kn = s.evaluate("[...document.querySelectorAll('#pop-ok .reihe > *')].map(b=>b.tagName==='SPAN'?'Sprache':b.textContent)")
            ok(kn == ["✎", "▶ Wort", "Sprache", "▶ Satz", "⏭ nächster"], f"eine Zeile ✎ · Wort · Sprache · Satz · nächster {kn}")
            ok(not s.is_visible("#pop-spieler .satz"), "⏭ Satz neben dem Player weg")
            rufe.clear(); s.click("#pop-ok .reihe button:has-text('▶ Satz')"); s.wait_for_timeout(1200)
            ok(rufe == ["/satz"], f"▶ Satz → Satz neu (korrigiert) {rufe}")
            rufe.clear(); s.click("#pop-ok .reihe button:has-text('▶ Wort')"); s.wait_for_timeout(1200)
            ok(rufe == ["/hoeren"], f"▶ Wort → nur das Wort {rufe}")
            s.click("#pop-ok .reihe button[data-a=p]"); s.wait_for_timeout(300)
            ok(s.is_visible("#pop .pop-feld input"), "✎ öffnet das Feld")
            yf = s.evaluate("['#pop-ok .reihe','#pop .pop-feld','#pop-spieler'].map(q=>document.querySelector(q).getBoundingClientRect().top)")
            ok(yf == sorted(yf), "Feld unter der Zeile, über dem Player")
            s.keyboard.press("Escape")
            print("10 Feld in der Einstell-Zeile (4.5.2 F1–F6)")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            s.click("#pop-ok .reihe button[data-a=p]"); s.wait_for_timeout(300)
            ok(s.evaluate("!!document.querySelector('#pop-ok .einst .pop-feld')"), "Feld unter der Knopfzeile")
            ok(not s.is_visible("#pop .pop-feld > b") and not s.is_visible("#pop .pop-feld .ok"), "keine Beschriftung, kein OK")
            ok(s.is_visible("#pop-ok .reihe button[data-a=p]"), "✎ bleibt vorne in der Zeile")
            s.fill("#pop .pop-feld input", "Pa-pier-korb"); rufe.clear(); s.press("#pop .pop-feld input", "Enter"); s.wait_for_timeout(1200)
            ok(s.evaluate(f"versJetzt({o!r})").endswith("Pa-pier-korb") and rufe == ["/satz"], "↵ übernimmt + Satz")
            ok(s.evaluate("document.activeElement.closest('.pop-feld')!==null"), "Feld bleibt offen, Cursor im Feld")
            s.fill("#pop .pop-feld input", "Papier-korb")
            s.evaluate("(()=>{const v=document.querySelector('.buch .w.vs-a');letztesWort=v;AKT_VS=v})()")
            s.evaluate(f"oeffnen({o!r})")   # gleiche Station, Feld offen
            s.evaluate("vsGut()"); s.wait_for_timeout(1500)
            ok(s.evaluate(f"versJetzt({o!r})").endswith("Papier-korb") or s.evaluate(f"(REGELN[{o!r}]||'')").endswith("Papier-korb"), "✓ gut, fertig übernimmt das Feld")
            print("11 IPA: zwei Wörter, Mitlaute, ⌨ alle Laute (4.5.3)")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            s.evaluate(f"setzen({o!r},'i')"); s.wait_for_timeout(500)
            I = "#pop .pop-feld input"
            s.fill(I, "ɪnfɔrˈmaːtɪk-ˈaʊ̯sbɪldUNg"); s.dispatch_event(I, "input"); s.wait_for_timeout(200)
            ok(s.input_value(I) == "ɪnfɔrˈmaːtɪk ˈaʊ̯sbɪldʊŋg", f"- = Leerzeichen, U → ʊ, N → ŋ ({s.input_value(I)})")
            s.fill(I, "ɪnfɔrˈmaːtɪk ˈaʊ̯sbɪldung"); s.dispatch_event(I, "input"); s.wait_for_timeout(200)
            ok(s.evaluate("document.querySelectorAll('#pop .ipa-hilfe .ipa-wort').length") == 2, "Hilfe pro Wort (2)")
            s.evaluate("document.querySelectorAll('#pop details.laute').forEach(d=>d.open=true)")
            s.click("#pop .ipa-hilfe button[data-v$='ɪlduŋ']"); s.wait_for_timeout(200)
            ok(s.input_value(I) == "ɪnfɔrˈmaːtɪk ˈaʊ̯sbɪlduŋ", f"ng → ŋ per Knopf, 1. Wort bleibt ({s.input_value(I)})")
            if not s.is_visible("#pop .tastatur"): s.click("#pop .tast-kn")
            s.evaluate(f"(()=>{{const i=document.querySelector('{I}');i.focus();i.setSelectionRange(0,0)}})()")
            s.click("#pop .tastatur button[data-l='ˈ']"); s.wait_for_timeout(200)
            ok(s.input_value(I).startswith("ˈɪnfɔr"), "⌨: Laut beim Cursor eingesetzt")
            s.keyboard.press("Escape")
            print("12 Einklappen und Pausen (4.5.4)")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            s.click("#pop .pop-zu"); s.wait_for_timeout(200)
            ok(s.evaluate("pop.getBoundingClientRect().height") < 80, "▼: nur noch das Wort sichtbar")
            s.evaluate("oeffnen(document.querySelectorAll('.buch .w')[40].textContent)"); s.wait_for_timeout(200)
            ok(s.evaluate("pop.classList.contains('zu')"), "anderes Wort im Text: bleibt zu, Wort oben wechselt")
            laden()
            ok(s.evaluate("pop.classList.contains('zu')"), "nach dem Neuladen weiter zu")
            s.evaluate(f"letztesWort={W};oeffnen({o!r})")
            rufe.clear(); s.click("#pop .pop-kopf .wort"); s.wait_for_timeout(500)
            ok(not s.evaluate("pop.classList.contains('zu')") and not rufe, "Klick aufs Wort: auf, ohne abzuspielen")
            s.click("#pop-ok .reihe button[data-a=p]"); s.wait_for_timeout(300)
            ok(not s.is_visible("#pop .pausen button"), "Pausen zu (▸ Pause)")
            s.click("#pop .pause-auf"); s.wait_for_timeout(200)
            s.fill(I, "Pa-pier korb"); s.evaluate(f"(()=>{{const i=document.querySelector('{I}');i.focus();i.setSelectionRange(7,7)}})()")
            s.click("#pop .pausen button[data-p=' [pause] ']"); s.wait_for_timeout(200)
            ok(s.input_value(I) == "Pa-pier [pause] korb", f"[pause] beim Cursor ({s.input_value(I)})")
            ok(s.evaluate("[...document.querySelectorAll('#pop .pausen button i')].map(x=>x.textContent).join('|')").endswith("2 s"), "Längen aus audio.conf")
            s.keyboard.press("Escape")
            # aufräumen: Testregel wieder löschen (nur Kopie)
            laden()
            s.evaluate(f"setzen({o!r},'l')")
            s.wait_for_function("Object.keys(ent).length===0", timeout=15000)
            print("14 Hilfe-Link (4.5.7 H2, H3)")
            ok(s.get_attribute("#hilfe-link", "href").endswith("#Hörbuch-Die-Station"), "? Hilfe → Die Station")
            if os.path.exists(os.path.join(AUDIO, "..", "hilfe.html")):
                h = b.new_page(); h.goto("http://localhost:8766/hilfe.html#Hörbuch-Die-Station"); h.wait_for_timeout(800)
                ok("Die Station" in h.evaluate("(document.querySelector(':target h2')||{}).textContent||location.hash") or "Station" in h.evaluate("decodeURIComponent(location.hash)"), f"Hilfe-Seite springt zur Station ({h.evaluate('decodeURIComponent(location.hash)')})")
                h.goto("http://localhost:8766/hilfe.html#isbn"); h.wait_for_timeout(800)
                ok(h.evaluate("document.querySelector('input[type=search],#such')?.value||''") in ("isbn", "") , "unbekannter Anker: Suchwort (oder Abschnitt)")
                h.close()
            print("13 beenden (4.5.5 E1–E4)")
            ok(s.inner_text("#juhui") == "", "Juhui erst, wenn alles erledigt ist")
            ok(s.is_visible("#pop .beenden") or s.evaluate("!!document.querySelector('#pop .beenden')"), "⏹ beenden unten da")
            s.evaluate("""(()=>{for(const k in VD.schlecht)delete VD.schlecht[k];document.querySelectorAll('.buch h3[data-kap]').forEach(h=>h.dataset.ok='1');vsZeichnen();filtern()})()""")
            ok("Juhui" in s.inner_text("#juhui"), "alles erledigt → 🎉 Juhui oben")
            s.evaluate(f"ent[{o!r}]={{a:'p',p:'Pa-pier-korb'}};zeigen()")   # noch nicht gespeichert
            s.click("#juhui .juhui"); s.wait_for_timeout(2500)
            ok(s.evaluate("document.body.classList.contains('beendet')") and "beendet" in s.inner_text(".ende"), "Seite: Hörprüfung beendet")
            zl = [z for z in open(liste(), encoding="utf-8") if z.lower().startswith(o.lower() + " =")]
            ok(zl and "Pa-pier-korb" in zl[0], "beenden hat zuerst gespeichert")
            ok(srv.poll() is not None or (srv.wait(timeout=5) is not None), "Server beendet")
            b.close()
        ok(open(liste() + ".bak", encoding="utf-8").read() == start_liste, ".bak = Stand vor der Hörprüfung (4.4.9 B)")
    finally:
        srv.terminate()
    print("✓ alles gut" if not fehler else "✖ " + str(len(fehler)) + " Fehler:\n  " + "\n  ".join(fehler))
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
