"""Verifier les tampons temporels d'un commit : drand (pas-avant), RFC 3161 et Bitcoin (pas-apres)."""
from __future__ import annotations
import base64
import datetime as _dt
import hashlib
import json
import pathlib
import subprocess
import urllib.request
from typing import Callable, Optional
NOTES = "refs/notes/horodatage"
CLE = "Pas-avant"
CHAINES = {   # chaines drand connues : hash -> (nom, genese, periode)
    "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971": ("quicknet", 1692803367, 3),
}
RELAIS = ["https://api.drand.sh", "https://api2.drand.sh", "https://api3.drand.sh", "https://drand.cloudflare.com"]
EXPLORATEURS = ["https://blockstream.info/api", "https://mempool.space/api"]


def http(methode: str, url: str, corps: bytes | None = None, timeout: float = 8.0,
         entetes: dict | None = None) -> Optional[bytes]:
    try:
        req = urllib.request.Request(url, data=corps, method=methode,
                                     headers={"User-Agent": "ephenotype-verificateur", **(entetes or {})})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read() if r.status == 200 else None
    except Exception:  # noqa: BLE001 — relais/calendrier suivant
        return None
Http = Callable[..., Optional[bytes]]


def _git(depot: pathlib.Path, *args: str, entree: bytes | None = None, accepter=(0,)) -> bytes:
    r = subprocess.run(["git", "-C", str(depot), *args], input=entree, capture_output=True, timeout=60)
    if r.returncode not in accepter:
        raise RuntimeError(f"git {' '.join(args)} : {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def _iso(epoch: float) -> str:
    return _dt.datetime.fromtimestamp(epoch, _dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def lire_pas_avant(message: str) -> Optional[dict]:
    for ligne in reversed(message.splitlines()):
        if ligne.startswith(f"{CLE}:"):
            champs = dict(x.split("=", 1) for x in ligne.split()[2:] if "=" in x)
            prefixe = ligne.split()[1].split(":", 1)[1]
            chaine = next((h for h in CHAINES if h.startswith(prefixe)), None)
            try:
                return {"chaine": chaine, "tour": int(champs["tour"]), "alea": champs["alea"].lower()}
            except (KeyError, ValueError):
                return {"chaine": chaine, "tour": None, "alea": None}
    return None


def verifier_pas_avant(pa: dict, reseau: Http = http) -> dict:
    if not pa or pa.get("chaine") not in CHAINES or pa.get("tour") is None:
        return {"etat": "illisible", "heure": None}
    nom, genese, periode = CHAINES[pa["chaine"]]
    heure = _iso(genese + (pa["tour"] - 1) * periode)
    for relais in RELAIS:
        d = reseau("GET", f"{relais}/{pa['chaine']}/public/{pa['tour']}")
        if not d:
            continue
        try:
            j = json.loads(d)
        except ValueError:
            continue
        sig_ok = hashlib.sha256(bytes.fromhex(j.get("signature", ""))).hexdigest() == j.get("randomness")
        if j.get("randomness", "").lower() == pa["alea"] and sig_ok:
            return {"etat": "confirme", "heure": heure, "chaine": nom, "relais": relais}
        return {"etat": "contredit", "heure": heure, "chaine": nom,
                "detail": f"l'alea inscrit n'est pas celui publie par drand pour le tour {pa['tour']}"}
    return {"etat": "non-controle", "heure": heure, "chaine": nom, "detail": "relais drand injoignables"}


def condense(depot: pathlib.Path, commit: str) -> bytes:
    """SHA-256 de l'objet commit brut (en-tete, arbre, parents, auteur, message)."""
    return hashlib.sha256(_git(depot, "cat-file", "commit", commit)).digest()


def _ots():
    try:
        from opentimestamps.core.notary import BitcoinBlockHeaderAttestation, PendingAttestation
        from opentimestamps.core.op import OpSHA256
        from opentimestamps.core.serialize import BytesDeserializationContext, BytesSerializationContext
        from opentimestamps.core.timestamp import DetachedTimestampFile, Timestamp
    except ImportError as e:   # pragma: no cover
        raise RuntimeError("bibliotheque « opentimestamps » absente : pip install opentimestamps") from e
    return (BitcoinBlockHeaderAttestation, PendingAttestation, OpSHA256,
            BytesDeserializationContext, BytesSerializationContext, DetachedTimestampFile, Timestamp)


def _deserialiser(b: bytes):
    _, _, _, BDC, _, DTF, _ = _ots()
    return DTF.deserialize(BDC(b))


def lire_note(depot: pathlib.Path, commit: str) -> Optional[dict]:
    b = _git(depot, "notes", "--ref", NOTES, "show", commit, accepter=(0, 1))
    try:
        return json.loads(b) if b.strip() else None
    except ValueError:
        return None


def verifier_tsa(depot: pathlib.Path, commit: str) -> dict:
    """Borne haute la plus ancienne parmi les jetons VALIDES ; un jeton qui contredit le commit = alteration."""
    from . import rfc3161
    note = lire_note(depot, commit) or {}
    jetons = note.get("tsa") or []
    if not jetons:
        return {"etat": "sans-jeton", "heure": None, "autorites": []}
    empreinte = condense(depot, commit)
    vus = []
    for j in jetons:
        v = rfc3161.verifier(base64.b64decode(j["jeton"]), empreinte, j.get("nonce"))
        vus.append({"url": j["url"], **v})
    if any(v["etat"] == "invalide" for v in vus):
        return {"etat": "contredit", "heure": None, "autorites": vus,
                "detail": "; ".join(p for v in vus for p in v.get("problemes", []))}
    valides = sorted(v["heure"] for v in vus if v["etat"] == "valide")
    if valides:
        return {"etat": "valide", "heure": valides[0], "autorites": vus}
    return {"etat": "non-reconnu", "heure": None, "autorites": vus}


def _bloc(hauteur: int, reseau: Http) -> Optional[dict]:
    for base in EXPLORATEURS:
        h = reseau("GET", f"{base}/block-height/{hauteur}")
        if not h:
            continue
        b = reseau("GET", f"{base}/block/{h.decode().strip()}")
        if not b:
            continue
        try:
            j = json.loads(b)
            return {"merkle_root": j["merkle_root"], "timestamp": int(j["timestamp"])}
        except (ValueError, KeyError):
            continue
    return None


def verifier_pas_apres(depot: pathlib.Path, commit: str, reseau: Http = http) -> dict:
    BBHA, Pending, *_ = _ots()
    note = lire_note(depot, commit)
    if not note or not note.get("ots"):
        return {"etat": "sans-preuve", "heure": None}
    try:
        detache = _deserialiser(base64.b64decode(note["ots"]))
    except Exception as e:  # noqa: BLE001
        return {"etat": "illisible", "heure": None, "detail": str(e)}
    if detache.file_digest != condense(depot, commit):
        return {"etat": "contredit", "heure": None,
                "detail": "la preuve ne porte pas sur CE commit (historique reecrit ?)"}
    ancres = sorted(((m, a.height) for m, a in detache.timestamp.all_attestations()
                     if isinstance(a, BBHA)), key=lambda x: x[1])
    if not ancres:
        cals = sorted({a.uri for _, a in detache.timestamp.all_attestations() if isinstance(a, Pending)})
        return {"etat": "en-attente", "heure": None, "calendriers": cals}
    msg, hauteur = ancres[0]
    bloc = _bloc(hauteur, reseau)
    if bloc is None:
        return {"etat": "non-controle", "heure": None, "bloc": hauteur, "detail": "explorateurs injoignables"}
    if bytes.fromhex(bloc["merkle_root"])[::-1] != msg:
        return {"etat": "contredit", "heure": None, "bloc": hauteur, "detail": "racine de Merkle differente"}
    return {"etat": "confirme", "heure": _iso(bloc["timestamp"]), "bloc": hauteur}


def verifier(depot: str | pathlib.Path, commit: str = "HEAD", reseau: Http = http) -> dict:
    depot = pathlib.Path(depot)
    sha = _git(depot, "rev-parse", commit).decode().strip()
    message = _git(depot, "log", "-1", "--format=%B", sha).decode(errors="replace")
    pa = lire_pas_avant(message)
    avant = verifier_pas_avant(pa, reseau) if pa else {"etat": "absent", "heure": None}
    apres = verifier_pas_apres(depot, sha, reseau)          # Bitcoin : sans confiance
    tsa = verifier_tsa(depot, sha)                          # RFC 3161 : immediat, avec confiance
    hautes = [h for h in (apres.get("heure"), tsa.get("heure")) if h]
    haute = min(hautes) if hautes else None                 # la borne haute la plus serree
    if "contredit" in (avant["etat"], apres["etat"], tsa["etat"]):
        verdict = "altere"
    elif avant["heure"] and haute and avant["heure"] > haute:
        verdict = "altere"
        apres["detail"] = "la borne basse est posterieure a la borne haute"
    elif avant["etat"] == "confirme" and apres["etat"] == "confirme":
        verdict = "prouve"                                  # deux bornes sans confiance
    elif avant["etat"] == "confirme" and tsa["etat"] == "valide":
        verdict = "atteste"                                 # borne haute par autorite, Bitcoin a venir
    elif avant["etat"] == "confirme" or apres["etat"] in ("confirme", "en-attente") or tsa["etat"] == "valide":
        verdict = "partiel"
    else:
        verdict = "non-horodate"
    return {"commit": sha, "verdict": verdict, "pas_avant": avant, "pas_apres": apres, "tsa": tsa,
            "fenetre": [avant.get("heure"), haute]}
