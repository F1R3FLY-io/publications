# Integration notes — draft32

**A complete draft, not a delta. The stock-phrase cleanup from the Dec 11 audit applied to every Turn and Prestige chapter. 891 pp (unchanged), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes as in draft31.**

Built from draft31 as assembled from the repo (each file taken from the highest-numbered draft directory that holds it; base tree otherwise). That baseline was built first and reproduces draft31's 891 pages.

## What is in this directory

- `src/` — the whole book: `finding_mind.tex`, `bibliography.tex`, `ThePledge/`, `TheTurn/` (with `code/noughts.rho`), `ThePrestige/`, `Interludes/`. It builds as it stands with three `pdflatex` passes.
- `finding_mind.pdf` — the build of `src/`.
- `CHANGES-draft32.tsv` — every changed sentence, draft31 beside draft32, by file (1,270 rows across 74 files).

## Scope

- Changed: all 58 `TheTurn/` files and all 16 `ThePrestige/` files.
- Not changed: `ThePledge/`, `Interludes/`, `finding_mind.tex`, `bibliography.tex`. These are byte-identical to draft31. The Pledge therefore still has its 5 uses of "load-bearing" (4 in `pledge_map`), and one remains in an interlude.
- No labels, macros, environments, citations, math or code listings were touched. Three labels still contain the string `load-bearing` (`gam:imperfection-load-bearing`, `eng:persistence-load-bearing`); they are invisible to the reader and renaming them would touch cross-references.

## Counts, Turn and Prestige only

| ID | Phrase | draft31 | draft32 |
|---|---|---|---|
| A01 | load-bearing | 17 | 0 |
| A02 | honest / honestly / honesty | 52 | 9 |
| A03 | genuine / genuinely | 59 | 1 |
| A04 | sharp / sharper / sharpest / sharpen(s) | 71 | 10 |
| A05 | clean / cleaner / cleanest / cleanly | 25 | 1 |
| A06 | plain / plainly (stated plainly, said plainly) | 30 | 5 |
| A07 | quiet / quietly | 5 | 0 |
| A08 | exactly | 377 | 209 |
| A09 | precisely | 114 | 48 |
| A10 | merely (incl. "not merely") | 106 | 24 |
| A11 | simply / actually / really | 91 | 35 |
| A12 | deliberate / deliberately | 27 | 14 |
| B01 | does/doing the work, real work, heavy work | 41 | 8 |
| B02 | earns its keep / name / place | 7 | 2 |
| B03 | teeth / bites | 14 | 1 |
| B05 | hinge / anchor / scaffold / pivot | 25 | 11 |
| B06 | unpack / flag / caveat | 28 | 2 |
| B07 | lands / landing (figurative) | 18 | 7 |
| B08 | sits (X sits at/in/above ...) | 81 | 64 |
| B09 | lives in / lives at | 45 | 28 |
| B10 | the move / a move / same move | 66 | 57 |
| B11 | the shape of / shape | 170 | 154 |
| B13 | for free / comes free / falls out / costs nothing | 42 | 39 |
| C01 | it is worth X-ing / worth saying, naming, stating, pausing | 130 | 35 |
| C02 | turns out (to be) | 50 | 18 |
| C03 | is what makes / lets / keeps / allows / gives | 84 | 24 |
| C04 | the whole of / the whole point / that is the whole ... | 42 | 21 |
| C05 | is exactly / is precisely (the, what, where, why) | 120 | 19 |
| C06 | a fact / claim / statement / question about; a property of | 94 | 58 |
| C07 | this is not a ... / it is not a ... / that is not a ... | 80 | 77 |
| C08 | X is not a Y; it is a Z  (denial-then-correction) | 36 | 35 |
| C12 | rather than | 635 | 444 |
| C13 | ", and it is the / and that is the / and this is the ..." | 150 | 104 |
| C14 | this is the point / the sense / the part / where ... | 45 | 43 |
| C18 | which is to say / that is to say | 19 | 6 |
| C19 | it is tempting to | 12 | 4 |
| D01 | em dash (—) | 1733 | 886 |

## How the edits were made

Two methods, and they differ in how much review each edit had.

**Edited one at a time, each read in context (about 430 edits).** load-bearing, honest, genuine, sharp, clean, plainly, quietly, "does the work", "earns its", teeth/bites, hinge/anchor/scaffold/pivot, unpack/flag/caveat, lands, and the "it is worth saying / naming / stating" frames. Alternatives were chosen per sentence and varied (for "load-bearing": essential, central, principal, decisive, "matters", "the argument depends on"). Literal uses were left: "honest signals" and "honest science" in the lying and scientist chapters, the "anchor language" of decipherment, Kant's "scaffolding", teeth as anatomy, "lands in" for the codomain of a map.

**Edited by rule, then spot-checked on random samples (about 880 word and phrase edits, plus dash changes in about 500 sentences).** exactly, precisely, merely, simply, actually, "turns out", "is what makes", "the whole of", "is a fact about", "it is tempting to", "which is to say", "rather than", the appended ", and it is the ..." clause, em dashes, and a thinning of "sits", "lives in" and "the shape of". Each rule rotates through two or three alternatives and deliberately leaves a share untouched, so no single replacement becomes a new tic. Guards: "exactly" is kept before numbers and "when"; "simply-typed" and "merely-surviving" are kept as terms; "rather than" becomes "instead of" or "and not" only before a noun phrase, a gerund or a preposition; game "moves" in the three game-playing chapters are untouched.

Em dashes: 847 of 1,733 removed. Paired dashes became commas (short asides) or parentheses; a single dash became a comma before a conjunction or "which", or a colon before a noun phrase or clause.

## Things to check

1. **Slogans and titles that changed.** "Imperfection is load-bearing" is now "Imperfection is necessary" (chapter epigraph line and corollary title in `turn_rholife_ch02`). "The hinge" in `prestige_agy_ch01` and `prestige_chs_ch01` is now "the deciding question" / "the open question". "Caveats" section titles are now "Qualifications" or "Limitations". If the deck or the site quote these, they now differ.
2. **Voice.** Some "it is worth saying X" frames became "we say X" or "one should say X". "We" was used only in chapters that already use it; chapters written in the lowercase i (the Prestige's `ch01`–`ch03`) got "i".
3. **Rule-made edits were sampled, not all read.** About 200 were read after the fact; the slips found (a hyphenated term, a sentence split inside a remark title, one game "move") were fixed and the rule tightened. `CHANGES-draft32.tsv` is the way to read the others; sorting by file puts each chapter's edits together.
4. **Not attempted.** The denial-then-correction patterns ("this is not a ...", "X is not a Y; it is a Z", sentence-final ", not Y.", "not because ... but because") need each sentence rewritten and are unchanged, as are semicolons, sentence-initial And/But/So, and the cost vocabulary (buys, survives, for free).
5. **Section titles.** A few headings changed with their text (for example "the gradient that lives there" → "resides there"). Labels are unchanged, so references hold.

Suggested commit layout, as for draft27–31: `FindingMind/draft32/src/`, `FindingMind/draft32/INTEGRATION-NOTES-30.md`, `FindingMind/draft32/finding_mind.pdf`, `FindingMind/draft32/CHANGES-draft32.tsv`.
