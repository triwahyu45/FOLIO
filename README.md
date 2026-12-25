# FOLIO — Formal Documents, Print PDFs & Exact SVG Tracing

![FOLIO preview](social-preview.jpg)

AI Agent Skill for **Antigravity**, **Claude Code**, and **OpenAI Codex**. Deterministic playbook for faithful `.docx`/`.pptx`/`.xlsx` template cloning, Typst/LaTeX/Playwright A4 print PDFs & handouts, certificates, and zero-hallucination raster-to-SVG logo tracing.

---

## Quick Install (Claude Code / Codex / Antigravity)

Clone this skill into your agent's global or project skills directory:

| Agent | Global Install Path | Project-Local Path |
| :--- | :--- | :--- |
| **Antigravity** | Global Antigravity skills dir | `.agents/skills/FOLIO` |
| **Claude Code** | `~/.claude/skills/FOLIO` | `.claude/skills/FOLIO` |
| **OpenAI Codex** | `~/.codex/skills/FOLIO` | `.agents/skills/FOLIO` |

```bash
# Example (Antigravity / Claude Code / Codex — pick your path):
git clone https://github.com/triwahyu45/FOLIO.git ~/.claude/skills/FOLIO
```

---

## Requirements & Dependencies (For Agents)

- **Runtime / Tools**: **Python 3.10+** (`opencv-python`, `pillow`, `numpy` for `trace_svg.py`; `python-docx`, `python-pptx`, `openpyxl` for Office cloning); optional **Typst**, **LaTeX**, or **Playwright** for A4 PDF export
- **MCP Servers**: None required
- **Related Skills**: Pair with [`prism`](https://github.com/triwahyu45/PRISM) for interactive web UIs or [`scribe`](https://github.com/triwahyu45/SCRIBE) for drafting/editing formal prose
- **API Keys / Secrets**: None

---

## Included Files

- `SKILL.md` — Core production rules & Self-Audit Gate
- `references/docx-typst-and-a4-pdf.md` — Faithful `.docx`/`.pptx`/`.xlsx` cloning & Typst/LaTeX/Playwright A4 PDF layout
- `references/exact-raster-to-svg-tracing.md` — Deterministic color-layer raster-to-SVG tracing & Illustrator/Inkscape prep
- `scripts/trace_svg.py` — Quantized contour-to-clean-SVG CLI (`--help`, `--json`)
- `templates/report_a4.typ` — Copy-mod Typst A4 formal report starter
- `templates/handout_a4.html` — Copy-mod Playwright `@page A4` handout starter
- `evals/evals.json` — Trigger & behavior evaluation cases

## When to Trigger / Search Keywords

`folio`, `docx`, `pptx`, `xlsx`, `template cloning`, `typst`, `latex`, `a4 pdf`, `handout`, `worksheet`, `certificate`, `sertifikat`, `laporan`, `makalah`, `proposal`, `svg trace`, `raster to svg`, `logo vectorize`, `trace_svg`

---

## Optional Support

ARSENAL skills are free and open source under the MIT License. If you'd like to support maintenance, see the [ARSENAL Support Hub](https://triwahyu45.github.io/ARSENAL/#support-hub):

<p align="center">
  <img src="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png" alt="Direct QRIS Support" width="220" />
</p>

- **Direct QRIS (Indonesia, 0% platform fee):** NMID `ID1026581652942`
- **Global:** [SociaBuzz](https://sociabuzz.com/triwahyu45/tribe)
- **Indonesia:** [Trakteer](https://trakteer.id/triwahyu45) · [Saweria](https://saweria.co/triwahyu45)
