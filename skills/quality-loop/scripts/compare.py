"""Crop reference, before, and after images to the same box, zoom with
nearest-neighbor scaling into a side-by-side strip, and compute numeric diffs.

Example:
  python compare.py --ref ref.png --old before.png --new after.png --box 400,300,200,160 --scale 4 --out cmp.png

Omit --box to inspect the full frame. Add --bg 255,255,255 to treat non-bg
pixels as silhouette and compute IoU plus maximum outer-edge offset (px).
Source images are never modified; mismatched dimensions fail loudly.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw


def parse_numbers(text, count, name):
    try:
        values = [int(v) for v in text.split(",")]
    except ValueError:
        values = []
    if len(values) != count:
        sys.exit(f"{name} must be {count} comma-separated integers: {text}")
    return values


def load(path, bg):
    """Return (RGB image composited for display/color diff, alpha channel)."""
    try:
        im = Image.open(path)
        im.load()
    except (OSError, ValueError) as e:
        sys.exit(f"Cannot open image: {path} ({e})")
    if im.mode[0] in "IF":
        sys.exit(
            f"Non-8-bit images are not supported; re-export as 8-bit: {path} ({im.mode})"
        )
    im = im.convert("RGBA")
    if bg:
        base = Image.new("RGBA", im.size, tuple(bg) + (255,))
    else:  # Checkerboard transparent pixels so white/black details remain visible
        yy, xx = np.indices((im.height, im.width))
        g = np.where((yy // 8 + xx // 8) % 2, 170, 120).astype(np.uint8)
        base = Image.fromarray(np.dstack([g, g, g, np.full_like(g, 255)]), "RGBA")
    return Image.alpha_composite(base, im).convert("RGB"), im.getchannel("A")


def hotspots(diff, tol, origin, count=3):
    """Return top differing tiles in original image coordinates (x,y,w,h)."""
    n = max(8, max(diff.shape) // 16)
    found = []
    for y in range(0, diff.shape[0], n):
        for x in range(0, diff.shape[1], n):
            block = diff[y:y + n, x:x + n]
            total = int(block[block > tol].sum())
            if total:
                found.append(
                    (total, x + origin[0], y + origin[1], block.shape[1], block.shape[0])
                )
    return [f"{x},{y},{w},{h}" for _, x, y, w, h in sorted(found, reverse=True)[:count]]


def shape_stats(ref, img, bg, tol):
    """Compute silhouette IoU and max outer-edge pixel offset per row/column."""
    def mask(arr):
        return np.abs(arr.astype(int) - np.array(bg)).max(axis=2) > tol

    a, b = mask(ref), mask(img)
    union = (a | b).sum()
    iou = (a & b).sum() / union if union else 1.0
    worst, missing = None, 0
    for p, q in ((a, b), (a.T, b.T)):
        both = p.any(1) & q.any(1)
        missing += int((p.any(1) ^ q.any(1)).sum())
        if both.any():
            p, q, n = p[both], q[both], p.shape[1]
            left = np.abs(p.argmax(1) - q.argmax(1)).max()
            right = np.abs((n - p[:, ::-1].argmax(1)) - (n - q[:, ::-1].argmax(1))).max()
            worst = max(worst or 0, int(left), int(right))
    return iou, worst, missing


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--ref", required=True, help="Reference image path")
    ap.add_argument("--new", required=True, help="Updated image path")
    ap.add_argument("--old", help="Previous image path (optional)")
    ap.add_argument("--box", help="Crop box x,y,w,h in native image pixels")
    ap.add_argument("--scale", type=int, default=3, help="Integer zoom factor (default: 3)")
    ap.add_argument("--bg", help="Background color R,G,B for silhouette metrics")
    ap.add_argument("--tol", type=int, default=12, help="Per-channel diff threshold (0-255)")
    ap.add_argument("--out", required=True, help="Output PNG path")
    a = ap.parse_args()

    if a.scale < 1:
        sys.exit("--scale must be >= 1")
    if not 0 <= a.tol <= 255:
        sys.exit("--tol must be between 0 and 255")
    if os.path.splitext(a.out)[1].lower() != ".png":
        sys.exit("--out must end with .png")
    if not os.path.isdir(os.path.dirname(os.path.abspath(a.out))):
        sys.exit("Output directory for --out does not exist")
    inputs = [p for p in (a.ref, a.old, a.new) if p]
    if os.path.abspath(a.out) in [os.path.abspath(p) for p in inputs]:
        sys.exit("--out matches an input file; choose a different output path")

    bg = parse_numbers(a.bg, 3, "--bg") if a.bg else None
    if bg and not all(0 <= v <= 255 for v in bg):
        sys.exit("Each --bg channel value must be between 0 and 255")

    items = [("REF", *load(a.ref, bg))]
    if a.old:
        items.append(("OLD", *load(a.old, bg)))
    items.append(("NEW", *load(a.new, bg)))
    if len({im.size for _, im, _ in items}) > 1:
        sys.exit(
            "Image dimensions do not match; re-export with identical size: "
            + ", ".join(f"{n}={im.size}" for n, im, _ in items)
        )

    x = y = 0
    if a.box:
        x, y, w, h = parse_numbers(a.box, 4, "--box")
        W, H = items[0][1].size
        if x < 0 or y < 0 or w < 1 or h < 1 or x + w > W or y + h > H:
            sys.exit(f"--box exceeds image bounds ({W}x{H})")
        items = [
            (n, *(i.crop((x, y, x + w, y + h)) for i in (im, al)))
            for n, im, al in items
        ]

    ref, ref_a = np.asarray(items[0][1]), np.asarray(items[0][2]).astype(int)
    if bg:
        for name, im, _ in items:
            share = (
                np.abs(np.asarray(im).astype(int) - np.array(bg)).max(axis=2) > a.tol
            ).mean()
            if share in (0, 1):
                label = "foreground" if share else "background"
                print(f"Warning: {name} was classified as 100% {label}; check --bg or --box")

    for name, im, al in items[1:]:
        img = np.asarray(im)
        d = np.abs(ref.astype(int) - img).max(axis=2)
        line = (
            f"{name}: color diff mean={d.mean():.2f} / p95={np.percentile(d, 95):.0f} / max={d.max()}"
            f"  diff_pixels={(d > a.tol).mean() * 100:.2f}%"
        )
        if bg:
            iou, worst, missing = shape_stats(ref, img, bg, a.tol)
            worst_str = "n/a (no overlap)" if worst is None else f"{worst}px"
            line += f"  silhouette_IoU={iou * 100:.2f}% / max_edge_offset={worst_str}"
            if missing:
                line += f" / unmatched_rows_cols={missing}"
        da = np.abs(ref_a - np.asarray(al).astype(int))
        if da.any():
            line += f"  alpha_max_diff={da.max()} / alpha_diff_pixels={(da > a.tol).mean() * 100:.2f}%"
        print(line)
        spots = hotspots(np.maximum(d, da), a.tol, (x, y))
        if spots:
            print(f"  top hotspots (ready for --box): {'  '.join(spots)}")

    gap, head = 8, 18
    w, h = items[0][1].size
    w, h = w * a.scale, h * a.scale
    total = (len(items) * w + (len(items) - 1) * gap, h + head)
    if max(total) > 12000:
        sys.exit(
            f"Comparison strip is too large ({total[0]}x{total[1]}); tighten --box or lower --scale"
        )
    if max(total) > 2576:
        print(
            f"Note: strip is {total[0]}x{total[1]}px; vision models may downscale it—consider tighter --box"
        )

    sheet = Image.new("RGB", total, (40, 40, 40))
    draw = ImageDraw.Draw(sheet)
    for i, (name, im, _) in enumerate(items):
        x0 = i * (w + gap)
        draw.text((x0 + 4, 3), name, fill=(255, 255, 255))
        # Nearest-neighbor zoom preserves jagged edges and pixel defects cleanly
        sheet.paste(im.resize((w, h), Image.NEAREST), (x0, head))
    sheet.save(a.out)
    print(f"Saved: {a.out} ({sheet.width}x{sheet.height})")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    main()
