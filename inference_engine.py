from collections import defaultdict
from typing import Dict, List

from expert_system.knowledge_base import RULES
from expert_system.models import DiagnosisResult, Rule


class InferenceEngine:
    """
    Forward-chaining expert system.

    How inference works:
    1. User symptoms are treated as known facts with severity values.
    2. Each rule checks whether its required symptoms are present.
    3. A match score is calculated from symptom severity and rule confidence.
    4. Rules that fire are grouped by diagnosis.
    5. Conflict resolution ranks diagnoses by confidence, priority, and number of fired rules.
    """

    def __init__(self, rules: List[Rule] = None):
        self.rules = rules if rules is not None else RULES
        self.fired_rules: List[Rule] = []

    def diagnose(self, facts: Dict[str, int]) -> List[DiagnosisResult]:
        self.fired_rules.clear()
        grouped = defaultdict(list)

        for rule in self.rules:
            match_value = self._match_rule(rule, facts)
            if match_value > 0:
                adjusted_confidence = min(0.99, rule.confidence * match_value)
                fired_rule = Rule(
                    rule_id=rule.rule_id,
                    category=rule.category,
                    diagnosis=rule.diagnosis,
                    conditions=rule.conditions,
                    confidence=adjusted_confidence,
                    explanation=rule.explanation,
                    recommendation=rule.recommendation,
                    priority=rule.priority,
                )
                self.fired_rules.append(fired_rule)
                grouped[rule.diagnosis].append(fired_rule)

        results = []
        for diagnosis, rules in grouped.items():
            category = rules[0].category
            confidence = self._combine_certainty_factors([r.confidence for r in rules])
            explanations = [f"{r.rule_id}: {r.explanation}" for r in rules]
            recommendations = sorted(set(r.recommendation for r in rules))
            results.append(
                DiagnosisResult(
                    diagnosis=diagnosis,
                    category=category,
                    confidence=confidence,
                    matched_rules=rules,
                    explanation=explanations,
                    recommendation=recommendations,
                )
            )

        # Conflict resolution:
        # 1. highest confidence
        # 2. highest safety priority
        # 3. most matched rules
        results.sort(
            key=lambda result: (
                result.confidence,
                max(rule.priority for rule in result.matched_rules),
                len(result.matched_rules),
            ),
            reverse=True,
        )
        return results

    def _match_rule(self, rule: Rule, facts: Dict[str, int]) -> float:
        if not rule.conditions:
            return 0.0

        total = 0.0
        matched = 0

        for symptom, required_level in rule.conditions.items():
            actual_level = facts.get(symptom, 0)
            if actual_level >= required_level:
                matched += 1
                total += min(actual_level / 3, 1.0)
            else:
                return 0.0

        if matched == len(rule.conditions):
            return max(0.50, total / len(rule.conditions))

        return 0.0

    @staticmethod
    def _combine_certainty_factors(confidences: List[float]) -> float:
        """
        Certainty factor combination:
        CFcombined = CF1 + CF2 * (1 - CF1)
        """
        combined = 0.0
        for cf in sorted(confidences, reverse=True):
            combined = combined + cf * (1 - combined)
        return round(combined * 100, 2)
