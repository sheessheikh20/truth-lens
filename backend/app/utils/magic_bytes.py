import os
from pathlib import Path
from typing import Tuple

def detect_file_type_magic(file_path: Path) -> Tuple[str, str, str]:
    """
    Detect file category and MIME type using magic bytes analysis.
    Returns (category, extension, mime_type)
    """
    ext = file_path.suffix.lower()
    
    try:
        with open(file_path, "rb") as f:
            header = f.read(32)

        # 1. JPEG
        if header.startswith(b"\xFF\xD8\xFF"):
            return "IMAGE", ".jpg", "image/jpeg"
        # 2. PNG
        elif header.startswith(b"\x89PNG\r\n\x1a\n"):
            return "IMAGE", ".png", "image/png"
        # 3. RIFF container (WAV, WEBP, AVI)
        elif header.startswith(b"RIFF"):
            if b"WEBP" in header[8:16]:
                return "IMAGE", ".webp", "image/webp"
            elif b"WAVE" in header[8:16]:
                return "AUDIO", ".wav", "audio/wav"
            elif b"AVI " in header[8:16]:
                return "VIDEO", ".avi", "video/x-msvideo"
            elif ext in [".wav", ".m4a", ".mp3"]:
                return "AUDIO", ext, "audio/wav"
            elif ext in [".webp"]:
                return "IMAGE", ".webp", "image/webp"

        # 4. PDF
        elif header.startswith(b"%PDF"):
            return "PDF", ".pdf", "application/pdf"

        # 5. Zip Container (ZIP, 7Z, GZ, DOCX, XLSX, PPTX)
        elif header.startswith(b"PK\x03\x04"):
            if ext in [".docx", ".doc"]:
                return "OFFICE_DOCUMENT", ext, "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            elif ext in [".xlsx", ".xls"]:
                return "SPREADSHEET", ext, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            elif ext in [".pptx", ".ppt"]:
                return "OFFICE_DOCUMENT", ext, "application/vnd.openxmlformats-officedocument.presentationml.presentation"
            return "ARCHIVE", ".zip", "application/zip"

        # 6. Audio ID3 MP3 / FLAC / OGG
        elif header.startswith(b"ID3") or header.startswith(b"\xFF\xFB") or header.startswith(b"\xFF\xF3"):
            return "AUDIO", ".mp3", "audio/mpeg"
        elif header.startswith(b"fLaC"):
            return "AUDIO", ".flac", "audio/flac"
        elif header.startswith(b"OggS"):
            return "AUDIO", ".ogg", "audio/ogg"

        # 7. Video MP4 / MKV
        elif b"ftyp" in header[0:16]:
            return "VIDEO", ".mp4", "video/mp4"
        elif header.startswith(b"\x1A\x45\xDF\xA3"):
            return "VIDEO", ".mkv", "video/x-matroska"

        # Extension Fallback
        if ext in [".txt", ".md", ".rtf"]:
            return "TEXT", ext, "text/plain"
        elif ext in [".docx", ".doc", ".pptx", ".ppt"]:
            return "OFFICE_DOCUMENT", ext, "application/octet-stream"
        elif ext in [".xlsx", ".xls"]:
            return "SPREADSHEET", ext, "application/octet-stream"
        elif ext in [".zip", ".7z", ".tar", ".gz"]:
            return "ARCHIVE", ext, "application/zip"
        elif ext in [".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"]:
            return "IMAGE", ext, "image/jpeg"
        elif ext in [".mp4", ".mov", ".avi", ".mkv", ".webm"]:
            return "VIDEO", ext, "video/mp4"
        elif ext in [".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"]:
            return "AUDIO", ext, "audio/mpeg"
        elif ext == ".pdf":
            return "PDF", ".pdf", "application/pdf"

    except Exception:
        pass

    return "UNKNOWN", ext, "application/octet-stream"
