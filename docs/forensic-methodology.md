# Digital Evidence Forensic Methodology

## 1. Scientific Principles

EVIDENCE-X adheres to digital forensic chain-of-custody standards (ISO/IEC 27037):
1. **Evidence Integrity Preservation**: Original media files are stored read-only in `storage/evidence/` and never mutated or re-encoded.
2. **Cryptographic Checksumming**: SHA-256 digests are computed during ingestion and logged in audit JSON files.
3. **Reproducibility**: Forensic feature extractors (ELA, FFT noise spectrum, Librosa pitch variance) are deterministic.
4. **Court Admissibility Disclaimer**: AI scores indicate investigative confidence, not autonomous court verdicts.

## 2. Forensic Signal Definitions

- **Error Level Analysis (ELA)**: Resaving image at a known quality level highlights regions that were added or modified later due to JPEG grid compression inconsistencies.
- **High-Frequency FFT Anomaly**: GAN and Diffusion models frequently fail to reproduce natural high-frequency camera sensor noise profiles.
- **Inter-Frame Facial Jitter**: Bounding box motion displacement variance reveals facial swap boundary alignment adjustments across video frames.
- **Spectral Flux & Pitch Monotonicity**: AI text-to-speech vocoders display unnaturally flat fundamental frequency contours lacking human micro-tremors.
