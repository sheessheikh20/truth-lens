import React, { useEffect, useState } from 'react';

interface ConfidenceGaugeProps {
  score?: number | null;
  level?: string;
  aiScore?: number | null;
  forensicScore?: number | null;
}

export const ConfidenceGauge: React.FC<ConfidenceGaugeProps> = ({ score, level, aiScore, forensicScore }) => {
  const [animatedProgress, setAnimatedProgress] = useState<number>(0);

  const targetScore = score !== null && score !== undefined ? score : 0;
  const deepfakeProb = aiScore !== null && aiScore !== undefined ? (aiScore * 100).toFixed(1) : (targetScore).toFixed(1);
  const deepfakeVal = parseFloat(deepfakeProb);
  const originalityProb = (100 - deepfakeVal).toFixed(1);

  useEffect(() => {
    const timer = setTimeout(() => {
      setAnimatedProgress(Math.min(100, Math.max(0, deepfakeVal)));
    }, 100);
    return () => clearTimeout(timer);
  }, [deepfakeVal]);

  if (score === null || score === undefined) {
    return (
      <div className="neu-card p-6 text-center font-sans text-sm text-slate-500 font-medium">
        STATUS: ANALYSIS PENDING
      </div>
    );
  }

  const normalizedLevel = (level || '').toUpperCase();
  let statusColor = '#2563EB';
  let levelText = 'LOW RISK';

  if (normalizedLevel.includes('AUTHENTIC') || normalizedLevel.includes('LOW')) {
    statusColor = '#059669';
    levelText = 'LOW RISK';
  } else if (targetScore >= 70 || deepfakeVal >= 70 || normalizedLevel.includes('HIGH') || normalizedLevel.includes('MANIPULATED')) {
    statusColor = '#DC2626';
    levelText = 'HIGH RISK';
  } else if (targetScore >= 35 || deepfakeVal >= 35 || normalizedLevel.includes('REVIEW') || normalizedLevel.includes('INCONCLUSIVE')) {
    statusColor = '#0284C7';
    levelText = 'REVIEW REQUIRED';
  } else {
    statusColor = '#059669';
  }

  const radius = 50;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (animatedProgress / 100) * circumference;

  return (
    <div className="neu-card p-6 space-y-5 font-sans shadow-sm w-full">
      {/* Top Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200/80 pb-4">
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-slate-600 font-extrabold tracking-wide text-xs">FORENSIC RISK SCORE</span>
          <span className="neu-pill px-3 py-1 text-xs font-bold whitespace-nowrap" style={{ color: statusColor }}>
            {levelText}
          </span>
        </div>
        <span className="text-xl font-extrabold text-slate-800 font-mono-data shrink-0">{targetScore} / 100</span>
      </div>

      {/* Neumorphic Circular Gauge & Animated Linear Bar Meters */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-center">
        {/* SVG Circular Ring Gauge */}
        <div className="neu-inset p-6 flex flex-col items-center justify-center relative">
          <div className="relative w-36 h-36 flex items-center justify-center">
            <svg className="w-full h-full transform -rotate-90" viewBox="0 0 120 120">
              <circle
                cx="60"
                cy="60"
                r={radius}
                className="text-slate-300"
                strokeWidth="10"
                stroke="currentColor"
                fill="transparent"
              />
              <circle
                cx="60"
                cy="60"
                r={radius}
                stroke={statusColor}
                strokeWidth="10"
                strokeLinecap="round"
                fill="transparent"
                style={{
                  strokeDasharray: circumference,
                  strokeDashoffset: strokeDashoffset,
                  transition: 'stroke-dashoffset 1.2s ease-out',
                }}
              />
            </svg>
            <div className="absolute inset-0 flex flex-col items-center justify-center text-center p-1">
              <span className="text-2xl font-extrabold text-slate-800 font-mono-data leading-tight">{deepfakeProb}%</span>
              <span className="text-[10px] font-extrabold text-slate-500 uppercase tracking-wider mt-0.5">Deepfake</span>
            </div>
          </div>
        </div>

        {/* Animated Linear Bar Meters (Matching User Request) */}
        <div className="space-y-4">
          <div className="neu-inset p-4 space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-extrabold text-rose-600 flex items-center gap-1.5">
                <span className="w-2.5 h-2.5 rounded-full bg-rose-500 animate-pulse"></span>
                DEEPFAKE PROBABILITY
              </span>
              <span className="font-extrabold text-rose-600 font-mono-data">{deepfakeProb}%</span>
            </div>
            <div className="w-full bg-slate-200/80 h-3.5 rounded-full overflow-hidden p-0.5 border border-white">
              <div
                className="h-full bg-gradient-to-r from-cyan-400 via-blue-500 to-rose-500 rounded-full transition-all duration-1000 ease-out"
                style={{ width: `${deepfakeVal}%` }}
              ></div>
            </div>
          </div>

          <div className="neu-inset p-4 space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-extrabold text-emerald-600 flex items-center gap-1.5">
                <span className="w-2.5 h-2.5 rounded-full bg-emerald-500"></span>
                ORIGINALITY CONFIDENCE
              </span>
              <span className="font-extrabold text-emerald-600 font-mono-data">{originalityProb}%</span>
            </div>
            <div className="w-full bg-slate-200/80 h-3.5 rounded-full overflow-hidden p-0.5 border border-white">
              <div
                className="h-full bg-gradient-to-r from-emerald-400 to-teal-500 rounded-full transition-all duration-1000 ease-out"
                style={{ width: `${originalityProb}%` }}
              ></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
