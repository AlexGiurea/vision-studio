#!/usr/bin/env python3
"""Build a mirrored Vision Studio HTML report from run artifacts."""

from __future__ import annotations

import argparse
from html import escape
from pathlib import Path


SECTION_FILES = [
    ("Run Mode", "run-mode.md"),
    ("Vision Brief", "vision-brief.md"),
    ("Canonical Spec Snapshot", "canonical-spec-snapshot.md"),
    ("Current State", "current-state.md"),
    ("Research Digest", "research-digest.md"),
    ("Browser Surface Capture", "browser-surface-capture.md"),
    ("Vision Contrast Board", "vision-contrast-board.md"),
    ("Feature MVP Variations", "feature-mvp-variations.md"),
    ("Site-Context Image Variations", "site-context-image-variations.md"),
    ("Tradeoff Matrix", "tradeoff-matrix.md"),
    ("Anti-Spec", "anti-spec.md"),
    ("Visual Rationale", "visual-rationale.md"),
    ("Vision Quiz", "vision-quiz.md"),
    ("Quiz Answers", "quiz-answers.md"),
    ("Inferred Taste Principles", "inferred-taste-principles.md"),
    ("Decision Ledger", "decision-ledger.md"),
    ("Spec Mirror", "spec-patch.md"),
    ("Spec Update Log", "spec-update-log.md"),
    ("Plan Mirror", "plan-patch.md"),
    ("Approval Gate", "approval-gate.md"),
    ("Agent Handoff", "agent-handoff.md"),
]


def markdownish_to_html(text: str) -> str:
    lines = text.splitlines()
    html: list[str] = []
    in_list = False
    in_code = False
    code_lines: list[str] = []

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            html.append("</ul>")
            in_list = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_code:
                html.append("<pre><code>" + escape("\n".join(code_lines)) + "</code></pre>")
                code_lines = []
                in_code = False
            else:
                close_list()
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not stripped:
            close_list()
            continue
        if stripped.startswith("### "):
            close_list()
            html.append(f"<h4>{escape(stripped[4:])}</h4>")
        elif stripped.startswith("## "):
            close_list()
            html.append(f"<h3>{escape(stripped[3:])}</h3>")
        elif stripped.startswith("# "):
            close_list()
            html.append(f"<h2>{escape(stripped[2:])}</h2>")
        elif stripped.startswith("- "):
            if not in_list:
                html.append("<ul>")
                in_list = True
            html.append(f"<li>{escape(stripped[2:])}</li>")
        else:
            close_list()
            html.append(f"<p>{escape(stripped)}</p>")
    close_list()
    if in_code:
        html.append("<pre><code>" + escape("\n".join(code_lines)) + "</code></pre>")
    return "\n".join(html)


def asset_gallery(run_dir: Path, subdir: str, title: str) -> str:
    directory = run_dir / subdir
    if not directory.exists():
        return ""
    items = sorted(p for p in directory.rglob("*") if p.is_file())
    if not items:
        return ""
    cards = [f"<section class='panel'><h2>{escape(title)}</h2><div class='gallery'>"]
    for item in items:
        rel = item.relative_to(run_dir).as_posix()
        suffix = item.suffix.lower()
        if suffix in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
            cards.append(
                "<figure>"
                f"<img src='{escape(rel)}' alt='{escape(item.stem)}'>"
                f"<figcaption>{escape(item.name)}</figcaption>"
                "</figure>"
            )
        elif suffix in {".mmd", ".d2", ".md", ".txt"}:
            cards.append(
                "<figure class='text-asset'>"
                f"<figcaption>{escape(item.name)}</figcaption>"
                f"<pre><code>{escape(item.read_text(encoding='utf-8', errors='replace'))}</code></pre>"
                "</figure>"
            )
    cards.append("</div></section>")
    return "\n".join(cards)


def build_report(run_dir: Path, title: str) -> str:
    sections: list[str] = []
    for section_title, filename in SECTION_FILES:
        path = run_dir / filename
        if not path.exists():
            continue
        contents = path.read_text(encoding="utf-8", errors="replace").strip()
        if not contents:
            continue
        sections.append(
            "<section class='panel'>"
            f"<h2>{escape(section_title)}</h2>"
            f"{markdownish_to_html(contents)}"
            "</section>"
        )

    sections.append(asset_gallery(run_dir, "screenshots", "Source Screenshots"))
    sections.append(asset_gallery(run_dir, "images", "Visual Board And Site-Context Concepts"))
    sections.append(asset_gallery(run_dir, "diagrams", "Mind Maps And Schemas"))

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f6f7f9;
      --ink: #17202a;
      --muted: #667085;
      --panel: #ffffff;
      --line: #d8dee8;
      --accent: #0f766e;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.55;
    }}
    header {{
      padding: 32px clamp(18px, 4vw, 56px);
      border-bottom: 1px solid var(--line);
      background: #ffffff;
    }}
    header p {{ color: var(--muted); max-width: 880px; }}
    main {{
      display: grid;
      gap: 18px;
      padding: 24px clamp(18px, 4vw, 56px) 48px;
    }}
    .panel {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 20px;
      overflow: hidden;
    }}
    h1, h2, h3, h4 {{ line-height: 1.2; margin: 0 0 12px; }}
    h1 {{ font-size: 2rem; }}
    h2 {{ font-size: 1.25rem; color: var(--accent); }}
    h3 {{ font-size: 1.05rem; margin-top: 18px; }}
    p, li {{ max-width: 980px; }}
    pre {{
      white-space: pre-wrap;
      overflow-wrap: anywhere;
      background: #101828;
      color: #f9fafb;
      border-radius: 6px;
      padding: 14px;
      overflow: auto;
    }}
    .gallery {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 16px;
    }}
    figure {{
      margin: 0;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #fbfcfe;
      padding: 10px;
    }}
    img {{
      width: 100%;
      height: auto;
      display: block;
      border-radius: 6px;
      border: 1px solid var(--line);
      background: #fff;
    }}
    figcaption {{
      margin-top: 8px;
      color: var(--muted);
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <header>
    <h1>{escape(title)}</h1>
    <p>This report is a visual mirror of the Vision Studio spec, plan, quiz answers, research signals, and approval gate. The project spec and plan remain the source of truth.</p>
  </header>
  <main>
    {''.join(section for section in sections if section)}
  </main>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir", help="Vision Studio run directory.")
    parser.add_argument("--title", default="Vision Studio Report")
    parser.add_argument("--output", default="report.html")
    args = parser.parse_args()

    run_dir = Path(args.run_dir).resolve()
    output = run_dir / args.output
    output.write_text(build_report(run_dir, args.title), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
