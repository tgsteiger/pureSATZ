# pureSATZ Hilfe · pureSATZ · Motor 4.5.31

Für eine KI: Das ist die ganze Hilfe von pureSATZ (Satzsystem für Bücher aus Markdown) als Text. Beantworte Fragen dazu genau und sag, in welcher Datei was einzutragen ist. Ändere nur die Buchdateien (MD, Variablen, Umschlag, druck/, Stichworte, Tabellen, Geschichten), nie den Ordner motor/. Befehle für Linux/Mac; unter Windows wird «sh name.sh» zu «name.bat».


# Erste Schritte

## 1. Erstes PDF in fünf Minuten

ZIP ganz auspacken (Windows: Rechtsklick → «Alle extrahieren …»), dann im Ordner pureSATZ den Start aufrufen:

- Linux: Rechtsklick in den Ordner → «Im Terminal öffnen», dann `sh START-Linux.sh`
- Mac: Terminal öffnen (Cmd+Leertaste, «Terminal»), `sh ` tippen, `START-Mac-imTerminal.sh` ins Fenster ziehen, Enter
- Windows: `START-Windows.bat` doppelklicken

Der Start führt in fünf Schritten zum eigenen Buch. Enter nimmt immer den Vorschlag; er darf beliebig oft laufen.

- Technik. Prüft Python (3.10 oder neuer) und installiert, was fehlt. Beim ersten Mal braucht es Internet.
- Ort. Schlägt einen festen Ordner für deine Bücher vor: `Buchprojekte` im Benutzerordner – nicht Downloads, Schreibtisch oder eine Cloud. pureSATZ wird dorthin kopiert; den ausgepackten Ordner darfst du danach löschen. `n` lässt pureSATZ, wo es ist.
- Hallo-Buch. Legt ein Beispielbuch an, baut es und öffnet das PDF. So siehst du, was pureSATZ macht.
- Dein Buch. Fragt Titel, Untertitel, Autor und Format, legt den Buchordner neben pureSATZ an und öffnet ihn.
- Extras. GitHub (freiwillig: Sicherung im Netz, Abgleich zwischen Computern) und Ghostscript (empfohlen). Beides geht auch später.

Klemmt etwas: → Wenn etwas klemmt oder unten «Von Hand».

Danach sieht es so aus (steht auch in `00-UEBERSICHT.txt`) – geschrieben und gebaut wird immer im Ordner deines Buchs, nie in pureSATZ:

```
Buchprojekte/
  pureSATZ/      die Werkstatt – hier nichts schreiben
  Hallo-Buch/    zum Ausprobieren, darf weg
  Mein-Buch/     dein Buch – hier schreibst und baust du
```

Im Ordner deines Buchs das Menü öffnen – ein Buchstabe genügt, `s` baut das Lese-PDF in Sekunden:

```
sh menu.sh
```

Zum Abhaken einmal von oben nach unten (die Häkchen merkt sich der Browser). Oben rechts Linux/Mac oder Windows wählen, dann stimmen alle Befehle.

-  Terminal im Buchordner. Windows und Mac: im Buchordner `Terminal hier` doppelklicken – das Befehlsfenster öffnet sich genau dort (Windows: cmd). Linux: Rechtsklick in den Ordner → «Im Terminal öffnen».

-  Selbst ändern. Im Ordner `Hallo-Buch` die Datei `Hallo-Buch-buch.md` öffnen, einen Satz ändern, speichern, dann neu bauen. Oder in `tabellen/muster.csv` eine Zahl ändern und die Tabelle im PDF ansehen. Das PDF liegt in `Hallo-Buch/ausgabe-normal/`.

```
cd ../Hallo-Buch
sh build.sh schnell
```

-  Sichern. Dein Text wird bei jedem Bau automatisch nach `md-history/` gesichert (mit Datum und Uhrzeit). Das ganze Buch als ZIP nach `../Sicherungen`: im Buchordner

```
sh sicherung.sh
```

-  Eigenes Buch. Fragt der Start nach dem Hallo-Buch schon (Enter = ja). Sonst im Ordner pureSATZ: fragt Titel, Autor, Format und legt dein Buch neben pureSATZ an. Das Hallo-Buch darf danach gelöscht werden.

```
sh setup/setup.sh
```

Weiter geht es mit Mein erstes Buch (fünf Schritte bis zur Bestellung) und mit der Hilfe im Buchordner (`hilfe.html`, neu mit `sh build.sh hilfe`).

### Von Hand, falls der Start nicht klappt

- Terminal öffnen. Linux: Strg+Alt+T · Mac: Cmd+Leertaste, «Terminal» · Windows: im Explorer in die Adresszeile `cmd` tippen, Enter. Dann in den Ordner pureSATZ wechseln (Ordner ins Fenster ziehen setzt den Pfad ein):

```
cd "Pfad/zu/pureSATZ"
```

- Python da? Es braucht Python 3.10 oder neuer. Fehlt es oder ist es älter: einfach weiter mit dem nächsten Punkt.

```
python3 --version
```

- Computer einrichten (einmalig). Prüft alles und installiert, was fehlt. Windows: die Datei im Ordner `pc-einrichten` auch einfach doppelklicken. Danach das Terminal schliessen und neu öffnen.

```
bash pc-einrichten/linux-einrichten.sh     # Linux
bash pc-einrichten/mac-einrichten.sh       # Mac
```

- Hallo-Buch. Legt neben pureSATZ ein Beispielbuch an, baut es und öffnet das PDF. Beim ersten Mal etwa eine Minute (Internet nötig), danach wenige Sekunden. Windows: `hallo.bat` auch einfach doppelklicken.

```
sh hallo.sh
```

## 2. Computer einrichten

Einmalig – macht der Start (Punkt 1) automatisch. Prüft Python und alles Nötige und installiert, was fehlt. GitHub ist freiwillig und kommt am Schluss. Erfolg: Am Schluss steht «=== Fertig ===».

```
bash pc-einrichten/linux-einrichten.sh     # Linux
bash pc-einrichten/mac-einrichten.sh       # Mac
```

Windows: im Ordner `pc-einrichten` die Datei `win-einrichten.bat` doppelklicken. Fehlt Python, installiert sie es und macht gleich weiter (wenn nötig in einem neuen Fenster). Details: Punkt 1, «Von Hand».

## 3. Dein Buch bauen

- Anlegen (macht der Start, sonst im Ordner pureSATZ): fragt Titel, Autor, Format. `sh setup/setup.sh` Ab dann arbeitest du im Buchordner – `Terminal hier` doppelklicken öffnet das Befehlsfenster dort.
- Schreiben in `<buch>-buch.md`, Angaben in `<buch>-variablen.md`, Umschlag in `<buch>-umschlag.md`.
- Ansehen (im Buchordner): `sh build.sh schnell` – nur das Lese-PDF, in Sekunden.
- Alles bauen: `sh build.sh` (Entwurf) bzw. `sh build.sh final` (Druckfassung). Vor Bestellung oder Veröffentlichung: `sh build.sh komplett` (dazu Leseprobe und Korrektur-PDF).
- Welche Datei wofür? Im Ausgabeordner zuoberst `00-UEBERSICHT.txt` öffnen: was zur Druckerei geht, was ins E-Book, was für Werbung und Probedruck.
- Stand festhalten an wichtigen Punkten, z. B. bei einer Bestellung: `sh build.sh stand "Probedruck 1"`. Später zeigt `sh build.sh aenderungen` als PDF, was sich seither geändert hat.

Erfolg: Druckdateien, E-Book und Lese-PDF deines Buchs. Weiter: Hilfe «Bauen und Drucken».

```
sh build.sh final
```

## 4. Dein Hörbuch bauen

Aus demselben Buch ein Hörbuch: eine MP3 pro Kapitel, gelesen von einer KI-Stimme von Microsoft Azure. Einmal einrichten: Azure-Schlüssel eintragen (`hb` → `m` → `az`, `1` = F0 gratis zum Testen, `2` = S0 bezahlt für den Verkauf) und `hb` → `m` → `c` prüft, was fehlt (ffmpeg, Azure-Paket, espeak-ng für IPA-Vorschläge).

Im Buchordner das Menü starten (`Terminal hier`, dann `sh menu.sh`) und `hb` wählen. Das Menü zeigt den Weg 1–6: ✓ erledigt · ▶ hier weiter · ○ später – Enter nimmt immer den empfohlenen Schritt.

Schritt | Was du tust | Was passiert
1 Texte aus dem Buch | Enter | holt die Kapitel als Hörtexte (nur Geändertes) – nach jeder Buch-Änderung wieder
2 vertonen + prüfen | Enter, Tempo bestätigen | Azure spricht die Kapitel (F0 gratis), die Längenprüfung findet abgeschnittene Kapitel
3 Vorhören | im Browser zuhören | das Buch läuft durch (bis 2×). Klingt etwas falsch: Klick aufs Wort → Aussprache · Betonung · Pause · Fremdsprache, dann `1` schlecht / `2` sehr schlecht. Nichts drücken = gut
4 Hörprüfung | im Browser korrigieren | mit → weiter durch deine Stellen: ▶ Wort / ▶ Satz anhören, Sprache wählen, mit ✎ eigene Schreibweise (mit Pausen) oder IPA (mit Laut-Hilfe), mit ‹ › Fassungen vergleichen, ✓ gut, fertig. Speichert selbst – ⏹ beenden oder bei 100 % 🎉 Juhui
5 Schlusslauf | Enter | vertont alle Korrekturen auf einmal neu. Ist nichts mehr offen, geht es direkt zu 6
6 Verkauf (S0, bezahlt) | Enter, Kosten bestätigen | `sv` = alles automatisch für den Verkauf: Endfassung mit S0 vertonen → Pakete Standard + HiFi → Hörprobe (MP3 + M4B) → Shop-Bilder → hochladen. Bricht er ab, macht nochmals `6` dort weiter

`m` zeigt alle Einzelschritte, nach denselben Schritten 1–6 geordnet – z. B. nur das Paket (`pa`) oder nur die Hörprobe (`pr`). Mehr: Das Menü hb · Die Station · Aussprache verfeinern · Weitergeben.

Erfolg: In `audio/verkauf/` liegen das Hörbuch als ZIP (Standard und HiFi, mit M4B) und die Hörprobe.

```
sh menu.sh            # dann hb – Enter folgt dem Weg 1–6
```

## 5. Wenn etwas klemmt

Meldung | Was tun
Windows: Ordner `pureSATZ-main` steckt in einem zweiten `pureSATZ-main` | Im inneren Ordner `START-Windows.bat` doppelklicken – er kopiert pureSATZ an den richtigen Ort (`Buchprojekte`) und benennt ihn richtig.
Windows: Python nach der Installation «nicht erkannt» | Fenster schliessen, `START-Windows.bat` nochmals doppelklicken. Hilft das nicht: Computer neu starten.
Mac: Doppelklick auf eine Startdatei geht nicht («kann nicht geöffnet werden») | Der Mac sperrt heruntergeladene Dateien. Im Terminal starten: `sh ` tippen, `START-Mac-imTerminal.sh` ins Fenster ziehen, Enter. Danach gehen `Terminal hier` und der Lotus per Doppelklick.
`python3: command not found` / «nicht erkannt» | Punkt «Computer einrichten». Windows: Python von python.org, beim Installieren «Add python.exe to PATH» anhaken.
«Python … ist zu alt» | Neues Python installieren (3.10 oder neuer), Terminal neu öffnen.
Hängt beim ersten Mal / «keine Verbindung» | Der erste Bau lädt Pakete aus dem Internet. Verbindung prüfen, nochmals starten.
PDF öffnet sich nicht | Es liegt trotzdem da: `Hallo-Buch/ausgabe-normal/`.
Windows: «Ausführung von Skripts deaktiviert» | Das ist PowerShell. cmd nehmen (`Terminal hier` doppelklicken) und die `.bat`-Dateien starten (z. B. `hallo.bat`), nicht `.sh`.
Welche Datei soll ich hochladen? | `00-UEBERSICHT.txt` im Ausgabeordner zeigt es, mit FINAL oder ENTWURF und Datum.
`sh build.sh pruefen` meldet einen Fehler | Die Meldung nennt Datei und Zeile. Meist ein Tippfehler bei `{variable}` oder `@BEFEHL`.
Plattform-Datei fehlt («Druckangaben: … fehlt») | Name bei `{druck-datei}` unter `## Ausgabe: Druck …` prüfen (ohne `.md`), Muster in `pureSATZ/vorlage/druck/`.
Druckerei meldet «nicht eingebettete Schriften» | Motor aktualisieren und neu bauen (`sh update.sh`, dann `sh build.sh final`). Der Bau warnt selbst, falls noch eine Schrift fehlt.
Meine Änderung ist wieder weg | Editor: «Auto save» aus. Beim Hinweis «Datei geändert» neu laden. Ändert eine KI oder ein Skript die Datei, sie vorher im Editor schliessen. Ältere Fassungen liegen in `md-history/`.
Abstand oder neue Seite wirkt nicht | Steht der Befehl innerhalb eines `@DECORATE-REST`- oder `@UC-BLOCK`-Bereichs? Dann nach das `@END` setzen.
Farben am Bildschirm unsicher | Am Probedruck auf Papier beurteilen, nicht am Bildschirm.
Menü stürzt ab, Fenster ist weg | Die Meldung steht in `fehler.log` im Buchordner (neueste oben). Unter Windows bleibt das Fenster offen («↵ = Fenster schliessen»). Diese Meldung einer KI zeigen oder weitergeben.
Etwas anderes | Die Meldung kopieren und in die Suche oben eingeben (im Menü: `hf wort`), oder einer KI zeigen (mit `hilfe-ki.md`).

## 6. Fahrplan: vom Manuskript zum fertigen Buch

Zum Abhaken – der Browser merkt sich die Häkchen. «drucken» oben rechts druckt nur diesen Fahrplan. Mit einem Zieldatum (freiwillig, z. B. Erscheinen oder Vernissage) zeigt jede Kachel, bis wann der Schritt spätestens fertig sein sollte. Dauer und Wochen stehen in `pureSATZ/START.md`, z. B. `{⏱ 3–6 Wochen · fertig −8}` = 8 Wochen vor dem Ziel; die Zahlen sind grobe Erfahrungswerte und lassen sich anpassen. Zwei Probedrucke sind eingeplant: Der zweite kommt ca. 10 Tage nach Erhalt des ersten, mit allen Korrekturen.

-  Lektorat durch einen Menschen: Jemand liest Sprache, Stil und Logik – nicht nur Rechtschreibung. Nicht vergessen! Dafür das Korrektur-PDF: `sh build.sh korrektur`.
-  Gegenlesen: Personen im Buch fragen und ihre Stellen schicken: `sh build.sh personen Name`. Einwilligungen einholen.
-  Ort reservieren: Raum für Vernissage oder Lesung – früh, beliebte Orte sind schnell weg.
-  Gäste und Moderation: Wer führt durch den Anlass? Gäste oder Referenten anfragen und bestätigen lassen.
-  Newsletter 1: Ankündigung, Leseprobe (`sh build.sh leseprobe`), Einladung mit Anmeldung.
-  Probedruck 1 bestellen: `sh build.sh final`, hochladen, bestellen. Stand festhalten: `sh build.sh stand "Probedruck 1"`.
-  Sichtbar werden: Buchseite auf der Webseite, Mockup und Shop-Texte (`shop-angaben.txt`), soziale Medien.
-  Probedruck 1 lesen und korrigieren: auf Papier lesen – Farben, Umschlag und Rücken, Ränder, Bilder, Trennungen. Korrekturen eintragen, mit `sh build.sh aenderungen` kontrollieren.
-  Probedruck 2 bestellen: ca. 10 Tage nach Erhalt des ersten, mit allen Korrekturen: `sh build.sh final`, hochladen, bestellen.
-  Probedruck 2 prüfen: nur noch kontrollieren, ob die Korrekturen sitzen. Ist alles gut: freigeben.
-  Druckfreigabe und Bücher bestellen: Seitenzahl im Coverrechner prüfen, ISBN und Preis kontrollieren, `final` hochladen, freigeben. Menge für Geschenke, Anlass und Reserve.
-  E-Book: hochladen; die Leseprobe (PDF/EPUB) auf die eigene Webseite stellen.
-  Newsletter 2 «Es ist da»: Buchseite sichtbar, wie man das Buch bekommt, Erinnerung an den Anlass.
-  Geschenke verteilen: Exemplare an Familie, Personen im Buch, Helfende; Beitrag im Google-Unternehmensprofil.
-  Erinnerung an die Angemeldeten: kurzes Mail mit Zeit, Ort, Anfahrt.
-  Vernissage oder Lesung: Ablauf und Rollen (Moderation, Büchertisch und Kasse, Fotos, Apéro), Lesestellen laut üben, genug Bücher, Bezahlung (bar/TWINT), Stift zum Signieren.
-  Pflichtexemplare: Schweiz: zwei Exemplare an die Nationalbibliothek; Deutschland: an die DNB. Prüfen, ob die Druckerei das übernimmt.
-  Danach: Dank-Mail an die Gäste, Rückmeldungen und Rezensionen sammeln, nachbestellen, Fehler für eine zweite Auflage notieren (`stand`).

## Tipp: Menü statt Befehle

Im Buchordner `sh menu.sh` (Windows: `menu.bat` doppelklicken). Dann genügt ein Buchstabe – geordnet nach Schreiben (`m` MD öffnen, `g` Geschichten, `t` Tabellen, `c` gegenlesen), Bauen (`s` schnell, `f` final, `k` komplett), Ansehen (`p` PDF, `o` Ordner) und Abgleichen / Prüfen (`sy` sync, `u` update, `bp` Buch prüfen); `n` neu (neues Buch, Hallo-Buch, `v` Lotus-Starter für Menü und Hilfe). `:` zeigt Befehle zum Tippen, `h` oder `?` die Hilfe. Mit ↑ holst du die letzten Befehle zurück, Enter (oder `z`) = eine Stufe zurück (im Hauptmenü: «beenden? [j/N]»).

Mehr dazu in der Hilfe unter «Erste Schritte → Menü».

## Hilfe verwenden, Lösungen finden

Hilfe öffnen: im Menü `h` (oder `?`) · ohne Menü `sh build.sh hilfe`. Suchen: im Menü `hf wort` (hilfe finden) · in der Hilfe Taste `/`.

Eine Lösung finden – in dieser Reihenfolge:

- In der Hilfe suchen: ein Wort aus der Meldung oder das, was du willst (z. B. `rücken`, `foto`).
- Wenn etwas klemmt: häufige Meldungen und was hilft.
- `sh build.sh pruefen`: nennt Datei und Zeile, wenn etwas nicht stimmt.
- Eine KI fragen: Mit einer KI arbeiten.

Die Hilfe als Webseite: `sh build.sh hilfe` erzeugt `hilfe.html` im Buchordner und öffnet sie im Browser (Windows: `build.bat hilfe`). Sie entsteht ausserdem bei jedem Bau neu. Oben ein Suchfeld (Taste `/`, `Esc` leert), ein Umschalter Linux/Mac · Windows für alle Befehle und bei jedem Befehl ein Knopf kopieren.

Suchen: Die Hilfe schrumpft auf die Abschnitte mit dem Wort, es ist gelb markiert; grosse Tabellen zeigen nur die passenden Zeilen («alle zeigen» holt den Rest). Verwandte Wörter finden sich gegenseitig: `isbn` findet auch Strichcode, Barcode und EAN-13 · `löschen` auch aufräumen · `farbe` auch Farbschema · `hörbuch` auch vertonen. Im Menü: `hf isbn` (hilfe finden) zeigt die Abschnitte als Liste, eine Nummer öffnet die Hilfe genau dort (schon gefiltert). Ohne Menü: `sh build.sh hilfe isbn`.

Inhalt: Spickzettel, eigene Praxis-Notizen aus `meine-hilfe.md` (freiwillig, im Buchordner, selbst pflegen: normales Markdown, jede `##`-Überschrift wird ein Abschnitt), diese Hilfe (`motor/HILFE.md`, kommt mit jedem Motor-Update), alle Befehle und Blöcke direkt aus dem Motor und die Variablen dieses Buchs mit ihren Werten.

Der Knopf Start oben springt zur Checkliste für den Anfang (`START.md` im Ordner pureSATZ, mit Häkchen zum Anklicken).

Ein Beispielbuch zum Ausprobieren: im Ordner pureSATZ `sh hallo.sh` (Windows: `hallo.bat`).

## Was pureSATZ kann – das Wichtigste zuerst

- Gedrucktes Buch – Buchblock und Umschlag druckfertig für tredition, epubli, BoD, KDP, Lulu oder den Copyshop (`f` Buchdruck im Menü). Siehe Bauen, Plattform-Dateien, Bei tredition.
- PDF – Lese-PDF (`s`), Leseprobe (`lp`), Korrektur (`ko`), Änderungs-PDF, Personen gegenlesen.
- E-Book – EPUB 3, auf Wunsch zusätzlich EPUB 2 (`ebook-epub2: ja`). Siehe E-Book: Ablauf.
- Hörbuch – Menü `hb`, der Weg in 6 Schritten: Texte · vertonen · Vorhören · Hörprüfung · Schlusslauf · Verkauf. Siehe Hörbuch: Ablauf.
- Alles andere – zwei Ausgaben, Geschichten, Tabellen, Farben, Sicherung, mehrere Computer, GitHub.

## Menü

`sh menu.sh` (Windows: `menu.bat`) zeigt die häufigsten Befehle: links der Buchablauf (Schreiben · Bauen · Ansehen), rechts was dazugehört. Ein Buchstabe genügt. Die graue Zeile oben zeigt den Stand: Seiten je Fassung, letzter Bau, Cover.

Als Text (zum Suchen):

```
 
 ══ Buch · pureSATZ                                     Klang (!) aus ══
 Leben123 · N 70 S. · UC 88 S. · komplett 21.11. 09:23 · Cover ✓
 ── Schreiben ─────────────────────   ── Einstellen ───────────────────
  m  MD öffnen …                      ge Gestaltung …
  g  Geschichten …                    tr Trennstellen …
  t  Tabellen …                       st Stichworte …
 ── Bauen ─────────────────────────   is ISBN …
  s  schnell  (Lese-PDF)  s1/2        ── Prüfen ───────────────────────
  f  Buchdruck (Druck + E-Book) f1/2  bp Buch prüfen  N ✓  UC ✓
  k  komplett (+ Leseprobe, Korr.)    co Coverrechner prüfen
  hb Hörbuch …                        db Druckbericht
 ── Ansehen ───────────────────────   ── Weitergeben ──────────────────
  p  PDF öffnen …                     c  check / gegenlesen …
  o  Ordner öffnen …                  lp Leseprobe    ko Korrektur
  sm Stand merken                     np nur Lese-PDF ne nur E-Book
  a  änderungen (a|ä)
  zh Stand zurückholen …
 ── Weiteres ──────────────────────────────────────────────────────────
  sy sync · ss neues Gerät (u+sy+s) · u update (ul lokal)
  cl aufräumen … · n neu · $ Terminal · : Befehle · h hilfe · hf finden
 Wahl oder Befehl (z. B. final · ↑ = letzte · ↵ = beenden):
```

Welche Taste wofür?

Taste | baut | wann
`s` schnell (`s1` nur normal, `s2` nur UC) | zuerst sync (wenn das Buch bei GitHub ist), dann Lese-PDF als Entwurf und gleich öffnen | beim Schreiben, oft
`f` Buchdruck (`f1` nur normal, `f2` nur UC) | Buchblock + Umschlag (CMYK), E-Books, Lese-PDF, Druckbericht – ohne Probedruck-Booklet und Mockups; am Schluss die Liste «Für die Druckerei» | vor dem Hochladen zur Druckerei
`k` komplett | alles: wie `f`, dazu Probedruck-Booklet, Mockups, Leseprobe, Korrektur-PDF und Doppelseiten-Bild (`ds`) (wie `sh build.sh komplett`) | Buch weitergeben: Druckerei, Webseite, Leser
`c` check / gegenlesen | check_NAME.pdf mit Markierungen pro Person | für Gegenleser

Die Tasten heissen wie die Befehle im Terminal: `f` = `sh build.sh buchdruck` (`f1` = `… buchdruck normal`, `f2` = `… buchdruck uz`), `k` = `sh build.sh komplett`. `sh build.sh final` gibt es weiterhin (alles ausser Leseprobe und Korrektur).

Abgleichen und zurückholen: `sy` sync allein · `ss` Supersync für ein neues oder anderes Gerät (Motor holen + sync + schnell) · `u`/`ul` nur den Motor · `zh` Stand zurückholen: die letzten 5 verschiedenen Stände der Buch-MD aus md-history/ (`v` Variablen, `u` Umschlag), Nummer = zurückholen, der jetzige Stand wird vorher gesichert. Oben «⚠ Motor x bereit → ul»: in pureSATZ daneben liegt ein neuerer Motor.

Neue Motor-Version freigeben (im Ordner pureSATZ): `sh release.sh` – zeigt Version, CHANGELOG und Dateien, fragt (↵ = Empfehlung), Selbsttest, Hilfe neu, git push, danach alle Bücher daneben aktualisieren.

`bp` Buch prüfen = `sh build.sh pruefen`: Variablen, Druckdateien, Befehle, Fotos, Geschichten, Tabellen (ohne Bau). Dahinter steht der Stand pro Fassung (N = normal, UC = Fassung UC; bei nur einer Fassung nur das Zeichen): ✓ = in Ordnung · ✗ (rot) = Fehler beim Prüfen – dann steht oben «✗ Buch prüfen: Fehler gefunden», `bp` drücken, die Meldung nennt Datei und Zeile – oder der Umschlag dieser Fassung passt nicht (oben «⚠ Coverrechner …», `co`) · ● = neuer Coverrechner-Text liegt schon in der Druckdatei, `k` (oder `f`) übernimmt ihn · ? = noch nicht geprüft. Nach einer Änderung an den MD-Dateien prüft das Menü beim Anzeigen kurz selbst. Nach `bp` öffnet sich eine unstimmige Druckdatei von selbst; passt alles, fragt das Menü «Druckdateien öffnen? [j/N]».

Lange Läufe zeigen einen Balken `Bauen: 2 Läufe  ::::::: ✓ 38 s` (ein `:` pro Sekunde).

Coverrechner: Steht oben «⚠ Coverrechner …», passt der Umschlag nicht mehr zur Seitenzahl, oder die Rohdaten fehlen bzw. sind nicht lesbar. `co` zeigt den Stand und öffnet die Druckdatei (siehe «Umschlag: Rücken und Seitenzahl»).

Ja/Nein-Fragen: `[J/n]` = Enter heisst ja, `[j/N]` = Enter heisst nein (der Grossbuchstabe gilt bei Enter).

Enter (oder `z`) = eine Stufe zurück; im Hauptmenü fragt Enter «Menü beenden? [j/N]» – nur `j` schliesst · Strg+C bei einer Frage = beenden (mit Rückfrage), während eines Laufs = nur den Lauf abbrechen.

Untermenüs («…» = nur was es gibt):

 | 
`m` MD öffnen | `b` Buch · `v` Variablen · `u` Umschlag · `s` Stichworte · `h` meine Hilfe · `g` Geschichten … · `t` Tabellen …
`g` Geschichten | `e` schreiben … (Liste mit Kürzel) · `n` neue Geschichte (fragt nach dem Titel, öffnet sie) · `b` fehlende ins Buch · `a` alle in 1 Datei · `ü` Übersicht (auch `u`) · `s` Sammel-PDF
`t` Tabellen | `e` bearbeiten … (Liste mit Kürzel) · `n` neue Tabelle (öffnet die CSV, `@#name` kommt in den Block «## Noch einordnen» im Buch) · `o` Ordner
`c` check / gegenlesen | `n` Liste neu (personen-seiten.txt) · `c` check-PDF für eine Person (öffnet sich danach) · `t` Textdatei
`hb` Hörbuch | `p` Probe hören · `w` Wörter hören · `t` Texte aus dem Buch · `v` vertonen · `k` Kapitel vertonen … · `e` Wörter/Probe/Einstellungen öffnen · `s` Azure-Schlüssel · `$` Terminal in audio/ · `o` Ordner · `h` Hilfe · `c` prüfen – siehe Hörbuch: Das Menü
`f` Buchdruck | Druckdateien für die Druckerei (wie `sh build.sh buchdruck`); danach öffnet sich der Druckbericht (`db`): Seitenbilanz, Umschlag, Coverrechner, ISBN, CMYK, Warnungen – jedes Mal neu, `ausgabe-…/00-Druckbericht.pdf` (`{druckbericht}: nein` in den Variablen = nicht öffnen)
`co` Coverrechner prüfen | baut nichts (wie `sh build.sh co`): pro Fassung Buchblock-Seiten vom letzten Druck-Bau, eingetragene Werte, ob die Rohdaten passen, und was zu tun ist; ist etwas fällig, öffnet sich die Druckdatei
`um` Umstellen auf 3.0 | erscheint oben als «⚠ Alte Schreibweise (vor 3.0) → um», wenn ein Buch noch die Schreibweise vor 3.0 hat: zeigt die Änderungen, fragt, sichert nach md-history und stellt um. Das Buch sieht danach gleich aus. Andere Computer zuerst mit `ss` auf 3.0 bringen – ein älterer Motor kennt die neuen Namen nicht
Einstellen · Weitergeben | `lp` Leseprobe · `ko` Korrektur · `np` nur Lese-PDF · `ne` nur E-Book · `st` Stichworte … (`v` Vorschläge · `u` übernehmen · `o` Stichwortdatei öffnen) · `is` ISBN … (alle Ausgaben ansehen und eintragen – Druck/E-Book, normal/UC; Enter = bleibt, `-` = leeren; speichert in der Variablen-Datei, dann Prüfziffer und Strichcode-PNG wie `sh build.sh isbn`) · `tr` Trennstellen … (Liste aus `{trennstellen}`; `Re | vi | ta | ler` = ergänzen, `-Revitaler` = entfernen; wirkt beim nächsten Bau) · `ge` Gestaltung … (Tabelle normal / UC; wo: 0–4 Zeilen oder `ti` im Titel – `ti3`, `ti23`, `ti234` = weitere Stufen; Schrift; Farbe `g` gold · `b` blau · `s` schwarz · `ü` wie die Überschrift; `k1`/`k0` Kapitälchen, `e1`/`e0` Einzug; `fb` `fg` `fs` Fett am Absatzanfang blau · gold · schwarz, `fk1`/`fk0` in Kapitälchen; vorne `n` = nur normal, `uc` = nur UC, ohne = beide; `n0`/`uc0` = alles aus; z. B. `n ti c b k1` · `uc 0`; `v` = Vorschau) · `cl` aufräumen (wie `sh cleanup.sh`, fragt `[j/N]`)
`sm` `a` `zh` Stände | `sm` Stand merken (wie `sh build.sh stand Name`) · `a` änderungen seit dem letzten Stand als PDF (wie `sh build.sh aenderungen`) · `zh` Stand zurückholen: frühere Fassung der MD aus md-history
`p` PDF öffnen | `n` normal · `u` unzensiert · `l` Leseprobe · `k` Korrektur …
`o` Ordner öffnen | `b` Buchordner · `n` normal · `u` unzensiert · `d` druck · `g` geschichten · `t` tabellen · `a` audio … · `p` Pfad Buchordner kopieren · dazu Taste + `t` = Terminal dort (`bt`, `at` …), + `p` = Pfad kopieren (`ap` …)
`n` neu | `b` neues Buch · `h` Hallo-Buch · `e` einrichten · `m` Motor-Selbsttest · `v` Verknüpfung (Starter «Menü» und «Hilfe»)

- Geschichten (`g` → `e` oder `m` → `g`): jede hat ein festes Kürzel aus 1–3 Buchstaben, z. B. `h` herz-im-glueck, `he` heimweh. Neue bekommen das kürzeste freie (h · he · Anfänge der Wörter · hei), bestehende bleiben. Gespeichert in `geschichten/kuerzel.txt` (kommt mit sync zu GitHub, von Hand änderbar); gelöschte geben ihr Kürzel frei.
- ↑ ↓ = letzte Befehle, Enter führt sie aus. Ganze Befehle gehen auch: `final`, `leseprobe uc 18,20`, `personen Eltern`. `:` Befehle zeigt diese Befehle zum Tippen (aus dem Spickzettel der Hilfe), danach gleich eingeben. `?` = hilfe. Datei öffnen wie im Terminal: `xdg-open ausgabe-normal/….pdf` (Mac `open`, Windows `start`) – Pfad ab dem Buchordner, das Menü wartet nicht. Die Zeilen am Schluss eines Baus lassen sich so direkt einfügen.
- Nach einem Bau bleiben die Meldungen stehen: statt des Menüs nur «Eingabe (Enter = Menü)». Die Schlusslinie zeigt Befehl und Dauer: «✓ s fertig · 0 Min. 34 s». Neu gebaute Lese-PDFs öffnen sich gleich (bei komplett nur normal und UC).
- MD, PDF und Ordner öffnen im eigenen Programm, das Menü bleibt bereit. Bauen läuft im Menüfenster; am Schluss «Fertig» mit Dauer und Klang. Oben links der Buchname als goldenes Schild (auch im Fenster-/Tab-Titel), damit man bei mehreren Büchern sofort sieht, wo man ist. Oben rechts «Klang (!) ein/aus», Taste `!` (beim Einschalten klingt er einmal zur Probe). `$` öffnet ein Terminal im Buchordner, das Menü bleibt offen (praktisch, wenn das Menü per Lotus-Starter läuft). Klang: `motor/klang.wav`, eigener Klang: `klang.wav` in den Buchordner legen; sonst Piepton.
- `ul` (update lokal) erscheint nur, wenn neben dem Buch ein Ordner `pureSATZ` liegt; ebenso in `n` neu …: `b` neues Buch (setup), `h` Hallo-Buch, `e` einrichten (START-Linux.sh / START-Mac-imTerminal.sh / START-Windows.bat), `m` Motor-Selbsttest (test/selbsttest.py, einige Minuten, Ende «SELBSTTEST IN ORDNUNG»).
- `n` → `v` Verknüpfung (auch `sh menu.sh verknuepfung`): zwei Starter mit Lotus – «Buch Menü» öffnet das Menü, «Buch Hilfe» (Lotus mit Schild HILFE) baut die Hilfe neu und öffnet sie im Browser. Linux: Startmenü und Schreibtisch (beim ersten Mal Rechtsklick → «Start erlauben»), Windows: Buchordner und Schreibtisch, Mac: «Buch Menü.command» im Buchordner und auf dem Schreibtisch. Neue Bücher bekommen ihn mit `setup`. Buchordner verschoben? `v` nochmals – überschreibt den alten Starter.
- Klang und letzte Befehle stehen in `.menu` (kommt nicht zu GitHub).

## Die Buchdateien und Ordner

Das Buch steht in drei MD-Dateien. Alles andere macht der Motor.

Datei | Inhalt
`<buch>-variablen.md` | `# VARIABLEN` (Buch, Impressum, Ausgaben mit ISBN und Preis, Shop), `# TECHNIK` (Dateien, Sicherung), `# LAYOUT` (Farben, Schriften)
`<buch>-buch.md` | das Buch: `## @TITLE`, `## @IMPRINT`, `## @NOTICE`, `## @DEDICATION`, `## @DECORATE-PAGE`, `## @CONTENTS`, Kapitel und Teile
`<buch>-umschlag.md` | `## Vorderseite`, `## Buchrücken`, `## Rückseite`, darunter `feld: text` (`-druck`, `-bildschirm`, `-ebook`, `-uz` am Namen = nur dort), `> Erklärung`
`stichworte-<buch>.txt` | Stichwortverzeichnis: eine Zeile pro Stichwort, Varianten mit `|`, `#` = Kommentar – siehe Stichwortverzeichnis
`readme4ki.txt` | kurze Anleitung für eine andere KI (siehe unten)

Die Ordner im Buchordner:

Ordner | Inhalt
`druck/` | Plattform-Dateien: die Technik einer Druckerei (Rücken, Beschnitt, Strichcode), eine Datei pro Druckerei und Format. Welche gilt, steht in der Variablen-Datei bei `{druck-datei}` unter `## Ausgabe: Druck …`; nicht gebrauchte liegen in `druck/reserve/`. → Plattform-Dateien
`ausgabe-normal/` | was der Bau erzeugt: Lese-PDF, Druckdateien, E-Book, Booklet, Werbebilder. Zuoberst `00-UEBERSICHT.txt`: welche Datei wofür
`ausgabe-unzensiert/` | dasselbe für die zweite Fassung («uz»), falls dein Buch zwei hat. Text in `@UC` … `@END` steht nur dort, `@NORMAL` … `@END` nur in der normalen
`ausgabe-test/` | Testläufe mit `druck=<datei>` – kommt nicht zu GitHub
`fotos/`, `bilder/` | Fotos und Bilder (Porträt, eigenes Logo, Strichcode)
`geschichten/`, `tabellen/` | Geschichten und Tabellen (CSV), falls du sie brauchst
`md-history/` | ältere Fassungen deiner MD-Dateien, entstehen bei jedem Bau (Sichern und zurückholen)
`motor/` | pureSATZ selbst – nie von Hand ändern, kommt mit `sh update.sh`

Schreibweise der Einstellungs-Dateien (Variablen, Plattform-Dateien, Umschlag, Kopf der Geschichten) – überall gleich:

Zeile | Bedeutung
`# Titel`, `## Abschnitt` | Gliederung (Navigation im Editor)
`> Erklärung` | Kommentar, wird nie gedruckt und nie als Wert gelesen
`{name}: wert` | setzt eine Variable; im Buch erscheint sie als `{name}`
`feld: text` | Feld des Umschlags, eines Fotos oder einer Geschichte (keine Variable, darum ohne Klammern)

Das Zeichen `>` steht nur in den Einstellungs-Dateien (Variablen, Umschlag, Plattform-Dateien): Erklärung, wird nie gedruckt. Im Buchtext beginnt alles, was pureSATZ ist, mit `@`.

In jedem Abschnitt zuerst die Werte, darunter die Erklärungen: `> {name}: …`. Kein `- ` davor – das ist nur für echte Listen (Aufzählung im Buch, Stichwort-Liste).

Wo steht was?

Was | Wo | Im Buch / Umschlag
alles, was fürs ganze Buch gilt (Titel, Format, Shop, gemeinsames Impressum) | `<buch>-variablen.md`, z. B. `{impressum-rechte}: …` | `{impressum-rechte}`
alles, was nur für eine Ausgabe gilt: Plattform-Datei, ISBN, Preis, Herstellung, Logo | `<buch>-variablen.md` unter `## Ausgabe: Druck normal`, `Druck unzensiert`, `E-Book`, `E-Book unzensiert`, `PDF` | `{isbn}`, `{impressum-herstellung}`
die Technik einer Druckerei (Rücken, Beschnitt, Strichcode) | Plattform-Datei `druck/<datei>.md` | –

Suchst du nach `{name}`, findest du beide Stellen: wo der Wert steht und wo er erscheint. Unter `## Ausgabe: …` gilt ein Wert nur für diese Ausgabe und ersetzt dort den gleichnamigen von oben – so hat jede Ausgabe ihr Impressum und ihre ISBN, mit kurzen Namen. Für einzelne Werte gibt es auch Endungen: `{name-uz}`, `{name-druck}` … (der genauere Name gewinnt).

Das Demo-Kapitel in der Buch-Datei zeigt alle Möglichkeiten. Einmal `sh build.sh` laufen lassen, das PDF ansehen und mit der MD vergleichen – danach das Demo löschen und schreiben.

## Ein neues Buch anlegen

Im Ordner pureSATZ: zuerst den neuesten Stand holen, dann das Buch anlegen. Es entsteht neben pureSATZ (gibt es daneben einen Ordner `buecher`, dann dort); ein leerer Ordner mit demselben Namen wird einfach gefüllt, bestehende Dateien bleiben unberührt.

```
cd ../pureSATZ
git pull                    # neuester Motor und neueste Vorlage von GitHub
sh setup/setup.sh           # fragt Titel, Autor, technischen Namen (= Ordnername), Format, Bindung
```

Danach im neuen Buchordner `sh build.sh`. Mit GitHub: dort `git init -b main` und `gh repo create <buchname> --private --source . --push` (siehe «Auf mehreren Computern»).

# Schreiben

## Überblick: was es braucht, in Schritten

Für jede Aufgabe: was im Buch stehen muss, die Schritte und wo es genauer steht.

Ein Buch schreiben – braucht die drei Dateien `<buch>-buch.md`, `-variablen.md`, `-umschlag.md` (macht `setup`).\ Schritte: Titel, Autor usw. in der Variablen-Datei › Text in der Buch-Datei › `s` schnell, Lese-PDF ansehen › Trennungen am Seitenende mit `//Wort` verhindern › `f` Buchdruck vor dem Druck · `k` komplett = alles mit Booklet, Leseprobe und Korrektur (zum Weitergeben und Gegenlesen).\ → Ein neues Buch anlegen

Teile und Kapitel – Überschriften in der Buch-Datei: `# Teil 1|Titel|Untertitel`, `## Kapitel`, `### Zwischentitel`.\ Schritte: Teil-Zeile (neue Seite mit Teil-Seite) › darunter Kapitel mit `##` › `s` schnell.\ → Aufbau eines Buchs

Geschichten als eigene Dateien – Ordner `geschichten/`, im Buch eine Zeile `@@name`.\ Schritte: Menü `g` → `n` neue Geschichte › schreiben › `g` → `b` fehlende ins Buch › `s` schnell.\ → Geschichten sammeln

Ein Inhaltsverzeichnis – `## @CONTENTS` in der Buch-Datei (neue Bücher haben es).\ Schritte: Kapitel mit `##` schreiben › `s` schnell › Tiefe und Abstände unter `### Inhaltsverzeichnis` in der Variablen-Datei.\ → Inhaltsverzeichnis gestalten

Ein Stichwortverzeichnis – `{stichworte}: ja`, eine Zeile `@INDEX`, die Liste `stichworte-<buch>.txt`.\ Schritte: `st` → `v` Vorschläge › `[+]` markieren › `u` übernehmen › `s` schnell.\ → Stichwortverzeichnis

Drucken lassen – eine Druckdatei in `druck/` mit dem Text des Coverrechners.\ Schritte: `f` Buchdruck › `co` zeigt die Seitenzahl › Coverrechner der Druckerei, Text unten einfügen › `f` Buchdruck › `bp` zeigt ✓ › hochladen.\ → Umschlag: Rücken und Seitenzahl

## Zum Kopieren

Die häufigsten Bausteine – mit «kopieren» übernehmen und in die Buch-MD oder in eine Geschichte einfügen.

Teil und Kapitel

```
# Teil 1|Titel des Teils|Untertitel

## Kapitel

### Zwischentitel

#### Kleiner Titel
```

Geschichte einbinden (eigene Zeile; mit `#####` erscheint sie in der Gliederung des Editors)

```
##### @@name-der-geschichte
```

Kopf einer Geschichte (wird nicht gedruckt)

```
## Titel der Geschichte
stand: idee
stichworte:
quelle:
notiz: stand = idee · entwurf · ueberarbeiten · fertig
```

Foto, kurz (eigenes Bild in `fotos/`; `beispiel-foto.jpg` hat jedes Buch (im Motor) – zum Ausprobieren)

```
#### @PICTURE Titel
datei: beispiel-foto.jpg
text: Bildunterschrift
```

Fotos – alle Möglichkeiten (einfügen, `sh build.sh schnell`, ansehen; danach `beispiel-foto.jpg` durch dein Foto ersetzen)

```
#### @PICTURE Bild 1 – volle Breite
datei: beispiel-foto.jpg
text: Bildunterschrift unter dem Foto
quelle: Foto: Vorname Nachname
alt: Was auf dem Bild zu sehen ist (für die Vorlesefunktion im E-Book)

Text nach Bild 1. Die erste Leerzeile oben beendet den Foto-Block.

#### @PICTURE-45-RIGHT Bild 2 – klein, Text fliesst links daneben
datei: beispiel-foto.jpg
text: Bild rechts, 45 mm breit

Dieser Absatz fliesst links neben Bild 2. Auch die nächsten Absätze fliessen daneben, bis das Bild zu Ende ist.

Noch ein Absatz neben dem Bild.

#### @PICTURE-45-LEFT Bild 3 – klein, Text fliesst rechts daneben
datei: beispiel-foto.jpg
text: Bild links, 45 mm breit

Dieser Absatz fliesst rechts neben Bild 3.

#### @UC-PICTURE-80 Bild 4 – nur in der Fassung UC
datei: beispiel-foto.jpg
text: Erscheint nur in der Fassung UC
```

Tabelle (CSV in `tabellen/`) · Satz mit Linie und Logo · neue Seite

```
@#name-der-tabelle

@DECORATE Ein Satz zwischen zwei Linien mit Logo.

@NEWPAGE
```

Text hervorheben (→ fett und kursiv)

```
Ein Satz mit **fettem Wort** und *kursivem Wort* mitten im Text.

@ASIDE Eine Randbemerkung: klein und kursiv.

@DECORATE-TEXT Ein Satz: kursiv, zentriert, ohne Linien.

@DECORATE Ein Satz: kursiv, zentriert, zwischen zwei Linien mit Logo.
```

Kapitel schön abschliessen

```
@DECORATE-ABOVE-REST Schön, dass du da bist. \
Herzlich, Name
```

Nur in der Fassung UC (eine Zeile: Vorsilbe `@UC-…`)

```
@UC
Dieser Text steht nur in der Fassung UC.
@END

@UC-SPACER-14
```

## Schreiben

Die Regel – vier Formen, je nach Aufgabe:

Form | Wofür | Beispiel
Markdown | Text: Absatz, Zeilenumbruch, fett, kursiv, Liste, Titel | `\` am Zeilenende · `**fett**` · `*kursiv*` · `- Punkt`
`@BEFEHL Text` | eine Zeile, eine Wirkung – alles, was pureSATZ ist, beginnt mit `@` | `@NEWPAGE-40`, `@HEADER Ecuador`, `@DECORATE Satz`
`## @…` / `#### @…` | Titelei-Seite (`##`) bzw. Element mit Angaben darunter (`####`, Ende = Leerzeile); steht in der Gliederung des Editors | `## @IMPRINT`, `#### @PICTURE Sommer`
`@BEREICH` … `@END` | Textbereich mit Anfang und Ende: nur in einer Fassung, umrahmt oder zusammenhaltend | `@UC`, `@UC-BLOCK Titel`, `@DECORATE-REST`

Bauplan eines Befehls (Fassung vorne und hinten, Grösse, Ort, Stil) und alle Befehle: → Befehle (@). Nur angeben, was vom Standard abweicht. → Gestalten: Ich will …

Im Text | Wirkung
`# Teil 1|Titel|Untertitel` (`|bild.jpg`) | neuer Teil mit Teil-Seite (optional eigenes Bild)
`# |Anhang|Untertitel` | Teil-Seite ohne Nummer, z. B. für den Anhang; darunter Kapitel mit `##` (Kopfzeile «Anhang · Kapitel»)
`# Titel` | Kapitel oberster Ebene, neue Seite (Anhang, Zeitstrahl, Über den Autor)
`## Kapitel` / `### Zwischentitel` / `#### Titel` | Kapitel (im Inhalt) / Zwischentitel / kleiner Titel. Wie tief ins Inhaltsverzeichnis: `{inhalt-tiefe}: 1–4` (Standard 2 = bis `##`)
`- Punkt` · `**fett**` · `*kursiv*` · `[Text](https://…)` | Liste · fett · kursiv · Link
`[→ Tabellen](#Tabellen)` | Verweis auf ein Kapitel im eigenen Buch: im PDF und E-Book klickbar, im Druck mit Seite («→ Tabellen, S. 23»). Nach `#` der Anfang der Überschrift, Leerzeichen als `-`
`1. Punkt` `2. Punkt` | nummerierte Aufzählung (zählt selbst: die erste Zahl ist der Start)
`  - Unterpunkt` | Unterpunkt, 2–4 Leerzeichen eingerückt (unter `-` und unter `1.`)
`3\. Mai war …` | Zahl mit Punkt am Zeilenanfang, aber keine Aufzählung
Leerzeile | neuer Absatz
`\` am Zeilenende | Zeilenumbruch im Absatz: die nächste Zeile gehört zum selben Absatz (in Variablen: `<br/>`)

Code: Ein Wort zwischen zwei Backticks (Taste neben dem Fragezeichen) steht in Code-Schrift und bleibt wörtlich – keine Variablen, kein fett; gut für Befehle und Dateinamen. Mehrere Zeilen: eine Zeile mit drei Backticks davor und eine danach – heller Kasten, jede Zeile genau wie getippt, in gleich breiter Schrift (DejaVu Sans Mono), damit Spalten untereinander stehen. Nur in einer Ausgabe: oben drei Backticks und `nur-uz` (bzw. `nur-normal`, `nur-druck` …) direkt dahinter.

Alle Befehle: nach Zweck und mit Bildern in Gestalten: Ich will …, alle auf einen Blick in Befehle (@).

Foto: beginnt mit `#### @PICTURE Titel` (steht so in der Gliederung des Editors), darunter die Angaben, eine pro Zeile. Die erste Leerzeile beendet das Foto. Im Namen: Breite in mm und `RIGHT`/`LEFT` (Text fliesst herum, Standard 45 mm), z. B. `#### @PICTURE-60-RIGHT Titel`. `#### @UC-PICTURE Titel` = nur in der Fassung UC.

```
#### @PICTURE-60 Sommer
datei: sommer-1980.jpg     Bild im Ordner fotos/ (Grösse: fotos/readme.txt)
text: Bildunterschrift     (optional)
quelle: Foto: Max Muster   (optional) erscheint im Bildnachweis im Anhang
alt: Kind auf rotem Dreirad (optional) Beschreibung fürs E-Book (Vorlesefunktion); sonst gilt text:
ausschnitt: oben           (optional, nur mit foto-format) was beim Zuschneiden bleibt: oben, unten, links, rechts

Hier geht der Text weiter.
```

Eine Zeile ohne bekanntes Feld (z. B. `Vorschlag: …`) erscheint im Entwurf im Kasten, solange das Foto fehlt.

Titelei: Titelseite, Impressum, Hinweis und Widmung stehen als eigene Abschnitte:

```
## @TITLE
{titel}
{untertitel}
{titel-zusatz}               weitere Zeilen werden mit « · » an den Untertitel gehängt

## @IMPRINT
                             leer lassen: der Motor setzt die Zeilen je Ausgabe selbst ein (siehe unten)

## @NOTICE
Unten im Impressum, mit Abstand (z. B. «ersetzt keine Beratung»).

## @DEDICATION
Im Druck allein auf der rechten Seite gegenüber dem Impressum, im unteren Drittel; im Lese-PDF auf eigener Seite.
```

Impressum: Bleibt `## @IMPRINT` leer, setzt der Motor für jede Ausgabe ein: `© {jahr} {autor}` · `{website}` · `{impressum-herstellung}` · `{impressum-satz1}` · `{impressum-satz2}` · `{impressum-rechte}` · `{impressum-hinweis}` · `{impressum-kontakt}` · `{auflage}` · `ISBN {isbn}`. Leere Zeilen fallen weg (im Lese-PDF also Herstellung, Logo und ISBN). Die Werte stehen in der Variablen-Datei: gemeinsame unter `## Impressum`, die einer Ausgabe unter `## Ausgabe: …`. Eigene Zeilen unter `## @IMPRINT` gehen auch; dann gelten nur diese. Im Druck: Seite 2 links Impressum (oben das Logo aus `{impressum-logo}`), Seite 3 rechts Widmung. Im Lese-PDF: Titel allein, danach Impressum auf eigener Seite unten.

Auflage: `{auflage}: 1. Auflage 2026` steht über der ISBN. Bei Print-on-Demand bleibt sie bei kleinen Korrekturen gleich; erst bei spürbar geändertem Inhalt z. B. `2., überarbeitete Auflage 2028` (dann meist neue ISBN). Nur in einer Fassung: `{auflage-uz}:` leer = dort keine Auflage-Zeile.

Satz und Begleitung: `{impressum-satz1}` und `{impressum-satz2}` sind zwei freie Zeilen direkt unter der Herstellung, z. B. `{impressum-satz1}: Gesetzt mit pureSATZ · github.com/tgsteiger/pureSATZ` (Vorgabe in neuen Büchern) und `{impressum-satz2}: LLM Begleitung: …`. Sie stehen in allen Ausgaben (Lese-PDF, Druck, E-Book, Leseprobe …); leer = Zeile fällt weg.

## Text hervorheben: fett und kursiv

Suchwörter: fett, kursiv, hervorheben, betonen, Absatzanfang, Pseudo-Block. Bausteine: Zum Kopieren · ← Ich will …

Steuerzeichen | Wirkung
`**Wort**` | fett, mitten im Text (PDF und E-Book)
`**Tantra.** Seit …` (Fett ganz am Absatzanfang oder Listenpunkt) | Stichwort-Absatz («Pseudo-Block»): im Druck und Lese-PDF farbig und/oder in Kapitälchen – Menü `in` Gestaltung … (`fb` blau · `fg` gold · `fs` schwarz · `fk1`/`fk0` Kapitälchen) oder `{fett-anfang-farbe}` / `{fett-anfang-stil}`. Fett mitten im Satz bleibt schwarz
`*Wort*` | kursiv, mitten im Text
`text:` beim Foto | Bildunterschrift, automatisch kursiv

Ein Zeichen davor (Lotus oder ◆): `{fett-anfang-zeichen}: logo` bzw. `◆` – siehe Variablen. Sätze kursiv und zentriert, mit oder ohne Linie und Logo (`@DECORATE …`), Randbemerkung (`@ASIDE`): Gestalten: Ich will …. Tipp: Fett sparsam einsetzen. Eine Leerzeile vor einem kurzen Satz betont oft schon genug.

## Suchen und Ersetzen mit Regex

Viele gleiche Änderungen auf einmal: im Editor Suchen und Ersetzen (Ctrl+H), Häkchen Regulärer Ausdruck setzen. `(…)` merkt sich einen Teil, im Ersetzen holt `\1` ihn zurück (VS Code und Kate: `$1`). Zuerst einmal «Suchen», dann «Alle ersetzen».

Was | Suchen | Ersetzen
Fett entfernen, Text behalten | `\*\*(.+?)\*\*` | `\1`
Fett nur mitten im Satz entfernen (Absatzanfang bleibt) | `(?<=\S )\*\*(.+?)\*\*` | `\1`
doppelte Leerzeichen | `  +` | ` ` (ein Leerzeichen)
Jahreszahl vor einem Punkt finden, z. B. «2018.» | `\b(19|20)\d\d\.` | – nur suchen

Wichtig: `.` `*` `(` `?` haben eine Bedeutung – als Zeichen mit `\` davor (`\.` = Punkt). Nach dem Ersetzen `s` bauen und kurz anschauen.

## Bilder und Fotos

← Gestalten: Ich will … · Zum Kopieren

Ordner | Was | Format | Pixel (300 dpi: Breite in mm × 12)
`fotos/` | Fotos im Text (`#### @PICTURE`) | JPG, RGB (nicht CMYK) | ganze Breite A5: mind. 1400 · `@PICTURE-60`: 700 · `-RIGHT`: 500
`bilder/` | Porträt, Logo, Teil-Bilder | PNG, gern transparent | Porträt 600 × 600 · Teil-Bild 1200

Dateinamen ohne Leerzeichen und Umlaute, z. B. `sommer-1980.jpg`. Handyfotos sind ideal.

Das macht der Motor selbst: grosse Fotos auf 1800 Pixel verkleinern (`_bildcache/`, kleine PDFs, schneller Bau) · im Druck Transparenz auf Papierfarbe setzen (epubli) · fehlendes Foto: im Entwurf ein Kasten, im Druck nichts · `quelle:` kommt in den Bildnachweis · `sh build.sh pruefen` meldet Fotos, die im Druck unscharf würden.

Grösse: Ohne Angaben ist ein Foto so breit wie der Text und höchstens 75 mm hoch – ein Querformat wird also breit, ein Hochformat schmaler. Steht es am Seitenende, wird es etwas kleiner (bis 38 mm), damit keine Lücke bleibt.

Alle Fotos gleich gross (Variablen-Datei, Abschnitt «Fotos», alles freiwillig):

```
{foto-format}: 3:2        alle auf dasselbe Seitenverhältnis zuschneiden (4:3, 16:9, quadrat …)
{foto-breite}: 100        einheitliche Breite in mm (eine Zahl im Foto, z. B. @PICTURE-60, geht vor)
{foto-anpassen}: nein     am Seitenende nie verkleinern
```

Beim Zuschneiden bleibt die Mitte; pro Foto `ausschnitt: oben` (Köpfe!), `unten`, `links` oder `rechts`. Fotos mit `-RIGHT`/`-LEFT` werden nicht zugeschnitten. Das Original in `fotos/` bleibt immer unverändert.

Bilderverzeichnis / Tabellenverzeichnis: in der Variablen-Datei `{bilderverzeichnis}: ja` bzw. `{tabellenverzeichnis}: ja` – eine eigene Seite listet alle Fotos (Bildtext, sonst Titel) bzw. Tabellen (Titel = erste Zeile der CSV) mit Seitenzahl, vor dem Stichwortverzeichnis. An anderer Stelle: eigene Zeile `@LIST-PICTURES` bzw. `@LIST-TABLES`. Im E-Book ohne Seitenzahlen.

## Tabellen

← Gestalten: Ich will … · Zum Kopieren

Tabellen liegen als CSV im Ordner `tabellen/` und werden mit einer eigenen Zeile `@#name` eingebunden. Beispiel: `tabellen/muster.csv`, im Demo-Kapitel mit `@#muster` («Eine Tabelle»).

```
sh neu.sh tabelle "Behandlungen pro Jahr"   # legt tabellen/behandlungen-pro-jahr.csv an (Windows: neu.bat tabelle "…")
```

```
Behandlungen pro Jahr                  ← Zeile 1: Bezeichnung (steht über der Tabelle)
Jahr;Emotionscode;Body Code;Total      ← Zeile 2: Spaltenüberschriften
2018;40;12;52                          ← ab Zeile 3: Werte
Quelle: eigene Praxisstatistik         ← optional: letzte Zeile, klein darunter
```

- Bearbeiten mit LibreOffice: öffnen, ändern, Speichern unter → Text CSV, Feldtrenner `;`, Zeichensatz UTF-8. Trenner `;` oder `,` erkennt pureSATZ selbst. Gedruckt werden nur die Werte.
- Im Buch: `@#behandlungen-pro-jahr` (auch `@# name`), auch in einer Geschichte. In Zellen gehen `**fett**` und `{variablen}`. Zahlen stehen rechtsbündig, lange Tabellen gehen über mehrere Seiten (Kopfzeile wiederholt sich).
- Zu breit? pureSATZ bricht zuerst Text in den Zellen um, verkleinert dann die Schrift (bis 7.5 pt) und stellt die Tabelle notfalls quer auf eine eigene Seite (um 90° gedreht, das Buch zum Lesen drehen). Selbst bestimmen: `@#name quer` (immer quer) oder `@#name hoch` (nie quer). Im E-Book wird nie gedreht – breite Tabellen lassen sich dort seitlich verschieben.
- Nur in einer Ausgabe: `@UC` / `@#name` / `@END`.
- `sh build.sh pruefen` meldet fehlende Tabellen (mit Vorschlag bei Tippfehlern) und Zeilen mit zu vielen Werten.

## Geschichten sammeln (freiwillig)

← Gestalten: Ich will … · Zum Kopieren

Statt alles in die eine Buchdatei zu schreiben, kann jede Geschichte eine eigene Datei im Ordner `geschichten/` sein. Das Buch bindet sie mit einer Zeile `@@name` ein (gleich: `##### @@name` – dann zeigt der Editor sie in der Gliederung). Ohne `geschichten/` und ohne `@@` ist das Buch eine einzige Buchdatei.

```
sh neu.sh "Schutzschild hoch!"     # legt geschichten/schutzschild-hoch.md an (Windows: neu.bat "…")
sh neu.sh                          # Übersicht: Stand, Wörter, im Buch ja/nein
sh build.sh geschichten            # Sammel-PDF aller Geschichten (normal) · «geschichten uz» auch unzensiert
```

Eine Geschichte (`geschichten/schutzschild-hoch.md`):

```
## Schutzschild hoch!
stand: entwurf
stichworte: Emotionscode, Schutz
quelle: Praxis 2018

Text, wie im Buch: Absätze, **fett**, @DECORATE-Sätze, @-Bereiche, Fotos, {variablen}.
```

- Die Zeilen unter dem Titel sind freiwillig und werden nicht gedruckt; `notiz:` (beliebig oft) für eigene Bemerkungen. `stand`: idee · entwurf · ueberarbeiten · fertig – nur für die Übersicht, wirkt nicht auf den Druck. `stichworte` kommen automatisch ins Stichwortverzeichnis. `quelle` ist eine Notiz für dich.
- Einbinden: in der Buchdatei eine eigene Zeile `@@schutzschild-hoch` (Name = Dateiname ohne .md). Die Reihenfolge der `@@`-Zeilen ist die Reihenfolge im Buch. In `@UC` … `@END` gesetzt erscheint die Geschichte nur in der Fassung UC (die Geschichte selbst darf dann keine eigenen `@…`-Bereiche haben).
- Mit dem Menü ins Buch: `g` → `b` setzt fehlende Geschichten (`@@`) und Tabellen (`@#`) in einen Block `## Noch einordnen` (nach der letzten `@@`-Zeile). Zeilen an ihren Platz schieben, Block löschen. Deine Reihenfolge im Buch bleibt immer. Neues Buch mit Demo-Inhalt: `b` fragt, ob Vorwort und Teil 1 der Demo durch deine Geschichten ersetzt werden (Titelei, Anhang, Über den Autor, Danke bleiben). Danach `s` schnell und `p` = deine Geschichten als Buch.
- Reihenfolge überall (Liste, Block, Sammel-PDF): zuerst wie im Buch, dann wie angelegt.
- Alle in einer Datei (z. B. für eine KI): `g` → `a` schreibt `geschichten-alle.md`, ändern, speichern, nochmals `g` → `a` holt alles zurück in die Einzeldateien (vorher Sicherung). Die Zeilen `@@@ name` nicht ändern. Solange die Datei existiert, sind die Einzeldateien im Menü gesperrt.
- Übersicht: Bei jedem Bau und bei `sh neu.sh` entsteht `geschichten-uebersicht.html` (im Browser öffnen: Fortschrittsbalken, Tabelle zum Sortieren und Filtern, Kanban-Ansicht) und `geschichten/UEBERSICHT.md`. Beide werden immer neu erzeugt und kommen nicht zu GitHub.
- Prüfung: `sh build.sh pruefen` meldet `@@`-Verweise ohne Datei (mit Vorschlag bei Tippfehlern), Geschichten, die noch nicht im Buch sind, und doppelt eingebundene. Fehler zeigen die richtige Datei («geschichten/schutzschild-hoch.md, Zeile 7: …»). md-history/ und Sicherung nehmen die Geschichten mit.

## Personen im Buch: Gegenlesen

Wer im Buch vorkommt, soll seine Stellen vorher lesen dürfen. pureSATZ findet die Personen, zeigt Seite und Zeile (zum Anstreichen im Probedruck) und stellt pro Person ein PDF zum Gegenlesen zusammen. Neu gebaut wird dabei nichts: gesucht wird in den fertigen Lese-PDFs, das dauert Sekunden.

```
sh build.sh personen          # 1. Personen finden → personen-seiten.txt
                              # 2. personen-seiten.txt korrigieren und speichern
sh build.sh personen Thomas   # 3. check_Thomas_Gegenlesen.pdf (und …_Gegenlesen-uz.pdf)
```

personen-seiten.txt (im Buchordner) ist Ergebnis und Eingabe zugleich:

```
# PERSONEN UND SEITEN – Mein Buch · 24.10.2026 22:40
> Begriffe derselben Person in eine Zeile, mit | getrennt. Der erste ist der Name (für die Datei).
> normal: / uz: = Seiten fürs Check-PDF – eigene Seiten einfach dazuschreiben, z. B. normal: 44-45,47,55
> Zeilen mit > schreibt pureSATZ jedes Mal neu: S. = gedruckte Seite, Z. = Zeile (wie im Korrektur-PDF).
> Dir fehlt ein Name oder Begriff? Als eigene Zeile hinzufügen und sh build.sh personen nochmals aufrufen.
$ sh build.sh personen   (Seiten neu, nach dem Korrigieren)
$ sh build.sh personen Thomas   (check_Thomas_Gegenlesen.pdf)

# GEFUNDENE PERSONEN UND BEGRIFFE

Thomas | Thom | Autor | Techniker
normal: 112-113,115
uz: 118
> 4 Stellen gefunden
> normal: S. 112 Z. 8 · S. 113 Z. 2, 17
> uz: S. 118 Z. 4

# KEINE PERSONEN
> nicht mehr vorschlagen – Zeile löschen = wieder vorschlagen
--- Ecuador
```

- Wichtig sind nur die Zeilen ganz links: Begriffe derselben Person mit `|` in eine Zeile nehmen, der erste gibt den Dateinamen. `--- Wort` (unter «KEINE PERSONEN») = keine Person, nicht mehr vorschlagen (`--- MusterName` ist nur ein Beispiel). Eine ganz gelöschte Zeile kommt beim nächsten Mal wieder als Vorschlag. Eine eigene Zeile mit einem Namen, den der Motor nicht kennt, geht auch. Datei löschen = alles beginnt neu.
- `normal:` / `uz:` = die Seiten fürs Check-PDF. Eigene Seiten einfach dazuschreiben, mit Komma und Bereichen: `normal: 44-45,47,49-52`. Sie bleiben beim nächsten Lauf stehen (der Motor vergleicht mit den gefundenen Seiten in der `>`-Zeile); gefundene Seiten berechnet er jedes Mal neu. Nach einem Umbau eigene Seiten selbst prüfen. Ohne Fassung UC gibt es nur `normal:`. (Alte Zeilen `+ normal: 45` gehen weiter.)
- `>`-Zeilen schreibt der Motor: zuerst die Anzahl («4 Stellen gefunden» bzw. «kommt nicht vor»), dann Seite und Zeile jeder Fundstelle. Ganzes Kapitel: Steht ein Begriff im Kapiteltitel (z. B. «Ecuador» in «Ecuador und das runde Rad»), kommen alle Seiten dieses Kapitels dazu.
- Die Kopfzeile jeder Seite («Teil · Kapitel») zählt nicht als Fundstelle.
- Die `>`-Zeilen und Seiten schreibt der Motor bei jedem `sh build.sh personen` neu. Deine Namenszeilen bleiben, neu Gefundenes kommt unten dazu. Vorgeschlagen werden Vornamen, Rollen (Vater, Tochter, Nachbarin …) und Stichwörter mit Vornamen – der eigene Vorname (`{autor}`) nicht. Das Stichwortverzeichnis zählt nicht mit.
- S. = gedruckte Seite – gleich im Lese-PDF, im Probedruck und in der Leseprobe. Z. = Zeile auf der Seite, gezählt wie im Korrektur-PDF (die Kopfzeile ist Zeile 1); bei Fotos und Titeln ±1.
- Gegenlesen: `sh build.sh personen Thomas` sucht alle Begriffe der Zeile «Thomas» frisch und macht wie die Leseprobe Umschlag, Titelei, die Seiten und eine Schlussseite «Danke fürs Gegenlesen» – alles im Format des Korrektur-PDFs: A4, Zeilennummern links, Notizlinien rechts. Die Stellen der Person sind links mit einem roten ▶ und roter Zeilennummer markiert. So kommt die Rückmeldung als «S. 41, Z. 7: …». Massgebend ist die Seitenzahl unten auf der Buchseite (oben rechts zählt die Datei: «Seite 3 / 9»). Kommt die Person nur in einer Fassung vor, entsteht nur dieses PDF. Die Zeilen `{leseprobe-seiten…}` lassen sich auch in die Variablen kopieren (dann `sh build.sh leseprobe`).
- Sind die Texte neuer als das Lese-PDF, kommt ein Hinweis: zuerst `sh build.sh final`.

## Korrekturlesen mit KI

Eine KI findet Tippfehler, doppelte Wörter und holprige Sätze. Ein Lektorat durch einen Menschen ersetzt sie nicht.

- Ein Kapitel nach dem anderen geben, nicht das ganze Buch – sonst übersieht die KI vieles.
- Klar sagen, was du willst, z. B.: «Prüfe nur Rechtschreibung und Zeichensetzung (Schweizer Schreibweise: ss statt ß). Ändere keinen Stil. Liste jede Stelle als: alt → neu.»
- Vorschläge selber übernehmen, nicht den ganzen Text zurückkopieren. So bleibt deine Sprache, und die Befehle (`@…`, `{…}`) bleiben heil.
- Mehrere Durchgänge, jeder mit einem Ziel, am besten jeweils in einem neuen Chat:
- Rechtschreibung und Zeichensetzung
- Wiederholungen und Füllwörter
- Logik und roter Faden
- nochmals Rechtschreibung, nach allen Änderungen
- Nach jedem Durchgang `sh build.sh stand "KI-Durchgang 1"` – `sh build.sh aenderungen` zeigt danach, was sich geändert hat.

Für ein Lektorat auf Papier: `sh build.sh korrektur` (A4 mit Zeilennummern).

# Gestalten

## Gestalten: Ich will …

Die häufigsten Fälle beim Gestalten. Danach mit `s` (Menü) bzw. `sh build.sh schnell` ansehen. Ganze Bausteine: Zum Kopieren.

Klick auf einen Code = kopiert. Suchen: Taste `/`.

So sind alle Befehle gebaut: `@NAME-GRÖSSE-ORT Text` – alles vor dem ersten Leerzeichen ist der Befehl (gross geschrieben), danach kommt der Text. Zahlen sind immer mm. Angeben musst du nur, was vom Standard abweicht.

Ortswort | heisst
(keins) | hier im Text
`REST` | in die Mitte des Rests der Seite, danach neue Seite
`BOTTOM` | unten auf die Seite (`BOTTOM-34` = 34 mm über dem Ende des Textes), danach neue Seite
`PAGE` | auf eine eigene Seite
`GAP` | in die Lücke vor der nächsten Überschrift
`RIGHT` · `LEFT` | daneben, der Text fliesst herum

### Text

Ich will … | So
Text hervorheben | `**fett**` · `*kursiv*` mitten im Text. → fett und kursiv
eine Zeile umbrechen, ohne neuen Absatz | `\` am Zeilenende (in Variablen: `<br/>`)
eine Randbemerkung | `@ASIDE Satz` (klein, kursiv, eingerückt) · nur in UC als Randbemerkung, in normal als Absatz: `@ASIDE-UC Satz`
einen Zwischentitel | `### Titel`, kleiner `#### Titel` (ins Inhaltsverzeichnis mit `{inhalt-tiefe}: 3` bzw. `4`)
eine Aufzählung | `- Punkt` oder `1. Schritt`, Unterpunkt zwei Leerzeichen eingerückt

### Sätze mit Linie und Logo (DECORATE)

Ich will … | So
einen Satz zwischen zwei Linien mit Logo, der Text geht danach weiter | `@DECORATE Satz`
denselben Satz ohne Linien | `@DECORATE-TEXT Satz`
einen Satz ganz unten auf der Seite (z. B. ein Hinweis) | `@DECORATE-TEXT-BOTTOM Satz`
einen Satz allein auf einer Seite | `@DECORATE-PAGE Satz` (in der Titelei: `## @DECORATE-PAGE Satz`)
nur Linie mit Logo, ohne Text | `@DECORATE-LOGO`

### Ein Kapitel schön abschliessen

Ich will … | So
einen Satz mitten in den Rest der Seite, danach neue Seite | `@DECORATE-REST Satz`
mehrere Absätze so | `@DECORATE-REST` … `@END`
einen Schlusssatz mit Linie nur oben | `@DECORATE-ABOVE-REST Satz`
den Schlusssatz auf beiden Seiten einer Doppelseite gleich hoch | `@DECORATE-ABOVE-BOTTOM-34 Satz` – Oberkante 34 mm über dem Ende des Textes. Auf beiden Seiten dieselbe Zahl; reicht der Platz nicht, setzt der Motor mittig
die Schrift wie der Fliesstext statt kursiv | am Befehl `-UPRIGHT` (in der Hauptfarbe: `-UPRIGHT-MAIN`), z. B. `@DECORATE-REST-UPRIGHT` · für das ganze Buch: `{decorate-stil}`

Zeilenumbruch im Satz mit `\` am Zeilenende, z. B. `@DECORATE-ABOVE-REST Schön, dass du da bist. \` und darunter `Herzlich, Name`.

### Logo

Ich will … | So
das Logo im Text | `@LOGO-12` (12 mm breit)
das Logo in die Lücke vor der nächsten Überschrift (ohne eigenen Platz) | `@LOGO-6-GAP`
das Logo mitten in den Rest der Seite, danach neue Seite | `@LOGO-10-REST`
das Logo unten auf die Seite, danach neue Seite | `@LOGO-10-BOTTOM`
ein eigenes Logo | in der Variablen-Datei `{logo}: mein-logo.png` (Bild in `bilder/`), hell: `{logo-light}`

### Seiten und Abstand

Ich will … | So
eine neue Seite | `@NEWPAGE` (im Druck immer rechts: `@NEWPAGE-RIGHT`)
eine neue Seite nur, wenn unten zu wenig Platz bleibt | `@NEWPAGE-60` (weniger als 60 mm frei) – gut vor einem Foto oder Zwischentitel
mehr Abstand | `@SPACER-8` (mm). Mehrere Leerzeilen geben keinen Abstand
einen Abschnitt nie trennen | `@KEEP-TOGETHER` … `@END`
den Inhalt einer Seite senkrecht in die Mitte | `@PAGE-CENTER` (wirkt beim Bauen mit `k`)
in der Kopfzeile ein anderes Wort | `@HEADER Ecuador` … `@HEADER` (allein = wieder normal)

### Zwei Fassungen (normal und Unzensiert)

Ich will … | So
Text nur in einer Fassung | `@UC` … `@END` (nur Unzensiert) · `@NORMAL` … `@END`
einen Befehl nur in einer Fassung | Vorsilbe: `@UC-SPACER-14`, `@NORMAL-NEWPAGE`, `#### @UC-PICTURE Titel`
einen Kasten «Unzensiert» mit Titel | `@UC-BLOCK Titel` … `@END`
Text nur im E-Book, nur im Druck, nur im Lese-PDF | `@EBOOK` · `@PRINT` · `@SCREEN` … `@END`

### Noch offen

Ich will … | So
eine Stelle, über die ich noch nicht entschieden habe | `@DRAFT` … `@END` – mit `s` gelb markiert, mit `f` normal gedruckt
eine Notiz, die nie gedruckt wird | `@NOTE Titel` … `@END` (in einer Geschichte: Zeile `notiz: …`)

### Bilder, Tabellen, QR

Ich will … | So
ein Foto | `#### @PICTURE Titel`, darunter `datei: bild.jpg` und `text: Bildtext` – eine Leerzeile beendet das Foto. → alle Angaben
das Foto 60 mm breit | `#### @PICTURE-60 Titel`
ein Foto, das der Text umfliesst | `#### @PICTURE-40-RIGHT Titel` (oder `-LEFT`)
eine Tabelle | `@#name` (CSV im Ordner tabellen/) – Menü `t` → `n` legt sie an. → Tabellen
eine Geschichte einbinden | `##### @@name` – Menü `g` → `b` macht es selbst. → Geschichten
einen QR-Code | `@QR https://… | Text`, mehrere nebeneinander: `@QR a | Text ;; b | Text`
einen QR-Code rechts, der Text fliesst herum | `@QR-RIGHT url` direkt vor den Absatz (im E-Book weggelassen)
einen Zeitstrahl | `@TIMELINE` … `@END`, jede Zeile `1974 | Geboren`

### Aussehen des ganzen Buchs

Ich will … | So
einen grossen Anfangsbuchstaben am Kapitelanfang | Menü `ge` oder `{initial}: ja` in der Variablen-Datei. → Seitengestaltung
Absätze eingerückt statt mit Abstand | `{absatz-einzug}: ja`
den Druck in CMYK (z. B. tredition) | in der Druckdatei `{farbmodus}: cmyk`. → RGB oder CMYK
den Strichcode mit Goldrahmen oder Bergkette | in der Druckdatei `{isbn-rahmen}: berge` oder `gold`. → Druckangaben
sehen, ob es passt | Menü `s` (schnell) – für den Druck: `f` (final)

Alle Befehle auf einen Blick: Hilfe «Befehle (@)».

## Aufbau eines Buchs: Seite für Seite

Ein Buch beginnt mit einer rechten Seite (ungerade Seitenzahl). Den Anfang – die Titelei – setzt pureSATZ aus diesen Zeilen der Buch-MD:

Seite | Inhalt | In der Buch-MD
1 (rechts) | Titel, Untertitel, Autor | `## @TITLE`
2 (links) | Impressum: ©, Druckerei, Kontakt, ISBN | `## @IMPRINT` – setzt sich selbst zusammen
3 (rechts) | Widmung im unteren Drittel (freiwillig) | `## @DEDICATION`
danach | ein Satz allein auf einer Seite (freiwillig) | `## @DECORATE-PAGE Satz`
danach | Inhaltsverzeichnis | `## @CONTENTS`
danach | Vorwort, dann Teil 1 | `## Vorwort` · `# Teil 1|Titel|Untertitel`

Gut zu wissen:

- Ein Kapitel soll auf einer rechten Seite beginnen: `@NEWPAGE-RIGHT` davor.
- Teile beginnen schön auf einer rechten Seite. Nach `f` zeigt der Druckbericht «Teile rechts» (✗ = links), Menü `ds` alle Doppelseiten als Bild (`00-Doppelseiten-normal.png` / `-uz.png`, grün = rechts, rot = links). Ausgleichen von Hand: eine Zierseite (`@DECORATE-PAGE Satz`) im Abschnitt davor oder kürzen – jede Seite mehr oder weniger kippt alle folgenden Teile. pureSATZ fügt nichts selbst ein.
- Die Druckerei will eine gerade Seitenzahl (epubli: dazu die letzte Seite frei für den Strichcode). pureSATZ füllt am Schluss selbst mit leeren Seiten auf; `sh build.sh final` zeigt die Seitenbilanz.
- In den Word-Vorlagen der Druckereien macht man das von Hand – Leerseiten, weisse Kästen über Seitenzahlen, Abschnittswechsel. In pureSATZ ist das nicht nötig.
- Schöner Kapitelanfang: `{initial}: ja` (grosser Anfangsbuchstabe), siehe «Seitengestaltung».

## Variablen

- In der Variablen-Datei `{titel}: …`, im Buch und im Umschlag `{titel}` – derselbe Name an beiden Stellen.
- `name-normal` / `name-uz`: Wert je Ausgabe. `{name}` nimmt automatisch den richtigen.
- Eine Zeile, in der eine Variable leer ist, fällt weg.
- `format`: `a5` · `taschenbuch` · `sachbuch` · `a4` · `quadrat` (Masse laut epubli) oder eigenes Mass `150 x 215` (mm)
- `## Ausgabe: …`: Werte nur für diese Ausgabe (siehe «Ausgaben»)
- `logo`: eigenes Logo des Buchs (sonst der Standard-Lotus), `logo-light`: helle Fassung
- `# LAYOUT`: `farbschema`, `farbe-haupt`, `farbe-akzent` …, `schrift-text`, `schrift-titel`, `schriftgroesse`, `blocksatz`

Alle Variablen der Vorlage auf einen Blick (Erklärungen auch direkt in der Variablen-Datei):

Bereich | Variablen
Buch | `titel`, `untertitel`, `autor`, `website`, `ort`, `jahr`, `auflage`, `stand`, `format`
Zwei Ausgaben | `zweite-ausgabe` (ja/nein), `ausgabe-name-normal` / `-uz`, `titel-zusatz-normal` / `-uz` (Zeile unter dem Untertitel, je Ausgabe), `stempel-uz` (z. B. UNZENSIERT), `block-hinweis`, `block-kopf` (Wort oben im Kasten der zweiten Ausgabe, Standard: wie der Stempel)
Impressum | `impressum-rechte`, `impressum-kontakt`
Ausgabe: … | `druck-datei`, `isbn`, `preis`, `impressum-herstellung`, `impressum-kontakt`, `impressum-logo`, `erstellen` (nur E-Book)
E-Book | `ebook-epub2` (ja = zusätzlich EPUB 2), `ebook-rueckseite` (bild / text / nein), `ebook-barrierefreiheit`, `farbe-akzent-ebook`, `ebook-id` bzw. `buch-id` (feste Kennung des E-Books; leer = Website/Titel)
Shop | `shop-beschreibung`, `shop-schlagwoerter`, `shop-kategorie`, `shop-link`, `sprache` (Standard `de`, steht in den Shop-Angaben)
Leseprobe | `leseprobe`, `leseprobe-seiten`, `leseprobe-seiten-uz`, `leseprobe-text`, `leseprobe-anhang`, `leseprobe-wechsel` + `leseprobe-wechsel-leer` (zweite Leseprobe ab Datum), `leseprobe-schlank` (ja · nein)
Technik | `kurz-normal` / `-uz` (Kürzel vorne an den Druckdateien, z. B. L123), `datei-normal` / `-uz` (Name der Lese-PDFs und E-Books), `ordner-normal` / `-uz` (Ausgabeordner)
Weiteres | `stichworte`, `stichworte-gruppen` (zusammen · fortlaufend), `bilderverzeichnis`, `tabellenverzeichnis` (ja · nein), `trennstellen` (Welt|anschauung), `silbentrennung` (ja · nein · Zahl: automatisch mit pyphen, Standard ab 10 Buchstaben; Menü `tr`), `logo`, `logo-light`, `initial` (ja · titel · nein), `initial-farbe` (akzent · haupt · text · ueberschrift), `fett-anfang-farbe` (leer · haupt · akzent: Fett ganz am Absatzanfang farbig, z. B. «Tantra. Seit …»), `fett-anfang-stil` (leer · kapitaelchen), `decorate-stil` (zitat = kursiv, Standard · blau · aufrecht), `qr-farbe` (leer = schwarz · haupt = blau; Gold zu schwach, mit dem Handy prüfen), `fett-anfang-zeichen` (leer · logo = Logo · ein Zeichen wie ◆ · bild.png), `initial-stufen` (2 · 3 · 4), `initial-stil` (normal · rand · feld), `initial-zeilen` (0 · 1 · 2 · 3 · 4), `initial-schrift` (fett · cinzel · uncial · fraktur · datei.ttf), `kapitaelchen` (ja · nein), `absatz-einzug` (ja · nein), `liste-blocksatz` (nein · ja: Listen im Blocksatz), `seitenausgleich` (nein = Standard wie im Buchsatz: letzte Seite vor Teil/Mittel-Block oben, Rest unten frei · ja = freien Platz auf Abstände verteilen und Seite zentrieren; einzelne Seite mittig immer mit `@PAGE-CENTER`), `absatz-mitnehmen` (nein · ja: steht vor einem Seitenwechsel nur ein einzeiliger Absatz allein auf der Seite, geht der Absatz davor mit; wirkt mit `f`/`k`), `kopfzeile` (ohne-autor · autor · wechselnd), `foto-format`, `md-history-behalten`, `bildschirm-dunkler`, `mockup-hintergrund`
Sicherung | `sicherung-lokal`, `sicherung-cloud`, `sicherung-behalten`
Layout | `farbschema`, `farbe-text`, `farbe-leise`, `farbe-haupt`, `farbe-akzent`, `farbe-papier`, `farbe-kasten`, `farbe-stempel`, `schrift-text`, `schrift-titel`, `schriftgroesse`, `zeilenabstand`, `blocksatz` · Inhaltsverzeichnis: `inhalt-tiefe`, `inhalt-dichte`, `inhalt-teile`, `inhalt-punkte`, `inhalt-schrift`

Rückenbreite: steht in der Plattform-Datei (siehe «Plattform-Dateien», Coverrechner).

## Farbschemas

Unter `## Farben` stehen mehrere Farbschemas; eine Zahl wählt, welches gilt – für alle Ausgaben:

```
## Farben
{farbschema}: 2

### Farbschema 1: Standard
{farbe-text}: #2E2A26
{farbe-leise}: #6E655C
…                                alle Farben
### Farbschema 2: dunkler für den Druck
{farbe-text}: #1A1714
{farbe-leise}: #4E4741          nur was anders ist
```

Schema 1 ist immer die Grundlage; das gewählte Schema ersetzt nur die Werte, die darin stehen. Andere Schemas werden übergangen. Ausprobieren: Zahl ändern, `sh build.sh nur-pdf`, PDF ansehen (vorher das alte PDF unter anderem Namen sichern – jeder Bau überschreibt es). Zurück auf `1`: beim nächsten Bau ist alles wie vorher. Der Bau zeigt am Anfang und am Ende, welches gilt (z. B. «Farben: Farbschema 2: dunkler für den Druck»). Fehlt das gewählte Schema, meldet der Bau «Farbschema … fehlt – nehme Schema 1». Ohne `{farbschema}` gelten die `{farbe-…}`-Zeilen direkt unter `## Farben`.

## Farben und Aussehen auf einen Blick

Suchwörter: Farbe, Aussehen, blau, gold, Gestaltung. Fast alles im Menü `ge` Gestaltung … – `o` öffnet dort die Variablen-Datei.

Was | Variable | Werte | Menü `ge`
alle Farben auf einmal | `{farbschema}` | 1 · 2 · 3 (Schemas unter `## Farben`) | `sc1` `sc2` `sc3`
Überschriften, Links im Text | `{farbe-haupt}` | #RRGGBB (Blau) | – (im Farbschema)
Gold: Zierlinien, Jahre, Links | `{farbe-akzent}` | #RRGGBB | – (im Farbschema)
Fliesstext, Kopfzeile | `{farbe-text}`, `{farbe-leise}` | #RRGGBB | – (im Farbschema)
Initial am Kapitelanfang | `{initial}`, `{initial-farbe}` … | ja · titel · nein / akzent · haupt · text | `0`–`4` `ti` · `g` `b` `s` `ü`
Fett am Absatzanfang («Tantra. …») | `{fett-anfang-farbe}`, `{fett-anfang-stil}` | haupt · akzent · leer / kapitaelchen | `fb` `fg` `fs` · `fk1` `fk0`
Schrift der DECORATE-Sätze | `{decorate-stil}` | zitat · blau · aufrecht | `mz` `mb` `ma`
QR-Codes | `{qr-farbe}` | haupt · leer (schwarz) | `qb` `qs`

Danach `v` (Vorschau) oder `s` bauen. Farben am Bildschirm nur grob beurteilen – der Probedruck zählt.

## Seitengestaltung: Initial, Einzug, Listen, Trennung

Neue Seite, Abstand, Logo und Linie: Gestalten: Ich will …. Nach einer Änderung `sh build.sh schnell` und ansehen.

Ich will … | So
einen grossen Anfangsbuchstaben am Kapitelanfang (Initial, drei Zeilen hoch) | Menü `ge` Gestaltung … (wo, Schrift, Farbe, Kapitälchen, Vorschau) oder `{initial}: ja` – Farbe: `{initial-farbe}: akzent` (Gold), `haupt` (Blau wie die Überschriften) oder `text` (Schwarz). Ist der erste Absatz kürzer als drei Zeilen, läuft der nächste daneben weiter; folgt gleich ein Titel oder Foto, beginnt das Kapitel ohne Initial
den ersten Buchstaben des Kapiteltitels hervorheben (statt eines Initials im Text) | `{initial}: titel` – Buchstabe 1,45-mal so gross wie die Überschrift, welche Stufen: `{initial-stufen}: 2` (Kapitel `##`, Standard), `2 3` oder `2 3 4` (nie `#`, die Teil-Seite), Farbe `{initial-farbe}` (`ueberschrift` = jede Stufe in ihrer eigenen Farbe), Schrift `{initial-schrift}` (leer = Titelschrift, z. B. `cinzel`). Seitenzahl kann sich um 1–2 ändern → Coverrechner prüfen
das Initial anders: im Rand, im Feld, grösser, fett oder in einer Zierschrift | `{initial-stil}: rand` (links im Rand, Text volle Breite) oder `feld` (helles Feld mit Goldrahmen) · `{initial-zeilen}:` `1` erhöht (steht auf der ersten Zeile und ragt nach oben, Text in voller Breite) · `2` · `3` · `4` · `0` = aus · `{initial-schrift}: fett` · Ä, Ö, Ü werden etwas kleiner gesetzt, damit die Punkte nicht an den Titel stossen · Zierschrift aus dem Motor: `cinzel` (klassisch), `uncial` (keltisch, kleiner), `fraktur` (das I sieht aus wie ein J) · oder eine eigene TTF-Datei aus `fonts/` im Buch (frei z. B. auf fonts.google.com)
die ersten Wörter jedes Kapitels in Kapitälchen | `{kapitaelchen}: ja` – mit oder ohne Initial
Absätze eingerückt statt mit Abstand (wie viele Romane) | `{absatz-einzug}: ja` – der erste Absatz nach einem Titel bleibt bündig
Listen (• und 1.) im Blocksatz wie der Fliesstext | `{liste-blocksatz}: ja` – Standard `nein` = linksbündig; Randbemerkungen (`@ASIDE`) bleiben linksbündig
auf einer Doppelseite zwei Sätze gleich hoch stellen (links und rechts) | Am Seitenende (Abschluss): auf beiden Seiten `@DECORATE-ABOVE-BOTTOM-34 Satz` – Oberkante steht 34 mm über dem Ende des Textes, auf beiden Seiten gleich (Zahl so wählen, dass auf beiden Seiten genug Platz ist; sonst setzt der Motor mittig). Mitten auf der Seite: im PDF messen, wie viel höher der eine Satz steht, und davor einen unsichtbaren Abstand einfügen: `@NORMAL-SPACER-9` (mm, nur in einer Fassung – die UZ bricht anders um). Erst ganz am Schluss machen: ändert sich davor noch Text, muss die Zahl nachgestellt werden
Grosse Lücken im Blocksatz, langes Wort wird nicht getrennt | Menü `tr` Trennstellen …: Wort mit `|` eintragen, wo getrennt werden darf, z. B. `Re|vi|ta|ler` (`-Revitaler` = entfernen) – oder direkt in der Variablen-Datei `{trennstellen}:`; danach `s` bauen. Automatische Silbentrennung läuft von selbst (ab 10 Buchstaben, Menü `tr`: Zahl ändern)
Ein Wort an einer Stelle nicht trennen (z. B. letzte Zeile vor dem Umblättern) | `//` direkt vor das Wort in der MD: `die //Geschichte` – nur in diesem Absatz wird das Wort nicht getrennt, es rutscht ganz in die nächste Zeile. Die `//` erscheinen nirgends (PDF, E-Book, Hörbuch). Danach `f` bauen

Wann umbrechen? Teile (`# Teil …`) und Kapitel oberster Ebene (`# Titel`) beginnen von selbst auf einer neuen Seite. Sonst erst umbrechen, wenn der Text fertig ist – jede Änderung verschiebt die Seiten. Lieber `@NEWPAGE-60` als `@NEWPAGE`: es wirkt nur, wenn es nötig ist.

Ruhig bleiben: nur ein Logo oder eine Linie pro Seite.

## Inhaltsverzeichnis gestalten

`## @CONTENTS` im Buch setzt es an diese Stelle. Die Werte stehen in der Variablen-Datei unter `### Inhaltsverzeichnis`.

Ich will … | So
mehr oder weniger Ebenen | `{inhalt-tiefe}: 1–4` (Standard 2 = bis `##`; 3 = auch `###`)
einen Teil nie von seinen Kapiteln trennen | `{inhalt-teile}: zusammen` (Standard `fortlaufend`)
eine Seite weniger | `{inhalt-dichte}: 0.95` (enger 0.92, normal 1) – nur das Inhaltsverzeichnis, der Text bleibt
ohne Punktlinie | `{inhalt-punkte}: nein`
grössere Schrift | `{inhalt-schrift}: 10` (Standard 9.3 Punkt)
eine Dankesseite oder ein Nachwort darin | als Kapitel `## Danke`
ein Bilder- oder Tabellenverzeichnis | `{bilderverzeichnis}: ja` · `{tabellenverzeichnis}: ja`

Nur ein, zwei Zeilen auf der letzten Seite? Zuerst `{inhalt-teile}: zusammen`, sonst `{inhalt-dichte}: 0.95`. Im E-Book entsteht das Inhaltsverzeichnis von selbst.

## Stichwortverzeichnis

← Gestalten: Ich will … · Zum Kopieren

Das Verzeichnis am Schluss des Buchs listet Begriffe mit ihren Seiten. Es braucht drei Dinge: `{stichworte}: ja` in der Variablen-Datei, eine eigene Zeile `@INDEX` in der Buchdatei (meist vor `@BACK-COVER`) und die Liste `stichworte-<buch>.txt`. Neue Bücher (auch das Hallo-Buch) haben alles schon, mit Beispielen aus dem Demo.

In 4 Schritten (Menü: `st` Stichworte …):

```
sh build.sh stichworte              # 1. prüft die drei Dinge, schreibt stichworte-vorschlag.txt
                                    # 2. in stichworte-vorschlag.txt: [ ] durch [+] oder [x] ersetzen
sh build.sh stichworte uebernehmen  # 3. alle markierten unten an stichworte-<buch>.txt anhängen
sh build.sh schnell                 # 4. bauen – das Verzeichnis steht am Schluss
```

stichworte-vorschlag.txt – Begriffe aus dem Text, die mindestens zweimal vorkommen, mit Häufigkeit:

```
[x] Emotionscode  (14)      steht schon in stichworte-<buch>.txt
[+] Bern  (9)               wird übernommen
[ ] Morgen  (7)             nur ein Vorschlag
```

stichworte-<buch>.txt – eine Zeile pro Stichwort, danach nach Wunsch verfeinern:

```
Seele | Seelen | seelisch          die erste Schreibweise steht im Verzeichnis, gesucht werden alle
Quelle = göttliche Quelle | Urquelle   Eintrag links vom =, gesucht wird nur rechts
Gott -> Quelle                     Verweis «Gott, siehe Quelle» (ohne Seitenzahl)
# Kommentar                        wird nicht gelesen
```

- Übernehmen hängt nur an, doppelte lässt es weg, und sichert die Liste vorher nach `md-history/`. Markieren mit `[+]` oder `[x]` – beides geht; was schon in der Liste steht, wird nie doppelt angehängt. In der Vorschlagsliste wird aus `[+]` ein `[x]`. Markierte `[+]` bleiben, wenn du die Vorschläge neu machst.
- Stichwörter aus Geschichten (`stichworte:` im Kopf) kommen automatisch dazu.
- Ein einzelnes Wort allein oben auf der nächsten Seite? `{stichworte-gruppen}: zusammen` in der Variablen-Datei: Gruppen bis 3 Wörter bleiben beisammen, längere werden höchstens 2 + 2 getrennt (Standard: `fortlaufend`). Oft hilft auch, ein Stichwort wegzulassen, das kaum jemand sucht (Wohnort, Hauptthema des Buchs).
- `stichworte-vorschlag.txt` ist nur ein Hilfsblatt: `sh cleanup.sh` löscht es, die Stichwortdatei bleibt immer.

# Bauen und Drucken

## Bauen

```
sh build.sh                 # alles als Entwurf (offene Stellen und Notizen sichtbar)
sh build.sh final           # alles als Druckfassung für epubli
sh build.sh komplett        # final + Leseprobe + Korrektur in einem Durchgang (vor Bestellung/Veröffentlichung)
sh build.sh schnell         # nur die Lese-PDFs, so schnell wie möglich – beim Schreiben
sh build.sh nur-pdf         # nur die Lese-PDFs (mit Booklet und Statistik)
sh build.sh nur-pdf final   # nur Lese-PDFs als Druckfassung
sh build.sh nur-druck       # nur Buchblock und Umschlag
sh build.sh covers          # Cover neu berechnen: Rohdaten des Coverrechners lesen, Buchblock + Umschlag (final)
sh build.sh isbn            # ISBN prüfen (Prüfziffer) und Strichcode-PNG machen (_druckbilder/isbn-….png)
sh build.sh nur-ebook       # nur die E-Books (mit «final» ohne offene Stellen)
sh build.sh sicherung       # nur die MD-Dateien nach md-history/ sichern (ohne Bau)
sh build.sh final druck=bod-a5-normal       # Test: nur Druckdateien mit einer anderen Datei aus druck/ → ausgabe-test/
sh build.sh final druck=bod-a5-normal uz    # … nur für eine Fassung (normal oder uz)
sh build.sh pruefen         # nur die MD prüfen
sh build.sh leseprobe       # Leseprobe: Umschlag, Titelei, gewählte Seiten, Schlussseite, Rückseite
sh build.sh leseprobe uz 18,20,23   # einmalig diese Seiten, nur diese Fassung (normal oder uz; ohne = beide)
sh build.sh korrektur       # Korrekturfassung: A4, Zeilennummern pro Seite, Rand für Notizen
sh build.sh geschichten     # Sammel-PDF aller Geschichten aus geschichten/ (mit «uz»: auch unzensiert)
sh build.sh stand "Probedruck 1"   # jetzigen Stand festhalten · sh build.sh stand = alle Stände
sh build.sh personen        # Personen im Buch mit Seiten und Zeilen → personen-seiten.txt
sh build.sh personen Thomas # check_Thomas_Gegenlesen.pdf: seine Seiten zum Gegenlesen
sh build.sh aenderungen     # letzte Änderungen als PDF · aenderungen 3 = seit Stand 3 · aenderungen 22.10. = seit Datum
sh neu.sh "Titel"           # neue Geschichte anlegen · sh neu.sh = Übersicht (Windows: neu.bat)
sh sicherung.sh             # ganzes Buch als ZIP sichern (lokal und/oder cloud)
sh cleanup.sh               # aufräumen: Altes löschen / entfernen (delete), fragt zuerst; md-history/ bleibt
sh cleanup.sh ausgaben      # dazu auch die Ausgabeordner löschen (macht sh build.sh final jederzeit neu)
python3 motor/manuskript.py # Liste aller @-Befehle
sh build.sh stichworte      # Stichwortverzeichnis prüfen, Vorschläge → stichworte-vorschlag.txt ([+] = übernehmen)
sh build.sh stichworte uebernehmen   # alle [+] an stichworte-<buch>.txt anhängen (vorher gesichert)
```

final oder komplett?

 | `sh build.sh final` | `sh build.sh komplett`
Lese-PDF (normal, UC) | ✔ | ✔
Druckdateien: Buchblock, Umschlag | ✔ | ✔
E-Book (EPUB) | ✔ | ✔
Probedruck-Booklet, Mockup, Shop-Angaben, Seitenbilanz, Kontrast | ✔ | ✔
Leseprobe (PDF und EPUB) | – | ✔
Korrektur-PDF (A4, Zeilennummern) | – | ✔
Dauer | normal | etwas länger

final für jede Druckfassung und jedes Hochladen. komplett vor einer Bestellung, Veröffentlichung oder Korrekturrunde. Leseprobe und Korrektur gehen auch einzeln: `sh build.sh leseprobe`, `sh build.sh korrektur`.

Booklets zum Selberdrucken (A4 quer, doppelseitig, an der kurzen Kante wenden, falten) entstehen automatisch im Ausgabeordner: im Entwurf und bei `nur-pdf` aus dem Lese-PDF (`…_booklet.pdf`), bei `sh build.sh final` als Probedruck genau wie das bestellte Buch: Vorderseite, Buchblock mit ISBN-Impressum und Rückseite (`<kurz>_Probedruck_booklet.pdf`). Ausserdem nach `final`: `shop-angaben.txt` (zum Kopieren für epubli, tolino, KDP) und nach jedem Bau eine kurze Statistik (Wörter, Lesezeit, Seiten pro Teil). Vor der Bestellung: `CHECKLISTE.md` abhaken. Dazu zeigt `final` die Seitenbilanz: Seiten mit Inhalt, Füllseiten und leere Seiten – so siehst du, ob sich Kürzen lohnt. Zudem prüft `final` den Kontrast der Textfarben aus `# LAYOUT` (mind. 4,5:1) und schlägt bei Bedarf eine dunklere Farbe vor.

Werbebilder (Mockup) entstehen bei `sh build.sh final` und `nur-pdf final` im Ausgabeordner, aus dem Lese-PDF: `…_Mockup.jpg` (Vorder- und Rückseite leicht gedreht, mit Schatten, 1600 × 1600 Pixel – für Webseite, Newsletter, Shop, Social Media) und `…_Vorderseite.jpg` (nur die Vorderseite, gerade). Jederzeit neu aus dem vorhandenen PDF: `sh build.sh mockup`. Hintergrund ändern: `mockup-hintergrund: #E9EEF4, #C9D3DF` (oben, unten).

Shop-Bilder (1080 × 1080, ab 3.9.8) entstehen gleich mit: `…_Shop-E-Book.jpg` (Vorderseite auf einem Tablet), `…_Shop-PDF.jpg` (Blatt mit rotem «PDF»), `…_Shop-Hoerbuch.jpg` und `…_Shop-Hoerprobe.jpg` (Foto oben, Porträt im Kreis, Titel, ▶-Knopf). Für das Hörbuch-Bild in den Variablen: `shop-band: stadt.jpg` (Foto oben) und `shop-portrait: ich.jpg` (im Kreis), beide aus `bilder/`; ohne Fotos: Farbverlauf und die Vorderseite im Kreis. Unten steht `shop-website` (sonst `website`), Farbe `shop-farbe` (Standard #33609A).

Cover-Bilder entstehen mit dem E-Book (`sh build.sh`, `final`, `nur-ebook`) im Ausgabeordner: `…_Cover-vorne.jpg` und `…_Cover-hinten.jpg` – Vorder- und Rückseite gerade, randlos, ohne Schatten, hochaufgelöst (lange Seite 2560 Pixel, kurze mindestens 1600, bei A5 etwa 300 dpi). Die Texte des Umschlags kommen aus Zeilen `feld-ebook:` (oder Bereichen `@EBOOK` … `@END`); gibt es keine, gelten die des Drucks (`fuss-druck: Erstausgabe {jahr}` statt `fuss-bildschirm: Stand {stand}`). Dasselbe gilt für das Titelbild im E-Book. Das Vorne-Bild ist das Titelbild für E-Book-Shops (tolino media, neobooks, BoD, KDP verlangen ein JPG im Hochformat, mindestens 1600 Pixel breit); beide eignen sich auch für Presse, Verlag und Webseite. Unterschied zu `<KURZ>_Cover_Vorderseite.jpg` im Druckordner: Jenes ist für die Druckerei (400 dpi, mit 3 mm Beschnitt rundum, der beim Schneiden wegfällt) – fürs E-Book also das `…_Cover-vorne.jpg` nehmen.

Leseprobe (`…_Leseprobe.pdf` und `…_Leseprobe.epub`, Schlussseite mit QR-Code zu `shop-link:`, sonst zur Website): Umschlag und Titelei bis zum Inhaltsverzeichnis, dann die Seiten aus `leseprobe-seiten:` (gedruckte Seitenzahlen, z. B. `14,16,17-20,22`; für die Fassung UC eigene mit `leseprobe-seiten-uz:`). Seiten gehen auch direkt in `leseprobe:` (mit Komma oder Strich, z. B. `leseprobe: 17,18-22, 74, 88-92`; eine Zahl allein = Anzahl Kapitel). Einmalig andere Seiten ohne die Variablen zu ändern: `sh build.sh leseprobe 18,20,23` (mit `normal` oder `uz` nur diese Fassung). Ohne Seiten gilt `leseprobe:` (Anzahl Kapitel oder Titel des letzten Kapitels), ist auch das leer: die 4 Seiten nach dem Inhaltsverzeichnis. Die E-Book-Leseprobe nimmt die Kapitel, in denen die gewählten Seiten liegen. Text der Schlussseite: `leseprobe-text:`. Zweite Leseprobe ab einem Tag (z. B. nach einer Vernissage): `leseprobe-wechsel: 2027-01-17` und `leseprobe-wechsel-leer: vernissage, vernissage-anmeldung` → zusätzlich `…_Leseprobe-ab-2027-01-17.pdf`/`.epub`, darin sind diese Variablen leer und ihre Zeilen auf der Schlussseite fallen weg. Schlank: Die PDF-Leseprobe wird fürs Web verkleinert (Bilder 150 dpi, braucht Ghostscript); `leseprobe-schlank: nein` = volle Auflösung. Korrekturfassung (`…_Korrektur.pdf`): jede Seite in Originalgrösse auf A4, links Zeilennummern, rechts Linien für Notizen – zum Ausdrucken und Korrigieren («S. 12, Z. 5»). Im Entwurf mit offenen Stellen, mit `korrektur final` ohne.

Gute Leseprobe wählen (Tipp): Nicht einfach die ersten Kapitel nehmen, sondern einen Spannungsbogen mit offenem Ende: Vorwort, ein kurzer Einstieg, das packendste Kapitel und der Anfang eines Wendepunkts, der mitten in der Frage aufhört. Höhepunkte, Auflösung und Schlusskapitel bleiben im Buch – rund 10 % des Textes genügen. Springt die Leseprobe, die Teil-Seiten (z. B. «TEIL 2 …») mitnehmen: Sie wirken als ruhige Zwischenseiten und zeigen den Aufbau des Buches (Beispiel: `leseprobe: 9,10,11,16,17-19,28,29`). Zuerst ansehen mit `sh build.sh leseprobe normal 9,10,11,16,17-19,28,29`, dann die Seiten in die Variablen übernehmen (für UZ eigene mit `leseprobe-seiten-uz:`).

Sicherung: `sh sicherung.sh` legt `<name>_JJJJMMTTHHMMSS.zip` an den Orten ab, die unter `# TECHNIK` bei `sicherung-lokal:` und `sicherung-cloud:` stehen (Leerschläge im Pfad sind kein Problem); `sh sicherung.sh lokal` oder `cloud` nur dorthin. `sicherung-behalten: 10` = nur die 10 neuesten ZIPs bleiben. Im ZIP: alle MD/TXT, Fotos, Bilder, md-history, Motor und je Ausgabe das Lese-PDF – keine Zwischenspeicher und keine anderen Ausgaben (die macht `sh build.sh final` jederzeit neu).

Aufräumen, alte Dateien löschen, entfernen, delete: `sh cleanup.sh` (Windows: `cleanup.bat`) zeigt zuerst eine Liste und fragt, bevor etwas gelöscht wird. Weg kommen nur entbehrliche Dinge: Zwischenspeicher (`_bildcache`, `_druckbilder`, `__pycache__`, `_epub_tmp`), alte Motoren (`motor-alt-…`), Sicherungen in `_backup/` und `stichworte-vorschlag.txt`. Mit `sh cleanup.sh ausgaben` auch die Ausgabeordner. Nie gelöscht: `md-history/`, `staende/`, die MD-Dateien, Stichworte, `fotos/`, `bilder/`, `motor/`, `.venv/` und alles, was das Skript nicht kennt. Alte ZIP-Sicherungen räumt `sicherung-behalten:` auf, alte Stände in md-history `md-history-behalten:`.

Vor jedem Bau werden die drei MD-Dateien nach `md-history/` gesichert und geprüft (unbekannte `{Variablen}` oder `@Befehle`, fehlende Fotos – mit Zeilennummer). Gebaut wird parallel.

## Was im Ausgabeordner liegt (00-UEBERSICHT.txt)

Nach jedem Bau steht zuoberst im Ausgabeordner (`ausgabe-normal/`, `ausgabe-unzensiert/` …) die Datei `00-UEBERSICHT.txt`. Sie zeigt, welche Datei wofür ist. Oben: der letzte Bau (Art, Datum, pureSATZ-Version, Druckdatei) und eine eigene Zeile Druckdateien: FINAL bzw. ENTWURF – nicht hochladen! – sie bleibt auch nach `schnell` oder `leseprobe` stehen. Bei jeder Datei stehen Datum und Uhrzeit: so sieht man, ob sie vom letzten Bau stammt. Aufbau wie in `personen-seiten.txt` und den Meldungen im Terminal: `#` Titel · `>` Erklärung · `$` Befehl (fehlt etwas, steht der Befehl dazu in einer eigenen Zeile – ab `sh` kopieren).

Am Ende jedes Baus listet das Terminal die neuen PDFs und E-Books auf, darunter den Befehl zum Öffnen mit dem Standardprogramm: Linux `xdg-open <Datei>` · Mac `open <Datei>` · Windows `start "" <Datei>`. Welches Programm E-Books öffnet, stellt man im System ein (Linux z. B. Calibre: `xdg-mime default calibre-ebook-viewer.desktop application/epub+zip`).

Gruppe | Dateien
Bei der Druckerei hochladen | `<kurz>_Buchblock.pdf`, `<kurz>_Umschlag_Hardcover` bzw. `_Softcover` (PDF und JPG)
E-Book | `<datei>.epub` (und `_EPUB2.epub`), `<datei>_Inhalt.pdf` (Inhaltsverzeichnis), `<datei>_Cover-vorne.jpg` (Titelbild, auch als `_2000px`, `_1600px`, `_900px`)
Zum Lesen und Verschicken | `<datei>.pdf`, `_Leseprobe.pdf`, `_Korrektur.pdf` (fürs Lektorat), `_Aenderungen.pdf`
Gegenlesen | `check_<Name>_Gegenlesen.pdf` (nur wenn vorhanden, `sh build.sh personen Name`)
Werbung | `<datei>_Mockup.jpg`, `<datei>_Vorderseite.jpg`
Selber drucken | `<kurz>_Probedruck_booklet.pdf` bzw. `<datei>_booklet.pdf`
Texte für den Shop | `shop-angaben.txt`
Weitere Dateien | z. B. Vorder- und Rückseite einzeln als PDF und JPG – zur Auswahl

Fehlt etwas, nennt die Übersicht den Befehl dazu (z. B. `sh build.sh leseprobe`). Testläufe (`druck=…`) haben in `ausgabe-test/<datei>/` ihre eigene Übersicht. Hat eine Ausgabe kein E-Book (`{erstellen}: nein`), steht das in der Gruppe E-Book.

## Ausgaben

In der Variablen-Datei hat jede Ausgabe einen Abschnitt. Was dort steht, gilt nur für diese Ausgabe:

```
## Ausgabe: PDF                  Lese-PDF, Leseprobe, Korrektur, Booklet – meist leer
## Ausgabe: Druck normal         {druck-datei}, {isbn}, {preis}, {impressum-herstellung}, {impressum-logo} …
## Ausgabe: Druck unzensiert     (zweite Ausgabe; auch «Druck zweite Ausgabe»)
## Ausgabe: E-Book               {isbn}, {preis}, {impressum-herstellung} …
## Ausgabe: E-Book unzensiert    {erstellen}: nein = kein E-Book dieser Ausgabe
```

Ein Wert hier ersetzt den gleichnamigen aus `## Impressum` (z. B. eine eigene `{impressum-kontakt}`-Zeile der Druckerei). Fehlt er, gilt der gemeinsame. Leer (`{isbn}:`) = die Zeile fällt weg. `{druck-datei}` nennt die Plattform-Datei in `druck/` (Name ohne `.md`; auch `reserve/bod-a5`). `shop-angaben.txt` zeigt ISBN und Preis.

Beispiel Leben123: Normal gedruckt bei tredition (mit Logo und ISBN), Unzensiert als Privatdruck bei epubli (ohne ISBN, mit der Kontaktzeile von epubli), E-Book bei tredition, kein E-Book der Fassung UC. Wechselst du die Druckerei, änderst du `{druck-datei}` und die Impressum-Zeilen dieser Ausgabe.

## Plattform-Dateien (druck/)

← Gestalten: Ich will … · Zum Kopieren

Die Plattform-Datei enthält nur die Technik einer Druckerei. Ihre Werte gelten nur für Buchblock und Umschlag. Lese-PDF, E-Book, Leseprobe, Korrektur und Mockup bleiben beim `{format}` der Variablen-Datei (Grundformat).

In der Plattform-Datei | Bedeutung
`berechnet-fuer-seiten` | setzt der Motor: Seiten des Buchblocks, für die Rücken und Umschlag berechnet sind. Zahl löschen = beim nächsten Bau die Rohdaten unten neu übernehmen (ab 3.8; `neu-berechnet` gibt es nicht mehr)
`berechnet-am` | setzt der Motor: Datum und Zeit der Übernahme, dahinter `#` und eine Prüfsumme des Rohdaten-Textes
`plattform` | `epubli`, `bod`, `tredition` oder `kdp` (bestimmt Strichcode-Platz und Füllseite; tredition und kdp wie bod)
`farbmodus` | `rgb` (Standard) oder `cmyk`: Buchblock und Umschlag werden bei `final` und `komplett` mit Ghostscript nach CMYK umgewandelt (z. B. für tredition); im Entwurf bleiben sie RGB (schneller). Jeder Bau rechnet neu aus den Originalbildern, es wird nie mehrfach umgewandelt. Braucht Ghostscript (Linux `sudo apt install ghostscript` · Mac `brew install ghostscript` oder `sudo port install ghostscript` · Windows: START-Windows, Schritt «Extras», holt den Installer). Lese-PDF, E-Book und Leseprobe bleiben RGB.
`format` | nur, wenn das Druckformat vom Grundformat abweicht; auch eigenes Mass `148 x 210` (Ränder und Schrift vom nächstliegenden Format)
`bindung`, `projekt`, `papier`, `extra-seiten` | `hardcover`/`softcover`/`beide` · `veroeffentlichen`/`privatdruck` · Papier zur Info · leere Notizseiten am Schluss
`ruecken-hardcover`, `ruecken-softcover` | Rücken in mm laut Coverrechner der Plattform
`beschnitt-buchblock`, `beschnitt-hardcover`, `beschnitt-softcover`, `deckel-hardcover` | Masse in mm (BoD: Buchblock 0, Deckel 153x216, Einschlag 17)
`isbn-position` | `links` · `mitte` · `rechts` (leer: epubli links frei, BoD rechts)
`isbn-groesse` | z. B. `40x20` (mm, 16 mm vom Rand seitlich, 8 mm von unten); leer = 60 × 35 mm ab der Ecke frei
`isbn-bild` | `auto` = der Motor macht das Strichcode-Bild selbst aus `{isbn}` (wie das PNG einer Druckerei, mit Bergkette) · PNG aus `bilder/` auf weissem Feld · leer = nichts zeichnen (BoD: Strichcode aus der ISBN)
`isbn-rahmen` | leer = kein Rahmen · `gold` = Goldrahmen · `berge` = Goldrahmen, oben als Bergkette. Mit `isbn-bild` werden die Striche oben zu Gipfeln geschnitten (unten bleiben über 70 % frei, bleibt lesbar); beim eigenen BoD-Strichcode liegt die Bergkette darüber; bei epubli rahmt sie das freie Feld (Lage nach dem ersten Probedruck prüfen). Farbe = Akzentfarbe
`isbn-rahmen-farbe` | leer = `gold` (Akzentfarbe) · `schwarz`
`isbn-rahmen-abstand` | mm weiss zwischen Strichen und Linie, z. B. `2` – dann besteht der Code nur aus schwarzen Strichen auf Weiss (Vorgabe mancher Plattformen, z. B. tredition); leer = 0

Die `isbn-…`-Zeilen gelten für den Strichcode mit der ISBN auf der Rückseite (EAN-13, auch Barcode genannt). Früher hiessen sie `barcode-…` – diese Namen gelten weiter. | `versatz-vertikal`, `versatz-horizontal` | ganzen Seiteninhalt verschieben, in mm: vertikal + = nach oben, horizontal + = nach aussen (nach Messung am Probeexemplar) |

Zuunterst steht `## Coverrechner (Rohdaten)`: Dort fügst du ein, was der Coverrechner der Plattform ausgibt (Text, wie er kommt). Der Motor liest ihn beim Bau selbst und trägt Rücken, Beschnitt und Deckel oben ein (siehe «Umschlag: Rücken und Seitenzahl»).

`name-normal` / `name-uz` gehen auch in der Plattform-Datei. Weicht das Druckformat vom Grundformat ab, meldet der Bau «Seitenzahlen im Druck anders als im Lese-PDF». Beim Bau steht `Druckangaben: druck/…md`, und eine Kopie der Datei liegt im Ausgabeordner. `sh build.sh pruefen` meldet fehlende Plattform-Dateien und unbekannte Namen.

Versatz nach dem Probeexemplar: Am gedruckten Buch messen: oben vom Papierrand bis zur Kopfzeile (Soll bei A5 8 mm) und unten bis zur Seitenzahl (Soll 10,5 mm). Misst du z. B. oben 6,5 und unten 12 mm, sitzt alles 1,5 mm zu hoch: in der Plattform-Datei `{versatz-vertikal}: -1.5`. Seitlich genauso mit `versatz-horizontal` (+ = nach aussen). Text, Kopfzeile, Seitenzahl und Bilder verschieben sich gemeinsam, das Layout bleibt gleich; nur der Buchblock dieser Druckerei ist betroffen. Der Beschnitt reicht als Reserve (bei 5 mm bis etwa 3 mm Versatz); mehr meldet der Bau als Warnung.

Ausgabeordner: Ein normaler Bau legt die Druckdateien immer in `ausgabe-normal/` bzw. `ausgabe-unzensiert/` – egal welche Plattform. Testlauf: `sh build.sh final druck=<datei>` baut nur Buchblock und Umschlag mit dieser Datei nach `ausgabe-test/<datei>/` (mit `normal` oder `uz`: nur diese Fassung); ein neuer Test überschreibt den alten. `ausgabe-test/` kommt nicht zu GitHub und nicht in die Sicherung, `sh cleanup.sh ausgaben` löscht ihn mit. Gefällt der Test, `{druck-datei}` der Ausgabe umstellen. Nicht gebrauchte Plattform-Dateien liegen in `druck/reserve/`. Andere Plattform (z. B. KDP): eine Musterdatei kopieren, z. B. als `druck/kdp-dein-format.md`, die Werte aus dem Coverrechner der Plattform eintragen und mit `druck=kdp-dein-format` testen. Als `plattform` passt meist `bod`. Muster (beim neuen Buch schon in `druck/`, sonst in `pureSATZ/vorlage/druck/`): `epubli-a5`, `epubli-taschenbuch`, `epubli-sachbuch`, `epubli-a4`, `epubli-quadrat`, `bod-a5-hardcover`, `tredition-a5-hardcover`. Unter `## Notizen` steht bei jedem Muster, welche Impressum-Zeilen diese Plattform verlangt.

## Umschlag: Rücken und Seitenzahl

Die Breite des Rückens hängt von Seitenzahl und Papier ab. Die Druckerei rechnet sie mit ihrem Coverrechner aus.

- Menü `f` Buchdruck, dann `co` (baut nichts) – zeigt die Seitenzahl des Buchblocks und ob die Werte passen.
- Im Coverrechner der Druckerei eingeben: Format, Bindung, Papier wie bestellt, diese Seitenzahl.
- Den Text, wie er kommt, in der Plattform-Datei `druck/<datei>.md` zuunterst unter `## Coverrechner (Rohdaten)` einfügen (alten Text ersetzen).
- Nochmals `f` Buchdruck (oder `sh build.sh covers`): Der Motor liest Rücken, Beschnitt/Einschlag, Gesamtbreite und -höhe (tredition, epubli, BoD, KDP …, in cm, mm oder Zoll), rechnet den Deckel, trägt die Werte oben ein und baut den Umschlag damit. Oben stehen dann `{berechnet-fuer-seiten}`, darunter der Hinweis «Neu rechnen lassen …», und `{berechnet-am}`.

Das machen auch `final` und `komplett`. Neue Rohdaten erkennt der Motor am geänderten Text. Er übernimmt nichts, wenn die Seitenzahl in den Rohdaten (z. B. epubli) nicht zum Buchblock passt, der Deckel nicht zum Buchformat passt oder der Text nicht lesbar ist – dann bleiben die Werte oben, und das Menü zeigt «⚠ Coverrechner …» (`co` öffnet die Datei). Nicht lesbar? Den Rohdaten-Block einer KI geben («Rücken, Beschnitt/Einschlag und Deckel in mm») oder die Werte von Hand eintragen. Gibt der Coverrechner für die neue Seitenzahl genau denselben Text aus: die Zahl bei `{berechnet-fuer-seiten}` löschen, dann übernimmt der nächste Bau die Rohdaten. Steht die Einheit nur im Tabellenkopf (tredition: «Maß cm Pixel»), rechnet der Motor in dieser Einheit. Von Hand prüfen: `python3 motor/rohdaten2cover.py druck/<datei>.md`. Die Texte auf dem Umschlag stehen in `<buch>-umschlag.md` (Vorderseite, Buchrücken, Rückseite). → Plattform-Dateien

## Bei epubli

Ausgabeordner (z. B. `ausgabe-normal/`): `<kurz>_Buchblock.pdf` und `<kurz>_Umschlag_Hardcover.jpg` bzw. `_Softcover.jpg` hochladen. Erst ein Testexemplar (`{projekt}: privatdruck` in der Plattform-Datei), dann «Buch veröffentlichen»; die ISBN von epubli unter `## Ausgabe: Druck normal` bei `{isbn}:` eintragen und neu bauen. E-Book (`.epub`): eigene ISBN unter `## Ausgabe: E-Book` bei `{isbn}:`, dann bei tolino media oder KDP hochladen. Das E-Book enthält Angaben zur Barrierefreiheit (Gliederung, Inhaltsverzeichnis, Bildbeschreibungen); `sh build.sh` warnt bei Fotos ohne `alt:` und ohne `text:`. Eigene Zusammenfassung: `ebook-barrierefreiheit:`. Die Akzentfarbe für Text wird im E-Book automatisch lesbar dunkel gesetzt (Kontrast 4,5:1); eigene Farbe mit `farbe-akzent-ebook:`.

## Bei tredition

- Druckdatei: Muster `tredition-a5-hardcover` (CMYK ist dort schon eingestellt). In der Variablen-Datei unter `## Ausgabe: Druck …` bei `{druck-datei}:` eintragen.
- Hardcover: Einschlag und Deckel laut Coverrechner, z. B. `{beschnitt-hardcover}: 17` und `{deckel-hardcover}: 153x216`.
- Coverrechner von tredition: Seitenzahl aus `co` eingeben, den Text in der Druckdatei unter `## Coverrechner (Rohdaten)` einfügen, nochmals `f` Buchdruck («Umschlag: Rücken und Seitenzahl»).
- ISBN und Strichcode: tredition gibt jedem Buch eine ISBN. Die ISBN unter `## Ausgabe: Druck …` bei `{isbn}:` eintragen und in der Druckdatei `{isbn-bild}: auto` – der Motor macht den Strichcode selbst. Prüfen und ansehen: Menü `is` (`sh build.sh isbn`). (Oder das SVG von tredition als PNG in `bilder/` legen und dort eintragen.) `{isbn-rahmen}: berge` und `{isbn-rahmen-abstand}: 2` setzen die Bergkette darüber, ohne dass Gold die Striche berührt.
- Hochladen: `<kurz>_Buchblock.pdf` und `<kurz>_Umschlag_Hardcover.pdf` – `00-UEBERSICHT.txt` zeigt sie.
- Impressum: tredition verlangt Druckerei und Kontakt nach EU-Produktsicherheit: `{impressum-herstellung}` und `{impressum-kontakt}` unter `## Ausgabe: Druck …`. Mehr: tredition.com/impressum-buch
- Nur Exemplare, nicht im Handel: Die Bestellung lässt sich vor der Veröffentlichung beenden – das Buch wird gedruckt, erscheint aber nie im Handel. In der Druckdatei dann `{projekt}: privatdruck` (ohne ISBN im Buch).

## Farben für den Druck: RGB oder CMYK

Bildschirm, Lese-PDF und E-Book arbeiten mit RGB. Viele Druckereien wollen CMYK (tredition: ja, epubli: RGB geht). Einstellung in der Plattform-Datei (`druck/…md`):

```
{farbmodus}: cmyk
```

Dann wandelt `sh build.sh final` (und `komplett`) Buchblock und Umschlag mit Ghostscript nach CMYK um; alles andere bleibt RGB:

Datei | Farben
Buchblock und Umschlag für die Druckerei | CMYK mit `{farbmodus}: cmyk` (tredition), sonst RGB (epubli)
E-Book (EPUB) und Cover-Bilder | immer RGB
Lese-PDF, Leseprobe, Korrektur | immer RGB
Booklet zum Selberdrucken | RGB (entsteht vor der Umwandlung)
Werbebilder (Mockup) | RGB

Fotos selber in RGB liefern (nicht CMYK), JPG oder PNG – durchsichtige Stellen in PNG werden weiss. Wirken Farben im Druck zu dunkel oder zu hell: Probedruck ansehen, bei Bedarf ein zweites Farbschema (siehe «Farbschemas»).

## Schwarz-weiss drucken (freiwillig)

Die feinen Farben (Kopfzeile, Bildunterschriften, Gold) wirken im eigenen Schwarz-weiss-Ausdruck sehr hell. Mit `bildschirm-dunkler: ja` in der Variablen-Datei (Abschnitt «Weiteres») werden sie nur im Lese-PDF (und in Leseprobe, Korrektur, Booklet zum Selberdrucken) etwas dunkler. Druckdateien für epubli und das E-Book bleiben unverändert.

## Druck bei KDP, Lulu und anderen

Für technisch Interessierte – der Motor kennt epubli und BoD, andere Druckereien gehen über eine eigene Druckdatei:

- Eine Musterdatei kopieren, z. B. `druck/bod-a5-hardcover.md` als `druck/kdp-dein-format.md`.
- Werte aus dem Coverrechner bzw. der Formatliste der Plattform eintragen: `{format}: 152,4 x 228,6` (eigenes Mass in mm), `ruecken-…`, `beschnitt-…`, `deckel-hardcover`, `papier`. Ohne Coverrechner: ein PDF hochladen – die Plattform nennt die Masse, die sie erwartet.
- `plattform: bod` stehen lassen (Strichcode-Feld selbst bestimmen, keine epubli-Füllseite). Setzt die Plattform den Strichcode selbst (z. B. KDP), das Feld mit `isbn-position` / `isbn-groesse` frei lassen und `isbn-bild` leer.
- Testen: `sh build.sh final druck=kdp-dein-format` → `ausgabe-test/kdp-dein-format/`, Masse in `00-UEBERSICHT.txt` mit dem Rechner der Plattform vergleichen. Passt alles: `{druck-datei}` unter `## Ausgabe: Druck …` umstellen.

Grenzen: Beschnitt gilt rundum. KDP will beim Buchblock keinen Beschnitt im Bund (nur oben, unten, aussen) – das kann der Motor noch nicht. Masse nur in mm.

## Selber drucken: Booklet und Copyshop

- Booklet: `<kurz>_Probedruck_booklet.pdf` (nach `final`) bzw. `<datei>_booklet.pdf` (Entwurf): A4 quer, doppelseitig, an der kurzen Kante wenden, falten, ineinanderlegen, in der Mitte heften – ein Probeexemplar in Originalgrösse. Ein beliebiges PDF als Booklet: siehe «Skripte und Kurzbefehle».
- Lese-PDF `<datei>.pdf` für den Copyshop (Klebebindung, Spiralbindung) oder zum Verschicken.
- Korrektur-PDF `<datei>_Korrektur.pdf` (`sh build.sh korrektur`): A4 mit Zeilennummern und Rand fürs Lektorat.
- Feine Farben im Schwarz-weiss-Druck zu hell: `bildschirm-dunkler: ja` (siehe «Schwarz-weiss drucken»).

## Veröffentlichen: ISBN, Preis, Pflichtexemplar

- ISBN: Jede Ausgabe braucht ihre eigene (Druck und E-Book getrennt). Die meisten Plattformen geben eine kostenlos (epubli, tredition, BoD); eine eigene gibt es in der Schweiz bei der ISBN-Agentur Schweiz, in Deutschland bei der MVB. Eintragen in der Variablen-Datei unter `## Ausgabe: Druck normal` bzw. `## Ausgabe: E-Book` bei `{isbn}:`, dann neu bauen – sie steht danach im Impressum und in `shop-angaben.txt` (bei BoD auch im Strichcode).
- Preis: gleich daneben bei `{preis}:`.
- Impressum: Was die Druckerei verlangt, steht in ihrer Plattform-Datei unter `## Notizen`; die Werte unter `## Ausgabe: …` (Ausgaben).
- Bildrechte: Bei jedem fremden Foto `quelle:` angeben – es erscheint im Bildnachweis. Personen im Buch vorher fragen (Gegenlesen).
- Pflichtexemplare: Schweiz: Nationalbibliothek, Deutschland: DNB. Manche Druckereien übernehmen das – nachfragen.
- Vor der Freigabe: `sh build.sh komplett`, `CHECKLISTE.md` abhaken, Stand festhalten: `sh build.sh stand "Erstausgabe"`.

# E-Book

## E-Book: Ablauf

- Umschlagtexte fürs E-Book prüfen: Zeilen `feld-ebook:` in `<buch>-umschlag.md` (sonst gelten die des Drucks).
- Eigene ISBN und Preis unter `## Ausgabe: E-Book` (nicht die des Drucks).
- `sh build.sh final` – oder nur das E-Book: `sh build.sh nur-ebook final`.
- Im Ausgabeordner: `<datei>.epub` und `<datei>_Cover-vorne.jpg`; die Shop-Texte in `shop-angaben.txt`.
- Hochladen (tolino media, KDP, XinXii …) und die Vorschau im Shop ansehen: Inhaltsverzeichnis, Fotos, Cover.

Kein E-Book der Fassung UC: unter `## Ausgabe: E-Book unzensiert` `{erstellen}: nein`.

## E-Book bei XinXii, tolino, KDP und BoD

Das E-Book ist für alle Shops dasselbe – nur der Druck ist plattformabhängig:

- Datei: `<datei>.epub` (EPUB 3, mit Inhaltsverzeichnis und Angaben zur Barrierefreiheit).
- Titelbild: `<datei>_Cover-vorne.jpg` (Hochformat, lange Seite 2560 Pixel – passt für tolino media, KDP, BoD, neobooks). Für Shops mit Höchstgrösse zusätzlich `…_Cover-vorne_2000px.jpg`, `_1600px.jpg` und `_900px.jpg` (Zahl = lange Seite).
- Inhaltsverzeichnis als PDF: `<datei>_Inhalt.pdf` – die Inhaltsseiten aus dem Lese-PDF (verlangt z. B. XinXii).
- Texte: Beschreibung, Schlagwörter, Kategorie aus `shop-angaben.txt` kopieren.
- ISBN: eigene E-Book-ISBN unter `## Ausgabe: E-Book` bei `{isbn}:` eintragen und neu bauen (manche Shops vergeben selbst eine).
- Leseprobe als E-Book: `<datei>_Leseprobe.epub` (`sh build.sh leseprobe`).
- EPUB 2: pureSATZ baut EPUB 3, das tolino, KDP, Apple, BoD und XinXii annehmen. Verlangt ein Shop oder Prüfprogramm EPUB 2 (z. B. epubli: «EPUB-Version zu hoch»), in der Variablen-Datei `ebook-epub2: ja` setzen – dann entsteht zusätzlich `<datei>_EPUB2.epub` («epub2-light»: gleicher Inhalt, mit den Angaben zur Barrierefreiheit). Von Hand aus einem fertigen E-Book: `python3 motor/epub2.py ausgabe-normal/<datei>.epub`.
- Vorder- und Rückseite im E-Book: Erste Seite ist immer das Cover vorne. Als letzte Seite kommt die Rückseite (`ebook-rueckseite`, Standard `bild`): das Bild der Rückseite ohne Strichcode, Slogan, Klappentext und Zitate stehen als Beschreibung für Vorleseprogramme dabei. `text` = dieselben Texte als Seite «Über dieses Buch» (gut lesbar auf kleinen Geräten), `nein` = keine Rückseite. Gilt auch für EPUB 2 und die Leseprobe. Die Texte kommen aus `# Rückseite` der Umschlag-Datei. Das Lese-PDF hat Vorder- und Rückseite schon immer.

# Hörbuch (Linux, Mac, Windows)

## Hörbuch: Ablauf

Der Weg im Menü `hb` (ab 4.3), ↵ nimmt jeweils den empfohlenen Schritt: 1 Texte aus dem Buch · 2 vertonen + prüfen · 3 Vorhören (schnell durchhören, Klick auf ein Wort = Hinweis: Aussprache · Betonung · Pause · Fremdsprache, dann 1 schlecht / 2 sehr schlecht; Doppelklick = ab hier; nichts = gut) · 4 Hörprüfung (ab 4.4 nur deine Stellen aus dem Vorhören: → weiter geht sie der Reihe nach durch, korrigieren oder ✓ gut, fertig (↵) – nimmt alle Stellen dieses Wortes weg und hakt die Regel als gut ab; siehe «Hörbuch: Die Station») · 5 Schlusslauf (neu vertonen + Längenprüfung; ist nichts mehr offen, geht es direkt zu 6) · 6 Verkauf. Die farbige Leiste oben (V · T1 · T2 …): im Vorhören rot = wenig, orange = halb, grün = gehört. In der Hörprüfung (ab 4.4): grün = fertig · hellgrün ·3 = gehört, noch 3 Stellen von dir offen · rot ·2 = «sehr schlecht» offen · gestrichelt = noch nicht ganz gehört. Klick = zur ersten offenen Stelle. Ab 4.4 ist das Abhören mit Whisper aus (Ollie spricht gut, Whisper meldete fast nur Pseudofehler). Einschalten: `hb` → `m` → `ab`. Statt Whisper prüft der Schlusslauf die Länge: fehlen im Ton Wörter (abgeschnitten) oder ist am Schluss lange Stille, meldet er das Kapitel (`sh hb.sh abhoeren laenge` = nur diese Prüfung). Lautschrift (ab 4.4.2): «:» wird zu «ː»; ungültige Zeichen zeigt das Feld rot (✓ bereinigen · ohne IPA); spricht Azure nicht, stehen in der Station «↶ wie vorher» und «🗑 normales Wort» – so kommt man immer zurück. Ausruf (ab 4.4.4): `huch = {hoch: Huch!}` spricht höher und etwas langsamer – für Überraschung, «Huch!», «Oh!».

0 · Einmalig – Azure-Schlüssel eingeben (`hb` → `az`) und prüfen (`hb` → `c`), siehe «Einrichten». Für den Verkauf das Hörbuch mit dem bezahlten Azure-Tarif erstellen: zweiter Schlüssel (`hb` → `az` → `2`), dann `hb` → `fs` auf S0 (siehe «Azure gratis oder bezahlt»).

1 · Buch schreiben oder ändern – wie immer in der Buch-MD.

2 · Hörbuch erstellen – alles in einem (Texte → vertonen → Paket → Hörprobe):

```
sh menu.sh → hb → va               # Menü
sh build.sh hoerbuch              # Terminal im Buchordner
cd audio && sh hb.sh komplett     # Terminal im Ordner audio/
```

Einzeln, Schritt für Schritt: `t` Texte → `v` vertonen → `f` Paket → `r` Hörprobe.

3 · Anhören und weitergeben – die Hörprobe spielt am Schluss von selbst:

```
mpv audio/verkauf/hoerprobe.mp3            # Hörprobe
ls audio/verkauf/                          # <Buch>-Hoerbuch_<Zeit>.zip: für Shop, Geschenk, Handy (M4B)
```

Nach einer Änderung im Buch einfach Schritt 2 wiederholen: Nur Geänderte werden neu vertont. Bei einem Fehler hält der Ablauf an – die Meldung lesen, beheben, Schritt 2 nochmals.

Empfohlen ab 3.9.14 – von der Hörprobe bis zum Verkauf:

- Probe (`hb` → `pb`, neue Bücher starten so): `hb` → `vp` vertont und hört nur die Kapitel der Leseprobe ab und spielt gleich die Hörprobe – in wenigen Minuten statt Stunden.
- Vorhören (`hb` → `3`, ab 4.3): schnell durchhören, Klick auf ein falsches Wort = Hinweis (Aussprache · Betonung · Pause · Fremdsprache, 1 / 2) – der Rest gilt als gut. Korrigieren in der Hörprüfung (`hb` → `4`): schlechte Sätze zuerst, Wort anklicken → ✎ richtig hinschreiben → hören – speichert selbst.
- Buch (`hb` → `pb`): `hb` → `vp` vertont den Rest (die Probe-Kapitel bleiben), dann 2. wiederholen, bis die Liste leer ist. Alles mit F0 – gratis.
- Verkauf (`hb` → `sv`): S0, Pakete, Hörprobe, Shop-Bilder und Hochladen in einem Rutsch (siehe «Weitergeben»).

## Hörbuch: Was es braucht

Aus dem Buch ein Hörbuch machen: eine MP3 pro Kapitel, vorgelesen von einer KI-Stimme von Microsoft Azure. Getestet mit «Leben 1.0, 2.0, 3.0» und der Stimme Ollie (spricht Deutsch sehr angenehm). Läuft auf Linux, Mac und Windows (ab 3.9).

- Ein kostenloses Azure-Konto (Tarif F0: 0,5 Mio. Zeichen pro Monat gratis – ein Buch hat etwa 80'000; darüber blockiert Azure, es entstehen keine Kosten).
- ffmpeg (Pflicht), das Azure-Paket für Python – `hb` → `c` prüft alles. mpv (zum Anhören) ist freiwillig – ohne mpv öffnet sich der Standard-Player (Windows: Media Player, mpv wird dort nicht vorgeschlagen).
- Für die Fremdwörter (`hb` → `hu`, freiwillig): hunspell mit Wörterbüchern – Linux `sudo apt install hunspell hunspell-de-ch hunspell-fr hunspell-es hunspell-it hunspell-en-gb` · Mac `brew install hunspell` oder `sudo port install hunspell hunspell-de_CH hunspell-en_GB_ise hunspell-dict-es_ES` (fehlende Sprachen: .dic/.aff nach `~/Library/Spelling`) · Windows (ab 4.5.14): `hb` → `c` lädt die LibreOffice-Wörterbücher nach `%USERPROFILE%\.config\pureSATZ\hunspell` und installiert spylls (prüft statt hunspell); ein installiertes LibreOffice wird auch gefunden.
- Für IPA-Vorschläge in der Hörprüfung (ab 4.4.4, freiwillig): espeak-ng – Linux `sudo apt install espeak-ng` · Mac `sudo port install espeak-ng` (MacPorts) oder `brew install espeak-ng` (Homebrew) · Windows `winget install eSpeak-NG.eSpeak-NG`. `hb` → `c` schlägt es vor und installiert es auf Wunsch.
- Fürs Abhören (`hb` → `hk`, freiwillig, ab 4.4 zuerst einschalten mit `hb` → `m` → `ab`): Whisper – Linux/Windows `pip install faster-whisper` (in der `.venv` des Buchs: `hb` → `c` installiert es) · Mac `sudo port install whisper` (MacPorts) oder `brew install whisper.cpp` (Homebrew). Auf dem Mac nimmt pureSATZ MacPorts, wenn installiert, sonst Homebrew – fest pro Computer: Zeile `MAC_PAKETE="port"` (oder `"brew"`) in `~/.config/pureSATZ/pureSATZ.conf`; `hb` → `c` zeigt, was gilt. Lädt beim ersten Mal ein Sprachmodell.
- Einmalig etwa 30 Minuten zum Einrichten.

## Hörbuch: Einrichten (einmalig)

- Azure-Schlüssel holen (einmal, gratis):

- portal.azure.com → mit einem Microsoft-Konto anmelden (oder eines anlegen).
- Oben suchen: «Speech» → Speech-Dienst (Speech service) → Erstellen.
- Ressourcengruppe: neu, z. B. `hoerbuch` · Region: z. B. Switzerland North · Name: frei · Tarif: Free F0 → «Überprüfen und erstellen» → «Erstellen».
- In der neuen Ressource links «Schlüssel und Endpunkt»: Schlüssel 1 kopieren (84 Zeichen, ältere 32) und die Region merken (steht dort unter «Speicherort/Region», z. B. `switzerlandnorth`).

- ffmpeg und mpv: Linux `sudo apt install ffmpeg mpv` · Mac `brew install ffmpeg mpv` oder mit MacPorts `sudo port install ffmpeg mpv` (Intel-Mac: MacPorts, Homebrew baut dort nichts mehr) · Windows `winget install Gyan.FFmpeg` (mpv freiwillig: `winget install shinchiro.mpv`), danach Terminal neu öffnen.
- Im Menü `hb` → `az`: Schlüssel einmal einfügen (Rechtsklick → Einfügen – es erscheint absichtlich nichts, also nicht ein zweites Mal einfügen), ↵, dann die Region genau wie im Portal (`switzerlandnorth` = ↵). pureSATZ fragt Azure gleich: «✓ Azure nimmt den Schlüssel an» oder «✗ Azure lehnt ab» (dann nochmals `hb` → `az`). Er kommt nur in `~/.config/pureSATZ/azure.conf` (auf jedem Computer einmal) – nie in eine Datei im Buch und nie zu GitHub. Ein alter Schlüssel in `~/.bashrc` (bis 3.8) gilt weiter, bis du einen neuen eingibst.
- `hb` → `c` prüft alles und installiert das Azure-Paket.
- Für den Verkauf (später): eine zweite Speech-Ressource mit Tarif S0 anlegen, deren Schlüssel mit `hb` → `az` → `2` eingeben. Umschalten mit `hb` → `fs` (siehe «Azure gratis oder bezahlt»).

Beim ersten `hb` entsteht der Ordner `audio/` mit `audio.conf`, `aussprache-ollie.txt`, `probe.txt`, `hb.sh` und `hb.bat`. Danach zum Ausprobieren: `hb` → `hp` (Probe) und `hb` → `hw` (Wörter).

## Hörbuch: Das Menü hb

Das Menü zeigt den Weg 1–6 mit Stand (✓ erledigt · ▶ hier weiter · ○ später), ↵ nimmt den empfohlenen Schritt. Schritt für Schritt erklärt: «Dein Hörbuch bauen» unter Erste Schritte. `m` zeigt alle Einzelschritte, nach denselben Schritten geordnet (ab 4.5.7):

```
 Leben123 · pureSATZ 4.5.7 › Hörbuch  Ollie · -8% · 192 kbit · Buch · F0
 ── 1 Texte ───────────────────────   ── 2 vertonen ───────────────────
  vt Texte aus dem Buch               vf vertonen: neu + geändert
                                      vk Kapitel wählen …
                                      hp Probe hören · Stimme wählen
 ── 3 Vorhören ────────────────────   ── 4 Hörprüfung ─────────────────
  hv schnell durchhören               hu hören + korrigieren
                                      hw Wörter hören (KLINGEN FALSCH)
 ── 5 Schlusslauf ─────────────────   ── 6 Verkauf (S0) ───────────────
  vp neu vertonen + prüfen            sv alles automatisch
                                      pa Paket: Standard + HiFi
                                      pr Hörprobe (verkauf/)
                                      pl Hörprobe = Leseprobe
 ── Weiteres ──────────────────────────────────────────────────────────
  fs Stufe F0 ↔ S0 · pb Version Probe ↔ Buch · ab Whisper aus ↔ an
  ei Einstellungen · az Azure-Schlüssel · wl Wortliste …
  c Programme prüfen · $ Terminal in audio/ · o Ordner audio/ · h hilfe
```

Kürzel | alt | Was passiert
`vt` | `t`, `1` | Texte aus der Buch-MD → `audio/txt-md/`. Nur geänderte werden ersetzt, die Liste steht danach da. Fragt dann «Jetzt vertonen?» (Enter = ja)
`vf` | `v` | vertonen: MP3 für Kapitel ohne MP3 oder mit geändertem Text oder neuer Regel. Fertige bleiben. Fragt das Tempo. Abbruch = nochmals `vf`
`vk` | `k` | Kapitel vertonen: zeigt die Kapitel mit Kürzel, dann z. B. `0603,0605` oder `06` (ganzer Teil 6) und das Tempo – immer neu, MP3 wird ersetzt
`hp` | `p` | `audio/probe.txt` vorlesen – fragt Stimme (Enter = eingestellt, `1`/`2` = Favorit, `l` = alle Stimmen) und Tempo, spielt gleich ab (siehe «Andere Stimme»)
`hv` | `3` | Vorhören (Seite im Browser): das Buch läuft durch (Doppelklick auf ein Wort = ab hier, Tempo bis 2×). Klick auf ein Wort = Fenster: Aussprache · Betonung · Pause · Fremdsprache, dann 1 schlecht / 2 sehr schlecht – der Ton läuft weiter. Nicht markierte, gehörte Sätze gelten als gut. Gespeichert in `audio/vorhoeren.json`
`hu` | `u`, `4` | Hörprüfung (Seite im Browser): deine Stellen aus dem Vorhören mit → weiter durchgehen und korrigieren – siehe «Hörbuch: Die Station»
`hw` | `w` | Wörter unter `## KLINGEN FALSCH` vorlesen: Original, kurze Pause, Aussprache – spielt gleich ab
`vp` | `g`, `2`, `5` | Schlusslauf – vertont alles Geänderte und prüft die Länge. Ist in der Hörprüfung nichts mehr offen, kommt gleich der Hinweis «→ 6 Verkauf» (ab 4.5.6), sonst «Hörprüfung öffnen (3 offen)?»
`sv` | `d`, `6` | S0-Verkauf, alles automatisch = Schritt 6: prüft F0 → S0 mit Kosten-Frage → Endfassung vertonen → Pakete Standard + HiFi → Hörprobe → Shop-Bilder → hochladen. Nochmals `sv` macht nach einem Abbruch weiter (siehe Weitergeben)
`pa` | `f` | Paket zum Weitergeben → `audio/verkauf/` (siehe «Hörbuch: Weitergeben»)
`pr` | `r` | Hörprobe → `audio/verkauf/hoerprobe.mp3`, spielt gleich ab. `v` = Vergleich: dieselbe Stelle als 96, 128 und 192 kbit
`pl` | `l` | Hörprobe = genau die Leseprobe, aus den fertigen MP3 (MP3 + M4B)
`fs` | `x` | Stufe F0 gratis ↔ S0 bezahlt. Was gilt, ist gold – oben in der Kopfzeile und in dieser Zeile
`pb` | `n` | Version Buch ↔ Probe: Buch = alle Kapitel (Standard ab 4.5.20) · Probe = nur die Kapitel der Leseprobe (zum Testen mit wenig Zeichen). Steht oben in der Kopfzeile und unten beim Weg; bei 2 steht «alles vertont (Buch)» oder «alles vertont (Probe: 9 von 16 Kapiteln)», sonst «12 / 16 Kapitel vertont (Buch)»; Vorhören zählt nur Kapitel mit Ton
`ab` |  | Abhören mit Whisper an ↔ aus (Standard aus – Ollie spricht gut, Whisper meldete fast nur Pseudofehler)
`ei` · `az` · `wl` | `e` · `s` | Aussprache-Liste, `probe.txt` oder `audio.conf` im Editor · Azure-Schlüssel (`1` = F0, `2` = S0) · Wortliste von einem früheren Buch übernehmen
`c` · `$` · `o` · `h` |  | Programme prüfen (Azure-Paket, Schlüssel, ffmpeg, espeak-ng) · Terminal in `audio/` · Ordner öffnen · diese Hilfe

Nicht mehr im Menü gezeigt (ab 4.5.7), die Tasten gehen weiter: `hk` abhören mit Whisper (`b`) und `va` alles in einem (`a`: Texte → vertonen → abhören → Paket → Hörprobe) – der Weg 1–6 ersetzt beides.

Oben steht, wo du bist (› Hörbuch) und was gerade gilt: Stimme, Tempo, Qualität (aus `audio.conf`). Das Menü bleibt offen, bis Enter (oder `q`) – nach einem Lauf bleiben die Meldungen stehen. Bei jeder Frage (Stimme, Tempo, Kürzel, Weiter?) heisst `q` zurück. Ganz beenden: im Hauptmenü `q` → beenden? [j/N].

`vf` oder `vk`? `vf` schaut selbst, was fehlt oder sich geändert hat – der Normalfall. `vk` macht genau die Kapitel, die du nennst, auch wenn sie aktuell sind – zum Vergleichen (anderes Tempo) oder nach einer neuen Aussprache-Regel.

## Hörbuch: Die Station

Die Station ist das Fenster der Hörprüfung (4). Von oben nach unten wie der Ablauf: Wort · hören · einstellen · fertig.

```
 Superfoods                                        ▾
 [✎] [▶ Wort] [eigene ▾] [▶ Satz] [⏭ nächster]
 [Super-Fuuds_____________________] [▶]   ‹ 2/3 ›
 ↵ übernehmen + Satz · ▶ nur so anhören · Esc zu · ▸ Pause
 [ Player ........................... ] neu
 Vorhören: Aussprache · schlecht
 Superfoods = Super-Fuuds · gilt für 1 Stelle im Buch
 ✓ automatisch gespeichert
 [↶ vorher] [🗑 normal] [✓ gut, fertig]
                   [⏹ beenden] [← zurück] [→ weiter]
```

- ▶ Wort = nur das Wort · ▶ Satz = Satz ab dem Wort (Taste s): mit Korrektur neu gesprochen (Player grün «neu»), sonst der alte Ton (rot «alt») · ⏭ nächster = nächster Satz (Taste n).
- Auswahl de · fr · en · es-MX · it · IPA · ✎ eigene – zeigt, was gilt. ✎ (Taste e) öffnet das Feld: ↵ = übernehmen und Satz hören, ▶ = nur so anhören, ohne zu übernehmen, Esc = zu. Gespeichert wird automatisch.
- ‹ 2/3 › (Tasten , und .): zwischen den ausprobierten Fassungen eines Worts wechseln, jedes Mal mit dem Satz. Erste Fassung = Stand beim Öffnen. Gilt, solange das Wort in der Station ist.
- ▸ Pause (nur ✎): `,` ≈ 0,2 s · `·` = `AZURE_TRENNPAUSE` · `.` ≈ 0,5 s · `[pause 1s]` · `[pause]` = `AZURE_EXTRAPAUSE` – Klick setzt beim Cursor ein.
- IPA: Betonung zum Anklicken und «Laute tauschen» (Selbst- und Mitlaute: ŋ ʃ ç x ʁ ts) – bei zwei Wörtern für jedes Wort. Bindestrich = zwei Wörter (`ɪnfɔrˈmaːtɪk ˈaʊ̯sbɪldʊŋ`). ⌨ alle Laute = alle Laute mit Beispielwort. Tipp-Kürzel: N ŋ · S ʃ · C ç · X x · R ʁ · E ə · I ɪ · O ɔ · U ʊ · A ɐ. Vorschlag von espeak-ng (`hb` → `c` installiert es).
- ↶ vorher = zurück auf den Stand vor dieser Hörprüfung (auch nach dem Speichern) · 🗑 normal = Regel löschen · ✓ gut, fertig (↵) = Stelle erledigt, übernimmt vorher, was im Feld steht · ← zurück / → weiter = Stellen.
- ▾ klappt die Station bis aufs Wort zu (bleibt zu beim Weiterklicken, Ton und Tasten gehen weiter); Klick aufs Wort = wieder auf.
- ⏹ beenden speichert und beendet die Hörprüfung – weiter im Menü. Ist alles erledigt, steht oben 🎉 Juhui, geschafft – beenden.
- Sicherung: `aussprache-<stimme>.txt.bak` = Stand vor dieser Hörprüfung.

## Hörbuch: So entsteht es

- `hb` → `vt` – Texte aus der Buch-MD (normale Ausgabe, mit Geschichten `@@`, Ansage am Anfang) → `audio/txt-md/`.
- Enter (oder `hb` → `vf`) – vertont alles nach `audio/mp3-md-azure-ollie-t-8-k128/`, mit Tracknummer, Titel, Album, Autor und dem Umschlag als Cover (`ausgabe-normal/…_Vorderseite.jpg`, entsteht beim Bau).
- Anhören, Fehler notieren → Wörter verbessern (Aussprache verfeinern) → betroffene Kapitel mit `hb` → `vk` neu.

Der MP3-Ordner sagt, wie vertont wurde: Stimme, Tempo (`t-8` = −8 %, `t0` = normal, `t5` = +5 %) und Qualität (`k128`, `k192`). Ein anderes Tempo oder eine andere Qualität ergibt einen eigenen Ordner – der alte bleibt. Aufs Handy: den MP3-Ordner kopieren.

## Hörbuch: Korrektur vertonen

Du hast im Buch etwas korrigiert, z. B. in zwei Kapiteln. So kommen nur diese ins Hörbuch:

- Buch-MD speichern.
- `hb` → `vt` → Enter. Danach steht da: «Geändert: 2 Kapitel – 06.03.00_…, 06.05.00_…».
- «Jetzt vertonen?» → Enter. Nur diese zwei MP3 werden neu gemacht – mit den Einstellungen aus `audio.conf` (Stimme, Tempo, Pausen, Aussprache), also gleich wie die anderen. Anhören: die `mpv …`-Zeilen stehen da.

Im Terminal (`hb` → `$`): `sh hb.sh texte` und dann `sh hb.sh vertonen`.

Änderungen an `aussprache-<stimme>.txt` erkennt `v` selbst: Kapitel mit einem neuen, geänderten oder gelöschten Wort werden neu vertont («Aussprache geändert (Chalet) → 2 Kapitel neu»). Dafür merkt sich jeder MP3-Ordner in `regeln.json`, welche Regeln in welchem Kapitel stecken. Nicht erkannt werden die Pausen in `audio.conf` – dann betroffene Kapitel mit `k` neu, oder alles in einem neuen Ordner (siehe nächster Abschnitt). Kapitel umbenannt? `v` meldet «MP3 ohne Text» – die alte Datei von Hand löschen.

## Hörbuch: Anderes Tempo ausprobieren

Was du willst | Tasten
2 Kapitel mit −5 % zum Vergleichen | `hb` → `vk` → `0603,0605` → Tempo `-5%` → Ordner `…-t-5-k128/`
ganzes Buch mit −5 % | `hb` → `vf` → Tempo `-5%` – der neue Ordner ist leer, also entsteht alles
−5 % als neuer Standard | `hb` → `ei` → Einstellungen → `AZURE_RATE="-5%"`

Vergleichen: gleiche Datei in beiden Ordnern anhören, z. B. `mpv mp3-md-azure-ollie-t-8-k128/06.03*` und `mpv mp3-md-azure-ollie-t-5-k128/06.03*`. Der Ordner, der nicht mehr gebraucht wird, kann weg.

## Hörbuch: Einstellungen (audio.conf)

Zeile | Wirkung
`AZURE_STIMME="1"` | `1` = Favorit 1 (Ollie), `2` = Favorit 2 (Florian) oder ganzer Stimmname (z. B. `de-CH-LeniNeural`). Einmalig: `vertonen stimme=2`
`AZURE_SPRACHE="de-DE"` | fest Deutsch – ohne kippt Ollie bei englischen Wörtern ins Englische
`AZURE_RATE="-8%"` | Tempo, minus = langsamer. Einmalig: `vertonen tempo=-5%` (eigener Ordner `…-t-5-…`)
`AZURE_TITELPAUSE="2000ms"` | Pause vor und nach dem Kapitelnamen (dazu `AZURE_PAUSE`, `AZURE_SATZPAUSE`)
`AZURE_ANSAGE="…"` | Ansage am Anfang (`00.00.00_Ansage.mp3`) mit `{titel}`, `{untertitel}`, `{autor}`, `{jahr}`; leer = keine
`MP3_KBIT="128"` | `128` = Test · `192` = für Plattformen: 44,1 kHz, Lautstärke angeglichen, eigener Ordner `…-k192`
`ALBUM`, `ARTIST`, `COVER` | leer = aus dem Buch bzw. Umschlag vorne
`AZURE_STUFE="F0"` | `F0` = gratis (Test) · `S0` = bezahlt (Verkauf). Umschalten: `hb` → `fs`
`AZURE_PREIS_S0="15"` | USD pro Mio. Zeichen – nur für die Kostenanzeige bei S0 (Preis im Azure-Portal prüfen)

## Hörbuch: Aussprache verfeinern

Jede Stimme hat ihre Liste: `audio/aussprache-ollie.txt`, eine Zeile `Original = Aussprache`.

- Neue Wörter unter `## KLINGEN FALSCH` eintragen – gern mehrere Varianten untereinander (`hb` → `ei` → `w`).
- `hb` → `hw`: liest nur diesen Bereich vor (Original, kurze Pause, Aussprache) und spielt es ab.
- Die beste Variante nach `## KLINGEN GUT` verschieben, die anderen löschen. Im Buch gelten beide Bereiche.

Regeln:

- Nur ganze Wörter, gross/klein egal. «Velo» gilt nicht für «Velofahrer» – eigene Zeile.
- Lange vor kurzen: `Sitting in the Power` vor `Power`, `www.…ch` vor `…ch` – sonst findet die lange nichts mehr.
- Ein Punkt am Ende des Originals greift nicht (`Dipl.`) – mit dem nächsten Wort schreiben: `Dipl. Techniker = …`.
- `# jahreszahlen: aus` oben: die Stimme spricht Jahreszahlen selbst (Ollie kann es).
- In einer anderen Sprache sprechen: `La Chaux-de-Fonds = {fr: La Chaux-de-Fonds}` – die Stimme spricht das Wort französisch. Kürzel: `fr`, `en`, `es`, `it` (oder genau, z. B. `fr-CH`). Gilt für Multilingual-Stimmen wie Ollie und Florian. Gibt es für das Wort schon eine Zeile (`Chalet = Scha-le`), diese ersetzen, nicht eine zweite dazuschreiben. Lateinamerikanisches Spanisch: `{es-MX: Orishas llegó}`.
- Lautschrift (IPA, ab 3.9.37): wenn keine Schreibweise klappt, Laut für Laut vorgeben: `La Bambele = {ipa: la ˈbambɛlɛ|La Bambele}` (vor dem `|` die Lautschrift, danach das Wort, falls die Stimme sie nicht kennt). Zeichen: `ˈ` Betonung (vor der Silbe) · `ə` dumpfes e · `ɛ` offenes e · `æ` ä · `ʃ` sch · `ç` ich · `x` ach · `ː` lang. Gut für Namen, Liedtitel und Berner Wörter (`Bärndütsch`, `Gümligen`). In der Hörprüfung: Knopf IPA im Popup. Ausprobieren: mehrere Varianten in eine Probedatei `audio/probe-<name>.txt` (`L eins. {ipa: …}`, Leerzeile dazwischen). In der Hörprüfung ganz unten unter Proben: ▶ = anhören wie im Kapitel, ✓ nehmen = Variante als Regel übernehmen, dann 💾 speichern (ab 4.1). Ohne Browser: `sh hb.sh probe probe-namen.txt`.
- Die Station (ab 4.1): In der Hörprüfung steht oben rechts ein kleines Fenster mit allem: Player, ✓ passt, → weiter, Sprachen, ✎/IPA und 💾. ⏭ Satz / n = nächster Satz. Zwei Sprachen in einem Ausdruck: «Teil: Trance» wählen → fr, «Healing» → en. Eigener Text in einer Sprache: ✎ «Pure Race» tippen, dann en klicken → {en: Pure Race}. ✎/IPA: tippen, ↵ = Satz hören, ⇧↵ = nur das Wort, weiter ändern, Esc = fertig, dann 💾. Eigene Stellen: ⚑ (Wort) oder «⚑ merken» (Kapitel), dann «→ ⚑ meine». Schnell: «→ Pause» → «✓ alle Pause passt»; Kapitel-Übersicht über der Liste zum Abhaken. Zum Abschluss: in der Station «offen: → fehlt 10 · en 22 …» anklicken, entscheiden oder ✓ passt – erledigte Stellen kommen nicht wieder; ganze Kapitel mit «✓ Kapitel passt»; «✓ alles geprüft» → Menü 4 Schlusslauf. Die Liste oben ist die Übersicht: Klick auf eine Zeile = hin + Station. Am Kopf ziehen = verschieben (der Platz bleibt), ▁ / Esc / q = einklappen, Klick auf den Kopf = auf. Neustart: → weiter macht bei der letzten Stelle weiter; am Buchende «↻ wieder von vorn (N offen)». Wortliste (☰ Wortliste): ✓ gut = abhaken (Regel wirkt weiter), ankreuzen + «✓ ausgewählte gut», «nur ungeprüfte». Oben neben «K23 …»: «✓ K23 passt» = Kapitel gut, weiter zur nächsten offenen Stelle. Station unten: «✓ bis hier passt» (offene Stellen des Kapitels bis zum gehörten Satz), «✓ Kxx passt», → weiter, ⏭ Satz (gold) = Kapitel durchhören. IPA: Betonung und Laute pro Vokal zum Anklicken. Speichert automatisch nach 4 s. Tasten: n Satz · b bis hier passt · K Kapitel passt.
- Ein Kapitel gleich neu hören (ab 4.1): in der Hörprüfung beim Kapitel 🔊 neu sprechen – speichert zuerst Ungespeichertes, spricht das Kapitel neu (nur F0, gratis) und spielt es danach ab.
- Ganze Zeile als Regel (z. B. Liedtitel): die Zeile wie im Buch links, rechts so, wie sie klingen soll: `Werde stark: Stand Up And B Strong – Prince = Werde stark. {en: Stand Up And Be Strong}, von {en: Prince}.` Punkte = Pausen, `[pause 250ms]` = genaue Pause. Solche Zeilen zuoberst in die Liste (lange vor kurzen). Was in `{en: …}`, `{ipa: …}` steht, ändern spätere Regeln nicht mehr (3.9.37).

Was bei Ollie Korrektur brauchte (Beispiele aus «Leben 1.0, 2.0, 3.0»):

Art | Beispiel
«Teil 2.» liest er als «zweiter» | `Teil 2 = Zweiter Teil` (steht schon in der Vorlage)
englisch | `Power = Pauer` · `Trance Healing = Tränss Hieling` · `Channeln = Tschenneln`
französisch | `Impératif = Äähnperatiff` · `Chalet = Scha-le` · `Française = Fran-sääs` – oder echt französisch: `Chalet = {fr: Chalet}`
Abkürzungen | `IT = Ei-Tii` · `RAV = R.A.V`
Web-Adressen | `www.thomasgsteiger.ch = w w w, Punkt, thomas gsteiger, Punkt, c h`
Zahl mit Buchstaben | `7x7 = Sieben mal Sieben` · `8ung = Achtung`
Namen, spanisch | `Guayaquil = Guajakiil` · `Krishna Das = Krischna Daas`

Ganze Sätze im Zusammenhang prüfen: in `audio/probe.txt` schreiben (`#` = Zeile aus, Leerzeile = Absatz), dann `hb` → `hp`. Mehrere Probetexte: daneben `probe-namen.txt` usw., hören mit `sh hb.sh probe probe-namen.txt`.

Bewährt: zuerst alle Fremdwörter, Abkürzungen und Adressen im Buch zusammentragen (`hb` → `hu`, siehe nächster Abschnitt), mit `w` anhören, dann das ganze Buch einmal hören und den Rest notieren.

## Hörbuch: Fremdwörter

`hb` → `hu` sucht Wörter, die das deutsche Wörterbuch nicht kennt, ein französisches, spanisches, italienisches oder englisches aber schon, und öffnet eine Prüfseite im Browser. Benachbarte Fremdwörter werden eine Gruppe («Trance Healing», «La Chaux-de-Fonds»).

- Einmalig die Wörterbücher: Linux `sudo apt install hunspell hunspell-de-ch hunspell-fr hunspell-es hunspell-it hunspell-en-gb` · Mac siehe «Hörbuch: Was es braucht» · Windows `hb` → `c` (lädt sie, ca. 15 MB). Ohne: Scan nur nach Akzenten wie é, ñ.
- `hb` → `hu`. Oben die Kandidaten, darunter das ganze Buch, Fremdwörter farbig. Jedes Wort ist anklickbar, mehrere Wörter: mit der Maus markieren.
- Pro Wort: `de` (Standard: deutsch lassen, nie mehr vorschlagen – im Text unmarkiert, 4.0) · `fr` · `es-MX` · `en` · `it` (in dieser Sprache sprechen) · ✎ (eigene Aussprache) · `IPA` (Lautschrift, 3.9.37) · ▶ (Korrektur anhören) · – (Entscheid weg). Nach ✎ OK oder einer Sprache spielt die Korrektur von selbst (3.9.15) – klingt es noch nicht, einfach nochmals ✎. Im Popup steht der Entscheid («→ …»).
- 💾 speichern: Solange etwas offen ist, steht unten rot «● 1 noch nicht gespeichert» und der Knopf ist gold; danach grün «✓ gespeichert» (3.9.16). Es kommt unter `## KLINGEN FALSCH` (gleiche Wörter werden ersetzt, Sicherung `.bak`). Dann `g` – die betroffenen Kapitel kommen neu und werden gleich abgehört.

Kurz (ab 3.9.37): Wort anklicken → ✎ / IPA / Sprache → `s` hören → 💾 speichern → weiter. 💾 vertont nichts mehr – bist du durch, einmal `hb` → 4 Schlusslauf: alle geänderten Kapitel neu vertonen + abhören, danach wieder `3`. Ein Kapitel einzeln neu und anhören: `sh hb.sh 0703` im Ordner `audio/`, dann `afplay` (Mac) bzw. `mpv` (Linux). Gespeicherte, noch nicht neu vertonte Stellen sind grün («wartet auf neuen Ton»), beim Kapitel steht «alter Ton – hb → vp» (3.9.18). Neu vertont wird immer nur das Kapitel, in dem sich etwas geändert hat – mit der eingestellten Stufe (F0 gratis). Im Menü `hb` steht dann bei `g` rot «· 7 Kap. warten» (3.9.19). Schneller durch die Liste (3.9.20): oben in der festen Leiste auf eine Art klicken = nur diese (nochmals = alle), dann «↓ nächste Stelle» – springt im Text hin und spielt ab. Wort anklicken → ✎ korrigieren oder ✓ passt (geht gleich weiter). Mit der Tastatur (3.9.24): `→` nächste Stelle (spielt ab) · `↵` passt und weiter · `Leertaste` nochmals hören · `e` ✎ korrigieren. Gleiche Wörter stehen nur einmal (×N), ✓ passt gilt für alle. Oben `fr` `en` `es` `it` = nur Fremdwörter dieser Sprache. Was gleich klingt (House/Haus), meldet das Abhören gar nicht mehr. Der kleine graue ▸ vor jedem Absatz spielt ab dort, ein Doppelklick auf ein Wort spielt nur dieses Wort (3.9.37; korrigiert = neu gesprochen). Beides spielt den fertigen (evtl. alten) Ton. ▶ Satz im Popup (Taste `s`) spricht den ganzen Satz neu – mit allen Korrekturen, auch ungespeicherten: so hörst du sie im Satzfluss, bevor du 💾 drückst.

Ins Buch kommt nichts: Die Regeln gelten für jedes Vertonen, auch nach Änderungen im Buch. Ohne Server (`sh hb.sh fremd`): Seite `audio/fremdwoerter.html`, Entscheide mit 📋 kopieren und selbst einfügen.

Entschiedene Wörter zeigen die Farbe ihrer Sprache (✎ gold, deutsch durchgestrichen). Auch die bestehenden Regeln unten auf der Seite (und jedes unterstrichene Wort im Text) haben die Knöpfe: z. B. `Française = Fran-sääs` → `fr`, `Mallorca = Majorka` → `es`, ▶ vergleicht vorher, 🗑 löscht die Regel.

Mithören mit Leuchtstift: ▶ mithören beim Kapitel spielt dessen MP3 (unten in der Leiste). Das gesprochene Wort leuchtet gold, die letzten verblassen über 20 Sekunden – klingt etwas falsch, auch nach ein paar Sekunden noch draufklicken und entscheiden. Wortgenau mit den Zeiten, die beim Vertonen entstehen (`…zeiten.json`); bei älteren MP3s steht «≈» – dann ist die Stelle geschätzt, das Verblassen gleicht es aus. Scrollst du selbst, folgt die Seite erst nach ein paar Sekunden wieder.

## Hörbuch: Abhören

Ab 4.4 aus – einschalten mit `hb` → `m` → `ab` (Zeile `ABHOEREN="an"` in audio.conf). `hb` → `hk` lässt Whisper (Spracherkennung, lokal, gratis) jede Kapitel-MP3 zurück in Text schreiben und vergleicht ihn mit dem Buch. So findest du Fehler, ohne das ganze Buch anzuhören:

- A anders – Whisper hört ein anderes Wort, z. B. «Neuchâtel» → «Neuschatel»: Aussprache prüfen
- F fehlt – ein Wort ist im Ton nicht zu hören
- U unsicher – Whisper ist unsicher, oft eine holprige Stelle
- P Pause – nach `·`, `–`, `:` oder einem Zeilenumbruch fast keine Stille; Vorschlag `Wort. [pause] Wort`

- `hb` → `hk`. Nur neue oder geänderte MP3 werden abgehört; das ganze Buch dauert beim ersten Mal eine Weile (Ctrl+C = Pause, das nächste Mal geht es weiter). Ergebnis: `audio/hoerpruefung.md`, nummeriert.
- Danach die Prüfseite (`hb` → `hu`): oben Abgehört, im Text orange. ▶ springt 2 Sekunden vor die Stelle. Korrigieren wie bei den Fremdwörtern (`fr`, `en`, ✎ …), ✓ passt = kommt nicht wieder (steht in `audio/hoerpruefung-ok.txt`).
- 💾 speichern → `g` vertont nur die betroffenen Kapitel und hört sie gleich ab. Bis die Liste leer ist.

Grenzen: Whisper versteht manchmal «zu gut» und schreibt das richtige Wort, obwohl es falsch klang – darum bleibt der Fremdwörter-Scan nötig. Betonung und Tonhöhe erkennt es nicht. Wörter mit eigener Regel (z. B. `Neuchâtel = Nöscha-t'll`) erscheinen beim ersten Mal als «anders» mit der Regel daneben – klingt es gut: ✓ passt. Modell: `ABHOEREN_MODELL` in `audio.conf` (`small` = Standard, `medium` = genauer, langsamer). Tempo: Whisper nutzt alle echten Kerne, ab 6 Kernen 2 Kapitel gleichzeitig (Mac i9: 2 × 4 Threads). Der Computer wird dabei warm. Weniger: `ABHOEREN_THREADS="4"` oder `ABHOEREN_PARALLEL="1"` in `audio.conf`.

## Hörbuch: Andere Stimme

- `hb` → `hp` → `l`: alle deutschen und mehrsprachigen Stimmen von Azure, ♀ Frau · ♂ Mann.
- Nummer oder Namen eingeben (z. B. `de-CH-LeniNeural`), Tempo – die Probe spielt.
- «als Standard-Stimme? [j/N]» → `j`: steht dann in `audio.conf`. Die Aussprache-Liste der bisherigen Stimme kann übernommen werden (jede Stimme hat ihre eigene). Die MP3s kommen in einen eigenen Ordner.

Nur Multilingual-Stimmen (z. B. Ollie, Florian, Seraphina) können `{fr: …}` – andere sprechen solche Wörter in ihrer Sprache.

## Hörbuch: Befehle zum Kopieren

Ohne Menü: `hb` → `$` öffnet ein Terminal im Ordner `audio/` (oder Rechtsklick auf `audio/` → «Im Terminal öffnen»). Alle Zeilen gelten dort. `sh hb.sh` allein zeigt die Übersicht. Windows: `hb.bat` statt `sh hb.sh`; ohne mpv die MP3 doppelklicken.

Alles in einem

```
sh hb.sh komplett                    # texte → vertonen → paket → hoerprobe
sh hb.sh komplett tempo=-5%          # dasselbe mit anderem Tempo
cd .. && sh build.sh hoerbuch        # dasselbe vom Buchordner aus
```

Probieren

```
sh hb.sh probe                       # probe.txt, eingestellte Stimme
sh hb.sh probe l                     # Stimmen mit Nummer
sh hb.sh probe 2                     # mit Stimme 2 (Florian)
sh hb.sh probe 1 -10%                # Ollie, Tempo −10 %
sh hb.sh probe alle                  # alle Stimmen nacheinander (eine MP3 pro Stimme)
sh hb.sh probe probe-namen.txt       # eigener Probetext
sh hb.sh woerter                     # KLINGEN FALSCH anhören
sh hb.sh fremd server                # Fremdwörter: Prüfseite mit Speichern und ▶ (Ctrl+C beendet)
sh hb.sh fremd                       # dasselbe ohne Server → fremdwoerter.html
mpv probe-ollie-t-8.mp3              # anhören (der Name steht nach jedem Lauf da)
ls -t *.mp3 | head                   # die neusten Proben
rm probe-*.mp3 aussprache-*.mp3      # Proben aufräumen
```

Hörbuch

```
sh hb.sh texte                       # Texte aus der Buch-MD (zeigt Geänderte)
sh hb.sh vertonen                    # MP3 für alles, was fehlt oder geändert ist
sh hb.sh liste                       # Kapitel mit Kürzel und Zeichen
sh hb.sh 000000                      # nur die Ansage neu
sh hb.sh 0603,0605                   # diese Kapitel neu vertonen
sh hb.sh 06                          # ganzer Teil 6 neu
sh hb.sh 0603,0605 tempo=-5%         # zum Vergleichen mit −5 % (eigener Ordner)
sh hb.sh vertonen tempo=-5%          # ganzes Buch mit −5 %
sh hb.sh vertonen stimme=2           # ganzes Buch einmalig mit Florian
sh hb.sh stufe                       # Azure umschalten: F0 gratis ↔ S0 bezahlt (stufe s0 / stufe f0)
sh hb.sh abhoeren                    # Whisper hört ab, was neu ist → hoerpruefung.md (dann fremd server)
sh hb.sh abhoeren 0201,03            # diese Kapitel neu abhören
sh hb.sh abhoeren bericht            # nur die Liste neu (z. B. nach Änderungen in hoerpruefung-ok.txt)
```

Nachsehen und anhören

```
ls mp3-md-azure-ollie-t-8-k128/                         # alle MP3s
mpv mp3-md-azure-ollie-t-8-k128/02.01*                  # ein Kapitel
mpv mp3-md-azure-ollie-t-8-k128/                        # alle nacheinander
tail -40 mp3-md-azure-ollie-t-8-k128/einstellungen.txt  # letzter Lauf: Zeit, Aufruf, Einstellungen, Wörter
cat txt-md/02.01*                              # was die Stimme bekommt (vor den Aussprache-Regeln)
grep -n "Zeitstrahl" buch.txt                  # steht etwas im Hörbuch?
ls *.zip                                       # Sicherungen der ganzen Läufe
for f in mp3-md-azure-ollie-t-8-k128/*.mp3; do ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"; done | awk '{s+=$1} END {printf "%d Dateien, %d:%02d:%02d\n", NR, s/3600, s%3600/60, s%60}'
```

Vergleichen und neu machen

```
mv mp3-md-azure-ollie-t-8-k128 mp3-alt   # alten Stand beiseite, dann: sh hb.sh vertonen
sed -i 's/^MP3_KBIT=.*/MP3_KBIT="192"/' audio.conf   # Produktion (eigener Ordner …-k192)
sed -i 's/^AZURE_STIMME=.*/AZURE_STIMME="2"/' audio.conf   # Stimme 2 fest einstellen
```

## Hörbuch: Was vorgelesen wird

Vorgelesen: Widmung, Kernsatz, Text, Geschichten (`@@`), Zitate, Tabellen Zeile für Zeile, Zeitstrahl, Fotos als «Bild: Titel. Text.». Nicht: @TITLE, @IMPRINT, @NOTICE, Inhaltsverzeichnis, übrige @-Befehle, Teile aus UC (das Hörbuch gibt es nur für die normale Fassung). Kontrolle: `audio/buch.txt` (vorgelesen), `audio/buch-entfernt.txt` (weggelassen).

## Hörbuch: Was im Ordner audio liegt

- `audio.conf`, `aussprache-<stimme>.txt`, `probe.txt` (und eigene `probe-….txt`) – deine Einstellungen, Wörter und Probetexte (kommen zu GitHub, bleiben bei Updates).
- `hb.sh` – Starter für das Terminal: `sh hb.sh` zeigt alle Befehle (Windows: `hb.bat`).
- `probe-….mp3`, `aussprache-….mp3` – die letzten Proben (nicht zu GitHub).
- `txt-md/` – die Texte pro Kapitel (`t` ersetzt nur geänderte; ihr Datum zeigt `v`, was neu muss).
- `mp3-md-azure-<stimme>-t<tempo>-k<kbit>/` (z. B. `…-ollie-t-8-k128`) mit `einstellungen.txt`: jeder Lauf wird unten angehängt – Zeit, Aufruf, Einstellungen und die ganze Aussprache-Liste.
- `txt-md_<stimme>-t<tempo>-k<kbit>_<zeit>.zip` – wenn das ganze Buch vertont wird: Texte, Aussprache-Liste und `audio.conf` zur Sicherheit.

MP3, Texte und ZIPs kommen nicht zu GitHub.

## Hörbuch: Weitergeben (Paket und Hörprobe)

Verkauf in einem Rutsch (3.9.14): `hb` → `sv` (`sh hb.sh verkauf`). Startet nur, wenn F0 fertig ist (alles vertont und abgehört, Hörprüfung leer, Leseprobe und S0-Schlüssel da), dann: S0 mit Kosten-Frage → vertonen und abhören gleichzeitig (neue Stellen = Halt) → Hörbuch Standard + HiFi → Hörprobe MP3 + M4B + ZIP → Shop-Bilder → hochladen nach Frage. Bricht er ab, macht nochmals `d` dort weiter. Der Rechner schläft nicht ein; die Dauer jedes Schritts steht in `audio/verkauf/verkauf-protokoll.log`. Hochladen: in `audio.conf` je ein Befehl, `{datei}` = Pfad, z. B. `HOCHLADEN_STANDARD="sh ../../../dersinn-web/dl-server/dl-hochladen.sh dls hoerbuch {datei}"` (auch `_HIFI`, `_HOERPROBE`). Ohne Eintrag wird nichts hochgeladen – alles bleibt in `audio/verkauf/`.

F0-Probelauf (ab 4.5.26): `hb` → `6` fragt zuerst «↵ = S0 · f = F0-Probelauf» (ohne S0-Schlüssel ist f die Empfehlung; `sh hb.sh verkauf f0`). Der Probelauf macht dieselben Schritte gratis mit F0 – vertonen, was fehlt, Pakete, Hörprobe, Shop-Bilder – und legt alles nach `audio/verkauf/probelauf-f0/`. Kein S0, keine Kostenfrage, kein Hochladen, die Azure-Einstellung bleibt. Zum Ausprobieren auf jedem Computer; verkaufen nur die Fassung mit S0. Whisper-Abhören läuft in beiden Fällen nur, wenn es eingeschaltet ist (`hb` → `m` → `ab`).

Für den eigenen Shop, als Geschenk oder zum Download. Zuerst Texte aktuell (`t`) und alles vertont (`v`) – oder den Weg 1–6 im Menü `hb` (siehe «Dein Hörbuch bauen» unter Erste Schritte). Die Original-MP3s bleiben unverändert. Fehlt zu einem Text die MP3, bricht `paket` ab («zuerst vertonen»); MP3s ohne Text (alte Kapitel) kommen nicht ins Paket.

```
sh hb.sh paket               # → audio/verkauf/<Buch>-Hoerbuch_<Zeit>.zip
sh hb.sh hoerprobe           # → audio/verkauf/hoerprobe.mp3 (Ansage + erste Minuten, ausgeblendet)
sh hb.sh hoerprobe 0201 2    # anderes Kapitel, 2 Minuten
sh hb.sh hoerprobe vergleich # hoerprobe-96 / -128 / -192.mp3: dieselbe Stelle zum Vergleichen
```

Im ZIP: `MP3/01 Ansage.mp3` … (jedes Kapitel, Mono, `PAKET_KBIT`, mit Titel, Tracknummer, Album, Autor, Genre «Hörbuch» und Cover) · eine M4B (AAC 96 kbit) mit Kapitelmarken (das ganze Hörbuch in einer Datei, für Handy und Hörbuch-Apps) · `playlist.m3u8` (UTF-8) · `playlist.wpl` (Windows Media Player) · im Standard-Paket das ganze Hörbuch als `.m4b` (Kapitel, Cover) · `cover.jpg` · `LIESMICH.txt` (mit Hinweis «Gelesen von einer KI-Stimme»).

In `audio.conf`: `PAKET_KBIT` (128 = Hörbuch-Standard, 96 = kleiner; zum Entscheiden `hb` → `pr` → `v`), `HOERPROBE` (Kürzel und Minuten, z. B. `0002 3` = Vorwort), `COVER_QUADRAT` (quadratisches Bild in `audio/`; leer = Umschlag vorne), `AZURE_ABSPANN` (wird bei `t` als letztes Kapitel `99.00.00_Abspann` angelegt).

Qualität: Mit `MP3_KBIT="192"` liefert Azure verlustfrei (WAV 48 kHz), pureSATZ gleicht die Lautstärke an und macht erst am Schluss MP3 – das ist der Master. Das Paket rechnet daraus `PAKET_KBIT`. 128 im Master ist nur zum Testen.

## Hörbuch: Azure gratis oder bezahlt

Der Klang ist gleich. F0 = gratis, 0,5 Mio. Zeichen pro Monat, zum Testen. S0 = bezahlt (rund 15 USD pro Mio. Zeichen, ein Buch mit 80'000 Zeichen also etwa 1–2 Franken), für die Verkaufsfassung: Laut den Azure-Bedingungen darf nur Ton aus der bezahlten Stufe verkauft werden.

Ab 3.9.9 merkt sich jede MP3, mit welcher Stufe sie entstand (`texte.json`). Ist S0 eingestellt, vertont `v` alles neu, was noch mit F0 vertont ist – so ist die Verkaufsfassung sicher ganz S0.

- Im Azure-Portal eine zweite Speech-Ressource mit Tarif S0 anlegen (gleiche Region), Schlüssel 1 kopieren.
- `hb` → `az` → `2`: als S0-Schlüssel eingeben (kommt als `AZURE_SPEECH_KEY_S0` in `~/.config/pureSATZ/azure.conf`).
- `hb` → `fs`: umschalten. Oben im Menü steht `F0` oder `S0`, ebenso in jeder Lauf-Linie und in `einstellungen.txt`.

Bei S0 zeigen `v` und `a` vor dem Vertonen die Höchstkosten fürs ganze Buch und fragen `[J/n]`. Einfacher: `hb` → `sv` (Verkauf) stellt selbst auf S0 – aber erst, wenn mit F0 alles fertig geprüft ist – und lässt S0 danach stehen, damit spätere Korrekturen auch verkaufbar sind. Zum Probieren eines neuen Buchs mit `x` auf F0.

## Hörbuch: Kosten, Rechte, Verkauf

- F0 gratis bis 0,5 Mio. Zeichen pro Monat; Verbrauch: Azure-Portal → Speech-Ressource → Metriken. Die höhere Qualität (192) kostet nicht mehr – abgerechnet wird nach Zeichen.
- Für dich, Familie und Freunde: frei.
- Verkauf: `MP3_KBIT="192"`, die KI-Stimme angeben (Ansage), vorher die Azure-Bedingungen und die Regeln der Plattform prüfen – manche nehmen keine KI-Stimmen an. Die meisten wollen eine MP3 pro Kapitel (so wie hier).

## Hörbuch: Wenn etwas klemmt

Meldung | Was tun
«S0 eingestellt, aber kein S0-Schlüssel» | `hb` → `az` → `2` (Schlüssel eingeben) oder `hb` → `fs` zurück auf F0
«AZURE_SPEECH_KEY fehlt» | `hb` → `az` (Schlüssel eingeben). Danach gilt er sofort, auch in offenen Menüs und Terminals. Prüfen: `hb` → `c`
Hörprobe spielt nicht ab | mpv fehlt – die MP3 im Ordner `audio/` doppelklicken, oder mpv installieren (siehe «Einrichten»)
«Azure-Paket fehlt» | `hb` → `c` – installiert es in die `.venv` des Buchs
«Authentication error (401)» | Schlüssel oder Region falsch. `hb` → `c` zeigt die Länge: 84 (ältere 32) Zeichen stimmt – mehr = mehrfach eingefügt. Neu: `hb` → `m` → `az`, einmal einfügen, Region wie im Azure-Portal
«DNS resolution failed» / «Connection failed» | Keine Verbindung zu Azure – Internet prüfen. Oft kurz nach einem Neustart (auch in einer VM): kurz warten, nochmals. Windows hartnäckig: `ipconfig /flushdns` · `ipconfig /renew` · Test `nslookup switzerlandnorth.tts.speech.microsoft.com`
«Fehler» bei einem Kapitel | nochmals `v` – fertige Kapitel werden übersprungen
Kapitel klingt noch alt | zuerst `t` (Texte), dann `v`. Nur Aussprache geändert? Dann dieses Kapitel mit `k`
«MP3 ohne Text» | Kapitel umbenannt oder entfernt – die genannte alte MP3 von Hand löschen
Wort wird nicht ersetzt | ganzes Wort? Reihenfolge (lange vor kurzen)? Kein `$` oder Punkt am Ende?
Änderung in der Wörter-Datei ist weg | Editor hat überschrieben: Datei schliessen oder «Neu laden»

# Werkzeuge

## Sichern und zurückholen

Was | Wann | Wohin
md-history | automatisch bei jedem Bau | `md-history/`: jede MD-Datei mit Datum und Uhrzeit
sicherung.sh | von Hand, z. B. am Abend | ZIP des ganzen Buchs nach `../Sicherungen` (und Cloud)
sync.sh (GitHub) | am Anfang und am Ende | alle Änderungen, auch auf dem anderen Computer

Alte Fassung zurückholen: In `md-history/` die Datei mit passender Zeit öffnen (z. B. `Mein-Buch-buch_20261021-15-08-32.md`), den Absatz kopieren und ins Buch einsetzen. Nie die ganze Datei zurückkopieren, ohne zu vergleichen. Ganzes Buch: ZIP aus `../Sicherungen` auspacken.

`md-history-behalten: 200` = pro Datei nur die 200 neuesten Stände (leer = alle). `sicherung-behalten: 10` = nur die 10 neuesten ZIPs. `sh cleanup.sh` löscht md-history nie.

## Was hat sich geändert? (Stände)

Ich will … | Befehl
eine Runde abschliessen | `sh build.sh stand "Korrektur Eltern"`
die letzten Änderungen sehen | `sh build.sh aenderungen`
Änderungen seit Stand 3 | `sh build.sh aenderungen 3`
Änderungen seit einem Datum | `sh build.sh aenderungen 22.10.`
alle Stände (nummeriert, 1 = letzter) | `sh build.sh stand`

Am Schluss steht der Befehl zum Öffnen: `PDF: xdg-open "…"`. Ist seit dem letzten Stand nichts geändert, zeigt `aenderungen` die letzte Runde. Bei jeder Änderung steht das Datum: der erste Bau mit dieser Änderung (aus md-history/), «heute» = seither noch nicht gebaut.

Mehr: `sh build.sh aenderungen "Probedruck 1" "Probedruck 2"` vergleicht zwei Stände; `sh build.sh stand "Probedruck 1" 23.10.2026 15:00` hält einen Stand nachträglich fest (aus md-history/).

- Ergebnis: `…_Aenderungen.pdf` im Ausgabeordner der normalen Fassung (wird jedes Mal ersetzt). Oben eine Zusammenfassung («3 Absätze geändert · 1 neu · 1 gestrichen») und die betroffenen Kapitel, darunter nur die geänderten Absätze, nach Teil und Kapitel: neue Wörter grün und unterstrichen, gestrichene rot und durchgestrichen. Absätze in `@UC` / `@NORMAL` sind markiert («nur UC»). Am Schluss geänderte Werte aus Variablen und Umschlag sowie neue oder entfernte Stichwörter.
- Geschichten aus `geschichten/` stehen an ihrer Stelle im Buch und werden mitverglichen.
- Wo: Jeder Stand ist eine Kopie der Texte in `staende/<datum>_<name>/` (Buch-, Variablen-, Umschlag-MD, Stichwörter, Geschichten). Der Ordner kommt mit `sh sync.sh` auf die anderen Computer und ins ZIP; `sh cleanup.sh` löscht ihn nie. Einen Stand nicht mehr gebraucht: seinen Ordner löschen.
- Vergessen, den Stand festzuhalten? Mit Datum und Uhrzeit dahinter holt der Motor die letzte Fassung vor diesem Zeitpunkt aus `md-history/` (der Bau für die Bestellung hat sie dort automatisch gesichert). Nur Datum = bis Ende Tag, nur Uhrzeit = heute. Der Stand bekommt das Datum dieser Fassung.
- Der Name muss nicht vollständig sein: `sh build.sh aenderungen probe` findet «Probedruck 1», wenn es eindeutig ist.
- Tipp: Stand festhalten, bevor du den Probedruck bestellst. Dann zeigt `aenderungen` nach den Korrekturen genau, was du seit dem gedruckten Exemplar verbessert hast – und Testleser lesen nur das Neue.

## Auf mehreren Computern (Linux, Mac, Windows)

Das Buch als eigenes privates GitHub-Repository – dann wandern MD-Dateien, Stichworte, Fotos und Bilder mit. `.venv`, Ausgaben, Zwischenspeicher und `md-history` bleiben auf jedem Computer für sich (`.gitignore`).

```
sh sync.sh          # am Anfang und am Ende der Arbeit (Windows: sync.bat)
```

Einmalig im Buchordner: `git init -b main`, dann `gh repo create <buchname> --private --source . --push`. Auf dem anderen Computer neben pureSATZ: `gh repo clone <benutzer>/<buchname> <Buchordner>`, dann `sh build.sh`. Wurde dieselbe Stelle auf zwei Computern geändert, geht nichts verloren: deine Version bleibt, die andere liegt daneben als `…_KONFLIKT-anderer-Computer_….md` – vergleichen, übernehmen, löschen, nochmals `sh sync.sh`.

## Motor aktualisieren

```
sh update.sh            # auf GitHub nachsehen, Neuerungen zeigen, fragen, aktualisieren (Windows: update.bat)
sh update.sh pruefen    # nur nachsehen, nichts ändern
sh update.sh lokal      # aus dem Ordner ../pureSATZ statt von GitHub
```

Ersetzt wird nur der Ordner `motor/` – deine MD-Dateien, Stichworte, Fotos und Bilder bleiben unberührt. Der alte Motor bleibt als `motor-alt-…` liegen (nur der letzte, ältere räumt das Update weg). Braucht git und Internet, aber keine Anmeldung – pureSATZ ist öffentlich. Danach `sh build.sh schnell` und, wenn das Buch auf mehreren Computern liegt, `sh sync.sh`. Ohne Internet, aus dem Ordner `pureSATZ` neben dem Buch (oder eine Ebene höher, z. B. bei `buecher/Buch`): `sh update.sh lokal` (oder im Ordner pureSATZ: `sh setup/setup.sh motor ../<buch>`).

## Windows

Statt `sh build.sh …` einfach `build.bat …` (gleiche Optionen), ebenso `cleanup.bat`, `sicherung.bat` und `sync.bat`.

## Mit einer KI arbeiten

Füttere deine Lieblings-KI mit der Hilfe – und du bedienst pureSATZ im Flug. Die KI kennt dann die Einstellungen und sagt dir, was du wo eintragen musst. Es gibt drei Wege, je nachdem, wie viel Text dein KI-Chat aufnimmt:

Weg | Was du der KI gibst | Wann
Ganze Hilfe | `hilfe-ki.md` aus dem Buchordner hineinziehen – oder oben in der Hilfe «📋 für KI kopieren» | KI-Chats mit viel Platz (Abo)
Ein Teil | bei einem Abschnitt der Hilfe rechts «📋 für KI» – kopiert nur diesen Teil samt Hinweis für die KI | kostenlose KI-Chats, schnelle Fragen
Kurz | `readme4ki.txt` (kurze Regeln) und deine Frage | wenn gar nichts anderes passt

Den passenden Abschnitt findest du mit der Suche oben in der Hilfe oder im Menü mit `hf wort` (z. B. `hf isbn`). `hilfe-ki.md` entsteht zusammen mit `hilfe.html` – am besten die aus dem Buchordner, dort stehen auch die Variablen deines Buchs.

- Neuen KI-Chat öffnen (Claude, ChatGPT, Gemini …) und die Hilfe oder den Abschnitt einfügen (Ctrl+V).
- Die Datei dazugeben, um die es geht, z. B. `Mein-Buch-variablen.md`, die Buch-MD oder eine Druckdatei aus `druck/`.
- Fragen, z. B. «Wie bringe ich das Inhaltsverzeichnis auf zwei Seiten?» oder «Wie wird ein Foto so breit wie der Text?»
- Vorschlag übernehmen, dann `sh build.sh pruefen` – der Motor meldet sofort, falls etwas nicht passt.

Ein Abschnitt von Hand kopiert? Davor schreiben: «Hier ein Teil der Hilfe von pureSATZ. Beantworte damit meine Frage: …»

Regel für die KI: nur die Buchdateien ändern (MD, Variablen, Umschlag, `druck/`, Stichworte, Tabellen, Geschichten) – nie den Ordner `motor/`.

## Skripte und Kurzbefehle

Im Buchordner (Windows: dieselben Namen mit `.bat`):

Befehl | Wofür
`sh menu.sh` | Menü – alles mit einem Buchstaben
`sh build.sh …` | bauen, prüfen, Leseprobe, Stand … (alle Varianten: Abschnitt «Bauen»)
`sh sync.sh` | mit GitHub abgleichen (mehrere Computer)
`sh update.sh` | neuen Motor holen
`sh sicherung.sh` | ganzes Buch als ZIP sichern
`sh cleanup.sh` | aufräumen (zeigt zuerst die Liste, fragt); `sh cleanup.sh ausgaben` = auch die Ausgabeordner
`sh neu.sh "Titel"` | neue Geschichte anlegen; ohne Titel: Übersicht der Geschichten

Von Hand, für Spezielles (im Buchordner; `.venv/bin/python3` = das Python des Buchs, Windows `.venv\Scripts\python.exe`):

Befehl | Wofür | Beispiel
`python3 motor/manuskript.py` | Liste aller `@`-Befehle | –
`.venv/bin/python3 motor/booklet.py datei.pdf` | ein beliebiges PDF als Booklet zum Selberdrucken | `… booklet.py ausgabe-normal/Buch.pdf` → `Buch_booklet.pdf`
`.venv/bin/python3 motor/mockup.py <pdf>` | Werbebilder aus einem PDF (sonst `sh build.sh mockup`) | `… mockup.py ausgabe-normal/Buch.pdf`
`python3 motor/epub2.py <epub>` | EPUB 2 aus einem fertigen E-Book | `… epub2.py ausgabe-normal/Buch.epub` → `Buch_EPUB2.epub`
`python3 motor/rohdaten2cover.py druck/<datei>.md` | Coverrechner-Text lesen und zeigen, was der Motor eintragen würde (mit Seitenzahl: eintragen) | `… rohdaten2cover.py druck/tredition-a5.md 70`
`python3 motor/hilfe.py` | `hilfe.html` und `hilfe-ki.md` neu machen (sonst `sh build.sh hilfe`) | –
`python3 motor/einrichten.py` | Python-Umgebung `.venv` neu einrichten (braucht Internet), z. B. nach einem Python-Update | Ordner `.venv` vorher löschen
`python3 motor/geschichten.py "Titel"` | neue Geschichte (wie `sh neu.sh "Titel"`) | `… geschichten.py "Schutzschild hoch!"`
`python3 motor/update.py pruefen` | nur schauen, ob es einen neueren Motor gibt | –

Alle übrigen Module (`build.py`, `bauen.py`, `staende.py`, `personen.py` …) laufen über `sh build.sh …` und das Menü.

## Das pureSATZ Handbuch

Diese Hilfe gibt es auch als Buch, gesetzt mit pureSATZ selbst. Einmal anlegen, im Ordner pureSATZ:

```
sh setup/setup.sh handbuch/handbuch.txt
cd ../pureSATZ-Handbuch && sh build.sh handbuch
```

Danach entsteht die Buch-MD bei jedem Bau neu aus der Hilfe (`{buch-aus-hilfe}: ja` in der Variablen-Datei). Darum nie dort ändern, sondern in `START.md`, `motor/HILFE.md` und `handbuch/` (Einleitung, Stichworte). Text nur für die Webseite steht zwischen `::: nur-webhilfe` und `:::`, Text nur fürs Buch zwischen `::: nur-handbuch` und `:::`.

Zwei Ausgaben: normal = Linux & Mac (grüner Stempel), zweite Ausgabe = Windows (blauer Stempel), jede mit eigener ISBN. Die Befehle schreibt der Motor für Windows selbst um, wie der Umschalter oben in der Hilfe. In der Variablen-Datei des Handbuchs:

```
{zweite-ausgabe}: ja
{stempel-normal}: Linux & Mac
{stempel-uz}: Windows
{farbe-stempel-normal}: #2E7D32
{farbe-stempel-uz}: #1F5FA8
```

Verweise wie → «Tabellen» sind im PDF und E-Book klickbar; im Druck steht die Seite dabei. Verschiebt sich eine Seite beim Bau, meldet der Motor das – dann nochmals bauen.

## Werben: Leseprobe, Bilder, Shop-Texte

Was | So
Leseprobe (PDF und EPUB) | `sh build.sh leseprobe` – welche Kapitel: `{leseprobe}` in der Variablen-Datei; einmalig bestimmte Seiten: `sh build.sh leseprobe normal 18,20-22`
Werbebilder | `…_Mockup.jpg` und `…_Vorderseite.jpg` nach `final` im Ausgabeordner; neu: `sh build.sh mockup`
Cover-Bilder | `…_Cover-vorne.jpg`, `…_Cover-hinten.jpg` – randlos, für Shop und Webseite
Texte für Shops | `shop-angaben.txt` nach `final`: Beschreibung, Schlagwörter, Kategorie aus `{shop-beschreibung}`, `{shop-schlagwoerter}`, `{shop-kategorie}`
Termine | Fahrplan unter «Erste Schritte»: Newsletter, Vernissage, Geschenke

# Nachschlagen

## Spickzettel

```
sh menu.sh
```

Menü: die häufigsten Befehle mit einer Taste (s schnell, f final, k komplett, m MD, p PDF, o Ordner; ↑ = letzte)

```
sh sync.sh
```

Am Anfang und am Ende: Stand mit den anderen Computern abgleichen

```
sh build.sh schnell
```

Beim Schreiben: nur die Lese-PDFs, in wenigen Sekunden

```
sh build.sh
```

Alles als Entwurf: PDF, Druckdateien, E-Book

```
sh build.sh final
```

Druckfassung (mit Seitenbilanz und Shop-Angaben)

```
sh build.sh komplett
```

Vor Bestellung/Veröffentlichung: final + Leseprobe + Korrektur in einem Durchgang

```
sh build.sh pruefen
```

Nur prüfen: Variablen, Befehle, Fotos, Geschichten, Tabellen

```
sh build.sh leseprobe
```

Leseprobe als PDF und E-Book (einmalig andere Seiten: sh build.sh leseprobe uz 18,20,23)

```
sh build.sh korrektur
```

Korrekturfassung: A4, Zeilennummern, Rand für Notizen

```
sh neu.sh "Titel"
```

Neue Geschichte in geschichten/

```
sh neu.sh
```

Übersicht aller Geschichten (auch geschichten-uebersicht.html)

```
sh neu.sh tabelle "Titel"
```

Neue Tabelle in tabellen/

```
sh build.sh geschichten
```

Sammel-PDF aller Geschichten (mit «uz» auch unzensiert)

```
sh build.sh stand "Name"
```

Jetzigen Stand festhalten, z. B. bei einer Bestellung (ohne Name: alle Stände)

```
sh build.sh aenderungen
```

Was hat sich seit dem letzten Stand geändert? → …_Aenderungen.pdf

```
sh build.sh personen
```

Personen im Buch mit Seiten und Zeilen → personen-seiten.txt (zum Korrigieren)

```
sh build.sh personen Thomas
```

check_Thomas_Gegenlesen.pdf: seine Seiten zum Gegenlesen (aus den fertigen Lese-PDFs)

```
sh build.sh stichworte
```

Stichwortverzeichnis prüfen und Vorschläge → stichworte-vorschlag.txt ([+] = übernehmen)

```
sh build.sh stichworte uebernehmen
```

Mit [+] markierte Vorschläge an stichworte-<buch>.txt anhängen

```
sh build.sh hoerbuch
```

Hörbuch in einem: Texte → vertonen → Paket → Hörprobe (Linux, Azure-Schlüssel nötig)

```
sh update.sh
```

Neuen Motor von GitHub holen (lokal: sh update.sh lokal)

```
sh sicherung.sh
```

Ganzes Buch als ZIP sichern (alte Fassungen einzelner Dateien: Ordner md-history/)

```
sh cleanup.sh
```

Aufräumen: alte Motoren und Zwischenspeicher löschen, entfernen (delete) – fragt zuerst, md-history/ und Texte bleiben

```
sh build.sh hilfe
```

Diese Hilfe neu erzeugen und öffnen

```
sh build.sh covers
```

Cover neu berechnen: Text des Coverrechners (unten in druck/<datei>.md) lesen, Buchblock und Umschlag bauen (wie nur-druck final; prüfen ohne Bau: sh build.sh co)

```
sh build.sh co
```

Coverrechner: Stand des Umschlags je Fassung ansehen – baut nichts (Menü co öffnet dazu eine fällige Druckdatei)

```
sh build.sh isbn
```

ISBN prüfen (Prüfziffer) und Strichcode-PNG machen, wie `{isbn-bild}: auto` (Menü: is)

```
sh build.sh hilfe isbn
```

In der Hilfe suchen: zeigt die Abschnitte und öffnet die Hilfe gefiltert (Menü: hf isbn)

```
sh build.sh mockup
```

Werbebild: Vorder- und Rückseite mit Schatten (…_Mockup.jpg) für Webseite, Newsletter, Shop (grosse Cover-Bilder für E-Book-Shops entstehen mit dem E-Book: …_Cover-vorne.jpg)

## Befehle (@)

### So liest du einen Befehl

Beispiel: `@DECORATE-ABOVE-BOTTOM-34-UC Schön, dass du da bist.`

Teil | Bedeutung
`@` | jeder Befehl beginnt mit @ und steht auf einer eigenen Zeile
`UC- · N- …` | Fassung vorne (wenn nötig): alles nur in dieser Fassung
`DECORATE` | der Name, GROSS – z. B. NEWPAGE, LOGO, ASIDE
`-34 · -12` | Grösse oder Höhe in mm (wenn nötig)
`-REST · -BOTTOM · -GAP · -RIGHT · -LEFT` | Ort (wenn nötig): Mitte des Rests, unten, Lücke, daneben
`-UPRIGHT · -ITALIC · -ABOVE` | Stil (wenn nötig): aufrecht, kursiv, Linie nur oben
`-UC · -N` | Fassung hinten ⇄ (wenn nötig): Text in beiden Fassungen, Gestaltung nur dort
`Text` | nach dem ersten Leerzeichen

Nur angeben, was vom Standard abweicht. Bereiche: Befehl allein auf der Zeile, Ende mit @END. ⇄ = Fassung hinten möglich.

### Nur in einer Fassung
Schreibweise | Wirkung
`@UC-…` | vorne: Befehl oder Bereich samt Text nur in der Fassung UC, z. B. @UC-SPACER-14, #### @UC-PICTURE, @UC-DRAFT
`@NORMAL-… (@N-…) · @EBOOK-… · @PRINT-… · @SCREEN-…` | nur normal · nur E-Book · nur Druck · nur Lese-PDF
`@DECORATE-…-UC · @ASIDE-UC · @KEEP-TOGETHER-UC` | hinten: der Text steht in beiden Fassungen, die Gestaltung gilt nur in UC (-NORMAL, -N: nur normal). Geht bei @DECORATE, @DECORATE-TEXT, @ASIDE und @KEEP-TOGETHER, z. B. @DECORATE-REST-UPRIGHT-UC … @END

### Text
Schreibweise | Wirkung
`@ASIDE Satz` | ⇄ Randbemerkung: klein, kursiv, eingerückt
`**fett** · *kursiv* · \ am Zeilenende` | Markdown: fett, kursiv, Zeilenumbruch im Absatz

### Titelei
Schreibweise | Wirkung
`## @TITLE` | Titelseite; die Zeilen darunter: Titel, Untertitel, Zusatz
`## @IMPRINT` | Impressum; leer = der Motor setzt es je Ausgabe zusammen
`## @NOTICE` | Hinweis unten im Impressum (z. B. ersetzt keine Beratung)
`## @DEDICATION` | Widmung (Druck: eigene Seite rechts, unteres Drittel)
`## @DECORATE-PAGE Satz` | ein Satz allein auf einer Seite, zwischen zwei Linien mit Logo
`## @CONTENTS` | Inhaltsverzeichnis an dieser Stelle

### Seite, Abstand, Kopfzeile
Schreibweise | Wirkung
`@NEWPAGE` | neue Seite
`@NEWPAGE-RIGHT` | neue Seite, im Druck immer eine rechte
`@NEWPAGE-40` | neue Seite nur, wenn weniger als 40 mm Platz bleiben
`@SPACER-8` | 8 mm Leerraum
`@PAGE-CENTER` | Inhalt dieser Seite senkrecht mittig (wirkt beim Bauen mit k)
`@HEADER Text` | Kopfzeile ab hier ersetzen; «@HEADER» allein beendet es

### Sätze mit Linie und Logo (DECORATE)
Schreibweise | Wirkung
`@DECORATE-TEXT Satz` | ⇄ Satz kursiv, zentriert, ohne Linien
`@DECORATE Satz` | ⇄ Satz zwischen zwei Linien mit Logo
`@DECORATE-LOGO` | nur Linie mit Logo, ohne Text
`@DECORATE-TEXT-BOTTOM Satz` | ⇄ Satz kursiv unten auf der Seite
`@DECORATE-PAGE Satz` | Satz allein auf einer eigenen Seite
`@DECORATE-REST Satz` | ⇄ Satz zwischen Linien in der Mitte des Rests, danach neue Seite
`@DECORATE-ABOVE-REST Satz` | ⇄ Schlusssatz mit Linie nur oben, Mitte des Rests
`@DECORATE-ABOVE-BOTTOM-34 Satz` | ⇄ Schlusssatz, Oberkante 34 mm über dem Ende des Textes (Doppelseite gleich hoch)
`…-UPRIGHT · …-UPRIGHT-MAIN` | Schrift wie der Fliesstext (statt kursiv) · in der Hauptfarbe

### Logo
Schreibweise | Wirkung
`@LOGO-12` | Logo im Text, 12 mm breit (Bild: Variable logo)
`@LOGO-6-GAP` | Logo in die Lücke vor der nächsten Überschrift
`@LOGO-10-REST` | Logo in die Mitte des Rests, danach neue Seite
`@LOGO-10-BOTTOM` | Logo unten auf die Seite, danach neue Seite

### Bilder, Links, Tabellen, Geschichten
Schreibweise | Wirkung
`#### @PICTURE-60-RIGHT Titel` | Foto (Breite in mm, RIGHT/LEFT = Text fliesst herum); darunter datei:, text:, quelle:, alt:
`@PORTRAIT bild.png | Bildtext` | rundes Foto mit Ring
`@QR https://… | Text` | QR-Code mit Link; mehrere nebeneinander mit «;;»
`@QR-RIGHT url | Text` | QR-Code rechts, der nächste Absatz fliesst herum
`@#name` | Tabelle tabellen/name.csv («@#name quer» / «hoch»)
`@@name` | Geschichte geschichten/name.md einbinden

### Verzeichnisse und Schluss
Schreibweise | Wirkung
`@INDEX` | Stichwortverzeichnis (Liste: stichworte-<buch>.txt)
`@LIST-PICTURES · @LIST-TABLES` | Bilder- bzw. Tabellenverzeichnis an dieser Stelle
`@PICTURE-CREDITS` | Bildnachweis (Fotos mit «quelle:»)
`@BACK-COVER` | Rückseite (nur Lese-PDF)

### Bereiche: Befehl allein auf der Zeile … @END (kein Bereich im Bereich)
Schreibweise | Wirkung
`@UC … @END` | Text nur in der Fassung UC; ebenso @NORMAL (@N), @EBOOK, @PRINT (Druck), @SCREEN (Lese-PDF)
`@UC-BLOCK Titel … @END` | heller Kasten mit Titel – nur in der Fassung UC
`@DECORATE-REST … @END` | ⇄ Absätze zwischen zwei Linien mit Logo, in der Mitte des Rests (Abschluss eines Kapitels)
`@KEEP-TOGETHER … @END` | ⇄ bleibt auf derselben Seite
`@DRAFT … @END` | noch offen: mit «s» gelb, im Druck normal
`@NOTE Titel … @END` | Notiz an dich: nur im Entwurf sichtbar, nie gedruckt
`@TIMELINE … @END` | Zeilen «Jahr | Text» als Zeitstrahl

### Seite sieht nicht gut aus? – Lösungen
Problem | Lösung
Ein einzelner Satz rutscht allein auf die nächste Seite | in den Variablen «absatz-mitnehmen: ja» (der Absatz davor geht mit, wirkt mit f/k) – oder «@NEWPAGE-70» vor die letzte Überschrift davor – oder den Absatz kürzen
Neue Seite erzwingen | «@NEWPAGE»
Kapitel soll auf einer rechten Seite beginnen | «@NEWPAGE-RIGHT» davor
Überschrift steht allein unten auf der Seite | «@NEWPAGE-50» vor die Überschrift
Seite mit wenig Text wirkt verloren | «@PAGE-CENTER» an den Anfang der Seite
Grosse Lücke unten auf der Seite | Foto kleiner («@PICTURE-60»), Text kürzen oder «@LOGO-10-REST»
Mehr Luft zwischen zwei Absätzen | «@SPACER-8» (8 mm)
Text soll nicht getrennt werden | «@KEEP-TOGETHER» … «@END»

## Buchformate

In der Variablen-Datei: `{format}: a5` oder ein eigenes Mass `{format}: 150 x 215` (mm). Ränder und Schrift rechnet der Motor selbst (Masse laut epubli). Bindung, Rücken und Beschnitt stehen in der Plattform-Datei in `druck/`; dort auch ein abweichendes Druckformat.
format | Name | Seite | Textbreite | Schrift | Foto ganze Breite
`a5` | DIN A5 hoch | 148 × 210 mm | 115 mm | 10.2 pt | 1380 px
`taschenbuch` | Taschenbuch | 125 × 190 mm | 96 mm | 9.8 pt | 1152 px
`sachbuch` | Sachbuch | 135 × 205 mm | 104 mm | 10.0 pt | 1248 px
`a4` | DIN A4 hoch | 210 × 297 mm | 160 mm | 11.5 pt | 1920 px
`quadrat` | Quadrat | 205 × 205 mm | 165 mm | 10.8 pt | 1980 px

Foto ganze Breite = nötige Pixel für 300 dpi (Breite in mm × 12).

## pureSATZ im Netz (GitHub, Webseite)

Webseite | tgsteiger.github.io/pureSATZ/ | Download, die fünf Schritte für Linux, Mac und Windows, diese Hilfe online
GitHub | github.com/tgsteiger/pureSATZ | Quelltext, neueste Version, Änderungen (CHANGELOG)
Download (ZIP) | github.com/tgsteiger/pureSATZ/archive/refs/heads/main.zip | neuester Stand; Ordner «pureSATZ-main» in «pureSATZ» umbenennen
Fehler melden, Fragen | github.com/tgsteiger/pureSATZ/issues | Issues auf GitHub (öffentlich)
Lizenz | github.com/tgsteiger/pureSATZ/blob/main/LIZENZ.md | kostenlos für eigene Bücher, Quelltext einsehbar
E-Mail | puresatz (at) gsteiger.ch | Kontakt, Lizenzanfragen (GPL-3.0)

Neuen Motor holen: `sh update.sh` (holt ihn von GitHub, ohne Konto).

## Tipps aus der Praxis

Arbeiten im Alltag

- Beim Schreiben `sh build.sh schnell`, vor dem Hochladen oder Bestellen `sh build.sh final`. `nur-druck` braucht man kaum.
- Nach jeder Korrekturrunde `sh build.sh stand "Name"`. `sh build.sh aenderungen` zeigt dann, was du geändert hast.
- Am Anfang und am Ende der Arbeit `sh sync.sh` (mit GitHub).

Editor (z. B. ghostwriter)

- «Auto save» ausschalten, nur mit Ctrl+S speichern.
- Meldet der Editor «Datei wurde geändert – neu laden?»: mit Ja neu laden und erst danach weiterschreiben.
- Ändert jemand anders an der Datei (ein Skript, eine KI): sie vorher im Editor schliessen.
- Ging etwas verloren: Die letzten Fassungen liegen in `md-history/` (siehe «Sichern und zurückholen»).

Gestalten

- Mehrere Leerzeilen geben nicht mehr Abstand. Für Luft: `@SPACER-8`.
- `@DECORATE-REST` passt für kurze Abschlüsse am Ende eines Kapitels.
- Eine Dankesseite oder ein Nachwort wirkt als normales Kapitel ruhiger und steht im Inhaltsverzeichnis: `## Danke`, Text im Blocksatz, zum Schluss `@DECORATE-ABOVE-REST Gruss \` und darunter `Name`.
- Nur ein Logo oder eine Linie pro Seite – sonst wird es unruhig.
- Inhaltsverzeichnis: siehe Inhaltsverzeichnis gestalten.

Probedruck und Farben

- Farben am Bildschirm nur grob beurteilen. Was zählt, ist der Probedruck auf dem echten Papier (matt/glänzend, weiss/creme).
- Vor dem Buchdruck die Seitenenden prüfen: im Lese-PDF die letzte Zeile jeder Seite ansehen. Steht dort ein getrenntes Wort (Trennstrich vor dem Umblättern), in der MD `//` direkt davor setzen (`die //Geschichte`) – das Wort wandert ganz auf die nächste Seite. Erst ganz am Schluss: Jede Textänderung verschiebt die Umbrüche.
- Seitenzahl geändert: im Coverrechner der Druckerei neu rechnen, Text unter `## Coverrechner (Rohdaten)` ersetzen, dann `f` Buchdruck (Umschlag).

## Glossar

Begriff | Bedeutung
Ausgabe | ein Weg zum Leser: Druck normal, Druck unzensiert, E-Book … – je mit eigener ISBN und eigenem Impressum
Beschnitt | Rand, der beim Schneiden wegfällt; Bilder und Farben reichen bis dorthin
Booklet | A4-Blätter zum Falten – ein Probeexemplar zum Selberdrucken
Buchblock | der Innenteil des Buchs ohne Umschlag, eine PDF-Datei für die Druckerei
Coverrechner | Rechner der Druckerei: Rückenbreite und Umschlagmasse aus Seitenzahl und Papier
EAN-13 | der Strichcode mit der ISBN auf der Rückseite (auch Barcode)
EPUB | Dateiformat für E-Books
Fassung | normal oder UC: zwei Varianten desselben Buchs. Im Text `@NORMAL`/`@N` und `@UC`, im Terminal `normal` und `uc` (alt `uz`), Ordner `ausgabe-unzensiert`
Füllseite | leere Seite am Schluss, damit die Seitenzahl für die Druckerei aufgeht
ISBN | Nummer eines Buchs, eine pro Ausgabe
Lese-PDF | PDF zum Lesen am Bildschirm und zum Verschicken, mit Umschlag (Menü `s`, Ordner ausgabe-…)
Motor | pureSATZ selbst (Ordner `motor/`) – setzt das Buch
Plattform-Datei | `druck/<datei>.md`: die Technik einer Druckerei
Probedruck | bestelltes Testexemplar vor der Freigabe
Rücken | schmale Seite des Umschlags zwischen Vorder- und Rückseite
Stand | festgehaltener Zwischenstand – zeigt später, was sich geändert hat
Variable | `{name}: wert` in der Variablen-Datei; im Buch erscheint der Wert an der Stelle `{name}`
Logo | Zeichen des Buchs (`{logo}`), z. B. der Lotus; mit `@LOGO-…` und in den Linien von `@DECORATE`

## Wie pureSATZ entstanden ist

pureSATZ ist aus dem Satz des Buchs «Leben 1.0, 2.0, 3.0» gewachsen – zuerst ein paar Python-Skripte (`build.py`), dann der «Motor Leeres Buch», ab 2.9.5 pureSATZ. Der Name erinnert an pureRACE, die Zeitmess-Software des Autors von 1994. Gebaut mit KI-Unterstützung (Claude), Zeile für Zeile geprüft, getestet und am eigenen Buch erprobt.

 | 
Beginn | Mitte Oktober 2026 – erste Skripte für Druck-PDF, E-Book und Booklet
Erste Version im Git | 21.10.2026 (2.16.0)
Stand dieser Zeilen | 13.12.2026 (4.5.7) – rund 360 Versionen in 8 Wochen
Aufwand (geschätzt) | 43 Tage mit Arbeit an pureSATZ und am Buch, rund 90 Sitzungen. Belegt durch die Zeitstempel: mindestens 180 Stunden; mit der Woche vor dem Git, Testen, Probedrucken, Vorhören und Hörprüfung realistisch 250–300 Stunden – etwa 6 bis 7 volle Arbeitswochen in zwei Monaten
Wann | Vieles entstand in den Nachtstunden: fast die Hälfte der gespeicherten Versionen zwischen 20 Uhr und 6 Uhr, jede fünfte nach 23 Uhr – spät abends bis tief in die Nacht, manchmal bis in die frühen Morgenstunden (gegen 4 Uhr)
Die grossen Schritte | Oktober: Druck, E-Book, Booklet, Probedrucke · November: Menü, Hilfe, mehrere Computer, pureSATZ 3.0 (einheitliche Befehle), Hörbuch mit Azure · Dezember: Vorhören, Hörprüfung im Browser, Verkauf

Es geht weiter – aber der grosse Teil steht.

# Einrichten und GitHub

## Mein erstes Buch – in fünf Schritten

Nur schnell sehen, wie ein Buch aussieht? Im Ordner pureSATZ `sh hallo.sh` (Windows: `hallo.bat` doppelklicken). Klappt etwas nicht: Checkliste in `START.md`.

Für alle, die ein Buch schreiben möchten, auch ohne Erfahrung mit Linux. Ein Terminal öffnen (Linux: Strg+Alt+T), dann die Befehle Zeile für Zeile eintippen und mit Enter bestätigen.

## 1. Einmalig vorbereiten

Am einfachsten: Windows `START-Windows.bat` doppelklicken · Mac `sh START-Mac-imTerminal.sh` · Linux `sh START-Linux.sh` im Ordner pureSATZ. Der Start erledigt die Schritte 1 und 2 in fünf kurzen Schritten: Technik, Ort (`Buchprojekte`), Hallo-Buch, eigenes Buch (Titel, Untertitel, Autor, Format), Extras. Von Hand geht es so: Im Ordner pureSATZ das Einrichte-Skript starten – es prüft alles, installiert, was fehlt, und fragt, ob du mit GitHub arbeiten willst (freiwillig):

```
bash pc-einrichten/linux-einrichten.sh        # Linux
bash pc-einrichten/mac-einrichten.sh          # Mac
```

Windows: `pc-einrichten\win-einrichten.bat` doppelklicken. Danach `setup\setup.bat` und `build.bat` statt `sh setup/setup.sh` und `sh build.sh`. Alles Weitere, auch GitHub und ein zweiter Computer: `INSTALLATION.md`.

## 2. Ein neues Buch anlegen

Schon in LibreOffice oder Word geschrieben? Dann geht auch `sh import/import-text.sh manuskript.odt` (Testphase, siehe `INSTALLATION.md`). Sonst:

```
cd "Pfad/zu/pureSATZ"
sh setup/setup.sh
```

Das Programm fragt Titel, Autor, einen kurzen technischen Namen (z. B. `Mein-Buch`), Format und Bindung ab. Daneben entsteht der Ordner `Mein-Buch` mit vier Dateien:

- `Mein-Buch-variablen.md` – Angaben zum Buch (Titel, ISBN, Format, Farben)
- `Mein-Buch-buch.md` – hier schreibst du (ein Demo-Kapitel zeigt alle Möglichkeiten)
- `Mein-Buch-umschlag.md` – Texte für Vorder- und Rückseite
- `stichworte-Mein-Buch.txt` – Stichwortverzeichnis

## 3. Schreiben

Die MD-Dateien mit einem Markdown-Editor öffnen (z. B. ghostwriter, Typora oder einem einfachen Texteditor). Erst das Demo ansehen, dann löschen und eigenen Text schreiben. Fotos kommen in den Ordner `fotos/` (Hinweise zur Grösse: `fotos/readme.txt`).

Eine Tabelle? Das Demo-Kapitel zeigt eine (`tabellen/muster.csv`). `sh neu.sh tabelle "Titel"` legt in `tabellen/` eine CSV-Datei an (mit LibreOffice bearbeiten, als «Text CSV» speichern); im Buch bindet eine Zeile `@#name` sie ein.

Lieber einzelne Geschichten? `sh neu.sh "Titel"` legt in `geschichten/` eine eigene Datei an; im Buch bindet eine Zeile `@@name` sie ein. Übersicht: `sh neu.sh` oder `geschichten-uebersicht.html` im Browser.

## 4. Anschauen

```
cd "Pfad/zu/Mein-Buch"
sh build.sh
```

Beim ersten Mal wird einmalig eine Python-Umgebung eingerichtet (Internet nötig, ca. 1 Minute). Danach liegt das PDF im Ordner `ausgabe-normal/`. Nach jeder Änderung: einfach wieder `sh build.sh`. Welche Datei wofür ist (Druckerei, E-Book, Werbung, Probedruck), steht zuoberst in `ausgabe-normal/00-UEBERSICHT.txt`.

## 5. Drucken lassen

```
sh build.sh final
```

- Das Probedruck-Booklet ausdrucken (A4, doppelseitig, kurze Kante) und auf Papier lesen.
- Die `CHECKLISTE.md` im Buchordner Punkt für Punkt abhaken.
- Bei epubli: `…_Buchblock.pdf` und `…_Umschlag_Hardcover.jpg` (bzw. Softcover) hochladen – `00-UEBERSICHT.txt` zeigt sie unter «Bei der Druckerei hochladen».
- Andere Plattform (BoD, KDP …) oder nur E-Book (XinXii, tolino …): Hilfe, Gruppen «Bauen und Drucken» und «E-Book».
- Die Texte für den Shop stehen in `ausgabe-normal/shop-angaben.txt`.

Zwischendurch sichern: `sh sicherung.sh` (Ziele in der Variablen-Datei unter `# TECHNIK`). Mit einer anderen KI arbeiten: ihr zuerst `readme4ki.txt` geben, dann die MD-Datei.

Mehr Hilfe: `README.md` im Buchordner. Wenn etwas nicht klappt, meldet `sh build.sh` den Fehler mit Zeilennummer – meistens ist es ein Tippfehler in einer Variablen oder einem Befehl.

## pureSATZ – Installation für ein eigenes Buch

Diese Anleitung ist für alle, die mit dem «pureSATZ» ein eigenes Buch schreiben möchten – auf Linux, Mac oder Windows. Das Buch bleibt privat: Es liegt auf deinem Computer und, wenn du willst, in deinem eigenen privaten GitHub-Repository.

Platzhalter in den Befehlen – bitte ersetzen:

Platzhalter | Bedeutung | Beispiel
`BENUTZER` | dein GitHub-Benutzername | `annamuster`
`NUMMER+BENUTZER@users.noreply.github.com` | deine geschützte GitHub-Mail (GitHub → Settings → Emails → «Keep my email addresses private») | `12345678+annamuster@users.noreply.github.com`
`MEIN-BUCH` | Name deines Buchs (Ordner und Repository, ohne Leerzeichen) | `Gartenjahr`

## 0. pureSATZ bekommen

pureSATZ liegt öffentlich auf GitHub: github.com/tgsteiger/pureSATZ. Holen geht ohne Einladung und ohne GitHub-Konto:

- Mit git (empfohlen): `git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ` (Schritt 2). Später holt `git pull` im Ordner pureSATZ den neuesten Stand.
- Als ZIP: auf github.com/tgsteiger/pureSATZ → Code → Download ZIP, auspacken und `start` doppelklicken (siehe unten) – er kopiert pureSATZ an einen festen Ort und nennt den Ordner richtig.

Neue Motor-Versionen holt jedes Buch selbst mit `sh update.sh` (Windows: `update.bat`) – ohne Anmeldung. Ein GitHub-Konto brauchst du nur, wenn dein Buch privat auf GitHub liegen und zwischen Computern wandern soll (Schritt 4). Ohne GitHub: Schritt 4 weglassen; gesichert wird mit `sh sicherung.sh` (ZIP). Nutzungsbedingungen: `LIZENZ.md`.

Am einfachsten: Im Ordner pureSATZ den Start aufrufen. Er führt in fünf Schritten durch: Technik (Python), Ort für die Bücher (`Buchprojekte` im Benutzerordner – nicht Downloads, nicht in einer Cloud), Hallo-Buch, dein eigenes Buch (Titel, Untertitel, Autor, Format) und Extras (GitHub, freiwillig). Enter nimmt jeweils den Vorschlag. Beim Ort kopiert er pureSATZ dorthin (nicht Downloads und nicht in eine Cloud wie OneDrive oder iCloud). Er darf beliebig oft laufen.

Linux | Mac | Windows
`sh START-Linux.sh` | `sh START-Mac-imTerminal.sh` (im Terminal) | `START-Windows.bat` (Doppelklick)

Danach:

```
Buchprojekte/
  pureSATZ/      die Werkstatt – hier nichts schreiben
  Hallo-Buch/    zum Ausprobieren, darf weg
  Mein-Buch/     dein Buch – hier schreibst und baust du
```

Mac: Terminal öffnen (Cmd+Leertaste, «Terminal», Enter), `sh ` tippen, `START-Mac-imTerminal.sh` ins Fenster ziehen, Enter. (Ein Doppelklick geht nicht: der Mac sperrt heruntergeladene Startdateien; der Start hebt die Sperre auf.) Im Buchordner öffnet `Terminal hier` (Windows, Mac) per Doppelklick das Befehlsfenster genau dort. Die Skripte dahinter: `bash pc-einrichten/linux-einrichten.sh` · `bash pc-einrichten/mac-einrichten.sh` · `pc-einrichten\win-einrichten.bat` (ohne Angabe: der ganze Ablauf; `--technik` bzw. `--extras` nur diese Teile auf Linux/Mac). Die Schritte unten sind dasselbe von Hand.

Hörbuch (Linux, Mac, Windows, freiwillig): braucht ein kostenloses Azure-Konto und ffmpeg (Linux `sudo apt install ffmpeg mpv` · Mac `brew install ffmpeg mpv` oder `sudo port install ffmpeg mpv` · Windows `winget install Gyan.FFmpeg`); den Schlüssel gibst du im Menü ein (`hb` → `s`) – alles in der Hilfe «Hörbuch: Einrichten». Im Menü `hb`. Für die Fremdwörter-Prüfung (`hb` → `u`) zusätzlich die Wörterbücher: `sudo apt install hunspell hunspell-de-ch hunspell-fr hunspell-es hunspell-it hunspell-en-gb` (`hb` → `c` prüft sie) · Windows: `hb` → `c` lädt die LibreOffice-Wörterbücher und spylls (kein LibreOffice nötig).

Ghostscript (freiwillig): nur nötig, wenn eine Druckerei CMYK verlangt (z. B. tredition, `{farbmodus}: cmyk` in der Druckdatei). Die Einrichte-Skripte fragen danach. Von Hand: Linux `sudo apt install ghostscript` · Mac: siehe «Mac: Zusatzprogramme» unten · Windows `winget install ArtifexSoftware.GhostScript`. Ohne Ghostscript bleiben die Druckdateien RGB.

Schreibprogramm (Windows, freiwillig): Die Einrichtung bietet am Schluss ghostwriter an (ca. 150 MB, neuste portable Version von GitHub, nach `%LOCALAPPDATA%\Programs\ghostwriter`, ohne Administratorrechte), mit Eintrag im Startmenü; `.md`-Dateien öffnen dann damit. Von Hand: https://github.com/KDE/ghostwriter/releases/latest → `…_win64_portable.zip` entpacken. Linux: ghostwriter aus der Paketverwaltung. Mac: die Einrichtung bietet CotEditor an (App Store), Alternative Geany – siehe «Mac: Zusatzprogramme» unten.

## Linux (Terminal)

```
## 1. Werkzeuge (einmalig)
sudo apt install git python3-venv

## 2. pureSATZ holen (öffentlich, ohne Anmeldung)
mkdir -p ~/Buchprojekte && cd ~/Buchprojekte
git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ

## 3. Eigenes Buch anlegen – fragt Titel, Untertitel, Autor, Name, Format …
cd pureSATZ
sh setup/setup.sh                                     # legt daneben den Ordner ../MEIN-BUCH an

## 4. Optional: Buch privat mit deinem GitHub verbinden (einmalig, braucht ein GitHub-Konto)
sudo apt install gh
gh auth login                                   # GitHub.com → HTTPS → Yes → Login with a web browser
git config --global user.name "Vorname Nachname"
git config --global user.email "NUMMER+BENUTZER@users.noreply.github.com"
cd ../MEIN-BUCH
git init -b main
git add .
git commit -m "Erster Stand"
gh repo create MEIN-BUCH --private --source . --push

## 5. Alltag
sh sync.sh              # am Anfang und am Ende der Arbeit (nur mit Schritt 4)
sh build.sh schnell     # beim Schreiben: Lese-PDF in wenigen Sekunden
sh build.sh final       # Druckfassung
sh update.sh            # neue pureSATZ-Version ins Buch holen
```

## Mac: Zusatzprogramme

Alles freiwillig – pureSATZ läuft auf dem Mac auch ohne.

- CotEditor (empfohlen, Schreibprogramm für die MD-Dateien): im App Store «CotEditor» suchen → Laden. `.md` immer damit öffnen: Rechtsklick auf eine `.md` → Informationen → Öffnen mit: CotEditor → Alle ändern.
- Geany (Alternative zu CotEditor, kostenlos, auch für Linux und Windows): geany.org → Download → macOS. Blockiert der Mac es beim ersten Start: Systemeinstellungen → Datenschutz & Sicherheit → «Dennoch öffnen».
- Homebrew (nur nötig für Ghostscript): Installationsbefehl von brew.sh ins Terminal kopieren, Enter. Fragt nach dem Mac-Passwort (es erscheint nichts beim Tippen), dauert einige Minuten. Auf älteren Intel-Macs läuft Homebrew nur noch eingeschränkt.
- Ghostscript (nur für CMYK-Druck, `{farbmodus}: cmyk`): mit Homebrew `brew install ghostscript`. Ist Homebrew da, fragt die Einrichtung selbst danach. Ohne Ghostscript bleiben die Druckdateien RGB.

## Mac (Terminal) – Intel und Apple-Chip

pureSATZ braucht auf dem Mac weder Homebrew noch `gh`: pureSATZ einmal als ZIP oder mit `git clone` holen, dann richtet `pc-einrichten/mac-einrichten.sh` den Rest ein.

```
## 1. Apple-Werkzeuge (bringen git mit) – Fenster «Installieren» klicken
xcode-select --install
#   Python 3.10+ von python.org: «macOS 64-bit universal2 installer» (Intel und Apple-Chip)

## 2. pureSATZ holen (öffentlich, ohne Anmeldung)
mkdir -p ~/Buchprojekte && cd ~/Buchprojekte
git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ

## 3. Rest einrichten: prüft Werkzeuge, Python, git-Name/Mail, GitHub-Zugang; holt auf Wunsch Bücher
cd pureSATZ
bash pc-einrichten/mac-einrichten.sh            # hält es an: Anweisung befolgen, nochmals starten

## 4. Neues Buch anlegen (oder bestehendes mit pc-einrichten/mac-einrichten.sh holen)
sh setup/setup.sh

## 5. Optional: Buch privat mit GitHub verbinden (einmalig; braucht Konto und Token, siehe Kasten unten):
##    auf github.com/new ein leeres privates Repository MEIN-BUCH anlegen (ohne README), dann:
cd ../MEIN-BUCH
git init -b main
git add .
git commit -m "Erster Stand"
git remote add origin https://github.com/BENUTZER/MEIN-BUCH.git
git push -u origin main

## 6. Alltag
sh sync.sh              # nur mit Schritt 5
sh build.sh schnell
sh build.sh final
sh update.sh            # neue pureSATZ-Version ins Buch holen
```

GitHub-Token (Mac, einmalig – nur für ein eigenes privates Buch-Repository) – GitHub nimmt im Terminal kein Passwort an:

- github.com/settings/tokens → Generate new token → Generate new token (classic)
- Note: «Mac Buchmotor» · Expiration: No expiration (gelbe Warnung darf man ignorieren)
- Nur den obersten Haken `repo` setzen – die Unterpunkte kommen automatisch mit. Sonst nichts.
- Generate token → Token (`ghp_…`) kopieren, er wird nur einmal angezeigt.
- Beim ersten `git push` oder `git clone` deines Buchs: Username = GitHub-Benutzer, Password = Token (Cmd+V; das Terminal zeigt absichtlich nichts an), Enter. Der Mac merkt ihn sich im Schlüsselbund.

Häufige Fehler:

- `Authentication failed` → kein oder falscher Token. Gespeicherten Versuch vergessen: `printf "protocol=https\nhost=github.com\n\n" | git credential reject`, dann nochmals.
- `403 Write access to repository not granted` → Haken `repo` fehlt: Token löschen, neuen machen.
- Einfügen geht nicht → anderes Terminal nehmen (Programme → Dienstprogramme → Terminal).
- Token nie in einen Chat oder eine Datei kopieren; ist das passiert: auf github.com/settings/tokens löschen, neu machen.

## Windows (cmd)

Befehlsfenster öffnen: im Explorer in die Adresszeile `cmd` tippen, Enter (oder `Terminal hier` doppelklicken).

```
rem 1. Werkzeuge (einmalig) - danach das Fenster SCHLIESSEN und NEU OEFFNEN
rem    («--source winget» umgeht den Store-Fehler «Serverzertifikat» auf älterem Windows 10)
winget install -e --source winget --id Python.Python.3.12
winget install -e --source winget --id Git.Git

rem 2. pureSATZ holen (öffentlich, ohne Anmeldung)
mkdir "%USERPROFILE%\Buchprojekte"
cd /d "%USERPROFILE%\Buchprojekte"
git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ

rem 3. Eigenes Buch anlegen
cd pureSATZ
setup\setup.bat

rem 4. Optional: Buch privat mit GitHub verbinden (einmalig, braucht ein GitHub-Konto)
rem    nach der Installation von gh das Fenster schliessen und neu öffnen
winget install -e --source winget --id GitHub.cli
gh auth login
git config --global user.name "Vorname Nachname"
git config --global user.email "NUMMER+BENUTZER@users.noreply.github.com"
cd ..\MEIN-BUCH
git init -b main
git add .
git commit -m "Erster Stand"
gh repo create MEIN-BUCH --private --source . --push

rem 5. Alltag (im Buchordner)
rem    sync.bat nur mit Schritt 4; update.bat holt eine neue pureSATZ-Version ins Buch
sync.bat
build.bat schnell
build.bat final
update.bat
```

## Mit LibreOffice oder Word schreiben (Testphase)

Wer lieber in LibreOffice Writer oder Word schreibt, kann daraus ein Buch machen lassen. Diese Funktion ist noch in der Testphase und nicht voll ausgereift – das Ergebnis immer im PDF kontrollieren.

Regeln für das Dokument:

- Formatvorlagen benutzen: Titel, Untertitel, Überschrift 1 / 2 / 3, Standard bzw. Textkörper, Zitat.
- Erlaubt: fett, Aufzählungen, Links, manueller Seitenumbruch.
- Bilder über Einfügen → Bild einfügen, ohne «Verknüpfen». Bildunterschrift: Rechtsklick → Beschriftung einfügen. Beschreibung fürs E-Book: Rechtsklick → Eigenschaften → Optionen → Alternativtext.
- Speichern als .odt (LibreOffice) oder .docx (Word). Alte .doc-Dateien wandelt LibreOffice um, falls installiert.
- Zwei oder mehr «Überschrift 1» mit «Überschrift 2» darunter werden Teile (eigene Teil-Seite) mit Kapiteln, sonst wird «Überschrift 1» ein Kapitel.
- Nicht übernommen: Fussnoten, Kommentare, Kursivschrift; Tabellen nur als Text.

Befehl (im Ordner pureSATZ):

```
sh import/import-text.sh manuskript.odt --autor "Vorname Nachname"      # Windows: import\import-text.bat manuskript.odt …
cd ../Manuskript-Titel
sh build.sh schnell
```

Es entsteht ein Buchordner neben pureSATZ (Name aus dem Titel, sonst `--name Mein-Buch`) mit dem Text, den Bildern in `fotos/` und `IMPORT-BERICHT.txt`: was übernommen wurde und was nicht. Danach geht es weiter wie bei jedem Buch – ab hier wird in der MD-Datei weitergeschrieben.

## Dasselbe Buch auf einem zweiten Computer

Werkzeuge wie oben (Schritt 1), dann im Ordner neben pureSATZ (Mac: einfacher mit `bash pc-einrichten/mac-einrichten.sh` in pureSATZ – fragt nach dem Repository-Namen; oder `git clone https://github.com/BENUTZER/MEIN-BUCH.git MEIN-BUCH`):

```
gh repo clone BENUTZER/MEIN-BUCH MEIN-BUCH
cd MEIN-BUCH
sh build.sh schnell        # Windows: .\build.bat schnell – richtet beim ersten Mal Python ein
```

Ab dann auf beiden Computern: `sh sync.sh` am Anfang und am Ende (Windows: `.\sync.bat`). Wurde auf beiden Computern dieselbe Stelle geändert, geht nichts verloren: Deine Version bleibt, die andere liegt daneben als `…_KONFLIKT-anderer-Computer_….md` – vergleichen, übernehmen, löschen, nochmals `sh sync.sh`.

## Verbesserungen am Motor übernehmen

```
cd pureSATZ
git pull                              # neueste Version holen
sh setup/setup.sh motor ../MEIN-BUCH        # Windows: .\setup\setup.bat motor ..\MEIN-BUCH
cd ../MEIN-BUCH
sh sync.sh                            # neuer Motor geht auch auf den zweiten Computer
```

Der alte Motor bleibt als `motor-alt-…` im Buch, bis du `sh cleanup.sh` laufen lässt.

## Wie weiter?

- `ERSTES-BUCH.md` im Ordner pureSATZ: fünf Schritte vom Anlegen bis zur Bestellung.
- `README.md` in deinem Buchordner: alle Befehle und Möglichkeiten.
- `readme4ki.txt` in deinem Buchordner: kurze Regeln für eine KI, die beim Schreiben hilft.
- Fragen und Fehler: Screenshot an die Person, die dir pureSATZ gegeben hat.

## pureSATZ auf GitHub – für den Betreuer von pureSATZ

Diese Seite ist für die Pflege von pureSATZ selbst. Wer pureSATZ nur nutzen will, braucht sie nicht: siehe `INSTALLATION.md` (Holen geht ohne Konto, das Repository ist öffentlich).

Das Repository enthält nur diesen Ordner (Motor, Vorlage, Demo). Bücher wie `MeinBuch` liegen daneben und kommen nie hinein. `.gitignore` hält Ausgaben, `.venv`, `md-history` und Sicherungen fern.

## Einmalig einrichten (ca. 15 Minuten)

1. Programme installieren (Linux Mint / Ubuntu):

```
sudo apt install git gh
```

Mac: ohne Homebrew, siehe unten (`pc-einrichten/mac-einrichten.sh`) · Windows: «Git for Windows» und «GitHub CLI» von git-scm.com bzw. cli.github.com.

2. Bei GitHub anmelden (öffnet den Browser, Benutzer, z. B. `deinname`):

```
gh auth login
```

Antworten: `GitHub.com` → `HTTPS` → `Yes` → `Login with a web browser`.

3. Name und Mail für Git – die «noreply»-Adresse, damit deine Mail nicht sichtbar wird (GitHub → Settings → Emails → «Keep my email addresses private», dort steht die Adresse):

```
git config --global user.name "Vorname Nachname"
git config --global user.email "NUMMER+deinname@users.noreply.github.com"
```

4. Repository anlegen und hochladen (im Ordner pureSATZ, nur beim allerersten Mal):

```
git init -b main
git add .
git commit -m "pureSATZ, Motor $(cat motor/VERSION)"
gh repo create pureSATZ --public --source . --push
```

Fertig. Unter github.com/tgsteiger/pureSATZ → Actions läuft jetzt der Selbsttest auf Linux, Mac und Windows (ca. 5 Minuten). Grünes Häkchen = alles in Ordnung.

## Im Alltag

Was | Befehl (im Ordner pureSATZ)
Neuesten Stand holen (anderer Computer) | `git pull`
Änderung am Motor hochladen | `git add .` → `git commit -m "was geändert"` → `git push`
Was ist geändert? | `git status`
Motor ins Buch bringen (im Buch) | `sh update.sh` (von GitHub) oder `sh update.sh lokal` (aus `../pureSATZ`)

Regel: Den Motor nur in pureSATZ ändern, hochladen, dann in den Büchern `sh update.sh`. Wurde er doch im Buch geändert: `rsync -av --exclude "__pycache__" MeinBuch/motor/ pureSATZ/motor/`, dann in pureSATZ `git status` (nur `motor/…` geändert?), `git add motor`, `git commit`, `git push`.

## Auf einem anderen Computer (Mac, Windows)

Herunterladen geht ohne Anmeldung (öffentlich). Zum Hochladen von Motor-Änderungen braucht es die Anmeldung: Linux/Windows `gh auth login`, Mac ein Token (siehe `INSTALLATION.md`, Abschnitt Mac).

Mac (Terminal; Intel und Apple-Chip, ohne Homebrew – Homebrew läuft auf Intel-Macs nicht mehr):

```
xcode-select --install                     # Apple-Werkzeuge mit git; Python 3.10+ von python.org (universal2)
mkdir -p ~/Documents/Buchprojekt-TGS && cd ~/Documents/Buchprojekt-TGS
git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ
cd pureSATZ
bash pc-einrichten/mac-einrichten.sh       # prüft alles, holt auf Wunsch eigene private Bücher (dafür Token)
```

Token, Fehlermeldungen und Lösungen: `INSTALLATION.md`, Abschnitt Mac.

Windows (cmd: im Explorer in die Adresszeile `cmd` tippen, Enter; nach den drei `winget`-Zeilen das Fenster schliessen und neu öffnen):

```
winget install -e --source winget --id Python.Python.3.12
winget install -e --source winget --id Git.Git
winget install -e --source winget --id GitHub.cli
gh auth login
git config --global user.name "Vorname Nachname"
git config --global user.email "NUMMER+deinname@users.noreply.github.com"
mkdir "%USERPROFILE%\Documents\Buchprojekt-TGS"
cd /d "%USERPROFILE%\Documents\Buchprojekt-TGS"
git clone https://github.com/tgsteiger/pureSATZ.git pureSATZ
cd pureSATZ
setup\setup.bat
```

Ein bestehendes Buch (z. B. MeinBuch) ist nicht auf GitHub: den Buchordner neben pureSATZ kopieren (Nextcloud oder ZIP aus `sicherung.sh`), dann im Buch `sh build.sh` bzw. `build.bat` – die Python-Umgebung richtet sich beim ersten Mal selbst ein (`.venv` vorher löschen, falls mitkopiert).

## Bücher zwischen Computern abgleichen

Jedes Buch kann ein eigenes privates Repository sein (z. B. `<benutzer>/<buchname>`). Einmalig im Buchordner:

```
cd ~/"Dokumente/02 Nebenerwerb/Buchprojekt-TGS/MeinBuch"
git init -b main
gh repo create meinbuch --private --source . --push
```

Danach auf jedem Computer nur noch `sh sync.sh` (Windows: `sync.bat`) – am Anfang und am Ende der Arbeit. Auf einem neuen Computer neben pureSATZ: `gh repo clone <benutzer>/<buchname> MeinBuch`, dann `sh build.sh`.

## Selbsttest von Hand

```
python3 test/selbsttest.py      # legt ein Testbuch in einem Temp-Ordner an und baut alles
```

## pureSATZ – Nutzungslizenz

© 2026 Thomas Gsteiger. Alle Rechte vorbehalten.

pureSATZ ist ein Satzsystem, das aus Markdown-Dateien Buch, Umschlag und E-Book macht. Der Quelltext ist öffentlich einsehbar («Source Available»), pureSATZ ist aber keine freie Software im Sinne einer Open-Source-Lizenz.

## Erlaubt

- pureSATZ kostenlos herunterladen und nutzen, um eigene Bücher zu setzen – privat oder beruflich, auch für Bücher, die verkauft werden.
- Die mit pureSATZ erstellten Bücher, PDFs und E-Books gehören vollständig ihren Autorinnen und Autoren. Ein Hinweis auf pureSATZ im Impressum ist willkommen, aber nicht Pflicht.
- Die Dateien im eigenen Buchordner anpassen, die dafür vorgesehen sind (Markdown-Dateien, Variablen, Stichworte, Fotos, Bilder, Schriften im Buchordner).

## Nicht erlaubt ohne schriftliche Zustimmung

- pureSATZ (vor allem den Ordner `motor/`) zu verändern und die veränderte Fassung weiterzugeben oder zu veröffentlichen.
- pureSATZ ganz oder in Teilen unter anderem Namen zu veröffentlichen.
- pureSATZ zu verkaufen, zu vermieten oder als Dienst gegen Bezahlung anzubieten.

Weiterentwickelt wird pureSATZ ausschliesslich vom Autor. Neue Versionen kommen über `sh update.sh`. Vorschläge und Fehlermeldungen sind willkommen – als Issue auf GitHub (github.com/tgsteiger/pureSATZ) oder per E-Mail an puresatz@gsteiger.ch.

## GPL-3.0 auf Anfrage

Wer pureSATZ für ein freies Projekt verändern und weitergeben möchte, kann auf Anfrage eine Lizenz nach der GNU General Public License, Version 3 (GPL-3.0) erhalten. Anfrage über GitHub oder an puresatz@gsteiger.ch.

## Gewähr

pureSATZ wird so zur Verfügung gestellt, wie es ist, ohne jede Gewähr. Für Fehler im Satz, in Druckdaten oder E-Books und für daraus entstehende Kosten oder Schäden wird keine Haftung übernommen. Druckdaten vor der Bestellung immer selbst prüfen.

## Schriften und Fremdbestandteile

- Die Schriften Lora und Poppins in `motor/fonts/` stehen nicht unter dieser Lizenz, sondern unter der SIL Open Font License 1.1 (siehe `motor/fonts/SCHRIFTEN-LIZENZ.md`).
- Verwendete Python-Pakete (reportlab, Pillow, pypdf, pypdfium2) haben ihre eigenen Lizenzen und werden beim Einrichten aus dem Internet geladen, nicht mit pureSATZ verteilt.
