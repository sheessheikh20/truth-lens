import React, { useState } from 'react';

interface ForensicSentinelProps {
  className?: string;
}

export const ForensicSentinel: React.FC<ForensicSentinelProps> = ({ className = '' }) => {
  const [isExpanded, setIsExpanded] = useState(false);
  const [tilt, setTilt] = useState({ x: 0, y: 0 });

  const handlePointerMove = (event: React.PointerEvent<HTMLButtonElement>) => {
    const rect = event.currentTarget.getBoundingClientRect();
    setTilt({
      x: ((event.clientY - rect.top) / rect.height - 0.5) * -8,
      y: ((event.clientX - rect.left) / rect.width - 0.5) * 8,
    });
  };

  return (
    <div className={`pointer-events-none absolute inset-y-0 right-0 hidden xl:block overflow-hidden ${className}`}>
      <button
        type="button"
        onPointerMove={handlePointerMove}
        onPointerLeave={() => setTilt({ x: 0, y: 0 })}
        onClick={() => setIsExpanded((value) => !value)}
        className="forensic-sentinel pointer-events-auto absolute right-[-2rem] top-4 w-72 cursor-pointer border-0 bg-transparent p-0 text-left focus:outline-none"
        style={{ transform: `perspective(900px) rotateX(${tilt.x}deg) rotateY(${tilt.y}deg)` }}
        aria-label="Toggle forensic sentinel details"
      >
        <img src="/assets/forensic-sentinel-3d.png" alt="" className="w-full select-none" draggable={false} />
        <div className="absolute bottom-5 left-6 rounded-xl border border-white/80 bg-white/70 px-3 py-2 backdrop-blur-md">
          <div className="flex items-center gap-1.5 text-[10px] font-extrabold tracking-[0.16em] text-[#2563EB]">
            <span className="h-1.5 w-1.5 rounded-full bg-cyan-500 animate-pulse" />
            FORENSIC SENTINEL
          </div>
          {isExpanded && (
            <p className="mt-1 max-w-40 text-[10px] font-medium leading-relaxed text-[#475569]">
              Interactive visual guide. Move to inspect; every media check is verified by the server.
            </p>
          )}
        </div>
      </button>
    </div>
  );
};
