# f1r3lang for the Working Software Developer: revision 3 (draft), 21 Dec 2026

Read against: f1r3node-rust `f1r3lang-ca/integration` at `1bd3114`; mettail-rust
`f1r3lang-ca/trunk` at `caba9e1`; the "f1r3lang issues" register (Found issues
and Technical debt tabs) as of 21 Dec 2026; the ground-types design notes on
`f1r3lang-ca/N-1-collections-note`.

## Files
- `f1r3lang-for-developers.tex`: wordmark macro now `f1r3lang`; status-tag
  macros; revised abstract and note on the name; bibliography (software
  entries rewritten, nine entries added).
- `part0.tex`: listing provenance; new subsection "How to read the status tags".
- `part1.tex`: matching claim corrected; `&` versus `;` atomicity; replay of
  guards; failed guards are charged.
- `part2.tex`: RhoCalc cannot be installed today; equations stored, not
  interpreted; rewrites not run on stored data; only a closed theory installs;
  cost subsection rewritten around the cost membrane; status table rewritten.
- `node.tex` (new section 4): the Forage theory; install; admission; typed
  channels, terms and holes; the eight sort rules; what a term costs; ground
  types.
- `part3.tex`: new subsection "What a node can check today".
- `part4.tex`: new subsection "Two modes, and how a program says which".
- `part5.tex`: through-line, Monday list and reading map updated.
- `debt.tex` (new appendix): accepted debt by TD identifier.
- `forage.theory`: the running example's theory, as checked.

## What was checked, and what was not
- `forage.theory` elaborates with mettail-elab and is admitted by
  mettail-lalr's table construction (8 productions, 26 states) at `caba9e1`.
- The Forage *programs* (typed channel, where-conditions) are written to the
  ruled syntax and were not run on a node.
- Listings tagged [runs] are taken from the branch's tests; the tests
  themselves were not re-run for this revision.

## F1R3FLY.IO branded edition (21 Dec 2026)
Brand source: F1R3FLY-io/f1r3fly-brand-portal at `045f62e`, kit v1.5.

- Build with XeLaTeX: `latexmk -xelatex f1r3lang-for-developers.tex`.
- `ffbrand.sty` holds the whole brand layer: colours, fonts, the 6-column
  grid, headings, the gradient rule, the footer. It is reusable for other notes.
- `brand/` holds what the build reads: League Spartan (4 weights) and Source
  Sans 3 (300/400/700) from the portal's `fonts/`; the F1R3FLY.IO wide logo
  and bug icon and the f1r3lang wordmark from `logos/`, unmodified.
- Not from the portal:
  - `SourceSans3-400Italic.ttf`, `-700Italic.ttf`: instanced from Google's
    Source Sans 3 Italic variable font (SIL OFL). The portal ships no italic.
  - `DejaVuSansMono*.ttf` for code. The kit names no monospace face.
- Table column heads were lowercased per the kit; acronyms were left alone.
- No wording changed apart from: the abstract and the note on the name became
  headed sections, and the status table was split in two to fit a page.
