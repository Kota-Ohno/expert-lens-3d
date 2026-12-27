# Harness & Cross-Model Review Notes

Tool flags and defaults evolve rapidly; verify against current documentation if
a command behaves unexpectedly.

## Universal Principles

- Never carry build-session history into critics or graders.
- Pass clearly labeled reference and candidate images together. For large
  images, provide both a full-frame overview and native-resolution zoomed crops.
- Run heavy independent checks in parallel when safe, without starving machine
  resources or skipping verification.
- On long runs, persist `done / remaining / failed approaches` to a file so a
  fresh session can resume cleanly.

## Running Blind Reviews Across Harnesses

- **Subagent-capable harnesses (Antigravity, Claude Code, etc.)**: Delegate
  critique and grading to fresh subagents that receive only the neutral files
  and prompt template. Use isolated workspaces/worktrees when parallel workers
  edit files simultaneously.
- **CLI fresh-session runs (e.g., `codex exec`, `agy`)**: Copy only the
  reference, candidate, and zoomed comparison strips into a neutral temp folder
  and invoke a read-only single-turn session. Pre-generate zoomed crops on the
  caller side when the reviewer runs read-only, and invalidate any review where
  the agent failed to open the images.
- **Vision resolution limits**: Keep stitched comparison strips within ~2576 px
  on the long edge so vision encoders do not silently downscale fine details or
  shift pixel coordinates.
- **Model effort & guardrails**: Start at medium reasoning effort and escalate
  only for subtle root causes or hard inspections. Always supply explicit stop
  conditions and completion criteria on autonomous loops.

## Cross-Model & Human Checks

Models from the same family often share visual blind spots or grading bias. For
high-stakes pass/fail gates, include at least one check from a different model
family or a human reviewer. Always ask the user before sending private/unreleased
assets to any new external service.
