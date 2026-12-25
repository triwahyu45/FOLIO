# Office Template Cloning (DOCX / PPTX / XLSX) & A4 Print PDFs

Reliable workflow for generating formal reports, activity logs, certificates, proposals, slide decks, and printable handouts **without breaking existing corporate/school templates**.

---

## 1. Faithful Template Cloning (Never Corrupt the Original)

Always copy the source file to a new output path first (`shutil.copy2(template_path, output_path)`), then edit only text runs, table cell text, or targeted XML nodes inside the copy.

### `.docx` (`python-docx`)
- **Replace text at run level** (never overwrite `paragraph.text = ...`, which strips bold/italic/font/color XML formatting!). If a placeholder spans multiple runs, consolidate text into the first run and blank out the trailing runs while keeping `rPr` intact.
- **Clone table rows cleanly** using `copy.deepcopy(template_row._tr)` and `tbl._tbl.append(new_tr)` so borders, cell shading, column widths, and vertical alignment remain identical.
- **Headers, footers & embedded images:** Inspect `section.header` / `section.footer` separately — `doc.paragraphs` skips header/footer content and text boxes (`w:txbxContent`).
- **Date & attendance consistency:** Validate meeting/date lists against the real calendar before populating multi-row logs or attendance summaries (`HADIR / S / I / A` sums match total participants).

### `.pptx` (`python-pptx`)
- Duplicate slide layouts from the existing master (`prs.slide_layouts[idx]`) rather than inserting blank shapes with hardcoded fonts.
- Replace text inside `shape.text_frame.paragraphs[i].runs[j].text` to keep brand theme colors (`schemeClr`) and kerning.
- Check bounding boxes so longer translated strings do not overflow slide edges or cover footers.

### `.xlsx` (`openpyxl`)
- Load existing workbooks with `load_workbook(path)` (do **not** set `data_only=True` when saving, or formulas are overwritten with cached values!).
- Preserve number formats, merged cells, conditional formatting, and print area (`ws.print_area`, `ws.page_setup.paperSize = ws.PAPERSIZE_A4`).
- For backups or batch imports, verify formula recalculation in LibreOffice/Excel or spot-check summary rows.

---

## 2. A4 Print PDF Pipelines (Choose the Right Engine)

| Engine | Best For | Key Flags / Rules |
| :--- | :--- | :--- |
| **Typst** *(fastest, crispest typography)* | Formal reports, academic papers, SOPs, proposals, certificates | `typst compile report_a4.typ out.pdf` — start from [`../templates/report_a4.typ`](../templates/report_a4.typ) |
| **Playwright HTML/CSS `@page`** *(most flexible layout)* | Visual handouts, worksheets, rubrics, QR/badge grids, illustrated guides | `page.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)` — start from [`../templates/handout_a4.html`](../templates/handout_a4.html) |
| **LaTeX** *(academic journals/theses)* | IEEE/LNCS/thesis templates requiring `.bib` citations | Compile with `latexmk -pdf` or `xelatex` when custom TTF/OTF fonts are required |
| **LibreOffice Headless** *(exact Office fidelity)* | Converting cloned `.docx`/`.pptx`/`.xlsx` to PDF | `soffice --headless --convert-to pdf --outdir out/ file.docx` |

---

## 3. Print Geometry & QA Checklist

- **Standard A4:** `210mm x 297mm` (`18–22mm` inner margins; reserve `>= 25mm` left margin if hole-punched/bound).
- **Pagination Safety:** Put `break-inside: avoid` (CSS) or `breakable: false` (Typst) on signature blocks, callouts, figures, and table rows; repeat `<thead>` / `table.header` across page breaks.
- **Font Embedding & Resolution:** Verify fonts exist locally before headless render (no silent fallback to Arial/Times New Roman). Use SVG logos or `>= 300 DPI` PNG photos.
- **Color & Ink Safety:** Avoid full-bleed dark backgrounds on printable worksheets/handouts unless explicitly requested; keep contrast `>= 4.5:1` for grayscale photocopy readability.
- **Mandatory Visual Inspection:** Convert page 1, any dense table page, and the signature/last page to PNG (e.g., `pdftoppm -png -r 150` or PyMuPDF) and visually inspect for orphan headings, clipped margins, or `###` / placeholder leaks.

---

## 4. Dead-Ends, Pitfalls & Verified Fixes

- `[Word table lost borders & bold text]` -> `[Assigned paragraph.text / cell.text directly]` -> `[Clone XML tr nodes with deepcopy and edit run.text inside existing runs.]`
- `[Playwright PDF stripped card fills & ignored A4 margins]` -> `[Default print_background=False and ignored @page]` -> `[Pass print_background=True, prefer_css_page_size=True, and explicit @page { size: A4; margin: ... }. ]`
- `[Excel formulas vanished after Python update]` -> `[Opened with load_workbook(..., data_only=True) and saved]` -> `[Keep data_only=False when writing; read computed cache separately if needed.]`
- `[Signature block orphaned alone on final page]` -> `[Fixed pixel spacers pushed last table row over 297mm]` -> `[Wrap heading + signature grid in break-inside: avoid and trim vertical padding before forcing page breaks.]`
