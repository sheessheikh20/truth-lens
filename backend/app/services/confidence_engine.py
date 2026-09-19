from typing import Dict, Any, List, Optional

def calculate_modality_aware_risk(
    file_type: str,
    ai_score: Optional[float],
    forensic_score: Optional[float],
    metadata_flags_count: int,
    integrity_verified: bool,
    provenance_status: str,
    additional_signals: Optional[Dict[str, float]] = None
) -> Dict[str, Any]:
    """
    Modality-Aware Forensic Risk Engine.
    Computes normalized risk scores using ONLY available active signals for each modality.
    Prevents missing neural models or unavailable face signals from artificially inflating or deflating risk.
    """
    cat = str(file_type).upper()
    signals = {}
    weights = {}

    # 1. Image Modality Signals
    if cat == "IMAGE":
        if ai_score is not None:
            signals["ai_detector"] = ai_score
            weights["ai_detector"] = 0.40
        
        if forensic_score is not None:
            signals["forensic_physics"] = forensic_score
            weights["forensic_physics"] = 0.35

        meta_val = min(1.0, metadata_flags_count * 0.35)
        signals["metadata"] = meta_val
        weights["metadata"] = 0.15

        prov_val = 0.0 if "MANIFEST_FOUND" in provenance_status or "VERIFIED" in provenance_status else 0.10
        signals["provenance"] = prov_val
        weights["provenance"] = 0.10

    # 2. Video Modality Signals
    elif cat == "VIDEO":
        if ai_score is not None:
            signals["frame_ai"] = ai_score
            weights["frame_ai"] = 0.35
        
        if forensic_score is not None:
            signals["temporal_forensics"] = forensic_score
            weights["temporal_forensics"] = 0.35

        meta_val = min(1.0, metadata_flags_count * 0.35)
        signals["metadata"] = meta_val
        weights["metadata"] = 0.30

    # 3. Audio Modality Signals
    elif cat == "AUDIO":
        if ai_score is not None:
            signals["synthetic_speech_ai"] = ai_score
            weights["synthetic_speech_ai"] = 0.35

        if forensic_score is not None:
            signals["spectral_splicing_physics"] = forensic_score
            weights["spectral_splicing_physics"] = 0.70

        meta_val = min(1.0, metadata_flags_count * 0.35)
        signals["metadata"] = meta_val
        weights["metadata"] = 0.30

    # 4. Document / Spreadsheet / Archive / Text Modality Signals
    else:
        if forensic_score is not None:
            signals["document_structure"] = forensic_score
            weights["document_structure"] = 0.70

        meta_val = min(1.0, metadata_flags_count * 0.35)
        signals["metadata"] = meta_val
        weights["metadata"] = 0.30

    # 5. Cryptographic Integrity Penalty
    integrity_penalty = 0.0 if integrity_verified else 0.30

    # Normalize across available weights
    available_weight_sum = sum(weights.values())
    if available_weight_sum < 0.20:
        return {
            "verdict": "INSUFFICIENT_EVIDENCE",
            "confidence": 0.0,
            "forensicRiskScore": 0,
            "forensicRiskLevel": "INSUFFICIENT EVIDENCE",
            "aiIndicatorText": "AI MODEL UNAVAILABLE",
            "supportingSignals": ["Insufficient forensic signals active for evaluation."],
            "recommendations": ["Re-ingest media or supply additional source metadata."]
        }

    weighted_score = sum(signals[k] * weights[k] for k in signals) / available_weight_sum
    final_score = min(0.98, max(0.04, weighted_score + integrity_penalty))
    risk_score = int(round(final_score * 100))

    # Determine Modality Risk Level & Verdict
    if not integrity_verified:
        risk_level = "HIGH RISK"
        verdict = "LIKELY_MANIPULATED"
    elif risk_score > 62:
        risk_level = "HIGH RISK"
        verdict = "LIKELY_MANIPULATED"
    elif risk_score < 38:
        risk_level = "LOW RISK"
        verdict = "LIKELY_AUTHENTIC"
    else:
        risk_level = "REVIEW REQUIRED"
        verdict = "INCONCLUSIVE"

    # AI Indicator Wording
    if ai_score is None:
        ai_indicator = "AI MODEL UNAVAILABLE (Deterministic Physics Active)"
    elif ai_score > 0.50:
        ai_indicator = f"High likelihood of AI manipulation-associated patterns — {int(round(ai_score*100))}%"
    else:
        ai_indicator = f"Low neural network anomaly indicators — {int(round(ai_score*100))}%"

    # Investigator Action Recommendations
    if risk_level == "HIGH RISK":
        rec = [
            "CRITICAL: High forensic risk detected. Do not rely on this file alone as primary evidence.",
            "Obtain original capture device, inspect physical media storage, and compare against reference hashes.",
            "Manually review flagged timestamp frames, heatmaps, or document objects with a certified forensic examiner."
        ]
    elif risk_level == "LOW RISK":
        rec = [
            "No major digital manipulation indicators detected by active forensic signals.",
            "Continue standard chain of custody and evidence verification procedures."
        ]
    else:
        rec = [
            "Conflicting or ambiguous forensic signals detected.",
            "Perform additional source origin verification and manual forensic signal inspection."
        ]

    supporting_signals = []
    supporting_signals.append(f"AI Detector Output: {ai_indicator}")
    phys_text = f"{int(round(forensic_score*100))}/100" if forensic_score is not None else "UNAVAILABLE (Preserved None)"
    supporting_signals.append(f"Forensic Physics Signal: Physical compression/frequency score ({phys_text})")
    supporting_signals.append(f"Metadata Signal: {metadata_flags_count} suspicious flag(s) identified")
    supporting_signals.append(f"Integrity Check: SHA-256 cryptographic digest {'VERIFIED (Intact)' if integrity_verified else 'COMPROMISED (Mismatch)'}")
    supporting_signals.append(f"Provenance Status: {provenance_status}")

    return {
        "verdict": verdict,
        "confidence": round(final_score, 4),
        "forensicRiskScore": risk_score,
        "forensicRiskLevel": risk_level,
        "aiIndicatorText": ai_indicator,
        "supportingSignals": supporting_signals,
        "recommendations": rec
    }

def calculate_investigative_confidence(file_type: str = "IMAGE", *args, **kwargs):
    """Deprecated legacy wrapper. Delegating directly to calculate_modality_aware_risk."""
    import warnings
    warnings.warn("calculate_investigative_confidence is deprecated. Use calculate_modality_aware_risk directly.", DeprecationWarning, stacklevel=2)
    return calculate_modality_aware_risk(file_type, *args, **kwargs)
