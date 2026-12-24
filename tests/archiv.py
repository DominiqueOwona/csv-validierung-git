"""Bedient Git so, wie es die Mitarbeitenden tun würden: ein zentrales Archiv, mehrere Arbeitsplätze."""
import os
import shutil
import subprocess
from pathlib import Path

SYSTEM = Path(__file__).resolve().parent.parent / "system"
FREIGABE = "Dana Freigabe <freigabe@beispiel.test>"


def git(ordner, *args, env=None, erwartet=0):
    """Führt Git ohne die persönliche Konfiguration des Rechners aus."""
    umgebung = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C.UTF-8", **(env or {})}
    lauf = subprocess.run(["git", *args], cwd=ordner, env=umgebung, capture_output=True)
    text = (lauf.stdout + lauf.stderr).decode("utf-8", "replace").strip()
    if erwartet is not None:
        assert lauf.returncode == erwartet, f"git {' '.join(args)}: {text}"
    return lauf.returncode, text


class Archiv:
    """Vorlage einmal einrichten (Installation), danach für jeden Test kopieren."""

    def __init__(self, ordner, vorlage=None):
        self.pfad = ordner / "archiv.git"
        if vorlage:
            shutil.copytree(vorlage.pfad, self.pfad)
            return
        git(ordner, "init", "--bare", "--initial-branch=main", str(self.pfad))
        for zeile in (SYSTEM / "konfiguration.txt").read_text("utf-8").split():
            git(self.pfad, "config", *zeile.split("=", 1))
        for haken in (SYSTEM / "hooks").iterdir():
            ziel = self.pfad / "hooks" / haken.name
            shutil.copyfile(haken, ziel)
            ziel.chmod(0o755)
        shutil.copyfile(SYSTEM / "freigabeberechtigte.txt", self.pfad / "freigabeberechtigte.txt")

    def stand(self):
        code, text = git(self.pfad, "rev-parse", "--verify", "-q", "main", erwartet=None)
        return text if code == 0 else None

    def lesen(self, stand, pfad):
        lauf = subprocess.run(["git", "show", f"{stand}:{pfad}"], cwd=self.pfad, capture_output=True, check=True)
        return lauf.stdout


class Arbeitsplatz:
    def __init__(self, archiv, ordner, name, mail):
        self.pfad = ordner / mail.split("@")[0]
        git(ordner, "clone", "-q", "-c", f"user.name={name}", "-c", f"user.email={mail}", "-c", "core.autocrlf=false",
            str(archiv.pfad), str(self.pfad))

    def holen(self):
        git(self.pfad, "pull", "-q", "--ff-only", "origin", "main")

    def schreiben(self, pfad, revision, inhalt="Inhalt"):
        ziel = self.pfad / pfad
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_bytes(f"Revision: {revision}\n\n{inhalt}\n".encode("utf-8"))

    def festhalten(self, grund="Erstausgabe", freigabe=FREIGABE, env=None):
        git(self.pfad, "add", "-A")
        zusatz = []
        if grund is not None:
            zusatz += ["--trailer", f"Aenderungsgrund: {grund}"]
        if freigabe is not None:
            zusatz += ["--trailer", f"Freigegeben-von: {freigabe}"]
        git(self.pfad, "commit", "-q", "-m", "Dokument eingereicht", *zusatz, env=env)
        return git(self.pfad, "rev-parse", "HEAD")[1]

    def einreichen(self, *optionen, env=None):
        """Gibt (angenommen, Meldung) zurück."""
        code, text = git(self.pfad, "push", *optionen, "origin", "main", erwartet=None, env=env)
        return code == 0, text
