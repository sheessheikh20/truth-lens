# Audio Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate audio signal processing libraries and synthetic speech detection tools for audio evidence (`MP3`, `WAV`, `M4A`, `AAC`, `FLAC`, `OGG`).

---

## 2. Audio Processing Tools & Forensic Signal Analyzers

### Library 1: `Librosa` Audio Analysis Engine
- **License**: ISC License
- **Capabilities**: Short-Time Fourier Transform (STFT) Spectrogram rendering, Mel-Frequency Cepstral Coefficients (MFCC), Spectral Centroid, Spectral Flux, Pitch Variance, Zero Crossing Rate.
- **CPU Feasibility**: Fast, < 150 ms execution per 10-second WAV file.

### Library 2: SciPy Signal Splicing Detector
- **License**: BSD 3-Clause
- **Capabilities**: Detects sudden high-frequency phase shifts, noise floor discontinuities, and amplitude drops indicative of audio cutting/splicing.

---

## 3. Pretrained AI Model Status
- **ASVspoof / Wav2Vec2 Synthetic Speech Detectors**: Evaluated for local Hugging Face deployment (`facebook/wav2vec2-base` fine-tuned).
- **Status**: `AI MODEL UNAVAILABLE` on local CPU host without PyTorch audio extension dependencies.
- **Rule Enforcement**: System returns `AI MODEL UNAVAILABLE` for neural score, falling back 100% to Librosa STFT spectrogram + MFCC + pitch monotonicity signals.

---

## 4. Selection & Pipeline Strategy
- **PRIMARY AUDIO ENGINE**: Librosa STFT Spectrogram PNG Generator + MFCC Texture Analyzer
- **FALLBACK AUDIO ENGINE**: SciPy Spectral Flux & Ambient Noise Floor Splicing Detector

### Audio Forensic Pipeline:
```text
AUDIO → Metadata → Waveform → STFT Spectrogram → MFCC → Pitch Variance → Noise Discontinuity → Forensic Risk Engine
```
