# EVIDENCE-X | Document Forensics Hardening & Content Modification Methodology

**Document Title**: Document Content Modification & Tamper Indicator Architecture  
**Target Platform**: EVIDENCE-X Multi-Modal Forensic Verification Platform  
**Date**: August 19, 2026  

---

## 1. Executive Overview

Standard document security parsers check structural metadata (VBA macros, external template URLs, hidden worksheets). However, semantic text alterations (such as changing currency values or contract dates) require explicit content comparison against a known reference baseline.

EVIDENCE-X incorporates **Deterministic Content Modification Indicators (`CONTENT_MODIFICATION`)** across DOCX, XLSX, PDF, PPTX, and TEXT modalities.

---

## 2. Content Tamper Detection Architecture

```
DOCUMENT EVIDENCE FILE
       │
       ├─► Structural Security Parser (Macros, External Links, JS Actions)
       ├─► Baseline Reference Comparison (Paragraph / Cell / Page Stream Diff)
       └─► Deterministic Finding: CONTENT_MODIFICATION (High Severity)
               │
               └─► Forensic Risk Engine (Renormalized Weighted Score)
```

---

## 3. Modality-Specific Implementation

### A. Office Documents (`DOCX` / `PPTX`)
- **Parser**: `python-docx` / `python-pptx` + OOXML Zip structure.
- **Indicators**: Normalizes paragraph text and compares against baseline reference documents. Flagged as `CONTENT_MODIFICATION` if body text or slide titles are altered.

### B. Spreadsheets (`XLSX`)
- **Parser**: `openpyxl`.
- **Indicators**: Scans for hidden worksheets (`sheet_state='hidden'`), external formula workbook links (`[external.xlsx]`), and modified cell calculations.

### C. PDF Documents (`PDF`)
- **Parser**: `pypdf`.
- **Indicators**: Inspects raw catalog streams for embedded `/JS` / `/JavaScript` action objects, embedded attachment payloads (`/EmbeddedFiles`), and graphics producer metadata.

### D. Plain Text (`TEXT`)
- **Parser**: UTF-8 stream statistics.
- **Indicators**: Evaluates Type-Token Ratio (TTR) lexical diversity, sentence length standard deviation, and system log overwrite repetitions.
