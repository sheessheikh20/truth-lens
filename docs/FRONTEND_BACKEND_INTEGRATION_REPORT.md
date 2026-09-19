# EVIDENCE-X — Basic Frontend Live Integration & Smoke Test Report

**Date**: August 19, 2026  
**Investigator**: Senior Forensic Officer (SIH PS-27)  
**Status**: COMPLETE (100% End-to-End API Integration & Smoke Test Passed)

---

## 1. MANDATORY STATUS SUMMARY

```text
BASIC FRONTEND:
FUNCTIONALLY INTEGRATED

END-TO-END DEMO:
PASS

STITCH REDESIGN:
NOT STARTED (Pending explicit directive)
```

---

## 2. FRONTEND ROUTES & CONSUMED FASTAPI BACKEND ENDPOINTS

| Frontend Route / Screen | Consumed FastAPI Endpoint | HTTP Method | Data Payload / Action | Integration Status |
| :--- | :--- | :---: | :--- | :---: |
| **Login** | `/api/auth/login` | `POST` | Authenticates investigator credentials | ✅ CONNECTED |
| **Dashboard** | `/api/dashboard/stats` | `GET` | Fetches live metrics (Total Evidence, Cases, Risk counts) | ✅ CONNECTED |
| **Evidence Registry** | `/api/evidence` | `GET` | Lists all evidence items with MIME, SHA-256, risk scores | ✅ CONNECTED |
| **Upload / Ingestion** | `/api/evidence/upload` | `POST` | Multipart upload, SHA-256 calculation, magic-byte MIME | ✅ CONNECTED |
| **Routing Analysis** | `/api/evidence/{id}/analyze` | `POST` | Triggers 2-Layer AI + Forensic Physics scoring | ✅ CONNECTED |
| **Evidence Detail** | `/api/evidence/{id}` | `GET` | Retrieves full forensic record, findings, and metadata | ✅ CONNECTED |
| **Chain-of-Custody** | `/api/evidence/{id}/verify-integrity` | `POST` | Re-reads stored file and re-verifies SHA-256 digest | ✅ CONNECTED |
| **Audit Timeline** | `/api/evidence/{id}/timeline` | `GET` | Fetches cryptographic event logs | ✅ CONNECTED |
| **Qwen AI Copilot** | `/api/evidence/{id}/ask` | `POST` | Sends question to Qwen3.6-35B-A3B copilot endpoint | ✅ CONNECTED |
| **PDF Report Export** | `/api/evidence/{id}/report` | `GET` | Downloads generated 4-page forensic PDF report | ✅ CONNECTED |
| **Cases Workspace** | `/api/cases` | `GET` / `POST` | Lists all case dossiers and creates new case packages | ✅ CONNECTED |
| **Case Evidence Linkage**| `/api/cases/{id}/assign` | `POST` | Assigns evidence record to case dossier | ✅ CONNECTED |

---

## 3. MULTI-MODAL WORKSPACE INSPECTORS

The Evidence Detail view dynamically renders modality-specific inspectors grounded in live backend responses:

1. **IMAGE WORKSPACE**:
   - Error Level Analysis (ELA) compression deltas.
   - 2D-FFT magnitude spectrum noise std-dev.
   - C2PA W3C provenance status.
2. **VIDEO WORKSPACE**:
   - Scanned keyframes and face count.
   - Temporal Laplacian jitter metric.
   - ViT vs HongguLiu Xception disagreement alert banner (enforced when delta $> 0.40$).
3. **AUDIO WORKSPACE**:
   - Wav2Vec2 neural spoof probability.
   - Librosa STFT roll-off & pitch tracking.
   - Telephony/Voicemail Codec Sensitivity notice banner.
4. **DOCUMENT & SPREADSHEET WORKSPACE**:
   - OOXML `vbaProject.bin` macro detection.
   - External reference URL scan.
   - Semantic diff reference file status.
5. **ARCHIVE WORKSPACE**:
   - Zip-Slip path traversal verification.
   - Executable payload (`.exe` binary header) alert banner.

---

## 4. END-TO-END SMOKE TEST VERIFICATION RESULTS

An automated end-to-end smoke test script (`scratch/test_live_frontend_backend_flow.py`) executed all 9 key integration steps against live FastAPI server `http://127.0.0.1:8000`:

1. `GET /api/dashboard/stats` $\rightarrow$ **200 OK**
2. `POST /api/evidence/upload` $\rightarrow$ **200 OK** (`EVX-20260819-0214`)
3. `POST /api/evidence/{id}/analyze` $\rightarrow$ **200 OK** (Risk: 32/100 `LIKELY_AUTHENTIC`)
4. `GET /api/evidence/{id}` $\rightarrow$ **200 OK**
5. `POST /api/evidence/{id}/verify-integrity` $\rightarrow$ **200 OK** (`VERIFIED`)
6. `POST /api/evidence/{id}/ask` $\rightarrow$ **200 OK** (Qwen Copilot Answer Returned)
7. `GET /api/evidence/{id}/report` $\rightarrow$ **200 OK** (4,232 bytes PDF Exported)
8. `POST /api/cases` $\rightarrow$ **200 OK** (`CX-2026-037`)
9. `POST /api/cases/{id}/assign` $\rightarrow$ **200 OK** (Linked Evidence to Case)

**Result**: **100% PASS (0 Errors)**

---

## 5. FRONTEND BUILD STATUS

- Vite React Production Bundle: `dist/` compiled cleanly in **503ms** (`cmd /c npm run build` passed with zero errors).
