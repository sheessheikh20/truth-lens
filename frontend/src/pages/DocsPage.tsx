import React from 'react';
import { BookOpen, ShieldCheck, Cpu, Database, FileText, Code2, AlertTriangle } from 'lucide-react';

export const DocsPage: React.FC = () => {
  return (
    <div className="p-6 max-w-5xl mx-auto space-y-6">
      <div className="glass-panel p-6 rounded-2xl border border-slate-800">
        <h2 className="text-xl font-bold text-white font-mono tracking-wide">SYSTEM ARCHITECTURE & METHODOLOGY</h2>
        <p className="text-xs text-slate-400 mt-1">EVIDENCE-X | Smart India Hackathon PS-27: Deepfake Detection for Digital Evidence Verification</p>
      </div>

      <div className="glass-panel p-6 rounded-2xl border border-slate-800 space-y-6 text-xs text-slate-300 leading-relaxed">
        {/* Section 1: Dual-Layer Engine */}
        <div className="space-y-3">
          <div className="flex items-center space-x-2 text-sm font-bold text-cyan-400 font-mono">
            <Cpu className="w-5 h-5 text-cyan-400" />
            <span>1. 2-Layer AI & Forensic Signal Detection Engine</span>
          </div>
          <p>
            EVIDENCE-X combines high-level Neural Network deepfake feature classification with low-level digital image, video, and audio forensic physics signals:
          </p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-2">
              <span className="font-bold text-white font-mono uppercase block text-[11px] text-cyan-400">Layer 1: PyTorch AI Engine</span>
              <p className="text-[11px] text-slate-400">
                Runs a PyTorch Convolutional Deepfake Classification Neural Network (ResNet/CNN architecture). Detects high-level facial synthesis artifacts, eye-blinking anomalies, and generative face swap boundaries.
              </p>
            </div>
            <div className="p-4 rounded-xl bg-slate-900 border border-slate-800 space-y-2">
              <span className="font-bold text-white font-mono uppercase block text-[11px] text-purple-400">Layer 2: Forensic Signal Engine</span>
              <p className="text-[11px] text-slate-400">
                Performs Error Level Analysis (ELA JPEG compression variance), 2D-FFT frequency spectrum noise analysis, face edge gradient boundary checks, video inter-frame temporal jitter, and Librosa audio spectral flux.
              </p>
            </div>
          </div>
        </div>

        {/* Section 2: Chain of Custody & Zero External DB */}
        <div className="space-y-3 pt-4 border-t border-slate-800">
          <div className="flex items-center space-x-2 text-sm font-bold text-cyan-400 font-mono">
            <Database className="w-5 h-5 text-cyan-400" />
            <span>2. Cryptographic Integrity & Local Filesystem Storage</span>
          </div>
          <p>
            The system operates <strong>without PostgreSQL or external database dependencies</strong>. All evidence records, audit timelines, and case dossiers are persisted atomically to local JSON files (<code className="text-cyan-400 font-mono">storage/results/</code>, <code className="text-cyan-400 font-mono">storage/audit/</code>).
          </p>
          <ul className="list-disc pl-5 space-y-1 text-slate-400">
            <li><strong>SHA-256 Digest Generation:</strong> Computed chunkwise immediately upon file ingestion.</li>
            <li><strong>Tamper Detection:</strong> Re-verifying evidence calculates current hash and triggers <code className="text-rose-400">COMPROMISED</code> alert if mismatched.</li>
            <li><strong>Immutable Audit Trail:</strong> Logs every action, timestamp, investigator ID, and hash verification event.</li>
          </ul>
        </div>

        {/* Section 3: Legal Disclaimer */}
        <div className="p-4 rounded-xl bg-slate-950 border border-amber-500/30 space-y-2">
          <div className="flex items-center space-x-2 text-amber-400 font-bold font-mono text-xs">
            <AlertTriangle className="w-4 h-4" />
            <span>FORENSIC VERDICT DISCLAIMER</span>
          </div>
          <p className="text-[11px] text-slate-400 italic leading-normal">
            "EVIDENCE-X provides AI-assisted forensic indicators and an investigative confidence assessment. AI-generated results should not be treated as conclusive proof of authenticity or manipulation and should be corroborated using established digital evidence forensic procedures and expert review."
          </p>
        </div>
      </div>
    </div>
  );
};
