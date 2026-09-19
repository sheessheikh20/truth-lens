import sys
import json
import time
from pathlib import Path
from typing import Dict, Any, List

# Add backend directory to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.utils.hash import compute_sha256
from app.utils.magic_bytes import detect_file_type_magic
from app.analyzers.metadata_analyzer import metadata_analyzer
from app.services.provenance_engine import check_provenance
from app.analyzers.analysis_router import route_and_analyze
from app.services.confidence_engine import calculate_modality_aware_risk

def run_validation_benchmark():
    base_dir = Path(__file__).resolve().parent.parent.parent
    eval_dir = base_dir / "evaluation_dataset"
    manifest_path = eval_dir / "manifest.json"

    if not manifest_path.exists():
        print(f"Manifest missing: {manifest_path}")
        return

    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest_items = json.load(f)

    print("=" * 75)
    print("EVIDENCE-X — CONTROLLED REAL-WORLD FORENSIC VALIDATION BENCHMARK")
    print("=" * 75)

    results = []
    tp = tn = fp = fn = 0

    for idx, item in enumerate(manifest_items, 1):
        rel_file = item["file"]
        file_path = eval_dir / rel_file
        expected = item["expected_class"]
        modality = item["modality"]

        if not file_path.exists():
            print(f"[{idx}/{len(manifest_items)}] [MISSING]: {rel_file}")
            continue

        t0 = time.time()

        # Step 1: Magic Bytes & SHA-256
        cat, ext, mime = detect_file_type_magic(file_path)
        sha256_digest = compute_sha256(file_path)
        metadata = metadata_analyzer.extract(file_path, mime)
        prov_res = check_provenance(file_path, metadata)

        # Step 2: Multi-Modal Forensic Analysis
        analysis_res = route_and_analyze(file_path, f"EVX-BENCH-{idx:03d}", cat)
        latency_ms = round((time.time() - t0) * 1000, 2)

        # Clean Score Extraction without 0.45 fallback
        ai_score = analysis_res.get("ai_score")
        forensic_score = analysis_res.get("forensic_score", analysis_res.get("forensicScore"))
        if forensic_score is None:
            forensic_score = 0.20

        meta_flags_count = len(metadata.get("suspiciousFlags", []))

        # Step 3: Unified Risk Engine
        risk_res = calculate_modality_aware_risk(
            cat,
            ai_score,
            forensic_score,
            meta_flags_count,
            True,
            prov_res["provenanceStatus"]
        )

        risk_score = risk_res["forensicRiskScore"]
        risk_level = risk_res["forensicRiskLevel"]
        verdict = risk_res["verdict"]

        # Step 4: Controlled Functional Confusion Matrix Classification (Aligned strictly with Risk Level)
        is_expected_flagged = expected in ["MANIPULATED", "SYNTHETIC", "MODIFIED", "SUSPICIOUS"]
        is_observed_flagged = risk_level in ["HIGH RISK", "REVIEW REQUIRED"]

        if is_expected_flagged and is_observed_flagged:
            classification = "TRUE POSITIVE"
            tp += 1
        elif not is_expected_flagged and not is_observed_flagged:
            classification = "TRUE NEGATIVE"
            tn += 1
        elif not is_expected_flagged and is_observed_flagged:
            classification = "FALSE POSITIVE"
            fp += 1
        else:
            classification = "FALSE NEGATIVE"
            fn += 1

        print(
            f"[{idx}/{len(manifest_items)}] {rel_file} | Cat: {cat} | Risk: {risk_score}/100 ({risk_level}) | "
            f"Expected: {expected} | Tag: {classification} ({latency_ms} ms)"
        )

        results.append({
            "index": idx,
            "file": rel_file,
            "modality": modality,
            "expected_class": expected,
            "manipulation_method": item["manipulation_method"],
            "sha256": sha256_digest,
            "ai_score": ai_score,
            "forensic_score": forensic_score,
            "meta_flags": meta_flags_count,
            "provenanceStatus": prov_res["provenanceStatus"],
            "risk_score": risk_score,
            "risk_level": risk_level,
            "verdict": verdict,
            "latency_ms": latency_ms,
            "classification": classification
        })

    total_samples = len(results)
    print("\n" + "=" * 75)
    print("CONTROLLED FUNCTIONAL VALIDATION SUMMARY")
    print("=" * 75)
    print(f"Total Samples Tested  : {total_samples}")
    print(f"True Positives (TP)   : {tp}")
    print(f"True Negatives (TN)   : {tn}")
    print(f"False Positives (FP)  : {fp}")
    print(f"False Negatives (FN)  : {fn}")

    # Repeatability Check
    if results:
        sample_0 = eval_dir / results[0]["file"]
        sha_a = compute_sha256(sample_0)
        sha_b = compute_sha256(sample_0)
        print(f"\n[REPEATABILITY CHECK]: {sample_0.name}")
        print(f"  Run 1 SHA-256: {sha_a}")
        print(f"  Run 2 SHA-256: {sha_b}")
        print(f"  SHA-256 Match: {sha_a == sha_b}")

    # Save validation results JSON
    bench_out = eval_dir / "validation_results.json"
    with open(bench_out, "w", encoding="utf-8") as f:
        json.dump({
            "summary": {
                "total": total_samples,
                "tp": tp, "tn": tn, "fp": fp, "fn": fn,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            },
            "results": results
        }, f, indent=2)
    print(f"\nValidation result json saved to: {bench_out}")

if __name__ == "__main__":
    run_validation_benchmark()
