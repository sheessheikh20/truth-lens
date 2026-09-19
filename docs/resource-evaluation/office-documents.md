# Office Document Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate OOXML document parsers and macro security detectors for Microsoft Word evidence files (`.doc`, `.docx`).

---

## 2. Tools & Libraries Evaluation

### Tool 1: `python-docx` & `zipfile` XML Parser
- **License**: MIT License
- **Capabilities**: OOXML core properties (Author, Last Modified By, Creation/Modification timestamps, Revision count), paragraph count, embedded image extraction, external hyperlink targets.
- **CPU Feasibility**: Fast, < 25 ms per document.

### Tool 2: OLE/VBA Macro Detector (`vbaProject.bin`)
- **Capabilities**: Detects presence of embedded VBA macro scripts (`vbaProject.bin`) without executing external code.

---

## 3. Selection & Pipeline Strategy
- **PRIMARY OFFICE ENGINE**: `python-docx` OOXML Metadata & Relationship Parser
- **FALLBACK OFFICE ENGINE**: `zipfile` Direct XML Inspector & VBA Macro Script Detector

### Office Forensic Pipeline:
```text
DOCX → Zip Container → core.xml Metadata → webSettings.xml External Links → vbaProject.bin Macro Check → Risk Engine
```
