import React from 'react';

interface IntegrityBadgeProps {
  status?: string;
  verified?: boolean;
}

export const IntegrityBadge: React.FC<IntegrityBadgeProps> = ({ status, verified }) => {
  const isOk = verified || status === 'VERIFIED' || status === 'INTACT';

  return (
    <span className={`inline-flex items-center gap-1.5 px-2 py-0.5 font-mono-data text-xs font-semibold border ${
      isOk
        ? 'bg-[#00FF41]/10 text-[#00FF41] border-[#00FF41]/30'
        : 'bg-[#FF3131]/10 text-[#FF3131] border-[#FF3131]/30'
    }`}>
      <span className={`w-1.5 h-1.5 rounded-full ${isOk ? 'bg-[#00FF41] animate-pulse' : 'bg-[#FF3131]'}`}></span>
      <span>{isOk ? 'HASH INTEGRITY: VERIFIED' : 'HASH UNVERIFIED / FAILED'}</span>
    </span>
  );
};
