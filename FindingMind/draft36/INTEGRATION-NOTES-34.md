# Integration notes — draft36

**A complete draft built on the committed draft35. Two new Prestige chapters, a new section in The Manufacture, and a weave through nine existing files. 1021 pp (was 987), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes, the same nine as draft35 (one moved by four lines in `pledge_map.tex`).**

Sources: `consensus-types/the-price-of-agreement` (revision 4, as committed 28 December 2026), `consensus-types/generating-the-consensus-logic`, the report AX-CN01, and the dialogue of 28 December on comparability, depth, quotation, Halpern–Moses and FLP, and the community of practitioners.

## What is in this directory

- `src/` — the whole book. Builds as it stands with three `pdflatex` passes. Verified in a clean room from these files alone.
- `finding_mind.pdf` — the build of `src/`.
- `DIFF-vs-draft35.patch` — every change against draft35, including the two new files.

## The four decisions, as accepted

1. Two new chapters in the Prestige's second part, after "Four Pressures, One Ledger".
2. The result that OSLF generates most of the consensus logic goes in as a section of The Manufacture, not as a chapter.
3. The new chapters carry statements with their short proofs.
4. Full weave through the existing chapters.

## New chapters

- **Chapter 77, "The Price of Agreement"** (`ThePrestige/prestige_price_ch01.tex`, label `ch:agreement`, pp. 857–875). What the manufacture leaves over; propositions (M) and (L); the arithmetic, the quorum of one, the two kinds of lie, the check that may not return; four regimes; the itemized bill; five sensitivities with their faces in language; a path; pitfalls; predictions; literature; qualifications; what is claimed.
- **Chapter 78, "The Staircase and the Quotation Mark"** (`ThePrestige/prestige_stair_ch01.tex`, label `ch:stair`, pp. 877–885). It starts from Remark `st:rem:machiavelli`. Two ladders; quotation at both ends of the channel; the mark is forced; certificates cut the tower; one obstruction, two demands; where meaning lives and proposition (C); artificial agents; a prediction; qualifications; what is claimed.

Both chapters use the label namespace `pa:`.

**New section.** §23.14, "A case the construction did not choose: the logic of agreement" (`os:sec:consensus`), at the end of The Manufacture. It lists what is generated, what is not, and the status of each claim, following the companion note.

## Files changed against draft35

| File | Change |
|---|---|
| `ThePrestige/prestige_price_ch01.tex` | new |
| `ThePrestige/prestige_stair_ch01.tex` | new |
| `ThePrestige/prestige_ch01.tex` (How the Trick Was Done) | two remarks: `rem:whale-risk` before "Reference cannot be fixed from inside", and `rem:third-route` after the social-term discussion |
| `ThePrestige/prestige_lie_ch01.tex` | remark `lie:rem:bill` closing the stages section; a sentence at the elaboration conjecture; a sentence at "Deception is not the only bootstrap"; a paragraph after the last open question |
| `ThePrestige/prestige_stories_ch01.tex` | a paragraph after the Machiavelli remark; a paragraph after the density observation; two sentences on order in the We section; a sentence closing the AI section |
| `ThePrestige/prestige_cons_ch01.tex` | remark `cons:rem:first-person` in "Sentience and consciousness" |
| `ThePrestige/prestige_inh_ch01.tex` | a paragraph, "Where the races come from", in "One point, three registers" |
| `ThePrestige/prestige_breath_ch01.tex` | opening sentence: "The last chapter" is now "Chapter 76" |
| `TheTurn/turn_gslt_ch14.tex` (The Manufacture) | new §23.14 |
| `TheTurn/turn_sciencebot_ch05.tex` | a pointer after the three consensus-types results |
| `TheTurn/turn_sciencebot_ch06.tex` | a paragraph closing `rmk:consensus-missing` |
| `ThePledge/pledge_map.tex` | one item added to the list of unproved claims |
| `finding_mind.tex` | two `\input` lines; two clauses in the part opener |
| `bibliography.tex` | 36 entries appended |

Nothing else in the Pledge was touched, and nothing in the Interludes.

## Numbering

The six Prestige chapters after "Four Pressures, One Ledger" move up by two: Breath and Consent is 79, the simulation chapter 80, What It Is Like to Be a Bot 81, How Life-Like Is Life-Like Enough? 82, Inhabiting Choice 83, Any Future Metaphysics 84. Nothing before chapter 77 moves. INTEGRATION-NOTES-33 refers to "the Kant remark (ch. 82)"; that chapter is now 84.

## How the new chapters were made

The body of both chapters is the text of revision 4 of the note, converted by a script and then checked. The conversion re-keyed citations to the book's bibliography, replaced the note's references to *Finding Mind* with references to the chapter, observation or conjecture meant, moved labels into `pa:`, removed the status tags, applied US spelling, turned the two tables into floats and redrew the figure in grayscale. Written fresh for the book: both chapter openings, "What the manufacture leaves over", "Two propositions", and both "What is claimed" sections.

Three things were changed in substance, not only in form:

- The note's remarks about its own earlier revisions ("the first version of this note said…") are gone. The book states each point once.
- The prediction about depth moved from the list in chapter 77 to a paragraph in chapter 78, beside the proposition it depends on.
- The status of each statement is carried by its environment and by the closing section, as in the neighboring chapters, in place of the note's tags.

## What is proved, and what is not

Proved in the new text, all elementary: a quorum exists exactly when n ≥ 3f + 2u + 1; the constraint is on fractions; no quorum is both safe and responsive to one witness; equivocation needs an unobserved emission and a false report does not; agreement is not correspondence; an inconsistency has a finite certificate and, where derivability is undecidable, its absence has none; counting reported speech against the reporter convicts every truthful reporter of a disagreement; the four clauses of "Certificates cut the tower"; agreement is solvable where common knowledge is not attainable.

Conjectured: "Coining is cheap, ratifying is not" (77.1) and "Useful depth is bounded by the public record" (78.1). The second has not been checked against the guarded fragment.

Readings: (M), (L), (C), the regimes, the bill, the sensitivities, the path, quotation at both ends, the first-person index, and the identification of independence and overlap with the two inequalities.

## Things to check

These are places where the text goes beyond the note or the dialogue, changes an existing argument, or rests on something I did not verify.

1. **`rem:whale-risk` in "How the Trick Was Done".** It says the second existence proof weakens if sperm whales have no conflict of interest on what their codas concern. This is the one edit that qualifies an existing argument of yours. It is in your voice.
2. **`cons:rem:first-person`.** It says the first-person index from the quotation argument is neither sentience (chapter 33) nor consciousness (Definition 72.1). Revision 4 of the note points to the consciousness chapter for the step from a functional self to experience. Having now read that chapter's definition, I think the note's pointer is wrong and the book's wording is right. The note should be corrected to match.
3. **The label `ch:agreement`.** `ch:price` was already taken by a Turn chapter.
4. **Chapter 77's opening** says the Turn "has until now given the reader only the citations" to the consensus work. That is draft-history phrasing of the kind INTEGRATION-NOTES-33 counted. Cut it if you are gathering those.
5. **§23.14's status paragraph** follows the status table of the companion note. The split of comparability into check, promise and budget is newer than that note, which still lists comparability as simply not generated.
6. **The two sentences on order in "Four Pressures"** say the first lie can precede joint action. They qualify "story two is prerequisite" and are in your voice.
7. **The paragraph closing `rmk:consensus-missing`** reads a perpetual disagreement as "a process that has never been entitled to say no". That gloss is mine.
8. **The `pledge_map` item** is in your voice.
9. **The Breath and Consent opening** now names chapter 76 where it said "the last chapter".
10. **Spelling.** The rule turned "signalling" into "signaling" in the new chapters. The lying chapter uses both.
11. **The figure** in chapter 77 was redrawn from the note's in grayscale, with the same coordinates.

## What was and was not read

I read "On Lying as the Origin of Meaning" and "Four Pressures, One Ledger" in full, the relevant sections of "How the Trick Was Done", the definition and the sentience section of the consciousness chapter, the last two sections of Inhabiting Choice, the end of The Manufacture, and the two consensus passages in the Turn.

In the built PDF I checked the layout of every page of the two new chapters and of §23.14 on contact sheets, every sentence in which a cross-reference was substituted, the spelling conversion word by word, and the phrase list. I did not reread the two new chapters end to end after conversion.

## Bibliography

36 entries.

- **Verified by search (11):** Halpern and Moses; Moses and Rajsbaum; Barrett, Henzi and Dunbar; Aureli et al.; Conradt and Roper 2005; Sperber et al.; Aiyer et al. (BAR); Wiessner; Boehm 1993; Seeley and Visscher 2003 and 2004.
- **F1R3FLY documents (3):** the report AX-CN01, "Generating the consensus logic", "The price of agreement".
- **From memory, not checked (22):** Aikhenvald; Carneiro; Chapais; Cheney and Seyfarth 1988; Chwe; Conradt and Roper 2009; Cosmides; de Waal; Dwork, Lynch and Stockmeyer; Dunbar 1996; Fischer, Lynch and Paterson; Hockett; Krebs and Dawkins 1984; Lamport, Shostak and Pease; Mercier and Sperber; Nowak and Sigmund; Pratt et al.; Skyrms 2004; Suddendorf and Corballis; Tomasello 2014; Trivers; Zahavi.

Fourteen citations in the new chapters use keys the book already had.

## Not done

- **"Any Future Metaphysics"** gathers the limits that resolve into prices. Depth of mutual modeling is a candidate fourth instance and is not added there.
- **The Pledge chapter "Four Stories, and the One i Was Already Telling"** is untouched.
- **The agency chapter and the two "bot" chapters** were not read for this pass and carry no pointers to the new material.
- **The companion note** "Generating the consensus logic" is not updated for the comparability split or for anything in chapter 78.
- **The map's reading routes** do not mention the new chapters. Only its list of unproved claims does.
- **No experiments or simulations were run.**
- **The website** was not regenerated.

## Phrase standard

The new and rewritten text was checked against the draft32 list. Survivors are technical: "honest" for non-faulty members and for the honest baseline of calls, and "exactly when" in three statements of equivalence.

Suggested commit layout, as before: `FindingMind/draft36/src/`, `FindingMind/draft36/INTEGRATION-NOTES-34.md`, `FindingMind/draft36/finding_mind.pdf`, `FindingMind/draft36/DIFF-vs-draft35.patch`.
