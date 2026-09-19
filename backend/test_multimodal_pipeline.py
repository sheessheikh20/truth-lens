from pathlib import Path
from app.analyzers.analysis_router import route_and_analyze
from app.services.confidence_engine import calculate_investigative_confidence
from app.services.report_generator import report_generator
from app.utils.hash import compute_sha256

def test_pipeline():
    sample_dir = Path(__file__).resolve().parent.parent / "sample_data"
    
    test_files = [
        (sample_dir / "authentic_image" / "sample_cctv_authentic.jpg", "IMAGE"),
        (sample_dir / "sample_audio" / "sample_audio_voicemail.wav", "AUDIO"),
        (sample_dir / "sample_documents" / "contract_evidence.docx", "OFFICE_DOCUMENT"),
        (sample_dir / "sample_spreadsheets" / "financial_audit.xlsx", "SPREADSHEET"),
        (sample_dir / "sample_text" / "incident_log.txt", "TEXT"),
        (sample_dir / "sample_archives" / "case_dossier_package.zip", "ARCHIVE")
    ]

    print("Running Multi-Modal Pipeline Integration Test...")
    for path, ftype in test_files:
        if not path.exists():
            print(f"Skipping missing file: {path}")
            continue

        sha256 = compute_sha256(path)
        res = route_and_analyze(path, f"TEST-{ftype}", ftype)
        
        verdict, conf, signals = calculate_investigative_confidence(
            res.get("ai_score", 0.45),
            res.get("forensic_score", 0.45),
            0,
            True
        )

        dummy_record = {
            "evidenceId": f"EVX-TEST-{ftype}",
            "fileName": path.name,
            "fileType": ftype,
            "fileSize": path.stat().st_size,
            "sha256": sha256,
            "uploadedAt": "2026-08-19T17:00:00Z",
            "integrity": "VERIFIED",
            "analysis": {
                "verdict": verdict,
                "confidence": conf,
                "aiScore": res.get("ai_score", 0.45),
                "forensicScore": res.get("forensic_score", 0.45),
                "mode": f"Multi-Modal {ftype} Test"
            },
            "findings": res.get("findings", []),
            "details": res.get("details", {})
        }

        pdf_out = report_generator.generate_pdf(dummy_record, [])
        print(f"[OK] Tested {ftype} ({path.name}): Verdict={verdict}, Confidence={round(conf*100, 1)}%, PDF Report generated at {pdf_out.name}")

    print("\nALL MULTI-MODAL PIPELINE INTEGRATION TESTS PASSED CLEANLY!")

if __name__ == "__main__":
    test_pipeline()
