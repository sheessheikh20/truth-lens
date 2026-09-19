from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class UserLogin(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: Dict[str, Any]

class AuditEvent(BaseModel):
    timestamp: str
    action: str
    user: str
    status: str
    description: str

class AnalysisSummary(BaseModel):
    status: str  # PENDING, IN_PROGRESS, COMPLETED, FAILED
    verdict: str  # LIKELY_AUTHENTIC, INCONCLUSIVE, LIKELY_MANIPULATED
    confidence: float  # 0.0 to 1.0
    aiScore: float  # AI model engine score
    forensicScore: float  # Forensic signals score
    mode: str = "FULL_2LAYER_HYBRID"  # FULL_2LAYER_HYBRID, FALLBACK_FORENSIC
    completedAt: Optional[str] = None
    errorMessage: Optional[str] = None

class EvidenceMetadata(BaseModel):
    fileSize: int
    mimeType: str
    resolution: Optional[str] = None
    duration: Optional[float] = None
    device: Optional[str] = None
    software: Optional[str] = None
    createdTimestamp: Optional[str] = None
    gpsLocation: Optional[str] = None
    suspiciousFlags: List[str] = []

class EvidenceRecord(BaseModel):
    evidenceId: str
    fileName: str
    fileType: str  # IMAGE, VIDEO, AUDIO
    fileSize: int
    sha256: str
    uploadedAt: str
    integrity: str = "VERIFIED"  # VERIFIED, COMPROMISED
    analysis: AnalysisSummary
    metadata: EvidenceMetadata
    thumbnailPath: Optional[str] = None
    filePath: str
    caseId: Optional[str] = None
    findings: List[Dict[str, Any]] = []
    suspiciousFrames: List[Dict[str, Any]] = []
    heatmapPath: Optional[str] = None
    waveformPath: Optional[str] = None
    spectrogramPath: Optional[str] = None

class CaseCreate(BaseModel):
    title: str
    description: str
    investigator: str = "Admin Investigator"

class CaseRecord(BaseModel):
    caseId: str
    title: str
    description: str
    investigator: str
    createdAt: str
    evidenceIds: List[str] = []
    status: str = "OPEN"  # OPEN, IN_INVESTIGATION, CLOSED
