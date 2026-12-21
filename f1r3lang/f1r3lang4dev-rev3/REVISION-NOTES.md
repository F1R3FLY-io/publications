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
