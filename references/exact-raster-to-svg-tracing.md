# Deterministic Raster-to-SVG Logo & Icon Tracing

Exact vectorization workflow for existing logos, stamps, emblems, schematics, and UI icons — **zero AI image generation, zero hallucinated lettering, exact geometry and hex colors**.

---

## 1. Golden Rule: Never Prompt an AI Image Generator for Existing Logos

Image generators *re-imagine* shapes and garble typography. When a user supplies an existing raster logo/icon for Adobe Illustrator, Inkscape, Figma, laser cutting, or print signage:

1. **Always trace deterministically** from the source pixels using color quantization + contour extraction (`scripts/trace_svg.py`), `vtracer`, `potrace`, or Inkscape's headless tracer.
2. **Never claim native `.ai` creation without Illustrator installed.** Adobe `.ai` is proprietary; emit a clean, layered, named `.svg` (or vector `.pdf`) using explicit `<g id="layer-...">` groups so Adobe Illustrator opens it directly with editable paths.
3. **Preserve aspect ratio & `viewBox`:** Match the SVG `viewBox="0 0 W H"` to the source raster dimensions so the user can overlay-verify at 1:1 scale.

---

## 2. Fast-Path CLI (`scripts/trace_svg.py`)

```bash
# Multi-color flat logo (auto-removes white/alpha background, merges noise)
python -B scripts/trace_svg.py logo.png logo.svg --colors 4 --min-area 24 --epsilon 1.2 --json

# Single-color monochrome icon / stamp (high contrast threshold)
python -B scripts/trace_svg.py stamp.png stamp.svg --colors 1 --mode mono --threshold 160 --json

# Keep transparent/non-white background layer intact
python -B scripts/trace_svg.py badge.png badge.svg --colors 5 --keep-bg --json
```

### Pipeline Stages Inside `trace_svg.py`
1. **Alpha-Safe Load:** Composites RGBA over pure white (or detects background color from image corners), preserving crisp edges without dark premultiplied halos.
2. **Optional Upscale:** Small inputs (`< 512px` max side) can be upscaled cleanly (`--upscale 2`) with `INTER_CUBIC` before thresholding to reduce stair-stepping.
3. **Exact Color Quantization:** Reduces image to `--colors K` dominant hex colors (k-means in RGB with deterministic seed) and drops tiny JPEG ringing artifacts below `--min-area`.
4. **Hole-Aware Contour Extraction:** Uses `cv2.RETR_CCOMP` with `fill-rule="evenodd"` so counters inside letters (`O`, `A`, `B`, `R`, gears, badges) stay genuinely hollow instead of turning into solid blobs.
5. **Polygon Simplification (`approxPolyDP`):** Simplifies contours using `--epsilon` (px tolerance) for clean, low-node paths that stay faithful to straight segments and corners.
6. **Clean Layered SVG Output:** Groups each hex color into `<g id="color-RRGGBB" data-hex="#RRGGBB">` so designers can recolor or isolate layers in Illustrator/Inkscape/Figma in one click.

---

## 3. When to Upgrade to `vtracer` / `potrace` / Inkscape

- **Curved typographic wordmarks / smooth swooshes:** If polygon tracing looks slightly faceted at large zoom, install/run `vtracer` (smooth cubic Bézier curves) or `potrace` (for monochrome marks) and compare node count + overlay accuracy.
- **Photorealistic / gradient logos:** Separate flat vector geometry from raster gradients; report honestly that smooth photographic gradients should stay as embedded masked shapes or rebuilt manually in Illustrator/Figma as linear/radial `<linearGradient>`.

---

## 4. Verification Gate (Overlay Parity Check)

Before delivering any traced SVG:
1. Inspect `--json` output: confirm `path_count > 0`, exact `colors` hex list matches brand colors, and `view_box` matches input dimensions.
2. Render the SVG back to PNG at the original resolution and check overlay/side-by-side parity (missing letter counters, broken thin strokes, or speckling noise).
3. If thin lines vanished: lower `--min-area` or increase `--upscale 2`. If edges look jagged: adjust `--epsilon` between `0.8` and `2.0`.

---

## 5. Dead-Ends, Pitfalls & Verified Fixes

- `[Wordmark/logo looked distorted with fake letters]` -> `[Used AI image generator instead of tracing]` -> `[Always trace source pixels deterministically with scripts/trace_svg.py or vtracer.]`
- `[Centers of 'O', 'A', 'D' filled in solid]` -> `[Used cv2.RETR_EXTERNAL without holes]` -> `[Use cv2.RETR_CCOMP with parent-child contour loops and SVG fill-rule="evenodd".]`
- `[JPEG artifacts generated hundreds of tiny speck paths]` -> `[No minimum contour area filter]` -> `[Quantize with deterministic k-means and filter contours with area < --min-area.]`
- `[Dark fringe around transparent PNG logo]` -> `[Ignored alpha channel when converting to RGB]` -> `[Composite RGBA onto background color using alpha mask before quantization.]`
