readme4ki.txt – Anleitung für eine KI, die an diesem Buch mitarbeitet
=====================================================================

AUFTRAG
Du hilfst beim Schreiben und Überarbeiten eines Buchs. Das Buch besteht aus Markdown-Dateien.
Ein Programm («Motor») macht daraus PDF, Druckdateien und E-Book. Du änderst nur Text und Werte
und hältst dich genau an die Regeln unten. Sonst kann der Motor das Buch nicht mehr bauen.

DATEIEN (nur diese darfst du ändern)
  @@NAME@@-buch.md        der Buchtext
  @@NAME@@-variablen.md   Werte: Titel, Autor, Format, Impressum, Ausgaben (ISBN, Preis), Shop-Texte, Farben …
  @@NAME@@-umschlag.md    Vorderseite, Buchrücken, Rückseite
  stichworte-@@NAME@@.txt Stichwortverzeichnis: ein Stichwort pro Zeile, Varianten mit |, # = Kommentar
  stichworte-vorschlag.txt Vorschläge (sh build.sh stichworte): [ ] durch [+] oder [x] ersetzen = übernehmen
  geschichten/*.md        einzelne Geschichten (falls es den Ordner gibt), siehe GESCHICHTEN unten
  tabellen/*.csv          Tabellen (falls es den Ordner gibt), siehe TABELLEN unten
  druck/*.md              Plattform-Dateien: Technik einer Druckerei (Rücken, Beschnitt, Papier, Strichcode), siehe DRUCK unten
NIE ändern: staende/ (festgehaltene Stände), ausgabe-*/ (auch 00-UEBERSICHT.txt, wird bei jedem Bau neu erstellt), Ordner motor/, *.sh, *.bat, *.py, md-history/, geschichten/UEBERSICHT.md, geschichten-uebersicht.html.

GESCHICHTEN (nur wenn es den Ordner geschichten/ gibt)
- Eine Geschichte = eine Datei geschichten/name.md. Erste Zeile «## Titel», darunter freiwillig
  «stand: idee|entwurf|ueberarbeiten|fertig», «stichworte: …», «quelle: …», dann Leerzeile und Text.
- Im Buch bindet eine eigene Zeile «@@name» die Geschichte ein. @@-Zeilen nie umbenennen, verschieben
  oder löschen ohne Auftrag. In einer Geschichte selbst gibt es kein @@.
- Überarbeitest du eine Geschichte, ändere nur ihre Datei. Den Stand nur ändern, wenn der Mensch es sagt.

TABELLEN (nur wenn es den Ordner tabellen/ gibt)
- Eine Tabelle = eine CSV-Datei tabellen/name.csv. Zeile 1 Bezeichnung, Zeile 2 Spaltenüberschriften,
  ab Zeile 3 Werte, optional letzte Zeile «Quelle: …». Trenner ; (wie in der Datei), Zeichensatz UTF-8.
- Im Buch bindet eine eigene Zeile «@#name» die Tabelle ein (optional «@#name quer» oder «@#name hoch»).
  @#-Zeilen nie ändern ohne Auftrag. Werte nur in der CSV ändern, nie als Text ins Buch kopieren.
- Jede Zeile braucht gleich viele Werte wie Spaltenüberschriften.

AUSGABEN (Variablen-Datei)
- Abschnitte «## Ausgabe: PDF», «## Ausgabe: Druck normal», «## Ausgabe: Druck unzensiert» (oder «Druck zweite Ausgabe»),
  «## Ausgabe: E-Book», «## Ausgabe: E-Book unzensiert». Ein Wert dort gilt nur für diese Ausgabe.
- Erlaubte Namen dort: druck-datei (Plattform-Datei ohne .md), isbn, preis, impressum-herstellung, impressum-kontakt,
  impressum-logo, erstellen (E-Book: ja/nein). Leer = Zeile fällt weg.
- Gemeinsames Impressum unter «## Impressum»: {impressum-rechte}, {impressum-kontakt}.
- «## @IMPRINT» in der Buch-MD bleibt leer: der Motor setzt © {jahr} {autor}, {website}, {impressum-herstellung},
  {impressum-satz1}, {impressum-satz2}, {impressum-rechte}, {impressum-kontakt}, {auflage}, ISBN {isbn} selbst ein.

DRUCK (nur wenn es den Ordner druck/ gibt)
- Eine Plattform-Datei pro Druckerei und Format, z. B. druck/epubli-a5.md, druck/bod-a5-hardcover.md. Nur Technik, keine Texte.
- Erlaubte Namen: berechnet-fuer-seiten, berechnet-am (setzt der Motor; Zahl löschen = Rohdaten neu übernehmen, ab 3.8), plattform, format (nur wenn anders als das Grundformat), bindung,
  projekt, farbmodus (rgb|cmyk; cmyk braucht Ghostscript), ruecken-hardcover, ruecken-softcover, beschnitt-buchblock, beschnitt-hardcover, beschnitt-softcover,
  deckel-hardcover, papier, extra-seiten, isbn-position, isbn-groesse, isbn-bild, isbn-rahmen, versatz-vertikal,
  versatz-horizontal. Masse in mm, z. B. «{deckel-hardcover}: 153x216».
- «## Coverrechner (Rohdaten)» zuunterst: Text aus dem Coverrechner, wie er kommt. Der Motor liest ihn beim Bau
  (motor/rohdaten2cover.py) und trägt Rücken, Beschnitt, Deckel und die drei Kopfzeilen selbst ein.
  Meldet er «Rohdaten nicht lesbar»: Rücken, Beschnitt/Einschlag und Deckel (mm) aus dem Text oben von Hand eintragen,
  nie schätzen. Danach «sh build.sh pruefen».

LESEPROBE (Variablen-Datei)
- leseprobe-seiten: 14,16,17-20,22  = gedruckte Seitenzahlen; leseprobe-seiten-uz: eigene für die zweite Ausgabe.
- Sonst leseprobe: Anzahl Kapitel, Titel oder Seiten (17,18-22). Beides leer = 4 Seiten nach dem Inhaltsverzeichnis.

GRUNDREGELN FÜR ALLE MD-DATEIEN
- Gliederung mit # / ## / ###. Werte als Zeile:  {name}: wert   (im Buch erscheint derselbe Name als {name})
- Endung -druck / -ebook / -bildschirm / -normal / -uz am Namen = nur dort; der genauere Name gewinnt.
- Namen von Werten (vor dem Doppelpunkt) nie ändern, nie erfinden. Nur den Wert danach.
- {name} im Text = Wert aus der Variablen-Datei, z. B. {titel}, {autor}. So stehen lassen.
- Eine Zeile mit leerer Variable fällt im Buch weg.
- name-normal / name-uz: Wert je Ausgabe (normale und zweite Ausgabe).
- Farben: «{farbschema}: N» wählt «### Farbschema N» (Schema 1 = Grundlage, gewähltes ersetzt nur seine Werte).
- Pro Abschnitt zuerst die Werte, darunter die Erklärungen als «> {name}: …». Kein «- » vor Werten.

BUCHTEXT (@@NAME@@-buch.md)
  # Teil 1|Titel|Untertitel     neuer Teil mit eigener Seite (genau diese Form mit |)
  # Titel                       Kapitel oberster Ebene, z. B. Anhang, Über den Autor
  ## Kapitel                    Kapitel (erscheint im Inhaltsverzeichnis)
  ### Zwischentitel             kleiner Titel
  Leerzeile                     neuer Absatz.   \ am Zeilenende = Zeilenumbruch im Absatz
  - Listenpunkt   **fett**   *kursiv*   [Text](https://…)
  1. Aufzählung (zählt selbst)   «  - Unterpunkt» (eingerückt)   «3\. Mai» = Zahl ohne Aufzählung
  ## @BEFEHL                    Befehl als Überschrift (Titelei), wirkt wie @BEFEHL

Alles, was pureSATZ ist, beginnt mit @ (pureSATZ 3.0). Bauplan einer Befehlszeile:
  @[FASSUNG-]NAME[-GRÖSSE][-ORT[-HÖHE]][-STIL] Text
  Alles vor dem ersten Leerzeichen ist der Befehl (GROSS), danach der Text. Zahlen in mm.
  Ortswörter: REST (Mitte des Rests der Seite, dann neue Seite) · BOTTOM (unten; BOTTOM-34 = 34 mm über dem Textende)
              PAGE (eigene Seite) · GAP (Lücke vor der nächsten Überschrift) · RIGHT/LEFT (daneben, Text fliesst herum)
  Fassung als Vorsilbe: UC- (Unzensiert) · NORMAL- · EBOOK- · PRINT- (Druck) · SCREEN- (Lese-PDF), z. B. @UC-SPACER-14

Bereiche: Befehl allein auf der Zeile (oder mit Titel), Ende mit «@END» (eigene Zeile). Kein Bereich im Bereich.
  @UC … @END (nur zweite Ausgabe; ebenso @NORMAL @EBOOK @PRINT @SCREEN) · @UC-BLOCK Titel (Kasten der zweiten Ausgabe)
  @DECORATE-REST (Absätze zwischen Linien, Mitte des Rests) · @KEEP-TOGETHER · @DRAFT (noch offen) · @NOTE Titel (nie gedruckt)
  @TIMELINE (Zeilen «1974 | Geboren»)
Foto:  «#### @PICTURE Titel» (mit Breite und Seite: «#### @PICTURE-60-RIGHT Titel»), darunter Zeilen «datei: bild.jpg» /
  «text: Bildunterschrift» / «alt: Bildbeschreibung» / «quelle: Foto: Name». Ende = erste Leerzeile.
  «#### @UC-PICTURE Titel» = nur zweite Ausgabe.

Befehle (eine eigene Zeile, GROSS, genau so geschrieben):
  ## @TITLE  ## @IMPRINT  ## @NOTICE  ## @DEDICATION  ## @DECORATE-PAGE Satz  ## @CONTENTS   (Titelei)
  @NEWPAGE  @NEWPAGE-RIGHT  @NEWPAGE-40  @SPACER-8  @PAGE-CENTER  @HEADER Text … @HEADER
  @ASIDE Satz  @DECORATE Satz  @DECORATE-TEXT Satz  @DECORATE-TEXT-BOTTOM Satz  @DECORATE-PAGE Satz  @DECORATE-LOGO
  @DECORATE-REST Satz  @DECORATE-ABOVE-REST Satz  @DECORATE-ABOVE-BOTTOM-34 Satz   (Stil: -UPRIGHT, -UPRIGHT-MAIN)
  @LOGO-12  @LOGO-6-GAP  @LOGO-10-REST  @LOGO-10-BOTTOM
  @QR url | Text   (mehrere: … ;; url | Text)   @QR-RIGHT url   @PORTRAIT bild.png | Text   @#tabelle   @@geschichte
  @INDEX  @LIST-PICTURES  @LIST-TABLES  @PICTURE-CREDITS  @BACK-COVER
Keine anderen @-Befehle erfinden. Befehle nicht übersetzen, nicht verschieben ohne Auftrag.

UMSCHLAG (@@NAME@@-umschlag.md)
  Abschnitte ## Vorderseite, ## Buchrücken, ## Rückseite. Felder als  schluessel: wert  (ohne «- »)
  (titel, untertitel, autor, stempel, stempel-farbe, fuss, bild, slogan, foto, text, auszug).
  Endung am Schlüssel = nur dort: fuss-druck, fuss-bildschirm, text-ebook, auszug-uz. «> feld: …» = Erklärung. Text der Rückseite kurz halten.

WAS DER MOTOR MACHT (zur Info)
  sh build.sh            Entwurf: Lese-PDF, Druckdateien, E-Book (offene Stellen sichtbar)
  sh build.sh schnell    nur Lese-PDFs (beim Schreiben)
  sh build.sh final      Druckfassung für die Druckerei, mit Seitenbilanz, Shop-Angaben, Kontrast-Prüfung
  sh build.sh komplett   final + Leseprobe + Korrektur in einem Durchgang
  sh build.sh final druck=bod-a5-normal   Test: nur Druckdateien mit dieser Datei aus druck/ -> ausgabe-test/
  sh build.sh pruefen    prüft die MD: unbekannte Variablen, Befehle, fehlende Fotos (mit Zeilennummer)
  sh build.sh leseprobe  Leseprobe · sh build.sh korrektur  Korrekturfassung mit Zeilennummern
  sh neu.sh "Titel"      neue Geschichte · sh neu.sh tabelle "Titel"  neue Tabelle (Windows: neu.bat)
  sh sicherung.sh        ZIP-Sicherung
  sh update.sh           Motor-Update von GitHub (ersetzt nur motor/; «pruefen» = nur nachsehen)
                         Bei Fragen zu Fehlern im Motor: nicht motor/ ändern, sondern sh update.sh empfehlen.
  sh build.sh stichworte   Vorschläge → stichworte-vorschlag.txt · sh build.sh stichworte uebernehmen   alle [+] übernehmen
  sh build.sh personen   Personen mit Seiten → personen-seiten.txt · sh build.sh personen Name   Check-PDF zum Gegenlesen
  sh build.sh stand "Name"   Stand festhalten · sh build.sh aenderungen [3 | 22.10.]   letzte Änderungen / seit Stand 3 / seit Datum
  sh build.sh hilfe      hilfe.html erzeugen und öffnen (ganze Anleitung mit Suche; Quelle motor/HILFE.md)
  Hörbuch (Linux, Mac, Windows; Azure): Menü hb · im Ordner audio/: sh hb.sh  (probe | woerter | texte | liste | alles | 0201)
                         Probetexte in audio/probe.txt (# = aus), Einstellungen audio/audio.conf.
                         Wörter in audio/aussprache-<stimme>.txt: «Original = Aussprache», lange Regeln vor kurzen.

SO ARBEITEST DU
- Schreibe in der Sprache, Rechtschreibung und im Ton des Buchs (in der Schweiz: ss statt ß).
- Gib ganze Abschnitte zurück oder nenne genau, welche Zeile du ersetzt. Nichts stillschweigend löschen.
- Bist du unsicher, frage nach, statt Regeln zu raten.
- Danach soll der Mensch «sh build.sh pruefen» laufen lassen.
