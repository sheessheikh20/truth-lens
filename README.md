# TruthLens

### Digital Evidence Forensics & Verification Platform
**Digital Evidence and Media Authenticity Verification**

> *"Verify. Analyze. Preserve. Trust the Evidence."*

---

## 🌟 Overview

**TruthLens** is a digital evidence forensic verification platform. It enables investigators to ingest images, videos, audio, and documents; preserve chain of custody with SHA-256 digests; review content through learned-signal and forensic-physics checks; organize case dossiers; and generate formal PDF reports.

---

## 🛠️ Architecture & Tech Stack

### 1. 2-Layer Detection Architecture
- **Layer 1: PyTorch Deepfake Neural Classifier** — ResNet/CNN convolutional model evaluating spatial face manipulation patches.
- **Layer 2: Forensic Signal Engine** — ELA (Error Level Analysis), 2D Fast Fourier Transform (FFT) frequency spectrum noise, face boundary Sobel gradient, video frame temporal jitter, and Librosa audio spectral flux.
- **Multi-Factor Confidence Engine** — Aggregates neural predictions with physical signal artifacts and metadata EXIF anomalies into transparent verdicts (`LIKELY AUTHENTIC`, `INCONCLUSIVE`, `LIKELY MANIPULATED`).

### 2. Stack Components
- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, Recharts, Lucide React.
- **Backend**: Python 3.11, FastAPI, Uvicorn, PyTorch, OpenCV, NumPy, SciPy, Librosa.
- **Report Generator**: ReportLab PDF Engine.
- **Storage**: Local filesystem storage with atomic JSON file persistence (`storage/results`, `storage/audit`, `storage/reports`). **Zero PostgreSQL or external database requirements.**

---

## 📁 Repository Structure

```text
TruthLens/
├── frontend/             # React + Vite + TypeScript + Tailwind CSS Frontend
├── backend/              # FastAPI Python Backend & Forensic Analyzers
├── storage/              # Local Storage (evidence, results, reports, thumbnails, audit)
├── sample_data/          # Sample synthetic test media (Images, Audio)
├── docs/                 # System architecture, API, pipeline, and demo documentation
└── README.md             # Main Project Guide
```

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.10+
- Node.js v18+ & npm

### 1. Backend Setup & Launch
```bash
cd backend
python -m venv venv

# On Windows PowerShell / CMD:
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt

# Seed sample synthetic data
python seed_sample_data.py

# Launch FastAPI Server (Port 8000)
uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup & Launch
Open a new terminal window:
```bash
cd frontend
cmd /c npm install
cmd /c npm run dev
```

Open `http://localhost:5173` in your browser.

---

## 🤖 AI Pair-Programming & Forensic Model Extension Guide

When instructing an AI assistant to enhance or extend the TruthLens forensics pipeline:

### 1. Forensic Pipeline Pipeline Flow (`backend/app/forensics/`)
- Ingestion begins at `/api/analyze` where the SHA-256 hash is computed immediately to guarantee the chain of custody.
- **Image Pipeline**:
  - `face_detector.py`: Extracts face ROIs using OpenCV Haar / MTCNN.
  - `frequency_analyzer.py`: 2D FFT magnitude spectrum to spot periodic interpolation artifacts typical of GANs and Diffusion models.
  - `noise_analyzer.py`: Error Level Analysis (ELA) saving at 95% JPEG quality to reveal differential compression blocks.
  - `boundary_analyzer.py`: Sobel edge gradients around face contours to spot boundary blending seams.
- **Audio Pipeline**:
  - `audio_analyzer.py`: Librosa Mel-spectrogram & Spectral Rolloff to detect vocoder synthesis cutoffs (>16 kHz silence or artificial phase consistency).
- **Video Pipeline**:
  - Extracts 1 frame per second, assesses face jitter, lighting consistency across temporal frames, and audio-video lip synchronization.

### 2. Multi-Factor Verdict Decision Matrix
- Never rely on raw neural softmax outputs alone.
- Final verdict formula in `confidence_engine.py`:
  $$\text{Verdict Score} = 0.45 \times \text{Neural Score} + 0.35 \times \text{Physics Signal Anomaly} + 0.20 \times \text{Metadata Integrity}$$
- Results are logged atomically into `storage/results/{evidence_id}.json` with cryptographic timestamping.

### 3. Adding a New Forensic Detector:
1. Create a detector class in `backend/app/forensics/detectors/`.
2. Implement standard `analyze(media_path: str) -> DetectorResult` interface returning confidence `[0.0, 1.0]`, heatmap/spectrogram visual artifacts, and human-readable diagnostic reasoning.
3. Register the new detector in `ForensicPipelineOrchestrator`.
4. Add corresponding visual inspection tabs in `frontend/src/components/results/`.

---

## 🎯 Unfinished Features & Active Roadmap

- [ ] **C2PA Authenticity Metadata Parser**: Verify provenance manifests, cryptographic hardware camera signatures, and edits history.
- [ ] **Audio-Visual Lip Sync (Wav2Lip Detection)**: Cross-modal feature extraction checking phoneme-viseme correlation.
- [ ] **Zero-Shot Diffusion Detector**: Specialized latent noise reconstruction model specifically tuned for Midjourney v6, Stable Diffusion XL, and FLUX.1.
- [ ] **Batch Folder Ingestion**: Command-line and drag-and-drop batch ingestion of entire crime scene forensic storage disks.

---

## 📜 Forensic Disclaimer
> "TruthLens provides automated forensic indicators and an investigative confidence assessment. Results should not be treated as conclusive proof of authenticity or manipulation and should be corroborated using established digital evidence forensic procedures and expert review."
