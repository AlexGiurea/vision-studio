---
name: vision-studio
description: Pre-implementation product vision workflow for agentic engineering, especially for Claude Code slash-command use as /vision-studio. Use when the user wants to clarify what to build before code changes; capture the real browser surface or dashboard section; run dynamic workflow/subagent research; create a vision contrast board; generate feature MVP variations with site-context concept images based on the actual product screenshot and theme; quiz the user about taste, workflow, scope, and desired UI/product behavior; create tradeoff matrices and anti-specs; update or propose updates to project specs and plans; generate a mirrored visual HTML report with images, mind maps, schemas, SVG diagrams, and plan context; or later implement only the approved plan compiled by this workflow.
---

# Vision Studio

## Purpose

Use this skill to convert a vague or early product idea into a clearer human-owned product vision, an updated spec/plan, and a visual mirrored HTML report before implementation.

Vision Studio has two modes:

- **Vision mode**: research, visualize, quiz, update/propose spec and plan changes, and generate the mirrored report. Do not edit product code.
- **Build mode**: only after the user explicitly says to build the compiled plan, implement the approved scope and verify it.

## Required References

Read these before running the corresponding part of the workflow:

- `references/session-protocol.md`: read before orchestrating a Vision Studio run.
- `references/claude-code-usage.md`: read when running inside Claude Code, installing into a project, invoking `/vision-studio`, or using dynamic workflows/subagents.
- `references/visual-decision-modules.md`: read before creating contrast boards, feature MVP variations, tradeoff matrices, or anti-specs.
- `references/quiz-protocol.md`: read before generating quiz questions or interpreting quiz answers.
- `references/artifact-contract.md`: read before writing spec, plan, report, or run artifacts.

## Hard Rules

- Keep the user's vision above AI invention. Research agents inform the session; the user's quiz answers decide direction.
- Treat the project spec/plan as canonical. Treat `report.html` as a visual mirror of the spec/plan, not a competing source of truth.
- In Vision mode, do not edit implementation code, product logic, migrations, routes, components, tests, or configuration.
- In Vision mode, write artifacts under `.vision/runs/<run-id>/`. Update existing project specs/plans only when the target files are explicit or obvious; otherwise write `spec-patch.md` and `plan-patch.md`.
- In Claude Code, support direct invocation as `/vision-studio` when this folder is installed at `.claude/skills/vision-studio/`.
- Generate or request visuals where useful: GPT image concepts, product state images, mind maps, Mermaid/D2 diagrams, SVG exports, screenshots, and schemas.
- When a live browser surface is available, capture the actual target screenshot and use it as the design/theme reference for feature MVP variation images.
- Mark generated feature MVP images as site-context concept explorations, not as screenshots or claims about implemented UI.
- Separate every recommendation into one of four labels: `user-stated`, `inferred`, `research-backed`, or `codebase-constraint`.
- End Vision mode with an approval gate. Do not start implementation until the user later asks to build the compiled plan.

## Workflow

1. Define the decision question and target surface.
2. In Claude Code, use dynamic workflows/subagents when available; otherwise simulate each specialist as a clearly separated pass.
3. Capture current reality: relevant spec/plan files, repo structure, codebase constraints, live screenshots when available, and existing design/product context.
4. Run or simulate bounded specialist agents:
   - Product Research Agent
   - Product Design Research Agent
   - Codebase Reality Agent
   - Browser Surface Capture Agent
   - Visual Exploration Agent
   - Feature Variation Agent
   - Tradeoff Framing Agent
   - Diagram Agent
   - Quizmaster Agent
   - Spec Compiler Agent
5. Generate a research-backed vision contrast board, feature MVP variations, structural maps, tradeoff matrix, and anti-spec.
6. Quiz the user in three rounds of three high-quality targeted questions. Accept text or spoken/transcribed answers.
7. Summarize the inferred vision and ask the user to correct it before final compilation when feasible.
8. Update/propose updates to the spec and plan.
9. Generate `report.html`, the mirrored visual report that can be opened later to summon the plan, visuals, diagrams, quiz-derived principles, tradeoffs, anti-spec, and approval gate.
10. Stop and wait for explicit build approval.

## Expected Run Artifacts

Use this default structure:

```text
.vision/
  runs/
    <run-id>/
      vision-brief.md
      current-state.md
      research-digest.md
      browser-surface-capture.md
      vision-contrast-board.md
      feature-mvp-variations.md
      site-context-image-variations.md
      tradeoff-matrix.md
      anti-spec.md
      visual-rationale.md
      vision-quiz.md
      quiz-answers.md
      inferred-taste-principles.md
      decision-ledger.md
      spec-patch.md
      plan-patch.md
      approval-gate.md
      agent-handoff.md
      report.html
      screenshots/
      images/
      diagrams/
```

Use `scripts/init_vision_run.py` to create the artifact skeleton when helpful. Use `scripts/build_vision_report.py` to generate or refresh `report.html` from the run artifacts.

## Build Mode

When the user later says something like "build the plan we just compiled":

1. Re-read the latest `approval-gate.md`, `agent-handoff.md`, spec/plan patches, and mirrored report.
2. Confirm the approved scope is clear and current.
3. Implement only the approved scope.
4. Verify with tests, lint/build, and browser checks when applicable.
5. Update the report or create a follow-up implementation report showing what changed.
