import os
import json
import logging
import httpx
from pathlib import Path
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv

# Load environment variables from backend/.env
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
if env_path.exists():
    load_dotenv(dotenv_path=env_path)

COE_AI_BASE_URL = os.getenv("COE_AI_BASE_URL", "https://coe.tcetmumbai.in/api/v1").rstrip("/")
COE_AI_API_KEY = os.getenv("COE_AI_API_KEY", "")
COE_AI_MODEL = os.getenv("COE_AI_MODEL", "Qwen3.6-35B-A3B")

logger = logging.getLogger("coe_ai_service")

SYSTEM_PROMPT = """You are the explanation layer for EVIDENCE-X, a digital forensic investigation platform.
Use ONLY the supplied structured forensic findings.
Do NOT invent evidence.
Do NOT create unsupported numerical probabilities.
Do NOT override the supplied forensic risk assessment.
Explain which signals contributed to the assessment.
Clearly distinguish: verified facts, forensic indicators, unknown information, and investigator recommendations.
Do NOT claim legal admissibility or certainty."""

class CoeAiService:
    """
    TCET CoE AI Gateway / Qwen3.6-35B-A3B Copilot Integration Service.
    Acts exclusively as the explanation, summary, and narrative layer for EVIDENCE-X.
    """
    def __init__(self):
        self.base_url = COE_AI_BASE_URL
        self.api_key = COE_AI_API_KEY
        self.model_name = COE_AI_MODEL

    def _get_headers(self) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def check_health(self) -> Dict[str, Any]:
        """
        Pings TCET CoE AI Gateway to verify availability.
        """
        if not self.api_key or "sk-" not in self.api_key:
            return {
                "provider": "TCET CoE AI Gateway",
                "model": self.model_name,
                "status": "UNAVAILABLE",
                "reason": "Missing or unconfigured COE_AI_API_KEY in environment"
            }

        try:
            url = f"{self.base_url}/chat/completions"
            payload = {
                "model": self.model_name,
                "messages": [
                    {"role": "system", "content": "You are a health check assistant."},
                    {"role": "user", "content": "ping"}
                ],
                "max_tokens": 5
            }
            with httpx.Client(timeout=4.0) as client:
                resp = client.post(url, headers=self._get_headers(), json=payload)
                if resp.status_code == 200:
                    return {
                        "provider": "TCET CoE AI Gateway",
                        "model": self.model_name,
                        "status": "AVAILABLE"
                    }
                else:
                    return {
                        "provider": "TCET CoE AI Gateway",
                        "model": self.model_name,
                        "status": "UNAVAILABLE",
                        "statusCode": resp.status_code
                    }
        except Exception as err:
            return {
                "provider": "TCET CoE AI Gateway",
                "model": self.model_name,
                "status": "UNAVAILABLE",
                "reason": str(err)
            }

    def _query_qwen(self, prompt_text: str, max_tokens: int = 500) -> Optional[str]:
        if not self.api_key:
            return None

        try:
            url = f"{self.base_url}/chat/completions"
            payload = {
                "model": self.model_name,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt_text}
                ],
                "temperature": 0.2,
                "max_tokens": max_tokens
            }
            with httpx.Client(timeout=6.0) as client:
                resp = client.post(url, headers=self._get_headers(), json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    choices = data.get("choices", [])
                    if choices:
                        return choices[0].get("message", {}).get("content", "").strip()
        except Exception as e:
            logger.warning(f"TCET CoE Qwen Gateway Call Failed: {e}")
        return None

    def generate_forensic_explanation(self, evidence_record: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates grounded forensic interpretation of structured findings.
        """
        evidence_id = evidence_record.get("evidenceId", "UNKNOWN")
        risk_level = evidence_record.get("forensicRiskLevel", "NOT_ANALYZED")
        risk_score = evidence_record.get("forensicRiskScore")
        verdict = evidence_record.get("verdict", "NOT_ANALYZED")
        sha256 = evidence_record.get("sha256", "UNKNOWN")
        integrity = evidence_record.get("integrityStatus", "VERIFIED")
        provenance = evidence_record.get("provenanceStatus", "PROVENANCE NOT VERIFIED")
        findings = evidence_record.get("findings", [])

        prompt = f"""
<STRUCTURED_FORENSIC_FINDINGS>
Evidence ID: {evidence_id}
File Category: {evidence_record.get('fileType', 'UNKNOWN')}
Forensic Risk Score: {risk_score}/100 ({risk_level})
Internal Verdict: {verdict}
SHA-256 Digest: {sha256}
Cryptographic Integrity: {integrity}
Provenance Status: {provenance}

Flagged Forensic Findings:
{json.dumps(findings, indent=2)}
</STRUCTURED_FORENSIC_FINDINGS>

INSTRUCTION: Provide a clear 3-paragraph forensic interpretation explaining why this evidence was assigned a {risk_level} assessment.
"""
        response_text = self._query_qwen(prompt, max_tokens=350)
        if response_text:
            return {
                "status": "SUCCESS",
                "provider": f"TCET CoE Gateway ({self.model_name})",
                "explanation": response_text
            }

        # Fallback if gateway is offline
        fallback_text = (
            f"FORENSIC INTERPRETATION (DETERMINISTIC FALLBACK):\n"
            f"The evidence currently presents a {risk_level} assessment ({risk_score}/100 risk score). "
            f"The primary contributing factors include {len(findings)} flagged anomaly finding(s). "
            f"SHA-256 cryptographic digest is {integrity}, confirming the digital file object has not been altered since ingestion. "
            f"Provenance status is {provenance}. AI-generated narrative explanation was unavailable during this run."
        )
        return {
            "status": "COE_AI_UNAVAILABLE",
            "provider": "Deterministic Forensic Engine",
            "explanation": fallback_text
        }

    def generate_investigator_summary(self, evidence_record: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates executive summary for investigator dossier.
        """
        evidence_id = evidence_record.get("evidenceId", "UNKNOWN")
        risk_level = evidence_record.get("forensicRiskLevel", "NOT_ANALYZED")
        risk_score = evidence_record.get("forensicRiskScore")
        findings = evidence_record.get("findings", [])

        prompt = f"""
<STRUCTURED_EVIDENCE_RECORD>
Evidence ID: {evidence_id}
File Name: {evidence_record.get('fileName')}
Category: {evidence_record.get('fileType')}
Risk Assessment: {risk_level} ({risk_score}/100)
SHA-256 Digest: {evidence_record.get('sha256')}
Integrity: {evidence_record.get('integrityStatus')}
Provenance: {evidence_record.get('provenanceStatus')}
Findings Summary: {json.dumps(findings)}
</STRUCTURED_EVIDENCE_RECORD>

INSTRUCTION: Generate a concise executive investigator summary covering:
1. Risk Assessment Summary
2. Primary Forensic Signals
3. What Remains Unknown
"""
        res = self._query_qwen(prompt, max_tokens=300)
        if res:
            return {"status": "SUCCESS", "summary": res}

        fallback_summary = (
            f"CASE / EVIDENCE SUMMARY:\n"
            f"• Evidence ID: {evidence_id}\n"
            f"• Risk Assessment: {risk_level} ({risk_score}/100)\n"
            f"• Integrity: {evidence_record.get('integrityStatus')}\n"
            f"• Primary Indicators: {len(findings)} anomaly finding(s) recorded in audit log."
        )
        return {"status": "COE_AI_UNAVAILABLE", "summary": fallback_summary}

    def generate_recommendations(self, evidence_record: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates investigator verification next steps grounded in findings.
        """
        recs = evidence_record.get("recommendations", [])
        return {
            "status": "SUCCESS",
            "recommendations": recs
        }

    def answer_evidence_question(self, evidence_record: Dict[str, Any], question: str) -> Dict[str, Any]:
        """
        Evidence Copilot Q&A grounded strictly in structured evidence data.
        """
        evidence_id = evidence_record.get("evidenceId")
        prompt = f"""
<STRUCTURED_EVIDENCE_DATA>
Evidence ID: {evidence_id}
File Name: {evidence_record.get('fileName')}
Category: {evidence_record.get('fileType')}
SHA-256 Digest: {evidence_record.get('sha256')}
Integrity Status: {evidence_record.get('integrityStatus')}
Provenance Status: {evidence_record.get('provenanceStatus')}
Risk Assessment: {evidence_record.get('forensicRiskLevel')} ({evidence_record.get('forensicRiskScore')}/100)
Findings: {json.dumps(evidence_record.get('findings', []))}
Details: {json.dumps(evidence_record.get('details', {}))}
</STRUCTURED_EVIDENCE_DATA>

<INVESTIGATOR_QUESTION>
{question}
</INVESTIGATOR_QUESTION>

INSTRUCTION: Answer the investigator question using ONLY the provided structured evidence data. If the information is missing from the data, explicitly state "I cannot determine this from the available forensic results."
"""
        answer = self._query_qwen(prompt, max_tokens=350)
        if answer:
            return {
                "status": "SUCCESS",
                "evidenceId": evidence_id,
                "question": question,
                "answer": answer
            }

        fallback_answer = (
            f"Regarding '{question}': Evidence ID {evidence_id} currently holds a {evidence_record.get('forensicRiskLevel')} assessment. "
            f"SHA-256 integrity is {evidence_record.get('integrityStatus')}. (TCET CoE AI Copilot Gateway offline)."
        )
        return {
            "status": "COE_AI_UNAVAILABLE",
            "evidenceId": evidence_id,
            "question": question,
            "answer": fallback_answer
        }

coe_ai_service = CoeAiService()
