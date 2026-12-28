#!/usr/bin/env python3
"""Fix broken links/images and redact flags. Run from the repo root, then review git diff."""
import re
from pathlib import Path

M = "writeups/htb/machines"
FM = "field-manual/methodology"


def edit(path, *pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in t:
            print(f"skip {path}: {old!r} not found")
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")


# Navigation
edit("SUMMARY.md",
     ("field-manual/methodologyl/", f"{FM}/"),
     (f"{M}/Meow/", f"{M}/Linux/Meow/"),
     (f"{M}/Cap/", f"{M}/Linux/Cap/"),
     (f"{M}/Driver/", f"{M}/Windows/Driver/"))

# Section landing pages that SUMMARY.md points to but do not exist
for path, title in ((f"{M}/README.md", "HTB Machines"),
                    (f"{M}/Linux/README.md", "Linux"),
                    (f"{M}/Windows/README.md", "Windows")):
    if not Path(path).exists():
        Path(path).write_text(f"# {title}\n\nRetired {title} writeups.\n", encoding="utf-8")

# Page links
edit(f"{FM}/10-reporting.md", ("../writeups/htb/README.md", "../../writeups/README.md"))
edit(f"{FM}/README.md", ("(../README.md)", "(../../README.md)"))
edit("field-manual/tools/README.md",
     ("../field-manual/README.md", "../methodology/README.md"),
     ("../field-manual/10-reporting.md", "../methodology/10-reporting.md"))
edit("writeups/README.md",
     ("../../field-manual/10-reporting.md", "../field-manual/methodology/10-reporting.md"))

# Images: use the attachments/ folder next to each note
for note in Path(M).glob("*/*/*.md"):
    t = note.read_text(encoding="utf-8")

    def local(m):
        name = m[1].replace(" (1)", "")
        if not (note.parent / "attachments" / name).is_file():
            print(f"missing image {name} for {note}")
            return m[0]
        return f"attachments/{name}"

    t = re.sub(r"(?:\.\./){4}\.gitbook/assets/([^>\"\n]+?\.png)", local, t)
    # Redact flags: any standalone 32-hex string
    t = re.sub(r"\b[0-9a-f]{32}\b", "<redacted>", t)
    # Spaces in a path need <...> in Markdown
    t = re.sub(r"\]\((attachments/[^)<>\n]* [^)<>\n]*)\)", r"](<\1>)", t)
    note.write_text(t, encoding="utf-8")

print("done: review with git diff")
