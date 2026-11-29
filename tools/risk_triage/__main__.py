"""CLI: python -m tools.risk_triage intake.json [--format text|md|json]"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from .engine import Result, assess


def render_text(r: Result) -> str:
    lines = [f"Use case : {r.use_case}", f"Risk tier: {r.tier.upper()}", "Why:"]
    lines += [f"  - {x}" for x in r.reasons]
    if r.modifiers:
        lines.append("Risk modifiers (raise scrutiny):")
        lines += [f"  - {x}" for x in r.modifiers]
    lines.append("Required controls:")
    lines += [f"  - {x}" for x in r.controls]
    lines.append("\nThis is a first-pass suggestion. A human must confirm the tier.")
    return "\n".join(lines)


def render_md(r: Result) -> str:
    out = [f"## Risk triage: {r.use_case}", "", f"**Tier: `{r.tier.upper()}`**", "", "### Why"]
    out += [f"- {x}" for x in r.reasons]
    if r.modifiers:
        out += ["", "### Risk modifiers"] + [f"- {x}" for x in r.modifiers]
    out += ["", "### Required controls"] + [f"- [ ] {x}" for x in r.controls]
    out += ["", "_First-pass suggestion; a human must confirm._"]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="risk-triage", description=__doc__)
    p.add_argument("intake", type=Path, help="JSON file describing the use case")
    p.add_argument("--format", choices=["text", "md", "json"], default="text")
    args = p.parse_args(argv)

    try:
        data = json.loads(args.intake.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"error: cannot read intake: {e}", file=sys.stderr)
        return 2
    if not isinstance(data, dict):
        print("error: intake must be a JSON object", file=sys.stderr)
        return 2

    result = assess(data)
    if args.format == "json":
        print(json.dumps(asdict(result), indent=2, ensure_ascii=False))
    elif args.format == "md":
        print(render_md(result))
    else:
        print(render_text(result))
    return 1 if result.tier == "prohibited" else 0


if __name__ == "__main__":
    sys.exit(main())
