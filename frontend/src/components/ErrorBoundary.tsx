import React from 'react';

interface ErrorBoundaryState {
  hasError: boolean;
  error?: Error;
}

export class ErrorBoundary extends React.Component<
  { children: React.ReactNode },
  ErrorBoundaryState
> {
  constructor(props: { children: React.ReactNode }) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, info: React.ErrorInfo) {
    console.error('ErrorBoundary caught:', error, info);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen bg-[#EBF4F9] flex items-center justify-center p-8 font-sans">
          <div className="neu-card p-8 max-w-md text-center space-y-4">
            <span className="material-symbols-outlined text-5xl text-[#DC2626]">error</span>
            <h2 className="text-xl font-extrabold text-[#0F172A]">Something went wrong</h2>
            <p className="text-sm text-[#475569]">{this.state.error?.message || 'An unexpected error occurred.'}</p>
            <button
              onClick={() => this.setState({ hasError: false })}
              className="bg-gradient-to-r from-cyan-500 to-blue-600 text-white font-extrabold text-sm px-6 py-3 rounded-2xl shadow-md"
            >
              Try Again
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}
