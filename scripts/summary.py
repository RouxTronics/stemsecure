#!/usr/bin/env python3
"""Add pages missing from SUMMARY.md. Keeps titles and order edited in GitBook."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
summary = ROOT / "SUMMARY.md"
lines = summary.read_text(encoding="utf-8").rstrip().splitlines()
pages = sorted([*ROOT.glob("field-manual/**/*.md"), *ROOT.glob("writeups/**/README.md")])

for page in pages:
    link = quote(page.relative_to(ROOT).as_posix())
    if any(f"({link})" in line for line in lines):
        continue
    parts = page.relative_to(ROOT).parts
    if parts[0] == "field-manual":
        heading = "## Field Manual"
    elif parts[1] == "htb" and len(parts) > 4:
        heading = "## HTB " + parts[2].title()
    else:
        heading = "## Writeups"
    title = next(
        (l[2:].strip() for l in page.read_text(encoding="utf-8").splitlines() if l.startswith("# ")),
        page.parent.name if page.name == "README.md" else page.stem,
    )
    if heading not in lines:
        lines += ["", heading, ""]
    at = lines.index(heading) + 1
    while at < len(lines) and not lines[at].startswith("## "):
        at += 1
    while not lines[at - 1].strip():
        at -= 1
    if lines[at - 1] == heading:
        lines.insert(at, "")
        at += 1
    lines.insert(at, f"* [{title}]({link})")
    print("added", link)

summary.write_text("\n".join(lines) + "\n", encoding="utf-8")
