# Presentation Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate slide deck structure parsers and embedded media extraction tools for PowerPoint evidence files (`.ppt`, `.pptx`).

---

## 2. Tools & Libraries Evaluation

### Tool 1: `python-pptx` & `zipfile` XML Parser
- **License**: MIT License
- **Capabilities**: Presentation metadata, slide count, slide comments, embedded image extraction, external media link targets, macro check (`vbaProject.bin`).
- **CPU Feasibility**: Fast, < 35 ms per presentation.

### Embedded Image Routing Strategy:
Images embedded inside PowerPoint slides (`ppt/media/image1.png`) are extracted and routed dynamically through the **Image Forensic Pipeline** (ELA + ViT Deepfake Classifier), linking findings back to the specific slide number!

---

## 3. Selection & Pipeline Strategy
- **PRIMARY PRESENTATION ENGINE**: `python-pptx` Slide Structure & Comment Inspector
- **FALLBACK PRESENTATION ENGINE**: Embedded Image Extractor -> Image Forensic Pipeline Router

### Presentation Forensic Pipeline:
```text
PPTX → Slide Enumeration → Metadata → Embedded Image Extraction → Image Forensic Router → Risk Engine
```
