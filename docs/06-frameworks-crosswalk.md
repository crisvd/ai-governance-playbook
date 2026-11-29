# 06 — Frameworks Crosswalk

One engineering control, mapped to the frameworks people ask about. Mappings are **indicative** (frameworks don't align one-to-one); use them to answer "which control covers which expectation?", not as a certification claim.

**Frameworks:** NIST AI RMF 1.0 (functions *Govern / Map / Measure / Manage*) · ISO/IEC 42001 (AI management system) · EU AI Act (high-risk system obligations, conceptual) · Ley 21.719 (Chile, personal-data principles).

| Control (what you actually build) | NIST AI RMF | ISO/IEC 42001 theme | EU AI Act theme | Ley 21.719 principle |
|-----------------------------------|-------------|---------------------|-----------------|----------------------|
| AI use-case inventory with named owner | Govern | Roles, responsibilities, AIMS scope | Provider/deployer accountability | Accountability (responsabilidad) |
| Risk tiering + re-classification on change | Map | AI risk assessment & treatment | Risk management system | Risk-based approach |
| DPIA before launch | Map | Impact assessment | Fundamental-rights impact (deployers, some cases) | Impact assessment for high-risk processing |
| Data minimisation + masking before API call | Manage | Data management for AI | Data governance | Data minimisation, proportionality |
| Purpose limitation, retention schedule, deletion | Govern / Manage | Data lifecycle | Data governance | Purpose limitation, storage limitation |
| Vendor gates (no-training, DPA, retention, residency) | Govern | Third-party / supplier relationships | Value-chain obligations | Processor agreements, international transfers |
| Eval dataset + thresholds in CI | Measure | Performance evaluation, monitoring | Accuracy, robustness | Data quality / accuracy |
| Bias testing on affected groups | Measure | AI system impact / fairness objectives | Bias monitoring in data & outputs | Non-discrimination |
| Prompt-injection & exfiltration tests | Measure / Manage | Security objectives | Cybersecurity, robustness | Security safeguards |
| AuthZ enforced outside the LLM (RLS, per-role retrieval) | Manage | Access control | Cybersecurity | Confidentiality, security |
| Human-in-the-loop for consequential decisions | Manage / Govern | Human oversight | Human oversight | Right not to be subject to solely automated decisions (conditions apply) |
| Citations / provenance stored per answer | Measure | Transparency & documentation | Transparency, record-keeping | Transparency / right to information |
| Immutable request logs (masked) | Manage | Event logs, traceability | Automatic logging | Accountability, audit |
| User notice "you are talking to AI" | Govern | Communication to interested parties | Transparency to users | Information to the data subject |
| Rights-request runbook (access, deletion, opposition) | Manage | Interested-party requirements | — | Data-subject rights (ARCO+) |
| Incident & breach process | Manage | Nonconformity & corrective action | Serious-incident reporting | Breach notification |
| Kill switch / rollback / model pinning | Manage | Operational control, change mgmt | Risk management, robustness | Security safeguards |
| Staff training + Acceptable Use Policy | Govern | Competence, awareness | AI literacy | Accountability |

## How to use this in an interview or an audit

1. Start from the **risk**, not the framework: "prompt injection could expose HR files."
2. Show the **control** in code/config (RLS policy, test, log).
3. Point to the crosswalk row to show it satisfies several expectations at once.
4. Show the **evidence**: eval report, CI run, DPIA entry.

## Reference links (verify the current versions)

- NIST AI RMF & Playbook: <https://www.nist.gov/itl/ai-risk-management-framework>
- ISO/IEC 42001: <https://www.iso.org/standard/81230.html>
- EU AI Act (Regulation (EU) 2024/1689): <https://eur-lex.europa.eu/eli/reg/2024/1689/oj>
- Ley 21.719 (BCN LeyChile): <https://www.bcn.cl/leychile/navegar?idNorma=1209272>
