# Claude Code Usage

## Install Shape

For project-local Claude Code use, install the skill folder at:

```text
.claude/
  skills/
    vision-studio/
      SKILL.md
      references/
      scripts/
      agents/
```

When installed this way, invoke it as:

```text
/vision-studio scratch I want to build a new platform for...
/vision-studio evolve I want to advance this project by looking at the dashboard section and clarifying what we can implement to make the platform more valuable for our target users.
/vision-studio update-spec Add this integration, constraint, and product decision to the current plan.
```

The user may speak the prompt through dictation. Treat the transcribed prompt as the session brief.

## GitHub Repo Shape

For a reusable GitHub repo, prefer this package shape:

```text
.claude/
  skills/
    vision-studio/
      SKILL.md
      references/
      scripts/
      agents/
README.md
```

Users can copy `.claude/skills/vision-studio/` into any project. This keeps the actual skill clean while giving the GitHub repo a normal README.

If later packaging as a Claude Code plugin, keep this skill as the core capability and add plugin-level hooks/subagents/MCP separately. Do not merge implementation behavior into Vision mode.

## Dynamic Workflows And Subagents

When dynamic workflows or subagents are available, the Orchestrator Agent should spawn bounded specialist passes:

- Product Research Agent.
- Product Design Research Agent.
- Codebase Reality Agent.
- Browser Surface Capture Agent.
- Visual Exploration Agent.
- Feature Variation Agent.
- Tradeoff Framing Agent.
- Quizmaster Agent.
- Spec Compiler Agent.

Each agent must return a bounded artifact or section. The Orchestrator merges them into the run folder and keeps the approval boundary intact.

If dynamic workflows are not available, simulate the same agents as separated sections in the main session. Do not skip the research, visual, quiz, anti-spec, or report steps.

## Slash-Command Behavior

On `/vision-studio scratch ...`:

1. Treat the prompt as the full seed vision for a new project.
2. Create `.vision/spec/vision-spec.md` if missing.
3. Run product/design/technical research passes.
4. Generate no-reference section variants, concept images, mind maps, and schemas.
5. Quiz the user about the whole product.
6. Compile the initial modular spec, first build plan, and mirrored report.
7. Stop. Do not implement.

On `/vision-studio evolve ...`:

1. Parse the user's spoken or typed prompt into a decision question and target surface.
2. Load `.vision/spec/vision-spec.md`.
3. Create or locate `.vision/runs/<run-id>/`.
4. Capture the actual browser/dashboard surface when available.
5. Run or simulate the specialist agents.
6. Generate the contrast board, site-context MVP images/prompts, tradeoff matrix, anti-spec, and diagrams.
7. Ask the three-round quiz with targeted, product-specific questions.
8. Patch the modular spec and plan.
9. Build `report.html` as the visual mirror.
10. Stop. Do not implement.

On `/vision-studio update-spec ...`:

1. Load `.vision/spec/vision-spec.md`.
2. Identify the affected section.
3. Add or revise the modular spec without a full workflow unless the user asks for one.
4. Write `spec-update-log.md`.
5. Stop, or refresh `report.html` if requested.

## Boundary

Vision Studio is a strategy and specification skill. It prepares the battle plan. It does not build the feature.

Implementation begins only after a later user request such as:

```text
Build the plan from the latest Vision Studio approval gate.
```
