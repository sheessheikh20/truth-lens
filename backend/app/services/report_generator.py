import os
from pathlib import Path
from typing import Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, HRFlowable
)
from app.config.settings import REPORTS_DIR, BASE_DIR

class ForensicReportGenerator:
    def generate_pdf(self, evidence_data: Dict[str, Any], audit_events: list, output_path: Path = None) -> Path:
        evidence_id = evidence_data["evidenceId"]
        pdf_path = output_path or (REPORTS_DIR / f"Forensic_Report_{evidence_id}.pdf")

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )

        styles = getSampleStyleSheet()
        
        c_accent = colors.HexColor("#06b6d4")
        c_text = colors.HexColor("#334155")

        title_style = ParagraphStyle(
            'ReportTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=18,
            textColor=c_accent,
            spaceAfter=3
        )
        subtitle_style = ParagraphStyle(
            'ReportSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.HexColor("#64748b"),
            spaceAfter=8
        )
        h2_style = ParagraphStyle(
            'SectionHeader',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=11,
            textColor=colors.HexColor("#0f172a"),
            spaceBefore=8,
            spaceAfter=3
        )
        body_style = ParagraphStyle(
            'ReportBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=8,
            textColor=c_text,
            leading=10.5
        )

        elements = []

        # 1. Header
        elements.append(Paragraph("TruthLens | Digital Evidence Forensic Report", title_style))
        elements.append(Paragraph("Smart India Hackathon (PS-27: Digital Evidence Verification Platform)", subtitle_style))
        elements.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceBefore=0, spaceAfter=8))

        # 2. Key Evidence Details Table
        verdict = evidence_data.get("verdict") or evidence_data.get("analysis", {}).get("verdict", "INCONCLUSIVE")
        risk_level = evidence_data.get("forensicRiskLevel") or evidence_data.get("analysis", {}).get("riskLevel", "NOT_ANALYZED")
        risk_score = evidence_data.get("forensicRiskScore") or evidence_data.get("analysis", {}).get("riskScore", 0)
        ai_score = evidence_data.get("aiScore") or evidence_data.get("analysis", {}).get("aiScore")
        
        deepfake_prob = round(ai_score * 100, 1) if ai_score is not None else (round(risk_score, 1) if risk_score is not None else 0.0)
        originality_prob = round(100.0 - deepfake_prob, 1)
        file_type = evidence_data.get("fileType", "IMAGE")
        
        verdict_color = "#ef4444" if risk_level == "HIGH RISK" else ("#10b981" if risk_level == "LOW RISK" else "#f59e0b")

        info_data = [
            [Paragraph("<b>Evidence ID:</b>", body_style), Paragraph(evidence_id, body_style),
             Paragraph("<b>Forensic Risk Assessment:</b>", body_style), Paragraph(f"<font color='{verdict_color}'><b>{risk_level} ({f'{risk_score}/100' if risk_score is not None else 'PENDING'})</b></font>", body_style)],
            [Paragraph("<b>File Name:</b>", body_style), Paragraph(evidence_data["fileName"], body_style),
             Paragraph("<b>Verdict:</b>", body_style), Paragraph(f"<b>{verdict.replace('_', ' ')}</b>", body_style)],
            [Paragraph("<b>Deepfake Probability:</b>", body_style), Paragraph(f"<font color='#ef4444'><b>{deepfake_prob}%</b></font>", body_style),
             Paragraph("<b>Originality Confidence:</b>", body_style), Paragraph(f"<font color='#10b981'><b>{originality_prob}%</b></font>", body_style)],
            [Paragraph("<b>Category / Size:</b>", body_style), Paragraph(f"{file_type} ({round(evidence_data['fileSize']/1024/1024, 2)} MB)", body_style),
             Paragraph("<b>Integrity Status:</b>", body_style), Paragraph(f"<b>{evidence_data.get('integrityStatus', 'VERIFIED')}</b>", body_style)],
            [Paragraph("<b>Provenance Status:</b>", body_style), Paragraph(evidence_data.get("provenanceStatus", "PROVENANCE NOT VERIFIED"), body_style),
             Paragraph("<b>Ingestion Date:</b>", body_style), Paragraph(evidence_data["uploadedAt"][:19].replace("T", " "), body_style)]
        ]

        t_info = Table(info_data, colWidths=[110, 160, 120, 150])
        t_info.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f8fafc")),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
            ('PADDING', (0,0), (-1,-1), 4),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        elements.append(t_info)
        elements.append(Spacer(1, 6))

        # 3. Cryptographic SHA-256 Digest
        elements.append(Paragraph("Cryptographic Chain of Custody (SHA-256)", h2_style))
        hash_text = f"<b>SHA-256 Hash Digest:</b> <font face='Courier' size='7.5'>{evidence_data['sha256']}</font>"
        elements.append(Paragraph(hash_text, body_style))
        elements.append(Spacer(1, 6))

        # 3b. Content Provenance & C2PA Verification
        elements.append(Paragraph("Content Provenance & C2PA Verification", h2_style))
        prov_status = evidence_data.get("provenanceStatus", "NO_C2PA_MANIFEST")
        c2pa_info = evidence_data.get("c2paDetails") or evidence_data.get("metadata", {}).get("c2paDetails", {})
        
        prov_rows = [
            [Paragraph("<b>C2PA Manifest:</b>", body_style), Paragraph("PRESENT" if c2pa_info.get("manifest_present") else "NOT PRESENT", body_style),
             Paragraph("<b>Signature Validation:</b>", body_style), Paragraph(str(c2pa_info.get("signature_valid", "UNVERIFIED")), body_style)],
            [Paragraph("<b>Content Binding:</b>", body_style), Paragraph(str(c2pa_info.get("content_binding_valid", "UNVERIFIED")), body_style),
             Paragraph("<b>Issuer / Signer:</b>", body_style), Paragraph(str(c2pa_info.get("signer") or c2pa_info.get("issuer") or "None"), body_style)],
            [Paragraph("<b>Claim Generator:</b>", body_style), Paragraph(str(c2pa_info.get("claim_generator") or "None"), body_style),
             Paragraph("<b>Created Timestamp:</b>", body_style), Paragraph(str(c2pa_info.get("created") or "N/A"), body_style)]
        ]
        t_prov = Table(prov_rows, colWidths=[110, 160, 120, 150])
        t_prov.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f1f5f9")),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
            ('PADDING', (0,0), (-1,-1), 3.5),
        ]))
        elements.append(t_prov)
        elements.append(Spacer(1, 6))

        # 4. Multi-Modal Structural Details
        details = evidence_data.get("details", {}).get("structureDetails", {})
        if details:
            elements.append(Paragraph(f"{file_type} Structure & Forensic Analysis", h2_style))
            prop_rows = [[Paragraph("<b>Property Name</b>", body_style), Paragraph("<b>Extracted Value</b>", body_style)]]
            for k, v in list(details.items())[:5]:
                prop_rows.append([Paragraph(str(k), body_style), Paragraph(str(v), body_style)])
            t_prop = Table(prop_rows, colWidths=[180, 360])
            t_prop.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
                ('PADDING', (0,0), (-1,-1), 3),
            ]))
            elements.append(t_prop)
            elements.append(Spacer(1, 6))

        # 5. Forensic Anomaly Findings Table
        elements.append(Paragraph("Explainable Forensic Anomaly Findings", h2_style))
        findings = evidence_data.get("findings", [])
        if findings:
            finding_rows = [[Paragraph("<b>Signal Type</b>", body_style), Paragraph("<b>Severity</b>", body_style), Paragraph("<b>Forensic Finding Description</b>", body_style)]]
            for f in findings:
                sev_c = "#ef4444" if f.get("severity") in ["HIGH", "CRITICAL"] else "#f59e0b"
                finding_rows.append([
                    Paragraph(f.get("type", "ANOMALY"), body_style),
                    Paragraph(f"<font color='{sev_c}'><b>{f.get('severity', 'MEDIUM')}</b></font>", body_style),
                    Paragraph(f"<b>{f.get('title', '')}</b>: {f.get('description', '')}", body_style)
                ])
            t_find = Table(finding_rows, colWidths=[120, 70, 350])
            t_find.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e2e8f0")),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
                ('PADDING', (0,0), (-1,-1), 3.5),
            ]))
            elements.append(t_find)
        else:
            elements.append(Paragraph("No significant digital manipulation anomalies detected by active forensic signals.", body_style))

        elements.append(Spacer(1, 6))

        # 6. Visual Evidence Artifact / Media Thumbnail
        target_img = evidence_data.get("thumbnailPath") or evidence_data.get("heatmapPath") or evidence_data.get("spectrogramPath") or evidence_data.get("filePath")
        if target_img:
            abs_img_path = BASE_DIR / target_img.lstrip("/")
            if abs_img_path.exists() and abs_img_path.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp", ".bmp"]:
                try:
                    elements.append(Paragraph("Visual Evidence Artifact & Media Thumbnail", h2_style))
                    t_img = Table([[RLImage(str(abs_img_path), width=280, height=140)]], colWidths=[540])
                    t_img.setStyle(TableStyle([('ALIGN', (0,0), (-1,-1), 'CENTER')]))
                    elements.append(t_img)
                    elements.append(Spacer(1, 6))
                except Exception:
                    pass

        # 7. Investigator Recommendations
        recs = evidence_data.get("recommendations", [])
        if recs:
            elements.append(Paragraph("Investigator Actionable Recommendations", h2_style))
            rec_text = "<br/>".join([f"• {r}" for r in recs])
            elements.append(Paragraph(rec_text, body_style))
            elements.append(Spacer(1, 6))

        # 8. Audit Log
        elements.append(Paragraph("Chain of Custody Audit Log", h2_style))
        if audit_events:
            audit_rows = [[Paragraph("<b>Timestamp</b>", body_style), Paragraph("<b>Action</b>", body_style), Paragraph("<b>Actor</b>", body_style)]]
            for ev in audit_events[-4:]:
                audit_rows.append([
                    Paragraph(ev["timestamp"][:19].replace("T", " "), body_style),
                    Paragraph(ev["action"], body_style),
                    Paragraph(ev.get("user") or ev.get("actor") or "Investigator", body_style)
                ])
            t_aud = Table(audit_rows, colWidths=[120, 250, 170])
            t_aud.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
                ('PADDING', (0,0), (-1,-1), 3),
            ]))
            elements.append(t_aud)

        elements.append(Spacer(1, 8))

        # 9. Mandatory Disclaimer Box
        elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#cbd5e1"), spaceBefore=2, spaceAfter=4))
        disclaimer_text = (
            "<b>FORENSIC DISCLAIMER:</b> EVIDENCE-X provides AI-assisted multi-modal forensic indicators and an investigative confidence assessment. "
            "AI-generated results should not be treated as conclusive proof of authenticity or manipulation and should be corroborated "
            "using established digital evidence forensic procedures and expert review."
        )
        elements.append(Paragraph(disclaimer_text, ParagraphStyle('Disc', parent=body_style, fontSize=6.5, textColor=colors.HexColor("#475569"), leading=8.5)))

        doc.build(elements)
        return pdf_path

    generate_pdf_report = generate_pdf

report_generator = ForensicReportGenerator()
