"""Fail if any relative Markdown link points to a missing file."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
bad = []
for md in ROOT.rglob("*.md"):
    for target in LINK.findall(md.read_text(encoding="utf-8")):
        if re.match(r"^(https?:|mailto:)", target):
            continue
        if not (md.parent / target).exists():
            bad.append(f"{md.relative_to(ROOT)} -> {target}")
if bad:
    print("Broken links:\n" + "\n".join(bad))
    sys.exit(1)
print("All relative links OK")
