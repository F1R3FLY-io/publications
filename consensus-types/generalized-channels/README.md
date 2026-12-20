# Fault-Tolerant Realizations of Cut
## Proof-directed synthesis of generalized channels in rho calculus
F1R3FLY.IO research discussion proposal, 20 December 2026.

### Contents
- `Generalized_Channels.tex`: editable manuscript, diagrams, theorem statements, proofs and references.
- `assets/`: F1R3FLY dark-theme brand assets and typefaces from the brand portal; the included OFL files license the fonts.
- `channel_model.py`: dependency-free Python 3.10+ reference finite-state/field-arithmetic checks.
- `TEST_RESULTS.txt`: actual output for the supplied script.

### Reproduce
In the extracted directory, with XeLaTeX, TikZ/PGF, fontspec, amsmath, listings and the other TeX packages in the preamble, and DejaVu Sans Mono available:
```sh
xelatex -interaction=nonstopmode -halt-on-error Generalized_Channels.tex
xelatex -interaction=nonstopmode -halt-on-error Generalized_Channels.tex
python3 channel_model.py > reproduced_results.txt
diff -u TEST_RESULTS.txt reproduced_results.txt
```

The source model is an explicit finite typed asynchronous store; the target assumes a shared atomic occurrence authority and correct verified recovered values. The tests exhaust that one finite example, not the full calculus. The proof of generalized channel substitution is an abstract forward simulation for the stated fragment. The Python script is not an executable rho compiler, distributed protocol, cryptographic verification, or source-level Snowman implementation.

The Cordial Miners instance reuses the receipt-refined holder result from *Consensus as Error Correction*. In particular, verified codeword binding and three correct serving holders are required. The Snowman instance reuses the pre-draw domination and stable-lock results from *Temporal Error Correction and Graded Decoding of Consensus*; the illustrative bounds are not network benchmarks or unconditional finality guarantees.

No production admission, live shard changes, or publication to GitHub were performed. Any concrete distributed matching, transport, mobility/reflective translation, timing and liveness, cryptographic security, Rust compilation and host closure policy require the respective proofs described in the manuscript.
