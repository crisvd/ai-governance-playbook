# What Companies Ask, Require and Need to Understand

Questions that come up when a company starts governing AI, with the answer this playbook gives and its honest limits.

## "Where do we start?"

| Question | Answer |
|----------|--------|
| What is the minimum viable governance? | (1) An acceptable-use policy and an approved-tools list; (2) an inventory of AI use cases with an owner each; (3) the risk-triage step for every new use case; (4) the readiness checklist before go-live |
| How do we classify a use case? | Run `risk-triage` on a JSON intake, then have a human confirm. Tiers: minimal / limited / high / prohibited |
| Who is accountable? | A named business owner and technical owner per use case; privacy/DPO for personal data; sign-off table in the checklist |
| How long does adoption take? | The templates are usable in days; the slow part is deciding owners, data classes and the approved-tools list |

## Risk & compliance

| Question | Answer | Honest gap |
|----------|--------|------------|
| Are we covered by the EU AI Act? | It is used as a *conceptual* framework for tiers; it applies legally only if you place or use systems in the EU market | Not legal advice; confirm applicability with counsel |
| Ley 21.719 (Chile)? | The DPIA template and crosswalk map the personal-data principles to technical controls | Entry into force postponed to 15 October 2027 by Ley 21.855, per secondary sources: confirm it in the official text; article references intentionally omitted |
| ISO/IEC 42001 / NIST AI RMF? | The crosswalk shows which control supports which expectation | Mappings are indicative, **not** a certification claim |
| Do we need a DPIA? | If personal data is processed in a way likely to create high risk (sensitive data, scale, profiling, minors, automated decisions). The CLI flags it | When in doubt, do it: it is also a design review |
| What can employees paste into AI tools? | The policy's data-class table: public and internal in approved tools; personal data only if cleared and masked; restricted data never | Enforcement needs technical controls (DLP, tenant settings), not only a policy |

## Vendors

| Question | Answer |
|----------|--------|
| How do we compare AI vendors? | Five hard gates (no training on your data, defined retention, DPA with sub-processors, encryption/SSO, breach notice), then weighted criteria scored on **your own eval set** |
| Can we use free tiers? | Not for personal or confidential data: they often permit training or human review of inputs |
| How often do we re-check? | At least every 6 months; vendor terms and plans differ (consumer vs. API vs. enterprise) |

## Operating model

| Question | Answer |
|----------|--------|
| How do we prove controls work? | Evidence per checklist item (tests, PRs, dashboards); an item without evidence is not done. See the working examples in this portfolio: `rag-gobernado`, `facturas-chile`, `agente-soporte-hitl`, `mcp-server-chile` |
| How do we track incidents? | Checklist section G: who is paged, disclosure, post-mortem |
| How do we keep the policy alive? | Review every 6 months; the CLI and links are checked in CI |

## What this repo does **not** do
- Give legal advice or certify compliance.
- Replace a security review, a DPO, or counsel.
- Monitor AI systems in production (it defines what to monitor).
- Contain real vendor data: the matrix is a template to fill from current contracts.

## Things a good PM/architect should be able to explain
1. Why classify by risk before choosing controls.
2. Why every legal expectation should map to a concrete technical control (the crosswalk).
3. Why deterministic checks, human oversight and masking appear in almost every control set.
4. Why vendor gates come before scores, and why a failed gate is never averaged away.
5. The difference between a policy (what people may do) and a control (what the system prevents).
