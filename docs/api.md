# EVIDENCE-X REST API Reference

## Authentication
- `POST /api/auth/login`: Authenticate investigator (`admin@evidence-x.local` / `admin123`). Returns JWT bearer token.

## Evidence Ingestion & Verification
- `POST /api/evidence/upload`: Upload file, compute SHA-256 hash, extract EXIF metadata, save to `storage/evidence/`.
- `GET /api/evidence`: List all evidence records.
- `GET /api/evidence/{id}`: Retrieve detailed evidence record.
- `POST /api/evidence/{id}/verify-integrity`: Re-verify SHA-256 hash against original recorded hash.
- `POST /api/evidence/{id}/analyze`: Trigger 2-Layer AI + Forensic Signal analysis pipeline.
- `GET /api/evidence/{id}/timeline`: Retrieve chain of custody audit event log.
- `GET /api/evidence/{id}/report`: Download forensic PDF report.

## Dashboard & Cases
- `GET /api/dashboard/stats`: Retrieve top metric summary counters, verdict pie distribution, and type bar chart data.
- `POST /api/cases`: Create a new case dossier.
- `GET /api/cases`: List all cases.
- `POST /api/cases/{id}/assign`: Link evidence item to a case dossier.
