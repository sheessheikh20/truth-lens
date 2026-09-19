import os
import time
import statistics
import json
from pathlib import Path
from typing import Dict, Any, List, Tuple

def normalize_label(label_raw: str, id2label: Dict[int, str] = None) -> str:
    """
    Normalizes raw model label to standard REAL, FAKE, or UNKNOWN.
    """
    l_upper = str(label_raw).upper()
    if "REAL" in l_upper or l_upper in ["LABEL_0", "0"]:
        if id2label and isinstance(id2label, dict):
            mapped = str(id2label.get(0, "")).upper()
            if "FAKE" in mapped:
                return "FAKE"
            elif "REAL" in mapped:
                return "REAL"
        return "REAL"
    elif "FAKE" in l_upper or "DEEPFAKE" in l_upper or l_upper in ["LABEL_1", "1"]:
        if id2label and isinstance(id2label, dict):
            mapped = str(id2label.get(1, "")).upper()
            if "REAL" in mapped:
                return "REAL"
            elif "FAKE" in mapped:
                return "FAKE"
        return "FAKE"
    return "UNKNOWN"

def run_evaluation():
    print("=" * 80)
    print("EVIDENCE-X RIGOROUS IMAGE DEEPFAKE MODEL EVALUATION & BENCHMARK")
    print("=" * 80)

    try:
        import torch
        import numpy as np
        from transformers import AutoModelForImageClassification, AutoFeatureExtractor, pipeline
        from PIL import Image
    except ImportError as e:
        print(f"[!] Missing required library: {e}")
        return

    cuda_available = torch.cuda.is_available()
    device_name = "GPU (CUDA)" if cuda_available else "CPU"
    print(f"• Hardware Execution Environment: {device_name}")
    print(f"• CUDA Available: {'YES' if cuda_available else 'NO'}")
    if not cuda_available:
        print("• GPU BENCHMARK: NOT RUN (System running on CPU mode)")

    base_dir = Path(__file__).resolve().parent
    sample_dir = base_dir.parent / "sample_data"
    eval_dataset_dir = base_dir / "evaluation_dataset"

    # Test images for Smoke Test
    smoke_images = [
        sample_dir / "authentic_image" / "sample_cctv_authentic.jpg",
        sample_dir / "manipulated_image" / "sample_deepfake_face.jpg"
    ]
    valid_smoke_images = [img for img in smoke_images if img.exists()]

    candidates = [
        {
            "candidateName": "Candidate 1: dima806/deepfake_vs_real_image_detection",
            "modelId": "dima806/deepfake_vs_real_image_detection",
            "officialLicense": "MIT License",
            "officialArch": "google/vit-base-patch16-224-in21k",
            "officialDataset": "CIFAKE (100k real & synthetic image split)",
            "officialReportedMetric": "98.4% validation accuracy (Source: HF Model Card)",
            "officialResolution": "224x224 RGB",
            "officialLimitations": "Trained primarily on portrait / cropped face images"
        },
        {
            "candidateName": "Candidate 2: Skullly/DeepFake-image-detection-ViT-384",
            "modelId": "Skullly/DeepFake-image-detection-ViT-384",
            "officialLicense": "Apache 2.0",
            "officialArch": "google/vit-base-patch16-384",
            "officialDataset": "UNKNOWN / NOT DOCUMENTED",
            "officialReportedMetric": "UNKNOWN / NOT DOCUMENTED",
            "officialResolution": "384x384 RGB",
            "officialLimitations": "Higher 384x384 resolution increases self-attention compute overhead"
        },
        {
            "candidateName": "Candidate 3: prithivMLmods/Deep-Fake-Detector-v2-Model",
            "modelId": "prithivMLmods/Deep-Fake-Detector-v2-Model",
            "officialLicense": "Apache 2.0",
            "officialArch": "ViT-Base Image Classifier",
            "officialDataset": "Synthetic vs Authentic Image Dataset",
            "officialReportedMetric": "UNKNOWN / NOT DOCUMENTED",
            "officialResolution": "224x224 RGB",
            "officialLimitations": "Focuses on AI generator artifacts (Midjourney/SD)"
        }
    ]

    evaluation_report_data = []

    for cand in candidates:
        m_id = cand["modelId"]
        c_name = cand["candidateName"]
        print("\n" + "-" * 75)
        print(f"[+] EVALUATING MODEL: {m_id}")
        print("-" * 75)

        model_record = {
            "candidateName": c_name,
            "modelId": m_id,
            "officialInfo": cand,
            "smokeTest": {},
            "latencyBenchmark": {},
            "accuracyBenchmark": {},
            "status": "EVALUATED"
        }

        try:
            # 1. Measure Model Load Time
            load_t0 = time.time()
            classifier = pipeline("image-classification", model=m_id, device=-1 if not cuda_available else 0)
            load_time_ms = round((time.time() - load_t0) * 1000, 2)
            
            # Extract id2label mapping from model config
            id2label = getattr(classifier.model.config, "id2label", {0: "REAL", 1: "FAKE"})
            
            print(f"    [OK] Model Loaded in: {load_time_ms} ms")
            print(f"    [OK] Configured Output Labels (id2label): {id2label}")

            # 2. Smoke Test Execution
            smoke_results = []
            print("\n    --- SMOKE TEST EXECUTION ---")
            print("    (Sanity check only — insufficient for accuracy evaluation)")
            for img_p in valid_smoke_images:
                pil_img = Image.open(img_p).convert("RGB")
                
                t_inf = time.time()
                raw_preds = classifier(pil_img)
                latency = round((time.time() - t_inf) * 1000, 2)
                
                top_raw = raw_preds[0] if raw_preds else {"label": "UNKNOWN", "score": 0.0}
                norm_lbl = normalize_label(top_raw["label"], id2label)
                
                smoke_results.append({
                    "image": img_p.name,
                    "rawLabel": top_raw["label"],
                    "normalizedLabel": norm_lbl,
                    "confidenceScore": round(float(top_raw["score"]), 4),
                    "latencyMs": latency
                })
                print(f"    • {img_p.name}: Raw='{top_raw['label']}' -> Normalized='{norm_lbl}' (Conf: {round(float(top_raw['score'])*100, 1)}%, Latency: {latency} ms)")

            model_record["smokeTest"] = {
                "loadTimeMs": load_time_ms,
                "results": smoke_results
            }

            # 3. Latency Benchmarking (Warm-up + 20 Iterations)
            print("\n    --- CPU LATENCY BENCHMARKING ---")
            print("    Executing 3 warm-up iterations + 20 measurement iterations...")
            
            ref_img = Image.open(valid_smoke_images[0]).convert("RGB") if valid_smoke_images else Image.new("RGB", (224, 224))
            
            # Warm-up
            for _ in range(3):
                _ = classifier(ref_img)

            # Iteration benchmarking
            latencies = []
            for _ in range(20):
                t_start = time.time()
                _ = classifier(ref_img)
                latencies.append((time.time() - t_start) * 1000)

            mean_lat = round(statistics.mean(latencies), 2)
            median_lat = round(statistics.median(latencies), 2)
            p95_lat = round(float(np.percentile(latencies, 95)), 2)

            print(f"    [OK] Mean CPU Latency:   {mean_lat} ms")
            print(f"    [OK] Median CPU Latency: {median_lat} ms")
            print(f"    [OK] P95 CPU Latency:    {p95_lat} ms")

            model_record["latencyBenchmark"] = {
                "framework": "PyTorch / Transformers Pipeline",
                "device": "CPU",
                "warmupIterations": 3,
                "measuredIterations": 20,
                "meanMs": mean_lat,
                "medianMs": median_lat,
                "p95Ms": p95_lat,
                "gpuBenchmark": "NOT RUN (CUDA unavailable on host)"
            }

            # 4. Check Dataset Accuracy Benchmark Directory
            real_dir = eval_dataset_dir / "real"
            fake_dir = eval_dataset_dir / "fake"

            real_count = len(list(real_dir.glob("*.*"))) if real_dir.exists() else 0
            fake_count = len(list(fake_dir.glob("*.*"))) if fake_dir.exists() else 0

            if real_count >= 5 and fake_count >= 5:
                print(f"\n    --- DATASET ACCURACY BENCHMARK ({real_count} real, {fake_count} fake samples) ---")
                tp, fp, tn, fn = 0, 0, 0, 0
                for f_img in real_dir.glob("*.*"):
                    p = classifier(Image.open(f_img).convert("RGB"))[0]
                    lbl = normalize_label(p["label"], id2label)
                    if lbl == "REAL": tn += 1
                    else: fp += 1
                for f_img in fake_dir.glob("*.*"):
                    p = classifier(Image.open(f_img).convert("RGB"))[0]
                    lbl = normalize_label(p["label"], id2label)
                    if lbl == "FAKE": tp += 1
                    else: fn += 1

                acc = round((tp + tn) / (tp + tn + fp + fn), 4)
                prec = round(tp / (tp + fp) if (tp + fp) > 0 else 0.0, 4)
                rec = round(tp / (tp + fn) if (tp + fn) > 0 else 0.0, 4)
                f1 = round(2 * (prec * rec) / (prec + rec) if (prec + rec) > 0 else 0.0, 4)

                model_record["accuracyBenchmark"] = {
                    "status": "COMPLETED",
                    "sampleSize": real_count + fake_count,
                    "accuracy": acc,
                    "precision": prec,
                    "recall": rec,
                    "f1Score": f1,
                    "confusionMatrix": {"TP": tp, "FP": fp, "TN": tn, "FN": fn}
                }
                print(f"    [OK] Benchmark Accuracy: {round(acc*100, 2)}% (F1: {f1})")
            else:
                model_record["accuracyBenchmark"] = {
                    "status": "NOT AVAILABLE",
                    "reason": "Insufficient dataset samples in evaluation_dataset/ (Sanity smoke test only — insufficient for accuracy evaluation)"
                }
                print("    [!] EVIDENCE-X BENCHMARK RESULT: NOT AVAILABLE (Insufficient dataset samples)")

        except Exception as err:
            print(f"    [!] COULD NOT EVALUATE MODEL '{m_id}': {err}")
            model_record["status"] = "NOT EVALUATED"
            model_record["error"] = str(err)

        evaluation_report_data.append(model_record)

    out_json = base_dir / "eval_results.json"
    with open(out_json, "w") as f:
        json.dump(evaluation_report_data, f, indent=2)

    print("\n" + "=" * 80)
    print("EVALUATION COMPLETED CLEANLY! Empirical data saved to eval_results.json")
    print("=" * 80)

if __name__ == "__main__":
    run_evaluation()
