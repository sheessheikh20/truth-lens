import os
import time
import logging
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Hugging Face Primary Audio Deepfake Model ID
PRIMARY_AUDIO_MODEL_ID = "HyperMoon/wav2vec2-base-960h-finetuned-deepfake"

class AudioAiDetector:
    """
    Dedicated Neural Synthetic Speech / Audio Deepfake Detector Interface.
    Uses official Hugging Face Wav2Vec2 fine-tuned model (HyperMoon/wav2vec2-base-960h-finetuned-deepfake).
    Preprocesses audio using soundfile 16kHz array loading to bypass external ffmpeg dependency.
    """
    def __init__(self):
        self.model_id = PRIMARY_AUDIO_MODEL_ID
        self.classifier = None
        self._initialized = False

    def _lazy_init(self):
        if self._initialized:
            return
        self._initialized = True
        try:
            load_dotenv()
            hf_token = os.environ.get("HF_TOKEN")

            from transformers import pipeline
            import torch
            device = 0 if torch.cuda.is_available() else -1
            self.classifier = pipeline("audio-classification", model=self.model_id, token=hf_token, device=device)
            logger.info(f"Loaded primary Audio Deepfake model: {self.model_id}")
        except Exception as e:
            logger.warning(f"Audio Deepfake Neural Model ({self.model_id}) unavailable: {e}")
            self.classifier = None

    def detect_audio_deepfake(self, file_path: Path) -> Dict[str, Any]:
        file_p = Path(file_path)
        if not file_p.exists():
            return {
                "status": "ERROR",
                "model_id": self.model_id,
                "label": "FILE_NOT_FOUND",
                "ai_score": None,
                "confidence": 0.0,
                "latency_ms": 0.0,
                "explanation": f"Audio file not found: {file_path}",
                "limitations": ["File system IO failure."]
            }

        self._lazy_init()

        if self.classifier is None:
            return {
                "status": "UNAVAILABLE",
                "model_id": self.model_id,
                "label": "NEURAL_MODEL_UNAVAILABLE",
                "ai_score": None,
                "confidence": 0.0,
                "latency_ms": 0.0,
                "explanation": f"Neural Synthetic Speech Detector ({self.model_id}) is uninstalled/offline.",
                "limitations": ["Neural audio classifier uninstalled locally; active pipeline relies on deterministic STFT/MFCC/pitch spectral physics."]
            }

        t0 = time.time()
        try:
            import soundfile as sf
            audio_data, sr = sf.read(str(file_p))

            preds = self.classifier({"raw": audio_data, "sampling_rate": sr})
            latency_ms = round((time.time() - t0) * 1000, 2)
            
            top_pred = preds[0] if preds else {}
            raw_label = str(top_pred.get("label", "")).lower()
            confidence = float(top_pred.get("score", 0.0))

            is_spoof = ("spoof" in raw_label or "fake" in raw_label or "synthetic" in raw_label)
            ai_score = confidence if is_spoof else (1.0 - confidence)

            return {
                "status": "AVAILABLE",
                "model_id": self.model_id,
                "label": "SYNTHETIC_SPEECH" if is_spoof else "BONAFIDE_AUDIO",
                "ai_score": round(ai_score, 4),
                "confidence": round(confidence, 4),
                "latency_ms": latency_ms,
                "explanation": f"Wav2Vec2 classifier predicted '{top_pred.get('label')}' with {round(confidence*100, 2)}% confidence.",
                "limitations": ["Model trained on ASVspoof dataset; performance may vary on low-bitrate compressed cellular voice codecs."]
            }
        except Exception as e:
            logger.error(f"Inference error in Audio AI detector: {e}")
            return {
                "status": "ERROR",
                "model_id": self.model_id,
                "label": "INFERENCE_ERROR",
                "ai_score": None,
                "confidence": 0.0,
                "latency_ms": round((time.time() - t0) * 1000, 2),
                "explanation": f"Audio AI inference failed: {e}",
                "limitations": ["Audio decoding or tensor conversion exception."]
            }

audio_ai_detector = AudioAiDetector()
