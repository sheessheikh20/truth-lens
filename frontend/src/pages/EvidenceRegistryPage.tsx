import React, { useEffect, useState } from 'react';
import { fetchEvidenceList } from '../services/api';
import { EvidenceRecord } from '../types/evidence';
import { VerdictBadge } from '../components/VerdictBadge';
import { IntegrityBadge } from '../components/IntegrityBadge';

interface EvidenceRegistryPageProps {
  onSelectEvidence: (id: string) => void;
  onNavigateUpload: () => void;
  searchQuery?: string;
}

export const EvidenceRegistryPage: React.FC<EvidenceRegistryPageProps> = ({
  onSelectEvidence,
  onNavigateUpload,
  searchQuery = '',
}) => {
  const [evidenceList, setEvidenceList] = useState<EvidenceRecord[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [searchTerm, setSearchTerm] = useState<string>(searchQuery);
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');

  useEffect(() => {
    setSearchTerm(searchQuery);
  }, [searchQuery]);

  useEffect(() => {
    fetchEvidenceList()
      .then((data) => setEvidenceList(data))
      .catch((err) => console.error('Failed to fetch evidence registry:', err))
      .finally(() => setLoading(false));
  }, []);

  const filteredList = evidenceList.filter((item) => {
    const matchesSearch =
      item.fileName.toLowerCase().includes(searchTerm.toLowerCase()) ||
      item.evidenceId.toLowerCase().includes(searchTerm.toLowerCase()) ||
      (item.mimeType && item.mimeType.toLowerCase().includes(searchTerm.toLowerCase()));

    const matchesCategory =
      selectedCategory === 'ALL' ||
      (item.modalityCategory && item.modalityCategory.toUpperCase() === selectedCategory);

    return matchesSearch && matchesCategory;
  });

  return (
    <div className="space-y-6 font-sans text-[#0F172A] relative z-10">
      {/* Header Bar */}
      <div className="neu-card p-6 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-2xl font-extrabold tracking-tight text-[#0F172A]">Scan History</h1>
          <p className="text-sm text-[#475569] mt-0.5 font-medium">Media files checked for manipulation, deepfake indicators, and tampering</p>
        </div>

        <button
          onClick={onNavigateUpload}
          className="bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm px-5 py-2.5 rounded-2xl flex items-center gap-2 shadow-md transition-all transform hover:-translate-y-0.5"
        >
          <span className="material-symbols-outlined text-lg">add</span>
          <span>Check a file</span>
        </button>
      </div>

      {/* Filter & Search Controls */}
      <div className="neu-card p-5 flex flex-col md:flex-row gap-4 items-center justify-between">
        <div className="relative w-full md:w-80 neu-inset h-10 px-3 flex items-center">
          <span className="material-symbols-outlined text-[#64748B] text-lg mr-2">search</span>
          <input
            type="text"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            placeholder="Search checked files..."
            className="w-full bg-transparent border-none text-[#0F172A] font-sans text-sm focus:outline-none placeholder-[#64748B]"
          />
        </div>

        <div className="flex items-center gap-2 w-full md:w-auto overflow-x-auto text-xs py-1">
          <span className="text-[#475569] text-xs font-extrabold mr-1">Filter:</span>
          {['ALL', 'IMAGE', 'VIDEO', 'AUDIO', 'OFFICE_DOCUMENT', 'SPREADSHEET', 'ARCHIVE', 'TEXT'].map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`px-3.5 py-1.5 text-xs font-bold transition-all whitespace-nowrap ${
                selectedCategory === cat
                  ? 'neu-pill-active'
                  : 'neu-pill text-[#475569] hover:text-[#0F172A]'
              }`}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      {/* Evidence Table */}
      <div className="neu-card p-6 space-y-4">
        {loading ? (
          <div className="py-16 text-center text-sm font-semibold text-[#475569]">Loading checked files...</div>
        ) : filteredList.length === 0 ? (
          <div className="py-16 text-center text-sm font-semibold text-[#475569]">No checked files found.</div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-slate-200/80 text-[#475569] font-bold">
                  <th className="py-3 px-4">File Name</th>
                  <th className="py-3 px-4">Modality</th>
                  <th className="py-3 px-4">Risk Score</th>
                  <th className="py-3 px-4">Verdict</th>
                  <th className="py-3 px-4">Integrity</th>
                  <th className="py-3 px-4 text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200/60">
                {filteredList.map((item) => (
                  <tr
                    key={item.evidenceId}
                    onClick={() => onSelectEvidence(item.evidenceId)}
                    className="hover:bg-white/60 cursor-pointer transition-colors"
                  >
                    <td className="py-4 px-4">
                      <div className="font-extrabold text-[#0F172A]">{item.fileName}</div>
                      <div className="text-xs text-[#475569] font-mono-data">{item.evidenceId}</div>
                    </td>
                    <td className="py-4 px-4 font-bold text-[#2563EB]">{item.modalityCategory || item.fileType}</td>
                    <td className="py-4 px-4 font-extrabold text-[#0F172A] font-mono-data">
                      {item.forensicRiskScore !== null && item.forensicRiskScore !== undefined
                        ? `${item.forensicRiskScore} / 100`
                        : 'N/A'}
                    </td>
                    <td className="py-4 px-4">
                      <VerdictBadge verdict={item.verdict} riskLevel={item.forensicRiskLevel} />
                    </td>
                    <td className="py-4 px-4">
                      <IntegrityBadge status={item.integrityStatus} verified={item.integrityStatus === 'VERIFIED'} />
                    </td>
                    <td className="py-4 px-4 text-right">
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          onSelectEvidence(item.evidenceId);
                        }}
                        className="neu-button px-4 py-1.5 text-xs text-[#2563EB]"
                      >
                        Inspect
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};
