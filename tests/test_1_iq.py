"""IQ: Ist installiert und eingestellt, was der Plan vorsieht?"""
import hashlib
import re

import pytest

from archiv import SYSTEM, git


@pytest.mark.tc("IQ-01", "URS-01")
def test_version(ist, ordner):
    """Git ist in Version 2.40 oder neuer installiert."""
    text = git(ordner, "--version")[1]
    ist(text)
    assert tuple(map(int, re.search(r"(\d+)\.(\d+)", text).groups())) >= (2, 40)


@pytest.mark.tc("IQ-02", "URS-03", "URS-04", "URS-09")
def test_einstellungen(ist, archiv):
    """Alle Einstellungen aus system/konfiguration.txt sind im Archiv aktiv."""
    for zeile in (SYSTEM / "konfiguration.txt").read_text("utf-8").split():
        name, soll = zeile.split("=", 1)
        wert = git(archiv.pfad, "config", "--local", "--get", name)[1]
        ist(f"{name}={wert}")
        assert wert == soll


@pytest.mark.tc("IQ-03", "URS-05", "URS-06", "URS-07", "URS-08")
def test_pruefregeln_unveraendert(ist, archiv):
    """Die installierten Prüfskripte entsprechen den freigegebenen Prüfsummen."""
    zeilen = (SYSTEM / "pruefsummen.txt").read_text("utf-8").splitlines()
    assert {z.split()[1] for z in zeilen} == {p.name for p in (SYSTEM / "hooks").iterdir()}
    for zeile in zeilen:
        soll, name = zeile.split()
        wert = hashlib.sha256((archiv.pfad / "hooks" / name).read_bytes()).hexdigest()
        ist(f"{name}: {wert[:12]}…")
        assert wert == soll
