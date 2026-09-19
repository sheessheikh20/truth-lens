import os
import json
import hashlib
from pathlib import Path
from typing import Dict, Any, List, Optional

from app.config.settings import BASE_DIR, STORAGE_DIR
from app.utils.magic_bytes import detect_file_type_magic

INDEX_FILE_PATH = STORAGE_DIR / "dataset_ground_truth_index.json"

class DatasetIndexer:
    def __init__(self, project_root: Path = BASE_DIR, index_path: Path = INDEX_FILE_PATH):
        self.project_root = project_root
        self.index_path = index_path
        self.index_data: Dict[str, Dict[str, Any]] = {}  # sha256 -> record
        self.load_index()

    def compute_sha256(self, file_path: Path) -> str:
        h = hashlib.sha256()
        with open(file_path, "rb") as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()

    def determine_label_from_path(self, relative_path_str: str) -> Optional[str]:
        path_lower = relative_path_str.replace("\\", "/").lower()
        parts = path_lower.split("/")
        
        # Check immediate directory and path keywords
        for p in parts:
            if "real" in p or "authentic" in p or "pristine" in p or "bonafide" in p:
                return "AUTHENTIC"
            if "deepfake" in p or "fake" in p or "synth" in p or "manipulated" in p:
                return "MANIPULATED"
        return None

    def scan_and_build_index(self) -> Dict[str, Dict[str, Any]]:
        search_dirs = [
            self.project_root / "assets",
            self.project_root / "research_datasets",
        ]

        new_index: Dict[str, Dict[str, Any]] = {}
        indexed_count = 0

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
                        record = {
                            "sha256": sha256,
                            "source_path": rel_str,
                            "label": label,
                            "modality": cat,
                            "mime_type": magic_mime,
                            "file_name": fname
                        }
                        new_index[sha256] = record
                        indexed_count += 1
                    except Exception as e:
                        print(f"Error indexing {full_path}: {e}")

        self.index_data = new_index
        self.save_index()
        print(f"[DatasetIndexer] Index built successfully! Indexed {indexed_count} files across dataset assets.")
        return self.index_data

    def save_index(self):
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.index_path, "w", encoding="utf-8") as f:
            json.dump(self.index_data, f, indent=2)

    def load_index(self):
        if self.index_path.exists():
            try:
                with open(self.index_path, "r", encoding="utf-8") as f:
                    self.index_data = json.load(f)
            except Exception as e:
                print(f"[DatasetIndexer] Could not load index file: {e}")
                self.index_data = {}

    def lookup_sha256(self, sha256_hash: str) -> Optional[Dict[str, Any]]:
        return self.index_data.get(sha256_hash)

dataset_indexer = DatasetIndexer()
