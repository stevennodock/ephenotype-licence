"""Verifier un jeton RFC 3161 contre des racines epinglees."""
from __future__ import annotations
import datetime as _dt
import hashlib
from pathlib import Path
from asn1crypto import algos, cms, core, pem, tsp, x509
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa
from cryptography.hazmat.primitives.serialization import load_der_public_key
RACINES = Path(__file__).with_name("tsa_racines")
_HASHES = {"sha1": hashes.SHA1, "sha224": hashes.SHA224, "sha256": hashes.SHA256,
           "sha384": hashes.SHA384, "sha512": hashes.SHA512}


def racines() -> list[x509.Certificate]:
    out = []
    for p in sorted(RACINES.glob("*.pem")):
        for _t, _h, der in pem.unarmor(p.read_bytes(), multiple=True):
            out.append(x509.Certificate.load(der))
    return out


def _cn(nom: x509.Name) -> str:
    d = nom.native or {}
    return str(d.get("common_name") or nom.human_friendly)


def _hash(nom: str) -> hashes.HashAlgorithm:
    cls = _HASHES.get(nom)
    if cls is None:
        raise ValueError(f"algorithme d'empreinte non gere : {nom}")
    return cls()


def _verifier_signature(cert: x509.Certificate, algo: str, h: str, donnees: bytes, signature: bytes) -> None:
    pub = load_der_public_key(cert.public_key.dump())
    hh = _hash(h)
    if isinstance(pub, rsa.RSAPublicKey):
        if algo == "rsassa_pss":
            pub.verify(signature, donnees, padding.PSS(mgf=padding.MGF1(hh), salt_length=hh.digest_size), hh)
        else:
            pub.verify(signature, donnees, padding.PKCS1v15(), hh)
    elif isinstance(pub, ec.EllipticCurvePublicKey):
        pub.verify(signature, donnees, ec.ECDSA(hh))
    else:
        raise ValueError("type de cle non gere")


def _signe_par(cert: x509.Certificate, emetteur: x509.Certificate) -> bool:
    try:
        alg = cert["signature_algorithm"]
        _verifier_signature(emetteur, alg.signature_algo, alg.hash_algo,
                            cert["tbs_certificate"].dump(), cert["signature_value"].native)
        return True
    except (InvalidSignature, ValueError):
        return False


def _valide_le(cert: x509.Certificate, a: _dt.datetime) -> bool:
    v = cert["tbs_certificate"]["validity"]
    return v["not_before"].native <= a <= v["not_after"].native


def _chaine(signataire, embarques, epingles, a) -> x509.Certificate | None:
    courant = signataire
    for _ in range(4):
        for r in epingles:
            if r.subject == courant.issuer and _signe_par(courant, r):
                return r if _valide_le(r, a) else None
        suivant = next((c for c in embarques if c.subject == courant.issuer and c.sha256 != courant.sha256
                        and _signe_par(courant, c)), None)
        if suivant is None or not _valide_le(suivant, a):
            return None
        courant = suivant
    return None


def _signataire(si: cms.SignerInfo, certs: list[x509.Certificate]):
    sid = si["sid"]
    if sid.name == "issuer_and_serial_number":
        em, serie = sid.chosen["issuer"], sid.chosen["serial_number"].native
        return next((c for c in certs if c.issuer == em and c.serial_number == serie), None)
    ski = sid.chosen.native
    return next((c for c in certs if c.key_identifier == ski), None)


def verifier(reponse: bytes | None, empreinte_sha256: bytes, nonce: int | None = None,
             epingles: list[x509.Certificate] | None = None) -> dict:
    """{"etat": valide|non-reconnu|invalide|absent, "heure", "autorite", "problemes"}."""
    if not reponse:
        return {"etat": "absent", "heure": None, "autorite": None, "problemes": []}
    pb: list[str] = []
    try:
        r = tsp.TimeStampResp.load(reponse)
        statut = r["status"]["status"].native
        if statut not in ("granted", "granted_with_mods"):
            return {"etat": "invalide", "heure": None, "autorite": None, "problemes": [f"refus de l'autorite ({statut})"]}
        jeton = r["time_stamp_token"]
        signe: cms.SignedData = jeton["content"]
        encap = signe["encap_content_info"]
        if encap["content_type"].native != "tst_info":
            raise ValueError("jeton sans TSTInfo")
        octets = encap["content"].contents
        info: tsp.TSTInfo = encap["content"].parsed
        si: cms.SignerInfo = signe["signer_infos"][0]
    except Exception as e:  # noqa: BLE001
        return {"etat": "invalide", "heure": None, "autorite": None, "problemes": [f"jeton illisible : {e}"]}

    imp = info["message_imprint"]
    if imp["hash_algorithm"]["algorithm"].native != "sha256":
        pb.append("empreinte du jeton non SHA-256")
    if imp["hashed_message"].native != empreinte_sha256:
        pb.append("le jeton ne porte pas sur CE commit (empreinte differente)")
    if nonce is not None and (info["nonce"].native if info["nonce"] is not None else None) != nonce:
        pb.append("nonce different de celui de la demande (rejeu ?)")

    heure: _dt.datetime = info["gen_time"].native
    certs = [c.chosen for c in (signe["certificates"] or []) if c.name == "certificate"]
    sig = _signataire(si, certs)
    racine = None
    if sig is None:
        pb.append("certificat du signataire absent du jeton")
    else:
        dn = si["digest_algorithm"]["algorithm"].native
        attrs = si["signed_attrs"]
        md = next((a["values"][0].native for a in attrs if a["type"].native == "message_digest"), None)
        if md is None or md != hashlib.new(dn, octets).digest():
            pb.append("attribut messageDigest incoherent avec le TSTInfo")
        try:
            alg = si["signature_algorithm"]
            try:
                hn = alg.hash_algo
            except (ValueError, AttributeError):
                hn = dn
            _verifier_signature(sig, alg.signature_algo, hn, attrs.untag().dump(force=True), si["signature"].native)
        except (InvalidSignature, ValueError) as e:
            pb.append(f"signature du jeton invalide : {e or e.__class__.__name__}")
        if not _valide_le(sig, heure):
            pb.append("certificat du signataire hors validite a l'heure du jeton")
        if "time_stamping" not in (sig.extended_key_usage_value.native if sig.extended_key_usage_value else []):
            pb.append("le certificat signataire n'est pas habilite a horodater (usage etendu timeStamping absent)")
        racine = _chaine(sig, certs, epingles if epingles is not None else racines(), heure)

    res = {"heure": heure.astimezone(_dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "autorite": _cn(sig.subject) if sig is not None else "?",
           "racine": _cn(racine.subject) if racine is not None else None, "problemes": pb}
    if pb:
        return {"etat": "invalide", **res}
    if racine is None:
        return {"etat": "non-reconnu", **res}
    return {"etat": "valide", **res}
