# EVIDENCE-X — SIH PS-27 Official Presentation Demo Runbook

**Date**: August 20, 2026  
**Event**: Smart India Hackathon (SIH PS-27) Prototype Presentation  
**Investigator**: Senior Forensic Officer  
**Backend URL**: `http://127.0.0.1:8000`  
**Frontend URL**: `http://localhost:5173`  
**Status**: VERIFIED & PRESENTATION-READY

---

## 1. PRE-PRESENTATION SYSTEM CHECKLIST

Before opening the browser for evaluators:
1. **Backend Server**: Confirm uvicorn is running on `http://127.0.0.1:8000` (Docs: `http://127.0.0.1:8000/docs`).
2. **Frontend Server**: Confirm Vite React server is running on `http://localhost:5173`.
3. **Login Credentials**:
   - **Email**: `admin@evidence-x.local`
   - **Password**: `admin123`

---

## 2. THE 3-MINUTE PRESENTATION DEMO FLOW (STEP-BY-STEP)

```mermaid
flowchart LR
    A["1. Login & Dashboard"] --> B["2. Create Case Dossier"]
    B --> C["3. Upload Video Evidence"]
    C --> D["4. Execute Analysis"]
    D --> E["5. Inspect Forensic Risk (42/100)"]
    E --> F["6. Verify SHA-256 Hash"]
    F --> G["7. Audit Chain & Qwen Copilot"]
    G --> H["8. Download PDF Report"]
```

### STEP 1: LOGIN & DASHBOARD (0:00 - 0:30)
- Navigate to `http://localhost:5173`.
- Enter credentials (`admin@evidence-x.local` / `admin123`) and click **[ LOGIN ]**.
- Highlight the **Dashboard Metrics**: `Total Evidence`, `Analyzed`, `High Risk`, `Review Required`.
- *Presenter Script*: *"EVIDENCE-X is a digital evidence forensic verification platform built for Smart India Hackathon PS-27. It does not claim absolute authenticity; it combines independent neural and physical forensic indicators into an explainable risk assessment."*

### STEP 2: CREATE CASE DOSSIER (0:30 - 0:50)
- Click **Cases** tab in top navigation.
- Click **[ + CREATE CASE ]**.
- Title: `SIH PS-27 Demonstration Case`
- Description: `Forensic analysis dossier for multi-modal evidence verification`
- Click **Create Case**.

### STEP 3: UPLOAD VIDEO EVIDENCE (0:50 - 1:20)
- Click **Evidence** tab, then click **[ + Upload Evidence ]**.
- Select file: `sample_data/sample_video/face_video_male_sample.mp4`
- Point out the **Pre-Analysis State**:
  - Authoritative MIME: `video/mp4` (detected via MagicBytes).
  - Status: **`ANALYSIS PENDING`** (Zero dummy numbers or placeholder scores!).
- Click **[ UPLOAD EVIDENCE ]**, then click **[ ANALYZE NOW ]**.

### STEP 4: INSPECT FORENSIC DETAIL & EXPLAINABLE RISK (1:20 - 2:00)
- The Evidence Detail screen loads automatically. Highlight key areas:
  - **Forensic Risk Score**: **`42/100`** (**`REVIEW REQUIRED`**)
  - **Verdict**: **`INCONCLUSIVE`**
  - **AI Detector Score**: `99.5%`
  - **Forensic Score**: `20.0%`
  - **Key Finding**: High AI neural face anomaly indicator detected on face frames.
- *Presenter Script*: *"Notice that EVIDENCE-X does not simply convert a high neural AI score into a blind 'fake' verdict. It combines independent physical and neural signals and returns a REVIEW REQUIRED state when evidence requires investigator review."*

### STEP 5: CHAIN OF CUSTODY & INTEGRITY RE-VERIFICATION (2:00 - 2:20)
- Scroll to **Cryptographic Chain of Custody & Integrity** section.
- Click **[ VERIFY INTEGRITY ]**.
- Show re-verification badge: **`VERIFIED (Intact)`**.
- *Presenter Script*: *"Before presenting evidence in court, we re-verify its SHA-256 cryptographic digest directly against stored disk bytes to guarantee chain-of-custody integrity."*

### STEP 6: TAMPER-EVIDENT AUDIT TRAIL & QWEN COPILOT (2:20 - 2:40)
- Open **Audit Timeline**. Highlight the tamper-evident hash chain (`previous_event_hash` $\rightarrow$ `event_hash`).
- Scroll to **Forensic Copilot (TCET CoE Qwen3.6-35B-A3B)**.
- Type question: `Why is this evidence inconclusive despite the high AI anomaly score?`
- Click **[ ASK COPILOT ]** and show the narrative explanation.

### STEP 7: EXPORT FORENSIC PDF REPORT (2:40 - 3:00)
- Click **[ DOWNLOAD PDF REPORT ]** in top right.
- Show generated forensic report containing SHA-256 digest, metadata, findings, recommendations, and audit event logs.

---

## 3. BACKUP DEMO SCENARIOS

### BACKUP SCENARIO A: SYNTHETIC AUDIO DEMO
- **File**: `sample_data/sample_audio/coqui_tts_synthetic_speech_example1.wav`
- **Result**: **`REVIEW REQUIRED (41/100)`** / **`INCONCLUSIVE`**
- **Key Indicators**: AI Neural Score `99.99%` (neural synthetic speech association).
- **Presenter Narrative**: *"The neural detector strongly associates this recording with synthetic speech (99.99%), but the unified engine returns REVIEW REQUIRED because physical spectral signals do not independently support a high-risk conclusion."*

### BACKUP SCENARIO B: ARCHIVE SECURITY DEMO
- **File**: `sample_data/sample_archives/case_dossier_package.zip`
- **Result**: **`REVIEW REQUIRED (60/100)`** / **`INCONCLUSIVE`**
- **Key Indicators**: Archive structural check & Zip-Slip path traversal vulnerability inspection.
- **Presenter Narrative**: *"EVIDENCE-X performs recursive structural inspection and Zip-Slip path traversal vulnerability checks on evidence archives to protect forensic workstations."*

---

## 4. SCIENTIFIC & BOUNDARY DISCLAIMERS (WHAT TO SAY TO EVALUATORS)

> [!IMPORTANT]
> **Use the following precise technical phrases during Q&A**:

1. **On Authenticity Claims**:
   - *"EVIDENCE-X does not claim absolute authenticity. It combines independent forensic indicators to produce an explainable forensic risk assessment."*
2. **On Deepfake Accuracy**:
   - *"We use a 2-layer architecture: Layer 1 neural detectors analyze spatial face crops and speech features, while Layer 2 physical forensic checks examine ELA, FFT, temporal jitter, and metadata."*
3. **On Face-Swap & Identity Attribution**:
   - *"We detect manipulation-associated artifacts. Reference-based identity comparison is supported as an optional correlation signal when a baseline photo is uploaded by an investigator, but the platform does not claim single-image identity attribution without a reference."*
4. **On C2PA**:
   - *"C2PA is treated as supporting provenance evidence, not as absolute proof that media is authentic or fake."*

---

## 5. FINAL PRE-PRESENTATION SYSTEM STATUS

```text
MAIN VIDEO DEMO:
sample_data/sample_video/face_video_male_sample.mp4 (video/mp4, 15.5 MB) -> REVIEW REQUIRED (42/100)

BACKUP ARCHIVE DEMO:
sample_data/sample_archives/case_dossier_package.zip (application/zip, 290 B) -> REVIEW REQUIRED (60/100)

IMAGE BASELINE DEMO:
sample_data/authentic_image/c2pa_valid_signed.jpg (image/jpeg, 18.5 KB) -> LOW RISK (26/100)

AUDIO DEMO:
sample_data/sample_audio/coqui_tts_synthetic_speech_example1.wav (audio/wav, 83.8 KB) -> REVIEW REQUIRED (41/100)

ALL AUTOMATED TEST SUITES:
PASS (test_api_contract_hardening: 5/5 | test_forensic_hardening: 11/11 | test_end_to_end: PASS | test_reference_correlation: 100% PASS)
```
