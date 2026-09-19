from typing import Dict, Any

class ResourceRegistry:
    """
    Central Multi-Modal AI & Forensic Resource Registry for EVIDENCE-X.
    Maps evidence modalities to primary models, fallback engines, and deterministic tools.
    """
    def __init__(self):
        self._registry = {
            "IMAGE": {
                "primaryDeepfakeModel": "dima806/deepfake_vs_real_image_detection",
                "fallbackDeepfakeModel": "Skullly/DeepFake-image-detection-ViT-384",
                "faceDetector": "OpenCV Haar Cascade & Skin HSV Contours",
                "elaEngine": "Pillow JPEG Error Level Analysis",
                "fftEngine": "SciPy 2D Fast Fourier Transform High-Frequency Spectrum",
                "metadataEngine": "Pillow EXIF Inspector",
                "status": "PRIMARY SELECTED"
            },
            "VIDEO": {
                "primaryDeepfakeModel": "dima806/deepfake_vs_real_image_detection (Frame Crops)",
                "frameExtractor": "OpenCV VideoCapture (1 FPS Keyframe Sampler)",
                "faceDetector": "OpenCV Haar Cascade Face Crop Extractor",
                "temporalAnalyzer": "Inter-frame Laplacian Jitter & Variance Graph",
                "avSyncAnalyzer": "Mouth Aspect Ratio vs Audio Spectrum Onset Correlation",
                "metadataEngine": "FFprobe Subprocess Stream Inspector",
                "status": "PRIMARY SELECTED"
            },
            "AUDIO": {
                "primaryAudioModel": "AI MODEL UNAVAILABLE (FB Wav2Vec2 Fallback)",
                "spectralAnalyzer": "Librosa STFT Spectrogram PNG Generator",
                "mfccExtractor": "Librosa 20-Coefficient MFCC Feature Extractor",
                "pitchAnalyzer": "Librosa Monotonicity & Pitch Variance Engine",
                "splicingDetector": "SciPy High-Frequency Phase Shift & Ambient Noise Floor",
                "status": "PRIMARY SELECTED (DETERMINISTIC FALLBACK)"
            },
            "PDF": {
                "primaryPdfEngine": "pypdf Structural Object Parser",
                "pageRenderer": "PyMuPDF Page Image Generator",
                "ocrEngine": "PyTesseract OCR",
                "javascriptDetector": "pypdf Embedded /JS Actions Inspector",
                "status": "PRIMARY SELECTED"
            },
            "SCANNED_DOCUMENT": {
                "primaryOcrEngine": "PyTesseract OCR Engine",
                "layoutAnalyzer": "OpenCV Text Line Bounding Box Height Variance",
                "edgePatchDetector": "OpenCV Sobel Edge Discontinuity & Patch Texture Check",
                "status": "PRIMARY SELECTED"
            },
            "TEXT": {
                "primaryTextAiDetector": "AI CONTENT DETECTION UNAVAILABLE",
                "ttrRichnessEngine": "Type-Token Ratio Vocabulary Richness Metric",
                "duplicateBlockDetector": "Paragraph Sentence Hash & Duplication Checker",
                "status": "PRIMARY SELECTED (DETERMINISTIC FALLBACK)"
            },
            "OFFICE_DOCUMENT": {
                "primaryOfficeParser": "python-docx OOXML Core Inspector",
                "macroDetector": "zipfile vbaProject.bin Binary Script Detector",
                "externalLinkChecker": "OpenXML webSettings.xml Relationship Inspector",
                "status": "PRIMARY SELECTED"
            },
            "SPREADSHEET": {
                "primarySpreadsheetParser": "openpyxl Worksheet & Hidden Sheet Inspector",
                "hiddenSheetDetector": "sheet_state='hidden' Property Inspector",
                "formulaAnalyzer": "Formula Cell Counter & External Cell Link Checker",
                "status": "PRIMARY SELECTED"
            },
            "OFFICE_PRESENTATION": {
                "primaryPresentationParser": "python-pptx Presentation Inspector",
                "embeddedImageExtractor": "ppt/media/ Image Extractor -> Image Forensic Router",
                "slideCommentParser": "Slide Comments & Author Notes Inspector",
                "status": "PRIMARY SELECTED"
            },
            "ARCHIVE": {
                "primaryArchiveInspector": "zipfile / tarfile Safe Inspection Engine",
                "zipSlipSanitizer": "sanitize_zip_path Path Traversal Validator",
                "payloadDetector": "Executable Payload (.exe, .dll, .bat) Inspector",
                "nestedEvidenceRouter": "Multi-Modal Evidence Ingestion Router",
                "status": "PRIMARY SELECTED"
            }
        }

    def get_modality_resources(self, category: str) -> Dict[str, Any]:
        cat_key = str(category).upper()
        if cat_key in ["OFFICE_DOCUMENT", "DOCX", "DOC"]:
            cat_key = "OFFICE_DOCUMENT"
        elif cat_key in ["SPREADSHEET", "XLSX", "XLS"]:
            cat_key = "SPREADSHEET"
        elif cat_key in ["PRESENTATION", "PPTX", "PPT"]:
            cat_key = "OFFICE_PRESENTATION"

        return self._registry.get(cat_key, {
            "status": "UNKNOWN CATEGORY",
            "info": "Modality default deterministic tools active"
        })

    def get_full_registry(self) -> Dict[str, Any]:
        return self._registry

resource_registry = ResourceRegistry()
