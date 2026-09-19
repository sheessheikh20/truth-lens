import os
import cv2
import numpy as np
import hashlib
from pathlib import Path
from typing import Dict, Any, List, Tuple
from app.utils.magic_bytes import detect_file_type_magic
from app.services.reference_search_service import compute_image_phash, hamming_distance

class ReferenceMatchingService:
    """Comparative Forensic Matching Service comparing suspicious evidence against reference media."""

    def _extract_frames_and_faces(self, media_path: Path, max_frames: int = 10) -> Tuple[List[np.ndarray], List[Tuple[int, int, int, int]]]:
        frames = []
        faces = []
        ext = media_path.suffix.lower()

        face_cascade = None
        try:
            if hasattr(cv2, 'CascadeClassifier') and hasattr(cv2, 'data'):
                cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
                if os.path.exists(cascade_path):
                    face_cascade = cv2.CascadeClassifier(cascade_path)
        except Exception:
            face_cascade = None

        if ext in ('.jpg', '.jpeg', '.png', '.bmp'):
            img = cv2.imread(str(media_path))
            if img is not None:
                frames.append(img)
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                detected = face_cascade.detectMultiScale(gray, 1.1, 4) if face_cascade is not None else []
                if len(detected) > 0:
                    faces.append(tuple(detected[0]))
                else:
                    faces.append((0, 0, 0, 0))
        elif ext in ('.mp4', '.avi', '.mov', '.mkv', '.gif'):
            cap = cv2.VideoCapture(str(media_path))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            if total_frames > 0:
                step = max(1, total_frames // max_frames)
                frame_idx = 0
                while cap.isOpened() and len(frames) < max_frames:
                    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
                    ret, frame = cap.read()
                    if not ret:
                        break
                    frames.append(frame)
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    detected = face_cascade.detectMultiScale(gray, 1.1, 4) if face_cascade is not None else []
                    if len(detected) > 0:
                        faces.append(tuple(detected[0]))
                    else:
                        faces.append((0, 0, 0, 0))
                    frame_idx += step
            cap.release()

        return frames, faces

    def compare_media(self, suspicious_path: Path, reference_path: Path) -> Dict[str, Any]:
        """Performs multi-dimensional comparative forensics between suspicious evidence and reference media."""
        if not suspicious_path.exists() or not reference_path.exists():
            raise FileNotFoundError("Suspicious evidence file or reference media file does not exist.")

        susp_cat, susp_ext, susp_mime = detect_file_type_magic(suspicious_path)
        ref_cat, ref_ext, ref_mime = detect_file_type_magic(reference_path)

        susp_size = suspicious_path.stat().st_size
        ref_size = reference_path.stat().st_size

        # Extract frames & faces
        susp_frames, susp_faces = self._extract_frames_and_faces(suspicious_path)
        ref_frames, ref_faces = self._extract_frames_and_faces(reference_path)

        total_matched_frames = 0
        total_compared_frames = min(len(susp_frames), len(ref_frames))

        phash_distances = []
        facial_divergences = []
        temporal_divergences = []

        if total_compared_frames > 0:
            for i in range(total_compared_frames):
                f_susp = susp_frames[i]
                f_ref = ref_frames[i]

                # Perceptual hash distance
                h_susp = compute_image_phash(f_susp)
                h_ref = compute_image_phash(f_ref)
                dist = hamming_distance(h_susp, h_ref)
                phash_distances.append(dist)

                if dist <= 12:
                    total_matched_frames += 1

                # Resize to same dimensions for pixel diff & face comparison
                h = min(f_susp.shape[0], f_ref.shape[0])
                w = min(f_susp.shape[1], f_ref.shape[1])
                res_susp = cv2.resize(f_susp, (w, h))
                res_ref = cv2.resize(f_ref, (w, h))

                # Structural Frame Difference
                diff = cv2.absdiff(res_susp, res_ref)
                temp_div = np.mean(diff) / 255.0
                temporal_divergences.append(temp_div)

                # Face Bounding Box & Identity Divergence
                face_susp = susp_faces[i] if i < len(susp_faces) else (0, 0, 0, 0)
                face_ref = ref_faces[i] if i < len(ref_faces) else (0, 0, 0, 0)

                if face_susp[2] > 0 and face_ref[2] > 0:
                    # Extract face crops
                    crop_susp = res_susp[face_susp[1]:face_susp[1]+face_susp[3], face_susp[0]:face_susp[0]+face_susp[2]]
                    crop_ref = res_ref[face_ref[1]:face_ref[1]+face_ref[3], face_ref[0]:face_ref[0]+face_ref[2]]
                    if crop_susp.size > 0 and crop_ref.size > 0:
                        crop_susp_res = cv2.resize(crop_susp, (100, 100))
                        crop_ref_res = cv2.resize(crop_ref, (100, 100))
                        face_diff = cv2.absdiff(crop_susp_res, crop_ref_res)
                        face_div = np.mean(face_diff) / 255.0
                        facial_divergences.append(face_div)
                elif face_susp[2] > 0 or face_ref[2] > 0:
                    # One frame has a face, the other does not -> High divergence
                    facial_divergences.append(0.65)

        avg_phash_dist = np.mean(phash_distances) if phash_distances else 32
        perceptual_similarity = max(0.0, round(1.0 - (avg_phash_dist / 32.0), 4))
        facial_divergence = round(float(np.mean(facial_divergences)), 4) if facial_divergences else 0.0
        temporal_divergence = round(float(np.mean(temporal_divergences)), 4) if temporal_divergences else 0.0

        # Duration & File Size Difference
        size_ratio = min(susp_size, ref_size) / max(susp_size, ref_size)
        overall_similarity = round(float((perceptual_similarity * 0.6) + (size_ratio * 0.4)), 4)

        # Match Classification
        if overall_similarity >= 0.70:
            match_level = "REFERENCE_MATCH_HIGH"
        elif overall_similarity >= 0.40:
            match_level = "REFERENCE_MATCH_MEDIUM"
        else:
            match_level = "REFERENCE_MATCH_LOW"

        # Generate Narrative Summary
        if match_level == "REFERENCE_MATCH_HIGH":
            narrative = (
                f"High structural correlation ({overall_similarity * 100:.1f}%) detected with reference source. "
                f"Matched {total_matched_frames}/{max(1, total_compared_frames)} aligned frames. "
                f"Facial identity region exhibits {facial_divergence * 100:.1f}% divergence."
            )
        elif match_level == "REFERENCE_MATCH_MEDIUM":
            narrative = (
                f"Moderate correlation ({overall_similarity * 100:.1f}%) detected with candidate reference source. "
                f"Perceptual similarity: {perceptual_similarity * 100:.1f}%. "
                f"Temporal structural divergence: {temporal_divergence * 100:.1f}%."
            )
        else:
            narrative = (
                f"Low correlation ({overall_similarity * 100:.1f}%) with candidate reference source. "
                f"Significant structural and content divergence detected across timeline."
            )

        return {
            "overallSimilarity": overall_similarity,
            "matchedFrames": total_matched_frames,
            "totalFrames": total_compared_frames,
            "perceptualSimilarity": perceptual_similarity,
            "facialDivergence": facial_divergence,
            "temporalDivergence": temporal_divergence,
            "audioSimilarity": 0.0,
            "durationDiffSec": 0.0,
            "metadataDiffCount": 1 if susp_mime != ref_mime else 0,
            "matchLevel": match_level,
            "summaryNarrative": narrative
        }

reference_matching_service = ReferenceMatchingService()
