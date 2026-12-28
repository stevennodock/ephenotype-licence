"""ephenotype : verifier une oeuvre sous Licence Ephenotype. Ne modifie rien, ne signe rien."""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

from .demontrer import demontrer
from .outils import Refus
from .rapport import lire_json, rapport
from .revelation import verifier as verifier_revelation
from .verifier import verifier


def _afficher(controles) -> None:
    for nom, ok, detail in controles:
        print(f"  {'OK   ' if ok else 'ECART'} {nom} : {detail}")


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(prog="ephenotype", description=__doc__)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("verifier", help="controle signature, licence, dates et engagements d'une version")
    a.add_argument("depot"); a.add_argument("tag")
    a.add_argument("--rapport"); a.add_argument("--demonstration"); a.add_argument("--constat")
    a = s.add_parser("demontrer", help="refait le calcul. EXECUTE LE CODE DE L'OEUVRE : preferer un conteneur")
    a.add_argument("depot"); a.add_argument("--tag", required=True); a.add_argument("--json")
    a.add_argument("--installer", action="store_true", help="installe les dependances declarees dans un environnement neuf")
    a = s.add_parser("revelation", help="controle un engagement et sa revelation : deux fichiers suffisent")
    a.add_argument("engagement"); a.add_argument("revelation")
    x = p.parse_args(argv)
    try:
        if x.cmd == "demontrer":
            d = demontrer(x.depot, x.tag, x.installer)
            if x.json:
                pathlib.Path(x.json).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            print("CONFORME" if d["conforme"] else f"NON CONFORME : absents {d['absents']}, echecs {d['echecs']}\n{d['fin']}")
            return 0 if d["conforme"] else 1
        if x.cmd == "revelation":
            v = verifier_revelation(x.engagement, x.revelation)
            _afficher(v["controles"])
            print(("CONFORME" if v["conforme"] else "NON CONFORME") + (" ; revelation PARTIELLE" if v["partielle"] else ""))
            return 0 if v["conforme"] else 1
        v = verifier(x.depot, x.tag)
        if v["essai"]:
            print("ESSAI : reponses non validees par l'auteur, sans valeur")
        _afficher(v["controles"])
        demo = lire_json(x.demonstration)
        if x.rapport:
            pathlib.Path(x.rapport).write_text(rapport(v, demo, lire_json(x.constat)), encoding="utf-8")
        if x.demonstration and not (demo and demo["conforme"] and demo["sommet"] == v["commit"]):
            print("  ECART demonstration : absente, non conforme, ou d'un autre commit")
            v["conforme"] = False
        print("CONFORME" if v["conforme"] else "NON CONFORME")
        return 0 if v["conforme"] else 1
    except (Refus, OSError, KeyError, ValueError, subprocess.CalledProcessError) as e:
        print(f"REFUS : {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
