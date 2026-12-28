#!/usr/bin/env python3
"""One-off: move Cap and Meow into machines/linux and update links. Run from repo root."""
import re
import subprocess
from pathlib import Path

M = "writeups/htb/machines"


def git(*args):
    subprocess.run(["git", *args], check=True)


Path(M, "linux").mkdir()
for box, note in (("cap", "README.md"), ("Meow", "Meow.md")):
    new = "Cap" if box == "cap" else box
    git("mv", f"{M}/{box}", f"{M}/linux/{new}")
    path = Path(M, "linux", new, note)
    text = path.read_text(encoding="utf-8").replace("../../../../.gitbook", "../../../../../.gitbook")
    path.write_text(text, encoding="utf-8")
    if note != "README.md":
        git("mv", str(path), str(path.with_name("README.md")))

git("rm", "-q", f"{M}/very-easy.md", f"{M}/easy.md")
Path(M, "linux.md").write_text("# Linux\n\nLinux machines.\n", encoding="utf-8")

for name in ("SUMMARY.md", "README.md"):
    s = Path(name).read_text(encoding="utf-8")
    s = s.replace(f"{M}/cap/", f"{M}/linux/Cap/").replace(f"{M}/Meow/Meow.md", f"{M}/linux/Meow/README.md")
    s = s.replace(f"{M}/Meow/", f"{M}/linux/Meow/")
    if name == "SUMMARY.md":
        menu = (f"## HTB Machines\n\n* [Linux]({M}/linux.md)\n"
                f"  * [Cap]({M}/linux/Cap/README.md)\n  * [Meow]({M}/linux/Meow/README.md)\n")
        s = re.sub(r"## HTB Machines\n.*?(?=\n## |\Z)", lambda m: menu, s, flags=re.S)
    Path(name).write_text(s, encoding="utf-8")
print("done: review with git diff HEAD")
