# Deepfake Detection Research Study: SCLBD/DeepfakeBench

**Repository**: [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench)  
**Commit SHA**: `f188b1c105465e2e5377eb536a95022ae0e4522d`  
**License**: MIT License  
**Runtime Compatibility**: **RESEARCH FRAMEWORK ONLY (Requires multi-GB benchmark datasets & PyTorch CUDA setup)**  

---

## 1. PURPOSE & ARCHITECTURE
- **Purpose**: Comprehensive deepfake detection benchmark evaluation framework developed by SCLBD research group.
- **Supported Detectors**: Xception, EfficientNet-B4, MesoNet, F3Net, SPSL, RECCE, Core, UIA-ViT, LAA-Net.
- **Evaluation Protocols**: In-dataset evaluation and cross-dataset evaluation (FaceForensics++, Celeb-DF, DFDC, WildDeepfake).
- **Framework Structure**: Unified modular training (`training/train.py`), detection pipelines (`detectors/`), and evaluation metrics (`evaluation/`).

---

## 2. CHECKPOINT & INFERENCE AUDIT
- **Pre-trained Weights**: Checkpoints are hosted across Google Drive and Baidu Netdisk.
- **Inference Script**: Requires full YAML configuration files (`config/`) and preprocessed LMDB/face cropped datasets.
- **EVIDENCE-X Assessment**: DeepfakeBench is a benchmark suite for academic paper comparison, not a single deployable inference model. Attempting to embed the full benchmark suite directly into FastAPI would introduce 15+ heavy dependencies (`lmdb`, `albumentations`, `tensorboard`).

---

## 3. LESSONS & RECOMMENDATION
- **Recommendation**: **`KEEP AS RESEARCH / BENCHMARK REFERENCE`**
- **Takeaway**: Use DeepfakeBench's reported AUC/ACC metric tables and data preprocessing guidelines as reference standards without adding its complex LMDB training pipeline to production.
