import os
import zipfile
from typing import Dict, Any, List
from pathlib import Path

class ArchiveAnalyzer:
    def analyze(self, file_path: Path, evidence_id: str) -> Dict[str, Any]:
        findings = []
        suspicious = False

        try:
            with zipfile.ZipFile(file_path, 'r') as zip_ref:
                for member in zip_ref.infolist():
                    # Zip-Slip check
                    if member.filename.startswith("/") or ".." in member.filename:
                        findings.append({
                            "type": "ZIP_SLIP_ATTEMPT",
                            "severity": "CRITICAL",
                            "description": f"Zip-Slip path traversal vulnerability detected: {member.filename}"
                        })
                        suspicious = True

                    # Executable payload check inside archive
                    if member.filename.endswith(('.exe', '.bat', '.sh', '.vbs', '.dll', '.scr')):
                        findings.append({
                            "type": "EXECUTABLE_PAYLOAD_IN_ARCHIVE",
                            "severity": "HIGH",
                            "description": f"Executable or script payload discovered inside archive: {member.filename}"
                        })
                        suspicious = True

            forensic_score = 0.85 if suspicious else 0.10
            return {
                "ai_score": None,
                "forensic_score": forensic_score,
                "findings": findings,
                "details": {
                    "archiveType": file_path.suffix.lstrip("."),
                    "suspiciousPayload": suspicious
                }
            }
        except Exception as e:
            is_7z = file_path.suffix.lower() == ".7z"
            return {
                "ai_score": None,
                "forensic_score": None,
                "findings": [{
                    "type": "UNSUPPORTED_ARCHIVE_FORMAT" if is_7z else "ARCHIVE_PARSING_ERROR",
                    "severity": "HIGH",
                    "description": f"Failed to parse archive: {e}"
                }],
                "details": {
                    "error": str(e),
                    "formatStatus": "7Z_UNSUPPORTED" if is_7z else "ARCHIVE_ERROR"
                }
            }

archive_analyzer = ArchiveAnalyzer()
