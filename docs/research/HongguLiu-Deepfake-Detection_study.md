# Deepfake Detection Research Study: HongguLiu/Deepfake-Detection

**Repository**: [HongguLiu/Deepfake-Detection](https://github.com/HongguLiu/Deepfake-Detection)  
**Commit SHA**: `cecd5ab4b50a482ccf5e64b1057b7cfbb6094fc9`  
**License**: Apache License 2.0 (*Academic research restrictions noted in README*)  
**Runtime Compatibility**: **YES (INSTALLED & RUNNABLE ON WINDOWS CPU)**  

---

## 1. PURPOSE & ARCHITECTURE
- **Purpose**: Binary face deepfake detection trained on FaceForensics++ (Deepfakes, Face2Face, FaceSwap, NeuralTextures).
- **Backbone Network**: XceptionNet (`TransferModel` with FC classification head).
- **Input Preprocessing**: 299 $\times$ 299 RGB face crops normalized to $[-1, 1]$.
- **Inference Pipeline**: `detect_from_video.py` samples keyframes, detects faces via dlib / YuNet, crops $1.3\times$ quadratic face bounding boxes, runs XceptionNet, and computes mean softmax fake probability.

---

## 2. PRE-TRAINED CHECKPOINTS & VERIFIED WEIGHTS
- `ffpp_c23.pth` (83.5 MB, SHA-256: `8bcb10c1567d66bca32776b4c4b8f9e037be37722270e0c65643f7a2c781d762`)
- `ffpp_c40.pth` (83.5 MB, SHA-256: `a6d62ce0085185d97a822c8954df718248cf1ea5ec00774cf566c1701c76eb72`)
- `deepfake_c0_xception.pkl` (83.5 MB, SHA-256: `9dffd1ad38d4974648b4bf7985eb6969136679e5971972d873e9bd5c180820a7`)

---

## 3. EVIDENCE-X INTEGRATION LESSONS
- **Role**: Secondary Cross-Validation Detector (`backend/app/analyzers/external_xception_detector.py`).
- **Disagreement Policy**: Flags `MODEL DISAGREEMENT DETECTED` if $|S_{\text{ViT}} - S_{\text{Xception}}| > 0.40$.
- **Production Status**: Isolated external research detector; does NOT modify authoritative risk engine weights.
