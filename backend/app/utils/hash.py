import hashlib
from pathlib import Path

def compute_sha256(file_path: Path, chunk_size: int = 65536) -> str:
    """Compute SHA-256 hash of a file in chunks to handle large files safely."""
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            sha256.update(chunk)
    return sha256.hexdigest()

def verify_integrity(file_path: Path, original_hash: str) -> bool:
    """Compare current file hash with original recorded hash."""
    if not file_path.exists():
        return False
    current_hash = compute_sha256(file_path)
    return current_hash.lower() == original_hash.lower()
