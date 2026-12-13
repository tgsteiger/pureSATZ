# pureSATZ – vom Manuskript zum gedruckten Buch, E-Book und Hörbuch

Ein Satzsystem für Bücher aus Markdown: **alles steht in drei MD-Dateien**, der Motor macht das Layout –
auf Linux, Mac und Windows, kostenlos für eigene Bücher. Entstanden aus «Leben 1.0, 2.0, 3.0».

## Was pureSATZ kann – das Wichtigste zuerst

1. **Gedrucktes Buch** – Buchblock und Umschlag druckfertig (CMYK, Rücken, Beschnitt, Strichcode) für **tredition,
   epubli, BoD, KDP, Lulu** oder den Copyshop, Hardcover und Softcover, A5 · Taschenbuch · Sachbuch · A4 · Quadrat
   oder eigenes Mass. Druckbericht mit Seitenbilanz und Coverrechner, Probedruck als Booklet.
2. **PDF** – Lese-PDF für den Bildschirm, Leseprobe, Korrekturfassung mit Zeilennummern, Änderungs-PDF
   («was ist neu seit Runde 3?»), pro Person ein PDF zum Gegenlesen.
3. **E-Book** – **EPUB 3** mit Inhaltsverzeichnis, Bildbeschreibungen und Angaben zur Barrierefreiheit, auf Wunsch
   zusätzlich **EPUB 2** (`ebook-epub2: ja`) für Shops, die nur EPUB 2 annehmen (z. B. epubli). Leseprobe als EPUB.
4. **Hörbuch** – eine MP3 pro Kapitel, gelesen von einer KI-Stimme (Microsoft Azure), mit Aussprache-Liste,
   Abhören per Whisper, Vorhören und Hörprüfung im Browser, Pakete (Standard + HiFi, M4B-Hörprobe) – siehe unten.
5. **Alles andere** – zwei Ausgaben aus einem Text (z. B. «Unzensiert»), Menü mit einem Buchstaben pro Aufgabe,
   Geschichten sammeln, Tabellen aus CSV, Fotos, Farbschemas, Stichwortverzeichnis, Shop-Texte und Werbebilder,
   Hilfe mit Suche, Sicherung, Abgleich zwischen Computern, auf Wunsch GitHub.

**Webseite:** [tgsteiger.github.io/pureSATZ](https://tgsteiger.github.io/pureSATZ/) – Download, fünf Schritte, Hilfe online.

**Zum Starten:** ZIP auspacken, dann Windows `START-Windows.bat` doppelklicken · Mac im Terminal `sh START-Mac-imTerminal.sh`
(Datei ins Terminal ziehen) · Linux `sh START-Linux.sh`. Er führt in fünf Schritten durch: Technik (Python), Ort für die Bücher (`Buchprojekte` im Benutzerordner – nicht Downloads, nicht in einer Cloud), Hallo-Buch, dein eigenes Buch (Titel, Untertitel, Autor, Format) und Extras (GitHub, freiwillig). Enter nimmt jeweils den Vorschlag. Danach:

```
Buchprojekte/
  pureSATZ/      die Werkstatt – hier nichts schreiben
  Hallo-Buch/    zum Ausprobieren, darf weg
  Mein-Buch/     dein Buch – hier schreibst und baust du
```

Schritt für Schritt: `hilfe.html` doppelklicken und oben auf «Start» klicken.

**Nur schnell sehen, wie es aussieht?** Im Ordner pureSATZ `sh hallo.sh` (Windows: `hallo.bat` doppelklicken):
legt ein Beispielbuch an und öffnet das PDF. Checkliste dazu: **`START.md`** (auch in `hilfe.html`, Knopf «Start»).

Neu hier? Zuerst **`ERSTES-BUCH.md`** lesen – fünf Schritte vom Anlegen bis zur Bestellung.
Installation auf Linux, Mac oder Windows, auch für andere Personen mit eigenem Buch: **`INSTALLATION.md`**.

## Ein neues Buch beginnen

```sh
git pull                       # neuesten Stand von GitHub holen (wenn pureSATZ mit git geholt wurde)
sh setup/setup.sh              # fragt alles ab
sh setup/setup.sh start.txt    # nimmt die Werte aus setup/start.txt, fragt nur, was fehlt
```

Gefragt wird: Titel, Untertitel, Autor, **technischer Buchname** (Ordner und Dateien),
**Format** (a5, taschenbuch, sachbuch, a4, quadrat), **Bindung** (hardcover, softcover),
zweite Ausgabe, Ort, Jahr, Website, Verlagsadresse.

Das legt **neben** `pureSATZ` einen Buchordner an (z. B. `../Mein-Buch/`; ein leerer Ordner mit diesem Namen wird gefüllt):

| Datei | Inhalt |
|---|---|
| `Mein-Buch-variablen.md` | `# VARIABLEN` (Buch, Impressum, ein Abschnitt pro Ausgabe mit ISBN und Preis), `# TECHNIK`, `# LAYOUT` |
| `druck/` | Plattform-Dateien: Technik pro Druckerei (Rücken, Beschnitt, Strichcode) |
| `Mein-Buch-buch.md` | das Buch: Titelei und ein Demo-Kapitel mit allen Möglichkeiten |
| `Mein-Buch-umschlag.md` | Vorderseite, Buchrücken, Rückseite |
| `stichworte-Mein-Buch.txt` | Stichwortverzeichnis, eine Zeile pro Stichwort |
| `CHECKLISTE.md` | zum Abhaken vor der Bestellung |
| `readme4ki.txt` | kurze Anleitung für eine andere KI |
| `sync.sh`, `update.sh`, `.gitignore` | Buch zwischen Computern abgleichen, Motor-Update von GitHub (siehe `GITHUB.md`) |
| `fotos/`, `bilder/`, `build.sh`, `cleanup.sh`, `sicherung.sh`, `README.md`, `motor/` | Bilder, Bauen, Aufräumen, Sicherung, Hilfe, Satzsystem |

Alle MD-Dateien haben dieselben Regeln: Überschriften `#`, `##`, `###`, Werte als `{name}: wert` (derselbe Name erscheint im Buch als `{name}`),
darunter die Erklärungen als `> {name}: …`. Im Buchtext beginnt alles, was pureSATZ ist, mit `@` (z. B. `@DECORATE Satz`). Danach im Buchordner:

```sh
sh build.sh             # Entwurf
sh build.sh schnell     # nur Lese-PDFs, beim Schreiben
sh build.sh final       # Druckfassung
sh build.sh leseprobe   # Leseprobe       sh build.sh korrektur   # Korrekturfassung
sh sicherung.sh         # ZIP-Sicherung (lokal und/oder cloud)
```

Die Hilfe zum Buch steht im Buchordner in `README.md`.

## Geschichten sammeln

Wer lieber einzelne Geschichten schreibt: jede Geschichte eine eigene Datei in `geschichten/`, im Buch eingebunden
mit einer Zeile `@@name`. `sh neu.sh "Titel"` legt eine an (Windows `neu.bat`), `sh neu.sh` zeigt die Übersicht,
`sh build.sh geschichten` macht ein Sammel-PDF; `geschichten-uebersicht.html` zeigt Stand, Wörter und Kanban.
Freiwillig. Details: `hilfe.html`, Abschnitt «Geschichten sammeln».

## Tabellen und Leseprobe

Tabellen als CSV in `tabellen/`, im Buch mit einer Zeile `@#name`; zu breite Tabellen werden verkleinert oder quer
gestellt (`@#name quer` / `@#name hoch`). Neue Tabelle: `sh neu.sh tabelle "Titel"`. Leseprobe nach Seiten:
`{leseprobe-seiten}: 14,16,17-20,22` (auch `-uz`), ohne Angabe die 4 Seiten nach dem Inhaltsverzeichnis.
Details: `hilfe.html`, Abschnitte «Tabellen» und «Bauen».

## Hilfe mit Suche

Jedes Buch hat eine `hilfe.html` (Doppelklick): alle Anleitungen, Befehle, Blöcke und die Variablen des Buchs auf
einer Seite, mit Suche und Schalter Linux/Mac ↔ Windows. `sh build.sh hilfe` erzeugt und öffnet sie. Eigene
Notizen in `meine-hilfe.md` stehen gleich danach («Meine Hilfe»). Diese Hilfe für den Ordner pureSATZ: `python3 motor/hilfe.py`.
«Erste Schritte» zeigt den Anfang (erstes PDF, Computer einrichten, Buch bauen, Hörbuch bauen, wenn etwas klemmt, Fahrplan),
darunter die Hilfe in Gruppen: Schreiben · Gestalten · Bauen und Drucken · E-Book · Hörbuch · Werkzeuge · Nachschlagen.

**Welche Datei wofür?** Nach jedem Bau steht im Ausgabeordner zuoberst `00-UEBERSICHT.txt`: was zur Druckerei geht,
was ins E-Book, was für Werbung und Probedruck – mit FINAL/ENTWURF, Datum und Uhrzeit jeder Datei.

## Aus LibreOffice oder Word (Testphase)

```sh
sh import/import-text.sh manuskript.odt --autor "Vorname Nachname"    # auch .docx; Windows: import\import-text.bat
```

Legt wie `setup/setup.sh` ein Buch an, aber mit dem Text, den Bildern und einem `IMPORT-BERICHT.txt`. Noch nicht voll
ausgereift – Regeln für das Dokument und Einschränkungen in `INSTALLATION.md`.

## Kapitelanfang (Initial)

Grosser Anfangsbuchstabe am Kapitelanfang: im Menü `ge` **Gestaltung …** wählen – wo (`0` aus, `1` erhöht,
`2`, `3`, `4` Zeilen oder `ti` im Kapiteltitel), Schrift (Textschrift, fett, Cinzel, Uncial, Fraktur), Farbe (gold,
blau, schwarz) und Kapitälchen; `v` zeigt eine Vorschau. Beispiel `ti c b` = im Titel, Cinzel, blau.
Im Titel auch für Zwischentitel: `ti23` (Stufen `##` und `###`), Farbe `ü` = wie die jeweilige Überschrift.
Oder in der Variablen-Datei: `{initial}: ja | titel`, `{initial-stufen}: 2 3`, `{initial-zeilen}: 2`, `{initial-schrift}: cinzel`,
`{initial-farbe}: haupt`.

## Drucken: Druckbericht und Coverrechner

`f` final baut die Druckdateien und öffnet danach den **Druckbericht** (`ausgabe-…/00-Druckbericht.pdf`, jedes Mal
neu, wieder öffnen mit `db`): Seitenbilanz, Umschlag, Coverrechner, ISBN, CMYK und Warnungen. `co` prüft den Umschlag,
ohne zu bauen, und sagt, welche Seitenzahl im Coverrechner der Druckerei einzugeben ist. Neu rechnen lassen: in der
Druckdatei die Zahl bei `{berechnet-fuer-seiten}` löschen. `bp` öffnet eine unstimmige Druckdatei von selbst; **●** im
Menü = neuer Coverrechner-Text liegt schon drin, `k` übernimmt ihn.

## E-Book: EPUB 3 und EPUB 2

`sh build.sh final` baut neben dem Druck das E-Book: `<datei>.epub` (EPUB 3 – tolino, KDP, Apple, BoD, XinXii),
`<datei>_Cover-vorne.jpg` und eine Liste mit den Shop-Angaben. Verlangt ein Shop EPUB 2 (epubli: «EPUB-Version zu
hoch»), in der Variablen-Datei `{ebook-epub2}: ja` – dann entsteht zusätzlich `<datei>_EPUB2.epub`. Jeder `git push`
prüft das E-Book des Testbuchs mit EPUBCheck.

## Hörbuch

Aus demselben Buch eine MP3 pro Kapitel, gelesen von einer KI-Stimme von Microsoft Azure (gratis zum Testen mit F0,
für den Verkauf S0). Im Menü `hb` – der Weg mit Empfehlung (↵ = nächster Schritt):

| Schritt | Was passiert |
|---|---|
| 1 Texte aus dem Buch | holt die Kapitel als Hörtexte (nur Geändertes) |
| 2 vertonen + prüfen | spricht die Kapitel und prüft die Länge (findet abgeschnittene Kapitel) |
| 3 Vorhören | im Browser schnell durchhören, Tempo bis 2×: Klick auf ein Wort = Hinweis (Aussprache · Betonung · Pause · Fremdsprache, schlecht / sehr schlecht) – nichts drücken = gut |
| 4 Hörprüfung | im Browser deine Stellen mit → weiter durchgehen: Wort und Satz anhören, Aussprache korrigieren (Sprache, ✎ eigene Schreibweise mit Pausen, IPA mit Betonungs- und Laut-Hilfe), Fassungen mit ‹ › vergleichen – speichert selbst, ⏹ beenden |
| 5 Schlusslauf | alle Korrekturen auf einmal neu vertonen + Längenprüfung – ist nichts mehr offen, weiter zu 6 |
| 6 Verkauf | Endfassung mit S0, Pakete (Standard + HiFi), Hörprobe als MP3 und M4B, Bilder, hochladen |

Oben zeigt eine farbige Leiste die Teile des Buchs (V · T1 · T2 …): rot = wenig, orange = halb, grün = fertig –
im Vorhören wie viel gehört ist, in der Hörprüfung wie viel erledigt ist. Die Aussprache-Liste
`audio/aussprache-<stimme>.txt` lässt sich ins nächste Buch mitnehmen.
`m` zeigt alle Einzelschritte, nach denselben Schritten 1–6 geordnet.
Braucht: Azure-Schlüssel (`hb` → `az`), ffmpeg, für IPA-Vorschläge espeak-ng; Abhören mit Whisper (faster-whisper) ist aus und nur noch auf Wunsch (`hb` → `m` → `ab`) –
`hb` → `c` prüft alles und sagt, was fehlt. Details: `hilfe.html`, Gruppe «Hörbuch».

## Weitere Aufrufe

```sh
sh setup/setup.sh motor ../Mein-Buch    # nur den neuesten Motor ins Buch (alter bleibt als motor-alt-…)
sh setup/setup.sh ../Mein-Buch          # bestehender Ordner: Fehlendes ergänzen
```

**Motor-Update im Buch selbst:** `sh update.sh` holt den neuesten Motor direkt von GitHub (`sh update.sh pruefen`
= nur nachsehen). Ein Ordner pureSATZ auf dem Computer ist dafür nicht nötig – praktisch für alle, die nur ihr Buch haben.

Bestehende Dateien werden **nie überschrieben**. Jedes Buch hat seinen eigenen Motor: So lässt sich
ein fertiges Buch auch in Jahren noch genau gleich erstellen.

## Formate (Masse laut epubli, Hardcover laut Coverrechner)

| Format | Seite | Hardcover-Deckel |
|---|---|---|
| `a5` (Standard) | 148 × 210 mm | 157 × 228 mm |
| `taschenbuch` | 125 × 190 mm | 134 × 208 mm |
| `sachbuch` | 135 × 205 mm | 144 × 223 mm |
| `a4` | 210 × 297 mm | 219 × 315 mm |
| `quadrat` | 205 × 205 mm | 214 × 223 mm |

Farben: unter `## Farben` mehrere Farbschemas, `{farbschema}: 2` schaltet um (Schema 1 = Grundlage).

Einschlag Hardcover 11 mm, Beschnitt Softcover und Innenseiten 3 mm – in der Plattform-Datei änderbar (`beschnitt-…`, `deckel-hardcover`). Eigenes Mass: `{format}: 150 x 215`. Weitere Formate: in `motor/build.py` bei `FORMATE`.

**Ausgaben und Plattformen:** In der Variablen-Datei hat jede Ausgabe einen Abschnitt (`## Ausgabe: Druck normal`, `Druck unzensiert`, `E-Book`, `E-Book unzensiert`, `PDF`) mit Plattform-Datei, ISBN, Preis und den Impressum-Zeilen dieser Ausgabe; das Impressum setzt der Motor daraus selbst zusammen. Die Plattform-Datei in `druck/` enthält nur Technik (Rücken, Beschnitt, Deckel, Papier, Strichcode) und zuunterst die Rohdaten aus dem Coverrechner; ändert sich die Seitenzahl, warnt der Bau. Muster in `vorlage/druck/` (epubli in allen Formaten, BoD A5 Hardcover, tredition A5 Hardcover). Testen ohne Umstellen: `sh build.sh final druck=bod-a5-hardcover` – baut nur die Druckdateien nach `ausgabe-test/bod-a5-hardcover/`. Andere Plattform (z. B. KDP): Musterdatei kopieren und die Werte aus deren Coverrechner eintragen.

## setup/start.txt

```text
TITEL = Mein Buch
UNTERTITEL = Eine Geschichte in drei Teilen
AUTOR = Vorname Nachname
NAME = Mein-Buch                  # technischer Buchname
FORMAT = a5                       # a5, taschenbuch, sachbuch, a4, quadrat
BINDUNG = hardcover               # hardcover, softcover
ZWEITE_AUSGABE = nein             # ja = zweite Ausgabe (Director's Cut …)
ZWEITE_NAME = Director's Cut
ORT = Ort
JAHR = 2027
WEBSITE = www.beispiel.ch
ADRESSE = Strasse 1, 3000 Bern, mail@beispiel.ch
```

## Inhalt dieses Ordners

| Datei / Ordner | Inhalt |
|---|---|
| `pc-einrichten/` (`linux-einrichten.sh`, `mac-einrichten.sh`, `win-einrichten.bat`) | Computer einmalig einrichten (Python, git, GitHub freiwillig) |
| `setup/` (`setup.sh`, `setup.bat`, `setup.py`) | neues Buch anlegen, Motor aktualisieren |
| `import/` (`import-text.sh`, `.bat`, `.py`) | Buch aus LibreOffice/Word anlegen (Testphase) |
| `setup/start.txt` | Beispielwerte für `sh setup/setup.sh start.txt` |
| `motor/` | Satzsystem: `manuskript.py` (liest und prüft die MD), `build.py`, `build-broschuere.py`, `build-epub.py`, `bauen.py`, `fassungen.py` (Leseprobe, Korrektur), `sicherung.py`, `sync.py`, `update.py` (Motor-Update von GitHub), `aufraeumen.py`, `einrichten.py`, `booklet.py`, `stichworte-vorschlag.py`, `layout.py` (Vorgaben), Schriften, Verzierung |
| `vorlage/` | `variablen.md`, `buch.md`, `umschlag.md`, `stichworte-buch.txt`, `build.sh`, `cleanup.sh`, `sicherung.sh`, `readme4ki.txt`, `README.md`, `CHECKLISTE.md`, Beispielbilder, Beispiel-PDF |

## Mit einer anderen KI arbeiten

Gib der KI zuerst `readme4ki.txt` (kurze Regeln, passt auch in kostenlose KI-Chats), dann die MD-Datei,
an der sie arbeiten soll. Danach `sh build.sh pruefen` – der Motor meldet sofort, falls etwas nicht passt.

## Voraussetzungen

- Python 3.10 oder neuer mit venv (Linux: `sudo apt install python3-venv`; Mac/Windows: von python.org)
- Internet beim ersten Einrichten der Python-Umgebung (reportlab, Pillow, pypdf, pypdfium2)
- Sonst nichts: Cover-JPG und E-Book-Titelbild macht pypdfium2 – auf Linux, Mac und Windows gleich.

| | Linux / Mac | Windows |
|---|---|---|
| Neues Buch | `sh setup/setup.sh` | `setup\setup.bat` |
| Bauen | `sh build.sh final` | `build.bat final` |
| Sichern / Aufräumen | `sh sicherung.sh` · `sh cleanup.sh` | `sicherung.bat` · `cleanup.bat` |

## GitHub

Anleitung: **`GITHUB.md`** (einrichten, hochladen, Alltag, anderer Computer). Bei jedem `git push` baut GitHub
ein Testbuch auf Linux, Mac und Windows (`test/selbsttest.py`) und prüft das E-Book mit EPUBCheck.
Nach einer Motor-Änderung: dasselbe Buch mit altem und neuem Motor bauen und mit `python3 test/vergleich.py <alt> <neu>`
Seite für Seite vergleichen (Text und Pixel, dazu die E-Books).
`motor/VERSION` und `motor/CHANGELOG.md` führen die Versionen. Bücher gehören nicht ins Repository.

## Lizenz

pureSATZ ist öffentlich einsehbar und darf kostenlos genutzt werden, um eigene Bücher zu setzen – die Bücher
gehören ihren Autoren. Verändern und weitergeben nur mit Zustimmung; GPL-3.0 auf Anfrage.
Details: **`LIZENZ.md`**. Die Schriften Lora und Poppins stehen unter der SIL Open Font License
(`motor/fonts/SCHRIFTEN-LIZENZ.md`).

## Kontakt und Webseite

Fragen und Fehler: [Issues auf GitHub](https://github.com/tgsteiger/pureSATZ/issues) oder puresatz@gsteiger.ch.
Die Webseite liegt in `docs/` (GitHub Pages) und wird mit `python3 docs/landingpage.py` erneuert
(baut das Hallo-Buch, macht die Bilder, kopiert die Hilfe).
