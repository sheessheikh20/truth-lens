import React, { useState, useEffect, useRef } from 'react';

interface AnalysisStep {
  id: string;
  label: string;
  subLabel: string;
  icon: string;
  durationMs: number;
}

const ANALYSIS_STEPS: AnalysisStep[] = [
  {
    id: 'upload',
    label: 'File Received',
    subLabel: 'Uploading to secure evidence server...',
    icon: 'cloud_upload',
    durationMs: 1800,
  },
  {
    id: 'sha256',
    label: 'SHA-256 Digest',
    subLabel: 'Computing cryptographic fingerprint of file bytes...',
    icon: 'enhanced_encryption',
    durationMs: 1600,
  },
  {
    id: 'integrity',
    label: 'Integrity Verified',
    subLabel: 'Hash sealed in tamper-evident chain of custody...',
    icon: 'verified_user',
    durationMs: 1400,
  },
  {
    id: 'ai',
    label: 'AI Neural Analysis',
    subLabel: 'Vision Transformer inference — detecting deepfake patterns...',
    icon: 'psychology',
    durationMs: 2200,
  },
  {
    id: 'forensics',
    label: 'Forensic Physics',
    subLabel: 'Running ELA · 2D-FFT · EXIF Metadata · Face Scan...',
    icon: 'science',
    durationMs: 2400,
  },
  {
    id: 'report',
    label: 'Report Generated',
    subLabel: 'Court-admissible evidence report ready (Sec 65B IEA)',
    icon: 'task_alt',
    durationMs: 0,
  },
];

interface AnalysisProgressPopupProps {
  fileName: string;
  analysisState: 'processing' | 'success' | 'error';
  errorMessage?: string | null;
  onComplete: () => void;
  onClose: () => void;
}

export const AnalysisProgressPopup: React.FC<AnalysisProgressPopupProps> = ({
  fileName,
  analysisState,
  errorMessage,
  onComplete,
  onClose,
}) => {
  const [currentStep, setCurrentStep] = useState(0);
  const [completedSteps, setCompletedSteps] = useState<number[]>([]);
  const [isDone, setIsDone] = useState(false);
  const timerRef = useRef<any>(null);

  useEffect(() => {
    if (analysisState === 'error') {
      if (timerRef.current) clearTimeout(timerRef.current);
      return;
    }

    if (currentStep >= ANALYSIS_STEPS.length - 1) {
      if (analysisState === 'success') {
        setCompletedSteps((prev) => prev.includes(currentStep) ? prev : [...prev, currentStep]);
        setIsDone(true);
      }
      return;
    }

    const step = ANALYSIS_STEPS[currentStep];
    timerRef.current = setTimeout(() => {
      setCompletedSteps((prev) => [...prev, currentStep]);
      setCurrentStep((prev) => prev + 1);
    }, step.durationMs);

    return () => clearTimeout(timerRef.current);
  }, [currentStep, analysisState]);

  const progressPercent = Math.round(((isDone ? ANALYSIS_STEPS.length : currentStep) / ANALYSIS_STEPS.length) * 100);

  return (
    // Backdrop overlay
    <div className="fixed inset-0 z-[999] flex items-center justify-center bg-slate-900/30 backdrop-blur-sm">
      {/* Popup Card */}
      <div
        className="relative w-full max-w-md mx-4 rounded-3xl border border-white shadow-2xl overflow-hidden"
        style={{ background: '#EBF4F9', boxShadow: '0 32px 64px rgba(15,23,42,0.18), 0 0 0 1px rgba(255,255,255,0.9)' }}
      >
        {/* Glowing top accent bar */}
        <div className="h-1 w-full bg-gradient-to-r from-cyan-400 via-blue-500 to-indigo-500" />

        {/* Header */}
        <div className="px-6 pt-5 pb-4 border-b border-slate-200/80">
          <div className="flex items-start justify-between gap-3">
            <div className="flex items-center gap-3">
              <div className={`w-11 h-11 rounded-2xl flex items-center justify-center shadow-md ${isDone ? 'bg-gradient-to-tr from-emerald-500 to-teal-500' : 'bg-gradient-to-tr from-cyan-500 to-blue-600'}`}>
                <span className="material-symbols-outlined text-white text-xl">
                  {analysisState === 'error' ? 'error' : isDone && analysisState === 'success' ? 'verified' : 'analytics'}
                </span>
              </div>
              <div>
                <div className="text-xs font-extrabold text-[#64748B] uppercase tracking-wider">
                  {analysisState === 'error' ? 'Analysis Failed' : isDone && analysisState === 'success' ? 'Analysis Complete' : 'Forensic Analysis Running'}
                </div>
                <div className="font-extrabold text-sm text-[#0F172A] truncate max-w-[220px]" title={fileName}>
                  {fileName}
                </div>
              </div>
            </div>

            {isDone && (
              <button
                onClick={onClose}
                className="p-1.5 rounded-xl hover:bg-slate-200/60 text-[#64748B] hover:text-[#0F172A] transition-colors shrink-0"
              >
                <span className="material-symbols-outlined text-lg">close</span>
              </button>
            )}
          </div>

          {/* Progress Bar */}
          <div className="mt-4">
            <div className="flex justify-between text-[10px] font-extrabold text-[#64748B] mb-1.5">
              <span>Progress</span>
              <span className="font-mono-data text-[#2563EB]">{progressPercent}%</span>
            </div>
            <div className="w-full h-2 bg-slate-200/80 rounded-full overflow-hidden">
              <div
                className={`h-full rounded-full transition-all duration-700 ease-out ${isDone ? 'bg-gradient-to-r from-emerald-400 to-teal-500' : 'bg-gradient-to-r from-cyan-400 to-blue-500'}`}
                style={{ width: `${progressPercent}%` }}
              />
            </div>
          </div>
        </div>

        {/* Steps List */}
        <div className="px-6 py-4 space-y-2">
          {ANALYSIS_STEPS.map((step, idx) => {
            const isDoneStep = completedSteps.includes(idx);
            const isActive = idx === currentStep && !isDoneStep;
            const isPending = idx > currentStep && !isDoneStep;

            return (
              <div
                key={step.id}
                className={`flex items-center gap-3 px-3.5 py-3 rounded-2xl transition-all duration-300 ${
                  isActive
                    ? 'bg-white border border-[#2563EB]/30 shadow-sm'
                    : isDoneStep
                    ? 'bg-emerald-50/60'
                    : 'opacity-45'
                }`}
              >
                {/* Step Icon Circle */}
                <div
                  className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 ${
                    isDoneStep
                      ? 'bg-emerald-100 text-emerald-700'
                      : isActive
                      ? 'bg-blue-100 text-[#2563EB]'
                      : 'bg-slate-100 text-slate-400'
                  }`}
                >
                  {isDoneStep ? (
                    <span className="material-symbols-outlined text-sm">done</span>
                  ) : isActive ? (
                    <span className="material-symbols-outlined text-sm animate-spin">sync</span>
                  ) : (
                    <span className="material-symbols-outlined text-sm">{step.icon}</span>
                  )}
                </div>

                {/* Text */}
                <div className="flex-1 min-w-0">
                  <div
                    className={`text-xs font-extrabold leading-tight ${
                      isDoneStep ? 'text-emerald-800' : isActive ? 'text-[#0F172A]' : 'text-[#64748B]'
                    }`}
                  >
                    {step.label}
                  </div>
                  {(isActive || isDoneStep) && (
                    <div className="text-[10px] text-[#475569] font-medium mt-0.5 truncate">
                      {step.id === 'report' && isActive && analysisState === 'processing'
                        ? 'Awaiting verified completion from the forensic server...'
                        : step.subLabel}
                    </div>
                  )}
                </div>

                {/* Status badge */}
                <div className="shrink-0">
                  {isDoneStep ? (
                    <span className="text-[10px] font-extrabold text-emerald-600">✓ Done</span>
                  ) : isActive ? (
                    <span className="flex items-center gap-1">
                      <span className="w-1.5 h-1.5 rounded-full bg-[#2563EB] animate-ping" />
                      <span className="text-[10px] font-extrabold text-[#2563EB]">Active</span>
                    </span>
                  ) : (
                    <span className="text-[10px] text-slate-400">Pending</span>
                  )}
                </div>
              </div>
            );
          })}
        </div>

        {/* Footer Action */}
        <div className="px-6 pb-6">
          {analysisState === 'error' ? (
            <div className="space-y-3">
              <div className="rounded-2xl border border-rose-300 bg-rose-50 p-3 text-xs font-semibold text-rose-700">
                {errorMessage || 'The evidence could not be uploaded or analyzed. No report was created.'}
              </div>
              <button onClick={onClose} className="w-full neu-button py-3.5 text-sm font-extrabold text-[#475569]">
                Close and try again
              </button>
            </div>
          ) : isDone && analysisState === 'success' ? (
            <button
              onClick={onComplete}
              className="w-full bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-600 hover:to-teal-700 text-white font-extrabold text-sm py-3.5 rounded-2xl shadow-md transition-all transform hover:-translate-y-0.5 flex items-center justify-center gap-2"
            >
              <span className="material-symbols-outlined text-lg">description</span>
              <span>View Evidence Report</span>
            </button>
          ) : (
            <div className="text-center text-[11px] text-[#64748B] font-medium pt-1">
              {isDone ? 'Server analysis is finishing — please wait...' : 'Analysis is running automatically — please wait...'}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
