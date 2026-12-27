# expert-lens-3d

[日本語版 README (README.ja.md)](./README.ja.md)

A 3-skill Agent Skills bundle for **high-fidelity 3D modeling, reference-to-3D sculpting, and iterative visual quality polishing**.

Looking for the lightweight, domain-general prompt compiler on its own? See the standalone repository: [Kota-Ohno/expert-lens](https://github.com/Kota-Ohno/expert-lens).

## How the 3 Skills Work Together

Most AI 3D and visual polish workflows stall in one of three places: vague goals ("feels flat/cheap"), single-angle shortcuts (a facade that collapses in profile or back view), or endless tweaking with noisy self-review. `expert-lens-3d` separates those jobs into a clean 3-stage pipeline:

```text
[1. expert-lens]        Turn vague cues ("feels flat / cheap") into domain anchor
                        words, 2–3 must-have constraints, and explicit bans
        │
        ▼
[2. artist-eye-3d]      Structural drawing read, separate object vs. capture
                        artifacts, build, inspect 5+ angles × 2 lighting setups,
                        multi-region 2–4× zoom against reference art
        │
        ▼
[3. quality-loop]       Run compare.py (native-res zoomed REF|OLD|NEW strips +
  + scripts/compare.py  auto hotspot boxes + silhouette IoU/px diffs), fix one
                        defect at a time, roll back regressions, verify with
                        independent blind critics & 3× blind A/B comparisons
```

### Included Skills

1. **`skills/expert-lens/SKILL.md`**
   - Dynamically elicits domain anchor words (e.g., `Bevel / Weighted Normals`, `Subsurface Scattering`, `Micro-roughness`, `Rim light`, `Ambient Occlusion`) through 2–4 plain sensory choices before building or polishing.
   - Prevents over-specification with a 2–3 Must-Have vs. Optional split and Pre-Flight Sanity Check.
2. **`skills/artist-eye-3d/SKILL.md`** (+ `references/reference-character.md`)
   - Enforces structural decomposition, inverse inference from shadows/highlights, and strict separation of object properties from lens/lighting capture artifacts.
   - Includes a dedicated **reference-art character 3D guide**: inspecting eyes & jawline first, neutral-clay seam checks, non-destructive layering, and **multi-region 2–4× zoom inspection** (face, collar, hands, shoes, edges).
3. **`skills/quality-loop/SKILL.md`** (+ `scripts/compare.py`, `references/prompts.md`, `tools.md`, `evidence.md`)
   - Drives repeatable convergence: fix the single worst defect per round, roll back any edit that regresses another angle, and break plateaus by re-anchoring via `expert-lens`.
   - Ships with `scripts/compare.py` to crop `REF | OLD | NEW` at native resolution, upscale with `Image.NEAREST` (never blurring jagged edges), compute color diffs + silhouette IoU + max edge pixel offset, and print the **top 3 hotspot `--box` coordinates** automatically.
   - Includes ready-to-use prompt templates for blind critics, 3× swapped blind A/B tests, and calibrated graders—plus an honest [evidence log](./skills/quality-loop/references/evidence.md) noting what is measured vs. still unproven.

## Installation

Clone this repository and copy the `skills/` folders into your agent's skills directory:

```bash
git clone https://github.com/Kota-Ohno/expert-lens-3d.git
```

- **Antigravity (global)**: copy `skills/*` into `~/.gemini/config/skills/`
- **Antigravity (project)**: copy `skills/*` into `.agents/skills/`
- **Claude Code / Codex / other Agent Skills hosts**: copy `skills/*` into your tool's `skills/` directory (e.g., `~/.claude/skills/` or `.claude/skills/`).

> **Note**: If you already installed `expert-lens` standalone, you only need to copy `skills/artist-eye-3d` and `skills/quality-loop`.

### Optional Dependency for `compare.py`

```bash
pip install pillow numpy
```

Example usage during a multi-region zoom pass:

```bash
python skills/quality-loop/scripts/compare.py \
  --ref ref_side.png --old v1_side.png --new v2_side.png \
  --box 400,300,200,160 --scale 4 --bg 255,255,255 --out cmp_face.png
```

## Repository Structure

```text
expert-lens-3d/
├── LICENSE
├── README.md
├── README.ja.md
└── skills/
    ├── expert-lens/
    │   └── SKILL.md
    ├── artist-eye-3d/
    │   ├── SKILL.md
    │   └── references/
    │       └── reference-character.md
    └── quality-loop/
        ├── SKILL.md
        ├── references/
        │   ├── evidence.md
        │   ├── prompts.md
        │   └── tools.md
        └── scripts/
            └── compare.py
```

## License

[MIT](./LICENSE)
