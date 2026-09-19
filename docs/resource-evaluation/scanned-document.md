# Scanned Document Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate OCR text extraction engines and visual patch discontinuity analyzers for scanned document evidence (`JPG`, `PNG`, `TIFF`, `PDF`).

---

## 2. Tools & Libraries Evaluation

### Tool 1: PyTesseract OCR Engine (`pytesseract` / Tesseract OCR)
- **License**: Apache 2.0
- **Capabilities**: Optical Character Recognition, text line extraction, bounding box coordinates, font height consistency.
- **CPU Feasibility**: ~200 - 400 ms per document page.

### Tool 2: OpenCV Edge Discontinuity & Patch Alignment Checker
- **License**: Apache 2.0
- **Capabilities**: Sobel edge detection around text lines, background texture variance, pasted rectangular patch detection.

---

## 3. Selection & Pipeline Strategy
- **PRIMARY SCANNED DOC ENGINE**: PyTesseract OCR & Bounding Box Line Height Variance Checker
- **FALLBACK SCANNED DOC ENGINE**: OpenCV Edge Discontinuity & Background Patch Detector

### Scanned Document Forensic Pipeline:
```text
SCANNED IMAGE → Preprocessing → OCR Text Extraction → Bounding Box Analysis → Edge Discontinuity Check → Risk Engine
```
