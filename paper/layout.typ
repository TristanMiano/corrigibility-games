#set document(title: "Why Would an Agent Agree to Change Its Goals?", author: "OpenAI Codex for the Corrigibility Games project", date: datetime(year: 2026, month: 12, day: 11))
#let ink = rgb("#1c3040")
#let accent = rgb("#155e57")
#set page(paper: "us-letter", margin: (top: 1.05in, bottom: 1.02in, x: 1.34in),
  header: context { if counter(page).get().first() > 1 { set text(size: 8.5pt, fill: ink); [Corrigibility Games #h(1fr) Research exposition] } },
  footer: context { set text(size: 9pt, fill: ink); align(center, counter(page).display()) })
#set text(font: "Libertinus Serif", size: 12.5pt, fill: ink, lang: "en")
#set par(leading: .88em, spacing: .85em, justify: true)
#set heading(numbering: none)
#show heading.where(level: 1): set heading(outlined: false)
#show heading.where(level: 1): it => { v(.3in); set text(size: 30pt, weight: "bold", fill: ink); set par(justify: false); it.body; v(.13in) }
#show heading.where(level: 2): it => { pagebreak(weak: true); v(.08in); set text(size: 21pt, weight: "bold", fill: ink); set par(justify: false); block(above: 0pt, below: 13pt, it.body) }
#show heading.where(level: 3): it => { set text(size: 14.5pt, weight: "bold", fill: accent); set par(justify: false); block(above: 12pt, below: 4pt, it.body) }
#show link: set text(fill: accent)
#set par(first-line-indent: (amount: 1em, all: false))
#show outline.entry: set block(above: 4pt, below: 4pt)
#set figure.caption(separator: [. ])
#show figure.caption: set par(justify: false, first-line-indent: 0pt)
#show figure.where(kind: table): set block(breakable: true)
#show table: set par(justify: false, first-line-indent: 0pt, leading: .5em)
#show table.cell.where(y: 0): set text(weight: "bold", fill: ink)
#show figure.where(kind: image): set block(above: 10pt, below: 8pt)
#show figure.caption: set text(size: 9.5pt)
#show math.equation.where(block: true): set block(above: 8pt, below: 8pt)
#show table: set text(size: 10pt)
#set table(inset: (x: 5pt, y: 5pt), stroke: (x: none, y: .35pt + rgb("#afc3bd")),
  fill: (x, y) => if y == 0 { rgb("#e6efe9") } else { none })
