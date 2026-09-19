# EVIDENCE-X — Final Source Code Consistency Audit Report

**Date**: August 19, 2026  
**Investigator**: Senior Forensic Officer (SIH PS-27)  
**Status**: COMPLETE & STRICTLY AUDITED AGAINST PHYSICAL SOURCE DISK

---

## 1. MANDATORY PHYSICAL DISK AUDIT METRICS

```text
0.45 IN PRODUCTION FALLBACKS:
0

DEFAULT RISK 50 IN PRODUCTION:
0

DUPLICATE PRODUCTION ASSIGNMENTS:
0

DUPLICATE PROVENANCE ROUTES:
0
```

---

## 2. STATIC SOURCE CODE SEARCH EVIDENCE (RECURSIVE RIPGREP RESULTS)

A full recursive static search was conducted across all files in `backend/app/`:

| Search Query / Pattern | Target Scope | Matches Found | Audit Classification |
| :--- | :--- | :---: | :--- |
| `0.45` | `backend/app/**/*.py` | **2** | Algorithmic thresholds (`ttr < 0.45` text stats, `avgFaceAnomalyScore > 0.45` face anomaly check). **Zero (0)** score fallbacks. |
| `forensic_score", 0.45` | `backend/app/**/*.py` | **0** | Cleanly removed. |
| `ai_score", 0.45` | `backend/app/**/*.py` | **0** | Cleanly removed. |
| `aiScore": 0.45` | `backend/app/**/*.py` | **0** | Cleanly removed. |
| `forensicScore": 0.45` | `backend/app/**/*.py` | **0** | Cleanly removed. |
| `forensicRiskScore": 50` | `backend/app/**/*.py` | **0** | Cleanly removed. |
| `get("forensic_score",` | `backend/app/**/*.py` | **0** | Cleanly removed (`vid_res.get("forensic_score")` retains `None`). |
| `get("ai_score",` | `backend/app/**/*.py` | **0** | Cleanly removed (`res.get("ai_score")` retains `None`). |
| `GET /api/evidence/{id}/provenance` | `backend/app/api/*.py` | **1** | Exactly ONE authoritative handler in `backend/app/api/evidence.py`. |

---

## 3. FILES CLEANED & MODIFIED ON DISK

1. `backend/app/analyzers/video_ai_detector.py`: Removed `, 0.20` fallback from `vid_res.get("forensic_score")`.
2. `backend/app/analyzers/analysis_router.py`: Removed `, 0.15` fallback from `aud_res.get("syntheticVoiceProb")`.
3. `backend/app/services/coe_ai_service.py`: Updated `generate_forensic_explanation` and `generate_investigator_summary` to fallback to `"NOT_ANALYZED"` and `None` instead of `"REVIEW REQUIRED"` and `50`.
4. `backend/app/services/report_generator.py`: Removed `50` fallback from `risk_score` extraction; safe formatting applied for `None` pre-analysis states in PDF headers.
5. `frontend/src/types/evidence.ts` & `frontend/src/components/VerdictBadge.tsx`: Added `NOT_ANALYZED` and `PENDING` states to TypeScript interfaces and UI badges.

---

## 4. SUITE VERIFICATION RESULTS

- `test_api_contract_hardening.py` $\rightarrow$ **5 / 5 PASSED** (0.017s)
- `test_forensic_hardening.py` $\rightarrow$ **11 / 11 PASSED** (0.177s)
- `test_end_to_end.py` $\rightarrow$ **PASSED** (227 records in SQLite DB)
- `evaluation/verify_master_demo_dossier.py` $\rightarrow$ **12 / 12 DEMO DOSSIER CHECKS PASSED**
- Frontend Production Build (`npm run build`) $\rightarrow$ **Built cleanly in 475ms** (0 errors)
