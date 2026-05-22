---
name: taki-workshop-visualizer
description: Use when turning scripts, ideas, lessons, client trainings, or creator content into a Taki Moore style workshop/storyboard with Why/What/How/Now structure, 3-5 key points, planned interaction, live implementation, and GPT-image-generated visual aids.
---

# Taki Workshop Visualizer

## Core Idea

Build the content like a repeatable episode: same workshop structure, new topic. The finished output should feel like a clear creative piece to the audience, but be assembled from a reliable backend system.

Use this skill to create:

- a read-through script with visual cues
- a visual storyboard for creator videos or client workshops
- a workshop outline with interaction points and live implementation
- image prompts for GPT image generation

## Workflow

## Prompt Framework

Every visual prompt must be built from the framework, not from decoration. Before writing the image prompt, fill this quick prompt card:

- Stage: Why, What, How, or Now.
- Point: the single idea the viewer should understand.
- Audience state: what they feel or believe before this beat.
- Model: the structure that explains the idea, such as contrast, fork, hub, flow, ladder, map, or grid.
- Metaphor: the concrete scene that makes the model memorable.
- Case/Story: the practical proof, example, or human moment that grounds it.
- Desired shift: what they should feel, know, or do after seeing it.

Then write the prompt with this shape:

`Create a [style/format] image showing [human scene] where [model] is made visible through [metaphor]. The image should make the viewer feel [desired shift] and understand [point]. Include [case/story details]. Avoid [text/logos/claims/clutter].`

Prompt quality standard:

- If the prompt does not name a model, it is underbuilt.
- If the prompt does not contain a metaphor, it will be forgettable.
- If the prompt has no audience state or desired shift, it is just illustration.
- If the prompt needs dense text inside the image to make sense, move that text into the document and simplify the image.
- If the prompt is about a public example, use an abstract scene unless likeness, logo, and claims are explicitly cleared.

### 1. Assemble Art

Start with the fixed episode structure:

- Why: make them care. Heart. Frustrations, fears, wants, aspiration, and a case study.
- What: teach the 3-5 things they need to know. Head. Key points only.
- How: show the process, checklist, template, script, worksheet, or procedure. Hands.
- Now: get them moving. Feet. Live action and next steps.

Add backstage metadata when useful:

- session/video name
- strapline
- audience/category
- cover image/metaphor
- hashtags or distribution tags
- needed assets: slides, worksheets, visual prompts, HTML widget, README, or document

### 2. Distill The Dish

Do not teach everything the speaker knows. Teach only what the audience needs to know or do to move from problem to result.

Process:

1. Dump every possible idea.
2. Remove ideas that are interesting but not necessary.
3. Group the remainder into 3 or 5 points.
4. Sequence the points.
5. Name each point with an active phrase, preferably `verb your noun`.

For each key point, capture:

- Point: the short phrase or claim.
- Model: the diagram or structural relationship.
- Metaphor: the imageable comparison.
- Case/Steps: the evidence, process, or example.
- Story: the human scene that makes it memorable.

### 3. Draw Insight

Pick one core model for the whole piece before creating visuals. Choose by shape:

- Circle: community, loops, continuity, belonging, feedback, flywheels.
- Triangle: hierarchy, funnels, priorities, three-part systems, levels.
- Square/Grid: tradeoffs, quadrants, matrices, before/after territory, stable systems.
- Timeline/Map: sequences, journeys, setup flows, branching choices.

Important: if the user asks for GPT-generated visuals, every final visual aid must be a generated bitmap image. Do not substitute SVG diagrams, CSS illustrations, stock placeholders, screenshots, or hand-drawn mockups as final visuals unless the user explicitly changes the requirement.

For GPT image model 2 workflows:

- Write one generation prompt per visual.
- Keep dense text out of the image prompt.
- Put exact labels, captions, source notes, and callouts in the document or overlay plan.
- Specify aspect ratio, style, lighting, composition, and negative prompt.
- Keep brand logos and public-company screenshots out unless the user provides assets or permission.

### 4. Plan Spontaneity

Build breath points into transitions. Use a question or activity every 7-8 minutes in a workshop, or every major beat in a video.

Good transition questions:

- After Why: "What is the hardest part of this for you?"
- After What: "Which point would change the most for you if you applied it?"
- After How: "How is this different from how you do it now?"
- Before Now: "What is the first move you can make in two minutes?"

The interaction should feel natural, but it should be planned.

### 5. Send Them Home With The Fridge Piece

The audience should leave with something made, not just notes. Define the live artifact before finalizing the outline.

Examples:

- a drafted ad
- a filmed rough take
- a three-step setup plan
- a scored audit
- a filled worksheet
- a generated visual prompt manifest

End with:

- First step: a two-minute action.
- Next step: a concrete continuation.
- Stretch step: the higher-effort version.

## Output Format

For a script or video, produce a read-through storyboard:

| Beat | Script | Visual Aid | GPT Image Prompt | Production Notes |
| --- | --- | --- | --- | --- |

Each visual aid should include:

- `image_id`
- placement in the script
- purpose
- aspect ratio
- prompt for GPT image model 2
- negative prompt
- alt text
- on-screen text or overlay copy outside the image

For a client workshop, also include:

- Why stack: 3 frustrations, 1 fear, 3 wants, 1 aspiration, 1 case study.
- What stack: 3 or 5 key points with models/metaphors.
- How stack: worksheet/template/process.
- Now stack: live activity, next three actions, and the take-home artifact.

## Quality Checks

- The piece has one clear audience and one clear outcome.
- The structure uses Why -> What -> How -> Now.
- The What section is 3 or 5 points, not a content dump.
- Every key point has a metaphor or visual angle.
- Every final visual is planned as a GPT-generated image when requested.
- At least one breath point or question appears at each major transition.
- The audience leaves with a made thing, not homework.
- Public examples are phrased as reported examples and sourced when accuracy matters.

## Reference

When you need the source rationale behind this workflow, read `taki-workshop-builder-notes.md` if it is bundled. In this repo's local skill folder, it lives at `references/taki-workshop-builder-notes.md`.
