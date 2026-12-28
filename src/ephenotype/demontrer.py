"""Rejoue la demonstration depuis une copie propre (git archive), jamais dans le depot.

Source de la demonstration : EPHENOTYPE.yml au tag donne (n'importe qui, un pipeline), ou les reponses
de l'auteur avant le sceau. `{python}` designe l'interpreteur, pour qu'une commande marche partout.
Le code rejoue est celui d'un tiers : son environnement ne recoit aucune variable secrete, mais seul un
conteneur jetable l'isole vraiment.
"""
from __future__ import annotations

import io
import os
import pathlib
import subprocess
import sys
import tarfile
import tempfile

import yaml

from .outils import TRACE, Refus, git

TRANSMISES = {"PATH", "HOME", "LANG", "LC_ALL", "TMPDIR", "TEMP", "TMP", "SYSTEMROOT", "SYSTEMDRIVE", "COMSPEC", "PATHEXT", "WINDIR",
              "USERPROFILE", "APPDATA", "LOCALAPPDATA", "PROGRAMFILES", "PROGRAMDATA", "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE"}


def version_scellee(depot, tag: str) -> dict:
    trace = yaml.safe_load(git(depot, "show", f"{tag}^{{commit}}:{TRACE}"))
    v = next((x for x in trace["versions"] if x["tag_date"]["tag"] == tag), None)
    if v is None:
        raise Refus(f"{TRACE} ne decrit pas le tag {tag}")
    return {**v, "oeuvre": trace["oeuvre"], "licence": trace["licence"]}


def demontrer(depot, tag: str | None = None, installer: bool = False, delai: int = 600) -> dict:
    if tag:
        d = version_scellee(depot, tag)["genotype"]["demonstration"]
    else:                                                # avant le sceau : les reponses de l'auteur
        from . import reponses
        d = reponses.valeurs(depot)["demonstration"]
    if not d:
        raise Refus("aucune demonstration declaree")
    ref = f"{tag}^{{commit}}" if tag else "HEAD"
    brut = subprocess.run(["git", "-C", str(depot), "archive", ref], capture_output=True, check=True, timeout=300).stdout
    env = {k: v for k, v in os.environ.items() if k.upper() in TRANSMISES}
    env.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    resultats = []
    with tempfile.TemporaryDirectory(prefix="ephen-", ignore_cleanup_errors=True) as tmp:
        copie, python = pathlib.Path(tmp) / "copie", sys.executable
        tarfile.open(fileobj=io.BytesIO(brut)).extractall(copie, filter="data")
        etapes = list(d["commandes"])
        if installer and d.get("installation"):          # environnement neuf, sans toucher au poste
            subprocess.run([sys.executable, "-m", "venv", str(pathlib.Path(tmp) / "venv")], check=True, timeout=delai)
            python = str(pathlib.Path(tmp) / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
            etapes = list(d["installation"]) + etapes
        for c in etapes:
            r = subprocess.run(c.replace("{python}", f'"{python}"'), shell=True, cwd=copie, capture_output=True, timeout=delai, env=env)
            resultats.append((c, r.returncode, (r.stdout + r.stderr).decode("utf-8", errors="replace")))
            if r.returncode:
                break
    sortie = "\n".join(s for _, _, s in resultats)
    absents = [a for a in d["attendu"] if a not in sortie]
    codes = [(c, k) for c, k, _ in resultats if k]
    return {"conforme": not absents and not codes, "sommet": git(depot, "rev-parse", ref).strip(), "systeme": f"{sys.platform}, Python {sys.version.split()[0]}",
            "commandes": [c for c, _, _ in resultats], "attendu": d["attendu"], "absents": absents, "echecs": codes,
            "fin": sortie[-600:] if absents or codes else ""}
