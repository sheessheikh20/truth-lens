import time
import logging
from pathlib import Path
from typing import Dict, Any, List

from app.analyzers.ai_deepfake_engine import ai_engine
from app.analyzers.video_analyzer import video_analyzer

logger = logging.getLogger(__name__)

PRIMARY_VIDEO_MODEL_ID = "dima806/deepfake_vs_real_image_detection"

class VideoAiDetector:
    """
    Dedicated Multi-Signal Video Deepfake & Temporal Disagreement Analyzer.
    Integrates keyframe face-crop ViT classifier with temporal jitter analysis
    and detects model agreement vs disagreement without mutating risk engine weights.
    """
    def __init__(self):
        self.model_id = PRIMARY_VIDEO_MODEL_ID

    def detect_video_deepfake(self, file_path: Path) -> Dict[str, Any]:
        t0 = time.time()
        file_p = Path(file_path)
        if not file_p.exists():
            return {
                "status": "ERROR",
                "model_id": self.model_id,
                "ai_score": None,
                "confidence": 0.0,
                "frames_analyzed": 0,
                "latency_ms": 0.0,
                "explanation": f"Video file not found: {file_path}",
                "limitations": ["IO Error."]
            }

        # Run Video Analyzer for keyframes, face crops, and temporal jitter
        vid_res = video_analyzer.analyze(file_p, "EVX-VID-AI")
        ai_score = vid_res.get("ai_score")
        forensic_score = vid_res.get("forensic_score")
        frames_analyzed = vid_res.get("details", {}).get("totalFramesAnalyzed", 0)
        latency_ms = round((time.time() - t0) * 1000, 2)

        if ai_score is None:
            return {
                "status": "UNAVAILABLE",
                "model_id": self.model_id,
                "ai_score": None,
                "confidence": 0.0,
                "frames_analyzed": frames_analyzed,
                "latency_ms": latency_ms,
                "explanation": "No face crops detected across sampled video keyframes.",
                "limitations": ["No facial regions available for keyframe ViT analysis; temporal physics active."]
            }

        # Check for Model Agreement vs Disagreement
        ai_high = (ai_score > 0.60)
        physics_high = (forensic_score > 0.40)
        disagreement = (ai_high != physics_high)

        explanation = (
            "MODEL DISAGREEMENT DETECTED: Neural facial ViT classifier and temporal jitter signal diverge. Manual review recommended."
            if disagreement else
            f"Keyframe ViT classified video faces with AI manipulation score of {round(ai_score * 100, 1)}%."
        )

        return {
            "status": "AVAILABLE",
            "model_id": self.model_id,
            "ai_score": round(ai_score, 4),
            "confidence": round(abs(ai_score - 0.5) * 2, 4),
            "frames_analyzed": frames_analyzed,
            "latency_ms": latency_ms,
            "disagreement": disagreement,
            "explanation": explanation,
            "limitations": ["Keyframes sampled at 1 FPS; temporal flickering calculated from inter-frame Laplacian delta."]
        }

video_ai_detector = VideoAiDetector()
