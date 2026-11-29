# risk-triage

Deterministic, dependency-free first-pass classifier. Input: a JSON intake. Output: risk tier, reasons, risk modifiers and required controls.

```bash
python -m tools.risk_triage examples/internal-hr-qa.json --format md
```

Exit codes: `0` ok · `1` tier is *prohibited* · `2` bad input (handy in CI gates).

## Intake fields (all optional booleans unless noted)

| Field | Meaning |
|-------|---------|
| `name` (string) | Use case name |
| `domains` (list) | Any of: `employment, education, credit_insurance, essential_services, health, law_enforcement, migration, justice, biometric_identification, safety_component` |
| `personal_data`, `sensitive_data`, `minors`, `confidential_data` | Data handled |
| `affects_individual_decisions` | Output influences a decision about a person |
| `public_facing`, `talks_to_people`, `generates_public_content` | Exposure |
| `external_api` | Data leaves to a third-party model API |
| `acts_without_human_approval`, `irreversible_actions`, `large_scale`, `opaque_output` | Modifiers |
| `social_scoring`, `emotion_inference_work_school`, `untargeted_face_scraping`, `manipulative_techniques` | Prohibited practices |

Why rules and not an LLM? Governance tooling should be **reproducible and auditable**: the same input always yields the same answer, and every rule is readable and tested. See `tests/`.
