"""Rapport d'une version : chaque affirmation porte son TYPE de preuve. Jamais un verdict de verite."""
from __future__ import annotations

import json
import pathlib


def rapport(v: dict, demonstration: dict | None, constat: dict | None) -> str:
    x = v["version"]
    l = [f"# {v['oeuvre']} {x['version']} — rapport de vérification", ""]
    if v["essai"]:
        l += ["> **ESSAI — réponses non validées par l'auteur, sans valeur.**", ""]
    l += [f"Tag `{v['tag']}`, commit `{v['commit'][:12]}`. Fenêtre de temps : {v['fenetre'][0]} à {v['fenetre'][1]} ({v['verdict_temps']}).", "",
          "Ce rapport dit ce qui a été contrôlé et comment. Il ne dit pas que l'œuvre est vraie, bonne ou sûre.", "",
          "## Calculé par la machine", "", "| Contrôle | Résultat | Détail |", "|---|---|---|"]
    l += [f"| {n} | {'conforme' if ok else '**ÉCART**'} | {str(d).replace('|', '/')} |" for n, ok, d in v["controles"]]
    if demonstration is None:
        l.append("| démonstration | non rejouée | — |")
    else:
        meme = demonstration["sommet"] == v["commit"]
        l.append(f"| démonstration | {'conforme' if demonstration['conforme'] and meme else '**ÉCART**'} | "
                 + (f"rejouée sous {demonstration['systeme']}" if meme else "porte sur un autre commit") + " |")
    l += ["", "## Constaté par une personne", ""]
    l += ([f"- {constat['par']}, le {constat['quand']} : {constat['quoi']}"] if constat else ["Aucun constat humain."])
    reels = [a for a in x["attestations"] if isinstance(a, dict) and a.get("type") == "reel"]
    l += ["", "## Éprouvé dans le réel", ""] + ([f"- {a.get('par')} : {a.get('quoi')}" for a in reels] or ["Aucun essai réel déclaré."])
    l += ["", "## À juger par le lecteur", "", f"Définition de l'œuvre : {x['revendication_phenotypique']}", "", "Revendications :", ""] + [f"- {r}" for r in x["revendications"]]
    l += ["", "Limites déclarées par l'auteur :", ""] + [f"- {r}" for r in x["ephenotype"]["contexte"]["limites"]]
    return "\n".join(l) + "\n"


def lire_json(f):
    return json.loads(pathlib.Path(f).read_text(encoding="utf-8")) if f and pathlib.Path(f).exists() else None
