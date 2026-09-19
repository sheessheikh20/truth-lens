import uuid
import shutil
import urllib.parse
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Body
from pydantic import BaseModel

from app.utils.db import db_manager
from app.utils.hash import compute_sha256
from app.utils.magic_bytes import detect_file_type_magic
from app.services.reference_security import download_reference_file, validate_external_url, SecurityException, REF_DIR
from app.services.reference_search_service import reference_search_service
from app.services.reference_matching_service import reference_matching_service

router = APIRouter(prefix="/api/evidence", tags=["Reference Correlation Engine"])

class SearchRequest(BaseModel):
    sourceUrl: Optional[str] = None

class CompareRequest(BaseModel):
    referenceId: str

@router.post("/{evidence_id}/reference/upload")
async def upload_explicit_reference(
    evidence_id: str,
    file: UploadFile = File(...)
):
    """Uploads an explicit reference/original file and links it to suspicious evidence record."""
    evidence = db_manager.get_evidence(evidence_id)
    if not evidence:
        raise HTTPException(status_code=404, detail=f"Evidence record '{evidence_id}' not found.")

    ref_id = f"REF-{uuid.uuid4().hex[:10].upper()}"
    dest_path = REF_DIR / f"{ref_id}_{file.filename}"

    with open(dest_path, "wb") as out_f:
        shutil.copyfileobj(file.file, out_f)

    file_size = dest_path.stat().st_size
    sha256_val = compute_sha256(dest_path)
    cat, ext, magic_mime = detect_file_type_magic(dest_path)

    ref_record = {
        "referenceId": ref_id,
        "evidenceId": evidence_id,
        "sourceType": "EXPLICIT_UPLOAD",
        "sourceUrl": "EXPLICIT_FILE_UPLOAD",
        "sourceDomain": "LOCAL_INVESTIGATOR",
        "fileName": file.filename,
        "filePath": str(dest_path),
        "mimeType": magic_mime,
        "fileSize": file_size,
        "sha256": sha256_val,
        "createdAt": datetime.utcnow().isoformat() + "Z"
    }

    db_manager.insert_reference(ref_record)

    # Record tamper-evident audit event
    db_manager.insert_audit_event(
        evidence_id=evidence_id,
        action="REFERENCE_UPLOADED",
        actor="Forensic Investigator",
        status="SUCCESS",
        description=f"Explicit reference file '{file.filename}' uploaded and linked (Ref ID: {ref_id}, SHA-256: {sha256_val[:16]}...)"
    )

    return {
        "status": "SUCCESS",
        "message": "Explicit reference file uploaded successfully.",
        "reference": ref_record
    }

@router.post("/{evidence_id}/reference/search")
async def search_online_references(
    evidence_id: str,
    req: Optional[SearchRequest] = Body(None)
):
    """Triggers online reference media search for suspicious evidence record."""
    evidence = db_manager.get_evidence(evidence_id)
    if not evidence:
        raise HTTPException(status_code=404, detail=f"Evidence record '{evidence_id}' not found.")

    susp_path = Path(evidence["file_path"])
    if not susp_path.exists():
        raise HTTPException(status_code=404, detail="Suspicious evidence file not found on disk.")

    # Audit event: search started
    db_manager.insert_audit_event(
        evidence_id=evidence_id,
        action="REFERENCE_SEARCH_STARTED",
        actor="Automated Correlation Engine",
        status="SUCCESS",
        description=f"Initiated online reference media search for evidence {evidence_id}"
    )

    # Optional direct candidate download via URL
    if req and req.sourceUrl:
        try:
            ref_path, magic_mime, file_size, file_sha256 = download_reference_file(req.sourceUrl)
            ref_id = f"REF-URL-{uuid.uuid4().hex[:8].upper()}"
            domain = urllib.parse.urlparse(req.sourceUrl).hostname or "external-web.com"

            ref_record = {
                "referenceId": ref_id,
                "evidenceId": evidence_id,
                "sourceType": "ONLINE_DISCOVERED",
                "sourceUrl": req.sourceUrl,
                "sourceDomain": domain,
                "fileName": ref_path.name,
                "filePath": str(ref_path),
                "mimeType": magic_mime,
                "fileSize": file_size,
                "sha256": file_sha256,
                "createdAt": datetime.utcnow().isoformat() + "Z"
            }
            db_manager.insert_reference(ref_record)

            db_manager.insert_audit_event(
                evidence_id=evidence_id,
                action="REFERENCE_FOUND",
                actor="Reference Search Engine",
                status="SUCCESS",
                description=f"Discovered and acquired candidate online reference from {domain} (Ref ID: {ref_id})"
            )

            return {
                "status": "REFERENCE_FOUND",
                "searchStatus": "REFERENCE_FOUND",
                "message": f"Successfully retrieved candidate reference from {domain}.",
                "references": [ref_record]
            }
        except SecurityException as sec_err:
            db_manager.insert_audit_event(
                evidence_id=evidence_id,
                action="REFERENCE_SEARCH_BLOCKED",
                actor="Reference Security Sanitizer",
                status="SECURITY_ALERT",
                description=f"Blocked security violation: {sec_err}"
            )
            raise HTTPException(status_code=400, detail=str(sec_err))
        except Exception as err:
            db_manager.insert_audit_event(
                evidence_id=evidence_id,
                action="REFERENCE_SEARCH_UNAVAILABLE",
                actor="Reference Search Engine",
                status="UNAVAILABLE",
                description=f"Online reference retrieval failed: {err}"
            )
            return {
                "status": "SEARCH_UNAVAILABLE",
                "searchStatus": "SEARCH_UNAVAILABLE",
                "message": f"Online search failed: {err}",
                "candidates": []
            }

    # Pluggable Search Adapter Execution
    search_res = reference_search_service.search_online_references(
        susp_path, evidence.get("metadata", {})
    )

    status_code = search_res["searchStatus"]
    if status_code == "REFERENCE_FOUND":
        db_manager.insert_audit_event(
            evidence_id=evidence_id,
            action="REFERENCE_FOUND",
            actor="Pluggable Search Service",
            status="SUCCESS",
            description=f"Discovered {search_res['candidatesFound']} candidate reference media sources online."
        )
    else:
        db_manager.insert_audit_event(
            evidence_id=evidence_id,
            action="REFERENCE_SEARCH_UNAVAILABLE",
            actor="Pluggable Search Service",
            status="UNAVAILABLE",
            description="External reference visual search provider unavailable or returned zero results."
        )

    return {
        "status": status_code,
        "searchStatus": status_code,
        "candidatesFound": search_res.get("candidatesFound", 0),
        "candidates": search_res.get("candidates", [])
    }

@router.post("/{evidence_id}/reference/compare")
async def compare_evidence_to_reference(
    evidence_id: str,
    req: CompareRequest = Body(...)
):
    """Executes multi-dimensional comparative forensics between evidence and linked reference file."""
    evidence = db_manager.get_evidence(evidence_id)
    if not evidence:
        raise HTTPException(status_code=404, detail=f"Evidence record '{evidence_id}' not found.")

    references = db_manager.list_references_for_evidence(evidence_id)
    target_ref = next((r for r in references if r["referenceId"] == req.referenceId), None)

    if not target_ref:
        raise HTTPException(status_code=404, detail=f"Reference ID '{req.referenceId}' not linked to evidence '{evidence_id}'.")

    susp_path = Path(evidence["file_path"])
    ref_path = Path(target_ref["filePath"])

    comp_res = reference_matching_service.compare_media(susp_path, ref_path)
    comp_id = f"COMP-{uuid.uuid4().hex[:10].upper()}"

    comp_record = {
        "comparisonId": comp_id,
        "evidenceId": evidence_id,
        "referenceId": req.referenceId,
        "overallSimilarity": comp_res["overallSimilarity"],
        "matchedFrames": comp_res["matchedFrames"],
        "totalFrames": comp_res["totalFrames"],
        "perceptualSimilarity": comp_res["perceptualSimilarity"],
        "facialDivergence": comp_res["facialDivergence"],
        "temporalDivergence": comp_res["temporalDivergence"],
        "audioSimilarity": comp_res["audioSimilarity"],
        "durationDiffSec": comp_res["durationDiffSec"],
        "metadataDiffCount": comp_res["metadataDiffCount"],
        "matchLevel": comp_res["matchLevel"],
        "summaryNarrative": comp_res["summaryNarrative"],
        "createdAt": datetime.utcnow().isoformat() + "Z"
    }

    db_manager.insert_reference_comparison(comp_record)

    # Log tamper-evident audit event
    db_manager.insert_audit_event(
        evidence_id=evidence_id,
        action="REFERENCE_COMPARISON_COMPLETED",
        actor="Comparative Forensic Engine",
        status="SUCCESS",
        description=f"Completed comparative forensics against Ref '{req.referenceId}': {comp_res['matchLevel']} (Similarity: {comp_res['overallSimilarity']*100:.1f}%, Facial Divergence: {comp_res['facialDivergence']*100:.1f}%)"
    )

    return {
        "status": "SUCCESS",
        "comparison": comp_record
    }

@router.get("/{evidence_id}/references")
async def get_evidence_references(evidence_id: str):
    """Retrieves all linked reference sources and comparative forensic results for evidence."""
    evidence = db_manager.get_evidence(evidence_id)
    if not evidence:
        raise HTTPException(status_code=404, detail=f"Evidence record '{evidence_id}' not found.")

    refs = db_manager.list_references_for_evidence(evidence_id)
    comps = db_manager.get_reference_comparisons(evidence_id)

    return {
        "evidenceId": evidence_id,
        "totalReferences": len(refs),
        "references": refs,
        "comparisons": comps
    }
