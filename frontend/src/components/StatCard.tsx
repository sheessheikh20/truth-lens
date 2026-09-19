import React from 'react';
import { LucideIcon } from 'lucide-react';

interface Props {
  title: string;
  value: number | string;
  icon: LucideIcon;
  color: 'blue' | 'emerald' | 'rose' | 'amber' | 'cyan' | 'purple';
  subtext?: string;
}

export const StatCard: React.FC<Props> = ({ title, value, icon: Icon, color, subtext }) => {
  const colorStyles = {
    blue: 'border-blue-500/20 text-blue-400 bg-blue-500/10',
    emerald: 'border-emerald-500/20 text-emerald-400 bg-emerald-500/10',
    rose: 'border-rose-500/20 text-rose-400 bg-rose-500/10',
    amber: 'border-amber-500/20 text-amber-400 bg-amber-500/10',
    cyan: 'border-cyan-500/20 text-cyan-400 bg-cyan-500/10',
    purple: 'border-purple-500/20 text-purple-400 bg-purple-500/10',
  };

  return (
    <div className="glass-panel p-5 rounded-xl flex items-center justify-between border border-slate-800 hover:border-slate-700 transition-all">
      <div>
        <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider">{title}</p>
        <p className="text-2xl font-black text-white mt-1 font-mono">{value}</p>
        {subtext && <p className="text-[11px] text-slate-500 mt-1">{subtext}</p>}
      </div>
      <div className={`p-3 rounded-lg border ${colorStyles[color]}`}>
        <Icon className="w-5 h-5" />
      </div>
    </div>
  );
};
