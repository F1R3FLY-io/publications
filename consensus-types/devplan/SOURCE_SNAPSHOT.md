# Review inventory — 23 December 2026

Sources consulted for the development specification, with pinned revisions
where retrieved. The PDF bibliography links underlying research. P0 must
recheck live branch state.

* publications: https://github.com/F1R3FLY-io/publications/tree/4d4b675d618019c5957b4f01a172fa4a815955af
  * consensus-types/ (central rho/coalition paper, quorum-note, proof-carrying
    proposal, Cordial/Avalanche case studies and witness fixtures, extraction,
    temporal error correction, generalized channels, omnibus paper)
  * rho-combinators/f1r3comb-spec-v06.tex and f1r3comb-mat-spec-v05.tex
  * oslf/operational-semantics-in-logical-form.tex and oslf-checker-spec.tex
  * GSLT-intro/omnibus.pdf and drafts/Hypercube/main.pdf
  * f1r3lang/f1r3lang-ca-development-plan.tex and runtime refactor plan
* Saph1r3: https://github.com/F1R3FLY-io/Saph1r3/tree/205cdfb83aa009500b475ac7ebe8155540d428fe
  * README.md; f1r3comb/README.md; workspace Cargo.toml; lower/verify.rs and
    checker source. These serve as the specification and verification style
    precedent, not as certified consensus dependencies.
* f1r3node-rust master: https://github.com/F1R3FLY-io/f1r3node-rust/tree/d47206accaf1b14529b4830324a6ee1ee3c59efb
  * docs/designs/replication-boundary.md, docs/formal-verification.md, consensus
    neutral and admission design/context, docs/cordial-miners/README.md,
    docs/semitopology/, Cargo.toml, Casper code.
  * PR #651: https://github.com/F1R3FLY-io/f1r3node-rust/pull/651 — OPEN,
    feature/consensus-runtime-cordial, head
    263eddb47cdb7061b57f31c66f018585250abd85.
    Lifecycle trait in PR; ReplicationMedium semantics in design.
    Issues #624/#625 open. Master documentation describes Cordial Miners as
    cited only / coming soon. This does not rule out client-private work.
* f1r3lang.ai status.json (2026-12-21), agent/developer documentation
  https://f1r3lang.ai/ — describes 1bd3114, f1r3lang-ca/integration,
  f1r3lang-ddl, hand-off candidate (not released). Typed public channels, small
  terms, crisp conditions, limited equation matching. Graded engine not a
  deployed node feature.
* Working POPL manuscript Proofs_as_Channels.tex in prior session workspace,
  unpublished December 2026; not assumed in GitHub.
* F1R3FLY brand portal https://github.com/F1R3FLY-io/f1r3fly-brand-portal
  official dark developer-platform logos, League Spartan, Source Sans 3, palette.
* Primary sources: Cordial Miners DISC 2023 (arXiv:2205.09174); Snowman for
  Partial Synchrony (arXiv:2501.15904v1); Gabbay semitopology
  (arXiv:2303.09287) and Gabbay/Zanolini quorum logic (arXiv:2502.00892v2).
