import React, { useEffect, useMemo, useState } from 'react';
import { fetchEvidenceList } from '../services/api';
import { EvidenceRecord } from '../types/evidence';
import { VerdictBadge } from '../components/VerdictBadge';

interface DashboardPageProps { onSelectEvidence: (id: string) => void; onNavigate: (page: string) => void; }

const shortDate = (value?: string) => {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? value.slice(0, 10) : new Intl.DateTimeFormat('en-GB', { day: '2-digit', month: 'short' }).format(date);
};

const iconFor = (type?: string) => ({ IMAGE: 'image', VIDEO: 'movie', AUDIO: 'graphic_eq', PDF: 'picture_as_pdf', TEXT: 'article', SPREADSHEET: 'table_chart', ARCHIVE: 'inventory_2' }[type || ''] || 'description');

export const DashboardPage: React.FC<DashboardPageProps> = ({ onSelectEvidence, onNavigate }) => {
  const [items, setItems] = useState<EvidenceRecord[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchEvidenceList().then(setItems).catch((err) => console.error('Unable to load the evidence desk:', err)).finally(() => setLoading(false));
  }, []);

  const desk = useMemo(() => {
    const complete = items.filter((item) => item.analysisStatus === 'COMPLETED');
    const attention = complete.filter((item) => ['HIGH RISK', 'REVIEW REQUIRED'].includes(item.forensicRiskLevel || ''));
    const verified = items.filter((item) => item.integrityStatus === 'VERIFIED');
    return { attention, newest: items.slice(0, 6), integrity: items.length ? Math.round(verified.length / items.length * 100) : 0, completion: items.length ? Math.round(complete.length / items.length * 100) : 0 };
  }, [items]);

  return <div className="space-y-6 font-sans text-[#0F172A]">
    <section className="relative overflow-hidden rounded-2xl border border-white/90 bg-[#E7F1F7] px-6 py-7 md:px-8">
      <div className="absolute -right-16 -top-20 h-64 w-64 rounded-full bg-cyan-300/20 blur-3xl" />
      <div className="relative flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
        <div className="max-w-2xl">
          <div className="mb-3 flex items-center gap-2 text-[10px] font-extrabold tracking-[0.18em] text-[#2563EB]"><span className="h-2 w-2 rounded-full bg-emerald-500" />INVESTIGATION DESK · LIVE RECORD</div>
          <h1 className="text-3xl font-extrabold tracking-[-0.045em] text-[#0F172A] md:text-4xl">Evidence, in context.</h1>
          <p className="mt-2 text-sm font-medium leading-relaxed text-[#475569]">Review the evidence register, resolve attention items, and preserve the investigative record.</p>
        </div>
        <div className="flex flex-wrap gap-3"><button onClick={() => onNavigate('upload')} className="rounded-xl bg-[#0F172A] px-4 py-3 text-xs font-extrabold text-white transition-transform hover:-translate-y-0.5 flex items-center gap-2"><span className="material-symbols-outlined text-base">add</span>Register evidence</button><button onClick={() => onNavigate('registry')} className="neu-button rounded-xl px-4 py-3 text-xs font-extrabold text-[#2563EB]">Open register</button></div>
      </div>
    </section>

    <section className="grid grid-cols-1 gap-5 lg:grid-cols-12">
      <div className="neu-card p-6 lg:col-span-8">
        <div className="flex items-start justify-between gap-4 border-b border-slate-200/80 pb-4"><div><div className="text-[10px] font-extrabold tracking-[0.16em] text-[#64748B]">REVIEW QUEUE</div><h2 className="mt-1 text-lg font-extrabold tracking-tight">Needs investigator attention</h2></div><span className={`rounded-xl px-3 py-1 text-xs font-extrabold ${desk.attention.length ? 'bg-amber-100 text-amber-800' : 'bg-emerald-100 text-emerald-800'}`}>{desk.attention.length} open</span></div>
        {loading ? <div className="py-14 text-center text-sm font-semibold text-[#64748B]">Loading the evidence register…</div> : desk.attention.length === 0 ? <div className="py-12 text-center"><span className="material-symbols-outlined text-3xl text-emerald-500">verified</span><p className="mt-2 text-sm font-bold">No evidence currently requires review.</p><p className="mt-1 text-xs text-[#64748B]">Completed analyses needing attention appear here.</p></div> : <div className="divide-y divide-slate-200/70">{desk.attention.slice(0, 4).map((item) => <button key={item.evidenceId} onClick={() => onSelectEvidence(item.evidenceId)} className="group flex w-full items-center gap-3 py-4 text-left transition-colors hover:bg-white/45"><div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-slate-100 text-[#2563EB]"><span className="material-symbols-outlined">{iconFor(item.fileType)}</span></div><div className="min-w-0 flex-1"><div className="truncate text-sm font-extrabold">{item.fileName}</div><div className="mt-0.5 font-mono-data text-[10px] text-[#64748B]">{item.evidenceId} · received {shortDate(item.uploadedAt)}</div></div><div className="hidden sm:block"><VerdictBadge verdict={item.verdict} riskLevel={item.forensicRiskLevel} riskScore={item.forensicRiskScore} /></div><span className="material-symbols-outlined text-[#94A3B8] transition-transform group-hover:translate-x-1">arrow_forward</span></button>)}</div>}
      </div>
      <div className="space-y-5 lg:col-span-4">
        <div className="rounded-2xl bg-[#0F172A] p-6 text-white"><div className="flex items-center justify-between"><span className="text-[10px] font-extrabold tracking-[0.16em] text-cyan-200">REGISTER HEALTH</span><span className="material-symbols-outlined text-cyan-300">shield</span></div><div className="mt-7 grid grid-cols-2 gap-5"><div><div className="font-mono-data text-3xl font-extrabold">{desk.integrity}%</div><div className="mt-1 text-[11px] font-semibold text-slate-300">integrity verified</div></div><div><div className="font-mono-data text-3xl font-extrabold">{desk.completion}%</div><div className="mt-1 text-[11px] font-semibold text-slate-300">analysis complete</div></div></div><div className="mt-6 h-1.5 overflow-hidden rounded-full bg-slate-700"><div className="h-full rounded-full bg-gradient-to-r from-cyan-400 to-blue-500" style={{ width: `${desk.integrity}%` }} /></div></div>
        <div className="neu-inset p-5"><div className="text-[10px] font-extrabold tracking-[0.16em] text-[#64748B]">CURRENT REGISTER</div><div className="mt-3 flex items-end justify-between"><div><div className="font-mono-data text-4xl font-extrabold">{items.length}</div><div className="text-xs font-semibold text-[#475569]">preserved evidence items</div></div><span className="material-symbols-outlined text-4xl text-[#2563EB]">database</span></div></div>
      </div>
    </section>

    <section className="neu-card p-6"><div className="flex flex-col gap-3 border-b border-slate-200/80 pb-4 sm:flex-row sm:items-end sm:justify-between"><div><div className="text-[10px] font-extrabold tracking-[0.16em] text-[#64748B]">EVIDENCE LEDGER</div><h2 className="mt-1 text-lg font-extrabold tracking-tight">Latest preservation events</h2></div><button onClick={() => onNavigate('registry')} className="text-left text-xs font-extrabold text-[#2563EB] hover:underline">View complete register →</button></div><div className="mt-2 divide-y divide-slate-200/70">{desk.newest.map((item, index) => <button key={item.evidenceId} onClick={() => onSelectEvidence(item.evidenceId)} className="group grid w-full grid-cols-[2.5rem_minmax(0,1fr)_auto] items-center gap-3 py-3.5 text-left hover:bg-white/45"><span className="font-mono-data text-xs font-bold text-[#94A3B8]">{String(index + 1).padStart(2, '0')}</span><span className="min-w-0"><span className="block truncate text-sm font-extrabold">{item.fileName}</span><span className="block font-mono-data text-[10px] text-[#64748B]">{item.fileType} · {item.evidenceId}</span></span><span className="flex items-center gap-3"><span className="hidden text-xs font-bold text-[#475569] sm:block">{shortDate(item.uploadedAt)}</span><span className="material-symbols-outlined text-[#94A3B8] group-hover:text-[#2563EB]">north_east</span></span></button>)}{!loading && !desk.newest.length && <div className="py-12 text-center text-sm font-semibold text-[#64748B]">The evidence ledger is empty.</div>}</div></section>
  </div>;
};
