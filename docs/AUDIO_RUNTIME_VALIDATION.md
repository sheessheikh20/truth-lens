# EVIDENCE-X | Primary Audio AI Model Runtime Validation Report

**Document Title**: Neural Synthetic Speech Detector Runtime & Inference Benchmark  
**Target Model**: `HyperMoon/wav2vec2-base-960h-finetuned-deepfake`  
**Platform**: EVIDENCE-X Multi-Modal Forensic Verification Platform  
**Validation Date**: August 19, 2026  

---

## 1. Executive Summary & Status Verdict

The primary neural audio deepfake detector `HyperMoon/wav2vec2-base-960h-finetuned-deepfake` has been authenticated via Hugging Face read-only token (`HF_TOKEN` in `backend/.env`), cached locally, and verified running on CPU.

### Verdict:
$$\text{PRIMARY AUDIO MODEL: } \mathbf{RUNNABLE}$$

---

## 2. Empirical Runtime Benchmark Metrics

- **Model ID**: `HyperMoon/wav2vec2-base-960h-finetuned-deepfake`
- **Architecture**: PyTorch Wav2Vec2-Base (960h fine-tuned on ASVspoof LA dataset)
- **Model Size**: ~378 MB
- **Device**: CPU (Intel/AMD x86_64)
- **Preprocessing Requirement**: `soundfile` PCM 16kHz array loading (bypasses external FFmpeg binary dependency)
- **Sample Rate**: 16,000 Hz
- **Inference Latency**: **337.19 ms**
- **Predicted Output Labels**: `{0: 'spoof', 1: 'bonafide'}`
- **Test Audio Sample**: `sample_data/sample_audio/sample_audio_voicemail.wav` (3.0 seconds, 48,000 samples)
- **Observed Label**: `spoof` (Synthetic Speech Pattern)
- **Calculated `ai_score`**: **0.9999** (99.99% Confidence)
- **Error Log**: `None` (0 exceptions recorded)

---

## 3. Integrated Audio Architecture

With the neural model runnable, the audio pipeline operates as follows:

```
AUDIO EVIDENCE FILE
       │
       ├─► Wav2Vec2 Deepfake Model (HyperMoon) ──► status: AVAILABLE (ai_score: 0.9999, weight: 0.35)
       ├─► Librosa STFT Spectrogram Generator ──► Deterministic Physics Score (weight: 0.70)
       ├─► 20-MFCC Feature Extractor ──► Cepstral Variance
       ├─► Pitch Monotonicity & Zero-Crossing Rate ──► Pitch Anomaly Index
       └─► Unified Modality-Aware Risk Engine ──► Renormalized Weighted Forensic Risk Score
```
