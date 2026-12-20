# Consensus as a Communication Substrate
## F1R3FLY.IO — omnibus position paper, discussion draft

This archive contains the editable XeLaTeX manuscript and the brand assets required to typeset it. The paper synthesizes the five research proposals and the companion client deck in the F1R3FLY-io/publications repository, under `consensus-types/`. The bibliography links to those proposals; Appendix B records the source identities reviewed.

### Build

Extract the archive and enter its root directory (the directory containing the .tex file). Compile using a contemporary TeX Live or MiKTeX distribution with XeLaTeX, TikZ/PGF, fontspec, AMS mathematics packages, geometry, longtable, tabularx, listings, hyperref, fancyhdr, titlesec, needspace and enumitem. DejaVu Sans Mono must be installed on the system. Source Sans 3 and League Spartan fonts are included in `assets/` with their OFL licenses; the F1R3FLY logo PDFs are from the organization's brand portal.

Run:

```sh
xelatex -interaction=nonstopmode -halt-on-error F1R3FLY_Consensus_Position_Paper.tex
xelatex -interaction=nonstopmode -halt-on-error F1R3FLY_Consensus_Position_Paper.tex
xelatex -interaction=nonstopmode -halt-on-error F1R3FLY_Consensus_Position_Paper.tex
```

The output is `F1R3FLY_Consensus_Position_Paper.pdf`. The bibliography is embedded in the manuscript, so BibTeX/Biber is not needed. Figures and diagrams are typeset from editable TikZ source. The official logos and font files are bundled instead of relying on a live network request.

This is a research synthesis and proposed engineering agenda, not a production certification or a fresh mechanization of the referenced theorems. See Appendix A for the status of each result and its remaining realization obligations.

Source publications: https://github.com/F1R3FLY-io/publications/tree/main/consensus-types

Brand portal: https://github.com/F1R3FLY-io/f1r3fly-brand-portal
