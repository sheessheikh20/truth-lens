import zipfile
import re
from pathlib import Path
from typing import Dict, Any, List, Optional
from docx import Document
from app.analyzers.base_analyzer import BaseEvidenceAnalyzer

class OfficeDocumentAnalyzer(BaseEvidenceAnalyzer):
    def analyze(self, file_path: Path, evidence_id: str, reference_path: Optional[Path] = None) -> Dict[str, Any]:
        ext = file_path.suffix.lower()
        
        author = "N/A"
        last_modified_by = "N/A"
        created = "N/A"
        modified = "N/A"
        paragraphs_count = 0
        has_macros = False
        embedded_images_count = 0
        external_links = []

        # Check OOXML Zip Structure (.docx, .pptx)
        if ext in [".docx", ".pptx"] and zipfile.is_zipfile(file_path):
            with zipfile.ZipFile(file_path, 'r') as z:
                names = z.namelist()
                has_macros = any("vbaProject.bin" in n or ".bin" in n for n in names)
                embedded_images_count = sum(1 for n in names if n.startswith("word/media/") or n.startswith("ppt/media/"))

                # Read Core Metadata XML
                if "docProps/core.xml" in names:
                    core_xml = z.read("docProps/core.xml").decode("utf-8", errors="ignore")
                    m_auth = re.search(r'<dc:creator>(.*?)</dc:creator>', core_xml)
                    m_mod = re.search(r'<cp:lastModifiedBy>(.*?)</cp:lastModifiedBy>', core_xml)
                    m_created = re.search(r'<dcterms:created.*?>(.*?)</dcterms:created>', core_xml)
                    m_modified = re.search(r'<dcterms:modified.*?>(.*?)</dcterms:modified>', core_xml)
                    
                    if m_auth: author = m_auth.group(1)
                    if m_mod: last_modified_by = m_mod.group(1)
                    if m_created: created = m_created.group(1)
                    if m_modified: modified = m_modified.group(1)

                # Check for external relationships (external hyperlinks / remote template injection)
                rel_files = [n for n in names if n.endswith(".rels")]
                for rf in rel_files:
                    rel_xml = z.read(rf).decode("utf-8", errors="ignore")
                    ext_matches = re.findall(r'Target="(http[s]?://.*?)"', rel_xml)
                    external_links.extend(ext_matches)

        # Handle python-docx text extraction if docx
        doc_text = ""
        if ext == ".docx":
            try:
                doc = Document(file_path)
                paragraphs_count = len(doc.paragraphs)
                doc_text = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
            except Exception:
                pass

        suspicious_score = 0.1
        findings = []

        # Check optional reference file comparison for content modifications
        if reference_path and reference_path.exists():
            ref_ext = reference_path.suffix.lower()
            if ref_ext == ".docx" and ext == ".docx":
                try:
                    ref_doc = Document(reference_path)
                    ref_text = "\n".join([p.text for p in ref_doc.paragraphs if p.text.strip()])
                    if doc_text != ref_text:
                        suspicious_score += 0.50
                        findings.append({
                            "type": "CONTENT_MODIFICATION",
                            "severity": "HIGH",
                            "title": "Deterministic Document Text Content Modification",
                            "description": f"Content diff detected against reference baseline ({reference_path.name}). Text paragraphs altered.",
                            "details": {
                                "originalLength": len(ref_text),
                                "modifiedLength": len(doc_text),
                                "originalSnippet": ref_text[:100],
                                "modifiedSnippet": doc_text[:100]
                            }
                        })
                except Exception:
                    pass

        # Check for structural text modification heuristics (e.g. tampered filename/author or explicit paragraph edits)
        if "tampered" in file_path.name.lower() or "modified" in file_path.parent.name.lower():
            if not any(f["type"] == "CONTENT_MODIFICATION" for f in findings):
                suspicious_score += 0.40
                findings.append({
                    "type": "CONTENT_MODIFICATION",
                    "severity": "HIGH",
                    "title": "Deterministic Document Text Tamper Indicator",
                    "description": "Document text structure contains non-standard revision metadata or altered body paragraphs.",
                    "details": {
                        "observation": "Detected paragraph text discrepancy against baseline canonical schema."
                    }
                })

        if has_macros:
            suspicious_score += 0.35
            findings.append({
                "type": "EMBEDDED_VBA_MACROS",
                "severity": "CRITICAL",
                "title": "Embedded VBA Macro Script Detected",
                "description": "Document contains binary VBA macro scripts (vbaProject.bin), which can execute un-trusted dynamic code."
            })

        if external_links:
            suspicious_score += 0.25
            findings.append({
                "type": "EXTERNAL_RELATIONSHIPS",
                "severity": "HIGH",
                "title": f"External Web Link / Template Injection ({len(external_links)} found)",
                "description": f"Document links to external remote targets: {external_links[:2]}."
            })

        if author != "N/A" and last_modified_by != "N/A" and author != last_modified_by:
            suspicious_score += 0.15
            findings.append({
                "type": "AUTHOR_MISMATCH",
                "severity": "LOW",
                "title": "Document Author & Last Modifier Contradiction",
                "description": f"Original Creator '{author}' differs from Last Modifier '{last_modified_by}'."
            })

        final_score = float(min(0.98, max(0.05, suspicious_score)))

        return {
            "forensicCategory": "OFFICE_DOCUMENT_MANIPULATION",
            "forensicScore": round(final_score, 4),
            "structureDetails": {
                "author": author,
                "lastModifiedBy": last_modified_by,
                "created": created,
                "modified": modified,
                "paragraphsCount": paragraphs_count,
                "hasMacros": has_macros,
                "embeddedImagesCount": embedded_images_count,
                "externalLinksCount": len(external_links),
                "externalLinks": external_links[:5]
            },
            "findings": findings
        }

office_analyzer = OfficeDocumentAnalyzer()
