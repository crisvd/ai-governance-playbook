# 04 — Acceptable Use Policy for Generative AI (Employees)

**Template — replace `[Company]`, owners and tool names. Have HR/legal review before adoption.**

Version: 1.0 · Owner: [Head of IT / Security] · Review: every 6 months · Applies to: employees, contractors, interns

## 1. Purpose
Generative AI makes us faster. This policy lets you use it confidently while protecting customers, colleagues and [Company]. When in doubt, ask [ai-governance@company].

## 2. Approved tools
Only tools on the **Approved AI Tools list** [link] may be used with company information. The list states, for each tool: allowed data classes, plan/tenant required, and owner. Personal accounts on consumer AI products are **not approved for company data.**

## 3. Data rules (the part that matters most)

| Data class | Examples | In an approved tool | In any other tool |
|-----------|----------|:-------------------:|:-----------------:|
| **Public** | Published website text, marketing copy | ✅ | ✅ |
| **Internal** | Internal procedures, non-sensitive meeting notes | ✅ | ❌ |
| **Confidential** | Contracts, pricing, source code, financials, strategy | ✅ only if tool is cleared for Confidential | ❌ |
| **Personal data** | Customer/employee names, emails, RUT, addresses | ⚠️ Only if cleared **and** minimised/masked | ❌ |
| **Sensitive personal / restricted** | Health, biometric, union, religion, minors, credentials, API keys, passwords | ❌ Never | ❌ Never |

Rules of thumb: **mask before you paste** (replace names/RUTs with placeholders); **never** paste credentials; if you wouldn't email it to an external stranger, don't put it in an unapproved tool.

## 4. You are accountable for the output
1. **Verify** facts, figures, citations and code before using them. AI can be fluent and wrong.
2. **Do not** let AI alone make or finalise decisions that significantly affect a person (hiring, firing, discipline, credit, pricing for an individual, medical, legal). A human decides, with documented reasoning.
3. **Disclose** AI use to customers/third parties where required by contract, law or our commitments. Label synthetic media.
4. Respect **intellectual property**: do not paste third-party confidential material; check licences of generated code and images.
5. No **deceptive** use: no impersonation, fake reviews, fabricated quotes or evidence.

## 5. Prohibited uses
- Processing restricted data in any non-cleared tool.
- Building automated agents or workflows with access to company systems without a registered use case and a [readiness review](01-production-readiness-checklist.md).
- Generating or spreading harassing, discriminatory or illegal content.
- Attempting to bypass safety controls or extract other users' data from internal AI tools.
- Using AI outputs as sole basis for evaluating people.
- Training or fine-tuning models on company or personal data without approval.

## 6. Building AI solutions at [Company]
Anything that connects an AI model to company data or takes actions (agents, chatbots, automations) must:
1. Be **registered** in the AI use-case inventory with an owner;
2. Be **risk-tiered** (see [risk guide](05-risk-classification-guide.md));
3. Pass the readiness checklist before production; high-risk cases also need a DPIA.

## 7. Reporting
Report suspected data leaks, harmful or biased outputs, or policy breaches to [ai-governance@company] within **24 hours**. Good-faith reports are never penalised.

## 8. Enforcement
Violations may lead to disciplinary action under the internal rules and, where applicable, legal consequences.

## 9. Acknowledgement
I have read and understood this policy.  Name: ________  Date: ________

---
### Quick card (print / pin to the intranet)
✅ Approved tools only · ✅ Mask personal data · ✅ Check the facts · ✅ Human decides about people
❌ No passwords/keys · ❌ No sensitive data · ❌ No personal accounts for work data · ❌ No unregistered agents
