# Certified consensus prototype — F1R3FLY development specification v0.1

Engineering review draft, 23 December 2026. Research direction: L. Gregory
Meredith. Developed with Astra (AI research collaborator).

This package contains the editable XeLaTeX source, official F1R3FLY brand assets
and font licenses, a machine-readable requirements tracker, and the review
snapshot. It is a proposed engineering plan, **not** a deployed or certified
protocol, checker, compiler or code generator. All obligation statuses are
planned. The authority matrix and gates in the specification are normative
proposals for team review. Do not infer node support from draft interface names.

## Build
Use TeX Live or MacTeX with XeLaTeX, fontspec, AMS, PGF/TikZ, geometry, hyperref,
titlesec, fancyhdr, listings, needspace, booktabs, longtable, tabularx and
DejaVu Sans Mono. Run from the extracted directory:

    xelatex -interaction=nonstopmode -halt-on-error Certified_Consensus_Development_Specification.tex
    xelatex -interaction=nonstopmode -halt-on-error Certified_Consensus_Development_Specification.tex

The editable source uses the official black developer-platform identity with
A4 portrait adaptations. Source Sans 3 and League Spartan are bundled with
their OFL licenses; the official wordmark PDFs come from the F1R3FLY brand
portal. No external papers or repository source files are redistributed.

## Tracking
Import requirements.csv into the team's issue tracker. IDs are stable; keep
obligation evidence, status, reviewer and deviations linked to those IDs.
The profiles in the matrix are additive: coded and channel profiles require
their applicable exact-medium/authority prerequisites. "All" refers to all
relevant stages, and the monitor cannot commit. The PDF governs semantics and
acceptance; CSV is an initial tracking aid (not an admission manifest).

## Review status
See SOURCE_SNAPSHOT.md for exact GitHub revisions used and the current
integration gap. PR #651 was open on the date reviewed; reconcile it and any
client-owned Cordial implementation during P0. The plan assumes the eventual
synchrony variant and a closed initial native build. Dates are planning
targets, not commitments or confirmed conference dates.
