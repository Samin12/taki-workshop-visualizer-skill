# Taki Workshop Visualizer Skill

This repo packages a reusable skill based on Taki Moore's workshop-building method and applies it to your "Why This Matters" intro script.

The skill lives at `skills/taki-workshop-visualizer/SKILL.md`. The Journey kit spec lives at `kit.md`.

Visual rule for this project: every final visual aid is designed to be generated as a bitmap image with GPT image model 2. I did not substitute diagrams, screenshots, stock images, or CSS illustrations for final visuals.

## What The Skill Internalizes

From the video and worksheet system, the reusable pattern is:

- Build every piece as Why -> What -> How -> Now.
- Start with emotional stakes: frustrations, fear, wants, aspiration, and a case study.
- Distill the teaching into 3 or 5 key points.
- Give each point a model, metaphor, case/steps, and story.
- Add planned breath points so the audience can process and interact.
- End with a "fridge piece": something the viewer or client actually makes.

## Why This Matters - Visual Read-Through

Core model: Why -> What -> How -> Now.

Fridge Piece: by the end, a non-technical creator should understand why Higgsfield + Hermes matters, see the tradeoff clearly, and feel ready to follow the setup section.

### Backstage Metadata

| Field | Working Choice |
| --- | --- |
| Session name | Why Higgsfield + Hermes Matters |
| Strapline | The faster path for non-technical creators who want agent-powered content workflows |
| Audience | Creators, coaches, small business owners, and service providers |
| Tone | Casual, clear, no technical gatekeeping |
| Cover metaphor | Fast gas station vs cheaper detour |
| Take-home artifact | A visual understanding of the convenience tradeoff and why agents unlock leverage |

### Why Stack

| Prompt | Answer |
| --- | --- |
| Frustration 1 | Agent setup feels like too many tools, accounts, servers, and decisions. |
| Frustration 2 | Non-technical creators do not want to learn MCP, memory, model routing, and local setup before making content. |
| Frustration 3 | Business owners need attention and trust now, not after weeks of tooling work. |
| Fear | People who cannot use agents will compete against people who can ship more content with less headcount. |
| Want 1 | Use a powerful agent in a few clicks. |
| Want 2 | Keep style, preferences, memory, files, and apps connected. |
| Want 3 | Package the setup as a service for other businesses. |
| Aspiration | One person can orchestrate work that used to require an entire content team. |
| Case study | Medvi is a reported example of a tiny team using AI tools and outsourced infrastructure to scale unusually fast. Phrase this carefully as a reported example, not a moral endorsement. |

### Framework Map

Each prompt is built from Taki's framework, not decoration: stage, point, model, metaphor, case/story, and desired shift.

| Visual | Stage | Point | Model | Metaphor | Case/Story | Desired Shift |
| --- | --- | --- | --- | --- | --- | --- |
| V01 | Why | Setup friction blocks normal creators. | Contrast frame | A wall between creator and studio | Non-technical owner facing tools before content | "This is why most people need a shortcut." |
| V02 | What | Higgsfield turns setup into a few-click path. | Bridge/path | A button opening a cloud studio | Platform reduces configuration work | "I can start creating faster." |
| V03 | What | Hermes remembers context so you do not restart every time. | Hub-and-spoke | Memory shelves around a workspace hub | Style, apps, files, and preferences persist | "The agent can learn my operating style." |
| V04 | What | Cheaper is not always faster. | Split-road contrast | Two gas stations | DIY detour vs assisted main-road stop | "The premium path buys speed." |
| V05 | What | Local DIY and platform speed are both valid. | Forked path | Workbench vs ready studio | Free local course versus immediate setup | "Choose based on the job, not ideology." |
| V06 | Why | Content drives attention, trust, and customers. | Flow | A content engine | Creator output becomes audience trust | "Content is business infrastructure." |
| V07 | Why | The Medvi lesson is leverage, not imitation. | Command center | Solo founder coordinating workstations | Reported AI-stack business example | "Small teams can coordinate big systems." |
| V08 | What | One operator can direct many agent roles. | Hub-and-spoke | Creative control room | AI workstations replace separate team seats | "Agents multiply operator capacity." |
| V09 | Now | Viewers can package the setup as a service. | Guided handoff | Consultant installing leverage | Service provider helps a local business | "I can help others adopt this." |
| V10 | How | Now the video moves into setup. | Step path | Desk-to-studio path | Guided setup checklist | "I am ready for the walkthrough." |

## Visual Storyboard

### V01 - The Setup Wall

Script:

Before we start building, I need to give you some context on who this is for and why this matters.

If you are like me, setting up agents, MCP servers, video models, memory, and skills is relatively easy.

But for the normal creator or business owner, it is way too much friction and too much to learn.

Visual aid:

- Placement: open on the friction problem.
- Purpose: make the audience feel the gap between technical builders and normal operators.
- Aspect ratio: 16:9.
- On-screen text outside image: "Too much setup before the work even starts."

Prompt:

Create a cinematic editorial image of a small business owner standing in front of a tall wall made of floating setup blocks labeled only with abstract icons, not readable words: servers, memory, video, tools, apps, and code. On the other side of the wall is a bright content studio with a camera, laptop, and finished social posts. The owner looks capable but overwhelmed, holding a notebook and phone. Modern realistic style, soft contrast, clean composition, no brand logos, no dense text, no UI screenshots.

Negative prompt: no readable text inside the image, no logos, no distorted hands, no scary dystopian mood, no cluttered cyberpunk interface.

Alt text: A business owner faces a wall of technical setup blocks separating them from a bright content studio.

### V02 - Few Clicks Instead Of Tooling

Script:

Recently, Higgsfield dropped something called Supercomputer, and this changed the game because it made Hermes Agent easy to use inside their platform.

That means you can use a powerful agent in just a few clicks.

Visual aid:

- Placement: introduce Higgsfield + Hermes.
- Purpose: show the platform as the shortcut through setup friction.
- Aspect ratio: 16:9.
- On-screen text outside image: "The work moves from configuration to creation."

Prompt:

Create a polished product-story image of a creator at a desk pressing a single glowing button on a clean laptop interface, while a cloud-based creative studio lights up behind the screen: calendar cards, content thumbnails, video frames, file folders, and app connector symbols as simple abstract shapes. The mood is fast, premium, and approachable. Show the setup wall from the previous scene dissolving into a simple path. No real brand logos, no readable UI text, no screenshots.

Negative prompt: no fake app logos, no dense text, no sci-fi robot face, no messy cables, no low-quality stock-photo look.

Alt text: A creator presses one button and a cloud creative studio activates behind their laptop.

### V03 - Hermes As Always-On Memory

Script:

If you do not know what Hermes Agent is, Hermes is basically an always-on AI that can remember your preferences, learn your style, use your apps, and help you create content without you explaining everything from scratch every time.

Visual aid:

- Placement: explain Hermes.
- Purpose: turn "memory, style, apps" into a concrete mental image.
- Aspect ratio: 16:9.
- On-screen text outside image: "It remembers the creative context."

Prompt:

Create a warm, high-end illustration of an always-on AI creative assistant as a luminous workspace hub, not a humanoid robot. Around the hub are four visual memory shelves: style references, brand colors, app connections, and past content, represented with icons and thumbnails but no readable text. A creator returns to the desk and the workspace already knows the visual language. Cinematic lighting, human-centered, calm, trustworthy, no brand logos.

Negative prompt: no humanoid robot, no readable text, no surveillance vibe, no creepy eyes, no branded app icons.

Alt text: A creator returns to a luminous workspace hub that remembers style, preferences, apps, and past content.

### V04 - The Two Gas Stations

Script:

I want to be clear: this is not the cheapest way to do it.

It is kind of like two gas stations. One is cheaper, but it is out of the way, takes more setup, and you have to know what you are doing. You have to fill the gas yourself and drive far out of the way.

The other one costs more, but it is right in front of you. You fill up fast, someone helps you, and you get where you are going quicker.

Visual aid:

- Placement: tradeoff metaphor.
- Purpose: make the pricing/convenience tradeoff feel fair instead of salesy.
- Aspect ratio: 16:9.
- On-screen text outside image: "Cheaper detour vs faster path."

Prompt:

Create a split-screen cinematic roadside scene. Left side: a cheaper self-serve gas station far down a winding side road with a tired driver studying a complicated map and pumping gas alone. Right side: a clean convenient station directly on the main road where an attendant helps a relaxed driver fill up quickly, with the road continuing toward a sunny destination. Make the contrast clear but not cartoonish. No readable signs, no real fuel brands, no logos.

Negative prompt: no brand names, no readable price signs, no exaggerated luxury, no unsafe driving, no text-heavy composition.

Alt text: A split road compares a cheaper distant self-serve gas station with a faster convenient station on the main route.

### V05 - DIY Path Still Exists

Script:

That is what this is. Running Hermes locally can be cheaper and more flexible, and I am making a free course on that too, so stay tuned for that.

But if you are non-technical and you just want to get moving fast, this Higgsfield + Hermes setup is a huge win.

Visual aid:

- Placement: acknowledge the alternative.
- Purpose: keep trust by showing both paths are valid.
- Aspect ratio: 16:9.
- On-screen text outside image: "DIY for control. Platform for speed."

Prompt:

Create a cinematic image of a forked creative road. One path goes to a workshop bench with open tools, manuals, code pieces, and custom parts, suggesting DIY control. The other path goes to a ready-to-use content studio with lights on and a camera ready, suggesting speed. A creator stands at the fork choosing based on their goal, not fear. Warm daylight, premium editorial style, no readable text or logos.

Negative prompt: no labels inside the image, no brand marks, no chaotic clutter, no gloomy mood, no humanoid AI robot.

Alt text: A creator stands at a fork between a DIY workbench path and a ready-to-use studio path.

### V06 - Content Creates Customers

Script:

Because content is how businesses get attention, build trust, and get customers.

Visual aid:

- Placement: zoom out to business stakes.
- Purpose: show the business engine simply.
- Aspect ratio: 16:9.
- On-screen text outside image: "Attention -> Trust -> Customers."

Prompt:

Create a clean editorial image of a small business content engine. On the left, a creator publishes short videos and posts from a laptop. In the middle, audience members gather, comment, and save content. On the right, warm customer interactions happen: booking calls, purchases, and referrals represented visually without readable text. Use a flowing path of light connecting the three stages. Modern, optimistic, professional, no logos, no dense text.

Negative prompt: no readable platform UI, no social media logos, no fake currency symbols, no crowded infographic text.

Alt text: A creator's content flows into audience trust and then into customer interactions.

### V07 - Medvi As Leverage Example

Script:

One of the clearest reported examples is Medvi. It is a GLP-1 telehealth company started by Matthew Gallagher, often discussed as an example of the one-person billion-dollar company idea. Reports say he launched it with a stack of AI tools and workflows.

The point is not that everyone should copy that business. The point is that one person can now use AI agents, outsourced infrastructure, and content systems to do work that used to require entire teams.

Visual aid:

- Placement: case study.
- Purpose: illustrate leverage while avoiding endorsement or overclaiming.
- Aspect ratio: 16:9.
- On-screen text outside image: "The lesson is leverage, not imitation."

Prompt:

Create a serious editorial image of a solo founder at a command desk coordinating many abstract business functions as floating workstations: marketing, support, analytics, fulfillment, compliance review, and creative production. Use neutral healthcare-adjacent colors without medical claims, pills, syringes, or patient imagery. The founder is small compared with the system of AI-assisted workflows around them. No real company logos, no readable text.

Negative prompt: no medical product imagery, no drug packaging, no health claims, no real logos, no fake dashboards with readable numbers, no celebrity likeness.

Alt text: A solo founder coordinates many abstract AI-assisted business workflows from one command desk.

### V08 - One Person, Many Agents

Script:

The idea I am trying to illustrate is that one person can now use AI agents to do work that used to require entire teams.

Visual aid:

- Placement: main claim.
- Purpose: make the leverage claim memorable.
- Aspect ratio: 16:9.
- On-screen text outside image: "One operator. Many roles."

Prompt:

Create a cinematic scene of one calm operator in a creative control room directing a constellation of specialized AI workstations. Each workstation is represented as a non-human tool station: editor timeline, research board, customer inbox, ad creative wall, analytics console, and publishing calendar. The operator is focused, not overwhelmed. Premium startup documentary style, realistic lighting, no robot people, no readable text, no logos.

Negative prompt: no humanoid robots, no superhero pose, no fake brand logos, no dense UI text, no chaotic sci-fi clutter.

Alt text: One operator directs multiple specialized AI workstations in a creative control room.

### V09 - Package It As A Service

Script:

That is why I am making this video. I want people with zero technical background to be able to leverage these agents and maybe even package this as a service for others who need it.

Visual aid:

- Placement: opportunity for the viewer.
- Purpose: show the viewer as a service provider, not just a consumer.
- Aspect ratio: 16:9.
- On-screen text outside image: "You can install the leverage for others."

Prompt:

Create a warm business scene of a creator-consultant helping a local business owner set up an AI content workflow on a large screen. The screen shows abstract modules for memory, apps, content, and publishing as simple shapes without readable text. The mood is practical and empowering, like a hands-on workshop. Use natural light, real people, no brand logos, no dense UI.

Negative prompt: no readable UI text, no logos, no exaggerated corporate boardroom, no robots, no fake certificates.

Alt text: A creator-consultant helps a business owner set up an AI content workflow.

### V10 - Transition Into Setup

Script:

So with that out of the way, let me show you how to set this up.

Visual aid:

- Placement: transition card.
- Purpose: move from why to how.
- Aspect ratio: 16:9.
- On-screen text outside image: "Now let's set it up."

Prompt:

Create a clean cinematic transition image of a desk prepared for a guided setup: laptop open, notebook with blank checklist lines, phone on stand, camera ready, and a clear path of small glowing steps leading from the desk into a finished content studio. No readable text, no logos, crisp practical mood, modern creator workspace.

Negative prompt: no readable checklist text, no brand logos, no clutter, no fantasy UI, no humanoid robot.

Alt text: A prepared creator desk shows a glowing path from setup steps to a finished content studio.

## Polished Script With Visual Cues

[V01]
Before we start building, I need to give you some context on who this is for and why this matters.

If you are like me, setting up agents, MCP servers, video models, memory, and skills is relatively easy.

But for a normal creator or business owner, it is too much friction and too much to learn.

[V02]
Recently, Higgsfield dropped something called Supercomputer, and this changed the game because it made Hermes Agent easy to use inside their platform.

That means you can use a powerful agent in just a few clicks.

[V03]
And if you do not know what Hermes Agent is, Hermes is basically an always-on AI that can remember your preferences, learn your style, use your apps, and help you create content without you having to explain everything from scratch every single time.

[V04]
Now, I want to be clear: this is not the cheapest way to do it.

It is kind of like two gas stations.

One is cheaper, but it is out of the way. It takes more setup, and you have to know what you are doing. You drive the detour, you figure it out, and you fill the gas yourself.

The other one costs more, but it is right in front of you. You fill up fast, someone helps you, and you get where you are going quicker.

[V05]
That is what this is.

Running Hermes locally can be cheaper and more flexible, and I am making a free course on that too, so stay tuned for that.

But if you are non-technical and you just want to get moving fast, this Higgsfield + Hermes setup is a huge win.

[V06]
Because content is how businesses get attention, build trust, and get customers.

[V07]
One of the clearest reported examples is Medvi, a GLP-1 telehealth company started by Matthew Gallagher and often discussed as an example of the one-person billion-dollar company idea.

Reports say he launched it with a stack of AI tools and workflows.

The point is not that everyone should copy that business. The point is that one person can now use AI agents, outsourced infrastructure, and content systems to do work that used to require entire teams.

[V08]
That is the idea I am trying to illustrate: one person can now use AI agents to do work that used to require a whole team.

[V09]
And that is why I am making this video.

I want people with zero technical background to be able to leverage these agents, and maybe even package this as a service for other businesses that need it.

[V10]
So with that out of the way, let me show you how to set this up.

## Now Section

Live action:

1. Generate V01-V10 with GPT image model 2 using the prompts above.
2. Place each image immediately before its matching script cue.
3. Record the intro while reading the script cue by cue.

First step: generate only V04, the gas station metaphor, and use it as the thumbnail or first storyboard test.

Next step: generate the remaining visuals in one consistent editorial style.

Stretch step: turn V01-V10 into a motion storyboard with 2-3 second camera moves per image.

## Interactive Review Widget

Open `visuals/why-this-matters-widget.html` in a browser to review the storyboard by problem, tradeoff, leverage, and action beats.

## Verification

Run:

```bash
python3 scripts/verify_storyboard.py docs/why-this-matters-visual-script.md
```

## Image Generation

The prompt manifest is in `visuals/image-prompts.json`. To generate the final image files, set `OPENAI_API_KEY` and run `scripts/generate_gpt_images.py`.

The script defaults to the requested `gpt-image-2` model identifier through `GPT_IMAGE_MODEL`. If your image host exposes a different GPT image model name, set `GPT_IMAGE_MODEL` before running it.

## Sources Checked

- Taki Moore, "How To Build A Client Workshop in 22 Minutes", YouTube, May 22, 2026: https://www.youtube.com/watch?v=p0K3GdIqNqA
- Higgsfield Supercomputer product page: https://higgsfield.ai/supercomputer-intro
- PYMNTS reporting on Medvi and Matthew Gallagher, April 3, 2026: https://www.pymnts.com/artificial-intelligence-2/2026/the-one-person-billion-dollar-company-is-here/
