---
name: vision-studio
description: Pre-implementation product vision workflow for Claude Code and Codex. Use when the user wants to start a project from scratch with /vision-studio scratch or $vision-studio scratch, evolve an ongoing project with /vision-studio evolve or $vision-studio evolve, or update the modular canonical spec with /vision-studio update-spec or $vision-studio update-spec; clarify what to build before code changes; maintain .vision/spec/vision-spec.md as the source-of-truth vision/spec/plan file; capture the real browser surface for ongoing projects; run dynamic workflow/subagent research; create a vision contrast board; generate feature MVP variations with either no-reference concept images for scratch projects or site-context images from actual screenshots for ongoing projects; quiz the user about taste, workflow, scope, and desired UI/product behavior; create tradeoff matrices and anti-specs; generate a mirrored visual HTML report; or later implement only the approved plan compiled by this workflow.
---

# Vision Studio

## Purpose

Use this skill to convert a vague or early product idea into a clearer human-owned product vision, an updated modular spec/plan, and a visual mirrored HTML report before implementation.

Vision Studio has two major command modes:

- **Scratch mode**: `/vision-studio scratch ...` turns a spoken or typed full project vision into a canonical project spec, research-backed plan, no-reference visual concepts, variants, quiz-derived principles, and a mirrored report.
- **Evolve mode**: `/vision-studio evolve ...` improves an ongoing project by reading the existing spec/code, capturing the real browser/dashboard surface, creating site-context visual variants, updating the modular spec/plan, and producing the mirrored report.

It also has a focused spec maintenance path:

- **Update-spec path**: `/vision-studio update-spec ...` edits or extends `.vision/spec/vision-spec.md` with new context, decisions, third-party integrations, agent instructions, constraints, or roadmap changes.

Vision Studio has two implementation boundaries:

- **Vision mode**: research, visualize, quiz, update/propose spec and plan changes, and generate the mirrored report. Do not edit product code.
- **Build mode**: only after the user explicitly says to build the compiled plan, implement the approved scope and verify it.

## Required References

Read these before running the corresponding part of the workflow:

- `references/session-protocol.md`: read before orchestrating a Vision Studio run.
- `references/claude-code-usage.md`: read when running inside Claude Code, installing into a project, invoking `/vision-studio`, or using dynamic workflows/subagents.
- `references/codex-usage.md`: read when running inside Codex, installing into `$CODEX_HOME/skills`, or invoking the skill with `$vision-studio`.
- `references/command-modes-and-spec.md`: read before choosing `scratch`, `evolve`, or `update-spec`, and before editing the canonical spec.
- `references/visual-decision-modules.md`: read before creating contrast boards, feature MVP variations, tradeoff matrices, or anti-specs.
- `references/quiz-protocol.md`: read before generating quiz questions or interpreting quiz answers.
- `references/artifact-contract.md`: read before writing spec, plan, report, or run artifacts.

## Hard Rules

- Keep the user's vision above AI invention. Research agents inform the session; the user's quiz answers decide direction.
- Treat `.vision/spec/vision-spec.md` as the canonical modular product vision/spec/plan. Treat `report.html` as a visual mirror of that spec/plan, not a competing source of truth.
- Always create or update the canonical spec in Vision mode. If direct update is risky, write a precise `spec-patch.md` and explain where it should apply.
- In Vision mode, do not edit implementation code, product logic, migrations, routes, components, tests, or configuration.
- In Vision mode, write artifacts under `.vision/runs/<run-id>/`. Update existing project specs/plans only when the target files are explicit or obvious; otherwise write `spec-patch.md` and `plan-patch.md`.
- In Claude Code, support direct invocation as `/vision-studio` when this folder is installed at `.claude/skills/vision-studio/`.
- In Codex, support invocation as `$vision-studio` or "use the Vision Studio skill" when this folder is installed at `$CODEX_HOME/skills/vision-studio` or `~/.codex/skills/vision-studio`.
- Generate or request visuals where useful: GPT image concepts, product state images, mind maps, Mermaid/D2 diagrams, SVG exports, screenshots, and schemas.
- In `evolve`, capture the actual target screenshot and use it as the design/theme reference for feature MVP variation images when a browser surface is available.
- In `scratch`, generate concept images and section variants without claiming they match an existing product surface.
- Mark generated feature MVP images as concept explorations, not as screenshots or claims about implemented UI.
- Separate every recommendation into one of four labels: `user-stated`, `inferred`, `research-backed`, or `codebase-constraint`.
- End Vision mode with an approval gate. Do not start implementation until the user later asks to build the compiled plan.

## Workflow

1. Parse the subcommand: `scratch`, `evolve`, or `update-spec`. If omitted, infer cautiously and state the chosen mode.
2. Create or load `.vision/spec/vision-spec.md`.
3. Define the decision question, target surface, target users, value goal, and constraints.
4. In Claude Code or Codex, use dynamic workflows/subagents when available; otherwise simulate each specialist as a clearly separated pass.
5. Capture mode-specific context:
   - `scratch`: the user's full spoken project vision, market/category research, target users, platform scope, potential integrations, and initial architecture assumptions.
   - `evolve`: existing spec/plan, repo structure, codebase constraints, live browser screenshots when available, current dashboard/platform behavior, and design/product context.
6. Run or simulate bounded specialist agents:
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
7. Generate a research-backed vision contrast board, feature or section MVP variations, structural maps, tradeoff matrix, and anti-spec.
8. Quiz the user in three rounds of three high-quality targeted questions. Accept text or spoken/transcribed answers.
9. Summarize the inferred vision and ask the user to correct it before final compilation when feasible.
10. Update or patch the modular canonical spec and current plan.
11. Generate `report.html`, the mirrored visual report that can be opened later to summon the plan, visuals, diagrams, quiz-derived principles, tradeoffs, anti-spec, and approval gate.
12. Stop and wait for explicit build approval.

## Expected Run Artifacts

Use this default structure:

```text
.vision/
  spec/
    vision-spec.md
  runs/
    <run-id>/
      run-mode.md
      vision-brief.md
      canonical-spec-snapshot.md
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
      spec-update-log.md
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
