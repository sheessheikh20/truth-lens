import os
from PIL import Image, ExifTags
from pathlib import Path
from typing import Dict, Any, List

SUSPICIOUS_SOFTWARE = {
    "photoshop", "gimp", "deepfacelab", "faceapp", "adobe", "canva",
    "premiere", "after effects", "capcut", "inshot", "ffmpeg", "waifu2x"
}

class MetadataForensicAnalyzer:
    def extract(self, file_path: Path, mime_type: str) -> Dict[str, Any]:
        file_size = os.path.getsize(file_path)
        metadata = {
            "fileSize": file_size,
            "mimeType": mime_type,
            "resolution": None,
            "duration": None,
            "device": None,
            "software": None,
            "createdTimestamp": None,
            "gpsLocation": None,
            "suspiciousFlags": []
        }

        # Handle Image EXIF
        if file_path.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]:
            try:
                img = Image.open(file_path)
                metadata["resolution"] = f"{img.width}x{img.height}"
                
                exif_data = img._getexif()
                if exif_data:
                    for tag_id, value in exif_data.items():
                        tag = ExifTags.TAGS.get(tag_id, str(tag_id))
                        if tag == "Make" or tag == "Model":
                            device_make = str(value)
                            metadata["device"] = (metadata["device"] + " " + device_make).strip() if metadata["device"] else device_make
                        elif tag == "Software":
                            metadata["software"] = str(value)
                        elif tag == "DateTime" or tag == "DateTimeOriginal":
                            metadata["createdTimestamp"] = str(value)
                        elif tag == "GPSInfo":
                            metadata["gpsLocation"] = "GPS Metadata Present"

                # Check for suspicious editing software
                if metadata["software"]:
                    soft_lower = metadata["software"].lower()
                    for susp in SUSPICIOUS_SOFTWARE:
                        if susp in soft_lower:
                            metadata["suspiciousFlags"].append(f"Edited with software: '{metadata['software']}'")
                            break

                # Missing camera metadata flag (common in AI generated / web scraped media)
                if not metadata["device"]:
                    metadata["suspiciousFlags"].append("Camera EXIF metadata stripped or missing")

            except Exception:
                metadata["suspiciousFlags"].append("EXIF metadata unreadable or corrupted")

        return metadata

metadata_analyzer = MetadataForensicAnalyzer()
