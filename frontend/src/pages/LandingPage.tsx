import React, { useState } from 'react';

interface LandingPageProps {
  onStartDemo: () => void;
  onLogin: () => void;
}

export const LandingPage: React.FC<LandingPageProps> = ({ onStartDemo, onLogin }) => {
  const [tilt, setTilt] = useState<{ x: number; y: number }>({ x: 0, y: 0 });
  const [isHovered, setIsHovered] = useState<boolean>(false);

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    setIsHovered(true);
    const rect = e.currentTarget.getBoundingClientRect();
    const x = ((e.clientX - rect.left) / rect.width - 0.5) * 24;
    const y = ((e.clientY - rect.top) / rect.height - 0.5) * -24;
    setTilt({ x, y });
  };

  const handleMouseLeave = () => {
    setIsHovered(false);
    setTilt({ x: 0, y: 0 });
  };

  return (
    <div className="bg-[#EBF4F9] text-[#0F172A] min-h-screen font-sans relative overflow-hidden selection:bg-blue-600 selection:text-white">
      {/* Floating 3D Spheres in Background */}
      <div className="absolute top-[8%] left-[6%] w-48 h-48 sphere-3d-white animate-orb-1 pointer-events-none z-0"></div>
      <div className="absolute top-[5%] right-[8%] w-60 h-60 sphere-3d-white animate-orb-2 pointer-events-none z-0"></div>
      <div className="absolute bottom-[10%] left-[4%] w-72 h-72 sphere-3d-white animate-orb-3 pointer-events-none z-0"></div>
      <div className="absolute bottom-[15%] right-[10%] w-52 h-52 sphere-3d-white animate-orb-1 pointer-events-none z-0"></div>

      {/* Top Navbar */}
      <header className="w-full glass-panel sticky top-0 z-50 rounded-none border-x-0 border-t-0 bg-white/75 backdrop-blur-2xl border-b border-white/90 shadow-xs">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <img src="/assets/truthlens-mark.svg" alt="TruthLens logo" className="h-10 w-10" />
            <span className="font-extrabold text-2xl tracking-tight text-[#0F172A]">TruthLens</span>
          </div>

          <nav className="hidden md:flex items-center gap-8 text-sm font-semibold text-[#475569]">
            <a href="#features" className="hover:text-[#2563EB] transition-colors">Capabilities</a>
            <a href="#workflow" className="hover:text-[#2563EB] transition-colors">Workflow</a>
            <a href="#security" className="hover:text-[#2563EB] transition-colors">Chain of Custody</a>
          </nav>

          <button
              onClick={onStartDemo}
              className="bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm px-6 py-2.5 rounded-2xl shadow-md transition-all transform hover:-translate-y-0.5"
            >
              Launch Evidence Review
            </button>
        </div>
      </header>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-6 pt-16 pb-20 grid grid-cols-1 lg:grid-cols-12 gap-12 items-center relative z-10">
        <div className="lg:col-span-7 space-y-6 text-left">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 neu-pill text-xs font-bold text-[#2563EB] shadow-xs">
            <span className="w-2.5 h-2.5 rounded-full bg-[#2563EB] animate-pulse"></span>
            <span>SIH PS-27 Digital Evidence Verification Platform</span>
          </div>

          <h1 className="text-4xl sm:text-6xl font-extrabold text-[#0F172A] tracking-tight leading-[1.15]">
            Next-Gen Digital Evidence <span className="shimmer-text-cyan">Verification Platform</span>
          </h1>

          <p className="text-lg text-[#475569] max-w-xl leading-relaxed font-medium">
            TruthLens combines multi-modal signal analysis, physical forensic signals, and SHA-256 cryptographic verification to deliver clear, court-admissible evidence reports.
          </p>

          <div className="flex flex-col sm:flex-row items-center gap-4 pt-2">
            <button
              onClick={onStartDemo}
              className="w-full sm:w-auto bg-gradient-to-r from-cyan-500 via-blue-600 to-indigo-600 text-white font-extrabold text-base px-8 py-4 rounded-2xl shadow-lg transition-all transform hover:-translate-y-1 flex items-center justify-center gap-3"
            >
              <span>Launch Evidence Review</span>
              <span className="material-symbols-outlined text-xl">arrow_forward</span>
            </button>
            <button
              onClick={onLogin}
              className="w-full sm:w-auto neu-button text-[#0F172A] font-bold text-base px-7 py-4 rounded-2xl hover:text-[#2563EB] transition-all"
            >
              Investigator Sign In
            </button>
          </div>
        </div>

        {/* CONTINUOUS 3D Floating Neumorphic + Glassmorphic Card Container */}
        <div
          className="lg:col-span-5 relative perspective-1000"
          onMouseMove={handleMouseMove}
          onMouseLeave={handleMouseLeave}
        >
          <div
            className={`glass-panel p-7 space-y-6 text-[#0F172A] transition-transform duration-300 ease-out border border-white ${
              !isHovered ? 'animate-3d-continuous' : ''
            }`}
            style={
              isHovered
                ? {
                    transform: `perspective(1000px) rotateX(${tilt.y}deg) rotateY(${tilt.x}deg) scale3d(1.03, 1.03, 1.03)`,
                  }
                : {}
            }
          >
            {/* Neumorphic Search Bar */}
            <div className="neu-inset px-4 py-2.5 flex items-center gap-3">
              <span className="material-symbols-outlined text-slate-400 text-lg">search</span>
              <span className="text-xs font-medium text-slate-400 font-mono-data">Search evidence file or hash...</span>
            </div>

            {/* Mockup Header */}
            <div className="flex justify-between items-center border-b border-slate-200/80 pb-4">
              <div className="flex items-center gap-3">
                <div className="w-11 h-11 rounded-2xl bg-cyan-50 text-[#0284C7] neu-inset flex items-center justify-center font-bold">
                  <span className="material-symbols-outlined text-xl">video_file</span>
                </div>
                <div>
                  <div className="font-extrabold text-base text-[#0F172A]">face_video_sample.mp4</div>
                  <div className="text-xs text-[#475569] font-mono-data">SHA-256: 994ca625f091...</div>
                </div>
              </div>
              <span className="neu-pill px-3.5 py-1.5 text-xs font-bold text-[#0284C7]">
                REVIEW REQUIRED
              </span>
            </div>

            {/* Score Meter Component Mockup */}
            <div className="neu-inset p-5 space-y-3">
              <div className="flex justify-between items-center text-xs font-mono-data">
                <span className="text-[#475569] font-bold">DEEPFAKE PROBABILITY</span>
                <span className="text-base font-extrabold text-[#DC2626]">80.0%</span>
              </div>
              <div className="w-full bg-slate-200/80 h-4 rounded-full overflow-hidden p-0.5 border border-white">
                <div className="h-full bg-gradient-to-r from-cyan-400 via-blue-500 to-rose-500 w-[80%] rounded-full relative">
                  <div className="absolute inset-0 bg-white/40 animate-pulse"></div>
                </div>
              </div>
              <div className="flex justify-between text-xs text-[#475569] font-mono-data">
                <span>Originality: 20.0%</span>
                <span>Risk: 42 / 100</span>
              </div>
            </div>

            {/* Signal Indicator Bars */}
            <div className="grid grid-cols-4 gap-2 pt-1">
              <div className="neu-inset p-2.5 text-center space-y-1">
                <div className="h-10 bg-slate-200/60 rounded-full relative overflow-hidden flex items-end">
                  <div className="w-full h-[85%] bg-cyan-500 rounded-full"></div>
                </div>
                <div className="text-[10px] font-bold text-[#475569]">ViT</div>
              </div>
              <div className="neu-inset p-2.5 text-center space-y-1">
                <div className="h-10 bg-slate-200/60 rounded-full relative overflow-hidden flex items-end">
                  <div className="w-full h-[65%] bg-blue-600 rounded-full"></div>
                </div>
                <div className="text-[10px] font-bold text-[#475569]">ELA</div>
              </div>
              <div className="neu-inset p-2.5 text-center space-y-1">
                <div className="h-10 bg-slate-200/60 rounded-full relative overflow-hidden flex items-end">
                  <div className="w-full h-[90%] bg-purple-600 rounded-full"></div>
                </div>
                <div className="text-[10px] font-bold text-[#475569]">FFT</div>
              </div>
              <div className="neu-inset p-2.5 text-center space-y-1">
                <div className="h-10 bg-slate-200/60 rounded-full relative overflow-hidden flex items-end">
                  <div className="w-full h-[40%] bg-emerald-500 rounded-full"></div>
                </div>
                <div className="text-[10px] font-bold text-[#475569]">META</div>
              </div>
            </div>

            {/* Glass Badges */}
            <div className="grid grid-cols-2 gap-3 text-xs">
              <div className="p-3.5 neu-pill flex items-center justify-center gap-2 text-emerald-700 font-bold">
                <span className="material-symbols-outlined text-emerald-600 text-xl">verified_user</span>
                <span>Hash Verified</span>
              </div>
              <div className="p-3.5 neu-pill flex items-center justify-center gap-2 text-blue-700 font-bold">
                <span className="material-symbols-outlined text-blue-600 text-xl">picture_as_pdf</span>
                <span>PDF Ready</span>
              </div>
            </div>

            {/* Action Button */}
            <button
              onClick={onStartDemo}
              className="w-full bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm py-3.5 rounded-2xl shadow-md transition-all flex items-center justify-center gap-2"
            >
              <span>Inspect Detailed Analysis</span>
              <span className="material-symbols-outlined text-lg">arrow_forward</span>
            </button>
          </div>
        </div>
      </section>

      {/* 4-Step Interactive Workflow */}
      <section id="workflow" className="max-w-7xl mx-auto px-6 py-16 relative z-10">
        <div className="text-center mb-12 space-y-2">
          <h2 className="text-3xl font-extrabold text-[#0F172A] tracking-tight">Streamlined Evidence Review</h2>
          <p className="text-base text-[#475569] max-w-xl mx-auto font-medium">From raw upload to court-admissible PDF in seconds</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="neu-card neu-card-hover p-6 rounded-3xl space-y-3">
            <div className="w-12 h-12 rounded-2xl bg-cyan-100 text-[#0284C7] font-bold flex items-center justify-center text-xl shadow-xs">1</div>
            <h3 className="font-extrabold text-lg text-[#0F172A]">Upload File</h3>
            <p className="text-sm text-[#475569]">Ingest images, videos, audio clips, office documents, or archives.</p>
          </div>

          <div className="neu-card neu-card-hover p-6 rounded-3xl space-y-3">
            <div className="w-12 h-12 rounded-2xl bg-blue-100 text-[#2563EB] font-bold flex items-center justify-center text-xl shadow-xs">2</div>
            <h3 className="font-extrabold text-lg text-[#0F172A]">Magic-Byte Check</h3>
            <p className="text-sm text-[#475569]">Authoritative MIME verification and SHA-256 digest computation.</p>
          </div>

          <div className="neu-card neu-card-hover p-6 rounded-3xl space-y-3">
            <div className="w-12 h-12 rounded-2xl bg-indigo-100 text-[#4F46E5] font-bold flex items-center justify-center text-xl shadow-xs">3</div>
            <h3 className="font-extrabold text-lg text-[#0F172A]">Analyze</h3>
            <p className="text-sm text-[#475569]">Multi-modal AI probability, ELA, FFT, and physical signal checks.</p>
          </div>

          <div className="neu-card neu-card-hover p-6 rounded-3xl space-y-3">
            <div className="w-12 h-12 rounded-2xl bg-emerald-100 text-[#059669] font-bold flex items-center justify-center text-xl shadow-xs">4</div>
            <h3 className="font-extrabold text-lg text-[#0F172A]">Export PDF</h3>
            <p className="text-sm text-[#475569]">Generate complete forensic reports with probability scores & audit logs.</p>
          </div>
        </div>
      </section>

      {/* Core Capabilities */}
      <section id="features" className="max-w-7xl mx-auto px-6 py-16 relative z-10">
        <div className="text-center mb-12 space-y-2">
          <h2 className="text-3xl font-extrabold text-[#0F172A] tracking-tight">Core Forensic Capabilities</h2>
          <p className="text-base text-[#475569] max-w-xl mx-auto font-medium">Built for investigators who demand clear evidence explanations</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="neu-card neu-card-hover p-8 rounded-3xl space-y-4">
            <div className="w-14 h-14 rounded-2xl bg-cyan-50 text-[#0284C7] flex items-center justify-center text-3xl shadow-xs border border-white">
              <span className="material-symbols-outlined">psychology</span>
            </div>
            <h3 className="font-extrabold text-xl text-[#0F172A]">Deepfake Detection</h3>
            <p className="text-sm text-[#475569] leading-relaxed">
              Neural vision transformers (ViT) and physical forensic ELA/FFT analysis for images & videos.
            </p>
          </div>

          <div id="security" className="neu-card neu-card-hover p-8 rounded-3xl space-y-4">
            <div className="w-14 h-14 rounded-2xl bg-emerald-50 text-[#059669] flex items-center justify-center text-3xl shadow-xs border border-white">
              <span className="material-symbols-outlined">verified_user</span>
            </div>
            <h3 className="font-extrabold text-xl text-[#0F172A]">Hash Verification</h3>
            <p className="text-sm text-[#475569] leading-relaxed">
              Instant SHA-256 disk re-verification and tamper-evident audit history logs.
            </p>
          </div>

          <div className="neu-card neu-card-hover p-8 rounded-3xl space-y-4">
            <div className="w-14 h-14 rounded-2xl bg-blue-50 text-[#2563EB] flex items-center justify-center text-3xl shadow-xs border border-white">
              <span className="material-symbols-outlined">picture_as_pdf</span>
            </div>
            <h3 className="font-extrabold text-xl text-[#0F172A]">Court-Ready PDF</h3>
            <p className="text-sm text-[#475569] leading-relaxed">
              Download complete, professional forensic PDF reports with findings & probability breakdown.
            </p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="neu-card border-x-0 border-b-0 rounded-none bg-white/60 backdrop-blur-2xl py-8 text-center text-sm text-[#475569] space-y-2 relative z-10 border-t border-white">
        <div className="font-extrabold text-base text-[#0F172A]">TruthLens</div>
        <div>Digital Evidence Review Platform • Smart India Hackathon (SIH PS-27)</div>
      </footer>
    </div>
  );
};
