---
schema: "kit/1.0"
slug: "taki-workshop-visualizer"
title: "Taki Workshop Visualizer"
summary: "Turn creator scripts or lessons into Taki-style workshop storyboards with GPT-image-ready visual aids."
version: "1.0.0"
license: "MIT"
tags:
  - "storyboard"
  - "creator-workflow"
  - "workshop-design"
  - "image-prompts"
tools:
  - "terminal"
  - "markdown"
skills:
  - "taki-workshop-visualizer"
  - "think-visualizer"
tech:
  - "markdown"
  - "html"
testedHarnesses:
  - "Codex"
model:
  provider: "openai"
  name: "gpt-5"
  hosting: "cloud agent runtime"
models:
  - role: "image-generation"
    provider: "openai"
    name: "gpt-image-2"
    hosting: "cloud API or host image tool configured by the user"
services:
  - name: "GPT image generation"
    kind: "api-service"
    role: "generate storyboard visual aids"
    setup: "Requires access to the user's requested GPT image model 2 or a compatible GPT image generation endpoint."
parameters:
  - name: "key_point_count"
    value: "3 or 5"
    description: "Taki-style workshops should distill content to three or five memorable ideas."
  - name: "state_change_interval"
    value: "7-8 minutes"
    description: "Workshop breath points should be planned at transitions or roughly every seven to eight minutes."
failures:
  - problem: "The original YouTube upload had no captions available."
    resolution: "Downloaded the audio and produced a local transcript before distilling the method."
    scope: "environment"
  - problem: "Visual aids can become diagrams or placeholders instead of generated images."
    resolution: "The skill requires one GPT image prompt per final visual and keeps exact labels outside the generated bitmap."
    scope: "general"
inputs:
  - name: "Script or workshop idea"
    description: "Raw narration, lesson, outline, or content topic to turn into a storyboard."
  - name: "Audience and goal"
    description: "Who the piece is for and what they should understand or make by the end."
outputs:
  - name: "Read-through storyboard"
    description: "A script document with visual cues, GPT image prompts, alt text, and production notes."
  - name: "Taki workshop outline"
    description: "Why/What/How/Now structure with interaction points and a live implementation artifact."
  - name: "Prompt manifest"
    description: "A generated-image checklist for GPT image model 2."
prerequisites:
  - name: "Markdown-capable editor"
    check: "Open the generated README or storyboard markdown."
  - name: "Python 3"
    check: "python3 --version"
dependencies:
  runtime:
    python: "3.9+"
  npm: {}
  cli: []
  secrets:
    - "OPENAI_API_KEY"
  kits: []
verification:
  command: "python scripts/verify_storyboard.py examples/why-this-matters-visual-script.md"
  expected: "OK message and exit code 0"
fileManifest:
  - path: "scripts/verify_storyboard.py"
    role: "validation"
    description: "Checks storyboard markdown for required structure and visual prompt coverage."
  - path: "scripts/generate_gpt_images.py"
    role: "image-generation"
    description: "Generates bitmap storyboard images from the prompt manifest when OPENAI_API_KEY is set."
  - path: "visuals/image-prompts.json"
    role: "prompt-manifest"
    description: "Prompt list for generating each visual aid as a GPT image."
  - path: "visuals/why-this-matters-widget.html"
    role: "interactive-review"
    description: "Self-contained HTML widget for reviewing the storyboard by framework beat."
selfContained: true
orgRequired: false
requiredResources: []
environment:
  runtime: "python"
  os: "any"
  platforms:
    - "GitHub README"
    - "Journey kit"
  notes: "Final image generation requires access to GPT image model 2 or the user's equivalent host image-generation tool."
  adaptationNotes: "If the image host uses a different model identifier, keep the visual rule and change only the model name in prompts and manifests."
---

# Taki Workshop Visualizer

## Goal

Turn raw creator scripts, lessons, or workshop ideas into a practical read-through storyboard that follows the Taki Moore workshop pattern: Why -> What -> How -> Now, 3-5 key points, simple visual models, planned breath points, and a live take-home artifact.

## When to Use

Use this kit when a user wants to make a video intro, client workshop, creator lesson, or business explainer easier to teach, easier to visualize, and easier to produce.

It is especially useful when the user wants visual aids generated with GPT image model 2 and needs prompts, alt text, and production notes instead of rough placeholder diagrams.

## Setup

Load the `taki-workshop-visualizer` skill before drafting the output. If the user also asks to visualize an idea, use the local visual thinking process from the available visualizer skill as the companion method.

Models:

| Role | Model | Requirement |
| --- | --- | --- |
| Reasoning | Any strong writing and planning model | Used to structure the script and prompts. |
| Visual generation | GPT image model 2 | Required when the user asks for generated image visual aids. |

The kit does not require a live codebase. The validation script is included only to verify example storyboard structure.

For image generation, set `OPENAI_API_KEY` in the environment. The generation script defaults to the user-requested `gpt-image-2` model identifier through `GPT_IMAGE_MODEL`. Change that variable if your image host exposes a different GPT image model name.

## Steps

1. Identify the audience, desired belief shift, and take-home artifact.
2. Build the Why stack: frustrations, fear, wants, aspiration, and case study.
3. Distill the What section to 3 or 5 key points.
4. Add the How section: template, checklist, setup sequence, or process.
5. Add the Now section: live action, first step, next step, and stretch step.
6. For every visual aid, write a GPT image model 2 prompt with aspect ratio, purpose, negative prompt, and alt text.
7. Keep exact labels and source notes outside the generated image.
8. Optionally generate bitmap assets from `visuals/image-prompts.json`.
9. Verify the storyboard with the included script when using the example format.

## Constraints

Do not turn the output into a generic content calendar or lecture outline. The workflow must produce a read-through storyboard or workshop outline that someone can actually use.

Do not use generated images to imply unsupported medical, financial, legal, or performance claims. When citing public business examples, phrase them as reported examples and include sources.

Do not replace GPT-generated visual aids with SVG diagrams, screenshots, stock images, or CSS illustrations when the user explicitly asks for GPT image generation.

## Safety Notes

Do not include API keys, tokens, private transcripts, downloaded copyrighted media, or private client examples in a published kit. Distill source materials into original notes and cite public links.

Generated images should avoid real logos, fake UI with readable text, public-company likenesses, drug imagery, medical claims, and impersonation of real people unless the user has rights and a clear reason.

## Inputs

The primary input is a raw script, lesson, video concept, or workshop topic. Optional inputs include audience, offer, platform, desired aspect ratios, and visual style.

## Outputs

The main output is a markdown read-through storyboard. Optional outputs include an interactive HTML review widget, a prompt manifest, and a workshop outline.

## Failures Overcome

The source YouTube video had no captions available, so the workflow was grounded by local transcription plus the creator's linked worksheet PDFs. The skill avoids shipping those raw source files and publishes only distilled guidance.

## Validation

Run:

```bash
python scripts/verify_storyboard.py examples/why-this-matters-visual-script.md
```

The expected result is an OK message confirming the example includes required structure and visual prompts.
