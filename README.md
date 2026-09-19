# TruthLens

### Digital Evidence Forensics & Verification Platform
**Smart India Hackathon Problem Statement PS-27 (KAVACH 2023)**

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

## 🔐 Credentials for Demo
- **Email**: `admin@evidence-x.local`
- **Password**: `admin123`

---

## 📜 Forensic Disclaimer
> "TruthLens provides automated forensic indicators and an investigative confidence assessment. Results should not be treated as conclusive proof of authenticity or manipulation and should be corroborated using established digital evidence forensic procedures and expert review."
