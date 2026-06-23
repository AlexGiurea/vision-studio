# Vision Studio Visual Decision Modules

Use these modules after current-state capture and research, before the quiz. Their job is to make product direction visible enough for the user to choose, reject, and refine.

## Browser Surface Capture For Site-Context Images

Create `browser-surface-capture.md` in `evolve` mode when a live URL, running app, browser target, or screenshotable dashboard surface is available.

Capture the actual product surface before generating feature MVP images:

- Use the route, page, dashboard section, or UI surface named in the user's initial trigger.
- Capture one primary desktop screenshot by default.
- Capture one mobile/narrow screenshot only when responsive behavior matters.
- Prefer section-level screenshots when the feature is scoped to a specific panel, table, form, sidebar, or dashboard card.
- Record visible theme cues: typography, color palette, spacing, density, navigation, card style, buttons, data tables, empty states, and icon style.
- Store captures in `screenshots/`.

Efficiency rule: reuse the same captured screenshot and theme notes for all MVP variation images in the run. Do not recapture the browser for every image unless the user changes target surfaces.

In `scratch` mode, skip browser capture unless the user provides a design reference. Generate no-reference concept images, section variants, and diagrams instead.

## Vision Contrast Board

Create `vision-contrast-board.md`.

Show 3-5 plausible directions plus 1-2 intentionally wrong directions. The wrong directions matter because they sharpen taste and prevent vague agreement.

For each direction include:

- Direction name.
- One-sentence product promise.
- Concept image prompt.
- What the user should notice.
- Why this direction could fit.
- Why this direction could be wrong.
- Best-use scenario.
- Risk or product smell.

Do not present generated images as current UI. Label them as concept images or visual metaphors.

Useful contrast lanes:

- Lean and shippable.
- Operational command center.
- Premium professional workspace.
- Guided beginner flow.
- Automation-heavy version.
- Wrong direction: decorative, generic, overbuilt, or too autonomous.

## Feature MVP Variations

Create `feature-mvp-variations.md`.

For every recommended feature idea or new-project section, show three MVP variations. In `evolve`, when a browser screenshot exists, each variation should be generated as a site-context concept image based on the actual product screenshot and theme. In `scratch`, generate no-reference concept images that explore possible product sections, screens, schemas, or workflows.

These are still not implemented UI screenshots. They are concept images layered from the captured product context.

Default variation set:

1. Lean MVP: smallest useful version, fast to build, narrow behavior.
2. Workflow MVP: stronger end-to-end user workflow, more useful operationally.
3. Platform MVP: more ambitious foundation that could support future features.

For each variation include:

- Variation title.
- Description of what the user would experience.
- What it does.
- What it deliberately does not do.
- Site-context concept image prompt for GPT image generation, referencing the captured screenshot path and theme notes.
- Suggested mind map or schema diagram.
- Primary user value.
- Implementation complexity: low, medium, or high.
- Fit with the user's stated vision.
- Decision question: "Choose this if..."

When useful, create one Mermaid mind map per feature idea showing the three MVP variations and their tradeoffs.

Also create `site-context-image-variations.md` with:

- Source screenshot paths.
- Theme notes extracted from the actual surface.
- One image prompt per MVP variation.
- Generated image path when available.
- A visible label: "Concept image based on captured product screenshot, not implemented UI."
- Any fidelity limitations or parts the image model may have invented.

Prompt pattern:

```text
Using the provided screenshot of the actual product surface as the visual reference, create a concept image showing [variation title] added to this same dashboard. Preserve the product's existing typography feel, spacing, navigation, card style, color palette, and density. Do not redesign the whole app. Show only a plausible feature addition for vision exploration. This is a concept image, not implemented UI.
```

Scratch prompt pattern:

```text
Create a concept image for [variation title] for a new product that [product promise]. Show a plausible [dashboard/onboarding/workflow/report] section that communicates the idea clearly. Use the vision principles, target audience, and research findings, but do not imply this is an existing app screenshot. This is a concept image for product vision exploration.
```

Image count guidance:

- Default: 3 images for the top feature idea, one per MVP variation.
- Expanded: 3 images per feature idea when the user asks for broader exploration.
- If cost or time matters, generate prompts first and images only for the top-ranked feature.

## Tradeoff Matrix

Create `tradeoff-matrix.md`.

The matrix should force judgment instead of letting the session stay abstract. Use the specific feature, product surface, and research findings.

Recommended dimensions:

- Simple vs powerful.
- Guided vs flexible.
- Manual approval vs automation.
- Operational density vs visual calm.
- Fast implementation vs durable foundation.
- Existing pattern reuse vs new product surface.
- Narrow MVP vs platform foundation.

For each candidate direction or MVP variation, score or qualitatively rank the tradeoff. Add a recommendation, but keep the user's final choice as the authority.

## Anti-Spec

Create `anti-spec.md`.

The anti-spec defines what the product, feature, UI, or agent behavior must not become.

Include:

- Non-goals.
- Rejected visual directions.
- Rejected workflows.
- Features that are interesting but not now.
- Behaviors the AI/agent must not automate.
- Scope creep triggers.
- Signs the implementation has drifted from the user's vision.

The anti-spec should flow into `approval-gate.md`, `spec-patch.md`, `plan-patch.md`, and `report.html`.
