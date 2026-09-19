import cv2
import numpy as np
from PIL import Image, ImageChops, ImageEnhance
from pathlib import Path
from typing import Dict, Any, List, Tuple
from app.config.settings import THUMBNAILS_DIR
from app.analyzers.ai_deepfake_engine import detect_faces_safe

class ImageForensicAnalyzer:
    def compute_ela(self, image_path: Path, quality: int = 90) -> Tuple[float, np.ndarray]:
        temp_path = THUMBNAILS_DIR / f"temp_ela_{image_path.name}.jpg"
        try:
            original = Image.open(image_path).convert("RGB")
            original.save(temp_path, "JPEG", quality=quality)
            resaved = Image.open(temp_path).convert("RGB")
            
            ela_im = ImageChops.difference(original, resaved)
            extrema = ela_im.getextrema()
            max_diff = max([ex[1] for ex in extrema])
            scale = 255.0 / max(1, max_diff)
            ela_im = ImageEnhance.Brightness(ela_im).enhance(scale)
            
            ela_np = np.array(ela_im)
            mean_ela_score = float(np.mean(ela_np) / 255.0)
            return mean_ela_score, ela_np
        finally:
            if temp_path.exists():
                temp_path.unlink()

    def compute_fft_frequency(self, gray_img: np.ndarray) -> Dict[str, float]:
        f = np.fft.fft2(gray_img)
        fshift = np.fft.fftshift(f)
        magnitude_spectrum = 20 * np.log(np.abs(fshift) + 1e-8)
        
        rows, cols = gray_img.shape
        crow, ccol = rows // 2, cols // 2
        
        mask = np.ones((rows, cols), np.uint8)
        r = min(rows, cols) // 4
        cv2.circle(mask, (ccol, crow), r, 0, -1)
        
        high_freq_power = float(np.mean(magnitude_spectrum[mask == 1]))
        total_freq_power = float(np.mean(magnitude_spectrum))
        ratio = high_freq_power / max(1e-5, total_freq_power)
        
        return {
            "fft_high_freq_score": round(min(1.0, max(0.0, (ratio - 0.7) * 2.5)), 4),
            "high_freq_power": round(high_freq_power, 2)
        }

    def analyze_faces(self, img_bgr: np.ndarray) -> Dict[str, Any]:
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        faces = detect_faces_safe(img_bgr)
        
        face_anomalies = []
        face_heat_mask = np.zeros((img_bgr.shape[0], img_bgr.shape[1]), dtype=np.float32)

        for i, (x, y, w, h) in enumerate(faces):
            face_crop = img_bgr[y:y+h, x:x+w]
            face_gray = gray[y:y+h, x:x+w]
            
            boundary_mask = np.zeros_like(face_gray)
            cv2.rectangle(boundary_mask, (0, 0), (w, h), 255, 6)
            sobelx = cv2.Sobel(face_gray, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(face_gray, cv2.CV_64F, 0, 1, ksize=3)
            grad_mag = np.sqrt(sobelx**2 + sobely**2)
            boundary_grad = float(np.mean(grad_mag[boundary_mask == 255])) if np.any(boundary_mask == 255) else 0.0
            
            lap_var = float(cv2.Laplacian(face_gray, cv2.CV_64F).var())
            texture_anomaly = float(max(0.0, min(1.0, (250.0 - lap_var) / 250.0)))
            
            face_score = (boundary_grad / 100.0 * 0.5) + (texture_anomaly * 0.5)
            face_score = float(np.clip(face_score, 0.0, 1.0))

            face_anomalies.append({
                "faceIndex": i + 1,
                "bbox": [int(x), int(y), int(w), int(h)],
                "boundaryGradient": round(boundary_grad, 2),
                "textureSmoothnessScore": round(texture_anomaly, 4),
                "anomalyScore": round(face_score, 4)
            })

            face_heat_mask[y:y+h, x:x+w] = face_score

        avg_face_score = float(np.mean([f["anomalyScore"] for f in face_anomalies])) if face_anomalies else 0.4
        return {
            "faceCount": len(faces),
            "faceDetails": face_anomalies,
            "avgFaceAnomalyScore": round(avg_face_score, 4),
            "heatMask": face_heat_mask
        }

    def generate_heatmap(
        self,
        img_bgr: np.ndarray,
        ela_np: np.ndarray,
        face_heat_mask: np.ndarray,
        evidence_id: str
    ) -> str:
        h, w, _ = img_bgr.shape
        ela_gray = cv2.cvtColor(ela_np, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255.0
        
        combined_mask = (ela_gray * 0.5) + (face_heat_mask * 0.5)
        combined_mask = cv2.GaussianBlur(combined_mask, (15, 15), 0)
        combined_mask = (combined_mask / max(1e-5, np.max(combined_mask)) * 255).astype(np.uint8)
        
        heatmap_color = cv2.applyColorMap(combined_mask, cv2.COLORMAP_JET)
        overlay = cv2.addWeighted(img_bgr, 0.6, heatmap_color, 0.4, 0)
        
        out_path = THUMBNAILS_DIR / f"{evidence_id}_heatmap.jpg"
        cv2.imwrite(str(out_path), overlay)
        return f"/storage/thumbnails/{evidence_id}_heatmap.jpg"

    def analyze(self, image_path: Path, evidence_id: str) -> Dict[str, Any]:
        img_bgr = cv2.imread(str(image_path))
        if img_bgr is None:
            raise ValueError(f"Could not load image: {image_path}")

        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        
        ela_score, ela_np = self.compute_ela(image_path)
        fft_res = self.compute_fft_frequency(gray)
        face_res = self.analyze_faces(img_bgr)
        heatmap_url = self.generate_heatmap(img_bgr, ela_np, face_res["heatMask"], evidence_id)
        
        forensic_score = (ela_score * 0.35) + (fft_res["fft_high_freq_score"] * 0.30) + (face_res["avgFaceAnomalyScore"] * 0.35)
        forensic_score = float(np.clip(forensic_score, 0.05, 0.98))

        findings = []
        if ela_score > 0.35:
            findings.append({
                "type": "ERROR_LEVEL_ANALYSIS",
                "severity": "HIGH" if ela_score > 0.55 else "MEDIUM",
                "title": "Compression Discrepancy Detected (ELA)",
                "description": f"Image resampling error variance is {round(ela_score*100, 1)}%, indicating potential digital editing or re-compression layers."
            })
        if fft_res["fft_high_freq_score"] > 0.40:
            findings.append({
                "type": "FREQUENCY_ANALYSIS",
                "severity": "MEDIUM",
                "title": "High-Frequency Noise Anomaly (FFT)",
                "description": "Frequency domain power spectrum exhibits artificial suppression typical of generative AI synthesized images."
            })
        if face_res["faceCount"] > 0 and face_res["avgFaceAnomalyScore"] > 0.45:
            findings.append({
                "type": "FACE_ANOMALY",
                "severity": "HIGH",
                "title": "Facial Edge & Texture Contradiction",
                "description": f"Detected {face_res['faceCount']} face(s) with boundary gradient irregularity and skin texture over-smoothing."
            })

        return {
            "forensicScore": round(forensic_score, 4),
            "elaScore": round(ela_score, 4),
            "fftHighFreqScore": fft_res["fft_high_freq_score"],
            "faceCount": face_res["faceCount"],
            "faceDetails": face_res["faceDetails"],
            "heatmapPath": heatmap_url,
            "findings": findings
        }

image_analyzer = ImageForensicAnalyzer()
