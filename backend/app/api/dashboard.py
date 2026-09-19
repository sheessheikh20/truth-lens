from fastapi import APIRouter
from app.utils.storage import list_all_evidence_results

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard Aggregates"])

@router.get("/stats")
def get_dashboard_stats():
    all_evidence = list_all_evidence_results()
    
    total = len(all_evidence)
    analyzed = sum(1 for e in all_evidence if e.get("analysis", {}).get("status") == "COMPLETED")
    authentic = sum(1 for e in all_evidence if e.get("analysis", {}).get("verdict") == "LIKELY_AUTHENTIC")
    manipulated = sum(1 for e in all_evidence if e.get("analysis", {}).get("verdict") == "LIKELY_MANIPULATED")
    inconclusive = sum(1 for e in all_evidence if e.get("analysis", {}).get("verdict") == "INCONCLUSIVE")
    integrity_issues = sum(1 for e in all_evidence if e.get("integrity") == "COMPROMISED")

    # Multi-Modal Type Breakdown
    categories = [
        "IMAGE", "VIDEO", "AUDIO", "PDF", "TEXT",
        "SCANNED_DOCUMENT", "OFFICE_DOCUMENT", "SPREADSHEET", "ARCHIVE"
    ]
    types = {cat: 0 for cat in categories}
    
    for e in all_evidence:
        t = e.get("fileType", "IMAGE")
        types[t] = types.get(t, 0) + 1

    type_distribution = [{"name": k, "value": v} for k, v in types.items() if v > 0 or k in ["IMAGE", "VIDEO", "AUDIO", "PDF", "TEXT", "OFFICE_DOCUMENT", "ARCHIVE"]]

    verdict_distribution = [
        {"name": "Likely Authentic", "value": authentic, "color": "#10b981"},
        {"name": "Inconclusive", "value": inconclusive, "color": "#f59e0b"},
        {"name": "Likely Manipulated", "value": manipulated, "color": "#ef4444"}
    ]

    return {
        "summary": {
            "totalEvidence": total,
            "analyzed": analyzed,
            "likelyAuthentic": authentic,
            "likelyManipulated": manipulated,
            "inconclusive": inconclusive,
            "integrityIssues": integrity_issues
        },
        "verdictDistribution": verdict_distribution,
        "typeDistribution": type_distribution,
        "recentEvidence": all_evidence[:10]
    }
