from pathlib import Path
from typing import Dict, Any, List
from app.services.c2pa_service import c2pa_service

def check_provenance(file_path: Path, metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Content Provenance & C2PA Inspection Engine.
    Uses official c2pa-python SDK for cryptographic signature validation,
    claims extraction, assertion checking, and content binding verification.
    """
    res = c2pa_service.verify_c2pa(file_path)
    status = res["status"]
    has_manifest = res["manifest_present"]

    findings = []
    if status == "SIGNATURE_VALID":
        desc = f"Cryptographically valid C2PA manifest verified. Signer: '{res.get('signer') or 'C2PA Certificate Authority'}', Issuer: '{res.get('issuer') or 'Known CA'}'."
        findings.append({
            "type": "C2PA_SIGNATURE_VALIDATED",
            "severity": "LOW",
            "title": "Valid C2PA Provenance Signature",
            "description": desc
        })
    elif status == "SIGNATURE_INVALID":
        desc = f"C2PA manifest signature validation failed or was tampered. Errors: {res.get('validation_errors')}"
        findings.append({
            "type": "C2PA_SIGNATURE_INVALID",
            "severity": "HIGH",
            "title": "Invalid C2PA Signature / Tampering Detected",
            "description": desc
        })
    elif status == "MANIFEST_FOUND_SIGNATURE_UNVERIFIED":
        desc = "Manifest presence detected; cryptographic signature unverified."
        findings.append({
            "type": "PROVENANCE_MANIFEST_DETECTED",
            "severity": "LOW",
            "title": "C2PA Manifest Header Identified",
            "description": desc
        })
    else:
        desc = "Original capture device C2PA provenance manifest unavailable. Missing provenance represents an un-verified origin, not proof of digital manipulation."
        findings.append({
            "type": "PROVENANCE_UNVERIFIED",
            "severity": "LOW",
            "title": "Trusted Provenance Manifest Unavailable",
            "description": desc
        })

    return {
        "provenanceStatus": status,
        "hasC2PA": has_manifest,
        "description": desc,
        "c2paDetails": res,
        "findings": findings
    }
