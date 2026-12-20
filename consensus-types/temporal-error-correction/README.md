# Temporal Error Correction and Graded Decoding of Consensus
F1R3FLY.IO research discussion proposal, 20 December 2026.

## Contents

- `Temporal_Error_Correction.tex`: complete editable manuscript, including diagrams and bibliography.
- `assets/`: F1R3FLY dark-theme logo assets and font files from the organization's brand portal; the two OFL font licenses are included.
- `temporal_decoder.py`: dependency-free reference calculations and finite checks (Python 3 standard library).
- `TEST_RESULTS.txt`: recorded output from running all the checks.
- `parameter_comparison.csv`: exact rational local tail bounds, illustrative good-case window probabilities, and the constant-score crossing comparisons. An empty crossing count represents no crossing for the indicated constant support.

## Reproduction

In the unpacked directory, use a TeX Live installation with XeLaTeX, TikZ/PGF, fontspec, amsmath, listings and the other standard packages in the preamble. DejaVu Sans Mono should be available as a system font.

```sh
xelatex -interaction=nonstopmode -halt-on-error Temporal_Error_Correction.tex
xelatex -interaction=nonstopmode -halt-on-error Temporal_Error_Correction.tex
python3 temporal_decoder.py --csv > reproduced_results.txt
diff -u TEST_RESULTS.txt reproduced_results.txt
```

The manuscript is a companion to the coalition-logic, proof-carrying consensus and code-extraction proposals. Its numerical reference is Algorithm 3 and Section 8 of Snowman for partial synchrony (arXiv:2501.15904v1), not a production Avalanche implementation. The proofs concern explicit ideal-channel, conditional sampling and lock-interface hypotheses. Finite checks are not a machine-checked source simulation, network proof, compiler verification, or certification of a modified protocol. Deploy the new modes only as no-feedback monitors until the outstanding proof obligations are discharged; no irreversible host closure is authorized by this proposal.

The numerical comparisons use exact rational calculations for binomial and exponential evidence bounds. Decimal display values and the assumed .95 good-case success probability are illustrations, not benchmark observations.
