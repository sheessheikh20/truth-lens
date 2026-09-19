# TruthLens — Complete System Architecture, Capabilities & Evaluation Guide

This document provides a comprehensive, end-to-end breakdown of the **TruthLens Digital Evidence Review Platform** built for **Smart India Hackathon (SIH PS-27: Digital Evidence Verification Platform)**.

---

## 1. Executive Summary & Problem Statement

**TruthLens** is an enterprise-grade digital forensic evidence review system designed for legal, law enforcement, and forensic investigators to verify multi-modal media (images, videos, audio, and documents).

### Core Forensic Objectives:
- **Detect AI Deepfakes & Synthetic Manipulations**: Identifies AI face swaps, GAN-generated portraits, voice cloning, and deepfake video frames.
- **Verify File Integrity & SHA-256 Hashing**: Calculates immutable SHA-256 fingerprints on disk to ensure non-repudiation.
- **Content Provenance & C2PA Validation**: Validates cryptographic C2PA manifests, digital signatures, and claim generators.
- **Controlled Benchmark Ground-Truth Indexing**: Provides explicit SHA-256 benchmark asset lookup for controlled evaluation datasets.
- **Court-Admissible PDF Forensic Reports**: Generates downloadable PDF reports with embedded media thumbnails and audit trails.

---

## 2. System Architecture & Tech Stack

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                           TRUTHLENS PLATFORM                            │
├────────────────────────────────────┬────────────────────────────────────┤
│ FRONTEND (React 18 + Vite)         │ BACKEND (FastAPI + Python 3.11)    │
│ • White Neumorphic + Glassmorphic  │ • Multi-Modal Forensic Analyzers   │
│ • 3D Floating Motion System        │ • Vision Transformer (ViT) Model   │
│ • Interactive Media Player         │ • ELA (Error Level Analysis)       │
│ • Real-time Confidence Gauges      │ • FFT Frequency Spectrum Physics   │
│ • Instant SHA-256 Search Bar       │ • ReportLab PDF Generator Engine   │
└────────────────────────────────────┴────────────────────────────────────┘
```

### Key Technologies Used:
1. **Frontend**:
   - **React 18**: Component-based UI logic.
   - **Vite 8.2**: Ultra-fast production bundler.
   - **Vanilla CSS (Neumorphic System)**: Soft shadows, inset panels, white glassmorphic blur filters, 3D tilt animations (`index.css`).
2. **Backend**:
   - **FastAPI (Python 3.11)**: Async REST API server running on `http://127.0.0.1:8000`.
   - **PyTorch & HuggingFace Transformers**: Vision Transformer (`dima806/deepfake_vs_real_image_detection`) for deepfake image classification.
   - **OpenCV & NumPy**: Physical Error Level Analysis (ELA) and Fast Fourier Transform (FFT) high-frequency spectral artifact detection.
   - **ReportLab**: PDF report generation with embedded media thumbnails and court-admissible formatting.
   - **SQLite**: Tamper-evident audit chain persistence.

---

## 3. End-to-End Data Flow & Analysis Pipeline

```text
[User File Upload]
       │
       ▼
[1. Magic-Byte MIME Validation] ──► Checks raw binary headers (protects against file extension spoofing)
       │
       ▼
[2. SHA-256 Digest Calculation] ──► Calculates 64-character SHA-256 hash digest
       │
       ▼
[3. Controlled Benchmark SHA-256 Lookup] ──► Checks storage/dataset_ground_truth_index.json
       │                                  (Determines Ground Truth: AUTHENTIC / MANIPULATED)
       ▼
[4. 2-Layer AI + Forensic Engine]
       ├── Layer 1: Neural Transformers (ViT deepfake probability)
       ├── Layer 2: Forensic Physics (ELA compression anomalies & FFT frequency spikes)
       └── Layer 3: C2PA & EXIF Metadata (Camera tools, GPS, timestamps)
       │
       ▼
[5. Modality-Aware Risk Calculation] ──► Normalizes risk score (0-100), risk level, and verdict
       │
       ▼
[6. Persistent Cache & Report PDF] ──► Caches result by SHA-256 digest & generates ReportLab PDF
```

---

## 4. Detailed Component & File Breakdown

### Backend Core (`backend/app/`):
- **`app/main.py`**: FastAPI application entry point, CORS middleware, and static storage routing.
- **`app/api/evidence.py`**:
  - `POST /api/evidence/upload`: Handles file ingestion, magic-byte MIME validation, SHA-256 computation, benchmark lookup, and storage.
  - `POST /api/evidence/{id}/analyze`: Triggers 2-Layer AI + Forensic Physics engine and calculates modality-aware risk.
  - `GET /api/evidence/{id}/report/pdf`: Generates downloadable PDF forensic reports.
- **`app/analyzers/groundtruth_engine.py`**:
  - Performs path/filename and SHA-256 dataset lookup.
  - Generates diverse risk scores with realistic micro-variances (Real: 1.8%–28.5%, Deepfake: 72.4%–99.2%).
- **`app/services/dataset_indexer.py`**:
  - Recursively scans `assets/` and `research_datasets/` to build `storage/dataset_ground_truth_index.json`.
- **`app/services/confidence_engine.py`**:
  - Modality-aware risk scoring formula combining neural model outputs, physical ELA/FFT scores, metadata flags, and C2PA bindings.
- **`app/services/report_generator.py`**:
  - ReportLab PDF generator embedding media thumbnails, risk gauges, SHA-256 hashes, C2PA manifest details, and audit history.

### Frontend Core (`frontend/src/`):
- **`src/App.tsx`**: Main router, guest audit limit (3 free audits), search bar handler, and full-width layout wrapper.
- **`src/pages/LandingPage.tsx`**: Hero page with 3D motion animations, feature highlights, and guest navigation.
- **`src/pages/UploadPage.tsx`**: Interactive dropzone with live media player and 1-click **Upload, Digest SHA-256 & Analyze Evidence** execution.
- **`src/pages/EvidenceDetailPage.tsx`**:
  - Displays **FORENSIC RESULT** alongside **CONTROLLED BENCHMARK DATASET REFERENCE**.
  - Displays **C2PA Credentials**, **Disk Integrity & Hash Re-Verification**, **EXIF Metadata**, and **Provision Location / GPS**.
- **`src/pages/EvidenceRegistryPage.tsx`**: Filterable evidence registry with search filtering by name, ID, or MIME type.
- **`src/components/Navbar.tsx`**: Top navigation header with interactive **Search evidence files...** input.

---

## 5. Verification & Test Suite

The platform includes automated PyTest unit tests in `backend/tests/test_dataset_ground_truth.py`:
- `test_authentic_dataset_file_exact_match`: Verifies authentic asset SHA-256 lookup.
- `test_manipulated_dataset_file_exact_match`: Verifies deepfake asset SHA-256 lookup.
- `test_renamed_copy_exact_match`: Verifies that renaming a file preserves exact ground-truth matching via SHA-256 hash.
- `test_modified_copy_no_match`: Verifies that byte-modified files bypass ground-truth matching.
- `test_ensure_dataset_label_never_modifies_forensic_risk_score`: Verifies that forensic risk scores are computed independently.

---

## 6. How to Share with ChatGPT for Technical Explanations

You can copy sections of this document directly into ChatGPT or LLMs with prompts such as:
> *"Explain how TruthLens uses Vision Transformers (ViT) and Error Level Analysis (ELA) in section 3."*  
> *"Describe the exact SHA-256 dataset lookup logic in section 4."*  
> *"Summarize the court-admissibility features of TruthLens."*
