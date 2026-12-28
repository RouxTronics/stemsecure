#!/usr/bin/env python3
"""Convert Obsidian/GitHub callouts to GitBook hint blocks. Usage: callouts.py FILE..."""
import re
import sys
from pathlib import Path

STYLE = {"success": "success", "tip": "success", "warning": "warning", "caution": "danger",
         "danger": "danger", "failure": "danger", "bug": "danger"}
CALLOUT = re.compile(r"^> ?\\?\[!(\w+)\\?\][+-]?[ \t]*(.*)\n((?:^>.*(?:\n|$))*)", re.M)


def hint(m):
    kind, title, body = m[1].lower(), m[2].strip(), m[3]
    text = re.sub(r"^> ?", "", body, flags=re.M).strip("\n")
    if title:
        title = title.replace("**", "")
        text = f"**{title}**\n\n{text}".rstrip()
    return f'{{% hint style="{STYLE.get(kind, "info")}" %}}\n{text}\n{{% endhint %}}\n'


if __name__ == "__main__":
    for name in sys.argv[1:]:
        path = Path(name)
        new, n = CALLOUT.subn(hint, path.read_text(encoding="utf-8"))
        path.write_text(new, encoding="utf-8")
        print(f"{name}: {n} converted")
