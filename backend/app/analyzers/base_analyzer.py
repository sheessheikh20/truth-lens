from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any

class BaseEvidenceAnalyzer(ABC):
    @abstractmethod
    def analyze(self, file_path: Path, evidence_id: str) -> Dict[str, Any]:
        """Perform forensic analysis on target evidence file."""
        pass
