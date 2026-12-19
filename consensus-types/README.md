# Proof-carrying consensus for F1R3FLY

Research proposal / discussion draft, 19 December 2026.

This source bundle accompanies the branded research proposal. It is editable and
intended for internal technical review and possible incorporation into the
F1R3FLY-io/publications consensus-types directory after review.

## Contents

- Certified_Consensus_Proposal.tex — complete research proposal, with mathematics,
  inference rules, diagrams, abstract protocol arguments, and bibliographic links.
- assets/ — official F1R3FLY.IO dark-background logos and brand fonts. Font
  licenses are included. The brand assets originate in
  https://github.com/F1R3FLY-io/f1r3fly-brand-portal (November 2026 kit).
- paxos_small_check.py — a standalone finite-state safety check and mutation
  negative control. This is not a mechanically verified protocol or Rust plugin.

## Build

Use XeLaTeX (TeX Live or MacTeX with standard LaTeX extras, PGF/TikZ,
fontspec, AMS math, hyperref, listings, and DejaVu Sans Mono installed).

    xelatex -interaction=nonstopmode -halt-on-error Certified_Consensus_Proposal.tex
    xelatex -interaction=nonstopmode -halt-on-error Certified_Consensus_Proposal.tex
    xelatex -interaction=nonstopmode -halt-on-error Certified_Consensus_Proposal.tex

The source contains the font paths relative to the source file; run the commands
from the extracted source directory. The PDF is A4 portrait and uses the official
dark developer-platform identity, adapted for a long technical manuscript.

## Reproduce the finite model check

Use Python 3.10 or later with no third-party dependencies:

    python3 paxos_small_check.py

Expected result: 3776 reachable states in the correct model and no conflicting
certificates. The broken maximal-prior-selection mutant should report conflicting
certificates after discovering 4527 states. This model is deliberately bounded
(3 acceptors, 2 ballots, 2 values); it abstracts authentication, storage
failures, scheduling and network behavior and does not check liveness.

## Status

This is a proposal. The mathematical arguments and restricted rule schemas
are supplied for review. The full mechanization, compiler, node integration,
runtime and admission certificate have not been implemented. The Rust and rho
snippets are schematic. The cited research and repository materials are linked
in the paper; no external research papers are redistributed in this archive.
