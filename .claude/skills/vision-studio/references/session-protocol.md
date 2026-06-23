# Vision Studio Session Protocol

## Trigger Shape

Use this protocol for prompts such as:

- "Run Vision Studio for this repo."
- "/vision-studio scratch I want to build..."
- "/vision-studio evolve I want to advance this dashboard..."
- "/vision-studio update-spec Add this integration and constraint to the plan..."
- "/vision-studio I want to advance this project by looking at the dashboard section..."
- "Before we build this feature, quiz me and update the plan."
- "I want to add something to this dashboard section; clarify the vision first."
- "Generate the mirrored HTML report for this feature vision."
- "Summon the vision report and update it from my new answers."

## Orchestrator Responsibility

The Orchestrator Agent owns the run. It keeps the decision question visible, delegates bounded work, merges outputs, and prevents implementation from starting early.

In Claude Code, read `claude-code-usage.md` first. Read `command-modes-and-spec.md` before selecting the command mode. If dynamic workflows or real subagent tools are available, use them for independent bounded passes. If not, simulate each specialist as a separated analysis section and write the output artifact as if produced by that role.

## Phase 1: Mode, Intent, And Decision Question

Capture:

- Mode: `scratch`, `evolve`, or `update-spec`.
- Project name and repo root.
- Raw spoken/typed vision prompt.
- Feature idea, target surface, or full new project concept.
- Specific codebase section, route, dashboard area, workflow, UI surface, or, in scratch mode, proposed platform surface.
- Desired product/business/user outcome.
- Constraints and protected areas.
- Whether there is an existing project spec, plan, or constitution.

Create or load `.vision/spec/vision-spec.md`. Write `run-mode.md` and `vision-brief.md` with a one-sentence decision question.

## Phase 2: Current Reality Capture

Gather mode-specific context.

For `scratch`:

- Raw full project vision.
- Target users and user jobs.
- Market/category examples.
- Platform surfaces and likely modules.
- Third-party tools, APIs, apps, or infrastructure that could support the product.
- Initial technical assumptions, if known.

For `evolve`:

- Existing spec/plan docs.
- Relevant code files and route/component structure.
- Existing UI screenshots, if a live app URL or browser target is available.
- Current UX/workflow behavior.
- Known technical constraints.

When in `evolve` and a live app/browser target is available, run the Browser Surface Capture Agent:

- Capture the exact route, dashboard section, or UI surface named in the user's trigger prompt.
- Prefer one primary desktop screenshot and, if relevant, one mobile/narrow screenshot.
- Capture focused screenshots of the target section when possible instead of full-page screenshots that bury the relevant area.
- Store source screenshots in `screenshots/`.
- Write `browser-surface-capture.md` with URL, viewport, target section, screenshot paths, visible design cues, theme notes, and limitations.

For `scratch`, do not require browser capture. Use no-reference concept images, architecture diagrams, section variants, and mind maps.

Write `current-state.md` and `canonical-spec-snapshot.md`. Include screenshot paths and diagram placeholders when useful.

## Phase 3: Research Agents

Run or simulate:

- Product Research Agent: market/category examples, competitors, user expectations, product patterns, and opportunity framing.
- Product Design Research Agent: UX conventions, layout patterns, visual direction, interaction models, and design-system implications.
- Codebase Reality Agent: what exists, likely implementation paths, hard constraints, easy wins, risks, and affected files.

In `scratch`, the Codebase Reality Agent should inspect any existing repo skeleton if present, but otherwise report greenfield constraints and recommended starting architecture rather than pretending implementation exists.

Write `research-digest.md` with sections for `research-backed`, `inferred`, and `codebase-constraint` findings.

## Phase 4: Visual And Structural Exploration

Read `visual-decision-modules.md`.

Create:

- GPT-image-ready prompts for concept visuals.
- Generated product state images when image generation is available.
- In `scratch`: no-reference platform section variants and concept images.
- In `evolve`: site-context feature MVP variation prompts/images based on the captured browser screenshot and actual product theme.
- Mind maps, schemas, opportunity trees, and journey maps using Mermaid or D2.
- SVG/PNG diagram exports when tooling is available.
- A short "wrong direction" section to sharpen taste.
- A vision contrast board with plausible directions and wrong directions.
- Three feature MVP variations for each recommended feature idea.
- A tradeoff matrix for the candidate directions or MVP variations.
- An anti-spec that captures non-goals and rejected directions.

Write `visual-rationale.md`, `vision-contrast-board.md`, `feature-mvp-variations.md`, `site-context-image-variations.md`, `tradeoff-matrix.md`, and `anti-spec.md`. In scratch mode, `site-context-image-variations.md` should explain that no reference screenshot exists and list no-reference variation prompts. Store screenshots under `screenshots/`, generated images under `images/`, and diagrams under `diagrams/`.

## Phase 5: Product Vision Quiz

Use `quiz-protocol.md`. Quiz only after enough context exists to ask useful, specific questions. Default to three rounds of three questions.

Questions must be targeted to the user's initial prompt, selected mode, current product surface or new product concept, research findings, browser screenshot when present, contrast board, MVP variations, tradeoff matrix, and anti-spec. Avoid generic product-manager questions.

Write `vision-quiz.md`, `quiz-answers.md`, `inferred-taste-principles.md`, and `decision-ledger.md`.

## Phase 6: Spec And Plan Mirror

Compile the user's answers and research into the modular canonical spec:

- `spec-patch.md`: proposed or applied spec update.
- `spec-update-log.md`: what changed in the canonical spec and why.
- `plan-patch.md`: proposed or applied implementation plan update.
- `approval-gate.md`: exact scope that may be implemented later.
- `agent-handoff.md`: concise instructions for the future build agent.

If `.vision/spec/vision-spec.md` is missing, create it. If it exists, patch it modularly. If direct update is risky, leave a precise `spec-patch.md` and explain the exact target section.

Spec/plan updates must reflect the user's quiz-derived judgment, not only the agents' recommendations.

## Phase 7: Mirrored HTML Report

Build `report.html` as the visual mirror of the spec and plan. It should include:

- Decision question.
- Command mode.
- Canonical spec snapshot/update summary.
- Current state summary.
- Research digest.
- Browser surface capture.
- Vision contrast board.
- Feature MVP variations and site-context concept image prompts/assets.
- Tradeoff matrix.
- Anti-spec and non-goals.
- Quiz questions and answers.
- Inferred product principles.
- Visual concepts and image prompts/assets.
- Source browser screenshots.
- Mind maps, schemas, diagrams, and SVGs.
- Spec/plan patch summary.
- Approval gate and future build handoff.

The report must not introduce new scope not present in the spec/plan artifacts.

## Phase 8: Stop

End Vision mode with a concise summary and the report path. Do not implement until the user explicitly asks to build the compiled plan.
