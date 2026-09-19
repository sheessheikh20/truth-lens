import React from 'react';

interface SidebarProps {
  activeTab: string;
  onSelectTab: (tab: string) => void;
  onNewCase?: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  activeTab,
  onSelectTab,
  onNewCase,
}) => {
  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: 'dashboard' },
    { id: 'registry', label: 'Scan History', icon: 'history' },
    { id: 'cases', label: 'Cases', icon: 'folder_shared' },
  ];

  return (
    <aside className="fixed left-0 top-16 h-[calc(100vh-64px)] w-60 glass-panel rounded-none border-y-0 border-l-0 bg-white/70 backdrop-blur-2xl border-r border-white/80 flex flex-col z-40 hidden md:flex font-sans shadow-md">
      {/* Product Title Header */}
      <button
        type="button"
        onClick={() => onSelectTab('landing')}
        className="w-full p-4 border-b border-slate-200/80 flex items-center gap-3 text-left hover:bg-white/50 transition-colors"
        aria-label="Go to TruthLens home"
      >
        <img src="/assets/truthlens-mark.svg" alt="TruthLens logo" className="h-10 w-10" />
        <div>
          <div className="font-extrabold text-base text-[#1E293B]">TruthLens</div>
          <div className="text-xs text-[#64748B]">Deepfake Detection</div>
        </div>
      </button>

      {/* Main Navigation Links */}
      <div className="flex-1 py-5 flex flex-col gap-2.5 px-3">
        {navItems.map((item) => {
          const isActive = activeTab === item.id || (activeTab === 'detail' && item.id === 'registry');
          return (
            <button
              key={item.id}
              onClick={() => onSelectTab(item.id)}
              className={`w-full flex items-center px-4 py-3 rounded-2xl text-sm transition-all text-left font-bold ${
                isActive
                  ? 'neu-button text-[#2563EB] font-extrabold border border-white'
                  : 'text-[#64748B] hover:text-[#1E293B] hover:bg-white/50'
              }`}
            >
              <span className={`material-symbols-outlined mr-3 text-xl ${isActive ? 'icon-fill text-[#2563EB]' : ''}`}>
                {item.icon}
              </span>
              <span>{item.label}</span>
            </button>
          );
        })}
      </div>

      {/* CTA Button */}
      <div className="p-4 border-t border-slate-200/80">
        <button
          onClick={() => onSelectTab('upload')}
          className="w-full bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-extrabold text-sm py-3 rounded-2xl flex items-center justify-center gap-2 shadow-md transition-all transform hover:-translate-y-0.5"
        >
          <span className="material-symbols-outlined text-lg">cloud_upload</span>
          <span>Check a file</span>
        </button>
      </div>
    </aside>
  );
};
