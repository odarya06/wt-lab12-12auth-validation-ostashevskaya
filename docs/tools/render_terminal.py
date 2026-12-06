#!/usr/bin/env python3
"""Рендер фактического вывода команд WT-12 в изображения терминала."""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp_shot import Chrome

BASE = Path(__file__).resolve().parents[2]
TERM = BASE / "docs" / "terminal"
OUT = BASE / "docs" / "screenshots"
TMP = BASE / "docs" / "tmp"
TMP.mkdir(parents=True, exist_ok=True)

TEMPLATE = """<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<style>
  body {{ margin:0; background:#1e1e1e; }}
  .window {{ background:#1e1e1e; }}
  .titlebar {{ height:44px; background:#323233; display:flex; align-items:center;
               padding:0 16px; gap:9px; color:#cccccc; font-size:15px; }}
  .dot {{ width:13px; height:13px; border-radius:50%; }}
  .red {{ background:#ff5f57; }} .yellow {{ background:#febc2e; }}
  .green {{ background:#28c840; }}
  .title {{ margin-left:14px; opacity:.85; }}
  pre {{ margin:0; padding:20px 24px 30px 24px; color:#d4d4d4;
         font-family:"SF Mono", Menlo, Consolas, monospace;
         font-size:17px; line-height:1.42; white-space:pre-wrap;
         word-break:break-word; }}
  .prompt {{ color:#6ac36a; }}
  .cmd {{ color:#ffffff; }}
  .path {{ color:#61afef; }}
  .out {{ color:#d4d4d4; }}
</style></head>
<body><div class="window">
  <div class="titlebar"><span class="dot red"></span><span class="dot yellow"></span>
  <span class="dot green"></span><span class="title">{title}</span></div>
  <pre><span class="prompt">daria@mac</span> <span class="path">wt-lab12-12auth-validation-ostashevskaya</span> % <span class="cmd">{command}</span>
<span class="out">{output}</span></pre>
</div></body></html>"""


def make(name, title, command, output_file, tail=None):
    output = (TERM / output_file).read_text(encoding="utf-8").rstrip()
    if tail:
        output = "\n".join(output.splitlines()[-tail:])
    html_text = TEMPLATE.format(
        title=html.escape(title),
        command=html.escape(command),
        output=html.escape(output),
    )
    path = TMP / f"{name}.html"
    path.write_text(html_text, encoding="utf-8")
    return path


def main():
    jobs = [
        ("term-01-versions", "Терминал — версии .NET, EF Core и PostgreSQL",
         "dotnet --version && dotnet ef --version && psql --version",
         "versions.txt", None),
        ("term-02-structure", "Терминал — структура проекта",
         "python3 docs/tools/structure.py", "structure.txt", None),
        ("term-03-build", "Терминал — сборка проекта",
         "dotnet build", "build.txt", 14),
        ("term-04-migrations", "Терминал — миграции EF Core",
         "dotnet ef migrations list && dotnet ef database update",
         "migrations.txt", None),
        ("term-05-db", "Терминал — таблица Users в PostgreSQL",
         'psql -U postgres -d wt_lab8 -c \'\\d "Users"\' && psql -U postgres -d wt_lab8 -c \'SELECT * FROM "Users"\'',
         "db.txt", None),
        ("term-06-run", "Терминал — запуск приложения",
         "dotnet run", "run-start.txt", None),
        ("term-07-scenarios-validation", "Терминал — проверка валидации",
         "python3 docs/tools/check_scenarios.py",
         "scenarios-validation.txt", None),
        ("term-08-scenarios-auth", "Терминал — проверка авторизации",
         "python3 docs/tools/check_scenarios.py",
         "scenarios-auth.txt", None),
        ("term-09-redirect", "Терминал — защита страницы /Profile",
         "curl -i http://localhost:5200/Profile", "redirect.txt", None),
        ("term-10-git", "Терминал — Git-репозиторий",
         "git remote -v && git log --oneline", "git.txt", None),
    ]

    chrome = Chrome()
    try:
        for name, title, command, output_file, tail in jobs:
            path = make(name, title, command, output_file, tail)
            chrome.open(path.as_uri())
            chrome.screenshot(str(OUT / f"{name}.png"), full=True)
            print(name)
    finally:
        chrome.close()


if __name__ == "__main__":
    main()
