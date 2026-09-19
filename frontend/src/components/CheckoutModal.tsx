import React, { useState } from 'react';

interface CheckoutModalProps {
  isOpen: boolean;
  onClose: () => void;
  onPaymentSuccess: () => void;
}

export const CheckoutModal: React.FC<CheckoutModalProps> = ({ isOpen, onClose, onPaymentSuccess }) => {
  const [paymentMethod, setPaymentMethod] = useState<'upi' | 'card' | 'netbanking'>('upi');
  const [upiId, setUpiId] = useState<string>('investigator@okaxis');
  const [cardNumber, setCardNumber] = useState<string>('4111 2222 3333 4444');
  const [expiry, setExpiry] = useState<string>('12/28');
  const [cvv, setCvv] = useState<string>('888');
  const [processing, setProcessing] = useState<boolean>(false);
  const [success, setSuccess] = useState<boolean>(false);

  if (!isOpen) return null;

  const handlePay = (e: React.FormEvent) => {
    e.preventDefault();
    setProcessing(true);
    setTimeout(() => {
      setProcessing(false);
      setSuccess(true);
      setTimeout(() => {
        onPaymentSuccess();
      }, 1200);
    }, 1000);
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-md flex items-center justify-center p-4 font-sans text-[#0F172A]">
      <div className="w-full max-w-md glass-panel p-6 space-y-5 border border-white shadow-2xl relative">
        <div className="flex justify-between items-center border-b border-slate-200/80 pb-3">
          <div>
            <h2 className="text-lg font-extrabold text-[#2563EB]">Pro Investigator Checkout</h2>
            <p className="text-xs text-[#64748B]">TruthLens Pro Membership • ₹2,499 / mo</p>
          </div>
          <button onClick={onClose} className="text-[#64748B] hover:text-[#DC2626] transition-colors">
            <span className="material-symbols-outlined text-xl">close</span>
          </button>
        </div>

        {success ? (
          <div className="py-8 text-center space-y-3">
            <div className="w-16 h-16 rounded-full bg-emerald-100 text-emerald-600 flex items-center justify-center mx-auto shadow-md">
              <span className="material-symbols-outlined text-4xl">check_circle</span>
            </div>
            <h3 className="text-lg font-extrabold text-emerald-700">Payment Successful!</h3>
            <p className="text-xs text-[#64748B]">Unlocking Pro Investigator Workspace...</p>
          </div>
        ) : (
          <form onSubmit={handlePay} className="space-y-4">
            {/* Payment Method Selector Tabs */}
            <div className="grid grid-cols-3 gap-2 text-xs">
              <button
                type="button"
                onClick={() => setPaymentMethod('upi')}
                className={`py-2 px-3 rounded-xl font-extrabold transition-all ${
                  paymentMethod === 'upi' ? 'neu-pill-active' : 'neu-pill text-[#64748B]'
                }`}
              >
                UPI (GPay/PhonePe)
              </button>
              <button
                type="button"
                onClick={() => setPaymentMethod('card')}
                className={`py-2 px-3 rounded-xl font-extrabold transition-all ${
                  paymentMethod === 'card' ? 'neu-pill-active' : 'neu-pill text-[#64748B]'
                }`}
              >
                Debit/Credit Card
              </button>
              <button
                type="button"
                onClick={() => setPaymentMethod('netbanking')}
                className={`py-2 px-3 rounded-xl font-extrabold transition-all ${
                  paymentMethod === 'netbanking' ? 'neu-pill-active' : 'neu-pill text-[#64748B]'
                }`}
              >
                NetBanking
              </button>
            </div>

            {/* UPI Form */}
            {paymentMethod === 'upi' && (
              <div className="space-y-3 pt-2">
                <div className="space-y-1">
                  <label className="text-xs font-bold text-[#0F172A]">UPI ID / VPA</label>
                  <input
                    type="text"
                    value={upiId}
                    onChange={(e) => setUpiId(e.target.value)}
                    required
                    placeholder="e.g. mobile@upi"
                    className="w-full neu-inset p-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]"
                  />
                </div>
                <div className="p-3 neu-inset text-center text-xs text-[#64748B] flex justify-center items-center gap-2">
                  <span className="material-symbols-outlined text-emerald-600 text-base">qr_code_2</span>
                  <span>Instant UPI Auto-Verification Enabled</span>
                </div>
              </div>
            )}

            {/* Card Form */}
            {paymentMethod === 'card' && (
              <div className="space-y-3 pt-2">
                <div className="space-y-1">
                  <label className="text-xs font-bold text-[#0F172A]">Card Number</label>
                  <input
                    type="text"
                    value={cardNumber}
                    onChange={(e) => setCardNumber(e.target.value)}
                    required
                    placeholder="4111 2222 3333 4444"
                    className="w-full neu-inset p-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]"
                  />
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <div className="space-y-1">
                    <label className="text-xs font-bold text-[#0F172A]">Expiry</label>
                    <input
                      type="text"
                      value={expiry}
                      onChange={(e) => setExpiry(e.target.value)}
                      required
                      placeholder="MM/YY"
                      className="w-full neu-inset p-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]"
                    />
                  </div>
                  <div className="space-y-1">
                    <label className="text-xs font-bold text-[#0F172A]">CVV</label>
                    <input
                      type="password"
                      value={cvv}
                      onChange={(e) => setCvv(e.target.value)}
                      required
                      maxLength={4}
                      placeholder="888"
                      className="w-full neu-inset p-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* Netbanking Form */}
            {paymentMethod === 'netbanking' && (
              <div className="space-y-2 pt-2">
                <label className="text-xs font-bold text-[#0F172A]">Select Popular Bank</label>
                <select className="w-full neu-inset p-3 text-xs text-[#0F172A] focus:outline-none focus:border-[#2563EB]">
                  <option>HDFC Bank</option>
                  <option>ICICI Bank</option>
                  <option>State Bank of India (SBI)</option>
                  <option>Axis Bank</option>
                  <option>Kotak Mahindra Bank</option>
                </select>
              </div>
            )}

            <div className="pt-3">
              <button
                type="submit"
                disabled={processing}
                className="w-full bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-600 hover:to-blue-700 text-white font-extrabold text-sm py-3.5 rounded-2xl shadow-md transition-all disabled:opacity-50 flex items-center justify-center gap-2"
              >
                {processing ? (
                  <span>Processing Payment...</span>
                ) : (
                  <>
                    <span className="material-symbols-outlined text-base">lock</span>
                    <span>Pay ₹2,499 & Unlock Pro Workspace</span>
                  </>
                )}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
};
