#!/usr/bin/env python3
"""Рендер фрагментов исходного кода WT-12 в изображения редактора."""
import html
import sys
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp_shot import Chrome

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "docs" / "screenshots"
TMP = BASE / "docs" / "tmp"
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)

STYLE = HtmlFormatter(style="monokai").get_style_defs(".highlight")

TEMPLATE = """<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:#1e1e1e; color:#d4d4d4;
         font-family: -apple-system, "SF Pro Text", "Segoe UI", sans-serif; }}
  .window {{ background:#1e1e1e; }}
  .titlebar {{ height:44px; background:#323233; display:flex; align-items:center;
               padding:0 16px; gap:9px; color:#cccccc; font-size:15px; }}
  .dot {{ width:13px; height:13px; border-radius:50%; }}
  .red {{ background:#ff5f57; }} .yellow {{ background:#febc2e; }}
  .green {{ background:#28c840; }}
  .title {{ margin-left:14px; opacity:.85; }}
  .tabbar {{ height:44px; background:#252526; display:flex; align-items:end;
             padding:0 12px; border-bottom:1px solid #1b1b1b; }}
  .tab {{ height:42px; background:#1e1e1e; color:#ffffff; display:flex;
          align-items:center; padding:0 18px; font-size:15px;
          border-top:1px solid #007acc; gap:9px; }}
  .tab .icon {{ color:#519aba; font-weight:700; }}
  .breadcrumb {{ padding:9px 20px; background:#1e1e1e; color:#8a8a8a;
                 font-size:14px; border-bottom:1px solid #2b2b2b; }}
  .highlight {{ background:#1e1e1e !important; }}
  pre {{ margin:0; padding:16px 0 26px 0; font-size:21px; line-height:1.46; }}
  .highlight pre {{ font-family: "SF Mono", Menlo, Consolas, monospace; }}
  table.highlighttable {{ border-spacing:0; }}
  td.linenos {{ color:#6a6a6a; padding-left:20px; padding-right:16px;
                text-align:right; vertical-align:top; user-select:none;
                border-right:1px solid #2b2b2b; }}
  td.code {{ padding-left:18px; vertical-align:top; }}
  {style}
</style></head>
<body><div class="window">
  <div class="titlebar"><span class="dot red"></span><span class="dot yellow"></span>
  <span class="dot green"></span><span class="title">{window_title}</span></div>
  <div class="tabbar"><div class="tab"><span class="icon">{icon}</span>{file_name}</div></div>
  <div class="breadcrumb">{breadcrumb}</div>
  {body}
</div></body></html>"""


def build(name, path, start, end, lexer_name, icon):
    path = BASE / path
    lines = path.read_text(encoding="utf-8").splitlines()
    code = "\n".join(lines[start - 1:end])
    formatter = HtmlFormatter(
        style="monokai",
        linenos="table",
        linenostart=start,
        cssclass="highlight",
    )
    body = highlight(code, get_lexer_by_name(lexer_name), formatter)
    html_text = TEMPLATE.format(
        style=STYLE,
        window_title="Visual Studio Code",
        file_name=html.escape(path.name),
        icon=html.escape(icon),
        breadcrumb=html.escape(str(path.relative_to(BASE))),
        body=body,
    )
    html_path = TMP / f"{name}.html"
    html_path.write_text(html_text, encoding="utf-8")
    return html_path


def main():
    jobs = [
        ("code-01-user", "Models/User.cs", 1, 23, "csharp", "C#"),
        ("code-02-context", "Data/AppDbContext.cs", 1, 29, "csharp", "C#"),
        ("code-03-migration", "Migrations/20261206121526_AddUsers.cs",
         1, 36, "csharp", "C#"),
        ("code-04-login-view", "Pages/Login.cshtml", 1, 40, "html", "CSHTML"),
        ("code-05-login-model", "Pages/Login.cshtml.cs", 1, 58, "csharp", "C#"),
        ("code-06-session", "Program.cs", 53, 64, "csharp", "C#"),
        ("code-07-middleware", "Program.cs", 86, 97, "csharp", "C#"),
        ("code-08-profile-view", "Pages/Profile.cshtml", 1, 31, "html", "CSHTML"),
        ("code-09-profile-model", "Pages/Profile.cshtml.cs", 1, 28, "csharp", "C#"),
        ("code-10-layout", "Pages/Shared/_Layout.cshtml", 29, 45, "html", "CSHTML"),
    ]

    chrome = Chrome()
    try:
        for name, path, start, end, lexer, icon in jobs:
            html_path = build(name, path, start, end, lexer, icon)
            chrome.open(html_path.as_uri())
            chrome.screenshot(str(OUT / f"{name}.png"), full=True)
            print(name)
    finally:
        chrome.close()


if __name__ == "__main__":
    main()
