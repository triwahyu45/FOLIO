// FOLIO A4 Formal Report Starter (Typst)
// Compile: typst compile report_a4.typ report_a4.pdf

#let brand = rgb("#0F4C81")
#let ink = rgb("#1A1D21")
#let muted = rgb("#5B6470")
#let rule = rgb("#D4DCE6")
#let surface = rgb("#F5F8FC")

#set document(title: "Formal Report Title", author: "Organization Name")
#set page(
  paper: "a4",
  margin: (top: 22mm, bottom: 20mm, left: 22mm, right: 20mm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(size: 8.5pt, fill: muted)
      ORGANIZATION NAME · FORMAL REPORT #h(1fr) REF-2026-001
      #line(length: 100%, stroke: 0.5pt + rule)
    ]
  },
  footer: context [
    #line(length: 100%, stroke: 0.5pt + rule)
    #set text(size: 8.5pt, fill: muted)
    Confidential / Internal Use #h(1fr) Page #counter(page).display("1 / 1", both: true)
  ],
)
#set text(font: ("Inter", "Segoe UI", "Liberation Sans"), size: 10pt, fill: ink)
#set par(justify: true, leading: 0.65em, spacing: 0.9em)
#set heading(numbering: "1.1")
#show heading: it => block(above: 1.3em, below: 0.6em, sticky: true, text(fill: brand, it))

// Letterhead Block
#grid(
  columns: (1fr, auto),
  align: bottom,
  [
    #text(size: 8.5pt, weight: "bold", fill: brand, tracking: 0.08em)[ORGANIZATION / DEPARTMENT]
    #v(2pt)
    #text(size: 19pt, weight: "bold")[Monthly Activity & Technical Report]
  ],
  [
    #set text(size: 8.5pt, fill: muted)
    *Doc ID:* REF-2026-001 \
    *Date:* 2026-01-15 \
    *Version:* 1.0
  ],
)
#v(6pt)
#line(length: 100%, stroke: 2pt + brand)
#v(10pt)

// Executive Summary Callout
#block(
  width: 100%,
  fill: surface,
  inset: 12pt,
  radius: 4pt,
  stroke: (left: 3pt + brand),
  breakable: false,
)[
  *Executive Summary* \
  Replace this paragraph with a crisp 2–3 sentence summary covering scope, measurable outcomes, and recommended next action.
]

= Overview & Scope
Describe the objective, period covered, stakeholders, and source references concisely. Keep paragraphs short so reviewers can scan key decisions quickly.

= Key Deliverables & Metrics
#table(
  columns: (32pt, 1fr, 70pt, 80pt),
  stroke: 0.5pt + rule,
  fill: (_, y) => if y == 0 { brand } else if calc.even(y) { surface } else { white },
  inset: 7pt,
  align: (center, left, center, center),
  table.header(
    text(fill: white, weight: "bold")[No],
    text(fill: white, weight: "bold")[Deliverable / Milestone],
    text(fill: white, weight: "bold")[Target],
    text(fill: white, weight: "bold")[Status],
  ),
  [1], [Baseline audit and source validation], [Week 1], [Completed],
  [2], [Draft generation and peer review], [Week 2], [In Progress],
  [3], [Final print sign-off and archive], [Week 3], [Planned],
)

= Risks & Next Actions
- *Risk 1:* Confirm font availability on the target PDF build host before archiving.
- *Action 1:* Verify page count, table wraps, and signatures on rendered PNG previews.

// Non-orphaned Signature Block
#v(18pt)
#block(breakable: false)[
  #grid(
    columns: (1fr, 1fr),
    column-gutter: 28mm,
    [
      Prepared by,
      #v(24mm)
      #line(length: 100%, stroke: 0.6pt + ink)
      #text(weight: "bold")[Author Name] \
      #text(size: 8.5pt, fill: muted)[Role / Unit]
    ],
    [
      Approved by,
      #v(24mm)
      #line(length: 100%, stroke: 0.6pt + ink)
      #text(weight: "bold")[Reviewer Name] \
      #text(size: 8.5pt, fill: muted)[Supervisor / Head]
    ],
  )
]
