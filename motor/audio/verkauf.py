#!/usr/bin/env python3
"""
verkauf.py – Verkauf in einem Rutsch (pureSATZ ab 3.9.14): fertiges Hörbuch für den Verkauf in einem Rutsch. Menü: hb → sv
  sh hb.sh verkauf
Ablauf – hält beim ersten Problem an; nochmals starten = macht dort weiter (Fertiges bleibt, Fingerabdruck):
  1 Prüfen     F0 fertig: alle Kapitel vertont und abgehört, Hörprüfung leer, Leseprobe da, S0-Schlüssel da
  2 S0         Azure auf S0 (bezahlt = Verkaufsrecht), Version Buch, Kosten zeigen und fragen
  3 Vertonen   alles, was noch F0 oder geändert ist – gleichzeitig abhören; neue Stellen in der Hörprüfung = Halt
  4 Pakete     Hörbuch Standard (vbr) + HiFi (192) · Hörprobe MP3 + M4B, dazu als ZIP
  5 Bilder     Shop-Bilder (sh build.sh mockup)
  6 Hochladen  nur nach Frage – HOCHLADEN_STANDARD / _HIFI / _HOERPROBE in audio.conf ({datei} = Pfad der Datei)
Der Rechner schläft dabei nicht ein (Mac: caffeinate, Linux: systemd-inhibit). Zeiten: audio/verkauf/verkauf-protokoll.log
Danach bleibt Azure auf S0 (spätere Änderungen sind dann auch verkaufbar).
F0-Probelauf (4.5.26, sh hb.sh verkauf f0 · Menü: 6 → f): dieselben Schritte gratis mit F0, alles nach verkauf/probelauf-f0/,
ohne S0, ohne Kostenfrage, ohne Hochladen – zum Ausprobieren, nicht zum Verkaufen.
"""
import datetime
import glob
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
import zipfile
try:                                                         # 4.5.11: Windows – Befehle in Meldungen für Windows
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import plattform as _pl  # noqa: E402
    _pl.windows_befehle()                                    # Linux/Mac: tut nichts
except ImportError:
    pass

DIR = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable


def dauer_text(s):
    s = int(s)
    return (f"{s // 3600} Std. " if s >= 3600 else "") + f"{s % 3600 // 60} Min. {s % 60} s"


class Job:
    def __init__(self, H, probe=False):
        self.H, self.daten, self.base, self.probe = H, H.DATEN, H.BASE, probe
        self.ziel = os.path.join(self.daten, "verkauf", "probelauf-f0") if probe else os.path.join(self.daten, "verkauf")
        os.environ["HB_VERKAUF_ZIEL"] = self.ziel             # paket.py, leseprobe.py schreiben hierhin
        os.makedirs(self.ziel, exist_ok=True)
        self.log_pfad = os.path.join(self.ziel, "verkauf-protokoll.log")   # 4.5.31: vorher monsterjob.log
        self.start = time.time()
        self.ergebnis = []                                   # (Text, voller Pfad)

    def log(self, text):
        with open(self.log_pfad, "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now():%d.%m.%Y %H:%M:%S}  {text}\n")

    def schritt(self, titel):
        print(f"\n── {titel} ──", flush=True)
        self.log(f"▶ {titel}")
        return time.time()

    def fertig(self, titel, t0):
        self.log(f"✓ {titel}: {dauer_text(time.time() - t0)}")

    def halt(self, text):
        print("\n\033[1;31m✗ Halt:\033[0m " + text + "\n  Danach nochmals hb → 6" + (" → f" if self.probe else "") + " – es geht hier weiter.")
        self.log(f"✗ Halt: {text} (nach {dauer_text(time.time() - self.start)})")
        return 1


def frage(text, ja=True):
    if not sys.stdin.isatty():
        return ja
    try:
        a = input(f"  {text} [{'J/n' if ja else 'j/N'}]: ").strip().lower()
    except EOFError:
        return ja
    return (a not in ("n", "nein", "z", "q")) if ja else (a in ("j", "ja", "y"))


def wachhalten():
    """E3: Rechner nicht einschlafen lassen, solange der Job läuft."""
    pid = str(os.getpid())
    if sys.platform == "darwin" and shutil.which("caffeinate"):
        cmd = ["caffeinate", "-dims", "-w", pid]
    elif shutil.which("systemd-inhibit"):
        cmd = ["systemd-inhibit", "--what=idle:sleep", "--who=pureSATZ", "--why=Hörbuch Verkauf", "--mode=block",
               "tail", f"--pid={pid}", "-f", "/dev/null"]
    else:
        return None
    try:
        return subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        return None


def stand(H):
    """(MP3-Ordner, fehlt, Text geändert, noch F0, nicht abgehört) – Namen der Kapitel."""
    import fremd
    import abhoeren as A
    ordner = fremd.mp3_ordner()
    namen = [n for n, _ in fremd.texte()]
    if not ordner:
        return "", namen, [], [], namen
    try:
        kenn = json.load(open(os.path.join(ordner, "texte.json"), encoding="utf-8"))
    except (OSError, ValueError):
        kenn = {}
    text = lambda n: hashlib.sha1(open(os.path.join(H.DATEN, "txt-md", n + ".txt"), "rb").read()).hexdigest()[:16]
    mp3 = lambda n: os.path.join(ordner, n + ".mp3")
    fehlt = [n for n in namen if not os.path.exists(mp3(n))]
    da = [n for n in namen if n not in fehlt]
    geaendert = [n for n in da if n in kenn and kenn[n].get("text") != text(n)]
    f0 = [n for n in da if kenn.get(n, {}).get("stufe") != "S0"]

    def abgehoert(n):
        p = os.path.join(ordner, "abgehoert", n + ".json")
        try:
            return json.load(open(p, encoding="utf-8")).get("mp3") == A.kennung(mp3(n))
        except (OSError, ValueError):
            return False
    nicht = [n for n in da if not abgehoert(n)]
    return ordner, fehlt, geaendert, f0, nicht


def stellen_neu(env):
    """Bericht aus dem Abgehörten neu und die offenen Stellen zählen."""
    import abhoeren as A
    subprocess.run([PY, os.path.join(DIR, "abhoeren.py"), "bericht"], cwd=env["AUDIO_DIR"], env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return len(A.stellen())


def abhoeren_mitlesen(ab, log):
    """Ausgabe des Abhörens (läuft im Hintergrund) zeigen, bis es fertig ist."""
    with open(log, encoding="utf-8") as f:
        while True:
            z = f.readline()
            if z:
                print(" " + z.rstrip(), flush=True)
            elif ab.poll() is not None:
                break
            else:
                time.sleep(2)


def stand_zeit(H, J):
    """4.5.27 (O2): jüngste Quelle der Pakete – neueste Kapitel-MP3, Leseprobe-PDF, audio.conf."""
    import fremd
    o = fremd.mp3_ordner()
    t = [os.path.getmtime(p) for p in glob.glob(os.path.join(o, "*.mp3"))] if o else []
    lp = H.leseprobe_pdf(fragen=False)
    t += [os.path.getmtime(p) for p in (lp, os.path.join(J.daten, "audio.conf")) if p and os.path.exists(p)]
    return max(t) if t else time.time()


def juengste(muster):
    d = glob.glob(muster)
    return max(d, key=os.path.getmtime) if d else ""


def ordner_frage(J):
    """4.5.27 (O1): am Schluss den Ablage-Ordner öffnen."""
    if not sys.stdin.isatty():
        return
    try:
        a = input(f"\n  o = Ordner öffnen ({os.path.relpath(J.ziel, J.base)}) · ↵ = weiter: ").strip().lower()
    except EOFError:
        return
    if a == "o":
        J.H.oeffnen(J.ziel)


def neueste(muster, seit):
    d = [p for p in glob.glob(muster) if os.path.getmtime(p) >= seit - 1]
    return max(d, key=os.path.getmtime) if d else ""


def main(rest, H):
    os.environ["AUDIO_DIR"] = H.DATEN
    os.environ.pop("HB_NUR_KAPITEL", None)                  # Verkauf = immer das ganze Buch
    sys.path.insert(0, DIR)
    probe = probe_wahl(rest)                                 # 4.5.26 (S1): S0 (Verkauf) oder F0-Probelauf
    if probe is None:
        return 0
    J = Job(H, probe)
    if probe:
        print("F0-Probelauf (gratis): vertonen → Pakete → Hörprobe → Bilder → verkauf/probelauf-f0/ – nicht zum Verkaufen")
        J.log("═══ F0-Probelauf ═══")
    else:
        print("Verkauf: S0 → vertonen + abhören → Pakete → Hörprobe → Bilder → hochladen (Ctrl+C = Pause)")
        J.log("═══ Verkauf (S0) ═══")
    wach = wachhalten()
    try:
        return ablauf(J, H)
    except KeyboardInterrupt:
        print()
        return J.halt("Pause (Ctrl+C)")
    finally:
        if wach:
            wach.terminate()


def probe_wahl(rest):
    """4.5.26 (S1): True = F0-Probelauf, False = Verkauf mit S0, None = zurück. Ohne S0-Schlüssel ist der Probelauf die Empfehlung."""
    if any(a.lower() in ("f0", "f", "probe", "probelauf") for a in rest):
        return True
    if any(a.lower() == "s0" for a in rest):
        return False
    s0 = bool(os.environ.get("AZURE_SPEECH_KEY_S0"))
    if not sys.stdin.isatty():
        return not s0
    print("Verkauf: S0 = Endfassung für den Verkauf (kostet) · f = F0-Probelauf (gratis, nach verkauf/probelauf-f0/, ohne Hochladen)")
    if not s0:
        print("  (noch kein S0-Schlüssel – zum Ausprobieren: f)")
    try:
        a = input(f"  [↵ = {'S0' if s0 else 'f'} · {'f' if s0 else 's'} · q = zurück]: ").strip().lower()
    except EOFError:
        a = ""
    if a in ("q", "z", "n"):
        return None
    if a in ("f", "f0"):
        return True
    if a in ("s", "s0"):
        return False
    return not s0


def ablauf(J, H):
    _, var = H.buch()
    conf = H.konf()
    import abhoeren as A
    ab_an = A.an()                                           # 4.5.26: Whisper-Abhören nur, wenn eingeschaltet (hb → m → ab)

    # ── 1 Prüfen (A1) ───────────────────────────────────────────────────────────────────────────────
    t0 = J.schritt("1/6 Prüfen")
    if H.texte():
        return J.halt("Texte aus dem Buch gingen nicht – Meldung oben.")
    if not J.probe and not os.environ.get("AZURE_SPEECH_KEY_S0"):
        return J.halt("Kein S0-Schlüssel – eingeben mit hb → az → 2 (oder zum Ausprobieren: 6 → f F0-Probelauf).")
    if not H.leseprobe_pdf():
        return J.halt("Keine Leseprobe – sh build.sh leseprobe (für die Hörprobe).")
    env = dict(H.umgebung(var), AUDIO_DIR=J.daten)
    weiter = not J.probe and H.stufe_jetzt() == "S0"         # schon begonnen (A7): nur noch weitermachen
    if not weiter:
        ordner, fehlt, geaendert, _, nicht = stand(H)
        offen = []
        if fehlt:
            offen.append(f"{len(fehlt)} Kapitel noch nicht vertont (z. B. {fehlt[0]}) – hb → vp")
        if geaendert:
            offen.append(f"{len(geaendert)} Kapitel mit geändertem Text (z. B. {geaendert[0]}) – hb → vp")
        if ab_an and nicht and not fehlt:
            offen.append(f"{len(nicht)} Kapitel noch nicht abgehört (z. B. {nicht[0]}) – hb → hk")
        n = stellen_neu(env) if ordner else 0
        if n:
            offen.append(f"{n} Stellen in der Hörprüfung – hb → hu (korrigieren oder ✓ passt)")
        if offen:
            print("F0 ist noch nicht fertig:\n" + "\n".join("  · " + x for x in offen))
            return J.halt("zuerst mit F0 fertig prüfen (gratis).")
        print("✓ F0 fertig: alles vertont" + (", abgehört" if ab_an else "") + ", Hörprüfung leer · Leseprobe da"
              + ("" if J.probe else " · S0-Schlüssel da"))
    else:
        print("Weiter mit S0 (begonnen) – Fertiges bleibt.")
    J.fertig("Prüfen", t0)

    # ── 2 S0 (A2) ───────────────────────────────────────────────────────────────────────────────────
    t0 = J.schritt("2/6 " + ("F0 (Probelauf)" if J.probe else "Azure S0") + " · Version Buch")
    if H.umfang_jetzt() != "buch":
        H.umfang(["buch"])
    if J.probe:                                              # Probelauf: Azure-Einstellung bleibt, gesprochen wird mit F0
        H.schluessel_laden()
        os.environ["AZURE_STUFE"] = "F0"
        print("Azure F0 (gratis) – die Einstellung in audio.conf bleibt, wie sie ist.")
    elif not weiter:
        H.stufe(["S0"])
    if not J.probe and not H.kosten_frage():
        if not weiter:
            H.stufe(["F0"])
        return J.halt("nicht gestartet – Azure wieder auf F0.")
    if not J.probe:
        H.stufe_schluessel()
    env = dict(H.umgebung(var), AUDIO_DIR=J.daten)
    J.fertig("F0" if J.probe else "S0", t0)

    # ── 3 Vertonen + abhören (A3) ───────────────────────────────────────────────────────────────────
    t0 = J.schritt("3/6 Vertonen (" + ("F0" if J.probe else "S0") + ")" + (" + abhören" if ab_an else ""))
    _, fehlt, geaendert, f0, _ = stand(H)
    if J.probe:
        f0 = []                                              # Probelauf: F0-Ton ist recht
    if (fehlt or geaendert or f0) and not ab_an:             # ohne Whisper: nur vertonen
        if subprocess.run([PY, os.path.join(DIR, "txt2mp3-azure.py"), "md"], cwd=J.daten, env=env).returncode:
            return J.halt("Vertonen ging nicht – Meldung oben.")
    elif fehlt or geaendert or f0:
        log = os.path.join(J.daten, "abhoeren.log")
        ab = subprocess.Popen([PY, os.path.join(DIR, "abhoeren.py"), "folgen"], cwd=J.daten,
                              stdout=open(log, "w", encoding="utf-8"), stderr=subprocess.STDOUT,
                              env=dict(env, PYTHONUNBUFFERED="1"))
        try:
            rc = subprocess.run([PY, os.path.join(DIR, "txt2mp3-azure.py"), "md"], cwd=J.daten, env=env).returncode
            print(" Abhören (läuft seit dem Start mit):")
            abhoeren_mitlesen(ab, log)
        except KeyboardInterrupt:
            ab.terminate()
            ab.wait()
            raise
        if rc:
            return J.halt("Vertonen ging nicht – Meldung oben.")
    elif ab_an:
        print("Alles schon vertont – nur noch abhören, was fehlt.")
        subprocess.run([PY, os.path.join(DIR, "abhoeren.py")], cwd=J.daten, env=env)
    else:
        print("Alles schon vertont.")
    _, fehlt, _, f0, nicht = stand(H)
    if J.probe:
        f0 = []
    if fehlt or f0:
        return J.halt(f"{len(fehlt) + len(f0)} Kapitel noch nicht " + ("vertont." if J.probe else "mit S0 vertont."))
    if ab_an and nicht:
        return J.halt(f"{len(nicht)} Kapitel noch nicht abgehört.")
    n = stellen_neu(env)
    if n:
        return J.halt(f"{n} neue Stellen in der Hörprüfung – hb → hu (korrigieren oder ✓ passt).")
    print("✓ Alles " + ("vertont (F0)" if J.probe else "mit S0 vertont") + (" und abgehört" if ab_an else "") + " · Hörprüfung leer")
    J.fertig("Vertonen + abhören", t0)

    # ── 4 Pakete (A4) ───────────────────────────────────────────────────────────────────────────────
    t0 = J.schritt("4/6 Pakete: Hörbuch Standard + HiFi · Hörprobe")
    seit = time.time()
    quelle, buch_ = stand_zeit(H, J), os.path.basename(J.base)
    da = [(n, juengste(os.path.join(J.ziel, m))) for n, m in
          (("Hörbuch Standard", "*-Hoerbuch-Standard_*.zip"), ("Hörbuch HiFi", "*-Hoerbuch-HiFi_*.zip"),
           ("Hörprobe MP3", f"{buch_}-Hoerprobe.mp3"), ("Hörprobe ZIP", f"{buch_}-Hoerprobe_*.zip"))]
    aktuell = all(p and os.path.getmtime(p) > quelle for n, p in da if n != "Hörbuch HiFi") and \
        (not da[1][1] or os.path.getmtime(da[1][1]) > quelle)     # 4.5.27 (O2): nichts geändert → nichts neu bauen
    if aktuell:
        print("✓ Pakete aktuell – nichts geändert seit dem letzten Lauf (nichts neu gebaut).")
        J.ergebnis += [(n, p) for n, p in da if p]
        J.fertig("Pakete (aktuell)", t0)
    elif subprocess.run([PY, os.path.join(DIR, "paket.py"), "paket"], cwd=J.daten, env=env).returncode:
        return J.halt("Paket ging nicht – Meldung oben.")
    if not aktuell:
        for teil, name in (("Standard", "Hörbuch Standard"), ("HiFi", "Hörbuch HiFi")):
            z = neueste(os.path.join(J.ziel, f"*-Hoerbuch-{teil}_*.zip"), seit)
            if z:
                J.ergebnis.append((name, z))
        if subprocess.run([PY, os.path.join(DIR, "leseprobe.py")], cwd=J.daten, env=env).returncode:
            return J.halt("Hörprobe ging nicht – Meldung oben.")
        buch = os.path.basename(J.base)
        probe = [os.path.join(J.ziel, f"{buch}-Hoerprobe.{e}") for e in ("mp3", "m4b")]
        probe = [p for p in probe if os.path.exists(p)]
        if probe:
            zp = os.path.join(J.ziel, f"{buch}-Hoerprobe_{datetime.datetime.now():%Y%m%d-%H%M}.zip")
            with zipfile.ZipFile(zp, "w", zipfile.ZIP_STORED) as z:
                for p in probe:
                    z.write(p, os.path.basename(p))
            J.ergebnis += [("Hörprobe MP3", probe[0]), ("Hörprobe ZIP", zp)]
        J.fertig("Pakete", t0)

    # ── 5 Bilder (A5) ───────────────────────────────────────────────────────────────────────────────
    t0 = J.schritt("5/6 Shop-Bilder")
    seit = time.time()
    bilder = sorted(glob.glob(os.path.join(J.base, "ausgabe-normal", "*_Shop-Hoer*.jpg")))
    pdf_t = max([os.path.getmtime(p) for p in glob.glob(os.path.join(J.base, "ausgabe-normal", "*.pdf"))] or [0])
    if aktuell and bilder and min(map(os.path.getmtime, bilder)) > max(quelle, pdf_t):   # 4.5.27 (O2)
        print("✓ Shop-Bilder aktuell – nichts neu gebaut.")
        J.ergebnis += [("Shop-Bild", p) for p in bilder]
    else:
        cmd = ["cmd", "/c", "build.bat", "mockup"] if os.name == "nt" else ["sh", "build.sh", "mockup"]
        if subprocess.run(cmd, cwd=J.base).returncode:
            print("Hinweis: Shop-Bilder gingen nicht – weiter ohne (später: sh build.sh mockup).")
        for p in sorted(glob.glob(os.path.join(J.base, "ausgabe-normal", "*_Shop-Hoer*.jpg"))):
            if os.path.getmtime(p) >= seit - 1:
                J.ergebnis.append(("Shop-Bild", p))
    J.fertig("Bilder", t0)

    # ── 6 Hochladen (A6) ────────────────────────────────────────────────────────────────────────────
    t0 = J.schritt("6/6 Hochladen")
    datei = dict((n, p) for n, p in J.ergebnis)
    auftraege = [(n, conf.get(k, "").strip(), datei.get(n, "")) for k, n in
                 (("HOCHLADEN_STANDARD", "Hörbuch Standard"), ("HOCHLADEN_HIFI", "Hörbuch HiFi"),
                  ("HOCHLADEN_HOERPROBE", "Hörprobe ZIP"))]
    auftraege = [a for a in auftraege if a[1] and a[2]]
    hoch = "nein"
    if J.probe:                                              # 4.5.26 (S2): F0-Ton nie hochladen
        print("Probelauf: kein Hochladen (F0-Ton ist nicht zum Verkaufen).")
        hoch = "nein (Probelauf)"
    elif not auftraege:
        print("Nichts eingestellt – HOCHLADEN_STANDARD / _HIFI / _HOERPROBE in audio.conf ({datei} = Pfad).")
    else:
        for n, _, p in auftraege:
            print(f"  {n}: {p}")
        if frage("Hochladen?"):
            fehler = 0
            for n, vorlage, p in auftraege:
                print(f"  ↑ {n}", flush=True)
                fehler += subprocess.run(vorlage.replace("{datei}", subprocess.list2cmdline([p]) if os.name == "nt" else shlex.quote(p)), shell=True, cwd=J.daten).returncode != 0
            hoch = "ja" if not fehler else f"{fehler} Fehler – Meldung oben"
    J.log(f"Hochladen: {hoch}")
    J.fertig("Hochladen", t0)

    # ── Zusammenfassung (E5) ────────────────────────────────────────────────────────────────────────
    gesamt = dauer_text(time.time() - J.start)
    J.log(f"═══ fertig: {gesamt} ═══")
    print(f"\n\033[1;32m✓ Probelauf F0 fertig\033[0m in {gesamt} – nicht zum Verkaufen · alles in {os.path.relpath(J.ziel, J.base)}"
          "\n  Für den Verkauf: hb → 6 mit S0" if J.probe else
          f"\n\033[1;32m✓ Verkauf fertig\033[0m in {gesamt} · Azure bleibt auf S0 · Version Buch")
    for n, p in J.ergebnis:
        print(f"  {n:<17} {p}")
    print(f"  Hochladen:        {hoch}")
    print(f"  Zeiten:           {J.log_pfad}")
    if not J.probe:
        print("  Noch von Hand: Wix → Produkt Hörbuch «verfügbar»")
    ordner_frage(J)
    return 0
