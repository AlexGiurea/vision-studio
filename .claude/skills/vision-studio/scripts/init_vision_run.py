#!/usr/bin/env python3
"""Create a Vision Studio run directory with the standard artifact skeleton."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
import re


FILES = {
    "vision-brief.md": "# Vision Brief\n\n## Decision Question\n\n\n## Target Surface\n\n\n## Constraints\n\n",
    "current-state.md": "# Current State\n\n",
    "research-digest.md": "# Research Digest\n\n## Product Research\n\n## Product Design Research\n\n## Codebase Reality\n\n",
    "browser-surface-capture.md": "# Browser Surface Capture\n\n## Target Surface\n\n## Source Screenshots\n\n## Theme Notes\n\n## Limitations\n\n",
    "vision-contrast-board.md": "# Vision Contrast Board\n\n## Plausible Directions\n\n## Wrong Directions\n\n",
    "feature-mvp-variations.md": "# Feature MVP Variations\n\n",
    "site-context-image-variations.md": "# Site-Context Image Variations\n\n## Source Screenshot References\n\n## Variation Image Prompts\n\n## Generated Concept Images\n\n## Fidelity Notes\n\n",
    "tradeoff-matrix.md": "# Tradeoff Matrix\n\n",
    "anti-spec.md": "# Anti-Spec\n\n## Non-Goals\n\n## Rejected Directions\n\n## Not Now\n\n## Must Not Automate\n\n## Scope Creep Triggers\n\n",
    "visual-rationale.md": "# Visual Rationale\n\n## Visual Directions\n\n## Image Prompts\n\n## Rejected Directions\n\n",
    "vision-quiz.md": "# Vision Quiz\n\n",
    "quiz-answers.md": "# Quiz Answers\n\n",
    "inferred-taste-principles.md": "# Inferred Taste Principles\n\n",
    "non-negotiables.md": "# Non-Negotiables\n\n",
    "interesting-but-not-now.md": "# Interesting But Not Now\n\n",
    "plain-language-acceptance-tests.md": "# Plain-Language Acceptance Tests\n\n",
    "decision-ledger.md": "# Decision Ledger\n\n## Chosen\n\n## Rejected\n\n## Deferred\n\n## Open\n\n",
    "spec-patch.md": "# Spec Patch\n\n",
    "plan-patch.md": "# Plan Patch\n\n",
    "approval-gate.md": "# Approval Gate\n\n## Approved Build Scope\n\n## Rejected Scope\n\n## Deferred Ideas\n\n## Acceptance Tests\n\n## Verification Plan\n\n",
    "agent-handoff.md": "# Agent Handoff\n\n",
}


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = value.strip("-")
    return value[:48] or "vision-run"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="Repository root. Defaults to current directory.")
    parser.add_argument("--slug", default="vision-run", help="Short run slug.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    run_id = f"{datetime.now().strftime('%Y-%m-%d-%H%M')}-{slugify(args.slug)}"
    run_dir = root / ".vision" / "runs" / run_id
    for subdir in ("screenshots", "images", "diagrams", "research"):
        (run_dir / subdir).mkdir(parents=True, exist_ok=True)
    for name, contents in FILES.items():
        path = run_dir / name
        if not path.exists():
            path.write_text(contents, encoding="utf-8")
    print(run_dir)


if __name__ == "__main__":
    main()
