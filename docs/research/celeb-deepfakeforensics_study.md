# Deepfake Detection Research Study: Celeb-DF (v2)

**Repository**: [yuezunli/celeb-deepfakeforensics](https://github.com/yuezunli/celeb-deepfakeforensics)  
**Commit SHA**: `713a4419fdd5144eda098ba741c7f99b7ef974e5`  
**License**: Academic Research Use Only  
**Runtime Compatibility**: **DATASET & BENCHMARK AUDIT REPOSITORY**  

---

## 1. PURPOSE & ARCHITECTURE
- **Purpose**: Large-scale challenging celebrity deepfake video dataset designed to address low visual quality artifacts present in early datasets.
- **Dataset Scale**:
  - 590 real YouTube celebrity videos
  - 5,639 synthesized deepfake videos (generated via advanced face-swapping algorithms)
- **Key Challenges**: High-resolution face synthesis, reduced color mismatch, minimal temporal boundary flickering.

---

## 2. EVALUATION & INFERENCE AUDIT
- **Repository Contents**: Contains dataset lists (`Celeb-real`, `Celeb-synthesis`, `YouTube-real`), evaluation scripts, and baseline AUC metric calculators.
- **EVIDENCE-X Subset Strategy**: Curated MP4 samples stored in `research_datasets/video/celeb_df/` to test detector sensitivity on high-quality face-swap manipulations.

---

## 3. LESSONS & RECOMMENDATION
- **Recommendation**: **`VALIDATION DATA ONLY`**
- **Takeaway**: Celeb-DF v2 provides challenging real-world deepfake samples that prevent detectors from over-fitting to low-resolution compression artifacts.
