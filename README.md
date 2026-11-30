# AI Governance Playbook

> Practical, copy-paste-ready templates and a small CLI to take a generative-AI use case from idea to production **safely** — with Chile's Ley 21.719, NIST AI RMF, ISO/IEC 42001 and the EU AI Act in mind.

🇪🇸 Resumen en español: [README.es.md](README.es.md)

![CI](https://github.com/crisvd/ai-governance-playbook/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-blue)

## Why this exists

Most small and mid-sized companies in Latin America want to use generative AI but have no practical governance material: no checklist before go-live, no impact assessment template, no way to compare AI vendors, no acceptable-use policy. Existing frameworks (NIST, ISO 42001) are excellent but abstract. This repo translates them into **documents and controls a team can use this week**.

It is written from the perspective of an engineer who has to ship, not a lawyer: every legal/risk requirement is mapped to a **concrete technical control**.

## What's inside

| # | Artifact | Use it when… |
|---|----------|--------------|
| 1 | [Production Readiness Checklist](docs/01-production-readiness-checklist.md) | A flow/agent/chatbot is about to go live |
| 2 | [Data Protection Impact Assessment (DPIA) template — Ley 21.719](docs/02-dpia-template-ley-21719.md) | The use case touches personal data |
| 3 | [AI Vendor Comparison Matrix](docs/03-vendor-comparison-matrix.md) + [CSV](docs/vendor-matrix.csv) | Choosing or auditing an LLM/API provider |
| 4 | [Acceptable Use Policy for Generative AI](docs/04-acceptable-use-policy.md) | Rolling AI tools out to employees |
| 5 | [Risk Classification Guide](docs/05-risk-classification-guide.md) | Deciding how much control a use case needs |
| 6 | [Frameworks Crosswalk](docs/06-frameworks-crosswalk.md) | Mapping one control to NIST / ISO 42001 / EU AI Act / Ley 21.719 |
| 7 | [`risk-triage` CLI](tools/risk_triage/) | Getting a first-pass risk tier + required controls from a YAML/JSON intake |

Also: [Configuration & adaptation guide](docs/CONFIGURATION.md) (what to replace in each template, CLI fields, how to change the rules) and [What companies ask](docs/enterprise-qa.md).

## Quick start: triage a use case in 30 seconds

No dependencies beyond Python 3.10+.

```bash
python -m tools.risk_triage examples/cv-screening.json
```

```text
Use case : Automatic CV screening
Risk tier: HIGH
Why:
  - Employment / worker management is a high-risk domain (EU AI Act Annex III)
  - Processes personal data with decisions affecting individuals
Required controls:
  - Human review of every adverse decision (HITL)
  - DPIA completed (docs/02-dpia-template-ley-21719.md)
  - Bias testing across protected attributes
  ...
```

Add `--format md` to get a Markdown report you can paste into a ticket or PRD.

## How the pieces fit together

```text
Idea ──► risk-triage CLI ──► tier (minimal / limited / high / prohibited)
                                   │
              ┌────────────────────┼─────────────────────┐
              ▼                    ▼                     ▼
        DPIA (if personal    Vendor matrix        Readiness checklist
        data, Ley 21.719)    (data retention,     (security, evals,
                             residency, certs)     HITL, logging)
                                   │
                                   ▼
                        Acceptable Use Policy
                        (what employees may do)
```

## Important disclaimers

- This is **educational and operational guidance, not legal advice.** Have counsel review anything you adopt formally.
- Ley 21.719 is scheduled to take effect on **1 December 2026**; a postponement proposal has been reported. **Verify the current status** in [LeyChile (BCN)](https://www.bcn.cl/leychile/navegar?idNorma=1209272) before relying on any date.
- Vendor facts (retention, residency, certifications) change often. The matrix is a **template**: fill it from the vendor's current contract/DPA, and date every entry.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections to legal or technical statements are especially welcome — open an issue with a source link.

## License

MIT — see [LICENSE](LICENSE).
