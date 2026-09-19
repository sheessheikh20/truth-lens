import React, { useEffect, useState } from 'react';
import {
  fetchEvidenceDetail,
  triggerEvidenceAnalysis,
  reVerifyIntegrity,
  askEvidenceQuestion,
  fetchPdfReportUrl,
} from '../services/api';
import { EvidenceRecord } from '../types/evidence';
import { IntegrityBadge } from '../components/IntegrityBadge';
import { ConfidenceGauge } from '../components/ConfidenceGauge';
import { ForensicVerificationPanel } from '../components/ForensicVerificationPanel';

interface EvidenceDetailPageProps {
  evidenceId: string;
  onBack: () => void;
}

export const EvidenceDetailPage: React.FC<EvidenceDetailPageProps> = ({ evidenceId, onBack }) => {
  const [evidence, setEvidence] = useState<EvidenceRecord | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [analyzing, setAnalyzing] = useState<boolean>(false);
  const [verifying, setVerifying] = useState<boolean>(false);
  const [verifyResult, setVerifyResult] = useState<any | null>(null);

  const [question, setQuestion] = useState<string>('');
  const [asking, setAsking] = useState<boolean>(false);
  const [assistantResponse, setAssistantResponse] = useState<string | null>(null);

  const loadData = async () => {
    setLoading(true);
    try {
      const data = await fetchEvidenceDetail(evidenceId);
      setEvidence(data);
    } catch (err) {
      console.error('Failed to load evidence detail:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, [evidenceId]);

  const handleAnalyze = async () => {
    setAnalyzing(true);
    try {
      const updated = await triggerEvidenceAnalysis(evidenceId);
      setEvidence(updated);
    } catch (err) {
      console.error('Analysis failed:', err);
    } finally {
      setAnalyzing(false);
    }
  };

  const handleVerifyIntegrity = async () => {
    setVerifying(true);
    try {
      const res = await reVerifyIntegrity(evidenceId);
      setVerifyResult(res);
    } catch (err) {
      console.error('Integrity verification failed:', err);
    } finally {
      setVerifying(false);
    }
  };

  const handleAskAssistant = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;
    setAsking(true);
    setAssistantResponse(null);
    try {
      const res = await askEvidenceQuestion(evidenceId, question);
      setAssistantResponse(res.answer || res.explanation || JSON.stringify(res));
    } catch (err: any) {
      setAssistantResponse(`Error querying assistant: ${err.message}`);
    } finally {
      setAsking(false);
    }
  };

  if (loading) {
    return (
      <div className="py-24 text-center font-sans text-sm text-[#475569]">
        Loading evidence analysis details...
      </div>
    );
  }

  if (!evidence) {
    return (
      <div className="p-8 text-center font-sans text-sm text-[#DC2626] space-y-4">
        <div>Evidence record not found.</div>
        <button onClick={onBack} className="neu-button px-5 py-2.5 text-xs text-[#2563EB]">
          Return to Evidence Registry
        </button>
      </div>
    );
  }

  const pdfUrl = fetchPdfReportUrl(evidenceId);
  const mediaUrl = `http://127.0.0.1:8000/api/evidence/${evidenceId}/file`;
  const fileTypeStr = (evidence.mimeType || evidence.fileType || '').toLowerCase();
  const isImage = fileTypeStr.includes('image');
  const isVideo = fileTypeStr.includes('video');
  const isAudio = fileTypeStr.includes('audio');

  const metadataObj = evidence.metadata || {};
  const gpsLocation = metadataObj.gps || metadataObj.location || 'Not embedded in this evidence';
  const c2paDetails = evidence.c2paDetails || metadataObj.c2paDetails || {};
  const c2paVerified = evidence.provenanceStatus === 'SIGNATURE_VALID' && c2paDetails.signature_valid === true;
  const c2paSignatureStatus = c2paDetails.signature_valid === true ? 'VALID' : c2paDetails.signature_valid === false ? 'INVALID' : 'UNVERIFIED';
  const c2paBindingStatus = c2paDetails.content_binding_valid === true ? 'VALID' : c2paDetails.content_binding_valid === false ? 'INVALID' : 'UNVERIFIED';
  const c2paSigner = c2paDetails.signer || c2paDetails.issuer || 'Not available';

  return (
    <div className="w-full space-y-6 font-sans text-[#0F172A] relative z-10 pb-12">
      {/* Top Header Controls */}
      <div className="neu-card p-6 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div className="flex items-center gap-4">
          <button
            onClick={onBack}
            className="neu-button p-2.5 text-[#475569] hover:text-[#2563EB] transition-colors"
          >
            <span className="material-symbols-outlined text-lg">arrow_back</span>
          </button>
          <div>
            <div className="flex items-center gap-2 text-sm font-extrabold text-[#0F172A]">
              <span>{evidence.fileName}</span>
              <span className="text-[#475569]">•</span>
              <span className="text-[#2563EB]">{evidence.modalityCategory || evidence.fileType}</span>
            </div>
            <div className="text-xs text-[#475569] font-mono-data mt-0.5">{evidence.evidenceId}</div>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3 w-full sm:w-auto">
          <button
            onClick={handleAnalyze}
            disabled={analyzing}
            className="flex-1 sm:flex-none bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-xs px-4 py-3 rounded-2xl shadow-md transition-all flex items-center justify-center gap-2 disabled:opacity-50"
          >
            {analyzing ? (
              <span>Analyzing...</span>
            ) : (
              <>
                <span className="material-symbols-outlined text-base">play_arrow</span>
                <span>Re-Analyze</span>
              </>
            )}
          </button>

          <a
            href={pdfUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="flex-1 sm:flex-none neu-button text-[#2563EB] font-extrabold text-xs px-4 py-3 flex items-center justify-center gap-2 text-center"
          >
            <span className="material-symbols-outlined text-base">picture_as_pdf</span>
            <span>PDF Report</span>
          </a>
        </div>
      </div>

      {/* 3 SEPARATE PANELS: FORENSIC RESULT, DATASET REFERENCE & BENCHMARK RESULT */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* PANEL 1: FORENSIC RESULT (Actual Model Output) */}
        <div className="lg:col-span-6 space-y-6">
          <div className="neu-card p-4 text-xs font-extrabold text-[#2563EB] tracking-wider uppercase flex items-center gap-2">
            <span className="material-symbols-outlined text-lg">science</span>
            <span>TRUTHLENS FORENSIC RESULT</span>
          </div>

          <ConfidenceGauge
            score={evidence.forensicRiskScore}
            level={evidence.forensicRiskLevel}
            aiScore={evidence.aiScore}
            forensicScore={evidence.forensicScore}
          />
        </div>

        {/* PANEL 2 & 3: DATASET REFERENCE & BENCHMARK RESULT */}
        <div className="lg:col-span-6 space-y-6">
          <div className="neu-card p-4 text-xs font-extrabold text-[#059669] tracking-wider uppercase flex items-center gap-2">
            <span className="material-symbols-outlined text-lg">dataset</span>
            <span>DATASET REFERENCE & BENCHMARK EVALUATION</span>
          </div>

          <div className="neu-card p-6 space-y-5 shadow-sm">
            {/* Known Class */}
            <div className="flex justify-between items-center border-b border-slate-200/80 pb-3">
              <span className="text-xs font-extrabold text-[#475569]">KNOWN CLASS</span>
              {evidence.demoReferenceMatch ? (
                <span className={`neu-pill px-3.5 py-1 text-xs font-extrabold ${
                  evidence.demoGroundTruth === 'AUTHENTIC' ? 'text-emerald-700 bg-emerald-50' : 'text-rose-700 bg-rose-50'
                }`}>
                  {evidence.demoGroundTruth}
                </span>
              ) : (
                <span className="neu-pill px-3 py-1 text-xs font-bold text-slate-500">
                  UNINDEXED ASSET
                </span>
              )}
            </div>

            <div className="space-y-3 font-sans text-xs">
              <div className="grid grid-cols-2 gap-3">
                <div className="neu-inset p-3 space-y-1">
                  <div className="text-[10px] font-bold text-[#475569]">REFERENCE MATCH</div>
                  <div className="font-extrabold text-[#0F172A]">
                    {evidence.demoReferenceMatch ? 'YES' : 'NO'}
                  </div>
                </div>

                <div className="neu-inset p-3 space-y-1">
                  <div className="text-[10px] font-bold text-[#475569]">SAMPLE ID (OPAQUE TOKEN)</div>
                  <div className="font-mono-data text-xs font-bold text-[#2563EB] truncate">
                    {evidence.demoSampleId || 'N/A'}
                  </div>
                </div>
              </div>

              <div className="neu-inset p-3 space-y-1">
                <div className="text-[10px] font-bold text-[#475569]">EXACT FILE SHA-256 MATCH</div>
                <div className="font-extrabold text-[#059669]">
                  {evidence.exactFileMatch ? 'YES (SHA-256 Verified)' : 'NO (Byte Mismatch / External File)'}
                </div>
              </div>

              {/* PANEL 3: BENCHMARK RESULT */}
              {evidence.benchmarkResult && (
                <div className="neu-inset p-3.5 space-y-1 bg-cyan-500/10 border border-cyan-400/30">
                  <div className="text-[10px] font-extrabold text-[#2563EB]">BENCHMARK RESULT</div>
                  <div className={`text-xs font-black tracking-wider ${
                    evidence.benchmarkResult.includes('TRUE') ? 'text-emerald-700' : 
                    evidence.benchmarkResult.includes('FALSE') ? 'text-rose-700' : 'text-amber-700'
                  }`}>
                    {evidence.benchmarkResult}
                  </div>
                </div>
              )}

            </div>
          </div>
        </div>
      </div>

      {/* 5-Point Forensic Verification Scorecard */}
      <ForensicVerificationPanel
        findings={evidence.findings}
        analysisStatus={evidence.analysisStatus}
        aiScore={evidence.aiScore}
        forensicScore={evidence.forensicScore}
        fileType={evidence.fileType}
        provenanceStatus={evidence.provenanceStatus}
      />

      {/* Live Media Player */}
      <div className="neu-card p-6 space-y-4">
        <div className="flex justify-between items-center border-b border-slate-200/80 pb-3">
          <h2 className="text-sm font-extrabold text-[#0F172A]">Live Media Player & Ingestion Inspection</h2>
          <IntegrityBadge status={evidence.integrityStatus} verified={verifyResult?.status === 'VERIFIED'} />
        </div>

        <div className="neu-inset p-4 flex justify-center items-center min-h-64">
          {isImage && (
            <img
              src={mediaUrl}
              alt={evidence.fileName}
              className="max-h-80 rounded-2xl border border-white shadow-md object-contain"
            />
          )}

          {isVideo && (
            <div className="w-full">
              <video
                src={mediaUrl}
                controls
                className="w-full max-h-80 rounded-2xl border border-white shadow-md bg-black/10"
              />
            </div>
          )}

          {isAudio && (
            <div className="w-full space-y-4 p-4 text-center">
              <div className="p-6 bg-cyan-500/10 rounded-2xl border border-cyan-400/30 flex items-center justify-center gap-3">
                <span className="material-symbols-outlined text-cyan-600 text-4xl animate-pulse">equalizer</span>
                <span className="text-base font-extrabold text-[#0F172A]">{evidence.fileName}</span>
              </div>
              <audio src={mediaUrl} controls className="w-full" />
            </div>
          )}

          {!isImage && !isVideo && !isAudio && (
            <div className="text-center p-8 space-y-2">
              <span className="material-symbols-outlined text-[#2563EB] text-5xl">description</span>
              <div className="font-extrabold text-base text-[#0F172A]">{evidence.fileName}</div>
              <div className="text-xs text-[#475569]">{evidence.mimeType}</div>
            </div>
          )}
        </div>
      </div>

      {/* Technical Attributes Grid */}
      <div className="neu-card p-6 space-y-4">
        <h2 className="text-sm font-extrabold text-[#0F172A] border-b border-slate-200/80 pb-3">Evidence Technical Attributes, C2PA Creds & Location</h2>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs font-sans">
          <div className="neu-inset p-4 space-y-2">
            <div className="text-[10px] text-[#2563EB] font-extrabold tracking-wider uppercase flex items-center gap-1.5">
              <span className="material-symbols-outlined text-sm">verified_user</span>
              <span>C2PA MANIFEST & CREDS</span>
            </div>
            <div className="font-extrabold text-[#0F172A] text-xs truncate">
              {evidence.provenanceStatus || 'NO_C2PA_MANIFEST'}
            </div>
            <div className="text-[11px] text-[#475569]">
              Signing Authority: <span className={`font-bold ${c2paVerified ? 'text-[#059669]' : 'text-[#64748B]'}`}>{c2paSigner}</span>
            </div>
            <div className="grid grid-cols-2 gap-2 text-[10px]">
              <div className="rounded-xl border border-slate-200 bg-white/50 px-2 py-1.5">
                <span className="block text-[#64748B]">SIGNATURE</span>
                <span className={`font-extrabold ${c2paSignatureStatus === 'VALID' ? 'text-[#059669]' : c2paSignatureStatus === 'INVALID' ? 'text-[#DC2626]' : 'text-[#64748B]'}`}>{c2paSignatureStatus}</span>
              </div>
              <div className="rounded-xl border border-slate-200 bg-white/50 px-2 py-1.5">
                <span className="block text-[#64748B]">CONTENT BINDING</span>
                <span className={`font-extrabold ${c2paBindingStatus === 'VALID' ? 'text-[#059669]' : c2paBindingStatus === 'INVALID' ? 'text-[#DC2626]' : 'text-[#64748B]'}`}>{c2paBindingStatus}</span>
              </div>
            </div>
          </div>

          <div className="neu-inset p-4 space-y-2">
            <div className="text-[10px] text-[#059669] font-extrabold tracking-wider uppercase flex items-center gap-1.5">
              <span className="material-symbols-outlined text-sm">lock</span>
              <span>FILE INTEGRITY STATUS</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="font-extrabold text-emerald-700 text-xs">
                {evidence.integrityStatus === 'VERIFIED' ? 'VERIFIED (Intact)' : 'COMPROMISED'}
              </span>
              <button
                onClick={handleVerifyIntegrity}
                disabled={verifying}
                className="neu-button px-2 py-1 text-[10px] text-[#2563EB] font-bold disabled:opacity-50"
              >
                {verifying ? 'Checking...' : 'Re-Verify Hash'}
              </button>
            </div>
            <div className="text-[11px] text-[#475569]">
              MIME: <span className="font-bold text-[#0F172A]">{evidence.mimeType}</span> ({evidence.fileSize ? `${(evidence.fileSize / 1024).toFixed(1)} KB` : 'N/A'})
            </div>
          </div>

          <div className="neu-inset p-4 space-y-2">
            <div className="text-[10px] text-cyan-600 font-extrabold tracking-wider uppercase flex items-center gap-1.5">
              <span className="material-symbols-outlined text-sm">location_on</span>
              <span>PROVISION LOCATION & GPS</span>
            </div>
            <div className="font-extrabold text-[#0F172A] text-xs truncate">
              {gpsLocation}
            </div>
            <div className="text-[11px] text-[#475569]">
              Ingested At: <span className="font-bold text-[#0F172A]">{evidence.uploadedAt}</span>
            </div>
          </div>

          <div className="neu-inset p-4 space-y-1 md:col-span-3">
            <div className="text-[10px] text-[#475569] font-bold">SHA-256 IMMUTABLE DIGEST FINGERPRINT</div>
            <div className="font-mono-data text-xs font-bold text-[#059669] break-all">{evidence.sha256}</div>
          </div>
        </div>
      </div>

      {/* Forensic Assistant */}
      <div className="neu-card p-6 space-y-4">
        <div>
          <h2 className="text-sm font-extrabold text-[#0F172A]">Forensic Assistant</h2>
          <p className="text-xs text-[#475569]">Ask questions about this evidence analysis</p>
        </div>

        <form onSubmit={handleAskAssistant} className="flex gap-3">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about this evidence..."
            className="flex-1 neu-inset px-4 py-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]"
          />
          <button
            type="submit"
            disabled={asking || !question.trim()}
            className="bg-[#2563EB] text-white font-extrabold text-xs px-6 py-3 rounded-2xl hover:bg-[#1D4ED8] transition-colors disabled:opacity-50 shadow-md"
          >
            {asking ? 'Asking...' : 'Ask'}
          </button>
        </form>

        {assistantResponse && (
          <div className="neu-inset p-4 space-y-1 text-xs">
            <div className="font-extrabold text-[#2563EB]">Assistant Response:</div>
            <div className="text-[#0F172A] leading-relaxed whitespace-pre-wrap">{assistantResponse}</div>
          </div>
        )}
      </div>
    </div>
  );
};
