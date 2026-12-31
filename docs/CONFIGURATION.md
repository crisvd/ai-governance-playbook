# Configuration & Adaptation Guide

This repo is mostly **templates**, so "configuration" means: what to replace when you adopt a document, and what you can tune in the `risk-triage` CLI.

## 1. Placeholders to replace when adopting each template

| Document | What to replace / decide | Who should own it |
|----------|--------------------------|-------------------|
| [Acceptable Use Policy](04-acceptable-use-policy.md) | `[Company]`, owner, review cycle, the **Approved AI Tools list** link, the data-class table (which tools are cleared for which data), reporting mailbox `[ai-governance@company]`, the 24-hour report window | Head of IT/Security + HR + Legal |
| [Production Readiness Checklist](01-production-readiness-checklist.md) | Eval thresholds, ≥ 25-case minimum, who signs (roles in section I), evidence links | Product + Security |
| [DPIA template](02-dpia-template-ley-21719.md) | Controller/processor names, legal basis, data inventory, risk scores and risk scale cut-offs, article references (intentionally omitted: have counsel add them) | Privacy/DPO + Legal |
| [Vendor matrix](03-vendor-comparison-matrix.md) + [CSV](vendor-matrix.csv) | Gate requirements G1-G5, criteria **weights**, the vendors compared, evidence URL and date for every cell | Procurement + Security |
| [Risk guide](05-risk-classification-guide.md) | The tier definitions and examples (add your sector's cases) | Governance lead |
| [Crosswalk](06-frameworks-crosswalk.md) | Add rows for frameworks you must follow (e.g., ISO 27001, sector rules) | Compliance |

**Rule:** date every vendor fact and re-verify at least every 6 months; vendor terms change.

## 2. The `risk-triage` CLI

```bash
python -m tools.risk_triage intake.json [--format text|md|json]
```

Exit codes: `0` ok · `1` tier is *prohibited* · `2` bad input (usable as a CI gate).

### Intake fields (all optional; missing = false)

| Field | Type | Meaning | Effect |
|-------|------|---------|--------|
| `name` | string | Use case name | Output only |
| `domains` | list | Any of `employment, education, credit_insurance, essential_services, health, law_enforcement, migration, justice, biometric_identification, safety_component` | Any match ⇒ **high** |
| `social_scoring`, `emotion_inference_work_school`, `untargeted_face_scraping`, `manipulative_techniques` | bool | Prohibited practices | Any ⇒ **prohibited** (only the `legal` control is returned) |
| `personal_data`, `sensitive_data`, `minors`, `confidential_data` | bool | Data handled | Any of them ⇒ at least **limited**; sensitive data and data of minors count as personal data |
| `affects_individual_decisions` | bool | Output influences decisions about people | With sensitive data, or with personal data ⇒ **high** |
| `public_facing`, `talks_to_people`, `generates_public_content` | bool | Exposure | ⇒ at least **limited**; adds the disclosure control |
| `external_api` | bool | Data goes to a third-party AI service | With personal data adds *masking* and *vendor gates*; with confidential data, *vendor gates* |
| `acts_without_human_approval`, `irreversible_actions`, `large_scale`, `opaque_output` | bool | Risk modifiers | Listed in the output; autonomy + irreversible on a *limited* case ⇒ **high** |

### Tiers → required controls

| Tier | Controls always returned |
|------|--------------------------|
| minimal | acceptable-use policy |
| limited | + grounding/citations, injection tests, logging, evals |
| high | + human review, DPIA, bias testing, vendor gates, formal sign-off |
| prohibited | only "escalate to legal" |

Personal data + external API adds masking and vendor gates; confidential data + external API adds vendor gates; any personal data adds an authorisation control; autonomy adds an approval control.

## 3. Changing the rules

All rules are plain Python in `tools/risk_triage/engine.py`:

| What | Where |
|------|-------|
| High-risk domains / prohibited practices | `HIGH_RISK_DOMAINS`, `PROHIBITED_PRACTICES` |
| Control texts and which tier needs which control | `CONTROLS`, `_controls_for` |
| Escalation rules (e.g., autonomy + irreversible) | `assess()` |

After any change run `python -m unittest discover -s tests -t .` (the examples in `examples/*.json` encode the expected tiers) and `python tools/check_links.py` (CI also runs both).

## 4. Demo / example values

`examples/*.json` are fictional intakes (CV screening → high; internal HR Q&A → limited; invoice extraction → high; public-blog summary → minimal; webcam mood detection → prohibited). The vendor CSV contains one `EXAMPLE-VendorA` row to show the format; it is **not** data about a real vendor.

## 5. Legal-status caveat

Ley 21.719 was due to take effect on 1 December 2026; **Ley 21.855 (published 23 November 2026) postponed it to 15 October 2027**, according to secondary sources checked on 25 December 2026. **Confirm it in the official text** on LeyChile before relying on any date.
