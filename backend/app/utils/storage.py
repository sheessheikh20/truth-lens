from pathlib import Path
from typing import Dict, Any, List, Optional
from app.utils.db import db_manager

def save_evidence_result(evidence_id: str, result_data: Dict[str, Any]) -> None:
    existing = db_manager.get_evidence(evidence_id)
    if existing:
        db_manager.update_evidence(evidence_id, result_data)
    else:
        db_manager.insert_evidence(result_data)

def get_evidence_result(evidence_id: str) -> Optional[Dict[str, Any]]:
    return db_manager.get_evidence(evidence_id)

def list_all_evidence_results() -> List[Dict[str, Any]]:
    return db_manager.list_all_evidence()

def append_audit_event(
    evidence_id: str,
    action: str,
    user: str = "Senior Forensic Investigator",
    status: str = "SUCCESS",
    description: str = ""
) -> Dict[str, Any]:
    return db_manager.insert_audit_event(evidence_id, action, actor=user, status=status, description=description)

def get_audit_timeline(evidence_id: str) -> List[Dict[str, Any]]:
    return db_manager.get_audit_timeline(evidence_id)

def save_case(case_id: str, case_data: Dict[str, Any]) -> None:
    db_manager.insert_case(case_data)

def get_case(case_id: str) -> Optional[Dict[str, Any]]:
    return db_manager.get_case(case_id)

def list_all_cases() -> List[Dict[str, Any]]:
    return db_manager.list_all_cases()
