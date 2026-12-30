---
name: folio
description: "PRIMARY Formal Document, Print & Precision Vector suite: faithful .docx/.pptx/.xlsx template cloning, Typst/LaTeX/Playwright A4 PDFs, certificates, handouts, and deterministic raster-to-SVG logo tracing (zero AI hallucination). Use when building formal A4 PDFs, cloning Office templates, or vectorizing logos. NOT for web apps/UIs (prism), video (studio), or marketing copy (scribe)."
license: MIT
compatibility: Python 3.10+, OpenCV/Pillow (optional for trace_svg.py), Typst/LaTeX/Playwright (optional for PDF)
---

# FOLIO — Formal Documents, Print PDFs & Exact SVG Tracing

Produce clean, print-ready formal documents, cloned Office templates, A4 PDF handouts, and geometrically exact SVG logo traces without corrupting source templates or hallucinating brand marks.

- **Sibling Boundaries**: **`PRISM`** owns interactive web apps/UIs; **`SCRIBE`** owns persuasive copy & hooks; **`STUDIO`** owns motion/video MP4s; **`ATELIER`**/`**FORGE**` own 3D PBR & CAD.

---

## Sub-Modules & Starters

- **Office Template Cloning & A4 Print PDFs**: [`references/docx-typst-and-a4-pdf.md`](references/docx-typst-and-a4-pdf.md) *(faithful `.docx`/`.pptx`/`.xlsx` copy-mod cloning, XML style preservation, Typst/LaTeX/Playwright A4 pagination, headers/footers & print bleed)*
- **Deterministic Raster-to-SVG Logo Tracing**: [`references/exact-raster-to-svg-tracing.md`](references/exact-raster-to-svg-tracing.md) *(quantized color-layer contour tracing, Bézier/Douglas-Peucker simplification, SVG layer naming for Adobe Illustrator / Inkscape — zero generative distortion)*
- **CLI Vector Tracer**: [`scripts/trace_svg.py`](scripts/trace_svg.py) — `python -B scripts/trace_svg.py logo.png out.svg --colors 4 --json`
- **A4 Templates (Copy-Mod First)**: [`templates/report_a4.typ`](templates/report_a4.typ) *(Typst report starter)* · [`templates/handout_a4.html`](templates/handout_a4.html) *(Playwright `@page A4` handout starter)*

---

## Core Production Rules

1. **Clone-First, Never Mutate Originals:** Always copy the source `.docx`/`.pptx`/`.xlsx` template to a new output path before editing. Preserve XML styles, tables, fonts, margins, logos, and numbering definitions (`python-docx`, `python-pptx`, `openpyxl`).
2. **Never AI-Generate Existing Brand Marks:** When asked to vectorize or recreate an existing logo/icon/stamp, **never** prompt an image generator (it hallucinates text and proportions). Run deterministic color-layer contour tracing via `scripts/trace_svg.py` (or VTracer/Potrace/Inkscape CLI) and overlay-compare against the source raster.
3. **Explicit A4 Print Geometry:** Set `@page` (`210mm x 297mm`), margins (`18–22mm`), `break-inside: avoid` on tables/cards/signatures, embedded fonts, and `300 DPI` assets for print PDFs.
4. **Honest Proprietary Format Limits:** Do not fabricate native `.ai` binary files without Adobe Illustrator installed; emit layered, named, clean `.svg` or print-ready `.pdf` that opens directly in Illustrator, Inkscape, or Figma.

---

## Quick Workflow

1. Copy the source `.docx`/`.pptx`/`.xlsx` template (or `templates/report_a4.typ` / `templates/handout_a4.html`) to a new output path.
2. Fill content while preserving XML styles, margins, fonts, and `@page A4` pagination (`break-inside: avoid`).
3. For logo vectorization, run `python -B scripts/trace_svg.py logo.png out.svg --colors 4 --json`.
4. Render page 1 + last page (or SVG overlay) and inspect visually before delivery.

## Top Pitfalls

- **Mutating original templates:** Always copy-mod to a new file path first.
- **AI-generating existing logos:** Never use image gen for brand marks; trace deterministically with `trace_svg.py`.
- **Missing `@page` / broken table splits:** Lock `210mm x 297mm`, margins `18–22mm`, and `break-inside: avoid`.
- **Fake `.ai` binaries:** Deliver clean layered `.svg` / print `.pdf` when Illustrator is unavailable.

## Example Prompt → Output

- *Prompt:* "Trace `brand_logo.png` into a clean 4-color SVG for print."
- *Output:* `brand_logo.svg` + `--json` stats confirming XML validity, preserved `viewBox`, exact color count, and visual overlay match.

## Mandatory Self-Audit Gate

Before delivering any document, PDF, or traced SVG:
1. **PDF / Office:** Confirm zero overwritten source files, verify page count, margins, table wrapping, signature blocks, and render/inspect at least page 1 + last page (and any dense table page) for overflow, clipping, or broken fonts.
2. **Traced SVG:** Verify valid XML, preserved `viewBox`, exact color count (`--json` stats), zero stray noise paths, and side-by-side / overlay parity against the input raster before delivery.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. output (`DOCX clone / Typst A4 PDF / HTML A4 PDF / Exact SVG`), page size (`A4 / Letter`), and language (`ID / EN`)) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before irreversible steps (overwriting a live master template, bulk certificate exports, or sending/publishing final PDFs) unless the user asked for full autopilot.
- **Save user taste:** Note confirmed non-secret defaults (fonts, letterhead margins, color palette, paper size) in `.agents/WORKSPACE_STATE.md` or local notes for future runs.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: FOLIO` (or `Skill: FOLIO (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code/Template Projects)
- Auto `git init` + binary/secret `.gitignore` (draft PDFs, raw scans, private spreadsheets, `.env*`) if missing, and commit cleanly (`feat:`/`fix:`/`chore:`) after every verified template or script iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill FOLIO --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).