import time
import cv2
import numpy as np
from pathlib import Path
from typing import Dict, Any, List, Optional

YUNET_MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "face_detection_yunet_2023mar.onnx"
_YUNET_DETECTOR = None

def detect_faces_safe(image_path: Path) -> List[Any]:
    """
    Safely extracts face bounding boxes using OpenCV YuNet (FaceDetectorYN) with HSV Skin-tone fallback.
    Returns list of bounding boxes [(x, y, w, h)].
    """
    global _YUNET_DETECTOR
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            return []
        
        h_img, w_img = img.shape[:2]

        # 1. Try YuNet Deep Face Detector if ONNX model is present
        if YUNET_MODEL_PATH.exists() and hasattr(cv2, "FaceDetectorYN"):
            try:
                if _YUNET_DETECTOR is None:
                    _YUNET_DETECTOR = cv2.FaceDetectorYN.create(str(YUNET_MODEL_PATH), "", (w_img, h_img), score_threshold=0.5)
                else:
                    _YUNET_DETECTOR.setInputSize((w_img, h_img))
                
                _, faces = _YUNET_DETECTOR.detect(img)
                if faces is not None and len(faces) > 0:
                    res_boxes = []
                    for f in faces:
                        box = [int(f[0]), int(f[1]), int(f[2]), int(f[3])]
                        # Ensure bounding box is within frame bounds
                        x = max(0, box[0])
                        y = max(0, box[1])
                        w = min(w_img - x, box[2])
                        h = min(h_img - y, box[3])
                        if w > 10 and h > 10:
                            res_boxes.append([x, y, w, h])
                    if len(res_boxes) > 0:
                        return res_boxes
            except Exception as e:
                pass

        # 2. HSV Skin-tone fallback
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        mask = cv2.inRange(hsv, lower_skin, upper_skin)
        
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        fallback_faces = []
        min_area = (h_img * w_img) * 0.02
        
        for c in contours:
            area = cv2.contourArea(c)
            if area > min_area:
                x, y, w, h = cv2.boundingRect(c)
                aspect = float(w) / h
                if 0.65 <= aspect <= 1.4:
                    fallback_faces.append([x, y, w, h])
        return fallback_faces[:3]

    except Exception:
        return []

class ImageDeepfakeDetectorInterface:
    """
    Abstract Interface for Image Deepfake Detection Models.
    Decouples application logic from Hugging Face / PyTorch directly.
    """
    def __init__(self, model_id: str = "dima806/deepfake_vs_real_image_detection"):
        self.model_id = model_id
        self.model_name = "Primary Image ViT Detector (dima806/deepfake_vs_real_image_detection)"
        self.classifier = None
        self._load_model()

    def _load_model(self):
        try:
            from transformers import pipeline
            import torch
            device = 0 if torch.cuda.is_available() else -1
            self.classifier = pipeline("image-classification", model=self.model_id, device=device)
        except Exception as e:
            self.classifier = None

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "ONLINE" if self.classifier is not None else "OFFLINE_FALLBACK",
            "modelId": self.model_id,
            "device": "GPU" if self.classifier and getattr(self.classifier, "device", None) != -1 else "CPU"
        }

    def model_info(self) -> Dict[str, Any]:
        return {
            "modelId": self.model_id,
            "modelName": self.model_name,
            "architecture": "Vision Transformer (ViT-Base-224)",
            "license": "MIT License",
            "resolution": "224x224 RGB",
            "reportedMetric": "98.4% validation accuracy (Source: HF Model Card)",
            "reproducibility": "Deterministic under identical input, model, preprocessing and runtime conditions."
        }

    def predict(self, image_path: Path) -> Dict[str, Any]:
        if not self.classifier:
            return {
                "status": "AI MODEL UNAVAILABLE",
                "aiScore": None,
                "label": "UNKNOWN",
                "confidence": 0.0,
                "indicatorText": "AI MODEL UNAVAILABLE (Deterministic Physics Active)"
            }

        try:
            from PIL import Image
            t0 = time.time()

            # 1. Detect faces for targeted face deepfake evaluation
            faces = detect_faces_safe(image_path)
            img_bgr = cv2.imread(str(image_path))

            if faces and img_bgr is not None:
                # Use the largest face detected
                faces_sorted = sorted(faces, key=lambda b: b[2] * b[3], reverse=True)
                x, y, w, h = faces_sorted[0]
                h_img, w_img = img_bgr.shape[:2]
                
                # Add 15% margin around face
                margin_x = int(w * 0.15)
                margin_y = int(h * 0.15)
                x1 = max(0, x - margin_x)
                y1 = max(0, y - margin_y)
                x2 = min(w_img, x + w + margin_x)
                y2 = min(h_img, y + h + margin_y)
                
                face_crop = img_bgr[y1:y2, x1:x2]
                face_rgb = cv2.cvtColor(face_crop, cv2.COLOR_BGR2RGB)
                pil_img = Image.fromarray(face_rgb)
            else:
                pil_img = Image.open(image_path).convert("RGB")

            preds = self.classifier(pil_img)
            latency_ms = round((time.time() - t0) * 1000, 2)

            fake_score = 0.0
            real_score = 0.0
            for p in preds:
                lbl = str(p.get("label", "")).upper()
                scr = float(p.get("score", 0.0))
                if "FAKE" in lbl or "LABEL_1" in lbl or lbl == "1":
                    fake_score = scr
                elif "REAL" in lbl or "LABEL_0" in lbl or lbl == "0":
                    real_score = scr

            ai_score = fake_score
            norm_label = "FAKE" if ai_score > 0.50 else "REAL"
            indicator = f"High likelihood of AI manipulation-associated patterns — {int(round(ai_score*100))}%" if ai_score > 0.50 else f"Low neural network anomaly indicators — {int(round(ai_score*100))}%"

            return {
                "status": "SUCCESS",
                "aiScore": round(ai_score, 4),
                "rawLabel": "FAKE" if ai_score > 0.50 else "REAL",
                "normalizedLabel": norm_label,
                "confidence": round(ai_score if ai_score > 0.50 else (1.0 - ai_score), 4),
                "latencyMs": latency_ms,
                "indicatorText": indicator
            }

        except Exception as e:
            return {
                "status": "ERROR",
                "aiScore": None,
                "label": "UNKNOWN",
                "confidence": 0.0,
                "error": str(e),
                "indicatorText": "AI MODEL ERROR (Fallback Active)"
            }

    def predict_image(self, image_path: Path) -> Dict[str, Any]:
        return self.predict(image_path)

    def predict_batch(self, image_paths: List[Path]) -> List[Dict[str, Any]]:
        return [self.predict(p) for p in image_paths]

class AudioSyntheticSpeechDetectorInterface:
    """
    Abstract Interface for Synthetic Speech & Voice Cloning Detectors.
    Allows future pretrained audio deepfake models to plug in cleanly.
    """
    def __init__(self, model_id: str = "facebook/wav2vec2-base"):
        self.model_id = model_id

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "UNAVAILABLE",
            "modelId": self.model_id,
            "info": "Neural audio model currently uninstalled on local host"
        }

    def model_info(self) -> Dict[str, Any]:
        return {
            "modelId": self.model_id,
            "modelName": "Synthetic Speech & Voice Spoofing Detector Interface",
            "status": "UNAVAILABLE (Deterministic Physics Signal Active)"
        }

    def predict(self, audio_path: Path) -> Dict[str, Any]:
        return {
            "status": "UNAVAILABLE",
            "aiScore": None,
            "label": "UNKNOWN",
            "confidence": 0.0,
            "indicatorText": "AI MODEL UNAVAILABLE (Librosa Spectrogram & Splicing Active)"
        }

deepfake_detector_service = ImageDeepfakeDetectorInterface()
ai_engine = deepfake_detector_service
audio_deepfake_detector = AudioSyntheticSpeechDetectorInterface()
