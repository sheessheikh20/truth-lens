import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse

from app.config.settings import EVIDENCE_DIR, REPORTS_DIR, STORAGE_DIR, BASE_DIR
from app.utils.hash import compute_sha256, verify_integrity
from app.utils.security import sanitize_filename
from app.utils.magic_bytes import detect_file_type_magic
from app.utils.storage import (
    save_evidence_result, get_evidence_result, list_all_evidence_results,
    append_audit_event, get_audit_timeline
)
from app.utils.db import db_manager
from app.analyzers.metadata_analyzer import metadata_analyzer
from app.analyzers.analysis_router import route_and_analyze
from app.services.provenance_engine import check_provenance
from app.services.confidence_engine import calculate_modality_aware_risk
from app.services.report_generator import report_generator
from app.services.resource_registry import resource_registry
from app.services.demo_registry_service import demo_registry_service

router = APIRouter(prefix="/api/evidence", tags=["Evidence Ingestion & Forensics"])
MAX_UPLOAD_BYTES = 500 * 1024 * 1024

def generate_evidence_id() -> str:
    timestamp_str = datetime.utcnow().strftime("%Y%m%d")
    unique_counter = str(len(list_all_evidence_results()) + 1).zfill(4)
    return f"EVX-{timestamp_str}-{unique_counter}"

@router.get("/resources")
def get_resource_registry():
    return resource_registry.get_full_registry()

@router.post("/upload")
async def upload_evidence(file: UploadFile = File(...), source_folder: Optional[str] = Form(None)):
    clean_name = sanitize_filename(file.filename or "file")
    evidence_id = generate_evidence_id()
    dest_path = EVIDENCE_DIR / f"{evidence_id}_{clean_name}"
    
    bytes_written = 0
    try:
        with open(dest_path, "wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                bytes_written += len(chunk)
                if bytes_written > MAX_UPLOAD_BYTES:
                    raise HTTPException(status_code=413, detail="Evidence files must not exceed 500 MB")
                buffer.write(chunk)

        cat, ext, magic_mime = detect_file_type_magic(dest_path)
        if cat == "UNKNOWN":
            raise HTTPException(status_code=400, detail=f"Unsupported file signature for '{clean_name}'")
    except Exception:
        if dest_path.exists():
            dest_path.unlink()
        raise

    sha256_digest = compute_sha256(dest_path)

    # Controlled demo dataset lookup via DemoRegistryService
    demo_res = demo_registry_service.lookup_uploaded_file(clean_name, sha256_digest, source_folder)

    authoritative_mime = magic_mime
    client_mime = file.content_type or magic_mime

    metadata = metadata_analyzer.extract(dest_path, authoritative_mime)
    metadata["clientReportedMime"] = client_mime
    if source_folder and isinstance(source_folder, str):
        metadata["sourceFolder"] = source_folder
    prov_res = check_provenance(dest_path, metadata)
    # Keep ingestion findings separately so re-analysis replaces prior model output.
    metadata["_ingestionFindings"] = prov_res["findings"]
    metadata["c2paDetails"] = prov_res["c2paDetails"]

    uploaded_at = datetime.utcnow().isoformat() + "Z"

    record = {
        "evidenceId": evidence_id,
        "fileName": clean_name,
        "fileType": cat,
        "mimeType": authoritative_mime,
        "clientReportedMime": client_mime,
        "fileSize": metadata["fileSize"],
        "sha256": sha256_digest,
        "uploadedAt": uploaded_at,
        "integrityStatus": "VERIFIED",
        "analysisStatus": "PENDING",
        "verdict": "NOT_ANALYZED",
        "confidence": 0.0,
        "forensicRiskScore": None,
        "forensicRiskLevel": "NOT_ANALYZED",
        "aiScore": None,
        "forensicScore": None,
        "provenanceStatus": prov_res["provenanceStatus"],
        "c2paDetails": prov_res["c2paDetails"],
        "demoReferenceMatch": demo_res["demoReferenceMatch"],
        "demoGroundTruth": demo_res["demoGroundTruth"],
        "demoSampleId": demo_res["demoSampleId"],
        "demoSource": demo_res["demoSource"],
        "exactFileMatch": demo_res["exactFileMatch"],
        "benchmarkStatus": demo_res["benchmarkStatus"],
        "benchmarkResult": None,
        "metadata": metadata,
        "filePath": f"/storage/evidence/{dest_path.name}",
        "findings": prov_res["findings"],
        "analysis": {
            "status": "PENDING",
            "verdict": "NOT_ANALYZED",
            "confidence": 0.0,
            "riskLevel": "NOT_ANALYZED",
        },
        "suspiciousFrames": [],
        "supportingSignals": [],
        "recommendations": [
            "Trigger full multi-modal forensic analysis to generate risk assessment."
        ]
    }

    save_evidence_result(evidence_id, record)

    append_audit_event(evidence_id, "EVIDENCE_INGESTED", description=f"Preserved original file '{clean_name}' (Category: {cat}, Size: {metadata['fileSize']} bytes)")
    append_audit_event(evidence_id, "SHA256_GENERATED", description=f"SHA-256 digest computed: {sha256_digest}")
    append_audit_event(evidence_id, "METADATA_EXTRACTED", description=f"MagicBytes authoritative MIME validated ({authoritative_mime})")
    append_audit_event(evidence_id, "PROVENANCE_CHECKED", description=f"Provenance result: {prov_res['provenanceStatus']}")

    if demo_res["demoReferenceMatch"]:
        append_audit_event(evidence_id, "DEMO_REFERENCE_MATCH", description=f"Controlled demo reference match: SampleID={demo_res['demoSampleId']}, GroundTruth={demo_res['demoGroundTruth']}, ExactFileMatch={demo_res['exactFileMatch']}")

    return record

@router.get("")
def list_evidence():
    return list_all_evidence_results()

@router.get("/{evidence_id}")
def get_evidence(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence record not found")
    return record

@router.get("/{evidence_id}/metadata")
def get_evidence_metadata(evidence_id: str):
    record = get_evidence(evidence_id)
    return record["metadata"]

@router.get("/{evidence_id}/findings")
def get_evidence_findings(evidence_id: str):
    record = get_evidence(evidence_id)
    return record["findings"]

@router.get("/{evidence_id}/timeline")
def get_timeline(evidence_id: str):
    return get_audit_timeline(evidence_id)

@router.get("/{evidence_id}/audit/verify")
def verify_tamper_evident_audit_chain(evidence_id: str):
    record = get_evidence(evidence_id)
    chain_res = db_manager.verify_audit_chain(evidence_id)
    return {
        "evidenceId": evidence_id,
        "chainStatus": chain_res["chainStatus"],
        "status": chain_res["status"],
        "eventsChecked": chain_res["eventsChecked"]
    }

@router.post("/{evidence_id}/verify-integrity")
def verify_evidence_integrity(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence not found")
    
    file_path = BASE_DIR / record["filePath"].lstrip("/")
    is_valid = verify_integrity(file_path, record["sha256"])
    
    new_status = "VERIFIED" if is_valid else "COMPROMISED"
    record["integrityStatus"] = new_status
    record["integrity"] = new_status
    save_evidence_result(evidence_id, record)

    append_audit_event(
        evidence_id,
        "INTEGRITY_REVERIFIED",
        status="SUCCESS" if is_valid else "ALERT",
        description=f"Cryptographic hash check against original reference: {'VERIFIED (Intact)' if is_valid else 'COMPROMISED (Mismatch)'}"
    )

    return {
        "evidenceId": evidence_id,
        "integrityStatus": new_status,
        "sha256": record["sha256"],
        "verifiedAt": datetime.utcnow().isoformat() + "Z"
    }

@router.post("/{evidence_id}/analyze")
def run_analysis(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence not found")

    file_path = BASE_DIR / record["filePath"].lstrip("/")
    cat = record["fileType"]

    append_audit_event(evidence_id, "ANALYSIS_STARTED", description=f"Triggered 2-Layer AI + Forensic Signal engine for '{cat}'")

    try:
        # Run actual model inference and physical signal analyzers
        res = route_and_analyze(file_path, evidence_id, cat)

        ai_score = res.get("ai_score")
        forensic_score = res.get("forensic_score")
        metadata_flags_count = len(record["metadata"].get("suspiciousFlags", []))
        integrity_ok = (record["integrityStatus"] == "VERIFIED")

        # Calculate actual forensic risk score strictly from model outputs & physical signals
        calc_res = calculate_modality_aware_risk(
            cat, ai_score, forensic_score, metadata_flags_count, integrity_ok, record["provenanceStatus"]
        )
        risk_score = calc_res["forensicRiskScore"]
        verdict = calc_res["verdict"]
        risk_level = calc_res["forensicRiskLevel"]

        # Calculate benchmark evaluation result (for evaluation display only!)
        bm_result = demo_registry_service.calculate_benchmark_result(
            record.get("demoGroundTruth"), verdict, risk_level
        )

        findings = record.get("metadata", {}).get("_ingestionFindings", []) + res.get("findings", [])

        if "heatmapPath" in res: record["heatmapPath"] = res["heatmapPath"]
        if "thumbnailPath" in res: record["thumbnailPath"] = res["thumbnailPath"]
        if "waveformPath" in res: record["waveformPath"] = res["waveformPath"]
        if "spectrogramPath" in res: record["spectrogramPath"] = res["spectrogramPath"]
        if "suspiciousFrames" in res: record["suspiciousFrames"] = res["suspiciousFrames"]
        if "frameTimeline" in res: record["frameTimeline"] = res["frameTimeline"]
        if "details" in res: record["details"] = res["details"]

        record["analysisStatus"] = "COMPLETED"
        record["verdict"] = verdict
        record["confidence"] = round(ai_score, 4) if ai_score is not None else None
        record["forensicRiskScore"] = risk_score
        record["forensicRiskLevel"] = risk_level
        record["aiScore"] = round(ai_score, 4) if ai_score is not None else None
        record["forensicScore"] = round(forensic_score, 4) if forensic_score is not None else None
        record["benchmarkResult"] = bm_result
        record["findings"] = findings

        record["analysis"] = {
            "status": "COMPLETED",
            "verdict": verdict,
            "confidence": round(ai_score, 4) if ai_score is not None else None,
            "riskScore": risk_score,
            "riskLevel": risk_level,
            "aiScore": round(ai_score, 4) if ai_score is not None else None,
            "forensicScore": round(forensic_score, 4) if forensic_score is not None else None,
            "completedAt": datetime.utcnow().isoformat() + "Z"
        }

        if hasattr(db_manager, "record_analysis_completed"):
            try:
                db_manager.record_analysis_completed(evidence_id, verdict, risk_score)
            except Exception:
                pass

        save_evidence_result(evidence_id, record)
        return record

    except Exception as e:
        record["analysisStatus"] = "FAILED"
        record["analysis"] = {
            "status": "FAILED",
            "verdict": record.get("verdict", "NOT_ANALYZED"),
            "confidence": record.get("confidence", 0.0) or 0.0,
            "riskScore": record.get("forensicRiskScore"),
            "riskLevel": record.get("forensicRiskLevel", "NOT_ANALYZED"),
        }
        save_evidence_result(evidence_id, record)
        append_audit_event(evidence_id, "ANALYSIS_FAILED", status="ALERT", description=f"Analysis failed: {str(e)[:240]}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.get("/{evidence_id}/report/pdf")
def get_pdf_report(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence not found")

    pdf_path = REPORTS_DIR / f"{evidence_id}_Forensic_Report.pdf"
    try:
        timeline = get_audit_timeline(evidence_id)
        report_generator.generate_pdf_report(record, timeline, pdf_path)
    except Exception as e:
        print(f"[PDF Generator Error] {e}")
        try:
            report_generator.generate_pdf_report(record, [], pdf_path)
        except Exception as err:
            raise HTTPException(status_code=500, detail=f"PDF report generation failed: {str(err)}")

    if not pdf_path.exists():
        raise HTTPException(status_code=500, detail="PDF report file generation missing on disk")

    return FileResponse(
        path=pdf_path,
        filename=f"{evidence_id}_Forensic_Report.pdf",
        media_type="application/pdf"
    )

@router.get("/{evidence_id}/file")
def get_evidence_file(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence not found")
    
    file_path = BASE_DIR / record["filePath"].lstrip("/")
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Physical evidence file missing on server disk")
    
    return FileResponse(path=file_path, media_type=record.get("mimeType", "application/octet-stream"))
