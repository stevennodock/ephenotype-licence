"""Hors ligne : drand et les autorites sont remplaces quand il le faut."""
import json
import pathlib
import re

import pytest

from ephenotype import revelation as R
from ephenotype.reference import texte
from ephenotype.tampons import horodatage as h

RACINE = pathlib.Path(__file__).parents[1]
EXEMPLE = [RACINE / "exemple" / n for n in ("engagement.json", "revelation.json")]


@pytest.fixture(autouse=True)
def sans_reseau(monkeypatch):
    vrai = h.lire_pas_avant(f"{h.CLE}: {json.loads(EXEMPLE[0].read_text(encoding='utf-8'))['pas_avant']}")
    monkeypatch.setattr(h, "verifier_pas_avant", lambda p, r: {"etat": "confirme" if p == vrai else "contredit", "heure": "2026-01-01T00:00:00Z"})
    monkeypatch.setattr(h, "_bloc", lambda *a: None)


def test_exemple_conforme():
    v = R.verifier(*EXEMPLE)
    assert v["conforme"] and v["verdict"] == "atteste", v


@pytest.mark.parametrize("champ", ["valeur", "sel", "signature", "partielle", "racine", "pas_avant", "tsa"])
def test_toute_modification_se_voit(tmp_path, champ):
    e, r = (json.loads(f.read_text(encoding="utf-8")) for f in EXEMPLE)
    if champ == "valeur": r["elements"][0]["element"]["valeur"] = "autre"
    elif champ == "sel": r["elements"][0]["sel"] = "00" * 32
    elif champ == "signature": r.pop("signature")
    elif champ == "partielle": r["partielle"] = not r["partielle"]
    elif champ == "racine": e["racine"] = r["racine"] = "00" * 32
    elif champ == "pas_avant": e["pas_avant"] = re.sub(r"tour=\d+", "tour=1", e["pas_avant"])
    else: e["tsa"] = []
    f = [tmp_path / "e.json", tmp_path / "r.json"]
    for x, y in zip(f, (e, r)):
        x.write_text(json.dumps(y), encoding="utf-8")
    assert not R.verifier(*f)["conforme"]


def test_textes_identiques_a_ceux_du_verificateur():
    for suffixe in ("", ".en"):
        assert (RACINE / f"LICENCE-EPHENOTYPE{suffixe}.md").read_bytes().replace(b"\r\n", b"\n") == texte(langue=suffixe).read_bytes().replace(b"\r\n", b"\n")


def test_json_pour_agent(capsys, tmp_path):
    from ephenotype.cli import main
    assert main(["revelation", *map(str, EXEMPLE), "--format", "json"]) == 0
    d = json.loads(capsys.readouterr().out)
    assert d["conforme"] and d["code"] == 0 and d["controles"] and "Ne prouve ni" in d["limite"]
    assert main(["verifier", str(tmp_path), "absent", "--format", "json"]) == 2
    d = json.loads(capsys.readouterr().out)
    assert d["code"] == 2 and d["erreur"] and not d["conforme"]
