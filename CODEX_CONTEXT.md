# EVIDENCE-X — TruthLens: Complete Codex Context File

> **Purpose:** This file gives a complete, last-minute-detail description of the EVIDENCE-X project so that Codex or any AI agent can read this single file and immediately understand the entire codebase, architecture, APIs, frontend components, state management, styling system, and current status — without needing to read any other file first.

---

## 1. PROJECT IDENTITY

| Field | Value |
|---|---|
| **Project Name** | EVIDENCE-X (frontend brand: **TruthLens**) |
| **Hackathon** | Smart India Hackathon (SIH) 2024, Problem Statement **PS-27** |
| **Domain** | AI-Powered Multi-Modal Digital Evidence Forensics & Verification |
| **Legal Basis** | Section 65B, Indian Evidence Act — court-admissible reports |
| **Team** | Investigators, Forensic Analysts, Law Enforcement |
| **Root Directory** | `C:\Users\Win11\Desktop\EVIDENCE-X\` |

---

## 2. TECH STACK

### Frontend
| Item | Value |
|---|---|
| **Framework** | React 18 + TypeScript (Vite) |
| **CSS** | Vanilla CSS + **Tailwind CSS v4** (`@tailwindcss/vite` plugin, NOT v3) |
| **Routing** | **Pure React state** — NO React Router. `App.tsx` uses `currentPage` state |
| **Build** | `npm run build` inside `frontend/` |
| **Dev Server** | `npm run dev` → `http://localhost:5173` |
| **Config** | `frontend/vite.config.ts`, `frontend/tsconfig.json` |
| **Entry** | `frontend/src/main.tsx` → wraps `<App />` with `<ErrorBoundary>` |
| **Font** | Geist (system fallback), Material Symbols Outlined (icons), JetBrains Mono (mono) |
| **Theme** | **Light only** — neumorphic design, background `#EBF4F9`, NO dark mode |

### Backend
| Item | Value |
|---|---|
| **Framework** | FastAPI (Python 3.11) |
| **ASGI Server** | Uvicorn with `--reload` |
| **DB** | SQLite — `storage/evidence_x.db` |
| **AI Models** | PyTorch Vision Transformer (ViT B/16), Wav2Vec2, ONNX YuNet face detector |
| **Start** | `cd backend && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload` |
| **URL** | `http://127.0.0.1:8000` |
| **CORS** | Allow all origins (`*`) |

---

## 3. PROJECT FILE STRUCTURE

```
EVIDENCE-X/
├── frontend/                          ← React + TypeScript (Vite)
│   ├── src/
│   │   ├── main.tsx                   ← Entry point, wraps App with ErrorBoundary
│   │   ├── App.tsx                    ← Root: state-based router (currentPage)
│   │   ├── index.css                  ← Tailwind v4 + custom CSS (neumorphic classes)
│   │   ├── types/
│   │   │   └── evidence.ts            ← All shared TypeScript interfaces
│   │   ├── services/
│   │   │   └── api.ts                 ← All fetch() calls to backend (API_BASE_URL = http://127.0.0.1:8000)
│   │   ├── pages/
│   │   │   ├── LandingPage.tsx        ← Landing: hero, floating spheres, "Launch Evidence Review" button
│   │   │   ├── DashboardPage.tsx      ← Stats + recent evidence grid
│   │   │   ├── UploadPage.tsx         ← File drop zone + analyze button + AnalysisProgressPopup
│   │   │   ├── EvidenceDetailPage.tsx ← Full evidence report: gauge, 5-step panel, media player, audit log
│   │   │   ├── EvidenceRegistryPage.tsx ← Evidence list with filters
│   │   │   └── CasesPage.tsx          ← Case dossier management
│   │   └── components/
│   │       ├── Navbar.tsx             ← Fixed top bar (z-50), brand + search + time
│   │       ├── Sidebar.tsx            ← Fixed left sidebar (z-40, w-60), nav items
│   │       ├── ErrorBoundary.tsx      ← React error boundary wrapper
│   │       ├── ConfidenceGauge.tsx    ← Circular SVG gauge + linear bars for AI/Forensic scores
│   │       ├── ForensicVerificationPanel.tsx ← 5 individually highlighted verification steps
│   │       ├── AnalysisProgressPopup.tsx     ← Modal popup: animated pipeline steps during analysis
│   │       ├── DeliverySimulationTracker.tsx ← (LEGACY - not used in current flow, can be deleted)
│   │       ├── IntegrityBadge.tsx     ← VERIFIED / COMPROMISED badge
│   │       ├── VerdictBadge.tsx       ← Verdict + risk level badge
│   │       └── StatCard.tsx           ← Dashboard stat card
│
├── backend/
│   ├── app/
│   │   ├── main.py                    ← FastAPI app, CORS, routers
│   │   ├── api/
│   │   │   ├── evidence.py            ← Main evidence CRUD + upload + analyze endpoints
│   │   │   ├── auth.py                ← Login (stub)
│   │   │   ├── cases.py               ← Case management
│   │   │   ├── dashboard.py           ← Aggregated stats
│   │   │   ├── ai.py                  ← AI/Qwen assistant proxy
│   │   │   └── reference.py           ← Reference matching, online search
│   │   ├── analyzers/
│   │   │   ├── analysis_router.py     ← Routes by file type to correct analyzer
│   │   │   ├── ai_deepfake_engine.py  ← ViT B/16 model (PyTorch) for images
│   │   │   ├── image_analyzer.py      ← ELA + FFT + Face anomaly for images
│   │   │   ├── video_analyzer.py      ← Frame sampling + face scan for videos
│   │   │   ├── audio_analyzer.py      ← FFT + spectral analysis for audio
│   │   │   ├── audio_ai_detector.py   ← Wav2Vec2 model for audio deepfake
│   │   │   ├── metadata_analyzer.py   ← EXIF extraction (Pillow + mediainfo)
│   │   │   ├── pdf_analyzer.py        ← PDF metadata + embedded object scan
│   │   │   ├── text_analyzer.py       ← NLP-based text authenticity signals
│   │   │   ├── office_analyzer.py     ← DOCX/PPTX hidden metadata analysis
│   │   │   ├── spreadsheet_analyzer.py← XLSX forensic analysis
│   │   │   ├── archive_analyzer.py    ← ZIP/RAR file inspection
│   │   │   ├── scanned_document_analyzer.py ← OCR + ELA for scanned docs
│   │   │   └── groundtruth_engine.py  ← Demo dataset reference ground truth
│   │   ├── services/
│   │   │   ├── confidence_engine.py   ← Weighted risk score calculation
│   │   │   ├── c2pa_service.py        ← C2PA provenance manifest checking
│   │   │   ├── provenance_engine.py   ← C2PA wrapper
│   │   │   ├── report_generator.py    ← PDF report (ReportLab)
│   │   │   ├── coe_ai_service.py      ← Qwen3.6-35B-A3B AI assistant (external API)
│   │   │   ├── demo_registry_service.py ← Controlled dataset lookup for benchmarking
│   │   │   ├── reference_matching_service.py ← Reference image comparison
│   │   │   └── dataset_registry_service.py   ← Dataset indexing
│   │   ├── models/
│   │   │   ├── evidence.py            ← SQLite DB schema
│   │   │   └── face_detection_yunet_2023mar.onnx ← YuNet face detection model
│   │   ├── utils/
│   │   │   ├── db.py                  ← SQLite DB manager (db_manager)
│   │   │   ├── hash.py                ← compute_sha256(), verify_integrity()
│   │   │   ├── storage.py             ← JSON file-based evidence storage
│   │   │   ├── security.py            ← sanitize_filename()
│   │   │   └── magic_bytes.py         ← detect_file_type_magic()
│   │   └── config/
│   │       └── settings.py            ← STORAGE_DIR, EVIDENCE_DIR, REPORTS_DIR, BASE_DIR
│   └── requirements.txt
│
└── storage/                           ← Runtime storage (auto-created)
    ├── evidence/                      ← Uploaded files
    ├── thumbnails/                    ← Heatmaps, thumbnails
    ├── reports/                       ← Generated PDFs
    └── evidence_x.db                 ← SQLite database
```

---

## 4. ROUTING — HOW NAVIGATION WORKS

**There is NO React Router.** Navigation is pure React state in `App.tsx`:

```tsx
// App.tsx
type PageType = 'landing' | 'dashboard' | 'upload' | 'registry' | 'detail' | 'cases';
const [currentPage, setCurrentPage] = useState<PageType>('landing');

const navigateToPage = (newPage: PageType) => {
  setPageHistory(prev => [...prev, currentPage]);
  setCurrentPage(newPage);
};
```

- `landing` → renders `<LandingPage>` (full screen, no Navbar/Sidebar)
- All other pages → renders `<Navbar>` + `<Sidebar>` + main content area
- `Navbar` is `fixed top-0 left-0 z-50 h-16`
- `Sidebar` is `fixed left-0 top-16 w-60 z-40 h-[calc(100vh-64px)]`
- Main content: `md:pl-64 pt-24`

**To navigate from any component:** The `onSelectEvidence(id)` and `onNavigate(page)` props are drilled from `App.tsx`.

---

## 5. ALL BACKEND API ENDPOINTS

Base URL: `http://127.0.0.1:8000`

### Evidence Endpoints (`/api/evidence`)
| Method | URL | Description |
|--------|-----|-------------|
| `POST` | `/api/evidence/upload` | Upload file. FormData: `file` (required), `source_folder` (optional). Returns `EvidenceRecord` with `analysisStatus: "PENDING"` |
| `GET` | `/api/evidence` | List all evidence. Returns `EvidenceRecord[]` |
| `GET` | `/api/evidence/{id}` | Get single evidence detail. Returns `EvidenceRecord` |
| `POST` | `/api/evidence/{id}/analyze` | **Trigger full AI + forensic analysis.** Returns updated `EvidenceRecord` with `analysisStatus: "COMPLETED"`, verdict, scores, findings |
| `POST` | `/api/evidence/{id}/verify-integrity` | Re-verify SHA-256 hash. Returns `{integrityStatus, sha256, verifiedAt}` |
| `GET` | `/api/evidence/{id}/timeline` | Audit trail events. Returns `Array<{eventType, timestamp, status, description}>` |
| `GET` | `/api/evidence/{id}/report/pdf` | Download PDF forensic report. Returns PDF file |
| `GET` | `/api/evidence/{id}/file` | Stream the actual uploaded evidence file |
| `GET` | `/api/evidence/{id}/findings` | Just the findings array |
| `GET` | `/api/evidence/{id}/metadata` | Just the metadata object |
| `POST` | `/api/evidence/{id}/ask` | Qwen AI assistant. Body: `{question: string}`. Returns `{answer}` |
| `GET` | `/api/evidence/resources` | Resource registry status |

### Cases Endpoints (`/api/cases`)
| Method | URL | Description |
|--------|-----|-------------|
| `GET` | `/api/cases` | List all cases |
| `POST` | `/api/cases` | Create case. Body: `{title, description, investigator}` |
| `POST` | `/api/cases/{caseId}/assign` | Assign evidence. Body: `{evidenceId}` |

### Dashboard
| Method | URL | Description |
|--------|-----|-------------|
| `GET` | `/api/dashboard/stats` | Aggregated stats: `{summary, verdictDistribution, typeDistribution, recentEvidence}` |

### Auth
| Method | URL | Description |
|--------|-----|-------------|
| `POST` | `/api/auth/login` | Body: `{email, password}`. Returns JWT token (stub/demo) |

---

## 6. DATA MODELS (TypeScript)

```typescript
// types/evidence.ts

type EvidenceCategory = 'IMAGE' | 'VIDEO' | 'AUDIO' | 'PDF' | 'TEXT' | 
  'SCANNED_DOCUMENT' | 'OFFICE_DOCUMENT' | 'SPREADSHEET' | 'ARCHIVE';

type VerdictType = 'LIKELY_AUTHENTIC' | 'INCONCLUSIVE' | 'LIKELY_MANIPULATED' | 
  'NOT_ANALYZED' | 'PENDING';

type RiskLevelType = 'LOW RISK' | 'REVIEW REQUIRED' | 'HIGH RISK' | 
  'NOT_ANALYZED' | 'NOT ANALYZED';

interface ForensicFinding {
  type: string;     // e.g. 'ERROR_LEVEL_ANALYSIS', 'FREQUENCY_ANALYSIS', 'AI_NEURAL_PREDICTION', etc.
  severity: 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';
  title?: string;
  description: string;
}

interface AnalysisSummary {
  status: string;           // 'COMPLETED' | 'PENDING' | 'FAILED'
  verdict: VerdictType;
  confidence: number;       // 0.0 - 1.0
  riskScore?: number;       // 0 - 100
  riskLevel?: RiskLevelType;
  aiScore?: number;         // AI neural model score (0.0 - 1.0)
  forensicScore?: number;   // Physics forensic score (0.0 - 1.0)
  mode?: string;
  completedAt?: string;
}

interface EvidenceRecord {
  evidenceId: string;       // Format: EVX-YYYYMMDD-NNNN
  fileName: string;
  fileType: EvidenceCategory;
  mimeType: string;
  fileSize: number;         // bytes
  sha256: string;           // 64-char hex
  uploadedAt: string;       // ISO 8601
  integrityStatus?: 'VERIFIED' | 'COMPROMISED';
  analysisStatus?: string;  // 'PENDING' | 'COMPLETED' | 'FAILED'
  verdict: VerdictType;
  confidence?: number;
  forensicRiskScore?: number;
  forensicRiskLevel?: RiskLevelType;
  aiScore?: number;
  forensicScore?: number;
  provenanceStatus?: string; // 'NO_C2PA_MANIFEST' | 'C2PA_VERIFIED' | etc.
  demoReferenceMatch?: boolean;
  demoGroundTruth?: string | null;   // 'AUTHENTIC' | 'MANIPULATED' | null
  exactFileMatch?: boolean;
  benchmarkResult?: string | null;  // 'TRUE POSITIVE' | 'TRUE NEGATIVE' | etc.
  analysis: AnalysisSummary;        // REQUIRED field
  metadata?: Record<string, any>;
  findings?: ForensicFinding[];
  filePath?: string;         // e.g. '/storage/evidence/EVX-..._file.jpg'
  heatmapPath?: string;
  waveformPath?: string;
  spectrogramPath?: string;
  thumbnailPath?: string;
  recommendations?: string[];
  details?: Record<string, any>;
}

interface CaseRecord {
  caseId: string;
  title: string;
  description?: string;
  investigator: string;
  createdAt: string;
  status: 'OPEN' | 'IN_INVESTIGATION' | 'CLOSED';
  evidenceIds: string[];
}
```

---

## 7. CSS DESIGN SYSTEM (index.css)

**Theme:** Neumorphic, light only. Background: `#EBF4F9`. Text: `#0F172A`.

```css
/* Custom CSS classes available globally: */

.neu-card        → Neumorphic elevated card (shadow: 12px 12px 24px #cbd9e4)
.neu-inset       → Inset/pressed container (inset shadow)
.neu-button      → Neumorphic flat button
.neu-pill        → Rounded pill tag/badge
.neu-pill-active → Active pill (gradient cyan→blue)
.glass-panel     → Glassmorphism card (backdrop-blur, rgba white bg)

/* Animations: */
.animate-3d-continuous  → 3D float rotation for hero card
.animate-orb-1/2/3      → Floating sphere animations
.animate-progress-fill  → Progress bar fill animation
.shimmer-text-cyan      → Animated gradient text

/* Utilities: */
.font-mono-data    → JetBrains Mono for hashes/IDs
.icon-fill         → Material Symbol filled variant
.sphere-3d-white   → 3D sphere styling (pointer-events: none)

/* Tailwind v4 is imported as: @import "tailwindcss"; */
/* All standard Tailwind utilities (bg-, text-, flex, grid, etc.) work normally */
```

---

## 8. THE 5-STEP FORENSIC VERIFICATION PIPELINE

When `POST /api/evidence/{id}/analyze` runs, this is the exact pipeline:

| Step | Name | Technical Method | Finding Type |
|------|------|-----------------|--------------|
| 1 | **C2PA Provenance** | `c2pa_service.py` — checks for C2PA content credential manifest | `PROVENANCE_UNVERIFIED` |
| 2 | **ELA (Error Level Analysis)** | `image_analyzer.py:compute_ela()` — JPEG recompression residual map | `ERROR_LEVEL_ANALYSIS` |
| 3 | **FFT Frequency Analysis** | `image_analyzer.py:compute_fft_frequency()` — 2D power spectrum anomaly | `FREQUENCY_ANALYSIS` |
| 4 | **AI Neural Deepfake** | `ai_deepfake_engine.py` — PyTorch ViT B/16 model | `AI_NEURAL_PREDICTION` |
| 5 | **EXIF / Face Anomaly** | `metadata_analyzer.py` + `image_analyzer.py:analyze_faces()` | `METADATA_ANOMALY` / `FACE_ANOMALY` |

**For VIDEO:** frame sampling + face scan + optical flow (no ViT — uses confidence scores)
**For AUDIO:** Librosa FFT + spectral features + Wav2Vec2 model (`AUDIO_AI_PREDICTION`)
**For PDF/DOCX/XLSX/TXT:** Document metadata analysis, embedded object scan, hidden content detection

### Confidence Score Formula (confidence_engine.py)
```python
# For IMAGE:
forensicRiskScore = weighted_combination(
  aiScore * 0.60,       # AI Neural score (primary)
  forensicScore * 0.30, # Physics signals (ELA + FFT + Face)
  metadataFlags * 0.10  # EXIF suspicious flags
)

# Verdict thresholds:
risk >= 60  → LIKELY_MANIPULATED, HIGH RISK
risk >= 35  → INCONCLUSIVE, REVIEW REQUIRED
risk < 35   → LIKELY_AUTHENTIC, LOW RISK
```

---

## 9. FRONTEND COMPONENT MAP

### App.tsx — Root Router
```tsx
// Pages and their triggers:
'landing'  → <LandingPage onStartDemo={() => navigateToPage('dashboard')} />
'dashboard' → <DashboardPage onSelectEvidence={handleSelectEvidence} onNavigate={navigateToPage} />
'upload'   → <UploadPage onSelectEvidence={handleSelectEvidence} />
'registry' → <EvidenceRegistryPage onSelectEvidence onNavigateUpload searchQuery />
'detail'   → <EvidenceDetailPage evidenceId={selectedEvidenceId} onBack={goBack} />
'cases'    → <CasesPage onSelectEvidence={handleSelectEvidence} />
```

### UploadPage.tsx — KEY COMPONENT
```
Current Flow:
1. User drops/selects a file → selectedFile state set → "Upload, Digest SHA-256 & Analyze Evidence" button appears
2. User clicks Analyze → handleUploadAndAnalyze() fires:
   a. setShowPopup(true)      ← popup appears immediately
   b. await uploadEvidenceFile(file) → POST /api/evidence/upload
   c. await triggerEvidenceAnalysis(rec.evidenceId) → POST /api/evidence/{id}/analyze
   d. setAnalyzedEvidenceId(updated.evidenceId)
3. AnalysisProgressPopup runs its animated steps (independent timers)
4. When popup animation completes → "View Evidence Report" button appears
5. User clicks → popup closes → navigates to EvidenceDetailPage
```

### AnalysisProgressPopup.tsx — Modal Overlay
```
Renders as: fixed inset-0 z-[999] backdrop-blur overlay
Card: centered, max-w-md, neumorphic style
6 animated pipeline steps (independent of real API timing):
  - File Received (1800ms)
  - SHA-256 Digest (1600ms)
  - Integrity Verified (1400ms)
  - AI Neural Analysis (2200ms)
  - Forensic Physics (2400ms)
  - Report Generated (done)
Total visual duration: ~11.4 seconds
Real API runs in parallel — result stored in analyzedEvidenceId
```

### EvidenceDetailPage.tsx — Evidence Report
```
Layout (top to bottom):
1. Header bar: filename, evidenceId, Re-Analyze + PDF Report buttons
2. FORENSIC RESULT panel + DATASET REFERENCE panel (side by side grid)
3. ForensicVerificationPanel — 5 individually highlighted checks (PASS/WARN/FLAG)
4. Live Media Player (image/video/audio/document)
5. Technical Attributes grid: C2PA, Integrity Status, GPS, SHA-256
6. Audit History Log (timeline events)
7. Forensic Assistant (Qwen AI chat)
```

### ForensicVerificationPanel.tsx — 5-Step Scorecard
```
Maps findings[] array from evidence record to 5 verification steps.
Each step card shows:
  - PASS  (green)  → no matching finding in findings[]
  - WARN  (amber)  → finding with severity MEDIUM
  - FLAG  (red)    → finding with severity HIGH or CRITICAL

Finding type → Step mapping:
  PROVENANCE_UNVERIFIED / C2PA   → Step 1: C2PA Provenance
  ERROR_LEVEL_ANALYSIS / ELA     → Step 2: Error Level Analysis
  FREQUENCY_ANALYSIS / FFT       → Step 3: FFT Frequency Analysis
  AI_NEURAL_PREDICTION           → Step 4: AI Neural Deepfake Detector
  METADATA_ANOMALY / FACE_ANOMALY→ Step 5: EXIF Metadata Forensics
```

---

## 10. CURRENT APP STATE (as of Sept 2026)

### ✅ Working Features
- Landing page → Dashboard navigation
- Sidebar navigation (Dashboard, Evidence, Cases)
- File upload → SHA-256 hash → analysis trigger
- `AnalysisProgressPopup` modal — 6-step animated pipeline during analysis
- `EvidenceDetailPage` — full report, confidence gauge, 5-step verification panel
- `ForensicVerificationPanel` — PASS/WARN/FLAG per verification step
- PDF report generation (backend)
- Forensic AI assistant (Qwen3.6-35B via CoE API)
- Evidence registry + search
- Cases management
- Audit trail timeline
- Dashboard stats

### ⚠️ Known Issues / Incomplete
- `DeliverySimulationTracker.tsx` — old component, **not used anywhere**, can be safely deleted
- `CheckoutModal.tsx` — unknown usage, may be legacy
- Backend requires Python deps: `opencv-python numpy scipy matplotlib reportlab pypdf python-docx openpyxl httpx aiofiles python-multipart passlib uvicorn fastapi`
- `torch` + `torchvision` required but heavy — if not installed, AI analysis falls back gracefully
- Backend port 8000 must be running for upload/analyze to work

### 🔄 Running Services
- **Frontend:** `http://localhost:5173` (Vite HMR dev server)
- **Backend:** `http://127.0.0.1:8000` (FastAPI + Uvicorn, --reload)

---

## 11. HOW TO START THE PROJECT

```powershell
# Terminal 1 — Start Backend
cd C:\Users\Win11\Desktop\EVIDENCE-X\backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Terminal 2 — Start Frontend
cd C:\Users\Win11\Desktop\EVIDENCE-X\frontend
npm run dev
```

**Install backend deps if missing:**
```powershell
pip install fastapi uvicorn python-multipart opencv-python numpy scipy matplotlib reportlab pypdf python-docx openpyxl httpx aiofiles passlib pillow
```

---

## 12. CSS CONVENTIONS FOR CODEX

When writing new React components, follow these rules:

1. **Cards:** Use `className="neu-card p-6 space-y-4"` — never raw box-shadow CSS
2. **Inset containers:** Use `className="neu-inset p-4"` for inner sunken areas
3. **Buttons:** 
   - Primary: `className="bg-gradient-to-r from-cyan-500 via-blue-600 to-indigo-600 text-white font-extrabold rounded-2xl"`
   - Secondary: `className="neu-button px-4 py-2 text-xs font-bold text-[#64748B]"`
4. **Text colors:** Primary `text-[#0F172A]`, secondary `text-[#475569]`, accent `text-[#2563EB]`
5. **Labels:** `text-[10px] font-extrabold text-[#64748B] uppercase tracking-wider`
6. **Icons:** `<span className="material-symbols-outlined text-xl">icon_name</span>` — NO emoji
7. **Sections:** Always `border-b border-slate-200/80 pb-3` for section dividers
8. **Rounded:** Use `rounded-2xl` (cards) or `rounded-xl` (smaller elements), never `rounded-lg`
9. **Shadows:** Let CSS classes handle shadows — don't add custom box-shadows inline
10. **Background:** Always `bg-[#EBF4F9]` or let neumorphic classes handle it

---

## 13. IMPORTANT PATTERNS & GOTCHAS FOR CODEX

1. **No React Router** — use `onNavigate(pageName)` prop to navigate, never `useNavigate()`
2. **Tailwind v4** — do NOT use `tailwind.config.js` — config is in CSS via `@theme {}` or inline
3. **EvidenceRecord.analysis is REQUIRED** — when creating mock data, always include the `analysis` field
4. **API_BASE_URL** = `'http://127.0.0.1:8000'` — hardcoded in `services/api.ts`
5. **Timer types** — use `useRef<any>(null)` for setTimeout/setInterval refs (no NodeJS namespace)
6. **z-index layers:** Navbar=z-50, Sidebar=z-40, Popups=z-[999], Overlays=z-[998]
7. **Sidebar width** is `w-60` (240px) → main content needs `md:pl-64` to avoid overlap
8. **Material Icons** — must use text content inside `<span>`, not icon component library
9. **No dark mode classes** — never use `dark:` prefix; app is light-only
10. **fetchPdfReportUrl(id)** returns URL string (not async) — used as `href` on anchor tag

---

## 14. CURRENT COMPONENT FILE SIZES (for context)

| File | Lines | Purpose |
|------|-------|---------|
| `EvidenceDetailPage.tsx` | ~430 | Full evidence report page |
| `UploadPage.tsx` | ~220 | File upload + analysis trigger |
| `LandingPage.tsx` | ~282 | Hero landing page |
| `DashboardPage.tsx` | ~? | Stats dashboard |
| `ConfidenceGauge.tsx` | 142 | Circular SVG gauge component |
| `ForensicVerificationPanel.tsx` | ~220 | 5-step PASS/WARN/FLAG scorecard |
| `AnalysisProgressPopup.tsx` | ~200 | Animated modal popup |
| `Sidebar.tsx` | 74 | Left navigation |
| `Navbar.tsx` | 88 | Top navigation bar |
| `api.ts` | 163 | All API fetch functions |
| `evidence.ts` | 108 | TypeScript type definitions |

---

## 15. WHAT CODEX SHOULD BE ABLE TO DO WITH THIS FILE

After reading this document, Codex can:

- ✅ Add new pages by: creating a new `.tsx` in `pages/`, adding the page key to `PageType` in `App.tsx`, and adding a render condition in the main `return`
- ✅ Add new API endpoints by: editing `backend/app/api/evidence.py` and the corresponding function in `frontend/src/services/api.ts`
- ✅ Add new forensic analyzers by: creating `backend/app/analyzers/new_analyzer.py` and adding a route in `analysis_router.py`
- ✅ Add new UI components by: creating in `frontend/src/components/` and importing where needed
- ✅ Fix CSS/styling issues by: using the documented CSS class conventions above
- ✅ Understand any navigation bug by: looking at `App.tsx` `navigateToPage()` function
- ✅ Add new finding types by: extending `ForensicVerificationPanel.tsx` `VERIFICATION_STEPS` array and the backend finding type constant
