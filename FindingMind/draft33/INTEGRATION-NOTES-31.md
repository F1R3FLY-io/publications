# Integration notes — draft33

**A complete draft built on draft32. One new chapter, "The Manufacture: A Logic With Its Adequacy Theorem" (Chapter 23, pp. 249–264), closes the Machinery part; labels are now compared up to the equations throughout. 908 pp (was 891), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes, the same nine as draft32.**

Source for the new chapter: `oslf/operational-semantics-in-logical-form.tex` (second draft, Dec 1, 2026).

## What is in this directory

- `src/` — the whole book. Builds as it stands with three `pdflatex` passes.
- `finding_mind.pdf` — the build of `src/`.
- `DIFF-vs-draft32.patch` — every change against draft32, as a unified diff.

## Files changed against draft32

| File | Change |
|---|---|
| `TheTurn/turn_gslt_ch14.tex` | NEW. Chapter 23, label `ch:oslf`, namespace `os:`. About 5,200 words, 16 pages. |
| `TheTurn/turn_causality_ch05.tex` | Label remark rewritten; hypotheses pointer after the Adequacy theorem; pointer in `lts:rem:modalonly`. |
| `TheTurn/turn_gslt_ch12.tex` | Instruments: one sentence on labels, one sentence in the Reconstruction proof, a pointer after the partial-characterization conjecture. |
| `TheTurn/turn_causality_ch05a.tex` | Status remark and "What is still missing" now point to the new chapter. |
| `TheTurn/turn_gslt_ch10.tex` | Forward pointers; new label `ob:subsec:structural`; a qualification on "adequacy requires negation". |
| `finding_mind.tex` | `\input` after Instruments; eleven macros, all prefixed `\os`; the Turn's Overarching Introduction (Part I summary) and the Machinery part opener now cover Instruments and the new chapter. |
| `TheTurn/turn_gslt_ch01.tex` | The part's road map: Instruments no longer "closes the part"; the new chapter does. |
| `bibliography.tex` | Six entries: `OSLFnote`, `NT`, `Hypercube`, `DEP02`, `Fine72`, `GummSchroeder01`. |

Nothing in `ThePledge/`, `ThePrestige/` or `Interludes/` changed.

## Numbering

The new chapter is Chapter 23. Every chapter from "The Store Is the Denotation" on moves up by one (it is now Chapter 24, p. 269). Instruments is still Chapter 22, pp. 233–248. There are no hardcoded chapter numbers in the source, so all references follow.

## The new chapter

Order of sections: the program in six commitments; inputs (theory, observation signature, collection); step one, the observer extension, by reference to Instruments; step two, the weighted transition system; bisimilarity for each collection; step three, the logic; the adequacy theorem with its proof; step four, spatial connectives as abbreviations; the algorithm in a box with the rho example; the other members of the family; transport along morphisms; a status table; what the chapter discharges.

Adaptations from the note:

- **Notation.** The book's macros are used: the theory is `\GSLT`, the cut is `\Cut`, the semiring is `\Semi` (as in the grading chapter), the observation signature is the book's `\Ob`. Bisimulation relations are written with a calligraphic B, because the calligraphic R is taken by the semiring. Logical equivalence is written with a subscripted equivalence sign, because the plain one is structural equivalence elsewhere.
- **Hypotheses.** The note's two hypotheses are stated as Conditions. "Labels exist" is the existing `ox:cond:rpo`. "Finitely many derivations" is new, `os:cond:fin`.
- **Not restated.** The observer extension and the Exposure lemma are cited from Instruments, not repeated.
- **Open problems.** The note's seven problems are a numbered list, ordered by how much each limits later chapters. The note's "Labels up to bisimilarity" problem is dropped, per your ruling.
- **Left in the note.** The f1r3lang checker material, the where-clause grammar comparison, and the zero-knowledge companion.
- **Spelling and phrasing.** US spelling. Written to the draft32 phrase standard.

## The label convention

Your ruling: bisimulation is context-labeled, and contexts are compared up to the equations.

- `lts:rem:higherorder` is retitled "Labels are contexts, and contexts are compared up to the equations". It no longer adopts the up-to-bisimilarity remedy. It still cites Sangiorgi, as the source of the worry, and gives two reasons the remedy is not needed: rho quotes payloads and compares names by equality, and the observer extension turns "too fine" into a statement about which probes the observer holds.
- The second reason is written out as Remark `os:rem:toofine` in the new chapter.
- Instruments: the label sentence in its preliminaries and one sentence of the Reconstruction proof are aligned. The proof is shorter; the theorem is unchanged.
- I re-read Separation and Monotonicity in Instruments against the new convention. Separation is a purely logical argument and does not mention labels. Monotonicity argues from "more transitions to match" and holds under either comparison. Neither needed a change.

## Things to check

1. **A claim about your conjecture.** Remark `os:rem:partial` says the note's corollary on adequacy with spatial connectives answers Conjecture `ox:conj:partial` positively for one reading: the fragment that keeps the modalities of the extension along with the structural connectives of the observation signature, under the finiteness condition. A matching pointer follows the conjecture in Instruments. The note does not make this connection; it is mine. The stricter reading (base-theory modalities only) is stated as still open. If you intended the stricter reading, the remark should be cut back to that.
2. **"What Goes Into a Logic" changed its promise.** The status remark used to promise an SOS presentation, an adjunction and the internal language. It now says the logic is built in the new chapter by a different route, and that the internal-language route is not written in this book. If you still intend to write that route, the sentence should say so.
3. **A correction to the Hypercube chapter.** That chapter says adequacy requires negation. The new chapter's Negation remark says this holds for sets and not for normalized distributions, and a paragraph added to `ob:rem:tension` says the same.
4. **Infinite branching.** Instruments says infinite branching is not a problem; the new theorem assumes finitely many derivations per label. Remark `os:rem:infinitary` reconciles them: the full-observation results in Instruments never use a Hennessy–Milner argument and stand for replication, while the general theorem needs the condition (or infinitary conjunction, for sets only).
5. **Sketch status.** The proposition that labels are instantiated Hypercube redex positions is a sketch in the note and is marked as one here. The statement that Hypercube modal types respect the equivalence depends on it.
6. **Not done.** `ThePledge/pledge_map.tex` lists the book's unproved assumptions and does not yet mention the finiteness condition or the sketch above. The extension note and the BIHOL draft in the repo still use the up-to-bisimilarity label convention.
7. **The Turn's introduction.** The Part I summary in the Overarching Introduction ended at the type-system chapter and never mentioned Instruments. Its closing sentence is replaced by a six-chapter account of the logic, ending with the manufacture. The Machinery part opener gains one clause for the theorem. The introduction lives in `finding_mind.tex`, which the draft32 phrase pass did not cover; outside the sentences edited here it still has three flagged words (one each of "deliberately", "genuine", "honestly").
8. **Pre-existing.** Instruments has one capital "I" ("I suspect Conjecture…") and "Learning to Play" has two. I extended the sentence in Instruments and left the pronoun as it was.

Suggested commit layout, as before: `FindingMind/draft33/src/`, `FindingMind/draft33/INTEGRATION-NOTES-31.md`, `FindingMind/draft33/finding_mind.pdf`, `FindingMind/draft33/DIFF-vs-draft32.patch`.
