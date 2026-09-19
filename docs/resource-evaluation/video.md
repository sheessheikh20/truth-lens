# Video Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate video forensic verification tools and frame-level temporal consistency analyzers for video evidence (`MP4`, `MOV`, `AVI`, `MKV`, `WEBM`).

---

## 2. Pretrained AI Model & Video Tools Evaluation

### Tool 1: FFmpeg / FFprobe Subprocess Interface
- **License**: LGPL / GPL
- **Capabilities**: Keyframe extraction, codec header inspection, PTS timestamp verification, stream separation (Audio vs Video).
- **CPU/GPU Feasibility**: Fast C-level CPU execution.

### Tool 2: OpenCV Frame Sampling & Face Crop Pipeline
- **License**: Apache 2.0
- **Capabilities**: Frame sampling (1 frame per second / 10 keyframes max), Haar/HSV facial ROI tracking, inter-frame temporal jitter calculation.
- **Inference Speed**: ~45 ms per frame sample on CPU.

### Tool 3: Audio-Video Synchronization & Lip Drift Analyzer
- **Implementation**: Computes audio onset vs video frame mouth ROI aspect ratio movement correlation.
- **Reported Metric**: `UNKNOWN / NOT DOCUMENTED` (Custom heuristic signal).
- **Limitations**: A synchronization mismatch indicates editing or re-encoding drift, not definitive proof of deepfake manipulation.

---

## 3. Selection & Pipeline Strategy
- **PRIMARY VIDEO ENGINE**: OpenCV Smart Frame Sampler + Face Crop ViT Classifier + Temporal Frame Jitter Graph
- **FALLBACK VIDEO ENGINE**: FFprobe Stream Metadata & Audio-Video Synchronization Drift Engine

### Video Forensic Pipeline:
```text
VIDEO → FFprobe Metadata → Frame Sampling → Face Crop → ViT Image Model → Temporal Jitter Graph → Audio Stream Extraction → A/V Sync Check → Risk Engine
```
