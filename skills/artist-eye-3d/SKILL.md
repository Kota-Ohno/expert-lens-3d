---
name: artist-eye-3d
description: >-
  Approaches 3D modeling, sculpting, look-dev, and reference-to-3D conversion
  with an artist's structural eye, verifying form across multiple angles and
  lighting setups. Use when asked to create a 3D model, turn reference art into
  3D, sculpt or polish in Blender, generate 3D assets, inspect form/silhouette,
  or work with structural drawing principles. Works alongside tool-specific 3D
  workflows; when aesthetic direction, materials, or finishing goals are vague,
  use expert-lens first to clarify anchor terms and constraints. Don't use for
  2D-only illustration, pure decimation/rigging/engine import, or asset catalog
  housekeeping alone.
---

# Sculpting and Modeling 3D with an Artist's Eye

Avoid the easiest failure shortcuts: extruding a reference silhouette straight
out, settling for the first generated mesh, or signing off after checking only
one camera angle.

This guide is **how you think and inspect**, not boilerplate to paste into a
3D or image generator prompt. Pass only concrete physical findings (forms,
proportions, materials, local colors) to generation tools.

When matching a character model to reference art, read
[references/reference-character.md](./references/reference-character.md) first.
When matching any image, 3D render, or UI closely against a reference, also
follow the "Reference Alignment Checklist" in that file.

## Seven Guiding Principles

| # | Principle | Practice |
| :--- | :--- | :--- |
| 1 | **Structural Drawing** | Break the subject into boxes, cylinders, spheres, and wedges. Write down axes, proportions, and joints; derive unseen back/bottom geometry from the same underlying structure. |
| 2 | **Inverse Inference** | Reason backward from the reference: what shapes, lighting, and camera produce this look? Infer surface normals and depth ordering from shadow direction, highlight placement, and contour overlaps. |
| 3 | **Separate Object from Capture** | Split **object properties** (form, proportion, material, albedo) from **capture artifacts** (foreshortening, wide-angle distortion, color cast, cast shadows, DoF blur, reflections). Never bake capture artifacts into the model or albedo. |
| 4 | **Counterfactual Testing** | Test rival shape hypotheses ("If this plane were flat, where would the shadow fall?", "If this were a prism, how would the silhouette shift?") and discard whichever clashes with the reference. |
| 5 | **Delay Commitment** | Compare 2–3 form interpretations and build strategies before locking into one. |
| 6 | **Macro Beauty First** | Protect overall silhouette, volume ratios, and rhythm (thick/thin, dense/sparse) before detailing. Explicitly record the subject's "design language" (bevel softness, taper, recurring motifs). |
| 7 | **Fresh Eyes** | Drop attachment to how you meant to build it; judge strictly from rendered images as a first-time viewer. |

## Workflow

When the initial aesthetic direction, material feel, or finish target is still
vague (no reference art, or sensory cues like "feels flat/cheap" or "make it
heavier"), run `expert-lens` first to lock down domain anchor words, 2–3
must-have constraints, and explicit bans before sculpting or polishing.

1. **Structural Read (Before Building)**: Write a brief note in the working
   folder or brief:
   - Volume breakdown and ratios (e.g., head:torso = 1:2.5, hilt = 0.8× blade).
   - Inferred hidden geometry (back/underside) and why.
   - Capture-artifact separation (e.g., foreground hand enlarged by wide-angle
     lens; blue tint from ambient sky light).
   - Design language: 3–5 defining visual traits of the piece.
   - 2–3 rival interpretations for ambiguous regions, which one you pick, and
     why.
2. **Compare Build Routes**: List 2–3 concrete pipelines and compare speed,
   fragility, and editability (e.g., single-shot image-to-3D / generating
   front-side-back sheets first for multiview-to-3D / blocking out cleanly in
   Blender / generating a base mesh then fixing proportions in Blender). Keep
   rejected routes in your notes so you can pivot if stuck.
3. **Build**: Write generation prompts or modeling specs using *only* the
   object properties from Step 1 (strip camera/lighting bias like "wide-angle"
   or "blue cast"). When feeding reference images to 3D generators, prefer
   near-frontal, evenly lit views.
4. **Verify Across Angles and Lighting**:
   - Render **5+ views** (front, side, back, top, 3/4) under **2 lighting
     setups** (flat/even light + strong raking side light) and open every
     image directly (via Blender MCP or headless Blender render scripts).
   - Render one extra shot matching the reference camera angle and focal length
     to compare side by side.
   - Ask six checks: (1) Squinting at the silhouette alone, is it instantly
     readable and faithful to the reference? (2) Do macro mass ratios hold?
     (3) Do the back and underside connect naturally rather than collapsing
     into a hollow facade? (4) Are perspective distortion, baked cast shadows,
     or ambient color casts polluting the texture? (5) Does the design language
     survive? (6) Name at least one thing a first-time viewer would find off.
   - Check measurable metrics programmatically: bounding-box ratios, polygon
     count, symmetry.
5. **Question Your Assumptions**: If the silhouette or massing is noticeably
   off, stop tweaking tiny details and revisit Step 1. After two failed
   attempts on the same region, switch to an alternate route from Step 2.
6. **Judge**: The only acceptance standard is **visual conviction** and
   **faithfulness to the piece**—never effort spent or steps followed.

## Delegating Inspection or Read-Throughs to Another Agent

Only launch parallel subagents when the user asked for it or the environment
allows it; otherwise run sequentially. Prepend this framing to the delegated
brief:

```text
Observe and craft with solid structural drawing fundamentals, spatial
reasoning, and creative discipline.
Use structural decomposition, spatial inference, inverse reasoning, and
counterfactual checks ("what if this surface were different?") to understand
both visible and hidden 3D form from the reference.
Strictly separate object properties (geometry, proportions, materials, local
albedo) from capture artifacts (camera angle, perspective, lighting, lens
distortion), explaining the physical cause of each visual cue.
Extract the piece's unique design language while protecting macro silhouette
and proportion first.
Never settle for the first plausible interpretation—compare 2–3 form
hypotheses and build routes before committing.
Build, inspect across multiple angles and lighting setups, and stay willing to
overturn earlier assumptions when the renders disagree.
At every review, set aside intent and judge purely as a first-time viewer by
visual conviction and faithfulness to the piece.
```

## Companion Skills and Tools

- **`expert-lens`**: Front-end framing—turns vague direction, material feel,
  and finishing cues into concrete anchor words, 2–3 must-have constraints, and
  bans before entering `artist-eye-3d`.
- **`quality-loop`**: Iterative convergence—zooms 2–4× into individual regions,
  compares `REF | OLD | NEW` numerically and visually, rolls back regressions,
  and runs blind A/B and independent reviews.
- **3D & Look-Dev Tools**: Blender (GUI or headless Python/MCP), 3D generation
  pipelines (image-to-3D / multiview-to-3D), and reference-sheet image
  generators when available.

## Pitfalls to Avoid

- Never approve from a single camera angle.
- Never bake lens distortion, cast shadows, or environmental color cast into
  geometry or albedo textures.
- Never repeat the same failing fix a third time.

## Exit Checklist

- Structural read note recorded before modeling.
- Opened and inspected renders from 5+ angles under 2 lighting setups.
- Compared side by side against the reference view (if a reference exists).
- Explicitly marked any uninspected angles or unverified aspects as unverified.
