import os
import cv2
import numpy as np
import wave
import struct
import zipfile
from pathlib import Path
from docx import Document
import openpyxl

from app.config.settings import EVIDENCE_DIR

def generate_sample_image(path: Path, is_manipulated: bool = False):
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    for y in range(480):
        img[y, :] = [int(30 + y*0.1), int(40 + y*0.1), int(60 + y*0.1)]
    
    cv2.ellipse(img, (320, 240), (100, 130), 0, 0, 360, (180, 200, 230), -1)
    cv2.circle(img, (280, 210), 15, (255, 255, 255), -1)
    cv2.circle(img, (360, 210), 15, (255, 255, 255), -1)

    if is_manipulated:
        face_roi = img[150:330, 220:420]
        img[150:330, 220:420] = cv2.GaussianBlur(face_roi, (25, 25), 0)
        cv2.putText(img, "[DEEPFAKE PATCH]", (180, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    
    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), img)

def generate_sample_audio(path: Path):
    sample_rate = 16000
    duration_sec = 3
    num_samples = sample_rate * duration_sec
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        for i in range(num_samples):
            t = i / sample_rate
            val = int(10000 * np.sin(2 * np.pi * 440 * t))
            wav_file.writeframes(struct.pack('<h', val))

def generate_sample_docx(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    doc.add_heading("Digital Forensics Contract Agreement", 0)
    doc.add_paragraph("This non-disclosure agreement governs digital evidence chain of custody.")
    doc.core_properties.author = "Investigator Admin"
    doc.save(str(path))

def generate_sample_xlsx(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Financial Audit"
    ws["A1"] = "Transaction ID"
    ws["B1"] = "Amount"
    ws["A2"] = "TXN-901"
    ws["B2"] = 50000
    
    # Add hidden worksheet
    ws_hidden = wb.create_sheet(title="Hidden Offsets")
    ws_hidden["A1"] = "Offshore slush fund balance"
    ws_hidden.sheet_state = "hidden"
    wb.save(str(path))

def generate_sample_txt(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "CONFIDENTIAL INCIDENT LOG\n\nTarget server accessed at 02:40 UTC.\nLog files verified intact."
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def generate_sample_zip(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr("evidence_log.txt", "Chain of custody archive contents")
        z.writestr("payload.bat", "REM Suspicious script payload")

def seed():
    sample_dir = Path(__file__).resolve().parent.parent / "sample_data"

    generate_sample_image(sample_dir / "authentic_image" / "sample_cctv_authentic.jpg")
    generate_sample_image(sample_dir / "manipulated_image" / "sample_deepfake_face.jpg", is_manipulated=True)
    generate_sample_audio(sample_dir / "sample_audio" / "sample_audio_voicemail.wav")
    generate_sample_docx(sample_dir / "sample_documents" / "contract_evidence.docx")
    generate_sample_xlsx(sample_dir / "sample_spreadsheets" / "financial_audit.xlsx")
    generate_sample_txt(sample_dir / "sample_text" / "incident_log.txt")
    generate_sample_zip(sample_dir / "sample_archives" / "case_dossier_package.zip")

    print("Multi-modal sample data generated in sample_data/")

if __name__ == "__main__":
    seed()
