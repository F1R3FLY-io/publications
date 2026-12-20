# Consensus as error correction: extracting codes from coalition proofs

F1R3FLY research discussion draft, 20 December 2026. The proposal extends the
consensus-types programme with a conditional relational separation theorem,
a holder-proof-directed code construction, and a coded Cordial Miners
refinement. It is not a production consensus or data-availability certificate.

## Manuscript

Build the branded source (official F1R3FLY dark-background logos and fonts
from https://github.com/F1R3FLY-io/f1r3fly-brand-portal, November 2026 kit;
font licenses included) with XeLaTeX (TeX Live or MacTeX including LaTeX
extras, PGF/TikZ, fontspec, AMS math, hyperref and listings, and DejaVu Sans
Mono):

    xelatex -interaction=nonstopmode -halt-on-error Proof_Directed_Code_Extraction.tex
    xelatex -interaction=nonstopmode -halt-on-error Proof_Directed_Code_Extraction.tex

## Reproduce the finite checks

Python 3.10+; no third-party dependencies.

    python3 extract_codes.py

TEST_RESULTS.txt captures the observed results. The script tests:
* relational separation vs. enumerated corruption balls for all 120 pairs
  of binary words of length four; 124 admissible observations in a
  multi-witness example;
* positive proof-expression holder projection, 609 receipt/fault cases,
  absence of additional capacity from reused identities;
* GF(11) [7,3,5] Reed–Solomon encoding/interpolation, 46,585 combinations
  (all messages and 3-position information sets), 1,331 generator/syndrome checks, and minimum distance 5;
* an explicit ambiguity above the raw error/erasure correction bound;
* two nonnested closed blocklace views, nested finality witnesses, all
  ordered payload recoveries and prefix compatibility;
* rejection of invalid, duplicate, wrong-context or expired receipts, an
  arbitrary non-codeword commitment, and incomplete recovery.

The retained cordial_witness.py is the preceding case study's finite
checker and is imported for the actual nested witness and ordering tests.
Run it separately for its original four-miner tests.

The in-memory commitment oracle checks membership in a valid encoded word
but holds the complete codeword. It is NOT a succinct commitment, a real
opening proof, cryptographic signature checking or a storage-optimized
implementation. The blocklace fixture abstracts signatures and hashes and
does not implement adversarial network delivery, source timing, persistence,
full liveness, runtime resource accounting, formal kernel checking or Rust
compilation. Passing the finite tests does not mechanize the general
theorems in the manuscript.
