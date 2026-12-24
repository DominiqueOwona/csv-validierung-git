"""Führt alle Tests in vier parallelen Teilen aus und schreibt Testprotokoll und Rückverfolgbarkeitsmatrix.

Aufruf: python ausfuehren.py
Rückgabewert 0: alle Tests bestanden, bekannte Abweichungen unverändert.
"""
import datetime
import json
import platform
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent
TEILE = 4


def zelle(text):
    return re.sub(r"\s+", " ", text).replace("|", "/").strip()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        laeufe = []
        for i in range(TEILE):
            roh = Path(tmp) / f"{i}.json"
            befehl = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--teil={i}/{TEILE}",
                      f"--rohdaten={roh}", f"--basetemp={Path(tmp) / f'arbeit{i}'}"]
            laeufe.append((subprocess.Popen(befehl, cwd=WURZEL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT), roh))
        codes, tests = [], []
        for prozess, roh in laeufe:
            ausgabe = prozess.communicate()[0].decode("utf-8", "replace")
            codes.append(prozess.returncode)
            print(ausgabe if prozess.returncode else ausgabe.strip().splitlines()[-1])
            if roh.exists():
                tests += json.loads(roh.read_text("utf-8"))
    tests.sort(key=lambda t: (t["id"], t["fall"]))

    version = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
    kopf = [f"Erzeugt am {datetime.datetime.now():%d.%m.%Y %H:%M}, {version}, Python {platform.python_version()}, "
            f"{platform.system()} {platform.release()}.", "Automatisch erzeugt, nicht von Hand ändern.", ""]
    gut = sum(t["urteil"] == "bestanden" for t in tests)
    protokoll = ["# Ausgeführtes Testprotokoll", "", *kopf,
                 "| Test | Anforderung | Erwartet | Tatsächlich | Ergebnis |", "|---|---|---|---|---|"]
    for t in tests:
        fall = f" ({zelle(t['fall'])})" if t["fall"] else ""
        protokoll.append(f"| {t['id']}{fall} | {', '.join(t['urs'])} | {zelle(t['soll'])} | {zelle(t['ist'])} | {t['urteil']} |")
    protokoll += ["", f"**{len(tests)} Tests: {gut} bestanden, {len(tests) - gut} mit Abweichung oder nicht bestanden.**"]

    matrix = ["# Rückverfolgbarkeitsmatrix", "", *kopf,
              "| Anforderung | Inhalt | Tests | Status |", "|---|---|---|---|"]
    urs = re.findall(r"^\| (URS-\d\d) \| ([^|]+) \|", (WURZEL / "validierung/01_Anforderungen_URS.md").read_text("utf-8"), re.M)
    ohne_test = []
    for nr, inhalt in urs:
        dazu = [t for t in tests if nr in t["urs"]]
        offen = dict.fromkeys(t["urteil"] for t in dazu if t["urteil"] != "bestanden")
        if not dazu:
            ohne_test.append(nr)
        status = "KEIN TEST" if not dazu else ", ".join(offen) or "erfüllt"
        matrix.append(f"| {nr} | {inhalt.strip()} | {', '.join(dict.fromkeys(t['id'] for t in dazu)) or '-'} | {status} |")

    (WURZEL / "berichte").mkdir(exist_ok=True)
    for name, zeilen in (("testprotokoll.md", protokoll), ("rueckverfolgbarkeit.md", matrix)):
        (WURZEL / "berichte" / name).write_text("\n".join(zeilen) + "\n", "utf-8", newline="\n")
    print(protokoll[-1].strip("*"), "| Anforderungen ohne Test:", ", ".join(ohne_test) or "keine")
    return int(any(codes) or bool(ohne_test))


if __name__ == "__main__":
    sys.exit(main())
