# Spreadsheet Forensic Resource Evaluation Report

## 1. Overview & Objective
To evaluate spreadsheet structure parsers, formula link detectors, and hidden worksheet inspectors for Excel evidence (`.xls`, `.xlsx`).

---

## 2. Tools & Libraries Evaluation

### Tool 1: `openpyxl` & `zipfile` XML Parser
- **License**: MIT License
- **Capabilities**: Sheet enumeration, hidden sheet state detection (`sheet_state='hidden'`), formula cell counting, external workbook cell link targets, embedded drawing object inspection.
- **CPU Feasibility**: Fast, < 30 ms per spreadsheet.

---

## 3. Selection & Pipeline Strategy
- **PRIMARY SPREADSHEET ENGINE**: `openpyxl` Worksheet & Hidden Sheet Structural Inspector
- **FALLBACK SPREADSHEET ENGINE**: `zipfile` OpenXML Relationships & External Link Inspector

### Spreadsheet Forensic Pipeline:
```text
XLSX → Zip Container → workbook.xml Sheet State → sheet1.xml Formula Search → External Links → Risk Engine
```
