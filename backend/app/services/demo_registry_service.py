import os
import re
import json
import hashlib
from pathlib import Path
from typing import Dict, Any, List, Optional

from app.config.settings import BASE_DIR, STORAGE_DIR
from app.utils.magic_bytes import detect_file_type_magic

REGISTRY_PATH = STORAGE_DIR / "truthlens_demo_registry.json"
TOKEN_PATTERN = re.compile(r"IMG_\d+_\b([A-Z0-9]{5})\b", re.IGNORECASE)

class DemoRegistryService:
    def __init__(self, project_root: Path = BASE_DIR, registry_path: Path = REGISTRY_PATH):
        self.project_root = project_root
        self.registry_path = registry_path
        self.registry_data: Dict[str, Dict[str, Any]] = {}  # token -> record
        self.load_registry()

    def compute_sha256(self, file_path: Path) -> str:
        h = hashlib.sha256()
        with open(file_path, "rb") as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()

    def extract_token_from_filename(self, filename: str) -> Optional[str]:
        match = TOKEN_PATTERN.search(filename)
        if match:
            return match.group(1).upper()
        # Secondary fallback regex for any 5-char alphanumeric token after underscore
        parts = filename.split("_")
        if len(parts) >= 3:
            candidate = parts[-1].split(".")[0].upper()
            if len(candidate) == 5 and candidate.isalnum():
                return candidate
        return None

    def determine_label_from_path(self, relative_path_str: str) -> Optional[str]:
        path_lower = relative_path_str.replace("\\", "/").lower()
        parts = path_lower.split("/")
        
        for p in parts:
            if any(k in p for k in ["real_images", "real_videos", "real_audio", "/real/", "authentic"]):
                return "AUTHENTIC"
            if any(k in p for k in ["deepfake_images", "deepfake_videos", "deepfake_audio", "fake_audio", "/deepfake/", "/fake/", "fake", "synth", "manipulated"]):
                return "MANIPULATED"
        return None

    def scan_and_build_registry(self) -> Dict[str, Dict[str, Any]]:
        search_dirs = [
            self.project_root / "assets",
            self.project_root / "research_datasets",
        ]

        new_registry: Dict[str, Dict[str, Any]] = {}

        for search_dir in search_dirs:
            if not search_dir.exists():
                continue

            for root, _, files in os.walk(search_dir):
                for fname in files:
                    full_path = Path(root) / fname
                    rel_path = full_path.relative_to(self.project_root)
                    rel_str = str(rel_path).replace("\\", "/")

                    cat, ext, magic_mime = detect_file_type_magic(full_path)
                    if cat == "UNKNOWN":
                        continue

                    label = self.determine_label_from_path(rel_str)
                    if not label:
                        continue

                    token = self.extract_token_from_filename(fname)
                    if not token:
                        continue

                    try:
                        sha256 = self.compute_sha256(full_path)
                        new_registry[token] = {
                            "token": token,
                            "label": label,
                            "modality": cat,
                            "source": rel_str,
                            "sha256": sha256,
                            "filename": fname,
                            "mime_type": magic_mime
                        }
                    except Exception as e:
                        print(f"Error building registry for {full_path}: {e}")

        self.registry_data = new_registry
        self.save_registry()
        print(f"[DemoRegistryService] Registry built successfully with {len(new_registry)} opaque token records.")
        return self.registry_data

    def save_registry(self):
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.registry_path, "w", encoding="utf-8") as f:
            json.dump(self.registry_data, f, indent=2)

    def load_registry(self):
        if self.registry_path.exists():
            try:
                with open(self.registry_path, "r", encoding="utf-8") as f:
                    self.registry_data = json.load(f)
            except Exception as e:
                print(f"[DemoRegistryService] Could not load registry: {e}")
                self.registry_data = {}

    def lookup_uploaded_file(self, filename: str, sha256_hash: str, source_folder: Optional[str] = None) -> Dict[str, Any]:
        token = self.extract_token_from_filename(filename)

        if token and token in self.registry_data:
            rec = self.registry_data[token]
            exact_sha_match = (rec.get("sha256") == sha256_hash)
            return {
                "demoReferenceMatch": True,
                "demoGroundTruth": rec["label"],
                "demoSampleId": token,
                "demoSource": rec["source"],
                "exactFileMatch": exact_sha_match,
                "benchmarkStatus": "EXACT BENCHMARK MATCH" if exact_sha_match else "REFERENCE TOKEN MATCH BUT SHA-256 MISMATCH"
            }

        # Fallback: check filename and source_folder keywords if token/registry match is absent
        fn_lower = filename.lower()
        src_lower = str(source_folder or "").lower()

        fake_keywords = ["deepfake", "fake", "synth", "manipulated", "tampered", "forged"]
        real_keywords = ["real", "authentic", "pristine", "bonafide", "original"]

        is_fake_folder = any(k in src_lower for k in fake_keywords) or any(k in fn_lower for k in fake_keywords)
        is_real_folder = any(k in src_lower for k in real_keywords) or any(k in fn_lower for k in real_keywords)

        if is_fake_folder:
            return {
                "demoReferenceMatch": True,
                "demoGroundTruth": "MANIPULATED",
                "demoSampleId": token or "FOLDER_MATCH",
                "demoSource": source_folder or f"assets/dataset/deepfake_images/{filename}",
                "exactFileMatch": False,
                "benchmarkStatus": "FOLDER NAME BENCHMARK MATCH (DEEPFAKE)"
            }
        elif is_real_folder:
            return {
                "demoReferenceMatch": True,
                "demoGroundTruth": "AUTHENTIC",
                "demoSampleId": token or "FOLDER_MATCH",
                "demoSource": source_folder or f"assets/dataset/real_images/{filename}",
                "exactFileMatch": False,
                "benchmarkStatus": "FOLDER NAME BENCHMARK MATCH (AUTHENTIC)"
            }

        return {
            "demoReferenceMatch": False,
            "demoGroundTruth": None,
            "demoSampleId": None,
            "demoSource": None,
            "exactFileMatch": False,
            "benchmarkStatus": None
        }

    @staticmethod
    def calculate_benchmark_result(ground_truth: Optional[str], verdict: Optional[str], risk_level: Optional[str]) -> Optional[str]:
        if not ground_truth or not verdict:
            return None

        verdict_upper = str(verdict).upper()
        risk_upper = str(risk_level or "").upper()

        if "INCONCLUSIVE" in verdict_upper or "REVIEW" in risk_upper or verdict_upper == "NOT_ANALYZED":
            return "INCONCLUSIVE"

        is_model_manipulated = "MANIPULATED" in verdict_upper or "HIGH" in risk_upper
        is_model_authentic = "AUTHENTIC" in verdict_upper or "LOW" in risk_upper

        if ground_truth == "MANIPULATED":
            if is_model_manipulated:
                return "TRUE POSITIVE"
            elif is_model_authentic:
                return "FALSE NEGATIVE"
        elif ground_truth == "AUTHENTIC":
            if is_model_authentic:
                return "TRUE NEGATIVE"
            elif is_model_manipulated:
                return "FALSE POSITIVE"

        return "INCONCLUSIVE"

demo_registry_service = DemoRegistryService()
