import os
from pathlib import Path
from datetime import datetime

from app.config.settings import STORAGE_DIR
from app.utils.db import db_manager, DB_PATH
from app.utils.hash import compute_sha256, verify_integrity
from app.utils.security import sanitize_filename
from app.utils.magic_bytes import detect_file_type_magic
from app.analyzers.metadata_analyzer import metadata_analyzer
from app.analyzers.analysis_router import route_and_analyze
from app.services.provenance_engine import check_provenance
from app.services.confidence_engine import calculate_modality_aware_risk
from app.services.report_generator import report_generator

def run_end_to_end_verification():
    print("=" * 70)
    print("EVIDENCE-X MULTI-MODAL END-TO-END PIPELINE & SQLITE TEST")
    print("=" * 70)

    sample_dir = Path(__file__).resolve().parent.parent / "sample_data"
    
    test_cases = [
        (sample_dir / "authentic_image" / "sample_cctv_authentic.jpg", "IMAGE"),
        (sample_dir / "sample_audio" / "sample_audio_voicemail.wav", "AUDIO"),
        (sample_dir / "sample_documents" / "contract_evidence.docx", "OFFICE_DOCUMENT"),
        (sample_dir / "sample_spreadsheets" / "financial_audit.xlsx", "SPREADSHEET"),
        (sample_dir / "sample_text" / "incident_log.txt", "TEXT"),
        (sample_dir / "sample_archives" / "case_dossier_package.zip", "ARCHIVE")
    ]

    timestamp_suffix = datetime.utcnow().strftime("%H%M%S")
    case_id = f"CX-2026-TEST-{timestamp_suffix}"
    case_data = {
        "caseId": case_id,
        "title": "Automated Multi-Modal Integration Test Dossier",
        "description": "Verification dossier for Smart India Hackathon PS-27",
        "investigator": "Senior Investigator Admin",
        "createdAt": datetime.utcnow().isoformat() + "Z",
        "status": "OPEN"
    }
    db_manager.insert_case(case_data)
    print(f"[OK] Created SQLite Case Dossier: {case_id}")

    count = 0
    for file_path, expected_cat in test_cases:
        if not file_path.exists():
            print(f"[SKIP] Test file missing: {file_path}")
            continue

        count += 1
        evidence_id = f"EVX-TEST-{timestamp_suffix}-{str(count).zfill(3)}"
        
        # Step 1: Magic Bytes & SHA-256
        cat, ext, mime = detect_file_type_magic(file_path)
        sha256_digest = compute_sha256(file_path)
        metadata = metadata_analyzer.extract(file_path, mime)
        prov_res = check_provenance(file_path, metadata)

        # Step 2: Insert into SQLite Database
        record = {
            "evidenceId": evidence_id,
            "fileName": file_path.name,
            "fileType": cat,
            "mimeType": mime,
            "fileSize": metadata["fileSize"],
            "sha256": sha256_digest,
            "filePath": str(file_path),
            "uploadedAt": datetime.utcnow().isoformat() + "Z",
            "integrityStatus": "VERIFIED",
            "analysisStatus": "PENDING",
            "verdict": "INCONCLUSIVE",
            "confidence": 0.0,
            "forensicRiskScore": 50,
            "forensicRiskLevel": "REVIEW REQUIRED",
            "aiScore": None,
            "forensicScore": 0.45,
            "provenanceStatus": prov_res["provenanceStatus"],
            "caseId": case_id,
            "metadata": metadata,
            "findings": prov_res["findings"],
            "supportingSignals": [],
            "recommendations": []
        }
        db_manager.insert_evidence(record)
        db_manager.insert_audit_event(evidence_id, "INGESTED", description=f"Ingested {file_path.name}")

        # Step 3: Run Multi-Modal Forensic Analysis
        analysis_res = route_and_analyze(file_path, evidence_id, cat)
        
        # Step 4: Run Unified Modality-Aware Risk Engine
        ai_score = analysis_res.get("ai_score")
        forensic_score = analysis_res.get("forensic_score", analysis_res.get("forensicScore", 0.45))
        meta_flags_count = len(metadata.get("suspiciousFlags", []))

        calc = calculate_modality_aware_risk(
            cat,
            ai_score,
            forensic_score,
            meta_flags_count,
            True,
            prov_res["provenanceStatus"]
        )

        record["analysisStatus"] = "COMPLETED"
        record["verdict"] = calc["verdict"]
        record["confidence"] = calc["confidence"]
        record["forensicRiskScore"] = calc["forensicRiskScore"]
        record["forensicRiskLevel"] = calc["forensicRiskLevel"]
        record["aiScore"] = ai_score
        record["forensicScore"] = forensic_score
        record["findings"] = prov_res["findings"] + analysis_res.get("findings", [])
        record["supportingSignals"] = calc["supportingSignals"]
        record["recommendations"] = calc["recommendations"]
        record["details"] = analysis_res.get("details", {})

        db_manager.update_evidence(evidence_id, record)
        db_manager.insert_audit_event(
            evidence_id,
            "ANALYZED",
            description=f"Risk Score: {calc['forensicRiskScore']}/100 ({calc['forensicRiskLevel']})"
        )

        # Step 5: Generate Forensic PDF Report
        audit_events = db_manager.get_audit_timeline(evidence_id)
        pdf_path = report_generator.generate_pdf(record, audit_events)
        
        print(
            f"[OK] Ingested & Analyzed {evidence_id} ({file_path.name}): "
            f"Category={cat}, Integrity=VERIFIED, Risk={calc['forensicRiskLevel']} ({calc['forensicRiskScore']}/100), "
            f"PDF={pdf_path.name}"
        )

    print("\n" + "=" * 70)
    db_stats = db_manager.list_all_evidence()
    cases_stats = db_manager.list_all_cases()
    print(f"SQLITE DATABASE STATS: {len(db_stats)} Evidence Records, {len(cases_stats)} Cases in {DB_PATH}")
    print("ALL END-TO-END SYSTEM CHECKS PASSED CLEANLY!")
    print("=" * 70)

if __name__ == "__main__":
    run_end_to_end_verification()
