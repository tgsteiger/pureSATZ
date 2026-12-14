# pureSATZ – Änderungen

pureSATZ ist das Satzsystem (der «Motor»), das aus Markdown-Dateien Buch, Umschlag und E-Book macht.
Der Name erinnert an pureRACE, die Zeitmess-Software des Autors von 1994. Bis 2.9.4 hiess es «Motor Leeres Buch».

## 4.5.31 (Dezember 2026) – Verkauf: Protokoll statt «Monsterjob»
- Schritt 6 schreibt sein Protokoll nach `audio/verkauf/verkauf-protokoll.log` (vorher `monsterjob.log` – die alte Datei darf weg); Meldungen heissen «Verkauf».

## 4.5.30 (Dezember 2026) – Playlists auch im Ordner MP3
- `playlist.m3u8` und `playlist.wpl` liegen zusätzlich im Ordner `MP3/`, nur mit Dateinamen – doppelklicken, ohne Ordnerwechsel.

## 4.5.29 (Dezember 2026) – Hörbuch-Paket für alle Standard-Player
- Paket Standard enthält das ganze Hörbuch zusätzlich als **eine .m4b** (Kapitel, Cover, Titel) – Mac: Apple Books/Musik,
  Handy: Hörbuch-Apps, Windows/Linux: VLC.
- Zusätzlich `playlist.wpl` für den Windows Media Player (neben `playlist.m3u8`).
- LIESMICH: zuerst entpacken, welche Datei wofür; Windows: im Ordner MP3 alle markieren und ↵.
- Ohne Vorderseite/COVER_QUADRAT: deutlicher Hinweis «⚠ ohne Cover»; Ersatz ist das Shop-Bild «Hörbuch», falls vorhanden.

## 4.5.28 (Dezember 2026) – Hörbuch-Paket: Playlist für alle Systeme, Teilbild nicht mehr vorgelesen
- Paket: `playlist.m3u8` statt `playlist.m3u` – UTF-8, Umlaute gehen auch unter Windows (jede Systemsprache).
- Teil-Überschriften mit Bild (`# Teil 2|Anhang|…|bild.jpg`): der Bildname kommt nicht mehr in Kapitelname, MP3-Name,
  Playlist und Ton. Bücher mit Teilbild: dieses Kapitel wird einmal neu vertont; die alte MP3 meldet «MP3 ohne Text» (löschen).

## 4.5.27 (Dezember 2026) – Schritt 6: Ordner öffnen, nichts doppelt bauen
- Am Schluss von Schritt 6 (S0 und Probelauf): «o = Ordner öffnen» – Explorer/Finder/Dateimanager auf audio/verkauf/….
- Nochmals 6 ohne Änderungen: Pakete, Hörprobe und Shop-Bilder werden nicht neu gebaut («✓ Pakete aktuell»), solange sie
  neuer sind als der neueste Ton, die Leseprobe, audio.conf und das Buch-PDF.

## 4.5.26 (Dezember 2026) – Hörbuch: Schritt 6 auch als F0-Probelauf
- `hb` → `6` fragt zuerst «↵ = S0 · f = F0-Probelauf» (ohne S0-Schlüssel ist f die Empfehlung; `sh hb.sh verkauf f0`).
  Der Probelauf macht alles gratis mit F0 (vertonen, was fehlt · Pakete · Hörprobe · Shop-Bilder) und legt es nach
  `audio/verkauf/probelauf-f0/` – ohne S0, ohne Kostenfrage, ohne Hochladen; die Azure-Einstellung bleibt.
- Verkauf verlangt das Whisper-Abhören nur noch, wenn es eingeschaltet ist (Standard aus seit 4.4).
- Menü: 6 heisst «Verkauf (S0 · F0-Probe)»; Hilfe «Weitergeben» erklärt den Probelauf.

## 4.5.25 (Dezember 2026) – Vorhören-Schluss sichtbar, Windows-Menü nach u
- Der grüne Balken «✓ Vorhören fertig» aus 4.5.24 war da, aber im Vorhören ausgeblendet (CSS). Jetzt sichtbar.
- Windows: nach `u` warten alte Menüs nicht mehr auf Ctrl+C – vorher fragten beim Abbrechen alle gleichzeitig «Menü beenden?».

## 4.5.24 (Dezember 2026) – Vorhören: klarer Schluss
- Vorhören: sind alle Kapitel mit Ton gehört, bleibt oben ein grüner Balken «✓ Vorhören fertig – 16 / 16 Kapitel gehört · 2 Stellen → im Menü 4 Hörprüfung»
  mit Knopf «⏹ fertig, schliessen» (speichert, beendet den Server, Seite sagt, wie es weitergeht).

## 4.5.23 (Dezember 2026) – Farben unter Windows, aktive Wahl in [ ]
- Menü hb: unten und unter «m mehr» steht die aktive Wahl in eckigen Klammern – `fs [F0] ↔ S0` · `pb [Buch] ↔ Probe` · `ab [aus] ↔ an` –
  auch wo das Terminal keine Farben zeigt (Windows). Reihenfolge fest: Buch vor Probe.
- Windows 10/11: Farben im Menü wie auf Linux und Mac (Titel, ✓, ▶, aktive Wahl gold). Altes Windows: wie bisher ohne Farben.
- Kopfzeile im Hörbuch-Menü: Buch bzw. Probe gold wie F0/S0.

## 4.5.22 (Dezember 2026) – Abstürze bleiben sichtbar
- Stürzt das Menü ab, kommt die Meldung zusätzlich in `fehler.log` im Buchordner (Zeit, Version, System; neueste oben, höchstens 20).
  Windows: das Fenster bleibt offen («↵ = Fenster schliessen»). Neue Bücher: menu.bat hält bei einem Fehler an (pause), fehler.log in .gitignore.
- Menü: `u update` steht in der Zeile «Weiteres» jetzt vorne.
- Hilfe «Wenn etwas klemmt»: Menü stürzt ab → fehler.log.

## 4.5.21 (Dezember 2026) – Fehler im Hörbuch-Menü behoben
- `hb` brach in 4.5.20 mit «UnboundLocalError: voll_» ab (alle Systeme). Behoben; der Hörbuch-Test öffnet jetzt auch das Menü `hb`.

## 4.5.20 (Dezember 2026) – Hörbuch: Version Buch als Standard, klare Zählung
- Neue Bücher: Version **Buch** (alle Kapitel) als Standard statt Probe. Bestehende audio.conf bleibt.
- Menü hb: bei 2 «alles vertont (Buch)» bzw. «alles vertont (Probe: 9 von 16 Kapiteln)», in der Version Buch «12 / 16 Kapitel vertont (Buch)», bis wirklich alles Ton hat;
  unten beim Weg steht jetzt auch `pb Buch ↔ Probe`.
- Vorhören zählt nur Kapitel mit Ton («gehört 9 / 9 … · 7 noch ohne Ton»), ein Teil ohne Ton ist grau gestrichelt statt orange,
  am Schluss «✓ alle vertonten Kapitel gehört (Probe – ganzes Buch: hb → pb)».

## 4.5.19 (Dezember 2026) – Hilfe: Azure-Schlüssel holen
- Hilfe «Hörbuch: Einrichten»: Azure-Schlüssel Schritt für Schritt (Speech-Dienst, F0, Region, Schlüssel 1);
  hb → az: nur einmal einfügen, Region wie im Portal, ✓/✗-Prüfung.

## 4.5.18 (Dezember 2026) – Windows: Vorhören und Hörprüfung spielen
- Windows: Vorhören, Hörprüfung und «▶ mithören» spielten nichts (0:00) – die MP3-Adresse hatte «\» statt «/». Linux und Mac unverändert.
- Hörbuch-Test nimmt die MP3-Adresse jetzt aus der Seite selbst (so fällt so etwas in den Actions auf).

## 4.5.17 (Dezember 2026) – Hilfe: Azure-Fehler
- Hilfe «Hörbuch: Wenn etwas klemmt»: Azure 401 (Schlüssel, Länge) und keine Verbindung (DNS).

## 4.5.16 (Dezember 2026) – Azure-Schlüssel prüfen
- hb → az prüft den Schlüssel gleich nach dem Eintragen bei Azure (vertont nichts, kostet keine Zeichen):
  «✓ Azure nimmt den Schlüssel an» oder «✗ Azure lehnt ab» mit Hinweis.
- hb → c zeigt beim Schlüssel auch die Länge (84 oder 32 Zeichen) – ein mehrfach eingefügter fällt sofort auf.
- hb → az nimmt nur Schlüssel mit 84 oder 32 Zeichen an («✗ 337 Zeichen – mehrfach eingefügt?»).
- Vertonen und Probe brechen bei einem falschen Schlüssel (401) nach dem ersten Fehler ab.

## 4.5.15 (Dezember 2026) – sy ohne GitHub zeigt den Weg zum neuen Motor
- Windows: `hb` → `c` schlägt kein mpv mehr vor – Anhören mit dem Standard-Player (Media Player).
- `sy` in einem Buch ohne GitHub: Hinweis «Nur den neuesten pureSATZ-Motor holen (ohne Anmeldung)? Menü u».

## 4.5.14 (Dezember 2026) – Fremdwörter unter Windows · klare Azure-Fehler
- Windows: hb → c lädt die LibreOffice-Wörterbücher (de_CH, de_DE, en_GB, fr, es, it) nach ~/.config/pureSATZ/hunspell –
  ohne LibreOffice; eine vorhandene LibreOffice-Installation wird auch gefunden.
- Windows ohne hunspell-Programm: Prüfung mit dem Python-Paket spylls (hb → c installiert es). Linux und Mac unverändert.
- Azure-Fehler 401 (Schlüssel/Region) und 429 (Kontingent) mit Hinweis, was zu tun ist.
- Probe und Vertonen melden Fehler jetzt als «✗ … Fehler» statt «✓ fertig».
- Test: Fremdwörter mit spylls (alle Systeme), unter Windows mit den echten Wörterbüchern.

## 4.5.13 (Dezember 2026) – Windows: Hörprüfung
- Windows: Hörprüfung erkennt eine schon laufende (zweiter Server auf Port 8766 war möglich, die alte blieb offen).

## 4.5.12 (Dezember 2026) – Windows-Feinschliff
- Hörbuch-Hilfe (hb ohne Befehl) unter Windows: Explorer/Notepad statt «02.01*» und «tail -30».
- Mac: Leseprobe und Hörprobe zeigen «afplay» statt «mpv» zum Anhören.
- release.py ruft in den Büchern unter Windows update.bat auf; Hörprüfung-Test nutzt den Temp-Ordner des Systems.

## 4.5.11 (Dezember 2026) – Windows nachgerüstet (Linux und Mac unverändert)
- h-Hilfe springt auch unter Windows zum richtigen Abschnitt (kleine Sprung-Datei _hilfe-sprung.html).
- Hörprüfung schon offen (Port 8766): Windows beendet die alte mit netstat/taskkill; Meldung ohne lsof-Hinweis.
- Hörbuch-Meldungen unter Windows: «afplay/mpv datei» → «start "" "datei"», «sh hb.sh» → «.\hb.bat».
- Verkauf HOCHLADEN_*: Pfad unter Windows mit "…" (cmd), Beispiel in audio.conf.
- Neuer Test test/hoerbuch-test.py (ohne Azure, ohne ffmpeg): texte, Prüfseite, Hörprüfung-Server, Port, beenden – in den Actions auf Linux, Mac, Windows.

## 4.5.10 (Dezember 2026) – Hilfe immer aktuell
- h im Menü (Hörbuch, Untermenüs): Ist die hilfe.html im Buch älter als der Motor (HILFE.md, VERSION, START.md),
  wird sie zuerst neu gebaut – vorher öffnete sich eine alte Hilfe ohne die neuen Abschnitte.
- Hilfe «Wie pureSATZ entstanden ist»: Zeile «Wann» – vieles entstand in den Nachtstunden.

## 4.5.7 (Dezember 2026) – Hörbuch-Menü «m» nach dem Weg 1–6
- `hb` → `m`: Einzelschritte nach 1 Texte · 2 vertonen · 3 Vorhören · 4 Hörprüfung · 5 Schlusslauf · 6 Verkauf geordnet,
  Einstellungen kompakt darunter. Nicht mehr gezeigt (Tasten gehen weiter): hk abhören (Whisper), va alles in einem.
- Hilfe: «Hörbuch: Das Menü hb» neu, neuer Abschnitt «Hörbuch: Die Station» (Hörprüfung). README und Webseite nachgeführt.
- Erste Schritte: neuer Punkt «4. Dein Hörbuch bauen» (Weg 1–6 mit Tabelle, sv erklärt); «Wenn etwas klemmt» und «Fahrplan» = 5 und 6.
- Hilfe dort, wo du bist: h in den Untermenüs (Druck, Stichworte, Tabellen, Geschichten, check, Ordner …) springt zum passenden
  Abschnitt, hb → h zu «Dein Hörbuch bauen»; «? Hilfe» in Hörprüfung und Vorhören; unbekannter Anker = Suchwort.
- Hilfe «Wie pureSATZ entstanden ist» (Nachschlagen): Beginn Oktober 2026, rund 360 Versionen, geschätzter Aufwand.

## 4.5.6 (Dezember 2026) – Nach dem Schlusslauf weiter zu 6
- Schlusslauf (5): Ist in der Hörprüfung nichts mehr offen, kommt keine Frage «Hörprüfung öffnen?» mehr, sondern
  «✓ Hörprüfung abgeschlossen, Schlusslauf fertig → nächster Schritt: 6 Verkauf (S0)». Sonst mit Anzahl offener Stellen.
- Menü: bei 5 steht «danach 6 Verkauf», wenn nichts mehr offen ist (sonst «danach wieder 4»).

## 4.5.5 (Dezember 2026) – Hörprüfung beenden
- «⏹ beenden» unten in der Station: speichert, was offen ist, beendet die Hörprüfung, das Menü läuft weiter.
- Alles erledigt: oben rechts «🎉 Juhui, geschafft – beenden» (weiter im Menü: 5 Schlusslauf); «alles geprüft» mit ⏹ beenden.
- Nach dem Beenden: Seite «✓ Hörprüfung beendet» – Tab schliessen (der Browser lässt das nicht immer selbst zu).

## 4.5.4 (Dezember 2026) – Hörprüfung: Station einklappen, Pausen
- ▼ klappt die Station bis aufs Wort zu (wirkte im einfachen Modus bisher nicht). Bleibt zu beim Weiterklicken
  im Text und nach dem Neuladen; Klick aufs Wort oben = wieder auf. Ton und Tasten gehen weiter.
- ✎-Feld: «▸ Pause» aufklappen – , · . [pause 1s] [pause] mit Länge (aus audio.conf), Klick setzt beim Cursor ein.

## 4.5.3 (Dezember 2026) – Hörprüfung: Lautschrift einfacher
- IPA: Bindestrich wird Leerzeichen (zwei Wörter, z. B. «Informatik-Ausbildung»); Vorschlag von espeak pro Wort.
- Betonung und «Laute tauschen» für jedes Wort einzeln; neu auch Mitlaute: ng → ŋ, sch → ʃ, ch → ç / x, r → ʁ / r / ɐ, z → ts.
- «⌨ alle Laute» (erweitert): alle Laute mit Beispielwort, Klick setzt beim Cursor ein.
- Tipp-Kürzel im IPA-Feld: N ŋ · S ʃ · C ç · X x · R ʁ · E ə · I ɪ · O ɔ · U ʊ · A ɐ.

## 4.5.2 (Dezember 2026) – Hörprüfung: eine Knopfzeile
- Oben eine Zeile: ✎ · ▶ Wort · Sprache ▾ · ▶ Satz · ⏭ nächster (bricht bei schmaler Station um, Reihenfolge bleibt).
- ✎-Feld und Fassungen ‹ › direkt darunter, dann Player, Vorhör-Hinweis und Regel, Stand, fertig/weiter.

## 4.5.1 (Dezember 2026) – Hörprüfung: ✎-Feld in der Zeile
- ✎ öffnet das Feld direkt neben der Auswahl (ohne Beschriftung, ohne OK). ↵ = übernehmen + Satz hören, ▶ = nur so anhören, Esc = zu.
- «✓ gut, fertig» übernimmt zuerst, was im Feld steht. IPA-Hilfe und Warnungen gleich darunter.

## 4.5.0 (Dezember 2026) – Hörprüfung: Station neu geordnet, Fassungen durchblättern
- Station: «‹ 2/4 ›» neben ✎ (Tasten , und .) – zwischen den ausprobierten Fassungen eines Worts wechseln
  (eigene, en, fr, IPA …), jedes Mal mit dem Satz. Erste Fassung = Stand beim Öffnen.
- Gilt, solange das Wort in der Station ist; die gewählte Fassung wird wie immer automatisch gespeichert.
- Ungültiges IPA kommt nicht in die Liste, höchstens 10 Fassungen. Schnell weiterklicken gibt keinen Fehler mehr.
- Station von oben nach unten wie der Ablauf: Wort · hören (▶ Satz · ▶ Wort · ⏭ nächster, Player) · einstellen
  (Vorhör-Hinweis, Auswahl, ✎, ‹ ›, Regel) · Stand · fertig/weiter. «▶ neu» weg – ▶ Satz = Taste s (mit Korrektur neu, sonst alter Ton).
  Titel ohne ▶ (Klick spielt weiter das Wort). Nur im einfachen Modus, Whisper-Modus unverändert.

## 4.4.9 (Dezember 2026) – Hörprüfung: sicherer speichern
- «↶ vorher» geht auch nach dem automatischen Speichern – zurück auf den Stand vor dieser Hörprüfung.
- Sicherung der Aussprache-Liste (.bak) = Stand vor dieser Hörprüfung, nicht mehr bei jedem Speichern überschrieben.
- Gelöschte Regel («🗑 normal»): Player spielt den Satz neu, Menü zeigt das Kapitel unter «5 Schlusslauf – wartet».
- Alle Wege speichern gleich und nacheinander (automatisch, ✓ gut, 🔊 neu sprechen).
- Test: test/hoerpruefung-test.py (ohne Azure, auf einer Buch-Kopie).

## 4.4.8 (Dezember 2026) – Korrektur gleich hörbar
- Hörprüfung: Nach dem automatischen Speichern spielt ▶ Satz, Klick aufs Wort, s, → weiter und ← zurück die Korrektur
  (neu gesprochen, Player grün) – nicht mehr den alten Kapitel-Ton. Gilt bis zum Neu-Vertonen.
- Gespeicherte Wörter werden sofort grün markiert, ohne Neuladen.

## 4.4.7 (Dezember 2026) – «← zurück» zur letzten Stelle
- Station: «← zurück» (Taste ←) neben «→ weiter» – springt zur zuletzt besuchten Stelle, mehrmals = weiter zurück.
- Leiste in zwei Reihen: oben «↶ vorher · 🗑 normal · ✓ gut, fertig», darunter rechts «← zurück · → weiter».

## 4.4.6 (Dezember 2026) – Station kompakt und ziehbar
- Station neu geordnet: Auswahl (de ▾) und Regel oben, darunter ▶ neu · ▶ Wort · ✎, dann das Feld, der Player,
  Meldungen und die feste Leiste – ✎ steht nicht mehr unter dem Feld. Passt mit offenem IPA-Feld ohne Scrollen.
- Station mit der Ecke unten rechts grösser oder kleiner ziehen. Auswahl schmal (de · fr · en · es-MX · it · IPA · ✎ eigene).
- IPA: «Laute tauschen» einklappbar (bleibt, wie zuletzt gewählt); lange Hilfetexte im Feld weg.

## 4.4.5 (Dezember 2026) – Station: Aussprache als Auswahl oben, Umlaute in IPA
- Oben in der Station: «Aussprache: [de (normal) ▾]» – zeigt, was gilt, und wechselt sofort (de · fr · en · es-MX · it ·
  IPA · ✎ eigene). Die Knopfreihe unten fällt weg (bei Ausdrücken aus mehreren Wörtern bleibt sie).
- IPA-Feld: ä → ɛ, ö → ø, ü → y und Grossbuchstaben → klein schon beim Tippen (auch beim Vertonen).
- Rotes IPA-Feld: «↶ zurück zu …» schliesst das Feld, es gilt wieder, was vorher galt – man ist nie gefangen.

## 4.4.4 (Dezember 2026) – IPA-Vorschläge mit espeak-ng, Ausruf {hoch: …}
- Klick auf IPA: Hat das Wort noch keine Lautschrift, steht der Vorschlag von espeak-ng gleich im Feld (z. B. huch → hˈʊx),
  die Knöpfe darunter bieten Betonung und Laute zum Tauschen. Gibt es schon eine, erscheint «Vorschlag: …» als Knopf.
- hb → c (Programme prüfen) schlägt espeak-ng vor und installiert auf Wunsch: Linux «sudo apt install espeak-ng» ·
  Mac «sudo port install espeak-ng» (MacPorts) bzw. «brew install espeak-ng» (Homebrew – pureSATZ nimmt, was da ist) ·
  Windows «winget install eSpeak-NG.eSpeak-NG». Ohne espeak-ng bleibt alles wie bisher.
- Neu in der Aussprache-Liste: {hoch: Huch!} = höher und etwas langsamer gesprochen (Ausruf, Überraschung),
  z. B. «huch = {hoch: Huch!}». Im ✎-Feld steht der Hinweis.

## 4.4.3 (Dezember 2026) – Station: feste Leiste unten, IPA-Hilfe prüft mit
- Station unten immer gleich: «↶ wie vorher» · «🗑 normales Wort» · «✓ gut, fertig» · «→ weiter» – was gerade
  nichts tut, ist grau statt weg. Oben nur noch die Werkzeuge (▶ neu, ▶ Wort, ✎, Sprachen, IPA).
- «✓ gut, fertig» (↵) gilt für die Stelle, an der du bist – auch wenn du ein Wort daneben angeklickt hast.
- IPA: doppeltes «ːː» wird zu «ː», die Vorschläge (Betonung, Laute) kommen aus der bereinigten Lautschrift,
  ein Klick auf einen Vorschlag spielt nur ab, wenn die Lautschrift gültig ist.

## 4.4.2 (Dezember 2026) – Lautschrift sicher: kein Stummschalten mehr
- ✎/IPA-Feld: «:» wird beim Tippen zu «ː», «'» zu «ˈ», «,» zu «ˌ». Ungültige Zeichen (z. B. «-», Grossbuchstaben, Ziffern)
  → roter Hinweis «kein gültiges IPA» mit «✓ bereinigen» und «ohne IPA: Wort»; OK übernimmt erst, wenn es gültig ist.
- Liefert Azure keinen Ton, steht in der Station «✖ Azure kann das nicht sprechen» mit «↶ wie vorher» (eigene Änderung
  zurück) und «🗑 normales Wort» (Regel weg) – statt einem stummen Player.
- Vertonen: ungültige Lautschrift in der Aussprache-Liste bricht kein Kapitel mehr ab – sie wird aufgeräumt
  (: ' , klein, ohne -), sonst wird das Wort normal gesprochen.
- Getestet mit 120 zufälligen Klicks und Tasten in der Hörprüfung: keine Fehler.

## 4.4.1 (Dezember 2026) – Hörprüfung: «✓ gut, fertig»
- Station: «✓ gut, fertig» (↵) statt «✓ Satz ok» – Markierung weg (auch alle anderen Stellen desselben Wortes im Buch),
  Regel in der Wortliste als gut abgehakt, weiter zur nächsten Stelle.
- Korrigiertes zählt auch nach dem automatischen Speichern als erledigt (vorher blieb die Stelle stehen).
- Aufgeräumt (wenn Abhören aus): Vorhören-Hinweis auf einer Zeile, kurze Meldung «✓ gespeichert · s = anhören»,
  ohne «Kxx passt», ⚑, «merken», «Kapitel passt», «alter Ton»; Tastenzeile kurz; Balken rechts = «N von M Stellen erledigt».

## 4.4 (Dezember 2026) – Hörprüfung einfach: nur deine Stellen, Whisper aus
- Hörprüfung zeigt nur noch die Stellen, die du im Vorhören markiert hast. → weiter geht sie der Reihe nach durch
  (Wort, deine Angabe, Satz spielt); ist das Wort korrigiert (✎, Sprache, IPA), gilt die Stelle beim → weiter als
  erledigt, sonst ✓ Satz ok. Am Ende «↻ wieder von vorn», bis nichts mehr offen ist. Oben: «N Stellen von dir offen ·
  51/53 Kapitel gehört». Filter (anders, fehlt, fremd, fr/en …), Maschinen-Liste und Fremdwort-Scan sind weg.
- Teile-Leiste in der Hörprüfung: grün = fertig · hellgrün ·N = gehört, N Stellen offen · rot ·N = «sehr schlecht»
  offen · gestrichelt = noch nicht ganz gehört. Klick = erste offene Stelle im Teil.
- Abhören mit Whisper ist aus (Standard): Ollie spricht gut, die Maschine meldete fast nur Pseudofehler.
  Einschalten: hb → m → ab (ABHOEREN="an" in audio.conf) – dann ist alles wie in 4.3.
- Längenprüfung statt Whisper nach dem Vertonen (Schritt 2 und 5): Azure-Wörter gegen Buchwörter und Stille am
  Schluss – meldet abgeschnittene Kapitel. Allein: sh hb.sh abhoeren laenge.
- Menü hb: Schritt 4 «N Stellen von dir offen», Schritt 3 wird empfohlen, bis alles vorgehört ist.

## 4.3 (Dezember 2026) – Hörbuch: Vorhören als eigener Schritt, Hinweise per Klick, farbige Teile
- Menü hb: der Weg hat 6 Schritte – 1 Texte · 2 vertonen · **3 Vorhören (neu)** · 4 Hörprüfung · 5 Schlusslauf · 6 Verkauf
- Vorhören (hb → 3, `sh hb.sh fremd server vor`): Buch ruhig lesen, läuft über die Kapitel durch, Tempo 1× bis 2×.
  Klick auf ein Wort (oder mehrere mit der Maus) = kleines Fenster beim Wort, der Ton läuft weiter: Aussprache · Betonung ·
  Pause · Fremdsprache (Tasten a b p f), dann 1 schlecht / 2 sehr schlecht – nur sammeln, nichts ändern. Doppelklick = ab hier.
  Ohne Fenster: 1 / 2 = ganzer Satz (kurz nach Satzende der Satz davor). ← / → Satz, ␣ Pause, k Kapitel (mit «✓ gehört»).
  Gehörtes wird blass, der Schleier dauert 8 s. Gespeichert in audio/vorhoeren.json. Nichts drücken = gut.
- Hörprüfung: Stellen in gut vorgehörten Sätzen fallen weg (passt), Fremdwörter dort werden nicht mehr gezeigt;
  Hinweise ⚠ kommen mit → weiter zuerst dran, die Station zeigt «Vorhören: Betonung · sehr schlecht» und hebt das passende
  Werkzeug hervor (IPA, Sprachen, ✎ mit Pausen-Vorschlag); «✓ Satz ok» (↵) nimmt den Hinweis weg.
- Farbige Teile-Leiste oben (V · T1 … T6 · An · Üb …): rot = wenig, orange = halb, grün = fertig – im Vorhören gehört,
  in der Hörprüfung erledigt; Klick = dorthin.
- Hörprüfung und Vorhören: Text gestaltet wie im Buch – Titel gross, fett und kursiv aus audio/_buch-hoerbuch.md, Kapitel grösser.
- Station: breiter und kompakter (passt ohne Scrollen, nie unter der Kopfzeile), «nur …» als Auswahl statt Knopfreihe,
  ⏭ Satz neben dem Player, ▶ direkt beim ✎/IPA-Feld spielt genau das Getippte; Klick auf Betonung/Laut spielt gleich ab.
- release.sh baut jetzt auch die Webseite (docs/, GitHub Pages) neu – dort stand noch 3.6.2.
- README, Webseite und Hilfe neu geordnet nach Wichtigkeit: gedrucktes Buch · PDF · E-Book (EPUB 3 und EPUB 2) · Hörbuch · Rest;
  README mit eigenem Abschnitt Hörbuch und E-Book.

## 4.1 (Dezember 2026) – Hörprüfung: neu sprechen, Proben im Browser
- Hörprüfung: speichert automatisch 4 s nach dem letzten Entscheid (ohne Neuladen; 💾 bleibt); Tasten b = bis hier passt, K = Kapitel passt
- Hörprüfung: IPA-Hilfe zum Wort (Betonung und Laute pro Vokal zum Anklicken, z. B. ˈdaneli · daˈneli · daˈnɛli); Station unten: «✓ bis hier passt (n)», «✓ Kxx passt», → weiter und ⏭ Satz (gold)
- Hörprüfung: aktuelles Kapitel in der Kapitel-Liste hervorgehoben; oben neben «K23 …» Knopf «✓ K23 passt (n offen)» – danach weiter zur nächsten offenen Stelle (auch bei «Kapitel fertig gehört»); in der Station → weiter und ⏭ Satz unten rechts, weg vom Bearbeiten
- Hörprüfung wird jetzt wirklich weniger: Stellen mit Entscheid (z. B. de, ✎) gelten nach 💾 als erledigt; → weiter macht nach dem Neustart bei der letzten Stelle weiter statt wieder vorn; Stellen ohne Markierung im Text kommen am Buchende dran; dann «↻ Buchende – wieder von vorn (N offen)»
- Wortliste: ✓ gut pro Regel, Ankreuzen + «✓ ausgewählte gut», abgehakte grau am Ende, «x von N gut», «nur ungeprüfte»; gespeichert in audio/wortliste-gut.txt (Regel-Reihenfolge bleibt), eine geänderte Regel ist wieder ungeprüft
- 🔊 neu sprechen beim Kapitel: speichert Ungespeichertes, spricht das Kapitel neu (nur F0) und spielt es nach dem Neuladen ab.
- ✎ und IPA: Eingabefeld direkt im Popup statt Browser-Fenster (↵ OK · Esc zurück), Hinweise darunter.
- s / Satz anhören klingt wie das Kapitel: Zeilenenden bleiben (kurze Pause), Trennpause nach «:», «;», «·», «–» (auch bei hb.sh probe).
- Proben: audio/probe-*.txt unten in der Hörprüfung – ▶ je Variante, ✓ nehmen übernimmt {ipa: …|Wort} als Regel.
- Station statt Popup: immer offen (oben rechts, verschiebbar, Platz bleibt), mit Player, ✓ passt, → weiter, Sprachen, ✎/IPA,
  Stand + 💾 und Meldungen. Knöpfe rechts und Leiste unten entfallen (ohne Server bleibt die Leiste mit 📋 kopieren).
  ▁ / Esc / q = einklappen, Klick auf den Kopf = aufklappen, Doppelklick = zurück an den Standardplatz.
- Liste = Übersicht: Klick auf die Zeile springt zur Stelle und füllt die Station, aktive Zeile hervorgehoben; Sprach-/✎-Knöpfe
  nur noch in der Station (✓ passt bleibt in der Zeile). Gewählter Entscheid leuchtet in der Station. Alte Kandidaten-Tabelle (tot) entfernt.
- Aufgeräumt: sprachen() / [pause] / Trennpause nur noch in textvor.py (Kapitel und Proben gleich) · fremd.py: ein Azure-Helfer
  für Wort/Satz, ein Starter fürs Vertonen im Hintergrund · CSS der Station in einer Regel · Mac: Proben zeigen afplay statt mpv.
- Läuft schon eine Hörprüfung (Port 8766 belegt): Frage «Alte beenden und neu starten? [J/n]» statt Fehler · Kopfzeile «hb Hörprüfung» statt «hb fremd server».
- ✎/IPA ausprobieren: ↵ = übernehmen + Satz hören, ⇧↵ = nur das Wort, das Feld bleibt offen zum Weiterändern, Esc = fertig.
- Führung zum Abschluss: entschiedene Stellen gelten sofort als erledigt (→ weiter überspringt, Zähler sinkt) · in der Station «offen: → alle · fehlt · anders · …
  · en · es» mit Anzahl (stellt den Filter oben ein) · «keine Stelle im Filter – alle zeigen» · ✓ Kapitel passt (offene Stellen auf passt,
  Kapitel geprüft, audio/kapitel-geprueft.txt, oben «12/53 Kapitel geprüft») · am Kapitelende «✓ Kapitel passt?» · «✓ alles geprüft → Menü 4»
  · Filter starten immer mit allen Stellen · «↻ da weitermachen» bei der letzten Stelle.
- Player in der Station: rot + «alt» = Kapitel-Ton ohne neue Korrekturen, grün + «neu» = frisch mit Korrektur (ganzer Text beim Darüberfahren);
  Chrome/Brave/Vivaldi färben auch den Balken, andere Browser bekommen einen Tipp.
- Station: grüner Knopf «▶ neu» (Satz frisch mit allen Korrekturen = so klingt es nach dem Schlusslauf) und grünes «✓ passt» = der neue Ton passt.
- Fix: zwei Tabs der Hörprüfung offen, einen geschlossen → Server ging aus («Failed to fetch»). Jetzt Puls alle 3 s; Meldung sagt klar «Server aus – Menü 3».
- «⏭ Satz» / Taste n = nächsten Satz abspielen · ✎-Feld zeigt das Wort («✎ Dancefloor:») und wandert nicht mit – beim Wortwechsel wird Getipptes
  automatisch als Entscheid übernommen (orange, mit – zurücknehmbar).
- Station: obere Reihe ▶ neu · ✎ · ✓ passt · → weiter · ⏭ Satz (✎ und Taste e für jedes gewählte Wort), Einklapp-Dreieck grösser.
- Fix: ein Wort gilt nur als Teil einer Wortgruppen-Regel («Trance Healing»), wenn die ganze Gruppe dort steht – «Trance» allein ist wieder eigenes Wort.
- Station: «↶ zurück» steht beim Entscheid (statt «–» unten), «🗑 Regel löschen» bei der gespeicherten Regel; Sprachen + IPA in einer Reihe.
- ✎/IPA-Feld: OK gold «↵ OK» = Neues zum Übernehmen, grau «✓» = schon übernommen · gleich wie die gespeicherte Regel = kein neuer Entscheid, nur hören
  · Sprache/↶/🗑 schliessen ein offenes Feld · Entscheid zeigt «(ersetzt die Regel unten)».
- Eigener Text + Sprache: ✎ offen, dann en/fr/… klicken → «{en: Pure Race}» (de = wieder ohne); nach Sprache beginnt ✎ mit «{en: Wort}».
  Fix: nach ↵ im Feld zeigte die Station den neuen Entscheid nicht (Code durch Kommentar verschluckt).
- Ausdrücke aus mehreren Wörtern: in der Station «Teil: Trance · Healing» – Teil wählen, dann Sprache = nur für dieses Wort
  («Trance Healing = {fr: Trance} {en: Healing}»), nichts gewählt = für alles; geht auch mit offenem ✎-Feld · «▶ Wort» neben «▶ neu»
  · Satz für einen Ausdruck beginnt bei dessen erstem Wort.
- Abkürzungen (Dipl., Prof., inkl., evtl. …) sind kein Satzende: Satz hören/⏭ Satz laufen weiter, beim Vertonen keine Satzpause mehr danach.
- Schneller zum Abschluss: «→ Pause» wählen → «✓ alle 76 Pause passt» (auch anders/fehlt/unsicher) · Kapitel-Übersicht über der Liste
  (offene je Kapitel, ✓ passt, Klick = hin) · Kopfzeile rechts zeigt «x / 53 Kapitel geprüft · n offen» statt der Scroll-Stelle
  · nach 💾 bleibt die Seite am gleichen Ort, die Station zeigt dasselbe Wort.
- Eigene Marken «⚑ meine»: ⚑ in der Station (Wort/Satz) und «⚑ merken» beim Kapitel, «→ ⚑ meine N» springt durch, nochmals ⚑ = erledigt;
  gespeichert in audio/hoerpruefung-merken.txt, gemerkte Kapitel oben in der Übersicht, oben «⚑ N».
- Kopfzeile: «☰ Kapitel» (oder Klick auf «K20 · Name», Taste k) = Sprungliste aller Kapitel mit ⚑/✓/offen · «☰ Wortliste» springt zur Aussprache-Liste.
- → weiter: zeigt das Wort der Stelle, nicht das erste Wort der Markierung («viele» statt «ass»).
- Leben123: audio/probe-berner.txt (Bärner, Bärndütsch, Muri-Gümligen, Gsteiger, Schweibenalp, Aare, Burgdorf).

## 4.0 (Dezember 2026) – Hörprüfung: das Popup als kleine Arbeitsstation
- Popup verschiebbar: am Kopf ziehen, die Stelle bleibt für die nächsten Wörter (Doppelklick auf den Kopf = wieder beim Wort). ✕ oder Esc schliesst.
- Knöpfe nach Zweck in Zeilen: ⏯ + Player · ✓ passt · → weiter · de fr es-MX en it · ✎ IPA (– Entscheid zurücknehmen rechts).
- Der Player (Zeit, Regler, Ton) ist im Popup, solange es offen ist; die Knöpfe rechts (▶ ✓ →) verschwinden so lange.
- ✓ passt, → weiter, ↵ und → im offenen Popup: das Popup wandert mit zur nächsten Stelle.
- «de» = Standardsprache: das Wort sieht im Text wieder normal aus (nicht mehr durchgestrichen), solange ungespeichert nur der orange Rahmen.
  Die Standardsprache steht als STANDARD = "de" oben in audio/fremd.py (Vorbereitung für Bücher in anderen Sprachen).
- Taste q = zurück (Standard wie less/htop): überall angezeigt statt z, eine Ebene zurück; im Hauptmenü q = beenden? [j/N]. z geht still weiter.
  Popup: Esc oder q schliesst. Cockpit (pureWORLD) beim Beenden mit Ungesendetem: x = ohne abgleichen, q = zurück.
- Klarere Hinweise auf den Knöpfen de und –. Cockpit/Mac: erster Buchstabe in der Eingabezeile mit ⌫ löschbar (pureWORLD).

## 3.9.37 (Dezember 2026) – Hörprüfung: wo bin ich? · «8ung» als ein Wort
- Oben läuft beim Scrollen eine graue Zeile mit: Kapitel (K12), Titel, «Kapitel 12 / 40» und Balken; vor jedem Kapiteltitel ein kleines K-Schild.
- Ziffern direkt vor Buchstaben gehören zum Wort («8ung», «4000er»): anklickbar als Ganzes, Aussprache-Regel z. B. «8ung = Achtung».
- Zahlen sind in der Hörprüfung anklickbar (49, 7+7, 1995): ✎ z. B. «49 = neunundvierzigsten», anhören mit s.
- Webadressen werden vorgelesen: «thomasgsteiger.ch/buch» → «thomasgsteiger Punkt c h Schrägstrich buch» (www und Endung buchstabiert).
- Lautschrift in der Wortliste: {ipa: la ˈbambələ|La Bambele} – Aussprache Laut für Laut (Azure <phoneme>), für Namen/Titel, die sonst nicht klappen.
  In der Hörprüfung: Knopf «IPA» im Popup (mit Spickzettel ˈ ə ɛ æ ʃ ç x ː), anhören mit s.
- Popup-Knöpfe in der Reihenfolge de · fr · es-MX · en · it (de = deutsch lassen, wie die anderen) · Mac zeigt afplay statt mpv · Hilfe ergänzt (IPA, Zeilen-Regeln, Schlusslauf).
- Aussprache: Text in {en: …} wird von späteren Regeln nicht mehr verändert; Webadressen erst nach den eigenen Regeln; «Vier., » → «Vier.»;
  ganze Zeilen als Regel möglich (Liedtitel), lange Zeilen-Regeln markieren nicht mehr jedes «und» in der Hörprüfung.
- Zeilenumbruch im Absatz ohne Satzzeichen (Liedzeilen, Gedichte) = kurze Pause beim Vorlesen (Komma nur im Hörtext).
- Rechts unter ▶ zwei Knöpfe «✓ passt» (wie ↵) und «→ weiter» (wie →); erledigte Stellen bleiben grün markiert.
- Popup zeigt unter der Regel, wie viele Stellen sie trifft («gilt für alle 8 Stellen im Buch») – jede Korrektur gilt fürs ganze Buch.
- 💾 speichert nur noch (kein Neu-Vertonen im Hintergrund, kein Warten beim Schliessen). Anhören mit s, in den Ton kommt alles im Schlusslauf hb → 4.
- Menü hb: Weg 1–5 – neu 4 Schlusslauf (alle Korrekturen auf einmal vertonen + abhören, danach wieder 3), Verkauf jetzt 5.

## 3.9.36 (Dezember 2026) – Hörprüfung: Aussprache-Liste zum Durchhören
- «Schon in der Aussprache-Liste»: Klick auf einen Eintrag = anhören + bearbeiten (gleiches Popup wie im Text, mit 💾),
  keine 7 Knöpfe mehr pro Zeile; Suchfeld oben; «×N im Buch» springt zur Stelle im Text und spielt ab (nochmals = nächste).

## 3.9.35 (Dezember 2026) – Hörprüfung: speichern im Popup
- Nach einer Korrektur bleibt das Popup offen, zeigt die Änderung und hat gleich «💾 speichern» – kein Weg nach unten.

## 3.9.34 (Dezember 2026) – Hörprüfung: ab dem angeklickten Wort
- Klick auf ein Wort spielt ab diesem Wort bis zum Satzende (alter Ton oder neu) – weiter vorne klicken = mehr hören,
  auf das letzte Wort = nur dieses Wort.

## 3.9.33 (Dezember 2026) – Hörprüfung: orange = noch speichern, grün = gespeichert
- Korrigierte, aber noch nicht gespeicherte Wörter sind orange umrandet (im Text und in der Liste).
- Nach 💾 grün umrandet, bis das Kapitel neu vertont ist – dann ist das Wort fertig und das Grün verschwindet.

## 3.9.32 (Dezember 2026) – release.sh: eine Frage mit Ziffern
- `sh release.sh` fragt nur noch einmal: 1 übernehmen (↵) · 2 Selbsttest, dann übernehmen · 3 nur Selbsttest · 0 abbrechen.

## 3.9.31 (Dezember 2026) – Hörbuch-Menü: Stand und Erklärung je Schritt
- Weg 1–4 mit Zeichen: ✓ erledigt · ▶ hier weiter (↵) · ○ später, dazu der Stand (53 Kapitel · 3 warten · 231 offen ·
  zuletzt 05.12.) und grau in einer Zeile, was der Schritt macht.
- 4 Verkauf startet nur mit «j» (kostet S0) – nie aus Versehen mit zweimal ↵.

## 3.9.30 (Dezember 2026) – Hörbuch-Menü: der Weg 1–4
- Hörbuch-Menü zeigt nur noch den Weg: 1 Texte · 2 vertonen + prüfen · 3 Hörprüfung · 4 Verkauf, mit Stand
  («3 warten», «231 offen») und Empfehlung: ↵ = der nächste sinnvolle Schritt. z = zurück.
- Einrichtung (Programme, Azure-Schlüssel, Stimme + Probe, Wortliste von früherem Buch) steht oben nur, solange etwas fehlt.
- Neu: wl = Wortliste (aussprache-*.txt) eines früheren Buchs übernehmen – gleiche Wörter bleiben, Sicherung .bak;
  «n» = nicht mehr fragen (holen über m → wl).
- Alle Einzelschritte unter m mehr …; alle alten Kürzel (hu, vp, sv …) gehen weiter.
- Texte beim Start der Hörprüfung nachgeführt (Klick = Satz, ⏯ = Pause, 💾 vertont neu).

## 3.9.29 (Dezember 2026) – Hörprüfung: eine Liste für alles
- Fremdwörter aus dem Scan stehen jetzt in derselben Liste wie die abgehörten Stellen (Art **fremd**, Filter oben).
  Die Tabelle «Kandidaten» fällt weg; fr/en/es/it oben zählen die Fremdwörter mit.
- Fremdwörter sind im Text markiert: ↓ nächste Stelle, →, ↵, ␣, e, s und ▶ Satz gelten auch für sie.
- ▶ beim Fremdwort springt zur Stelle im Text und spielt ab, nochmals = nächste Stelle (2/9).
- ✓ passt beim Fremdwort = deutsch lassen (nach 💾 kommt es nicht wieder).
- Steht ein Wort schon als abgehörte Stelle in der Liste, gibt es keine zweite Zeile.
- Scan: Bindestrich-Wörter mit deutschem letztem Teil (Mini-Trampolin, VIP-Gäste, ur-ur-uralt) gelten als deutsch.
- Immer das Korrigierte hören: steht im Satz ein korrigiertes Wort (gespeichert, aber noch nicht vertont, oder
  ungespeichert), spielen ▶ in der Liste, ↓, ␣ und Doppelklick den Satz **neu** statt des alten Tons.
- Nach fr/en/✎ kommt gleich der ganze Satz neu (statt nur das Wort). Unten steht rot «alter Ton» bzw. grün «neu».
- ▶ Satz spricht zuverlässig mit Korrektur: Wort und Satz laufen nacheinander, ungespeicherte Entscheide gelten zuerst.
- Nach 💾 vertont die Seite die geänderten Kapitel im Hintergrund neu (nur F0, gratis; bei S0 im Menü hb → vp),
  danach lädt sie sich neu. Tab schliessen wartet, bis das Vertonen fertig ist. Log: audio/vertonen-hintergrund.log
- **Ein Player, ein Klick:** Klick auf ein Wort spielt den ganzen Satz (mit Korrektur neu, sonst der alte Ton genau
  dieses Satzes, hält am Satzende) und öffnet das Popup. Das Wort oben im Popup antippen = nur das Wort.
- Schwebender Knopf ⏯ rechts (und Leertaste) = Pause/weiter, immer am selben Ort; nach einem Satz liest ⏯ im Kapitel weiter.
  Darunter steht «alter Ton» (rot) oder «neu» (grün). Alles läuft im selben Player unten (mit Zeit).
- Popup schlanker (ohne ▶ und ▶ Satz), kein Doppelklick und kein ▸ mehr; ▶ in der Liste, ↓ und → spielen ebenfalls den Satz.
- Tastatur: ␣ Pause/weiter · s Satz nochmals · → nächste Stelle · ↵ passt · e ✎

## 3.9.28 (Dezember 2026) – Hörprüfung: Satz mit Korrekturen hören
- Hörprüfung: **▶ Satz** im Popup (Taste `s`) spricht den ganzen Satz frisch – mit der Aussprache-Liste und den noch
  nicht gespeicherten Korrekturen. Doppelklick (alter Ton) zeigt dazu einen Hinweis.

## 3.9.27 (Dezember 2026) – Update holt auch bei gleicher Nummer
- `sh update.sh` / `update.sh lokal`: hat der Motor dieselbe Nummer, aber andere Dateien (z. B. zweimal freigegeben),
  zeigt das Update, welche, und spielt ihn nach Frage trotzdem ein.

## 3.9.26 (Dezember 2026) – Hörprüfung: Doppelklick = ab hier
- Doppelklick auf ein Wort im Text spielt ab genau diesem Wort (kein Popup). Pause unten, Doppelklick – weiter.

## 3.9.25 (Dezember 2026) – Hörprüfung: ▶ in der Liste springt im Text hin
- ▶ in der Liste springt sofort zum Wort im Text (eingerahmt, Tastatur ↵/e gelten dafür) und spielt ab.
- Bringt die zweite Fassung von 3.9.24 (▸ pro Absatz, fr statt es, Weiterlaufen) sicher in alle Bücher.

## 3.9.24 (Dezember 2026) – Weniger Fehlalarme · Gruppen · Tastatur
- Abhören: was nach Kölner Phonetik gleich klingt, ist kein Fehler mehr (House/Haus, Akne/Agne, Dancefloor/Densfloor) –
  bei Leben123 168 → rund 60 «anders».
- Hörprüfung: gleiches Wort, gleiche Art = eine Zeile «×N», ✓ passt gilt für alle. Sprach-Filter oben (fr · en · es · it,
  nur was vorkommt; Klick = nur diese Sprache). Tastatur: ↵ passt + weiter · Leertaste nochmals · e ✎ · → weiter.
- Hörprüfung: «→ nächste Stelle» springt nicht mehr zurück, wenn der Ton schon läuft und die Stelle gleich kommt –
  er läuft einfach weiter (kein doppelter Satz). Französische Akzente (â ç è ê ô …, sonst é/à) gelten als fr, nicht es.
- Hörprüfung: kleiner grauer ▸ vor jedem Absatz = ab hier abspielen (mit Leuchtstift).

## 3.9.23 (Dezember 2026) – vp hört wieder ab
- Behoben: `vp` (vertonen + prüfen) hörte nichts ab, wenn das erste Kapitel beim Start des Abhörens noch nicht fertig
  vertont war (seit 3.9.13). Der Bericht zeigt bei neu vertonten Kapiteln nicht mehr die alten Funde, sondern
  «noch nicht abgehört». Meldung ohne «sh hb.sh fremd server».

## 3.9.22 (Dezember 2026) – Menü hb mit Kürzeln
- Menü `hb`: Kürzel mit zwei Buchstaben, nach Gruppen – Hören `hp` `hw` `hk` `hu` · Vertonen `vf` `vp` `vk` `vt` `va` ·
  Weitergeben `pa` `pr` `pl` · Fassung `pb` (Version Probe ↔ Buch, vorher «Umfang») `fs` (Stufe F0 ↔ S0) `sv` (S0-Verkauf) ·
  `ei` `az`. Die alten Einzelbuchstaben gehen weiter. Meldungen und Hilfe nennen die neuen Kürzel.
- Nach der Hörprüfung: «jetzt vertonen + prüfen (vp, F0, nur geänderte Kapitel)? [J/n]».

## 3.9.21 (Dezember 2026) – Hörprüfung: Server bleibt · Filter «nur diese»
- Hörprüfung: Server blieb nach 💾 nicht immer offen («Failed to fetch», Mithören ging nicht) – behoben: die Seite
  meldet sich nach dem Laden («da»), erst wenn das ausbleibt, beendet sich der Server.
- Filter oben: Klick = **nur diese Art**, nochmals = alle. Nach «↓ nächste Stelle» scrollt das Mithören ~15 s nicht mit.

## 3.9.20 (Dezember 2026) – Hörprüfung: Filter oben · ✓ passt im Text
- Hörprüfung: oben eine feste Leiste mit Filter (anders · fehlt · unsicher · Pause · ✎ korrigiert, mit Anzahl; korrigierte
  standardmässig aus, der Filter bleibt nach dem Neuladen) und «↓ nächste Stelle» (springt im Text hin und spielt ab).
  Markierte Wörter im Text haben im Popup die Stelle und **✓ passt** – danach geht es gleich zur nächsten Stelle.

## 3.9.19 (Dezember 2026) – Hörprüfung: Tab zu = fertig · Menü zeigt wartende Kapitel
- Hörprüfung: Tab schliessen beendet den kleinen Server von selbst (Neuladen nicht) – das Menü macht gleich weiter
  mit «Ton jetzt neu machen? [J/n]», ohne Ctrl+C im Terminal.
- Menü `hb`: bei `g` steht rot «· 7 Kap. warten», wenn Regeln neuer sind als der Ton (`fremd.kapitel_alter_ton()`).

## 3.9.18 (Dezember 2026) – Hörprüfung: Korrigiertes sichtbar, Ton gleich neu
- Hörprüfung (`hb` → `u`): Stellen mit einer Regel, die neuer ist als der Ton, sind grün – «✎ korrigiert → … · wartet auf
  neuen Ton (hb → g)»; ▶ rechts spricht die Korrektur (auch in Wortgruppen wie «Welt der Informatik»).
  Beim Kapitel steht «alter Ton – hb → g», wenn darin eine neue Regel greift (Vergleich mit `mp3-…/regeln.json`).
- Hörprüfung mit Ctrl+C beenden: wurde gespeichert, fragt das Menü «Ton jetzt neu machen (hb → g, F0)? [J/n]» –
  danach wieder die Hörprüfung, so lange, bis nichts mehr korrigiert wird. Gilt nach `u`, `b` und `g`.

## 3.9.17 (Dezember 2026) – Ctrl+C ohne Fehlertext
- Hörprüfung (`hb` → `u`) mit Ctrl+C beenden zeigt «Hörprüfung beendet.» statt eines Python-Fehlertexts; auch sonst
  bricht `hb` bei Ctrl+C ohne Fehlertext ab. Bringt die Umbenennung «Hörprüfung» (3.9.16) in alle Bücher.

## 3.9.16 (Dezember 2026) – Prüfseite: Speichern sichtbar
- Die Prüfseite heisst jetzt **Hörprüfung** (`hb` → `u`, Menü «Hörprüfung: hören + korrigieren»).
- `hb` → `u`: ▶ spricht nur noch die Korrektur. Ungespeichertes ist sichtbar («● 1 noch nicht gespeichert», Knopf
  «💾 1 Änderung speichern» gold); nach dem Speichern grün «✓ gespeichert – wirkt beim nächsten hb → g» statt Fenster;
  Seite verlassen mit Ungespeichertem fragt nach.

## 3.9.15 (Dezember 2026) – Prüfseite: Aussprache leichter testen
- `hb` → `u`: nach ✎ OK (oder fr/en/es/it) spielt die Korrektur sofort – **zuerst neu, dann das Original**.
  Knopf «▶ neu · alt», das Popup zeigt den Entscheid («→ Informatik = …»), nach 💾 klare Bestätigung mit nächstem Schritt.

## 3.9.14 (Dezember 2026) – Hörbuch: Umfang Probe · Verkauf in einem Rutsch
- Neu `hb` → `n`: **Umfang Probe ↔ Buch** (`UMFANG` in `audio.conf`, neue Bücher «probe»). Probe = vertonen, abhören
  und `hb` → `g` nur für die Kapitel der Leseprobe (aus dem Text, vor dem Vertonen); `hb` → `g` macht am Schluss
  gleich die Hörprobe und spielt sie ab. Später auf «Buch»: nur die übrigen Kapitel kommen dazu, nichts doppelt.
  Fehlt die Leseprobe, fragt pureSATZ «Leseprobe jetzt bauen? [J/n]». Kopfzeile zeigt z. B. `Probe · F0`.
- Neu `hb` → `d` (`sh hb.sh verkauf`): **Monsterjob Verkauf** – startet erst, wenn F0 fertig ist (alles vertont,
  abgehört, Hörprüfung leer, Leseprobe, S0-Schlüssel), dann S0 + Kosten-Frage → vertonen und abhören gleichzeitig
  (neue Stellen = Halt) → Hörbuch Standard + HiFi → Hörprobe MP3 + M4B + ZIP → Shop-Bilder → hochladen nach Frage
  (`HOCHLADEN_STANDARD` / `_HIFI` / `_HOERPROBE` in `audio.conf`, `{datei}` = Pfad). Nochmals `d` = macht weiter.
  Rechner bleibt wach (caffeinate / systemd-inhibit), Zeiten in `audio/verkauf/monsterjob.log`. Azure bleibt auf S0.
- Abhören: «noch ca. … Min.» rechnet nach Textlänge und reiner Rechenzeit (vorher zählte das Warten auf vertonen mit).

## 3.9.13 (Dezember 2026) – Hörbuch: vertonen und abhören gleichzeitig
- Neu `hb` → `g`: vertonen und abhören **gleichzeitig** – Whisper nimmt jedes Kapitel, sobald es fertig vertont ist,
  am Schluss die Prüfseite. Vertonen legt dazu `mp3-…/vertonen.laeuft` (offene Kapitel); läuft vertonen,
  folgt auch `hb` → `b` von selbst. `sh hb.sh abhoeren folgen` wartet auf vertonen.

## 3.9.12 (Dezember 2026) – Abhören: weniger Fehlalarme · Pause nach «:» · Farben
- Abhören vergleicht Zahlen: «14», «4.», «3,5», «4000er» von Whisper = «vierzehn», «vierten», «dreieinhalb»,
  «Viertausender» im Buch (vorher «fehlt»). «%» = «Prozent».
- Gleich klingende Schreibweisen sind kein Fehler mehr: Discos/Diskos, Cousine/Kusine, hold/holt, das/dass, sprühten/sprüten.
- Neu `AZURE_TRENNPAUSE` in `audio.conf` (z. B. `"400ms"`, leer = aus): kurze Pause nach «:», «;», «·», «–» im Satz.
  `hb` → `v` vertont dann nur die betroffenen Kapitel neu (merkt sich die Einstellung in `mp3-…/texte.json`).
- Prüfseite (`hb` → `u`): Abhör-Stellen nach Art gefärbt – anders rot, fehlt violett, unsicher orange, Pause blau –
  im Text und in der Liste, mit kurzem Hinweis, wie korrigieren.

## 3.9.11 (Dezember 2026) – Mac: Paketverwaltung fest · Abhören schneller
- Neu: `MAC_PAKETE="port"` oder `"brew"` in `~/.config/pureSATZ/pureSATZ.conf` legt fest, welche Installationsbefehle
  pureSATZ auf diesem Mac zeigt. Ohne Zeile wie bisher: MacPorts, wenn installiert, sonst Homebrew.
  `hb` → `c` zeigt, was gilt.
- Abhören schneller: Whisper nutzt alle echten Kerne (vorher fest 4 Threads) und hört ab 6 Kernen 2 Kapitel
  gleichzeitig ab – Mac i9 etwa 1,5–2× schneller. Einstellbar: `ABHOEREN_THREADS`, `ABHOEREN_PARALLEL` in `audio.conf`.

## 3.9.10 (Dezember 2026) – Mac: MacPorts zuerst
- Mac: Installationshinweise nehmen zuerst **MacPorts** (wenn installiert, z. B. auf Intel-Macs), sonst Homebrew.
  Whisper fürs Abhören: `sudo port install whisper` (MacPorts) bzw. `brew install whisper.cpp` (Homebrew);
  `hb` → `c` schlägt das Passende vor und installiert es.

## 3.9.9 (Dezember 2026) – Hörbuch abhören
- Neu `hb` → `b` (`sh hb.sh abhoeren`): Whisper (lokal, gratis) schreibt jede Kapitel-MP3 zurück in Text, der Vergleich
  mit dem Buch findet: **anders** gesprochene Wörter (z. B. «Neuchâtel»), **fehlende** Wörter, **unsichere** (holprige)
  Stellen und fehlende **Pausen** nach `·`, `–`, `:` oder Zeilenumbruch (Stille gemessen mit ffmpeg). Ergebnis:
  `audio/hoerpruefung.md` (nummeriert) und auf der Prüfseite (`hb` → `u`) oben «Abgehört» und orange im Text:
  ▶ springt zur Stelle, korrigieren wie bei den Fremdwörtern, ✓ passt → `audio/hoerpruefung-ok.txt`.
- Nur Neues: abgehört wird nur eine neue oder geänderte MP3 (`mp3-…/abgehoert/`), Ctrl+C = Pause.
  `sh hb.sh abhoeren 0201` = diese Kapitel neu · `abhoeren bericht` = nur die Liste.
- Whisper: `faster-whisper` (pip – Linux, Windows, Mac) oder `whisper.cpp` (Mac: `sudo port install whisper` oder `brew install whisper.cpp`);
  `hb` → `c` prüft und installiert. Modell `ABHOEREN_MODELL` in `audio.conf` (small / medium).
- `hb` → `a` (komplett): Texte → vertonen → **abhören** → Paket → Hörprobe; ohne Whisper wird Abhören übersprungen.
- Vertonen erkennt geänderte Texte am **Fingerabdruck** statt am Datum (`mp3-…/texte.json`) – Kopieren oder
  Synchronisieren löst kein unnötiges (bei S0 bezahltes) Neu-Vertonen mehr aus.
- Jede MP3 merkt sich ihre Azure-Stufe: Ist **S0** eingestellt, vertont `v` alles neu, was noch mit F0 entstand
  (nur Ton aus der bezahlten Stufe darf verkauft werden).

## 3.9.8 (Dezember 2026) – Shop-Bilder als Schablonen
- `sh build.sh mockup` (und `final`) machen neu auch Shop-Bilder, 1080 × 1080: `…_Shop-E-Book.jpg` (Vorderseite auf einem
  Tablet), `…_Shop-PDF.jpg` (Blatt mit rotem «PDF»), `…_Shop-Hoerbuch.jpg` und `…_Shop-Hoerprobe.jpg` (Foto oben, Porträt
  im Kreis, Titel, ▶-Knopf «Jetzt anhören» / «Jetzt reinhören»). Vorbild: die Bilder von «Leben 1.0, 2.0, 3.0».
- Neue Variablen: `shop-band`, `shop-portrait` (Fotos aus bilder/), `shop-website`, `shop-farbe` – leer = Farbverlauf und
  Vorderseite im Kreis.

## 3.9.7 (Dezember 2026) – Hörbuch-Paket wie eine LP: Standard + HiFi
- `hb` → `f` (`sh hb.sh paket`): ein ZIP pro Eintrag in `PAKET_KBIT` – neu `"vbr 192"` (Standard für neue Bücher):
  `…-Hoerbuch-Standard_….zip` (MP3 VBR V5, ca. 70–80 kbit, Handy) und `…-Hoerbuch-HiFi_….zip` (192 kbit, gute Kopfhörer).
  Gewählt nach einem Blindtest (192 hörbar besser, 128/96/VBR/AAC 64 gleich). Zahl = feste Bitrate wie bisher.
- Keine M4B mehr im Paket: nummerierte Kapitel-MP3s mit Cover, Titel und Nummer spielen überall (Handy, Computer, Player).
- Hörprobe aus der Leseprobe (`hb` → `l`): MP3 in der Qualität des ersten Eintrags von PAKET_KBIT (vbr = klein fürs Web).

## 3.9.6 (Dezember 2026) – Doku: Hörbuch auf allen Systemen
- INSTALLATION, Webseite (docs) und readme4ki: Hörbuch läuft auf Linux, Mac und Windows – nicht mehr «nur Linux».

## 3.9.5 (Dezember 2026) – Pausen gezielt statt überall
- Hörbuch: gezielte Pausen nur im Hörbuch – `[pause]` im Ersatz einer Zeile der Aussprache-Liste (Länge `AZURE_EXTRAPAUSE`
  in `audio.conf`, Standard 2000ms) oder `[pause 3s]`. Beispiel:
  `Leben 1.0 der Suchende · Leben 2.0 = Leben 1.0 der Suchende. [pause] Leben 2.0`
- Die allgemeinen Regeln aus 3.9.3/3.9.4 (`·` und Zeilenumbruch = Satzende mit `AZURE_LISTENPAUSE`) sind wieder weg –
  übrige Kapitel (z. B. Liedlisten) klingen wie vorher.

## 3.9.4 (Dezember 2026) – Hörprobe mit eigenem Bild
- `hb leseprobe`: liegt `audio/cover-hoerprobe.jpg` da (oder `HOERPROBE_COVER` in `audio.conf`), bekommt die Hörprobe
  dieses Bild statt des Hörbuch-Covers (z. B. «HÖRPROBE» statt «HÖRBUCH»).
- Hörbuch: Bei `·` und bei Zeilenumbrüchen ohne Satzzeichen macht die Stimme eine feste Pause – `AZURE_LISTENPAUSE` in
  `audio.conf` (Standard 1500ms, z. B. 3000ms), z. B. «Leben 1.0 der Suchende · Leben 2.0 im Aussen».
- Abspann der Hörprobe: jeder Satz mit Absatzpause, im Tempo AZURE_RATE wie das Buch.

## 3.9.3 (Dezember 2026) – Hörprobe aus der Leseprobe
- Neu `sh hb.sh leseprobe` (Menü `hb` → `l`): Hörprobe mit genau den Stellen der Leseprobe (`{leseprobe}`) – aus den
  fertigen Kapitel-MP3s, ohne neu zu vertonen. Jedes Kapitel der Leseprobe-PDF wird mit den Wortzeiten (`….zeiten.json`)
  beim letzten Wort der Leseprobe abgeschnitten und sanft ausgeblendet; vorne die Ansage, hinten ein Abspann-Satz
  (`HOERPROBE_ABSPANN` in `audio.conf`, Azure mit der Buchstimme; ohne Schlüssel ohne Abspann).
- Ergebnis in `audio/verkauf/`: `<Buch>-Hoerprobe.mp3` (PAKET_KBIT, Mono, Cover) und `<Buch>-Hoerprobe.m4b` mit Kapitelmarken.
  Vorher: `sh build.sh leseprobe` und alles vertont (`hb` → `v`).
- Hörbuch-Text: `·` zwischen Wörtern und ein Zeilenumbruch ohne Satzzeichen (`\` in der MD) werden zum Satzende – die
  Stimme macht dort eine Pause statt durchzulesen («Leben 1.0 der Suchende · Leben 2.0 …»). Gilt für neu vertonte Kapitel
  (z. B. `sh hb.sh 0002`).

## 3.9.2 (Dezember 2026) – Abgleich: alte Kopien und gelöschte Dateien
- `sh sync.sh` merkt sich pro Computer, in welchem Ordner ein Buch liegt (`~/.config/pureSATZ/sync-ordner.txt`). Läuft der
  Abgleich in einer Kopie desselben Buchs (z. B. «Leben123-alt»), fragt er zuerst «Ab jetzt DIESEN Ordner abgleichen?
  [j/N]» (↵ = nein, nichts passiert) – sonst lädt die alte Kopie ihren Stand hoch und überschreibt neuere Texte.
- Konflikt «hier gelöscht, dort geändert» (oder umgekehrt) bricht nicht mehr mit «unmerged files» ab: die eigene
  Fassung bleibt (gelöscht bzw. geändert), die andere liegt wie bisher als `…_KONFLIKT-anderer-Computer_….` daneben.

## 3.9.1 (Dezember 2026) – Mac: MacPorts
- Mac: pureSATZ findet Programme aus Homebrew und MacPorts (`/opt/local/bin`) auch dann, wenn die Shell-Einstellung
  fehlt (Menü, Bau, Hörbuch) – z. B. ffmpeg, mpv, hunspell, Ghostscript, qpdf. Homebrew zuerst, sonst MacPorts.
- Hinweise auf dem Mac: `brew install …`, wenn Homebrew da ist, sonst `sudo port install …` (Intel-Macs: Homebrew baut
  dort keine fertigen Pakete mehr).
- Fremdwörter (`hb` → `u`): Wörterbücher auch in `/opt/local/share/hunspell` (MacPorts) und englisch `en_GB-ise`/`-ize`.

## 3.9.0 (Dezember 2026) – Hörbuch auch auf Mac und Windows
- Hörbuch (`hb`) läuft jetzt auf Linux, Mac und Windows – die Sperre «nur Linux» ist weg (Menü und `hoerbuch.py`).
- `md2txt.py` und `textvor.py` ersetzen `md2txt.sh` (bash + awk) und `text-vorbereiten.sh` (GNU sed): gleiche Regeln,
  gleiche Ausgabe – mit «Leben 1.0, 2.0, 3.0» (alle Kapitel, Tiefe 1–4, Tabellen kurz) und Testtexten Byte für Byte
  verglichen. Die alten `.sh` rufen nur noch die Python-Fassung auf. Bestehende MP3 bleiben gültig (Texte unverändert).
- Azure-Schlüssel neu in `~/.config/pureSATZ/azure.conf` (alle Systeme, nur für dich lesbar). Ein Schlüssel in
  `~/.bashrc` (bis 3.8) gilt weiter, bis ein neuer eingegeben wird; azure.conf geht vor.
- Hinweise je System (`hb` → `c`): apt · brew · winget. Hörprobe und Fremdwörter-Seite öffnen mit mpv, sonst mit dem
  Standard-Programm (xdg-open, open, Windows). `audio/hb.bat` für Windows. Zwischendateien im Temp-Ordner statt `/tmp`.
- `paket.py` läuft wieder mit Python 3.10/3.11 (f-String mit `\` brach dort ab).

## 3.8.3 (Dezember 2026) – Leseprobe: Adressen auf der Schlussseite klickbar
- Web-Adressen in `{leseprobe-text}` (z. B. `dersinn.ch/vernissage`, `www.…`, `https://…`) sind im PDF anklickbar (Link genau
  über dem Text, Aussehen unverändert) und im E-Book echte Links. E-Mail-Adressen und ISBN bleiben Text.
  (`fassungen.adressen()`, `fassungen.links_html()`)

## 3.8.2 (Dezember 2026) – Leseprobe: zweite Fassung ab Datum, schlank fürs Web
- `{leseprobe-wechsel}: 2027-01-17` + `{leseprobe-wechsel-leer}: vernissage, vernissage-anmeldung`: `sh build.sh leseprobe`
  baut zusätzlich `…_Leseprobe-ab-2027-01-17.pdf` und `.epub` – gleiche Seiten, auf der Schlussseite sind die genannten
  Variablen leer (ihre Zeilen fallen weg). Beide gleichzeitig hochladen (bis/ab), die Webseite wechselt von selbst.
- `{leseprobe-schlank}: ja` (Standard): PDF-Leseprobe nach dem Bau mit Ghostscript fürs Web verkleinert (Bilder 150 dpi,
  wie Nemo «PDF verkleinern» Stufe Bildschirm; Links bleiben). Ohne Ghostscript oder ohne Gewinn bleibt sie, wie sie ist.
  `nein` = volle Auflösung.
- Hilfe: Tipp «Gute Leseprobe wählen» (Spannungsbogen mit offenem Ende, Teil-Seiten als Zwischenseiten).
- Selbsttest prüft die zweite Leseprobe (Zeile mit leerer Variable nur in der ersten).

## 3.8.1 (November 2026) – Druckdatei: Kopf aufgeräumt
- Oben in der Druckdatei zuerst `{berechnet-fuer-seiten}`, direkt darunter der dreizeilige Hinweis «Neu rechnen lassen …»,
  dann `{berechnet-am}`. Ältere Kopfzeilen und Hinweise (auch `{neu-berechnen}` von epubli-Dateien) räumt der Motor beim
  nächsten Bau so auf. Alle Vorlagen in `vorlage/druck/` haben den neuen Kopf.
- `sh release.sh`: Fällt der Selbsttest durch, fragt es «Trotzdem hochladen? (↵ = nein)» statt abzubrechen.
- Tests an den neuen Kopf angepasst (neu: tredition-Tabelle nur mit «cm» im Kopf, Zahl löschen, alter Kopf).

## 3.8.0 (November 2026) – Coverrechner einfacher
- Druckdatei: `{neu-berechnet}` fällt weg (alte Zeilen verschwinden beim nächsten Bau). Oben steht als erste Zeile der
  Hinweis «Neu rechnen lassen: Zahl bei {berechnet-fuer-seiten} löschen …» – leere Zahl = Rohdaten beim nächsten Bau
  nochmals übernehmen, auch bei gleichem Text.
- Coverrechner-Text von tredition nur als Tabelle («Maß cm Pixel», Werte ohne Einheit): wird jetzt in cm gelesen
  (vorher als mm → «Werte unplausibel»).
- Menü `bp`: unstimmige Druckdatei öffnet sich von selbst; passt alles, Frage «Druckdateien öffnen? [j/N]».
- Menü: **●** statt ✗ (bei `bp` und oben), wenn neuer Coverrechner-Text schon eingefügt ist – `k`/`f` übernimmt ihn.
- Menü: `s1/2` und `f1/2` ein Zeichen weiter links (kleben nicht mehr an der rechten Spalte).

## 3.7.5 (November 2026) – Zierseiten ohne Kopfzeile
- `@NEWPAGE` + `@DECORATE-REST` (Zierseite allein auf der Seite): ohne Kopfzeile, ruhiger wie in der Buchtypografie üblich.

## 3.7.4 (November 2026) – komplett mit Doppelseiten
- `k` komplett erstellt am Schluss auch `00-Doppelseiten-normal.png` / `-uz.png` (wie `ds`, ohne Öffnen) und meldet «Teile rechts».

## 3.7.3 (November 2026) – Menü kürzer
- Menü: `k komplett (alles)` statt der langen Beschreibung (ragte in die rechte Spalte).

## 3.7.2 (November 2026) – Doppelseiten schärfer
- `ds`: 250 statt 120 Pixel pro Seite – Titel, Ziersätze und Bildlegenden beim Zoomen lesbar (wenige Sekunden).

## 3.7.1 (November 2026) – Doppelseiten mit Fassung im Namen
- `ds`: `00-Doppelseiten-normal.png` / `00-Doppelseiten-uz.png`, oben im Bild NORMAL bzw. UNZENSIERT (UZ).

## 3.7.0 (November 2026) – Check «Teile rechts»
- Druck: Nach dem Buchblock meldet der Motor jede Teil-Seite und ob sie rechts liegt
  (`Teile rechts: Teil 1 S.9 ✓ · Teil 3 S.26 ✗ links …`), auch im Druckbericht. Nur ein Hinweis, es wird nichts eingefügt.
- Menü `ds` Doppelseiten: aus jedem Buchblock ein PNG mit allen Doppelseiten (`00-Doppelseiten-normal.png` / `-uz.png` im
  Ausgabeordner), Teil-Seiten grün (rechts) oder rot (links). Nur auf Wunsch, baut nichts.
- `@LOGO-40-REST-LIGHT`: heller Lotus (wie auf der letzten Seite) mitten auf den freien Platz – z. B. als ruhige
  Seite vor einem Teil, damit dieser rechts beginnt.
- Menü: Ist ein neuer Motor bereit, steht **ul** fett oben, und ↵ übernimmt ihn (statt beenden).
- Falscher oder unbekannter Befehl: kein Abbruch mehr – ✗ WARNUNG mit Zeile, gebaut wird trotzdem (s, f, k).
  Lese-PDF: die Zeile steht als Text da · Druck: die Zeile fällt weg. Bitte danach korrigieren.

## 3.6.13 (November 2026) – Widmung: Zeilen ausgeglichen
- Druck: Die Widmung wird so schmal gesetzt, wie es bei gleicher Zeilenzahl geht – alle Zeilen etwa gleich lang,
  kein einzelnes Wort mehr allein in der letzten Zeile.

## 3.6.12 (November 2026) – Widmung in der optischen Mitte
- Druck: Die Widmung (@DEDICATION) steht nicht mehr im unteren Drittel, sondern in der optischen Mitte – auf gleicher
  Höhe wie der Satz einer @DECORATE-PAGE-Seite. Farbe und Schrift bleiben.

## 3.6.11 (November 2026) – Buchblock: Lesezeichen wieder vollständig
- Seit 3.6.5 (CMYK in Stücken) hatte der Buchblock nur noch die Lesezeichen des ersten Stücks (bis ca. Seite 11).
  Jetzt werden sie nach dem Zusammenfügen vollständig aus dem ursprünglichen Buchblock übernommen (pypdf, Seiten
  und Bilder unverändert); der Inhalt öffnet sich im PDF-Betrachter gleich mit. Geht es nicht: Hinweis, Datei wie bisher.

## 3.6.10 (November 2026) – Hilfe: Tipp Seitenenden vor dem Buchdruck
- Hilfe: Vor `f` Buchdruck die letzte Zeile jeder Seite prüfen und getrennte Wörter mit `//Wort` zusammenhalten
  (bei «Ein Buch schreiben» und in den Tipps «Probedruck und Farben»).

## 3.6.9 (November 2026) – //Wort: hier nicht trennen
- **`//` direkt vor einem Wort** in der MD (`die //Geschichte`): Dieses Wort wird in diesem Absatz nicht getrennt und
  rutscht ganz in die nächste Zeile – z. B. damit am Seitenende vor dem Umblättern kein getrenntes Wort steht. Alle anderen
  Stellen und Trennregeln bleiben. Die `//` erscheinen nirgends: PDF (eigene Trennregel nur für diesen Absatz),
  E-Book und Hörbuch (Marke entfernt). Adressen wie `https://` sind nicht betroffen.

## 3.6.8 (November 2026)
- Menü `s`/`s1`/`s2` öffnet wieder das **Lese-PDF**: `00-Druckbericht.pdf` (kürzester Dateiname im Ordner) galt
  fälschlich als Lese-PDF – auch bei `p` PDF öffnen. Dateien mit «00-» zählen nicht mehr.

## 3.6.7 (November 2026) – Stücke gleich schwer
- CMYK-Stücke werden nach **Arbeit** geschnitten statt nach Seitenzahl: Gewicht je Seite = Megapixel der Bilder (+ kleiner
  Grundwert; an Leben123 gemessen: ~1 s je Megapixel, Text kaum). Seiten mit vielen Bildern ergeben kürzere Stücke –
  am Schluss läuft kein schweres Stück mehr allein. Reihenfolge nach diesem Gewicht (schwerste zuerst, auch Umschläge).
  Ohne pypdf oder wenn das Messen scheitert: nach Seitenzahl wie 3.6.6. Ergebnis Seite für Seite gleich.

## 3.6.6 (November 2026) – Buchdruck
- **Menü `f` = Buchdruck** (`f1` nur normal, `f2` nur UC; Terminal `sh build.sh buchdruck [normal|uz]`): Buchblock und
  Umschlag (CMYK), E-Books, Lese-PDF und Druckbericht – **ohne Probedruck-Booklet und Mockups**. Am Schluss die Liste
  «Für die Druckerei». `k` komplett macht weiterhin alles (mit Booklet, Leseprobe, Korrektur); `sh build.sh final` bleibt.
- CMYK: Buchblock in **6 Stücken** bei 4 Kernen (statt 4), **grosse Arbeit zuerst** – am Schluss läuft kein Stück mehr allein.

## 3.6.5 (November 2026) – CMYK in Stücken
- `final` mit `{farbmodus}: cmyk`: Der **Buchblock** wird in Seitenbereiche geteilt (ein Stück pro Kern, max. 4),
  die Stücke wandelt Ghostscript gleichzeitig um, **qpdf** fügt sie wieder zusammen (Seitenzahl wird geprüft).
  Seite für Seite dasselbe Ergebnis; Schriften stecken dafür mehrfach im PDF (etwas grösser). Leben123: CMYK rund
  95 → 50 s. **Links im Buchblock entfallen** (`-dPreserveAnnots=false`, auch ohne Stücke) – Papier braucht keine,
  Lese-PDF und E-Book behalten sie. Ohne qpdf, mit `PURESATZ_CMYK_STUECKE=1` oder wenn ein Stück scheitert: ganzer
  Buchblock in einem Stück wie 3.6.3 (Meldung «in einem Stück»). Bücher unter 16 Seiten werden nicht geteilt.

## 3.6.4 (November 2026) – Bauen viel schneller
- Bilder kommen **binär** ins PDF (Flate) statt als ASCII85-Text (`rl_config.useA85 = 0`). Ohne den C-Beschleuniger
  von ReportLab rechnete ASCII85 in Python Byte für Byte – das war der grösste Teil der Bauzeit (Leben123, Druckdateien
  normal: rund drei Viertel). Text und Pixel gleich, Lese-PDFs etwas kleiner; das Druck-PDF schreibt Ghostscript ohnehin neu.

## 3.6.3 (November 2026) – CMYK schneller
- `final`/`komplett` mit `{farbmodus}: cmyk`: Ghostscript wandelt Buchblock und Umschläge beider Fassungen jetzt
  **gleichzeitig** um (je Datei ein Kern, höchstens so viele wie Kerne, max. 4) statt nacheinander. Leben123: rund
  1,5 Min. schneller. Gleicher Ghostscript-Befehl, gleiche Druckdateien. Jede Datei hat ihre eigene Zwischendatei
  (`<name>_tmp_cmyk.pdf`), Meldungen in der gewohnten Reihenfolge. `PURESATZ_CMYK_PARALLEL=1` = nacheinander wie früher.

## 3.6.2 (November 2026) – KI: auch nur einen Teil der Hilfe
- Hilfe: bei jedem Abschnitt rechts «📋 für KI» – kopiert nur diesen Abschnitt samt Hinweis für die KI (passt auch in
  kostenlose KI-Chats). «Mit einer KI arbeiten»: drei Wege (ganze Hilfe, ein Teil, kurz), Einleitung im Handbuch ergänzt.

## 3.6.1 (November 2026)
- Handbuch baute nicht (3.6.0): die Lösungstabelle der Hilfe enthielt «{absatz-mitnehmen}» mit Klammern – jetzt ohne.
- Menü `ss` (Supersync): ein Buch ohne GitHub wird nicht abgeglichen (keine Meldung «nicht mit GitHub verbunden»), wie bei `s`.

## 3.6.0 (November 2026) – Befehlsübersicht, Absatz mitnehmen, ein Leser auch fürs Hörbuch
- Hilfe «Befehle (@)»: oben «So liest du einen Befehl» (Bauplan mit Beispiel), danach «Nur in einer Fassung»,
  neue Gruppe «Text» (@ASIDE), ⇄ bei Befehlen mit Fassung hinten (aus dem Code). Gleich im Handbuch.
- **`{absatz-mitnehmen}: ja`** (Standard nein): steht vor einem Seitenwechsel nur ein einzeiliger Absatz allein auf der
  Seite, geht der Absatz davor mit. Wirkt mit final/komplett (zweiter Durchgang), nicht bei schnell.
- **Hörbuch liest mit demselben Leser wie PDF und E-Book** (manuskript.zeilen): Fassungen, Fassung hinten und Variablen
  wie im Buch; md2txt.sh teilt nur noch in Kapitel. Leben123: 3 Kapiteltexte ändern sich (Zeitstrahl heisst jetzt
  «Zeitstrahl», Zeilenumbruch in «Erschöpft nach jedem Geben» als Pause, Leerzeilen in «Arbeitsweise und Blog»).

## 3.5.2 (November 2026) – Fassung hinten auch für Randbemerkung und Zusammenhalten
- Fassung **hinten** geht jetzt bei `@DECORATE`, `@DECORATE-TEXT`, `@ASIDE` und `@KEEP-TOGETHER`: der Text steht in beiden
  Fassungen, die Gestaltung nur in der genannten – z. B. `@ASIDE-UC Satz` (in normal ein gewöhnlicher Absatz),
  `@KEEP-TOGETHER-N` … `@END` (zusammengehalten nur in normal). PDF, E-Book, Hörbuch, `bp` prüft die Schreibweise.
- Hilfe: eigenes Bild für `@ASIDE`.

## 3.5.1 (November 2026) – Starter für die Hilfe
- `n` → `v` Verknüpfung (`sh menu.sh verknuepfung`) legt jetzt zwei Starter an: «Buch Menü» wie bisher und
  **«Buch Hilfe»** (neues Icon: Lotus mit Schild HILFE) – baut die Hilfe neu und öffnet sie im Browser.
- Update behält nur noch den letzten alten Motor (`motor-alt-…`); ältere räumt es beim Update weg.

## 3.5.0 (November 2026) – Fassung hinten, UC, Menü ge
- **Fassung hinten bei `@DECORATE`:** `@DECORATE-REST-UPRIGHT-UC` … `@END` – der Text steht in beiden Fassungen,
  verziert nur in UC, in der anderen als gewöhnliche Absätze (auch `-NORMAL`, `-N` und einzeilig `@DECORATE-UC Satz`).
  Fassung vorne bleibt: alles nur dort. PDF, E-Book und Hörbuch.
- **`@N-…` / `@N`** = Kurzform für `@NORMAL-…` / `@NORMAL`.
- **Fassung UC** überall gleich benannt (statt Unzensiert, UZ, zweite Ausgabe): Menü «N ✓ UC ✓», ISBN, Hilfe,
  Glossar. Im Terminal geht `uc` neben `uz` (`sh build.sh schnell uc`, `leseprobe uc 18,20`). Ordner bleibt `ausgabe-unzensiert`.
- Menü: **`ge` Gestaltung** (`in` geht weiter) · Stände zusammen unter «Ansehen»: `sm` merken, `a` änderungen,
  `zh` zurückholen · `db` Druckbericht unter «Prüfen». Menü eine Zeile kürzer.

## 3.4.0 (November 2026) – Menü: Tasten wie die Befehle
- **`f` final, `k` komplett** – wie im Terminal: `k` baut jetzt final + Leseprobe + Korrektur (bisher = final).
  `w` steht nicht mehr im Menü (steckt in `k`), die Taste geht weiter.
- **Coverrechner überall `co`:** Menü `co` zeigt den Stand (baut nichts) und öffnet eine fällige Druckdatei;
  im Terminal `sh build.sh co` (`cover-stand` und Menü `cv` gehen weiter). Bauen: `sh build.sh covers`.
- **Aufräumen `cl`** (wie `sh cleanup.sh`), deutlich getrennt von `a` änderungen; `au` geht weiter.
- **«Lese-PDF»** statt «Bildschirm-PDF» in Menü, Meldungen und Hilfe; Menü `np` = «nur Lese-PDF».
- Gruppen im Menü ohne Nummern (Schreiben, Einstellen, Bauen, Prüfen, Ansehen, Weitergeben).
- Hilfe: Menü-Text und Menübild neu (aus der echten Ausgabe), Tasten-Tabelle, Spickzettel (`sh build.sh co`);
  «Erste Schritte»: die beiden Anfangsabschnitte sind jetzt einer («1. Erstes PDF in fünf Minuten»).

## 3.3.0 (November 2026) – Hilfe geordnet, Starter ohne Doppeltes
- **Hilfe: jede Sache an einer Stelle.** Befehle erklärt «Gestalten: Ich will …» (nach Zweck, mit Bildern); alle auf einen
  Blick stehen unter «Befehle (@)» – die Bereiche (`… @END`) jetzt in derselben Tabelle statt in einem eigenen Abschnitt.
  «Schreiben», «Text hervorheben» und «Seitengestaltung» wiederholen keine Befehlslisten mehr (Seitengestaltung heisst jetzt
  «Initial, Einzug, Listen, Trennung»). Versionsangaben («ab 2.81») aus dem Hilfetext entfernt, alte Variablennamen
  (`kasten-kopf` → `block-kopf`) ersetzt. Verweise geprüft (keiner tot), Hilfebilder unverändert.
- **build.sh:** Die Liste aller Befehle steht nur noch in `motor/bauen.py`; `sh build.sh befehle` zeigt sie,
  build.sh/build.bat verweisen darauf.
- **update:** erneuert jetzt auch veraltete Starter im Buch (build, cleanup, neu, sicherung, sync – .sh und .bat), ausser
  sie enthalten `# eigen` bzw. `rem eigen`. `update.*` und `menu.*` werden nur ergänzt (sie können gerade laufen).
  `release.sh` ruft danach `python3 motor/update.py hilfsdateien` mit dem neuen Motor auf, damit es sofort wirkt.
- Vorlage: readme4ki (`isbn-…` statt `barcode-…`), geschichten/LIESMICH, variablen.md auf 3.0. Webseite (docs) nachgeführt.

## 3.2.0 (November 2026) – Motor bereinigen, Teil 2: innen 3.0
- **Eine Sprache innen und aussen:** Der Motor wertet die Befehle von 3.0 direkt aus. Die Übersetzung in die alten
  Formen beim Lesen (`manuskript.v3`) fällt weg. Den Bauplan `@[FASSUNG-]NAME[-GRÖSSE][-ORT[-HÖHE]][-STIL] Text`
  zerlegt nur noch `manuskript.befehl()`; PDF, E-Book, Hörbuch, Stände und Prüfung nutzen es.
  Bereiche kommen als `BLOCK`, `DRAFT`, `NOTE`, `KEEP-TOGETHER`, `TIMELINE`, `DECORATE-REST`, `PICTURE`;
  Variablen heissen auch innen `{logo}`, `{logo-light}`, `{decorate-stil}`, `{block-kopf}`, `{block-hinweis}`.
- **Alte Schreibweise (vor 3.0)** baut nicht mehr. Der Bau meldet z. B. «unbekannter Befehl «@ZIER 12». Alte Schreibweise –
  neu: «@LOGO-12». Menü um stellt das ganze Buch um.» Das alte Wissen steht nur noch in `umbenennen.py`.
  `> Satz` und `~ Satz` sind alte Schreibweise (`um` macht `@DECORATE` / `@ASIDE` daraus); `---` bleibt `@NEWPAGE`.
- Korrigiert: Ein Bild in `@UC … @END` wurde als Überschrift «@FOTO …» mit Rohtext gesetzt – jetzt ein Bild.
  Im E-Book stehen `@ASIDE`/`@DECORATE` in `@KEEP-TOGETHER` an der richtigen Stelle. Hörbuch: `@NOTE` wird nicht mehr
  vorgelesen. Fehler «kein Bereich im Bereich», wenn `@UC-…` in einem `@UC`-Bereich steht.
- Import aus Word/LibreOffice schreibt die 3.0-Schreibweise (`@DECORATE`, `@NEWPAGE`, `#### @PICTURE`, `@BACK-COVER`)
  und lässt die Demo-Widmung der Vorlage wieder weg. Geschichten-Sammlung, Stichworte-Prüfung, Änderungen (staende),
  offene Stellen: 3.0-Namen.
- **Doppeltes zusammengeführt (G4):** Zitat mit Verzierung (`zier_satz`, PDF und E-Book je eine Stelle),
  `druck_datei`/`ebook_datei` (`_plattform_datei`). Tote Zweige im E-Book (SEITE, PORTRAIT, QR, ZEIT) entfernt.
- Testbuch «alle Befehle»: dazu Bild in `@UC … @END` und `@DECORATE`/`@ASIDE` in `@KEEP-TOGETHER`.
- Bücher sehen genau gleich aus (Leben123 normal + UZ, Naehrstoffe, Handbuch-E-Book, Testbuch; Hörbuch-Texte von
  Leben123 und Naehrstoffe gleich).

## 3.1.0 (November 2026) – Motor bereinigen, Teil 1
- **Testbuch «alle Befehle»** (`test/alle-befehle.py`): Demo-Kapitel der Vorlage plus jeder weitere 3.0-Befehl, jede Fassung,
  Bild links/rechts, QR, breite Tabelle, Geschichte, Zeitstrahl, Verzeichnisse; baut `final` (normal + zweite Ausgabe) und
  meldet, wenn ein Befehl aus manuskript.py im Testbuch fehlt. Läuft im Selbsttest mit. Mit Ordner (`… alle-befehle.py <ordner>`)
  bleibt es stehen – für den Vergleich alter/neuer Motor mit `test/vergleich.py`.
- **Altlasten weg** (keines der Bücher nutzt sie; alte Bücher stellt Menü `um` / `motor/umbenennen.py` weiterhin um):
  `@LOTUS`, `@LOTUS-UNTEN`, `@LOTUS-TRENNER`, `@ANHANG` · Fassungsnamen `dc`, `v2`, `offiziell` (`::: nur-dc`, `{name-dc}`,
  Aufruf `build.py dc|b|directors-cut|v3uz` – heute `uz`) · `{isbn-buch}` · `::: foto` (heute `#### @PICTURE`) ·
  Variablenblock zwischen `---` oben in der Buch-MD · Variablen mit Strich `- name: wert` (heute `{name}: wert`).
  Bleiben, weil Druckdateien sie noch haben: `barcode-…` (heute `isbn-…`) und `{neu-berechnen}`.
- Tote Funktionen `zeitstrahl_block` und `seite_kopf` (build.py) entfernt; Versionsnummern aus rund 80 Code-Kommentaren
  entfernt (die Geschichte steht hier im CHANGELOG).
- Bücher sehen genau gleich aus (Leben123 normal + UZ, Naehrstoffe, Testbuch «alle Befehle»: «Alles gleich»).

## 3.0.1 (November 2026)
- Menü: Hat ein Buch noch die Schreibweise vor 3.0, steht oben «⚠ Alte Schreibweise (vor 3.0) → um». Taste `um` zeigt die
  Änderungen, fragt «Umstellen? [J/n]», sichert nach md-history/ und stellt um (umbenennen.py). Hinweis: andere Computer
  zuerst mit `ss` auf 3.0 bringen. `bp` meldet kurz «alte Schreibweise → Menü um».

## 3.0.0 (November 2026) – neue Schreibweise
- **Neue Befehlsnamen (englisch, ein Bauplan):** `@[FASSUNG-]NAME[-GRÖSSE][-ORT[-HÖHE]][-STIL] Text`, Zahlen in mm.
  Ortswörter `REST` (Mitte des Rests, dann neue Seite) · `BOTTOM` · `GAP` (Lücke vor der nächsten Überschrift) · `RIGHT`/`LEFT`.
  Fassung als Vorsilbe: `@UC-…` (Unzensiert), `@NORMAL-…`, `@EBOOK-…`, `@PRINT-…`, `@SCREEN-…`.
- **Bereiche** `@NAME` … `@END` statt `::: …` / `:::`: `@UC`, `@NORMAL`, `@EBOOK`, `@UC-BLOCK Titel`, `@DRAFT`, `@NOTE`,
  `@KEEP-TOGETHER`, `@TIMELINE`, `@DECORATE-REST`.
- **DECORATE-Familie:** `@DECORATE Text` (Linie-Logo, Text, Linie-Logo) · `@DECORATE-LOGO` · `@DECORATE-TEXT Text` (ohne Linien) ·
  `@DECORATE-TEXT-BOTTOM Text` · `@DECORATE-PAGE Text` (eigene Seite; `## @DECORATE-PAGE` in der Titelei) ·
  `@DECORATE-REST Text` · `@DECORATE-ABOVE-REST Text` (Schlusssatz) · `@DECORATE-ABOVE-BOTTOM-34 Text` · Stil `-UPRIGHT`, `-UPRIGHT-MAIN`.
- Weiter: `@LOGO-12` · `@LOGO-10-BOTTOM` · `@LOGO-8-REST` · `@LOGO-6-GAP` · `@SPACER-8` · `@NEWPAGE` · `@NEWPAGE-RIGHT` ·
  `@NEWPAGE-40` · `@PAGE-CENTER` · `@HEADER Text` · `@ASIDE Text` · `@QR a ;; b` · `@QR-RIGHT` · `#### @PICTURE-60-RIGHT Titel` ·
  Titelei `@TITLE` `@IMPRINT` `@NOTICE` `@DEDICATION` `@CONTENTS` · `@INDEX` `@LIST-PICTURES` `@LIST-TABLES` `@PICTURE-CREDITS` `@BACK-COVER`.
- Variablen: `{logo}`, `{logo-light}`, `{decorate-stil}`, `{block-kopf}`, `{block-hinweis}`.
- **Alte Namen gehen weiter**, mit gleicher Wirkung. Die neuen werden beim Lesen in die bewährten internen Formen übersetzt
  (manuskript.v3) – das Buch sieht genau gleich aus (Leben123 normal + UZ, Naehrstoffe, Hallo-Buch: «Alles gleich»).
- `python3 motor/umbenennen.py` zeigt die Umstellung eines Buchs, `… ja` schreibt sie (Sicherung in md-history/).
- Vorlage (Hallo-Buch) in der neuen Schreibweise.
- **Hilfe 3.0:** HILFE.md, START.md («Gestalten: Ich will …» nach Zweck, mit Bildern), readme4ki, Befehlsliste und
  «Bereiche (@ … @END)» in hilfe.html und im Handbuch zeigen nur noch die neuen Namen. Suche findet neue Befehle auch mit
  alten Wörtern (zitat → DECORATE, umbruch → NEWPAGE …).
- **Bilder in der Hilfe** (motor/bilder/hilfe/) macht der Motor selbst: `python3 test/hilfe-bilder.py`.
- `bp` / Buch prüfen: Hinweis «alte Schreibweise – umstellen mit python3 motor/umbenennen.py».
- Menü `in`: `mz` `mb` `ma` schreiben `{decorate-stil}`. Steht ein neuer und ein alter Variablenname da, gilt der neue.
- `aenderungen` und die Leseprobe (Rückseite) kennen die neuen Namen.
- Handbuch: `{isbn-bild}` im Spickzettel als Code (brach den Bau ab).
- Handbuch: die Buch-MD aus der Hilfe entsteht in der Schreibweise 3.0 (`@NORMAL`/`@UC` … `@END`, `@TITLE`, `@INDEX` …) – kein Hinweis «alte Schreibweise» mehr.

## 2.86.0 (November 2026)
- **Neuer Standard wie im Buchsatz:** `{seitenausgleich}: nein` – die letzte Seite vor einem neuen Teil oder Mittel-Block wird nicht mehr gestreckt oder zentriert, der Rest bleibt unten frei. Wer den alten Ausgleich will: `{seitenausgleich}: ja`. `@SEITENMITTE`, `::: mitte`, `fest` und `@ZIER-UNTEN … mitte` wirken wie bisher. `{seite-zentrieren}` (2.85.2) entfällt.

## 2.85.2 (November 2026)
- `{seite-zentrieren}: nein`: Die letzte Seite vor einem neuen Teil oder Mittel-Block beginnt oben (die Absätze bekommen weiterhin etwas Luft). Einzelne Seiten bleiben mit `@SEITENMITTE` mittig.

## 2.85.1 (November 2026)
- Umflossenes Bild: Abstand auch dann, wenn der Block über einen Seitenumbruch geteilt wird.

## 2.85.0 (November 2026)
- Umflossenes Bild: Abstand jetzt auch zwischen dem Text neben dem Bild und dem ersten Absatz in voller Breite (2.84.13 wirkte nur nach dem ganzen Block).

## 2.84.13 (November 2026)
- Nach einem umflossenen Bild (`fluss:`, `@QR-FLUSS`) folgt der gleiche Abstand wie zwischen zwei Absätzen.

## 2.84.12 (November 2026)
- `@QR-FLUSS url` ohne `| Text`: QR-Code ohne Bildtext (lange Adressen wurden im schmalen Bildtext unschön getrennt).

## 2.84.11 (November 2026)
- `@QR-FLUSS url | Text`: QR-Code rechts neben dem folgenden Absatz, der Text fliesst herum (wie `fluss: rechts` bei Fotos). Im E-Book weggelassen.

## 2.84.10 (November 2026)
- `@ZIER-UNTEN 10 mitte` (auch `@LOTUS-UNTEN`): Verzierung mitten in den freien Platz der Seite statt ganz unten.

## 2.84.9 (November 2026)
- Hilfe «Wie mache ich …»: zwei Zitate oder Zierden auf einer Doppelseite gleich hoch stellen (`fest`, `@ABSTAND`).

## 2.84.8 (November 2026)
- Menü `s1` = schnell nur die normale Fassung, `s2` = nur die zweite (unzensiert); `s` wie bisher beide.
  Im Terminal: `sh build.sh schnell normal` / `sh build.sh schnell uz`.

## 2.84.7 (November 2026)
- Silbentrennung nur noch für lange Wörter: Standard ab 10 Buchstaben (vorher 5 – fast jede Zeile hatte einen Strich).
  `{silbentrennung}: 12` = ab 12 Buchstaben · `nein` = aus. Im Menü `tr`: Zahl eingeben, `aus`, `an`.
- `*kursiv*` mitten im Text (PDF und E-Book), z. B. Liedtitel.

## 2.84.6 (November 2026)
- `::: mitte … fest` (z. B. `::: mitte oben fest`): Block steht nicht in der Mitte des Rests, sondern fest 60 mm über dem
  Seitenende (`fest 50` = 50 mm) – so stehen Abschlüsse auf zwei Seiten genau gleich hoch. Zu wenig Platz: wie bisher mittig.

## 2.84.5 (November 2026)
- `::: mitte oben` = Zier nur oben (statt oben und unten), Block wie gewohnt senkrecht in der Mitte des Seitenrests.
  Ohne Text darin steht nur die Zier mittig im freien Platz.

## 2.84.4 (November 2026)
- Neu `@ZIER-LINIE`: eine Zier mit goldenen Linien und Lotus, ohne Text (wie bei «> Satz», aber nur einmal). Im E-Book weggelassen.

## 2.84.3 (November 2026)
- Menü `zh` Stand zurückholen: die letzten 5 verschiedenen Stände der Buch-MD (`v` Variablen, `u` Umschlag)
  aus md-history/, Nummer = zurückholen. Der jetzige Stand wird vorher gesichert.
- Menü `s`: nach dem Bauen öffnet sich das Lese-PDF (offenes PDF wird überschrieben, der Betrachter lädt neu).

## 2.84.2 (November 2026)
- Menü `s`: zuerst abgleichen (sync, nur wenn das Buch bei GitHub ist), dann schnell bauen. Ohne Internet baut es trotzdem.
- `sh release.sh`: ↵ = Empfehlung (Übernehmen ja; nur Menü/Hilfe geändert: Selbsttest überspringen).

## 2.84.1 (November 2026)
- Menü: Liegt in pureSATZ daneben ein neuerer Motor, steht oben «⚠ Motor x bereit → ul».
- Menü «Weiteres»: Abgleichen vorne (`sy` · `ss` · `u`).

## 2.84.0 (November 2026)
- Menü `ss` Supersync (für ein neues oder anderes Gerät): Motor von GitHub holen, Buch abgleichen (sync), schnell bauen.
  Bricht ab, wenn ein Schritt nicht klappt. Einzeln wie bisher: `u`, `sy`, `s`.
- Neu in pureSATZ: `sh release.sh` – zeigt Version, CHANGELOG und geänderte Dateien, fragt, Selbsttest, git push,
  danach alle Bücher daneben aktualisieren (`update.sh lokal ja`). Nur Menü/Hilfe geändert: Selbsttest auf Wunsch überspringen.

## 2.83.0 (November 2026)
- Silbentrennung immer dabei: pyphen gehört jetzt zur Python-Umgebung (`motor/einrichten.py`). Bestehende Bücher
  bekommen es beim nächsten `sh update.sh` (nur nachinstalliert, keine neue Umgebung). Aus: `{silbentrennung}: nein`.
- Selbsttest prüft pyphen; ohne Umgebung (`SELBSTTEST_OHNE_VENV=1`) nur ein Hinweis mit dem Befehl.

## 2.82.30 (November 2026)
- Trennen am Bindestrich: Wörter wie «Informatik-Ausbildung» oder «Emotionscode-Anwender» dürfen jetzt am
  Bindestrich umbrechen (vorher rutschten sie ganz auf die nächste Zeile → grosse Lücken im Blocksatz).
- Neu `{silbentrennung}: nein` – automatische Silbentrennung (pyphen) ausschalten, nur `{trennstellen}` gelten.
  Standard: an, sobald pyphen installiert ist.
- Menü `tr` zeigt, ob die Silbentrennung läuft, und wie man pyphen installiert.

## 2.82.29 (November 2026)
- Menü `in` heisst «Gestaltung …»: dazu Mitte-Block (`mz` `mb` `ma`), QR-Farbe (`qb` `qs`), Farbschema (`sc1`–`sc3`)
  und `o` = Variablen-Datei öffnen.
- `::: mitte blau` / `{mitte-stil}: blau` = aufrecht in der Hauptfarbe, normale Textgrösse (für lange Texte).
- Hilfe: «Farben und Aussehen auf einen Blick» (Tabelle: Variable, Werte, Menütaste).

## 2.82.28 (November 2026)
- Neu `{qr-farbe}: haupt` – QR-Codes (@QR, @QR-PAAR, qr-Reihen) in der Hauptfarbe; leer = schwarz wie bisher.

## 2.82.27 (November 2026)
- `::: mitte` sieht jetzt aus wie `@ZITAT-ZIER` (kursiv, Zitatfarbe, schmaler) – beide Zierden einheitlich.
  `::: mitte aufrecht` = dieser Block wie früher; `{mitte-stil}: aufrecht` = alle wie früher.
- Fett am Absatzanfang gilt auch im Mitte-Block («**Rückblick aus heutiger Sicht**»).
- Hilfe: Seitengestaltung erklärt `@ZITAT-ZIER` und `::: mitte` – wann was.

## 2.82.26 (November 2026)
- Fett am Absatzanfang: `{fett-anfang-stil}: kapitaelchen` und `{fett-anfang-zeichen}: zier | ◆ | bild.png` (Zeichen davor).
- Menü `in` heisst «Initialen + Fett …»: neu `fb` `fg` `fs` (Farbe) und `fk1`/`fk0` (Kapitälchen).
- Hilfe: «Text hervorheben» zeigt den Stichwort-Absatz («Pseudo-Block»).

## 2.82.25 (November 2026)
- Neu `{fett-anfang-farbe}: haupt` (blau) oder `akzent` (gold): Fett ganz am Anfang eines Absatzes oder Listenpunkts
  («**Tantra.** Seit …») in dieser Farbe – für «Pseudo-Blöcke». Fett mitten im Satz bleibt schwarz. Leer = wie bisher.

## 2.82.24 (November 2026)
- Hilfe: «Suchen und Ersetzen mit Regex» – Fett entfernen, doppelte Leerzeichen, Jahreszahlen finden (mit Beispielen).

## 2.82.23 (November 2026)
- Hilfe: Bild des Menüs als Beispiel (`motor/bilder/menu.png`). Neu in HILFE.md: `![Text](bilder/x.png)` bettet ein Bild ein.

## 2.82.22 (November 2026)
- Schlusslinie nach einem Befehl zeigt Befehl und Dauer: «✓ s fertig · 0 Min. 34 s» (bei Fehler «✗ s Fehler»).

## 2.82.21 (November 2026)
- Leben123-Probedruck: Menü-Feinschliff (Zwischenstand).

## 2.82.20 (November 2026)
- Menü: Abgleichen und Aufräumen (sy · u · sm · au) stehen unter «Weiteres» in einer Reihe.
- Hauptmenü: jede Spalte rückt für sich nach oben – keine Leerzeilen mehr (Hörbuch-Menü unverändert).
- Nummern nur links im Hauptablauf: 1 Schreiben · 2 Bauen · 3 Ansehen; rechts Einstellen · Prüfen · Weitergeben.

## 2.82.19 (November 2026)
- Menü: `k` komplett baut ohne Leseprobe und Korrektur (= `final`, schneller). Dafür `w` weitergeben.
- Neuer Block «6 Weitergeben»: `w` weitergeben (Leseprobe + Korrektur) und `c` check / gegenlesen nebeneinander,
  dazu `lp` `ko` `np` `ne`. Tasten unverändert. `sh build.sh komplett` im Terminal unverändert.
- Menü: «4 Prüfen» steht neben «3 Bauen», danach «5 Ansehen» · «6 Weitergeben» (weniger Leerzeilen).
- Hilfe: Tabelle «Welche Taste wofür?» (s · k · w · c).

## 2.82.18 (November 2026)
- Hauptmenü im Buchablauf: 1 Schreiben · 2 Einstellen · 3 Bauen · 4 Ansehen · 5 Prüfen · 6 Weitere Ausgaben ·
  Abgleichen · Aufräumen. Alle Tasten bleiben gleich.
- Graue Statuszeile oben: Buchblock-Seiten je Fassung, letzter Bau, Cover ✓/⚠ (aus 00-UEBERSICHT.txt).
- Neu `tr` Trennstellen …: `{trennstellen}` ansehen, `Wort|teil` ergänzen, `-Wort` entfernen.

## 2.82.17 (November 2026)
- `{liste-blocksatz}: ja` – Listen (• und 1.) im Blocksatz wie der Fliesstext (Standard `nein` = linksbündig).
  Randbemerkungen (`~`) bleiben linksbündig.

## 2.82.16 (November 2026)
- Menü `in` Initialen: ↑ ↓ holt die letzten Eingaben dieses Menüs zurück (eigener Verlauf, die letzten 20, bleibt
  nach dem Neustart erhalten). Im Hauptmenü gilt weiter der Verlauf der Befehle.

## 2.82.15 (November 2026)
- Neue Nummer, damit `update` das Initialen-Menü von 2.82.14 sicher übernimmt (2.82.14 kam zuerst unvollständig an).

## 2.82.14 (November 2026)
- Menü `in` Initialen: Tabelle **normal / unzensiert** nebeneinander (Wo, Schrift, Farbe, Kapitälchen, Einzug).
  Vorne `n` = nur normal, `uz` = nur unzensiert, ohne = beide · `n0` / `uz0` = alles aus · `k1`/`k0`, `e1`/`e0`
  statt Umschalten. Sind beide gleich, bleibt eine Zeile `{initial}:`, sonst zwei: `{initial-normal}:` und
  `{initial-uz}:` (gilt für alle Initial-Werte, Kapitälchen und Einzug). Am Bauen ändert sich nichts.

## 2.82.13 (November 2026)
- Menü Bauen: `s` schnell · **`w` weitergeben** (Leseprobe + Korrektur nacheinander, zum Gegenlesen und Weitergeben) ·
  `k` komplett. `f` final steht nicht mehr im Menü, die Taste geht weiter. Das alte versteckte Untermenü `w` «weitere»
  fällt weg (alles hat eigene Tasten). Am Bauen selbst ändert sich nichts.

## 2.82.12 (November 2026)
- Menü `m` MD öffnen: neu `d` **Druck …** – öffnet die Druckdatei (druck/…md) aus der Variablen-Datei
  («## Ausgabe: Druck …» → `{druck-datei}`); bei zwei Fassungen zuerst wählen: `n` normal · `u` unzensiert
  (verschiedene Druckereien möglich).

## 2.82.11 (November 2026)
- Menü: «weitere» ist immer sichtbar – neue Gruppen **Einstellen** (`in` Initialen · `is` ISBN · `st` Stichworte) und
  **Weitere Ausgaben** (`lp` Leseprobe · `ko` Korrektur · `np` nur-pdf · `ne` nur E-Book · `sm` Stand merken ·
  `au` aufräumen); dazu `f` final, `db` Druckbericht, `co` Coverrechner prüfen, `hb Hörbuch … (Linux)`. `w` geht weiter.
- `co` baut nichts mehr: zeigt pro Fassung Buchblock-Seiten (letzter Druck-Bau), eingetragene Werte, ob die Rohdaten
  passen, und was zu tun ist (`sh build.sh cover-stand`). Umschlag neu bauen: `f` final oder `sh build.sh covers`.
- **Druckbericht** nach jedem Bau der Druckdateien: `ausgabe-…/00-Druckbericht.pdf` mit Seitenbilanz, Umschlag,
  Coverrechner, ISBN, Farbmodus und Warnungen; öffnet sich von selbst (`{druckbericht}: nein` = nicht öffnen).
- Druckdateien: Hinweis bei den Rohdaten, welche Angaben nötig sind und was tun, wenn sie nicht lesbar sind.

## 2.82.10 (November 2026)
- `{initial-stufen}: 2 | 3 | 4` (auch mehrere, z. B. `2 3`): welche Überschriften das Initial im Titel bekommen – Grösse
  immer relativ zur jeweiligen Überschrift; `{initial-farbe}: ueberschrift` = Farbe der jeweiligen Überschrift.
  Menü: `ti3`, `ti23`, `ti234` · Farbe `ü`.
- Coverrechner: auch die Tabellenform von tredition (Tabs, «Maß cm Pixel») wird gelesen; pro Zeile zählt nur das erste
  Wort («Gesamtbreite inkl. Beschnitt» ist die Gesamtbreite, nicht der Beschnitt). Test 25.
- Druckdateien: «## Notizen» steht vor «## Coverrechner (Rohdaten)» (Vorlagen; der Rohdaten-Block bleibt zuunterst).

## 2.82.9 (November 2026)
- `{initial}: titel` – der erste Buchstabe des Kapiteltitels wird hervorgehoben (1,45-mal so gross, Farbe und Schrift
  wie beim Initial; leere Schrift = Titelschrift), der Text beginnt ohne Initial. E-Book passend (h2::first-letter).
- `{initial-farbe}: akzent | haupt | text` (gold · blau · schwarz; auch `gold`, `blau`, `schwarz` geschrieben).
- Menü `w` → `in`: Wo (`0`–`4` Zeilen, `ti` im Titel), Schrift, **Farbe** (`g` `b` `s`) – z. B. `ti c b`.
- Erhöhtes Initial (`{initial-zeilen}: 1`): Buchstabe sitzt enger am Wort («Schön» statt «S chön»).
- Menü `w` → `in`: `e` schaltet den Einzug ein/aus (`{absatz-einzug}`) – alles zum Kapitelanfang an einem Ort.

## 2.82.8 (November 2026)
- Initialen: `{initial-zeilen}: 0 | 1 | 2 | 3 | 4` – `0` = aus, `1` = erhöhtes Initial (steht auf der ersten Zeile, ragt
  nach oben, Text in voller Breite), `2` = klein und ruhig. E-Book passend.
- Ä, Ö, Ü als Initial etwas kleiner (Faktor 0,8): die Punkte stossen nicht mehr an den Titel darüber.
- Menü `w` → `in` **Initialen …**: Zeilen, Schrift (Textschrift, fett, Cinzel, Uncial, Fraktur – mit Bemerkung) und
  Kapitälchen wählen, z. B. `2 c`; `v` = Vorschau (schnell bauen, PDF öffnen). Speichert in der Variablen-Datei.

## 2.82.7 (November 2026)
- Menü `w` → `i` **ISBN …**: zeigt die ISBN aller Ausgaben (Druck normal, Druck UZ, E-Book normal, E-Book UZ) und
  fragt sie ab (Enter = bleibt, `-` = leeren). Gespeichert wird nur in der Variablen-Datei («{isbn}:» unter
  «## Ausgabe: …»), also immer gleich. Danach Prüfziffer und Strichcode-PNG der gedruckten Fassungen.
- `sh build.sh isbn` prüft auch die E-Book-ISBN.

## 2.82.6 (November 2026)
- Bücher dürfen eine Ebene tiefer liegen (z. B. `pureWORLD/buecher/Leben123`): Menü, `update.sh lokal`, Handbuch und
  Hilfe finden pureSATZ unter `../pureSATZ` oder `../../pureSATZ`. Neue Bücher (auch Hallo-Buch) kommen in den Ordner
  `buecher` neben pureSATZ, wenn es ihn gibt.
- Menü `w` weitere: `m` Stand merken · `s` Stichworte … · `i` ISBN prüfen (neu: Prüfziffer, Strichcode-PNG öffnen).
- `sh build.sh isbn`: ISBN je Fassung prüfen und Strichcode-PNG machen (`_druckbilder/isbn-<ziffern>.png`).

## 2.82.5 (November 2026)
- `{isbn-bild}: auto` – der Motor macht das Strichcode-Bild (EAN-13, Ziffern darunter) selbst aus `{isbn}` und setzt
  es wie das PNG einer Druckerei ein (Feld, Bergkette schneidet die Striche). Kein SVG/PNG mehr nötig.
- Zierschriften im Motor (SIL OFL): `{initial-schrift}: cinzel | uncial | fraktur` (Cinzel Decorative, Uncial Antiqua,
  UnifrakturMaguntia in motor/fonts).

## 2.82.4 (November 2026)
- Hilfe: «Überblick: was es braucht, in Schritten» (Buch schreiben, Teile und Kapitel, Geschichten, Inhalts- und
  Stichwortverzeichnis, Drucken lassen) am Anfang von «Schreiben»; «Skripte und Kurzbefehle» mit allen Skripten,
  die man von Hand aufrufen kann, und Beispielen.

## 2.82.3 (November 2026)
- Menü ruhiger: `bp Buch prüfen  N ✓  UZ ✗` – Stand pro Fassung, ✗ (rot) = Fehler beim Prüfen oder Umschlag der Fassung
  passt nicht (Coverrechner), ? = noch nicht geprüft; nach Änderungen an den MD prüft das Menü beim Anzeigen kurz selbst.
  Text bleibt weiss, Rot und Grün gedämpft. «Weiteres» als eigene Gruppe (n neu · $ Terminal · : Befehle · h hilfe ·
  hf finden), Klang in der Kopfzeile «Klang (!)» mit goldenem !, Beenden in der Eingabezeile «↵ = beenden».
- Bauen zeigt einen Balken `Bauen: 2 Läufe  ::::::: ✓ 38 s`, solange die Fassungen gebaut werden (nur im Terminal).

## 2.82.1 (November 2026)
- Menü: `bp Buch prüfen` zeigt die letzte Prüfung (auch die bei jedem Bau): grün ✓ = in Ordnung, rot ✗ = Fehler
  (dazu oben «✗ Buch prüfen: Fehler gefunden»), ohne Farbe = noch nicht geprüft oder seither eine MD geändert.
  Ergebnis in _druckbilder/pruefen.txt.

## 2.82.0 (November 2026)
- Cover rechnet der Motor selbst: Den Text aus dem Coverrechner der Druckerei (tredition, epubli, BoD, KDP …) unten in
  der Druckdatei unter `## Coverrechner (Rohdaten)` einfügen – beim Bau der Druckdateien liest `motor/rohdaten2cover.py`
  Rücken, Beschnitt/Einschlag, Gesamtbreite/-höhe (cm, mm oder Zoll), rechnet den Deckel und trägt die Werte oben ein.
  Er prüft: Seitenzahl in den Rohdaten = Buchblock, Deckel passt zum Buchformat, Vorderseite passt zur Rechnung.
  Nicht lesbar → Werte bleiben, Hinweis (Block einer KI geben oder von Hand eintragen). Sicherung nach md-history/druck/.
- Kopfzeilen der Druckdatei setzt der Motor: `{neu-berechnet}: ja|nein`, `{berechnet-fuer-seiten}`, `{berechnet-am}`
  (Datum + Prüfsumme des Rohdaten-Textes). `{neu-berechnen}` aus älteren Dateien wird beim Bau umgestellt.
- Menü: `w` → `co` Cover rechnen (`sh build.sh covers` = nur-druck final) · `bp` Buch prüfen unter
  «Abgleichen / Prüfen» (statt `w` → `c`) · `a` änderungen geht auch mit `ä`.
- Selbsttest: `test/rohdaten2cover-test.py` (24 Fälle) und «covers» im Testbuch (beide Ausgaben, gleiche Druckdatei).

## 2.81.0 (November 2026)
- Verweise im Buch: `[→ Tabellen](#Tabellen)` springt im PDF und im E-Book zum Kapitel (jede Überschrift hat eine
  Sprungmarke). Im Druck steht die Seite dahinter («→ Tabellen, S. 23»), aus dem ersten Satzlauf.
- Code-Block nur in einer Ausgabe: drei Backticks mit `nur-uz`, `nur-normal` … dahinter.
- `{farbe-stempel-normal}` / `{farbe-stempel-uz}`: Stempelfarbe je Ausgabe (gilt für alle `farbe-…`).
- Initial nur bei einem Grossbuchstaben am Kapitelanfang («pureSATZ macht …» bleibt ohne). Behoben: Absturz, wenn
  ein Initial-Block neu umbrochen wird.
- Handbuch in zwei Ausgaben: Linux & Mac (grüner Stempel) und Windows (blauer Stempel), Befehle automatisch
  umgeschrieben, Verweise klickbar. Neues Kapitel «Mein erstes Buch in 5 Minuten – Schritt für Schritt».

## 2.80.0 (November 2026)
- Initial wählbar: `{initial-stil}: normal | rand | feld` (im Text · links im Rand · im hellen Feld mit Goldrahmen),
  `{initial-zeilen}: 3 | 4`, `{initial-schrift}: fett` oder eigene TTF-Datei (fonts/ oder bilder/).
- `{kapitaelchen}: ja` = die ersten zwei Wörter jedes Kapitels in Kapitälchen, mit oder ohne Initial (auch im E-Book).

## 2.79.0 (November 2026)
- Initial: Ist der erste Absatz kürzer als drei Zeilen, läuft der nächste Absatz neben dem Buchstaben weiter (keine
  Lücke mehr). Folgt vorher ein Titel, Foto o. Ä., beginnt das Kapitel ohne Initial.

## 2.78.0 (November 2026)
- Menü: Steht in einer Druckdatei `{neu-berechnen}: ja` oder passt `{berechnet-fuer-seiten}` nicht zum Buchblock,
  zeigt das Hauptmenü oben «⚠ Coverrechner …» (nach jedem `final`, Datei _druckbilder/cover-<kurz>.txt).
  `cv` öffnet die Druckdatei und sagt, was zu tun ist.

## 2.77.0 (November 2026)
- Initial: `{initial}: ja` = grosser Anfangsbuchstabe über drei Zeilen am Anfang jedes Kapitels, Farbe mit
  `{initial-farbe}: akzent | haupt`. Absatz-Einzug: `{absatz-einzug}: ja` = Absätze ohne Abstand, ab dem zweiten
  eingerückt. Beides auch im E-Book; Standard nein (bestehende Bücher bleiben gleich).
- Code-Blöcke in gleich breiter Schrift (DejaVu Sans Mono in motor/fonts, Lizenz Bitstream Vera) – Spalten und Linien
  stehen sauber.
- Hilfe: «Aufbau eines Buchs: Seite für Seite», «Bei tredition», welche Datei RGB und welche CMYK ist.
- Handbuch: Hardcover bei tredition (`DRUCK =` in handbuch/handbuch.txt), Einleitung und Umschlagtexte
  (handbuch/umschlag.md), kürzere Stichwortliste.

## 2.76.0 (November 2026)
- Das «pureSATZ Handbuch»: die Hilfe als Buch, gesetzt mit pureSATZ (motor/handbuch.py). Einmal anlegen:
  `sh setup/setup.sh handbuch/handbuch.txt`, dann im Ordner pureSATZ-Handbuch `sh build.sh handbuch`. Danach entsteht
  die Buch-MD bei jedem Bau neu aus START.md, HILFE.md und handbuch/ (`{buch-aus-hilfe}: ja`). Teile = Gruppen der
  Hilfe, Anhang = Installation und Lizenz, Stichwortverzeichnis aus handbuch/stichworte.txt.
- Code im Buch: `Wort` in Backticks = Code-Schrift, wörtlich (keine Variablen, kein fett); Zeilen zwischen
  drei Backticks = Code-Kasten. Im E-Book als code/pre.
- Tabellen: Zeile 1 leer = Tabelle ohne Titel; erste Zeile «sep=;» bestimmt den Trenner.
- Hilfe: `::: nur-webhilfe` … `:::` nur auf der Webseite, `::: nur-handbuch` … `:::` nur im Buch.

## 2.75.0 (November 2026)
- Hilfe neu gegliedert, in der Reihenfolge, wie ein Buch entsteht: Erste Schritte · Schreiben · Gestalten ·
  Bauen und Drucken · E-Book · Hörbuch · Werkzeuge · Nachschlagen (Grundlage für das «pureSATZ Handbuch»).
  START.md und HILFE.md dürfen dieselben Gruppen haben, sie werden zusammengelegt (hilfe.py: sammle, GRUPPEN).
  Spickzettel jetzt unter Nachschlagen, meine-hilfe.md als Gruppe «Meine Hilfe».
- Neue Abschnitte: Hilfe verwenden, Lösungen finden · Die Buchdateien und Ordner (druck/, ausgabe-…) · Korrekturlesen
  mit KI · Seitengestaltung · Inhaltsverzeichnis gestalten · Umschlag: Rücken und Seitenzahl · Selber drucken:
  Booklet · Veröffentlichen: ISBN, Preis, Pflichtexemplar · E-Book: Ablauf · Skripte und Kurzbefehle · Werben · Glossar.
- Neuer Ordner handbuch/ (Einleitung fürs Handbuch, nur im Ordner pureSATZ).

## 2.74.1 (November 2026)
- Strichcode-Namen: isbn-position, isbn-groesse, isbn-bild, isbn-rahmen, isbn-rahmen-farbe, isbn-rahmen-abstand
  (Strichcode mit der ISBN, EAN-13). Die alten barcode-… gelten weiter. Vorlagen und Druckdateien umgestellt,
  Abschnitt heisst «## Strichcode mit der ISBN (EAN-13, Barcode)». pruefen kennt jetzt auch …-rahmen-farbe/-abstand
  (falsche Meldung «unbekannter Name» weg).
- Hilfe-Suche: verwandte Wörter (isbn ↔ Strichcode, Barcode, EAN-13; löschen ↔ aufräumen …), Anzahl Abschnitte und
  Stellen, grosse Tabellen zeigen nur passende Zeilen. hilfe.html#suche=wort öffnet gefiltert.
- hilfe finden: im Menü `hf wort` (Liste der Abschnitte, Nummer öffnet die Hilfe dort), ohne Menü `sh build.sh hilfe wort`.

## 2.74.0 (November 2026)
- Hörbuch mithören mit Leuchtstift (hb → u): ▶ mithören beim Kapitel, das gesprochene Wort leuchtet, die letzten
  verblassen über 20 s – zum Anklicken, was falsch klang. Wortgenau mit <kapitel>.zeiten.json (Azure-Wortgrenzen,
  entsteht ab jetzt beim Vertonen), sonst geschätzt (≈). Der Server liefert die MP3 mit Spulen (Range).
- Prüfseite: Entscheide in der Farbe ihrer Sprache; bestehende Regeln (Liste unten und unterstrichene Wörter) mit
  denselben Knöpfen, ✎ zeigt die alte Aussprache, ▶ ohne Entscheid spielt die bestehende Regel, 🗑 löscht eine Regel.
- Andere Stimme: hb → p → l holt alle deutschen und mehrsprachigen Stimmen von Azure (♀/♂, Liste in
  audio/_stimmen.txt), Nummer oder Name (z. B. de-CH-LeniNeural) geht; danach «als Standard-Stimme? [j/N]»
  (AZURE_STIMME), Aussprache-Liste der alten Stimme übernehmen [J/n]. {fr: …}/<lang> nur bei Multilingual-Stimmen.

## 2.73.2 (November 2026)
- hb → c (prüfen) zeigt auch hunspell und die Wörterbücher für die Fremdwörter, mit Installationszeile.
  INSTALLATION.md und Hilfe «Hörbuch: Was es braucht» nennen sie.

## 2.73.1 (November 2026)
- Menü: Enter = zurück wird angezeigt (↵ zurück / ↵ beenden statt z); z geht weiter. Im Hauptmenü fragt Enter
  «Menü beenden? [j/N]» – nur j schliesst. Wo Enter etwas anderes heisst (Tempo, Stimme, Hörprobe), bleibt «z = zurück».

## 2.73.0 (November 2026)
- Hörbuch: Aussprache-Änderungen werden erkannt. Jeder MP3-Ordner merkt sich in regeln.json, welche Regeln in
  welchem Kapitel gegriffen haben; vertonen (hb → v / a) macht Kapitel mit neuen, geänderten oder gelöschten
  Wörtern neu. Bestehende MP3 gelten beim ersten Lauf als aktuell.
- Hörbuch: Fremdwörter (motor/audio/fremd.py, Menü hb → u, `sh hb.sh fremd [server]`): Scan mit hunspell
  (de, fr, es, it, en; ohne Wörterbücher nur nach Akzenten), Gruppen benachbarter Fremdwörter, Prüfseite mit
  farbigem Buchtext. Klick: fr · en · es · it · ✎ · ✗ deutsch · ▶ hören. Server-Seite speichert direkt in
  aussprache-<stimme>.txt (unter KLINGEN FALSCH, gleiche Wörter ersetzt, .bak), ohne Server: kopieren.
  «# deutsch: Wort» = nie mehr vorschlagen. probe-azure.py: PROBE_REGELN (Probe ohne Aussprache-Liste).

## 2.72.5 (November 2026)
- Hörbuch-Menü: die aktive Azure-Stufe (F0/S0) ist gold – in der Kopfzeile und bei x (ohne Farben: [F0 gratis]).

## 2.72.4 (November 2026)
- Hörbuch-Aussprache: `Wort = {fr: Wort}` in aussprache-<stimme>.txt spricht das Wort in dieser Sprache
  (SSML <lang xml:lang="fr-FR">, Kürzel fr, en, es, it oder z. B. fr-CH). Für vertonen, probe und woerter.
  Ohne {…} bleibt das SSML genau wie bisher.

## 2.72.3 (November 2026)
- Hörbuch Azure F0/S0: zweiter Schlüssel `AZURE_SPEECH_KEY_S0` (hb → s → 2), umschalten mit hb → x bzw.
  `sh hb.sh stufe` (AZURE_STUFE in audio.conf). Stufe oben im Menü, in der Lauf-Linie und in einstellungen.txt.
  Bei S0 zeigen vertonen/komplett die Höchstkosten (AZURE_PREIS_S0) und fragen [J/n]. hb → c zeigt beide Schlüssel.
- Lauf-Linie zeigt Stimme und Stufe (── hb probe -5% · Ollie · F0 ──), auch wenn die Stimme mit Enter gewählt wurde.
- Paket: PAKET_KBIT Standard 128 (statt 96), M4B AAC 96 kbit (statt 64). `sh hb.sh hoerprobe vergleich`
  (hb → r → v): dieselbe Stelle als hoerprobe-96/-128/-192.mp3 zum Entscheiden.
- Menü w weitere → a aufräumen (wie sh cleanup.sh).
- Hilfe: Abschnitt «Hörbuch: Azure gratis oder bezahlt», Qualität (192 = Master aus WAV), Einrichten Schritt 5.

## 2.72.2 (November 2026)
- Ja/Nein-Fragen einheitlich wie in Termux: `[J/n]` = Enter heisst ja, `[j/N]` = Enter heisst nein (Löschen, Menü
  beenden, Demo ersetzen, zweite Ausgabe). Menü, Update, Aufräumen, Hörbuch, Setup, Hallo-Buch. j, ja, y, n, nein gelten.
- Hörbuch: Azure-Schlüssel wird aus ~/.bashrc geholt, wenn Menü oder Terminal schon vor dem Eintragen liefen –
  keine Meldung «AZURE_SPEECH_KEY fehlt» mehr, kein Neustart nötig.

## 2.72.1 (November 2026)
- Hörbuch in einem: `sh hb.sh komplett` = texte → vertonen → paket → hoerprobe, hält beim ersten Fehler an,
  spielt am Schluss die Hörprobe (mpv). `tempo=-5%` geht auch. Im Menü hb → a, im Buchordner `sh build.sh hoerbuch`.
- Hilfe: neuer Abschnitt «Hörbuch: Ablauf» (0 einmalig, 1 schreiben, 2 erstellen, 3 anhören/weitergeben), Befehle
  zum Kopieren und Spickzettel ergänzt. Alte stille Taste a (vertonen) ist jetzt «alles».
- paket: bricht ab, wenn zu einem Text in txt-md/ die MP3 fehlt; MP3s ohne Text (alte Kapitel) kommen nicht ins
  Paket; Hinweis, wenn ein Text neuer ist als seine MP3.

## 2.72.0 (November 2026)
- Hörbuch weitergeben (motor/audio/paket.py): `sh hb.sh paket` (Menü hb → f) macht in audio/verkauf/ ein ZIP mit
  Kapitel-MP3s (Mono, PAKET_KBIT, Standard 96 kbit, alle Tags + kleines Cover, Titel aus txt-md/), einer M4B mit
  Kapitelmarken (AAC 64 kbit), playlist.m3u, cover.jpg und LIESMICH.txt. Original-MP3s bleiben unverändert.
  `sh hb.sh hoerprobe [kapitel] [minuten]` (hb → r): Ansage + erste Minuten eines Kapitels, ausgeblendet.
- Abspann: `AZURE_ABSPANN` in audio.conf → bei `texte` das letzte Kapitel 99.00.00_Abspann (wie die Ansage).
- audio.conf (Vorlage): AZURE_ABSPANN, PAKET_KBIT, HOERPROBE, COVER_QUADRAT. buch.gitignore: audio/verkauf/.

## 2.71.2 (November 2026)
- Hilfe für eine KI: `sh build.sh hilfe` (und jeder Bau) schreibt neben `hilfe.html` auch `hilfe-ki.md` – dieselbe Hilfe
  als reiner Text, Befehle nur Linux/Mac, ohne Gestaltung (etwa halb so gross, passt auch in kostenlose KI-Chats).
  Im Tipp-Kasten oben Knopf «📋 für KI kopieren»: legt die ganze Hilfe als Text in die Zwischenablage (Befehle in der
  gewählten Fassung Linux/Mac oder Windows). Kasten und Abschnitt «Mit einer KI arbeiten» nennen jetzt hilfe-ki.md.
  `hilfe-ki.md` steht in buch.gitignore (wird jedes Mal neu erzeugt).

## 2.71.1 (November 2026)
- Hilfe: Tipp-Kasten ganz oben «Füttere deine Lieblings-KI mit hilfe.html – und du bedienst pureSATZ im Flug.»
  Abschnitt «Mit einer KI arbeiten» neu: vier Schritte mit Beispielfragen, Regel «nie den Ordner motor/ ändern»,
  Hinweis für kostenlose KI-Chats (readme4ki.txt + passender Abschnitt).

## 2.71.0 (November 2026)
- Stichwortverzeichnis: `{stichworte-gruppen}: zusammen | fortlaufend` (Variablen-Datei, `## Weiteres`).
  zusammen = nie ein einzelnes Wort eines Buchstabens allein oben oder unten auf der Seite: Gruppen bis 3 Wörter
  bleiben ganz beisammen, längere werden höchstens 2 + 2 getrennt. fortlaufend = wie bisher (Standard).
  Ganze Gruppen immer zusammen wurde verworfen (Lücken, in Leben123 eine Seite mehr, «Z» allein auf der letzten Seite).
  Ohne die neue Zeile bleiben alle PDFs gleich. Hilfe und Vorlage nachgeführt, Selbsttest in Ordnung.

## 2.70.1 (November 2026)
- Fehler aus 2.70.0 behoben: Bücher mit `::: zusammen`-Block (z. B. Hallo-Buch) brachen ab
  («'bool' object is not callable»). Selbsttest wieder in Ordnung.

## 2.70.0 (November 2026)
- Inhaltsverzeichnis: neuer Abschnitt `### Inhaltsverzeichnis` unter `## Schrift` in der Variablen-Datei (Vorlage) mit
  `{inhalt-tiefe}`, `{inhalt-dichte}` und neu:
  `{inhalt-teile}: zusammen | fortlaufend` – zusammen = ein Teil (#) mit seinen Kapiteln wird nie auf zwei Seiten
  getrennt (statt ein, zwei Zeilen allein auf der letzten Seite); fortlaufend = wie bisher (Standard).
  `{inhalt-punkte}: ja | nein` – Punktlinie bis zur Seitenzahl (Standard ja).
  `{inhalt-schrift}: 9.3` – Grösse der Kapitel in Punkt, Teile und Unterkapitel im gleichen Verhältnis.
  Ohne die neuen Zeilen bleiben alle PDFs gleich (Leben123 normal + Unzensiert pixelgleich geprüft). Hilfe nachgeführt.

## 2.69.20 (November 2026)
- Hilfe, Tipps aus der Praxis → Gestalten: Inhaltsverzeichnis eine Seite zu lang? `{inhalt-dichte}: 0.95`
  (nur das Inhaltsverzeichnis wird enger), weniger Zeilen mit `{inhalt-tiefe}: 1`.

## 2.69.19 (November 2026)
- Menü: Buchname vorne als goldenes Schild, «· pureSATZ 2.69.19» grau dahinter – bei mehreren Büchern sieht man sofort,
  in welchem man ist. Fenster-/Tab-Titel des Terminals = «Buchname – pureSATZ» (Linux, Mac, Windows).

## 2.69.18 (November 2026)
- Stichworte übernehmen: `[x]` (auch `[X]`) zählt wie `[+]` – was schon in der Stichwortdatei steht, wird weiterhin
  nie doppelt angehängt (gross/klein egal: «FOTO» zeigt [x], wenn «Foto» schon drin ist). Hilfe, Vorschlagsliste, stichworte-buch.txt und readme4ki.txt nachgeführt; Selbsttest prüft beides.

## 2.69.17 (November 2026)
- Stichwortverzeichnis im Motor: `sh build.sh stichworte` prüft `{stichworte}: ja`, die Zeile `@STICHWORTE` in der
  Buchdatei und die Stichwortdatei, dann Vorschläge → `stichworte-vorschlag.txt`. Dort `[ ]` durch `[+]` ersetzen,
  `sh build.sh stichworte uebernehmen` hängt sie an `stichworte-<buch>.txt` an (vorher nach md-history/ gesichert,
  doppelte weggelassen, aus `[+]` wird `[x]`). Markierte `[+]` bleiben beim neuen Vorschlag.
  Menü `w` → `i` Stichworte … (`v` Vorschläge · `u` übernehmen · `o` öffnen). Hilfe: neues Kapitel
  «Stichwortverzeichnis» mit Beispiel; Spickzettel, build.sh, stichworte-buch.txt und readme4ki.txt nachgeführt.
- Menü `m` → `s` öffnet nie mehr `stichworte-vorschlag.txt` statt der Stichwortdatei.
- Booklet mit pypdf 7: Fehler «DeprecationError … replace_contents» behoben (Seiten über PdfWriter, gleiche PDFs).
  Neue Python-Umgebungen: `pypdf<8`.

## 2.69.16 (November 2026)
- Hörbuch `s`: Hinweis «Rechtsklick → Einfügen» (Strg+Shift+V öffnet bei manchen eine Zwischenablage-Übersicht);
  kein Azure-Schlüssel (nicht nur Buchstaben/Ziffern oder unter 32 Zeichen) → rot, nichts geändert.

## 2.69.15 (November 2026)
- Menü: rechter Rand eine Stelle weiter links (Spalte 71, `RAND`) für Kopfzeile, Linien und Gruppen;
  «Weiteres» bricht dort um (eingerückt unter den ersten Befehl).

## 2.69.14 (November 2026)
- Menü: Kopfzeile, Linien um einen Lauf und Gruppenlinien enden alle bei Spalte 72 (rechtsbündig untereinander).

## 2.69.13 (November 2026)
- Menü: Kopfzeile links und rechts mit goldenem `══` – man sieht sofort, wo das Menü wieder beginnt
  (`══` = Menü, feines Gold `──` = ein Lauf, grau `──` = Gruppen).

## 2.69.12 (November 2026)
- Menü: Linien um jeden Lauf fein in dunklerem Gold statt grau – man sieht, was zusammengehört.

## 2.69.11 (November 2026)
- Menü: «✗ Unbekannt: …» rot mit Hinweis (`:` = Befehle, `h` = Hilfe). Hörbuch `k`: Kürzel werden gleich geprüft –
  falsche rot («✗ Nicht gefunden»), dann nochmals fragen; erst danach das Tempo.

## 2.69.10 (November 2026)
- Menü: jede Eingabe mit goldenem `›` («Eingabe» und «Wahl» gold), Cursor gold (wo das Terminal es kann).
  Jeder Lauf zwischen zwei grauen Linien: oben der Befehl (`── sy ───`), unten `✓ Fertig · Zeit` bzw. rot
  `✗ Fehler – siehe oben`, danach eine Leerzeile.

## 2.69.9 (November 2026)
- Menü `o` Ordner: `p` = Pfad des Buchordners kopieren; dazu Taste + `t` = Terminal dort (`bt`, `at` …),
  Taste + `p` = Pfad kopieren (`ap` …). Zwischenablage: wl-copy, xclip oder xsel (Mac pbcopy, Windows clip).
- Strichcode (Ausnahme Funktionsstopp, Thomas' go): `{barcode-rahmen-farbe}: gold | schwarz` und
  `{barcode-rahmen-abstand}: 1` (mm weiss zwischen Strichen und Linie – nur schwarze Striche auf Weiss, z. B. für
  tredition). Ohne die neuen Zeilen gleiches PDF wie vorher (geprüft).

## 2.69.8 (November 2026)
- Hörbuch: «vertonen» (`hb` → `v`, `sh hb.sh vertonen`) macht MP3 für Kapitel ohne MP3 oder mit geändertem Text
  (Text neuer als MP3); ist nichts zu tun: «Alles aktuell». `texte` ersetzt nur geänderte Texte und zeigt sie;
  danach fragt das Menü «Jetzt vertonen?». `alles` und die Tasten `a`/`m` gehen weiter wie `vertonen`.
- Hörbuch: MP3-Ordner mit Tempo und Qualität: `mp3-md-azure-ollie-t-8-k128` (`t0` = normal, `t5` = +5 %).
  Einmalig anderes Tempo: `tempo=-5%` (Menü: `v` und `k` fragen das Tempo) – eigener Ordner zum Vergleichen.
  Bestehende Ordner von Hand umbenennen (`mv mp3-md-azure-ollie mp3-md-azure-ollie-t-8-k128`).
- Hörbuch: Meldung «MP3 ohne Text» (Kapitel umbenannt), ZIP nur beim ganzen Buch, Name mit Tempo/kbit;
  Probe-Dateien `probe-ollie-t-8.mp3`.
- Hilfe: «Hörbuch: Korrektur vertonen» (Praxisbeispiel) und «Hörbuch: Anderes Tempo ausprobieren»; `v` oder `k`?

## 2.69.7 (November 2026)
- Menü: `z` = eine Stufe zurück, im Hauptmenü = beenden (mit Rückfrage). `q` wird nicht mehr angezeigt (geht still weiter).
- Hörbuch-Menü: kurze Erklärung, was passiert – `p` (Stimme mit Namen der Favoriten, Tempo), `t` und `a` fragen
  «Weiter? [n = nein | Enter = ja]», `k` sagt «MP3 wird ersetzt».
- Webseite: Hörbuch (Linux) im Einleitungssatz und in der Beschreibung.

## 2.69.6 (November 2026)
- Menü: überall gleich – `z`/Enter = zurück, `q` = beenden (von jedem Untermenü aus) mit Rückfrage
  «Menü beenden? [j = ja | Enter = nein]»; Strg+C bei einer Frage wie `q`, während eines Laufs nur den Lauf abbrechen.

## 2.69.5 (November 2026)
- Menü: Tasten gold (auch in allen Untermenüs), Trennlinien grau (Linux/Mac, nur im Terminal).

## 2.69.4 (November 2026)
- Menü: Hörbuch-Menü im gleichen Raster wie das Hauptmenü (gemeinsame Funktion), Gruppe «Ordner» ($, o),
  Schlusszeile «── Weiteres: …»; rechte Angabe in der Kopfzeile bündig mit den Linien.

## 2.69.3 (November 2026)
- Menü: Buchname in der Kopfzeile weiss (fett) statt blau.

## 2.69.2 (November 2026)
- Menü: Kopfzeile farbig – Buchname blau, Bereich und Untermenü-Titel gold (fett, Linux/Mac, nur im Terminal).
- Hörbuch-Menü: bei jeder Frage `z` = zurück; Strg+C bei einer Frage führt zurück ins Hörbuch-Menü statt das Menü zu beenden.

## 2.69.1 (November 2026)
- Menü: Hörbuch-Menü `hb` bleibt offen bis `z`/Enter (Meldungen bleiben stehen, «Enter = Hörbuch-Menü»).
  Kopfzeile zeigt den Bereich («Leben123 › Hörbuch») und rechts Stimme · Tempo · kbit.
- Titel der Untermenüs und der Bereich fett (Linux/Mac, nur im Terminal). Buchname über 24 Zeichen gekürzt («…»).

## 2.69.0 (November 2026)
- Hörbuch: Menü `hb` neu geordnet (Probieren · Hörbuch · Bearbeiten · Sonst), oben Stimme, Tempo, Qualität.
  Neu `p` Probe (fragt Stimme/Tempo, spielt ab), `w` Wörter, `e` Wörter/Probe/Einstellungen öffnen, `s` Azure-Schlüssel
  eingeben (→ `~/.bashrc`, Sicherung `.bashrc.bak`, gilt sofort), `$` Terminal in `audio/`, `o` Ordner, `h` Hilfe.
- Eigene Probetexte im Buch: `audio/probe.txt` (Zeilen mit `#` = aus, Leerzeile = Absatz, gleiche Regeln wie das Buch),
  weitere `probe-….txt` daneben (`sh hb.sh probe probe-namen.txt`). Bleiben bei Updates erhalten.
- `audio/hb.sh`: Starter fürs Terminal (`sh hb.sh` zeigt alle Befehle, nimmt das Python der `.venv`).
- Vorlage `aussprache-ollie.txt` mit getesteten Beispielen; Hauptmenü `o` → `a` audio; Meldungen mit Pfaden ab `audio/`.
- Hilfe: «Hörbuch: Das Menü hb», «Hörbuch: Befehle zum Kopieren», Einrichten über `hb` → `s`.

## 2.68.1 (November 2026)
- Hörbuch: Platzhalter wie beim Bau – fehlt `{untertitel}`, gilt `{untertitel-normal}` (Ansage, `{zeitstrahl-titel}` im Text).
  Fehlt das Azure-Paket, kurze Meldung «im Menü hb → c» statt Abbruch mit Fehlertext.

## 2.68.0 (November 2026)
- **Hörbuch (nur Linux, Testphase):** neu `motor/audio/` – eine MP3 pro Kapitel mit einer Azure-Stimme (Ollie),
  übernommen aus Leben123. Menü `hb` (Texte, Wörter anhören, alles, Kapitel, Liste, Einstellungen, prüfen) oder
  `python3 motor/audio/hoerbuch.py …`. Texte aus der Buch-MD mit eingesetzten Geschichten (`@@`), normale Ausgabe.
  Ansage am Anfang (`AZURE_ANSAGE`), Tracknummer, Cover (Umschlag vorne), Titelpause, `MP3_KBIT` 128 (Test) oder
  192 (Produktion: 44,1 kHz, Lautstärke angeglichen, eigener Ordner). Aussprache pro Stimme in
  `audio/aussprache-<stimme>.txt` mit «KLINGEN FALSCH / KLINGEN GUT»; `einstellungen.txt` mit Verlauf, ZIP pro ganzem Lauf.
  `audio/` entsteht beim ersten Aufruf aus `motor/audio/vorlage/`. Hilfe: neue Gruppe «Hörbuch». Bau unverändert.
- `.gitignore`: MP3s, Texte und Hilfsdateien unter `audio/` kommen nicht zu GitHub (update ergänzt es).

## 2.67.5 (November 2026)
- Mac-Start neu im Terminal: `START-Mac.command` heisst jetzt `START-Mac-imTerminal.sh` (gleicher Inhalt).
  Terminal öffnen, `sh ` tippen, Datei ins Fenster ziehen, Enter – der Mac sperrt heruntergeladene `.command`-Dateien
  (auch «Rechtsklick → Öffnen» hilft seit macOS 15 nicht mehr). Alle Texte, Menü `e` und die Webseite angepasst.
- `start.sh` (Mac): entfernt die Download-Sperre (`xattr … com.apple.quarantine`) in pureSATZ, bevor kopiert wird.
- `mac-einrichten.sh`: CotEditor nur noch über den App Store (kein Homebrew-Weg); ohne Homebrew kein
  Ghostscript-Befehl mehr, sondern Hinweis auf die Hilfe. Neu in INSTALLATION.md / Hilfe: «Mac: Zusatzprogramme»
  (CotEditor, Geany als Alternative, Homebrew, Ghostscript).

## 2.67.4 (Oktober 2026)
- Hilfe: neuer Abschnitt «Text hervorheben: fett und kursiv» (was fett/kursiv macht, *Wort* gibt es noch nicht),
  Zeile in «Ich will …», Block bei «Zum Kopieren», alle verlinkt. hilfe.py: Code in Backticks bleibt wörtlich
  (`**Wort**` erscheint mit Sternen statt fett). Bau unverändert.

## 2.67.3 (Oktober 2026)
- Webseite (docs/landingpage.py): Einleitung kürzer, Schritt «Dein Buch» mit dem Menü (Lotus, menu.sh / menu.bat)
  für Linux, Mac und Windows, neue Kachel «Ein Menü für alles», Bild «Strichcode mit Goldrahmen» aus dem Hallo-Buch,
  Links auf «Ich will …» und «Zum Kopieren».
- Hilfe: Link von aussen per Name (`hilfe.html#Gestalten`) springt zum Abschnitt.

## 2.67.2 (Oktober 2026)
- Hilfe: oben «‹ zurück» und «vor ›» (auch Alt+← / Alt+→ – Links per Name legen jetzt einen Verlauf-Eintrag an);
  links oben «Zuletzt:» mit den letzten 5 Abschnitten, bleibt beim nächsten Öffnen erhalten.

## 2.67.1 (Oktober 2026)
- Fotos: PNG mit durchsichtigen Stellen werden weiss hinterlegt statt schwarz (PDF und E-Book).
  Schon gebaute Bilder liegen in `_bildcache/` – einmal löschen, dann werden sie neu erzeugt.
- Hilfe ergänzt: Abschnitt «Farben für den Druck: RGB oder CMYK», Zeile in «Ich will …»; Variablen `titel-zusatz-…`,
  `kasten-kopf`, `ebook-id`/`buch-id`, `sprache`, `kurz-/datei-/ordner-…` erklärt; Ghostscript-Hinweis Windows korrigiert.

## 2.67.0 (Oktober 2026)
- Neu `{bilderverzeichnis}: ja` / `{tabellenverzeichnis}: ja`: eigene Seite mit allen Fotos bzw. Tabellen und Seitenzahl
  (wie der Bildnachweis), automatisch vor dem Stichwortverzeichnis; anderer Ort mit `@BILDERVERZEICHNIS` /
  `@TABELLENVERZEICHNIS`. E-Book: Liste ohne Seitenzahlen. Ohne «ja» unverändert (Leben123: alle PDFs gleich).

## 2.66.2 (Oktober 2026)
- Hilfe «Zum Kopieren»: Foto kurz und «Fotos – alle Möglichkeiten» (volle Breite, Textfluss rechts/links, nur-uz)
  mit `beispiel-foto.jpg` (neu in motor/bilder/, hat jedes Buch) – funktioniert sofort beim Einfügen.

## 2.66.1 (Oktober 2026)
- Hilfe: Klick auf einen Code im Text kopiert ihn (kurz markiert). Links auf Abschnitte per Name
  (`[→ Fotos](#Bilder-und-Fotos)`), auch wenn sich die Reihenfolge ändert.
- «Gestalten: Ich will …» erneuert: Foto mit Textfluss, Geschichte, Tabelle, Notiz, Strichcode mit Goldrahmen,
  Zwischentitel und {inhalt-tiefe}; Links zu allen Angaben und zurück.
- Hallo-Buch / Vorlage: Beispiel «Strichcode mit Goldrahmen» (erfundene Nummer) im Kapitel Bilder.

## 2.66.0 (Oktober 2026)
- Geschichten: `##### @@name` gilt wie `@@name` (sichtbar in der Gliederung von ghostwriter); `g` → `b` schreibt so.
- Neue Kopfzeile `notiz:` (beliebig oft, nie gedruckt); neue Geschichten nennen darin die Stände.
- geschichten-alle.md: Kopf nennt alle Steuerzeichen und bittet die KI um die Antwort mit allen Steuerzeichen.
- Hilfe: neuer Abschnitt «Zum Kopieren» ganz oben (Teil/Kapitel, Geschichte, Kopf, Foto, Tabelle, Zitat, nur-uz).

## 2.65.0 (Oktober 2026)
- Neu `{barcode-rahmen}` in der Druckdatei: `gold` = Goldrahmen um den Strichcode, `berge` = Goldrahmen, oben als
  Bergkette. tredition (PNG): Striche oben zu Gipfeln geschnitten, unten frei (mit Scanner geprüft) · BoD (eigener Code):
  Bergkette darüber · epubli (druckt selbst): Rahmen um das freie Feld. Leer = wie bisher (Leben123: alle PDFs gleich).
  Neue ISBN: nur das PNG in `{barcode-bild}` tauschen. Zeile in allen Druck-Vorlagen.

## 2.64.0 (Oktober 2026)
- Neu `{inhalt-tiefe}: 1–4`: welche Titel ins Inhaltsverzeichnis kommen (PDF und E-Book), eingerückt:
  1 = nur # · 2 = bis ## (Standard, wie bisher) · 3 = bis ### · 4 = bis ####. Gilt im Buch und in den Geschichten.
  Neu in der Variablen-Vorlage (neue Bücher, Hallo-Buch). Leben123 unverändert (vergleich.py: alle PDFs gleich).
- Neu `#### Titel` als kleinster Titel im Text (PDF und E-Book); `#### @FOTO` usw. bleiben Befehle.
- E-Book: alle Überschriften (h1–h6) in der Überschriftfarbe.

## 2.63.0 (Oktober 2026)
- Menü: nach einem Bau (und sync, update, …) bleiben die Meldungen stehen – statt des ganzen Menüs nur
  «Eingabe (Enter = Menü)»; gleich weitertippen geht (auch xdg-open-Zeilen). Neu gebaute Lese-PDFs öffnen sich
  gleich (bei mehr als zwei nur normal und unzensiert).

## 2.62.3 (Oktober 2026)
- Menü: Terminal jetzt `$` (statt `>`), wie die Eingabezeile im Terminal.

## 2.62.2 (Oktober 2026)
- `g` → `b` nimmt auch Tabellen mit, die weder im Buch noch in einer Geschichte stehen (`@#name`, ohne Demo-Tabelle muster).
- Fehler behoben: «Demo durch Geschichten ersetzen» löschte einen schon vorhandenen Block «## Noch einordnen» –
  dessen Zeilen kommen jetzt mit unter Teil 1.

## 2.62.1 (Oktober 2026)
- Menü `t` → `n` neue Tabelle: die Zeile `@#name` kommt gleich in den Block «## Noch einordnen» im Buch (wie `g` → `b`),
  vorher Sicherung. Von dort an den richtigen Platz schieben – in der Buch-MD oder in einer Geschichte.

## 2.62.0 (Oktober 2026)
- Menü: `w` weitere (statt `b` – `b` heisst überall «Buch»). `:` Befehle (statt `?` Quickies): Liste der Befehle
  zum Tippen, danach gleich «Eingabe (Enter = zurück)». `?` öffnet jetzt die Hilfe wie `h`.
- `n` → `m` Motor-Selbsttest (nur mit ../pureSATZ): test/selbsttest.py, Ende «SELBSTTEST IN ORDNUNG».

## 2.61.1 (Oktober 2026)
- Menü: `t` Tabellen … jetzt im Hauptmenü unter «Schreiben» (nicht mehr unter `g`); Terminal neu `>`.
- Untermenüs: Spalten so breit wie der längste Text (lange Einträge kleben nicht mehr zusammen).

## 2.61.0 (Oktober 2026)
- Menü `g` → `t` Tabellen …: `e` bearbeiten (Liste mit festem Kürzel, tabellen/kuerzel.txt), `n` neu (öffnet die CSV,
  nennt die Zeile @#name), `o` Ordner. Auch über `m` → `t`; `o` → `t` öffnet tabellen/.
- `g` → `ü` öffnet die Übersicht gleich im Browser.
- `g` → `b` im neuen Buch mit Demo-Inhalt: fragt, ob Vorwort und Teil 1 der Demo durch die Geschichten ersetzt werden.
- Hilfe: `@#name` geht auch in einer Geschichte.

## 2.60.0 (Oktober 2026)
- Menü `g` → `b` fehlende ins Buch: fehlende Geschichten als `@@`-Zeilen in den Block «## Noch einordnen»
  (nach der letzten @@-Zeile, sonst vor dem Anhang); bestehende Reihenfolge wird nie geändert. Vorher Sicherung.
- Menü `g` → `a` alle in einer Datei: geschichten-alle.md mit Trennzeilen «@@@ name» (z. B. für eine KI); nochmals
  `a` holt geänderte Geschichten zurück (vorher Sicherung, Datei danach in md-history/). Solange sie existiert: Sperre.
- Eine Reihenfolge überall (Liste g → e, Block, Sammeldatei, Sammel-PDF): wie im Buch, dann wie angelegt
  (geschichten/kuerzel.txt). Liste zeigt «nicht im Buch».

## 2.59.0 (Oktober 2026)
- Menü: Geschichte zum Schreiben öffnen – `g` → `e` oder `m` → `g`. Liste mit Titel und Stand, jede Geschichte mit
  festem Kürzel (1–3 Buchstaben, z. B. h · he · hig), gespeichert in geschichten/kuerzel.txt; frei gewordene
  Kürzel werden wieder vergeben. `g` → `n` öffnet die neue Geschichte gleich und nennt ihr Kürzel.

## 2.58.0 (Oktober 2026)
- Menü nach Arbeitsschritten geordnet: Schreiben (m, g Geschichten, c check/gegenlesen) · Bauen (s, k, b) ·
  Ansehen (p, o, a) · Abgleichen (sy, u/ul) · Weiteres (n, t, ?, h, !, q).
- Neu `g` Geschichten …: neue Geschichte, Übersicht (ü/u), Sammel-PDF, neue Tabelle (ruft neu.sh bzw. geschichten).
- Gegenlesen jetzt `c` (wie check_…pdf). Untermenü-Buchstaben nach Begriff: weitere `k` Korrektur, `p` nur-pdf,
  `c` prüfen, `s` Stand · MD `s` Stichworte · PDF `k` Korrektur · Ordner `g` geschichten.

## 2.57.1 (Oktober 2026)
- Menü: `xdg-open Pfad` / `open` / `start` öffnet eine Datei wie im Terminal (Pfad ab dem Buchordner), ohne zu warten.
- Quickies: Befehlsspalte so breit wie nötig, Erklärung bis höchstens 90 Zeichen pro Zeile; `leseprobe uz 18,20`.

## 2.57.0 (Oktober 2026)
- Menü: `?` Quickies – Befehle zum Tippen (final, leseprobe uz 18,20, personen Name, stand …), aus dem Spickzettel
  der Hilfe, ohne «sh build.sh» davor. Eingabe auf eigener Zeile: «Wahl oder Befehl (…)» / «Eingabe: _».

## 2.56.3 (Oktober 2026)
- personen-seiten.txt: Namenszeile nur noch mit den Begriffen; die Anzahl steht als erste `>`-Zeile
  («> 2 Stellen gefunden» bzw. «> kommt nicht vor»). Ältere Dateien mit «2 Stellen» werden weiter gelesen.
- Menü: Eingabezeile «Wahl oder Befehl (z. B. final · ↑ = letzte)» – ganze Befehle wie «personen Damir» gehen.

## 2.56.2 (Oktober 2026)
- personen-seiten.txt neu aufgebaut: pro Person `normal: 44-45,55` / `uz: 60,74` (Seiten fürs Check-PDF – eigene
  Seiten direkt dazuschreiben, bleiben stehen) und darunter `> normal: S. 44 Z. 28 …` (Details, jedes Mal neu).
  Abschnitte `# GEFUNDENE PERSONEN UND BEGRIFFE` und immer `# KEINE PERSONEN` (Beispiel `--- MusterName`).
  Ohne unzensierte Fassung nur `normal:`. Alte `+ normal: 45`-Zeilen werden übernommen.

## 2.56.1 (Oktober 2026)
- personen-seiten.txt kürzer: ohne Zeilen «Kapitel: …» (nur Info, nie gelesen; «ganzes Kapitel» bleibt). Oben das
  Beispiel für Seiten von Hand: `+ normal: 46,47,49-52` / `+ uz: 61,63-64` (eigene Zeile, ganz links). Hilfe ebenso.

## 2.56.0 (Oktober 2026)
- Mac-Einrichtung, Extras: CotEditor (schlichtes Schreibprogramm, dunkles Design, Gliederung) als Option –
  mit Homebrew `brew install --cask coteditor`, sonst öffnet sich der App Store. Schon vorhanden: nur «OK».
  Hinweis, wie `.md` immer mit CotEditor öffnet. Linux unverändert.

## 2.55.1 (Oktober 2026)
- Windows-Einrichtung: Downloads von Ghostscript und ghostwriter mit Fortschrittsbalken (`curl.exe`, ab Windows 10
  eingebaut). Nach «OK … installiert» wartet sie auf Enter, damit die Meldung nicht von der Übersicht verdrängt wird.

## 2.55.0 (Oktober 2026)
- Windows-Einrichtung, Schritt 5 «Extras»: ghostwriter (Schreibprogramm mit Gliederung, ca. 150 MB) als Option.
  Holt immer die neuste `…_win64_portable.zip` von GitHub (releases/latest), entpackt nach
  `%LOCALAPPDATA%\Programs\ghostwriter`, Startmenü-Eintrag, `.md` öffnet damit (auch `m` im Menü).
  Schon vorhanden: nur «OK». Download nicht möglich: die Release-Seite öffnet sich.

## 2.54.1 (Oktober 2026)
- Einrichten (START-…, 00-UEBERSICHT.txt), setup und Hallo-Buch nennen am Schluss das Menü (`sh menu.sh` /
  `menu.bat`) und den Lotus-Starter. Nur Texte.

## 2.54.0 (Oktober 2026)
- Menü: `t` öffnet ein Terminal im Buchordner (Linux: Standard-Terminal, Mac: Terminal, Windows: cmd), das Menü
  bleibt offen – praktisch beim Start über den Lotus-Starter. Klang neu mit `!`, oben rechts «Klang (!) ein/aus».

## 2.53.0 (Oktober 2026)
- **Starter mit Lotus:** Menü `n` → `v` Verknüpfung oder `sh menu.sh verknuepfung`. Doppelklick öffnet das Menü.
  Linux: `.desktop` im Startmenü und auf dem Schreibtisch; Windows: Verknüpfung `.lnk` im Buchordner und auf dem
  Schreibtisch; Mac: `Buch Menü.command` im Buchordner und auf dem Schreibtisch (Lotus per osascript).
  `setup` legt ihn bei neuen Büchern an. Icons: `motor/bilder/lotus.png`, `lotus.ico`.
- `n` neu … ist immer da (`v`); `b`/`h`/`e` nur mit ../pureSATZ daneben.

## 2.52.0 (Oktober 2026)
- Menü: `n` neu … (nur wenn ../pureSATZ daneben liegt) ruft die bestehenden Startdateien auf: `b` neues Buch
  (setup), `h` Hallo-Buch, `e` einrichten (START-…). Ein neues Buch wird mit Ordner gemeldet (dort `sh menu.sh`).
- Ton oben rechts als «(T)on ein/aus»; beim Einschalten klingt er einmal zur Probe.
- Klang `motor/klang.wav`: eigener, mit Python erzeugter Gong (frei verwendbar); ein eigener `klang.wav` im
  Buchordner hat Vorrang.

## 2.51.0 (Oktober 2026)
- Menü: klarere Buchstaben – `p` PDF …, `o` Ordner … (Buchordner, normal, unzensiert, druck), `g` gegenlesen …
  (`l` Liste neu, `c` check-PDF für eine Person, `t` Textdatei).
- Eigener Klang nach dem Bau: `klang.wav` im Buchordner (Linux paplay/aplay, Mac afplay, Windows winsound),
  sonst Piepton.

## 2.50.0 (Oktober 2026)
- **Neu: Menü** `sh menu.sh` (Windows `menu.bat`): die häufigsten Befehle mit einem Buchstaben – `s` schnell,
  `k` komplett, `b` bauen …, `m` MD öffnen …, `o` PDF öffnen …, `d` Ordner, `p` personen … (Liste, Check-PDF, Textdatei), `a` änderungen,
  `sy` sync, `u` update (`ul` lokal), `t` Ton, `h` hilfe, `q` beenden. ↑ ↓ = letzte Befehle, Enter/`z` = zurück.
  MD/PDF öffnen ohne das Menü zu blockieren; nach dem Bau «Fertig» mit Dauer und Ton. Einstellungen in `.menu`.
- `sh update.sh` ergänzt `menu.sh`/`menu.bat` in bestehenden Büchern; `.menu` kommt in `.gitignore`.

## 2.46.0 (Oktober 2026)
Zusammenfassung seit 2.45.7 (Einzelheiten unten bei 2.45.8–2.45.11):
- **Impressum:** neue Variable `{impressum-hinweis}`, eigener Absatz vor der Kontaktadresse.
- **Lese-PDF:** Titel allein, Impressum ganz auf eigener Seite unten, nie mehr getrennt.
- **E-Book:** Widmung auf eigener Seite, `###` blau wie im PDF, Blocksatz mit Silbentrennung,
  jedes `##`-Kapitel auf neuer Seite.

## 2.45.11 (Oktober 2026)
- E-Book: Blocksatz mit Silbentrennung (wie im PDF); jedes `##`-Kapitel beginnt auf einer neuen Seite.

## 2.45.10 (Oktober 2026)
- E-Book: `###`-Zwischentitel blau in der Titelschrift, wie im PDF.

## 2.45.9 (Oktober 2026)
- Lese-PDF: Titel allein auf der Seite, Impressum auf eigener Seite unten (wie im Druck). Es wird nie mehr
  auf zwei Seiten getrennt, auch wenn es länger wird.

## 2.45.8 (Oktober 2026)
- **Neue Variable `{impressum-hinweis}`:** eigener Absatz im Impressum vor `{impressum-kontakt}`,
  z. B. «Meine Erfahrungen ersetzen keine medizinische Behandlung.» Leer oder nicht gesetzt = fällt weg.
- E-Book: Widmung steht nicht mehr unter dem Impressum, sondern allein auf eigener Seite, im unteren Teil.

## 2.45.7 (Oktober 2026)
- Änderungs-PDF: bei jeder Änderung das Datum, z. B. «geändert · 26.10.2026 20:08» = erster Bau mit dieser Änderung
  (aus md-history/); «heute» = seither noch nicht gebaut.

## 2.45.6 (Oktober 2026)
- **Änderungen einfacher:** `sh build.sh aenderungen` = letzte Änderungen (ist seit dem letzten Stand nichts
  geändert: die letzte Runde) · `aenderungen 3` = seit Stand 3 (1 = letzter) · `aenderungen 22.10.` = seit Datum
  (Fassung davor aus md-history/; Datum auch ohne Jahr).
- `sh build.sh stand` zeigt die Stände nummeriert. Hilfe: kurze Tabelle «Ich will … / Befehl». Webseite angepasst.

## 2.45.4 (Oktober 2026)
- readme4ki.txt (Vorlage): «final = Druckfassung für die Druckerei» (statt epubli), farbmodus cmyk braucht Ghostscript.
  Kein Unterschied im Motor.

## 2.45.3 (Oktober 2026)
- `sh build.sh aenderungen` zeigt am Schluss den Befehl zum Öffnen des PDFs, passend zum System:
  `PDF: xdg-open "ausgabe-normal/…_Aenderungen.pdf"` (Mac `open`, Windows `start ""`).

## 2.45.2 (Oktober 2026)
- **Weniger Fenster beim Einrichten:** nach dem Kopieren öffnet sich kein Ordner mehr; beim Hallo-Buch nur das PDF.
  Am Schluss öffnet sich wie bisher der Buchordner.
- **Schritt 4** knüpft ans Hallo-Buch an: «So einfach entsteht ein Buch – das Hallo-Buch-PDF ist offen. Jetzt dein
  eigenes: nur Titel, Untertitel, Autor und Format.» (erste Zeile nur, wenn das Hallo-Buch gebaut wurde).
- **00-UEBERSICHT.txt** im Ordner der Bücher (z. B. Buchprojekte): welcher Ordner wofür (dein Buch · Hallo-Buch ·
  pureSATZ = Werkstatt) und die wichtigsten Befehle. START schreibt sie bei jedem Durchlauf neu; dieselbe Übersicht
  steht auf der Schlussseite.
- readme.txt: Hinweis oben «Hier wird nicht geschrieben», Extras mit Ghostscript (empfohlen).

## 2.45.1 (Oktober 2026)
- **Kürzere Texte im Einrichten:** weniger Erklärung, gleiche Wörter auf Windows, Mac und Linux.
- **Enter-Regel direkt vor dem Cursor:** jede Frage endet mit der empfohlenen Antwort, z. B.
  `[n = nein | Enter = ja]` oder `[j = ja | Enter = nein]`; Vorgaben als `[Enter = a5]`.
- Ort: «Vorschlag … · n = pureSATZ hier lassen · Pfad = eigenen Ort eintippen · Ort [Enter = Vorschlag]».
- **Schritt 5 heisst «Extras»:** zuerst GitHub (freiwillig, Vorgabe nein), am Schluss **Ghostscript (empfohlen,
  Vorgabe ja)** – dann ist man bereit für CMYK-Druck.
- **Ghostscript auf Windows:** winget hat es nicht mehr. Ist es schon da, nur «OK». Sonst lädt das Skript den neusten
  64-Bit-Installer von GitHub (ArtifexSoftware/ghostpdl-downloads) und startet ihn; geht das nicht, öffnet sich
  ghostscript.com.
- GitHub-Bücher holen in zwei klaren Fragen: «Hast du schon ein Buch auf GitHub?» → Name → bauen (Vorgabe ja) →
  «Noch ein Buch holen?».
- Fix: «Später im Ordner pureSATZ» zeigt auf Windows `setup\setup.bat` statt `sh setup/setup.sh`.

## 2.45.0 (Oktober 2026)
- **Ein Starter je System:** `START-Windows.bat`, `START-Mac.command`, `START-Linux.sh` (ersetzen `start.bat`,
  `start.command`, `start.sh`). Der gemeinsame Ablauf für Linux und Mac steht in `pc-einrichten/start.sh`.
- **Fünf Schritte mit eigener Seite:** Willkommen mit Überblick, dann 1. Technik (Python) · 2. Ort für die Bücher ·
  3. Hallo-Buch · 4. Dein eigenes Buch · 5. Fertig und Extras. Jeder Schritt beginnt mit leerem Bildschirm, Titel
  «Schritt x von 5» und kurzer Erklärung, was jetzt entsteht und wozu. Nach Hallo-Buch und eigenem Buch öffnet sich
  der passende Ordner. Python kommt jetzt vor dem Ort.
- Ort: «Enter oder j = Vorschlag übernehmen · anderer Pfad = eintippen · n = hier lassen».
- **Eigenes Buch:** gefragt werden nur Titel, Untertitel, Autor und Format; Website, Adresse, Jahr, zweite Ausgabe
  später in `<Buch>-variablen.md` (Hinweis dazu). Alle Fragen wie bisher: `sh setup/setup.sh --alle`.
- Hallo-Buch und eigenes Buch bauen im Ablauf ruhig (Meldungen nur bei einem Fehler); keine Befehlslisten mehr
  zwischendurch, sondern eine Schlussseite mit Ordnerbild und den wichtigsten Befehlen.
- Ghostscript ist ein Extra in Schritt 5 (Vorgabe nein), wie GitHub. Einrichte-Skripte: `--technik`, `--extras`,
  ohne Angabe der ganze Ablauf.

## 2.44.0 (Oktober 2026)
- **Startknopf** `start.bat` (Windows), `start.command` (Mac, Doppelklick) und `sh start.sh` (Linux, Mac): schlägt einen
  festen Ort vor (`Buchprojekte` im Benutzerordner, nicht Downloads, nicht in einer Cloud) und kopiert pureSATZ dorthin
  (Ordnername stimmt, auch aus `pureSATZ-main`). Ist dort schon ein pureSATZ, bleibt der alte als `pureSATZ-alt-<Version>`.
  Windows: auf Wunsch Verknüpfung «Buchprojekte» auf dem Desktop. Danach geht es mit dem Einrichten weiter.
  Mit git geholt oder schon in `Buchprojekte`: kein Kopieren. Aus dem ZIP heraus gestartet: klarer Hinweis «auspacken».
- **Geführte Kette:** Einrichten → «Hallo-Buch jetzt ansehen? (j)» → «Jetzt dein eigenes Buch anlegen? (j)» → der
  Buchordner öffnet sich. GitHub kommt in den Einrichte-Skripten erst am Schluss (freiwillig, Vorgabe n).
- **Windows:** Nach der Installation von Python, git oder gh liest `win-einrichten.bat` das PATH neu ein und macht
  gleich weiter. Reicht das nicht, startet es sich einmal über den Explorer in einem neuen Fenster neu, sonst schliesst
  sich das Fenster mit klarer Anleitung. Überall cmd statt PowerShell.
- **«Terminal hier»** (Windows `.bat`, Mac `.command`) in jedem neuen Buchordner und in `Buchprojekte`: Doppelklick
  öffnet das Befehlsfenster genau dort.
- `setup` sagt am Schluss klar: «Ab jetzt arbeitest du in diesem Ordner, pureSATZ ist die Werkstatt», und zeigt den
  Weg zu GitHub für später. Hilfe «Start», readme.txt, README.md, INSTALLATION.md und Webseite mit Ordnerbild.

## 2.43.4 (Oktober 2026)
- Hilfe: Beispiel Gegenlesen jetzt mit Thomas statt Andrea (nur Text).

## 2.43.3 (Oktober 2026)
- Hilfe «Start» neu gegliedert: 1. Erstes PDF · 2. Computer einrichten · 3. Dein Buch bauen (neu mit «Stand
  festhalten») · 4. **Gestalten: Ich will …** (neue Seite, Abstand, unten, Schluss, Zitat, Dank, Foto, QR …) ·
  5. Wenn etwas klemmt (neu: Änderung weg, Abstand wirkt nicht, Farben) · 6. Fahrplan. «Hallo-PDF» steckt in Punkt 1.
- Hilfe: `<br/>` in einem Code-Beispiel bleibt als Text sichtbar (war ein Zeilenumbruch).

## 2.43.2 (Oktober 2026)
- Fahrplan: zwei Probedrucke eingeplant (der zweite ca. 10 Tage nach Erhalt des ersten), 18 Kacheln.
  Zeitangaben auch in Tagen möglich: `{⏱ ca. 10 Tage · fertig −45 Tage}`.

## 2.43.1 (Oktober 2026)
- Hilfe: Der Fahrplan steht neu unter «Start» als Punkt 6 «Fahrplan: vom Manuskript zum fertigen Buch»
  (in START.md statt HILFE.md) – vom ersten PDF bis zum fertigen Buch an einem Ort.

## 2.43.0 (Oktober 2026)
- Hilfe, Fahrplan: 16 Kacheln (neu: Ort reservieren, Gäste und Moderation, Newsletter 1 und 2, Geschenke,
  Erinnerung an die Angemeldeten, Danach mit Dank-Mail) und ein Hinweis auf Puffer für einen zweiten Probedruck.
- Jede Kachel zeigt die ungefähre Dauer; mit einem Zieldatum (freiwillig, merkt sich der Browser) zusätzlich
  «bis spätestens …». In HILFE.md am Ende eines Listenpunkts: `{⏱ 3–6 Wochen · fertig −8}` (Wochen vor dem Ziel).

## 2.42.0 (Oktober 2026)
- Hilfe: neuer Abschnitt «Fahrplan: vom Manuskript zum fertigen Buch» – zehn Kacheln zum Abhaken (vom menschlichen
  Lektorat bis nach der Vernissage), mit Knopf «drucken» (druckt nur den Fahrplan).
- hilfe.py: In HILFE.md macht `::: kacheln` … `:::` aus einer Liste Kacheln; `[ ]` wird ein Häkchen (merkt sich der Browser).

## 2.41.2 (Oktober 2026)
- Hilfe: neuer Abschnitt «Tipps aus der Praxis» (Alltag, Editor, Gestalten, Probedruck und Farben).

## 2.41.1 (Oktober 2026)
- `00-UEBERSICHT.txt`: Nach `schnell`, `nur-pdf` usw. bleibt der Stand der Druckdateien («FINAL» bzw. «ENTWURF»)
  wieder stehen. Mit eingetragener Druckdatei stand fälschlich «Druckdateien: noch nicht gebaut».

## 2.41.0 (Oktober 2026)
- Am Ende jedes Baus: Liste der neuen PDFs **und E-Books**, darunter der Öffnen-Befehl des Systems:
  Linux `xdg-open`, Mac `open`, Windows `start ""` (öffnet mit dem Standardprogramm, E-Books z. B. mit Calibre).
- `linux-einrichten.sh`: Frage zu xreader entfernt (eine schon eingetragene Funktion in `~/.bashrc` bleibt).

## 2.40.0 (Oktober 2026)
- `{farbmodus}: cmyk`: Ghostscript läuft nur noch bei `final` und `komplett`. Im Entwurf (`sh build.sh`,
  `nur-druck` ohne final) bleiben die Druckdateien RGB – der Bau ist wieder so schnell wie vorher (Hinweis im Ablauf).
- Ghostscript fehlt: Hinweis mit dem passenden Befehl für Linux, Mac oder Windows. Unter Windows wird Ghostscript
  auch ohne PATH gefunden (`C:\Program Files\gs\…\bin\gswin64c.exe`).
- Einrichte-Skripte (`pc-einrichten/`): fragen, ob Ghostscript installiert werden soll (Linux apt, Mac brew oder
  MacPorts, Windows winget). INSTALLATION.md und HILFE.md ergänzt.

## 2.39.1 (Oktober 2026)
- E-Book: Teil-Titel zentriert (Apple Books setzte `h1` linksbündig); `---` / `@UMBRUCH` gibt jetzt auch im E-Book
  eine neue Seite.

## 2.39.0 (Oktober 2026)
- Neu in der Plattform-Datei: `{farbmodus}: rgb | cmyk`. Mit `cmyk` werden Buchblock und Umschlag (PDF) nach dem Bau
  mit Ghostscript nach CMYK umgewandelt (tredition verlangt CMYK). Ohne Ghostscript: Hinweis, Dateien bleiben RGB.
  Vorlage tredition: `{farbmodus}: cmyk`.

## 2.38.0 (Oktober 2026)
- Neu `{inhalt-dichte}` (# LAYOUT, Standard 1): Zeilenabstand im Inhaltsverzeichnis, z. B. 0.92 = etwas enger,
  damit es auf eine Seite weniger passt.
- Korrektur-PDF und Gegenlesen: Kopfzeile und Zeilennummern in Poppins (eingebettet) statt Helvetica –
  keine Schriftwarnung mehr.

## 2.37.0 (Oktober 2026)
- Personen: Steht ein Begriff im Kapiteltitel, kommt das ganze Kapitel dazu (Leseprobe-Seiten und Gegenlesen).
  Neu `+ uz: 59` / `+ normal: 41` unter einer Person in `personen-seiten.txt` = Seiten von Hand dazu (bleibt stehen).
  Die Kopfzeile «Teil · Kapitel» zählt nicht mehr als Fundstelle.

## 2.36.0 (Oktober 2026)
- Impressum: zwei freie Zeilen `{impressum-satz1}` und `{impressum-satz2}` direkt unter der Herstellung, in allen
  Ausgaben. Vorlage: `{impressum-satz1}: Gesetzt mit pureSATZ · github.com/tgsteiger/pureSATZ`.

## 2.35.3 (Oktober 2026)
- Gegenlesen: Die Stellen der Person sind links mit rotem ▶ und roter Zeilennummer markiert
  (`fassungen.korrektur(…, markiert=…)`; das normale Korrektur-PDF bleibt unverändert).

## 2.35.2 (Oktober 2026)
- Gegenlesen: `check_Name_Gegenlesen.pdf` im Format des Korrektur-PDFs (A4, Zeilennummern, Notizlinien) – für
  Rückmeldungen wie «S. 41, Z. 7». Kopfzeile: «Seitenzahl unten auf der Buchseite verwenden».

## 2.35.1 (Oktober 2026)
- Einheitlich `#` Titel · `>` Erklärung · `$` Befehl: `00-UEBERSICHT.txt` (neu mit Abschnitt GEGENLESEN, fehlende
  Dateien mit dem Befehl in eigener Zeile), `personen-seiten.txt` (Abschnitt «KEINE PERSONEN») und die Hinweise im
  Terminal (Stände, Personen, Update, «Neue PDFs»).

## 2.35.0 (Oktober 2026)
- **Personen gegenlesen:** `sh build.sh personen` sucht in den fertigen Lese-PDFs nach Personen (Vornamen, Rollen,
  Stichwörter) und schreibt `personen-seiten.txt` mit Seite, Zeile und Kapitel. Die Datei ist zugleich Eingabe:
  `Andrea | Medizinfrau` = eine Person, `--- Wort` = nie mehr vorschlagen. `sh build.sh personen Andrea` macht
  `check_Andrea_Gegenlesen.pdf` (und `-uz`) mit genau diesen Seiten – ohne neu zu bauen. Neues Modul `motor/personen.py`.

## 2.34.0 (Oktober 2026)
- Leseprobe: Seiten gehen auch in `{leseprobe}` (`17,18-22, 74, 88-92`; eine Zahl allein = Anzahl Kapitel).
  Neu `sh build.sh leseprobe [normal|uz] 18,20,23`: einmalig diese Seiten, ohne die Variablen zu ändern.
- Änderungs-PDF: Listenpunkte einzeln mit •, eingerückt und unter einer gemeinsamen Marke; **fett** bleibt fett
  bei neuen und gestrichenen Absätzen. Fehlt eine Datei in einem Stand (z. B. Umschlag), wird sie nicht verglichen.

## 2.33.1 (Oktober 2026)
- Stand nachträglich: `sh build.sh stand "Probedruck 1" 23.10.2026 15:00` nimmt die neueste Fassung bis zu diesem
  Zeitpunkt aus `md-history/` (Buch, Variablen, Umschlag, Stichwörter, Geschichten). Auch nur Datum oder nur Uhrzeit.

## 2.33.0 (Oktober 2026)
- **Was hat sich geändert?** Neu `sh build.sh stand "Name"` (Stand festhalten in `staende/`, ohne Name: Liste) und
  `sh build.sh aenderungen ["Name" ["Name2"]]`: `…_Aenderungen.pdf` mit allen geänderten, neuen und gestrichenen
  Absätzen nach Teil und Kapitel (Wörter grün/rot), Geschichten an ihrer Stelle, dazu geänderte Variablen,
  Umschlag-Werte und Stichwörter. Neues Modul `motor/staende.py`.
- `staende/` ist vor `sh cleanup.sh` geschützt; Hilfe, Spickzettel, readme4ki und Webseite ergänzt.

## 2.32.1 (Oktober 2026)
- Am Ende jedes Baus: Liste der neu erstellten PDFs (relativ zum Buchordner), zum Kopieren hinter `xreader `.
- `linux-einrichten.sh`: erkennt eine schon vorhandene xreader-Funktion oder einen alias in `~/.bashrc`
  (auch von Hand eingetragen) und trägt nichts doppelt ein.

## 2.32.0 (Oktober 2026)
- Impressum: `{auflage}` (z. B. «1. Auflage 2026») steht jetzt über der ISBN. Leer oder nicht vorhanden = Zeile fällt weg.
  Eigener Wert je Fassung mit `{auflage-normal}` / `{auflage-uz}`.
- `pc-einrichten/linux-einrichten.sh`: fragt, ob `xreader datei.pdf` im Hintergrund starten soll (Terminal bleibt frei).
  Trägt dafür einmalig eine kleine Funktion in `~/.bashrc` ein; mehrfaches Ausführen schadet nicht.

## 2.31.2 (Oktober 2026)
- Teil ohne Nummer (`# |Anhang|Zeitstrahl, Glossar, Klangportrait`): Inhaltsverzeichnis, PDF-Lesezeichen und E-Book
  zeigen jetzt «Anhang: …» statt «· Anhang: …»; im E-Book keine leere Nummernzeile mehr. Hilfe ergänzt.

## 2.31.1 (Oktober 2026)
- Neu `test/vergleich.py`: zwei Bauten Seite für Seite vergleichen (Text und Pixel jeder PDF-Seite, E-Books Datei für
  Datei). Damit lässt sich nach jeder Motor-Änderung prüfen, dass ein Buch gleich bleibt.
- Im Code die Versionsvermerke («(2.24)», «pureSATZ 2.19» …) entfernt – die Geschichte steht hier im CHANGELOG.
  Keine Änderung am Ergebnis (Leben123 mit vergleich.py geprüft: alles gleich).

## 2.31.0 (Oktober 2026)
- **`@ZITAT-ZIER Satz`**: Zitat mit Verzierung oben und unten – dasselbe wie `> Satz`, als Paar zu `@ZITAT Satz`
  (schlicht). `-ZIER` weglassen = Verzierung weg. `> Satz` geht im Buchtext weiter.
- Hilfe: jede Befehlszeile mit **Schreibweise** (die ganze Zeile, wie sie im Buch steht) und **Wirkung**;
  `@KOPF` unter «Seite, Umbruch, Kopfzeile»; «Text hervorheben» von leicht bis stark (`~`, `@ZITAT`, `@ZITAT-ZIER`,
  `@UNTEN`, `@MOTTO`). Neue Tabelle: `>` im Buchtext = Zitat, in den Einstellungs-Dateien = Erklärung.
- `python3 motor/manuskript.py` zeigt die Befehle ebenso mit Schreibweise und Wirkung.
- Vorlage und Leben123: Zitate als `@ZITAT-ZIER`. Geprüft: alle PDFs, Umschläge und E-Books gleich wie vorher.

## 2.30.3 (Oktober 2026)
- Hilfe: Befehle nach Aufgabe gruppiert (Titelei · Seiten und Umbruch · Text hervorheben · Verzierung ·
  Bilder, Links, Tabellen · Verzeichnisse), dazu «Seite sieht nicht gut aus? – Lösungen». Befehle stehen wieder
  ohne Klammern da (`@TITEL` statt `{@TITEL}`). Gleichbedeutende alte Namen (@LOTUS …, @ANHANG) nicht mehr aufgeführt.

## 2.30.2 (Oktober 2026)
- Der Bau zeigt am Anfang und am Ende das gewählte Farbschema, z. B. «Farben: Farbschema 2: dunkler für den Druck».

## 2.30.1 (Oktober 2026)
- Vorlage: Farbschema 3 für eigene Farben (leer, zum Ausfüllen).

## 2.30.0 (Oktober 2026)
- **Farbschemas**: unter `## Farben` Abschnitte `### Farbschema 1: …`, `### Farbschema 2: …` usw.; `{farbschema}: 2`
  wählt eines für alle Ausgaben. Schema 1 ist die Grundlage, das gewählte ersetzt nur seine Werte, andere werden
  übergangen. Fehlt das gewählte, meldet der Bau es und nimmt Schema 1. Ohne `{farbschema}` bleibt alles wie bisher.
- Vorlage und Leben123: Schema 1 = bisherige Farben, Schema 2 = dunkler für den Druck (Text, Kopfzeile, Gold).
- Geprüft: Leben123 mit Schema 1 Seite für Seite und Pixel für Pixel gleich wie mit 2.29.0.

## 2.29.0 (Oktober 2026)
- **Ein Abschnitt pro Ausgabe in der Variablen-Datei**: `## Ausgabe: PDF`, `## Ausgabe: Druck normal`,
  `## Ausgabe: Druck unzensiert` (auch «Druck zweite Ausgabe»), `## Ausgabe: E-Book`, `## Ausgabe: E-Book unzensiert`.
  Darin kurze Namen: `{druck-datei}`, `{isbn}`, `{preis}`, `{impressum-herstellung}`, `{impressum-kontakt}`,
  `{impressum-logo}`. Ein Wert dort gilt nur für diese Ausgabe und ersetzt den gemeinsamen.
- **Impressum automatisch**: Bleibt `## @IMPRESSUM` leer, setzt der Motor je Ausgabe © {jahr} {autor} · {website} ·
  {impressum-herstellung} · {impressum-rechte} · {impressum-kontakt} · ISBN {isbn} ein; leere Zeilen fallen weg.
- **E-Book je Fassung abschaltbar**: `{erstellen}: nein` unter `## Ausgabe: E-Book unzensiert`; alte E-Book-Dateien
  dieser Fassung werden entfernt, die Übersicht sagt «E-Book: keines».
- **Plattform-Dateien nur noch Technik**: oben `{neu-berechnen}` und `{berechnet-fuer-seiten}`, zuunterst
  `## Coverrechner (Rohdaten)` (wird nicht gelesen). `final` warnt, wenn der Buchblock eine andere Seitenzahl hat,
  und erinnert bei `{neu-berechnen}: ja`. `{format}` nur noch, wenn das Druckformat abweicht.
- `{format}` nimmt auch ein eigenes Mass in mm (`150 x 215`).
- `@SEITENMITTE` zentriert auch eine Seite, nach der ein Verzeichnis (z. B. Stichworte) beginnt.
- Leseprobe: auf der Schlussseite steht die ISBN der Druckausgabe (bisher «ISBN folgt», wenn sie in der
  Plattform-Datei stand); ohne ISBN fällt die Zeile weg.
- shop-angaben.txt: ISBN und Preis aus den Ausgaben.
- In allen Einstellungs-Dateien: zuerst die Werte, darunter die Erklärungen `> {name}: …`.
- Vorlage: Variablen mit Ausgabe-Abschnitten, Muster in vorlage/druck/ nur Technik (Impressum-Hinweise unter
  `## Notizen`), `tredition-ebook.md` entfällt. setup.sh trägt die gewählte Bindung in die Plattform-Datei ein.
- Hilfe, README und readme4ki.txt neu geschrieben; neuer Abschnitt «Ein neues Buch anlegen».
- Geprüft: Leben123 umgestellt – alle Dateien der normalen Fassung Seite für Seite und Pixel für Pixel gleich wie mit
  2.28.0; Unzensiert gleich bis auf die neue Seite «Was kommt danach?» und ohne E-Book. Alte Schreibweise baut gleich.

## 2.28.0 (Oktober 2026)
- **Eine Plattform-Datei pro Ausgabe, auch fürs E-Book**: neue Variable `{ebook}` (z. B. `tredition-ebook` →
  `druck/tredition-ebook.md`). Ihre Werte gelten nur im E-Book und ersetzen die gleichnamigen der Variablen-Datei –
  genau wie `{druck-normal}` / `{druck-uz}` fürs gedruckte Buch. `sh build.sh pruefen` meldet eine fehlende Datei.
- **Impressum gehört zur Plattform**: `{impressum-herstellung}`, `{impressum-logo}` (und ein eigener
  `{impressum-kontakt}`) stehen in der Plattform-Datei, kurze Namen ohne Endungen; gemeinsame Zeilen
  (`{impressum-rechte}`, `{impressum-kontakt}`) in der Variablen-Datei. Die Zuordnung «welche Ausgabe → welche
  Plattform» steht in der Variablen-Datei unter «Ausgaben – wer macht was».
- Muster in vorlage/druck/ wieder mit den Impressum-Zeilen ihrer Plattform; neues Muster `tredition-ebook.md`.
  Ohne Plattform-Datei gelten weiterhin `{impressum-herstellung-druck}` usw. aus der Variablen-Datei (Vorgabe epubli).
- Leben123: Normal gedruckt bei tredition, Unzensiert als Privatdruck bei epubli, E-Book bei tredition.

## 2.27.0 (Oktober 2026)
- **Eine Schreibweise für alle Einstellungs-Dateien** (Variablen, Druckdateien, Umschlag, Kopf der Geschichten, Fotos):
  `# / ##` Gliederung · `> …` Erklärung · `{name}: wert` setzt eine Variable · `feld: text` Feld des Umschlags,
  eines Fotos oder einer Geschichte. Kein `- ` mehr davor (nur echte Listen behalten es). Ältere Dateien mit
  `- name: wert` und erklärenden Sätzen ohne `>` gehen weiterhin.
- Vorlage, Word-Import (Fotos), neue Geschichten (`sh neu.sh`), Hilfe und readme4ki.txt auf die neue Schreibweise.
  hilfe.html liest Variablen mit und ohne `- `; Erklärungen mit `>` erscheinen dort als Text.
- Geprüft: Leben123 umgestellt (Variablen, Umschlag, Druckdateien, 12 Fotos) – alle PDFs, Umschläge und E-Books
  Seite für Seite und Pixel für Pixel gleich wie mit 2.26.0.

## 2.26.0 (Oktober 2026)
- **`{name}` auch dort, wo der Wert steht**: in Variablen- und Druckdateien darf (und soll) der Name in Klammern stehen:
  `- {impressum-kontakt}: …`. Die Suche nach `{impressum-kontakt}` findet so den Wert und die Stelle im Buch.
  `- name: wert` ohne Klammern geht weiterhin. Vorlage umgestellt; hilfe.html zeigt die Namen mit Klammern.
- **Der genauere Name gewinnt**: `{name-ebook}` / `{name-druck}` / `{name-bildschirm}` haben Vorrang vor `{name}`.
  Ein Wert in der Druckdatei schlägt auch `{name-druck}` der Variablen-Datei.
- **Regel: Texte in die Variablen-Datei, Technik in die Druckdatei.** Das Impressum steht vollständig in der
  Variablen-Datei (`impressum-herstellung-druck`, `-ebook`, `impressum-rechte`, `impressum-kontakt`,
  `impressum-logo-druck`); so bekommt auch das E-Book die Zeilen der Druckerei (z. B. tredition). Die Muster in
  vorlage/druck/ haben keinen Impressum-Abschnitt mehr (nur einen Hinweis, z. B. für den Privatdruck).
- Vorlage: Impressum wie Leben123 (©, Website, Herstellung, Rechte, Kontakt, ISBN); `verlag` entfällt (Adresse steht
  in `impressum-rechte`).
- **`plattform: tredition` und `kdp`**: verhalten sich wie `bod` (Strichcode-Feld rechts, keine epubli-Füllseite).
- **cleanup.sh** räumt zusätzlich `.backup`-Dateien auf, und mit `sh cleanup.sh ausgaben` auch alte Ausgabeordner,
  die zu keiner Fassung mehr gehören (z. B. `ausgabe-normal epubli`).

## 2.25.0 (Oktober 2026)
- **Markdown für Zeilenumbruch und neue Seite**:
  - `\` am Zeilenende = Zeilenumbruch im Absatz (wie `<br/>`); die nächste Zeile gehört zum selben Absatz.
    Gilt im Buch, in Blöcken und in der Umschlag-Datei. `<br/>` geht weiterhin (z. B. in Variablen).
  - Eine Zeile `---` = neue Seite (wie `@UMBRUCH`). Davor eine Leerzeile, sonst macht der Editor aus der Zeile
    darüber eine Überschrift.
- **Hilfe: die Regel der vier Formen** oben unter «Schreiben»: Markdown für alles, was Markdown kann; `@BEFEHL` für
  eine Zeile mit einer Wirkung; `## @…` / `#### @…` für Titelei und Elemente mit Angaben; `::: … :::` für
  Textbereiche mit Anfang und Ende. Vorlage und readme4ki.txt angepasst.
- Geprüft: Leben123 umgestellt (18 × `<br/>` → `\`, 4 × `@UMBRUCH` → `---`); alle PDFs, Umschläge und E-Books
  Seite für Seite und Pixel für Pixel gleich wie mit 2.24.2.

## 2.24.2 (Oktober 2026)
- **Widmung im Druck im unteren Drittel**: auf ihrer eigenen Seite (rechts) etwas kleiner (9 pt) und mittig im
  unteren Drittel statt in der Seitenmitte.

## 2.24.1 (Oktober 2026)
- **Logo im Impressum kleiner und näher beim Text**: Höhe 1,5 × Schriftgrösse des Impressums, zwei Zeilenabstände
  über dem ersten Absatz (statt 34 mm breit oben auf der Seite).

## 2.24.0 (Oktober 2026)
- **Titelei ohne `:::`-Blöcke**: `## @TITEL`, `## @IMPRESSUM`, `## @HINWEIS`, `## @WIDMUNG` stehen als eigene Abschnitte.
  - `@TITEL`: weitere Zeilen unter Titel und Untertitel werden mit « · » an den Untertitel gehängt
    (Vorlage: `{titel-zusatz}`, `titel-zusatz-uz` = Name der zweiten Ausgabe). PDF und E-Book.
  - **`## @HINWEIS`** (neu): direkt nach `@IMPRESSUM` oder `@WIDMUNG`; steht unten im Impressum, mit Abstand.
  - `## @WIDMUNG` als eigene Überschrift (bisher `### @WIDMUNG`, geht weiterhin).
- **Druck: Impressum und Widmung getrennt**: Seite 2 links = Impressum unten, Seite 3 rechts = Widmung allein,
  senkrecht mittig. Danach Kernsatz und Inhalt; das Vorwort beginnt so auf einer rechten Seite. Der Buchblock wird
  um eine Seite länger (oft fällt dafür eine Füllseite weg).
- **Logo im Impressum**: neue Variable `impressum-logo` (Druckdatei oder Variablen-Datei, PNG aus bilder/), oben links,
  34 mm breit (ab 2.24.1: über dem Text, 1,5 × Schrifthöhe). Leer = kein Logo. `sh build.sh pruefen` meldet ein fehlendes Bild.
- **Variablen je Medium**: gibt es `name-druck`, `name-ebook` oder `name-bildschirm`, nimmt `{name}` den Wert des
  Mediums (z. B. `impressum-herstellung-druck`). So braucht das Impressum keine `::: nur-buch`-Blöcke mehr.
  Neu in der Vorlage: `impressum-rechte` (Urheberrecht).
- **Foto ohne `:::`**: `#### @FOTO Titel`, darunter `- datei: …`, `- text: …` usw.; die erste Leerzeile beendet
  das Foto. `#### @FOTO-UZ` = nur zweite Ausgabe. Steht so in der Gliederung des Editors. Die alte Form
  `::: foto` … `:::` geht weiterhin. Vorlage, Import (Word/LibreOffice) und Hilfe auf die neue Form umgestellt.
- **Lese-PDF**: Impressum beginnt höher (25 statt 52 mm), damit ein längeres Impressum auf die Titelseite passt
  (vorher rutschte der letzte Absatz allein auf eine eigene Seite).
- **Umschlag-Datei im gleichen Aufbau wie die Druckdateien**: `## Vorderseite` / `## Buchrücken` / `## Rückseite`,
  Werte `- name: text`, Erklärungen `> …`. Neu: Endung am Namen statt `:::`-Block – `fuss-druck`, `fuss-bildschirm`,
  `text-ebook`, `auszug-uz` … gilt nur dort. Die alte Form (`# Vorderseite`, `::: nur-druck`) geht weiterhin.
- **Druckdateien**: Erklärungen mit `> ` statt `####` (ruhiger im Editor, der Motor übergeht beides).
  Muster in vorlage/druck/ mit Feld `impressum-logo`; tredition-Muster mit dem Impressumstext von tredition.
- Geprüft: Selbsttest; Leben123 Seite für Seite mit 2.23.0 verglichen – Unterschied nur in der Titelei
  (eine Seite weniger im Lese-PDF, weil das Impressum nicht mehr überläuft); `::: foto` und `#### @FOTO`
  ergeben Pixel für Pixel dasselbe PDF.

## 2.23.0 (Oktober 2026)
- **Rückseite im E-Book**: neue Variable `ebook-rueckseite` (Standard `bild`). Letzte Seite des E-Books ist die
  Rückseite des Covers als Bild – ohne Strichcode; Slogan, Klappentext, Zitate und Fuss stehen als Beschreibung (alt)
  für Vorleseprogramme dabei. `text` = dieselben Texte als Seite «Über dieses Buch», `nein` = wie bisher.
  Gilt für EPUB 3, EPUB 2 und die Leseprobe. EPUBCheck 5.1 und 4.2.6: 0 Fehler in allen drei Varianten.

## 2.22.0 (Oktober 2026)
- **Versatz im Buchblock**: `versatz-vertikal` und `versatz-horizontal` (mm) in der Druckdatei verschieben den ganzen
  Seiteninhalt – für die Korrektur nach dem Probeexemplar (vertikal + = nach oben, horizontal + = nach aussen, je nach
  linker/rechter Seite). Nur der Buchblock; Warnung, wenn der Versatz die Reserve des Beschnitts übersteigt.
  Leer/0 = Buchblock Seite für Seite unverändert. Alle Druck-Muster haben die zwei Felder.

## 2.21.3 (Oktober 2026)
- **EPUB 2 mit Angaben zur Barrierefreiheit**: schema.org-Metadaten (accessMode, accessibilityFeature, -Hazard,
  -Summary, accessModeSufficient) bleiben im EPUB 2 erhalten, als `<meta name="…" content="…"/>` – Ace by DAISY
  meldete sie als fehlend. EPUBCheck 4.2.6 und 5.1: weiterhin 0 Fehler.

## 2.21.2 (Oktober 2026)
- **Impressum je Druckerei**: `{impressum-herstellung}` und `{impressum-kontakt}` im Impressum (Vorlage); Werte in der
  Variablen-Datei (Vorgabe epubli) und in jeder Druckdatei (Abschnitt «Impressum»). Leer = Zeile fällt weg.
  Druckdateien erlauben eigene `impressum-…`-Namen. Muster: epubli mit echtem Text, BoD und tredition mit DEMO-Text.

## 2.21.1 (Oktober 2026)
- **Nur eingebettete Schriften im PDF**: Seiten, Tabellen, Aufzählungszeichen und QR-Codes starteten intern mit
  Helvetica bzw. Times-Roman (nicht eingebettet) – Druckereien wie tredition melden das. Jetzt überall die Buchschrift;
  einzige sichtbare Änderung: die Aufzählungspunkte sind nun in Lora statt Helvetica.
- **Prüfung bei jedem Bau**: Enthält ein PDF eine nicht eingebettete Schrift, erscheint eine WARNUNG mit Datei und Seiten.
- Strichcode aus der ISBN (BoD) ebenfalls mit eingebetteter Schrift.
- Druck-Muster (`vorlage/druck/`) übersichtlich: `##` Abschnitte, nur Werte, unter jedem Wert `#### default: … · optional: …`;
  neu `tredition-a5-hardcover.md` (Buchblock 15,8 x 22 cm).

## 2.21.0 (Oktober 2026)
- **Inhaltsverzeichnis als PDF**: `<datei>_Inhalt.pdf` – die Inhaltsseiten aus dem Lese-PDF (z. B. für XinXii),
  bei `sh build.sh`, `final`, `komplett` und `nur-pdf`.
- **Titelbild in mehreren Grössen**: `…_Cover-vorne_2000px.jpg`, `_1600px.jpg`, `_900px.jpg` (lange Seite) neben
  dem bisherigen `…_Cover-vorne.jpg` – für Shops mit Höchstgrössen. Beides in 00-UEBERSICHT.txt unter «E-Book».

## 2.20.1 (Oktober 2026)
- **`sh build.sh komplett`**: final + Leseprobe + Korrektur in einem Durchgang (Sicherung und Prüfung einmal,
  eine 00-UEBERSICHT.txt am Schluss) – für vor der Bestellung oder Veröffentlichung. `final` bleibt wie bisher.

## 2.20.0 (Oktober 2026)
- **E-Book zusätzlich als EPUB 2** («epub2-light», neues Modul `motor/epub2.py`): mit `ebook-epub2: ja` entsteht
  neben dem EPUB 3 auch `<datei>_EPUB2.epub` – für Shops und Prüfprogramme, die nur EPUB 2 annehmen (z. B. epubli).
  Gleicher Inhalt; content.opf 2.0, XHTML 1.1, Inhaltsverzeichnis über toc.ncx, ohne Barrierefreiheits-Angaben.
  EPUBCheck: 0 Fehler (Leben123 beide Fassungen und Leseprobe).
- Schriften im E-Book als `application/vnd.ms-opentype` statt `font/ttf` – keine CSS-007-Meldung mehr bei älteren Prüfprogrammen.
- 00-UEBERSICHT.txt zeigt das EPUB 2 unter «E-Book».

## 2.19.2 (Oktober 2026)
- **00-UEBERSICHT.txt** in jedem Ausgabeordner (auch `ausgabe-test/<datei>/`), bei jedem Bau neu: welche Datei
  wofür (Druckerei, E-Book, Lesen/Korrektur, Werbung, Selber drucken, Shop-Texte, weitere), oben FINAL oder ENTWURF,
  Art des Baus, Datum, Version und Druckdatei; bei jeder Datei Datum/Uhrzeit sowie Seiten und Masse bzw. Pixel.
  Fehlt etwas, steht der Befehl dazu. Alle Dateien entstehen wie bisher.
- **Hilfe neu gegliedert**: «Start» mit fünf Punkten (Erstes PDF in fünf Minuten, Computer einrichten, Hallo-PDF,
  Dein Buch bauen, Wenn etwas klemmt). Darunter Gruppen (gelbe Titel): Schreiben, Bauen, Drucken und veröffentlichen,
  **Andere Plattformen** (Druck bei KDP/Lulu, E-Book bei XinXii/tolino/KDP/BoD, Selber drucken/Copyshop),
  Sichern und mehrere Computer, Nachschlagen. In `HILFE.md` steuert «# Gruppe» die Gliederung.
- Hilfe ergänzt: alle Variablen der Vorlage auf einen Blick, `nur-ebook`, `sicherung`, neue Meldungen bei «Wenn etwas klemmt».
- Landingpage: Text in zwei Absätzen (Plattformen; Leseprobe, Korrektur, Booklet, Werbebilder), Hinweis auf 00-UEBERSICHT.txt.

## 2.19.1 (Oktober 2026)
- **Einfachere Ausgabeordner**: Ein normaler Bau legt die Druckdateien immer in `ausgabe-normal/` bzw. in den Ordner
  der zweiten Ausgabe – egal ob epubli, BoD oder eine andere Plattform. Die Ordner `BoD-<kurz>/` fallen weg.
- **Testlauf** `sh build.sh final druck=<datei>` baut nur Buchblock und Umschlag nach `ausgabe-test/<datei>/`
  (nicht zu GitHub, nicht in die Sicherung, `sh cleanup.sh ausgaben` löscht ihn mit).
- Hilfe: andere Plattformen (z. B. KDP) über eine kopierte Musterdatei mit Werten aus deren Coverrechner.
- Landingpage-Text: «druckfertiges Buch im gewünschten Format, mit Umschlag und E-Book».

## 2.19.0 (Oktober 2026)
- **Druckangaben in eigenen Dateien** (`druck/`): pro Fassung eine Datei mit allem, was nur den Druck betrifft
  (plattform, format, seite, bindung, projekt, ruecken-…, beschnitt-…, deckel-hardcover, papier, extra-seiten,
  isbn-buch, barcode-…). In der Variablen-Datei `druck-normal: epubli-a5-normal` / `druck-uz: …`. Die Werte gelten
  nur für Buchblock und Umschlag und haben dort Vorrang; Lese-PDF, E-Book, Leseprobe, Korrektur und Mockup bleiben
  beim Grundformat. Ohne `druck`-Zeile ändert sich nichts (Leben123 Seite für Seite gleich geprüft).
- **Testen ohne Umstellen**: `sh build.sh final druck=<datei>` (mit `normal` oder `uz`: nur diese Fassung).
  Der Bau zeigt «Druckangaben: druck/…md» und legt eine Kopie in den Ausgabeordner. `pruefen` meldet fehlende
  Druckdateien, unbekannte Namen und fehlende Barcode-Bilder.
- **Eigenes Seitenmass** `seite: 148 x 210` (mm): Ränder und Schrift vom nächstliegenden Format, Deckel = Seite +
  9 × 18 mm. Weicht das Druckformat vom Grundformat ab: Hinweis «Seitenzahlen im Druck anders als im Lese-PDF».
- **Barcode-Feld** auf der Rückseite: `barcode-position` (links, mitte, rechts), `barcode-groesse` (z. B. 40x20),
  `barcode-bild` (PNG aus bilder/, auf weissem Feld). Alles leer = wie bisher. Warnung, wenn Text ins Feld ragt.
- **Muster** in `vorlage/druck/`: epubli-a5, -taschenbuch, -sachbuch, -a4, -quadrat und bod-a5-hardcover
  (ungetestet). Neue Bücher bekommen sie in `druck/`.
- Meldungen nennen den Coverrechner der gewählten Plattform (epubli oder BoD); Umschlagmasse mit Nachkommastelle.
- Selbsttest: BoD-Druckdateien mit `druck=bod-a5-hardcover normal` (Buchblock 148 × 210 mm, Umschlag 250 mm hoch).

## 2.18.0 (Oktober 2026)
- **Cover-Bilder für E-Book-Shops**: Mit dem E-Book entstehen im Ausgabeordner `…_Cover-vorne.jpg` und
  `…_Cover-hinten.jpg`: Vorder- und Rückseite gerade, randlos, ohne Schatten (lange Seite 2560 Pixel, kurze
  mindestens 1600; bei A5 etwa 300 dpi). Passt für tolino media, neobooks, BoD und KDP (JPG, Hochformat,
  mind. 1600 Pixel breit). Anders als `…_Cover_Vorderseite.jpg` (Druck, mit Beschnitt) genau im Buchformat.
- **Umschlag im E-Book**: Texte aus `::: nur-ebook`; gibt es keine, die des Drucks (`::: nur-druck`). So steht auf
  Titelbild und Cover-Bildern z. B. «Erstausgabe 2027» statt «Stand 2027» (bisher wie im Bildschirm-PDF).
- Selbsttest prüft die beiden Cover-Bilder.

## 2.17.2 (Oktober 2026)
- **Windows**: Bilddateien unter Windows sofort schliessen. Die korrigierte build.py. Neue Hilfsfunktion _bild_laden() (mit bildgroesse()): Sie öffnet jedes Bild mit with, damit die Datei sofort wieder frei ist. Ist die Datei gerade gesperrt, wartet sie kurz 
-
## 2.17.1 (Oktober 2026)
- **Windows**: Meldungen zeigen jetzt Windows-Befehle (`.\build.bat final` statt `sh build.sh final`, ebenso
  setup, neu, update, sicherung, «py motor\…»). Neues Modul `motor/plattform.py`, in allen Skripten eingebunden.
- `neu.sh` / `neu.bat` ohne Titel zeigt unter der Übersicht, wie man eine Geschichte oder Tabelle anlegt.
- `readme.txt` und README beginnen mit «Zum Starten: hilfe.html → Start». Hinweis zum doppelten Ordner
  `pureSATZ-main` beim Entpacken unter Windows (START, Webseite).

## 2.17.0 (Oktober 2026)
- **Werbebilder (Mockup)**: Bei `sh build.sh final` und `nur-pdf final` entstehen aus dem Bildschirm-PDF jeder
  Ausgabe `…_Mockup.jpg` (Vorder- und Rückseite leicht gedreht, mit weichem Schatten, 1600 × 1600 Pixel) und
  `…_Vorderseite.jpg`. Jederzeit neu: `sh build.sh mockup`. Variable `mockup-hintergrund` (Farbverlauf oben, unten).
  Neues Modul `motor/mockup.py`.

## 2.16.2 (Oktober 2026)
- Hilfe: Aufräumen erklärt (was `sh cleanup.sh` löscht und was nie) und im Spickzettel; findet sich über die Suche
  mit «löschen», «entfernen», «delete», «alt», «aufräumen».
- Suche: mehrere Wörter – zuerst Abschnitte mit allen Wörtern, gibt es keinen, genügt eines. «ae/oe/ue» findet
  auch ä/ö/ü (z. B. «aufraeumen»).

## 2.16.1 (Oktober 2026)
- Hilfe: Fusszeile mit Links zu Webseite, GitHub, «Fehler melden» und E-Mail; neuer Abschnitt «pureSATZ im Netz
  (GitHub, Webseite)» unter «Nachschlagen» mit Webseite, GitHub, Download, Issues, Lizenz und Kontakt –
  findet sich auch über die Suche («github», «webseite», «download»).

## 2.16.0 (Oktober 2026)
- **Nummerierte Aufzählung**: Zeilen `1. …`, `2. …` werden eine Aufzählung mit bündigen Nummern in der
  Buchschrift. Der Motor zählt selbst (die erste Zahl ist der Start, Leerzeilen dazwischen unterbrechen nicht).
  Kurze Aufzählungen (bis 6 Punkte) werden nicht über zwei Seiten getrennt.
- **Unterpunkte**: `  - …` oder `  1. …` (2–4 Leerzeichen eingerückt), unter Listen und Aufzählungen.
- Auch in `::: zusammen`, im Kasten der zweiten Ausgabe und im E-Book (`<ol>`, `<ul>`).
- `3\. Mai` am Zeilenanfang = keine Aufzählung (gedruckt «3. Mai»); `pruefen` weist auf einzelne Zeilen wie
  «3. Mai war …» hin. Demo-Kapitel mit Beispiel.
- Bücher ohne `1.`-Zeilen bleiben gleich (geprüft mit Leben123).
- **Webseite** in `docs/` für GitHub Pages (tgsteiger.github.io/pureSATZ): Download, fünf Schritte je System,
  Bilder aus dem Hallo-Buch, Hilfe online. Erneuern: `python3 docs/landingpage.py`. Kontakt: puresatz@gsteiger.ch.

## 2.15.0 (Oktober 2026)
- **Fotos gleich gross** (Variablen, Abschnitt «Fotos», freiwillig): `foto-format: 3:2` schneidet alle Fotos auf
  dasselbe Seitenverhältnis zu (auch 4:3, 16:9, quadrat; pro Foto `ausschnitt: oben/unten/links/rechts`, Standard
  Mitte; Fotos mit `fluss` nicht), `foto-breite: 100` = einheitliche Breite in mm, `foto-anpassen: nein` = am
  Seitenende nie verkleinern. Zuschnitt im Zwischenspeicher `_bildcache/`, das Original bleibt. Auch im E-Book.
- **Prüfung**: Hinweis bei Fotos, die für ihre gedruckte Grösse zu wenig Pixel haben (unter etwa 200 dpi).
- **md-history-behalten: 200**: pro Datei nur die neuesten Stände in `md-history/` (leer = alle, wie bisher).
- Hilfe: neue Abschnitte «Bilder und Fotos» und «Sichern und zurückholen», in START.md der Punkt «Sichern».
  Unter «Nachschlagen» neu «Buchformate» (a5, taschenbuch, sachbuch, a4, quadrat: Seite, Textbreite, Schrift,
  nötige Pixel), direkt aus dem Motor, das Format des Buchs hervorgehoben.
  Demo-Kapitel mit einem Hochformat-Foto (`fotos/beispiel-hoch.jpg`), `fotos/readme.txt` ergänzt.
- Ohne die neuen Variablen bleibt alles wie bisher (geprüft mit Leben123).

## 2.14.1 (Oktober 2026)
- Demo-Kapitel jedes neuen Buchs (und das Hallo-Buch) zeigt eine kleine Tabelle: Abschnitt «Eine Tabelle» mit
  `@#muster`; `tabellen/muster.csv` heisst jetzt «Ein Buch entsteht». Bestehende Bücher bleiben unverändert.
- Kleine Tabellen (bis 12 Zeilen) werden nicht mehr über zwei Seiten getrennt, sondern rücken ganz auf die nächste.

## 2.14.0 (Oktober 2026)
- **Hallo-Buch**: `sh hallo.sh` (Windows: `hallo.bat` doppelklicken) im Ordner pureSATZ legt daneben ein Beispielbuch
  an (ohne Fragen, Werte aus `setup/hallo.txt`), baut es und öffnet das PDF. Gibt es es schon, wird es nur neu gebaut.
  Prüft vorher Python (3.10+) und sagt verständlich, was fehlt. Neu: `setup/hallo.py`.
- **START.md**: Checkliste für den Anfang (Terminal, Python, Computer einrichten, Hallo-Buch, selbst ändern,
  eigenes Buch) und «Wenn etwas nicht klappt». In der Hilfe ganz oben, mit Knopf **Start** neben Linux/Mac und
  Windows; Häkchen zum Anklicken, die der Browser sich merkt. Bücher neben pureSATZ zeigen sie auch.
- Hilfe: Gruppe «Schnellstart» heisst jetzt «Alltag»; Windows-Befehle für `pc-einrichten` und `python3 --version`.

## 2.13.0 (Oktober 2026)
- **Hilfe als Webseite**: `hilfe.html` im Buchordner, eine Datei, ohne Internet. Suche (Taste `/`, Treffer
  markiert, Umlaute egal), Schalter Linux/Mac ↔ Windows für alle Befehle, Kopier-Knopf, hell/dunkel.
  Inhalt: eigene Notizen aus `meine-hilfe.md` (freiwillig, ganz oben), `motor/HILFE.md`, alle Befehle und
  Blöcke, die Variablen des Buchs mit ihren Werten. `sh build.sh hilfe` erzeugt und öffnet sie; bei jeder
  Sicherung wird sie still neu erzeugt. Im Ordner pureSATZ: `python3 motor/hilfe.py`. Neues Modul `motor/hilfe.py`.
- `motor/HILFE.md` ist die eine Anleitung (früher `vorlage/README.md`); das README im Buch ist nur noch ein Hinweis.
- **bildschirm-dunkler: ja** (freiwillig): Bildschirm-PDF mit etwas dunklerer Akzent- und Leisefarbe, damit es
  auch schwarz-weiss gedruckt gut lesbar ist. Druck-PDF und E-Book bleiben gleich.
- `hilfe.html` kommt in die `.gitignore` der Bücher (automatisch beim nächsten Bau).

## 2.12.0 (Oktober 2026)
- **Tabellen** aus `tabellen/*.csv` (Zeile 1 Bezeichnung, Zeile 2 Spaltenüberschriften, dann Werte, optional
  «Quelle: …»; Trenner `;` oder `,`). Im Buch eine Zeile `@#name` (auch `@# name`, `@#name quer`, `@#name hoch`).
  Stil wie das Buch, Zahlen rechtsbündig, Kopfzeile wiederholt sich. Zu breit: umbrechen → kleiner (bis 7.5 pt) →
  quer auf eigener Seite (90° gedreht). E-Book: HTML-Tabelle, seitlich verschiebbar. `sh neu.sh tabelle "Titel"`.
  Prüfung: fehlende Tabelle (mit Vorschlag), Zeilen mit zu vielen Werten. Neues Modul `motor/tabellen.py`.
- **Leseprobe nach Seiten**: `leseprobe-seiten: 14,16,17-20,22` (gedruckte Seitenzahlen; `leseprobe-seiten-uz`
  für die zweite Ausgabe). Ohne Seiten gilt `leseprobe:` (Kapitel) wie bisher; beides leer = die 4 Seiten nach
  dem Inhaltsverzeichnis. Die E-Book-Leseprobe nimmt die Kapitel dieser Seiten.
- Bücher ohne `@#` und mit `leseprobe:` bleiben gleich (geprüft mit Leben123).

## 2.11.0 (Oktober 2026)
- **Geschichten sammeln**: Jede Geschichte kann eine eigene Datei in `geschichten/` sein; im Buch bindet eine
  eigene Zeile `@@name` sie ein (auch in `::: nur-…`-Blöcken). Kopf freiwillig: `stand` (idee · entwurf ·
  ueberarbeiten · fertig, nur für die Übersicht), `stichworte` (ins Stichwortverzeichnis), `quelle`.
- `sh neu.sh "Titel"` / `neu.bat` legt eine Geschichte an, `sh neu.sh` zeigt die Übersicht (`motor/geschichten.py`).
- `sh build.sh geschichten` = Sammel-PDF aller Geschichten (`…_Geschichten.pdf`, Stand im Titel); mit `uz` auch unzensiert.
- Übersicht bei jedem Bau: `geschichten-uebersicht.html` (Fortschritt, sortierbare Tabelle, Filter, Kanban) und
  `geschichten/UEBERSICHT.md`; beide in `.gitignore`.
- Prüfung: `@@` ohne Datei (mit Vorschlag), nicht oder doppelt eingebundene Geschichten; Fehlermeldungen nennen
  die Datei der Geschichte. Offene Stellen, md-history und Stichwort-Vorschläge berücksichtigen die Geschichten.
- Ältere Bücher bekommen `neu.sh`, `neu.bat` und die `.gitignore`-Einträge beim ersten Bau automatisch.
- Ohne Ordner `geschichten/` und ohne `@@` bleibt alles wie bisher (geprüft: PDFs von Leben123 Seite für Seite gleich).

## 2.10.1 (Oktober 2026)
- **Schreibweise pureSATZ** – wie das Vorbild pureRACE (Zeitmess-Software von 1994). Repository
  `tgsteiger/pureSATZ`, Ordner `pureSATZ`; `sh update.sh lokal` sucht `../pureSATZ`. Motor sonst unverändert.

## 2.10.0 (Oktober 2026)
- **Neuer Name: pureSATZ** (vorher «Motor Leeres Buch»). Repository und Ordner heissen `pureSATZ` / `pureSATZ`;
  in den PDF-Eigenschaften steht «pureSATZ <Version>». Die Vorlage für ein neues Buch liegt weiter in `vorlage/`.
- Kopfzeile: Standard ist jetzt `ohne-autor` («Teil · Kapitel»). Mit `kopfzeile: autor` wieder mit Autor.
- `update.sh`: holt den Motor von GitHub (`tgsteiger/pureSATZ`). Neu `sh update.sh lokal` = aus dem Ordner
  `../pureSATZ` neben dem Buch, ohne GitHub. Eigene Quelle: Umgebungsvariable `PURESATZ_QUELLE`
  (GitHub-Adresse oder Ordner).

## 2.9.4 (Oktober 2026)
- **Kopfzeile wählbar** mit der Variable `kopfzeile` (Abschnitt «Weiteres»): `autor` = «Autor · Teil · Kapitel»,
  `ohne-autor` = «Teil · Kapitel», `wechselnd` = links der Teil, rechts das Kapitel
  (klassisch, gut bei längeren Kapiteln).
- Tipp: Titel je Fassung über eine Variable, z. B. `# {zeitstrahl-titel}` vor den Blöcken `::: zeitstrahl-normal` /
  `::: zeitstrahl-uz` mit `zeitstrahl-titel-normal` und `zeitstrahl-titel-uz` (Werte nicht leer lassen).

## 2.9.3 (Oktober 2026)
- **Rückseite für epubli**: epubli setzt den ISBN-Strichcode unten links auf den Umschlag. Fusszeilen stehen
  darum im Druck rechtsbündig unten rechts, der Lotus in der Seitenmitte (sichtbare Unterkante
  mittig zwischen den Fusszeilen, berechnet aus Schrift und Bild, leerer Bildrand wird herausgerechnet); links unten bleiben ca. 60 x 35 mm frei. Warnung, wenn
  der Rückseitentext bis in diesen Bereich reicht. BoD (eigener Strichcode rechts) unverändert.

## 2.9.2 (Oktober 2026)
- **Keine Transparenzen mehr im Umschlag**: Der Stempel (z. B. «UNZENSIERT») wird deckend gezeichnet, die Farbe
  ist auf dem Papierton vorgemischt. Sieht gleich aus, epubli meldet keine Transparenz mehr. Bilder im Buchblock
  waren schon vorher ohne Transparenz (`_druckbilder/`).

## 2.9.1 (Oktober 2026)
- Leeres Buch aufgeräumt: `setup/` (setup.sh, setup.bat, setup.py), `import/` (import-text.*),
  `pc-einrichten/` (linux-, mac-, win-einrichten). Aufrufe im Ordner Leeres-Buch:
  `sh setup/setup.sh`, `sh setup/setup.sh motor ../Buch`, `sh import/import-text.sh …`, `bash pc-einrichten/linux-einrichten.sh`
  (Windows: `setup\setup.bat`, `import\import-text.bat`, `pc-einrichten\win-einrichten.bat`).
- `setup.sh motor ../Buch` findet den Buchordner auch, wenn man nicht im Ordner Leeres-Buch steht. Motor selbst unverändert.

## 2.9.0 (Oktober 2026)
- **Motor-Update aus dem Buch heraus**: `sh update.sh` / `update.bat` (`motor/update.py`) fragt GitHub nach dem
  neuesten Motor, zeigt die Neuerungen aus dem CHANGELOG und setzt ihn auf Wunsch ein. Ein lokaler Ordner
  Leeres-Buch ist dafür nicht nötig. `sh update.sh pruefen` = nur nachsehen, `sh update.sh ja` = ohne Rückfrage.
  Geholt wird mit git und der eigenen GitHub-Anmeldung (geht auch beim privaten Repository mit Einladung).
  Ersetzt wird nur `motor/`, der alte bleibt als `motor-alt-…`; fehlende Hilfsdateien werden ergänzt.
- `setup.sh` legt `update.sh` und `update.bat` im neuen Buch an; `setup.sh motor ../Buch` ergänzt sie in älteren Büchern.
- `linux-einrichten.sh` und `win-einrichten.bat` im Leeren Buch (wie `mac-einrichten.sh`): prüfen und installieren
  Python, venv und git (apt bzw. winget), GitHub **freiwillig** (Name/Mail, Anmeldung mit `gh`, Bücher holen),
  auf Wunsch neues Buch anlegen. Ohne GitHub geht alles ausser `sync` und `update`.

## 2.8.0 – Nachtrag Mac (Oktober 2026)
- `mac-einrichten.sh` im Leeren Buch: richtet einen Mac ein – Intel und Apple-Chip, **ohne Homebrew**
  (läuft auf Intel-Macs nicht mehr) und ohne `gh`: Apple-Werkzeuge, Python von python.org, git-Name/Mail,
  Schlüsselbund, GitHub-Zugang prüfen (mit Token-Anleitung), Bücher holen und einmal bauen. Motor unverändert.
- `INSTALLATION.md`, `GITHUB.md`, `ERSTES-BUCH.md`: Mac-Teil neu, mit GitHub-Token (classic, nur «repo») und häufigen Fehlern.

## 2.8.0 (Oktober 2026)
- **Buch auf mehreren Computern**: `sh sync.sh` / `sync.bat` (`motor/sync.py`) gleicht das Buch über ein privates
  GitHub-Repository ab: eigene Änderungen festhalten (Datum, Computername) → holen → hochladen. Bei Änderungen
  an derselben Stelle auf zwei Computern bleiben beide Versionen erhalten (`…_KONFLIKT-anderer-Computer_….md`).
- `setup.sh` legt im Buch `.gitignore` (ohne .venv, Ausgaben, Zwischenspeicher, md-history), `sync.sh`, `sync.bat` an.

## 2.7.2 (Oktober 2026)
- Windows: Wenn zwei parallele Läufe dasselbe Zwischenbild (`_druckbilder`, `_bildcache`) gleichzeitig anlegen,
  bricht der zweite nicht mehr ab (PermissionError), sondern nimmt die fertige Datei des ersten.

## 2.7.1 (Oktober 2026)
- GitHub-bereit: `.gitignore`, `.gitattributes` (Zeilenenden; .bat mit CRLF), `GITHUB.md` (Anleitung),
  Selbsttest `test/selbsttest.py` und GitHub Actions (`.github/workflows/selbsttest.yml`) (Linux, Mac, Windows; EPUBCheck).
- Windows: Zwischen-PDFs von Leseprobe und Korrektur werden nicht mehr offen gehalten (Löschen schlug fehl).

## 2.7.0 (Oktober 2026)
- **Linux, Mac und Windows**: poppler (pdftoppm, pdftotext) ist nicht mehr nötig. Cover-JPG, E-Book-Titelbild und
  die Zeilen der Korrekturfassung macht `pypdfium2` (Python-Paket, `motor/pdfwerkzeug.py`); fehlt es in einer
  älteren .venv, wird wie bisher poppler benutzt. Layout unverändert (PDFs Seite für Seite gleich, JPGs gleich gross, 400 dpi).
- Windows: `build.bat`, `cleanup.bat`, `sicherung.bat` im Buch, `setup.bat` im Leeren Buch; Ausgaben in UTF-8.

## 2.6.0 (Oktober 2026)
- `sh build.sh schnell`: nur die Lese-PDFs (alle Ausgaben parallel), ein Durchgang ohne Seitenausgleich,
  ohne Booklet, Statistik und Prüfung – etwa halb so lang wie `nur-pdf` (Leben123: ca. 8 statt 16 s).
- `sh build.sh final` prüft den **Kontrast** der Textfarben aus `# LAYOUT` auf Seite, Papier und Kasten
  (WCAG, mind. 4,5:1) und schlägt bei Bedarf eine dunklere Farbe vor; ändert nichts.
- `kontrast()` und `lesbare_farbe()` in `build.py` (auch fürs E-Book).
- Sicherung: Editor-Sicherungen (`*.backup`, `*~`) kommen nicht ins ZIP.

## 2.5.3 (Oktober 2026)
- E-Book: Akzentfarbe für Text (Links, Teil-Nummern, Jahreszahlen, Kasten-Kopf) automatisch so weit abgedunkelt,
  dass der Kontrast 4,5:1 erreicht (WCAG AA), z. B. #B8873B → #8C672D. Druck und PDF bleiben unverändert.
  Eigene Farbe: `farbe-akzent-ebook`.

## 2.5.2 (Oktober 2026)
- Neue Variablen unter `# TECHNIK`: `beschnitt-hardcover` (11 mm Einschlag laut Coverrechner),
  `beschnitt-softcover` (3), `beschnitt-buchblock` (3), `deckel-hardcover` (z. B. 157x228; leer = laut Format),
  `papier` (erscheint in der Ausgabe nach `final` und in `shop-angaben.txt`). Leer = bisherige Werte.
- Klarere Ausgabe nach `final`: Buchblock-Beschnitt «nur Innenseiten»; Hardcover-Umschlag mit Deckel, Rücken
  und Einschlag – zum direkten Vergleich mit dem Coverrechner (Gesamtbreite × Gesamthöhe).

## 2.5.1 (Oktober 2026)
- **Leseprobe auch als E-Book** (`…_Leseprobe.epub`, dieselben Kapitel, eigene Kennung) und **QR-Code** auf
  der Schlussseite: führt zu `shop-link:` (neu unter `## Shop`), sonst zur Website; im E-Book als Link.
- **Sicherung**: `sicherung-behalten: 10` behält pro Ziel nur die neuesten ZIPs dieses Buchs (leer = alle);
  Pfade mit Leerschlägen, Anführungszeichen erlaubt.
- Korrekturfassung: Kopfzeile «Seite n / N». Shop-Angaben mit Shop-Link.

## 2.5.0 (Oktober 2026)
- **Leseprobe**: `sh build.sh leseprobe` – Umschlag, Titelei, die ersten Kapitel (`leseprobe: 3` oder
  Kapiteltitel), Schlussseite (`leseprobe-text:`) und Rückseite → `<datei>_Leseprobe.pdf`.
- **Korrekturfassung**: `sh build.sh korrektur [final]` – jede Seite in Originalgrösse auf A4, Zeilennummern
  pro Seite, Notizlinien rechts → `<datei>_Korrektur.pdf` (`motor/fassungen.py`).
- **Sicherung**: `sh sicherung.sh [lokal] [cloud]` → `<name>_JJJJMMTTHHMMSS.zip` an die Ziele
  `sicherung-lokal` / `sicherung-cloud`; ohne .venv, Zwischenspeicher und Ausgaben, aber mit dem
  Bildschirm-PDF jeder Ausgabe (`motor/sicherung.py`).
- **E-Book barrierefrei**: `alt:` im Foto-Block (sonst Bildtext), Porträt mit Beschreibung, Sprache im
  Paket, Angaben nach EPUB Accessibility 1.1 (accessMode, accessibilityFeature, -Hazard, -Summary;
  eigene Zusammenfassung mit `ebook-barrierefreiheit:`); Hinweis bei Fotos ohne Beschreibung.
- **readme4ki.txt**: kurze Regeln für eine andere KI (von `setup.sh` angelegt).
- `build.py`: Zieldatei über `BUCH_ZIEL` wählbar; `cleanup.sh` entfernt liegengebliebene Zwischen-PDFs.
- Korrektur E-Book: dasselbe Foto zweimal im Buch ergab einen doppelten Eintrag im Paket (EPUBCheck-Fehler).

## 2.4.0 (Oktober 2026)
- **Bildnachweis**: Feld `quelle:` im Foto-Block; im Anhang entsteht die Seite «Bildnachweis» mit
  Seitenzahlen (an `@BILDNACHWEIS`, sonst vor dem Stichwortverzeichnis); auch im E-Book.
- **Shop-Angaben**: Abschnitt `## Shop` (shop-beschreibung, shop-schlagwoerter, shop-kategorie,
  preis-buch, preis-ebook); nach `final` als `shop-angaben.txt` im Ausgabeordner, Beschreibung und
  Schlagwörter auch im E-Book.
- **Statistik** nach jedem Bau: Wörter, Lesezeit, Wörter und Seiten pro Teil.
- `CHECKLISTE.md` im Buchordner (von `setup.sh` angelegt), `ERSTES-BUCH.md` im Leeren Buch.

## 2.3.0 (Oktober 2026)
- Booklets zum Selberdrucken entstehen automatisch beim Bauen (je ca. 1–2 Sekunden, parallel):
  im Entwurf und bei `nur-pdf` aus dem Bildschirm-PDF (`<datei>_booklet.pdf`), bei `sh build.sh final`
  als **Probedruck** aus der Druckfassung: Vorderseite + Buchblock + Rückseite, ohne Beschnittrand,
  genau wie das bestellte Buch (`<kurz>_Probedruck_booklet.pdf`).
- `booklet.py`: mehrere PDFs nacheinander und `--beschnitt MM`.
- **Seitenbilanz** nach `sh build.sh final`: Seiten mit Inhalt, Füllseiten (und warum), leere Seiten
  im Inhalt und ein Tipp, wenn eine Seite weniger eine Füllseite spart – Hilfe zum Kürzen vor der Bestellung.

## 2.2.2 (Oktober 2026)
- `cleanup.sh` (motor/aufraeumen.py): entfernt Zwischenspeicher, `_backup/`, alte Motoren und
  `stichworte-vorschlag.txt` – zeigt zuerst die Liste und fragt. `md-history/` bleibt immer.
  `sh cleanup.sh ausgaben` löscht zusätzlich die Ausgabeordner.

## 2.2.1 (Oktober 2026)
- Stichwörter wieder ganz einfach als Text: `stichworte-<name>.txt` (z. B. `stichworte-Leben123.txt`),
  sonst `stichworte.txt`; hat Vorrang vor dem Abschnitt `# STICHWORTE`. `setup.sh` legt sie mit wenig
  Demo-Inhalt an; die Sicherung nach `md-history/` umfasst sie.

## 2.2.0 (Oktober 2026)
- **Drei MD-Dateien** mit gleichen Regeln: `<name>-variablen.md`, `<name>-buch.md`, `<name>-umschlag.md`.
  (Eine Buch-MD mit `# BUCHSTART` oder `---`-Block geht weiterhin.)
- Stichwörter in der Variablen-Datei unter `# STICHWORTE` (statt `stichworte.txt`, das weiter gelesen wird).
- Layout in der Variablen-Datei unter `# LAYOUT`: `farbe-…`, `schrift-text`, `schrift-titel`,
  `schriftgroesse`, `zeilenabstand`, `blocksatz` (Vorrang vor `layout.py`).
- Sicherung nach `md-history/` umfasst alle drei Dateien.
- `setup.sh` / `setup.py` ersetzt `make-projekt.sh` / `.py`.

## 2.1.1 (Oktober 2026)
- Motor-Module haben Vorrang vor alten Skripten im Buchordner; `layout.py` des Buchs gilt weiterhin.
- Neue Variable `ebook-id` (je Ausgabe): feste E-Book-Kennung, z. B. nach dem Umbenennen eines Buchs.

## 2.1.0 (Oktober 2026)
- Übersichtlich im MD-Editor: Einstellungen oben unter `# VARIABLEN` / `# TECHNIK` (beliebig mit `##`, `###`
  gegliedert, Sätze = Erklärungen), Variablen als Liste `- name: wert`; das Buch beginnt nach `# BUCHSTART`.
  Die alte Form mit `---` funktioniert weiterhin.
- Befehle als Überschrift: `## @TITEL`, `## @IMPRESSUM`, `### @WIDMUNG`, `## @KERNSATZ …` erscheinen in der
  Navigation des Editors und wirken wie ohne `#`.
- Umschlag-MD ebenfalls als Liste `- schlüssel: text`, Erklärungen erlaubt, unbekannte Schlüssel werden gemeldet.

## 2.0.0 (Oktober 2026)
- **Alles Lesbare steht in der MD.** `einstellungen.py` entfällt: Angaben stehen oben in der Buch-MD
  als Variablen (`titel: …`), im Text mit `{titel}` einsetzbar; `name-normal` / `name-uz` je Ausgabe.
- Neue **Umschlag-MD** (`<buch>-umschlag.md`): Vorderseite, Buchrücken, Rückseite als `schlüssel: text`.
- Titelei in der MD: `@TITEL`, `@IMPRESSUM` (mit `::: widmung`), `@KERNSATZ`, `@INHALTSVERZEICHNIS`;
  `{isbn}` wird je nach Ausgabe gesetzt (Buch / E-Book / leer = «folgt»).
- `# Titel` ohne `|` = Kapitel oberster Ebene (Anhang, Zeitstrahl, Über den Autor).
- Neue Befehle: `@PORTRAIT`, `@QR`, `@QR-PAAR`, `@ZITAT`, `@UNTEN`, `@UMBRUCH-RECHTS`, `@ABSTAND`,
  `@ZIER` / `@ZIER-UNTEN` / `@ZIER-TRENNER` (`@LOTUS…` geht weiter), Block `::: zusammen`.
- Einheitliche Block-Endungen: `-normal`, `-uz` (`-dc`), `-bildschirm`, `-druck`, `-ebook`, `-buch`, `-privatdruck`.
- **Formate** `a5`, `taschenbuch`, `sachbuch`, `a4`, `quadrat` (Masse laut epubli) und **Bindung**
  `hardcover`, `softcover`, `beide`; Ränder, Schrift und Umschlag passen sich an.
- Verzierung frei wählbar: Variable `zier:` / `zier-hell:`.
- `manuskript.py`: gemeinsamer Leser für PDF, Druck und E-Book; Prüfung vor dem Bau
  (unbekannte Variablen/Befehle, fehlende Fotos, offene Blöcke) mit Zeilennummern.
- `bauen.py`: Optionen `final`, `nur-pdf`, `nur-druck`, `nur-ebook`, `pruefen`, `sicherung`;
  alle Schritte laufen parallel. E-Book-Titelbild ohne ganzes PDF (viel schneller).
- Ein Startskript `make-projekt.sh` statt `start-buch`, `make-buch-plattform`, `make-technische-plattform`.
- `::: seite` (Motor 1.x) entfällt: dafür `# Über den Autor` mit `@PORTRAIT` und `@QR-PAAR`.

## 1.0.1 (Oktober 2026)
- Neue Endung `-normal` (z. B. `::: nur-normal`) für die normale Ausgabe; `-v2` bleibt als alter Name.
- Neue Familie «offen»: `::: offen`, `offen-uz`, `offen-normal` (Buchtext, noch nicht entschieden:
  im Entwurf gelb, im Druck normaler Text) und `offen-notiz` (Notiz an dich, nie gedruckt; ersetzt `platzhalter`).
- Liste der offenen Stellen mit Zeilennummern nach jedem Bau.
- `sh build-pdfs.sh entwurf`: Bildschirm-PDFs als Entwurf.
- Neue Layout-Farben `offen` und `offen_linie`.

## 1.0.0 (Oktober 2026)
- Erste Fassung, entstanden aus dem Satzsystem von «Leben 1.0, 2.0, 3.0».
- Alle Buchangaben in `einstellungen.py`, das Aussehen in `layout.py`.
- Zwei Ausgaben aus einem Manuskript: A (offiziell) und B (z. B. Director's Cut).
- Blöcke: `uz`/`dc`, `nur-…`, `mitte`, `foto`, `platzhalter`, `zeitstrahl`, `seite` (mit `portrait:` und `qr:`).
- Stichwortverzeichnis mit Varianten, `=`-Einträgen und Verweisen (`->`).
- Druckdateien für epubli/BoD (Softcover, Hardcover), E-Book (EPUB 3), Booklets.
