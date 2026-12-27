# Reusable Prompt Templates

Fill in `< >` placeholders and delete unused lines. Never leak target scores
or round numbers into grader prompts. When there is no visual reference, treat
"reference" as your concrete acceptance checklist.

Fill `<inspection focus>` based on deliverable type:
- **3D**: Check profile, back, and 3/4 views first; crop at native resolution
  and zoom 2–4×.
- **2D Art**: Crop silhouettes, overlapping seams, and small props at native
  resolution and zoom 2–4×.
- **UI**: Inspect narrow viewports, long text, empty states, and interactive
  states directly.
- **Writing**: Check missing key points, facts/numbers/dates, and whether the
  reader's next action is clear up front.
- **Code**: Run boundary inputs and failure paths against real execution.

## Fixer Worker

```text
Goal: Bring <target region> closer to the reference at <path>. Open and inspect
the original reference directly; report any conflicts between references.
Pass Criteria: <observable checks, e.g., no stair-stepping on edges at 4x zoom>.
Editable Scope: Only modify <files/folders>. Leave unmarked areas untouched.
If another area needs changes, report target/change/reason and keep moving.
Export Setup: <command>. Keep angles, size, and lighting fixed. Save the
previous version before editing.
Method: <inspection focus>. Round 1 covers the whole scope roughly; from round
2 onward, fix the single worst defect at a time after isolating its cause.
Place REF | OLD | NEW side by side and inspect worst-case numeric diffs. Roll
back if anything else regresses. After two failed attempts with the same method,
switch approaches.
Stop Condition: <max rounds or time>.
Return: Changes made, comparison image paths, numeric diffs, remaining weak
spots, and anything unverified.
```

## Integrator

```text
Goal: Merge worker versions <list of paths> into <target> one at a time,
converging toward reference <path>. Always keep the current best version intact.
After each merge, export all locked angles/states and inspect directly. Reject
and return anything that regresses the whole piece with concrete reasons.
Verify every worker's "done" claim directly—zoom in on seams between parts.
Finally, verify in the real target environment (<engine/browser/viewer>).
Return: Accepted items, rejected items with reasons, remaining weaknesses, and
anything unverified.
```

## Blind Critic (No Scores)

```text
Reference: <path>. Candidate: <path>.
Inspect ONLY these two files and list defects. Do not assign scores. Do not
read any logs, notes, or prior history.
Inspection Focus: <inspection focus>. Do not modify any files.
Reference Priority: <if multiple>. Intentional Deviations (do not count as
defects): <list>.
List up to 12 defects ranked largest first. For each, give: exact location
(filename + pixel coords or line), gap vs. reference, and what "fixed" looks
like.
If you find no defect in a region, write "none noticed"—never claim exact
match. Mark occluded or unseen regions as "unknown".
```

## Blind A/B Comparison

Run 3+ times in fresh conversations, swapping A and B each round. Hide which is
newer in both prompt text and filenames.

```text
Compare Candidate A (<path>) and Candidate B (<path>) against the same
reference (<path>) and pick whichever is closer to the reference. Ignore all
external notes or history.
Check the overall piece first, then inspect <key regions>.
Inspection Focus: <inspection focus>. Intentional Deviations: <list>.
If no meaningful difference is visible, answer "Tie".
Return: A / B / Tie, reasons, and any area where the winner is actually worse
(with exact locations).
```

## Independent Grader

```text
Role: <persona, e.g., Finishing QA specialist strict on line weight, seams, and
clean silhouettes>.
Score the candidate (<path>) strictly against the reference (<path>). Ignore
build history, effort, and prior scores.
Inspection Focus: <inspection focus>. Intentional Deviations (no deduction):
<list>.
Rubric & Weights: <e.g., Silhouette 20 / Face 20 / Props 20 / Color & Line 20 /
Cohesion 20>.
Score Anchors: <e.g., 60 = recognizable but rough / 75 = close with clear flaws
/ 85 = usable with small gaps / 90 = convincing match / 95 = nearly
indistinguishable>.
Look for defects first. Every deduction must cite location, gap vs. reference,
and fixed state; high scores also require visible evidence.
Mark unseen areas as "unknown" without guessing. Never award points for effort
or erase small observed flaws.
Return: Per-axis and total scores, ranked fix list by score impact (up to 10),
and unknown areas.
```

## Rubric Calibration Check

Run the exact grader prompt blind on two control inputs (without telling the
grader it is a calibration test):

1. **Positive control**: Pass the reference itself (or a known-passing exemplar)
   as the candidate → should score near-perfect.
2. **Negative control**: Introduce ~3 clear defects → score should drop clearly
   and those exact defects should be flagged.

If either check fails, rewrite the rubric into strictly observable conditions
before grading real iterations.
