# 02 — Data Protection Impact Assessment (DPIA / EIPD) Template

*Adapted for Chile's Ley 21.719 (which reforms Ley 19.628) and written to also satisfy the spirit of GDPR Art. 35.*

> ⚠️ Educational template, not legal advice. Ley 21.719 applies from **15 October 2027** (postponed from 1 December 2026 by Ley 21.855, per secondary sources checked on 25 December 2026); confirm it in the official text and check the Agency's guidance. Article references are intentionally omitted so this stays correct if numbering/guidance changes — have counsel add them for formal use.

**When is a DPIA needed?** When the AI use case processes personal data in a way likely to create high risk for people: sensitive data, large scale, profiling or automated decisions, minors, monitoring, new technology applied to personal data. If in doubt, do it — it is also a good design review.

| Field | Value |
|-------|-------|
| Use case / system | |
| Controller (responsable) | |
| Processor(s) / vendors | |
| Author / DPO or privacy contact | |
| Version / date | |
| Review date (at least yearly or on major change) | |

---

## 1. Description of the processing

1.1 **Purpose** — what problem is solved, in one paragraph.
1.2 **Legal basis** — consent / contract / legal obligation / legitimate interest / other. Justify.
1.3 **Data flow** — attach the architecture diagram. List each hop: source → pre-processing → model API → storage → output.
1.4 **Data inventory**

| Data category | Examples | Sensitive? | Source | Sent to model? | Retained where / how long |
|---------------|----------|-----------|--------|----------------|---------------------------|
| Identifiers | name, RUT, email | No* | | ☐ | |
| Financial | income, invoices | Context | | ☐ | |
| Health / biometric / ethnic / political / union / sexual life | | **Yes** | | ☐ | |
| Minors' data | | **Yes** | | ☐ | |
| Free text typed by users | may contain anything | Unknown | | ☐ | |

\* Treat national IDs as high-impact in practice (identity theft).

1.5 **Data subjects** — employees, customers, candidates, patients, minors…
1.6 **Volume and frequency**.

## 2. Necessity and proportionality

| Question | Answer |
|----------|--------|
| Could the purpose be met without personal data, or with anonymised/pseudonymised data? | |
| Which fields were removed or masked before reaching the model? (minimisation) | |
| Why is the retention period needed? Can logs be shortened or redacted? | |
| Is the model used to make or support a decision about a person? Which kind? | |
| Is there meaningful human intervention (not rubber-stamp)? | |
| How are people informed (notice, AI disclosure)? | |
| How are rights served: access, rectification, deletion, opposition, portability, review of automated decisions? | |

## 3. Third parties and transfers

| Vendor | Role | Training on our data? | Retention | Region(s) | Sub-processors | Contract / DPA ref | Transfer mechanism |
|--------|------|-----------------------|-----------|-----------|----------------|--------------------|--------------------|
| | | | | | | | |

*Fill from the current contract, not marketing pages. See [vendor matrix](03-vendor-comparison-matrix.md).*

## 4. Risk assessment

Score **likelihood** (1–5) × **severity** (1–5) for the person affected, *before* and *after* controls.

| # | Risk to individuals | L | S | Inherent | Controls | Residual |
|---|---------------------|---|---|----------|----------|----------|
| R1 | Leakage of personal data to the vendor or in logs | | | | Masking before API; zero-retention; log redaction | |
| R2 | Prompt injection exposes another user's data | | | | Authorisation outside the LLM; per-role retrieval filters; tests | |
| R3 | Hallucinated or wrong output causes harm to a person | | | | Grounded answers + citations; refusal when unsure; HITL | |
| R4 | Discriminatory outcome / bias | | | | Bias test set; remove proxy features; human review | |
| R5 | Purpose creep (data reused for other aims) | | | | Purpose limitation in policy; access control; audit | |
| R6 | Cannot honour deletion / access requests | | | | Indexed logs by subject; deletion runbook | |
| R7 | Over-reliance by staff on AI output | | | | Training; show sources; track override rates | |
| R8 | Vendor change in terms / region / sub-processor | | | | Contract notice clause; abstraction layer to swap provider | |

Risk scale: **1–5 low · 6–12 medium · 13–25 high.** Any *residual high* risk → do not launch without DPO/legal sign-off or consultation with the authority where applicable.

## 5. Technical and organisational measures

☐ Pseudonymisation / masking of identifiers before external calls
☐ Encryption in transit and at rest
☐ Role-based access, row-level security, least privilege
☐ Zero-retention / no-training contractual setting enabled
☐ Prompt-injection and data-exfiltration tests passed
☐ Immutable audit log with citations and model version
☐ Retention schedule + automated deletion
☐ HITL for decisions with significant effects
☐ Staff training and acceptable-use policy ([policy](04-acceptable-use-policy.md))
☐ Incident and breach-notification procedure tested

## 6. Consultation

| Who | Date | Feedback |
|-----|------|----------|
| Affected users / representatives | | |
| Security | | |
| DPO / legal | | |

## 7. Conclusion and sign-off

Overall residual risk: ☐ Low ☐ Medium ☐ High
Decision: ☐ Proceed ☐ Proceed with conditions ☐ Do not proceed

Conditions / actions:

| Action | Owner | Due | Status |
|--------|-------|-----|--------|
| | | | |

Approved by: ____________  Date: ________
