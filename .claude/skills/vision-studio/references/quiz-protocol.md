# Vision Studio Quiz Protocol

## Purpose

Use the quiz to refine the user's product vision, taste, judgment, scope, and desired behavior. The quiz is not a survey. It is a thinking instrument.

The questions must be high-quality and targeted. A good Vision Studio quiz should feel like it was written after studying the selected mode, actual project or new-project concept, dashboard screenshot when present, codebase when present, target users, and research output.

## Default Shape

Ask three rounds of three questions:

1. Direction and taste.
2. Workflow and behavior.
3. Scope and tradeoffs.

Ask all three questions in a round together. After each user response, summarize the inferred principles and ask for correction when the interpretation is uncertain.

## Question Quality Rules

- Ask questions grounded in current product context, research findings, screenshots, or codebase reality.
- Use the command mode, captured browser screenshot when present, concept/MVP variation images, vision contrast board, feature MVP variations, tradeoff matrix, and anti-spec to make questions specific.
- Prefer concrete alternatives over vague preference questions.
- Ask about specific surfaces: dashboard panels, onboarding steps, approval flows, empty states, AI controls, tables, forms, report views, or navigation.
- Force tradeoffs: simple vs powerful, guided vs flexible, automated vs approval-gated, operational vs expressive, now vs later.
- Avoid generic questions that could apply to any product.
- Use the user's target audience and value goal in the question wording.
- Ask at least one question that helps choose between the three MVP variation images, whether they are no-reference scratch concepts or site-context evolve concepts.

In `scratch`, quiz the whole product: product promise, target audience, core workflow, platform surfaces, integrations, automation boundaries, visual direction, and first MVP.

In `evolve`, quiz the targeted surface/change: current pain, dashboard behavior, feature variation choice, scope, acceptance tests, and what should remain unchanged.

## Round 1: Direction And Taste

Goal: clarify what the product should feel like and what directions are wrong.

Example questions:

- Which contrast-board direction feels closest: operational command center, lightweight user tool, premium professional workspace, guided beginner flow, or another direction?
- What should the user understand or feel within the first 10 seconds on this surface?
- Which screenshot-based concept image, MVP variation, or workflow direction should be rejected, and why?

## Round 2: Workflow And Behavior

Goal: clarify how the product should behave.

Example questions:

- What exact user action, decision, or repeated workflow should this feature make easier?
- Where should the product guide the user strongly, and where should it stay flexible?
- What should the AI/agent do automatically, and what should always require approval?

## Round 3: Scope And Tradeoffs

Goal: clarify what should be built now and what should wait.

Example questions:

- What would make the next implementation feel meaningfully better without becoming too large?
- Which idea is interesting but should not be built yet?
- Complete this acceptance test: "I will know this worked when..."

## Answer Processing

For every answer, extract:

- `user-stated`: direct statements from the user.
- `inferred`: cautious interpretation of what the user likely values.
- `non-negotiable`: hard requirements or boundaries.
- `interesting-but-not-now`: explicitly deferred ideas.
- `acceptance-test`: plain-language success checks.
- `anti-spec`: things the feature must not become.
- `site-context-choice`: the screenshot-based concept image or variation the user prefers.

Do not treat an inference as a requirement unless the user confirms it or it is directly supported by repeated answers.

## Output Artifacts

Write:

- `vision-quiz.md`: questions asked and why they were asked.
- `quiz-answers.md`: the user's answers.
- `inferred-taste-principles.md`: interpreted principles with confidence notes.
- `non-negotiables.md`: hard product boundaries.
- `interesting-but-not-now.md`: deferred ideas.
- `plain-language-acceptance-tests.md`: user-facing success criteria.
