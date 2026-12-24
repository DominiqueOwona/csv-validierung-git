"""PQ: Trägt das System den Arbeitsablauf im Alltag, von Anfang bis Ende?"""
import pytest

from archiv import git

SOP = "dokumente/SOP-010_Wareneingang.md"


@pytest.mark.tc("PQ-01", "URS-01", "URS-02", "URS-07")
def test_lebenslauf_und_auditfrage(ist, archiv, verfasser, kollege):
    """Zwei Personen führen ein Dokument über drei Revisionen; jede Revision ist mit Grund auffindbar."""
    for platz, nr, grund in ((verfasser, 1, "Erstausgabe"), (kollege, 2, "Hinweis aus der Produktion"), (verfasser, 3, "Auditfeststellung")):
        if archiv.stand():
            platz.holen()
        platz.schreiben(SOP, nr, f"Ablauf {nr}")
        platz.festhalten(grund)
        ok, text = platz.einreichen()
        assert ok, text
    verlauf = git(archiv.pfad, "log", "--reverse", "--format=%H%x09%an%x09%(trailers:key=Aenderungsgrund,valueonly,separator=)", "main", "--", SOP)[1]
    zeilen = [z.split("\t") for z in verlauf.splitlines()]
    ist("; ".join(f"Rev. {i}: {name}, {grund}" for i, (_, name, grund) in enumerate(zeilen, 1)))
    assert len(zeilen) == 3
    for i, (stand, _, _) in enumerate(zeilen, 1):
        assert archiv.lesen(stand, SOP).startswith(f"Revision: {i}\n".encode())


@pytest.mark.tc("PQ-02", "URS-10")
def test_wiederherstellung(ist, archiv, verfasser, ordner):
    """Nach einem Totalverlust stellt die Sicherung alle Dokumente und den ganzen Verlauf wieder her."""
    for nr in range(1, 4):
        verfasser.schreiben(f"dokumente/SOP-00{nr}_Ablauf.md", 1, f"Dokument {nr}")
        verfasser.festhalten()
    assert verfasser.einreichen()[0]
    sicherung = ordner / "sicherung.bundle"
    git(archiv.pfad, "bundle", "create", str(sicherung), "--all")
    stand, verlauf = archiv.stand(), git(archiv.pfad, "log", "--format=%H", "main")[1]
    archiv.pfad.rename(ordner / "verloren")
    neu = ordner / "wiederhergestellt.git"
    git(ordner, "clone", "-q", "--bare", str(sicherung), str(neu))
    assert git(neu, "rev-parse", "main")[1] == stand
    assert git(neu, "log", "--format=%H", "main")[1] == verlauf
    assert git(neu, "fsck", "--full")[0] == 0
    ist(f"{len(verlauf.splitlines())} Stände wiederhergestellt, Kennung {stand[:8]}… identisch")
