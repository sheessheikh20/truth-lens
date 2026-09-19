# Master Multi-Modal Resource Selection & Registry Report

## Executive Summary
This document defines the final **Multi-Modal Resource Selection Registry** for **EVIDENCE-X**, covering all 10 supported digital evidence categories for Smart India Hackathon (**PS-27 / KAVACH 2023**).

Every evidence modality combines domain-specific forensic signal engines, metadata extraction, cryptographic SHA-256 integrity, and AI models where validated.

---

## 🏆 Master 10-Modality Resource Selection Matrix

| Modality Category | Primary Resource Engine | Fallback / Deterministic Engine | License | Offline Execution | Model / Tool Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. IMAGE** | `dima806/deepfake_vs_real_image_detection` | OpenCV ELA + 2D-FFT Physics Engine | MIT License | 100% Offline | **PRIMARY SELECTED** |
| **2. VIDEO** | OpenCV Frame Sampler + ViT Crop Engine | FFprobe Metadata + A/V Sync Drift | Apache 2.0 / LGPL | 100% Offline | **PRIMARY SELECTED** |
| **3. AUDIO** | Librosa STFT Spectrogram & MFCC | SciPy Spectral Flux & Splicing Check | ISC / BSD | 100% Offline | **PRIMARY SELECTED** |
| **4. PDF** | `pypdf` Structural & Metadata Inspector | PyMuPDF Page Renderer & OCR | BSD / AGPL | 100% Offline | **PRIMARY SELECTED** |
| **5. SCANNED DOC** | PyTesseract OCR Engine | OpenCV Edge Discontinuity Check | Apache 2.0 | 100% Offline | **PRIMARY SELECTED** |
| **6. TEXT** | Type-Token Ratio (TTR) Richness | Sentence & Phrase Duplication Check | Open-Source | 100% Offline | `AI MODEL UNAVAILABLE` |
| **7. OFFICE DOCS** | `python-docx` OOXML Core Inspector | Zip XML Parser & VBA Macro Check | MIT License | 100% Offline | **PRIMARY SELECTED** |
| **8. SPREADSHEETS**| `openpyxl` Worksheet & Hidden Inspector | OpenXML External Cell Link Checker | MIT License | 100% Offline | **PRIMARY SELECTED** |
| **9. PRESENTATIONS**| `python-pptx` Slide Structure Inspector | Embedded Image Extractor Router | MIT License | 100% Offline | **PRIMARY SELECTED** |
| **10. ARCHIVES** | `zipfile` Zip-Slip & Payload Inspector | Safe Nested File Pipeline Router | Standard Python | 100% Offline | **PRIMARY SELECTED** |

---

## 🎯 Important Legal & Forensic Disclaimers

1. **AI Model Outputs**: Reported as discrete indicators (e.g. *"AI Manipulation Indicator: 87%"*). Neural predictions are never labeled as absolute proof of fake content.
2. **Missing Provenance**: Missing C2PA manifests return `PROVENANCE NOT VERIFIED` (representing an un-verified origin, never labeled fake).
3. **Integrity Hash Verification**: SHA-256 hash mismatch returns `COMPROMISED` (meaning the digital file changed, not necessarily that it is a deepfake).
4. **Forensic Risk Score (0-100)**: Combines weighted signals (45% AI, 40% Forensic physics, 15% Metadata & SHA-256 integrity) into `LOW RISK`, `REVIEW REQUIRED`, or `HIGH RISK`.
