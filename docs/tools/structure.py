#!/usr/bin/env python3
"""Формирует дерево каталогов проекта для отчёта WT-12."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP = {"bin", "obj", ".git", ".vscode", "docs", "node_modules"}
WWROOT_KEEP = {"wwwroot", "css", "site.css", "js", "site.js", "favicon.ico", "lib"}

lines = []


def walk(directory: Path, prefix: str = ""):
    entries = sorted(
        (p for p in directory.iterdir()
         if p.name not in SKIP and not p.name.startswith(".")),
        key=lambda p: (p.is_file(), p.name.lower()),
    )
    entries = [
        p for p in entries
        if not (p.parts[0] == "wwwroot" and p.name not in WWROOT_KEEP)
    ]
    for index, path in enumerate(entries):
        last = index == len(entries) - 1
        lines.append(prefix + ("└── " if last else "├── ") + path.name
                     + ("/" if path.is_dir() else ""))
        if path.is_dir() and path.name != "lib":
            walk(path, prefix + ("    " if last else "│   "))


walk(ROOT)
text = "wt-lab12-12auth-validation-ostashevskaya/\n" + "\n".join(lines) + "\n"
(ROOT / "docs" / "terminal" / "structure.txt").write_text(text, encoding="utf-8")
print(text)
