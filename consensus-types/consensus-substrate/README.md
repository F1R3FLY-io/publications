# F1R3FLY.IO — Consensus as a communication substrate
Client discussion, 22 December 2026.

- F1R3FLY_Consensus_Substrate.tex: 16:9 editable LaTeX presentation (native vector TikZ exhibits, live text and mathematics).
- PRESENTER_NOTES.md: slide-by-slide narrative, qualifications, numerical derivations, source links and meeting prompts.
- assets/: official F1R3FLY.IO logo files and brand fonts with OFL licences.

## Rebuild
Unpack into a directory. With XeLaTeX, fontspec, TikZ/PGF, amsmath, xcolor, graphicx, hyperref and geometry installed, run twice:
```
xelatex -interaction=nonstopmode -halt-on-error F1R3FLY_Consensus_Substrate.tex
xelatex -interaction=nonstopmode -halt-on-error F1R3FLY_Consensus_Substrate.tex
```
The second pass resolves absolute position anchors. The slides are not a PPTX or a benchmark report. All numeric comparisons are either sourced paper-model results or explicitly stated arithmetic scenarios. The pilot is a proposed timebox, not a production commitment. The existing F1R3FLY companion proposals remain research results with conditional proofs and finite tests; source-state, distributed runtime, cryptographic and compiler realization work remains.
