import os
import json
import uuid
import hashlib
from pathlib import Path
from typing import Dict, Any, List, Optional

from app.config.settings import BASE_DIR, STORAGE_DIR
from app.utils.magic_bytes import detect_file_type_magic

REGISTRY_FILE_PATH = STORAGE_DIR / "truthlens_dataset_registry.json"

class DatasetRegistryService:
    def __init__(self, project_root: Path = BASE_DIR, registry_path: Path = REGISTRY_FILE_PATH):
        self.project_root = project_root
        self.registry_path = registry_path
        self.hash_to_record: Dict[str, Dict[str, Any]] = {}
        self.sample_id_to_record: Dict[str, Dict[str, Any]] = {}
        self.filename_to_record: Dict[str, Dict[str, Any]] = {}
        self.load_registry()

    def compute_sha256(self, file_path: Path) -> str:
        h = hashlib.sha256()
        with open(file_path, "rb") as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()

    def determine_label_from_path(self, relative_path_str: str) -> Optional[str]:
        path_lower = relative_path_str.replace("\\", "/").lower()
        parts = path_lower.split("/")
        
        for p in parts:
            if any(k in p for k in ["real_images", "real_videos", "real_audio", "/real/", "authentic", "pristine", "bonafide"]):
                return "AUTHENTIC"
            if any(k in p for k in ["deepfake_images", "deepfake_videos", "deepfake_audio", "fake_audio", "/deepfake/", "/fake/", "fake", "synth", "manipulated"]):
                return "MANIPULATED"
        return None

    def scan_and_build_registry(self) -> List[Dict[str, Any]]:
        search_dirs = [
            self.project_root / "assets",
            self.project_root / "research_datasets",
        ]

        registry_list: List[Dict[str, Any]] = []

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

                    try:
                        sha256 = self.compute_sha256(full_path)
                        # Generate opaque UUIDv4 deterministic from SHA-256 for stability across restarts
                        sample_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, sha256))

                        record = {
                            "sample_id": sample_id,
                            "label": label,
                            "modality": cat,
                            "relative_path": rel_str,
                            "sha256": sha256,
                            "filename": fname,
                            "mime_type": magic_mime
                        }
                        registry_list.append(record)
                    except Exception as e:
                        print(f"Error indexing {full_path}: {e}")

        self.save_registry(registry_list)
        self.load_registry()
        print(f"[DatasetRegistryService] Registry built successfully with {len(registry_list)} benchmark records.")
        return registry_list

    def save_registry(self, registry_list: List[Dict[str, Any]]):
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.registry_path, "w", encoding="utf-8") as f:
            json.dump(registry_list, f, indent=2)

    def load_registry(self):
        self.hash_to_record = {}
        self.sample_id_to_record = {}
        self.filename_to_record = {}

        if self.registry_path.exists():
            try:
                with open(self.registry_path, "r", encoding="utf-8") as f:
                    items = json.load(f)
                    for item in items:
                        self.hash_to_record[item["sha256"]] = item
                        self.sample_id_to_record[item["sample_id"]] = item
                        self.filename_to_record[item["filename"].lower()] = item
            except Exception as e:
                print(f"[DatasetRegistryService] Could not load registry: {e}")

    def lookup_uploaded_file(self, sha256_hash: str, filename: str) -> Dict[str, Any]:
        """
        Lookup order:
        1. Exact SHA-256 Match (Primary)
        2. Filename / Sample ID Match (Secondary)
        """
        filename_clean = filename.lower()
        
        # 1. Exact SHA-256 Match
        if sha256_hash in self.hash_to_record:
            rec = self.hash_to_record[sha256_hash]
            return {
                "datasetMatch": True,
                "exactDatasetHashMatch": True,
                "datasetSampleId": rec["sample_id"],
                "datasetGroundTruth": rec["label"],
                "datasetSource": rec["relative_path"],
                "datasetSourceType": "CONTROLLED_BENCHMARK_ASSET",
                "benchmarkStatus": "EXACT BENCHMARK MATCH"
            }

        # 2. Filename / Sample ID Match
        if filename_clean in self.filename_to_record:
            rec = self.filename_to_record[filename_clean]
            return {
                "datasetMatch": True,
                "exactDatasetHashMatch": False,
                "datasetSampleId": rec["sample_id"],
                "datasetGroundTruth": rec["label"],
                "datasetSource": rec["relative_path"],
                "datasetSourceType": "CONTROLLED_BENCHMARK_ASSET",
                "benchmarkStatus": "IDENTITY MATCH BUT BYTE MISMATCH"
            }

        # 3. No match
        return {
            "datasetMatch": False,
            "exactDatasetHashMatch": False,
            "datasetSampleId": None,
            "datasetGroundTruth": None,
            "datasetSource": None,
            "datasetSourceType": None,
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

dataset_registry_service = DatasetRegistryService()
