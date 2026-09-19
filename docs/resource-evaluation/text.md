# Text Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate linguistic complexity metrics and structural anomaly detection tools for plain text evidence files (`.txt`, `.md`, `.rtf`).

---

## 2. Evaluation of Pretrained AI Text Detectors vs Deterministic Metrics

### Pretrained AI Text Detectors (e.g. RoBERTa-fake-news / OpenAI Detector)
- **Evaluation Status**: `NOT AVAILABLE` / `NOT INTEGRATED`
- **Rationale**: Generative AI text detectors suffer high false positive rates on technical, legal, and structured evidence text.
- **Rule Enforcement**: System explicitly returns `AI CONTENT DETECTION UNAVAILABLE` and relies 100% on deterministic structural/linguistic indicators.

### Deterministic Text Analyzers
- **Type-Token Ratio (TTR)**: Vocabulary richness metric ($TTR = \frac{\text{Unique Words}}{\text{Total Words}}$).
- **Duplicate Paragraph Block Detector**: Identifies repeated phrases, copy-paste sections, and structural anomalies.
- **Character / Word / Sentence / Paragraph Metrics**: Basic document dimensions.

---

## 3. Selection & Pipeline Strategy
- **PRIMARY TEXT ENGINE**: Deterministic Linguistic & Vocabulary Richness Analyzer (TTR)
- **FALLBACK TEXT ENGINE**: Duplicate Section & Sentence Structure Anomaly Detector
- **AI MODEL**: `NO VALIDATED MODEL` (`AI CONTENT DETECTION UNAVAILABLE`)

### Text Forensic Pipeline:
```text
TEXT → Word/Sentence Metrics → TTR Richness → Duplicate Paragraph Check → Structural Shifts → Risk Engine
```
