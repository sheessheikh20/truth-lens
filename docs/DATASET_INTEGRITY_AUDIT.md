# EVIDENCE-X — Dataset Integrity Audit & Correction Report

**Audit Date**: August 19, 2026  
**Auditor**: EVIDENCE-X AI & Forensic Engineering Lead  
**Scope**: Verification of dataset attributions, removal of falsely labeled benchmark copies, quarantine of placeholder files, and re-classification of local functional test assets.

---

## 1. INTEGRITY CORRECTIONS EXECUTED

### A. Video Dataset Attribution Correction
- **Action**: Falsely attributed copies of `sample_video.mp4` / `sample_face_video.mp4` were **REMOVED** from `FaceForensics++/manipulated` and `Celeb-DF/manipulated`.
- **Honest Status**: Local synthetic MP4 videos are re-classified as `LOCAL_FUNCTIONAL_TEST_ASSET` in `research_datasets/local_generated_tests/video/`. They are **NOT** represented as official FaceForensics++ or Celeb-DF benchmark samples.

### B. Audio Dataset Attribution Correction
- **Action**: Falsely attributed copies of `sample_audio_voicemail.wav` were **REMOVED** from `ASVspoof2019/bonafide` and `ASVspoof2021/bonafide`.
- **Honest Status**: Voicemail WAV is re-classified as `LOCAL_FUNCTIONAL_TEST_ASSET` in `research_datasets/local_generated_tests/audio/local_voicemail_test.wav`.

### C. Synthetic Audio Tone Re-classification
- **Action**: Locally generated acoustic synth tone (`440/880 Hz`) was **REMOVED** from `ASVspoof/spoof` and re-classified as `research_datasets/local_generated_tests/audio/local_synthetic_tone_test.wav`.
- **Honest Note**: *"Generated locally for functional acoustic testing; NOT part of ASVspoof."*

### D. C2PA Test Fixture Audit
- **Action**: Placeholder byte files (`c2pa_valid_signed_fixture_data`, fake byte strings) were **DELETED / REMOVED**.
- **Real Local Signed Fixture**: `research_datasets/c2pa/real_local_signed/c2pa_valid_signed.jpg` is a cryptographically signed JPEG generated via `c2pa.Builder` with ES256 EC key and X509 certificate.
- **External Signed Benchmark Fixtures**: Marked as `NOT_ACQUIRED (ACCESS REQUIRED)` until downloaded from official W3C / C2PA test repositories.

---

## 2. RECONCILIATED DATASET AUDIT MATRIX

| Dataset / Asset Name | Claimed Source | Real Source | Classification | SHA-256 Checksum | Integrity Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `sample_face_video.mp4` | Local Video | OpenCV VideoWriter + Face Photo | `LOCAL_FUNCTIONAL_TEST_ASSET` | `53df4032d8479e09fc45...` | **VERIFIED** |
| `sample_video.mp4` | Local Video | OpenCV VideoWriter | `LOCAL_FUNCTIONAL_TEST_ASSET` | `bf14930353c072c4ed6e...` | **VERIFIED** |
| `local_voicemail_test.wav` | Local Audio | Authentic Voicemail Asset | `LOCAL_FUNCTIONAL_TEST_ASSET` | `32101dfbd0ef80231cfb...` | **VERIFIED** |
| `local_synthetic_tone_test.wav` | Local Synth | Python NumPy Wave Synth | `LOCAL_FUNCTIONAL_TEST_ASSET` | `611b8b8d4e9ae8bcf4a1...` | **VERIFIED** |
| `c2pa_valid_signed.jpg` | Local C2PA | Python `c2pa.Builder` (ES256) | `REAL_LOCAL_SIGNED_FIXTURE` | `bdf507e155ea1b65e90d...` | **VERIFIED** |
| **FaceForensics++** | TUM Server | Official Script Registration | `NOT_ACQUIRED` | N/A | **ACCESS REQUIRED** |
| **Celeb-DF (v2)** | Author Form | Official Google Drive Form | `NOT_ACQUIRED` | N/A | **ACCESS REQUIRED** |
| **DFDC** | Kaggle | Kaggle Portal | `NOT_ACQUIRED` | N/A | **ACCESS REQUIRED** |
| **ASVspoof 2019 / 2021** | ASVspoof Org | Official Challenge Portal | `NOT_ACQUIRED` | N/A | **ACCESS REQUIRED** |

---

## 3. FINAL INTEGRITY DECISION BLOCK

```text
REAL DATASET BENCHMARKING: NO
REAL C2PA FIXTURE VALIDATION: NO (Local signed fixture verified; external signed benchmark fixtures pending)
PRODUCTION CODE MODIFIED: NO
```
