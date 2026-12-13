# KI-pureSATZ – Wiedereinstieg für Claude (ab pureSATZ 3.5)

Stand: 13.12.2026 · Motor 4.5.11 · Zu Beginn einer Sitzung lesen. Gilt für den Motor und alle Bücher.
Regeln für die Zusammenarbeit (Sprache, «go», Befehle): `pureWORLD/CLAUDE-WIEDEREINSTIEGE.md` (privat).
Buchinhalt: `buecher/<Buch>/KI-<Buch>.md` (z. B. KI-Leben123.md). Grosser Umbau: `claude-modernisierung-puresatz.md`.
Diese Datei ist öffentlich (GitHub) – nichts Persönliches hineinschreiben.

## Was und wo
- pureSATZ = Satzsystem in Python (ReportLab, eigenes EPUB). Ein Buch = `<buch>-buch.md`, `-variablen.md`,
  `-umschlag.md`, dazu `druck/*.md` (Druckerei, Coverrechner), `stichworte-<buch>.txt`, `geschichten/`, `tabellen/`.
- Ordner: `~/Dokumente/pureWORLD/pureSATZ` (dieses Repo) und `~/Dokumente/pureWORLD/buecher/<Buch>/`.
  Jedes Buch hat eine eigene Kopie des Motors in `motor/` (holt sie mit `sh update.sh lokal`).
- Produktive Bücher: Leben123 (zwei Fassungen N + UC), Naehrstoffe, pureSATZ-Handbuch (Linux/Mac + Windows,
  entsteht aus der Hilfe). Hallo-Buch macht pureSATZ selbst (`sh hallo.sh`).
- Module in `motor/`: bauen.py (Ablauf, Befehle von build.sh) · manuskript.py (liest MD; `befehl()` zerlegt jeden
  @-Befehl, `zeilen()` liefert Text je Fassung) · build.py (PDF) · build-epub.py · build-broschuere.py · menu.py ·
  hilfe.py + HILFE.md (Hilfe) · update.py · staende.py · fassungen.py (Leseprobe, Korrektur) · audio/ (Hörbuch, Linux/Mac/Windows ab 3.9: hoerbuch.hoer_md() liest über zeilen(), md2txt.py teilt in Kapitel,
  textvor.py bereitet zum Vorlesen auf – beide 1:1 aus den alten .sh; Azure-Schlüssel in ~/.config/pureSATZ/azure.conf).
  Hörprüfung ab 3.9.9: abhoeren.py (Whisper → Vergleich → hoerpruefung.md/.json, Cache mp3-…/abgehoert/; Prüfseite = fremd.py,
  «Abgehört» oben, /passt → hoerpruefung-ok.txt; `python3 motor/audio/abhoeren.py selbsttest`). Vertonen: texte.json = Text-Fingerabdruck + Stufe.

## Schreibweise 3.5 (Kurzfassung, ganz: hilfe.html → «Befehle (@)»)
- `@[FASSUNG-]NAME[-GRÖSSE][-ORT[-HÖHE]][-STIL][-FASSUNG] Text` · Bereiche `@NAME` … `@END` · Zahlen in mm.
- Fassung **vorne** = alles nur dort: `@UC-…`, `@NORMAL-…` / `@N-…`, `@EBOOK-…`, `@PRINT-…`, `@SCREEN-…`;
  `@UC` … `@END` = Text nur in UC.
- Fassung **hinten** (`@DECORATE`, `@DECORATE-TEXT`, `@ASIDE`, `@KEEP-TOGETHER`; Liste `HINTEN` in manuskript.py) =
  Text in beiden, Gestaltung nur dort: `@DECORATE-REST-UPRIGHT-UC` … `@END`, `@ASIDE-UC Satz`.
- Kein Bereich im Bereich. Unbekanntes bricht mit Zeilennummer ab.
- Begriffe: Fassung **normal** und **UC** (Ordner `ausgabe-unzensiert`, intern `uz`, Terminal `uc` oder `uz`) ·
  **Lese-PDF** (Bildschirm) · final = Druck + E-Book · komplett = final + Leseprobe + Korrektur.

## Prüfen – nach JEDER Motor-Änderung
1. Selbsttest (Cloud): `SELBSTTEST_OHNE_VENV=1 python3 test/selbsttest.py < /dev/null` → «SELBSTTEST IN ORDNUNG».
   Hörbuch (4.5.11): `python3 test/hoerbuch-test.py` → «HÖRBUCH-TEST IN ORDNUNG» (ohne Azure/ffmpeg, auch in den Actions).
   Windows: nur `os.name == "nt"`-Zweige; afplay/mpv/sh-Hinweise wandelt plattform.windows_befehle() um (auch motor/audio/*).
2. Testbuch: `python3 test/alle-befehle.py <leerer-ordner>` mit altem und neuem Motor bauen. Jeder Befehl aus
   manuskript.py (NAMEN, FASSUNG) muss darin vorkommen – neue Befehle dort ergänzen.
3. Bücher alt/neu: je eine Kopie mit altem und neuem Motor, `sh build.sh final`, dann
   `python3 test/vergleich.py <alt> <neu>` → «Alles gleich» (Druckbericht hat Datum und Version, ist nie gleich).
4. Hilfe/Webseite: `python3 motor/hilfe.py` · `python3 docs/landingpage.py ohne-bilder`.
5. VERSION + CHANGELOG nachführen.
- Cloud: pyphen und Ghostscript fehlen → Handbuch-PDF bricht ab (nur E-Book vergleichen), Silbentrennung anders.
  Hörtexte: `hoerbuch.hoer_md()` + `md2txt.umwandeln()` über eine Kopie des Buchs, alt/neu vergleichen – jede geänderte Datei
  wird neu vertont (Azure-Kosten!). Abhören testen ohne Whisper: Wörter aus <kapitel>.zeiten.json als Whisper-Ersatz.
- Menü testen mit Eingaben: `printf 'co\n\nj\n' | python3 motor/menu.py`.

## Bauarten und Tempo (3.6.3–3.6.6)
- Menü `s`/`s1`/`s2` schnell (Lese-PDF) · **`f`/`f1`/`f2` Buchdruck** (`sh build.sh buchdruck [normal|uz]`): Buchblock +
  Umschlag CMYK, E-Books, Lese-PDF, Druckbericht, Liste «Für die Druckerei» – ohne Booklet/Mockups · `k` komplett = alles
  (Booklet, Mockups, Leseprobe, Korrektur) · `sh build.sh final` gibt es weiterhin.
- 3.6.3 CMYK-Dateien gleichzeitig (ThreadPool, eigene `_tmp_cmyk`-Dateien) · 3.6.4 `rl_config.useA85 = 0` (Bilder binär;
  ASCII85 in Python war ~75 % der Bauzeit) · 3.6.5 Buchblock in Seitenbereichen (gs `-dFirstPage/-dLastPage`), qpdf fügt
  zusammen, Seitenzahl geprüft, Rückweg «in einem Stück»; `-dPreserveAnnots=false` = keine Links im Druck-Buchblock ·
  3.6.6 6 Stücke bei 4 Kernen, grösste Aufträge zuerst. Schalter: `PURESATZ_CMYK_PARALLEL=1`, `PURESATZ_CMYK_STUECKE=1`.
- Leben123 (Acer, 4 Kerne/8 Threads): final 290 s → 99 s · Buchdruck `f` 94 s · `f1` 65 s · komplett 139 s.
- Messen: `ps`-Protokoll alle 2 s (`while true; do date +%T >> …; ps -eo pcpu,stat,etime,args --sort=-pcpu | head -10 >> …; sleep 2; done`)
  und `BUCH_FINAL=1 BUCH_BOOKLET=druck .venv/bin/python3 -m cProfile -o x.prof motor/build-broschuere.py [uz]`.
- 3.6.7: Stücke nach Gewicht (Megapixel je Seite, `seiten_gewichte()`/`schneiden()` in bauen.py).
- Offen/Ideen: build-broschuere
  normal (~28 s, 1 Kern) neu profilieren · «gleich in CMYK bauen» (ohne gs) nur mit RGB-Prüfung und Bildvergleich.

## Dateien holen und zurückschreiben (Cowork)
- Zugriff auf `~/Dokumente/pureWORLD` anfragen. Holen (stage) → in der Cloud ändern → zurückschreiben (commit,
  mit expectedMtimeMs) → nochmals holen und vergleichen (cmp). Bilder (PNG/JPG) werden neu verpackt: Pixel vergleichen.
- Vorher immer den aktuellen Stand holen: Thomas ändert Buch-MDs selbst. Alte Fassung zuerst nach
  `md-history/<name>_JJJJMMTT-HH-MM-SS.md` (Bücher) bzw. `pureSATZ/_backup/vor-<version>/` (Motor).
- `device_list_dir` rekursiv auf pureSATZ bricht wegen .git bei 2000 Einträgen ab → Unterordner einzeln listen.
- Claude kann auf dem Computer keine Befehle ausführen: Befehle für Thomas in EINEM Block, Zeile für Zeile.

## Release
Claude: Motor ändern, VERSION + CHANGELOG, Selbsttest, zurückschreiben. Thomas (Selbsttest als eigener Block zuerst):
```
cd ~/Dokumente/pureWORLD/pureSATZ
python3 test/selbsttest.py
```
dann `sh release.sh` (git push, alle Bücher `update.sh lokal ja`) und in Leben123 bauen im Menü.

## Lehren
- Vor «es gab mal …» im Code und CHANGELOG suchen (grep), nicht annehmen. Bevor man den Motor verdächtigt: md-history vergleichen.
- Status-Dateien nur über das erste Wort lesen (`split()[0]`).
- Beide Fassungen bauen parallel: gemeinsame Druckdateien atomar schreiben.
- Vor dem Optimieren messen (cProfile): Die Bremse war nicht Ghostscript, sondern ASCII85 in Python (fehlender C-Beschleuniger).
- Ghostscript `pdfwrite` nutzt nur einen Kern – mehr Tempo nur mit mehreren Dateien oder Seitenbereichen gleichzeitig.
- Vergleich nach Motor-Änderung: `.venv/bin/python3 ../../pureSATZ/test/vergleich.py <alt> .` (Text + Pixel); Links und
  Schriften prüft er nicht → bei Druck-PDFs zusätzlich mit pikepdf (Seiten, Annots, Farbräume, rg/RG = RGB-Reste).
- `@DECORATE-ABOVE-BOTTOM-N` braucht N mm Platz; Doppelseite: auf beiden Seiten denselben, kleineren Wert.
- Umflossene Bilder: Klasse `UmflossenesBild` (eigene wrap/split), immer mit Seitenbild prüfen (pdftoppm).
- update.py behält nur den letzten `motor-alt-…`; Starter (build.sh usw.) erneuert update ausser Dateien mit `# eigen`.

## Leseprobe (3.8.2)
- `fassungen.leseprobe_angaben(bk, a, leer=[…])` leert Variablen nur für die Schlussseite (E-Book: Env `BUCH_LESEPROBE_LEER`,
  Dateiname `BUCH_LESEPROBE_ZUSATZ`). `bauen.leseprobe_wechsel()` liest `leseprobe-wechsel`/`-leer`. `fassungen.schlank()` = gs /ebook.
- Cloud hat kein Ghostscript: schlank wird dort übersprungen (nur auf Thomas' Geräten prüfbar).

## Hörbuch: Umfang und Verkauf (3.9.14)
- `UMFANG` in audio.conf (probe | buch, leer = buch): `hoerbuch.umfang_setzen_env()` setzt `HB_NUR_KAPITEL` (Namen aus
  `probe_namen()` = Textabgleich mit der Leseprobe-PDF über `leseprobe.ausschnitt`); txt2mp3-azure.py und abhoeren.py filtern
  damit (`im_umfang`), Kürzel-Auswahl geht vor. Tracknummern bleiben die des ganzen Buchs.
- `verkauf.py` (hb → d, `sh hb.sh verkauf`): Sperre nur solange AZURE_STUFE=F0; ist S0 schon gesetzt, macht der Job weiter (A7).
  Halt bei offenen Stellen; Log `audio/verkauf/monsterjob.log`; Upload über `HOCHLADEN_*` (Shell-Befehl, cwd = audio/).

## Hörprüfung (3.9.15–3.9.29)
- fremd.py = Seite «Hörprüfung» (hb → hu): Filterleiste (Art, Sprache), Gruppen ×N, korrigiert = Regel neuer als regeln.json
  (`kapitel_alter_ton()`, auch fürs Menü «N warten»), /satz spricht Satz mit Liste + ungespeicherten Entscheiden,
  /weg + /da: Tab zu beendet den Server. abhoeren.koeln() = Kölner Phonetik gegen Fehlalarme.
- 3.9.29: eine Liste – Scan-Fremdwörter = Zeilen data-art="fremd" (data-nr f1…, im Text mark.ab mit data-j je Stelle,
  naechste() unterscheidet nr|j), ✓ passt = «# deutsch:», kein Eintrag, wenn das Wort schon in einer Abhör-Stelle steht.
  V4: h3[data-neu] = Regeln neuer als der Ton → korrigiert(w) spielt Satz neu statt alter Ton; AZURE_SPERRE (Lock) für /hoeren + /satz;
  V5: /speichern startet nachvertonen() (hoerbuch.py vertonen, nur F0), /stand pollt, Server wartet am Ende auf den Lauf.
  A1–A7/K1: ein Player (sp) für alten Ton (altSpielen mit Stopp am Satzende via satzBereich) und neu (neuSpielen = Blob);
  #pp ⏯ = toggle(), nach neuem Satz weiter bei altW; Klick auf Wort = satzSpielen + Popup, b.wort im Popup = /hoeren.
  Pro Buch ist audio/aussprache-<stimme>.txt die Korrekturliste (Regeln + «# deutsch:»), von Hand in ein nächstes Buch kopierbar.
- 3.9.30 Menü hb: einrichtung() = offene Einrichtung (leer, sobald Programme + Schlüssel + MP3 da und Wortliste gefragt),
  Weg 1–5 → t g u g d (4 = Schlusslauf, wie 2; 3.9.37), Empfehlung ↵; m = alte Spalten; wl = wortliste_uebernehmen() (Geschwister-Bücher, Marke WORTLISTE_GEFRAGT).
- 4.0 Popup (fremd.py): oeffnen(o,x,y,nr,fest) baut Kopf (ziehen, ✕) + Zeilen; sprachKn()/selberKn()/zurueckKn auch für knoepfe() der Tabellen.
  #mit (Player) wird ins Popup verschoben (replaceWith, synchron – Ton läuft weiter), zu() legt ihn zurück in #leiste und zeigt #pp wieder.
  popPos in localStorage «hp-pop» (fixed), sonst absolute beim Klick; naechste() öffnet das Popup bei offenem Popup an der neuen Stelle (fest = Mitte).
  STANDARD = "de" (Python) → JS STD: Knopf + keine Markierung; gespeichert wird weiter «# deutsch:».
- 4.1 Hörprüfung (fremd.py): kapitel_neu(kap) + POST /kapitel = hoerbuch.py vertonen <Kürzel> im JOB (wie nachvertonen, nur F0);
  JS .neu-sp speichert zuerst, sessionStorage vertont=warte + spielen=<kap> → stand() lädt neu → altSpielen. MP3-src mit ?v=mtime.
  feld(o,a,wert) = Eingabe im Popup (Promise), setzen() ist async.
  4.1 (R1): textvor.sprachen() / pausen() / TRENN / SPRACHEN = einzige Stelle für SSML (txt2mp3-azure.py + probe-azure.py importieren sie).
  fremd.py: _azure(text, regeln) für Wort und Satz · _vertonen_starten(*kürzel) für nachvertonen() und kapitel_neu().
  Station (#pop) = festes Gerüst (pop-titel, pop-wort, pop-spieler, pop-ok, pop-kn, st-zahl), oeffnen(o,nr) füllt nur die Teile;
  SERVER: #mit/#zahl/#sp/#meldung ziehen beim Laden in die Station, #leiste wird entfernt · zu() = Klasse «zu» (einklappen). proben_html(): audio/probe*.txt → /satz (▶), .pr-ok setzt ent {a:'i'}.
  probe-azure.py: TRENN/TRENNPAUSE wie txt2mp3-azure.py; _satz behält Zeilenenden (textvor macht daraus ein Komma).
- 4.1.13–4.1.15 Hörprüfung «wird weniger»: erledigt(tr) = weg oder ent; speichern() meldet entschiedene Abhör-Stellen per /passt;
  naechste(): nach Neustart ab hp-wo (akt), am Buchende zuerst Zeilen ohne Markierung (uebersprungen), dann «↻ Buchende».
  Wortliste: audio/wortliste-gut.txt (/gut, data-gut, rgStand/rgGut) – Regel-Reihenfolge bleibt; geänderte Regel = wieder ungeprüft.
  kapAkt + woKnopf() (oben «✓ Kxx passt»), Station unten stUnten(): bisHierPasst() (b), stKapPasst() (K), → weiter, ⏭ Satz (gold).
  kapitelPasst(h,weiter): weiter=true → akt=h; naechste(). ipaHilfe(v): Betonung + Laute pro Vokal (IPA_G/IPA_T).
  Automatisch speichern: zeigen() → autoPlanen() 4 s → speichern(true) ohne Neuladen (REGELN, weg-Klassen nachführen; wartet, solange .pop-feld fokussiert).
  Test: Server mit Kopie von audio/ starten (AUDIO_DIR=… BROWSER=true python3 fremd.py server), Playwright mit persistentem Profil, mehrere Runden.
- 4.2 Vorhören (Menü hb → 3 = k "hv", `fremd.py server vor`, URL `/?vor`, JS `VOR`): body.vor blendet alles ausser #oben/.buch aus, #vbar mit Player (#mit),
  Tempo, 1/2 = vorMarke(st) (Satz via satzVonBis; <1.3 s nach Satzanfang = Satz davor). Wortnummern w._i wie abhoeren (Zahlen .w.z = x.5), p._n.
  VD = audio/vorhoeren.json {gehoert:{kap:[[a,b]]}, schlecht:{kap:[[a,b,1|2]]}} (POST /vorhoeren, alle 4 s + Beacon), vorSpur() in leuchten() sammelt Gehörtes.
  Schritt 4: seite() ruft vor_uebernehmen() (gehört + nicht schlecht → abhoeren.passt), JS blendet Fremdwörter dort aus; .w.vs-a = schlechte Sätze,
  naechste() nimmt sie zuerst (vsGesehen), «✓ Satz ok» = vsOk(). formate(): t1/fb/fi aus audio/_buch-hoerbuch.md (Abschnitt mit gleichem Titel).
  Station: «nur …» = select#weiter-wahl (change → new Function), ▶ .feld-sp = hoeren(o, zeile(o,a,Feld)), popHoehe() hält sie unter #oben. Menü: vor_stand().
- 4.3 Vorhören-Hinweise: Klick = vpopAuf(w) (#vpop absolut beim Wort, Ton läuft), vBereich() = Wort oder Mausauswahl, Art a/b/p/f (VART) +
  Stufe 1/2 → VD.schlecht [a,b,st,art] (Satz-Marken ohne Art), vpopSpeichern(); Doppelklick = vorAb. Schritt 4: vsInfo/vsText/vsHinweis/vsWerkzeug
  (Station-Hinweis, .tipp auf IPA / Sprachen / ✎, Pause → VORSCHLAG). Teile-Leiste #teile: teileBauen() gruppiert nach Kapitel-Präfix (00 = V,
  «Teil-N» = TN, sonst 2 Buchstaben), teilStand() = gehört (VOR) bzw. erledigt (ALLE_ST aus hoerpruefung.json), Farben ro/or/gr. SPUR = 8 s im VOR.
  release.py ruft docs/landingpage.py ohne-bilder (Webseite stand auf 3.6.2).
- 4.4 Einfach: abhoeren.an() = ABHOEREN="an" in audio.conf (Standard aus, Menü hb → m → ab). Aus: abhoeren.main() endet sofort (g_lauf,
  verkauf, komplett laufen ohne Whisper), stellen() = [], fremd.bauen() ohne scan() → JS EINFACH (body.einfach blendet Filter, Liste #ab,
  Hinweis, Kapitel-Übersicht, «nur …» aus). naechste(): vsKorrigiert() (ent deckt Wörter der VD-Stelle → Eintrag weg) + Runde von vorn;
  vsZeigen(v). Teile-Leiste teilK1(t): VD.schlecht je Teil → gr / hg·N / ro·N (Stufe 2) / gy bzw. .ug = nicht ganz gehört (kapGehoert).
  laenge_pruefen(): zeiten.json-Wörter < 85 % der Buchwörter (ab 30) oder > 10 s Stille am Schluss (ffprobe); menu g_lauf nach vertonen,
  `abhoeren.py laenge`. Leben123: Wortverhältnis sonst 0.98–1.05 (Teil-Titel bis 1.5 wegen Regeln).
  4.4.1: vsGut() (↵, Knopf .vs-ok «✓ gut, fertig»): speichert offenes ent, löscht VD-Einträge mit Art, deren Wörter o decken (alle Kapitel),
  /gut bzw. rgGut für die Regel. GEAENDERT = in der Sitzung korrigierte o (vsKorrigiert nach Autospeichern). VS_START = Basis für #wo-fort.
  4.4.2: textvor.ipa_sauber()/IPA_OK/_ipa(): {ipa:} aufräumen, ungültig → Wort ohne <phoneme> (sonst bricht Azure das Kapitel ab).
  JS gleiche Regeln: ipaLive (beim Tippen), ipaFalsch → .ipa-warn (✓ bereinigen, ohne IPA), nimm()/▶ sperren; azFehler(o,t) bei !r.ok in hoeren/satz
  (data-a x = wie vorher, l = Regel weg). Leben123 hatte 3 ungültige: ',guːmeli' "D'aneli" 'kuːuːh-draht-zaun'.
  4.4.3: festLeiste() in #st-fest (pop-unten, nur EINFACH; data-a x/l, .vs-ok disabled ohne Stelle), aufgerufen am Ende von oeffnen().
  AKT_VS (vsZeigen) + vsAkt() → vsGut auch bei Nachbarwort. ipaLive: ːː → ː; ipaHilfe(ipaBereinigen(...)).
  4.4.4: fremd.espeak() (which, Windows ProgramFiles\eSpeak NG), ipa_vorschlag(wort) = espeak-ng -v de -q --ipa → textvor.ipa_sauber + IPA_OK,
  POST /ipa; feld(a='i') holt ihn: ohne Regel/ent ins Feld, sonst .ipa-vorschlag-Knopf. hoerbuch.pruefen + install('espeak-ng') (winget-ID).
  E2: textvor.sprachen {hoch: …} → <prosody pitch=+20% rate=-10%> (nach ipa, verschachtelt in der Kapitel-prosody); TRENN und trenn_soll jetzt {[a-z]{2,4}: geschützt.
  4.4.5: ausWahl(o)/ausJetzt(o)/AUS_N = select .aus-wahl oben in #pop-wort (EINFACH, ein Wort) → setzen(o,v); Knopfreihe nur ohne EINFACH oder bei Ausdrücken.
  ipaLive: klein, ä→ɛ ö→ø ü→y (textvor.ipa_sauber gleich); .ipa-zurueck schliesst das Feld.
  4.4.6: body.einfach #pop: .pop-inhalt flex column mit order (wort 1, gross 2, feld 3, spieler 4, rest 8, unten 9), resize:both; ipaHilfe Laute in details.laute (localStorage hp-laute).
  4.4.7: VERLAUF (vsZeigen pusht) + vsZurueck() (Knopf .zurueck, Taste ← nur EINFACH); #st-fest eigene Reihe.
  4.4.8: Bug alter Ton nach Autospeichern: speichern(still) trägt jedes o in GEAENDERT ein, korrigiert(w) prüft data-neu + ent + GEAENDERT; gruen(p,neu) markiert auch nach dem Speichern (h3+p).
  Test T: test/hoerpruefung-test.py <kopie>/audio – Playwright, /satz+/hoeren abgefangen, stille Platzhalter-MP3; nur auf Buch-KOPIE (Cloud). 4.4.7 = 3 Fehler, 4.4.8 = alles gut.
  4.4.9: A VORHER{o:Regel vor Sitzung} + zurueckGeht(o); setzen(o,'x') ohne ent → ent = alte Regel (bzw. {a:'l'}). B fremd.BAK: .bak einmal pro Server-Sitzung.
  C kapitel_alter_ton: auch Regeln aus regeln.json, die nicht mehr in der Liste sind (wie txt2mp3 abdruck ^). E speichern() = Kette → speichernJetzt(); neu-sp nutzt speichern(true).
  Test 4.4.8 = 5 Fehler, 4.4.9 = alles gut. Offen aus Review 13.12.: D Vorhör-Markierungen bei Textänderung, F mp3_ordner wie txt2mp3, G Regex-Helfer, H Abhören-Prozess nur wenn an.
  4.5.0: VERS{o,l:[Regelzeilen],i}; versJetzt(o) = ent-Zeile oder REGELN ('' = normal, '#…' = ''); versMerken() in zeigen() und versKn() (oeffnen);
  versGehe(d): ent = {a:'p'} aus der Zeile, {a:'l'} für normal, gleich REGELN → ent weg. Tasten , . · sp.play().catch. Test Abschnitt 8.
  4.5.0 (P1–P6): oeffnen() → station(o,nr) bei EINFACH&&SERVER (pop-ok = ▶ Satz satzKn() · ▶ Wort · ⏭ naechsterSatz; pop-wort = vsHinweis + .einst [ausWahl ✎ versKn] + Regel;
  pop-kn nur bei Ausdrücken); CSS order: pop-gross 1 · spieler 2 · pop-wort 3 · feld 4 · pop-kn 5; #pop-spieler .satz versteckt. Test Abschnitt 9.
  4.5.1 (F1–F6): feldInZeile(f) verschiebt .pop-feld in #pop-wort .einst (vor .vers), station() hängt es vor dem Neuzeichnen ab und wieder an (Fokus/Cursor bleiben);
  CSS: b und .ok versteckt, ✎ per :has weg, .feld-tipp; vsGut übernimmt Feldinhalt zuerst. Test Abschnitt 10.
  4.5.2 (Z1–Z5): station(): #pop-ok = .reihe [✎ · ▶ Wort · ausWahl · ▶ Satz · ⏭] + .einst [Feld · versKn]; #pop-wort = vsHinweis + Regel. feldInZeile → #pop-ok .einst.
  4.5.3: ipaLive: KURZ (N→ŋ …) + '-'→' '; ipaHilfe(v) teilt in Wörter → ipaHilfe1(w,vor,nach) (data-v = ganzer Text); IPA_K/IPA_KB Mitlaute;
  TASTEN/tastatur() + .tast-kn im IPA-Feld (localStorage hp-tast, setRangeText); ipa_vorschlag(): espeak pro Teil (re.split [-\s]+). Test Abschnitt 11.
  4.5.4: oeffnen() lässt .zu im EINFACH; .wort-Klick bei .zu = auf; MutationObserver → localStorage hp-zu; CSS body.einfach #pop.zu (vorher wirkungslos).
  {{PAUSEN}} (AZURE_TRENNPAUSE/EXTRAPAUSE) → pausenKn(), .pause-auf/.pausen im ✎-Feld (hp-pause). Test Abschnitt 12.
  4.5.5: POST /ende → srv.shutdown; beenden(): speichern(true) + VD + /ende, body.beendet + .ende, window.close(); #juhui in filtern() (EINFACH: !vn && alle Kapitel ok/gehört). Test Abschnitt 13.
  4.5.6: menu.g_lauf: noch = abhoeren.stellen() (nur ab_an) + vor_stand()[2]; 0 → Hinweis «6 Verkauf» statt Frage Hörprüfung; Weg-Text 5 «danach 6».
  4.5.7: menu «m» = spalten_zeigen mit Gruppen 1–6, Einstellungen im «Weiteres»-Text; hk/va nur noch als Tasten. HILFE.md: «Das Menü hb» neu + «Die Station». README, docs/landingpage.py (Kachel Hörbuch).
  4.5.7 (H1–H3): menu.hilfe_zeigen(anker) + HILFE_ANKER (untermenue: h, falls frei); fremd GET /hilfe.html + /fonts/*, #hilfe-link; hilfe.py: kein Abschnitt → Suchwort.
  START.md «4. Dein Hörbuch bauen». HILFE.md «Wie pureSATZ entstanden ist» (Aufwand aus git-Zeitstempeln pureSATZ+Leben123: 43 Tage, 88 Sitzungen, ≥180 h, real 250–300 h). Test Abschnitt 14.
  4.5.10: hilfe_zeigen baut hilfe.html neu, wenn älter als motor/HILFE.md, VERSION, START.md (bauen.py hilfe mit HILFE_OEFFNEN=0).
  T (13.12.): «Teil 5» → Regel «Teil 5 = Fünfter Teil» (aussprache-ollie.txt) – Ton sagt «Fünfter Teil», Text zeigt «Teil 5».
- 4.0 Tastenregel: q = eine Ebene zurück (untermenue, hoerbuch_schritt, Fragen), nur im Hauptmenü q = beenden? [j/N]; z bleibt stilles Alias; Geschichten-Kürzel sperren z und q. Popup: Esc/q = zu().
- Menü hb: Kürzel-Mapping am Anfang von hoerbuch_schritt (alte Tasten bleiben). update.py vergleicht bei gleicher Nummer Dateien.

## Offen / Ideen
- Fassung hinten für weitere Befehle: geprüft 21.11. – Bild, Logo, QR, Abstand haben keinen Text; TIMELINE, DRAFT, NOTE, BLOCK nicht sinnvoll.
- `{absatz-mitnehmen}: ja` (3.6, Standard aus): einzeiliger Schlussabsatz allein auf der Seite → Absatz davor geht mit.
