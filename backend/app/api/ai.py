from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional

from app.services.coe_ai_service import coe_ai_service
from app.utils.storage import get_evidence_result, append_audit_event

router = APIRouter(prefix="/api/evidence", tags=["TCET CoE AI Gateway & Evidence Copilot"])

@router.get("/ai/health")
def ai_gateway_health():
    """
    Returns TCET CoE AI Gateway connection and health status.
    """
    return coe_ai_service.check_health()

@router.post("/{evidence_id}/explanation")
def get_forensic_explanation(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence record not found")

    res = coe_ai_service.generate_forensic_explanation(record)
    append_audit_event(evidence_id, "AI_EXPLANATION_GENERATED", description=f"Generated Qwen forensic narrative explanation ({res['provider']})")
    return res

@router.post("/{evidence_id}/summary")
def get_investigator_summary(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence record not found")

    res = coe_ai_service.generate_investigator_summary(record)
    return res

@router.post("/{evidence_id}/recommendations")
def get_investigator_recommendations(evidence_id: str):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence record not found")

    res = coe_ai_service.generate_recommendations(record)
    return res

class QuestionRequest(BaseModel):
    question: str

@router.post("/{evidence_id}/ask")
def ask_evidence_question(evidence_id: str, payload: QuestionRequest):
    record = get_evidence_result(evidence_id)
    if not record:
        raise HTTPException(status_code=404, detail="Evidence record not found")

    if not payload.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    res = coe_ai_service.answer_evidence_question(record, payload.question)
    append_audit_event(evidence_id, "COPILOT_QA_SUBMITTED", description=f"Copilot Q&A: '{payload.question[:40]}...'")
    return res
