"""Verifier une version scellee, sans rien demander a l'auteur ni a l'hebergeur."""
from __future__ import annotations

import pathlib
import subprocess
import tempfile

from .demontrer import version_scellee
from .outils import LICENCE, LICENCE_EN, git
from .reference import texte as reference
from .tampons import horodatage as h


def _signature(depot, tag: str, cle: str) -> tuple[bool, str]:
    if not cle:
        return False, "aucune cle dans la trace"
    if cle.startswith("gpg:"):
        r = subprocess.run(["git", "-C", str(depot), "verify-tag", "--raw", tag], capture_output=True)
        s = r.stderr.decode(errors="replace")
        return r.returncode == 0 and cle[4:].upper()[-16:] in s, "cle GPG (elle doit etre dans votre trousseau)"
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "signataires"
        f.write_text(f"* {cle}\n", encoding="utf-8", newline="\n")
        r = subprocess.run(["git", "-C", str(depot), "-c", "gpg.format=ssh", "-c", f"gpg.ssh.allowedSignersFile={f.as_posix()}",
                            "verify-tag", tag], capture_output=True)
    return r.returncode == 0, "cle ssh inscrite dans la trace"


def verifier(depot, tag: str, archive=None, reseau=h.http) -> dict:
    sha = git(depot, "rev-parse", f"{tag}^{{commit}}").strip()
    v = version_scellee(depot, tag)
    c = []
    ok, detail = _signature(depot, tag, v["ephenotype"]["origine"]["cle_publique"])
    c.append(("signature du tag", ok, detail))
    texte = git(depot, "show", f"{sha}:{LICENCE}").replace("\r\n", "\n")
    c.append(("texte de licence non modifie", texte == reference(v["licence"]).read_text(encoding="utf-8"), "compare au texte de reference"))
    c.append(("traduction anglaise non modifiee", git(depot, "show", f"{sha}:{LICENCE_EN}").replace("\r\n", "\n")
              == reference(v["licence"], ".en").read_text(encoding="utf-8"), "pour information ; la version francaise fait foi"))
    parents = git(depot, "rev-list", "--parents", "-n", "1", sha).split()[1:]
    c.append(("trace attachee a l'historique", v["genotype"]["historique"]["sommet"] in parents, "sommet decrit = parent du sceau"))
    t = h.verifier(depot, sha, reseau)
    c.append(("tampons temporels", t["verdict"] in ("prouve", "atteste"), f"{t['verdict']}, fenetre {t['fenetre'][0]} .. {t['fenetre'][1]}"))
    couvert = {}                                          # texte revendique -> plus ancien pas-apres
    for e in v.get("engagements") or []:
        from . import revelation
        with tempfile.TemporaryDirectory() as tmp:
            d = [pathlib.Path(tmp) / n for n in ("e.json", "r.json")]
            for f, n in zip(d, ("engagement", "revelation")):
                f.write_text(git(depot, "show", f"{sha}:{e[n]}"), encoding="utf-8", newline="\n")
            r = revelation.verifier(*d, reseau)
            revele = revelation._revele(d[1])
            ok = (r["conforme"] and revelation.ascendance(depot, d[1], sha) and bool(t["fenetre"][1] and r["fenetre"][1] <= t["fenetre"][1])
                  and revele.get("cle_publique") == v["ephenotype"]["origine"]["cle_publique"])
        c.append((f"engagement {e['racine'][:12]}", ok, f"{r['verdict']}, fenetre {r['fenetre'][0]} .. {r['fenetre'][1]} ; "
                  + ("engage aussi l'historique publie" if "sommet" in revele else "date les textes, pas l'historique")))
        if ok:
            for n, x in revele.items():
                if n.startswith("revendication"):
                    couvert[x] = min(couvert.get(x, "9"), r["fenetre"][1])
            for x in revele.get("precisions") or []:
                d = couvert.setdefault("precisions", {})
                d[x] = min(d.get(x, "9"), r["fenetre"][1])
    if v.get("engagements"):                              # informe : une reformulation ne beneficie pas de la date
        for n, x in [("definition de l'oeuvre", v["revendication_phenotypique"])] + [(f"revendication {i}", x) for i, x in enumerate(v["revendications"], 1)]:
            c.append((n, True, f"texte engage le {couvert[x]}" if x in couvert else "NON couverte par un engagement : datee du tag"))
        for i, x in enumerate(v.get("precisions") or [], 1):
            j = couvert.get("precisions", {}).get(x)
            c.append((f"precision {i}", True, f"texte engage le {j}" if j else "NON couverte par un engagement : datee du tag"))
    p = v["ephenotype"]["origine"]["acte_de_presence"]
    if p:
        c.append(("presence anterieure au sceau", bool(p["fenetre"][1] and t["fenetre"][1] and p["fenetre"][1] <= t["fenetre"][1]),
                  f"{p['fenetre'][0]} .. {p['fenetre'][1]} ; {p.get('portee', 'portee non precisee')}"))
        if archive:
            from .presence import controler
            a = controler(archive)
            c.append(("archive de presence", a["sha256"] == p["archive_sha256"] and a["etat"] in ("PROUVE", "ATTESTE"), a["etat"]))
    return {"tag": tag, "commit": sha, "essai": "essai" in v, "conforme": all(x[1] for x in c), "controles": c,
            "fenetre": t["fenetre"], "verdict_temps": t["verdict"], "version": v, "oeuvre": v["oeuvre"]}
