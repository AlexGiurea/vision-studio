# Vision Studio Artifact Contract

## Source Of Truth

`.vision/spec/vision-spec.md` is the canonical modular project vision/spec/plan. The HTML report is a visual mirror of that spec plus the research, quiz answers, diagrams, and visual concepts that produced the latest update.

Never let `report.html` become a hidden alternate plan. If the report shows a recommendation, the same recommendation must appear in `.vision/spec/vision-spec.md`, `spec-patch.md`, `plan-patch.md`, or the updated project spec/plan.

## Default Run Directory

Use:

```text
.vision/spec/vision-spec.md
.vision/runs/<yyyy-mm-dd-hhmm>-<slug>/
```

Create:

```text
screenshots/
images/
diagrams/
research/
```

## Required Files

- `vision-brief.md`: decision question, target surface, constraints.
- `run-mode.md`: `scratch`, `evolve`, or `update-spec`.
- `canonical-spec-snapshot.md`: current spec snapshot or summary before/after the run.
- `current-state.md`: current product and codebase reality.
- `research-digest.md`: product/design/codebase research.
- `browser-surface-capture.md`: captured product screenshots, target URL/viewport, visible theme notes, and limitations.
- `vision-contrast-board.md`: plausible product directions plus wrong directions.
- `feature-mvp-variations.md`: three concept-backed MVP variations per recommended feature idea.
- `site-context-image-variations.md`: screenshot-based concept image prompts/assets for MVP variations.
- `tradeoff-matrix.md`: explicit tradeoffs across candidate directions or MVP variations.
- `anti-spec.md`: non-goals, rejected directions, and scope boundaries.
- `visual-rationale.md`: visual directions, generated image prompts, image notes, rejected directions.
- `vision-quiz.md`: question rounds and why they were asked.
- `quiz-answers.md`: user's answers.
- `inferred-taste-principles.md`: interpreted vision principles.
- `decision-ledger.md`: chosen, rejected, deferred, and unresolved decisions.
- `spec-patch.md`: proposed or applied project spec update.
- `spec-update-log.md`: modular spec changes made or proposed by this run.
- `plan-patch.md`: proposed or applied implementation plan update.
- `approval-gate.md`: exact scope that can be built later.
- `agent-handoff.md`: implementation instructions for the future build phase.
- `report.html`: mirrored visual report.

## Mirrored HTML Report Requirements

The report must include:

- Title, run date, project, target surface, and decision question.
- Command mode and canonical spec status.
- A "Spec Mirror" section showing the current spec/plan update.
- A "Canonical Spec Snapshot" section.
- A "Browser Surface Capture" section showing the real source screenshots and theme notes.
- A "Vision Contrast Board" section showing candidate directions and wrong directions.
- A "Feature MVP Variations" section showing three variations per recommended feature idea.
- A "Site-Context Image Variations" section showing concept images generated from the actual product screenshot/theme.
- A "Tradeoff Matrix" section.
- An "Anti-Spec" section showing non-goals and rejected scope.
- A "Vision Quiz" section showing questions, answers, and inferred principles.
- A "Research Signals" section.
- A "Visual Board" section with generated images, image prompts, screenshots, or placeholders.
- A "Source Screenshots" section.
- A "Mind Maps And Schemas" section with Mermaid/D2 source and SVG/PNG outputs when available.
- An "Approval Gate" section with exact build scope and deferred items.

The report should be useful when summoned later without rereading the entire chat.

## Visual Assets

Use image generation when the user asks for visual exploration or when visual clarity would materially improve the decision. Store generated or referenced images in `images/`. Record the prompt and purpose in `visual-rationale.md`, `vision-contrast-board.md`, `feature-mvp-variations.md`, or `site-context-image-variations.md`.

Feature MVP variation images should use the captured product screenshot as the style and layout reference whenever available. They must be labeled as site-context concept images. They must not imply the feature already exists in the product.

Store source browser screenshots in `screenshots/`, not `images/`, so the report can separate real captured UI from generated concept images.

Use Mermaid or D2 for:

- Mind maps.
- Opportunity trees.
- User journey maps.
- System workflows.
- Agent orchestration maps.
- Data or approval flow schemas.

Store diagram source in `diagrams/` and rendered SVG/PNG files when available.

## Approval Gate

`approval-gate.md` must include:

- Approved build scope.
- Explicitly rejected scope.
- Deferred ideas.
- Anti-spec boundaries.
- Files or surfaces likely affected.
- Acceptance tests.
- Verification plan.
- Remaining open questions.

Implementation may start only after the user explicitly asks to build from this gate.

## Canonical Spec Minimum Sections

The canonical spec should include:

- Source vision and update history.
- Product promise and target users.
- Platforms, surfaces, and third-party integrations.
- Core workflows and feature modules.
- Data/content model.
- AI/agent roles, instructions, permissions, and approval gates.
- Visual/taste principles.
- Research-backed opportunities.
- Tradeoffs and decisions.
- Anti-spec, non-goals, and deferred ideas.
- MVP plan, roadmap, acceptance tests, and build handoff.
