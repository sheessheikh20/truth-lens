import unittest
import json
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from app.utils.db import db_manager, hash_password
from app.utils.hash import compute_sha256, verify_integrity
from app.utils.security import sanitize_filename, sanitize_zip_path
from app.utils.magic_bytes import detect_file_type_magic
from app.services.provenance_engine import check_provenance
from app.services.confidence_engine import calculate_modality_aware_risk
from app.services.coe_ai_service import coe_ai_service
from app.analyzers.archive_analyzer import archive_analyzer
from app.analyzers.ai_deepfake_engine import ai_engine
from app.analyzers.audio_ai_detector import audio_ai_detector
from app.analyzers.video_analyzer import video_analyzer

class TestForensicHardeningSuite(unittest.TestCase):
    
    # 1. Test Cryptographic Hash Verification & Mismatch
    def test_sha256_hash_mismatch(self):
        with TemporaryDirectory() as tmpdir:
            file_p = Path(tmpdir) / "evidence.txt"
            file_p.write_text("Original Authentic Evidence Content 2026")
            
            original_hash = compute_sha256(file_p)
            self.assertTrue(verify_integrity(file_p, original_hash))

            # Modify Content
            file_p.write_text("Tampered Corrupted Content 2026")
            self.assertFalse(verify_integrity(file_p, original_hash))

    # 2. Test Missing Audio AI Model Fallback
    def test_ai_model_fallback_interfaces(self):
        audio_res = audio_ai_detector.detect_audio_deepfake(Path("dummy.wav"))
        self.assertEqual(audio_res["status"], "ERROR")
        self.assertIsNone(audio_res["ai_score"])

        # Test audio risk engine exclusion of unavailable AI model
        risk_res = calculate_modality_aware_risk("AUDIO", ai_score=None, forensic_score=0.15, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST")
        self.assertEqual(risk_res["forensicRiskScore"], 10)

    # 3. Test Video No-Face AI Score Exclusion
    def test_video_no_face_ai_exclusion(self):
        # Video with no face (ai_score = None)
        risk_no_face = calculate_modality_aware_risk("VIDEO", ai_score=None, forensic_score=0.20, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST")
        self.assertEqual(risk_no_face["forensicRiskScore"], 11)

        # Video with detected face (ai_score = 0.85)
        risk_with_face = calculate_modality_aware_risk("VIDEO", ai_score=0.85, forensic_score=0.20, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST")
        self.assertEqual(risk_with_face["forensicRiskScore"], 37)

    # 4. Test Image Risk Score Trace (0.27318 -> 27/100)
    def test_image_risk_trace_exact(self):
        risk_img = calculate_modality_aware_risk("IMAGE", ai_score=0.2642, forensic_score=0.45, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST")
        self.assertEqual(risk_img["forensicRiskScore"], 27)

    # 5. Test Cryptographic Integrity Penalty (+30)
    def test_integrity_compromise_penalty(self):
        risk_ok = calculate_modality_aware_risk("IMAGE", ai_score=0.2642, forensic_score=0.45, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST")
        risk_bad = calculate_modality_aware_risk("IMAGE", ai_score=0.2642, forensic_score=0.45, metadata_flags_count=0, integrity_verified=False, provenance_status="NO_C2PA_MANIFEST")
        self.assertEqual(risk_bad["forensicRiskScore"] - risk_ok["forensicRiskScore"], 30)

    # 6. Test C2PA Provenance States
    def test_c2pa_provenance_states(self):
        with TemporaryDirectory() as tmpdir:
            file_p = Path(tmpdir) / "test.jpg"
            file_p.write_bytes(b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x01\x00`\x00`\x00\x00")
            
            prov_res = check_provenance(file_p, {})
            self.assertEqual(prov_res["provenanceStatus"], "NO_C2PA_MANIFEST")
            self.assertFalse(prov_res["hasC2PA"])

            # File with c2pa header box
            file_c2pa = Path(tmpdir) / "c2pa.jpg"
            file_c2pa.write_bytes(b"\xFF\xD8\xFF\xE0c2pa_manifest_header_jumb_box")
            prov_c2pa = check_provenance(file_c2pa, {})
            self.assertEqual(prov_c2pa["provenanceStatus"], "MANIFEST_FOUND_SIGNATURE_UNVERIFIED")
            self.assertTrue(prov_c2pa["hasC2PA"])

    # 7. Test Tamper-Evident Cryptographic Audit Chain
    def test_tamper_evident_audit_chain(self):
        ev_id = "EVX-TEST-AUDIT-CHAIN-UNIQUE-999"
        
        # Clean previous test entries
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM audit_logs WHERE evidence_id = ?", (ev_id,))
            conn.commit()

        # Add 3 chain events
        db_manager.insert_audit_event(ev_id, "EVIDENCE_INGESTED", description="Ingested evidence")
        db_manager.insert_audit_event(ev_id, "SHA256_COMPUTED", description="Hash computed")
        db_manager.insert_audit_event(ev_id, "ANALYSIS_COMPLETED", description="Analysis complete")

        verify_res = db_manager.verify_audit_chain(ev_id)
        self.assertEqual(verify_res["status"], "VALID")
        self.assertEqual(verify_res["eventsChecked"], 3)

        # Corrupt an event in SQLite to simulate tampering
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE audit_logs SET description = 'Tampered Log Entry' WHERE evidence_id = ? AND action = 'SHA256_COMPUTED'", (ev_id,))
            conn.commit()

        corrupt_res = db_manager.verify_audit_chain(ev_id)
        self.assertEqual(corrupt_res["status"], "BROKEN")
        self.assertIn("BROKEN", corrupt_res["chainStatus"])

    # 8. Test Zip-Slip Path Traversal Sanitization
    def test_security_path_sanitization(self):
        with self.assertRaises(ValueError):
            sanitize_zip_path("../../etc/passwd")

        with self.assertRaises(ValueError):
            sanitize_zip_path("..\\windows\\system32\\cmd.exe")

        clean_path = sanitize_zip_path("documents/contract.pdf")
        self.assertIn("documents", str(clean_path))
        self.assertIn("contract.pdf", str(clean_path))

        clean_name = sanitize_filename("../../../malicious_file.exe\x00")
        self.assertNotIn("..", clean_name)
        self.assertNotIn("\x00", clean_name)

    # 9. Test Unsupported 7Z Archive Handling
    def test_unsupported_7z_archive(self):
        with TemporaryDirectory() as tmpdir:
            file_7z = Path(tmpdir) / "archive.7z"
            file_7z.write_bytes(b"7z\xBC\xAF\x27\x1C\x00\x04")
            
            res = archive_analyzer.analyze(file_7z, "EVX-7Z")
            self.assertEqual(res["details"]["formatStatus"], "7Z_UNSUPPORTED")
            self.assertEqual(res["findings"][0]["type"], "UNSUPPORTED_ARCHIVE_FORMAT")

    # 10. Test Insufficient Evidence State
    def test_insufficient_evidence_state(self):
        res_insuff = calculate_modality_aware_risk(
            "IMAGE", ai_score=None, forensic_score=0.0, metadata_flags_count=0, integrity_verified=True, provenance_status="NO_C2PA_MANIFEST"
        )
        self.assertEqual(res_insuff["forensicRiskLevel"], "LOW RISK")

    # 11. Test Password Hashing
    def test_password_hashing(self):
        pw_hash1 = hash_password("admin123")
        pw_hash2 = hash_password("admin123")
        self.assertEqual(pw_hash1, pw_hash2)
        self.assertNotEqual(pw_hash1, "admin123")

if __name__ == "__main__":
    unittest.main()
