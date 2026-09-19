# EVIDENCE-X | Forensic Validation & Verification Plan

**Project**: EVIDENCE-X — Digital Evidence Forensic Verification Platform  
**Problem Statement**: Smart India Hackathon PS-27 (KAVACH 2023)  
**Date**: August 19, 2026  

---

## 1. Objectives

1. **Functional Validation**: Verify end-to-end execution across 10 digital evidence modalities without runtime crashes.
2. **Forensic Consistency & Reproducibility**: Confirm that identical input files yield deterministic, identical signal scores.
3. **Modality-Aware Risk Engine Validation**: Verify that signal weights and missing-signal normalization behave correctly.
4. **Tamper-Evident Chain-of-Custody Validation**: Confirm block-linked event hashing and audit tampering detection.
5. **Security & Input Sanitization**: Verify Zip-Slip path traversal defense, filename sanitization, and macro non-execution.

---

## 2. Validation Test Suite Matrix

| Category | Test Case | Target Capability | Expected Result |
| :--- | :--- | :--- | :--- |
| **Image** | `sample_cctv_authentic.jpg` | ELA, 2D-FFT, ViT Classifier | `LOW RISK` (32/100), Reproducible `aiScore: 0.2642` |
| **Audio** | `sample_audio_voicemail.wav` | Librosa Spectrogram, MFCC, Pitch | `LOW RISK` (34/100), `AI MODEL UNAVAILABLE` |
| **Office** | `contract_evidence.docx` | OOXML Core & Macro check | `LOW RISK` (34/100), Macro non-execution |
| **Spreadsheet**| `financial_audit.xlsx` | Worksheet & Hidden Sheet check | `LOW RISK` (34/100), Hidden sheets count |
| **Text** | `incident_log.txt` | Vocabulary Richness (TTR) | `LOW RISK` (34/100), Structural statistics |
| **Archive** | `case_dossier_package.zip` | Zip-Slip & Payload check | `REVIEW REQUIRED` (39/100), Zip-Slip protected |
| **Archive** | `sample_archive.7z` | Format Status check | `7Z_UNSUPPORTED` format status |
| **Security** | Zip-Slip Path Traversal | Path Sanitization | `ValueError` Exception caught |
| **Audit** | SQLite Audit Log Tampering | Cryptographic Hash Chain | `BROKEN` chain status upon tampering |
