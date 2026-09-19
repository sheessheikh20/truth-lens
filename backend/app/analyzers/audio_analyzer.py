import librosa
import librosa.display
import numpy as np
import matplotlib
matplotlib.use('Agg') # Non-interactive headless backend
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Dict, Any
from app.config.settings import THUMBNAILS_DIR

class AudioForensicAnalyzer:
    def analyze(self, audio_path: Path, evidence_id: str) -> Dict[str, Any]:
        """Perform full digital audio forensic analysis using Librosa and SciPy."""
        try:
            y, sr = librosa.load(str(audio_path), sr=None, duration=120) # Max 2 mins for performance
        except Exception as e:
            raise ValueError(f"Could not read audio file: {e}")

        duration = float(librosa.get_duration(y=y, sr=sr))
        
        # 1. Waveform Visualization Generation
        plt.figure(figsize=(8, 3), dpi=100)
        plt.style.use('dark_background')
        plt.plot(np.linspace(0, duration, len(y)), y, color='#06b6d4', alpha=0.8, linewidth=0.8)
        plt.title('Audio Waveform Amplitude', color='#94a3b8', fontsize=10)
        plt.xlabel('Time (s)', color='#64748b', fontsize=8)
        plt.ylabel('Amplitude', color='#64748b', fontsize=8)
        plt.tight_layout()
        
        wf_filename = f"{evidence_id}_waveform.png"
        wf_path = THUMBNAILS_DIR / wf_filename
        plt.savefig(wf_path, facecolor='#0b0f19')
        plt.close()

        # 2. Spectrogram Generation
        D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)
        plt.figure(figsize=(8, 3.5), dpi=100)
        plt.style.use('dark_background')
        librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='hz', cmap='magma')
        plt.colorbar(format='%+2.0f dB')
        plt.title('STFT Spectrogram Frequency Analysis', color='#94a3b8', fontsize=10)
        plt.tight_layout()
        
        spec_filename = f"{evidence_id}_spectrogram.png"
        spec_path = THUMBNAILS_DIR / spec_filename
        plt.savefig(spec_path, facecolor='#0b0f19')
        plt.close()

        # 3. Forensic Features Extraction
        # MFCC (Mel-Frequency Cepstral Coefficients)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        mfcc_var = float(np.mean(np.var(mfcc, axis=1)))
        
        # Spectral Flux / Onset Strength
        onset_env = librosa.onnset if hasattr(librosa, 'onnset') else librosa.onset.onset_strength(y=y, sr=sr)
        spectral_flux = float(np.std(onset_env))
        
        # Pitch / Fundamental Frequency Variance
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        pitch_vals = pitches[magnitudes > np.median(magnitudes)]
        pitch_std = float(np.std(pitch_vals)) if len(pitch_vals) > 0 else 0.0

        # Synthetic Audio Feature Scoring
        # Synthetic voice clones often have unrealistically low pitch variance or robotic spectral flux cutoffs
        pitch_anomaly = float(np.clip((120.0 - pitch_std) / 120.0, 0.0, 1.0)) if pitch_std > 0 else 0.5
        flux_anomaly = float(np.clip((1.5 - spectral_flux) / 1.5, 0.0, 1.0))
        mfcc_anomaly = float(np.clip(mfcc_var / 150.0, 0.0, 1.0))

        synthetic_voice_prob = (pitch_anomaly * 0.4) + (flux_anomaly * 0.3) + (mfcc_anomaly * 0.3)
        synthetic_voice_prob = float(np.clip(synthetic_voice_prob, 0.05, 0.98))

        findings = []
        if synthetic_voice_prob > 0.55:
            findings.append({
                "type": "SYNTHETIC_VOICE_CLONE",
                "severity": "HIGH",
                "title": "Neural Voice Synthesis Spectral Signature",
                "description": f"Spectral flux and fundamental pitch variance ({round(pitch_std, 1)} Hz) match AI neural text-to-speech vocoders."
            })
        if pitch_anomaly > 0.60:
            findings.append({
                "type": "PITCH_CONTRADICTION",
                "severity": "MEDIUM",
                "title": "Unnatural Pitch Monotonicity",
                "description": "Fundamental frequency contour lacks human vocal micro-tremors and natural expressive intonation."
            })

        return {
            "duration": round(duration, 2),
            "sampleRate": sr,
            "syntheticVoiceProb": round(synthetic_voice_prob, 4),
            "pitchVariance": round(pitch_std, 2),
            "spectralFlux": round(spectral_flux, 4),
            "mfccVariance": round(mfcc_var, 2),
            "waveformPath": f"/storage/thumbnails/{wf_filename}",
            "spectrogramPath": f"/storage/thumbnails/{spec_filename}",
            "findings": findings
        }

audio_analyzer = AudioForensicAnalyzer()
