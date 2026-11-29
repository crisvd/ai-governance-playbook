# 05 — Risk Classification Guide

A practical, simplified tiering inspired by the **EU AI Act** (used here as a *conceptual* framework — it does not legally apply to every company) and aligned with the **NIST AI RMF** "Map" function. The [`risk-triage` CLI](../tools/risk_triage/) automates the first pass; a human must confirm.

## Tiers

| Tier | Meaning | Typical examples | Minimum controls |
|------|---------|------------------|------------------|
| **Prohibited** | Do not build | Social scoring of people; emotion inference at work/school; untargeted face-scraping; manipulative techniques exploiting vulnerabilities | Stop. Escalate to legal. |
| **High** | Can materially affect people's rights, safety or access to opportunities | CV screening/ranking; credit scoring; exam grading; access to essential services; medical triage; law enforcement; migration decisions; safety components | DPIA, human oversight, bias testing, evals with thresholds, logging, vendor gates, sign-off |
| **Limited** | Mainly a transparency risk | Customer chatbot; AI-generated text/images shown to the public; internal assistants over company docs | Tell users it's AI, grounding + citations, injection tests, logging, retention rules |
| **Minimal** | Low consequence if wrong | Summarising public text, spell-check, internal brainstorming with no personal data | Acceptable Use Policy, basic review |

## Fast decision tree

```text
1. Is it on the prohibited list?                          → PROHIBITED
2. Does it decide/rank/score/filter people in
   employment, education, credit/insurance, essential
   services, health, justice, policing or migration?       → HIGH
3. Does it process sensitive personal data or minors AND
   output influences a decision about someone?             → HIGH
4. Does it talk to people or generate public content,
   or process personal/confidential data?                  → LIMITED (+ data controls)
5. Otherwise                                               → MINIMAL
```

## Risk modifiers (move a use case *up* one level of scrutiny)

- **Autonomy:** acts without human approval (sends emails, edits records, moves money).
- **Scale:** thousands of people or high volume.
- **Irreversibility:** actions can't be undone easily.
- **Sensitive data:** health, biometrics, financial identity, minors.
- **Opacity:** no way to explain or reproduce the output.
- **External exposure:** output is public or goes to customers.

## Worked examples

| Use case | Tier | Reasoning | Cheapest safe design |
|----------|------|-----------|----------------------|
| Summarise our public blog posts | Minimal | Public data, no decision | Any approved tool |
| Internal HR-policy Q&A (RAG) | Limited | Internal docs; risk = wrong answers & leaking other teams' docs | RAG with citations, per-role retrieval, refusal on low confidence |
| Invoice data extraction → ERP | Limited→High if auto-posting | Financial records; errors propagate | LLM extracts, **code validates** (RUT check digit, net+VAT=total), human on mismatch |
| Support ticket triage + draft replies | Limited | Customer-facing but humans can review | Auto-send only low-risk FAQs; refunds/claims need approval |
| Rank job applicants | **High** | Employment decision | Don't automate the decision; assist with structured summaries, human decides, bias audit |
| Employee "mood" detection via webcam | **Prohibited** (EU) | Emotion inference in the workplace | Don't build |

## Re-classify when…

The use case gains a new data source, a new action/tool, a new user population, a new vendor/model, or its outputs start feeding decisions. Record the date and the reason.
