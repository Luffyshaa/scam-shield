import pytest

from ai_review import combine_verdicts, parse_ai_review, safe_second_opinion
from scam_detector import VERDICT_CAREFUL, VERDICT_CLEAR, VERDICT_SCAM


def sample_review(verdict=VERDICT_CAREFUL):
    return {
        "verdict": verdict,
        "explanation": "The caller requests unusual action.",
        "red_flags": ["Unexpected request"],
        "recommended_actions": ["Verify via a trusted number"],
    }


@pytest.mark.parametrize(
    "rule, ai, expected",
    [
        (VERDICT_SCAM, VERDICT_CLEAR, VERDICT_SCAM),
        (VERDICT_CAREFUL, VERDICT_CLEAR, VERDICT_CAREFUL),
        (VERDICT_CLEAR, VERDICT_CAREFUL, VERDICT_CAREFUL),
        (VERDICT_CLEAR, VERDICT_SCAM, VERDICT_SCAM),
        (VERDICT_SCAM, VERDICT_SCAM, VERDICT_SCAM),
    ],
)
def test_ai_cannot_downgrade_rule_risk(rule, ai, expected):
    assert combine_verdicts(rule, ai) == expected


def test_structured_response_parsed():
    review = parse_ai_review(sample_review())
    assert review.verdict == VERDICT_CAREFUL
    assert review.red_flags == ("Unexpected request",)


@pytest.mark.parametrize(
    "payload",
    [
        "not a mapping",
        {},
        {"verdict": "SAFE", "explanation": "okay", "red_flags": [], "recommended_actions": []},
        {"verdict": VERDICT_CLEAR, "explanation": "okay", "red_flags": [], "recommended_actions": [], "extra": 1},
        {"verdict": VERDICT_CLEAR, "explanation": "", "red_flags": [], "recommended_actions": []},
        {"verdict": VERDICT_CLEAR, "explanation": "okay", "red_flags": ["x" * 501], "recommended_actions": []},
    ],
)
def test_invalid_ai_output_rejected(payload):
    with pytest.raises(ValueError):
        parse_ai_review(payload)


def test_invalid_ai_output_falls_back_without_reassurance():
    result = safe_second_opinion({"verdict": VERDICT_SCAM}, {"verdict": VERDICT_CLEAR})
    assert result["verdict"] == VERDICT_SCAM
    assert result["source"] == "rules_only"


def test_ai_escalates_weak_signal():
    result = safe_second_opinion({"verdict": VERDICT_CLEAR}, sample_review(VERDICT_SCAM))
    assert result["verdict"] == VERDICT_SCAM
    assert result["source"] == "rules_and_ai"
    assert result["ai_red_flags"] == ["Unexpected request"]
