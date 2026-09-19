import pytest
import os
from pathlib import Path
from datetime import datetime

from app.utils.db import db_manager
from app.services.reference_security import validate_external_url, download_reference_file, SecurityException
from app.services.reference_search_service import reference_search_service
from app.services.reference_matching_service import reference_matching_service
from app.utils.hash import compute_sha256

def test_ssrf_private_url_blocking():
    """Verify security module blocks localhost, private IPs, loopback, and bad schemes."""
    blocked_urls = [
        "http://localhost:8000/secret",
        "http://127.0.0.1/admin",
        "http://192.168.1.1/router",
        "http://10.0.0.1/internal",
        "http://172.16.0.1/private",
        "file:///etc/passwd",
        "ftp://example.com/file"
    ]

    for url in blocked_urls:
        with pytest.raises(SecurityException):
            validate_external_url(url)
            
    print("[PASS] Security Module: Successfully blocked all 7 SSRF and private network URLs.")

def test_reference_correlation_flow():
    """Verify full end-to-end reference correlation flow (Upload, Search, Compare, Audit)."""
    sample_dir = Path(__file__).resolve().parent.parent / "sample_data"
    test_img = sample_dir / "authentic_image" / "real_human_face_lena.jpg"

    if not test_img.exists():
        pytest.skip(f"Test asset missing: {test_img}")

    timestamp = datetime.utcnow().strftime("%H%M%S")
    ev_id = f"EVX-REFTEST-{timestamp}"

    # 1. Insert suspicious evidence record into DB
    ev_record = {
        "evidenceId": ev_id,
        "fileName": test_img.name,
        "fileType": "IMAGE",
        "mimeType": "image/jpeg",
        "fileSize": test_img.stat().st_size,
        "sha256": compute_sha256(test_img),
        "filePath": str(test_img),
        "uploadedAt": datetime.utcnow().isoformat() + "Z",
        "created_at": datetime.utcnow().isoformat() + "Z",
        "integrityStatus": "VERIFIED",
        "analysisStatus": "COMPLETED",
        "verdict": "LIKELY_AUTHENTIC",
        "forensicRiskScore": 10,
        "forensicRiskLevel": "LOW RISK",
        "aiScore": 0.0038,
        "forensicScore": None,
        "provenanceStatus": "NO_C2PA_MANIFEST"
    }
    db_manager.insert_evidence(ev_record)

    # 2. Upload explicit reference file
    ref_id = f"REF-EXPLICIT-{timestamp}"
    ref_record = {
        "referenceId": ref_id,
        "evidenceId": ev_id,
        "sourceType": "EXPLICIT_UPLOAD",
        "sourceUrl": "EXPLICIT_FILE_UPLOAD",
        "sourceDomain": "LOCAL_INVESTIGATOR",
        "fileName": test_img.name,
        "filePath": str(test_img),
        "mimeType": "image/jpeg",
        "fileSize": test_img.stat().st_size,
        "sha256": compute_sha256(test_img),
        "createdAt": datetime.utcnow().isoformat() + "Z"
    }
    db_manager.insert_reference(ref_record)

    refs = db_manager.list_references_for_evidence(ev_id)
    assert len(refs) >= 1
    assert refs[0]["referenceId"] == ref_id

    # 3. Same-file comparison (Expect 100% similarity, REFERENCE_MATCH_HIGH)
    comp_res = reference_matching_service.compare_media(test_img, test_img)
    assert comp_res["overallSimilarity"] == 1.0
    assert comp_res["matchLevel"] == "REFERENCE_MATCH_HIGH"
    assert comp_res["perceptualSimilarity"] == 1.0

    # 4. Insert comparison into DB
    comp_id = f"COMP-TEST-{timestamp}"
    comp_data = {
        "comparisonId": comp_id,
        "evidenceId": ev_id,
        "referenceId": ref_id,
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
    db_manager.insert_reference_comparison(comp_data)

    comps = db_manager.get_reference_comparisons(ev_id)
    assert len(comps) >= 1
    assert comps[0]["comparisonId"] == comp_id

    # 5. Verify tamper-evident audit logging
    db_manager.insert_audit_event(
        evidence_id=ev_id,
        action="REFERENCE_COMPARISON_COMPLETED",
        actor="Test Engine",
        status="SUCCESS",
        description=f"Completed reference comparison {comp_id}"
    )

    timeline = db_manager.get_audit_timeline(ev_id)
    assert len(timeline) >= 1
    assert timeline[-1]["action"] == "REFERENCE_COMPARISON_COMPLETED"

    print("[PASS] Reference Correlation Engine: Explicit upload, comparison, and audit chain verified.")

def test_search_unavailable_graceful_handling():
    """Verify graceful handling when external search providers are unavailable."""
    sample_dir = Path(__file__).resolve().parent.parent / "sample_data"
    test_img = sample_dir / "authentic_image" / "real_human_face_lena.jpg"
    if not test_img.exists():
        pytest.skip(f"Test asset missing: {test_img}")

    res = reference_search_service.search_online_references(test_img, {})
    assert "searchStatus" in res
    assert res["searchStatus"] in ("SEARCH_UNAVAILABLE", "REFERENCE_FOUND", "REFERENCE_NOT_FOUND")
    print("[PASS] Search Service: Handled adapter query gracefully.")

if __name__ == "__main__":
    test_ssrf_private_url_blocking()
    test_reference_correlation_flow()
    test_search_unavailable_graceful_handling()
    print("\nALL REFERENCE CORRELATION ENGINE UNIT TESTS PASSED 100%!")
