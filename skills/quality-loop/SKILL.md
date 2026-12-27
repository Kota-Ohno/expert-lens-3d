---
name: quality-loop
description: >-
  Iterative quality convergence workflow for deliverables with a reference,
  acceptance criteria, or target score (3D models, illustrations, UI, video,
  writing, architecture, code): build -> zoom in -> fix worst defect ->
  compare before/after -> inspect and score with independent blind eyes across
  multiple rounds until passing. Use when asked to match a reference closely,
  raise fidelity/likeness, iterate until a target score (e.g. 90+), break out
  of a quality plateau, or run blind before/after comparisons. Don't use for
  one-off small fixes, simple bug fixes where a test pass suffices, casual
  feedback-only reviews, or single-shot creation without a target or reference.
  Pair with domain skills (such as artist-eye-3d) for how to craft, and use
  expert-lens up front (or on a plateau) whenever goals or acceptance criteria
  are still vague or sensory.
---

# Iterative Quality Convergence Loop

This loop prevents three classic failure modes: **stopping when you think it's
done**, **breaking one region while fixing another**, and **inflated or noisy
self-scoring**. Whenever user instructions or project conventions conflict with
this guide, defer to the project or user.

## 0. Right-Size the Loop

When unsure, start smaller and scale up only if needed.

| Scope | Steps to Run | Independent Eyes |
| :--- | :--- | :--- |
| **Small** (fully visible at once; ≤ ~10 defects) | Steps 1–3, up to 2 rounds (checklist can stay lightweight) | None; run the "Self-Inspection" checklist at the end |
| **Medium** (solo build, but blind spots are likely) | Steps 1–4 | 1 blind critic pass; blind A/B only when unsure and at final sign-off |
| **Large** or explicit target score (e.g. "90+") | Steps 1–5 (add Step 6 if independent parts can run in parallel) | Blind critic + independent grader |

If subagents are unavailable or disallowed, run inspection/grading in a fresh
conversation. If even that isn't possible, self-inspect and clearly note in the
final report that inspection was **not independent**.

## 1. Lock Conditions Before Editing

For medium or larger tasks, write down these five items before touching the
deliverable:

- **Reference**: Always inspect the original reference file directly—never
  replace it with a text summary. Resolve conflicts between multiple references
  up front and set priority order. If there is no visual reference, a concrete
  acceptance checklist serves as the reference.
- **Pass Criteria**: Write observable conditions—not "looks clean", but e.g.
  "no stair-stepping on silhouettes when zoomed 4×".
- **Do-Not-Change vs. Intentional Deviations**: List what must stay untouched
  and what intentionally differs from the reference.
- **Stop Condition**: Maximum rounds or time cap. At the cap, deliver the best
  version plus a clear list of remaining gaps.
- **Fixed Comparison Setup**: Lock camera angles, resolution, lighting,
  viewport width, or test inputs. Changing capture settings makes real gains
  indistinguishable from viewing changes.

When there is no reference—or when pass criteria and polish axes are still
vague/sensory ("feels cheap", "make it more refined")—run `expert-lens` before
starting the loop to lock down domain anchor words, 2–3 must-have constraints,
and bans (`expert-lens` defines the target; `quality-loop` drives convergence).

## 2. One Fix Round

1. **First round: rough end-to-end pass.** Fix major structural gaps together
   so the full piece exists before micro-polishing.
2. Render/export under the locked setup and place side by side with the
   reference. Inspect high-blind-spot regions first:
   - **3D**: profile, back, and 3/4 views
   - **2D art**: silhouettes, overlapping seams, small props
   - **UI**: narrow viewports, long text, empty/edge states
   - **Writing**: missing key points, facts/numbers/dates, stale text, clear
     reader action
   - **Code**: boundary inputs, failure paths, real execution output
3. **Crop at native resolution and zoom 2–4×.** Never crop from a downscaled
   thumbnail.
4. **From round 2 onward, fix the single worst defect at a time.** Bundling
   multiple tweaks hides which edit helped and which hurt.
5. Isolate root causes before editing: disable color, outlines, or individual
   parts one by one to pinpoint what causes the flaw.
6. Export under the exact same setup and place **`REF | OLD | NEW`** side by
   side.
7. **Keep only clean wins.** If the target region improved and *nothing else
   regressed*, keep it; if anything regressed, roll back. Preserve each round's
   artifact—the latest version is not always the best.

After two failed attempts with the same approach, stop trying a third time—
re-diagnose the root cause or switch build methods. Whenever a gap is
measurable numerically, let a script search for parameters instead of eyeballing.

## 3. Cut Down Blind Spots

- Never treat "no differences noticed" as proof of match—vision models miss
  subtle pixel and silhouette differences frequently.
- Combine **eyes + numbers**. Check not just averages but **worst-case
  outliers**. Good numbers with bad visuals still fail.
- For images, use [scripts/compare.py](./scripts/compare.py) (requires Python,
  Pillow, and NumPy) to generate nearest-neighbor zoomed `REF | OLD | NEW`
  strips, numeric diffs, and top hotspot crop boxes automatically:
  ```bash
  python <skill-dir>/scripts/compare.py --ref ref.png --old before.png --new after.png --box 400,300,200,160 --scale 4 --out cmp.png
  ```
  Adding `--bg 255,255,255` also computes silhouette IoU and max outer-edge
  pixel offset (note: outer-edge offset is sensitive to single stray pixels and
  does not measure interior holes, so always read IoU and the visual strip
  together).
- For writing, key-point verification acts as the "numbers"; for code, real
  tests and execution logs do.
- Motion, audio, and tactile feel require human inspection—flag them honestly
  as unverified by automation.

**Self-Inspection Checklist**: Set aside your build notes, reopen the reference
fresh, and check: (1) verify every pass criterion directly on the artifact with
exact locations, (2) check every blind-spot zone from Step 2, (3) confirm no
protected region changed, (4) deliberately find at least one remaining weakness.

## 4. Independent Blind Critique

Treat any version you consider "done" as a draft and hand it to an independent
reviewer with zero shared history:

- **Pass**: reference (or pass criteria), artifact, reference priority order,
  intentional deviations.
- **Withhold**: how you built it, effort spent, prior feedback, prior scores.
- Ask for **defects only—no scores**, ranked largest first with exact
  locations.
- Verify every critique against the actual artifact before acting on it.
- When torn between old and new—and always before final sign-off—run **3+
  blind A/B comparisons**, swapping A/B order each round with neutral filenames.
  Discard any version that loses.

## 5. Independent Scoring (When Gated by a Target Score)

Lock rubric axes, weights, repeat count, aggregation method (median), and pass
threshold up front—never move goalposts mid-run.

- **Withhold from graders**: target score, previous score, round number, and
  maker explanations. Keep filenames and folders neutral.
- **Require evidence**: every deduction must cite location, gap vs. reference,
  and fixed state; unseen regions must be labeled "unknown".
- **Calibrate the rubric first**: run the grader blind on (a) the reference
  itself (or a known-passing exemplar) and (b) a deliberately broken version.
  If (a) doesn't score near-perfect and (b) doesn't drop clearly with accurate
  critique, rewrite the rubric before grading real work.
- **Never trust a single score**: scores jitter. Use un-scored critiques on
  intermediate rounds (or identical repeat counts); for pass/fail decisions,
  run **3+ fresh-context grading passes** and report the median and range.
- **Don't equate headcount with independent evidence**: diverse personas widen
  coverage, but same-family models share blind spots. Combine automated metrics,
  tests, cross-model checks, and human eyes.
- **Never massage scores**: never lower the bar or cherry-pick lenient graders.

**Spotting a Plateau**: If median score improvement stays within the grading
jitter band for 2 consecutive rounds, stop polishing the same way and switch to
one of: (1) re-diagnose root causes (if your framing feels stuck or vague, run
`expert-lens` to re-anchor on sharper domain terms and constraints), (2) rebuild
the largest flawed component with a different method, or (3) start a fresh
conversation carrying only the best version and remaining gaps.

## 6. Parallel Specialists (Large Jobs Only)

- Split **only truly independent parts**—give each worker isolated files or
  workspaces so edits never collide.
- Lock the base artifact and comparison harness solo first, start with 3–5
  workers, and assign extra help only where the largest gaps remain.
- Assume zero shared context: hand each worker exact goals, reference paths,
  editable scope, verification command, and expected report format.
- Treat warnings from other agents as signals to verify—not hard rules—except
  irreversible actions, which always require confirmation.
- Use **one integrator**. Pull in one change at a time, inspect the full piece
  each time, roll back regressions, and verify every "done" claim directly.

## 7. Final Report

Always report four things honestly:
1. Final status (passed vs. fell short).
2. Score / metric trajectory (note explicitly if the rubric changed—scores
   before and after are not comparable).
3. Remaining gaps and anything unverified.
4. If stopped short of the goal: what was tried and which check failed.

## On-Demand References

- [references/prompts.md](./references/prompts.md): Copy-paste prompt templates
  for fixers, integrators, blind critics, blind A/B comparisons, graders, and
  rubric calibration.
- [references/tools.md](./references/tools.md): Practical notes for running
  independent reviews across Claude Code, Codex, Gemini/Antigravity, and
  cross-model setups.
- [references/evidence.md](./references/evidence.md): Sources behind these
  practices, what is empirically measured, and what remains unproven.
