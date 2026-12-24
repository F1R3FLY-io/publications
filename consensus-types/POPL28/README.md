# Proofs as Channels — POPL-oriented working manuscript

**Author:** L. Gregory Meredith, F1R3FLY.io.  
**Date:** 23 December 2026.

This is the named scholarly working draft, not a submission-ready or accepted POPL publication. The author should independently check every proof, citation and experimental artifact. No other human authorship is asserted by the drafting tool. The Methods section expressly discloses research and drafting assistance from ChatGPT.

## Files

- `Proofs_as_Channels.tex`: self-contained LaTeX manuscript and bibliography.
- `checks.py`: standard-library Python finite sanity checks, corresponding to Table 2.
- `TEST_RESULTS.txt`: verbatim output of the executed checks.
- `README.md`: this note.

Build via `xelatex Proofs_as_Channels.tex` twice (or `latexmk -xelatex Proofs_as_Channels.tex`). Standard TeX Live packages, Latin Modern Roman and DejaVu Sans Mono are used by the XeLaTeX build. A pdfLaTeX fallback is in the preamble. The delivered PDF was built with XeLaTeX. No external graphics or proprietary fonts are required.

Run the artifact with Python 3.10+:

    python3 checks.py

This manuscript is presently laid out in a readable one-column article format. POPL submission requires conversion to the current PACMPL/acmart format, review of the current call, page-limit checks, and double-blind anonymization. The source supports hiding the named front matter and the provenance section using `xelatex '\def\AnonymousDraft{1}\input{Proofs_as_Channels.tex}'` (run twice), but that is **not a complete anonymization procedure**: also review the text, PDF metadata, artifact and self-citations according to the venue policy. Do not submit this named PDF.

## Primary sources consulted

F1R3FLY-io/publications, main branch, retrieved 2026-12-23:
- oslf/operational-semantics-in-logical-form.tex (second draft, Dec 1);
- oslf/oslf-checker-spec.tex (0.2, Dec 2);
- oslf/who-is-looking.tex;
- GSLT-intro/omnibus.pdf (July 23);
- drafts/Hypercube/main.pdf;
- consensus-types/consensus-types.pdf, quorum-note.tex/pdf, and the case-study, code extraction, temporal and generalized-channel papers.

The f1r3lang agent reference (`https://f1r3lang.ai/llms-full.txt`, generated Dec 21 at integration commit 1bd3114) was consulted for DDL/CFL status, joins and graded conditions. The paper uses abstract process notation; it is not claiming that its extensions execute in the current branch.

## Review priorities before submission

1. Consolidate the primary novel result around the proof-indexed channel interface, and compare carefully with EventML, session types and distributed refinement systems.
2. Mechanize the signed kernel and realization, then the branch certificate and channel simulation. Explicitly separate primitive evidence contracts, finite snapshot evaluation completeness and full logical entailment.
3. Produce one executable proof-to-term-to-channel chain on a useful Cordial instance, with verified data validity and receipt retention; compare the generated protocol with a hand-written baseline. The finite checks here are not that artifact.
4. Strengthen the distributed ledger and compiler refinement. Test actual invalid fragments, replay, premature state transitions, faults, reconfiguration, and multi-name atomicity.
5. Establish a complete probabilistic reduction from Snowman finality to monitored false-qualification events before any authoritative application. A graded witness and a risk bound are different objects.
6. Reformat to PACMPL and narrow claims and exposition to the actual artifact. Keep the author's substantive AI-use disclosure in the research methods.
