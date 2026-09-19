import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional

from app.utils.magic_bytes import detect_file_type_magic

logger = logging.getLogger(__name__)

# Try importing official c2pa Python SDK
C2PA_SDK_AVAILABLE = False
try:
    import c2pa
    C2PA_SDK_AVAILABLE = True
except ImportError:
    C2PA_SDK_AVAILABLE = False

class C2PaService:
    """
    Official C2PA / Content Credentials Provenance Service.
    Uses official c2pa-python Rust bindings for local cryptographic manifest validation,
    signature verification, claim extraction, assertion inspection, and content binding.
    """
    def __init__(self):
        self.sdk_available = C2PA_SDK_AVAILABLE

    def verify_c2pa(self, file_path: Path) -> Dict[str, Any]:
        file_p = Path(file_path)
        if not file_p.exists():
            return self._build_result(
                status="VALIDATION_ERROR",
                manifest_present=False,
                validation_errors=[f"File not found: {file_path}"]
            )

        # 1. Magic bytes & MIME type detection
        cat, ext, mime_type = detect_file_type_magic(file_p)

        # 2. First-pass header check for JUMBF / c2pa box
        raw_header = b""
        try:
            with open(file_p, "rb") as f:
                raw_header = f.read(16384)
        except Exception as e:
            logger.error(f"Failed to read file header: {e}")

        has_header_box = (b"c2pa" in raw_header) or (b"jumb" in raw_header)

        if not self.sdk_available:
            status = "MANIFEST_FOUND_SIGNATURE_UNVERIFIED" if has_header_box else "NO_C2PA_MANIFEST"
            return self._build_result(
                status="VALIDATION_UNAVAILABLE" if not has_header_box else status,
                manifest_present=has_header_box,
                warnings=["c2pa-python SDK unavailable. Cryptographic validation unperformed."]
            )

        # 3. Use official c2pa-python SDK for Cryptographic Validation
        try:
            reader = c2pa.Reader(mime_type, str(file_p))
            manifest_json_str = reader.json()
            manifest_data = json.loads(manifest_json_str) if manifest_json_str else {}
            
            active_manifest = manifest_data.get("active_manifest") or {}
            validation_status = manifest_data.get("validation_status") or []

            if not active_manifest and not has_header_box:
                return self._build_result(
                    status="NO_C2PA_MANIFEST",
                    manifest_present=False
                )

            # Extract Signer & Certificate Info
            signature_info = active_manifest.get("signature_info") or {}
            issuer = signature_info.get("issuer")
            signer = signature_info.get("signer") or signature_info.get("common_name")
            claim_generator = active_manifest.get("claim_generator")

            # Parse Validation Errors & Signature Status
            sig_valid = True
            binding_valid = True
            trust_valid = True
            errors = []

            for err in validation_status:
                err_code = str(err.get("code", "")).lower()
                explanation = err.get("explanation", str(err))
                errors.append(explanation)

                if "signature" in err_code or "hash" in err_code:
                    sig_valid = False
                if "binding" in err_code or "match" in err_code:
                    binding_valid = False
                if "trust" in err_code or "untrusted" in err_code:
                    trust_valid = False

            # Determine Explicit C2PA Status
            if errors and not sig_valid:
                status = "SIGNATURE_INVALID"
            elif errors and not binding_valid:
                status = "CONTENT_BINDING_INVALID"
            elif sig_valid and binding_valid:
                status = "SIGNATURE_VALID"
            elif has_header_box:
                status = "MANIFEST_FOUND_SIGNATURE_UNVERIFIED"
            else:
                status = "NO_C2PA_MANIFEST"

            # Parse Assertions & AI Generation Indicators
            assertions = []
            ai_indicators = []
            for ass in active_manifest.get("assertions", []):
                label = ass.get("label", "")
                data = ass.get("data", {})
                assertions.append({"label": label, "data": data})

                label_lower = label.lower()
                if "ai" in label_lower or "generative" in label_lower or "c2pa.actions" in label_lower:
                    ai_indicators.append(f"Assertion '{label}' indicates automated creation/editing.")

            ingredients = active_manifest.get("ingredients", [])

            return self._build_result(
                status=status,
                manifest_present=True,
                signature_valid=sig_valid,
                trust_valid=trust_valid,
                content_binding_valid=binding_valid,
                issuer=issuer,
                signer=signer,
                claim_generator=claim_generator,
                created=active_manifest.get("time"),
                assertions=assertions,
                ingredients=ingredients,
                validation_errors=errors,
                warnings=ai_indicators,
                raw_manifest=manifest_data
            )

        except Exception as e:
            err_msg = str(e)
            if "Could not parse" in err_msg or "ManifestNotFound" in err_msg or "No manifest found" in err_msg or "c2pa" in err_msg:
                if has_header_box:
                    return self._build_result(
                        status="MANIFEST_FOUND_SIGNATURE_UNVERIFIED",
                        manifest_present=True,
                        warnings=["C2PA header detected, but full manifest object could not be extracted."]
                    )
                return self._build_result(
                    status="NO_C2PA_MANIFEST",
                    manifest_present=False
                )
            
            return self._build_result(
                status="VALIDATION_ERROR",
                manifest_present=has_header_box,
                validation_errors=[f"C2PA SDK validation error: {err_msg}"]
            )

    def _build_result(
        self,
        status: str,
        manifest_present: bool,
        signature_valid: Optional[bool] = None,
        trust_valid: Optional[bool] = None,
        content_binding_valid: Optional[bool] = None,
        issuer: Optional[str] = None,
        signer: Optional[str] = None,
        claim_generator: Optional[str] = None,
        created: Optional[str] = None,
        modified: Optional[str] = None,
        assertions: Optional[List[Dict[str, Any]]] = None,
        ingredients: Optional[List[Dict[str, Any]]] = None,
        validation_errors: Optional[List[str]] = None,
        warnings: Optional[List[str]] = None,
        raw_manifest: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        return {
            "status": status,
            "manifest_present": manifest_present,
            "signature_valid": signature_valid,
            "trust_valid": trust_valid,
            "content_binding_valid": content_binding_valid,
            "issuer": issuer,
            "signer": signer,
            "claim_generator": claim_generator,
            "created": created,
            "modified": modified,
            "assertions": assertions or [],
            "ingredients": ingredients or [],
            "validation_errors": validation_errors or [],
            "warnings": warnings or [],
            "raw_manifest": raw_manifest
        }

c2pa_service = C2PaService()
