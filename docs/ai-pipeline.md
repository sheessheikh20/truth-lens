# EVIDENCE-X AI & Forensic Pipeline

## 1. 2-Layer Detection Architecture

1. **Layer 1: PyTorch AI Engine**
   - Utilizes PyTorch Convolutional Neural Network (CNN/ResNet architecture).
   - Crops face bounding boxes using OpenCV Haar cascades and normalizes image patches into `(3, 224, 224)` tensor inputs.
   - Computes deepfake manipulation probability logits and feature activation variance.

2. **Layer 2: Forensic Signal Engine**
   - **Image Forensics**:
     - *Error Level Analysis (ELA)*: Resaves JPEG at 90% quality, computes pixel delta error matrix to identify compression level inconsistencies.
     - *2D Fast Fourier Transform (FFT)*: Analyzes high-frequency noise power spectrum to detect generative AI frequency suppression.
     - *Facial Edge & Skin Texture*: Measures boundary Sobel gradient magnitude and Laplacian variance for over-smoothing.
   - **Video Forensics**:
     - *Smart Frame Sampling*: Samples 15-20 frames evenly across duration.
     - *Temporal Jitter*: Tracks inter-frame face bounding box center displacement variance.
     - *Timeline Graph*: Generates frame-by-frame deepfake probability timeline curve.
   - **Audio Forensics**:
     - *Librosa Spectral Flux*: Computes STFT magnitude, MFCC coefficients, and fundamental pitch contour.
     - *Synthetic Voice Probability*: Detects robotic pitch flatness and spectral flux gaps typical of neural vocoders.

3. **Multi-Factor Confidence Engine**
   - Aggregates Layer 1 AI Score (45%), Layer 2 Forensic Score (40%), and Metadata/Integrity Flags (15%).
   - Maps score to verdict:
     - `LIKELY AUTHENTIC` (< 0.38)
     - `INCONCLUSIVE` (0.38 - 0.62)
     - `LIKELY MANIPULATED` (> 0.62)
