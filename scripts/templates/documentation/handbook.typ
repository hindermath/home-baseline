// Markdown mit Pandoc nach body.typ exportieren. Titel und Fußzeile dem Projekt anpassen.
// Export Markdown to body.typ using Pandoc. Adapt title and footer to the project.
#import "handbook-style.typ": handbook
#show: handbook.with(title: "Handbuch / Handbook", caption: "Handbuch / Handbook")
#set raw(theme: none)
#include "body.typ"
