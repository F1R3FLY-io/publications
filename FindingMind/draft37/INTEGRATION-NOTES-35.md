# Integration notes — draft37

**A complete draft built on the committed draft36. Two new Prestige chapters, a revised definition of sentience in the Turn, and edits to fifteen existing files. 1056 pp (was 1021), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes, the same nine as draft36.**

Sources: the working note *Presence*, revision 4 (`FindingMind/draft37/presence-notes-draft37-v4`, as committed 30 December 2026); the generic dynamic consensus memos in `consensus-types/agentic-implementation-coordination`; and the dialogue of 28–30 December, including the confluence observation that came out of presenting the notes.

## What is in this directory

- `src/` — the whole book. Builds as it stands with three `pdflatex` passes. Verified in a clean room from these files alone.
- `finding_mind.pdf` — the build of `src/`.
- `DIFF-vs-draft36.patch` — every change against draft36, including the two new files.

The directory sits beside the `presence-notes-draft37-v*` folders already in `FindingMind/draft37` and does not touch them.

## The four decisions, as accepted (30 December)

1. Presence goes directly after "The Staircase and the Quotation Mark".
2. The revised definition of sentience (an internalized reward and punishment system tracking the trend of the gap between prediction and outcome) is the one that was always meant. The level-based definition is replaced, and *suffering* is reserved for sentience recorded by the certified "I".
3. The proposals not yet adopted go in, labelled as conjectures. This is the generative phase; cutting comes later.
4. Memory gets its own chapter, with room to recall RSpace and the rho normal form.

## New chapters

- **Chapter 79, "Presence"** (`ThePrestige/prestige_pres_ch01.tex`, label `ch:presence`, pp. 889–908, namespace `pr:`). The theme as an epigraph; the inward turn and what the biology supports; two ways to be one (islands and seas, the poor man's consensus, Proposition 79.1); the certificate is the "I"; the same "I" (the turn-over construction and the Ship of Theseus); coherence, learning against lurching, the fingerprint, the definition of presence, a four-step ladder; sentience, consciousness as a managed oracle, the definition of suffering, the terms together; the theory tested (the developmental record and Table 79.1, twelve predictions with what would refute each); artificial agents; literature; qualifications; what is claimed.
- **Chapter 80, "Memory: The Ledger and the Store"** (`ThePrestige/prestige_mem_ch01.tex`, label `ch:memory`, pp. 909–916, namespace `mm:`). The normal form (Observation 80.1) and its identity with the table of Chapter 24; two memories; evidence composes (Observation 80.2); retrieval; names as context; the ledger (state and history, finality as consolidation, interference as contention, storage paid for); the brain is sharded; what the "I" remembers; qualifications; what is claimed.

## One thing here that was not in the note

**Proposition 79.1, "What confluence saves".** The plan promised an attempt at "the quorum modalities trivialize on the confluent fragment". What can be proved honestly, in the frame of Chapter 77, is this: if every non-faulty member attests a value fixed by the shared evidence, whatever the order of service, then safety needs only `q ≥ f+1`, a live and safe quorum exists iff `n ≥ 2f+u+1` (against `3f+2u+1`), and at `f=0` a quorum of one is safe and `n−1` absences are tolerated. The proof is four lines. Clause (i) is the known f+1-matching-replies rule for replicated deterministic services. The reading built on it is new: **overlap is the price of autonomy** (the `f+u` members between the two bounds are what a community pays for its honest members being allowed to differ).

The statement about the rho fragment and the generated logic is **Conjecture 79.1** and has not been checked against anything. The single-sender, single-receiver fragment is a first guess.

This also corrects something said in conversation: confluence does not tolerate only "a small u". In this frame it tolerates `n−1` absences. What it cannot tolerate cheaply is `f`.

## The sentience revision (Chapter 33, Part IV)

`TheTurn/turn_suffering_ch01.tex`. The file name and the label `ch:suffer` are unchanged, so no reference breaks.

- Chapter title: "Suffering: A Learner's View of Its Own Account" → **"Sentience: A Learner's View of Its Own Account"**. Part IV title: → **"Sentience: Forecast, Homeostasis and the Learner's Own Account"**. Both are one-line reversions if unwanted.
- New paragraph after the opening, saying the earlier definition was a poor articulation and stating the intended one.
- New **Definition 33.4 (Forecast, gap)**: the forecast is the learner's prediction of its own next reading; the gap is the distance between prediction and outcome; a setpoint is the forecast that does not move, so the homeostatic account and the debt to Solms stand as the special case.
- New **Remark 33.3 (The model of the budget)**: the forecast is the "secondary budget"; it is a formula about the account and not a component of it, so it is not a return to the withdrawn budget-line account.
- **Definition 33.5** (label `suf:def:suffering`, kept) is now **Sentience**: the assayed trend of the gap, `ς_i(t) = γ_i(t−1) − γ_i(t)`; positive is reward, negative is punishment. The symbol `ς` now denotes this.
- New **Remark (It is a derivative)** and **Remark (The dark room, and why "mortal" is still needed)**.
- Propositions restated for a forecast: the signal is derived, not posited; sentience and wealth are independent (proof rewritten); a setpoint changes preference at fixed wealth (unchanged, with a sentence extending it).
- §33.6 says where the word *suffering* went.

Vocabulary sweep in consequence, each read in context: `finding_mind.tex` (Part IV synopsis, part title and box, the reader's diagram, new macros `\fcast`, `\gap`, `\indep`), `pledge_map.tex`, `prestige_cons_ch01.tex` (the sentience/consciousness table and two remarks), `prestige_gaps_ch01.tex`, `turn_conclusion_ch01.tex`, `turn_conclusion_ch02.tex`, `turn_entropy_ch01.tex`, `turn_origins_ch07.tex`.

**To look at.** `prestige_gaps_ch01.tex` recorded that an earlier draft drove sentience "by a reinforcement signal on predictive accuracy" and that this was withdrawn. Draft 37 brings prediction back. The added sentence says what is different this time: no reward magnitude is supplied, because the signal is the change in the learner's own gap. Check that this is the distinction you mean.

## Other files changed against draft36

| File | Change |
|---|---|
| `ThePledge/pledge_ch02.tex` (The Ordinary World) | one sentence after the driver's-seat question, pointing to Chapter 79 |
| `ThePledge/pledge_map.tex` | diagram node; one item on what Chapters 79–80 prove; sentience wording |
| `ThePrestige/prestige_agy_ch01.tex` | Remark `ndo:rmk:poorman`, "An island is a poor man's consensus", before the filtration proposition |
| `ThePrestige/prestige_cons_ch01.tex` | table row; "forecast" for "setpoint" in two remarks; a pointer to the gaggle case; a sentence giving the first-person index its work |
| `ThePrestige/prestige_stair_ch01.tex` | one clause handing off to Chapter 79 |
| `ThePrestige/prestige_psy_ch02.tex` | a paragraph in "How life-like is enough?" on the second decomposition (three of the four) |
| `TheTurn/turn_real_ch01.tex` | a sentence in the claims remark pointing to Chapter 80 |
| `finding_mind.tex` | two `\input` lines; the Prestige part epigraph gains a clause for each new chapter |
| `bibliography.tex` | 63 new entries in a marked block at the end |

## Decisions i made that you did not make

1. **Memory follows Presence, not the reverse.** You agreed Presence goes after the Staircase; with memory split out, i put it immediately after, because it needs the inward turn and the certified "I". Presence forward-references it for predictions T6–T8. Swapping the two `\input` lines would also need the two chapter openings rewritten.
2. **Chapter and Part IV retitled to "Sentience".** Follows from decision 2, but you did not ask for the titles to change.
3. **The developmental evidence sits in the tests section of Presence**, not in the section on the same "I".
4. **The ladder** (parts and races; a certificate; a fenced chain; presence) is carried over from the deck. It is an arrangement and not in the note.
5. **Dennett** is cited beside Gazzaniga for the narrative self, and **Schacter and Addis** for remembering and imagining as one system. Neither was in the note.
6. **Not adopted, and said so in the text:** the fingerprint (Conjecture 79.3), the four clauses (79.4), the stratified oracle (79.5), the countable/dependent-choice mapping, the predictions.

## Not done

- The first-person pointer in *The Price of Agreement* note (revision 4) is still uncorrected; the book chapter was already right.
- "What These Chapters Owe" (Chapter 73) did not gain gap items for Chapters 79–80, since it closes the first part of the Prestige and they are in the second. Their open items are in their own "Qualifications" and "What is claimed" sections.
- `prestige_psy_ch01.tex`, "Breath and Consent", "Inhabiting Choice" and "Any Future Metaphysics" were not revised to use presence. Chapter 79 points at "Inhabiting Choice" for the confluent case in one sentence without having been checked against that chapter's argument in detail.
- The Substack piece, the website and the deck are untouched by this draft.
- The worked instance AX-DC01 was not read; §79.4 rests on the two memos.

## References

Of the 63 new entries (three are internal documents), these were checked against a bibliographic source in the sessions that produced the note or this draft: Ainslie, Akers, Ameloot, Andermann and Lowell, Barrett and Quigley, Ben-Or, Berridge (2018), Berridge and Robinson (1998, 2016), Betley, Chandra–Toueg, Chandra–Hadzilacos–Toueg, Del Giudice, Driscoll, Ford and Mathalon, Friston–Thornton–Clark, Gazzaniga, Guskjolen, Hawkins, Joffily and Coricelli, List and Pettit, Marshall, Oudeyer, Roberts and DelVecchio, Sameroff and Haith, Schacter and Addis, Spalding, Sterling, von Hippel and Trivers.

Content checked, with volume, pages or year from memory: Augustine–Lee–Oka, Bhardwaj, Bleidorn, Hellerstein and Alvaro (the arXiv version was checked; the CACM details are from memory), LeDoux (2012), Leib, Panksepp.

**Cited from memory and not checked:** Afriat, Anderson, Arrow, Brattka–Gherardi–Hölzl, Castro and Liskov, Geschwind, Haig, Hobbes, Kurzban, LeDoux and Brown, McClelland–McNaughton–O'Reilly, Milner (Functions as processes), Minsky, Nader, Parfit, Schmidhuber, Schneider, Scoville and Milner, Seth, Sherrington, Teyler and DiScenna, Tulving and Thomson, White, Wittgenstein. Most are standard and i am confident of them, but they should be checked before publication. The book's bibliography does not carry the note's status marks.

## Checks run

- Baseline: committed draft36 `src` builds unchanged.
- Three `pdflatex` passes on `src/`: 1056 pp, 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes (the draft36 nine; one new one in the consciousness table was found and fixed).
- Clean-room build from a copy of `src/` with all generated files removed: same result.
- Pages viewed as images: 503–504 (the new definitions in Chapter 33), 891–892 (Definition and Proposition 79.1), 903–906 (terms table, tests, Table 79.1), 909–910 (Chapter 80 opening and the normal form).
- Not done: a read of the two new chapters end to end in the PDF, and a read of every changed passage in its typeset context.
