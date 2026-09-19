import { EvidenceRecord, CaseRecord, DashboardStats } from '../types/evidence';

const API_BASE_URL = 'http://127.0.0.1:8000';

export async function loginUser(email: string, password: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });
  if (!resp.ok) throw new Error('Invalid credentials');
  return resp.json();
}

export async function fetchEvidenceList(): Promise<EvidenceRecord[]> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence`);
  if (!resp.ok) throw new Error('Failed to fetch evidence list');
  return resp.json();
}

export async function fetchEvidenceDetail(evidenceId: string): Promise<EvidenceRecord> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}`);
  if (!resp.ok) throw new Error('Failed to fetch evidence detail');
  return resp.json();
}

export async function uploadEvidenceFile(file: File, sourceFolder?: string): Promise<EvidenceRecord> {
  const formData = new FormData();
  formData.append('file', file);
  if (sourceFolder) {
    formData.append('source_folder', sourceFolder);
  }

  const resp = await fetch(`${API_BASE_URL}/api/evidence/upload`, {
    method: 'POST',
    body: formData,
  });

  if (!resp.ok) throw new Error('Evidence upload failed');
  return resp.json();
}

export async function triggerEvidenceAnalysis(evidenceId: string): Promise<EvidenceRecord> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/analyze`, {
    method: 'POST',
  });

  if (!resp.ok) throw new Error('Analysis execution failed');
  return resp.json();
}

export const runEvidenceAnalysis = triggerEvidenceAnalysis;

export async function reVerifyIntegrity(evidenceId: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/verify-integrity`, {
    method: 'POST',
  });

  if (!resp.ok) throw new Error('Integrity verification failed');
  return resp.json();
}

export const verifyEvidenceIntegrity = reVerifyIntegrity;

export async function askEvidenceQuestion(evidenceId: string, question: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/ask`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  });

  if (!resp.ok) throw new Error('Qwen copilot query failed');
  return resp.json();
}

export async function fetchAuditTimeline(evidenceId: string): Promise<any[]> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/timeline`);
  if (!resp.ok) return [];
  return resp.json();
}

export function fetchPdfReportUrl(evidenceId: string): string {
  return `${API_BASE_URL}/api/evidence/${evidenceId}/report/pdf`;
}

export async function fetchCasesList(): Promise<CaseRecord[]> {
  const resp = await fetch(`${API_BASE_URL}/api/cases`);
  if (!resp.ok) throw new Error('Failed to fetch cases');
  return resp.json();
}

export const fetchCases = fetchCasesList;

export async function createCaseDossier(title: string, description: string = "", investigator: string = "Senior Forensic Investigator"): Promise<CaseRecord> {
  const resp = await fetch(`${API_BASE_URL}/api/cases`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title, description, investigator }),
  });

  if (!resp.ok) throw new Error('Failed to create case');
  return resp.json();
}

export const createNewCase = createCaseDossier;

export async function assignEvidenceToCase(caseId: string, evidenceId: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/cases/${caseId}/assign`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ evidenceId }),
  });

  if (!resp.ok) throw new Error('Failed to assign evidence to case');
  return resp.json();
}

export async function fetchDashboardStats(): Promise<DashboardStats> {
  const resp = await fetch(`${API_BASE_URL}/api/dashboard/stats`);
  if (!resp.ok) throw new Error('Failed to fetch dashboard stats');
  return resp.json();
}

export async function uploadExplicitReference(evidenceId: string, file: File): Promise<any> {
  const formData = new FormData();
  formData.append('file', file);
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/reference/upload`, {
    method: 'POST',
    body: formData,
  });
  if (!resp.ok) throw new Error('Explicit reference upload failed');
  return resp.json();
}

export async function searchOnlineReferences(evidenceId: string, sourceUrl?: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/reference/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sourceUrl }),
  });
  if (!resp.ok) {
    const errData = await resp.json().catch(() => ({}));
    throw new Error(errData.detail || 'Online reference search failed');
  }
  return resp.json();
}

export async function compareEvidenceToReference(evidenceId: string, referenceId: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/reference/compare`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ referenceId }),
  });
  if (!resp.ok) throw new Error('Comparative analysis failed');
  return resp.json();
}

export async function fetchEvidenceReferences(evidenceId: string): Promise<any> {
  const resp = await fetch(`${API_BASE_URL}/api/evidence/${evidenceId}/references`);
  if (!resp.ok) return { totalReferences: 0, references: [], comparisons: [] };
  return resp.json();
}
