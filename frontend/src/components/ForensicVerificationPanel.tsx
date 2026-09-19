import React from 'react';
import { ForensicFinding } from '../types/evidence';

interface VerificationStep {
  id: string;
  name: string;
  techLabel: string;
  icon: string;
  description: string;
  matchTypes: string[];
}

const VERIFICATION_STEPS: VerificationStep[] = [
  {
    id: 'provenance',
    name: 'C2PA Provenance',
    techLabel: 'Content Credentials & Manifest Binding',
    icon: 'verified_user',
    description: 'Checks cryptographic capture provenance. Validates if the file carries a signed C2PA manifest from the recording device.',
    matchTypes: ['PROVENANCE_UNVERIFIED', 'C2PA', 'PROVENANCE'],
  },
  {
    id: 'ela',
    name: 'Error Level Analysis',
    techLabel: 'ELA Physics — Compression Residual Map',
    icon: 'layers',
    description: 'Detects digital editing by measuring pixel resampling discrepancies. High ELA variance signals re-saved or composited image regions.',
    matchTypes: ['ERROR_LEVEL_ANALYSIS', 'ELA'],
  },
  {
    id: 'fft',
    name: 'FFT Frequency Analysis',
    techLabel: '2D-FFT Power Spectrum Anomaly Detection',
    icon: 'equalizer',
    description: 'Examines the frequency domain for high-frequency suppression and other statistically unusual synthesis artifacts.',
    matchTypes: ['FREQUENCY_ANALYSIS', 'FFT'],
  },
  {
    id: 'ai_neural',
    name: 'Vision Transformer Deepfake Check',
    techLabel: 'ViT Base 224 (B/16) — learned visual manipulation patterns',
    icon: 'psychology',
    description: 'Runs a fine-tuned Vision Transformer model to classify manipulation probability using learned deepfake patterns across 5M+ training samples.',
    matchTypes: ['AI_NEURAL_PREDICTION', 'AI_NEURAL', 'AI_DEEPFAKE'],
  },
  {
    id: 'metadata',
    name: 'EXIF Metadata Forensics',
    techLabel: 'Device Fingerprint & Timestamp Chain Verification',
    icon: 'manage_search',
    description: 'Inspects camera EXIF metadata for device signature consistency, timestamp integrity, GPS plausibility, and software editing traces.',
    matchTypes: ['METADATA_ANOMALY', 'FACE_ANOMALY', 'METADATA', 'EXIF'],
  },
];

type VerificationStatus = 'PASS' | 'FLAG' | 'WARN' | 'PENDING' | 'UNAVAILABLE';

interface StepResult {
  status: VerificationStatus;
  finding?: ForensicFinding;
  score?: number;
}

function resolveStepResult(
  step: VerificationStep,
  findings: ForensicFinding[],
  fileType?: string,
  provenanceStatus?: string,
  aiScore?: number | null,
): StepResult {
  if (step.id === 'ai_neural' && (aiScore === null || aiScore === undefined)) {
    return { status: 'UNAVAILABLE' };
  }
  if (step.id === 'provenance' && provenanceStatus === 'VALIDATION_UNAVAILABLE') {
    return { status: 'UNAVAILABLE' };
  }

  const match = findings.find((f) =>
    step.matchTypes.some((t) => (f.type || '').toUpperCase().includes(t))
  );

  if (!match) {
    return { status: 'PASS' };
  }

  if (match.type === 'C2PA_SIGNATURE_VALIDATED') {
    return { status: 'PASS', finding: match };
  }

  if (match.severity === 'CRITICAL' || match.severity === 'HIGH') {
    return { status: 'FLAG', finding: match };
  }
  return { status: 'WARN', finding: match };
}

const STATUS_CONFIG = {
  PASS: {
    label: 'PASSED',
    bg: 'bg-emerald-50/80 border-emerald-200',
    badge: 'bg-emerald-100 text-emerald-800 border-emerald-300',
    iconBg: 'bg-emerald-100 text-emerald-700',
    barColor: 'bg-emerald-400',
    headerText: 'text-emerald-700',
    icon: 'check_circle',
    dot: 'bg-emerald-500',
  },
  FLAG: {
    label: 'FLAGGED',
    bg: 'bg-rose-50/70 border-rose-200',
    badge: 'bg-rose-100 text-rose-800 border-rose-300',
    iconBg: 'bg-rose-100 text-rose-700',
    barColor: 'bg-rose-500',
    headerText: 'text-rose-700',
    icon: 'flag',
    dot: 'bg-rose-500',
  },
  WARN: {
    label: 'WARNING',
    bg: 'bg-amber-50/70 border-amber-200',
    badge: 'bg-amber-100 text-amber-800 border-amber-300',
    iconBg: 'bg-amber-100 text-amber-700',
    barColor: 'bg-amber-400',
    headerText: 'text-amber-700',
    icon: 'warning',
    dot: 'bg-amber-500',
  },
  PENDING: {
    label: 'PENDING',
    bg: 'bg-slate-100/50 border-slate-200',
    badge: 'bg-slate-100 text-slate-600 border-slate-300',
    iconBg: 'bg-slate-100 text-slate-500',
    barColor: 'bg-slate-300',
    headerText: 'text-slate-500',
    icon: 'hourglass_empty',
    dot: 'bg-slate-400',
  },
  UNAVAILABLE: {
    label: 'UNAVAILABLE',
    bg: 'bg-slate-100/70 border-slate-300',
    badge: 'bg-slate-100 text-slate-600 border-slate-300',
    iconBg: 'bg-slate-200 text-slate-600',
    barColor: 'bg-slate-400',
    headerText: 'text-slate-600',
    icon: 'cloud_off',
    dot: 'bg-slate-500',
  },
};

interface ForensicVerificationPanelProps {
  findings?: ForensicFinding[];
  analysisStatus?: string;
  aiScore?: number | null;
  forensicScore?: number | null;
  fileType?: string;
  provenanceStatus?: string;
}

export const ForensicVerificationPanel: React.FC<ForensicVerificationPanelProps> = ({
  findings = [],
  analysisStatus,
  aiScore,
  forensicScore,
  fileType,
  provenanceStatus,
}) => {
  const isPending = !analysisStatus || analysisStatus === 'PENDING';
  const visibleSteps = VERIFICATION_STEPS.filter(
    (step) => fileType === 'IMAGE' || !['ela', 'fft', 'ai_neural'].includes(step.id),
  );

  const passCount = visibleSteps.filter((step) => {
    const r = resolveStepResult(step, findings, fileType, provenanceStatus, aiScore);
    return r.status === 'PASS';
  }).length;

  const flagCount = visibleSteps.filter((step) => {
    const r = resolveStepResult(step, findings, fileType, provenanceStatus, aiScore);
    return r.status === 'FLAG';
  }).length;

  const warnCount = visibleSteps.filter((step) => {
    const r = resolveStepResult(step, findings, fileType, provenanceStatus, aiScore);
    return r.status === 'WARN';
  }).length;

  return (
    <div className="neu-card p-6 space-y-5 font-sans">
      {/* Section Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200/80 pb-4">
        <div className="flex items-center gap-2.5">
          <span className="material-symbols-outlined text-[#2563EB] text-xl">fact_check</span>
          <div>
            <h3 className="font-extrabold text-sm text-[#0F172A]">5-Point Forensic Verification Scorecard</h3>
            <p className="text-xs text-[#475569] font-medium">Each verification step is individually scored and highlighted below</p>
          </div>
        </div>

        {/* Summary Counters */}
        <div className="flex items-center gap-2 shrink-0">
          <span className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-extrabold text-emerald-700">
            <span className="material-symbols-outlined text-sm">check_circle</span>
            {passCount} PASS
          </span>
          {warnCount > 0 && (
            <span className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-amber-50 border border-amber-200 text-xs font-extrabold text-amber-700">
              <span className="material-symbols-outlined text-sm">warning</span>
              {warnCount} WARN
            </span>
          )}
          {flagCount > 0 && (
            <span className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-rose-50 border border-rose-200 text-xs font-extrabold text-rose-700">
              <span className="material-symbols-outlined text-sm">flag</span>
              {flagCount} FLAG
            </span>
          )}
        </div>
      </div>

      {/* 5 Verification Step Cards */}
      <div className={`grid grid-cols-1 gap-3 ${visibleSteps.length === 5 ? 'md:grid-cols-5' : 'md:grid-cols-2'}`}>
        {visibleSteps.map((step, idx) => {
          const result = isPending
            ? { status: 'PENDING' as VerificationStatus }
            : resolveStepResult(step, findings, fileType, provenanceStatus, aiScore);

          const cfg = STATUS_CONFIG[result.status];

          return (
            <div
              key={step.id}
              className={`relative rounded-2xl border p-4 space-y-3 transition-all ${cfg.bg}`}
            >
              {/* Step Number & Status Badge */}
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-extrabold font-mono-data text-[#64748B]">STEP 0{idx + 1}</span>
                <span className={`flex items-center gap-1 px-2 py-0.5 rounded-xl border text-[10px] font-extrabold ${cfg.badge}`}>
                  <span className={`w-1.5 h-1.5 rounded-full ${cfg.dot}`}></span>
                  {cfg.label}
                </span>
              </div>

              {/* Icon */}
              <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${cfg.iconBg}`}>
                <span className="material-symbols-outlined text-xl">{step.icon}</span>
              </div>

              {/* Name & Tech Label */}
              <div>
                <div className={`text-xs font-extrabold leading-tight ${cfg.headerText}`}>{step.name}</div>
                <div className="text-[10px] text-[#64748B] font-medium mt-0.5 leading-snug">{step.techLabel}</div>
              </div>

              {/* Result Detail or Description */}
              <div className="text-[10px] text-[#475569] leading-relaxed border-t border-slate-200/60 pt-2">
                {result.status === 'PENDING' ? (
                  <span className="flex items-center gap-1 text-[#64748B]">
                    <span className="material-symbols-outlined text-xs animate-spin">sync</span>
                    Awaiting analysis...
                  </span>
                ) : result.status === 'UNAVAILABLE' ? (
                  <span>Required local model or C2PA validation runtime was unavailable; no result was inferred.</span>
                ) : result.finding ? (
                  <span>{(result.finding.description || '').includes('AI MODEL UNAVAILABLE') ? 'This detector was not included in the assessment.' : result.finding.description}</span>
                ) : (
                  <span className="text-emerald-700 font-medium">No anomalies detected in this check.</span>
                )}
              </div>

              {/* Visual indicator bar */}
              <div className="w-full h-1.5 bg-slate-200/80 rounded-full overflow-hidden">
                <div
                  className={`h-full rounded-full transition-all duration-1000 ${cfg.barColor}`}
                  style={{
                    width: result.status === 'PENDING' ? '0%' : result.status === 'UNAVAILABLE' ? '25%' : result.status === 'PASS' ? '100%' : result.status === 'WARN' ? '55%' : '85%',
                  }}
                />
              </div>
            </div>
          );
        })}
      </div>

      {/* Bottom Additional Signal Scores */}
      {!isPending && (aiScore !== null && aiScore !== undefined || forensicScore !== null && forensicScore !== undefined) && (
        <div className="grid grid-cols-2 gap-3 pt-1">
          <div className="neu-inset p-3.5 flex items-center justify-between">
            <div>
              <div className="text-[10px] font-extrabold text-[#64748B] uppercase tracking-wide">ViT-B/16 Deepfake Signal</div>
              <div className="text-sm font-extrabold text-rose-600 font-mono-data mt-0.5">
                {aiScore !== null && aiScore !== undefined ? `${(aiScore * 100).toFixed(1)}%` : 'N/A'}
              </div>
            </div>
            <span className="material-symbols-outlined text-rose-500 text-2xl">psychology</span>
          </div>
          <div className="neu-inset p-3.5 flex items-center justify-between">
            <div>
              <div className="text-[10px] font-extrabold text-[#64748B] uppercase tracking-wide">Physics Forensic Score</div>
              <div className="text-sm font-extrabold text-amber-600 font-mono-data mt-0.5">
                {forensicScore !== null && forensicScore !== undefined ? `${(forensicScore * 100).toFixed(1)}%` : 'N/A'}
              </div>
            </div>
            <span className="material-symbols-outlined text-amber-500 text-2xl">science</span>
          </div>
        </div>
      )}
    </div>
  );
};
