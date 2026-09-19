import sys
import pytest
import shutil
import hashlib
from pathlib import Path

backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir))

from app.services.demo_registry_service import demo_registry_service, DemoRegistryService
from app.api.evidence import upload_evidence, run_analysis, get_evidence
from app.utils.storage import save_evidence_result, get_evidence_result

@pytest.fixture(scope="module")
def setup_demo_assets(tmp_path_factory):
    temp_dir = tmp_path_factory.mktemp("demo_token_assets")
    
    real_dir = temp_dir / "assets" / "real_images"
    fake_dir = temp_dir / "assets" / "deepfake_images"
    real_dir.mkdir(parents=True, exist_ok=True)
    fake_dir.mkdir(parents=True, exist_ok=True)

    import cv2
    import numpy as np

    # Real image sample with token X7K2Q
    img_real = np.full((100, 100, 3), 220, dtype=np.uint8)
    real_path = real_dir / "IMG_847291_X7K2Q.jpg"
    cv2.imwrite(str(real_path), img_real)
    real_hash = hashlib.sha256(real_path.read_bytes()).hexdigest()

    # Fake image sample with token M4P8Z
    img_fake = np.full((100, 100, 3), 30, dtype=np.uint8)
    fake_path = fake_dir / "IMG_392184_M4P8Z.jpg"
    cv2.imwrite(str(fake_path), img_fake)
    fake_hash = hashlib.sha256(fake_path.read_bytes()).hexdigest()

    service = DemoRegistryService(project_root=temp_dir, registry_path=temp_dir / "test_demo_registry.json")
    service.scan_and_build_registry()

    return {
        "temp_dir": temp_dir,
        "service": service,
        "real_path": real_path,
        "real_hash": real_hash,
        "fake_path": fake_path,
        "fake_hash": fake_hash
    }

class DummyFile:
    def __init__(self, path: Path, filename: str = None):
        self.path = path
        self.filename = filename or path.name
        self.content_type = "image/jpeg"
        self.file = open(path, "rb")

def test_real_sample_token_match(setup_demo_assets):
    service = setup_demo_assets["service"]
    res = service.lookup_uploaded_file("IMG_847291_X7K2Q.jpg", setup_demo_assets["real_hash"])
    
    assert res["demoReferenceMatch"] is True
    assert res["demoSampleId"] == "X7K2Q"
    assert res["demoGroundTruth"] == "AUTHENTIC"
    assert res["exactFileMatch"] is True

def test_fake_sample_token_match(setup_demo_assets):
    service = setup_demo_assets["service"]
    res = service.lookup_uploaded_file("IMG_392184_M4P8Z.jpg", setup_demo_assets["fake_hash"])
    
    assert res["demoReferenceMatch"] is True
    assert res["demoSampleId"] == "M4P8Z"
    assert res["demoGroundTruth"] == "MANIPULATED"
    assert res["exactFileMatch"] is True

def test_token_match_sha256_mismatch(setup_demo_assets):
    service = setup_demo_assets["service"]
    modified_hash = hashlib.sha256(b"MODIFIED_BYTES").hexdigest()
    res = service.lookup_uploaded_file("IMG_847291_X7K2Q.jpg", modified_hash)
    
    assert res["demoReferenceMatch"] is True
    assert res["demoSampleId"] == "X7K2Q"
    assert res["exactFileMatch"] is False
    assert res["benchmarkStatus"] == "REFERENCE TOKEN MATCH BUT SHA-256 MISMATCH"

def test_absent_token_no_match(setup_demo_assets):
    service = setup_demo_assets["service"]
    res = service.lookup_uploaded_file("normal_photo_no_token.jpg", setup_demo_assets["real_hash"])
    
    assert res["demoReferenceMatch"] is False
    assert res["demoSampleId"] is None
    assert res["demoGroundTruth"] is None

def test_benchmark_result_evaluations():
    assert DemoRegistryService.calculate_benchmark_result("MANIPULATED", "LIKELY_MANIPULATED", "HIGH RISK") == "TRUE POSITIVE"
    assert DemoRegistryService.calculate_benchmark_result("AUTHENTIC", "LIKELY_AUTHENTIC", "LOW RISK") == "TRUE NEGATIVE"
    assert DemoRegistryService.calculate_benchmark_result("AUTHENTIC", "LIKELY_MANIPULATED", "HIGH RISK") == "FALSE POSITIVE"
    assert DemoRegistryService.calculate_benchmark_result("MANIPULATED", "LIKELY_AUTHENTIC", "LOW RISK") == "FALSE NEGATIVE"

def test_sqlite_persistence_roundtrip():
    # Test uploading a registered file and verifying fields survive SQLite roundtrip
    sample_file = backend_dir.parent / "assets" / "dataset" / "deepfake_images" / "IMG_168291_QBI0R.jpeg"
    if not sample_file.exists():
        pytest.skip("Registered demo asset not found on disk")

    dummy = DummyFile(sample_file)
    import asyncio
    rec = asyncio.run(upload_evidence(dummy, source_folder=None))

    assert rec["demoReferenceMatch"] is True
    assert rec["demoSampleId"] == "QBI0R"
    assert rec["demoGroundTruth"] == "MANIPULATED"

    # SQLite DB Retrieval check
    db_rec = get_evidence_result(rec["evidenceId"])
    assert db_rec is not None
    assert db_rec["demoReferenceMatch"] is True
    assert db_rec["demoSampleId"] == "QBI0R"
    assert db_rec["demoGroundTruth"] == "MANIPULATED"
    assert db_rec["exactFileMatch"] is True

    # Analysis execution check
    an_rec = run_analysis(rec["evidenceId"])
    assert an_rec["demoReferenceMatch"] is True
    assert an_rec["demoSampleId"] == "QBI0R"
    assert an_rec["demoGroundTruth"] == "MANIPULATED"
    assert an_rec["exactFileMatch"] is True

    # GET endpoint check
    get_rec = get_evidence(rec["evidenceId"])
    assert get_rec["demoReferenceMatch"] is True
    assert get_rec["demoSampleId"] == "QBI0R"
    assert get_rec["demoGroundTruth"] == "MANIPULATED"
    assert get_rec["exactFileMatch"] is True

def test_no_fabricated_0_95_confidence_fallback():
    rec = {
        "evidenceId": "EVX-TEST-CONF-001",
        "fileName": "test_conf.jpg",
        "fileType": "IMAGE",
        "mimeType": "image/jpeg",
        "fileSize": 100,
        "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
        "uploadedAt": "2026-08-20T00:00:00Z",
        "verdict": "NOT_ANALYZED",
        "aiScore": None
    }
    save_evidence_result("EVX-TEST-CONF-001", rec)
    retrieved = get_evidence_result("EVX-TEST-CONF-001")
    assert retrieved["aiScore"] is None
