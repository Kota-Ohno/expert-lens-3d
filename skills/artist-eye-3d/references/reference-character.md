# Character 3D from Reference Art & Reference Alignment Checklist

## Matching a Character Model to Reference Art

### Inspection Order
- Match **eyes and facial silhouette** before clothing or accessories. Measure
  pupil width in 3/4 and profile views, outer eye-corner lift, and jawline
  contour numerically.
- Never trust a nominal camera angle on reference art—measure the actual angle
  from lighting direction, silhouette overlap, and color diffs (a sheet labeled
  "45°" is often ~33° in practice).
- Render in neutral clay/gray first to expose seams, creases, and patchiness.
- Check for overlapping or degenerate faces early (leaving them intact can
  trigger Blender crashes such as `EXCEPTION_ACCESS_VIOLATION`).

### Part-by-Part Construction Strategy
- **Generated/base head**: Do not slice into the base mesh topology. Sculpt by
  smoothly displacing vertices, layer eyes/brows/mouth `0.2–0.4 mm` proud of
  the skin surface, and paint over baked facial markings on the base texture
  with clean skin tone. Acceptance bar: strictly no worse than the base render.
- **Back hair**: Keep the base back-hair volume intact as a continuous shell
  and layer clean hair locks only over rough regions—do not rebuild the entire
  back hair by cutting up the base mesh.
- **Front bangs, hats, eyes, trims**: Build cleanly as separate 3D parts
  traced from the reference curves.
- **Hair strands**: Fit smooth curves to left/right edges using few control
  points (e.g., SciPy `CubicSpline` for ≤ 4 points, `make_smoothing_spline`
  for more; avoid raw `splprep` oscillations). Extrude with a closed lens or
  crescent cross-section tapering to a single tip, anchor roots beneath
  headwear/crown, and offset adjacent strands by at least `4–6 px` in depth.
- **Base body & rigging**: Limit base mesh/UV edits to clean vertex merges.
  Use a clean rigged base (e.g., VRoid) for face, hands, skeleton, and blend
  shapes; build hats, gear, and props cleanly in Blender.
- **Canonical reference**: Use a full turnaround sheet as ground truth and
  construct parts from cropped 4-view callouts.

### Multi-Region Zoom Inspection
- Review the exact same brief and comparison sheets through **three distinct
  lenses**: Sculpting Director, Original Concept Artist, and In-Character
  Check (in parallel when subagents are available, or sequentially).
- **Zoom 2–3×** into key regions: **face, collar, hands, and shoes**.
- Score by region and list fixes with pixel coordinates and concrete repair
  steps, sorted by highest impact on visual likeness.
- During finishing polish, fix **one small defect at a time**: run a blind
  before/after comparison (hiding which is newer) and keep only winners.

## Reference Alignment Checklist (Shared: 3D, 2D Art, and UI)

1. Before editing anything, render every angle with zero modifications and
   verify `0` pixel diff against your baseline captures (proving camera and
   lighting reproducibility).
2. Lock camera, lighting, and crop box, then assemble a side-by-side strip:
   **`REF | OLD | NEW`**.
3. Measure quantitative diffs: silhouette overlap (IoU), maximum edge offset
   in `px`, and color difference—always check **max / top-percentile** color
   diff, not just the mean.
4. Inspect **side, 3/4, and back views first**. Zoom edges and seams **4×**
   from native resolution (never upscale a downscaled thumbnail).
5. After an edit, verify that pixel diff outside the intended target region is
   `0` (no unintended side effects).
6. If **even one angle gets worse**, roll back. If numbers improve while the
   image looks worse, it fails.
7. When metrics contradict your eyes, audit the measurement setup: did an
   optimizer stop in a local minimum (check against a brute-force sweep), or
   are neck skin / background pixels leaking into the silhouette mask?
