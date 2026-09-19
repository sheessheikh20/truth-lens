import React, { useState } from 'react';

interface LoginPageProps {
  onLoginSuccess: () => void;
}

export const LoginPage: React.FC<LoginPageProps> = ({ onLoginSuccess }) => {
  const [email, setEmail] = useState('investigator@truthlens.com');
  const [password, setPassword] = useState('truthlens2026');
  const [loading, setLoading] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setTimeout(() => {
      setLoading(false);
      onLoginSuccess();
    }, 600);
  };

  return (
    <div className="min-h-screen bg-[#EBF4F9] text-[#0F172A] flex items-center justify-center p-6 font-sans relative overflow-hidden">
      {/* Floating 3D Spheres Background */}
      <div className="absolute top-[10%] left-[8%] w-48 h-48 sphere-3d-white animate-orb-1 pointer-events-none z-0"></div>
      <div className="absolute bottom-[12%] right-[10%] w-60 h-60 sphere-3d-white animate-orb-2 pointer-events-none z-0"></div>

      <div className="w-full max-w-md glass-panel p-8 space-y-6 relative z-10 animate-3d-continuous border border-white shadow-2xl">
        {/* Brand Header */}
        <div className="text-center space-y-3">
          <img src="/assets/truthlens-mark.svg" alt="TruthLens logo" className="mx-auto h-14 w-14" />
          <div>
            <h1 className="text-2xl font-extrabold text-[#0F172A] tracking-tight">TruthLens</h1>
            <p className="text-xs text-[#64748B] font-medium mt-0.5">Deepfake & Media Authenticity Checks</p>
          </div>
        </div>

        {/* Login Form */}
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-1.5">
            <label className="text-xs font-extrabold text-[#0F172A]">Investigator Email</label>
            <div className="neu-inset px-4 py-3 flex items-center gap-2">
              <span className="material-symbols-outlined text-slate-400 text-base">mail</span>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="w-full bg-transparent border-none text-xs text-[#0F172A] font-semibold focus:outline-none"
              />
            </div>
          </div>

          <div className="space-y-1.5">
            <label className="text-xs font-extrabold text-[#0F172A]">Passkey</label>
            <div className="neu-inset px-4 py-3 flex items-center gap-2">
              <span className="material-symbols-outlined text-slate-400 text-base">lock</span>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="w-full bg-transparent border-none text-xs text-[#0F172A] font-semibold focus:outline-none"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm py-4 rounded-2xl shadow-lg transition-all transform hover:-translate-y-0.5 flex items-center justify-center gap-2 disabled:opacity-50 mt-2"
          >
            {loading ? (
              <span>Authenticating Credentials...</span>
            ) : (
              <>
                <span>Sign In to TruthLens</span>
                <span className="material-symbols-outlined text-lg">arrow_forward</span>
              </>
            )}
          </button>
        </form>

        <div className="pt-2 text-center text-xs text-[#64748B] border-t border-slate-200/80">
          <span>Smart India Hackathon • SIH PS-27</span>
        </div>
      </div>
    </div>
  );
};
