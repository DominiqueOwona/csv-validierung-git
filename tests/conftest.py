"""Stellt je Test ein frisches Archiv bereit und sammelt die Ergebnisse für das Protokoll."""
import json
import shutil
import stat
from pathlib import Path

import pytest

from archiv import Archiv, Arbeitsplatz

ergebnisse = []


def pytest_addoption(parser):
    parser.addoption("--rohdaten", help="Ergebnisse als JSON in diese Datei schreiben")
    parser.addoption("--teil", help="nur einen Teil der Tests ausführen, z. B. 0/4")


@pytest.fixture
def ordner(tmp_path):
    yield tmp_path
    # Git legt Objekte schreibgeschützt ab; Windows löscht sie sonst nicht.
    for p in tmp_path.rglob("*"):
        if p.is_file():
            p.chmod(stat.S_IWRITE | stat.S_IREAD)
    shutil.rmtree(tmp_path, ignore_errors=True)


@pytest.fixture(scope="session")
def vorlage(tmp_path_factory):
    return Archiv(tmp_path_factory.mktemp("vorlage"))


@pytest.fixture
def archiv(ordner, vorlage):
    return Archiv(ordner, vorlage)


@pytest.fixture
def verfasser(archiv, ordner):
    return Arbeitsplatz(archiv, ordner, "Vera Verfasserin", "verfasserin@beispiel.test")


@pytest.fixture
def kollege(archiv, ordner):
    return Arbeitsplatz(archiv, ordner, "Karl Kollege", "kollege@beispiel.test")


@pytest.fixture
def ist(request):
    """Hält das tatsächliche Ergebnis für das Protokoll fest."""
    request.node.ist = []
    return request.node.ist.append


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    bericht = (yield).get_result()
    if call.when != "call" and not (call.when == "setup" and bericht.outcome != "passed"):
        return
    marke = item.get_closest_marker("tc")
    if not marke:
        return
    abw = item.get_closest_marker("xfail")
    if hasattr(bericht, "wasxfail"):
        urteil = "ABWEICHUNG " + abw.kwargs["reason"].split(":")[0] if bericht.skipped else "UNERWARTET BESTANDEN"
    else:
        urteil = "bestanden" if bericht.passed else "NICHT BESTANDEN"
    ergebnisse.append({
        "id": marke.args[0], "fall": item.callspec.id if hasattr(item, "callspec") else "", "urs": marke.args[1:], "soll": " ".join((item.function.__doc__ or "").split()),
        "ist": "; ".join(getattr(item, "ist", [])) or "-", "urteil": urteil})


def pytest_collection_modifyitems(config, items):
    if teil := config.getoption("--teil"):
        nummer, gesamt = map(int, teil.split("/"))
        items[:] = items[nummer::gesamt]


def pytest_sessionfinish(session):
    if ziel := session.config.getoption("--rohdaten"):
        Path(ziel).write_text(json.dumps(ergebnisse, ensure_ascii=False), "utf-8")
