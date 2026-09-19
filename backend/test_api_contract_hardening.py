import unittest
import json
import shutil
from pathlib import Path
from datetime import datetime

from app.utils.db import db_manager
from app.utils.storage import save_evidence_result, get_evidence_result
from app.services.confidence_engine import calculate_modality_aware_risk
from app.analyzers.archive_analyzer import archive_analyzer
from app.analyzers.analysis_router import route_and_analyze
from app.config.settings import STORAGE_DIR

class TestAPIContractHardening(unittest.TestCase):

    def test_pre_analysis_upload_state(self):
        """Verify pre-analysis upload state contains NO 0.45 or 50 placeholder numbers."""
        test_data = {
            "evidenceId": "EVX-CONTRACT-TEST-001",
            "fileName": "test_pre_analysis.txt",
            "fileType": "TEXT",
            "mimeType": "text/plain",
            "fileSize": 128,
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "uploadedAt": datetime.utcnow().isoformat() + "Z",
            "integrityStatus": "VERIFIED",
            "analysisStatus": "PENDING",
            "verdict": "NOT_ANALYZED",
            "confidence": 0.0,
            "forensicRiskScore": None,
            "forensicRiskLevel": "NOT_ANALYZED",
            "aiScore": None,
            "forensicScore": None,
            "provenanceStatus": "NO_C2PA_MANIFEST",
            "filePath": "/storage/evidence/EVX-CONTRACT-TEST-001_test.txt"
        }

        save_evidence_result("EVX-CONTRACT-TEST-001", test_data)
        record = get_evidence_result("EVX-CONTRACT-TEST-001")

        self.assertIsNotNone(record)
        self.assertIsNone(record["aiScore"])
        self.assertIsNone(record["forensicScore"])
        self.assertIsNone(record["forensicRiskScore"])
        self.assertEqual(record["forensicRiskLevel"], "NOT_ANALYZED")
        self.assertEqual(record["verdict"], "NOT_ANALYZED")
        print("  [PASS] Pre-analysis upload state correctly contains NO dummy numbers (None preserved)")

    def test_null_ai_score_preservation(self):
        """Verify that when AI score is None, risk engine preserves None and DOES NOT inject 0.45."""
        res = calculate_modality_aware_risk(
            file_type="TEXT",
            ai_score=None,
            forensic_score=0.10,
            metadata_flags_count=0,
            integrity_verified=True,
            provenance_status="NO_C2PA_MANIFEST"
        )
        self.assertEqual(res["aiIndicatorText"], "AI MODEL UNAVAILABLE (Deterministic Physics Active)")
        self.assertNotIn("0.45", res["supportingSignals"][0])
        print("  [PASS] Null AI score preserved without injecting 0.45 fallback")

    def test_legitimate_zero_ai_score(self):
        """Verify that legitimate aiScore = 0.0 is preserved as 0.0 and NOT converted to 0.45."""
        res = calculate_modality_aware_risk(
            file_type="IMAGE",
            ai_score=0.0,
            forensic_score=0.10,
            metadata_flags_count=0,
            integrity_verified=True,
            provenance_status="NO_C2PA_MANIFEST"
        )
        self.assertEqual(res["verdict"], "LIKELY_AUTHENTIC")
        self.assertIn("0%", res["aiIndicatorText"])
        print("  [PASS] Legitimate aiScore = 0.0 correctly preserved as 0.0 (NOT 0.45)")

    def test_null_forensic_score_preservation(self):
        """Verify that when forensic score is None, risk engine excludes it without raising TypeError."""
        res = calculate_modality_aware_risk(
            file_type="IMAGE",
            ai_score=0.85,
            forensic_score=None,
            metadata_flags_count=0,
            integrity_verified=True,
            provenance_status="NO_C2PA_MANIFEST"
        )
        self.assertIn("UNAVAILABLE", res["supportingSignals"][1])
        print("  [PASS] Null forensic score excluded cleanly without raising TypeError")

    def test_archive_analyzer_null_ai_score(self):
        """Verify archive analyzer returns ai_score = None instead of 0.45."""
        dummy_zip = STORAGE_DIR / "test_dummy_archive.zip"
        import zipfile
        with zipfile.ZipFile(dummy_zip, 'w') as z:
            z.writestr("clean_doc.txt", "Clean content")
        
        res = archive_analyzer.analyze(dummy_zip, "EVX-ARCHIVE-TEST")
        self.assertIsNone(res["ai_score"])
        self.assertIsNotNone(res["forensic_score"])
        
        if dummy_zip.exists():
            dummy_zip.unlink()
        print("  [PASS] Archive analyzer returns ai_score = None")

if __name__ == "__main__":
    unittest.main()
