#!/usr/bin/env python3
"""
menu.py – Menü mit den häufigsten Befehlen (ab 2.50, Buchstaben 2.51). Aufruf im Buchordner: sh menu.sh (Windows: menu.bat)

Ein Buchstabe pro Befehl, m / g / t / c / w / p / o / n mit Untermenü; Geschichten mit festem Kürzel (g → e). ↑ ↓ = letzte Eingaben, Enter (oder q) = zurück (im Hauptmenü: beenden? [j/N]); z geht still weiter.
Ganze Befehle gehen auch: final · leseprobe uz 18,20 · personen Eltern.
MD, PDF und Ordner öffnen im eigenen Programm (das Menü wartet nicht), Bauen läuft hier im Fenster.
Klang (!) und Verlauf stehen in .menu (kommt nicht zu GitHub). Klang: motor/klang.wav (oder klang.wav im Buchordner), sonst Piepton.
sh menu.sh verknuepfung = Starter «Menü» und «Hilfe» mit Lotus auf den Schreibtisch (n → v im Menü).
"""
import glob
import os
import itertools
import re
import shlex
import shutil
import subprocess
import sys
import time
try:
    import readline                     # ↑ ↓ unter Linux und Mac (Windows kann es von sich aus)
except ImportError:
    readline = None

MOTOR = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(MOTOR)
WIN, MAC = sys.platform == "win32", sys.platform == "darwin"
if sys.platform == "darwin":                                   # Mac: Homebrew, sonst MacPorts – auch ohne Shell-Einstellung
    os.environ["PATH"] = os.pathsep.join([d for d in ("/opt/homebrew/bin", "/usr/local/bin", "/opt/local/bin")
                                          if os.path.isdir(d) and d not in os.environ.get("PATH", "").split(os.pathsep)]
                                         + [os.environ.get("PATH", "")])
def _windows_farben():
    """4.5.23 (K1): Windows 10/11 – Farben im Konsolenfenster einschalten (VT). False = altes Windows, bleibt ohne Farben."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h, m = k.GetStdHandle(-11), ctypes.c_uint32()
        return bool(k.GetConsoleMode(h, ctypes.byref(m)) and k.SetConsoleMode(h, m.value | 0x0004))
    except Exception:
        return False


FARBIG = sys.stdout.isatty() and (not WIN or _windows_farben())     # Farben/fett nur im echten Terminal (Windows ab 4.5.23)
FETT = (lambda t: f"\033[1;38;5;178m{t}\033[0m") if FARBIG else (lambda t: t)   # Bereich / Titel: fett, Gold
HELL = (lambda t: f"\033[1;97m{t}\033[0m") if FARBIG else (lambda t: t)          # Buchname: fett, weiss
GRAU = (lambda t: f"\033[38;5;244m{t}\033[0m") if FARBIG else (lambda t: t)      # Trennlinien: gedämpft
GRUEN = (lambda t: f"\033[38;5;108m{t}\033[0m") if FARBIG else (lambda t: t)    # ✓ nach einem Lauf (gedämpft)
ROT = (lambda t: f"\033[38;5;167m{t}\033[0m") if FARBIG else (lambda t: t)      # ✗ Fehler (gedämpft)
GOLDFEIN = (lambda t: f"\033[38;5;136m{t}\033[0m") if FARBIG else (lambda t: t)  # Linien um einen Lauf: fein, dunkleres Gold
SCHILD = (lambda t: f"\033[1;38;5;234;48;5;178m {t} \033[0m") if FARBIG else (lambda t: t)   # Buchname: goldenes Schild
zuletzt = ""                                                                   # letzte Eingabe (für die Startlinie)
RAND = 71                                                                      # rechter Rand von Kopfzeile, Linien, «Weiteres»


class Beenden(Exception):
    """z im Hauptmenü (oder q, Strg+C): Menü ganz beenden (nach Rückfrage)."""


def neues_menue():
    """4.5.25 (U1): Windows – neues Menü (nach u / neuem Motor) als Kind starten; das alte wartet still und ignoriert
    Ctrl+C, sonst fragen beim Abbrechen alle alten Menüs gleichzeitig «Menü beenden?»."""
    import signal
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    return subprocess.call([sys.executable, os.path.abspath(__file__)])


def beenden_frage():
    """Vor dem Beenden fragen; Enter = nein (ein q zu viel schadet nicht)."""
    try:
        a = frage(" Menü beenden? [j/N]: ").lower()
    except KeyboardInterrupt:
        return True
    return a in ("j", "ja", "q")                      # «q» kommt auch bei Eingabe-Ende (EOF)


def kurzname(n, laenge=24):
    """Buchname für die Kopfzeile, zu lange gekürzt («Mein-sehr-langer-Buchtit…»)."""
    return n if len(n) <= laenge else n[:laenge - 1] + "…"


def fenstertitel(text):
    """Titel des Terminalfensters/Tabs = Buchname (2.69.19), damit man bei mehreren Büchern das richtige findet."""
    try:
        if WIN:
            import ctypes
            ctypes.windll.kernel32.SetConsoleTitleW(text)
        elif sys.stdout.isatty():
            sys.stdout.write(f"\033]0;{text}\007"); sys.stdout.flush()
    except Exception:
        pass


def kopf(bereich="", rechts=""):
    """Kopfzeile: «══ [Leben123] · pureSATZ 2.69.19 › Hörbuch     rechts ══» (Buchname als goldenes Schild, Version grau,
    Bereich fett, ══ gold = hier beginnt das Menü)."""
    buch = next(iter(glob.glob(os.path.join(BASE, "*-buch.md"))), "Buch-buch.md")
    version = open(os.path.join(MOTOR, "VERSION"), encoding="utf-8").read().strip()
    name = kurzname(os.path.basename(buch)[:-8])
    fenstertitel(f"{name} – pureSATZ")
    links = f" {SCHILD(name)} · pureSATZ {version}" + (f" › {bereich}" if bereich else "")
    links = links.replace(SCHILD(name), f" {name} " if FARBIG else name)      # sichtbare Länge (ohne Farbcodes)
    zeile = (GOLDFEIN("══") + f" {SCHILD(name)} " + GRAU(f"· pureSATZ {version}")
             + (f" › {FETT(bereich)}" if bereich else ""))
    sichtbar = len(re.sub(r"\033\[[0-9;]*m", "", rechts))                       # rechts darf Farben haben (Klang (!))
    return zeile + " " * max(2, 66 - len(links) - sichtbar) + rechts + " " + GOLDFEIN("══")   # endet bei Spalte 71 (RAND)
EINST = os.path.join(BASE, ".menu")
sys.path.insert(0, MOTOR)
import plattform                        # noqa: E402
PURESATZ = plattform.puresatz(BASE)    # ../pureSATZ oder ../../pureSATZ (z. B. buecher/Buch)
LOKAL = os.path.isdir(os.path.join(PURESATZ, "motor"))
BEFEHLE = ("co", "cover-stand", "schnell", "komplett", "final", "buchdruck", "entwurf", "leseprobe", "korrektur", "nur-pdf", "nur-druck", "nur-ebook", "covers", "isbn",
           "pruefen", "personen", "stichworte", "stand", "aenderungen", "änderungen", "geschichten", "hilfe", "mockup", "sicherung")
MD = {"b": ("Buch", "*-buch.md"), "v": ("Variablen", "*-variablen.md"), "u": ("Umschlag", "*-umschlag.md"),
      "s": ("Stichworte", "stichworte-*.txt"), "h": ("meine Hilfe", "meine-hilfe.md")}
WEG = ("check_", "_Buchblock", "_Cover", "_Umschlag", "_booklet", "_Inhalt", "_Aenderungen", "_Leseprobe", "_Korrektur",
       "_tmp")
ton = True
gelaufen = False                       # hat der letzte Menüpunkt etwas ausgeführt (Meldungen stehen lassen)?
INITIAL_VERLAUF = []                   # ↑ ↓ im Initialen-Menü, in EINST als «in:…»


def einstellungen(speichern=False):
    global ton
    if speichern:
        n = readline.get_current_history_length() if readline else 0
        verlauf = [readline.get_history_item(i) for i in range(max(1, n - 49), n + 1)] if readline else []
        with open(EINST, "w", encoding="utf-8") as f:
            f.write("ton=" + ("ein" if ton else "aus") + "\n" + "".join(v + "\n" for v in verlauf if v)
                    + "".join("in:" + v + "\n" for v in INITIAL_VERLAUF[-20:]))
    elif os.path.exists(EINST):
        zeilen = open(EINST, encoding="utf-8").read().splitlines()
        ton = not (zeilen and zeilen[0] == "ton=aus")
        for z in zeilen[1:]:
            if z.startswith("in:"):
                INITIAL_VERLAUF.append(z[3:])
            elif readline:
                readline.add_history(z)


def frage(text, merken=False):
    """Eingabe; nur Befehle im Hauptmenü kommen in den Verlauf (↑)."""
    global zuletzt
    n = readline.get_current_history_length() if readline else 0
    if FARBIG:                                        # › gold, «Eingabe»/«Wahl» gold; \001 \002 = für readline unsichtbar
        g = lambda t: f"\001\033[1;38;5;178m\002{t}\001\033[0m\002"
        wort = next((w for w in ("Eingabe", "Wahl") if text.startswith(" " + w)), "")
        text = " " + g("›") + " " + (g(wort) + text[len(wort) + 1:] if wort else text[1:])
    try:
        e = input(text).strip()
    except EOFError:
        return "q"
    zuletzt = e or zuletzt
    if readline:
        neu = readline.get_current_history_length() > n
        merken = merken and e.lower() not in ("", "q") and (n == 0 or readline.get_history_item(n) != e)
        if neu and not merken:
            readline.remove_history_item(n)
        elif merken and not neu:
            readline.add_history(e)
    return e


def frage_verlauf(text, verlauf):
    """Eingabe mit eigenem Verlauf (↑ ↓ nur Eingaben dieses Untermenüs); danach gilt wieder der Hauptmenü-Verlauf."""
    haupt = [readline.get_history_item(i) for i in range(1, readline.get_current_history_length() + 1)] if readline else []
    if readline:
        readline.clear_history()
        for v in verlauf:
            readline.add_history(v)
    try:
        e = frage(text)
    finally:
        if readline:
            readline.clear_history()
            for v in haupt:
                readline.add_history(v)
    if e and e.lower() != "q" and (not verlauf or verlauf[-1] != e):
        verlauf.append(e)
        del verlauf[:-20]
    return e


def doppelseiten_zeigen():
    """3.7 `ds`: Aus jedem fertigen Buchblock ein PNG mit allen Doppelseiten (00-Doppelseiten.png), Teile markiert."""
    import pdfwerkzeug
    bloecke = sorted(glob.glob(os.path.join(BASE, "ausgabe-*", "*_Buchblock.pdf")))
    if not bloecke:
        print(GRAU("  Noch kein Buchblock – zuerst f (Buchdruck)."))
        return
    for b in bloecke:
        uz = "unzensiert" in os.path.basename(os.path.dirname(b))
        ziel = os.path.join(os.path.dirname(b), "00-Doppelseiten-" + ("uz" if uz else "normal") + ".png")
        try:
            r = pdfwerkzeug.doppelseiten(b, ziel, ("UNZENSIERT (UZ)" if uz else "NORMAL") + " · " + os.path.basename(b)[:-4],
                                         os.path.join(MOTOR, "fonts", "DejaVuSansMono.ttf"))
        except Exception as e:
            print(GRAU(f"  Doppelseiten nicht erstellt ({os.path.basename(b)}: {e})"))
            continue
        if r is None:
            print(GRAU("  Zum Anzeigen fehlt pypdfium2 (oder pdftoppm)."))
            return
        teile, rechts = r
        print(f"  {os.path.relpath(ziel, BASE)}: Teile rechts {rechts} von {len(teile)}"
              + ("" if rechts == len(teile) else "  (links: S. " + ", ".join(str(t) for t in teile if not t % 2) + ")"))
        oeffnen(ziel)


def oeffnen(pfad):
    if not pfad or not os.path.exists(pfad):
        print("  Noch nicht vorhanden – zuerst bauen.")
    elif WIN:
        os.startfile(pfad)
    else:
        subprocess.Popen(["open" if MAC else "xdg-open", pfad], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def skript(name, *args, ordner=BASE, mac=None):
    """Startdateien aufrufen wie von Hand: sync, update im Buch; setup, hallo, START in ../pureSATZ."""
    if WIN:
        cmd = ["cmd", "/c", name + ".bat"]
    else:
        cmd = ["bash" if mac else "sh", (mac if MAC and mac else name + ".sh")]
    return lauf(cmd + list(args), ordner)


def bauen(*args):
    return lauf([sys.executable, os.path.join(MOTOR, "bauen.py")] + [a for a in args if a != "entwurf"])


def hb_stimme(args):
    """Für die Startlinie eines Hörbuch-Laufs: « · Ollie · F0» (nur wo Azure spricht)."""
    if not args or args[0] in ("texte", "paket", "hoerprobe", "liste", "pruefen", "schluessel", "stufe", "hilfe"):
        return ""
    try:
        import hoerbuch as H
        c = H.konf()
    except Exception:
        return ""
    st = c.get("AZURE_STIMME", "1")
    for a in args[1:]:
        if a.startswith("stimme="):
            st = a[7:]
        elif args[0] == "probe" and (a in ("1", "2") or a.count("-") >= 2) and not a.endswith("%"):
            st = a
    voll = c.get("AZURE_FAVORIT" + st, st) if st in ("1", "2") else st
    kurz = "-".join(voll.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "") or voll
    return f" · {kurz} · {H.stufe_jetzt()}"


def lauf(cmd, ordner=BASE, env=None, titel=None):
    global gelaufen
    gelaufen, t = True, time.time()
    breit = min(RAND - 1, shutil.get_terminal_size((80, 24)).columns - 2)   # endet bei Spalte 71 wie Menü und Kopfzeile
    linie = lambda vorne, n: " " + GOLDFEIN("── ") + vorne + " " + GOLDFEIN("─" * max(3, breit - n))
    name = "hb " + " ".join(cmd[2:]).replace("fremd server vor", "Vorhören").replace("fremd server", "Hörprüfung") + hb_stimme(cmd[2:]) if cmd[1:2] and cmd[1].endswith("hoerbuch.py") else titel or zuletzt
    print(linie(FETT(name), len(name) + 4))           # Startlinie: ── sy ─────
    try:
        r = subprocess.run(cmd, cwd=ordner, env=env).returncode
    except KeyboardInterrupt:                   # Ctrl+C bricht nur den Befehl ab, nicht das Menü
        r = 1
    d = int(time.time() - t)
    zeit = f" · {d // 60} Min. {d % 60} s"
    text = (GRUEN("✓ ") + FETT(name) + GOLDFEIN(" fertig" + zeit)) if r == 0 \
        else (ROT("✗ ") + FETT(name) + ROT(" Fehler – siehe oben") + GOLDFEIN(zeit))      # mit Befehl
    print(linie(text, len(name) + len(zeit) + (13 if r == 0 else 26)) + "\n")   # Schlusslinie, dann Leerzeile
    klang()
    return r


def klang():
    """klang.wav im Buchordner abspielen (ohne zu warten), sonst Piepton."""
    if not ton:
        return
    wav = next((p for p in (os.path.join(BASE, "klang.wav"), os.path.join(MOTOR, "klang.wav")) if os.path.exists(p)), "")
    try:
        if os.path.exists(wav) and WIN:
            import winsound
            return winsound.PlaySound(wav, winsound.SND_FILENAME | winsound.SND_ASYNC)
        spieler = next((s for s in (["afplay"] if MAC else ["paplay", "aplay"]) if shutil.which(s)), None)
        if os.path.exists(wav) and spieler:
            return subprocess.Popen([spieler, wav], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass
    print("\a", end="", flush=True)


def pdfs():
    """Lese-PDFs, Leseprobe und Korrektur aus den Ausgabeordnern (nur was es gibt)."""
    out = {}
    for ordner in sorted(glob.glob(os.path.join(BASE, "ausgabe-*"))):
        if ordner.endswith("ausgabe-test"):
            continue
        uz = not ordner.endswith("ausgabe-normal")
        haupt = [p for p in glob.glob(os.path.join(ordner, "*.pdf")) if not any(w in os.path.basename(p) for w in WEG)]
        if not haupt:
            continue
        h = min(haupt, key=lambda p: len(os.path.basename(p)))[:-4]
        for k, n, p in (("n", "normal", h + ".pdf"), ("l", "leseprobe", h + "_Leseprobe.pdf"),
                        ("k", "korrektur", h + "_Korrektur.pdf")):
            if os.path.exists(p):
                if uz:
                    k, n = ("u", "unzensiert") if k == "n" else (k + "u", n + " uz")
                out[k] = (n, p)
    return out


def fassungen_zwei():
    """Hat das Buch die Fassung UC? Dann gibt es s1 / s2 (2.84.8)."""
    try:
        return len(open(os.path.join(BASE, "_druckbilder", "pruefen.txt"), encoding="utf-8").read().split()[1:]) > 1
    except OSError:
        return False


def zurueckholen_menue():
    """zh: früheren Stand einer MD aus md-history/ zurückholen; der jetzige wird vorher gesichert (2.84.3)."""
    muster, wahl = {"b": "*-buch.md", "v": "*-variablen.md", "u": "*-umschlag.md"}, "b"
    while True:
        datei = next(iter(sorted(glob.glob(os.path.join(BASE, muster[wahl])))), None)
        if not datei:
            print("  Datei nicht gefunden.")
            return
        name = os.path.basename(datei)
        stamm = name[:-3]
        jetzt = open(datei, encoding="utf-8").read()
        staende, gesehen = [], {jetzt}                  # nur Stände, die anders sind (gleiche überspringen)
        for p in sorted(glob.glob(os.path.join(BASE, "md-history", stamm + "_*.md")), reverse=True):
            t = open(p, encoding="utf-8").read()
            if t not in gesehen:
                gesehen.add(t)
                staende.append((p, t))
            if len(staende) == 5:
                break
        print(f"\n {FETT('Stand zurückholen …')}  {name}")
        if not staende:
            print(GRAU("  Keine früheren Stände in md-history/, die anders sind als jetzt."))
        for i, (p, t) in enumerate(staende, 1):
            m = re.search(r"_(\d{4})(\d\d)(\d\d)-(\d\d)-(\d\d)", os.path.basename(p))
            zeit = f"{m.group(3)}.{m.group(2)}. {m.group(4)}:{m.group(5)}" if m else os.path.basename(p)
            print(f"  {i}  {zeit}   {t.count(chr(10)) - jetzt.count(chr(10)):+d} Zeilen gegenüber jetzt")
        print(GRAU("  Nummer = zurückholen (jetziger Stand wird vorher gesichert) · b Buch · v Variablen · u Umschlag"
                   " · ↵ zurück"))
        e = frage(" Wahl: ").strip().lower()
        if e in muster:
            wahl = e
            continue
        if not e.isdigit() or not 1 <= int(e) <= len(staende):
            return
        p, t = staende[int(e) - 1]
        sicher = os.path.join(BASE, "md-history", f"{stamm}_{time.strftime('%Y%m%d-%H-%M-%S')}.md")
        shutil.copy2(datei, sicher)
        open(datei, "w", encoding="utf-8").write(t)
        print(GRUEN(f"  ✓ {name} zurückgeholt") + GRAU(f" – vorher gesichert: md-history/{os.path.basename(sicher)}"
                                                         " · jetzt s bauen"))
        return


HILFE_ANKER = {"Druck …": "Plattform-Dateien", "Stichworte …": "Stichwortverzeichnis", "Tabellen …": "Tabellen",   # 4.5.7 (H1)
               "Geschichten …": "Geschichten-sammeln", "check / gegenlesen …": "Personen-im-Buch-Gegenlesen",
               "MD öffnen …": "Die-Buchdateien-und-Ordner", "Ordner …": "Die-Buchdateien-und-Ordner",
               "PDF …": "Was-im-Ausgabeordner-liegt", "neu …": "Ein-neues-Buch-anlegen", "öffnen …": "Hörbuch-Aussprache-verfeinern"}


def hilfe_zeigen(anker=""):
    """4.5.7 (H1): hilfe.html beim passenden Abschnitt öffnen (Anker oder Suchwort – findet die Seite nichts, sucht sie)."""
    hilfe = os.path.join(BASE, "hilfe.html")
    quellen = [p for p in (os.path.join(MOTOR, "HILFE.md"), os.path.join(MOTOR, "VERSION"), os.path.join(BASE, "START.md"),
                           os.path.join(PURESATZ or "", "START.md"), os.path.join(BASE, "meine-hilfe.md")) if os.path.exists(p)]
    if not os.path.exists(hilfe) or os.path.getmtime(hilfe) < max(map(os.path.getmtime, quellen), default=0):   # 4.5.10: alte Hilfe neu bauen
        print(" Hilfe ist älter als der Motor – baue sie neu …")
        subprocess.run([sys.executable, os.path.join(MOTOR, "bauen.py"), "hilfe"], cwd=BASE, env=dict(os.environ, HILFE_OEFFNEN="0"))
    if os.name == "nt":                                 # Windows lässt «#Abschnitt» beim Öffnen einer Datei oft weg
        import json
        sprung = os.path.join(BASE, "_hilfe-sprung.html")
        with open(sprung, "w", encoding="utf-8") as f:
            f.write('<!doctype html><meta charset="utf-8"><script>location.replace("hilfe.html" + '
                    + json.dumps("#" + anker if anker else "") + ')</script>')
        os.startfile(sprung)                            # noqa
        return
    import webbrowser
    webbrowser.open("file://" + hilfe + ("#" + anker if anker else ""))


def untermenue(titel, eintraege, zusatz=""):
    """eintraege: {Taste: (Text, Pfad oder None)} – gibt die gewählte Taste zurück, None = zurück.
    zusatz: z. B. "tp" – dann geht auch Taste + t / p (bt, ap …) und eine Hinweiszeile steht darunter."""
    print(f"\n {FETT(titel)}")
    raster([(k, t) for k, (t, _) in eintraege.items()] + ([("h", "hilfe")] if "h" not in eintraege else []) + [("↵", "zurück")])
    if zusatz:
        print("  " + GRAU("dazu: + t = Terminal dort (bt, at …) · + p = Pfad kopieren (bp, ap …)"))
    e = frage(" Wahl: ").lower()
    if zusatz and len(e) == 2 and e[0] in eintraege and e[1] in zusatz:
        return e
    if e in ("q", "z") and e not in eintraege:         # q = zurück (Standard), z geht still weiter
        return None
    if e == "h" and "h" not in eintraege:              # 4.5.7 (H1): Hilfe genau zu diesem Untermenü
        hilfe_zeigen(HILFE_ANKER.get(titel, titel.rstrip(" …")))
        return None
    e = "ü" if e == "u" and "ü" in eintraege and "u" not in eintraege else e      # ohne ü-Taste
    return e if e in eintraege else None


def druck_dateien():
    """{Taste: (Text, Pfad)} der Druckdateien aus der Variablen-Datei («## Ausgabe: Druck …» → {druck-datei}).
    n = normal, u = unzensiert, weitere Ausgaben 1, 2, … (2.82.12)"""
    var = next(iter(glob.glob(os.path.join(BASE, "*-variablen.md"))), None)
    if not var:
        return {}
    aus, ziel = None, {}
    for z in open(var, encoding="utf-8"):
        if z.startswith("## "):
            aus = z[3:].strip() if z.lower().startswith("## ausgabe: druck") else None
        elif aus and z.startswith("{druck-datei}:"):
            name = z.split(":", 1)[1].strip()
            pfad = os.path.join(BASE, "druck", name + ".md")
            if name and os.path.isfile(pfad):
                art = aus.split("Druck", 1)[1].strip() or "normal"
                taste = "u" if "unzensiert" in art.lower() else "n" if art.lower() == "normal" else str(len(ziel) + 1)
                ziel[taste] = (f"{art} · {name}", pfad)
    return ziel


def druck_oeffnen():
    """m → d: Druckdatei öffnen – bei mehreren Fassungen (normal / unzensiert) zuerst wählen."""
    liste = druck_dateien()
    if len(liste) == 1:
        return oeffnen(next(iter(liste.values()))[1])
    k = untermenue("Druck …", liste)
    if k:
        oeffnen(liste[k][1])


def status_zeile():
    """Eine Zeile über dem Menü: Buchblock-Seiten je Fassung, letzter Bau, Cover (aus 00-UEBERSICHT.txt, 2.82.18)."""
    teile, bau = [], ""
    for f in sorted(glob.glob(os.path.join(BASE, "ausgabe-*", "00-UEBERSICHT.txt"))):
        name = os.path.basename(os.path.dirname(f))[8:]
        kurz = {"normal": "N", "unzensiert": "UC"}.get(name, name[:3].upper())
        text = open(f, encoding="utf-8").read()
        m = re.search(r"_Buchblock\.pdf\s.*?(\d+) S\.", text)
        teile.append(f"{kurz} {m.group(1)} S." if m else f"{kurz} –")
        b = re.search(r"Letzter Bau: .*?«([^»]+)» · (\d\d\.\d\d)\.\d{4} (\d\d:\d\d)", text)
        if b and (not bau or b.group(2) + b.group(3) > bau[0]):
            bau = (b.group(2) + b.group(3), f"{b.group(1)} {b.group(2)}. {b.group(3)}")
    if not teile:
        return ""
    cover = "Cover ⚠ → co" if cover_faellig() else "Cover ✓"
    return GRAU(" " + " · ".join([os.path.basename(BASE)] + teile + ([bau[1]] if bau else []) + [cover]))


def silbentrennung_zeile(zeilen):
    """Zeigt, ob die automatische Silbentrennung (pyphen) läuft (2.83)."""
    wert = next((z.split(":", 1)[1].strip().lower() for z in zeilen if z.startswith("{silbentrennung}:")), "ja")
    aus = wert in ("nein", "aus", "0")
    ab = wert if wert.isdigit() else "10"
    try:
        import pyphen  # noqa: F401
        da = True
    except ImportError:
        da = False
    if da and not aus:
        return GRUEN(f"  ✓ Silbentrennung ab {ab} Buchstaben") + GRAU("  ·  Zahl = ändern (z. B. 12) · aus · an")
    if da:
        return GRAU("  Silbentrennung aus – nur die Wörter unten  ·  an = einschalten")
    return ROT("  ✗ Silbentrennung fehlt (pyphen)") + GRAU(" – nachinstallieren: python3 motor/einrichten.py")


def trennstellen_menue():
    """tr: {trennstellen} der Variablen-Datei zeigen, Wort mit | ergänzen, «-wort» entfernen (2.82.18)."""
    pfad = next(iter(sorted(glob.glob(os.path.join(BASE, "*-variablen.md")))), None)
    if not pfad:
        return
    while True:
        zeilen = open(pfad, encoding="utf-8").read().split("\n")
        i = next((n for n, z in enumerate(zeilen) if z.startswith("{trennstellen}:")), None)
        liste = [w.strip() for w in zeilen[i].split(":", 1)[1].split(",") if w.strip()] if i is not None else []
        print("\n " + FETT("Trennstellen …") + GRAU(f"  {len(liste)} Wörter · | = hier darf getrennt werden"))
        print(silbentrennung_zeile(zeilen))
        zeile = " "
        for w in liste:
            if len(zeile) + len(w) + 3 > RAND:
                print(zeile); zeile = " "
            zeile += " " + w + " ·"
        print(zeile.rstrip(" ·"))
        print(GRAU("  z. B.  Re|vi|ta|ler  = ergänzen   ·   -Revitaler  = entfernen   ·   ↵ = zurück"))
        e = frage(" Wahl: ").strip()
        if not e or e == "q":
            return
        if e.isdigit() or e.lower() in ("aus", "an"):              # {silbentrennung} setzen
            wert = {"aus": "nein", "an": "ja"}.get(e.lower(), e)
            k = next((n for n, z in enumerate(zeilen) if z.startswith("{silbentrennung}:")), None)
            if k is None:
                zeilen.insert(i + 1 if i is not None else len(zeilen), "{silbentrennung}: " + wert)
            else:
                zeilen[k] = "{silbentrennung}: " + wert
            open(pfad, "w", encoding="utf-8").write("\n".join(zeilen))
            print(GRUEN("  ✓ gespeichert") + GRAU(" – wirkt beim nächsten Bau (s)"))
            continue
        if e.startswith("-"):
            neu = [w for w in liste if w.replace("|", "") != e[1:].replace("|", "")]
        elif "|" in e:
            neu = [w for w in liste if w.replace("|", "") != e.replace("|", "")] + [e]
        else:
            print(ROT("  ✗ Mit | zeigen, wo getrennt werden darf, z. B. Re|vi|ta|ler"))
            continue
        z = "{trennstellen}: " + ", ".join(neu)
        if i is None:
            zeilen.append(z)
        else:
            zeilen[i] = z
        open(pfad, "w", encoding="utf-8").write("\n".join(zeilen))
        print(GRUEN("  ✓ gespeichert") + GRAU(" – wirkt beim nächsten Bau (s)"))


def stichworte_menue():
    """st: Vorschläge machen (und öffnen), mit [+] markierte übernehmen, Stichwortdatei öffnen."""
    k = untermenue("Stichworte …", {"v": ("Vorschläge", 0), "u": ("übernehmen [+]", 0), "o": ("Stichwortdatei öffnen", 0)})
    if k == "v":
        if bauen("stichworte") == 0:
            oeffnen(os.path.join(BASE, "stichworte-vorschlag.txt"))
    elif k == "u":
        bauen("stichworte", "uebernehmen")
    elif k == "o":
        oeffnen(next((p for p in sorted(glob.glob(os.path.join(BASE, "stichworte*.txt")))
                      if not p.endswith("stichworte-vorschlag.txt")), None))


def kuerzel(alle=None, datei=None):
    """{Kürzel: (name, pfad)} aller Geschichten (oder Tabellen). Kürzel bleiben fest (…/kuerzel.txt), frei
    gewordene werden wieder vergeben. Neues Kürzel: h · he · hig (Anfänge der Wörter) · hei · …"""
    if alle is None:
        try:
            import geschichten as G
            alle = G.alle(BASE)
        except (ImportError, SystemExit) as f:
            print(f"  {f}")
            return {}
        datei = os.path.join(BASE, "geschichten", "kuerzel.txt")
    alt = {}
    if os.path.exists(datei):
        for z in open(datei, encoding="utf-8").read().splitlines():
            t = z.split(None, 1)
            if len(t) == 2 and not z.startswith("#") and t[0] not in alt.values():
                alt[t[1].strip()] = t[0].lower()
    km = {n: k for n, k in alt.items() if n in alle}
    vergeben = set(km.values()) | {"z", "q"}          # q/z = zurück, nie Kürzel
    for n in sorted(alle, key=lambda n: os.path.getmtime(alle[n])):      # neue: wie angelegt
        if n not in km:
            w = [x for x in re.split(r"[^a-zäöüß]+", n.lower()) if x] or ["g"]
            a = "".join(w)
            kand = [a[:1], a[:2], "".join(x[0] for x in w)[:3], a[:3]] + [a[0] + c for c in a[1:]]
            km[n] = next((k for k in kand if k not in vergeben),
                         next(f"{a[0]}{i}" for i in range(1, 999) if f"{a[0]}{i}" not in vergeben))
            vergeben.add(km[n])
    if km != alt:
        with open(datei, "w", encoding="utf-8") as f:
            f.write("# Kürzel fürs Menü (… → e). Bleiben fest, von Hand änderbar.\n"
                    + "".join(f"{k:<4}{n}\n" for n, k in km.items()))
    return {k: (n, alle[n]) for n, k in km.items()}


def geschichte_oeffnen():
    import geschichten as G
    ks = kuerzel()
    if not ks:
        print("  Noch keine Geschichte – g → n.")
        return
    if os.path.exists(ALLE):
        return print(SPERRE)
    nach, drin = {n: k for k, (n, _) in ks.items()}, {n for _, n in G.verweise(buchdatei())}
    print("\n Geschichte öffnen …")
    for n in G.reihe(BASE, buchdatei()):
        titel, kopf, _ = G.lies(ks[nach[n]][1])
        print(f"  {nach[n]:<4}{titel[:40]:<42}{G.stand(kopf):<14}{'' if n in drin else 'nicht im Buch'}".rstrip())
    print("  ↵   zurück")
    e = frage(" Wahl: ").lower()
    if e in ks:
        oeffnen(ks[e][1])


ALLE = os.path.join(BASE, "geschichten-alle.md")
DEMO = "Dieses Demo-Kapitel zeigt alle Möglichkeiten"
SPERRE = "  ⚠ Alle Geschichten liegen in geschichten-alle.md – zuerst g → a zurückholen."


def buchdatei():
    return next(iter(glob.glob(os.path.join(BASE, "*-buch.md"))), None)


def einordnen(extra=None):
    """g → b: fehlende Geschichten (@@) und Tabellen (@#) in den Block «## Noch einordnen» (Buch-Reihenfolge bleibt).
    extra = eigene Zeilen statt Geschichten, z. B. ["@#preise"] nach t → n."""
    import geschichten as G
    buch, kopf = buchdatei(), "## Noch einordnen"
    v = G.verweise(buch)
    texte = [buch] + list(G.alle(BASE).values()) if buch else []
    drin = {x.strip()[2:].split()[0] for p in texte for x in open(p, encoding="utf-8") if x.strip().startswith("@#") and x.strip()[2:].split()}
    tab = sorted(glob.glob(os.path.join(BASE, "tabellen", "*.csv")), key=os.path.getmtime)
    fehlt = extra or (["##### @@" + n for n in G.reihe(BASE, buch) if n not in {n for _, n in v}]
                      + ["@#" + n for n in (os.path.basename(p)[:-4] for p in tab) if n not in drin and n != "muster"])
    if not buch or not fehlt:
        return print("  Alles ist im Buch (Geschichten und Tabellen).")
    z = open(buch, encoding="utf-8").read().split("\n")
    s = [x.strip() for x in z]
    neu = sum((["", x] for x in fehlt), [])
    demo = not extra and DEMO in "\n".join(z) and "## Vorwort" in s and any(x.startswith("# ") and "anhang" in x.lower() for x in s)
    if demo and frage(" Das Buch enthält noch den Demo-Inhalt. Durch deine Geschichten ersetzen? "
                      "[j/N]: ").lower() in ("j", "ja", "y"):
        bauen("sicherung")
        if "## Ein Teil mit eigenem Bild" in s:                  # Beispielkapitel im Anhang
            b = s.index("## Ein Teil mit eigenem Bild")
            del z[b:next((i for i in range(b + 1, len(s)) if s[i].startswith("#")), len(s))]
            s = [x.strip() for x in z]
        a = next(i for i, x in enumerate(s) if x.startswith("# ") and "anhang" in x.lower())
        if kopf in s:                                            # Inhalt eines vorhandenen Blocks behalten
            k = s.index(kopf)
            neu = sum((["", x] for x in s[k + 1:next((i for i in range(k + 1, len(s)) if s[i].startswith("#")
                                                      and not s[i].lstrip("# ").startswith("@@")), len(s))]
                       if x.lstrip("# ").startswith(("@@", "@#"))), []) + neu
        z[s.index("## Vorwort"):a] = ["## Vorwort", "", "Hier kommt dein Vorwort.", "", "# Teil 1|Geschichten|"] + neu + [""]
        open(buch, "w", encoding="utf-8").write("\n".join(z))
        return print("  Demo-Inhalt ersetzt durch: " + ", ".join(fehlt) + "\n  → ansehen: s schnell, dann p")
    bauen("sicherung")
    if kopf in s:                                   # Block gibt es schon: hinten anhängen
        k = s.index(kopf)
        ende = next((i for i in range(k + 1, len(s)) if s[i].startswith("#") and not s[i].lstrip("# ").startswith("@@")), len(s))
        pos = max([i + 1 for i in range(k + 1, ende) if s[i].lstrip("# ").startswith(("@@", "@#"))] or [k + 1])
    else:                                           # nach der letzten @@-Zeile, sonst vor den Anhang, sonst ans Ende
        pos = v[-1][0] if v else next((i for i, x in enumerate(s) if x.startswith("# ") and "anhang" in x.lower()), len(s))
        pos += 1 if v and pos < len(s) and s[pos] in (":::", "@END") else 0   # nicht in einen @UC-Bereich
        neu = ["", kopf] + neu + ([""] if not v and pos < len(s) else [])
    z[pos:pos] = neu
    open(buch, "w", encoding="utf-8").write("\n".join(z))
    print(f"  Ins Buch (ab Zeile {pos + 2}, «{kopf}»): " + ", ".join(fehlt) + "\n  → ansehen: s schnell, dann p")


def einrichtung(H, audio, c):
    """3.9.30 (M1): offene Einrichtungs-Schritte [(Taste, ok, Text)] – leer, sobald alles steht und vertont wurde."""
    import importlib.util
    H.schluessel_laden()
    st = H.stufe_jetzt()
    prog = bool(importlib.util.find_spec("azure")) and bool(shutil.which("ffmpeg"))
    key = bool(os.environ.get("AZURE_SPEECH_KEY_S0" if st == "S0" else "AZURE_SPEECH_KEY"))
    gestartet = bool(glob.glob(os.path.join(audio, "mp3-*", "*.mp3")))
    liste = bool(wortlisten_andere(audio)) and not wortliste_erledigt(audio)
    if prog and key and gestartet and not liste:
        return []
    e = [("c", prog, "Programme prüfen / installieren"), ("az", key, f"Azure-Schlüssel ({st} gratis zum Testen)")]
    if liste:
        e.append(("wl", False, "Wortliste von früherem Buch übernehmen?  (n = nein, nicht mehr zeigen)"))
    if not gestartet:
        e.append(("hp", False, "Stimme wählen + Probe hören"))
    return e


def wortlisten_andere(audio):
    """Aussprache-Listen anderer Bücher (Geschwister-Ordner) mit mindestens einer Regel."""
    eigen = os.path.realpath(audio)
    out = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.dirname(eigen)), "*", "audio", "aussprache*.txt"))):
        if os.path.realpath(os.path.dirname(f)) != eigen and \
                any(re.match(r"^\s*[^#\s].*=", z) for z in open(f, encoding="utf-8", errors="replace")):
            out.append(f)
    return out


def wortliste_erledigt(audio):
    """Gefragt (übernommen oder nein)? – Marke WORTLISTE_GEFRAGT in audio.conf."""
    try:
        return 'WORTLISTE_GEFRAGT="ja"' in open(os.path.join(audio, "audio.conf"), encoding="utf-8").read()
    except OSError:
        return True


def wortliste_uebernehmen(audio, H):
    """3.9.30 (M1): Regeln + «# deutsch:» aus der Wortliste eines früheren Buchs anhängen (Bestehendes bleibt, Sicherung .bak)."""
    sys.path.insert(0, os.path.join(MOTOR, "audio"))
    os.environ.setdefault("AUDIO_DIR", audio)
    import fremd
    andere = wortlisten_andere(audio)
    if not andere:
        print(" Keine Wortliste in einem anderen Buch gefunden (…/<Buch>/audio/aussprache-*.txt).")
        return
    for n, f in enumerate(andere, 1):
        print(f"  {FETT(str(n))} {os.path.basename(os.path.dirname(os.path.dirname(f)))} · {os.path.basename(f)}")
    w = frage(" Welche übernehmen? [↵ = 1 · n = nein, nicht mehr fragen]: ").strip().lower() or "1"
    if w in ("n", "nein", "z", "q"):
        if w in ("n", "nein"):
            H.conf_setzen("WORTLISTE_GEFRAGT", "ja", "Wortliste von früherem Buch: gefragt (hb → m → wl holt sie trotzdem)")
            print(" ✓ Wird nicht mehr angezeigt – später: m → wl")
        return
    if not w.isdigit() or not 1 <= int(w) <= len(andere):
        print(" " + ROT("✗ Nummer aus der Liste"))
        return
    quelle, ziel = andere[int(w) - 1], fremd.aussprache_datei()
    teil = lambda z: (re.match(r"^\s*#\s*deutsch\s*:\s*(.+?)\s*$", z, re.I) or re.match(r"^ *([^#].*[^ ]) *= *(.*[^ ]) *$", z))
    zeilen = open(ziel, encoding="utf-8").read().splitlines() if os.path.exists(ziel) else ["## KLINGEN FALSCH", "## KLINGEN GUT"]
    da = {teil(z).group(1).lower() for z in zeilen if teil(z)}
    neu = [z for z in open(quelle, encoding="utf-8").read().splitlines() if teil(z) and teil(z).group(1).lower() not in da]
    if os.path.exists(ziel):
        shutil.copy(ziel, ziel + ".bak")
    buch = os.path.basename(os.path.dirname(os.path.dirname(quelle)))
    zeilen += [f"# --- übernommen aus {buch} ({time.strftime('%d.%m.%Y')}) ---"] + neu
    open(ziel, "w", encoding="utf-8").write("\n".join(zeilen) + "\n")
    H.conf_setzen("WORTLISTE_GEFRAGT", "ja", "Wortliste von früherem Buch: gefragt (hb → m → wl holt sie trotzdem)")
    print(f" ✓ {len(neu)} Wörter aus {buch} übernommen → {os.path.basename(ziel)} (Sicherung .bak; gleiche Wörter bleiben wie hier)")


def hoerbuch_menue():
    """hb: Hörbuch mit Azure (motor/audio/hoerbuch.py, Linux, Mac, Windows). Einstellungen, Wörter, Probetexte in audio/."""
    sys.path.insert(0, os.path.join(MOTOR, "audio"))
    import hoerbuch as H
    audio = os.path.join(BASE, "audio")
    hb = [sys.executable, os.path.join(MOTOR, "audio", "hoerbuch.py")]
    H.anlegen()                                       # audio/ aus der Vorlage, Bestehendes bleibt
    while True:                                       # bleibt offen bis z / Enter
        try:
            if not hoerbuch_schritt(H, audio, hb):
                return
        except KeyboardInterrupt:                     # Strg+C bei einer Frage: beenden? [j/N]
            print()
            if beenden_frage():
                raise Beenden


def hoerbuch_schritt(H, audio, hb):
    """Ein Durchgang im Hörbuch-Menü; False = zurück ins Hauptmenü."""
    global gelaufen
    c = H.konf()
    st = c.get("AZURE_STIMME", "1")
    kurz = lambda s: "-".join(s.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "") or s
    fav = {n: kurz(c.get("AZURE_FAVORIT" + n, "")) for n in ("1", "2")}
    andere = "1" if st == "2" else "2"                # die andere Favoritin zum Umschalten
    name = fav.get(st) or kurz(st)
    st = H.stufe_jetzt()
    um = H.umfang_jetzt()                             # 3.9.14: Probe (nur Leseprobe) oder Buch
    try:                                              # 3.9.18 (M1): Kapitel, deren Ton älter ist als die Regeln
        os.environ.setdefault("AUDIO_DIR", audio)
        import fremd
        warten = len(fremd.kapitel_alter_ton()) if glob.glob(os.path.join(audio, "txt-md", "*.txt")) else 0
    except (Exception, SystemExit):
        warten = 0
    gold = lambda t: FETT(f"[{t}]")                    # 4.5.23: aktive Wahl immer in [ ] (Windows zeigt das Gold oft nicht), mit Farbe zusätzlich gold
    k_ = kopf("Hörbuch", f"{name} · {c.get('AZURE_RATE', '')} · {c.get('MP3_KBIT', '128')} kbit · {um.capitalize()} · {st}")
    i_ = k_.rfind(f" {st} ")                          # erst nach dem Ausrichten färben (Farbcodes haben keine Breite)
    if FARBIG and i_ > 0:
        k_ = k_[:i_ + 1] + FETT(st) + k_[i_ + 1 + len(st):]
        j_ = k_.rfind(f" {um.capitalize()} ", 0, i_ + 1)  # 4.5.23 (K2): Buch / Probe auch gold
        if j_ > 0:
            k_ = k_[:j_ + 1] + FETT(um.capitalize()) + k_[j_ + 1 + len(um):]
    print("\n" + k_)
    # 3.9.30 (M1–M4): Einrichtung nur solange nötig, dann der Weg 1–6 mit Empfehlung (↵), alles andere unter «m mehr»
    e_ = einrichtung(H, audio, c)
    texte_ = bool(glob.glob(os.path.join(audio, "txt-md", "*.txt")))
    try:
        import abhoeren
        offen = len(abhoeren.stellen())
        ab_an = abhoeren.an()                         # 4.4 (W): Whisper-Abhören, Standard aus
    except (Exception, SystemExit):
        offen, ab_an = 0, False
    try:
        mp3_ = bool(texte_ and fremd.mp3_ordner())
        o_ = fremd.mp3_ordner() if mp3_ else ""             # 4.5.20 (Q2): wie viele Kapitel haben Ton
        n_mp3 = sum(os.path.exists(os.path.join(o_, os.path.splitext(os.path.basename(f))[0] + ".mp3"))
                    for f in glob.glob(os.path.join(audio, "txt-md", "*.txt"))) if mp3_ else 0
    except (Exception, SystemExit):
        mp3_, n_mp3 = False, 0
    voll_ = mp3_ and (um == "probe" or n_mp3 >= len(glob.glob(os.path.join(audio, "txt-md", "*.txt"))))   # 4.5.21: vor «empf» (4.5.20 Fehler)
    try:                                              # 4.2 (V): Vorhören – gehörte Kapitel
        v_kap, v_alle, v_schlecht = fremd.vor_stand() if mp3_ else (0, 0, 0)
    except (Exception, SystemExit):
        v_kap, v_alle, v_schlecht = 0, 0, 0
    v_fertig = bool(v_alle) and v_kap >= v_alle
    if e_:
        print(" " + GRAU("── Einrichtung (einmal) ") + GRAU("─" * 38))
        for t_, ok_, txt_ in e_:
            print(f"  {(GRUEN('✓') if ok_ else ROT('○'))} {FETT(t_)}{' ' * (4 - len(t_))}{txt_}"
                  + (GRUEN("   ← empfohlen") if t_ == next((x for x, o, _ in e_ if not o), None) else ""))
    empf = next((t_ for t_, ok_, _ in e_ if not ok_), None) or \
        ("1" if not texte_ else "2" if not voll_ else "3" if not v_fertig and (offen or not ab_an) else "4" if offen or v_schlecht else
         "5" if warten else "6")                      # 4.2: Weg 1–6 (3 = Vorhören)
    # 3.9.31: je Schritt Stand (✓ erledigt · ▶ hier weiter · ○ später) und grau, was passiert
    datum = lambda muster: (lambda l: time.strftime("%d.%m.", time.localtime(max(map(os.path.getmtime, l)))) if l else "")(
        glob.glob(os.path.join(audio, muster)))
    n_kap = len(glob.glob(os.path.join(audio, "txt-md", "*.txt")))
    zip_ = datum(os.path.join("verkauf", "*Hoerbuch*.zip"))
    weg = [("1", "Texte aus dem Buch", f"{n_kap} Kapitel · {datum(os.path.join('txt-md', '*.txt'))}" if texte_ else "noch keine",
            texte_, "holt die Kapitel aus dem Buch – nur Geändertes; nach Buch-Änderungen wieder"),
           ("2", "vertonen + prüfen", ("noch nicht" if not mp3_ else f"alles vertont (Probe: {n_mp3} von {n_kap} Kapiteln)"
                                        if um == "probe" else "alles vertont (Buch)" if voll_ else f"{n_mp3} / {n_kap} Kapitel vertont (Buch)"),
            voll_, f"erster Ton: spricht die Kapitel ({st} {'gratis' if st == 'F0' else 'bezahlt'})" + (" und hört sie ab" if ab_an else "")),
           ("3", "Vorhören", f"{v_kap} / {v_alle} Kapitel gehört" + (f" · {v_schlecht} schlecht" if v_schlecht else "")
            if mp3_ else "nach 2", v_fertig, "schnell durchhören, nur sagen: 1 schlecht · 2 sehr schlecht – der Rest gilt als gut"),
           ("4", "Hörprüfung", (f"{offen} Stellen offen" + (f" · {v_schlecht} schlecht" if v_schlecht else "") if ab_an else
                                f"{v_schlecht} Stellen von dir offen") if offen or v_schlecht
            else ("keine offen" if mp3_ else "nach 2"),
            mp3_ and not offen and not v_schlecht, "im Browser: deine Stellen aus dem Vorhören mit → weiter durchgehen und korrigieren"
            if not ab_an else "im Browser: Schlechtes zuerst, falsche Wörter korrigieren – speichert selbst"),
           ("5", "Schlusslauf", ROT(f"{warten} Kapitel warten") if warten else ("nichts wartet" if mp3_ else "nach 4"),
            mp3_ and not warten, "alle gespeicherten Korrekturen auf einmal neu vertonen" + (" + abhören" if ab_an else " + Längenprüfung") + (" – danach wieder 4" if offen or v_schlecht else " – danach 6 Verkauf")),
           ("6", "Verkauf (S0 · F0-Probe)", f"zuletzt {zip_}" if zip_ else "noch nicht", False,     # 4.5.26 (S3)
            "S0: Endfassung · Pakete · Hörprobe · hochladen – kostet · f = F0-Probelauf gratis → verkauf/probelauf-f0/")]
    print(" " + GRAU("── Hörbuch: der Weg ") + GRAU("─" * 41))
    for t_, titel, stand, fertig, was in weg:
        zeichen = FETT("▶") if t_ == empf else GRUEN("✓") if fertig else GRAU("○")
        print(f"  {zeichen} {FETT(t_)}  {titel:<24}{stand}" + (FETT("   ← hier weiter") if t_ == empf else ""))
        print("       " + GRAU(was))
    print("  " + GRAU("Ausprobieren ist sicher: jeder Schritt fragt zuerst, q = zurück."))
    print(" " + GRAU("─" * 61))
    print(f"  {FETT('m')} mehr …   {FETT('fs')} " + " ↔ ".join(gold(t) if t == st else t for t in ("F0", "S0"))   # 4.5.23: [aktiv]
          + f"   {FETT('pb')} " + " ↔ ".join(gold(t) if t.lower() == um else t for t in ("Buch", "Probe"))
          + f"   {FETT('h')} hilfe   {FETT('q')} zurück")
    k = frage(f" Wahl [↵ = {empf}]: ").lower().strip() or empf
    if k == "m":                                      # alle Einzelschritte wie bisher
        spalten_zeigen([("1 Texte", [("vt", "Texte aus dem Buch")]),                      # 4.5.7 (M1): nach dem Weg 1–6
                        ("2 vertonen", [("vf", "vertonen: neu + geändert"), ("vk", "Kapitel wählen …"),
                                        ("hp", "Probe hören · Stimme wählen")]),
                        ("3 Vorhören", [("hv", "schnell durchhören")]),
                        ("4 Hörprüfung", [("hu", "hören + korrigieren"), ("hw", "Wörter hören (KLINGEN FALSCH)")]),
                        ("5 Schlusslauf", [("vp", "neu vertonen + prüfen")]),
                        ("6 Verkauf (S0)", [("sv", "alles automatisch"), ("pa", "Paket: Standard + HiFi"),
                                            ("pr", "Hörprobe (verkauf/)"), ("pl", "Hörprobe = Leseprobe")])],
                       "fs Stufe " + " ↔ ".join(gold(t) if t == st else t for t in ("F0", "S0"))
                       + " · pb Version " + " ↔ ".join(gold(t) if t.lower() == um else t for t in ("Buch", "Probe"))
                       + " · ab Whisper " + " ↔ ".join(gold(t) if (t == "an") == ab_an else t for t in ("aus", "an"))
                       + " · ei Einstellungen · az Azure-Schlüssel · wl Wortliste … · c Programme prüfen"
                       + " · $ Terminal in audio/ · o Ordner audio/ · h hilfe · ↵ zurück")   # M2: hk und va nicht mehr gezeigt (Tasten gehen weiter)
        k = frage(" Wahl: ").lower().strip()
        if not k:
            return True
    k = {"1": "t", "2": "g", "3": "hv", "4": "u", "5": "g", "6": "d",                                         # 4.2: Weg 1–6
         "hp": "p", "hw": "w", "hk": "b", "hu": "u", "vf": "v", "vp": "g", "vk": "k", "vt": "t", "va": "a",   # 3.9.22:
         "pa": "f", "pr": "r", "pl": "l", "pb": "n", "fs": "x", "sv": "d", "ei": "e", "az": "s"}.get(k, k)  # alte Tasten gehen weiter
    if k == "wl":
        wortliste_uebernehmen(audio, H)
        return True
    if k == "ab":                                     # 4.4 (W): Whisper-Abhören ein/aus (Standard aus)
        H.conf_setzen("ABHOEREN", "aus" if ab_an else "an", "an = Whisper hört nach dem Vertonen ab (Hörprüfung zeigt Maschinen-Hinweise) · aus = Standard")
        print(f" ✓ Abhören (Whisper): {'aus' if ab_an else 'an'}")
        return True
    if k in ("q", "z"):                                  # q = zurück (Standard), z geht still weiter
        return False
    gelaufen = False
    neu = lambda muster: sorted(glob.glob(os.path.join(audio, muster)), key=os.path.getmtime)
    def tempo_frage():                                # Enter = eingestellt · "" · None = zurück
        print(f" Tempo – Enter = {c.get('AZURE_RATE', '-8%')} (eingestellt) · z. B. -5% · 0% normal · q = zurück")
        t_ = frage(" Tempo: ").strip()
        return None if t_.lower() in ("z", "q") else (t_ if not t_ or t_.endswith("%") else t_ + "%")
    def abspielen(muster, seit):
        d = [p for p in neu(muster) if os.path.getmtime(p) >= seit - 1]
        if d:
            H.oeffnen(d[-1], abspielen=True)          # mpv, sonst Standard-Player
    def g_lauf(t_):                                   # 3.9.17: hb → vp als Funktion (K3: nach Korrekturen nochmals)
        """Vertonen + abhören gleichzeitig, dann Hörprüfung. True = dort gespeichert und «nochmals» gewählt."""
        if H.umfang_jetzt() == "probe" and not H.leseprobe_pdf():   # 3.9.14 (E2): hier fragen, nicht im Hintergrund
            print(" " + ROT("✗ Version Probe braucht die Leseprobe") + GRAU(" – sh build.sh leseprobe oder n = Buch"))
            return False
        log = os.path.join(audio, "abhoeren.log")
        ab = subprocess.Popen(hb + ["abhoeren", "folgen"], cwd=BASE, stdout=open(log, "w", encoding="utf-8"),
                              stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONUNBUFFERED="1"))
        lauf(hb + ["vertonen"] + ([f"tempo={t_}"] if t_ else []))
        try:                                          # 4.4 (L): Längenprüfung statt Whisper – findet abgeschnittene Kapitel
            l_ = abhoeren.laenge_pruefen()
            print(" " + (GRUEN("✓ Längenprüfung: alle Kapitel plausibel") if not l_ else
                         ROT(f"⚠ Längenprüfung: {len(l_)} Kapitel anhören (3 Vorhören)")))
            for n_, g_ in l_:
                print(f"   {n_}: {g_}")
        except Exception:
            pass
        if not ab_an:
            ab.wait()
        else:
            print(" Abhören (läuft seit dem Start mit):")
        try:
            with open(log if ab_an else os.devnull, encoding="utf-8") as f:
                while True:
                    z = f.readline()
                    if z:
                        print(" " + z.rstrip(), flush=True)
                    elif ab.poll() is not None:
                        break
                    else:
                        time.sleep(2)
        except KeyboardInterrupt:
            ab.terminate()
            ab.wait()
        if H.umfang_jetzt() == "probe":               # 3.9.14 (U3): Probe → gleich die Hörprobe, spielt ab
            print(" Version Probe → Hörprobe aus der Leseprobe:")
            seit = time.time()
            if lauf(hb + ["leseprobe"]) == 0:
                neu_ = sorted(glob.glob(os.path.join(audio, "verkauf", "*-Hoerprobe.mp3")), key=os.path.getmtime)
                if neu_:
                    abspielen("verkauf/" + os.path.basename(neu_[-1]), seit)
        try:                                          # 4.5.6: nichts mehr offen → nicht nochmals fragen, weiter mit 6
            noch = (len(abhoeren.stellen()) if ab_an else 0) + fremd.vor_stand()[2]
        except (Exception, SystemExit):
            noch = 1
        if not noch:
            print(" " + GRUEN("✓ Hörprüfung abgeschlossen, Schlusslauf fertig") + " → nächster Schritt: " + FETT("6 Verkauf (S0, bezahlt)"))
            return False
        if os.path.exists(os.path.join(audio, "hoerpruefung.json")) and \
                frage(f" Hörprüfung öffnen ({noch} offen)? [J/n]: ").lower() not in ("n", "nein", "z", "q"):
            return hoerpruefung()
        return False
    def hoerpruefung():                               # 3.9.17 (K3): nach Korrekturen gleich neu vertonen?
        print(" Hörprüfung: Klick auf ein Wort = Satz · → nächste Stelle · ↵ passt · Fertig: Tab schliessen.")
        seit = time.time()
        lauf(hb + ["fremd", "server"])
        if not any(os.path.getmtime(f) > seit for f in glob.glob(os.path.join(audio, "aussprache*.txt"))):
            return False
        print(" ✓ Korrekturen gespeichert – in den Ton kommen sie im Schlusslauf (5), wenn du mit der Hörprüfung durch bist.")
        return False                                  # 3.9.37 (S): kein Vertonen nach jeder Hörprüfung
    if k == "p":
        print(" Probe: liest audio/probe.txt vor und spielt sie ab (neue Datei probe-….mp3).")
        print(f" Stimme – Enter = {name} (eingestellt) · {andere} = {fav[andere]} · l = alle Stimmen zeigen · q = zurück")
        s_ = frage(" Stimme: ").strip()
        if s_ == "l":
            lauf(hb + ["probe", "l"])
            gelaufen = False
            print(f" Stimme – Nummer oder Name aus der Liste (z. B. de-CH-LeniNeural) · Enter = {name} (eingestellt) · q = zurück")
            s_ = frage(" Stimme: ").strip()
        if s_ in ("z", "q"):
            return True
        t_ = tempo_frage()
        if t_ is None:
            return True
        seit = time.time()
        r_ = lauf(hb + ["probe"] + [x for x in (s_, t_) if x])
        abspielen("*.mp3", seit)
        neu_ = H.stimme_name(s_) if s_ else ""
        if r_ == 0 and neu_ and neu_ != H.stimme_name(c.get("AZURE_STIMME", "1")) and \
                frage(f" {neu_} als Standard-Stimme? [j/N]: ").lower() in ("j", "ja", "y"):
            H.conf_setzen("AZURE_STIMME", s_ if s_ in ("1", "2") else neu_,
                          "1/2 = Favorit oder ganzer Name – hb → hp → l zeigt alle")
            alt_, neu_a = (os.path.join(audio, f"aussprache-{H.kurzname(x)}.txt") for x in (H.stimme_name(c.get("AZURE_STIMME", "1")), neu_))
            if not os.path.exists(neu_a) and os.path.exists(alt_) and \
                    frage(f" Aussprache-Liste von {os.path.basename(alt_)} übernehmen? [J/n]: ").lower() not in ("n", "nein"):
                shutil.copy(alt_, neu_a)
            print(f" ✓ Stimme: {neu_} – neue MP3s kommen in einen eigenen Ordner (…-{H.kurzname(neu_)}-…)")
    elif k == "w":
        seit = time.time()
        lauf(hb + ["woerter"])
        abspielen("aussprache-*.mp3", seit)
    elif k == "t":
        print(" Texte aus dem Buch → audio/txt-md/ (nur geänderte werden ersetzt, MP3 bleiben).")
        if frage(" Weiter? [J/n]: ").lower() in ("n", "nein", "z", "q"):
            return True
        if lauf(hb + ["texte"]) == 0 and frage(f" Jetzt vertonen, was fehlt oder geändert ist (Tempo {c.get('AZURE_RATE', '-8%')})?"
                 " [J/n]: ").lower() not in ("n", "nein", "z", "q"):
            lauf(hb + ["vertonen"])
    elif k == "a":
        print(" Alles in einem: Texte aus dem Buch → vertonen (was fehlt + geändert) → abhören (neue MP3) → Paket → Hörprobe.")
        print(" Hält beim ersten Fehler an. Am Schluss spielt die Hörprobe. Ergebnis: audio/verkauf/")
        t_ = tempo_frage()
        if t_ is not None:
            lauf(hb + ["komplett"] + ([f"tempo={t_}"] if t_ else []))
    elif k in ("v", "m"):                             # m = alte Taste
        print(" Vertonen: MP3 für Kapitel ohne MP3 oder mit geändertem Text (fertige bleiben).")
        print(" Anderes Tempo = eigener Ordner (z. B. …-t-5-k192) – so kannst du vergleichen.")
        t_ = tempo_frage()
        if t_ is not None:
            lauf(hb + ["vertonen"] + ([f"tempo={t_}"] if t_ else []))
    elif k == "g":                                    # 3.9.13: v und b zusammen, am Schluss u
        print(" Vertonen und gleichzeitig abhören: Whisper nimmt jedes Kapitel, sobald es fertig vertont ist." if ab_an else
              " Vertonen, danach Längenprüfung (findet abgeschnittene Kapitel).")
        print(" Am Schluss die Hörprüfung. Ctrl+C = Pause (Fertiges bleibt).")
        t_ = tempo_frage()
        if t_ is None:
            return True
        while g_lauf(t_):                            # 3.9.17 (K3): nochmals, solange korrigiert wird
            t_ = ""
    elif k == "f":
        print(" Paket: Kapitel-MP3s mit Cover + Playlist, je PAKET_KBIT ein ZIP (vbr = Standard, 192 = HiFi) → audio/verkauf/")
        print(" Vorher: Texte aktuell (t) und alles vertont (v). Die Original-MP3s bleiben unverändert.")
        if frage(" Weiter? [J/n]: ").lower() not in ("n", "nein", "z", "q"):
            lauf(hb + ["paket"])
    elif k == "r":
        v = frage(" Enter = Hörprobe · v = Vergleich 96 · 128 · 192 kbit · q = zurück: ").lower()
        if v in ("z", "q"):
            return True
        seit = time.time()
        if lauf(hb + ["hoerprobe"] + (["vergleich"] if v == "v" else [])) == 0 and v != "v":
            abspielen("verkauf/hoerprobe.mp3", seit)
    elif k == "l":
        print(" Hörprobe aus der Leseprobe: genau deren Seiten, aus den fertigen MP3 (kein Neu-Vertonen).")
        print(" Vorher: sh build.sh leseprobe (Seiten in {leseprobe}) und alles vertont (v). Abspann: HOERPROBE_ABSPANN.")
        seit = time.time()
        if lauf(hb + ["leseprobe"]) == 0:
            neu = sorted(glob.glob(os.path.join(BASE, "audio", "verkauf", "*-Hoerprobe.mp3")), key=os.path.getmtime)
            if neu:
                abspielen("verkauf/" + os.path.basename(neu[-1]), seit)
    elif k == "x":
        H.stufe([])
    elif k == "n":                                    # 3.9.14: Version Probe ↔ Buch
        H.umfang([])
    elif k == "d":                                    # 3.9.14: Monsterjob Verkauf (verkauf.py)
        print(" Verkauf in einem Rutsch: prüft F0 → S0 → vertonen + abhören → Pakete → Hörprobe → Bilder → hochladen.")
        print(" Hält bei Problemen an; nochmals d = macht dort weiter. Zeiten: audio/verkauf/verkauf-protokoll.log")
        if frage(" Kostet (S0) – wirklich starten? [j/N]: ").lower() in ("j", "ja", "y"):   # 3.9.31: nie mit zweimal ↵
            lauf(hb + ["verkauf"])
    elif k == "hv":                                   # 4.2 (V): Vorhören
        print(" Vorhören im Browser: Klick auf ein Wort = ab hier, läuft durch · 1 = Satz schlecht · 2 = sehr schlecht.")
        print(" Nichts drücken = gut: deren Stellen fallen in der Hörprüfung (4) weg. Fertig: Tab schliessen.")
        lauf(hb + ["fremd", "server", "vor"])
    elif k == "u":
        print(" Hörprüfung im Browser: Klick auf ein Wort = Satz hören + korrigieren · ⏯ / Leertaste = Pause.")
        print(" Speichert selbst · in den Ton: Schlusslauf 5. Fertig: ⏹ beenden (oder bei 100 % 🎉 Juhui).")
        if hoerpruefung():
            while g_lauf(""):
                pass
    elif k == "b" and not ab_an:                      # 4.4 (W)
        print(" Abhören (Whisper) ist aus – einschalten mit m → ab.")
    elif k == "b":                                    # 3.9.9: Whisper hört ab → Liste + orange auf der Prüfseite
        print(" Abhören: Whisper schreibt die MP3 zurück in Text und vergleicht mit dem Buch – nur neue oder geänderte MP3.")
        print(" Dauert beim ersten Mal (ganzes Buch) eine Weile · Ctrl+C = Pause, nächstes Mal geht es weiter.")
        if frage(" Weiter? [J/n]: ").lower() in ("n", "nein", "z", "q"):
            return True
        if lauf(hb + ["abhoeren"]) == 0 and os.path.exists(os.path.join(audio, "hoerpruefung.json")) and \
                frage(" Hörprüfung öffnen (Stellen anhören und korrigieren)? [J/n]: ").lower() not in ("n", "nein", "z", "q"):
            if hoerpruefung():
                while g_lauf(""):
                    pass
    elif k == "c":
        lauf(hb + ["pruefen"])
    elif k == "k":
        lauf(hb + ["liste"])
        gelaufen = False
        print(" Kapitel vertonen: nur die gewählten, immer neu (MP3 wird ersetzt).")
        da = [re.sub(r"\D", "", os.path.basename(p).split("_", 1)[0]) for p in glob.glob(os.path.join(audio, "txt-md", "*.txt"))]
        while True:                                   # Kürzel gleich prüfen, falsche nochmals fragen
            wahl = frage(" Kapitel – z. B. 0603,0605 · 06 = Teil 6 · q = zurück: ").strip()
            falsch = [w for w in wahl.replace(" ", ",").split(",") if w and not any(d.startswith(w.replace(".", "")) for d in da)]
            if wahl.lower() in ("", "z", "q") or not falsch:
                break
            print(" " + ROT("✗ Nicht gefunden: " + ", ".join(falsch)) + GRAU(" – Kürzel aus der Liste oben"))
        if wahl and wahl.lower() not in ("z", "q"):
            t_ = tempo_frage()
            if t_ is not None:
                lauf(hb + wahl.split() + ([f"tempo={t_}"] if t_ else []))
    elif k == "e":
        datei = {"w": ("Wörter", (glob.glob(os.path.join(audio, f"aussprache-{name.lower()}.txt")) or
                                  sorted(glob.glob(os.path.join(audio, "aussprache-*.txt"))) or [""])[0]),
                 "p": ("Probe (probe.txt)", os.path.join(audio, "probe.txt")),
                 "e": ("Einstellungen (audio.conf)", os.path.join(audio, "audio.conf"))}
        e = untermenue("öffnen …", datei)
        if e:
            oeffnen(datei[e][1])
    elif k == "s":
        H.schluessel()                                # im Menü sofort gültig (os.environ)
    elif k == "$":
        terminal(audio)
        print("  Terminal im Ordner audio/ – dort:  " + ("hb.bat" if WIN else "sh hb.sh") + "   (zeigt alle Befehle)")
    elif k == "o":
        oeffnen(audio)
    elif k == "h":
        hilfe_zeigen("Dein-Hörbuch-bauen")                 # 4.5.7 (H1)
    else:
        print(" " + ROT(f"✗ Unbekannt: {k}") + GRAU(" – h = Hilfe"))
    if gelaufen:                                      # Meldungen stehen lassen
        gelaufen = False
        a = frage(" Enter = Hörbuch-Menü · q = zurück: ").lower()
        return a not in ("q", "z")
    return True


def tabellen_menue():
    """g → t / m → t: Tabellen bearbeiten, neu anlegen, Ordner – wie bei den Geschichten."""
    ordner = os.path.join(BASE, "tabellen")
    liste = lambda: {os.path.basename(p)[:-4]: p for p in sorted(glob.glob(os.path.join(ordner, "*.csv")))}
    datei = os.path.join(ordner, "kuerzel.txt")
    k = untermenue("Tabellen …", {"e": ("bearbeiten …", 0), "n": ("neue Tabelle", 0), "o": ("Ordner", 0)})
    if k == "e":
        ks = kuerzel(liste(), datei)
        if not ks:
            return print("  Noch keine Tabelle – n.")
        print("\n Tabelle öffnen …")
        for kz, (n, _) in ks.items():
            print(f"  {kz:<4}{n}")
        print("  ↵   zurück")
        e = frage(" Wahl: ").lower()
        if e in ks:
            oeffnen(ks[e][1])
    elif k == "n":
        titel, vorher = frage(" Titel: "), set(liste())
        if titel and skript("neu", "tabelle", titel) == 0:
            for kz, (n, p) in kuerzel(liste(), datei).items():
                if n not in vorher:
                    print(f"  Kürzel {kz}: {n}")
                    einordnen([f"@#{n}"])
                    oeffnen(p)
    elif k == "o":
        os.makedirs(ordner, exist_ok=True)
        oeffnen(ordner)


def alle_in_einer_datei():
    """g → a: alle Geschichten in geschichten-alle.md – beim zweiten Mal zurück in die Einzeldateien."""
    import geschichten as G
    alle = G.alle(BASE)
    if not os.path.exists(ALLE):
        if not alle:
            return print("  Noch keine Geschichte – g → n.")
        with open(ALLE, "w", encoding="utf-8") as f:
            f.write("> Alle Geschichten in einer Datei. Text frei ändern, Steuerzeichen unverändert lassen:\n"
                    "> @@@ name (Trennzeile, nie ändern) · stand: / stichworte: / quelle: / notiz: (Kopfzeilen) ·\n"
                    "> # bis #### (Titel) · @#name (Tabelle) · #### @PICTURE (Foto) · @DECORATE (Satz) · @UC … @END (Bereiche)\n"
                    "> Antwort bitte vollständig als Markdown mit allen Steuerzeichen, zum Kopieren.\n"
                    "> Zurück in die Einzeldateien: Menü g → a.\n\n"
                    + "".join(f"@@@ {n}\n{open(alle[n], encoding='utf-8').read().strip()}\n\n" for n in G.reihe(BASE, buchdatei())))
        print("  geschichten-alle.md geschrieben – Einzeldateien sind gesperrt, bis g → a zurückholt.")
        return oeffnen(ALLE)
    bauen("sicherung")
    teile = re.split(r"^@@@ *(\S+) *$", open(ALLE, encoding="utf-8").read(), flags=re.M)
    namen, geaendert = teile[1::2], []
    for n, text in zip(namen, teile[2::2]):
        if n in alle and text.strip() != open(alle[n], encoding="utf-8").read().strip():
            open(alle[n], "w", encoding="utf-8").write(text.strip() + "\n")
            geaendert.append(n)
    os.makedirs(os.path.join(BASE, "md-history"), exist_ok=True)
    os.replace(ALLE, os.path.join(BASE, "md-history", f"geschichten-alle_{time.strftime('%Y%m%d-%H-%M-%S')}.md"))
    print("  Zurückgeholt, geändert: " + (", ".join(geaendert) or "keine"))
    for text, liste in (("nicht in der Datei, unverändert", [n for n in alle if n not in namen]),
                        ("unbekannt, nicht übernommen", [n for n in namen if n not in alle])):
        if liste:
            print(f"  ⚠ {text}: " + ", ".join(liste))


def cover_faellig():
    """[(kuerzel, druckdatei, seiten, berechnet, grund, fassung)] aus _druckbilder/cover-*.txt (schreibt jeder Bau der
    Druckdateien, ab 2.78; Fassung normal|uz ab 2.82.3, ältere Dateien: aus dem Namen geraten)."""
    out = []
    for p in sorted(glob.glob(os.path.join(BASE, "_druckbilder", "cover-*.txt"))):
        try:
            teile = open(p, encoding="utf-8").read().strip().split("|")
            d, n, b, g = teile[:4]
        except (OSError, ValueError):
            continue
        k = os.path.basename(p)[6:-4]
        f = teile[4] if len(teile) > 4 else ("uz" if "uz" in (k + d).lower() else "normal")
        if cover_eingefuegt(p, d, n):                # 3.8: neuer Coverrechner-Text liegt schon drin → ● statt ✗
            g = "eingefügt"
        out.append((k, d, n, b, g, f))
    return out


def cover_eingefuegt(status, d, n):
    """3.8: Druckdatei seit dem letzten Bau geändert und ihre Rohdaten passen zum Buchblock → der nächste Bau übernimmt sie."""
    pfad = os.path.join(BASE, d)
    try:
        if os.path.getmtime(pfad) <= os.path.getmtime(status):
            return False
        import rohdaten2cover
        return rohdaten2cover.auto(pfad, int(n), schreiben=False)[0] in ("neu", "passt")
    except Exception:
        return False


def cover_menue(still=False):
    """co: Druckdateien mit fälligem Coverrechner öffnen und sagen, was zu tun ist (still: nichts sagen, wenn alles passt)."""
    faellig = cover_faellig()
    if not faellig:
        return None if still else print("  Coverrechner: alles passt (oder noch kein «final» gebaut).")
    faellig = [x for x in faellig if x[4] != "eingefügt"]       # 3.8: schon eingefügt → nichts zu tun
    if not faellig:
        return None if still else print("  Coverrechner: neuer Text eingefügt – k (oder f) übernimmt ihn.")
    for k, d, n, b, g, _ in faellig:
        print(f"  {FETT(k)}: Buchblock {n} Seiten, Werte für {b} – {g}. Öffne {d} …")
        oeffnen(os.path.join(BASE, d))
    print("  Im Coverrechner der Druckerei diese Seitenzahl eingeben, den Text zuunterst unter «## Coverrechner (Rohdaten)»\n"
          "  einfügen (alten ersetzen). Dann f final: der Motor liest die Werte und baut den Umschlag neu.")


INITIAL_SCHRIFTEN = (("t", "", "Textschrift", "schlicht, wie der Text"), ("f", "fett", "fett", "kräftig"),
                     ("c", "cinzel", "Cinzel", "elegant, römisch"), ("u", "uncial", "Uncial", "keltisch, verspielt"),
                     ("r", "fraktur", "Fraktur", "alt, schwerer lesbar"))


INITIAL_FARBEN = (("g", "akzent", "gold", "Akzentfarbe, wie Zierlinien und Lotus"),
                  ("b", "haupt", "blau", "wie die Überschriften"), ("s", "text", "schwarz", "wie der Text"),
                  ("ü", "ueberschrift", "Überschrift", "jede Stufe in der Farbe ihrer Überschrift"))


INITIAL_SCHLUESSEL = ("initial", "initial-stufen", "initial-zeilen", "initial-schrift", "initial-farbe", "kapitaelchen",
                      "absatz-einzug", "fett-anfang-farbe", "fett-anfang-stil",       # fett-anfang
                      "decorate-stil", "qr-farbe", "farbschema")                       # Gestaltung


def initialen_menue():
    """in (ab 2.82.8; getrennt normal/unzensiert ab 2.82.14): Initial am Kapitelanfang – wo (0–4 Zeilen im Text, ti = im
    Titel), Schrift, Farbe, Kapitälchen, Einzug. Eingabe z. B. «n ti c b k1» · «uz 0» · «e1» (ohne n/uz = beide);
    «n0» / «uz0» = alles aus; «v» = Vorschau. Sind normal und unzensiert gleich, steht eine Zeile {name}: in der
    Variablen-Datei, sonst zwei: {name-normal}: und {name-uz}: (der Motor liest beides, manuskript.Ausgabe.wert)."""
    pfad = next(iter(sorted(glob.glob(os.path.join(BASE, "*-variablen.md")))), None)
    if not pfad:
        return
    standard = {"initial": "nein", "initial-stufen": "2", "initial-zeilen": "3", "initial-schrift": "",
                "initial-farbe": "akzent", "kapitaelchen": "nein", "absatz-einzug": "nein",
                "fett-anfang-farbe": "", "fett-anfang-stil": "", "decorate-stil": "zitat", "qr-farbe": "",
                "farbschema": "1"}
    while True:
        zeilen = open(pfad, encoding="utf-8").read().split("\n")
        roh = lambda n: next((z.split(":", 1)[1].strip() for z in zeilen if z.startswith("{" + n + "}:")), None)
        hat_uz = any(z.startswith("## Ausgabe:") and "unzensiert" in z for z in zeilen) or \
            any(re.match(r"\{[a-z0-9-]+-uz\}:", z) for z in zeilen)
        fassungen = ("normal", "uz") if hat_uz else ("normal",)

        def wert(n, f):                                # {n-f}: vor {n}: (gleich wie beim Bauen, wenn {n}: fehlt)
            w = roh(f"{n}-{f}")
            if w is None:
                w = roh(n)
            return (w if w is not None else standard[n]).lower()

        def stand(f):
            art, zahl, schrift = wert("initial", f), wert("initial-zeilen", f), wert("initial-schrift", f)
            stufen = " ".join(sorted(set(re.findall(r"[234]", wert("initial-stufen", f))))) or "2"
            farbe_ = {"blau": "haupt", "schwarz": "text", "gold": "akzent"}.get(wert("initial-farbe", f), wert("initial-farbe", f))
            aus = art not in ("ja", "j", "titel") or (art != "titel" and zahl == "0")
            name = next((n for _, w, n, _ in INITIAL_SCHRIFTEN if w == schrift), schrift or "Textschrift")
            if art == "titel" and not schrift:
                name = "Titelschrift"
            return {"wo": "aus" if aus else f"im Titel ({stufen.replace(' ', ', ')})" if art == "titel" else
                    "erhöht" if zahl == "1" else zahl + " Zeilen",
                    "schrift": "–" if aus else name,
                    "farbe": "–" if aus else next((n for _, w, n, _ in INITIAL_FARBEN if w == farbe_), "gold"),
                    "kap": "ja" if wert("kapitaelchen", f) in ("ja", "j") else "nein",
                    "einzug": "ja" if wert("absatz-einzug", f) in ("ja", "j") else "nein", "aus": aus,
                    "fa": {"haupt": "blau", "blau": "blau", "akzent": "gold", "gold": "gold"}.get(
                        wert("fett-anfang-farbe", f), "schwarz")
                    + (" · Kapitälchen" if wert("fett-anfang-stil", f) in ("kapitaelchen", "ja") else ""),
                    "mi": {"aufrecht": "aufrecht", "blau": "blau aufrecht"}.get(wert("decorate-stil", f), "wie Zitat"),
                    "qr": "blau" if wert("qr-farbe", f) in ("haupt", "blau") else "schwarz",
                    "sc": (wert("farbschema", f) + " " + next((re.sub(r"^### Farbschema \d+:?\s*", "", z) for z in zeilen
                           if z.startswith(f"### Farbschema {wert('farbschema', f)}")), ""))[:16]}

        st = {f: stand(f) for f in fassungen}
        print("\n " + FETT("Gestaltung …".ljust(27)) + "".join(FETT(("normal" if f == "normal" else "UC").ljust(17))
                                                            for f in fassungen))
        for titel, k in (("Wo", "wo"), ("Schrift", "schrift"), ("Farbe", "farbe"), ("Kapitälchen", "kap"),
                         ("Einzug", "einzug"), ("Fett am Absatzanfang", "fa"), ("Mitte-Block", "mi"),
                         ("QR-Codes", "qr"), ("Farbschema", "sc")):
            print(f"  {titel:<26}" + "".join(f"{st[f][k]:<17}" for f in fassungen))
        print(GRAU(" " + "─" * 54))
        print(f"  {FETT('Wo')}       0 aus · 1 erhöht · 2 · 3 · 4 Zeilen")
        print(f"           {FETT('ti')} im Titel · {FETT('ti3')} · {FETT('ti23')} · {FETT('ti234')} " + GRAU("(Stufen)"))
        print(f"  {FETT('Schrift')}  " + " · ".join(f"{FETT(t)} {n}" for t, _, n, _ in INITIAL_SCHRIFTEN).replace("Textschrift", "Text"))
        print(f"  {FETT('Farbe')}    " + " · ".join(f"{FETT(t)} {n}" for t, _, n, _ in INITIAL_FARBEN).replace("Überschrift", "wie Überschrift"))
        print(f"  {FETT('k1')} / {FETT('k0')}  Kapitälchen ein / aus  " + GRAU("(erste Wörter in GROSSBUCHSTABEN)"))
        print(f"  {FETT('e1')} / {FETT('e0')}  Einzug ein / aus       " + GRAU("(Absätze eingerückt statt mit Abstand)"))
        print(f"  {FETT('fb')} {FETT('fg')} {FETT('fs')} Fett am Absatzanfang blau · gold · schwarz  " + GRAU("(«**Tantra.** Seit …»)"))
        print(f"  {FETT('fk1')} / {FETT('fk0')} Fett am Absatzanfang in Kapitälchen ein / aus")
        print(f"  {FETT('mz')} {FETT('mb')} {FETT('ma')} DECORATE kursiv · blau aufrecht · aufrecht   " + GRAU("({decorate-stil})"))
        print(f"  {FETT('qb')} / {FETT('qs')}  QR-Codes blau / schwarz · {FETT('sc1')} {FETT('sc2')} {FETT('sc3')} Farbschema")
        print(f"  {FETT('o')}        Variablen-Datei öffnen " + GRAU("(alle Farben und Werte)"))
        print(f"  {FETT('v')}        Vorschau " + GRAU("(schnell bauen, PDF öffnen)"))
        print(GRAU(" " + "─" * 54))
        if hat_uz:
            print(f"  {FETT('n')} … = nur normal · {FETT('uc')} … = nur UC · ohne = beide")
            print(f"  {FETT('n0')} / {FETT('uc0')} = alles aus " + GRAU("(Initial, Kapitälchen, Einzug)"))
            print(GRAU("  z. B.  n ti c b k1   ·   uc 0   ·   e1   ·   ↵ = zurück"))
        else:
            print(GRAU("  z. B.  ti c b k1   ·   0   ·   e1   ·   ↵ = zurück"))
        e = frage_verlauf(" Wahl: ", INITIAL_VERLAUF).lower().split()
        if not e or e == ["q"]:
            einstellungen(speichern=True)                 # Verlauf gleich sichern
            return
        ziel = list(fassungen)
        if e[0] in ("n", "uz", "uc", "n0", "uz0", "uc0") and hat_uz:
            ziel = ["normal" if e[0].startswith("n") else "uz"]
            if e[0].endswith("0"):
                e[0:1] = ["0", "k0", "e0"]
            else:
                e = e[1:]
        neu = {}
        vorschau = False
        for t in e:
            if t in ("0", "1", "2", "3", "4"):
                neu["initial"] = "ja" if t != "0" else "nein"
                if t != "0":
                    neu["initial-zeilen"] = t
            elif re.fullmatch(r"ti[234]*", t):
                neu["initial"] = "titel"
                neu["initial-stufen"] = " ".join(sorted(set(t[2:]))) or "2"
            elif t in ("k1", "k0"):
                neu["kapitaelchen"] = "ja" if t == "k1" else "nein"
            elif t in ("e1", "e0"):
                neu["absatz-einzug"] = "ja" if t == "e1" else "nein"
            elif t in ("fb", "fg", "fs"):
                neu["fett-anfang-farbe"] = {"fb": "haupt", "fg": "akzent", "fs": ""}[t]
            elif t in ("fk1", "fk0"):
                neu["fett-anfang-stil"] = "kapitaelchen" if t == "fk1" else ""
            elif t in ("mz", "mb", "ma"):
                neu["decorate-stil"] = {"mz": "zitat", "mb": "blau", "ma": "aufrecht"}[t]
            elif t in ("qb", "qs"):
                neu["qr-farbe"] = "haupt" if t == "qb" else ""
            elif re.fullmatch(r"sc\d", t):
                neu["farbschema"] = t[2:]
            elif t == "o":
                oeffnen(pfad)
            elif t in ("k", "e"):
                print(ROT(f"  ✗ {t}1 = ein · {t}0 = aus"))
            elif t == "v":
                vorschau = True
            elif any(t == x[0] for x in INITIAL_SCHRIFTEN):
                neu["initial-schrift"] = next(w for x, w, _, _ in INITIAL_SCHRIFTEN if x == t)
            elif t == "ue":
                neu["initial-farbe"] = "ueberschrift"
            elif any(t == x[0] for x in INITIAL_FARBEN):
                neu["initial-farbe"] = next(w for x, w, _, _ in INITIAL_FARBEN if x == t)
            else:
                print(ROT(f"  ✗ Unbekannt: {t}"))
        if neu:
            werte = {f: {n: wert(n, f) for n in INITIAL_SCHLUESSEL} for f in fassungen}
            geaendert = set(neu)
            for f in ziel:
                if st[f]["aus"] and "initial" not in neu and ({"initial-schrift", "initial-farbe"} & set(neu)):
                    werte[f]["initial"] = "ja"            # Schrift oder Farbe gewählt, Initial war aus: einschalten
                    if werte[f]["initial-zeilen"] == "0":
                        werte[f]["initial-zeilen"] = "3"
                    geaendert |= {"initial", "initial-zeilen"}
                werte[f].update(neu)
            for n in (n for n in INITIAL_SCHLUESSEL if n in geaendert):
                gleich = len({werte[f][n] for f in fassungen}) == 1
                soll = {n: werte[fassungen[0]][n]} if gleich else {f"{n}-{f}": werte[f][n] for f in fassungen}
                alt = [i for i, x in enumerate(zeilen)
                       if any(x.startswith("{" + k + "}:") for k in [n] + [f"{n}-{f}" for f in ("normal", "uz")])]
                pos = alt[0] if alt else next((i + 1 for i, x in enumerate(zeilen) if x.startswith("{initial")),
                                              next((i + 1 for i, x in enumerate(zeilen) if x.strip() == "## Gestaltung"),
                                                   len(zeilen)))
                for i in reversed(alt):
                    del zeilen[i]
                for j, (k, w) in enumerate(soll.items()):
                    zeilen.insert(pos + j, "{" + k + "}:" + (" " + w if w else ""))
            open(pfad, "w", encoding="utf-8").write("\n".join(zeilen))
            wer = "beide" if len(ziel) > 1 else ("normal" if ziel == ["normal"] else "unzensiert")
            print(GRUEN(f"  ✓ gespeichert ({wer})") + GRAU(" – v = Vorschau"))
        if vorschau and bauen("schnell") == 0:
            liste = pdfs()
            if liste:
                oeffnen(next(iter(liste.values()))[1])


ISBN_AUSGABEN = (("Druck normal", "Druck normal"), ("Druck unzensiert", "Druck UC"),
                 ("E-Book", "E-Book normal"), ("E-Book unzensiert", "E-Book UC"))


def isbn_menue():
    """is (ab 2.82.7; bis 2.82.10 w → i): die ISBN aller Ausgaben ansehen und eintragen (Enter = bleibt, - = leeren). Sie stehen weiter
    in der Variablen-Datei («{isbn}:» unter «## Ausgabe: …») – nur dort, also immer gleich. Danach Prüfziffer und
    Strichcode-PNG der gedruckten Fassungen (sh build.sh isbn), die PNG öffnen sich."""
    pfad = next(iter(sorted(glob.glob(os.path.join(BASE, "*-variablen.md")))), None)
    if not pfad:
        return
    zeilen = open(pfad, encoding="utf-8").read().split("\n")

    def stelle(abschnitt):                            # (Zeile «## Ausgabe: …», Zeile «{isbn}:» oder None)
        k = next((i for i, z in enumerate(zeilen) if z.strip() == "## Ausgabe: " + abschnitt), None)
        if k is None:
            return None, None
        for i in range(k + 1, len(zeilen)):
            if zeilen[i].startswith("## "):
                break
            if zeilen[i].startswith("{isbn}:"):
                return k, i
        return k, None

    print(GRAU(" ISBN – Enter = bleibt · - = leeren · steht in ") + os.path.basename(pfad))
    geaendert = False
    for abschnitt, kurz in ISBN_AUSGABEN:
        k, i = stelle(abschnitt)
        if k is None:
            continue
        alt = zeilen[i].split(":", 1)[1].strip() if i is not None else ""
        e = frage(f"  {kurz:<14} [{alt or 'leer'}]: ").strip()
        if e.lower() == "q":
            return
        if not e or e == alt:
            continue
        z = "{isbn}:" + ("" if e == "-" else " " + e)
        if i is None:
            zeilen.insert(k + 1, z)
        else:
            zeilen[i] = z
        geaendert = True
    if geaendert:
        open(pfad, "w", encoding="utf-8").write("\n".join(zeilen))
        print(GRUEN("  ✓ gespeichert"))
    if bauen("isbn") == 0:
        try:
            for p in open(os.path.join(BASE, "_druckbilder", "isbn.txt"), encoding="utf-8").read().split():
                oeffnen(p)
        except OSError:
            pass


def pruef_stand():
    """Letzte Prüfung (bauen.py schreibt _druckbilder/pruefen.txt, ab 2.82.1): «ok», «fehler» oder "" =
    noch nie geprüft oder seither Buch, Variablen, Umschlag, Stichworte, Druckdatei, Geschichte oder Tabelle geändert."""
    p = os.path.join(BASE, "_druckbilder", "pruefen.txt")
    try:
        wert, zeit = (open(p, encoding="utf-8").read().split() or [""])[0], os.path.getmtime(p)
    except OSError:
        return ""
    muster = [m for _, m in MD.values()] + ["druck/*.md", "geschichten/*.md", "tabellen/*.csv"]
    if any(os.path.getmtime(f) > zeit for m in muster for f in glob.glob(os.path.join(BASE, m))):
        return ""
    return wert


def bp_marke():
    """«bp Buch prüfen» mit dem Stand pro Fassung (2.82.3): «✓» bzw. «N ✓  UC ✗». ✗ (rot) = Prüfung mit Fehler oder
    Coverrechner-Warnung der Fassung, ? = noch nicht geprüft. Ist die Prüfung veraltet, prüft das Menü kurz selbst."""
    if not pruef_stand():
        try:                                          # still prüfen (ca. 1 s, nur nach Änderungen)
            subprocess.run([sys.executable, os.path.join(MOTOR, "bauen.py"), "pruefen"], cwd=BASE, timeout=120,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass
    stand = pruef_stand()
    try:
        fassungen = open(os.path.join(BASE, "_druckbilder", "pruefen.txt"), encoding="utf-8").read().split()[1:] or ["normal"]
    except OSError:
        fassungen = ["normal"]
    alle = cover_faellig()
    warn = {f for _, _, _, _, g, f in alle if g != "eingefügt"}
    neu = {f for _, _, _, _, g, f in alle if g == "eingefügt"}       # 3.8: ● = Coverrechner-Text eingefügt, k übernimmt
    marke = lambda f: ROT("✗") if stand == "fehler" or f in warn else ("●" if f in neu else "✓" if stand == "ok" else "?")
    if len(fassungen) < 2:
        return "Buch prüfen " + marke(fassungen[0])
    return "Buch prüfen  " + "  ".join(("N " if f == "normal" else "UC ") + marke(f) for f in fassungen)


def motor_bereit():
    """Version des Motors in pureSATZ, wenn sie neuer ist als die im Buch (sonst leer, 2.84.1)."""
    try:
        v = lambda p: tuple(int(x) for x in open(os.path.join(p, "VERSION"), encoding="utf-8").read().split("."))
        neu = v(os.path.join(PURESATZ, "motor"))
        return ".".join(map(str, neu)) if LOKAL and neu > v(MOTOR) else ""
    except (OSError, ValueError):
        return ""


def alte_schreibweise():
    """Liste der Dateien, die umbenennen.py noch umstellen würde (leer = alles 3.0). Fehler: still leer."""
    try:
        import umbenennen
        return umbenennen.aenderungen(BASE)
    except Exception:
        return []


def umstellen_menue():
    """um (3.0.1): Buch auf die Schreibweise 3.0 umstellen – zeigen, fragen, sichern, schreiben."""
    import umbenennen
    liste = umbenennen.aenderungen(BASE)
    if not liste:
        return print(GRUEN("  ✓ Schon alles in der Schreibweise 3.0."))
    umbenennen.zeigen(BASE, liste)
    print(GRAU("  Das Buch sieht danach genau gleich aus. Sicherung in md-history/.")
          + "\n" + FETT("  Andere Computer zuerst mit ss auf 3.0 bringen") + GRAU(" (ein älterer Motor kennt die neuen Namen nicht)."))
    if frage(" Umstellen? [J/n]: ").lower() in ("n", "nein", "z", "q"):
        return print("  Nichts geändert.")
    print(GRUEN(f"  ✓ Umgestellt ({umbenennen.schreiben(BASE, liste)} Zeilen)") + GRAU("  → s bauen und ansehen"))


def zeige():
    bp = bp_marke()                                   # zuerst: prüft bei Bedarf still (Stand für die Zeile unten)
    print("\n" + kopf(rechts=f"Klang ({FETT('!')}) {'ein' if ton else 'aus'}"))
    motor_neu = motor_bereit()                         # neuerer Motor in pureSATZ daneben?
    if motor_neu:
        print(FETT(f" ⚠ Motor {motor_neu} bereit  → ") + "\033[1m" * FARBIG + "ul" + "\033[0m" * FARBIG
              + FETT(" übernehmen") + GRAU("  (↵)"))
    for k, d, n, b, g, _ in cover_faellig():
        if g == "eingefügt":                          # 3.8
            print(FETT(f" ● Coverrechner {k}: neuer Text eingefügt") + GRAU("  → k übernimmt ihn"))
        else:
            print(FETT(f" ⚠ Coverrechner {k}: {n} Seiten, eingetragen für {b}") + GRAU(f"  ({g}) → co"))   # co öffnet die Datei
    if pruef_stand() == "fehler":
        print(ROT(" ✗ Buch prüfen: Fehler gefunden") + GRAU("  → bp"))
    if alte_schreibweise():                            # 3.0.1: Buch noch in der Schreibweise vor 3.0?
        print(FETT(" ⚠ Alte Schreibweise (vor 3.0)") + GRAU("  → um"))
    status = status_zeile()                           # Stand auf einen Blick (Seiten, letzter Bau, Cover)
    if status:
        print(status)
    spalten = [("Schreiben", [("m", "MD öffnen …"), ("g", "Geschichten …"), ("t", "Tabellen …")]),
               ("Einstellen", [("ge", "Gestaltung …"), ("tr", "Trennstellen …"), ("st", "Stichworte …"),   # links der Buch-
                               ("is", "ISBN …")]),                                                          # ablauf, rechts was
               ("Bauen", [("s", ("schnell  (sync + Lese-PDF)" if os.path.isdir(os.path.join(BASE, ".git"))  # dazugehört
                                 else "schnell  (Lese-PDF)") + (" s1/2" if fassungen_zwei() else "")),
                          ("f", "Buchdruck (Druck + E-Book)" + (" f1/2" if fassungen_zwei() else "")),
                          ("k", "komplett (alles)")]
                + [("hb", "Hörbuch …")]),
               ("Prüfen", [("bp", bp), ("co", "Coverrechner prüfen"), ("db", "Druckbericht"), ("ds", "Doppelseiten (Teile rechts?)")]),
               ("Ansehen", [("p", "PDF öffnen …"), ("o", "Ordner öffnen …"),
                            ("sm", "Stand merken"), ("a", "änderungen (a|ä)"), ("zh", "Stand zurückholen …")]),
               ("Weitergeben", [("c", "check / gegenlesen …"), ("lp", "Leseprobe    ko Korrektur"),
                                ("np", "nur Lese-PDF ne nur E-Book")])]
    spalten_zeigen(spalten, "u update" + (" (ul lokal)" if LOKAL else "") + " · sy sync · ss neues Gerät (u+sy+s)"   # 4.5.22: u vorne
                   + " · cl aufräumen … · n neu · $ Terminal · : Befehle · h hilfe · hf finden",
                   fliessend=True)
    if os.path.exists(ALLE):
        print(SPERRE)


def spalten_zeigen(spalten, weiteres, fliessend=False):
    """Gruppen paarweise in zwei Spalten (Haupt- und Hörbuch-Menü gleich) und «── Weiteres ──» mit den übrigen Tasten."""
    taste = lambda k: FETT(k) + " " * (3 - len(k))                 # Taste gold, danach auf 3 Zeichen aufgefüllt
    zweite = lambda t: re.sub(r"(\s{1,})([a-zäöü]{2}) ", lambda m: m.group(1) + FETT(m.group(2)) + " ", t, count=1) \
        if re.search(r"\s[a-z]{2} [A-ZÄÖÜa-z]", t[12:]) else t   # «Leseprobe    ko Korrektur»: zweite Taste gold
    linie = lambda t, n=30: GRAU("── ") + t + " " + GRAU("─" * (n - len(t)))
    if fliessend:                                                     # Hauptmenü – jede Spalte rückt
        seite = [[], []]                                              # für sich nach oben, keine Leerzeilen
        for n, (t, z) in enumerate(spalten):
            seite[n % 2] += [("─", t)] + z
        for a, b in itertools.zip_longest(*seite):
            links = " " * 38 if not a else f" {linie(a[1])}   " if a[0] == "─" else f"  {taste(a[0])}{a[1]:<33}"
            rechts = "" if not b else linie(b[1], 29) if b[0] == "─" else f"{taste(b[0])}{zweite(b[1])}"
            print((links + rechts).rstrip())
        spalten = []
    for (t1, z1), (t2, z2) in zip(spalten[0::2], spalten[1::2]):     # Gruppen paarweise nebeneinander
        print(f" {linie(t1)}   {linie(t2, 29)}")                  # rechte Linie endet bei RAND
        n_ = max(len(z1), len(z2))                                     # 3.9.22: längere Spalte ganz zeigen
        for a, b in zip(z1 + [("", "")] * (n_ - len(z1)), z2 + [("", "")] * (n_ - len(z2))):
            if a[0] or b[0]:
                print((f"  {taste(a[0])}{a[1]:<33}" + (f"{taste(b[0])}{zweite(b[1])}" if b[0] else "")).rstrip())
    print(f" {GRAU('──')} Weiteres {GRAU('─' * (RAND - 13))}")       # wie die anderen Gruppen
    zeile, laenge = "", 2                                              # Tasten unter den anderen Tasten, umbrechen bei RAND
    for i, t in enumerate(weiteres.split(" · ")):
        teil = (FETT(t.split(" ", 1)[0]) + " " + t.split(" ", 1)[1]) if " " in t else t
        if i and laenge + 3 + len(t) > RAND:
            print("  " + zeile); zeile, laenge = teil, 2 + len(t)
        else:
            zeile, laenge = zeile + (" · " if i else "") + teil, laenge + (3 if i else 0) + len(t)
    print("  " + zeile)


def raster(zeilen):
    b = max(16, max(len(t) for _, t in zeilen) + 2)                     # Spalten so breit wie der längste Text
    for i in range(0, len(zeilen), 4 if b <= 16 else 3):
        print(("  " + "".join(FETT(k) + " " * (3 - len(k)) + f"{t:<{b}}" for k, t in zeilen[i:i + (4 if b <= 16 else 3)])).rstrip())


def befehle():
    """: Befehle zum Tippen – aus dem Spickzettel der Hilfe (hilfe.py); die Eingabe geht danach direkt ans Menü."""
    from hilfe import SPICKZETTEL
    liste = [(b[12:], t) for b, t in SPICKZETTEL if b.startswith("sh build.sh ") and b.split()[2] in BEFEHLE]
    liste.append(("leseprobe uc 18,20", "Leseprobe nur mit diesen Seiten, nur UC"))
    breit = max(len(b) for b, _ in liste) + 2
    rest = max(20, min(90, shutil.get_terminal_size((90, 24)).columns) - breit - 3)   # Zeile höchstens 90 Zeichen
    print("\n Befehle – hier tippen (ohne Menü: sh build.sh … davor)")
    for befehl, text in liste:
        print(f"  {befehl:<{breit}}{text if len(text) <= rest else text[:rest - 1] + '…'}")
    print(" Ganze Hilfe: h (hilfe.html im Browser)")
    e = frage(" Eingabe (Enter = zurück): ", merken=True)
    return "" if e.lower() in ("q", "z") else e     # q/z hier = zurück, nicht beenden


def terminal(ordner=BASE):
    """Neues Terminal im Buchordner (oder einem Unterordner) öffnen; das Menü wartet nicht."""
    if WIN:
        return subprocess.Popen(["cmd"], cwd=ordner, creationflags=subprocess.CREATE_NEW_CONSOLE)
    if MAC:
        app = "kitty" if os.path.isdir("/Applications/kitty.app") else "Terminal"
        return subprocess.Popen(["open", "-a", app, ordner])
    for t in ("kitty", "x-terminal-emulator", "gnome-terminal", "konsole", "xfce4-terminal", "xterm"):
        if shutil.which(t):
            return subprocess.Popen([t], cwd=ordner, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("  Kein Terminal gefunden – Rechtsklick in den Buchordner → «Im Terminal öffnen».")


def pfad_kopieren(ordner):
    """Pfad in die Zwischenablage (Linux: wl-copy, xclip oder xsel · Mac: pbcopy · Windows: clip) und anzeigen."""
    for cmd in ([["clip"]] if WIN else [["pbcopy"]] if MAC else
                [["wl-copy"], ["xclip", "-selection", "clipboard"], ["xsel", "-b", "-i"]]):
        if shutil.which(cmd[0]):
            subprocess.run(cmd, input=ordner.encode(), stderr=subprocess.DEVNULL)
            print(f"  Kopiert: {ordner}")
            return
    print(f"  {ordner}\n  (zum Kopieren markieren – für Strg+C fehlt xclip: sudo apt install xclip)")


def schreibtisch():
    """Schreibtisch-Ordner (Linux: xdg-user-dir, z. B. ~/Schreibtisch; Windows auch mit OneDrive)."""
    try:
        if WIN:
            return subprocess.run(["powershell", "-NoProfile", "-Command", "[Environment]::GetFolderPath('Desktop')"],
                                  capture_output=True, text=True).stdout.strip()
        if not MAC and shutil.which("xdg-user-dir"):
            return subprocess.run(["xdg-user-dir", "DESKTOP"], capture_output=True, text=True).stdout.strip()
    except OSError:
        pass
    return next((p for p in (os.path.join(os.path.expanduser("~"), d) for d in ("Desktop", "Schreibtisch"))
                 if os.path.isdir(p)), "")


def finde_hilfe(wort):
    """hf wort (hilfe finden): Abschnitte der Hilfe mit dem Wort (und verwandten: isbn → Strichcode, Barcode), Nummer öffnet dort."""
    import hilfe as Hf
    wort = wort or frage(" In der Hilfe suchen (z. B. isbn, farbe, hörbuch): ").strip()
    if not wort or wort.lower() in ("z", "q"):
        return
    tr = Hf.finden(BASE, wort)
    if tr is None:
        return print("  Noch keine Hilfe – einmal bauen (s), dann nochmals hf.")
    if not tr:
        return print(f"  Nichts gefunden zu «{wort}».")
    verwandt = [x for x in Hf.erweitern(wort)[1:]]
    print(f"\n {FETT('Hilfe')} · «{wort}»" + (GRAU(" (auch: " + ", ".join(verwandt) + ")") if verwandt else "")
          + f" · {len(tr)} Abschnitte")
    breit = max(20, shutil.get_terminal_size((80, 24)).columns - 40)
    for i, (g, t, z, n) in enumerate(tr[:20], 1):
        print(f"  {FETT(f'{i:>2}')}  {t[:32]:<33}" + GRAU(z[:breit] if z else ""))
    if len(tr) > 20:
        print(GRAU(f"  … und {len(tr) - 20} weitere – a zeigt alle in der Hilfe"))
    k = frage(" Nummer = dort öffnen · a = alle in der Hilfe · ↵ zurück: ").strip().lower()
    if k == "a":
        Hf.oeffne_suche(BASE, wort)
    elif k.isdigit() and 0 < int(k) <= len(tr):
        Hf.oeffne_suche(BASE, wort, tr[int(k) - 1][1])


def verknuepfung():
    """Zwei Starter mit Lotus: «Buch Menü» (dieses Menü) und «Buch Hilfe» (sh build.sh hilfe: neu bauen, im Browser öffnen).
    Linux .desktop (Startmenü), Windows .lnk, Mac .command."""
    name = os.path.basename(next(iter(glob.glob(os.path.join(BASE, "*-buch.md"))), "Buch-buch.md"))[:-8]
    orte = [BASE] + ([schreibtisch()] if frage(" Auch auf den Schreibtisch? [J/n]: ").lower() not in ("n", "nein")
                     else [])
    if not WIN and not MAC:                    # Linux: Startmenü statt Buchordner (dort startet .desktop nicht)
        orte[0] = os.path.join(os.path.expanduser("~"), ".local", "share", "applications")
    for titel, datei, wort, bild, term in (("Menü", "menu", "", "lotus", "true"),
                                           ("Hilfe", "build", " hilfe", "lotus-hilfe", "false")):
        png, ico = (os.path.join(MOTOR, "bilder", bild + e) for e in (".png", ".ico"))
        for ort in orte:
            if not ort or not os.path.isdir(ort):
                print("  Schreibtisch nicht gefunden – Starter nur im Buchordner bzw. Startmenü.")
                continue
            if WIN:
                p, q = os.path.join(ort, f"{name} {titel}.lnk"), lambda s: s.replace("'", "''")
                subprocess.run(["powershell", "-NoProfile", "-Command",
                                f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut('{q(p)}');"
                                f"$s.TargetPath='{q(os.path.join(BASE, datei + '.bat'))}';$s.Arguments='{wort.strip()}';"
                                f"$s.WorkingDirectory='{q(BASE)}';$s.IconLocation='{q(ico)}';$s.Save()"])
            else:
                p = os.path.join(ort, f"{name} {titel}.command" if MAC else
                                 f"puresatz-{name}{'' if titel == 'Menü' else '-hilfe'}.desktop")
                with open(p, "w", encoding="utf-8") as f:
                    f.write(f'#!/bin/sh\ncd "{BASE}" && exec sh {datei}.sh{wort}\n' if MAC else
                            f'[Desktop Entry]\nType=Application\nName={name} {titel}\nComment=pureSATZ-{titel} für {name}\n'
                            f'Exec=sh "{os.path.join(BASE, datei + ".sh")}"{wort}\nPath={BASE}\nIcon={png}\nTerminal={term}\n')
                os.chmod(p, 0o755)
                hilfe = (["osascript", "-l", "JavaScript", "-e", 'ObjC.import("AppKit");$.NSWorkspace.sharedWorkspace'
                          f'.setIconForFileOptions($.NSImage.alloc.initWithContentsOfFile({png!r}),{p!r},0)'] if MAC
                         else ["gio", "set", p, "metadata::trusted", "true"])
                if shutil.which(hilfe[0]):
                    subprocess.run(hilfe, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"  Starter: {p}")
    if not WIN and not MAC and len(orte) > 1:
        print("  Schreibtisch: beim ersten Mal Rechtsklick auf die Lotus-Icons → «Start erlauben».")


def main():
    global ton, gelaufen
    if sys.argv[1:2] == ["verknuepfung"]:
        return verknuepfung()
    einstellungen()
    naechste = ""
    while True:
        try:
            if naechste:                                  # Eingabe aus «: Befehle»
                e, naechste = naechste, ""
            elif gelaufen:                                # Meldungen stehen lassen, kein neues Menü
                gelaufen = False
                e = frage(" Eingabe (Enter = Menü): ", merken=True)
                if not e:
                    continue
            else:
                zeige()
                neu = motor_bereit()                      # 3.7: neuer Motor bereit → ↵ = ul (empfohlen)
                print(" Wahl oder Befehl (z. B. final · ↑ = letzte · ↵ = " + (f"ul neuer Motor {neu}):" if neu else "beenden):"))
                e = frage(" Eingabe: ", merken=True)
                if not e and neu:
                    e = "ul"
            w = e.lower()
            if w in ("", "z", "q"):                   # Hauptmenü: Enter / q = beenden? [j/N] – nur j schliesst
                if beenden_frage():
                    break
                continue
            seit = time.time()
            if w in ("co", "cv"):                           # Coverrechner: Stand zeigen (baut nichts), fällige Datei öffnen
                if bauen("co") == 0:
                    cover_menue(still=True)
            elif w == "hf" or w.startswith("hf "):          # hilfe finden: hf isbn
                finde_hilfe(e[2:].strip())
            elif w in ("s", "s1", "s2"):                    # zuerst abgleichen (Buch bei GitHub), dann bauen
                if os.path.isdir(os.path.join(BASE, ".git")) and skript("sync") != 0:
                    print(GRAU("  ⚠ sync nicht möglich – baue trotzdem"))
                nur = {"s1": ["normal"], "s2": ["uz"]}.get(w, [])      # s1 = nur normal, s2 = nur unzensiert
                k = "u" if w == "s2" else "n"
                if bauen("schnell", *nur) == 0 and k in pdfs():       # Lese-PDF gleich öffnen
                    oeffnen(pdfs()[k][1])
            elif w in ("f", "f1", "f2"):                    # 3.6.6 Buchdruck: Buchblock + Umschlag (CMYK) + E-Book, ohne Booklet
                bauen("buchdruck", *{"f1": ["normal"], "f2": ["uz"]}.get(w, []))
            elif w == "k":                                  # wie sh build.sh komplett: final + Leseprobe + Korrektur
                bauen("komplett")
            elif w == "db":                                 # Druckbericht des letzten Druck-Baus
                oeffnen(next(iter(sorted(glob.glob(os.path.join(BASE, "*", "00-Druckbericht.pdf")))), None))
            elif w == "ds":                                 # 3.7: Doppelseiten-Übersicht des Buchblocks (nur auf Wunsch)
                doppelseiten_zeigen()
            elif w == "um":                                 # 3.0.1: auf die Schreibweise 3.0 umstellen
                umstellen_menue()
            elif w in ("ge", "in"):                     # Gestaltung (in = alte Taste)
                initialen_menue()
            elif w == "is":
                isbn_menue()
            elif w == "st":
                stichworte_menue()
            elif w == "tr":                                 # Trennstellen
                trennstellen_menue()
            elif w in ("lp", "ko", "np", "ne"):
                bauen({"lp": "leseprobe", "ko": "korrektur", "np": "nur-pdf", "ne": "nur-ebook"}[w])
            elif w == "sm":
                name = frage(" Name des Stands: ")
                bauen("stand", *([name] if name else []))
            elif w in ("cl", "au"):                         # aufräumen (wie sh cleanup.sh)
                lauf([sys.executable, os.path.join(MOTOR, "aufraeumen.py")], titel="aufräumen")
            elif w == "w":                                  # alte Taste: Leseprobe + Korrektur (steckt in k)
                if bauen("leseprobe") == 0:
                    bauen("korrektur")
            elif w == "m":
                md = {k: (t, next((p for p in sorted(glob.glob(os.path.join(BASE, m)))
                                      if not p.endswith("stichworte-vorschlag.txt")), None)) for k, (t, m) in MD.items()}
                if os.path.isdir(os.path.join(BASE, "geschichten")):
                    md["g"] = ("Geschichten …", "g")
                md["t"] = ("Tabellen …", "t")
                if druck_dateien():
                    md["d"] = ("Druck …", "d")                # Druckdatei(en) der Ausgaben
                k = untermenue("MD öffnen …", {k: v for k, v in md.items() if v[1]})
                if k == "g":
                    geschichte_oeffnen()
                elif k == "t":
                    tabellen_menue()
                elif k == "d":
                    druck_oeffnen()
                elif k:
                    oeffnen(md[k][1])
            elif w == "zh":
                zurueckholen_menue()
            elif w == "p":
                liste = pdfs()
                if not liste:
                    print("  Noch kein PDF – zuerst bauen (s).")
                elif len(liste) == 1:
                    oeffnen(next(iter(liste.values()))[1])
                else:
                    k = untermenue("PDF …", liste)
                    if k:
                        oeffnen(liste[k][1])
            elif w == "o":
                ordner = {k: (t, os.path.join(BASE, d)) for k, t, d in (("b", "Buchordner", ""), ("n", "normal", "ausgabe-normal"),
                          ("u", "unzensiert", "ausgabe-unzensiert"), ("d", "druck", "druck"), ("g", "geschichten", "geschichten"),
                          ("t", "tabellen", "tabellen"), ("a", "audio (Hörbuch)", "audio"),
                          ("p", "Pfad Buchordner kopieren", ""))}
                k = untermenue("Ordner …", {k: v for k, v in ordner.items() if os.path.isdir(v[1])}, zusatz="tp")
                k = "bp" if k == "p" else k               # p allein = Pfad des Buchordners
                if k:                                     # b = öffnen · bt = Terminal · bp = Pfad kopieren
                    {"t": terminal, "p": pfad_kopieren}.get(k[1:], oeffnen)(ordner[k[0]][1])
            elif w == "g":
                k = untermenue("Geschichten …", {"e": ("schreiben …", 0), "n": ("neue Geschichte", 0),
                                                 "b": ("fehlende ins Buch", 0),
                                                 "a": ("alle zurückholen" if os.path.exists(ALLE) else "alle in 1 Datei", 0),
                                                 "s": ("Sammel-PDF", 0), "ü": ("Übersicht", 0)})
                if k and k != "a" and os.path.exists(ALLE):
                    print(SPERRE)
                elif k == "a":
                    alle_in_einer_datei()
                elif k == "b":
                    einordnen()
                elif k == "e":
                    geschichte_oeffnen()
                elif k == "n":
                    titel = frage(" Titel: ")
                    vorher = {p for _, p in kuerzel().values()}
                    if titel and skript("neu", titel) == 0:
                        for kz, (n, p) in kuerzel().items():
                            if p not in vorher:
                                print(f"  Kürzel {kz}: {n}  → ins Buch: g → b")
                                oeffnen(p)
                elif k == "ü":
                    if skript("neu") == 0:
                        oeffnen(os.path.join(BASE, "geschichten-uebersicht.html"))
                elif k == "s":
                    bauen("geschichten")
            elif w == "c":
                k = untermenue("check / gegenlesen …", {"n": ("Liste neu", 0), "c": ("check-PDF …", 0), "t": ("Textdatei", 0)})
                if k == "n":
                    bauen("personen")
                elif k == "t":
                    oeffnen(os.path.join(BASE, "personen-seiten.txt"))
                elif k == "c":
                    name, seit = frage(" Name: "), time.time()
                    if name and bauen("personen", name) == 0:
                        for p in glob.glob(os.path.join(BASE, "ausgabe-*", f"check_{name}_*.pdf")):
                            if os.path.getmtime(p) >= seit - 1:
                                oeffnen(p)
            elif w == "bp":                                 # Buch prüfen: Variablen, Druckdateien, Befehle, Fotos …
                bauen("pruefen")
                if any(x[4] != "eingefügt" for x in cover_faellig()):   # 3.8: unstimmige Druckdatei gleich öffnen
                    cover_menue(still=True)
                elif druck_dateien() and frage(" Druckdateien öffnen? [j/N]: ").lower() in ("j", "ja", "y"):
                    druck_oeffnen()
            elif w in ("a", "ä"):
                seit = time.time()
                if bauen("aenderungen") == 0:
                    neu = [p for p in glob.glob(os.path.join(BASE, "ausgabe-*", "*_Aenderungen.pdf"))
                           if os.path.getmtime(p) >= seit - 1]
                    for p in neu:
                        oeffnen(p)
            elif w == "hb":
                hoerbuch_menue()
            elif w == "sy":
                skript("sync")
            elif w == "ss":                                 # Supersync – Motor holen, Buch abgleichen, schnell bauen
                vorher = open(os.path.join(MOTOR, "VERSION"), encoding="utf-8").read().strip()
                for name, schritt in (("Motor", lambda: skript("update", "ja")), ("Sync", lambda: skript("sync") if os.path.isdir(os.path.join(BASE, ".git")) else 0),   # ohne GitHub: überspringen
                                      ("Bauen", lambda: bauen("schnell"))):
                    if schritt() != 0:
                        print(ROT(f"  ✗ {name} – Supersync abgebrochen"))
                        break
                else:
                    print(GRUEN("  ✓ Supersync fertig"))
                if open(os.path.join(MOTOR, "VERSION"), encoding="utf-8").read().strip() != vorher:
                    einstellungen(speichern=True)                       # neuer Motor: Menü neu laden
                    if WIN:
                        sys.exit(neues_menue())
                    os.execv(sys.executable, [sys.executable, os.path.abspath(__file__)])
            elif w in ("u", "ul"):
                if skript("update", *(["lokal"] if w == "ul" else [])) == 0:
                    einstellungen(speichern=True)
                    if WIN:                                                  # neues Menü laden
                        sys.exit(neues_menue())
                    os.execv(sys.executable, [sys.executable, os.path.abspath(__file__)])
            elif w == "!":
                ton = not ton
                print(f"  Klang {'ein' if ton else 'aus'}")
                klang()                                   # Probe beim Einschalten
            elif w == "t":
                tabellen_menue()
            elif w == "$":
                terminal()
            elif w == ":":
                naechste = befehle()
            elif w == "n":
                neu = {"b": ("neues Buch", 0), "h": ("Hallo-Buch", 0), "e": ("einrichten", 0),
                       "m": ("Motor-Selbsttest", 0)} if LOKAL else {}
                k = untermenue("neu …", {**neu, "v": ("Verknüpfung", 0)})
                if k == "v":
                    verknuepfung()
                elif k:
                    neu_in = plattform.buecher(PURESATZ)
                    vorher = set(os.listdir(neu_in))
                    {"b": lambda: skript(os.path.join("setup", "setup"), ordner=PURESATZ),
                     "h": lambda: skript("hallo", ordner=PURESATZ),
                     "m": lambda: lauf([sys.executable, os.path.join("test", "selbsttest.py")], PURESATZ,
                                       dict(os.environ, SELBSTTEST_OHNE_VENV="1")),
                     "e": lambda: skript("START-Windows" if WIN else "START-Linux", ordner=PURESATZ,
                                         mac="START-Mac-imTerminal.sh")}[k]()
                    for d in sorted(set(os.listdir(neu_in)) - vorher):
                        print(f"  Neues Buch: {os.path.relpath(os.path.join(neu_in, d), BASE)} – dort sh menu.sh")
            elif w in ("h", "?"):
                bauen("hilfe")
            elif w.split()[0] in ("xdg-open", "open", "start"):   # wie im Terminal: Datei öffnen, ohne zu warten
                for teil in shlex.split(e, posix=not WIN)[1:]:
                    oeffnen(os.path.join(BASE, os.path.expanduser(teil.strip('"'))))
            elif w.split()[0] in BEFEHLE:          # ganzer Befehl: final · leseprobe uz 18,20 · personen Eltern
                bauen(*e.split())
            else:
                print(" " + ROT(f"✗ Unbekannt: {e}") + GRAU(" – : = Befehle · h = Hilfe"))
            neu = {k: p for k, (_, p) in pdfs().items() if os.path.getmtime(p) >= seit - 1} if gelaufen else {}
            for p in ([neu[k] for k in ("n", "u") if k in neu] if len(neu) > 2 else neu.values()):
                oeffnen(p)                                # neu gebaute Lese-PDFs gleich öffnen
            einstellungen(speichern=True)
        except Beenden:
            break
        except KeyboardInterrupt:                     # Strg+C bei einer Frage: beenden? [j/N]
            print()
            if beenden_frage():
                break
    einstellungen(speichern=True)


if __name__ == "__main__":
    if FARBIG:
        sys.stdout.write("\033]12;#d7af5f\007")         # Cursor gold (Terminator, GNOME, xterm; sonst ohne Wirkung)
    try:
        main()
    except KeyboardInterrupt:
        print()
    except Exception:                                   # 4.5.22 (F1): Absturz → fehler.log im Buch, Windows-Fenster bleibt offen
        import traceback
        text = traceback.format_exc()
        sys.stderr.write(text)
        log = os.path.join(BASE, "fehler.log")
        try:
            version = open(os.path.join(MOTOR, "VERSION"), encoding="utf-8").read().strip()
        except OSError:
            version = "?"
        try:
            alt = open(log, encoding="utf-8").read().split("\n=== ") if os.path.exists(log) else []
            neu = f"=== {time.strftime('%Y-%m-%d %H:%M:%S')} · pureSATZ {version} · {sys.platform} · Python {sys.version.split()[0]}\n{text}"
            with open(log, "w", encoding="utf-8") as f:
                f.write("\n=== ".join([neu] + [a.removeprefix("=== ") for a in alt if a.strip()][:19]))   # neueste oben, höchstens 20
            print(f"\n✗ pureSATZ ist abgestürzt – Meldung gespeichert in {log}")
        except OSError:
            print("\n✗ pureSATZ ist abgestürzt (fehler.log liess sich nicht schreiben)")
        if WIN:
            try:
                input("  ↵ = Fenster schliessen ")
            except (EOFError, KeyboardInterrupt):
                pass
        sys.exit(1)
    finally:
        if FARBIG:
            sys.stdout.write("\033]112\007")            # Cursorfarbe zurück
