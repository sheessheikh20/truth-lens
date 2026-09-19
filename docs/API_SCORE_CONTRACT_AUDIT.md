# EVIDENCE-X — API Score Contract & Dummy-Score Audit Report

**Date**: August 19, 2026  
**Investigator**: Senior Forensic Officer (SIH PS-27)  
**Status**: COMPLETE & VERIFIED

---

## 1. MANDATORY AUDIT MATRIX

```text
0.45 PRODUCTION FALLBACKS:
0

PRE-ANALYSIS FABRICATED RISK:
0

DUPLICATE PROVENANCE ROUTES:
0

NULL AI SCORES PRESERVED:
YES

NULL FORENSIC SCORES PRESERVED:
YES

MAGIC-BYTE MIME AUTHORITATIVE:
YES

API/DB/DIRECT/PDF SCORE ALIGNMENT:
MATCH
```

---

## 2. DETAILED AUDIT FINDINGS & REMEDIATION SUMMARY

### A. Pre-Analysis Upload State (Pre-Analysis Placeholder Removal)
- **Previous State**: Ingesting a file set pre-analysis placeholders (`aiScore: 0.45`, `forensicScore: 0.45`, `forensicRiskScore: 50`, `forensicRiskLevel: "REVIEW REQUIRED"`).
- **Remediation**: Updated `upload_evidence()` in `backend/app/api/evidence.py` and SQLite schema in `backend/app/utils/db.py` to set:
  ```python
  analysisStatus = "PENDING"
  aiScore = None
  forensicScore = None
  forensicRiskScore = None
  forensicRiskLevel = "NOT_ANALYZED"
  verdict = "NOT_ANALYZED"
  ```

### B. Serialization & Fallback Clean-up
- **Previous State**: `round(ai_score, 4) if ai_score else 0.45` converted `None` $\rightarrow$ `0.45` AND `0.0` $\rightarrow$ `0.45`.
- **Remediation**:
  - `aiScore` serialization updated to `round(ai_score, 4) if ai_score is not None else None`.
  - `forensicScore` serialization updated to `round(forensic_score, 4) if forensic_score is not None else None`.
  - Legitimate `0.0` AI score is cleanly preserved as `0.0`.

### C. Magic-Byte MIME Authority
- **Previous State**: `mime_type = file.content_type or magic_mime` allowed spoofed client `Content-Type` headers to override magic-byte detection.
- **Remediation**: Forensic `mimeType` is set strictly to `magic_mime` returned by `detect_file_type_magic()`. Client header is preserved separately as `clientReportedMime`.

### D. Single Authoritative Provenance Endpoint
- **Previous State**: Two `GET /api/evidence/{id}/provenance` route handlers existed in `evidence.py`.
- **Remediation**: Duplicate route removed. Single authoritative handler calls `c2pa_service.verify_c2pa()` and returns SHA-256 and cryptographic integrity status.

---

## 3. AUTOMATED TEST SUITE VERIFICATION RESULTS

1. `test_api_contract_hardening.py`: **5 / 5 PASSED CLEANLY** (0.024s)
   - `test_archive_analyzer_null_ai_score` $\rightarrow$ **PASS**
   - `test_legitimate_zero_ai_score` $\rightarrow$ **PASS** (`0.0` preserved, NOT `0.45`)
   - `test_null_ai_score_preservation` $\rightarrow$ **PASS** (`None` preserved, NOT `0.45`)
   - `test_null_forensic_score_preservation` $\rightarrow$ **PASS** (`None` excluded cleanly)
   - `test_pre_analysis_upload_state` $\rightarrow$ **PASS** (`aiScore`, `forensicScore`, `forensicRiskScore` are `None`)
2. `test_forensic_hardening.py`: **11 / 11 PASSED CLEANLY** (0.221s).
3. `test_end_to_end.py`: **ALL CHECKS PASSED CLEANLY** (221 records in SQLite DB).
4. Vite React Frontend Build: **Built in 503ms** with zero errors (`cmd /c npm run build`).
