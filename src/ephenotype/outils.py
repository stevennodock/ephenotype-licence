"""Acces git et noms des fichiers."""
from __future__ import annotations
import os
import subprocess
LICENCE_EN, NOTICE_EN = "LICENSE.en.md", "NOTICE-EPHENOTYPE.en.md"
TRACE = "EPHENOTYPE.yml"
LICENCE = "LICENSE"


class Refus(RuntimeError):
    """Une condition n'est pas remplie : on s'arrete en disant laquelle."""


def git(depot, *args, entree: bytes | None = None, ok=(0,), env: dict | None = None) -> str:
    r = subprocess.run(["git", "-C", str(depot), *args], input=entree, capture_output=True, timeout=180,
                       env={**os.environ, **env} if env else None)
    if r.returncode not in ok:
        raise Refus(f"git {' '.join(args[:3])} : {r.stderr.decode(errors='replace').strip()}")
    return r.stdout.decode("utf-8", errors="replace")
