#!/usr/bin/env python3
"""
hoerbuch.py – Hörbuch mit einer Azure-Stimme (pureSATZ ab 2.68, vertonen ab 2.69.8, Linux, Mac, Windows ab 3.9).
Im Menü: hb. Im Ordner audio/ des Buchs:  sh hb.sh <befehl>  (Windows: hb.bat <befehl>; ohne Befehl: diese Übersicht)
"""
KURZ = """Hörbuch – Befehle im Ordner audio/ (sh hb.sh …):

  Alles in einem
    sh hb.sh komplett                 texte → vertonen → abhören → paket → hoerprobe (tempo=-5% geht auch)
    sh hb.sh verkauf                  Monsterjob (3.9.14): S0 → vertonen + abhören → Pakete → Hörprobe → Bilder → hochladen
  Version (3.9.14)
    sh hb.sh umfang                   Probe ↔ Buch: Probe = nur die Kapitel der Leseprobe (vertonen, abhören, Hörprobe)
  Probieren
    sh hb.sh probe                    probe.txt mit der eingestellten Stimme
    sh hb.sh probe 2 -10%             Stimme 2, Tempo −10 %      (l = Stimmen-Liste, alle = alle Stimmen)
    sh hb.sh probe probe-namen.txt    anderer Probetext (eigene Datei im Ordner audio/)
    sh hb.sh woerter                  «## KLINGEN FALSCH» aus aussprache-<stimme>.txt anhören
    sh hb.sh fremd                    Fremdwörter suchen → Prüfseite fremdwoerter.html (Entscheide kopieren)
    sh hb.sh fremd server             dasselbe mit Speichern und ▶ hören (Menü hb → hu)
    sh hb.sh fremd server vor         Vorhören: schnell durchhören, 1/2 = Satz schlecht (Menü hb → 3)
  Hörbuch
    sh hb.sh texte                    Texte aus der Buch-MD → txt-md/ (zeigt, welche sich geändert haben)
    sh hb.sh vertonen                 MP3 für alles, was fehlt oder geändert ist
    sh hb.sh vertonen tempo=-5%       dasselbe mit anderem Tempo (eigener Ordner …-t-5-k…)
    sh hb.sh liste                    Kapitel mit Kürzel
    sh hb.sh 0201,0304                diese Kapitel neu vertonen (04 = ganzer Teil 4, stimme=2, tempo=-5%)
  Prüfen
    sh hb.sh abhoeren                 Whisper hört ab, was neu ist → hoerpruefung.md + Prüfseite (hb → hk, dann u)
    sh hb.sh abhoeren 0201            diese Kapitel neu abhören   ·   abhoeren bericht = nur die Liste neu
    sh hb.sh abhoeren folgen          wartet auf vertonen, hört jedes fertige Kapitel gleich ab (Menü hb → vp)
  Weitergeben (→ audio/verkauf/)
    sh hb.sh paket                    ZIP wie eine LP: Kapitel-MP3s mit Cover, Playlist – je PAKET_KBIT eins (vbr = Standard, 192 = HiFi)
    sh hb.sh hoerprobe                Ansage + erste Minuten eines Kapitels (HOERPROBE in audio.conf)
    sh hb.sh hoerprobe 0201 2         Kapitel 02.01, 2 Minuten
    sh hb.sh hoerprobe vergleich      dieselbe Stelle als 96, 128 und 192 kbit – zum Entscheiden
    sh hb.sh leseprobe                Hörprobe = genau die Leseprobe (Seiten aus {leseprobe}): MP3 + M4B mit Kapiteln
  Sonst
    sh hb.sh schluessel               Azure-Schlüssel eingeben (→ ~/.config/pureSATZ/azure.conf), F0 oder S0
    sh hb.sh stufe                    Azure umschalten: F0 gratis ↔ S0 bezahlt (AZURE_STUFE in audio.conf)
    sh hb.sh pruefen                  Azure-Paket, Schlüssel, ffmpeg prüfen
  Anhören und nachsehen (Mac: afplay · Linux: mpv · Windows: hb.bat statt sh hb.sh, Datei doppelklicken)
    afplay probe-ollie-t-8.mp3                    (Mac · Linux: mpv … · Name steht nach jedem Lauf da)
    afplay mp3-md-azure-ollie-t-8-k128/02.01*     ein Kapitel
    tail -30 mp3-md-azure-ollie-t-8-k128/einstellungen.txt   letzter Lauf
Mehr: Hilfe «Hörbuch: Befehle zum Kopieren» (sh menu.sh → hb → h)"""
import glob
import os
import re
import shutil
import subprocess
import sys
try:                                                         # 4.5.11: Windows – Befehle in Meldungen für Windows
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import plattform as _pl  # noqa: E402
    _pl.windows_befehle()                                    # Linux/Mac: tut nichts
except ImportError:
    pass

DIR = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.dirname(DIR)
BASE = os.path.dirname(MOTOR)
DATEN = os.path.join(BASE, "audio")
sys.path.insert(0, MOTOR)
sys.path.insert(0, DIR)
if sys.platform == "darwin":                                   # Mac: Homebrew, sonst MacPorts – auch ohne Shell-Einstellung
    os.environ["PATH"] = os.pathsep.join([d for d in ("/opt/homebrew/bin", "/usr/local/bin", "/opt/local/bin")
                                          if os.path.isdir(d) and d not in os.environ.get("PATH", "").split(os.pathsep)]
                                         + [os.environ.get("PATH", "")])
os.environ.setdefault("PYTHONUTF8", "1")                    # Windows: Umlaute zwischen den Skripten (Ausgabe, Dateien)
KONF = os.path.join(os.path.expanduser("~"), ".config", "pureSATZ", "azure.conf")   # Azure-Schlüssel, alle Systeme
SCHLUESSEL = ("AZURE_SPEECH_KEY", "AZURE_SPEECH_KEY_S0", "AZURE_SPEECH_REGION")


def install(*prog):
    """Installationsbefehl je System (Hinweise in pruefen)."""
    if sys.platform == "darwin":
        import plattform                                    # 3.9.11: fest pro Computer oder MacPorts zuerst
        macports = plattform.mac_pakete() == "port"
        return ("sudo port install " if macports else "brew install ") + " ".join(prog)
    if os.name == "nt":
        ids = {"ffmpeg": "Gyan.FFmpeg", "mpv": "shinchiro.mpv", "espeak-ng": "eSpeak-NG.eSpeak-NG"}
        return "  ·  ".join("winget install " + ids.get(p, p) for p in prog)
    return "sudo apt install " + " ".join(prog)


def oeffnen(pfad, abspielen=False):
    """Datei öffnen wie mit Doppelklick; Ton mit mpv, falls da (abspielen=True)."""
    if abspielen and shutil.which("mpv"):
        cmd = ["mpv", "--force-window=yes", pfad]
    elif os.name == "nt":
        os.startfile(pfad); return
    elif sys.platform == "darwin":
        cmd = ["open", pfad]
    elif shutil.which("xdg-open"):
        cmd = ["xdg-open", pfad]
    else:
        return
    subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def anlegen():
    """audio/ mit audio.conf und Aussprache-Muster anlegen; Bestehendes bleibt."""
    os.makedirs(DATEN, exist_ok=True)
    for f in os.listdir(os.path.join(DIR, "vorlage")):
        ziel = os.path.join(DATEN, f)
        if not os.path.exists(ziel):
            shutil.copy(os.path.join(DIR, "vorlage", f), ziel)
            print(f"  neu: audio/{f}")


def buch():
    """(Buch-MD, Variablen) – <name>-buch.md und <name>-variablen.md im Buchordner."""
    import manuskript as M
    md = next(iter(sorted(glob.glob(os.path.join(BASE, "*-buch.md")))), None)
    if not md:
        sys.exit("Keine Buch-MD (…-buch.md) im Buchordner gefunden.")
    vd = md[:-len("-buch.md")] + "-variablen.md"
    var = M.lies_variablen(vd)[0] if os.path.exists(vd) else {}
    var.update({k: v for k, v in M.lies(md)[0].items() if k not in var})
    for k, v in list(var.items()):                          # wie der Bau: {untertitel} = {untertitel-normal}
        if k.endswith("-normal") and not var.get(k[:-7]):
            var[k[:-7]] = v
    return md, var


def umgebung(var):
    """Angaben fürs Vorlesen: Titel, Autor, Cover (Umschlag vorne, falls gebaut)."""
    cover = sorted(glob.glob(os.path.join(BASE, "ausgabe-normal", "*_Vorderseite.jpg")), key=os.path.getmtime)
    return dict(os.environ, AUDIO_DIR=DATEN, HB_TITEL=var.get("titel", ""), HB_AUTOR=var.get("autor", ""),
                HB_JAHR=var.get("jahr", ""), HB_COVER=cover[-1] if cover else "")


def hoer_md(md, var):
    """Text fürs Hörbuch mit demselben Leser wie PDF und E-Book (manuskript.zeilen): normale Fassung, Variablen
    eingesetzt, Fassung vorne/hinten aufgelöst; Bereiche als gewöhnliche Zeilen. md2txt.py teilt ihn in Kapitel."""
    import manuskript as M
    a = M.Ausgabe(var, "normal", "hoerbuch")
    out = []
    for z in M.zeilen(md, a):
        if not isinstance(z, tuple):
            if getattr(z, "nr", 0) == -1:                       # Bereichsende: im Hörbuch keine Leerzeile
                continue
            b = M.befehl(z) if z.startswith("@") else None
            out.append(("## " if b and b.name in M.TITELEI else "") + str(z))   # Titelei wieder als Überschrift
        elif z[0] == "PICTURE":                                 # md2txt liest «Bild: Titel. text»
            out += ["#### @PICTURE " + (z[1] or "")] + [str(x) for x in z[2]]
        elif z[0] == "BLOCK":
            out += ([z[1], ""] if z[1] else []) + [str(x) for x in z[2]]
        elif z[0] not in ("NOTE", "CODE"):                      # DRAFT, KEEP-TOGETHER, TIMELINE, DECORATE-REST
            out += [str(x) for x in z[2]]
    return re.sub(r"<br\s*/?>", "\n", "\n".join(out)) + "\n"   # Zeilenumbruch (\\ am Zeilenende) = eigene Zeile, Pause


def texte():
    """Buch-MD (Geschichten eingesetzt, normale Fassung) → audio/txt-md/, dazu die Ansage als 00.00.00.
    Nur geänderte Texte werden ersetzt – so erkennt «vertonen» sie am Datum (Text neuer als MP3)."""
    import filecmp
    import tempfile
    import md2txt
    md, var = buch()
    tmp = os.path.join(DATEN, "_buch-hoerbuch.md")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(hoer_md(md, var))
    ziel = os.path.join(DATEN, "txt-md")
    os.makedirs(ziel, exist_ok=True)
    neu = tempfile.mkdtemp(prefix="_txt-neu-", dir=DATEN)    # zuerst hierhin, dann vergleichen
    try:
        platz = ";".join(f"{k}={v}" for k, v in var.items() if v and ";" not in v and "\\" not in v)
        rc, meldung = md2txt.umwandeln(tmp, neu, platzhalter=platz)     # Kapitel-Texte (früher md2txt.sh)
        print("".join(z + "\n" for z in meldung if not z.startswith("Fertig:")), end="")
        if rc:
            return rc
        for schl, datei in (("AZURE_ANSAGE", "00.00.00_Ansage.txt"), ("AZURE_ABSPANN", "99.00.00_Abspann.txt")):
            ansage = konf().get(schl, "")                  # Ansage am Anfang, Abspann am Schluss (leer = keiner)
            for k, v in var.items():
                ansage = ansage.replace("{%s}" % k, v)
            if ansage.strip():
                with open(os.path.join(neu, datei), "w", encoding="utf-8") as f:
                    f.write(ansage.strip() + "\n")
        alt = {os.path.basename(x) for x in glob.glob(os.path.join(ziel, "*.txt"))}
        frisch = sorted(os.path.basename(x) for x in glob.glob(os.path.join(neu, "*.txt")))
        anders = [n for n in frisch if n not in alt or not filecmp.cmp(os.path.join(neu, n), os.path.join(ziel, n), shallow=False)]
        weg = sorted(alt - set(frisch))
        for n in anders:
            shutil.copy(os.path.join(neu, n), os.path.join(ziel, n))
        for n in weg:
            os.remove(os.path.join(ziel, n))
    finally:
        shutil.rmtree(neu, ignore_errors=True)
    if not alt:
        print(f"Texte: {len(frisch)} Kapitel in txt-md/")
    elif not anders and not weg:
        print("Keine Änderung – alle Texte wie vorher.")
    if alt and anders:
        print(f"Geändert: {len(anders)} Kapitel")
        for n in anders[:15]:
            print("  " + n)
        if len(anders) > 15:
            print(f"  … und {len(anders) - 15} weitere")
    if weg:
        print("Entfernt (Kapitel umbenannt oder gelöscht): " + ", ".join(weg))
    if anders:
        print("Vertonen:  sh hb.sh vertonen   (Menü: hb → vf)")
    return 0


def konf():
    import re
    conf = {}
    for z in open(os.path.join(DATEN, "audio.conf"), encoding="utf-8"):
        m = re.match(r'^([A-Z0-9_]+)="([^"]*)"', z.strip())
        if m:
            conf[m.group(1)] = m.group(2)
    return conf


def schluessel_testen(k, reg):
    """4.5.16 (V2): Schlüssel bei Azure prüfen (Token holen – vertont nichts, kostet keine Zeichen). True/False/None (offline)."""
    import urllib.error
    import urllib.request
    q = urllib.request.Request(f"https://{reg}.api.cognitive.microsoft.com/sts/v1.0/issueToken", data=b"",
                               headers={"Ocp-Apim-Subscription-Key": k})
    try:
        return urllib.request.urlopen(q, timeout=10).status == 200
    except urllib.error.HTTPError as e:
        return False if e.code in (401, 403) else None
    except OSError:
        return None


def schluessel(stufe_wahl=None):
    """Azure-Schlüssel und Region abfragen und in ~/.config/pureSATZ/azure.conf eintragen (gilt auf allen Systemen)."""
    import getpass
    welcher = {"F0": "1", "S0": "2"}.get(stufe_wahl, "")
    if not welcher:
        print("Welcher Schlüssel?  1 = F0 gratis (zum Testen)  ·  2 = S0 bezahlt (für den Verkauf)")
        try:
            welcher = input("  Stufe [Enter = 1]: ").strip()
        except EOFError:
            welcher = ""
    name = "AZURE_SPEECH_KEY_S0" if welcher in ("2", "s0", "S0") else "AZURE_SPEECH_KEY"
    alt, reg = os.environ.get(name, ""), os.environ.get("AZURE_SPEECH_REGION", "switzerlandnorth")
    print(("S0-" if name.endswith("S0") else "F0-") + "Schlüssel " + (f"(jetzt …{alt[-4:]})" if alt else "(noch keiner)") +
          " – portal.azure.com → Speech-Ressource → «Schlüssel und Endpunkt» → Schlüssel 1")
    try:
        k = getpass.getpass("  Schlüssel einfügen (Rechtsklick → Einfügen – es erscheint nichts) [Enter = behalten]: ").strip() or alt
    except EOFError:
        print(); return False
    if k and (len(k) < 32 or not k.isalnum()):                # z. B. falscher Text aus der Zwischenablage
        print("\033[1;31m✗ Das ist kein Azure-Schlüssel\033[0m (nur Buchstaben und Ziffern, mind. 32) – nichts geändert.")
        return False
    if k and k != alt and len(k) not in (32, 84):            # 4.5.16 (V4): Azure-Schlüssel haben 84 (ältere 32) Zeichen
        print(f"\033[1;31m✗ {len(k)} Zeichen\033[0m – ein Azure-Schlüssel hat 84 (ältere 32). Mehrfach eingefügt? "
              "Nochmals, nur einmal einfügen – nichts geändert.")
        return False
    if not k:
        print("Kein Schlüssel – nichts geändert."); return False
    try:
        reg = input(f"  Region [Enter = {reg}]: ").strip() or reg
    except EOFError:
        pass
    os.makedirs(os.path.dirname(KONF), exist_ok=True)
    zeilen = open(KONF, encoding="utf-8").read().splitlines() if os.path.exists(KONF) else \
        ["# Azure-Schlüssel für das pureSATZ-Hörbuch (hb → az). Nie ins Buch oder zu GitHub geben."]
    zeilen = [z for z in zeilen if not z.strip().startswith((f"{name}=", "AZURE_SPEECH_REGION="))]
    zeilen += [f"{name}={k}", f"AZURE_SPEECH_REGION={reg}"]
    with open(KONF, "w", encoding="utf-8") as f:
        f.write("\n".join(zeilen) + "\n")
    if os.name != "nt":
        os.chmod(KONF, 0o600)                                # nur für dich lesbar
    os.environ[name], os.environ["AZURE_SPEECH_REGION"] = k, reg
    print(f"OK  {name} …{k[-4:]} ({len(k)} Zeichen) · Region {reg} in ~/.config/pureSATZ/azure.conf. Gilt ab sofort, auf diesem Gerät.")
    t = schluessel_testen(k, reg)                            # 4.5.16 (V2)
    print("\033[1;32m✓ Azure nimmt den Schlüssel an\033[0m (Region passt)" if t else
          f"\033[1;31m✗ Azure lehnt ab\033[0m – Schlüssel ganz und nur einmal eingefügt? Region im Portal = {reg}? Nochmals: hb → m → az"
          if t is False else "–  Schlüssel nicht geprüft (keine Verbindung zu Azure)")
    print("    Nie in eine Datei im Buch oder zu GitHub geben.")
    return True


def pruefen():
    ok = True
    try:
        import azure.cognitiveservices.speech  # noqa: F401
        print("OK  Azure-Paket")
    except ImportError:
        ok = False
        print("Fehlt: Azure-Paket.")
        try:
            antwort = input("  Jetzt installieren? [J/n]: ").strip().lower()
        except EOFError:
            antwort = "n"
        if antwort not in ("n", "nein"):
            ok = subprocess.run([sys.executable, "-m", "pip", "install", "azure-cognitiveservices-speech"]).returncode == 0
    for prog in ("ffmpeg",) if os.name == "nt" else ("ffmpeg", "mpv"):   # 4.5.15: Windows spielt mit dem Standard-Player
        if shutil.which(prog):
            print(f"OK  {prog}")
        else:
            ok = ok and prog == "mpv"                       # mpv nur zum Anhören
            print(f"Fehlt: {prog}" + (" (nur zum Anhören – sonst öffnet sich der Standard-Player)" if prog == "mpv" else "")
                  + f" – installieren mit:  {install(prog)}")
    try:                                                    # Wörterbücher nur für Fremdwörter (hb → hu), kein Muss
        sys.path.insert(0, DIR)
        import fremd
        fehlt = [n for n, namen in (("de", fremd.DEUTSCH),) + tuple((l, v[0]) for l, v in fremd.SPRACHEN.items())
                 if not fremd.woerterbuch(namen)]
        if os.name == "nt" and (not fremd.pruefer() or fehlt) and sys.stdin.isatty() and \
                input("Wörterbücher für Fremdwörter (LibreOffice, ca. 15 MB) und spylls jetzt laden? [J/n]: ").strip().lower() not in ("n", "nein"):
            if not fremd.pruefer():                         # 4.5.14 (H1/H2): Windows ohne hunspell → spylls
                subprocess.run([sys.executable, "-m", "pip", "install", "spylls"])
            fremd.woerterbuecher_laden()
            fehlt = [n for n, namen in (("de", fremd.DEUTSCH),) + tuple((l, v[0]) for l, v in fremd.SPRACHEN.items())
                     if not fremd.woerterbuch(namen)]
        if not fremd.pruefer() or fehlt:
            print("Fehlt (nur für Fremdwörter hb → hu): " + ("hunspell" if not fremd.pruefer() else
                  "Wörterbuch " + ", ".join(fehlt)) + "\n  installieren mit:  " + fremd.INSTALL)
        else:
            print("OK  Wörterbücher de, fr, es, it, en (Fremdwörter)")
    except Exception:
        pass
    try:                                                    # 3.9.9: Whisper nur fürs Abhören (hb → hk), kein Muss
        import abhoeren
        wz = abhoeren.werkzeug()
        if wz:
            print(f"OK  Whisper ({wz}) fürs Abhören")
        else:
            befehl = abhoeren.install_hinweis()
            print(f"Fehlt (nur fürs Abhören hb → hk): Whisper – installieren mit:  {befehl}")
            if sys.stdin.isatty() and input("  Jetzt installieren? [J/n]: ").strip().lower() not in ("n", "nein"):
                subprocess.run(befehl.split() if befehl.startswith(("brew", "sudo port")) else
                               [sys.executable, "-m", "pip", "install", "faster-whisper"])
    except (Exception, EOFError):
        pass
    try:                                                    # 4.4.4 (V1): espeak-ng = IPA-Vorschläge in der Hörprüfung, kein Muss
        import fremd
        if fremd.espeak():
            print("OK  espeak-ng (IPA-Vorschläge)")
        else:
            befehl = install("espeak-ng")
            print(f"Fehlt (nur für IPA-Vorschläge in der Hörprüfung): espeak-ng – installieren mit:  {befehl}")
            if sys.stdin.isatty() and input("  Jetzt installieren? [J/n]: ").strip().lower() not in ("n", "nein"):
                subprocess.run(befehl.split())
    except (Exception, EOFError):
        pass
    if sys.platform == "darwin":                            # 3.9.11: welche Paketverwaltung gilt
        import plattform
        fest = os.path.exists(plattform.MAC_KONF) and "MAC_PAKETE" in open(plattform.MAC_KONF, encoding="utf-8").read()
        print(f"OK  Mac-Pakete: {'MacPorts' if plattform.mac_pakete() == 'port' else 'Homebrew'}"
              + (" (fest)" if fest else f" (automatisch – fest: MAC_PAKETE=\"port\" oder \"brew\" in {plattform.MAC_KONF})"))
    st = stufe_jetzt()
    for name, s in (("AZURE_SPEECH_KEY", "F0"), ("AZURE_SPEECH_KEY_S0", "S0")):
        aktiv = "  ← eingestellt" if s == st else ""
        if os.environ.get(name):
            print(f"OK  {s}-Schlüssel …{os.environ[name][-4:]}, {len(os.environ[name])} Zeichen "   # 4.5.16 (V3): Länge (84 oder 32)
                  f"(Region {os.environ.get('AZURE_SPEECH_REGION', 'switzerlandnorth')}){aktiv}")
        else:
            print(f"{'Fehlt' if aktiv else '–  '}: {s}-Schlüssel ({name}){aktiv}")
    if not os.environ.get("AZURE_SPEECH_KEY_S0" if st == "S0" else "AZURE_SPEECH_KEY"):
        ok = schluessel(st) and ok
    return ok


def conf_setzen(name, wert, kommentar=""):
    """Eine Zeile NAME="wert" in audio.conf ersetzen (oder anhängen)."""
    p = os.path.join(DATEN, "audio.conf")
    zeilen = open(p, encoding="utf-8").read().splitlines()
    neu = f'{name}="{wert}"' + (f"   # {kommentar}" if kommentar else "")
    i = next((i for i, z in enumerate(zeilen) if z.startswith(name + "=")), None)
    if i is None:
        zeilen.append(neu)
    else:
        zeilen[i] = neu
    open(p, "w", encoding="utf-8").write("\n".join(zeilen) + "\n")


def stimme_name(wahl):
    """1/2 = Favorit, andere Nummer = aus der letzten Liste (hb → hp → l), sonst der Name selbst."""
    c = konf()
    if wahl in ("1", "2"):
        return c.get("AZURE_FAVORIT" + wahl, wahl)
    if wahl.isdigit():
        cache = os.path.join(DATEN, "_stimmen.txt")
        favs = [c.get("AZURE_FAVORIT1", ""), c.get("AZURE_FAVORIT2", "")]
        liste = favs + [z.split("|")[0] for z in (open(cache, encoding="utf-8").read().split() if os.path.exists(cache) else [])]
        liste = list(dict.fromkeys(liste))
        return liste[int(wahl) - 1] if 0 < int(wahl) <= len(liste) else ""
    return wahl


def kurzname(stimme):
    return "-".join(stimme.split("-")[2:]).replace("MultilingualNeural", "").replace("Neural", "").replace(":", "-").lower()


def stufe_jetzt():
    return "S0" if konf().get("AZURE_STUFE", "F0").upper() == "S0" else "F0"


def stufe(rest):
    """AZURE_STUFE in audio.conf umschalten (F0 ↔ S0) oder setzen (stufe s0)."""
    schluessel_laden()                                      # auch im Menü-Prozess: ist der S0-Schlüssel da?
    neu = rest[0].upper() if rest and rest[0].upper() in ("F0", "S0") else ("F0" if stufe_jetzt() == "S0" else "S0")
    p = os.path.join(DATEN, "audio.conf")
    zeilen = open(p, encoding="utf-8").read().splitlines()
    zeile = f'AZURE_STUFE="{neu}"         # F0 = gratis (Test) · S0 = bezahlt (Verkauf) – umschalten: hb → fs'
    i = next((i for i, z in enumerate(zeilen) if z.startswith("AZURE_STUFE=")), None)
    if i is None:
        zeilen.append(zeile)
    else:
        zeilen[i] = zeile
    open(p, "w", encoding="utf-8").write("\n".join(zeilen) + "\n")
    print(f"Azure: {neu} – " + ("bezahlt, für den Verkauf" if neu == "S0" else "gratis, zum Testen"))
    if neu == "S0" and not os.environ.get("AZURE_SPEECH_KEY_S0"):
        print("  Noch kein S0-Schlüssel – eingeben mit hb → az → 2")
    return 0


def stufe_schluessel():
    """Den Schlüssel der eingestellten Stufe als AZURE_SPEECH_KEY weitergeben (gilt für alle Azure-Aufrufe)."""
    st = stufe_jetzt()
    os.environ["AZURE_STUFE"] = st
    if st == "S0":
        if not os.environ.get("AZURE_SPEECH_KEY_S0"):
            sys.exit("S0 eingestellt, aber kein S0-Schlüssel – hb → az → 2 (oder hb → fs zurück auf F0).")
        os.environ["AZURE_SPEECH_KEY"] = os.environ["AZURE_SPEECH_KEY_S0"]


def kosten_frage():
    """Bei S0: Höchstkosten fürs ganze Buch zeigen und fragen. True = weiter."""
    if stufe_jetzt() != "S0":
        return True
    nur_k = set(filter(None, os.environ.get("HB_NUR_KAPITEL", "").split("\n")))     # 3.9.14: Version Probe
    zeichen = sum(len(open(f, encoding="utf-8").read()) for f in glob.glob(os.path.join(DATEN, "txt-md", "*.txt"))
                  if not nur_k or os.path.splitext(os.path.basename(f))[0] in nur_k)
    preis = float(konf().get("AZURE_PREIS_S0", "15") or 15)
    print(f"Azure S0 (bezahlt): {'Probe' if nur_k else 'ganzes Buch'} {zeichen:,} Zeichen ≈ höchstens USD {zeichen / 1e6 * preis:.2f}".replace(",", "'") +
          f"  ({preis:g} USD pro Mio. Zeichen; vertont wird nur, was fehlt oder geändert ist)")
    if not sys.stdin.isatty():
        return True
    try:
        return input("  Weiter? [J/n]: ").strip().lower() not in ("n", "nein", "z", "q")
    except EOFError:
        return False


def umfang_jetzt():
    """3.9.14: «probe» = nur die Kapitel der Leseprobe · «buch» = alles (leer = buch, wie bisher)."""
    return "probe" if konf().get("UMFANG", "buch").lower() == "probe" else "buch"


def umfang(rest):
    """UMFANG in audio.conf umschalten (Probe ↔ Buch) oder setzen (umfang probe)."""
    neu = rest[0].lower() if rest and rest[0].lower() in ("probe", "buch") else ("buch" if umfang_jetzt() == "probe" else "probe")
    conf_setzen("UMFANG", neu, "probe = nur Kapitel der Leseprobe (Hörprobe) · buch = alles – umschalten: hb → pb")
    print("Version: " + ("Probe – nur die Kapitel der Leseprobe (vertonen, abhören, Hörprobe)" if neu == "probe"
                        else "Buch – alle Kapitel"))
    return 0


def leseprobe_pdf(fragen=True):
    """Die gebaute Leseprobe (ausgabe-normal/…_Leseprobe.pdf); fehlt sie: fragen und bauen (E2). None = keine."""
    such = lambda: [p for p in glob.glob(os.path.join(BASE, "ausgabe-normal", "*_Leseprobe.pdf"))]
    if not such() and fragen and sys.stdin.isatty():
        print("Noch keine Leseprobe (ausgabe-normal/…_Leseprobe.pdf) – sie bestimmt, welche Kapitel zur Probe gehören.")
        try:
            ja = input("  Leseprobe jetzt bauen? [J/n]: ").strip().lower() not in ("n", "nein", "z", "q")
        except EOFError:
            ja = False
        if ja:
            cmd = ["cmd", "/c", "build.bat", "leseprobe"] if os.name == "nt" else ["sh", "build.sh", "leseprobe"]
            subprocess.run(cmd, cwd=BASE)
    p = such()
    return max(p, key=os.path.getmtime) if p else None


def probe_namen():
    """3.9.14: Kapitel (Namen in txt-md/ ohne .txt), die in der Leseprobe vorkommen, dazu die Ansage – aus dem Text,
    nicht aus den MP3 (so geht es vor dem Vertonen). Gleicher Abgleich wie die Hörprobe (leseprobe.py)."""
    os.environ.setdefault("AUDIO_DIR", DATEN)
    pdf = leseprobe_pdf()
    if not pdf:
        sys.exit("Version Probe braucht die Leseprobe:  sh build.sh leseprobe   (oder Version Buch: hb → pb)")
    import leseprobe as L
    lw = L.leseprobe_woerter(pdf)
    namen = []
    for t in sorted(glob.glob(os.path.join(DATEN, "txt-md", "*.txt"))):
        n = os.path.splitext(os.path.basename(t))[0]
        teil = n.split("_", 1)[-1]
        if teil == "Ansage":
            namen.append(n)
        elif teil != "Abspann" and L.ausschnitt([(w, 0) for w in map(L.wort, open(t, encoding="utf-8").read().split()) if w], lw):
            namen.append(n)
    return namen


def umfang_setzen_env():
    """Bei Version Probe: HB_NUR_KAPITEL für vertonen und abhören (txt2mp3-azure.py, abhoeren.py)."""
    os.environ.pop("HB_NUR_KAPITEL", None)
    if umfang_jetzt() != "probe":
        return None
    namen = probe_namen()
    os.environ["HB_NUR_KAPITEL"] = "\n".join(namen)
    print(f"Version Probe: {len(namen)} Kapitel der Leseprobe (alles: hb → pb = Buch)", flush=True)
    return namen


def komplett(rest):
    """Ganzer Ablauf; hält beim ersten Fehler an. Am Schluss die Hörprobe abspielen (mpv, sonst Standard-Player)."""
    try:
        import azure.cognitiveservices.speech  # noqa: F401
    except ImportError:
        sys.exit("Azure-Paket fehlt – im Menü hb → c (prüfen) installieren.")
    stufe_schluessel()
    _, var = buch()
    probe = umfang_jetzt() == "probe"
    schritte = [("1/5 Texte", None),
                ("2/5 Vertonen", [os.path.join(DIR, "txt2mp3-azure.py"), "md"] + rest),
                ("3/5 Abhören", [os.path.join(DIR, "abhoeren.py")]),
                ("4/5 Paket", [os.path.join(DIR, "paket.py"), "paket"]),
                ("5/5 Hörprobe", [os.path.join(DIR, "paket.py"), "hoerprobe"])]
    if probe:                                               # 3.9.14: Probe = ohne Paket, Hörprobe aus der Leseprobe
        schritte = [("1/4 Texte", None), ("2/4 Vertonen", schritte[1][1]), ("3/4 Abhören", schritte[2][1]),
                    ("4/4 Hörprobe", [os.path.join(DIR, "leseprobe.py")])]
    for name, cmd in schritte:
        print(f"\n── {name} ──")
        if name.startswith("2/"):
            umfang_setzen_env()
        env = umgebung(var)
        if name.startswith("2/") and not kosten_frage():
            print("Abgebrochen – nichts vertont."); return 1
        rc = texte() if cmd is None else subprocess.run([sys.executable] + cmd, cwd=DATEN,
                                                        env=dict(env, AUDIO_DIR=DATEN)).returncode
        if rc and name.startswith("3/"):                   # Abhören ist kein Muss (Whisper fehlt) – weiter
            print("Abhören übersprungen – weiter."); rc = 0
        if rc:
            print(f"Abgebrochen bei «{name[4:]}» – Meldung oben. Danach wieder:  sh hb.sh komplett")
            return rc
    datei = os.path.join(DATEN, "verkauf", f"{os.path.basename(BASE)}-Hoerprobe.mp3" if probe else "hoerprobe.mp3")
    if os.path.exists(datei) and sys.stdin.isatty():
        print("Hörprobe läuft" + (" (mpv-Fenster)" if shutil.which("mpv") else ""))
        oeffnen(datei, abspielen=True)
    return 0


def schluessel_laden():
    """Azure-Schlüssel holen: azure.conf (hb → az) gilt; was dort fehlt: Umgebung, dann alte ~/.bashrc (bis 3.8).
    So stimmt der Schlüssel auch, wenn Menü oder Terminal vor dem Eintragen gestartet wurden."""
    werte = {}
    def lies(datei, vorne):                                 # die letzte Zeile gilt (wie in der Shell)
        if os.path.exists(datei):
            for z in open(datei, encoding="utf-8", errors="replace"):
                m = re.match(vorne + r"(AZURE_SPEECH_(?:KEY|KEY_S0|REGION))\s*=\s*['\"]?([^'\"\s]+)", z)
                if m:
                    werte[m.group(1)] = m.group(2)
    lies(os.path.expanduser("~/.bashrc"), r"\s*export\s+")
    werte.update({n: os.environ[n] for n in SCHLUESSEL if os.environ.get(n)})
    lies(KONF, r"\s*")
    os.environ.update(werte)


def main():
    anlegen()
    schluessel_laden()
    a = sys.argv[1:] or ["hilfe"]
    befehl, rest = a[0], a[1:]
    if befehl in ("hilfe", "-h", "--help"):
        if os.name == "nt":                                 # 4.5.11 (W6): Windows – Anhören per Doppelklick, kein tail
            print(KURZ.replace("(Mac: afplay · Linux: mpv · Windows: hb.bat statt sh hb.sh, Datei doppelklicken)",
                               "(Datei doppelklicken oder mit start)")
                  .replace("(Mac · Linux: mpv … · Name steht nach jedem Lauf da)", "(Name steht nach jedem Lauf da)")
                  .replace("afplay mp3-md-azure-ollie-t-8-k128/02.01*     ein Kapitel",
                           "explorer mp3-md-azure-ollie-t-8-k128          Kapitel im Explorer")
                  .replace("tail -30 mp3-md-azure-ollie-t-8-k128/einstellungen.txt",
                           "notepad mp3-md-azure-ollie-t-8-k128\\einstellungen.txt")); return 0
        print(KURZ); return 0
    if befehl == "schluessel":
        return 0 if schluessel() else 1
    if befehl == "pruefen":
        return 0 if pruefen() else 1
    if befehl == "texte":
        return texte()
    if befehl == "stufe":
        return stufe(rest)
    if befehl == "umfang":                                  # 3.9.14: Probe ↔ Buch
        return umfang(rest)
    if befehl == "verkauf":                                 # 3.9.14: Monsterjob (verkauf.py)
        import verkauf
        return verkauf.main(rest, sys.modules[__name__])
    if befehl == "fremd":                                   # Fremdwörter: Scan + Prüfseite (fremd.py)
        if not glob.glob(os.path.join(DATEN, "txt-md", "*.txt")) and texte():
            return 1
        try:
            stufe_schluessel()                              # Schlüssel der Stufe fürs ▶ hören
        except SystemExit as e:
            print(f"Hinweis: {e} – ▶ hören geht dann nicht.")
        try:
            return subprocess.run([sys.executable, os.path.join(DIR, "fremd.py")] + rest, cwd=DATEN,
                                  env=dict(os.environ, AUDIO_DIR=DATEN)).returncode
        except KeyboardInterrupt:                           # 3.9.17: Ctrl+C = Hörprüfung beenden, kein Fehler
            print("\nHörprüfung beendet.")
            return 0
    if befehl == "abhoeren":                                # 3.9.9: Whisper hört ab → hoerpruefung.md + Prüfseite
        if not glob.glob(os.path.join(DATEN, "txt-md", "*.txt")) and texte():
            return 1
        if rest[:1] != ["selbsttest"]:
            umfang_setzen_env()                             # 3.9.14: Probe = nur Kapitel der Leseprobe
        return subprocess.run([sys.executable, os.path.join(DIR, "abhoeren.py")] + rest, cwd=DATEN,
                              env=dict(os.environ, AUDIO_DIR=DATEN)).returncode
    if befehl == "komplett":                                # Ablauf in einem: texte → vertonen → paket → hoerprobe
        return komplett(rest)
    if befehl == "leseprobe":                               # 3.9.3: aus fertigen MP3s + Leseprobe-PDF, Azure nur für den Abspann
        _, var = buch()
        try:
            import azure.cognitiveservices.speech  # noqa: F401
            stufe_schluessel()
        except (ImportError, SystemExit):
            os.environ.pop("AZURE_SPEECH_KEY", None)        # ohne Azure: ohne Abspann
        return subprocess.run([sys.executable, os.path.join(DIR, "leseprobe.py")], cwd=DATEN,
                              env=umgebung(var)).returncode
    if befehl in ("paket", "hoerprobe"):                   # braucht kein Azure, nur ffmpeg und fertige MP3s
        _, var = buch()
        return subprocess.run([sys.executable, os.path.join(DIR, "paket.py"), befehl] + rest, cwd=DATEN,
                              env=umgebung(var)).returncode
    if befehl == "woerter":
        befehl = "aussprache"
    if not glob.glob(os.path.join(DATEN, "txt-md", "*.txt")) and befehl not in ("aussprache", "probe"):
        print("Noch keine Texte – zuerst:  texte")
        if texte():
            return 1
    if befehl != "liste":
        try:
            import azure.cognitiveservices.speech  # noqa: F401
        except ImportError:
            sys.exit("Azure-Paket fehlt – im Menü hb → c (prüfen) installieren.")
        stufe_schluessel()
    if befehl in ("vertonen", "alles"):
        umfang_setzen_env()                                 # 3.9.14: Probe = nur Kapitel der Leseprobe
        if not kosten_frage():
            print("Abgebrochen – nichts vertont."); return 1
    _, var = buch()
    env = umgebung(var)
    if befehl in ("aussprache", "probe"):
        cmd = [sys.executable, os.path.join(DIR, "probe-azure.py")] + (["aussprache"] if befehl == "aussprache" else []) + rest
    elif befehl in ("vertonen", "alles"):                   # alles = alter Name
        cmd = [sys.executable, os.path.join(DIR, "txt2mp3-azure.py"), "md"] + rest
    else:                                                   # liste, Kürzel, stimme=…
        cmd = [sys.executable, os.path.join(DIR, "txt2mp3-azure.py"), "md", befehl] + rest
    return subprocess.run(cmd, cwd=DATEN, env=env).returncode       # Pfade in Meldungen ab audio/


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:                               # 3.9.17: Ctrl+C ohne Python-Fehlertext
        print("\nAbgebrochen (Ctrl+C).")
        sys.exit(130)
