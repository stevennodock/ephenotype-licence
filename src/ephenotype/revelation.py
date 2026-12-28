"""Controler un engagement et sa revelation. Deux fichiers suffisent : ni depot, ni compte, ni auteur."""
from __future__ import annotations

import base64
import hashlib
import json
import pathlib
import subprocess
import tempfile

from .tampons import horodatage as h, rfc3161

FORMAT, FORMAT_R, ESPACE = "ephen-engagement/1", "ephen-revelation/1", "ephen-revelation"


def canon(o) -> bytes:
    return json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _feuille(sel: str, element: dict) -> bytes:
    return hashlib.sha256(b"\0" + bytes.fromhex(sel) + canon(element)).digest()


def _noeud(g: bytes, d: bytes) -> bytes:
    return hashlib.sha256(b"\1" + g + d).digest()


def _noyau(eng: dict) -> bytes:
    return hashlib.sha256(canon({k: eng[k] for k in ("format", "racine", "pas_avant")})).digest()


def controler_temps(eng: dict, reseau=h.http) -> dict:
    e, pb = _noyau(eng), []
    pa = h.verifier_pas_avant(h.lire_pas_avant(f"{h.CLE}: {eng['pas_avant']}"), reseau)
    if pa["etat"] == "contredit":
        pb.append("pas-avant contredit par drand")
    hautes = []
    for j in eng.get("tsa") or []:
        v = rfc3161.verifier(base64.b64decode(j["jeton"]), e, j.get("nonce"))
        if v["etat"] == "invalide":
            pb.append(f"jeton invalide : {j['url']}")
        elif v["etat"] == "valide":
            hautes.append(v["heure"])
    bloc = None
    if eng.get("ots"):
        BBHA, *_ = h._ots()
        d = h._deserialiser(base64.b64decode(eng["ots"]))
        if d.file_digest != e:
            pb.append("la preuve OpenTimestamps porte sur autre chose")
        for m, a in sorted(((m, a.height) for m, a in d.timestamp.all_attestations() if isinstance(a, BBHA)), key=lambda x: x[1])[:1]:
            b = h._bloc(a, reseau)
            if b and bytes.fromhex(b["merkle_root"])[::-1] == m:
                bloc = a
                hautes.append(h._iso(b["timestamp"]))
            elif b:
                pb.append("racine de bloc Bitcoin differente")
    haute = min(hautes) if hautes else None
    if haute and pa["heure"] and pa["heure"] > haute:
        pb.append("les deux bornes se contredisent")
    verdict = ("altere" if pb else "partiel" if pa["etat"] != "confirme" or not haute else "prouve" if bloc else "atteste")
    return {"verdict": verdict, "fenetre": [pa["heure"], haute], "problemes": pb}


def verifier(engagement, revelation, reseau=h.http) -> dict:
    """N'a besoin que des deux fichiers : ni depot, ni compte, ni auteur."""
    eng, r = (json.loads(pathlib.Path(f).read_text(encoding="utf-8")) for f in (engagement, revelation))
    c, cle = [("meme racine", eng["racine"] == r["racine"], eng["racine"][:16])], None
    for x in r["elements"]:
        n = _feuille(x["sel"], x["element"])
        for cote, v in x["chemin"]:
            n = _noeud(bytes.fromhex(v), n) if cote == "g" else _noeud(n, bytes.fromhex(v))
        c.append((f"engage : {x['element']['nom']}", n.hex() == eng["racine"], str(x["element"]["valeur"])[:90]))
        if x["element"]["nom"] == "cle_publique":
            cle = x["element"]["valeur"]
    if cle and cle.startswith("ssh-"):
        with tempfile.TemporaryDirectory() as tmp:
            s, a = pathlib.Path(tmp) / "s", pathlib.Path(tmp) / "a"
            s.write_text(r.get("signature", ""), encoding="utf-8", newline="\n")
            a.write_text(f"auteur {cle}\n", encoding="utf-8", newline="\n")
            p = subprocess.run(["ssh-keygen", "-q", "-Y", "verify", "-f", str(a), "-I", "auteur", "-n", ESPACE, "-s", str(s)],
                               input=canon({k: v for k, v in r.items() if k != "signature"}), capture_output=True)
        c.append(("signee par la cle engagee", p.returncode == 0, cle[:40]))
    else:
        c.append(("signature", True, "AUCUNE cle engagee : seule la possession du secret est etablie"))
    t = controler_temps(eng, reseau)
    c.append(("tampons temporels", t["verdict"] in ("prouve", "atteste"), f"{t['verdict']}, fenetre {t['fenetre'][0]} .. {t['fenetre'][1]}"))
    return {"conforme": all(x[1] for x in c), "controles": c, "partielle": r["partielle"], **t}


def _revele(revelation) -> dict:
    return {x["element"]["nom"]: x["element"]["valeur"] for x in json.loads(pathlib.Path(revelation).read_text(encoding="utf-8"))["elements"]}


def ascendance(depot, revelation, ref: str) -> bool:
    """Le sommet engage appartient-il a l'histoire de la version publiee ?"""
    s = _revele(revelation).get("sommet")
    return s is None or subprocess.run(["git", "-C", str(depot), "merge-base", "--is-ancestor", s, ref], capture_output=True).returncode == 0
