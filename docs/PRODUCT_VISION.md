# Scam Shield — product vision and release requirements

Status: product requirements / proposed features. NOT a claim that the features are implemented or compliant.
Audience: especially older adults in the United States, including first-time smartphone users.

## Mission

Help older adults **Check → Understand → Report → Learn → Feel safer next time** when they encounter suspicious texts, emails, calls, social messages, pop-ups, or screenshots. Optimize for autonomy and calm, not alarm.

## UX acceptance criteria

- Home page exposes three plain-language actions with large high-contrast buttons: **Check a message**, **Report a scam**, **Learn to spot scams**.
- Accessible text sizing, keyboard navigation, focus indicators, screen reader labels, high contrast, minimal forms, plain English; aim for WCAG 2.2 AA, test on mobile and with older-adult participants.
- The user can paste text or upload an image; review and correct extracted OCR text before analysis.
- Risk result explicitly says **Likely scam**, **Be careful**, or **No obvious warning signs**; no definitive “safe” badge. Show 2–4 most relevant reasons and action steps.
- Persistent **I already paid or shared information** recovery action, independent of detection results.
- Never require registration to check a message or reach the reporting page.
- Reporting forms should not automatically transmit user content to any agency, and users must understand the destination and choose what to share.

## Report a scam — US official channels

- Provide a simple choice and short explanation:
  - FBI Internet Crime Complaint Center (IC3), for cyber-enabled crime and scams: https://www.ic3.gov/ ; complaint intake https://complaint.ic3.gov/
  - FTC ReportFraud for scams and consumer fraud: https://reportfraud.ftc.gov/
- Open verified official website in a new tab and make clear that the person submits **directly to the agency**, not to Scam Shield.
- Offer an on-device copyable incident summary (with sensitive data reviewed/redacted) to make reporting easier; DO NOT claim successful submission, FBI partnership, or API integration.
- If funds were sent, advise immediate contact with bank/payment provider via independently obtained details; reporting does not guarantee recovery.
- Never auto-submit a report or send sensitive screenshots to the government without explicit agency-authorized integration, permission, and review.
- Reverify government destinations before release and periodically afterward.

## Email learning / awareness feature

- Explicit opt-in, confirmed address (double opt-in preferred), easy unsubscribe and preferences. Never enroll users by default.
- Default educational digest: weekly, adjustable to monthly or off. Avoid frightening language or repetitive alerts.
- Each email includes one *clearly labeled fictional* example of an emerging scam tactic, a few clues, and a short protective action, with official sources when available.
- Never include active scam URLs as clickable links, suspicious attachment samples, or names/data from actual users.
- Keep educational signup separate from any scam-report content; store only essential subscription data.
- Build unsubscribe, suppression list, retention and deletion path, abuse controls, sender authentication (SPF/DKIM/DMARC), and appropriate CAN-SPAM compliance review. Verify whether other email/consumer laws apply.

## Trust, learning, and impact

- Explain which scam patterns the app checks and that no detector is perfect.
- Publish accessible demos with explicitly **fictional** scenarios until consented, verifiable success stories exist.
- Testimonials and statistics (“stopped X scams”, “saved $Y”) only with documented evidence, user permission, de-identification, anti-selection-bias review, and careful descriptions. Never invent avoided-loss figures.
- Optional feedback after result: “Was this helpful?”; never ask for sensitive scam details.
- Optional success story submissions only with informed consent and moderation; exclude or redact personal/health information and allow removal requests.

## Privacy and HIPAA/legal boundaries

- HIPAA applies to covered entities and business associates in regulated contexts; an independent consumer scam-checking product is **not automatically HIPAA-covered**.
- Do not advertise “HIPAA compliant”, “HIPAA certified”, “government-approved”, or similar until the actual business model, data flows, contracts, controls, and independent legal review support the claim.
- Apply privacy-by-design regardless: data minimization, TLS in transit, encryption at rest if stored, least privilege, secure secrets, deletion/retention policy, audit access, incident response, security review, dependency scanning.
- Default to no application-level storage of pasted messages or uploaded screenshots. Do not forward user screenshots, bank details, SSNs, medical records, or health-related scam content to third-party AI/email providers without a separate explicit privacy design and appropriate authorization.
- Conduct a data-flow assessment and review HIPAA applicability if the app contracts with healthcare organizations or handles protected health information for covered entities.
- Consult legal/security specialists before launching data-collection or regulated workflows. Evaluate FTC consumer-protection and applicable state privacy/breach laws even when HIPAA does not apply.
- Publish accurate plain-English privacy notice, terms, report disclaimers, and contact/help channel.

## Suggested milestone order

1. **v0.3 UX + reporting:** add 3-action navigation, official outbound reporting links, shareable/redactable incident summary, clear action guidance, accessibility checks.
2. **v0.4 education:** opted-in email digest, preference management, unsubscribe and delivery security; source-driven, human-reviewed content.
3. **v0.5 trust:** verifiable case studies or marked fictional demos, user feedback metrics, separate held-out validation sample, privacy/security audit.
4. **v0.6 model assistance:** optional AI analysis gated behind transparent provider/privacy design; cannot downgrade deterministic high-risk results.
5. **Mobile launch:** native mobile UX, Android Play Store prep, usability testing with older adults, privacy review.

## Decision log

The founder requested an extremely easy senior-facing interface, direct ability to continue reporting to US cybercrime authorities, regular learning emails, strong privacy, and evidence of scam prevention. These are requirements, not yet shipped features.

Official references checked 2026-12-18:
- https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
- https://www.ic3.gov/Home/DirectComplaint
- https://complaint.ic3.gov/
- https://www.ftc.gov/media/how-report-fraud-reportfraudftcgov
- https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
