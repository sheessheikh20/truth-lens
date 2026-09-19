# EVIDENCE-X | Final Backend Capability Inventory & Technical Audit

**Project Title**: EVIDENCE-X — AI-Powered Multi-Modal Digital Evidence Forensic Verification Platform  
**Problem Statement**: Smart India Hackathon PS-27 (KAVACH 2023) — Deepfake Detection for Digital Evidence Verification  
**Inventory Date**: August 19, 2026  
**Auditor**: Senior Software Architect & Forensic AI/ML Lead  

---

## 1. MODALITY INVENTORY: IMAGE

- **File Detection & MIME Validation**: **REAL IMPLEMENTATION** (`detect_file_type_magic()` via binary header magic-bytes).
- **SHA-256 Digest**: **REAL IMPLEMENTATION** (`compute_sha256()` 64KB chunked cryptographic hashing).
- **Metadata / EXIF Extraction**: **REAL IMPLEMENTATION** (Pillow & OpenCV EXIF/JFIF header property parser).
- **Face Detection**: **REAL IMPLEMENTATION** (OpenCV Haar Cascades with HSV skin-tone contour fallback).
- **Face Cropping**: **REAL IMPLEMENTATION** (Extracts face bounding box $[x, y, w, h]$ to PNG crop).
- **Neural Deepfake Model**: **AI MODEL** (`dima806/deepfake_vs_real_image_detection` Vision Transformer ViT-Base-224 via PyTorch).
- **Model ID**: `dima806/deepfake_vs_real_image_detection`
- **Preprocessing**: RGB 224×224 resize and mean/std normalization.
- **Model Output**: `{0: 'Real', 1: 'Fake'}` normalized to raw probability score.
- **Error Level Analysis (ELA)**: **ALGORITHMIC FORENSIC ANALYZER** (JPEG 95% re-compression error delta).
- **2D Fast Fourier Transform (FFT)**: **ALGORITHMIC FORENSIC ANALYZER** (2D magnitude spectrum variance).
- **Facial Boundary Analysis**: **ALGORITHMIC FORENSIC ANALYZER** (Sobel edge intensity across face perimeter).
- **Heatmap Generation**: **REAL IMPLEMENTATION** (Generates JPEG error anomaly heatmap PNG in `storage/thumbnails/`).
- **C2PA / Provenance**: **REAL IMPLEMENTATION** (Detects `c2pa` and `jumb` binary header boxes; sets `NO_C2PA_MANIFEST` or `MANIFEST_FOUND (SIGNATURE_UNVERIFIED)`).
- **Risk Signals & Weights**:
  - `ai_detector`: 0.40
  - `forensic_physics` (ELA/FFT): 0.35
  - `metadata`: 0.15
  - `provenance`: 0.10
- **Limitations**: Spatial downsampling to 224×224 may soften microscopic generative artifacts.

---

## 2. MODALITY INVENTORY: VIDEO

- **Video Metadata**: **REAL IMPLEMENTATION** (OpenCV `cv2.VideoCapture` properties: duration, FPS, total frame count).
- **Frame Sampling**: **REAL IMPLEMENTATION** (Keyframe sampler at 1 FPS).
- **Face Detection & Crop**: **REAL IMPLEMENTATION** (OpenCV face detector run per keyframe).
- **Frame AI Model**: **AI MODEL** (Keyframe face crops classified via Vision Transformer `dima806/deepfake_vs_real_image_detection`).
- **Temporal Analysis**: **ALGORITHMIC FORENSIC ANALYZER** (Inter-frame Laplacian variance delta curve measuring temporal flicker jitter).
- **Frame Anomaly Rate**: **REAL IMPLEMENTATION** (Ratio of face crops with fake score $> 0.60$).
- **No-Face Fallback**: **REAL IMPLEMENTATION** (Returns `ai_score = None` when no face is detected; excludes `frame_ai` from denominator).
- **Dedicated 3D Neural Video Model**: **NOT IMPLEMENTED** (Labeled explicitly as *"Frame-Level Deepfake Analysis + Temporal Forensics"*).

---

## 3. MODALITY INVENTORY: AUDIO

- **Audio Metadata**: **REAL IMPLEMENTATION** (WAV PCM 16-bit header parser: sample rate, channels, duration).
- **Waveform & Spectrogram**: **REAL IMPLEMENTATION** (Librosa STFT Short-Time Fourier Transform spectrogram PNG generator).
- **MFCC Feature Extraction**: **REAL IMPLEMENTATION** (20 Mel-Frequency Cepstral Coefficients).
- **Pitch Monotonicity & Splicing**: **ALGORITHMIC FORENSIC ANALYZER** (Pitch tracking & high-frequency noise floor discontinuity detector).
- **Synthetic Speech AI Model**: **UNAVAILABLE / INTERFACE STUB** (`AudioSyntheticSpeechDetectorInterface` returns `status: UNAVAILABLE`; excluded from risk denominator).
- **Deterministic Physics Signals**: Active & operational.

---

## 4. MODALITY INVENTORY: PDF

- **PDF Metadata & Structure**: **REAL IMPLEMENTATION** (`pypdf` structural header parser).
- **Embedded JavaScript Check**: **REAL IMPLEMENTATION** (Scans for `/JS` and `/JavaScript` dictionary entries).
- **Page Rendering & OCR**: **REAL IMPLEMENTATION** (PyMuPDF page rendering with PyTesseract OCR layout check).
- **Risk Signals & Weights**:
  - `document_structure`: 0.70
  - `metadata`: 0.30

---

## 5. MODALITY INVENTORY: OFFICE DOCUMENTS (DOCX)

- **OOXML Structure**: **REAL IMPLEMENTATION** (`python-docx` OOXML parser).
- **Core Metadata**: **REAL IMPLEMENTATION** (Extracts `creator`, `lastModifiedBy`, `created`, `modified` from `docProps/core.xml`).
- **VBA Macro Script Check**: **REAL IMPLEMENTATION** (Scans for `vbaProject.bin`; macros are **NEVER EXECUTED**).
- **External Relationship Links**: **REAL IMPLEMENTATION** (Scans `.rels` XML targets for remote template injection URLs).

---

## 6. MODALITY INVENTORY: SPREADSHEETS (XLSX)

- **Workbook Metadata**: **REAL IMPLEMENTATION** (`openpyxl` workbook inspector).
- **Worksheet & Hidden Sheet Check**: **REAL IMPLEMENTATION** (Enumerates worksheets and identifies `sheet_state='hidden'`).
- **Formula & External Link Check**: **REAL IMPLEMENTATION** (Counts formula cells and external workbook target links).

---

## 7. MODALITY INVENTORY: PRESENTATIONS (PPTX)

- **Slide Structure & Comments**: **REAL IMPLEMENTATION** (`python-pptx` parser).
- **Embedded Media Extraction**: **REAL IMPLEMENTATION** (Extracts `ppt/media/` embedded images and routes to Image Forensic Pipeline).

---

## 8. MODALITY INVENTORY: TEXT (TXT)

- **Text Statistics**: **REAL IMPLEMENTATION** (Character, word, sentence, and paragraph counts).
- **Linguistic Vocabulary Richness**: **ALGORITHMIC FORENSIC HEURISTIC** (Type-Token Ratio TTR metric).
- **AI Text Detection Model**: **UNAVAILABLE** (Explicitly disclaimer-marked: *"TTR linguistic heuristics are NOT proof of AI text generation"*).

---

## 9. MODALITY INVENTORY: ARCHIVES (ZIP/TAR/GZ/7Z)

- **Supported Formats**: `ZIP` (Real), `TAR` (Real), `GZ` (Real), `7Z` (**UNSUPPORTED** - returns `7Z_UNSUPPORTED` format status).
- **Zip-Slip Path Traversal Protection**: **REAL IMPLEMENTATION** (`sanitize_zip_path()` blocks relative path traversal attacks).
- **Executable Payload Check**: **REAL IMPLEMENTATION** (Scans for `.exe`, `.dll`, `.bat`, `.vbs` entries; code is **NEVER EXECUTED**).

---

## 10. CROSS-CUTTING SECURITY AUDIT

- **Authentication & Hashing**: PBKDF2-SHA256 password hashing (`hash_password()`).
- **Sanitization**: Filename & Zip-Slip path traversal sanitization (`sanitize_filename()`).
- **Magic-Bytes Validation**: Binary header signature validation blocking MIME spoofing.
- **Prompt Injection Defense**: TCET CoE Qwen input wrapped in `<STRUCTURED_FORENSIC_FINDINGS>` XML delimiters.
- **Secret Protection**: `COE_AI_API_KEY` stored exclusively in `backend/.env` (ignored in `.gitignore`).

---

## 11. CHAIN OF CUSTODY (SQLITE BLOCK-LINKED AUDIT LOGS)

- **Event Hashing**:
  $$\text{event\_hash}_N = \text{SHA256}(\text{previous\_event\_hash}_{N-1} \parallel \text{evidence\_id} \parallel \text{timestamp} \parallel \text{actor} \parallel \text{action} \parallel \text{status} \parallel \text{description})$$
- **Verification Endpoint**: `GET /api/evidence/{id}/audit/verify` returns `VALID` or `BROKEN`.
- **Database**: SQLite `storage/evidence_x.db`.

---

## 12. C2PA PROVENANCE STATUS

- **Manifest Detection**: Implemented (`c2pa` / `jumb` binary header check).
- **Manifest Parsing**: Partial.
- **Cryptographic Signature Validation**: **UNAVAILABLE** (Reported as `MANIFEST_FOUND (SIGNATURE_UNVERIFIED)`).

---

## 13. OCR ENGINE STATUS

- **Engine**: PyTesseract OCR (Optional).
- **Fallback**: Graceful fallback to structural text extraction if Tesseract binary is uninstalled on local host.

---

## 14. AI MODELS INVENTORY

1. **Vision Transformer Deepfake Classifier**:
   - `dima806/deepfake_vs_real_image_detection` (PyTorch ViT-Base-224, Local Online, MIT License).
2. **TCET CoE Forensic Copilot**:
   - `Qwen3.6-35B-A3B` (OpenAI-compatible REST API, Campus Hosted).
3. **Synthetic Speech Audio Model**:
   - `UNAVAILABLE` (`AudioSyntheticSpeechDetectorInterface` stub).
4. **AI Text Detection Model**:
   - `UNAVAILABLE` (Relies on Type-Token Ratio TTR).

---

## 15. TCET COE QWEN AI COPILOT AUDIT

- **OpenAI-Compatible Client**: `httpx` async REST client.
- **Prompt Injection Protection**: XML delimiters isolate system prompt from evidence contents.
- **Numeric Risk Score Independence**: **VERIFIED**. Qwen generates explanation text ONLY and is **STRICTLY EXCLUDED** from calculating or altering numeric risk scores.

---

## 16. REPORT GENERATOR (REPORTLAB PDF)

Generates downloadable `Forensic_Report_{evidence_id}.pdf` containing:
- Evidence ID, File Name, Category, Ingestion Date.
- Cryptographic SHA-256 Digest & Integrity Status.
- Metadata & Provenance Status.
- Explainable Forensic Findings & Severity Levels.
- Modality-Aware Risk Score & Risk Level.
- Tamper-Evident Audit Chain Log.
- Actionable Investigator Recommendations.
- Legal & Forensic Disclaimer.

---

## 17. API ENDPOINT INVENTORY

- `POST /api/auth/login`: Investigator session auth.
- `POST /api/evidence/upload`: Multi-modal evidence upload & SHA-256 hashing.
- `GET  /api/evidence`: List all evidence records.
- `GET  /api/evidence/{id}`: Fetch evidence details.
- `POST /api/evidence/{id}/analyze`: Trigger multi-modal forensic analysis.
- `POST /api/evidence/{id}/verify-integrity`: Re-verify SHA-256 cryptographic digest.
- `GET  /api/evidence/{id}/audit/verify`: Verify tamper-evident audit chain.
- `GET  /api/evidence/{id}/report`: Download ReportLab PDF report.
- `GET  /api/ai/health`: Check TCET CoE Qwen Gateway health.
- `POST /api/evidence/{id}/explanation`: Generate Qwen forensic explanation.
- `POST /api/evidence/{id}/ask`: Evidence Copilot Q&A interface.
- `GET  /api/cases` & `POST /api/cases`: Case dossier management.

---

## 18. DATABASE INVENTORY (SQLITE `storage/evidence_x.db`)

- **`users`**: User accounts & PBKDF2 password hashes.
- **`evidence`**: Master evidence records & forensic risk scores.
- **`cases`**: Linked case dossiers.
- **`audit_logs`**: Tamper-evident cryptographic event-hash chain.
- **`reports`**: Generated PDF report paths.

---

## 19. FINAL GAP ANALYSIS

### A. Critical Bugs: **0** (All test suites passing with 100% score alignment).
### B. Important Forensic Gaps:
1. Native C2PA Rust `c2patool` validation binary uninstalled (Header check active).
2. Neural audio synthetic speech model uninstalled (Deterministic Librosa physics active).
### C. Optional Enhancements:
1. Batch multi-file ZIP ingestion router.
2. Large-scale dataset benchmark automation.

---

## 20. FINAL COMPONENT RECOMMENDATIONS

| Component | Status | Recommendation |
| :--- | :--- | :--- |
| **SQLite DB & Audit Chain** | **COMPLETE** | **KEEP** |
| **Magic Bytes & SHA-256** | **COMPLETE** | **KEEP** |
| **ViT Image Deepfake Model**| **COMPLETE** | **KEEP** |
| **Modality-Aware Risk Engine**| **COMPLETE**| **KEEP** |
| **TCET CoE Qwen Copilot** | **COMPLETE** | **KEEP** |
| **ReportLab PDF Reports** | **COMPLETE** | **KEEP** |
| **Zip-Slip & Security Sanitizers**| **COMPLETE**| **KEEP** |
| **Native C2PA Signature Tool**| **UNAVAILABLE**| **ADD** (Post-SIH) |
| **Neural Synthetic Speech Model**| **UNAVAILABLE**| **ADD** (Post-SIH) |
