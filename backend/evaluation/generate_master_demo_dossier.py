import os
import sys
import time
import json
import uuid
import logging
from pathlib import Path

# Add backend directory to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir))

from app.utils.db import db_manager
from app.utils.magic_bytes import detect_file_type_magic
from app.analyzers.analysis_router import route_and_analyze
from app.services.provenance_engine import check_provenance
from app.services.confidence_engine import calculate_modality_aware_risk
from app.services.report_generator import report_generator
from app.utils.hash import compute_sha256

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("MasterDemoDossier")

def run_master_demo_dossier():
    logger.info("======================================================================")
    logger.info("EVIDENCE-X MASTER FORENSIC DEMO DOSSIER PACK GENERATOR (CHAIN-OF-CUSTODY)")
    logger.info("======================================================================")
    
    case_id = f"CX-2026-SIH-DEMO-{int(time.time())}"
    now_str = time.strftime("%Y-%m-%d %H:%M:%S")
    
    # Create Case record in SQLite
    db_manager.insert_case({
        "caseId": case_id,
        "title": "SIH PS-27 Multi-Modal Forensic Evidence Dossier",
        "description": "Master demonstration dossier showcasing authentic, manipulated, security, provenance, and codec sensitivity test cases.",
        "investigator": "Senior Forensic Officer (SIH PS-27)",
        "createdAt": now_str,
        "status": "OPEN"
    })
    logger.info(f"[OK] Created Master Case Dossier: {case_id}")

    root_dir = backend_dir.parent
    
    demo_items = [
        {
            "name": "sample_cctv_authentic.jpg",
            "path": root_dir / "evaluation_dataset" / "IMAGE" / "authentic" / "sample_cctv_authentic.jpg",
            "modality": "IMAGE",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "AUTHENTIC_SCENE"
        },
        {
            "name": "sample_deepfake_face.jpg",
            "path": root_dir / "sample_data" / "manipulated_image" / "sample_deepfake_face.jpg",
            "modality": "IMAGE",
            "demo_role": "MANIPULATED / DEEPFAKE",
            "expected_class": "AI_SYNTHETIC_FACE"
        },
        {
            "name": "sample_face_authentic.jpg",
            "path": root_dir / "evaluation_dataset" / "IMAGE" / "authentic" / "sample_face_authentic.jpg",
            "modality": "IMAGE",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "AUTHENTIC_FACE_PORTRAIT"
        },
        {
            "name": "sample_face_video.mp4",
            "path": root_dir / "evaluation_dataset" / "VIDEO" / "authentic" / "sample_face_video.mp4",
            "modality": "VIDEO",
            "demo_role": "FACE_VIDEO_DEMO",
            "expected_class": "FRAME_LEVEL_FACE_VIDEO"
        },
        {
            "name": "clean_human_speech.wav",
            "path": root_dir / "evaluation_dataset" / "AUDIO" / "clean_human_speech.wav",
            "modality": "AUDIO",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "CLEAN_SPEECH_AUDIO"
        },
        {
            "name": "synthetic_tts_speech.wav",
            "path": root_dir / "evaluation_dataset" / "AUDIO" / "synthetic_tts_speech.wav",
            "modality": "AUDIO",
            "demo_role": "MANIPULATED / DEEPFAKE",
            "expected_class": "SYNTHETIC_TTS_AUDIO"
        },
        {
            "name": "sample_audio_voicemail.wav",
            "path": root_dir / "evaluation_dataset" / "AUDIO" / "authentic" / "sample_audio_voicemail.wav",
            "modality": "AUDIO",
            "demo_role": "CODEC-SENSITIVITY TEST",
            "expected_class": "LOSSY_CODEC_VOICEMAIL"
        },
        {
            "name": "c2pa_valid_signed.jpg",
            "path": root_dir / "evaluation_dataset" / "C2PA" / "c2pa_valid_signed.jpg",
            "modality": "IMAGE",
            "demo_role": "PROVENANCE TEST",
            "expected_class": "C2PA_SIGNED_EVIDENCE"
        },
        {
            "name": "benign_simple_archive.zip",
            "path": root_dir / "evaluation_dataset" / "ARCHIVE" / "benign_simple_archive.zip",
            "modality": "ARCHIVE",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "BENIGN_ZIP_ARCHIVE"
        },
        {
            "name": "suspicious_payload_archive.zip",
            "path": root_dir / "evaluation_dataset" / "ARCHIVE" / "suspicious_payload_archive.zip",
            "modality": "ARCHIVE",
            "demo_role": "SECURITY TEST",
            "expected_class": "SUSPICIOUS_PAYLOAD_ARCHIVE"
        },
        {
            "name": "contract_evidence.docx",
            "path": root_dir / "evaluation_dataset" / "DOCX" / "authentic" / "contract_evidence.docx",
            "modality": "OFFICE_DOCUMENT",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "AUTHENTIC_DOCX"
        },
        {
            "name": "financial_audit.xlsx",
            "path": root_dir / "evaluation_dataset" / "XLSX" / "authentic" / "financial_audit.xlsx",
            "modality": "SPREADSHEET",
            "demo_role": "AUTHENTIC / NORMAL",
            "expected_class": "AUTHENTIC_XLSX"
        }
    ]

    total_demo_items = len(demo_items)
    results_summary = []

    for idx, item in enumerate(demo_items, start=1):
        item_path = item["path"]
        if not item_path.exists():
            logger.warning(f"[SKIP] Item missing: {item_path}")
            continue

        ev_id = f"EVX-DEMO-{int(time.time())}-{idx:03d}"
        file_size = item_path.stat().st_size
        
        # 1. Real Forensic Magic-Byte File Type & MIME Detection
        magic_cat, magic_ext, magic_mime = detect_file_type_magic(item_path)
        
        # 2. Stage A: Compute Ingestion SHA-256 Digest
        ingestion_sha256 = compute_sha256(item_path)

        t0 = time.time()
        
        # 3. Routing Forensic Analysis
        analysis_res = route_and_analyze(item_path, ev_id, item["modality"])
        
        # 4. C2PA / Provenance Check
        prov_res = check_provenance(item_path, analysis_res.get("details", {}))
        
        # 5. NO DUMMY FALLBACKS — Preserve None if forensic_score is unavailable
        raw_forensic_score = analysis_res.get("forensic_score")

        # 6. Stage B: Store Evidence Record into SQLite DB first
        temp_evidence_data = {
            "evidenceId": ev_id,
            "fileName": item["name"],
            "fileType": item["modality"],
            "mimeType": magic_mime,
            "fileSize": file_size,
            "sha256": ingestion_sha256,
            "filePath": str(item_path),
            "thumbnailPath": None,
            "uploadedAt": now_str,
            "createdAt": now_str,
            "modifiedAt": now_str,
            "integrityStatus": "PENDING",
            "analysisStatus": "COMPLETED",
            "verdict": "ANALYZING",
            "confidence": 0.0,
            "forensicRiskScore": 0,
            "forensicRiskLevel": "PENDING",
            "aiScore": analysis_res.get("ai_score"),
            "forensicScore": raw_forensic_score,
            "provenanceStatus": prov_res.get("provenanceStatus", "NO_C2PA_MANIFEST"),
            "caseId": case_id,
            "metadata": {
                "demo_role": item["demo_role"],
                "expected_class": item["expected_class"],
                "magic_mime_type": magic_mime
            },
            "findings": analysis_res.get("findings", []),
            "supportingSignals": [],
            "details": analysis_res.get("details", {}),
            "recommendations": []
        }
        db_manager.insert_evidence(temp_evidence_data)

        # 7. Stage C: True Chain-of-Custody Re-verification Flow
        # Retrieve stored record from SQLite DB
        stored_record = db_manager.get_evidence(ev_id)
        stored_sha256 = stored_record["sha256"]
        
        # Re-read file from disk at stored_record["filePath"] and re-calculate digest
        disk_file_sha256 = compute_sha256(Path(stored_record["filePath"]))
        
        # True stored-hash verification boolean
        integrity_verified = (stored_sha256 == disk_file_sha256)
        
        # 8. Authoritative Modality-Aware Risk Engine Execution
        risk_res = calculate_modality_aware_risk(
            file_type=item["modality"],
            ai_score=analysis_res.get("ai_score"),
            forensic_score=raw_forensic_score,
            metadata_flags_count=len(analysis_res.get("findings", [])),
            integrity_verified=integrity_verified,
            provenance_status=prov_res.get("provenanceStatus", "NO_C2PA_MANIFEST")
        )

        overall_score = risk_res["forensicRiskScore"]
        risk_lvl = risk_res["forensicRiskLevel"]
        verdict = risk_res["verdict"]

        # 9. Update Evidence record with verified risk scores & final integrity status
        final_evidence_data = {
            "integrityStatus": "VERIFIED" if integrity_verified else "COMPROMISED",
            "analysisStatus": "COMPLETED",
            "verdict": verdict,
            "confidence": risk_res["confidence"],
            "forensicRiskScore": overall_score,
            "forensicRiskLevel": risk_lvl,
            "aiScore": analysis_res.get("ai_score"),
            "forensicScore": raw_forensic_score,
            "provenanceStatus": prov_res.get("provenanceStatus", "NO_C2PA_MANIFEST"),
            "caseId": case_id,
            "thumbnailPath": None,
            "metadata": {
                "demo_role": item["demo_role"],
                "expected_class": item["expected_class"],
                "magic_mime_type": magic_mime,
                "stored_hash_verified": integrity_verified
            },
            "findings": analysis_res.get("findings", []),
            "supportingSignals": risk_res.get("supportingSignals", []),
            "details": analysis_res.get("details", {}),
            "recommendations": risk_res.get("recommendations", [])
        }
        db_manager.update_evidence(ev_id, final_evidence_data)

        # Retrieve full updated record for report generation
        updated_evidence_record = db_manager.get_evidence(ev_id)

        # 10. Tamper-Evident Audit Event Chain Entries
        db_manager.insert_audit_event(
            evidence_id=ev_id,
            action="EVIDENCE_INGESTED",
            actor="Senior Forensic Officer (SIH PS-27)",
            status="SUCCESS",
            description=f"Ingestion SHA-256 Digest Stored: {stored_sha256[:16]}..."
        )
        
        audit_event = db_manager.insert_audit_event(
            evidence_id=ev_id,
            action="INTEGRITY_VERIFIED_AGAINST_STORED_HASH",
            actor="Senior Forensic Officer (SIH PS-27)",
            status="SUCCESS" if integrity_verified else "COMPROMISED",
            description=f"Stored Hash ({stored_sha256[:16]}...) == Disk File Hash ({disk_file_sha256[:16]}...) | Risk: {overall_score}/100 ({risk_lvl})"
        )

        # 11. PDF Forensic Report Generation
        pdf_path = report_generator.generate_pdf(updated_evidence_record, [audit_event])

        latency = round((time.time() - t0)*1000, 2)

        logger.info(
            f"[OK] Ingested ({idx}/{total_demo_items}) {item['name']} [{item['demo_role']}]: MagicMIME={magic_mime}, Integrity={'VERIFIED' if integrity_verified else 'COMPROMISED'}, Risk={overall_score}/100 ({risk_lvl}), PDF={Path(pdf_path).name}, Latency={latency}ms"
        )

        results_summary.append({
            "evidence_id": ev_id,
            "filename": item["name"],
            "category": item["modality"],
            "demo_role": item["demo_role"],
            "expected_class": item["expected_class"],
            "mime_type": magic_mime,
            "stored_sha256": stored_sha256,
            "reverified_sha256": disk_file_sha256,
            "integrity_verified": integrity_verified,
            "ai_score": analysis_res.get("ai_score"),
            "forensic_score": raw_forensic_score,
            "risk_score": overall_score,
            "risk_level": risk_lvl,
            "verification_status": verdict,
            "pdf_report": str(pdf_path),
            "latency_ms": latency
        })

    logger.info("======================================================================")
    logger.info(f"MASTER DEMO DOSSIER COMPLETED! Case ID: {case_id}")
    logger.info(f"Total Evidence Items Processed: {len(results_summary)} / {total_demo_items}")
    logger.info("======================================================================")

    # Save summary report JSON
    out_summary = root_dir / "evaluation_dataset" / "master_demo_dossier_summary.json"
    with open(out_summary, "w", encoding="utf-8") as f:
        json.dump({"case_id": case_id, "created_at": now_str, "total_demo_items": total_demo_items, "items": results_summary}, f, indent=2)

    logger.info(f"Summary JSON saved to {out_summary}")

if __name__ == "__main__":
    run_master_demo_dossier()
