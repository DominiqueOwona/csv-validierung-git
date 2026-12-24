"""OQ: Arbeitet jede Funktion wie gefordert, auch an den Grenzen und bei falscher Bedienung?"""
import datetime
import zlib

import pytest

from archiv import FREIGABE, git

SOP = "dokumente/SOP-001_Reinraum.md"


def grundstand(platz, pfad=SOP):
    platz.schreiben(pfad, 1)
    stand = platz.festhalten()
    ok, text = platz.einreichen()
    assert ok, text
    return stand


def abgelehnt(archiv, platz, nummer, ist, *optionen):
    """Der Stand im Archiv bleibt gleich, und die Meldung nennt die Anforderung."""
    vorher = archiv.stand()
    ok, text = platz.einreichen(*optionen)
    zeile = next((z for z in text.splitlines() if "ABGELEHNT" in z or "denying" in z or "rejected" in z), text)
    ist("angenommen" if ok else zeile.replace("remote: ", "").strip())
    assert not ok, "Einreichung wurde angenommen"
    assert archiv.stand() == vorher
    assert nummer in text, text


@pytest.mark.tc("OQ-01", "URS-01")
def test_audit_trail(ist, archiv, verfasser):
    """Person, Zeitpunkt, Grund und Freigabe sind im Archiv abrufbar."""
    grundstand(verfasser)
    text = git(archiv.pfad, "log", "-1", "--format=%an, %aI, %(trailers:separator=%x2C )", "main")[1]
    ist(text)
    for teil in ("Vera Verfasserin", "Aenderungsgrund: Erstausgabe", "Freigegeben-von: Dana Freigabe", "20"):
        assert teil in text


@pytest.mark.tc("OQ-02", "URS-02")
def test_fruehere_revision(ist, archiv, verfasser):
    """Revision 1 ist nach Revision 2 Byte für Byte abrufbar, auch mit Umlauten und Windows-Zeilenenden."""
    inhalt = "Prüfung ≤ 5 µm\r\nZeile zwei\r\n"
    verfasser.schreiben(SOP, 1, inhalt)
    original = (verfasser.pfad / SOP).read_bytes()
    stand = verfasser.festhalten()
    verfasser.einreichen()
    verfasser.schreiben(SOP, 2, "neu")
    verfasser.festhalten("Grenzwert angepasst")
    assert verfasser.einreichen()[0]
    gelesen = archiv.lesen(stand, SOP)
    ist(f"{len(original)} Bytes abgelegt, {len(gelesen)} Bytes identisch gelesen")
    assert gelesen == original
    assert archiv.lesen("main", SOP) != original


@pytest.mark.tc("OQ-03", "URS-03")
def test_ueberschreiben(ist, archiv, verfasser):
    """Ein erzwungenes Überschreiben (push --force) wird abgelehnt."""
    grundstand(verfasser)
    git(verfasser.pfad, "commit", "-q", "--amend", "--no-edit", "--date=2026-01-01T08:00:00")
    abgelehnt(archiv, verfasser, "non-fast-forward", ist, "--force")


@pytest.mark.tc("OQ-04", "URS-04")
def test_archiv_loeschen(ist, archiv, verfasser):
    """Das Löschen des gesamten Standes wird abgelehnt."""
    vorher = grundstand(verfasser)
    code, text = git(verfasser.pfad, "push", "origin", "--delete", "main", erwartet=None)
    ist(next(z for z in text.splitlines() if "rejected" in z or "denying" in z).strip())
    assert code != 0 and archiv.stand() == vorher


@pytest.mark.tc("OQ-05", "URS-04")
def test_dokument_loeschen(ist, archiv, verfasser):
    """Das Löschen eines einzelnen Dokuments wird abgelehnt."""
    grundstand(verfasser)
    (verfasser.pfad / SOP).unlink()
    verfasser.festhalten("nicht mehr gebraucht")
    abgelehnt(archiv, verfasser, "URS-04", ist)


@pytest.mark.tc("OQ-06", "URS-05")
@pytest.mark.parametrize("grund", [None, "   "], ids=["fehlt", "leer"])
def test_ohne_grund(ist, archiv, verfasser, grund):
    """Eine Änderung ohne Grund oder mit leerem Grund wird abgelehnt."""
    verfasser.schreiben(SOP, 1)
    verfasser.festhalten(grund)
    abgelehnt(archiv, verfasser, "URS-05", ist)


@pytest.mark.tc("OQ-07", "URS-06")
@pytest.mark.parametrize("freigabe", [
    None, "Karl Kollege <kollege@beispiel.test>", "Dana Freigabe", "Dana Freigabe <freigabe@beispiel.test.example>",
], ids=["fehlt", "nicht_berechtigt", "ohne_adresse", "aehnliche_adresse"])
def test_freigabe_ungueltig(ist, archiv, verfasser, freigabe):
    """Eine fehlende oder nicht berechtigte Freigabe wird abgelehnt."""
    verfasser.schreiben(SOP, 1)
    verfasser.festhalten(freigabe=freigabe)
    abgelehnt(archiv, verfasser, "URS-06", ist)


@pytest.mark.tc("OQ-08", "URS-06")
@pytest.mark.parametrize("adresse", ["qm@beispiel.test", "QM@Beispiel.test"], ids=["gleich", "gross_klein"])
def test_eigene_freigabe(ist, archiv, verfasser, adresse):
    """Wer verfasst hat, kann nicht selbst freigeben, auch nicht mit anderer Gross- und Kleinschreibung."""
    git(verfasser.pfad, "config", "user.email", "qm@beispiel.test")
    verfasser.schreiben(SOP, 1)
    verfasser.festhalten(freigabe=f"Vera Verfasserin <{adresse}>")
    abgelehnt(archiv, verfasser, "URS-06", ist)


@pytest.mark.tc("OQ-18", "URS-06")
def test_zwei_freigaben(ist, archiv, verfasser):
    """Mehr als eine Freigabe in derselben Einreichung wird abgelehnt, sonst liesse sich die eigene Freigabe verstecken."""
    git(verfasser.pfad, "config", "user.email", "qm@beispiel.test")
    verfasser.schreiben(SOP, 1)
    verfasser.festhalten(freigabe="Vera Verfasserin <qm@beispiel.test>\nFreigegeben-von: Niemand <niemand@beispiel.test>")
    abgelehnt(archiv, verfasser, "URS-06", ist)


@pytest.mark.tc("OQ-09", "URS-07")
@pytest.mark.parametrize("neu", ["1", "3", "0", "2a", "02"])
def test_revision_falsch(ist, archiv, verfasser, neu):
    """Nach Revision 1 wird alles ausser Revision 2 abgelehnt (Grenzwerte 1 und 3, ungültige Schreibweisen)."""
    grundstand(verfasser)
    verfasser.schreiben(SOP, neu, "geändert")
    verfasser.festhalten("Test")
    abgelehnt(archiv, verfasser, "URS-07", ist)


@pytest.mark.tc("OQ-10", "URS-07")
def test_revision_richtig(ist, archiv, verfasser):
    """Die Revisionen 1 bis 11 werden nacheinander angenommen (Übergang zu zweistelligen Zahlen)."""
    for nr in range(1, 12):
        verfasser.schreiben(SOP, nr, f"Stand {nr}")
        verfasser.festhalten(f"Änderung {nr}")
    ok, text = verfasser.einreichen()
    ist("11 Revisionen angenommen" if ok else text)
    assert ok
    assert archiv.lesen("main", SOP).startswith(b"Revision: 11\n")


@pytest.mark.tc("OQ-11", "URS-08")
@pytest.mark.parametrize("pfad", [
    "dokumente/SOP-1_Reinraum.md", "dokumente/Reinraum_final_neu_2.md", "dokumente/SOP-002_Prüfung.md",
    "ablage/SOP-002_Reinigung.md", "dokumente/alt/SOP-002_Reinigung.md",
])
def test_name_falsch(ist, archiv, verfasser, pfad):
    """Namen ausserhalb des Musters werden abgelehnt."""
    verfasser.schreiben(pfad, 1)
    verfasser.festhalten()
    abgelehnt(archiv, verfasser, "URS-08", ist)


@pytest.mark.tc("OQ-12", "URS-08")
def test_nummer_doppelt(ist, archiv, verfasser):
    """Eine bereits vergebene Dokumentnummer wird abgelehnt."""
    grundstand(verfasser)
    verfasser.schreiben("dokumente/SOP-001_Verpackung.md", 1)
    verfasser.festhalten()
    abgelehnt(archiv, verfasser, "URS-08", ist)


@pytest.mark.tc("OQ-13", "URS-09")
def test_manipulation(ist, archiv, verfasser):
    """Wird eine gespeicherte Datei direkt auf dem Server verändert, meldet die Integritätsprüfung einen Fehler."""
    grundstand(verfasser)
    assert git(archiv.pfad, "fsck", "--full")[0] == 0
    kennung = git(archiv.pfad, "rev-parse", f"main:{SOP}")[1]
    datei = archiv.pfad / "objects" / kennung[:2] / kennung[2:]
    datei.chmod(0o644)
    daten = zlib.decompress(datei.read_bytes())
    datei.write_bytes(zlib.compress(daten.replace(b"Inhalt", b"INHALT")))
    code, text = git(archiv.pfad, "fsck", "--full", erwartet=None)
    zeile = next((z for z in text.splitlines() if "mismatch" in z or "corrupt" in z), text.splitlines()[0])
    ist(zeile.replace(kennung, kennung[:8] + "…"))
    assert code != 0 and kennung in text


@pytest.mark.tc("OQ-14", "URS-11")
def test_gleichzeitig(ist, archiv, verfasser, kollege):
    """Reichen zwei Personen gleichzeitig ein, wird die zweite Einreichung abgelehnt, nichts geht verloren."""
    grundstand(verfasser)
    kollege.holen()
    verfasser.schreiben(SOP, 2, "von Vera")
    verfasser.festhalten("Änderung Vera")
    kollege.schreiben(SOP, 2, "von Karl")
    kollege.festhalten("Änderung Karl")
    assert verfasser.einreichen()[0]
    abgelehnt(archiv, kollege, "rejected", ist)
    assert b"von Vera" in archiv.lesen("main", SOP)


@pytest.mark.tc("OQ-15", "URS-12")
def test_eingangszeit(ist, archiv, verfasser):
    """Mit zurückgestellter Uhr am Arbeitsplatz hält das System trotzdem den echten Eingangszeitpunkt fest."""
    falsch = {"GIT_AUTHOR_DATE": "2020-01-01T08:00:00Z", "GIT_COMMITTER_DATE": "2020-01-01T08:00:00Z"}
    verfasser.schreiben(SOP, 1)
    stand = verfasser.festhalten(env=falsch)
    assert verfasser.einreichen(env=falsch)[0]
    ist("Angabe des Arbeitsplatzes: " + git(archiv.pfad, "log", "-1", "--format=%cI", "main")[1])
    protokoll = archiv.pfad / "eingangsprotokoll.txt"
    assert protokoll.exists(), "kein Eingangsprotokoll des Systems vorhanden"
    zeit, _, neu, ref = protokoll.read_text("utf-8").split()
    ist(f"Eingangsprotokoll des Systems: {zeit}")
    abstand = datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(zeit.replace("Z", "+00:00"))
    assert abs(abstand.total_seconds()) < 60 and neu == stand and ref == "refs/heads/main"


@pytest.mark.tc("OQ-16", "URS-13")
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ABW-03: Identität wird nicht geprüft")
def test_falsche_identitaet(ist, archiv, kollege):
    """Gibt sich jemand als eine andere Person aus, wird die Einreichung abgelehnt."""
    git(kollege.pfad, "config", "user.name", "Vera Verfasserin")
    git(kollege.pfad, "config", "user.email", "verfasserin@beispiel.test")
    kollege.schreiben(SOP, 1)
    kollege.festhalten()
    ok, _ = kollege.einreichen()
    ist("angenommen, im Archiv steht " + git(archiv.pfad, "log", "-1", "--format=%an", "main")[1] if ok else "abgelehnt")
    assert not ok


@pytest.mark.tc("OQ-17", "URS-13")
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="ABW-03: Identität wird nicht geprüft")
def test_erfundene_freigabe(ist, archiv, kollege):
    """Trägt der Verfasser selbst den Namen einer berechtigten Person ein, wird die Einreichung abgelehnt."""
    kollege.schreiben(SOP, 1)
    kollege.festhalten(freigabe=FREIGABE)  # Dana hat das Dokument nie gesehen
    ok, _ = kollege.einreichen()
    ist("angenommen, obwohl Dana Freigabe nicht beteiligt war" if ok else "abgelehnt")
    assert not ok
