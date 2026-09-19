from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = Path('TruthLens_PPT_Reference_Report.docx')

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def margins(cell, top=90, start=110, bottom=90, end=110):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); mar = tcPr.first_child_found_in('w:tcMar')
    if mar is None: mar = OxmlElement('w:tcMar'); tcPr.append(mar)
    for side, value in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node = mar.find(qn(f'w:{side}'))
        if node is None: node=OxmlElement(f'w:{side}'); mar.append(node)
        node.set(qn('w:w'),str(value)); node.set(qn('w:type'),'dxa')

def set_cell_text(cell, text, bold=False, color='0F172A', size=9):
    cell.text=''; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); r=p.add_run(str(text)); r.bold=bold; r.font.size=Pt(size); r.font.color.rgb=RGBColor.from_string(color); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; margins(cell)

def table(doc, headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; shade(c,'123B70'); set_cell_text(c,h,True,'FFFFFF',8.5)
        if widths: c.width=Inches(widths[i])
    for n,row in enumerate(rows):
        cells=t.add_row().cells
        for i,val in enumerate(row):
            shade(cells[i], 'F1F7FC' if n%2==0 else 'FFFFFF'); set_cell_text(cells[i],val,False,'334155',8.2)
            if widths: cells[i].width=Inches(widths[i])
    doc.add_paragraph().paragraph_format.space_after=Pt(4)
    return t

def heading(doc, text, level=1):
    p=doc.add_paragraph(style=f'Heading {level}'); p.paragraph_format.space_before=Pt(12 if level==1 else 7); p.paragraph_format.space_after=Pt(5); r=p.add_run(text); r.font.color.rgb=RGBColor(0,0,0); return p

def para(doc, text, bold_lead=None):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(5); p.paragraph_format.line_spacing=1.12
    if bold_lead and text.startswith(bold_lead):
        r=p.add_run(bold_lead); r.bold=True; p.add_run(text[len(bold_lead):])
    else:p.add_run(text)
    for r in p.runs: r.font.size=Pt(9.5)
    return p

def bullets(doc, items):
    for item in items:
        p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(2); r=p.add_run(item); r.font.size=Pt(9.3)

doc=Document(); sec=doc.sections[0]; sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.6); sec.left_margin=Inches(.68); sec.right_margin=Inches(.68)
styles=doc.styles; styles['Normal'].font.name='Aptos'; styles['Normal'].font.size=Pt(9.5); styles['Title'].font.name='Aptos Display'; styles['Title'].font.size=Pt(27); styles['Title'].font.bold=True; styles['Title'].font.color.rgb=RGBColor(0,0,0)
for s in ['Heading 1','Heading 2']: styles[s].font.name='Aptos Display'; styles[s].font.color.rgb=RGBColor(0,0,0)

p=doc.add_paragraph(style='Title'); p.add_run('TruthLens Presentation Reference Report')
p=doc.add_paragraph('Technical architecture, verification methodology, implementation inventory, and slide brief'); p.runs[0].font.size=Pt(13); p.runs[0].font.color.rgb=RGBColor(37,99,235)
para(doc,'Purpose: This document is the factual source for a hackathon presentation. It describes what TruthLens does, the stack it uses, the media-analysis pipeline, the five verification checks, and the limits that should be stated honestly.')
heading(doc,'1. Project definition')
para(doc,'TruthLens is a media-authenticity screening platform for images, videos, and audio. A user submits a file to determine whether available technical signals suggest manipulation, deepfake generation, or file tampering. The platform produces an explainable risk assessment rather than a final legal conclusion.')
table(doc,['Question','TruthLens response'],[
['What does it detect?','Manipulation-associated visual, temporal, spectral, metadata, integrity, and provenance signals.'],
['Who uses it?','Investigators, journalists, fact-checkers, institutions, and digital-forensics reviewers.'],
['What is the result?','LIKELY AUTHENTIC, REVIEW REQUIRED, LIKELY MANIPULATED, or INSUFFICIENT EVIDENCE, plus findings and next steps.'],
['What does it not claim?','It does not prove legal admissibility, creator identity, or authenticity from a single automated score.']],[1.7,4.9])
heading(doc,'2. User journey')
bullets(doc,['Open TruthLens and choose Check a media file.','Select an image, video, or audio file. The UI restricts the picker to media types.','The backend receives the stream, validates file signatures, stores the source, calculates SHA-256, and records the check.','The modality router executes applicable analyses and C2PA verification.','The confidence engine combines only available signals and returns a risk score, verdict, findings, and recommendations.','The user views the media preview, five-check scorecard, technical attributes, and PDF report.'])

heading(doc,'3. System architecture')
para(doc,'Frontend and backend are separated. The React client calls FastAPI REST endpoints at http://127.0.0.1:8000. The backend persists evidence metadata and audit information in local storage and SQLite, while uploaded media and generated reports are stored locally.')
table(doc,['Layer','Implementation','Responsibility'],[
['Frontend','React 19, TypeScript, Vite 8, Tailwind CSS v4','State-based navigation, file selection, progress UI, results, reports, scan history.'],
['API','FastAPI, Pydantic, Uvicorn, python-multipart','Upload, analysis trigger, evidence retrieval, integrity re-check, C2PA/provenance output, PDF report.'],
['Storage','SQLite plus local filesystem','Evidence records, audit events, uploaded files, thumbnails, heatmaps, waveforms, spectrograms, PDFs.'],
['Forensics','PyTorch, OpenCV, Pillow, NumPy, SciPy, Librosa','Model inference and deterministic image, video, and audio signal analysis.'],
['Reporting','ReportLab','Structured PDF forensic report generated from the stored result.']],[1.1,2.5,3.0])
heading(doc,'4. Technology inventory')
table(doc,['Area','Libraries and technologies','Use'],[
['Web interface','React 19, TypeScript, Vite, Tailwind CSS v4','Responsive UI, component composition, build tooling, light visual system.'],
['Media handling','Pillow, OpenCV, SoundFile, Librosa','Image decoding, face/visual inspection, audio decoding, waveforms and spectral features.'],
['ML runtime','PyTorch, Torchvision','Vision Transformer image inference; optional neural signals are excluded from weighting when unavailable.'],
['Provenance','c2pa-python 0.37.7, C2PA Rust bindings','Local manifest, signature, content-binding, assertion, signer, and ingredient validation.'],
['Documents','pypdf, python-docx, openpyxl','PDF, Office, and spreadsheet structural checks; not the primary user-facing media path.'],
['Security','SHA-256, magic-byte detection, filename sanitization','File identity, declared-type verification, and safer ingestion.']],[1.1,3.0,2.5])

heading(doc,'5. Five step verification scorecard')
para(doc,'The UI presents five named checks. Image-only checks are hidden for non-image media rather than being shown as a false pass. A missing local model or unavailable validator is marked unavailable, not converted into a positive result.')
table(doc,['Step','Method','What it contributes','Status meaning'],[
['1. C2PA provenance','Official c2pa-python Reader; manifest and validation status parsing.','Content Credentials, signer/issuer, claim generator, binding and signature state.','Valid signature, warning/flag from validation errors, or unavailable when runtime cannot validate.'],
['2. Error Level Analysis','JPEG recompression residual analysis.','Highlights inconsistent compression regions that can suggest re-saving or compositing.','A signal, not proof of editing.'],
['3. FFT frequency analysis','2D Fast Fourier Transform power-spectrum inspection.','Looks for statistically unusual frequency-domain artifacts.','A signal, not proof of synthetic origin.'],
['4. Neural pattern detector','Fine-tuned Vision Transformer B/16 image inference.','Manipulation-associated visual pattern score for images when the runtime/model is available.','Unavailable model produces no inferred score.'],
['5. EXIF and face metadata','EXIF/device metadata checks plus image face anomaly analysis.','Device, timestamp, GPS/software consistency and detected facial irregularities.','Flags inconsistent or suspicious metadata/face findings.']],[.68,1.7,2.45,1.75])
heading(doc,'6. Modality aware analysis')
table(doc,['Media','Active analysis path','Important output'],[
['Image','ViT inference, ELA, FFT, face analysis, EXIF, C2PA.','AI score when available, forensic score, findings, heatmap/thumbnail, metadata.'],
['Video','Frame sampling, face scanning, temporal/optical-flow-oriented analysis, metadata, C2PA.','Frame and temporal signals, findings, risk result.'],
['Audio','Librosa spectral analysis, waveform/spectrogram, optional Wav2Vec2 synthetic-speech signal.','Spectral/splicing signal, optional audio neural score, findings.']],[.85,3.4,2.3])
heading(doc,'7. Risk engine and verdict policy')
para(doc,'TruthLens normalizes the weighted score across signals that are actually available. This prevents a missing neural model from being silently treated as either authentic or manipulated. A failed SHA-256 integrity check independently elevates the result to HIGH RISK.')
table(doc,['Modality','Available weighted signals','Thresholds'],[
['Image','Neural detector 0.40; forensic physics 0.35; metadata 0.15; provenance 0.10.','Score >62: HIGH RISK / LIKELY MANIPULATED. Score <38: LOW RISK / LIKELY AUTHENTIC. Otherwise REVIEW REQUIRED / INCONCLUSIVE.'],
['Video','Frame signal 0.35; temporal forensics 0.35; metadata 0.30.','Same thresholds; only present signals are normalized.'],
['Audio','Synthetic-speech signal 0.35; spectral/splicing physics 0.70; metadata 0.30.','Same thresholds; only present signals are normalized.'],
['Integrity failure','SHA-256 mismatch penalty.','Always HIGH RISK / LIKELY MANIPULATED because the stored file no longer matches the ingest digest.']],[.9,2.8,2.85])

heading(doc,'8. C2PA implementation detail')
para(doc,'TruthLens uses the official c2pa-python package. The verifier determines MIME type from magic bytes, checks for C2PA/JUMBF header markers, and when the SDK is available loads a Reader to inspect the active manifest and validation status. It records manifest presence, signature validity, trust state, content binding, issuer/signer, claim generator, creation time, assertions, ingredients, warnings, and validation errors.')
bullets(doc,['C2PA and SHA-256 answer different questions: C2PA assesses provenance before submission; SHA-256 confirms that the submitted file has not changed since TruthLens ingested it.','No C2PA manifest is common and does not itself mean a file is fake.','A valid C2PA signature also does not prove the depicted content is true; it validates the content-credential record and binding.'])
heading(doc,'9. Security and integrity controls')
bullets(doc,['Streaming file-size enforcement with a 500 MB limit.','Magic-byte type detection prevents relying only on filename extensions.','SHA-256 digest is calculated for every uploaded item and can be re-verified later.','Filename sanitization and local storage segregation reduce unsafe upload handling.','CORS is configured for local development; production should replace the permissive policy with an allow-list and authenticated access.'])

heading(doc,'10. Demonstration script')
table(doc,['Time','Presenter action','What to say'],[
['0:00-0:20','Open landing page.','TruthLens answers a focused question: is this media authentic, manipulated, deepfaked, or tampered with?'],
['0:20-0:45','Select an image/video/audio file.','The file type is checked from its bytes, not only its extension. TruthLens generates a SHA-256 identity for the submitted file.'],
['0:45-1:15','Show analysis progress.','The backend runs the applicable media signals and validates Content Credentials when present.'],
['1:15-2:00','Open result page and five-step scorecard.','Each card corresponds to a separate technical check. We never convert an unavailable model into a positive result.'],
['2:00-2:25','Show risk score and recommendations.','The final verdict combines available signals. It is an explainable screening assessment, not a replacement for expert examination.'],
['2:25-2:45','Show C2PA and SHA-256 attributes/PDF.','C2PA validates provenance records; SHA-256 protects the submitted file’s chain of integrity.']],[.7,2.2,3.65])
heading(doc,'11. PPT generation prompt')
para(doc,'Copy the following prompt into a presentation generator. Replace bracketed team details before use.')
prompt='''Create a premium 12-slide presentation for TruthLens, a Smart India Hackathon PS-27 media authenticity platform. Audience: hackathon judges. Use a light editorial visual system: ice-white background, subtle blue grid, cyan and cobalt optical glow, large clean typography, translucent white cards, and an abstract luminous iris/lens motif. Do not use dark mode, generic AI buzzwords, stock robots, or invented claims. Project purpose: users upload an image, video, or audio to screen for manipulation, deepfake indicators, and file tampering.\n\nSlides: 1) Title: TruthLens - See What Is Real; team and PS-27. 2) Problem: synthetic media, edited media, and tampered files erode trust. 3) Solution: upload media, verify file identity, run modality-aware checks, receive an explainable result. 4) User workflow. 5) Architecture: React 19/TypeScript/Vite/Tailwind v4 frontend, FastAPI/Python backend, SQLite/local storage, REST API. 6) Image/video/audio analysis technologies: PyTorch/Torchvision ViT B/16, OpenCV, Pillow, NumPy, SciPy, Librosa, optional Wav2Vec2 for audio. 7) Five-step scorecard: C2PA, ELA, FFT, neural pattern detector, EXIF/face metadata. Explain each precisely. 8) Risk engine: modality-aware weighting, normalize only available signals; >62 high risk, <38 low risk, otherwise review required; integrity mismatch is high risk. 9) C2PA vs SHA-256: provenance validation versus submitted-file integrity. 10) Security and implementation: magic-byte detection, SHA-256, streaming 500 MB limit, sanitizer, PDF reports. 11) Live demonstration story. 12) Limitations and responsible use: screening signal, not legal proof; missing models shown as unavailable; C2PA absence is not proof of manipulation. Include speaker notes with the supplied explanation and only claim functionality listed above.'''
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(4); r=p.add_run(prompt); r.font.name='Consolas'; r.font.size=Pt(8.2); r.font.color.rgb=RGBColor(30,64,120)
heading(doc,'12. Presentation accuracy checklist')
bullets(doc,['Say “manipulation-associated signal” rather than “proof of deepfake.”','Do not claim all models run in every environment; an unavailable model remains unavailable in the result.','Do not say C2PA proves truth or that missing C2PA proves manipulation.','Do not expose private datasets, keys, local storage paths, or credentials in slides.','Use measured project outcomes only when you can cite the test set, sample size, date, and evaluation protocol.'])

doc.save(OUT)
print(OUT.resolve())
