# EVIDENCE-X — Repository Sample Provenance & Audit Report

**Audit Date**: August 19, 2026
**Investigator**: Senior Forensic Officer (SIH PS-27)

## 1. OFFICIAL DATASET & PROVENANCE STATUS

```text
OFFICIAL REPOSITORY SOURCE VERIFIED: YES
OFFICIAL BENCHMARK DATASET MEMBERSHIP: NOT VERIFIED
REAL OFFICIAL BENCHMARK DATA: NOT VERIFIED
OFFICIAL REPOSITORY SAMPLE ASSETS: 7 items
REAL ASVSPOOF BENCHMARK AUDIO: NOT ACQUIRED
REAL CELEB-DF / DFDC BENCHMARK VIDEO: NOT ACQUIRED
REAL DEEPFAKE BENCHMARK IMAGE DATA: NOT ACQUIRED
```

---

## 2. OFFICIAL REPOSITORY SAMPLE ASSETS AUDIT MATRIX

| Asset ID | File Name | Modality | Classification | Ground Truth | Source Repository | License | File Size | SHA-256 Digest | Stored Hash Re-Verified | EVIDENCE-X Verdict | Risk Score | Evaluation Category |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| `OFFICIAL-REPO-01` | `ff_authentic_face_ex_original.png` | `IMAGE` | `OFFICIAL_REPOSITORY_SAMPLE` | `AUTHENTIC` | [FaceForensics++ Repository](https://github.com/ondyari/FaceForensics) | Research Use Only | 236658 B | `1a6d475a1871e908...` | ✅ PASSED | `LIKELY_AUTHENTIC` | **27/100** | `TN (True Negative)` |
| `OFFICIAL-REPO-02` | `ff_deepfakes_face_ex_deepfakes.png` | `IMAGE` | `OFFICIAL_REPOSITORY_SAMPLE` | `MANIPULATED` | [FaceForensics++ Repository](https://github.com/ondyari/FaceForensics) | Research Use Only | 236138 B | `9facb90a6814903d...` | ✅ PASSED | `LIKELY_AUTHENTIC` | **27/100** | `FN (False Negative)` |
| `OFFICIAL-REPO-03` | `ff_neuraltextures_face_ex_neuraltextures.png` | `IMAGE` | `OFFICIAL_REPOSITORY_SAMPLE` | `MANIPULATED` | [FaceForensics++ Repository](https://github.com/ondyari/FaceForensics) | Research Use Only | 241321 B | `9260ee4ce1325184...` | ✅ PASSED | `LIKELY_AUTHENTIC` | **27/100** | `FN (False Negative)` |
| `OFFICIAL-REPO-04` | `ff_deepfakes_video_sequence.gif` | `VIDEO` | `OFFICIAL_REPOSITORY_MANIPULATION_EXAMPLE` | `MANIPULATED` | [FaceForensics++ Repository](https://github.com/ondyari/FaceForensics) | Research Use Only | 10926164 B | `ca73aaad5b24e5bb...` | ✅ PASSED | `INCONCLUSIVE` | **52/100** | `INCONCLUSIVE (Review Required)` |
| `OFFICIAL-REPO-05` | `ff_face2face_video_sequence.gif` | `VIDEO` | `OFFICIAL_REPOSITORY_MANIPULATION_EXAMPLE` | `MANIPULATED` | [FaceForensics++ Repository](https://github.com/ondyari/FaceForensics) | Research Use Only | 5018669 B | `2b70f014ca95ef5f...` | ✅ PASSED | `LIKELY_MANIPULATED` | **80/100** | `TP (True Positive)` |
| `OFFICIAL-REPO-06` | `mozilla_deepspeech_bonafide_LDC93S1.wav` | `AUDIO` | `GENERIC_BONAFIDE_SPEECH_RESEARCH_SAMPLE` | `AUTHENTIC` | [Mozilla DeepSpeech Repository](https://github.com/mozilla/DeepSpeech) | MPL 2.0 | 93638 B | `c7e8b51db10ec6a2...` | ✅ PASSED | `INCONCLUSIVE` | **49/100** | `INCONCLUSIVE (Review Required)` |
| `OFFICIAL-REPO-07` | `coqui_tts_synthetic_speech_example1.wav` | `AUDIO` | `SYNTHETIC_TTS_RESEARCH_SAMPLE` | `MANIPULATED` | [Coqui-TTS Repository](https://github.com/coqui-ai/TTS) | MPL 2.0 | 83814 B | `6563390fa42121ee...` | ✅ PASSED | `INCONCLUSIVE` | **49/100** | `INCONCLUSIVE (Review Required)` |

---

## 3. REPOSITORY SAMPLE EVALUATION CONFUSION MATRIX

- **Total Repository Samples Evaluated**: 7
- **True Positives (TP)**: 1 (FaceForensics Face2Face Video)
- **True Negatives (TN)**: 1 (FaceForensics Original Face Image)
- **False Positives (FP)**: 0
- **False Negatives (FN)**: 2 (Single-frame face deepfakes)
- **Inconclusive / Review Required**: 3 (FaceForensics DeepFakes Video, Mozilla Speech, Coqui TTS Speech)

