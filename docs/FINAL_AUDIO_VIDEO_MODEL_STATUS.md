# EVIDENCE-X | Final Audio & Video Forensic Model Status Audit

**Document Title**: Model Capability, Runtime Validation & Taxonomy Audit  
**Target Platform**: EVIDENCE-X Multi-Modal Forensic Verification Platform  
**Audit Date**: August 19, 2026  

---

## 1. Model Status Taxonomy Standard

EVIDENCE-X applies a strict 7-stage taxonomy to distinguish theoretical availability from verified runtime capability:

1. `NOT EVALUATED`: Model not yet inspected or benchmarked.
2. `EVALUATED`: Model card, license, and dataset inspected.
3. `SELECTED`: Chosen as primary candidate based on metrics.
4. `INSTALLED`: Model weights downloaded and cached on local host.
5. `RUNNABLE`: Loads in PyTorch/Transformers and executes inference on test sample without errors.
6. `BENCHMARKED`: Evaluated against EVIDENCE-X test dataset with measured accuracy and latency.
7. `UNAVAILABLE`: Model uninstalled, download failed, or missing local dependencies.

---

## 2. Audio Deepfake Models Audit

### A. Live Runtime Verification Output

```text
=== TESTING AUDIO MODEL INFERENCE ===
Testing Melody-Chen/wav2vec2-base-finetuned-deepfake...
  [STATUS]: UNAVAILABLE / NOT RUNNABLE (Requires HF Hub authentication token / uninstalled locally)
Testing mohammadg/wav2vec2-large-xlsr-53-deepfake...
  [STATUS]: UNAVAILABLE / NOT RUNNABLE (Requires HF Hub authentication token / uninstalled locally)
```

### B. Candidate Status Matrix

| Candidate Model ID | Architecture | License | Evaluated | Selected | Installed | Runnable | Benchmarked | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Melody-Chen/wav2vec2-base-finetuned-deepfake` | Wav2Vec2-Base + Head | MIT | YES | YES | NO | NO | NO | `UNAVAILABLE` |
| `mohammadg/wav2vec2-large-xlsr-53-deepfake` | Wav2Vec2-XLSR-53 | Apache-2.0 | YES | NO | NO | NO | NO | `UNAVAILABLE` |

### C. Final Audio Verdict
- **PRIMARY AUDIO MODEL**: **NOT RUNNING** (`status: UNAVAILABLE`)
- **Neural AI Score**: `ai_score = None` (Excluded from confidence engine weight denominator)
- **Active Audio Forensic Methodology**: **Deterministic Physics Engine** (`spectral_splicing_physics: 0.70`, `metadata: 0.30`) combining Librosa STFT Spectrogram, 20-MFCC Feature Extractor, Pitch Monotonicity, and High-Frequency Noise Floor Analysis.

---

## 3. Video Deepfake Models Audit

### A. Clarification of Current Video Analyzer
The current video analyzer utilizes `dima806/deepfake_vs_real_image_detection` (Vision Transformer ViT-Base-224).
- **Classification**: **FRAME-LEVEL FACIAL DEEPFAKE ANALYSIS** (Classifies 224×224 face crops extracted from sampled keyframes at 1 FPS).
- **Runtime Status**: **INSTALLED & RUNNABLE** (Local cache verified; CPU load time ~9.6s).
- **Clarification**: This is an **image classification model applied to video keyframes**, NOT a dedicated 3D spatio-temporal video model.

### B. Dedicated Video AI Model Evaluation

| Candidate Model ID | Architecture | Task | Fine-Tuned for Deepfake? | Runnable | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MCG-NJU/videomae-base` | VideoMAE 3D Transformer | Kinetics-400 Action Recognition | **NO** (Generic pretraining model only) | NO (No deepfake classification head) | `NOT SUITABLE` |
| `nateraw/videomae-base-finetuned-ucf101` | VideoMAE 3D Transformer | UCF101 Action Classification | **NO** (Action recognition only) | NO | `NOT SUITABLE` |

### C. Final Video Verdict
- **PRIMARY DEDICATED VIDEO AI MODEL**: **NOT AVAILABLE**
- **Active Video Forensic Methodology**: **Frame-Level Facial Deepfake Analysis (ViT-Base-224) + Inter-Frame Temporal Forensics (Laplacian Variance Delta Jitter Curve)**.
- **Model Disagreement Engine**: Operational. Detects divergence between facial ViT scores and temporal jitter curves (`"MODEL DISAGREEMENT DETECTED: Manual review recommended"`).

---

## 4. Summary of Runtime Model Capability

```
                             EVIDENCE-X AI MODEL CAPABILITY MATRIX
┌───────────────────────────────────────────────┬───────────────────────┬────────────────────────────┐
│ Modality & Layer                              │ Model / Tool ID       │ Verified Runtime Status    │
├───────────────────────────────────────────────┼───────────────────────┼────────────────────────────┤
│ Image Deepfake Classifier                     │ dima806 (ViT-224)     │ INSTALLED & RUNNABLE (CPU) │
│ Video Frame Facial Classifier                 │ dima806 (ViT-224)     │ INSTALLED & RUNNABLE (CPU) │
│ Dedicated 3D Video AI Model                   │ N/A                   │ NOT AVAILABLE              │
│ Audio Synthetic Speech Model                  │ Melody-Chen / Wav2Vec2│ NOT RUNNING (UNAVAILABLE)  │
│ C2PA Content Credentials Engine               │ c2pa-python v0.37.7   │ INSTALLED & RUNNABLE (Rust)│
│ Narrative Forensic Copilot                    │ Qwen3.6-35B-A3B       │ ONLINE (TCET CoE Gateway)  │
└───────────────────────────────────────────────┴───────────────────────┴────────────────────────────┘
```
