#!/usr/bin/env python3
"""Export one Obsidian note folder (Cap/Cap.md + images) to a GitBook repo.

Usage: publish.py <vault/Cap> <public-repo/htb>
Only runs if the note's frontmatter has `publish: true`.
Copies referenced images only, never the whole folder.
"""
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

IMG_EXT = r"(?:png|jpe?g|gif|webp|svg)"
WIKI = re.compile(rf"!\[\[([^\]|]+\.{IMG_EXT})(?:\|[^\]]*)?\]\]", re.I)
MDIMG = re.compile(rf"!\[([^\]]*)\]\((?!https?:)<?([^)>]+\.{IMG_EXT})>?\)", re.I)


def main(src: Path, dest_root: Path) -> None:
    src = src.resolve()
    note = src / f"{src.name}.md"
    text = note.read_text(encoding="utf-8")

    front = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not front or not re.search(r"^publish:\s*true\s*$", front[1], re.M | re.I):
        sys.exit(f"skip: {note.name} has no 'publish: true'")
    text = text[front.end():]  # drop vault-only frontmatter

    out = dest_root / src.name
    assets = out / "attachments"
    assets.mkdir(parents=True, exist_ok=True)
    missing = []

    def copy(ref: str) -> str | None:
        name = Path(unquote(ref)).name
        found = next((p for p in (src / "attachments" / name, src / name) if p.is_file()), None)
        if not found:
            missing.append(name)
            return None
        safe = re.sub(r"[^A-Za-z0-9._-]+", "-", name).lower()
        shutil.copy2(found, assets / safe)
        return f"attachments/{safe}"

    def embed(m):
        ref, alt = (m[1], "") if m[1] else (m[3], m[2])
        path = copy(ref)
        return f"![{alt}]({path})" if path else m[0]

    # one pass, so rewritten links are not processed twice
    text = re.sub(f"{WIKI.pattern}|{MDIMG.pattern}", embed, text, flags=re.I)
    (out / "README.md").write_text(text, encoding="utf-8")

    print(f"wrote {out / 'README.md'}")
    if missing:
        sys.exit("missing images: " + ", ".join(missing))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
