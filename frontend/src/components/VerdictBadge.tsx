import React from 'react';

interface VerdictBadgeProps {
  verdict?: string;
  riskLevel?: string;
  riskScore?: number | null;
}

export const VerdictBadge: React.FC<VerdictBadgeProps> = ({ verdict, riskLevel, riskScore }) => {
  // Normalize status
  const normalizedLevel = (riskLevel || '').toUpperCase();
  const normalizedVerdict = (verdict || '').toUpperCase();

  let styleClass = 'badge-pending';
  let label = 'ANALYSIS PENDING';
  let icon = 'hourglass_empty';

  if (normalizedLevel.includes('LOW') || normalizedVerdict.includes('AUTHENTIC')) {
    styleClass = 'badge-low-risk';
    label = 'LOW RISK / LIKELY AUTHENTIC';
    icon = 'verified';
  } else if (normalizedLevel.includes('HIGH') || normalizedVerdict.includes('MANIPULATED')) {
    styleClass = 'badge-high-risk';
    label = 'HIGH RISK / LIKELY MANIPULATED';
    icon = 'warning';
  } else if (normalizedLevel.includes('REVIEW') || normalizedVerdict.includes('INCONCLUSIVE')) {
    styleClass = 'badge-review-required';
    label = 'REVIEW REQUIRED / INCONCLUSIVE';
    icon = 'find_in_page';
  } else if (normalizedVerdict.includes('NOT ANALYZED')) {
    styleClass = 'badge-pending';
    label = 'NOT ANALYZED';
    icon = 'pending';
  }

  return (
    <span className={`badge-tactical ${styleClass}`}>
      <span className="material-symbols-outlined text-xs">{icon}</span>
      <span>{label}</span>
      {riskScore !== undefined && riskScore !== null && (
        <span className="ml-1 opacity-80 border-l border-current pl-1">({riskScore}/100)</span>
      )}
    </span>
  );
};
