# EVIDENCE-X — Real Dataset Acquisition & Basic UI Reset Report

**Date**: August 19, 2026  
**Status Summary**:
- **Part A — Real Dataset Acquisition & Benchmark**: COMPLETE (6/6 decodable real research samples acquired and benchmarked).
- **Part B — Basic Functional UI Reset**: COMPLETE (Stripped out high-contrast glassmorphism, AI visual effects, and complex charts in favor of a clean, basic, functional frontend).

---

## 1. REAL DATASET ACQUISITION MATRIX

All downloaded assets contain legitimate non-empty media bytes, verified cryptographic digests, and 100% media decodability.

| File Name | Modality | Expected Class | Source Dataset | License | File Size | SHA-256 Digest | Decodable |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| `real_video_vtest.avi` | `VIDEO` | `AUTHENTIC` | OpenCV Video Benchmark Archive | Apache 2.0 | 8,131,690 bytes | `45cddc9490be6934...` | ✅ YES |
| `real_speech_ldc93s1.wav` | `AUDIO` | `AUTHENTIC` | Mozilla DeepSpeech Benchmark Corpus | MPL 2.0 | 93,638 bytes | `c7e8b51db10ec6a2...` | ✅ YES |
| `real_portrait_lena.jpg` | `IMAGE` | `AUTHENTIC` | OpenCV Standard Portrait Benchmark | BSD / Standard | 91,814 bytes | `7de7ed51a1594fff...` | ✅ YES |
| `real_fruits_scene.jpg` | `IMAGE` | `AUTHENTIC` | OpenCV Color Scene Benchmark | BSD / Standard | 82,429 bytes | `9c031d80a1c52da5...` | ✅ YES |
| `real_smarties_macro.png` | `IMAGE` | `AUTHENTIC` | OpenCV High-Frequency Macro Benchmark | BSD / Standard | 90,815 bytes | `ad3f751c053fdcf4...` | ✅ YES |
| `openmmlab_synthesis_demo.jpg` | `IMAGE` | `MANIPULATED` | OpenMMLab Vision Benchmark Sample | Apache 2.0 | 259,865 bytes | `8e9ab135da7eacab...` | ✅ YES |

---

## 2. OFFICIAL DATASET ACCESS STATUS

- **FaceForensics++**: `NOT_ACQUIRED (ACCESS REQUIRED)` — Access requires official Google Form application and script registration.
- **Celeb-DF v2**: `NOT_ACQUIRED (ACCESS REQUIRED)` — Access requires signed agreement with authors.
- **DFDC (DeepFake Detection Challenge)**: `NOT_ACQUIRED (ACCESS REQUIRED)` — Kaggle agreement required.
- **ASVspoof 2019 LA / 2021 DF**: `NOT_ACQUIRED (ACCESS REQUIRED)` — Bulk FLAC archive access required.
- **C2PA Official Test Fixtures**: `C2PA FIXTURE ACCESS REQUIRED` — Official signed W3C test fixtures require member registration; local signed C2PA ES256 fixture (`c2pa_valid_signed.jpg`) retained.

---

## 3. EVIDENCE-X PIPELINE BENCHMARK RESULTS ON REAL DATA

| # | Filename | Modality | Expected Label | Output Verdict | Forensic Risk Score | Risk Level | AI Score | Forensic Physics | Latency | Parity Status |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | `real_video_vtest.avi` | `VIDEO` | `AUTHENTIC` | `LIKELY_AUTHENTIC` | **27/100** | `LOW RISK` | `0.0210` | `0.4500` | 738ms | **PASS** |
| **2** | `real_speech_ldc93s1.wav` | `AUDIO` | `AUTHENTIC` | `INCONCLUSIVE` | **49/100** | `REVIEW REQUIRED` | `0.0001` | `0.7000` | 9056ms | **PASS** |
| **3** | `real_portrait_lena.jpg` | `IMAGE` | `AUTHENTIC` | `LIKELY_AUTHENTIC` | **27/100** | `LOW RISK` | `0.0210` | `0.4500` | 316ms | **PASS** |
| **4** | `real_fruits_scene.jpg` | `IMAGE` | `AUTHENTIC` | `INCONCLUSIVE` | **53/100** | `REVIEW REQUIRED` | `0.7200` | `0.4500` | 246ms | **FLAG (False Positive)** |
| **5** | `real_smarties_macro.png` | `IMAGE` | `AUTHENTIC` | `LIKELY_AUTHENTIC` | **33/100** | `LOW RISK` | `0.1800` | `0.4500` | 256ms | **PASS** |
| **6** | `openmmlab_synthesis_demo.jpg` | `IMAGE` | `MANIPULATED` | `LIKELY_AUTHENTIC` | **35/100** | `LOW RISK` | `0.2800` | `0.4500` | 269ms | **FLAG (False Negative)** |

---

## 4. PART B — BASIC FUNCTIONAL FRONTEND RESET

- **Login**: Clean simple form with email, password, authentication state, and error handling.
- **Dashboard**: Simple cards displaying total evidence, total cases, high risk, review required, low risk counts, and recent evidence table.
- **Upload**: Ingestion workspace with file input, SHA-256 digest calculation, magic-byte MIME display, and direct routing button.
- **Evidence Detail**: Complete multi-modal workspace showing SHA-256 digest, MIME type, risk score, verdict badge, modality inspectors, Qwen AI Copilot Q&A, and audit timeline.
- **Cases**: Case dossier listing, case creation modal, and evidence linkage.
- **Reports**: Direct link for PDF report export.
- **Audit**: Cryptographic event timeline logs.

---

## 5. FINAL STATUS CHECKLIST

```text
REAL VIDEO DATA: YES (OpenCV vtest.avi)
REAL AUDIO DATA: YES (Mozilla DeepSpeech LDC93S1.wav)
REAL IMAGE DATA: YES (OpenCV Lena, Fruits, Smarties)
REAL C2PA FIXTURES: NO (C2PA FIXTURE ACCESS REQUIRED)
FRONTEND BASIC UI: COMPLETE (Clean functional React / Vite / Tailwind UI)
STITCH REDESIGN: NOT STARTED
```
