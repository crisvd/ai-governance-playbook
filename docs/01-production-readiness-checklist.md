# 01 — Production Readiness Checklist for AI Flows, Agents and Chatbots

**How to use:** copy this file into the project repo (e.g. `04-governance-risk/readiness.md`), tick each item, and link evidence (PR, dashboard, test report). An item without evidence is not done. Items marked **[HIGH]** are mandatory when the [risk tier](05-risk-classification-guide.md) is *high*.

Owner: ______  Date: ______  Use case: ______  Risk tier: ______

---

## A. Scope and ownership

- [ ] A named business owner and a named technical owner exist.
- [ ] The intended use and **explicitly out-of-scope uses** are written down (PRD).
- [ ] Risk tier assigned with the [triage CLI](../tools/risk_triage/) and reviewed by a human.
- [ ] A rollback / kill-switch exists and someone knows how to use it (feature flag, disabled webhook, revoked key).

## B. Data protection

- [ ] Personal data inventory: which fields enter the prompt, which leave to third parties.
- [ ] **Data minimisation:** only fields strictly needed are sent to the model.
- [ ] Sensitive identifiers (RUT, health, financial, minors) are **masked or pseudonymised before** the external API call.
- [ ] Vendor contract/DPA confirms **no training on our data** and defined retention (ideally zero-retention). See [vendor matrix](03-vendor-comparison-matrix.md).
- [ ] Data residency / international transfer basis documented.
- [ ] **[HIGH]** DPIA completed and approved ([template](02-dpia-template-ley-21719.md)).
- [ ] Retention period and deletion path defined for prompts, outputs and logs.
- [ ] Data-subject rights (access, rectification, deletion, opposition) can be served — including for logged prompts.

## C. Security

- [ ] No secrets in code or repo; keys in a secret manager or `.env` (git-ignored). `.env.example` committed with fake values.
- [ ] Least-privilege API keys and service accounts; separate keys per environment.
- [ ] **Prompt-injection** tests executed (direct and indirect, e.g. malicious text inside a retrieved document or email).
- [ ] **Authorisation is enforced outside the model**: permissions are checked in code/DB (e.g. row-level security), never by asking the LLM to "only show allowed documents".
- [ ] Tool/agent permissions are scoped: read-only by default; write/send actions require confirmation or HITL.
- [ ] Output is treated as untrusted: validated against a schema, escaped before rendering, never executed as code/SQL.
- [ ] Rate limits and spend caps configured (protects against abuse and bill shock).

## D. Quality and evaluation

- [ ] An **eval dataset** exists (≥ 25 realistic cases, including adversarial and out-of-scope ones) with expected results.
- [ ] Metrics and **pass thresholds agreed before testing** (e.g. hallucination rate, extraction accuracy, refusal correctness, p95 latency).
- [ ] Evals run in CI and block regressions when prompts/models change.
- [ ] Deterministic logic (arithmetic, validation digits, date maths, business rules) is done in **code, not by the LLM**.
- [ ] Fallback behaviour defined for "I don't know", low confidence, model/API outage and malformed output.
- [ ] Model version is pinned; a plan exists for deprecations.

## E. Human oversight

- [ ] Decisions with legal or significant effect on a person are **never fully automated**. **[HIGH]**
- [ ] The human reviewer sees the sources/evidence, not just the answer, and can override.
- [ ] Reviewer approval/rejection rates are tracked (a ~100% approval rate suggests rubber-stamping).
- [ ] Users are told they interact with AI where required (transparency).
- [ ] An easy channel exists to report wrong or harmful outputs.

## F. Fairness and impact

- [ ] Potentially affected groups identified; bias test run where outcomes affect people. **[HIGH]**
- [ ] Known limitations documented in plain language (model card / README section).
- [ ] Accessibility and language coverage checked for the actual user base.

## G. Observability and traceability

- [ ] Each request is logged with: timestamp, user/role, input reference, sources retrieved, model + version, output, latency, cost. Sensitive content masked in logs.
- [ ] Citations/provenance are stored so an answer can be audited later.
- [ ] Dashboards/alerts for error rate, latency, cost per request, refusal rate, HITL queue age.
- [ ] Incident process: who is paged, how to disclose, where the post-mortem goes.

## H. Cost (FinOps)

- [ ] Cost per execution estimated (input + output tokens × price) and compared with the manual cost it replaces.
- [ ] Smallest adequate model chosen; larger model used only where evals show it's needed.
- [ ] Caching / batching considered; monthly budget alert configured.

## I. Sign-off

| Role | Name | Date | Decision |
|------|------|------|----------|
| Business owner | | | ☐ approve ☐ reject |
| Technical owner | | | ☐ approve ☐ reject |
| Security / IT | | | ☐ approve ☐ reject |
| Privacy / DPO (if personal data) | | | ☐ approve ☐ reject |

*Map to frameworks: see [crosswalk](06-frameworks-crosswalk.md).*
