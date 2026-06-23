# Vision Studio

Vision Studio is a Claude Code skill for clarifying product vision before implementation.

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

It prepares the battle plan. It does not build the feature until the user later asks Claude Code to build the approved plan.

## Install In A Project

From a project root:

```powershell
git clone https://github.com/AlexGiurea/vision-studio.git .vision-studio-install
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse -Force .vision-studio-install\.claude\skills\vision-studio .claude\skills\vision-studio
Remove-Item -Recurse -Force .vision-studio-install
```

Then start Claude Code in that project and invoke:

```text
/vision-studio I want to advance this project by looking at the dashboard section and clarifying what we can implement to make the platform more valuable for our target users.
```

## Install By Asking Claude Code

In Claude Code, ask:

```text
Install the Vision Studio skill from https://github.com/AlexGiurea/vision-studio into this project at .claude/skills/vision-studio, then run /vision-studio for my next product vision prompt.
```

