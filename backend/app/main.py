import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config.settings import STORAGE_DIR
from app.api import auth, evidence, cases, dashboard, ai, reference
from app.utils.db import db_manager

app = FastAPI(
    title="EVIDENCE-X API",
    description="AI-Powered Multi-Modal Digital Evidence Forensics & Verification Platform (Smart India Hackathon PS-27)",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static Storage Mounting
if not STORAGE_DIR.exists():
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/storage", StaticFiles(directory=str(STORAGE_DIR)), name="storage")

# Include API Routers
app.include_router(auth.router)
app.include_router(evidence.router)
app.include_router(cases.router)
app.include_router(dashboard.router)
app.include_router(ai.router)
app.include_router(reference.router)

@app.get("/")
def root():
    return {
        "status": "ONLINE",
        "system": "EVIDENCE-X Digital Forensic Verification Platform",
        "tagline": "Verify. Analyze. Preserve. Trust the Evidence.",
        "version": "1.0.0",
        "database": "SQLite (storage/evidence_x.db)",
        "aiGateway": "TCET CoE Qwen3.6-35B-A3B Copilot Integration"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
