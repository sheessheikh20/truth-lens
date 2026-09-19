from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.models.evidence import CaseCreate, CaseRecord
from app.utils.storage import save_case, get_case, list_all_cases, get_evidence_result, save_evidence_result
from app.utils.db import db_manager

router = APIRouter(prefix="/api/cases", tags=["Case Management"])

def generate_case_id() -> str:
    timestamp_str = datetime.utcnow().strftime("%Y")
    unique_counter = str(len(list_all_cases()) + 1).zfill(3)
    return f"CX-{timestamp_str}-{unique_counter}"

@router.post("", response_model=CaseRecord)
def create_case(case_in: CaseCreate):
    case_id = generate_case_id()
    new_case = {
        "caseId": case_id,
        "title": case_in.title,
        "description": case_in.description,
        "investigator": case_in.investigator,
        "createdAt": datetime.utcnow().isoformat() + "Z",
        "evidenceIds": [],
        "status": "OPEN"
    }
    save_case(case_id, new_case)
    return new_case

@router.get("", response_model=List[CaseRecord])
def list_cases():
    return list_all_cases()

@router.get("/{case_id}")
def get_case_details(case_id: str):
    case_record = get_case(case_id)
    if not case_record:
        raise HTTPException(status_code=404, detail="Case not found")
    
    evidence_items = []
    for eid in case_record.get("evidenceIds", []):
        ev = get_evidence_result(eid)
        if ev:
            evidence_items.append(ev)
            
    return {
        "case": case_record,
        "evidenceItems": evidence_items
    }

class AssignEvidenceReq(BaseModel):
    evidenceId: str

@router.post("/{case_id}/assign")
@router.post("/{case_id}/evidence")
def assign_evidence_to_case(case_id: str, payload: AssignEvidenceReq):
    case_record = get_case(case_id)
    if not case_record:
        raise HTTPException(status_code=404, detail="Case not found")
    
    evidence_id = payload.evidenceId
    evidence = get_evidence_result(evidence_id)
    if not evidence:
        raise HTTPException(status_code=404, detail="Evidence not found")

    evidence["caseId"] = case_id
    save_evidence_result(evidence_id, evidence)

    db_manager.insert_audit_event(
        evidence_id,
        "CASE_ASSIGNED",
        actor="Senior Forensic Investigator",
        description=f"Evidence {evidence_id} linked to Case Dossier {case_id}"
    )

    return {"message": f"Evidence {evidence_id} assigned to Case {case_id}", "case": get_case(case_id)}
