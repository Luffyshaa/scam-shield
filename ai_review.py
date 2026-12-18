"""Provider-independent safety boundary for a future optional AI second opinion.

This module does NOT call a model or transmit user data. It validates a future
provider's structured output and combines it conservatively with rule results.
"""

from dataclasses import dataclass
from typing import Any, Mapping

from scam_detector import VERDICT_CAREFUL, VERDICT_CLEAR, VERDICT_SCAM

VERDICT_ORDER = {VERDICT_CLEAR: 0, VERDICT_CAREFUL: 1, VERDICT_SCAM: 2}
_ALLOWED_FLAGS = 8
_MAX_TEXT = 500


@dataclass(frozen=True)
class AIReview:
    verdict: str
    explanation: str
    red_flags: tuple[str, ...]
    recommended_actions: tuple[str, ...]


def _read_strings(data: Any, *, max_items: int) -> tuple[str, ...]:
    if not isinstance(data, list) or len(data) > max_items:
        raise ValueError("Expected a bounded list of strings.")
    if not all(isinstance(value, str) and 0 < len(value.strip()) <= _MAX_TEXT for value in data):
        raise ValueError("List items must be nonempty, short strings.")
    return tuple(value.strip() for value in data)


def parse_ai_review(payload: Mapping[str, Any]) -> AIReview:
    """Strictly validate proposed AI output before it affects the user interface."""
    if not isinstance(payload, Mapping):
        raise ValueError("AI output must be an object.")
    if set(payload) != {"verdict", "explanation", "red_flags", "recommended_actions"}:
        raise ValueError("AI output has missing or unexpected fields.")
    verdict = payload["verdict"]
    if not isinstance(verdict, str) or verdict not in VERDICT_ORDER:
        raise ValueError("Unrecognized AI risk verdict.")
    explanation = payload["explanation"]
    if not isinstance(explanation, str) or not 0 < len(explanation.strip()) <= _MAX_TEXT:
        raise ValueError("AI explanation is missing or too long.")
    return AIReview(
        verdict=verdict,
        explanation=explanation.strip(),
        red_flags=_read_strings(payload["red_flags"], max_items=_ALLOWED_FLAGS),
        recommended_actions=_read_strings(payload["recommended_actions"], max_items=_ALLOWED_FLAGS),
    )


def combine_verdicts(rule_verdict: str, ai_verdict: str) -> str:
    """A second opinion may raise risk but must never lower rule-based risk."""
    if rule_verdict not in VERDICT_ORDER or ai_verdict not in VERDICT_ORDER:
        raise ValueError("Unknown risk verdict.")
    return max((rule_verdict, ai_verdict), key=VERDICT_ORDER.__getitem__)


def safe_second_opinion(rule_result: Mapping[str, Any], raw_ai_response: Any) -> dict:
    """Return an independently explained verdict without trusting AI blindly.

    Unexpected AI output is not displayed and falls back to the existing rules.
    This function intentionally does not mix AI-generated actions into the
    established safety guidance until a human review process is designed.
    """
    base_verdict = rule_result["verdict"]
    if base_verdict not in VERDICT_ORDER:
        raise ValueError("Invalid rule-based result.")
    result = {
        "verdict": base_verdict,
        "source": "rules_only",
        "ai_explanation": None,
        "ai_red_flags": [],
    }
    try:
        review = parse_ai_review(raw_ai_response)
    except (ValueError, TypeError):
        return result

    result["verdict"] = combine_verdicts(base_verdict, review.verdict)
    result["source"] = "rules_and_ai"
    result["ai_explanation"] = review.explanation
    result["ai_red_flags"] = list(review.red_flags)
    return result
