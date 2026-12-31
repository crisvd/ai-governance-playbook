# How AI was used in this repository

This repository was written with an AI assistant (Claude, Anthropic); the commit history declares it with `Co-Authored-By` trailers.

**What the AI did:** worked on the templates, the risk-triage engine, its tests and the documentation. The history does not separate, line by line, what the assistant drafted from what a person wrote.

**What has not been reviewed:** the repository records no review by a lawyer or a privacy officer, and does not claim one. The legal statements are a starting point for that review, not a substitute.

**How correctness is checked, independently of who wrote it:** the triage is plain rules with no LLM in it, so the same intake always gives the same answer; unit tests cover the tiers, the controls and the exit codes; the five examples encode the expected tier; and CI checks that every relative link in the documents exists. No test can check a legal or a vendor statement: look for the source and the date. If you are evaluating this repository, run the CLI on a use case of your own, read `tools/risk_triage/engine.py`, and ask the owner to explain why autonomy plus irreversible actions raises a limited case to high.
