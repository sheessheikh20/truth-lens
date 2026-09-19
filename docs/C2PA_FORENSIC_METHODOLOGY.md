# EVIDENCE-X | C2PA Content Provenance Forensic Methodology

**Document Title**: Content Credentials & Cryptographic Provenance Architecture  
**Platform**: EVIDENCE-X Multi-Modal Forensic Platform  
**Specification Standard**: Coalition for Content Provenance and Authenticity (C2PA) / CA2PA v1.3  

---

## 1. Overview & Forensic Principles

C2PA (Content Credentials) provides cryptographic proof of origin, editing history, and metadata bindings for digital media.

> [!IMPORTANT]
> **C2PA IS PROVENANCE EVIDENCE, NOT A UNIVERSAL DEEPFAKE CLASSIFIER.**
>
> 1. **Absence of a C2PA manifest is NOT evidence of digital manipulation.** The vast majority of legacy cameras, smartphones, and media software do not yet sign media with C2PA credentials.
> 2. **Presence of a C2PA manifest does NOT guarantee media is authentic.** A generator can cryptographically sign synthetic images produced by Generative AI models.
> 3. **SHA-256 integrity and C2PA provenance operate independently.** SHA-256 verifies that the evidence file has not been altered since ingestion into EVIDENCE-X. C2PA verifies the origin and edits prior to ingestion.

---

## 2. Technical Validation Pipeline

EVIDENCE-X integrates the official `c2pa-python` SDK (backed by the native Rust `c2pa-rs` library) to perform local, offline cryptographic validation.

```mermaid
graph TD
    A[Ingested Evidence File] --> B[Binary JUMBF / c2pa Header Box Check]
    B --> C{Header Found?}
    C -- No --> D[NO_C2PA_MANIFEST]
    C -- Yes --> E[c2pa-python Rust Engine Parser]
    E --> F[Cryptographic Signature Validation]
    E --> G[Content Binding Hash Verification]
    E --> H[Trust & Cert Chain Inspection]
    F & G & H --> I{Validation Status}
    I -- Valid Signature & Binding --> J[SIGNATURE_VALID]
    I -- Invalid Signature / Tampered --> K[SIGNATURE_INVALID]
    I -- Content Hash Mismatch --> L[CONTENT_BINDING_INVALID]
```

---

## 3. Explicit C2PA Provenance States

| C2PA State | Meaning | Risk Signal Weight |
| :--- | :--- | :--- |
| `NO_C2PA_MANIFEST` | No C2PA manifest box present in binary header. Normal for legacy media. | Neutral (`prov_val = 0.10`) |
| `MANIFEST_FOUND_SIGNATURE_UNVERIFIED` | Header present; cryptographic validation unperformed. | Neutral (`prov_val = 0.10`) |
| `SIGNATURE_VALID` | Cryptographic signature and content binding hashes verified. | Supporting (`prov_val = 0.00`) |
| `SIGNATURE_INVALID` | Manifest signature is invalid or payload was tampered. | Anomaly / High Risk (`prov_val = 0.80`) |
| `CONTENT_BINDING_INVALID` | Asset content hash does not match C2PA assertion binding. | Anomaly / High Risk (`prov_val = 0.80`) |
| `VALIDATION_UNAVAILABLE` | Local C2PA engine offline or uninstalled. | Excluded from denominator |

---

## 4. Relationship with SHA-256 Evidence Integrity

- **SHA-256 Hash Digest**: Guarantees chain of custody within EVIDENCE-X storage (`storage/evidence_x.db`).
- **C2PA Signature**: Guarantees history and origin prior to evidence ingestion.

| SHA-256 Status | C2PA Status | Forensic Summary |
| :--- | :--- | :--- |
| `VERIFIED` | `SIGNATURE_VALID` | Evidence intact in custody AND original C2PA provenance cryptographically verified. |
| `COMPROMISED` | `SIGNATURE_VALID` | Original C2PA manifest was valid, BUT evidence file was tampered after ingestion. |
| `VERIFIED` | `SIGNATURE_INVALID` | Evidence file intact in custody, BUT original C2PA manifest signature was tampered prior to ingestion. |
