"""Les textes de reference de la licence, un par version."""
from __future__ import annotations

import pathlib

from . import SPDX
from .outils import Refus

TEXTES = pathlib.Path(__file__).with_name("textes")


def texte(spdx: str = SPDX, langue: str = "") -> pathlib.Path:
    """Le texte de reference de cette version : un ancien tag se compare a SON texte."""
    f = TEXTES / f"LICENCE-EPHENOTYPE-{spdx.rpartition('-')[2]}{langue}.md"
    if not f.exists():
        raise Refus(f"texte de reference inconnu : {spdx}")
    return f
