import re
import os
from pathlib import Path
from typing import Tuple
from app.config.settings import (
    ALLOWED_IMAGE_EXTS, ALLOWED_VIDEO_EXTS, ALLOWED_AUDIO_EXTS,
    ALLOWED_PDF_EXTS, ALLOWED_TEXT_EXTS, ALLOWED_OFFICE_EXTS,
    ALLOWED_SPREADSHEET_EXTS, ALLOWED_ARCHIVE_EXTS
)

def sanitize_filename(filename: str) -> str:
    """Sanitize filename to prevent path traversal and shell injection."""
    basename = os.path.basename(filename)
    clean_name = re.sub(r'[^a-zA-Z0-9_\.-]', '_', basename)
    return clean_name or "evidence_file"

def get_file_category(ext: str) -> Tuple[str, bool]:
    """
    Categorize file extension into multi-modal taxonomy.
    """
    ext_lower = ext.lower()
    if ext_lower in ALLOWED_IMAGE_EXTS:
        return "IMAGE", True
    if ext_lower in ALLOWED_VIDEO_EXTS:
        return "VIDEO", True
    if ext_lower in ALLOWED_AUDIO_EXTS:
        return "AUDIO", True
    if ext_lower in ALLOWED_PDF_EXTS:
        return "PDF", True
    if ext_lower in ALLOWED_TEXT_EXTS:
        return "TEXT", True
    if ext_lower in ALLOWED_OFFICE_EXTS:
        return "OFFICE_DOCUMENT", True
    if ext_lower in ALLOWED_SPREADSHEET_EXTS:
        return "SPREADSHEET", True
    if ext_lower in ALLOWED_ARCHIVE_EXTS:
        return "ARCHIVE", True
    return "UNKNOWN", False

def sanitize_zip_path(path: str) -> str:
    """Prevent Zip-Slip directory traversal vulnerability."""
    clean = os.path.normpath(path)
    if clean.startswith("..") or os.path.isabs(clean):
        raise ValueError(f"Potentially unsafe path traversal in archive entry: {path}")
    return clean
