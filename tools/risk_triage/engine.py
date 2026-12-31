"""Rule-based first-pass risk triage for AI use cases.

Deterministic on purpose: no LLM, no network, fully testable and auditable.
Output is a *suggestion* that a human must confirm.
"""
from __future__ import annotations

from dataclasses import dataclass, field

TIERS = ["minimal", "limited", "high", "prohibited"]

PROHIBITED_PRACTICES = {
    "social_scoring": "Social scoring of individuals",
    "emotion_inference_work_school": "Emotion inference in the workplace or education",
    "untargeted_face_scraping": "Untargeted scraping of facial images",
    "manipulative_techniques": "Manipulative techniques exploiting vulnerabilities",
}

HIGH_RISK_DOMAINS = {
    "employment": "Employment / worker management",
    "education": "Education and exam scoring",
    "credit_insurance": "Credit scoring or insurance pricing for individuals",
    "essential_services": "Access to essential public/private services",
    "health": "Health and medical decisions",
    "law_enforcement": "Law enforcement",
    "migration": "Migration and border control",
    "justice": "Administration of justice",
    "biometric_identification": "Biometric identification",
    "safety_component": "Safety component of a product or infrastructure",
}

CONTROLS = {
    "hitl": "Human review of every consequential output/decision (HITL) with ability to override",
    "dpia": "DPIA completed (docs/02-dpia-template-ley-21719.md)",
    "bias": "Bias testing across relevant groups before launch and periodically",
    "evals": "Eval dataset (>=25 cases incl. adversarial) with agreed pass thresholds, run in CI",
    "vendor_gates": "Vendor passes gates G1-G5 (docs/03-vendor-comparison-matrix.md)",
    "masking": "Mask/pseudonymise personal identifiers before any external API call",
    "authz": "Enforce authorisation outside the model (RLS / per-role retrieval)",
    "injection": "Prompt-injection and data-exfiltration tests",
    "logging": "Masked request logs with sources, model version, latency, cost",
    "disclosure": "Disclose to users that they interact with AI / content is AI-generated",
    "citations": "Ground answers in sources, show citations, refuse when unsure",
    "approval": "Require explicit approval before write/send/irreversible actions",
    "aup": "Employees covered by the Acceptable Use Policy (docs/04-acceptable-use-policy.md)",
    "legal": "Escalate to legal/compliance before any work continues",
    "signoff": "Formal sign-off by business, technical, security and privacy owners",
}


@dataclass
class Result:
    use_case: str
    tier: str
    reasons: list[str] = field(default_factory=list)
    modifiers: list[str] = field(default_factory=list)
    controls: list[str] = field(default_factory=list)


def _truthy(d: dict, key: str) -> bool:
    return bool(d.get(key, False))


def assess(intake: dict) -> Result:
    """Classify an intake dict. Unknown keys are ignored; missing keys are False."""
    name = str(intake.get("name", "Unnamed use case"))
    reasons: list[str] = []
    modifiers: list[str] = []
    tier = "minimal"

    def raise_to(new: str) -> None:
        nonlocal tier
        if TIERS.index(new) > TIERS.index(tier):
            tier = new

    prohibited = [k for k in PROHIBITED_PRACTICES if _truthy(intake, k)]
    domains = [k for k in intake.get("domains", []) if k in HIGH_RISK_DOMAINS]
    unknown_domains = [k for k in intake.get("domains", []) if k not in HIGH_RISK_DOMAINS]

    sensitive = _truthy(intake, "sensitive_data") or _truthy(intake, "minors")
    personal = _truthy(intake, "personal_data") or sensitive      # health data or data of minors is personal data, declared or not
    affects_person = _truthy(intake, "affects_individual_decisions")
    public_facing = _truthy(intake, "public_facing") or _truthy(intake, "talks_to_people")
    confidential = _truthy(intake, "confidential_data")
    external_api = _truthy(intake, "external_api")
    autonomous = _truthy(intake, "acts_without_human_approval")

    for k in prohibited:
        reasons.append(f"Prohibited practice: {PROHIBITED_PRACTICES[k]}")
        raise_to("prohibited")

    for k in domains:
        reasons.append(f"{HIGH_RISK_DOMAINS[k]} is a high-risk domain (EU AI Act Annex III, conceptual)")
        raise_to("high")

    if sensitive and affects_person:
        reasons.append("Sensitive data / minors combined with decisions about individuals")
        raise_to("high")

    if personal or confidential or public_facing or _truthy(intake, "generates_public_content"):
        if personal:
            reasons.append("Processes personal data" + (" (sensitive, or of minors)" if sensitive else ""))
        if confidential:
            reasons.append("Processes confidential company data")
        if public_facing:
            reasons.append("Interacts with people or exposes output externally")
        if _truthy(intake, "generates_public_content"):
            reasons.append("Generates content shown to the public")
        raise_to("limited")

    if personal and affects_person and tier != "prohibited":
        reasons.append("Personal data used in decisions affecting individuals")
        raise_to("high")

    if autonomous:
        modifiers.append("Acts without human approval (autonomy)")
    if _truthy(intake, "irreversible_actions"):
        modifiers.append("Irreversible actions")
    if _truthy(intake, "large_scale"):
        modifiers.append("Large scale")
    if _truthy(intake, "opaque_output"):
        modifiers.append("Output cannot be explained or reproduced")

    # A limited-tier system that acts autonomously on irreversible things deserves high scrutiny.
    if tier == "limited" and autonomous and _truthy(intake, "irreversible_actions"):
        reasons.append("Autonomous + irreversible actions escalate limited -> high")
        raise_to("high")

    if unknown_domains:
        reasons.append(f"Unrecognised domain(s) ignored: {', '.join(unknown_domains)} (review manually)")

    if not reasons:
        reasons.append("No personal/confidential data, no people-facing output, no high-risk domain")

    controls = _controls_for(tier, personal, confidential, external_api, autonomous, public_facing, affects_person)
    return Result(name, tier, reasons, modifiers, [CONTROLS[c] for c in controls])


def _controls_for(tier, personal, confidential, external_api, autonomous, public_facing, affects_person):
    if tier == "prohibited":
        return ["legal"]
    c: list[str] = ["aup"]
    if tier in ("limited", "high"):
        c += ["citations", "injection", "logging", "evals"]
    if personal and external_api:
        c += ["masking"]
    if (personal or confidential) and external_api:
        c += ["vendor_gates"]
    if personal:
        c += ["authz"]
    if public_facing:
        c += ["disclosure"]
    if autonomous:
        c += ["approval"]
    if tier == "high":
        c += ["hitl", "dpia", "bias", "signoff"]
        if "vendor_gates" not in c:
            c.append("vendor_gates")
    elif personal and affects_person and "dpia" not in c:
        c.append("dpia")
    seen, ordered = set(), []
    for item in c:
        if item not in seen:
            seen.add(item)
            ordered.append(item)
    return ordered
