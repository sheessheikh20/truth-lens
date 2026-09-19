# Master Research Repository & Dataset Comparison Matrix

**Evaluation Date**: August 19, 2026  
**Auditor**: EVIDENCE-X AI & Forensic Engineering Lead  

---

## 1. COMPREHENSIVE COMPARISON MATRIX

| Resource Name | Type | Primary Task | Model / Architecture | Dataset | Pretrained Checkpoints | Runnable in Isolation | License Terms | EVIDENCE-X Usefulness | Recommendation |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **HongguLiu/Deepfake-Detection** | Repository | Video Deepfake Classifier | XceptionNet | FaceForensics++ | YES (`ffpp_c23.pth`, `ffpp_c40.pth`) | YES (326 ms CPU) | Apache 2.0 (Academic restrictions noted) | High (Independent secondary face cross-validator) | **INTEGRATE AS SECONDARY** |
| **SCLBD/DeepfakeBench** | Repository | Benchmark Framework | Multi-Model (15+ Detectors) | FF++, Celeb-DF, DFDC | External Links (Baidu/GDrive) | NO (Requires full benchmark suite & LMDB) | MIT License | Medium (Reference metrics & preprocessing protocols) | **KEEP AS RESEARCH** |
| **FaceForensics++** | Dataset / Repo | Video Benchmark Dataset | Dataset Download Suite | 1,000 Original + 4,000 Manipulated Videos | N/A | YES (Via download script) | Custom Academic License | High (Standard empirical evaluation dataset) | **VALIDATION DATA ONLY** |
| **Celeb-DF (v2)** | Dataset / Repo | Celebrity Deepfake Benchmark | Dataset List & Eval | 5,639 Synthesized Celebrity Videos | N/A | YES | Academic Use Only | High (High-quality face-swap validation) | **VALIDATION DATA ONLY** |
| **ASVspoof 2019 / 2021** | Dataset | Audio Deepfake & Spoofing | Audio Synthetic Speech Benchmark | LA (Logical Access) & DF (Deepfake Codecs) | N/A | YES | ASVspoof Open License | High (Codec compression sensitivity benchmark) | **VALIDATION DATA ONLY** |
| **C2PA / CAI Test Fixtures** | Specification / Repo | Provenance & Cryptographic Validation | C2PA Rust SDK (`c2pa-rs`) | Signed / Invalid JUMBF Test Fixtures | N/A | YES (`c2pa-python` v0.37.7) | W3C / C2PA Open Standard | High (Cryptographic chain of custody validation) | **INTEGRATE AS PRIMARY (SDK)** |
