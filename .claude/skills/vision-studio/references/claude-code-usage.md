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
/vision-studio I want to advance this project by looking at the dashboard section and clarifying what we can implement to make the platform more valuable for our target users.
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

On `/vision-studio ...`:

1. Parse the user's spoken or typed prompt into a decision question and target surface.
2. Create or locate `.vision/runs/<run-id>/`.
3. Capture the actual browser/dashboard surface when available.
4. Run or simulate the specialist agents.
5. Generate the contrast board, site-context MVP images/prompts, tradeoff matrix, anti-spec, and diagrams.
6. Ask the three-round quiz with targeted, product-specific questions.
7. Update or propose updates to the spec and plan.
8. Build `report.html` as the visual mirror.
9. Stop. Do not implement.

## Boundary

Vision Studio is a strategy and specification skill. It prepares the battle plan. It does not build the feature.

Implementation begins only after a later user request such as:

```text
Build the plan from the latest Vision Studio approval gate.
```
