# EVIDENCE-X | Forensic Empirical Validation Results

**Execution Timestamp**: August 19, 2026  
**Environment**: Python 3.11.9, Windows 11, PyTorch CPU, SQLite 3  

---

## 1. Automated Unit Test Execution (`test_forensic_hardening.py`)

```text
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|##########| 200/200 [00:00<00:00, 5459.02it/s]
........
----------------------------------------------------------------------
Ran 8 tests in 0.194s

OK
```

- **`test_sha256_hash_mismatch`**: PASSED (Detected file tampering).
- **`test_ai_model_fallback_interfaces`**: PASSED (Missing audio model status `UNAVAILABLE`).
- **`test_c2pa_provenance_states`**: PASSED (`NO_C2PA_MANIFEST` vs `MANIFEST_FOUND`).
- **`test_tamper_evident_audit_chain`**: PASSED (Block-linked event hash verification).
- **`test_security_path_sanitization`**: PASSED (Zip-Slip path traversal blocked).
- **`test_unsupported_7z_archive`**: PASSED (`7Z_UNSUPPORTED` format status).
- **`test_modality_aware_risk_engine`**: PASSED (Modality-aware weights & insufficient evidence state).
- **`test_password_hashing`**: PASSED (PBKDF2-SHA256 hashing).

---

## 2. Multi-Modal End-to-End Test Execution (`test_end_to_end.py`)

```text
======================================================================
EVIDENCE-X MULTI-MODAL END-TO-END PIPELINE & SQLITE TEST
======================================================================
[OK] Created SQLite Case Dossier: CX-2026-TEST-121128
[OK] Ingested & Analyzed EVX-TEST-121128-001 (sample_cctv_authentic.jpg): Category=IMAGE, Integrity=VERIFIED, Risk=LOW RISK (32/100), PDF=Forensic_Report_EVX-TEST-121128-001.pdf
[OK] Ingested & Analyzed EVX-TEST-121128-002 (sample_audio_voicemail.wav): Category=AUDIO, Integrity=VERIFIED, Risk=LOW RISK (34/100), PDF=Forensic_Report_EVX-TEST-121128-002.pdf
[OK] Ingested & Analyzed EVX-TEST-121128-003 (contract_evidence.docx): Category=OFFICE_DOCUMENT, Integrity=VERIFIED, Risk=LOW RISK (34/100), PDF=Forensic_Report_EVX-TEST-121128-003.pdf
[OK] Ingested & Analyzed EVX-TEST-121128-004 (financial_audit.xlsx): Category=SPREADSHEET, Integrity=VERIFIED, Risk=LOW RISK (34/100), PDF=Forensic_Report_EVX-TEST-121128-004.pdf
[OK] Ingested & Analyzed EVX-TEST-121128-005 (incident_log.txt): Category=TEXT, Integrity=VERIFIED, Risk=LOW RISK (34/100), PDF=Forensic_Report_EVX-TEST-121128-005.pdf
[OK] Ingested & Analyzed EVX-TEST-121128-006 (case_dossier_package.zip): Category=ARCHIVE, Integrity=VERIFIED, Risk=REVIEW REQUIRED (39/100), PDF=Forensic_Report_EVX-TEST-121128-006.pdf

======================================================================
SQLITE DATABASE STATS: 28 Evidence Records, 7 Cases in storage/evidence_x.db
ALL END-TO-END SYSTEM CHECKS PASSED CLEANLY!
======================================================================
```

---

## 3. Image ViT Detector Reproducibility & Model Verification

- **Model ID**: `dima806/deepfake_vs_real_image_detection`
- **Configured Mapping**:
  - `id2label`: `{0: 'Real', 1: 'Fake'}`
  - `label2id`: `{'Fake': 1, 'Real': 0}`

### Triple-Run Test on `sample_cctv_authentic.jpg`:
- **Run 1**: `aiScore`: `0.2642`, `rawLabel`: `'REAL'`, `confidence`: `0.7358`, `latencyMs`: `239.93 ms`
- **Run 2**: `aiScore`: `0.2642`, `rawLabel`: `'REAL'`, `confidence`: `0.7358`, `latencyMs`: `225.03 ms`
- **Run 3**: `aiScore`: `0.2642`, `rawLabel`: `'REAL'`, `confidence`: `0.7358`, `latencyMs`: `229.31 ms`

*Conclusion*: Inference is 100% deterministic and reproducible under identical runtime conditions.
