import React, { useState, useEffect } from 'react';
import { LandingPage } from './pages/LandingPage';
import { DashboardPage } from './pages/DashboardPage';
import { UploadPage } from './pages/UploadPage';
import { EvidenceRegistryPage } from './pages/EvidenceRegistryPage';
import { EvidenceDetailPage } from './pages/EvidenceDetailPage';
import { CasesPage } from './pages/CasesPage';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';

type PageType = 'landing' | 'dashboard' | 'upload' | 'registry' | 'detail' | 'cases';

export const App: React.FC = () => {
  const [currentPage, setCurrentPage] = useState<PageType>('landing');
  const [pageHistory, setPageHistory] = useState<PageType[]>([]);
  const [selectedEvidenceId, setSelectedEvidenceId] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState<string>('');

  const navigateToPage = (newPage: PageType) => {
    if (newPage !== currentPage) {
      setPageHistory((prev) => [...prev, currentPage]);
      setCurrentPage(newPage);
    }
  };

  const handleSelectEvidence = (id: string) => {
    setSelectedEvidenceId(id);
    navigateToPage('detail');
  };

  const goBack = () => {
    if (pageHistory.length > 0) {
      const prevPage = pageHistory[pageHistory.length - 1];
      setPageHistory((prev) => prev.slice(0, -1));
      setCurrentPage(prevPage);
    } else if (currentPage !== 'dashboard' && currentPage !== 'landing') {
      setCurrentPage('dashboard');
    }
  };

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Backspace') {
        const activeEl = document.activeElement;
        const isInput =
          activeEl &&
          (activeEl.tagName === 'INPUT' ||
            activeEl.tagName === 'TEXTAREA' ||
            (activeEl as HTMLElement).isContentEditable);

        if (!isInput) {
          e.preventDefault();
          goBack();
        }
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [pageHistory, currentPage]);

  const user = {
    name: 'Investigator',
    agency: 'Digital Evidence Review'
  };

  if (currentPage === 'landing') {
    return (
      <LandingPage
        onStartDemo={() => navigateToPage('dashboard')}
        onLogin={() => navigateToPage('dashboard')}
      />
    );
  }

  return (
    <div className="truthlens-workspace min-h-screen text-[#0F172A] flex flex-col font-sans selection:bg-[#2563EB] selection:text-[#FFFFFF] overflow-x-hidden">
      {/* Top Navbar */}
      <Navbar
        user={user}
        activeTab={currentPage === 'detail' ? 'registry' : currentPage}
        onSelectTab={(tab) => navigateToPage(tab as PageType)}
        onSearch={(q) => {
          setSearchQuery(q);
          if (currentPage !== 'registry' && q.trim().length > 0) {
            setCurrentPage('registry');
          }
        }}
        onLogout={() => setCurrentPage('landing')}
      />

      {/* Left Sidebar */}
      <Sidebar
        activeTab={currentPage === 'detail' ? 'registry' : currentPage}
        onSelectTab={(tab) => navigateToPage(tab as PageType)}
        onNewCase={() => navigateToPage('cases')}
      />

      {/* Main Content Area */}
      <main className="md:pl-64 pt-8 pb-12 px-4 md:px-8 w-full box-border min-h-[calc(100vh-64px)] overflow-x-hidden">
        <div className="w-full max-w-full mx-auto space-y-6">
          {currentPage === 'dashboard' && (
            <DashboardPage onSelectEvidence={handleSelectEvidence} onNavigate={(p) => navigateToPage(p as PageType)} />
          )}
          {currentPage === 'upload' && (
            <UploadPage onSelectEvidence={handleSelectEvidence} />
          )}
          {currentPage === 'registry' && (
            <EvidenceRegistryPage
              onSelectEvidence={handleSelectEvidence}
              onNavigateUpload={() => navigateToPage('upload')}
              searchQuery={searchQuery}
            />
          )}
          {currentPage === 'detail' && selectedEvidenceId && (
            <EvidenceDetailPage evidenceId={selectedEvidenceId} onBack={goBack} />
          )}
          {currentPage === 'cases' && (
            <CasesPage onSelectEvidence={handleSelectEvidence} />
          )}
        </div>
      </main>
    </div>
  );
};

export default App;
