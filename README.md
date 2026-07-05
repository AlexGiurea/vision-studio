# Vision Studio

Vision Studio is a Claude Code and Codex skill for clarifying product vision before implementation.

It runs a pre-build workflow:

- capture the target browser/dashboard surface,
- run research and codebase-reality passes,
- create a vision contrast board,
- generate site-context MVP image variations,
- quiz the user with targeted questions,
- produce a tradeoff matrix and anti-spec,
- update or propose project spec and plan changes,
- generate a mirrored `report.html`,
- stop before implementation.

It prepares the battle plan. It does not build the feature until the user later asks Claude Code or Codex to build the approved plan.

## Install In A Project

From a project root, install it for Claude Code:

```powershell
git clone https://github.com/AlexGiurea/vision-studio.git .vision-studio-install
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse -Force .vision-studio-install\.claude\skills\vision-studio .claude\skills\vision-studio
Remove-Item -Recurse -Force .vision-studio-install
```

Then start Claude Code in that project and invoke:

```text
/vision-studio scratch I want to build a new platform that...
/vision-studio evolve I want to advance this project by looking at the dashboard section and clarifying what we can implement to make the platform more valuable for our target users.
/vision-studio update-spec Add this new integration, constraint, or product decision to the modular spec.
```

## Install By Asking Claude Code

In Claude Code, ask:

```text
Install the Vision Studio skill from https://github.com/AlexGiurea/vision-studio into this project at .claude/skills/vision-studio, then run /vision-studio for my next product vision prompt.
```

## Install For Codex

From PowerShell:

```powershell
git clone https://github.com/AlexGiurea/vision-studio.git .vision-studio-install
New-Item -ItemType Directory -Force "$HOME\.codex\skills" | Out-Null
Copy-Item -Recurse -Force .vision-studio-install\.claude\skills\vision-studio "$HOME\.codex\skills\vision-studio"
Remove-Item -Recurse -Force .vision-studio-install
```

Restart Codex, then invoke:

```text
Use $vision-studio scratch to refine this new product idea before building anything: ...
Use $vision-studio evolve to inspect this existing app/dashboard and clarify the next product move before implementation.
Use $vision-studio update-spec to add this decision to the canonical vision spec.
```

## Modes

- `scratch`: start from a spoken full-project vision, research the market/category, quiz the whole product direction, create `.vision/spec/vision-spec.md`, generate no-reference concept variants, and produce the mirrored report.
- `evolve`: read the existing project/spec/code, capture the live browser/dashboard section, generate site-context MVP variation images, quiz the target surface, patch `.vision/spec/vision-spec.md`, and produce the mirrored report.
- `update-spec`: add or revise modular spec context without running the full workflow.
