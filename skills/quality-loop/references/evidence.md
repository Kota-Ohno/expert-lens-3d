# Evidence Base & Known Limitations

Compiled by verifying primary public sources against practical iteration runs.
Steps without a cited source come from direct production experience.

| Practice | Source Summary | Tested Model / Context | Caveats |
| :--- | :--- | :--- | :--- |
| Give target state, metrics, time bounds, and do-not-touch scope | Official prompting guidance ([claude.dev](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)) | Opus 5.6 | No isolated ablation score for phrasing alone |
| Treat "done" as a draft; run independent review & blind A/B | Same guidance + independent test ([proflead.dev](https://proflead.dev/posts/claude-opus-5-6-prompting-tips/)): bug fix pass rate 0/3 without review → 3/3 with review | Opus 5.6 | 2 of 3 caught before review; cost rose ~$0.54 → $3.14 |
| Inspect profile view first; use fresh eyes | 3D character case study ([note.com](https://note.com/hinoko_bouken/n/n21d45635a1e1)): profile error ~11% → <1%; fresh eyes found 4/10 flaws missed by maker | Opus 5.6 | Single-run case study |
| Lock capture conditions; roll back regressions; isolate with neutral gray | Public 3D character workflow docs ([anime-character-studio](https://github.com/ycwdjb599-hub/anime-character-studio)) | Codex | No controlled A/B benchmark |
| Crop native-res regions and zoom in | Official multimodal crop recipe ([platform.claude.com](https://platform.claude.com/cookbook/multimodal-crop-tool)): chart reading 29% → 73%, 13% → 44% | Fable 5, Sonnet 5 | Chart tasks; increases token cost |
| Never trust "no difference found" | DiffSpot ([arXiv:2605.29615](https://arxiv.org/html/2605.29615)): single-change detection rate was 31.2% | Opus 4.7 | Single-pass web UI without zooming |
| Explicit rubric criteria & evidence-backed grading | Anthropic eval guides ([demystifying-evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)) | General | Qualitative best practice |
| Repeat grading (median) & hide targets/round counts | `design-director` observed 1–7 pt score jitter on identical inputs across 11 sites | Sonnet | Author's own benchmark |
| Calibrate rubric with positive + broken controls | Grader audit PR ([cpp-agent-tasks#18](https://github.com/Liquidtoss/cpp-agent-tasks/pull/18)): uncalibrated grader passed 2 failing solutions | Opus 5.6 | Code tasks |
| Don't mistake panel size for independent evidence | Multi-model consensus study ([arXiv:2605.29800](https://arxiv.org/abs/2605.29800)): 9 models yielded ~2 independent votes | 9 models (7 families) | Language reasoning tasks |
| Keep intermediate versions; pivot on plateaus | Long-running harness study ([anthropic.com](https://www.anthropic.com/engineering/harness-design-long-running-apps)) & fresh-branch study ([arXiv:2610.07447](https://arxiv.org/abs/2610.07447)) | Mixed | Cross-model generalizability still open |

## What Remains Unproven

- No study guarantees this loop reaches a fixed arbitrary score (e.g., 90+).
- There is no controlled benchmark comparing overlay vs. pixel-diff vs.
  side-by-side strips, or the optimal number of views per round.
- Adding more reviewer personas has not been proven to monotonically increase
  grading accuracy on its own.
- On trivial copy tasks, this loop adds overhead without beating a single pass;
  its value shows up on complex, multi-angle, high-fidelity work.
