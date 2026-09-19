import React, { useState, useEffect } from 'react';
import { uploadEvidenceFile, triggerEvidenceAnalysis, fetchEvidenceList } from '../services/api';
import { EvidenceRecord } from '../types/evidence';
import { VerdictBadge } from '../components/VerdictBadge';
import { AnalysisProgressPopup } from '../components/AnalysisProgressPopup';
import { ForensicSentinel } from '../components/ForensicSentinel';

interface UploadPageProps {
  onSelectEvidence: (id: string) => void;
}

export const UploadPage: React.FC<UploadPageProps> = ({ onSelectEvidence }) => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [filePreviewUrl, setFilePreviewUrl] = useState<string | null>(null);
  const [recentUploads, setRecentUploads] = useState<EvidenceRecord[]>([]);
  const [error, setError] = useState<string | null>(null);

  // Popup/simulation state
  const [showPopup, setShowPopup] = useState(false);
  const [analyzedEvidenceId, setAnalyzedEvidenceId] = useState<string | null>(null);
  const [analysisState, setAnalysisState] = useState<'processing' | 'success' | 'error'>('processing');

  const loadRecentUploads = () => {
    fetchEvidenceList()
      .then((data) => setRecentUploads(data.slice(0, 4)))
      .catch((err) => console.error('Failed to load recent uploads:', err));
  };

  useEffect(() => {
    loadRecentUploads();
  }, []);

  useEffect(() => {
    if (selectedFile) {
      const url = URL.createObjectURL(selectedFile);
      setFilePreviewUrl(url);
      return () => URL.revokeObjectURL(url);
    } else {
      setFilePreviewUrl(null);
    }
  }, [selectedFile]);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setSelectedFile(e.target.files[0]);
      setError(null);
      setAnalyzedEvidenceId(null);
      setAnalysisState('processing');
    }
  };

  const handleUploadAndAnalyze = async () => {
    if (!selectedFile) return;

    // Show popup immediately — simulation starts
    setShowPopup(true);
    setError(null);
    setAnalysisState('processing');

    try {
      const rec = await uploadEvidenceFile(selectedFile);
      const updated = await triggerEvidenceAnalysis(rec.evidenceId);
      setAnalyzedEvidenceId(updated.evidenceId);
      setAnalysisState('success');
      loadRecentUploads();
    } catch (err: any) {
      setAnalyzedEvidenceId(null);
      setError(err.message || 'Upload & Analysis failed');
      setAnalysisState('error');
    }
  };

  // Called when user clicks "View Evidence Report" in popup
  const handlePopupComplete = () => {
    setShowPopup(false);
    if (analyzedEvidenceId) {
      onSelectEvidence(analyzedEvidenceId);
    }
  };

  const handlePopupClose = () => {
    setShowPopup(false);
  };

  const renderFilePreview = () => {
    if (!selectedFile || !filePreviewUrl) return null;
    const type = selectedFile.type.toLowerCase();
    const isImage = type.startsWith('image/');
    const isVideo = type.startsWith('video/');
    const isAudio = type.startsWith('audio/');

    return (
      <div className="neu-inset p-5 space-y-4">
        <div className="flex justify-between items-center text-xs font-bold text-[#475569]">
          <span>MEDIA PREVIEW</span>
          <span className="neu-pill px-3 py-1 text-[11px] text-[#2563EB]">{selectedFile.type || 'DOCUMENT'}</span>
        </div>

        {isImage && (
          <div className="flex justify-center">
            <img src={filePreviewUrl} alt="Selected media" className="max-h-72 rounded-2xl border border-white shadow-md object-contain" />
          </div>
        )}

        {isVideo && (
          <div className="flex justify-center">
            <video src={filePreviewUrl} controls className="w-full max-h-80 rounded-2xl border border-white shadow-md bg-black/10" />
          </div>
        )}

        {isAudio && (
          <div className="space-y-3">
            <div className="p-4 bg-cyan-500/10 rounded-2xl border border-cyan-400/30 flex items-center justify-center gap-3">
              <span className="material-symbols-outlined text-cyan-600 text-3xl animate-pulse">equalizer</span>
              <span className="text-sm font-extrabold text-[#0F172A]">{selectedFile.name}</span>
            </div>
            <audio src={filePreviewUrl} controls className="w-full" />
          </div>
        )}

        {!isImage && !isVideo && !isAudio && (
          <div className="p-6 bg-slate-100/60 rounded-2xl border border-slate-200 text-center space-y-2">
            <span className="material-symbols-outlined text-[#2563EB] text-4xl">description</span>
            <div className="font-extrabold text-sm text-[#0F172A]">{selectedFile.name}</div>
            <div className="text-xs text-[#475569]">{(selectedFile.size / 1024).toFixed(1)} KB</div>
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="w-full space-y-6 font-sans text-[#0F172A] relative z-10">
      <ForensicSentinel />
      {/* Analysis Progress Popup — shown when analyze is clicked */}
      {showPopup && selectedFile && (
        <AnalysisProgressPopup
          fileName={selectedFile.name}
          analysisState={analysisState}
          errorMessage={error}
          onComplete={handlePopupComplete}
          onClose={handlePopupClose}
        />
      )}

      {/* Header */}
      <div className="neu-card p-6 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 relative overflow-hidden">
        <div className="absolute inset-x-0 top-0 h-1 bg-gradient-to-r from-cyan-400 via-blue-600 to-indigo-500" />
        <div>
          <div className="mb-2 flex items-center gap-2 text-[10px] font-extrabold tracking-[0.16em] text-[#2563EB]">
            <span className="material-symbols-outlined text-sm">shield</span>
            MEDIA AUTHENTICITY CHECK
          </div>
          <h1 className="text-2xl font-extrabold tracking-tight text-[#0F172A]">Is this media authentic?</h1>
          <p className="text-sm text-[#475569] mt-0.5 font-medium">Check an image, video, or audio file for manipulation, deepfake indicators, and tampering signals.</p>
        </div>
        <span className="neu-pill px-4 py-1.5 text-xs font-extrabold text-[#2563EB] shrink-0">MEDIA CHECK</span>
      </div>

      {error && (
        <div className="p-4 rounded-2xl bg-rose-500/10 border border-rose-400/40 text-[#DC2626] text-xs font-bold flex items-center justify-between shadow-xs">
          <div className="flex items-center gap-3">
            <span className="material-symbols-outlined text-xl">error</span>
            <span>{error}</span>
          </div>
          <button onClick={() => setError(null)} className="text-xs underline hover:text-rose-800">Dismiss</button>
        </div>
      )}

      {/* 2-Column Upload Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Drop Zone + Preview + Analyze Button */}
        <div className="lg:col-span-7 space-y-6">
          <div className="neu-card p-6 space-y-6">
            {/* File Drop Zone */}
            <div className="neu-inset p-8 text-center relative cursor-pointer group transition-all border border-white/70 hover:border-blue-200/80">
              <input
                type="file"
                accept="image/*,video/*,audio/*"
                onChange={handleFileChange}
                className="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-20"
              />
              <div className="space-y-4 pointer-events-none">
                <div className="w-16 h-16 rounded-2xl bg-gradient-to-r from-cyan-500 to-blue-600 text-white flex items-center justify-center mx-auto transform group-hover:scale-105 transition-transform">
                  <span className="material-symbols-outlined text-3xl">cloud_upload</span>
                </div>
                <div>
                  <div className="text-base font-extrabold text-[#0F172A]">
                    {selectedFile ? selectedFile.name : 'Drop a file here or click to choose'}
                  </div>
                  <div className="text-xs font-medium text-[#475569] mt-1">
                    {selectedFile
                      ? `${(selectedFile.size / 1024).toFixed(1)} KB — ${selectedFile.type || 'Unknown type'}`
                      : 'Supports JPG, PNG, MP4, MOV, WAV, and MP3 up to 500MB'}
                  </div>
                </div>
              </div>
            </div>

            <div className="grid grid-cols-3 gap-2 text-[10px] font-bold text-[#64748B]">
              {[
                ['01', 'Verify media format'],
                ['02', 'Check file integrity'],
                ['03', 'Detect manipulation'],
              ].map(([number, label]) => (
                <div key={number} className="rounded-xl border border-white/80 bg-white/35 px-3 py-2">
                  <span className="mr-1 font-mono-data text-[#2563EB]">{number}</span>{label}
                </div>
              ))}
            </div>

            {/* Preview */}
            {renderFilePreview()}

            {/* Analyze Button — only shown when file selected */}
            {selectedFile && (
              <button
                onClick={handleUploadAndAnalyze}
                className="w-full bg-gradient-to-r from-cyan-500 via-blue-600 to-indigo-600 hover:opacity-95 text-white font-extrabold text-sm py-4 rounded-2xl shadow-lg transition-all flex items-center justify-center gap-2"
              >
                <span className="material-symbols-outlined text-xl">rocket_launch</span>
                <span>Check for deepfake or tampering</span>
              </button>
            )}
          </div>
        </div>

        {/* Right: Guidelines + Recent Evidence */}
        <div className="lg:col-span-5 space-y-6">
          <div className="neu-card p-6 space-y-4">
            <h2 className="text-base font-extrabold text-[#0F172A] border-b border-slate-200/80 pb-3">What TruthLens checks</h2>
            <div className="space-y-3 text-xs text-[#475569]">
              <div className="neu-inset p-3.5 flex items-start gap-3">
                <span className="material-symbols-outlined text-[#2563EB] text-xl shrink-0">verified</span>
                <div>
                  <div className="font-bold text-[#0F172A]">Magic-Byte MIME Verification</div>
                  <div>Headers are inspected independently of file extension to detect format spoofing.</div>
                </div>
              </div>
              <div className="neu-inset p-3.5 flex items-start gap-3">
                <span className="material-symbols-outlined text-[#059669] text-xl shrink-0">enhanced_encryption</span>
                <div>
                  <div className="font-bold text-[#0F172A]">Cryptographic SHA-256 Digest</div>
                  <div>A SHA-256 fingerprint confirms whether the uploaded file changes after it is checked.</div>
                </div>
              </div>
              <div className="neu-inset p-3.5 flex items-start gap-3">
                <span className="material-symbols-outlined text-cyan-600 text-xl shrink-0">psychology</span>
                <div>
                  <div className="font-bold text-[#0F172A]">Vision Transformer + Forensic Signals</div>
                  <div>For images, ViT-B/16 examines learned deepfake patterns alongside ELA, FFT, metadata, face, and C2PA checks. If its local model is unavailable, the result states that clearly.</div>
                </div>
              </div>
            </div>
          </div>

          <div className="neu-card p-6 space-y-4">
            <h2 className="text-base font-extrabold text-[#0F172A] border-b border-slate-200/80 pb-3">Recent media checks</h2>
            {recentUploads.length === 0 ? (
              <div className="text-xs text-[#475569]">No media checks yet.</div>
            ) : (
              <div className="space-y-2.5">
                {recentUploads.map((item) => (
                  <div
                    key={item.evidenceId}
                    onClick={() => onSelectEvidence(item.evidenceId)}
                    className="neu-inset p-3 flex items-center justify-between hover:bg-white/80 cursor-pointer transition-colors"
                  >
                    <div className="truncate mr-2">
                      <div className="font-extrabold text-xs text-[#0F172A] truncate">{item.fileName}</div>
                      <div className="text-[10px] text-[#475569] font-mono-data">{item.evidenceId}</div>
                    </div>
                    <VerdictBadge verdict={item.verdict} riskLevel={item.forensicRiskLevel} />
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
