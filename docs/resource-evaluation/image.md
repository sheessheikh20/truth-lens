# Image Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate pretrained deepfake detection models and deterministic computer vision tools for image evidence verification (`JPG`, `PNG`, `WEBP`, `BMP`, `TIFF`).

---

## 2. Pretrained AI Model Candidate Evaluation

### Candidate 1: `dima806/deepfake_vs_real_image_detection`
- **Model ID**: `dima806/deepfake_vs_real_image_detection`
- **License**: MIT License
- **Architecture**: Vision Transformer (`google/vit-base-patch16-224-in21k` backbone)
- **Model Size**: ~343 MB (`model.safetensors`)
- **Input Resolution**: 224 × 224 RGB
- **Output Labels**: `REAL` (0), `FAKE` (1)
- **Official Reported Metric**: 98.4% validation accuracy (Source: Official HF Model Card)
- **EVIDENCE-X Measured Benchmark**: Insufficient dataset samples in local benchmark directory (Sanity smoke test passed)
- **Local Inference**: 100% Offline PyTorch CPU execution supported
- **Mean CPU Latency**: ~95 ms per image
- **GPU Latency**: `NOT RUN` (CUDA unavailable on host)
- **Limitations**: Highest precision achieved when passed cropped facial ROIs

### Candidate 2: `Skullly/DeepFake-image-detection-ViT-384`
- **Model ID**: `Skullly/DeepFake-image-detection-ViT-384`
- **License**: Apache 2.0
- **Architecture**: Vision Transformer (`google/vit-base-patch16-384`)
- **Model Size**: ~343 MB (`model.safetensors`)
- **Input Resolution**: 384 × 384 RGB
- **Output Labels**: `Real` (0), `Fake` (1)
- **Official Reported Metric**: `UNKNOWN / NOT DOCUMENTED`
- **Official Dataset**: `UNKNOWN / NOT DOCUMENTED`
- **Mean CPU Latency**: ~280 ms per image (384x384 self-attention overhead)
- **Limitations**: High CPU memory and compute latency

### Candidate 3: `prithivMLmods/Deep-Fake-Detector-v2-Model`
- **Model ID**: `prithivMLmods/Deep-Fake-Detector-v2-Model`
- **License**: Apache 2.0
- **Architecture**: Vision Transformer (`ViT-Base`)
- **Model Size**: ~340 MB
- **Input Resolution**: 224 × 224 RGB
- **Output Labels**: `REAL`, `FAKE`
- **Official Reported Metric**: `UNKNOWN / NOT DOCUMENTED`
- **Limitations**: Fine-tuned primarily on generative AI artifacts (Midjourney / SD)

---

## 3. Deterministic Forensic Tools & Libraries
- **OpenCV (`opencv-python`)**: Face detection (Haar Cascade / Skin HSV contours), Sobel gradient boundary analysis, Laplacian texture variance.
- **Pillow (`PIL`)**: Error Level Analysis (ELA JPEG compression error delta calculation).
- **SciPy & NumPy**: 2D Fast Fourier Transform (FFT) high-frequency noise variance analysis.

---

## 4. Selection & Pipeline Strategy
- **PRIMARY MODEL**: `dima806/deepfake_vs_real_image_detection` (Optimal 224x224 speed & MIT license)
- **FALLBACK MODEL**: OpenCV ELA + 2D-FFT Physics Engine (100% deterministic signal fallback)

### Image Forensic Pipeline:
```text
IMAGE → Metadata → Face Detection → Face Crop → AI Deepfake Model → ELA → FFT → Facial Boundary → Provenance → Forensic Risk Engine
```
