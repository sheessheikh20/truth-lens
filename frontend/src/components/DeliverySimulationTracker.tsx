import React, { useState, useEffect, useRef } from 'react';
import { EvidenceRecord, VerdictType, RiskLevelType } from '../types/evidence';

export interface DeliverySimulationTrackerProps {
  evidenceRecord?: EvidenceRecord | null;
  onViewReport: (evidenceId: string) => void;
  onReset?: () => void;
  isLiveUpload?: boolean;
  onStartSimulation?: () => void;
}

interface StageInfo {
  key: string;
  name: string;
  deliveryLabel: string;
  icon: string;
  forensicDesc: string;
  subDetail: string;
  riderMessage: string;
  durationMs: number;
}

const STAGES: StageInfo[] = [
  {
    key: 'accepted',
    name: 'Accepted',
    deliveryLabel: 'Evidence Ingestion Accepted',
    icon: 'assignment_turned_in',
    forensicDesc: 'File stream received & SHA-256 cryptographic digest registered',
    subDetail: 'Magic-byte header confirmed • Origin checksum recorded',
    riderMessage: 'Evidence accepted! Generating cryptographic receipt & SHA-256 digest...',
    durationMs: 2200,
  },
  {
    key: 'preparing',
    name: 'Preparing',
    deliveryLabel: 'Preparing Payload & Decomposing Streams',
    icon: 'tune',
    forensicDesc: 'Extracting EXIF metadata, frame decomposition & audio waveform isolation',
    subDetail: 'Decoding chroma channels, stripping container headers, preparing tensors',
    riderMessage: 'Forensics lab is preparing your media streams and neural models...',
    durationMs: 2500,
  },
  {
    key: 'prepared',
    name: 'Prepared',
    deliveryLabel: 'Prepared Deep Forensic Inference',
    icon: 'psychology',
    forensicDesc: 'Error Level Analysis (ELA), 2D-FFT frequency spectrum & Vision Transformer inference',
    subDetail: 'Neural weights evaluated • Artifact edge-loss computed • Residual noise evaluated',
    riderMessage: 'AI neural engine & physics models have prepared the forensic verdict!',
    durationMs: 2600,
  },
  {
    key: 'packed',
    name: 'Packed',
    deliveryLabel: 'Forensic Dossier Packed & Sealed',
    icon: 'inventory_2',
    forensicDesc: 'Multi-modal signals assembled into tamper-evident legal bundle',
    subDetail: 'C2PA provenance cross-referenced • Risk metrics sealed • Integrity proof bound',
    riderMessage: 'Evidence dossier packed and sealed with tamper-proof cryptographic envelope!',
    durationMs: 2200,
  },
  {
    key: 'out_for_delivery',
    name: 'Out for Delivery',
    deliveryLabel: 'Out for Vault Delivery & Compliance Dispatch',
    icon: 'local_shipping',
    forensicDesc: 'Dispatching court-admissible certificate under Section 65B Indian Evidence Act',
    subDetail: 'Blockchain ledger notarization • Cryptographic signature delivery en route',
    riderMessage: 'Agent is out for delivery! Dispatching certified report to TruthLens Vault...',
    durationMs: 2400,
  },
  {
    key: 'delivered',
    name: 'Delivered',
    deliveryLabel: 'Delivered to Cryptographic Vault',
    icon: 'task_alt',
    forensicDesc: 'Evidence analysis successfully delivered and court report ready for immediate review',
    subDetail: 'Chain of custody verified • Admissible report PDF generated • 100% Complete',
    riderMessage: 'Delivered! Forensic review is complete and ready for court admissibility.',
    durationMs: 0,
  },
];

export const DeliverySimulationTracker: React.FC<DeliverySimulationTrackerProps> = ({
  evidenceRecord,
  onViewReport,
  onReset,
  isLiveUpload = false,
}) => {
  const [currentStageIdx, setCurrentStageIdx] = useState<number>(0);
  const [isCompleted, setIsCompleted] = useState<boolean>(false);
  const [speedMultiplier, setSpeedMultiplier] = useState<number>(1);
  const [logEntries, setLogEntries] = useState<Array<{ id: string; time: string; text: string; stage: string }>>([]);
  const [elapsedSeconds, setElapsedSeconds] = useState<number>(0);
  const [activeEvidenceId, setActiveEvidenceId] = useState<string>(
    evidenceRecord?.evidenceId || `EVX-${new Date().toISOString().slice(0, 10).replace(/-/g, '')}-DEMO`
  );

  const stageTimerRef = useRef<any>(null);
  const clockTimerRef = useRef<any>(null);

  // Sync evidenceId if provided by real upload
  useEffect(() => {
    if (evidenceRecord?.evidenceId) {
      setActiveEvidenceId(evidenceRecord.evidenceId);
    }
  }, [evidenceRecord]);

  // Clock timer for real-time tracking
  useEffect(() => {
    clockTimerRef.current = setInterval(() => {
      setElapsedSeconds((prev) => prev + 1);
    }, 1000);
    return () => {
      if (clockTimerRef.current) clearInterval(clockTimerRef.current);
    };
  }, []);

  // Stage progression engine (like food delivery order state updates)
  useEffect(() => {
    const stage = STAGES[currentStageIdx];
    const now = new Date();
    const timeStr = now.toTimeString().substring(0, 8);

    // Add log entry for this stage
    setLogEntries((prev) => [
      {
        id: `${currentStageIdx}-${Date.now()}`,
        time: timeStr,
        stage: stage.name.toUpperCase(),
        text: stage.forensicDesc,
      },
      ...prev.slice(0, 7), // Keep recent 8 logs
    ]);

    if (currentStageIdx >= STAGES.length - 1) {
      setIsCompleted(true);
      return;
    }

    const duration = stage.durationMs / speedMultiplier;
    stageTimerRef.current = setTimeout(() => {
      setCurrentStageIdx((prev) => prev + 1);
    }, duration);

    return () => {
      if (stageTimerRef.current) clearTimeout(stageTimerRef.current);
    };
  }, [currentStageIdx, speedMultiplier]);

  const currentStage = STAGES[currentStageIdx];
  const progressPercent = Math.round((currentStageIdx / (STAGES.length - 1)) * 100);

  // Fallback verdict values for demo simulation
  const verdict: VerdictType = evidenceRecord?.verdict || 'LIKELY_AUTHENTIC';
  const riskLevel: RiskLevelType = evidenceRecord?.forensicRiskLevel || 'LOW RISK';
  const riskScore = evidenceRecord?.forensicRiskScore ?? 16;
  const sha256 = evidenceRecord?.sha256 || '7f83b1657ff1fc53b92dc18148a1d65dfc2d4b1fa3d677284addd200126d9069';

  return (
    <div className="w-full space-y-6 font-sans text-[#0F172A] animate-fadeIn">
      {/* Top Banner Card: Food Delivery Style Order Tracker */}
      <div className="neu-card p-6 border border-white relative overflow-hidden bg-gradient-to-br from-white/90 via-[#EBF4F9]/90 to-blue-50/50 backdrop-blur-xl">
        {/* Decorative ambient glowing orb */}
        <div className="absolute -top-12 -right-12 w-48 h-48 rounded-full bg-blue-400/15 blur-3xl pointer-events-none"></div>

        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-200/80 pb-5">
          <div className="flex items-center gap-3.5">
            <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-cyan-500 via-blue-600 to-indigo-600 text-white flex items-center justify-center shadow-lg transform hover:scale-105 transition-transform">
              <span className="material-symbols-outlined text-2xl animate-pulse">
                {isCompleted ? 'verified' : 'delivery_dining'}
              </span>
            </div>
            <div>
              <div className="flex items-center gap-2">
                <span className="text-xs font-bold text-[#64748B] uppercase tracking-wider">Live Forensic Pipeline</span>
                <span className="w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span>
                <span className="text-[11px] font-extrabold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-full border border-emerald-200">
                  {isCompleted ? 'DELIVERED' : 'IN TRANSIT'}
                </span>
              </div>
              <h2 className="text-xl md:text-2xl font-extrabold text-[#0F172A] tracking-tight">
                Order #{activeEvidenceId}
              </h2>
            </div>
          </div>

          {/* Speed & Reset Controls */}
          <div className="flex items-center gap-2 flex-wrap">
            <div className="flex items-center bg-white/70 rounded-2xl p-1 border border-slate-200 text-xs font-bold shadow-xs">
              <span className="text-[#64748B] px-2 text-[11px]">Speed:</span>
              <button
                onClick={() => setSpeedMultiplier(1)}
                className={`px-2.5 py-1 rounded-xl transition-all ${
                  speedMultiplier === 1 ? 'bg-[#2563EB] text-white shadow-xs' : 'text-[#64748B] hover:text-[#0F172A]'
                }`}
              >
                1x
              </button>
              <button
                onClick={() => setSpeedMultiplier(2)}
                className={`px-2.5 py-1 rounded-xl transition-all ${
                  speedMultiplier === 2 ? 'bg-[#2563EB] text-white shadow-xs' : 'text-[#64748B] hover:text-[#0F172A]'
                }`}
              >
                2x
              </button>
              <button
                onClick={() => {
                  setCurrentStageIdx(STAGES.length - 1);
                  setIsCompleted(true);
                }}
                className="px-2.5 py-1 rounded-xl text-[#2563EB] hover:bg-blue-50 transition-all font-extrabold"
              >
                Fast-Forward ⏩
              </button>
            </div>

            {onReset && (
              <button
                onClick={onReset}
                className="neu-button px-3.5 py-1.5 text-xs font-bold text-[#64748B] hover:text-[#2563EB] flex items-center gap-1.5"
              >
                <span className="material-symbols-outlined text-sm">refresh</span>
                <span>Reset</span>
              </button>
            )}
          </div>
        </div>

        {/* Live Delivery Agent Speech Bubble & Route Animation */}
        <div className="mt-6 neu-inset p-5 space-y-4">
          <div className="flex items-center justify-between text-xs font-bold text-[#64748B]">
            <div className="flex items-center gap-2">
              <span className="material-symbols-outlined text-[#2563EB] text-base">near_me</span>
              <span>FORENSIC AGENT STATUS</span>
            </div>
            <div className="text-right font-mono-data text-[#2563EB]">
              Step {currentStageIdx + 1} of {STAGES.length} • {progressPercent}%
            </div>
          </div>

          {/* Animated Rider Speech Bubble */}
          <div className="p-4 rounded-2xl bg-white/95 border border-white shadow-md flex items-start gap-3 relative">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-amber-400 to-orange-500 text-white flex items-center justify-center shrink-0 shadow-sm font-bold">
              <span className="material-symbols-outlined text-xl">
                {isCompleted ? 'military_tech' : 'directions_bike'}
              </span>
            </div>
            <div className="flex-1">
              <div className="text-xs font-bold text-amber-600 flex items-center gap-1">
                <span>Rider / Forensic Engine:</span>
                <span className="font-extrabold text-[#0F172A]">{currentStage.deliveryLabel}</span>
              </div>
              <div className="text-sm font-semibold text-[#334155] mt-0.5">
                "{currentStage.riderMessage}"
              </div>
            </div>
            <div className="hidden sm:flex flex-col items-end text-right">
              <span className="text-[10px] text-[#94A3B8] font-bold uppercase">Elapsed Time</span>
              <span className="text-sm font-mono-data font-extrabold text-[#2563EB]">{elapsedSeconds}s</span>
            </div>
          </div>

          {/* Interactive Delivery Track Bar (Origin -> Scooter -> Vault) */}
          <div className="pt-2 pb-1 relative">
            <div className="flex justify-between text-[11px] font-bold text-[#64748B] mb-2 px-1">
              <span className="flex items-center gap-1">
                <span className="material-symbols-outlined text-sm text-[#059669]">upload_file</span>
                <span>Ingestion Node</span>
              </span>
              <span className="flex items-center gap-1">
                <span className="material-symbols-outlined text-sm text-[#2563EB]">account_balance</span>
                <span>Evidence Vault</span>
              </span>
            </div>

            {/* Track Line */}
            <div className="w-full h-3 bg-slate-200/80 rounded-full overflow-hidden relative shadow-inner">
              <div
                className="h-full bg-gradient-to-r from-cyan-400 via-blue-600 to-emerald-500 rounded-full transition-all duration-700 ease-out shadow-sm"
                style={{ width: `${Math.max(6, progressPercent)}%` }}
              ></div>
            </div>

            {/* Moving Scooter / Agent Indicator */}
            <div
              className="absolute -top-1 transition-all duration-700 ease-out pointer-events-none"
              style={{
                left: `calc(${progressPercent}% - 16px)`,
              }}
            >
              <div className="w-9 h-9 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-600 text-white flex items-center justify-center shadow-lg border-2 border-white transform -translate-y-1 scale-105 animate-bounce">
                <span className="material-symbols-outlined text-lg">
                  {isCompleted ? 'check' : 'delivery_dining'}
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* 6-Stage Timeline (Zomato / Swiggy Delivery Steps) */}
        <div className="mt-8 grid grid-cols-2 md:grid-cols-6 gap-3">
          {STAGES.map((stage, idx) => {
            const isDone = idx < currentStageIdx;
            const isCurrent = idx === currentStageIdx;
            const isPending = idx > currentStageIdx;

            return (
              <div
                key={stage.key}
                className={`relative p-3.5 rounded-2xl transition-all duration-300 flex flex-col justify-between ${
                  isCurrent
                    ? 'bg-white border-2 border-[#2563EB] shadow-md transform -translate-y-1'
                    : isDone
                    ? 'bg-emerald-50/60 border border-emerald-200/80 shadow-xs'
                    : 'bg-slate-100/50 border border-slate-200/60 opacity-60'
                }`}
              >
                {/* Step Header with Number & Status Badge */}
                <div className="flex items-center justify-between mb-2">
                  <span className="text-[10px] font-bold font-mono-data text-[#64748B]">0{idx + 1}</span>
                  {isDone && (
                    <span className="w-5 h-5 rounded-full bg-emerald-500 text-white flex items-center justify-center text-xs shadow-xs">
                      <span className="material-symbols-outlined text-[14px]">done</span>
                    </span>
                  )}
                  {isCurrent && (
                    <span className="w-2.5 h-2.5 rounded-full bg-[#2563EB] animate-ping"></span>
                  )}
                  {isPending && (
                    <span className="w-2 h-2 rounded-full bg-slate-300"></span>
                  )}
                </div>

                {/* Step Icon */}
                <div className="my-1">
                  <div
                    className={`w-9 h-9 rounded-xl flex items-center justify-center ${
                      isCurrent
                        ? 'bg-gradient-to-tr from-cyan-500 to-blue-600 text-white shadow-sm'
                        : isDone
                        ? 'bg-emerald-100 text-emerald-700'
                        : 'bg-slate-200 text-slate-500'
                    }`}
                  >
                    <span className="material-symbols-outlined text-lg">{stage.icon}</span>
                  </div>
                </div>

                {/* Step Name & Delivery Metaphor */}
                <div className="mt-2">
                  <div
                    className={`text-xs font-extrabold leading-tight ${
                      isCurrent ? 'text-[#2563EB]' : isDone ? 'text-emerald-900' : 'text-[#64748B]'
                    }`}
                  >
                    {stage.name}
                  </div>
                  <div className="text-[10px] text-[#64748B] font-medium leading-snug mt-0.5 line-clamp-2">
                    {stage.deliveryLabel}
                  </div>
                </div>

                {/* Status Indicator */}
                <div className="mt-2.5 pt-2 border-t border-slate-200/60 text-[10px] font-extrabold uppercase">
                  {isDone ? (
                    <span className="text-emerald-600 flex items-center gap-1">
                      <span className="material-symbols-outlined text-xs">check_circle</span>
                      <span>Done</span>
                    </span>
                  ) : isCurrent ? (
                    <span className="text-[#2563EB] flex items-center gap-1">
                      <span className="material-symbols-outlined text-xs animate-spin">refresh</span>
                      <span>Active</span>
                    </span>
                  ) : (
                    <span className="text-slate-400">Pending</span>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Live Forensic Telemetry & Completion Action Card */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Real-time Live Log Feed */}
        <div className="lg:col-span-7 neu-card p-6 space-y-4">
          <div className="flex items-center justify-between border-b border-slate-200/80 pb-3">
            <div className="flex items-center gap-2">
              <span className="material-symbols-outlined text-[#2563EB] text-lg">terminal</span>
              <h3 className="font-extrabold text-sm text-[#0F172A]">Live Delivery Telemetry Stream</h3>
            </div>
            <span className="neu-pill px-3 py-0.5 text-[10px] font-extrabold text-[#059669]">STREAMING</span>
          </div>

          <div className="neu-inset p-4 space-y-2.5 max-h-64 overflow-y-auto font-mono-data text-xs">
            {logEntries.map((log) => (
              <div key={log.id} className="flex items-start gap-2.5 border-b border-slate-200/50 pb-2 last:border-0 last:pb-0">
                <span className="text-[#94A3B8] text-[11px] shrink-0">[{log.time}]</span>
                <span
                  className={`font-bold px-1.5 py-0.2 rounded text-[10px] shrink-0 ${
                    log.stage === 'ACCEPTED'
                      ? 'bg-blue-100 text-blue-800'
                      : log.stage === 'PREPARING'
                      ? 'bg-purple-100 text-purple-800'
                      : log.stage === 'PREPARED'
                      ? 'bg-cyan-100 text-cyan-800'
                      : log.stage === 'PACKED'
                      ? 'bg-amber-100 text-amber-800'
                      : log.stage === 'OUT FOR DELIVERY'
                      ? 'bg-orange-100 text-orange-800'
                      : 'bg-emerald-100 text-emerald-800'
                  }`}
                >
                  {log.stage}
                </span>
                <span className="text-[#334155] leading-relaxed text-[11px]">{log.text}</span>
              </div>
            ))}
          </div>

          <div className="text-[11px] text-[#64748B] flex items-center justify-between pt-1">
            <span>Cryptographic Fingerprint:</span>
            <span className="font-mono-data text-[#0F172A] font-bold text-[10px] truncate max-w-[280px]">
              {sha256}
            </span>
          </div>
        </div>

        {/* Right: Delivered Outcome or Live Status Preview */}
        <div className="lg:col-span-5 neu-card p-6 flex flex-col justify-between space-y-4">
          <div>
            <div className="flex items-center justify-between border-b border-slate-200/80 pb-3">
              <h3 className="font-extrabold text-sm text-[#0F172A]">Delivery Package Result</h3>
              <span
                className={`neu-pill px-3 py-1 text-xs font-extrabold ${
                  isCompleted ? 'text-emerald-600' : 'text-[#2563EB]'
                }`}
              >
                {isCompleted ? 'DELIVERED & VERIFIED' : 'ANALYSIS IN PROGRESS'}
              </span>
            </div>

            <div className="mt-4 space-y-3">
              <div className="neu-inset p-3.5 flex items-center justify-between">
                <span className="text-xs font-bold text-[#64748B]">Forensic Verdict</span>
                <span
                  className={`px-3 py-1 rounded-xl text-xs font-extrabold ${
                    verdict === 'LIKELY_AUTHENTIC'
                      ? 'bg-emerald-500/15 text-emerald-700 border border-emerald-300'
                      : 'bg-rose-500/15 text-rose-700 border border-rose-300'
                  }`}
                >
                  {isCompleted ? verdict : 'CALCULATING...'}
                </span>
              </div>

              <div className="neu-inset p-3.5 flex items-center justify-between">
                <span className="text-xs font-bold text-[#64748B]">Chain of Custody</span>
                <span className="text-xs font-extrabold text-emerald-600 flex items-center gap-1">
                  <span className="material-symbols-outlined text-sm">verified_user</span>
                  <span>SHA-256 IMMUTABLE</span>
                </span>
              </div>

              <div className="neu-inset p-3.5 flex items-center justify-between">
                <span className="text-xs font-bold text-[#64748B]">Admissibility Compliance</span>
                <span className="text-xs font-extrabold text-[#2563EB]">
                  Sec 65B Indian Evidence Act
                </span>
              </div>
            </div>
          </div>

          {/* Action CTA Button */}
          <div className="pt-3">
            {isCompleted ? (
              <button
                onClick={() => onViewReport(activeEvidenceId)}
                className="w-full bg-gradient-to-r from-emerald-500 via-teal-600 to-blue-600 hover:from-emerald-600 hover:to-blue-700 text-white font-extrabold text-sm py-4 rounded-2xl shadow-lg transition-all transform hover:-translate-y-0.5 flex items-center justify-center gap-2"
              >
                <span className="material-symbols-outlined text-xl">description</span>
                <span>Open Court Evidence Report</span>
              </button>
            ) : (
              <div className="w-full p-3.5 rounded-2xl bg-blue-50/70 border border-blue-200 text-center space-y-1">
                <div className="text-xs font-extrabold text-[#2563EB] flex items-center justify-center gap-1.5">
                  <span className="material-symbols-outlined text-sm animate-spin">sync</span>
                  <span>Processing Stage: {currentStage.name}...</span>
                </div>
                <div className="text-[11px] text-[#64748B]">
                  Report will unlock automatically upon delivery.
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
