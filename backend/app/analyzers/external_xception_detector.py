import sys
import time
import cv2
import torch
import torch.nn as nn
from pathlib import Path
from typing import Dict, Any
from PIL import Image as pil_image
from torchvision import transforms

# Lazy loaded singletons to minimize memory overhead
_EXCEPTION_MODEL = None
_TRANSFORM = None
_SOFTMAX = None

REPO_DIR = Path(__file__).resolve().parent.parent.parent.parent / "external" / "HongguLiu-Deepfake-Detection"
WEIGHT_PATH = REPO_DIR / "pretrained_model" / "ffpp_c23.pth"

def _get_model():
    global _EXCEPTION_MODEL, _TRANSFORM, _SOFTMAX
    if _EXCEPTION_MODEL is not None:
        return _EXCEPTION_MODEL, _TRANSFORM, _SOFTMAX

    if not REPO_DIR.exists() or not WEIGHT_PATH.exists():
        return None, None, None

    # Add external repository to Python import path isolatedly
    if str(REPO_DIR) not in sys.path:
        sys.path.insert(0, str(REPO_DIR))

    try:
        from network.models import model_selection
        model = model_selection('xception', num_out_classes=2)
        state_dict = torch.load(str(WEIGHT_PATH), map_location='cpu')
        model.load_state_dict(state_dict)
        model.eval()

        transform = transforms.Compose([
            transforms.Resize((299, 299)),
            transforms.ToTensor(),
            transforms.Normalize([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
        ])
        softmax = nn.Softmax(dim=1)

        _EXCEPTION_MODEL = model
        _TRANSFORM = transform
        _SOFTMAX = softmax
        return _EXCEPTION_MODEL, _TRANSFORM, _SOFTMAX
    except Exception as e:
        print(f"[XceptionNet Load Error]: {e}")
        return None, None, None

def detect_video_with_xception(file_path: Path) -> Dict[str, Any]:
    """
    Isolated external adapter for HongguLiu/Deepfake-Detection XceptionNet face deepfake model.
    Processes video keyframes, extracts faces, runs 299x299 Xception inference, and aggregates scores.
    """
    file_path = Path(file_path)
    if not file_path.exists():
        return {
            "status": "ERROR",
            "model_id": "HongguLiu/Deepfake-Detection",
            "architecture": "XceptionNet (FaceForensics++ c23)",
            "ai_score": None,
            "label": None,
            "frames_analyzed": 0,
            "latency_ms": 0.0,
            "error": f"File not found: {file_path}"
        }

    t0 = time.time()
    model, transform, softmax = _get_model()
    if model is None:
        return {
            "status": "UNAVAILABLE",
            "model_id": "HongguLiu/Deepfake-Detection",
            "architecture": "XceptionNet (FaceForensics++ c23)",
            "ai_score": None,
            "label": None,
            "frames_analyzed": 0,
            "latency_ms": 0.0,
            "error": "Weights or model repository unavailable"
        }

    try:
        from app.analyzers.ai_deepfake_engine import detect_faces_safe

        cap = cv2.VideoCapture(str(file_path))
        if not cap.isOpened():
            return {
                "status": "ERROR",
                "model_id": "HongguLiu/Deepfake-Detection",
                "architecture": "XceptionNet (FaceForensics++ c23)",
                "ai_score": None,
                "label": None,
                "frames_analyzed": 0,
                "latency_ms": round((time.time() - t0)*1000, 2),
                "error": "Could not open video stream"
            }

        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        sample_step = int(max(1, fps))  # 1 FPS step
        frame_idx = 0
        scanned_count = 0
        face_fake_probs = []

        while cap.isOpened() and scanned_count < 10:
            ret, frame = cap.read()
            if not ret:
                break

            if frame_idx % sample_step == 0:
                scanned_count += 1
                temp_p = file_path.parent / f"temp_xc_{scanned_count}.jpg"
                cv2.imwrite(str(temp_p), frame)
                try:
                    faces = detect_faces_safe(temp_p)
                finally:
                    if temp_p.exists():
                        temp_p.unlink()

                if len(faces) > 0:
                    x, y, w, h = faces[0]
                    face_crop = frame[y:y+h, x:x+w]
                    face_rgb = cv2.cvtColor(face_crop, cv2.COLOR_BGR2RGB)
                    pil_img = pil_image.fromarray(face_rgb)
                    inp_tensor = transform(pil_img).unsqueeze(0)

                    with torch.no_grad():
                        output = model(inp_tensor)
                        probs = softmax(output)[0]
                        fake_prob = float(probs[1])
                        face_fake_probs.append(fake_prob)

            frame_idx += 1

        cap.release()
        latency_ms = round((time.time() - t0)*1000, 2)

        if len(face_fake_probs) > 0:
            avg_score = float(sum(face_fake_probs) / len(face_fake_probs))
            label = "spoof" if avg_score > 0.5 else "real"
        else:
            avg_score = None
            label = None

        return {
            "status": "AVAILABLE",
            "model_id": "HongguLiu/Deepfake-Detection",
            "architecture": "XceptionNet (FaceForensics++ c23)",
            "ai_score": round(avg_score, 4) if avg_score is not None else None,
            "label": label,
            "frames_analyzed": scanned_count,
            "latency_ms": latency_ms,
            "error": None
        }

    except Exception as e:
        return {
            "status": "ERROR",
            "model_id": "HongguLiu/Deepfake-Detection",
            "architecture": "XceptionNet (FaceForensics++ c23)",
            "ai_score": None,
            "label": None,
            "frames_analyzed": 0,
            "latency_ms": round((time.time() - t0)*1000, 2),
            "error": str(e)
        }
