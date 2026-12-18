# v0.3 — AI second-opinion foundation

This branch adds a **provider-independent safety boundary**, not a working AI
integration. No API key, model dependency, extra cost, or network transmission
has been added.

- `ai_review.py` validates a small bounded structured response.
- An AI suggestion may **increase** a rule-based risk verdict, but may never
  reduce it.
- Malformed or missing AI output falls back to the rules.
- AI-supplied next steps are not displayed by default; only vetted rule-based
  safety steps should be shown until the action-generation policy is reviewed.
- `tests/test_ai_review.py` covers escalation, downgrade prevention, invalid
  responses, and fallback behavior.

## Before enabling model calls

1. Choose provider/model and decide the privacy policy and retention approach.
2. Minimize input data, consider redacting PII before any third-party API call.
3. Keep API keys in Streamlit secrets or a server-side secret store, never GitHub.
4. Add timeouts, error handling, usage limits, and cost caps.
5. Test prompt injection, hallucinated contact details, unsupported assertions,
   false reassurance, and high-risk adversarial message cases.
6. Add an explicit UI notice that user text will be processed by the provider,
   and do not send uploaded screenshots/messages unless the design allows it.
7. Validate with a **held-out dataset** not used to tune rules.

Run `python -m pytest -q` and `python evaluate.py` before merge. This branch
should remain reviewable; do not deploy model calls without clear user approval.
