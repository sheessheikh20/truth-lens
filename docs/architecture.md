# EVIDENCE-X System Architecture

EVIDENCE-X is a digital evidence forensic verification and deepfake detection platform designed for Smart India Hackathon PS-27 (KAVACH 2023).

## 1. System Overview

```text
       ┌────────────────────────────────────────────────────────┐
       │                 REACT TYPESCRIPT FRONTEND              │
       │    Command Dashboard • Ingestion • Workspace • Cases   │
       └───────────────────────────┬────────────────────────────┘
                                   │ HTTP API / Fast-API
       ┌───────────────────────────▼────────────────────────────┐
       │                   FASTAPI BACKEND API                  │
       │     Endpoints • Hash Verification • Report Engine     │
       └─────┬────────────────────────────────────────────┬─────┘
             │                                            │
   ┌─────────▼─────────┐                        ┌─────────▼─────────┐
   │ LAYER 1: AI MODEL │                        │ LAYER 2: FORENSICS│
   │ Neural Classifier │                        │ ELA • FFT • Librosa│
   └─────────┬─────────┘                        └─────────┬─────────┘
             │                                            │
             └─────────────────────┬──────────────────────┘
                                   │
                       ┌───────────▼───────────┐
                       │   CONFIDENCE ENGINE   │
                       │ Multi-Factor Decision │
                       └───────────┬───────────┘
                                   │
                       ┌───────────▼───────────┐
                       │  LOCAL JSON STORAGE   │
                       │ SHA-256 • Audit Logs  │
                       └───────────────────────┘
```

## 2. Technical Stack

- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, Recharts, Lucide React icons.
- **Backend**: Python 3.11, FastAPI, Uvicorn, Pydantic v2.
- **AI & Forensics**: PyTorch, OpenCV, NumPy, SciPy, Pillow, Librosa.
- **Report Engine**: ReportLab (PDF Generation).
- **Storage Layer**: Local filesystem (`storage/results`, `storage/audit`, `storage/reports`) using atomic JSON persistence. No PostgreSQL or external databases required.
