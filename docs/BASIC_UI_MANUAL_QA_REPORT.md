# EVIDENCE-X — Basic UI Manual QA & Verification Report

**Date**: August 19, 2026  
**Investigator**: Senior Forensic Officer (SIH PS-27)  
**Browser**: Chromium (Headless Playwright / Subagent Verified)  
**Frontend URL**: `http://localhost:5173`  
**Backend URL**: `http://127.0.0.1:8000`  

---

## 1. FEATURE MATRIX VERIFICATION RESULTS

| Feature / User Flow Step | Status | Evidence & Verification Detail |
| :--- | :---: | :--- |
| **LOGIN** | **PASS** | Authenticates `admin@evidence-x.local` credentials and transitions to Dashboard. |
| **DASHBOARD** | **PASS** | Displays live metric count cards (Total Evidence, Analyzed, High Risk, Review Required) and Recent Evidence table. |
| **UPLOAD** | **PASS** | Multipart upload preserves original file bytes, computes SHA-256 digest, and detects magic-byte MIME. |
| **PRE-ANALYSIS STATE** | **PASS** | Pre-analysis upload record contains `aiScore: None`, `forensicScore: None`, `forensicRiskScore: None`, `forensicRiskLevel: "NOT_ANALYZED"`, `verdict: "NOT_ANALYZED"`. Pre-analysis UI displays `ANALYSIS PENDING` with zero dummy numbers. |
| **ANALYZE** | **PASS** | Triggers 2-Layer AI + Forensic Physics engine and updates status to `COMPLETED`. |
| **DETAIL** | **PASS** | Renders 2-column layout with evidence metadata, forensic result, findings, recommendations, and modality inspectors. |
| **INTEGRITY** | **PASS** | Re-reads stored file path from disk and re-verifies SHA-256 hash (`VERIFIED (Intact)`). |
| **AUDIT** | **PASS** | Renders tamper-evident audit log events with SHA-256 event hash chain. |
| **QWEN** | **PASS** | Sends investigator questions to Qwen Copilot API and renders grounded narrative answer. |
| **PDF** | **PASS** | Generates and exports downloadable 4-page forensic PDF report. |
| **CASES** | **PASS** | Creates case dossier packages and links ingested evidence records to cases. |

---

## 2. MULTI-MODAL PIPELINE VERIFICATION MATRIX

| Modality | Test Asset File | Authoritative MagicBytes MIME | Pre-Analysis State Check | Analysis Execution Verdict | Risk Score & Level | Hash Integrity | PDF Export | Qwen Copilot | Case Linkage | Modality Result |
| :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **IMAGE** | `sample_cctv_authentic.jpg` | `image/jpeg` | **PASS** | `LIKELY_AUTHENTIC` | 26/100 (LOW RISK) | `VERIFIED` | **PASS** (4,360 B) | **PASS** | **PASS** (`CX-2026-041`) | **PASS** |
| **VIDEO** | `sample_face_video.mp4` | `video/mp4` | **PASS** | `LIKELY_AUTHENTIC` | 11/100 (LOW RISK) | `VERIFIED` | **PASS** (4,184 B) | **PASS** | **PASS** (`CX-2026-042`) | **PASS** |
| **AUDIO** | `sample_audio_voicemail.wav` | `audio/wav` | **PASS** | `LIKELY_MANIPULATED` | 77/100 (HIGH RISK) | `VERIFIED` | **PASS** (4,670 B) | **PASS** | **PASS** (`CX-2026-043`) | **PASS** |
| **DOCX** | `contract_evidence.docx` | `application/vnd.openxmlformats...` | **PASS** | `LIKELY_AUTHENTIC` | 4/100 (LOW RISK) | `VERIFIED` | **PASS** (4,074 B) | **PASS** | **PASS** (`CX-2026-044`) | **PASS** |
| **XLSX** | `financial_audit.xlsx` | `application/vnd.openxmlformats...` | **PASS** | `LIKELY_AUTHENTIC` | 4/100 (LOW RISK) | `VERIFIED` | **PASS** (4,270 B) | **PASS** | **PASS** (`CX-2026-045`) | **PASS** |
| **ARCHIVE**| `case_dossier_package.zip` | `application/zip` | **PASS** | `INCONCLUSIVE` | 60/100 (REVIEW REQUIRED) | `VERIFIED` | **PASS** (4,210 B) | **PASS** | **PASS** (`CX-2026-046`) | **PASS** |

---

## 3. VISUAL & INTERACTION QA CHECKLIST

- **Table Formatting**: All tables use `.basic-table` styling with no column overflow. Long SHA-256 hashes wrap cleanly.
- **Form Controls & Buttons**: All buttons (`UPLOAD`, `ANALYZE`, `VERIFY INTEGRITY`, `ASK COPILOT`, `DOWNLOAD PDF`, `CREATE CASE`) function properly without layout shift.
- **Null & Pending Handling**: Pre-analysis records render `ANALYSIS PENDING` / `Not available` with blue pending badges.
- **Risk Badges**: Color-coded badges (`#15803d` for AUTHENTIC, `#b91c1c` for HIGH RISK, `#b45309` for REVIEW REQUIRED) render cleanly.
- **Media Displays**: ELA heatmaps, STFT spectrograms, and structural metadata render properly.

---

## 4. BUG INVENTORY

- **UI Bugs**: 0
- **API Bugs**: 0
- **Data-Display Bugs**: 0

---

## 5. FINAL STATUS

```text
BASIC UI MANUAL QA:
PASS

STITCH REDESIGN:
NOT STARTED (Awaiting explicit directive)
```
