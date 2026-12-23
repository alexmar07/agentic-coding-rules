"""Verify Markdown conventions for this collection with Python 3.10+."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "docs" / "agents"
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^\s*(\x60{3}|~~~)")
REQUIRED = {
    "engineering", "testing", "concurrency", "performance", "review",
    "frontend", "data-integrity", "ai-governance", "experiments", "pipelines",
    "financial-correctness", "temporal-consistency", "domain-events",
    "delivery", "matt-pocock", "issue-tracker", "triage-labels", "domain",
}


def check(root: Path) -> list[str]:
    errors = []
    index = root / "AGENTS.md"
    guides = root / "docs" / "agents"
    indexed = set()
    readmes = [root / "README.md", root / "README.it.md"]
    for path in [*readmes, index, *sorted((root / "docs").rglob("*.md"))]:
        name = path.relative_to(root)
        if not path.is_file():
            errors.append(f"{name} is missing")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or not lines[0].startswith("# "):
            errors.append(f"{name} needs a title")
        fence = None
        for number, line in enumerate(lines, start=1):
            marker = FENCE.match(line)
            if marker:
                if fence is None:
                    fence = marker[1]
                elif line.strip() == fence:
                    fence = None
                continue
            if fence:
                continue
            for href in LINK.findall(line):
                link = urlsplit(href)
                if link.scheme or link.netloc or not link.path:
                    continue
                target = (path.parent / unquote(link.path)).resolve()
                if not target.is_relative_to(root) or not target.is_file():
                    errors.append(f"{name}:{number} missing local file {href}")
                elif path == index and target.parent == guides:
                    indexed.add(target.stem)
        if fence:
            errors.append(f"{name} has an unclosed code fence")
    present = {p.stem for p in guides.glob("*.md")}
    for missing in sorted(REQUIRED - present):
        errors.append(f"Missing guide {missing}")
    for missing in sorted(present - indexed):
        errors.append(f"Unindexed guide {missing}")
    return errors


if __name__ == "__main__":
    failures = check(ROOT)
    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)
    print(f"OK — {len(list(GUIDES.glob('*.md')))} guides indexed, local links and fences checked.")
