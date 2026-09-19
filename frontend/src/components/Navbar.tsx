import React, { useState, useEffect } from 'react';

interface NavbarProps {
  user?: { name: string; agency: string };
  activeTab: string;
  onSelectTab: (tab: string) => void;
  onLogout: () => void;
  onSearch?: (query: string) => void;
}

export const Navbar: React.FC<NavbarProps> = ({
  user,
  activeTab,
  onSelectTab,
  onLogout,
  onSearch,
}) => {
  const [timeStr, setTimeStr] = useState<string>('');
  const [searchQuery, setSearchQuery] = useState<string>('');

  useEffect(() => {
    const updateTime = () => {
      const now = new Date();
      setTimeStr(now.toISOString().substring(11, 19) + ' UTC');
    };
    updateTime();
    const interval = setInterval(updateTime, 1000);
    return () => clearInterval(interval);
  }, []);

  const handleSearchChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setSearchQuery(e.target.value);
    if (onSearch) onSearch(e.target.value);
  };

  return (
    <header className="sticky top-0 z-50 h-16 w-full glass-panel rounded-none border-x-0 border-t-0 bg-white/75 backdrop-blur-2xl border-b border-white/90 flex items-center justify-between px-6 font-sans text-sm select-none shadow-xs">
      {/* Brand & System Status */}
      <div className="flex items-center gap-5">
        <button 
          onClick={() => onSelectTab('dashboard')}
          className="font-extrabold text-2xl tracking-tight text-[#0F172A] flex items-center gap-2.5 hover:opacity-90 transition-opacity"
        >
          <img src="/assets/truthlens-mark.svg" alt="" className="h-10 w-10" />
          <span>TruthLens</span>
        </button>

        <div className="hidden sm:flex items-center gap-2 px-3.5 py-1 neu-pill text-xs font-bold text-[#059669] shadow-xs">
          <span className="w-2.5 h-2.5 rounded-full bg-[#059669] animate-pulse"></span>
          <span>SYSTEM READY</span>
        </div>
      </div>

      {/* Center Search Input */}
      <div className="hidden md:flex items-center w-80 neu-inset h-10 px-3 transition-all focus-within:border-[#2563EB]">
        <span className="material-symbols-outlined text-[#64748B] text-lg mr-2">search</span>
        <input
          type="text"
          value={searchQuery}
          onChange={handleSearchChange}
          placeholder="Search evidence files..."
          className="w-full bg-transparent border-none text-[#0F172A] font-sans text-sm focus:outline-none placeholder-[#64748B] h-full"
        />
      </div>

      {/* Right User Controls */}
      <div className="flex items-center gap-5 text-[#0F172A]">
        <div className="hidden lg:flex items-center gap-2 text-[#64748B] text-xs font-semibold">
          <span className="material-symbols-outlined text-base text-[#2563EB]">schedule</span>
          <span>{timeStr}</span>
        </div>

        <div className="flex items-center gap-3 border-l border-slate-300 pl-4">
          <div className="w-9 h-9 rounded-2xl neu-card flex items-center justify-center font-extrabold text-xs text-[#2563EB]">
            TL
          </div>
          <div className="hidden sm:flex flex-col text-left">
            <span className="font-extrabold text-xs text-[#0F172A] leading-tight">{user?.name || 'Investigator'}</span>
            <span className="text-[11px] text-[#64748B]">Digital Evidence Review</span>
          </div>
        </div>
      </div>
    </header>
  );
};
