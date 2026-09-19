# SIH Demonstration Script: EVIDENCE-X

## 1. Introduction (30 Seconds)
> "Respected Judges, we present **EVIDENCE-X** — an AI-Powered Deepfake Detection and Digital Evidence Forensic Verification Platform built for Smart India Hackathon PS-27 (KAVACH 2023)."

## 2. Ingestion & Preservation (1 Minute)
1. Navigate to **Evidence Ingestion**.
2. Drag and drop a sample image (`sample_data/manipulated_image/sample_deepfake_face.jpg`).
3. Point out:
   - Automated SHA-256 calculation (`EVX-2026-XXXX`).
   - Immutable audit trail entry created.

## 3. 2-Layer AI & Forensic Analysis (2 Minutes)
1. Click **Start Forensic Ingestion & 2-Layer Analysis**.
2. Open the **Forensic Workspace**:
   - Highlight the **Verdict Badge** (`LIKELY MANIPULATED`) and **Confidence Gauge**.
   - Show the **Dual-Layer Breakdown**: PyTorch AI Model Score + Forensic Signals Score (ELA & 2D-FFT).
   - Toggle **Heatmap Overlay View**: Show red/yellow heat intensity over face manipulation boundaries.
   - Show **Metadata EXIF Flags**.

## 4. Chain of Custody & PDF Report Download (1.5 Minutes)
1. Demonstrate **Re-verify Hash**: Confirm integrity status `✓ SHA-256 VERIFIED`.
2. Click **Download PDF Report**: Open the generated ReportLab PDF document showing case header, SHA-256 hash, visual heatmaps, timeline audit events, and legal disclaimer.

## 5. Q&A Antidote for Judges
- *Judge Question*: "How do you handle deepfakes without relying purely on black-box AI?"
- *Answer*: "We use a **2-Layer Hybrid Architecture**: Layer 1 is a PyTorch Neural Network classifier for face artifacts, while Layer 2 uses physics-based forensics (Error Level Analysis ELA, 2D-FFT frequency spectrum noise, and Librosa audio spectral flux)."
