import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.services.c2pa_service import c2pa_service
from app.services.provenance_engine import check_provenance
from app.utils.hash import compute_sha256, verify_integrity

class TestC2PaServiceSuite(unittest.TestCase):

    def test_c2pa_no_manifest(self):
        with TemporaryDirectory() as tmpdir:
            file_p = Path(tmpdir) / "plain_image.jpg"
            file_p.write_bytes(b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x01\x00`\x00`\x00\x00")
            
            res = c2pa_service.verify_c2pa(file_p)
            self.assertEqual(res["status"], "NO_C2PA_MANIFEST")
            self.assertFalse(res["manifest_present"])
            self.assertIsNone(res["signature_valid"])

    def test_c2pa_manifest_present_unverified(self):
        with TemporaryDirectory() as tmpdir:
            file_p = Path(tmpdir) / "c2pa_header.jpg"
            file_p.write_bytes(b"\xFF\xD8\xFF\xE0c2pa_manifest_header_box_jumb_sample")
            
            res = c2pa_service.verify_c2pa(file_p)
            self.assertIn("MANIFEST_FOUND", res["status"])
            self.assertTrue(res["manifest_present"])

    def test_c2pa_sha256_independence(self):
        with TemporaryDirectory() as tmpdir:
            file_p = Path(tmpdir) / "evidence.jpg"
            file_p.write_bytes(b"\xFF\xD8\xFF\xE0\x00\x10JFIF_Original_Content")
            
            sha1 = compute_sha256(file_p)
            self.assertTrue(verify_integrity(file_p, sha1))

            prov_res = check_provenance(file_p, {})
            self.assertEqual(prov_res["provenanceStatus"], "NO_C2PA_MANIFEST")

            # Corrupt file content
            file_p.write_bytes(b"\xFF\xD8\xFF\xE0_Corrupted_Tampered_Content")
            self.assertFalse(verify_integrity(file_p, sha1))
            
            # C2PA state remains independent check of original file structure
            prov_corrupt = check_provenance(file_p, {})
            self.assertEqual(prov_corrupt["provenanceStatus"], "NO_C2PA_MANIFEST")

    def test_c2pa_missing_file(self):
        res = c2pa_service.verify_c2pa(Path("non_existent_file.jpg"))
        self.assertEqual(res["status"], "VALIDATION_ERROR")
        self.assertIn("File not found", res["validation_errors"][0])

if __name__ == "__main__":
    unittest.main()
