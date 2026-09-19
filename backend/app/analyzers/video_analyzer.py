import cv2
import numpy as np
from pathlib import Path
from typing import Dict, Any, List
from app.analyzers.base_analyzer import BaseEvidenceAnalyzer
from app.analyzers.ai_deepfake_engine import ai_engine, detect_faces_safe
from app.config.settings import THUMBNAILS_DIR

class VideoAnalyzer(BaseEvidenceAnalyzer):
    """
    Frame-Level Deepfake Analysis & Temporal Forensics Video Analyzer.
    Samples keyframes (1 FPS), extracts face crops, runs ViT classification per crop,
    and computes inter-frame temporal jitter variance.
    """
    def analyze(self, file_path: Path, evidence_id: str) -> Dict[str, Any]:
        findings = []
        suspicious_frames = []
        frame_timeline = []

        try:
            cap = cv2.VideoCapture(str(file_path))
            if not cap.isOpened():
                return self._fallback_response(evidence_id, "Could not open video stream.")

            fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = total_frames / fps if fps > 0 else 0.0

            sample_step = int(max(1, fps))  # 1 frame per second
            frame_idx = 0
            scanned_count = 0
            face_scores = []
            laplacian_variances = []

            while cap.isOpened() and scanned_count < 10:
                ret, frame = cap.read()
                if not ret:
                    break

                if frame_idx % sample_step == 0:
                    scanned_count += 1
                    timestamp_sec = round(frame_idx / fps, 2)
                    
                    # 1. Temporal Laplacian Variance (Blur/Flicker metric)
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    lap_var = float(cv2.Laplacian(gray, cv2.CV_64F).var())
                    laplacian_variances.append(lap_var)

                    # 2. Save Frame Buffer temporarily for Face Detection
                    temp_frame_path = THUMBNAILS_DIR / f"temp_{evidence_id}_f{scanned_count}.jpg"
                    cv2.imwrite(str(temp_frame_path), frame)

                    # 3. Detect Faces in Frame
                    faces = detect_faces_safe(temp_frame_path)
                    frame_fake_score = None

                    if len(faces) > 0:
                        x, y, w, h = faces[0]
                        face_crop = frame[y:y+h, x:x+w]
                        face_crop_path = THUMBNAILS_DIR / f"{evidence_id}_frame_{scanned_count}_face.jpg"
                        cv2.imwrite(str(face_crop_path), face_crop)

                        # Predict via ViT Image Classifier
                        pred_res = ai_engine.predict_image(face_crop_path)
                        frame_fake_score = pred_res.get("aiScore")
                        if frame_fake_score is not None:
                            face_scores.append(frame_fake_score)

                            if frame_fake_score > 0.60:
                                suspicious_frames.append({
                                    "frameIndex": scanned_count,
                                    "timestamp": f"{int(timestamp_sec//60):02d}:{int(timestamp_sec%60):02d}",
                                    "fakeScore": round(frame_fake_score, 4),
                                    "faceCropPath": f"/storage/thumbnails/{face_crop_path.name}"
                                })

                    frame_timeline.append({
                        "second": timestamp_sec,
                        "fakeScore": round(frame_fake_score, 4) if frame_fake_score is not None else None,
                        "laplacianVar": round(lap_var, 2)
                    })

                    if temp_frame_path.exists():
                        temp_frame_path.unlink()

                frame_idx += 1

            cap.release()

            # Compute Frame Aggregation & Temporal Jitter Metrics
            if len(face_scores) > 0:
                mean_fake = float(np.mean(face_scores))
                max_fake = float(np.max(face_scores))
                anomaly_rate = float(len([s for s in face_scores if s > 0.60]) / len(face_scores))
                ai_score = round(max_fake, 4)
            else:
                mean_fake = None
                max_fake = None
                anomaly_rate = 0.0
                ai_score = None
                findings.append({
                    "type": "NO_FACE_DETECTED",
                    "severity": "LOW",
                    "title": "No Detectable Faces in Keyframes",
                    "description": "No detectable faces available for frame-level facial analysis."
                })

            # Inter-frame Laplacian Variance Delta
            lap_delta = float(np.std(laplacian_variances)) if len(laplacian_variances) > 1 else 0.0

            if max_fake is not None and max_fake > 0.65:
                findings.append({
                    "type": "FRAME_LEVEL_FACE_ANOMALY",
                    "severity": "HIGH",
                    "title": "Facial Synthesis Anomaly in Frame Crops",
                    "description": f"Extracted facial bounding crops exhibited high deepfake indicators (Max Score: {int(round(max_fake*100))}%, Anomaly Rate: {int(round(anomaly_rate*100))}%)."
                })

            if lap_delta > 120.0:
                findings.append({
                    "type": "TEMPORAL_FLICKER_JITTER",
                    "severity": "MEDIUM",
                    "title": "Inter-Frame Temporal Flicker Variance",
                    "description": f"Elevated frame-to-frame Laplacian variance delta ({round(lap_delta, 1)}) detected, indicating temporal jitter."
                })

            return {
                "ai_score": ai_score,
                "forensic_score": 0.70 if lap_delta > 120.0 else 0.20,
                "findings": findings,
                "suspiciousFrames": suspicious_frames,
                "frameTimeline": frame_timeline,
                "details": {
                    "methodology": "Frame-Level Deepfake Analysis + Temporal Forensics",
                    "durationSeconds": round(duration, 2),
                    "fps": round(fps, 2),
                    "scannedFramesCount": scanned_count,
                    "facesDetectedCount": len(face_scores),
                    "meanFakeScore": round(mean_fake, 4) if mean_fake is not None else None,
                    "maxFakeScore": round(max_fake, 4) if max_fake is not None else None,
                    "frameAnomalyRate": round(anomaly_rate, 4),
                    "temporalJitterStdDev": round(lap_delta, 2)
                }
            }

        except Exception as e:
            return self._fallback_response(evidence_id, str(e))

    def _fallback_response(self, evidence_id: str, err: str) -> Dict[str, Any]:
        return {
            "ai_score": None,
            "forensic_score": 0.20,
            "findings": [{
                "type": "VIDEO_STREAM_NOTICE",
                "severity": "LOW",
                "title": "Video Stream Sampling Notice",
                "description": f"Video metadata and container headers preserved. Detailed frame sampling notice: {err}"
            }],
            "suspiciousFrames": [],
            "frameTimeline": [],
            "details": {"methodology": "Frame-Level Deepfake Analysis + Temporal Forensics"}
        }

video_analyzer = VideoAnalyzer()
