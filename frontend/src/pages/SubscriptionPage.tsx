import React, { useState } from 'react';
import { CheckoutModal } from '../components/CheckoutModal';

interface SubscriptionPageProps {
  onSelectPlan: (plan: 'free' | 'pro') => void;
  onLoginRedirect: () => void;
  onPaymentSuccess?: () => void;
}

export const SubscriptionPage: React.FC<SubscriptionPageProps> = ({
  onSelectPlan,
  onLoginRedirect,
  onPaymentSuccess,
}) => {
  const [showCheckoutModal, setShowCheckoutModal] = useState<boolean>(false);

  const handleCheckoutComplete = () => {
    setShowCheckoutModal(false);
    if (onPaymentSuccess) {
      onPaymentSuccess();
    } else {
      onLoginRedirect();
    }
  };

  return (
    <div className="max-w-5xl mx-auto space-y-8 font-sans py-8 text-[#0F172A] relative z-10">
      <div className="text-center space-y-3">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 neu-pill text-xs font-bold text-[#2563EB]">
          <span>Investigator Membership Plans</span>
        </div>
        <h1 className="text-3xl font-extrabold tracking-tight">Choose Your Review Access Plan</h1>
        <p className="text-sm text-[#475569] max-w-xl mx-auto">
          Unlock unlimited evidence verifications, case dossiers, and priority neural AI deepfake detection.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {/* Free Guest Tier */}
        <div className="neu-card p-8 space-y-6 flex flex-col justify-between">
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-extrabold">Guest Auditor</h2>
              <span className="neu-pill px-3 py-1 text-xs font-bold text-[#0284C7]">FREE</span>
            </div>
            <div className="text-3xl font-extrabold font-mono-data">$0 <span className="text-sm font-normal text-[#475569]">/ forever</span></div>
            <p className="text-xs text-[#475569]">Ideal for quick one-off evidence checks and guest verification.</p>

            <ul className="space-y-3 text-xs font-semibold text-[#0F172A] pt-4 border-t border-slate-200/80">
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Up to 3 Free Evidence Audits</span>
              </li>
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>SHA-256 Digest & Magic-Byte Ingestion</span>
              </li>
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Court-Admissible PDF Report Export</span>
              </li>
              <li className="flex items-center gap-2 text-slate-400">
                <span className="material-symbols-outlined text-slate-400 text-base">close</span>
                <span>Case Dossiers & Full Dashboard</span>
              </li>
            </ul>
          </div>

          <button
            onClick={() => onSelectPlan('free')}
            className="w-full neu-button py-3 text-xs text-[#2563EB] font-extrabold"
          >
            Continue with Free Audits
          </button>
        </div>

        {/* Pro Investigator Tier */}
        <div className="glass-panel p-8 space-y-6 flex flex-col justify-between border-2 border-[#2563EB]">
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-extrabold text-[#2563EB]">Pro Investigator</h2>
              <span className="bg-[#2563EB] text-white px-3 py-1 rounded-full text-xs font-bold">RECOMMENDED</span>
            </div>
            <div className="text-3xl font-extrabold font-mono-data">₹2,499 <span className="text-sm font-normal text-[#475569]">/ month</span></div>
            <p className="text-xs text-[#475569]">Full workspace access, case management, and batch forensic processing.</p>

            <ul className="space-y-3 text-xs font-semibold text-[#0F172A] pt-4 border-t border-slate-200/80">
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Unlimited Evidence Audits</span>
              </li>
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Full Dashboard & Registry Access</span>
              </li>
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Multi-File Case Dossiers</span>
              </li>
              <li className="flex items-center gap-2">
                <span className="material-symbols-outlined text-emerald-600 text-base">check</span>
                <span>Priority ViT Neural Deepfake Model Analysis</span>
              </li>
            </ul>
          </div>

          <button
            onClick={() => setShowCheckoutModal(true)}
            className="w-full bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm py-3.5 rounded-2xl shadow-md transition-all"
          >
            Pay with UPI / Card & Upgrade to Pro
          </button>
        </div>
      </div>

      <CheckoutModal
        isOpen={showCheckoutModal}
        onClose={() => setShowCheckoutModal(false)}
        onPaymentSuccess={handleCheckoutComplete}
      />
    </div>
  );
};
