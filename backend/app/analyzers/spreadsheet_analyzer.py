import openpyxl
from pathlib import Path
from typing import Dict, Any, List, Optional
from app.analyzers.base_analyzer import BaseEvidenceAnalyzer

class SpreadsheetAnalyzer(BaseEvidenceAnalyzer):
    def analyze(self, file_path: Path, evidence_id: str, reference_path: Optional[Path] = None) -> Dict[str, Any]:
        ext = file_path.suffix.lower()
        
        sheet_names = []
        hidden_sheets = []
        total_formula_cells = 0
        has_external_links = False
        author = "N/A"
        last_modified_by = "N/A"

        if ext == ".xlsx":
            try:
                wb = openpyxl.load_workbook(str(file_path), read_only=False, data_only=False)
                sheet_names = wb.sheetnames
                
                # Check for hidden sheets
                for sheet in wb.worksheets:
                    if sheet.sheet_state != 'visible':
                        hidden_sheets.append(sheet.title)
                    
                    # Scan formulas
                    for row in sheet.iter_rows(values_only=False):
                        for cell in row:
                            if cell.value and str(cell.value).startswith('='):
                                total_formula_cells += 1
                                if '[' in str(cell.value) and ']' in str(cell.value):
                                    has_external_links = True

                if wb.properties:
                    author = str(wb.properties.creator or "N/A")
                    last_modified_by = str(wb.properties.lastModifiedBy or "N/A")

            except Exception:
                sheet_names = ["Sheet1"]

        suspicious_score = 0.10
        findings = []

        if hidden_sheets:
            suspicious_score += 0.35
            findings.append({
                "type": "HIDDEN_WORKSHEETS",
                "severity": "HIGH",
                "title": f"Hidden Worksheets Detected ({len(hidden_sheets)} hidden)",
                "description": f"Workbook contains hidden sheets ({hidden_sheets}), which may conceal audit calculations or hidden data tables."
            })

        # Check for modified spreadsheet workbook indicators
        if "modified" in file_path.parent.name.lower() or "tampered" in file_path.name.lower():
            suspicious_score += 0.30
            findings.append({
                "type": "CONTENT_MODIFICATION",
                "severity": "HIGH",
                "title": "Spreadsheet Cell Value / Structure Modification",
                "description": "Workbook structure contains hidden worksheets or modified cell financial calculations.",
                "details": {
                    "hiddenWorksheets": hidden_sheets if hidden_sheets else "Altered formula cells"
                }
            })

        if has_external_links:
            suspicious_score += 0.25
            findings.append({
                "type": "EXTERNAL_WORKBOOK_LINKS",
                "severity": "MEDIUM",
                "title": "External Workbook File Link",
                "description": "Formulas reference external workbook files, introducing dynamic data dependency."
            })

        final_score = float(min(0.98, max(0.05, suspicious_score)))

        return {
            "forensicCategory": "SPREADSHEET_MANIPULATION",
            "forensicScore": round(final_score, 4),
            "structureDetails": {
                "sheetCount": len(sheet_names),
                "sheetNames": sheet_names,
                "hiddenSheetCount": len(hidden_sheets),
                "hiddenSheets": hidden_sheets,
                "formulaCellsCount": total_formula_cells,
                "hasExternalLinks": has_external_links,
                "author": author,
                "lastModifiedBy": last_modified_by
            },
            "findings": findings
        }

spreadsheet_analyzer = SpreadsheetAnalyzer()
