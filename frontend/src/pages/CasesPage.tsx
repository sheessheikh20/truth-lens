import React, { useEffect, useState } from 'react';
import { fetchCasesList, createCaseDossier } from '../services/api';
import { CaseRecord } from '../types/evidence';

interface CasesPageProps {
  onSelectEvidence: (id: string) => void;
}

export const CasesPage: React.FC<CasesPageProps> = ({ onSelectEvidence }) => {
  const [cases, setCases] = useState<CaseRecord[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [showCreateModal, setShowCreateModal] = useState<boolean>(false);

  // New Case Form
  const [newTitle, setNewTitle] = useState<string>('');
  const [newDesc, setNewDesc] = useState<string>('');
  const [newInvestigator, setNewInvestigator] = useState<string>('Investigator');
  const [creating, setCreating] = useState<boolean>(false);

  const loadCases = async () => {
    setLoading(true);
    try {
      const data = await fetchCasesList();
      setCases(data);
    } catch (err) {
      console.error('Failed to load cases:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadCases();
  }, []);

  const handleCreateCase = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;
    setCreating(true);
    try {
      await createCaseDossier(newTitle, newDesc, newInvestigator);
      setNewTitle('');
      setNewDesc('');
      setShowCreateModal(false);
      await loadCases();
    } catch (err) {
      console.error('Case creation failed:', err);
    } finally {
      setCreating(false);
    }
  };

  return (
    <div className="space-y-6 font-sans text-[#0F172A] relative z-10">
      {/* Header */}
      <div className="neu-card p-6 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-2xl font-extrabold tracking-tight text-[#0F172A]">Cases</h1>
          <p className="text-sm text-[#475569] mt-0.5 font-medium">Investigation cases and linked evidence items</p>
        </div>

        <button
          onClick={() => setShowCreateModal(true)}
          className="bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm px-5 py-2.5 rounded-2xl flex items-center gap-2 shadow-md transition-all transform hover:-translate-y-0.5"
        >
          <span className="material-symbols-outlined text-lg">add</span>
          <span>Create Case</span>
        </button>
      </div>

      {/* Cases Grid */}
      <div className="neu-card p-6 space-y-4">
        {loading ? (
          <div className="py-16 text-center text-sm font-semibold text-[#475569]">Loading cases...</div>
        ) : cases.length === 0 ? (
          <div className="py-16 text-center text-sm font-semibold text-[#475569]">No cases created yet.</div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {cases.map((c) => (
              <div key={c.caseId} className="neu-inset p-5 space-y-3 neu-card-hover cursor-pointer">
                <div className="flex justify-between items-start">
                  <span className="font-extrabold text-[#2563EB] text-xs font-mono-data">{c.caseId}</span>
                  <span className="neu-pill px-2.5 py-0.5 text-[10px] font-bold text-[#0284C7]">
                    {c.status || 'OPEN'}
                  </span>
                </div>
                <h3 className="font-extrabold text-[#0F172A] text-base leading-tight">{c.title}</h3>
                <p className="text-xs text-[#475569] line-clamp-2">{c.description || 'No description provided.'}</p>
                <div className="border-t border-slate-200/80 pt-3 text-xs text-[#475569] flex justify-between items-center font-medium">
                  <span>Investigator: {c.investigator || 'Investigator'}</span>
                  <span className="text-[#2563EB] font-extrabold">{c.evidenceIds ? c.evidenceIds.length : 0} Items</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Create Case Modal */}
      {showCreateModal && (
        <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-lg glass-panel p-6 space-y-5 border border-white">
            <div className="flex justify-between items-center border-b border-slate-200/80 pb-3">
              <h2 className="text-base font-extrabold text-[#2563EB]">Create Case Dossier</h2>
              <button onClick={() => setShowCreateModal(false)} className="text-[#475569] hover:text-[#DC2626]">
                <span className="material-symbols-outlined text-xl">close</span>
              </button>
            </div>

            <form onSubmit={handleCreateCase} className="space-y-4 text-xs font-sans">
              <div className="space-y-1.5">
                <label className="text-xs font-extrabold text-[#0F172A]">Case Title *</label>
                <input
                  type="text"
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  required
                  placeholder="e.g., Financial Deepfake Video Investigation"
                  className="w-full neu-inset p-3 text-[#0F172A] text-xs focus:outline-none focus:border-[#2563EB]"
                />
              </div>

              <div className="space-y-1.5">
                <label className="text-xs font-extrabold text-[#0F172A]">Description</label>
                <textarea
                  value={newDesc}
                  onChange={(e) => setNewDesc(e.target.value)}
                  rows={3}
                  placeholder="Case notes and investigation summary..."
                  className="w-full neu-inset p-3 text-[#0F172A] text-xs focus:outline-none focus:border-[#2563EB]"
                ></textarea>
              </div>

              <div className="space-y-1.5">
                <label className="text-xs font-extrabold text-[#0F172A]">Investigator</label>
                <input
                  type="text"
                  value={newInvestigator}
                  onChange={(e) => setNewInvestigator(e.target.value)}
                  className="w-full neu-inset p-3 text-[#0F172A] text-xs focus:outline-none focus:border-[#2563EB]"
                />
              </div>

              <div className="flex gap-3 pt-2">
                <button
                  type="submit"
                  disabled={creating}
                  className="flex-1 bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-xs py-3 rounded-2xl shadow-md transition-all disabled:opacity-50"
                >
                  {creating ? 'Creating Dossier...' : 'Create Case'}
                </button>
                <button
                  type="button"
                  onClick={() => setShowCreateModal(false)}
                  className="neu-button px-5 py-3 text-xs text-[#475569]"
                >
                  Cancel
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
