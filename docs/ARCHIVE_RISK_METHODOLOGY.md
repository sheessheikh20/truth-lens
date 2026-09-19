# EVIDENCE-X | Archive Security vs. Content Manipulation Risk Methodology

**Document Title**: Archive Payload Security & Structural Risk Classification  
**Target Platform**: EVIDENCE-X Multi-Modal Forensic Verification Platform  
**Date**: August 19, 2026  

---

## 1. Executive Summary

Archive containers (`ZIP`, `TAR`, `GZ`) serve as multi-file packaging wrappers rather than single-media evidence. EVIDENCE-X separates **Security Risk Findings** (e.g., Executable Payloads and Zip-Slip Path Traversal) from **Structural Findings** (e.g., Compression Anomalies and Encryption Notices).

---

## 2. Risk Finding Taxonomy

| Finding Type | Classification Tag | Severity | Risk Score Contribution | Forensic Meaning |
| :--- | :--- | :--- | :--- | :--- |
| **Zip-Slip Path Traversal** | `ZIP_SLIP_TRAVERSAL_ATTEMPT` | `CRITICAL` | `+0.85` | Unsafe relative path entry (`../../etc/passwd`) targeting host filesystem. Blocked immediately. |
| **Executable Binary Payload** | `EXECUTABLE_PAYLOAD_DETECTED` | `HIGH` | `+0.85` | Contains embedded `.exe`, `.dll`, `.bat`, or `.vbs` binary payload files. Code execution blocked. |
| **Encrypted Archive** | `ENCRYPTED_ARCHIVE_NOTICE` | `MEDIUM` | `+0.35` | Password-protected archive preventing internal payload hash verification. |
| **Benign Archive** | `CLEAN_CONTAINER` | `LOW` | `+0.10` | Standard compressed ZIP/TAR container with no security threat entries. |

---

## 3. Disambiguation Strategy

- **Benign Archive**: Assigned `ai_score = None` and `forensic_score = 0.10` $\rightarrow$ Evaluates as **`7 / 100` (`LOW RISK`)**.
- **Malicious Security Payload**: Assigned `forensic_score = 0.85` $\rightarrow$ Evaluates as **`60 / 100` (`REVIEW REQUIRED` / `HIGH RISK`)**.
