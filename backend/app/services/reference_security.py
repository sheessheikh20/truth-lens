import urllib.request
import urllib.parse
import socket
import ipaddress
import hashlib
from pathlib import Path
from typing import Tuple
from app.config.settings import STORAGE_DIR
from app.utils.magic_bytes import detect_file_type_magic

REF_DIR = STORAGE_DIR / "references"
REF_DIR.mkdir(parents=True, exist_ok=True)

BLOCKED_IP_NETWORKS = [
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("169.254.0.0/16"),
    ipaddress.ip_network("0.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
    ipaddress.ip_network("fe80::/10")
]

class SecurityException(Exception):
    pass

def validate_external_url(url: str) -> str:
    """Validates external URL to prevent SSRF, private network probing, and malicious schemes."""
    if not url or not isinstance(url, str):
        raise SecurityException("Invalid URL string.")

    parsed = urllib.parse.urlparse(url.strip())
    if parsed.scheme.lower() not in ("http", "https"):
        raise SecurityException(f"Forbidden scheme '{parsed.scheme}'. Only http/https allowed.")

    hostname = parsed.hostname
    if not hostname:
        raise SecurityException("URL must contain a valid domain hostname.")

    if hostname.lower() in ("localhost", "loopback", "127.0.0.1", "0.0.0.0"):
        raise SecurityException(f"SSRF Alert: Blocked access to loopback host '{hostname}'.")

    try:
        ip_list = socket.getaddrinfo(hostname, None)
        for family, socktype, proto, canonname, sockaddr in ip_list:
            ip_str = sockaddr[0]
            ip_obj = ipaddress.ip_address(ip_str)
            for net in BLOCKED_IP_NETWORKS:
                if ip_obj in net:
                    raise SecurityException(f"SSRF Alert: Blocked access to private/internal IP address '{ip_str}' for host '{hostname}'.")
    except socket.gaierror:
        raise SecurityException(f"DNS Resolution Failed: Hostname '{hostname}' could not be resolved.")

    return url.strip()

def download_reference_file(url: str, max_size_mb: int = 50, timeout_sec: int = 15) -> Tuple[Path, str, int, str]:
    """Safely downloads reference media file with size enforcement, timeout, and MagicBytes validation."""
    validated_url = validate_external_url(url)
    max_bytes = max_size_mb * 1024 * 1024

    headers = {'User-Agent': 'EVIDENCE-X-Forensic-Reference-Collector/1.0'}
    req = urllib.request.Request(validated_url, headers=headers)

    url_hash = hashlib.sha256(validated_url.encode('utf-8')).hexdigest()[:12]
    temp_filename = f"ref_download_{url_hash}.bin"
    target_path = REF_DIR / temp_filename

    total_bytes = 0
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        with open(target_path, 'wb') as out_f:
            while True:
                chunk = resp.read(8192)
                if not chunk:
                    break
                total_bytes += len(chunk)
                if total_bytes > max_bytes:
                    target_path.unlink(missing_ok=True)
                    raise SecurityException(f"File size exceeds maximum allowed limit of {max_size_mb} MB.")
                out_f.write(chunk)

    if total_bytes == 0:
        target_path.unlink(missing_ok=True)
        raise SecurityException("Downloaded reference file is empty (0 bytes).")

    # MagicBytes detection & SHA-256 computation
    cat, ext, magic_mime = detect_file_type_magic(target_path)
    
    sha256_h = hashlib.sha256()
    with open(target_path, 'rb') as f:
        while c := f.read(8192):
            sha256_h.update(c)
    file_sha256 = sha256_h.hexdigest()

    final_filename = f"ref_{file_sha256[:12]}{ext}"
    final_path = REF_DIR / final_filename
    target_path.rename(final_path)

    return final_path, magic_mime, total_bytes, file_sha256
