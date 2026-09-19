export type EvidenceCategory =
  | 'IMAGE'
  | 'VIDEO'
  | 'AUDIO'
  | 'PDF'
  | 'TEXT'
  | 'SCANNED_DOCUMENT'
  | 'OFFICE_DOCUMENT'
  | 'SPREADSHEET'
  | 'ARCHIVE';

export type VerdictType = 'LIKELY_AUTHENTIC' | 'INCONCLUSIVE' | 'LIKELY_MANIPULATED' | 'NOT_ANALYZED' | 'PENDING';

export type RiskLevelType = 'LOW RISK' | 'REVIEW REQUIRED' | 'HIGH RISK' | 'NOT_ANALYZED' | 'NOT ANALYZED';

export type IntegrityType = 'VERIFIED' | 'COMPROMISED';
export type IntegrityStatus = IntegrityType;

export interface ForensicFinding {
  type: string;
  severity: 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';
  title?: string;
  description: string;
}

export interface AnalysisSummary {
  status: string;
  verdict: VerdictType;
  confidence: number;
  riskScore?: number;
  riskLevel?: RiskLevelType;
  aiScore?: number;
  forensicScore?: number;
  aiIndicatorText?: string;
  mode?: string;
  completedAt?: string;
}

export interface EvidenceRecord {
  evidenceId: string;
  fileName: string;
  fileType: EvidenceCategory;
  modalityCategory?: string;
  mimeType: string;
  fileSize: number;
  sha256: string;
  uploadedAt: string;
  integrityStatus?: IntegrityType;
  integrity?: IntegrityType;
  analysisStatus?: string;
  verdict: VerdictType;
  confidence?: number;
  forensicRiskScore?: number;
  forensicRiskLevel?: RiskLevelType;
  aiScore?: number;
  forensicScore?: number;
  provenanceStatus?: string;
  provenance?: string;
  c2paDetails?: Record<string, any>;
  demoReferenceMatch?: boolean;
  demoGroundTruth?: string | null;
  demoSampleId?: string | null;
  demoSource?: string | null;
  exactFileMatch?: boolean;
  benchmarkStatus?: string | null;
  benchmarkResult?: string | null;
  caseId?: string | null;
  filePath?: string;
  thumbnailPath?: string;
  heatmapPath?: string;
  waveformPath?: string;
  spectrogramPath?: string;
  analysis: AnalysisSummary;
  metadata?: Record<string, any>;
  findings?: ForensicFinding[];
  supportingSignals?: string[];
  recommendations?: string[];
  details?: Record<string, any>;
}

export interface CaseRecord {
  caseId: string;
  title: string;
  description?: string;
  investigator: string;
  createdAt: string;
  status: 'OPEN' | 'IN_INVESTIGATION' | 'CLOSED';
  evidenceIds: string[];
}

export interface DashboardStats {
  totalEvidence: number;
  totalCases: number;
  authenticCount: number;
  manipulatedCount: number;
  inconclusiveCount: number;
  integrityVerifiedCount: number;
  integrityCompromisedCount: number;
  summary?: {
    totalEvidence: number;
    totalCases: number;
    integrityVerifiedRate: number;
    highRiskRate: number;
  };
  verdictDistribution?: Array<{ name: string; value: number }>;
  typeDistribution?: Array<{ name: string; value: number }>;
  recentEvidence: EvidenceRecord[];
}
