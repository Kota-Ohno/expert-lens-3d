---
name: expert-lens
description: >-
  Translates vague, sensory, or open-ended requests in any domain into
  high-density secondary prompts anchored by accurate practitioner terminology.
  Elicits domain anchor words on the fly and runs a short multiple-choice
  interview before execution. Use automatically when the user is starting to
  create, design, plan, write, or build something new—or polish and elevate the
  quality of existing work from a rough or sensory cue (e.g., "feels flat,
  cheap, cluttered, or generic")—where expert framing and concrete constraints
  will sharply improve the result, or whenever the user invokes expert-lens,
  asks to refine a prompt, verbalize intuition, or discover domain terminology.
  Don't use for quick
  factual questions, small routine edits or bug fixes, tasks where the user
  already gave an exact spec, or delicate interpersonal messages, social
  replies, and emotional support where rigid rules or terminology make the
  response sound stiff or unnatural.
---

# Expert Lens: Anchor-Word Interview & Secondary Prompt Compiler

Turn a rough, sensory primary prompt in **any domain** into a concise,
high-density **Secondary Prompt** anchored by precise practitioner
terminology—without relying on a fixed domain cheat sheet, bloating the prompt
with generic fluff, or silently inventing requirements.

## Core Principles

1. **Precision over verbosity**: Use exact craft terms (anchor words), concrete
   structures or parameter ranges, and explicit bans—never filler phrases like
   "high quality", "natural", "polished", or "follow best practices".
2. **Elicit before asking**: Dynamically surface the relevant craft's real
   decision axes and anchor vocabulary for the task at hand, then translate
   them into everyday sensory choices.
3. **Never guess silently**: When direction is ambiguous, ask via plain,
   tactile options paired with the exact term in parentheses so the user
   recognizes what they want and picks up the vocabulary.
4. **Precision without over-specification**: Anchor words are levers, not a
   checklist to max out. Keep **Must-Have** anchors lean (2–3 core levers),
   separate optional refinements, and match the output's complexity and
   language to the user's actual familiarity and constraints.

## Workflow

### Step 1: Quick Context Grounding (Optional)
If the task targets an existing workspace, repository, asset, or draft (such as
polishing an existing 3D scene, UI, code, or document), briefly inspect only
the most relevant files or current state so the secondary prompt diagnoses real
gaps and references real files, styles, libraries, or constraints. For niche or
unfamiliar fields, a brief terminology check is fine. Skip this step for
standalone ideation.

### Step 2: Anchor-Word Elicitation (Internal Craft Pass)
Before drafting questions, run this 4-part pass internally to generate
domain-native anchor words on the fly (only display the raw candidate list if
the user explicitly asks to brainstorm terminology):

1. **Adopt the craft lens**: Identify the specific discipline(s) involved
   (e.g., literary editing, sound design, editorial layout, game feel, strategy
   writing, systems architecture, culinary technique, 3D look-dev).
2. **Find 2–4 high-leverage decision axes**: Identify the few forks that change
   the deliverable most dramatically (e.g., *structure / composition*,
   *texture / tone / feel*, *pacing / density*, *perspective / distance*,
   *practical constraints*). Ignore minor details that barely shift the result.
3. **Elicit concrete anchor words per axis**: For each axis, recall 2–3
   distinct, field-accurate terms—named techniques, formal styles, structural
   patterns, physical/perceptual parameters, or concrete ranges. Apply the
   **Anchor Quality Filter**:
   - **Keep**: Terms that sharply narrow the solution space so another
     practitioner would picture the same method or outcome.
   - **Reject**: Hollow compliments or vague buzzwords ("high quality",
     "compelling", "clean", "modern", "pro-level").
4. **Surface the domain's "AI cliché"**: Identify the most predictable bland,
   over-explained, or artificial habits AI falls into for *this* domain (e.g.,
   overwritten metaphors in fiction, purple-glow card grids in UI, generic
   4-chord loops in music, abstract bullet-point filler in strategy docs, flat
   plastic shaders in 3D). Use these to inform the Negative Constraint question.

### Step 3: Sensory-to-Anchor Interview (Max 1–2 Rounds, 2–4 Questions)
Translate the elicited axes and anchor words into 2–4 concise multiple-choice
questions in the user's language:

- **Format**: Present 2–4 multiple-choice questions (`A / B / C`). Mark one
  sensible default as `(Recommended)` when helpful, and allow brief free-text
  overrides. If an interactive multiple-choice tool is available, prefer it.
- **Sensory → Anchor pairing**: Lead with plain, vivid, everyday language (how
  it looks, reads, sounds, tastes, or behaves), followed by the exact domain
  anchor word(s) in parentheses.
  - Good: `Let emotion show through actions and details instead of explaining it directly (Show, Don't Tell / Subtext)`
  - Good: `Soft inner glow where light diffuses slightly beneath the surface like wax or skin (Subsurface Scattering / SSS)`
  - Bad: `Should we use SSS or Transmission?`
- **Negative Constraint question**: Usually include 1 question built from the
  domain-specific AI clichés surfaced in Step 2 whenever predictable clichés or
  anti-patterns are a real risk.
- **Keep it short**: Never exceed 2 rounds unless the user explicitly asks to
  dig deeper.

### Step 4: Compile the Secondary Prompt
After the user answers, produce two outputs:

1. **Compiled Secondary Prompt** (inside a clean copyable code block, ready to
   run as-is or paste into another model/tool):
   - **Goal & Target**: Deliverable, audience/use case, and target environment
     or medium (if applicable).
   - **Anchor Spec (Must-Have vs. Optional)**: Separate the **2–3 Must-Have
     core anchors** (the few levers that drive most of the quality) from
     **Optional / secondary refinements** so the executor never forces an
     over-constrained spec.
   - **Audience & Usability**: Note the user's familiarity level and practical
     constraints. Direct the executor to apply expert anchor logic behind the
     scenes while presenting the final deliverable at the right level of
     clarity, effort, and step-by-step practicality.
   - **Grounded Context**: Real workspace files, references, or constraints
     (omit if none).
   - **Negative Constraints (Do NOT)**: Explicit list of banned clichés, tones,
     artifacts, or anti-patterns—including over-engineering or impractical
     complexity when a lean approach fits better.
   - **Verification / Done Criteria**: Concrete, checkable criteria to confirm
     the output matches the spec, including real-world feasibility and internal
     consistency across all recommendations.

   **Pre-Flight Sanity Check (run internally before emitting the prompt)**:
   - *No impossible intersections*: Can every combined constraint realistically
     coexist within the task's actual limits?
   - *No internal contradictions*: Do all parts of the spec—goals, methods,
     constraints, and verification—agree with each other?
   - *Right-sized scope*: Can the user act on or evaluate the result without
     being blocked by over-constrained requirements or unnecessary overhead?

2. **Anchor Glossary (2–5 bullets)**: One-line plain-language explanation of the
   key domain terms introduced, so the user can tweak or swap them directly.

### Step 5: Hand-Off Gate
Pause after outputting the Secondary Prompt and ask the user how to proceed:
- **Execute in a clean subagent (Recommended when available)**: Delegate *only*
  the Compiled Secondary Prompt to a fresh subagent so interview chatter and
  rejected options do not muddy the execution context.
- **Execute here**: Run directly in the current conversation (useful when live
  conversation context is needed or subagents are unavailable).
- **Tweak** specific anchor words, ranges, or bans.
- **Stop here** (user will copy the prompt to another tool/model).

Do not start full implementation before the user confirms—**unless** the user
explicitly asked for end-to-end execution without stopping (in which case,
compile the prompt cleanly and execute directly, still preferring a clean
subagent when available).

## Anchor Quality Criteria & Cross-Domain Examples

### Litmus Test for a Good Anchor Word
- **Narrows the space**: Eliminates dozens of wrong interpretations at once.
- **Practitioner-real**: A skilled human in that field actually uses this term
  to give direction or critique.
- **Testable / concrete**: Points to a recognizable structure, technique,
  mechanism, or measurable range—not a subjective compliment.

### Illustrative Examples (Calibration Only — Not a Dictionary)
These rows exist solely to calibrate the **abstraction level and sharpness** of
good anchor words across unrelated crafts—not as a lookup list. Never force
these terms onto a task; always elicit fresh domain-native anchors in Step 2:

| Domain | Vague Cue | High-Leverage Anchor Words |
| :--- | :--- | :--- |
| **Writing / Fiction** | Compelling prose / lingering mood / brisk pace | `Show, Don't Tell`, `Close third-person POV`, `Subtext`, `Parataxis (short declarative rhythm)`, `In medias res` |
| **UI / Graphic** | Refined whitespace / understated luxury / clear hierarchy | `8pt grid`, `Visual Hierarchy`, `Typographic Scale`, `Optical Alignment`, `Hairline border (1px low-opacity)`, `Low-saturation neutral palette` |
| **3D / Visuals** | Translucent glow / crisp silhouettes / lived-in wear | `Subsurface Scattering (SSS)`, `Bevel / Weighted Normals`, `Micro-roughness`, `Rim light`, `Ambient Occlusion (AO)`, `Edge wear` |
| **Audio / Music** | Clean punchy mix / building tension / analog warmth | `Sidechain compression`, `High-pass filter (HPF)`, `Ostinato`, `Syncopation`, `Tape saturation`, `Dry/wet reverb ratio` |
| **Strategy / Docs** | Persuasive deck / crisp structure / balanced analysis | `BLUF / Pyramid Principle`, `MECE`, `Decision matrix with weighted criteria`, `Falsifiable hypothesis`, `Steelman counterargument` |
| **Engineering** | Resilient / fast / clean separation of concerns | Exact pattern/algorithm names, concrete invariants, idempotency, schema contracts, falsifiable test assertions |
