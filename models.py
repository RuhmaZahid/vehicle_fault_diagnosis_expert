from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Rule:
    rule_id: str
    category: str
    diagnosis: str
    conditions: Dict[str, int]
    confidence: float
    explanation: str
    recommendation: str
    priority: int = 1


@dataclass
class DiagnosisResult:
    diagnosis: str
    category: str
    confidence: float
    matched_rules: List[Rule]
    explanation: List[str]
    recommendation: List[str]
