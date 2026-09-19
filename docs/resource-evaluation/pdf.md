# PDF Document Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate PDF parsing engines, structural object inspectors, and visual page analyzers for PDF evidence files (`.pdf`).

---

## 2. Tools & Libraries Evaluation

### Tool 1: `pypdf` / `PyPDF2`
- **License**: BSD 3-Clause
- **Capabilities**: PDF header version extraction, document metadata (Author, Creator, Producer, Creation/Modification timestamps), embedded JavaScript `/JS` actions, AcroForm fields, page text extraction.
- **CPU Feasibility**: Instantaneous (< 10 ms per document).

### Tool 2: `PyMuPDF` (`fitz`) Page Renderer
- **License**: AGPL / Commercial
- **Capabilities**: Renders PDF document pages to PNG image buffers for visual forensic processing (OCR, font alignment check, image patch detection).

---

## 3. Selection & Pipeline Strategy
- **PRIMARY PDF ENGINE**: `pypdf` Structural Object Inspector & Embedded JavaScript Detector
- **FALLBACK PDF ENGINE**: PyMuPDF Page Image Renderer & Visual Patch Inspector

### PDF Forensic Pipeline:
```text
PDF → Structural Header → Metadata Anomalies → Embedded JS Check → Page Image Rendering → OCR Visual Check → Risk Engine
```
