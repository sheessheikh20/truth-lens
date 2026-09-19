import os
import sys
import json
import logging
from pathlib import Path

# Add backend directory to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir))

from app.utils.db import db_manager
from app.services.confidence_engine import calculate_modality_aware_risk

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("VerifyDemoDossier")

def verify_master_demo_dossier():
    logger.info("======================================================================")
    logger.info("EVIDENCE-X MASTER DEMO DOSSIER INTEGRITY AUDITOR & VERIFIER")
    logger.info("======================================================================")
    
    root_dir = backend_dir.parent
    summary_path = root_dir / "evaluation_dataset" / "master_demo_dossier_summary.json"
    
    if not summary_path.exists():
        logger.error(f"[FAIL] Summary JSON not found: {summary_path}")
        sys.exit(1)

    with open(summary_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    case_id = data.get("case_id")
    items = data.get("items", [])
    total_items = len(items)
    
    logger.info(f"Loaded Case ID: {case_id} | Total Items: {total_items}")
    
    ev_ids = set()
    filenames = set()
    all_checks_passed = True

    for idx, item in enumerate(items, start=1):
        ev_id = item["evidence_id"]
        fname = item["filename"]
        cat = item["category"]
        stored_sha = item["stored_sha256"]
        reverified_sha = item["reverified_sha256"]
        integrity_verified = item["integrity_verified"]
        mime = item["mime_type"]
        risk_score = item["risk_score"]
        forensic_score = item["forensic_score"]
        ai_score = item["ai_score"]

        # 1. Check duplicate IDs
        if ev_id in ev_ids:
            logger.error(f"[FAIL] Duplicate evidence ID found: {ev_id}")
            all_checks_passed = False
        ev_ids.add(ev_id)

        # 2. Check duplicate filenames
        if fname in filenames:
            logger.error(f"[FAIL] Duplicate filename found: {fname}")
            all_checks_passed = False
        filenames.add(fname)

        # 3. Check True Stored-Hash Re-verification Match
        if stored_sha != reverified_sha or not integrity_verified:
            logger.error(f"[FAIL] Stored-hash verification mismatch for {fname}: Stored={stored_sha} vs Reverified={reverified_sha}")
            all_checks_passed = False

        # 4. Check MIME type string
        if not mime or "/" not in mime:
            logger.error(f"[FAIL] Invalid MIME type for {fname}: {mime}")
            all_checks_passed = False

        # 5. Check risk score range
        if not isinstance(risk_score, int) or not (0 <= risk_score <= 100):
            logger.error(f"[FAIL] Invalid risk score for {fname}: {risk_score}")
            all_checks_passed = False

        # 6. Verify SQLite Database Record & Chain of Custody
        db_record = db_manager.get_evidence(ev_id)
        if not db_record:
            logger.error(f"[FAIL] Evidence ID {ev_id} missing from SQLite database!")
            all_checks_passed = False
        else:
            db_risk = db_record["forensicRiskScore"]

            # Re-calculate direct risk score from confidence engine
            direct_risk_res = calculate_modality_aware_risk(
                file_type=cat,
                ai_score=ai_score,
                forensic_score=forensic_score,
                metadata_flags_count=len(db_record.get("findings", [])),
                integrity_verified=(db_record["integrityStatus"] == "VERIFIED"),
                provenance_status=db_record["provenanceStatus"]
            )
            direct_risk = direct_risk_res["forensicRiskScore"]

            if db_risk != direct_risk:
                logger.error(f"[FAIL] Risk mismatch for {fname}: DB={db_risk} vs Direct={direct_risk}")
                all_checks_passed = False
            else:
                logger.info(f"[OK] ({idx}/{total_items}) {fname}: Risk={db_risk}/100 | MIME={mime} | Stored-Hash Chain Verified | DB & Direct Match!")

    logger.info("======================================================================")
    if all_checks_passed:
        logger.info(f"[SUCCESS] ALL {total_items} DEMO DOSSIER INTEGRITY CHECKS PASSED CLEANLY!")
    else:
        logger.error("[FAIL] DEMO DOSSIER INTEGRITY CHECKS FAILED!")
        sys.exit(1)
    logger.info("======================================================================")

if __name__ == "__main__":
    verify_master_demo_dossier()
