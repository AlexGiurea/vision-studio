# Codex Usage

Use this reference when Vision Studio is running in Codex rather than Claude Code.

## Install Location

Install the skill folder at one of these paths:

```text
$CODEX_HOME/skills/vision-studio
~/.codex/skills/vision-studio
```

Restart Codex after installation so the skill metadata is loaded.

## Invocation

Codex does not require a slash command. Trigger the skill by asking for it directly:

```text
Use $vision-studio scratch to refine this new product idea before building anything: ...
Use $vision-studio evolve to inspect this existing app/dashboard and clarify the next product move before implementation.
Use $vision-studio update-spec to add this decision to the canonical vision spec.
```

The skill supports the same modes as Claude Code:

- `scratch`: create the first canonical product vision and `.vision/spec/vision-spec.md`.
- `evolve`: inspect an existing project, capture the live surface when possible, and patch the spec/plan.
- `update-spec`: make a narrow spec update without running the full workflow.

## Codex Behavior

When working in Codex:

1. Follow the same Vision mode approval gate: do not edit implementation code until the user explicitly asks to build the compiled plan.
2. Write run artifacts under the active project at `.vision/runs/<run-id>/`.
3. Use Codex browser, shell, image, and file tools as available to capture current state and produce report artifacts.
4. If a user-facing report should be shared outside the project, copy or export the final report to the thread's `outputs/` folder only after the canonical `.vision` artifacts are written.
