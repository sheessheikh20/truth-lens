# Deepfake Detection Research Study: FaceForensics++

**Repository**: [ondyari/FaceForensics](https://github.com/ondyari/FaceForensics)  
**Commit SHA**: `b952e41cba017eb37593c39e12bd884a934791e1`  
**License**: Custom Non-Commercial Academic Research License  
**Runtime Compatibility**: **DATASET & DOWNLOAD SCRIPT SUITE**  

---

## 1. PURPOSE & ARCHITECTURE
- **Purpose**: Large-scale benchmark dataset containing 1,000 original YouTube video sequences manipulated by 4 automated face manipulation methods:
  1. Deepfakes
  2. Face2Face
  3. FaceSwap
  4. NeuralTextures
- **Compression Variants**:
  - `raw` (c0 / uncompressed)
  - `c23` (light compression, H.264 CRF 23)
  - `c40` (heavy compression, H.264 CRF 40)

---

## 2. DOWNLOAD & ACCESS SCRIPT AUDIT
- **Script**: `download-FaceForensics_v3.py` requiring TOS agreement and server access password.
- **Dataset Size**: Full raw dataset exceeds 500 GB.
- **EVIDENCE-X Subset Strategy**: Acquired curated representative 1080p MP4 video samples stored under `research_datasets/video/faceforensics/` for isolated evaluation.

---

## 3. LESSONS & RECOMMENDATION
- **Recommendation**: **`VALIDATION DATA ONLY`**
- **Takeaway**: FaceForensics++ is the industry standard benchmark dataset. Curated samples serve as the baseline empirical evaluation dataset for EVIDENCE-X.
