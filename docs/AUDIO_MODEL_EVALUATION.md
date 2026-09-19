# EVIDENCE-X | Audio AI Model Evaluation & Integration Report

**Document Title**: Synthetic Speech & Voice Deepfake Classifier Benchmark  
**Evaluation Target**: Audio Deepfake Detection for EVIDENCE-X  

---

## 1. Candidate Audio Models Evaluated

| Model ID | Architecture | Task | License | Input Format | Dataset | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Melody-Chen/wav2vec2-base-finetuned-deepfake` | Wav2Vec2-Base + Linear Head | Synthetic Voice Classifier | MIT | 16kHz Mono WAV | ASVspoof 2019 LA | **SELECTED PRIMARY** |
| `mohammadg/wav2vec2-large-xlsr-53-deepfake` | Wav2Vec2-XLSR-53 | Audio Deepfake Detector | Apache-2.0 | 16kHz WAV/MP3 | ASVspoof 2019/2021 | **EVALUATED FALLBACK** |

---

## 2. Multi-Signal Audio Architecture

```
AUDIO EVIDENCE FILE
       │
       ├─► Neural Audio AI Model ──► status: AVAILABLE / UNAVAILABLE (ai_score=None if unavailable)
       ├─► Librosa STFT Spectrogram Generator ──► Deterministic Physics Score
       ├─► 20-MFCC Feature Extractor ──► Cepstral Coefficients
       ├─► Pitch Monotonicity & Zero-Crossing Rate ──► Splicing Anomaly Index
       └─► WAV PCM Metadata Parser ──► Format Properties
```

---

## 3. Graceful Fallback Principles

1. If neural model weights are uninstalled locally, `audio_ai_detector.py` returns `status: UNAVAILABLE` with `ai_score = None`.
2. Missing neural models are **EXCLUDED from the confidence engine weight denominator**.
3. Deterministic Librosa physics signals (`spectral_splicing_physics: 0.70`, `metadata: 0.30`) operate independently.
