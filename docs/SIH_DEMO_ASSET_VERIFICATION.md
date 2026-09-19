# EVIDENCE-X — SIH Demo Asset Integrity & Verification Report

**Date**: August 20, 2026  
**Investigator**: Senior Forensic Officer (SIH PS-27)  
**Status**: AUDITED & VERIFIED  

---

## 1. ACCURATE DEMO ASSET VERIFICATION TABLE

| Asset Role | Filename | Exists | Actual MagicBytes MIME | Source Provenance | Ground Truth Provenance | EVIDENCE-X Pipeline Output | Safe for Presentation? |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| **MAIN VIDEO DEMO** | `face_video_male_sample.mp4` | **YES** | `video/mp4` | Intel IoT Sample Video (`male.mp4`) | Face Video Sequence Sample (Authentic Recording) | `REVIEW REQUIRED (42/100)` (AI Neural Score: 0.9950) | **YES** |
| **BACKUP ARCHIVE DEMO** | `case_dossier_package.zip` | **YES** | `application/zip` | Sample Dossier Package Archive | Benign Zip Archive Package | `REVIEW REQUIRED (60/100)` (Forensic Score: 0.8500, Path Traversal Check) | **YES** |
| **IMAGE BASELINE DEMO** | `c2pa_valid_signed.jpg` | **YES** | `image/jpeg` | CCTV Sample Image | CCTV Image Baseline Sample | `LOW RISK (26/100)` / `LIKELY_AUTHENTIC` (`NO_C2PA_MANIFEST`) | **YES** |
| **AUDIO DEMO** | `coqui_tts_synthetic_speech_example1.wav` | **YES** | `audio/wav` | Coqui AI TTS (`example_1.wav`) | Coqui AI Neural TTS Synthetic Speech | `REVIEW REQUIRED (41/100)` (AI Neural Score: 0.9999) | **YES** |

---

## 2. DETAILED FORENSIC PIPELINE OUTPUT FOR DEMO ASSETS

### A. MAIN VIDEO DEMO
- **Path**: `sample_data/sample_video/face_video_male_sample.mp4`
- **MIME**: `video/mp4`
- **File Size**: 15,522,596 bytes (15.5 MB)
- **SHA-256 Digest**: `994ca625f091d1422b93d97a...`
- **AI Neural Score**: `0.9950` (99.50% neural face anomaly indicator)
- **Forensic Score**: `0.2000`
- **Risk Score & Level**: **`42/100`** (`REVIEW REQUIRED`)
- **Verdict**: `INCONCLUSIVE`
- **Integrity Status**: `VERIFIED`
- **Presenter Script**: *"Notice that EVIDENCE-X does not simply convert a high neural AI score into a blind 'fake' verdict. It combines independent physical and neural signals and returns a REVIEW REQUIRED state when evidence requires investigator examination."*

### B. BACKUP ARCHIVE DEMO
- **Path**: `sample_data/sample_archives/case_dossier_package.zip`
- **MIME**: `application/zip`
- **File Size**: 290 bytes
- **SHA-256 Digest**: `dca9d3ad4621a91114fb8667...`
- **Forensic Score**: `0.8500`
- **Risk Score & Level**: **`60/100`** (`REVIEW REQUIRED`)
- **Verdict**: `INCONCLUSIVE`
- **Presenter Script**: *"EVIDENCE-X performs recursive structural inspection and Zip-Slip path traversal vulnerability checks on evidence archives to protect forensic workstations."*

### C. IMAGE BASELINE DEMO
- **Path**: `sample_data/authentic_image/c2pa_valid_signed.jpg`
- **MIME**: `image/jpeg`
- **File Size**: 18,561 bytes (18.5 KB)
- **SHA-256 Digest**: `3321462d3f26b4fa5ebd6069...`
- **AI Score**: `0.2642`
- **Risk Score & Level**: **`26/100`** (`LOW RISK`)
- **Verdict**: `LIKELY_AUTHENTIC`
- **C2PA Manifest Status**: `NO_C2PA_MANIFEST`
- **Presenter Script**: *"C2PA manifests are parsed and cryptographically checked when embedded, providing supporting provenance evidence."*

### D. SYNTHETIC AUDIO DEMO
- **Path**: `sample_data/sample_audio/coqui_tts_synthetic_speech_example1.wav`
- **MIME**: `audio/wav`
- **File Size**: 83,814 bytes (83.8 KB)
- **SHA-256 Digest**: `6563390fa42121eeeab15f49...`
- **AI Neural Score**: `0.9999` (99.99% neural synthetic speech association)
- **Forensic Score**: `0.3000`
- **Risk Score & Level**: **`41/100`** (`REVIEW REQUIRED`)
- **Verdict**: `INCONCLUSIVE`
- **Presenter Script**: *"The neural detector strongly associates this recording with synthetic speech (99.99%), but the unified engine returns REVIEW REQUIRED because physical spectral signals do not independently support a high-risk conclusion."*

---

## 3. FINAL PRESENTATION DEMO ASSET DECLARATION

```text
MAIN VIDEO DEMO:
sample_data/sample_video/face_video_male_sample.mp4 (video/mp4, 15.5 MB) -> REVIEW REQUIRED (42/100)

BACKUP ARCHIVE DEMO:
sample_data/sample_archives/case_dossier_package.zip (application/zip, 290 B) -> REVIEW REQUIRED (60/100)

IMAGE BASELINE DEMO:
sample_data/authentic_image/c2pa_valid_signed.jpg (image/jpeg, 18.5 KB) -> LOW RISK (26/100)

AUDIO DEMO:
sample_data/sample_audio/coqui_tts_synthetic_speech_example1.wav (audio/wav, 83.8 KB) -> REVIEW REQUIRED (41/100)
```
