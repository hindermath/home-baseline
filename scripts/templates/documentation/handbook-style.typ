// Als echten Seiteninhalt setzen, damit die Links per Tastatur erreichbar sind.
// Use page content so readers can reach the links with the keyboard.
#let navigation(contents: true) = block(above: 4pt, below: 12pt)[
  #set text(size: 13.5pt, weight: "regular")
  #text(lang: "de")[#link(<de>)[Deutsch]]
  #h(1em)
  #text(lang: "en")[#link(<en>)[English]]
  #if contents [
    #h(1fr)
    #link(<contents>)[#text(lang: "de")[Inhaltsverzeichnis] / #text(lang: "en")[Contents]]
  ]
]
// Gemeinsame PDF-Satzvorlage für alle Projekte. Quelle und Prüfung in docs/documentation-style.md.
// Shared PDF style for all projects. See docs/documentation-style.md for usage and checks.
#let handbook(title: "Handbuch / Handbook", caption: "Handbuch / Handbook", body) = [
  #set document(title: title)
  #let ink = rgb("#12304a")
  #let blue = rgb("#084d89")
  #let pale = rgb("#edf5ff")
  #set page(width: 288mm, height: 323mm, margin: (x: 17mm, y: 17mm),
    footer: context text(size: 10pt, fill: blue)[#caption #h(1fr) #counter(page).display("1 / 1", both: true)])
  #set text(lang: "de", font: "New Computer Modern", fill: ink, size: 13.5pt, hyphenate: false)
  #set par(leading: 0.53em, spacing: 0.72em)
  #show heading: set text(fill: blue)
  #show heading.where(level: 1): set text(size: 24pt)
  #show heading.where(level: 2): set text(size: 18pt)
  #show heading.where(level: 3): set text(size: 15pt)
  #show heading: set block(above: 13pt, below: 6pt)
  #show link: it => text(fill: blue, underline(it))
  #show raw: set text(font: "DejaVu Sans Mono", size: 10pt, fill: ink, ligatures: false)
  #show raw.where(block: true): it => block(width: 100%, fill: pale, inset: (x: 10pt, y: 7pt),
    stroke: (left: 2pt + blue), radius: 2pt, above: 6pt, below: 8pt)[
    #set par(leading: 5pt)
    #it
  ]
  // Das Verzeichnis und die Navigation nicht als eigene Kapitel auflisten.
  // Keep the contents and navigation out of the list of chapters.
  #let bilingual = context {
    if query(<de>).len() == 1 and query(<en>).len() == 1 {
      navigation(contents: false)
    }
  }
  #heading(level: 1, outlined: false)[#title] <contents>
  #bilingual
  #heading(level: 2, outlined: false)[#text(lang: "de")[Inhaltsverzeichnis] / #text(lang: "en")[Contents]]
  #block(width: 100%, inset: 14pt, radius: 4pt, fill: pale)[
    #show outline.entry.where(level: 1): set text(weight: "bold", fill: blue)
    #show outline.entry.where(level: 1): set block(above: 13pt)
    #set par(spacing: 0.9em)
    #outline(title: none, depth: 2)
  ]
  #pagebreak()
  #show heading.where(level: 1): it => [
    #it
    #context {
      if query(<de>).len() == 1 and query(<en>).len() == 1 {
        navigation()
      } else {
        link(<contents>)[Inhaltsverzeichnis / Contents]
      }
    }
  ]
  #body
]
