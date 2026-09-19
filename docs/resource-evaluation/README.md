# EVIDENCE-X Multi-Modal AI & Forensic Resource Registry

## Overview
This directory contains the systematic resource evaluation, AI model benchmark, and forensic tool selection reports for **EVIDENCE-X**, an AI-powered multi-modal digital evidence forensic verification platform built for Smart India Hackathon (**PS-27 / KAVACH 2023**).

---

## 📂 Documentation Directory Map

| Modality Document | Target Scope & Evidence Categories | Selected Primary Resource | Selected Fallback / Deterministic Engine |
| :--- | :--- | :--- | :--- |
| [1. Image Forensics](image.md) | JPG, PNG, WEBP, BMP, TIFF | `dima806/deepfake_vs_real_image_detection` (ViT-224) | OpenCV ELA + 2D-FFT Frequency Noise Physics |
| [2. Video Forensics](video.md) | MP4, MOV, AVI, MKV, WEBM | Inter-frame Temporal Jitter + OpenCV Face Crops | Frame Sampling + Audio-Video Sync Drift |
| [3. Audio Forensics](audio.md) | MP3, WAV, M4A, AAC, FLAC, OGG | Librosa STFT Spectrogram & MFCC Physics | Spectral Flux + Pitch Monotonicity Splicing |
| [4. PDF Forensics](pdf.md) | PDF Documents | PyPDF / PyMuPDF Structural Analysis | Page-level Image Rendering & OCR Layout |
| [5. Scanned Document](scanned-document.md) | Scanned Images, Contracts | PyTesseract OCR Engine | Visual Edge Discontinuity & Line Alignment |
| [6. Text Forensics](text.md) | TXT, MD, RTF Files | Deterministic Linguistic Metrics (TTR Richness) | `NO VALIDATED MODEL` (AI Text Detector Unavailable) |
| [7. Office Documents](office-documents.md) | DOC, DOCX | OOXML Zip-Structure Parser | VBA Macro Script Detector (`vbaProject.bin`) |
| [8. Spreadsheets](spreadsheets.md) | XLS, XLSX | OpenPyXL Workbook Inspector | Hidden Sheet & External Link Detector |
| [9. Presentations](presentations.md) | PPT, PPTX | Python-PPTX Structural Inspector | Embedded Image Extractor -> Image Forensic Router |
| [10. Archives](archives.md) | ZIP, 7Z, TAR, GZ | Zip-Slip Sanitizer & Safe Inspection Engine | Nested Evidence Router & Payload Detector |
| [11. Final Selection](final-selection.md) | **Master Resource Summary & Architecture Registry** | **Complete Multi-Modal Production Registry** | **10-Modality Forensic Verification Matrix** |

---

## 🎯 Evaluation Principles & Rules
1. **Zero Fabrication**: Accuracy, F1 scores, dataset splits, and latency benchmarks are reported ONLY when verified empirically or documented in official model cards.
2. **Deterministic-First Forensics**: AI neural model predictions serve as ONE weighted signal (45%) alongside physical signal analyzers (40%), metadata (15%), and cryptographic SHA-256 integrity.
3. **No Automatic Fake Labels**: Missing provenance or metadata anomalies return `PROVENANCE NOT VERIFIED` or `REVIEW REQUIRED`, never an unverified "FAKE" label.
