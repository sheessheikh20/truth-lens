import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
STORAGE_DIR = BASE_DIR / "storage"

EVIDENCE_DIR = STORAGE_DIR / "evidence"
RESULTS_DIR = STORAGE_DIR / "results"
REPORTS_DIR = STORAGE_DIR / "reports"
THUMBNAILS_DIR = STORAGE_DIR / "thumbnails"
AUDIT_DIR = STORAGE_DIR / "audit"
CASES_DIR = STORAGE_DIR / "cases"

# Ensure all directories exist
for folder in [EVIDENCE_DIR, RESULTS_DIR, REPORTS_DIR, THUMBNAILS_DIR, AUDIT_DIR, CASES_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

# Security & App Config
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "evidence-x-forensic-secret-key-2026")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24

ALLOWED_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}
ALLOWED_VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
ALLOWED_AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}
ALLOWED_PDF_EXTS = {".pdf"}
ALLOWED_TEXT_EXTS = {".txt", ".md", ".rtf"}
ALLOWED_OFFICE_EXTS = {".doc", ".docx", ".ppt", ".pptx"}
ALLOWED_SPREADSHEET_EXTS = {".xls", ".xlsx"}
ALLOWED_ARCHIVE_EXTS = {".zip", ".7z", ".tar", ".gz"}

MAX_FILE_SIZE_MB = 100
