# Codex Prompt — EVIDENCE-X / TruthLens Project

You are working on **EVIDENCE-X**, an AI-powered digital forensic evidence verification platform built for **Smart India Hackathon 2024 (PS-27)**. The full project context is in `CODEX_CONTEXT.md` at the project root — **read that file first before doing anything else.**

---

## PROJECT LOCATION
```
C:\Users\Win11\Desktop\EVIDENCE-X\
```

## MANDATORY FIRST STEP
Read `C:\Users\Win11\Desktop\EVIDENCE-X\CODEX_CONTEXT.md` completely before touching any file. It contains:
- Full tech stack (React 18 + TypeScript + Vite + Tailwind v4 + FastAPI)
- Complete file structure with every file's purpose
- All backend API endpoints with request/response shapes
- TypeScript data models (EvidenceRecord, ForensicFinding, etc.)
- CSS design system and neumorphic class conventions
- Routing architecture (pure React state — NO React Router)
- The 5-step forensic verification pipeline
- All gotchas, patterns and coding conventions

---

## HOW TO START THE SERVERS

**Backend (Terminal 1):**
```powershell
cd C:\Users\Win11\Desktop\EVIDENCE-X\backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Frontend (Terminal 2):**
```powershell
cd C:\Users\Win11\Desktop\EVIDENCE-X\frontend
npm run dev
```

- Frontend runs at: `http://localhost:5173`
- Backend runs at: `http://127.0.0.1:8000`

---

## KEY RULES TO FOLLOW

1. **NO React Router** — navigation is pure state via `navigateToPage(pageName)` in `App.tsx`
2. **Tailwind v4** — no `tailwind.config.js`, uses `@import "tailwindcss"` in `index.css`
3. **Light theme only** — background always `#EBF4F9`, never use `dark:` prefix
4. **Neumorphic CSS classes** — use `neu-card`, `neu-inset`, `neu-button`, `neu-pill` — never raw box-shadows
5. **Icons** — use Material Symbols: `<span className="material-symbols-outlined">icon_name</span>` — no emoji, no icon libraries
6. **EvidenceRecord.analysis** field is REQUIRED — always include it when creating mock objects
7. **Timer refs** — use `useRef<any>(null)` for setTimeout/setInterval — no `NodeJS.Timeout`
8. **z-index layers** — Navbar=z-50, Sidebar=z-40, Modals=z-[999]
9. **Text colors** — primary `#0F172A`, secondary `#475569`, accent `#2563EB`
10. **Rounded** — `rounded-2xl` for cards, `rounded-xl` for smaller elements
11. After every code change, run `npm run build` inside `frontend/` to verify 0 TypeScript errors

---

## CURRENT WORKING STATE

The app currently works end-to-end:
- Landing page → click "Launch Evidence Review" → Dashboard
- Upload page: select file → click analyze → `AnalysisProgressPopup` modal shows 6 animated steps → navigate to Evidence Detail
- Evidence Detail page: shows `ConfidenceGauge`, `ForensicVerificationPanel` (5 PASS/WARN/FLAG checks), media player, audit log, AI assistant
- Evidence Registry: lists all analyzed evidence
- Cases: manage case dossiers

---

## YOUR TASK

[REPLACE THIS SECTION WITH WHAT YOU WANT CODEX TO BUILD/FIX]

Examples of how to phrase tasks:
- "Add a [feature] to [file/page]"
- "Fix the bug where [describe bug]"
- "Create a new page for [purpose]"
- "Improve the UI of [component] to show [new data]"
- "Add a new backend endpoint that [does X] and wire it to the frontend"

---

## VERIFICATION CHECKLIST (run after every change)

```powershell
# 1. TypeScript build must pass with 0 errors:
cd C:\Users\Win11\Desktop\EVIDENCE-X\frontend && npm run build

# 2. Test the API endpoint (replace ID as needed):
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/evidence

# 3. Visually check the UI at http://localhost:5173
```
