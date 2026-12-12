# Integration notes — draft34

**A complete draft built on the committed draft33. One new chapter, "Breath and Consent" (Chapter 74, pp. 803–824), in the Prestige after "Four Pressures, One Ledger". 932 pp (was 908), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes, the same nine as draft33.**

Source: `breath-and-consent/BreathAndConsent.tex` (24 November 2026, revised 3 December 2026) and, for the polity section, `polity/polity-note.tex`.

## What is in this directory

- `src/` — the whole book. Builds as it stands with three `pdflatex` passes.
- `finding_mind.pdf` — the build of `src/`.
- `DIFF-vs-draft33.patch` — every change against draft33, including the new file.

## Files changed against draft33

| File | Change |
|---|---|
| `ThePrestige/prestige_breath_ch01.tex` | NEW. Chapter 74, label `ch:breath`, namespace `br:`. About 8,000 words, 22 pages. |
| `ThePrestige/prestige_stories_ch01.tex` | One sentence at the end of the first point of "What this changes about the thing we are building", pointing forward. |
| `TheTurn/turn_rholife_ch06.tex` | Tubular Agents, "why breathing is not eating": three sentences saying that section is about channels and the new chapter is about tokens. |
| `TheTurn/turn_suffering_ch01.tex` | After "Death makes the body possible": the defector proposition assumes draw exceeding earnings, and the new chapter is about the defector that forages well. |
| `finding_mind.tex` | `\input`; ten macros prefixed `\br`; a `transfer` environment; one clause in the opener of the Prestige's second part. |
| `bibliography.tex` | Thirty entries: the position paper, the polity note, "Feeding the Colony", Thomas's *The Lives of a Cell*, and the paper's 26 biology references, copied from the paper's bibliography. |

Nothing in `ThePledge/` or `Interludes/` changed.

## Numbering

"Breath and Consent" is Chapter 74. "If This Is a Simulation, Which Kind" and everything after it move up by one (it is now Chapter 75, p. 825).

## Your two instructions

- **Placement.** After "Four Pressures, One Ledger", as agreed.
- **Polity language.** Kept and made the chapter's stated vocabulary. The introduction says the view is "agents and coordination all the way down", treats the cell as an autonomous agent there on terms, cites Thomas, and says the political words (roll, franchise, ballot, quorum, rule of law) are used on purpose. The closing section returns to it. The section on cuts says what "all the way down" comes to in the ledger.

## Choices i made on the questions you did not answer

Each is a one-line reversal.

1. **The polity comes in as a short section, not its own chapter.** "The polity, in brief" defines the world and states the four results the chapter uses, cited to the note and not re-proved. To reverse: write "Votes and Capital" as a chapter and cut this section to a pointer.
2. **Restructured, not in the paper's order of discovery.** The restriction to collectives that move autonomously is stated before the construction, with the sea cucumber objection as its stated origin. The motor enzyme is in the respiratory world from the start, so the quorum result sits with the other bookkeeping. "Where this is weakest" and the program were edited to match. To reverse: move "Scope: things that move" back after the second-bodies section.
3. **Compressed.** The empirical checks are one numbered list (P1–P8) in place of eight separate environments. The second-bodies investigation is about a third of its length; the two-compacts table became two sentences. The candidate-token table is kept in full. The f1r3lang listing is the fragment only, with the full listing cited to the paper.
4. **Left in the paper.** The three long remarks on the dictionary rows are shortened. The proof-of-stake remark is kept. The Krogh-radius detail is dropped.

## Adaptations

- **Vocabulary.** "Flavor" and "enzyme" throughout, as the book has used since draft18. The polity's own words are unchanged.
- **Spelling and phrasing.** US spelling. Written to the draft32 phrase standard; the paper's "load-bearing" and "honest" are gone.
- **Anchors in the book.** Access profiles are cited to the Mortal Scientist's source and prey definition. Death as a stack reaching zero, the coalition that forces by refusing receipts, the defector proposition, the definition of an individual, the detection theorems, the store, and the generated logic of the new Chapter 23 are all cited by label.
- **Environments.** `transfer` is new. The paper's `prediction` environment became the P1–P8 list.

## Things to check

1. **Thomas.** The introduction summarizes *The Lives of a Cell* in one sentence (a cell is already a community, and an organism is a community of those). I wrote that summary from general knowledge of the book and did not check it against the text. You wrote "The lives of the cell"; the bibliography has the published title.
2. **A new closing section.** "What is claimed, and what is not" is not in the paper. It follows the pattern of the neighboring chapters. It also says that nothing is claimed about the treatment of disease and that the disease readings are proposals by someone who is not a physician. Cut or reword as you see fit.
3. **The first transfer's detection claim.** The paper cites the colony note for "a network at the transport optimum has no loops". The chapter cites the book's detection theorem for the role of cycles and the colony note for the tree. "Feeding the Colony" is not in the book, so that half rests on an outside citation.
4. **Biology references.** The 26 entries are copied as the paper gives them. I did not verify them.
5. **Not done.** `ThePledge/pledge_map.tex` describes the Prestige's chapters in two places and does not mention this one. The Substack version in the repo is unchanged.

Suggested commit layout, as before: `FindingMind/draft34/src/`, `FindingMind/draft34/INTEGRATION-NOTES-32.md`, `FindingMind/draft34/finding_mind.pdf`, `FindingMind/draft34/DIFF-vs-draft33.patch`.
