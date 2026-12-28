# Integration notes — draft35

**A complete draft built on the committed draft34. Three new chapters, Part VI rebuilt, and the Origins part repaired. 987 pp (was 932), 0 errors, 0 undefined references or citations, 0 multiply-defined labels, 9 overfull boxes, the same nine as draft34 (four of them moved by four lines in `pledge_map.tex`).**

Revised the same day to add the copying-and-destroying material and the three hypotheses about mind (see "Second pass" below).

Sources: your dialogue with the reviewer (three attachments), your later note on no-cloning and no-deleting, `FindingMind/draft35/Notes_for_Revision_35_of_Finding_Mind.docx`, and `consensus-types/` as of commit `8a4b529` (27 December 2026).

## What is in this directory

- `src/` — the whole book. Builds as it stands with three `pdflatex` passes. Verified in a clean room from these files alone.
- `finding_mind.pdf` — the build of `src/`.
- `DIFF-vs-draft34.patch` — every change against draft34, including the three new files.

## Second pass

Added after your note on no-cloning and no-deleting. Chapter numbers did not change.

- **§41.8 "Copying and Destroying"** (`loc:sec:copying`). Your cartoon, in the Turn's voice; Proposition 41.3, that a family of states can be cloned if and only if its members are pairwise orthogonal, with proof; broadcasting for commuting mixed states; deletion against a copy (impossible) distinguished from erasure to an environment (possible, at Landauer's price); the passage to biology read as the emergence of copyable records and paid erasure; a remark on contraction, weakening and the exponential, with reflection as the way rho copies.
- **§41.11 "Three Hypotheses About Where Mind Is"** (`loc:sec:mind`). Your three hypotheses, preceded by the statement that no generally accepted, quantitatively grounded account of mind exists in either regime, and that the book is a candidate under the second, offered for criticism. The "not vanishingly rare" requirement is stated as you agreed, with the rate left to be measured.
- **Chapter 60**, Darwin section: heredity needs a clonable record. **Chapter 61**: Remark 61.3, destruction is paid erasure.
- One sentence each in the Turn's overview and its conclusion; two rows in chapter 41's status table.

Three things to check in this pass:

- **Remark 41.6, "A variant of the third"**, is the fourth case I raised and you queried. It is written conditionally and says nothing known favors it. Cut it if you do not want it.
- **The exponential reading** (Remark 41.5) is marked `cnj` in the status table, and the remark says what would have to be proved.
- **The cartoon stays in the Turn.** You did not say whether you wanted it in the Pledge in your own voice, so the Pledge is untouched.

## The six decisions, as accepted

1. **Locality chapter** in the Turn's physics part, after Complex Amplitudes.
2. **Pressures chapter** in the Origins part, after the Smith chapter.
3. **Clusters** defined by contract; the compact version kept as a special-case conjecture.
4. **Consensus-types** cited as three results with their finite-fragment scope; no chapter of its own.
5. **Pledge chapter 4** untouched; the Turn says where it corrects it.
6. **One complete draft.** You did not choose between one draft and two deltas; "prepare a new draft" was read as one.

## New chapters

| Ch. | File | Title | Label | Pages |
|---|---|---|---|---|
| 41 | `TheTurn/turn_causality_ch09a.tex` | Locality Is Not Given | `ch:locality` (`loc:`) | 559–572 |
| 50 | `TheTurn/turn_sciencebot_ch05a.tex` | Does the Arithmetic Land Near the World? | `ch:scales` | 611–616 |
| 60 | `TheTurn/turn_origins_ch04a.tex` | Pressures Toward Individuation | `ch:pressures` (`ind:`) | 655–668 |

## Files changed against draft34

| File | Change |
|---|---|
| `turn_sciencebot_ch05.tex` (ch. 49) | Rewritten and retitled "Massive Populations and What Limits Coordination". Raw neighborhood bound and cut bound as propositions with proofs; the 117-repetition calculation; the three consensus-types results; the area–volume illustration tied to Proposition 30.15. |
| `turn_sciencebot_ch07.tex` (ch. 52) | Rewritten. Coherence judgment and cluster by contract; compact special case as a conjecture; semitopology remark; contingent versus contextual disagreement. |
| `turn_sciencebot_ch09.tex` (ch. 54) | Rewritten and retitled "Open Gaps and a Program of Experiments". Eight gaps as they now stand; the four experiments with controls. |
| `turn_sciencebot_ch01.tex`, `ch06`, `ch08`, `ch10` | Introduction and organization; compactness remark no longer carries clusters; "What the Agent's Objects Are" added to ch. 53; "inevitable" withdrawn in the Discussion. |
| `turn_origins_ch04.tex` (ch. 59) | Density separated from access; the prebiotic wandering restated with no selection; a remark on which transition is Smith's. |
| `turn_origins_ch05.tex` (ch. 61) | Detailed balance replaces CPT; the conjugate-amplitude definition removed; ecosystem defined on a cluster by contract. |
| `turn_origins_ch01.tex`, `ch06`, `ch07` | Organization, gaps and discussion brought into line. |
| `turn_rholife_ch01.tex` (ch. 27) | One remark: no score one level out, either. |
| `turn_rholife_ch04.tex` (ch. 30) | "Levels are forced" restated as "bounded", with a remark; one sentence each in the claims and not-shown lists. The label is unchanged. |
| `turn_causality_ch09.tex` (ch. 40) | One closing remark pointing to the locality chapter. |
| `prestige_agy_ch01.tex` (ch. 70) | A remark that crossing is now the expected case; one sentence in the Bell coda. |
| `prestige_ch03.tex` (ch. 82) | A remark in your voice, "A fourth instance: the object". |
| `turn_conclusion_ch01–03.tex` | Summaries of the two parts; "What Remains to Be Done" reordered around formation and geometry. |
| `ThePledge/pledge_map.tex` | Five new items in the unproved list, the compactness item amended, one sentence on the origins route. |
| `ThePledge/pledge_related.tex` | One sentence in the Smith and Morowitz paragraph. |
| `finding_mind.tex` | Three `\input` lines; the Turn's overview for Parts V, VI and VII; three part openers. |
| `bibliography.tex` | 38 entries. |

Nothing in `Interludes/` changed. Pledge chapters 1–6 are untouched.

## Numbering

Three chapters were inserted, so numbers shift by one from 41, by two from 50, and by three from 60. Your notes used draft34 numbers; in draft35:

| Notes (draft34) | draft35 |
|---|---|
| 30 Enzymes and Individuals | 30 |
| 40 Complex Amplitudes | 40 |
| 48 Massive Populations | 49 |
| 49–52 Topology, Clusters, Apparent Ontology, Gaps | 51–54 |
| 57 Smith's Phase Transition | 59 |
| 58 Metabolism | 61 |
| 67 Where Does Agency Live? | 70 |
| 74 Breath and Consent | 77 |
| 79 Any Future Metaphysics | 82 |

## What the draft withdraws

Each withdrawal is stated in the text beside what replaces it.

- Fidelity as a squared path amplitude (ch. 49).
- The "No Error-Correction Escape" remark, and the gap that suggested a no-cloning-style proof (ch. 49, 54).
- The degradation conjecture for "any interactive GSLT"; it is false on a complete graph. Re-scoped to interposed media with a budget (Conjecture 49.1, same label).
- "It is a theorem about the communication geometry" (ch. 45).
- Clusters as maximal compact subpopulations, as the definition (ch. 52).
- "Ontologically disjoint" clusters with no formula in common (ch. 52).
- "Levels are forced by a finite r*" (ch. 30).
- "Inevitable entry into the basin" from density (ch. 59, 65, Conclusion).
- "CPT violation as the signature of life" (ch. 61, 65).
- "Inevitable structure" of the scale hierarchy (ch. 55).

Two of the outstanding sites of the retracted complex apparatus are closed by this: the fidelity definition and the conjugate-amplitude condition in the Metabolism chapter.

## What is proved, and what is not

Proved in the new text, all elementary: the raw neighborhood bound, the cut bound (Fano), marginals do not determine the whole (Bell states), three properties of budget-indexed influence, the characterization of clonable families, abundance as formation rate times residence time, the minimum of the two-term cost, and the replicator equation from birth and death rates.

Conjectured: the re-scoped degradation conjecture, the compact special case, differential persistence, recursive individuation, endogenous pressures, and Question 41.1 on recovering distance from cost.

Every row of the scale table is marked `imp`, computed from imported physics. I recomputed all figures in your notes before using them and they are correct.

## Things to check

These are places where the text goes beyond your notes or the dialogue, or rests on something I did not verify.

1. **Conjecture 49.1.** The re-scoping, bounded degree from a budget on open media, is mine.
2. **Proposition 41.2(c) and the Lieb–Robinson remark.** The no-influence-without-noncommutation statement and the one-line derivation of an influence bound for unitary interventions are mine. So is Question 41.1 and the suggestion that the toll plays the role of inverse speed.
3. **The Knill–Laflamme remark.** The reading that quantum errors must fail to learn the logical state, where classical faults need only fail to confuse two messages, is standard but is stated here in my words.
4. **The parallel-composition Bell state** in §41.4. It is a superposition of two configurations in the Hilbert space of Definition `wt:def:hilbert`. Check that this is a use of that definition you accept.
5. **"Which transition is Smith's"** (ch. 59). It says earlier drafts miscredited the heredity transition to Smith and Morowitz, whose transition is metabolic and planetary. I wrote that from your notes and general knowledge of the book, not from the text.
6. **The occupancy reading of n\*** (ch. 60). It reconciles a cost minimum with "no objective" by assuming residence time falls with cost and formation is not size-biased. Both are flagged as assumptions.
7. **The equilibrium caution on persistence** (ch. 60): at detailed balance the residence-time identity reduces to the Boltzmann weight, so persistence has independent content only in a driven system.
8. **The semitopology remark** (ch. 52) places Gabbay's structure inside a cluster and the cluster covering one level up.
9. **The axon example** (ch. 50). The five-century diffusion time is arithmetic. The micron-per-second motor speed and the action-potential time are order-of-magnitude figures from general knowledge.
10. **The Kant remark** (ch. 82) is in your voice and cites the First Analogy. Reword or cut as you see fit.
11. **The new `pledge_map` item on Pledge chapter 4** is in your voice.
12. **The gradient-coupled rule** (ch. 61) is restated with weights and a potential, and cites the Wegscheider condition of chapter 30.

## Bibliography

38 entries. I had said I would verify each against its source and did not get through all of them.

- **Verified by search this session (8):** Smith's essay in *Complexity and the Arrow of Time*; Macieszczak et al.; Donnelly and Giddings 2018; Matsumura et al.; Bény, Kempf and Kribs; Pati and Braunstein; Barnum et al.; Abramsky's no-cloning chapter.
- **Copied from the consensus-types sources (7):** the five F1R3FLY documents, Gabbay's semitopology paper, Gabbay and Zanolini.
- **From memory, not checked (23):** Cover and Thomas; Jeans; Navarro, Frenk and White; Milo and Phillips; Bergin and Tafalla; Sender, Fuchs and Milo; Reeh and Schlieder; Witten; Haag; Donnelly and Giddings 2016; Arkani-Hamed and Trnka; Feng et al.; Lieb and Robinson; Knill and Laflamme; Almheiri, Dong and Harlow; Smith and Morowitz 2004; Little; Montévil and Mossio; Simon; Hagan and Grason; Zwicker et al.; Zurek; Taylor and Jonker.

"Proofs as Channels" is entered under F1R3FLY.io because the source is set up for anonymous submission. Change the author line if you want it under your name.

## Not done

- **Pledge chapter 4** still tells the quark-agent story, by decision 5.
- **No chapter on the consensus-types work**, by decision 4. The book now cites it in five chapters and a reader has only the citations.
- **No experiments were run.** The four experiments are a program.
- **"Earlier drafts said…"** appears in about twenty new places (33 in the book, up from 12). That matches the practice of chapters 40 and 51, but a published edition may want them gathered or cut.
- **Chapter 48** still calls behavioral primes "computational quarks". It is a different use of the word and I left it.
- **`turn_origins_ch03.tex`** still calls replication a "structural inevitability". That sentence is about the existence of a fixed point, not about a population reaching it, and I left it.
- **The website** was not regenerated.

## Phrase standard

The new and rewritten text was written to the draft32 list and checked against it. Survivors are technical: "sharp boundary" (a literal surface), "honest-quorum intersection" (the term of art), and "exactly when" in one proof.

Suggested commit layout, as before: `FindingMind/draft35/src/`, `FindingMind/draft35/INTEGRATION-NOTES-33.md`, `FindingMind/draft35/finding_mind.pdf`, `FindingMind/draft35/DIFF-vs-draft34.patch`.
