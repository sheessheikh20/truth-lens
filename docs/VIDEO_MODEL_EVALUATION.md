# EVIDENCE-X | Video AI Model Evaluation & Integration Report

**Document Title**: Multi-Signal Video Deepfake & Temporal Analysis Benchmark  
**Evaluation Target**: Video Deepfake Detection for EVIDENCE-X  

---

## 1. Candidate Video Models Evaluated

| Model ID | Architecture | Task | License | Input Format | Dataset | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `dima806/deepfake_vs_real_image_detection` | Vision Transformer (ViT-Base-224) | Keyframe Facial Deepfake Classifier | MIT | 224x224 RGB Face Crops at 1 FPS | 140k Face Images | **SELECTED PRIMARY** |
| `MCG-NJU/videomae-base` | VideoMAE 3D Spatio-Temporal Transformer | 16-Frame Spatio-Temporal Clip Classifier | CC-BY-NC-4.0 | 16 x 224x224 Video Clips | Kinetics-400 | **REFERENCE ARCHITECTURE** |

---

## 2. Multi-Signal Video Pipeline

```
VIDEO EVIDENCE FILE
       │
       ├─► Keyframe Sampler (1 FPS)
       │      └─► OpenCV Face Detector & Crop Extractor
       │             └─► Vision Transformer ViT Classifier (ai_score)
       │
       ├─► Temporal Analysis Engine
       │      └─► Inter-Frame Laplacian Variance Delta (temporal_forensics)
       │
       ├─► Model Agreement / Disagreement Engine
       │      └─► Checks divergence between ViT face score and Temporal Jitter
       │
       └─► Unified Modality-Aware Risk Engine
```

---

## 3. Model Agreement / Disagreement Handling

- **Model Agreement**: When keyframe ViT face classifier and temporal jitter signals agree, confidence is high.
- **Model Disagreement**: When ViT face classifier indicates `FAKE (> 0.60)` but temporal jitter indicates `LOW ANOMALY (< 0.40)` (or vice versa), the system flags:  
  `"MODEL DISAGREEMENT DETECTED: Manual review recommended."`  
- The risk engine preserves signal weights without forcing artificial consensus.
