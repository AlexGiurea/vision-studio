# Command Modes And Canonical Spec

## Command Modes

Vision Studio supports two main subcommands and one spec-maintenance path:

```text
/vision-studio scratch <spoken or typed full project vision>
/vision-studio evolve <ongoing project/product surface prompt>
/vision-studio update-spec <new context, decision, integration, or plan change>
```

If the user omits the subcommand, infer cautiously:

- Use `scratch` when there is no existing project, no `.vision/spec/vision-spec.md`, or the user is describing a new app from the ground up.
- Use `evolve` when the user refers to an existing repo, dashboard, route, production surface, feature, bug, user flow, or current platform.
- Use `update-spec` when the user primarily wants to add, correct, or reorganize the canonical spec without a full research/quiz/report cycle.

State the chosen mode before proceeding.

## Scratch Mode

Use scratch mode when the user speaks a full vision for a new project.

The workflow should:

- Capture the user's raw vision as the highest-authority seed.
- Research market/category patterns, target users, workflows, competitors, and relevant third-party tools.
- Define platform surfaces, user roles, core workflows, data objects, possible integrations, agent boundaries, and MVP sequence.
- Generate no-reference concept images and section variants because there is no existing dashboard screenshot.
- Quiz the user about the whole project: product promise, audience, workflows, visual feel, automation boundaries, integrations, monetization, and MVP scope.
- Create or substantially initialize `.vision/spec/vision-spec.md`.
- Generate `report.html` as the visual mirror of the new project plan.

Scratch mode should not pretend a live product exists. Images are concept explorations, mind maps, schemas, or speculative product-state visuals.

## Evolve Mode

Use evolve mode when the user is modifying or advancing an ongoing project.

The workflow should:

- Load `.vision/spec/vision-spec.md` when present.
- Read existing project docs/specs/plans that appear authoritative.
- Inspect relevant repo files and current implementation constraints.
- Capture the real browser/dashboard/section when available.
- Generate site-context MVP variation images using the actual screenshot/theme.
- Quiz the user about the targeted product surface and how it should evolve.
- Patch the existing canonical spec rather than replacing it wholesale.
- Produce a mirrored report focused on what changed, what is approved, and what remains deferred.

Evolve mode should be more constrained than scratch mode. Existing product reality, codebase constraints, and previous decisions matter.

## Update-Spec Path

Use update-spec when the user wants to keep enriching the plan/spec over time.

The workflow should:

- Read `.vision/spec/vision-spec.md`.
- Identify the section or module being changed.
- Add new context without deleting prior decisions unless the user explicitly says something is obsolete.
- Preserve update history.
- Write a concise `spec-update-log.md`.
- Generate or refresh `report.html` if the user wants a new visual mirror.

## Canonical Spec Path

Default path:

```text
.vision/spec/vision-spec.md
```

This file is the modular source of truth for:

- Initial user vision prompt.
- Product promise.
- Target users and audiences.
- Platforms/surfaces to build.
- Core workflows.
- Feature modules.
- Data model and content model.
- Third-party apps, APIs, and integrations.
- AI/agent roles, permissions, approval gates, and automation boundaries.
- Visual/taste principles.
- Research-backed opportunities.
- Tradeoff decisions.
- Anti-spec and non-goals.
- MVP and roadmap sequence.
- Acceptance tests.
- Agent implementation instructions.
- Update history.

## Modular Update Rules

- Update sections surgically. Do not rewrite the whole spec unless initializing a new scratch project.
- Label content as `user-stated`, `inferred`, `research-backed`, or `codebase-constraint`.
- Preserve rejected and deferred ideas; move them into anti-spec or not-now sections.
- Keep implementation instructions separate from product vision.
- Keep the latest approved build scope in a clearly named section.
- Add an update-history entry after every Vision Studio run.

