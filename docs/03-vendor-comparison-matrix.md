# 03 — AI Vendor Comparison Matrix

**This is a template, not a ranking.** Vendor terms change frequently and differ by plan (consumer vs. API vs. enterprise). Fill every cell from the vendor's **current contract / DPA / trust centre**, record the source URL and the date, and re-verify at least every 6 months. A machine-readable copy is in [`vendor-matrix.csv`](vendor-matrix.csv).

## 1. Hard requirements (gate — any "No" disqualifies for personal/confidential data)

| # | Requirement | Why it matters |
|---|-------------|----------------|
| G1 | Written commitment **not to train** on customer prompts/outputs | Prevents your data resurfacing in other users' answers |
| G2 | Defined **retention** (zero-retention available or ≤ 30 days with abuse-monitoring carve-outs disclosed) | Limits breach and rights-request exposure |
| G3 | Signed **DPA** available, sub-processors listed, change-notice clause | Needed to act as controller with a processor |
| G4 | Encryption in transit and at rest; SSO / key management for the plan used | Baseline security |
| G5 | Documented **breach notification** timeline | Your own notification duties depend on it |

## 2. Scored criteria (0 = unacceptable, 1 = weak, 2 = adequate, 3 = strong)

| Category | Weight | Criterion | Evidence to collect |
|----------|:------:|-----------|---------------------|
| Privacy | 5 | Retention controls, zero-data-retention option, no-training default on the plan we use | DPA clause, admin console screenshot |
| Privacy | 3 | Data residency options (region pinning), transfer mechanisms | Region docs |
| Security | 4 | Certifications: SOC 2 Type II, ISO 27001; AI-specific: ISO/IEC 42001 | Certificates + scope + expiry |
| Security | 3 | Access controls: SSO/SAML, RBAC, audit logs, IP allow-listing | Docs |
| Security | 3 | Guardrail features: content filters, PII detection/redaction, prompt-shield | Docs / test |
| Reliability | 3 | SLA, uptime history, rate-limit headroom, model deprecation policy | SLA, status page |
| Quality | 4 | Score on **our own eval set** (not public benchmarks) | Eval report |
| Cost | 4 | Cost per 1M tokens (in/out), caching/batch discounts, total cost on our eval workload | Price page + calc |
| Integration | 2 | Structured outputs / JSON mode, tool calling, SDK maturity, MCP support | Docs |
| Portability | 3 | Easy to swap (OpenAI-compatible API? abstraction layer?) | Code review |
| Governance | 2 | Model cards, incident disclosure, transparency reports | Links |

**Score = Σ (weight × rating) ÷ Σ (weight × 3).** Report the gate results first; never average away a failed gate.

## 3. Comparison table (fill in)

| | Vendor A | Vendor B | Vendor C | Self-hosted open-weights |
|-|----------|----------|----------|--------------------------|
| Plan / tier assessed | | | | |
| G1 No training | | | | n/a (you control) |
| G2 Retention | | | | You define |
| G3 DPA + sub-processors | | | | n/a |
| G4 Encryption / SSO | | | | You build |
| G5 Breach notice | | | | You define |
| Regions available | | | | Where you host |
| Certifications | | | | Your own |
| Eval score (our set) | | | | |
| Cost for workload / month | | | | HW + ops |
| Weighted score | | | | |
| **Decision** | | | | |
| Evidence date / by | | | | |

## 4. Decision guide

- **Public / non-sensitive content** → cheapest adequate model on a reputable API with no-training terms.
- **Personal or confidential data** → only vendors passing all gates **plus** masking before the call; prefer enterprise/cloud-tenant offerings (e.g. the model served inside your own cloud account) over consumer plans.
- **Highly sensitive / regulated data** → self-hosted open-weights or a region-pinned private deployment; get legal sign-off.
- **Always** keep a provider abstraction in code so a vendor change is a config change, not a rewrite.

## 5. Common traps

1. Reading the *consumer* privacy policy instead of the *API/enterprise* terms.
2. Treating a certification as covering the AI feature when its scope excludes it.
3. "We don't train" but retain prompts indefinitely for "abuse monitoring" — read the carve-outs.
4. Free tiers often permit training or human review on inputs. Never send personal data to a free tier.
5. Comparing on public benchmarks instead of your own eval set.
