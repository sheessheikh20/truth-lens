# EVIDENCE-X | AI Model & Forensic Signal Architecture

**Platform**: EVIDENCE-X Multi-Modal Forensic Verification Platform  

---

## 1. Classification of System Capabilities

EVIDENCE-X explicitly distinguishes three classes of analytical capabilities:

1. **AI / ML Models**:
   - `dima806/deepfake_vs_real_image_detection`: PyTorch Vision Transformer (ViT-Base-224) classifier for facial images and video keyframe crops.
   - `Qwen3.6-35B-A3B`: Campus-hosted LLM (TCET CoE AI Gateway) operating as the narrative copilot/explanation layer. **Strictly excluded from numeric risk calculations.**
   - `Melody-Chen/wav2vec2-base-finetuned-deepfake`: Optional PyTorch Wav2Vec2 synthetic speech classifier.

2. **Algorithmic Forensic Analyzers**:
   - Error Level Analysis (ELA) JPEG re-compression delta.
   - 2D Fast Fourier Transform (FFT) high-frequency spectrum magnitude variance.
   - Facial Boundary Sobel edge intensity delta across face perimeter.
   - Inter-frame Laplacian variance delta curve (video temporal flickering).
   - Librosa Short-Time Fourier Transform (STFT) spectrogram & 20-MFCC feature extractor.

3. **Deterministic Heuristics & Parsers**:
   - Magic-bytes binary header file type detector (`detect_file_type_magic()`).
   - SHA-256 64KB chunked cryptographic hash computer.
   - EXIF/JFIF header property parser.
   - C2PA JUMBF manifest box detector & `c2pa-python` SDK cryptographic validator.
   - Type-Token Ratio (TTR) vocabulary richness metric for plain text.

---

## 2. Core Operational Constraints

- **AI Output $\neq$ Legal Proof**: AI outputs are forensic indicators requiring human expert review.
- **Unavailable AI Signal Exclusion**: If an AI model is unavailable, its score is set to `None` and its weight is removed from the risk denominator.
- **No Dummy Baseline Scores**: Fallback values like `0.45` are **never** used as numeric scores.
