# F1R3FLY | Dev 2 — Initial readiness and T02 preparation

**24 December 2026 · Offline draft 0.1 · For Meredith and Manager Agent**

**Disposition:** Preliminary design and evidence register. Not an implementation, checked proof, verified node capability matrix, T03 dispatch, or admission decision. All obligations remain open. No repo worktree, branch, commit, dependency change, or node execution was created. This is the first small piece of the initialization assignment; do not use it to authorize live integration.

## 1. Input receipt and limitations

The launch brief identifies these required repository pins (reported, not independently verified):

| Repository | Required revision |
|---|---|
| publications | 6d9840ad580bc931927d267ae036d3c658cd4a00 |
| f1r3node-rust | 575e9d9e98e9786ed273b57335e3a1358b1cdb8c |
| mettail-rust, dependency pin | 8617ef98311f49623bdb90a261fc4bb7668c216a |
| rholang-rs, Cargo only | 360a286142421d349504fdedce0f2d5d8e78391f |

The mettail docs revision e754e9a7 remains unresolved to a full SHA. The workspace had no Git worktree for these repositories. Read-only `git ls-remote https://github.com/F1R3FLY-io/publications.git HEAD` and the equivalent command for f1r3node-rust failed SSL certificate validation. Pinned publication and node HANDOFF links were also inaccessible via web retrieval. No TLS bypass was attempted. No lockfile or actual source has been inspected.

These saved Library copies were retrieved and hashed locally, but their byte equality to the pinned repository sources is **unverified**.

| Input | Observed SHA-256 (raw file bytes; not proposed artifact IDs) |
|---|---|
| F1R3FLY_Certified_Consensus_Development_Specification.pdf | ad3d425297ecce27a39f3b4571cc1e9c439f595f0aa97647be3827912a2af0d4 |
| F1R3FLY_Proof_Carrying_Consensus_Proposal.pdf | 429d7a8b431c52d24c2085ced24f5f18f541f57c18fd3f92b4a556d542333bae |
| F1R3FLY_Fault_Tolerant_Realizations_of_Cut_Proposal.pdf | b39761753141effc63786eb8a54c6554c47f3327f4711ba30bf9e6bb998091a5 |
| F1R3FLY_Consensus_Development_Tranches.xlsx | adaa8c64a077bda2d3a40694f151bd55656298e5cb2e35a106a4060f14036908 |
| F1R3FLY_Consensus_Tranche_Dependencies.pdf | 07811b0527a8a64ae10b44aa1a57c3d113c727bbf98c2c48a271be5785529c4f |
| F1R3FLY_Consensus_Tranche_Manifest.zip | 16d58450ebe67d2d762da2c4f1872ad0707df0ab2b3601d9573885651f29e1e3 |

Read relevant specification sections 1–4, 6–9 and proposal sections 3–10, 11 (selected), plus the cut proposal abstract and relevant occurrence/refinement passages. Inspected workbook tab names and relevant rows, dependency diagram extracted text, and manifest structure/counts. Observed 29 tranches, 49 edges, 42 requirements, 16 obligations. Workbook still describes CI scaffolding and older proposed interface/PR; launch brief overrides these with local-only commands and pinned actual API reconciliation. Other pinned common reading, T01's accepted profile, Dev 1's actual rule table, and HANDOFF/ground types/collections/mettail decision logs remain unread.

Sources: Specification v0.1 (23 Dec 2026), §§2–4, 6–9, especially REQ-A01–A03, K01–K09, M01–M03, L01–L03, P01–P04; Proof-Carrying Consensus Proposal (Dec 2026), §§3–10; Fault-Tolerant Realizations of Cut (20 Dec 2026), §§5–8. These are proposed mathematical/engineering contracts, not evidence of deployed support. Research direction L. Gregory Meredith, developed with Astra; this memo is AI-assisted Dev 2 preparation, not independent review.

## 2. Rule-to-realizer design sketch

### 2.1 Semantic representation is a gate

REQ-K02 describes distinct signed evidence bits for each indexed assertion, including neither (unknown) and both (conflict). The earlier Proof-Carrying Consensus Proposal §3 instead translates Gabbay thresholds ↑b and ↑t to a coherent pair with ↑t implying ↑b: negation at ↑t requires a proof of not-↑b, not absence of a received ↑b witness. Threshold b is not the independent signed conflict bit. Do not silently identify either representation or apply De Morgan rules from one to the other.

Dev 1 must deliver the exact signed connectives and modalities, contextual indices, domain closure predicates, structural rules, and designation of runtime vs ghost premises. No runtime negative from a timeout, unavailable remote participant, exhausted resource, failed positive check, or missing record. Negative evidence must be authentic for the signed assertion or established under a certified closed-domain predicate. A verified signature means the signer made a statement; not that the statement is true. Both signs can be recorded; conflict cannot authorize commit. Static proof of global validity is not by itself constructible runtime evidence.

### 2.2 Continuation convention

Let J = (sign or explicitly versioned threshold, formula, logical index, observer, context, theory, profile), and W(J) a separately defined evidence type. Use a judgement

    E; Γ; Δ ⊢ P ▷ r : W(J)

where Γ is reusable pure evidence, Δ contains linear/affine capabilities and r is a fresh one-shot result port controlled by the caller. Each checked derivation D elaborates to R[D](r), with explicit type derivation and source map. Only when it emits is its result claimed sound; liveness is separate. Pairs are ordered by rule argument positions. Joins nominally consume distinct occurrences; a reusable proof DAG node does not duplicate a one-shot capability.

The following is an **abstract notation** for the proposed rho core, not compilable first-drop f1r3lang code.

    R[and-intro(D1,D2)](r) =
      new a,b in (
        R[D1](a) | R[D2](b) |
        for(x <- a & y <- b) { r!(Pair(x,y)) }
      )

For unary elimination use a fresh result port, receive then project/match; for cut use a fresh producer/consumer channel, capture-avoiding substitution, and split Δ. A consumer must not rerun an already-consumed capability. A case branch carries the same permissible linear context accounting; no implicit replication of linear tokens.

### 2.3 Candidate schema-to-term inventory

These are realizers contingent on the matching checked schema. The proposal's threshold rules supply examples; the negative duals below are **conditional on Dev 1 selecting those clauses**, not additional proposed language rules.

| Candidate logical clause | Realizer and required guard |
|---|---|
| Assumption, signed atom, signed fact | Receive typed evidence from explicitly authorized primitive or checked derivation; verify semantic provenance, signature where applicable, exact context, sign and assumption reference; no fabricated evidence. |
| Positive conjunction I/E | Fresh distinct child ports, atomic join then ordered pair; project checked pair at elimination. |
| Positive disjunction I/E | Selected Tag(left/right, proof); consume tag and only its checked branch continuation; no untagged validity claim. |
| Negative conjunction I/E **if** negative semantics is disjunctive | Tagged negative premise; eliminate by cases, not by inventing the other negative premise. |
| Negative disjunction I/E **if** negative semantics is conjunctive | Collect both explicit negative witnesses using join; projection. |
| Negation | Only the exact Dev 1 sign/threshold conversion. A threshold complement requires constructive refutation or closed decision proof; no timeout-based conversion. |
| Implication / MP-W / MP-S | Signed rule admits executable lambda/typed continuation or selected case proof only if constructive. Proposal MP requires definitely true antecedent, not merely designated truth. Verified substitution and resultant threshold. |
| ∃ and ∀ | Dependent pair (actual value, witness of substitution); unpack with scoped binder. For universal, exact declared finite carrier and a product keyed by every member; checked instantiation. If negative quantifier semantics is dual, exchange product/sum using negative evidence. Empty carrier behavior explicit by rule, never default. Unbounded quantifiers stay ghost unless a proved constructive function and termination domain are supplied. |
| Member box / diamond | Box: exact finite member product at one open; diamond: actual member and evidence. Eliminate via checked membership or existential unpack. Negative forms follow only the frozen signed clauses. |
| Open quantifiers and coalition E | E: dependent pair (admissible nonempty Q, checked evidence product indexed to Q), optionally local membership if the rule requires it. E-E unpack; no claim at nonmember. ∀Q: all declared finite opens or justified basis reduction. Distinctness and scope checks for both. |
| Contraquorum D | Universal over open Q, existential member witness for each Q. A hitting set can compress only pointwise evidence with a checked coverage proof; open-sensitive predicates require per-Q evidence or a transport theorem. |
| Truth tests, constants, equality, substitution, threshold | Constructor invoked only under checked side conditions/finite decision table; threshold t→b is allowed only for that threshold representation. Check sort, binder depth, exact normalized context and supported equations. |
| Structural intersection / honest-intersection | Ghost proof; an existential correct party is not a runtime oracle. Frame membership/actionability checks may be pure constructive primitives if certified. |
| NEXT/PREV and induction/coinduction | Logical index transition checked against declared stage domain and actual recorded evidence. Stage zero predecessor clause explicitly handled by rule. Timers cannot manufacture future evidence. General induction/fixed point usually ghost; executable recursion requires admitted guarded state transition, proof of safety, separate progress premises. |
| Cut / certified state axiom | Fresh scoped continuation, explicit resource split; host effect request vs authenticated completion distinct. Erase only verified ghost steps. No ambient authority, unguarded recursion, cycles in proof DAG or arbitrary classical proof extraction. |

Dev 1 handoff: specify each rule ID, polarity/threshold, exact ordered premises and context substitutions, side conditions, sort and linearity, runtime evidence constructor versus ghost classification, and whether a formal elimination is constructive. The table then becomes a coverage/refusal register. Until that exists no per-rule coverage claim.

### 2.4 Dynamic distinct-identity collector

Generate from the checked coalition schema and an explicit admissibility predicate, **not** a fixed Cordial oracle or a predetermined subset of honest parties. A collector statement key should include the theory and profile, shard, epoch, logical index, observer, proposition/sign, exact context (including open or a proved uniformity domain), and target witness/statement digest. Distinguish that shared target from the per-piece witness digest: differing valid pieces from one identity must not increase its count. Bind the latter to each authenticated member record. Manager/Dev 1 must ratify the precise interpretation of witness digest in the key.

Abstract one-shot state machine (not actual node syntax/API):
- Input event plus an exclusive private state token. Validate canonical evidence envelope, epoch/context, declared member identity and semantic evidence contract **before** admitting.
- Add valid evidence indexed by distinct identities; idempotently suppress exact duplicate records. Preserve conflicting provenance separately, including incompatible authored blocks; do not overwrite them or infer that members are honest. A record used in a positive witness must satisfy the appropriate rule, not just provide a vote.
- If a checked support exists, choose deterministically among currently available valid supports (canonical policy-defined ordering), pack exact selected member evidence and admissibility proof, consume terminal one-shot result capability. Otherwise rearm with the state token. Selection may not wait for preferred unavailable parties unless separately justified.
- Open-dependent evidence must be collected in each proper Q/context. Reindexing requires a checked identity/inclusion/uniformity rule; no merging of incompatible contexts. Do not let a proof of existence become proof of every open.
- Bounds: per collector at most |V| counted identities for a fixed one-witness-per-member case, but separate retained evidence/alternatives/conflicts per identity, multiple contexts and repeated collectors have distinct finite budgets. For n=4/7 baseline profiles, distinct counted slots ≤4/7 and selected q=3/5, if T01 agrees. These are design examples from §4.1, not live limits or tested counts. General opens may be exponential; prove basis simplification where permitted or cap and refuse unsupported profiles rather than omit branches. Nested depth, encoded bytes, proof nodes, context count, equivocation retention, per-identity queue and storage must be fixed by T01/T03; no numeric resource cap is assumed beyond reported node limits. Saturation is diagnostic/backpressure or loss of conditional progress, never negative evidence.

Canonical ordering within *one emitted witness* does not imply schedule-independent witness choice. Two arrivals may lead to different valid supports; observer must tolerate that or a protocol rule must specify stronger choice. Preserve a replayed decision/event and its evidence exactly. If conflict arrives after an earlier witness, the witness records its indexed observation; authority evaluation is separate. Do not equate local absence of conflict with global consistency.

Cordial-specific shape for Dev 3 confirmation: approval is a positive, closed ancestor observation, including rejection of equivocation within the validated closure; ratification is a dependent product of distinct approvals over a selected support; SR is a second product of distinct authors each with Rat(cl(c), target). A union of several outer contexts cannot substitute for each inner closure, even if the signer sets agree. Election and wave cutoff are premises, not count postprocessing. Derive ordering action against the T09 source stepper and source safety proof, not a native implementation as oracle.

## 3. Provisional T03 artifacts and stage boundary (no implementation)

Recommended design follows REQ-A01/A03 and §8 Bundle. No schema version is frozen here.

| Type | Identity-bearing payload & dependencies |
|---|---|
| Source model / theory / rule table | Separate source algorithm + revision, typed sorts, constructors, equations, rewrite/observer definitions, normalized labelled rule schemas with exact premise order, contracts and derivation obligations; bind actual source model and rule table. |
| Profile & observer | Membership, epoch policy, fault/transport/fairness assumptions, exact/graded authority class, resource budgets; logical labels, observables, permitted stutters, cost observer, abstraction relation. Distinct IDs. |
| Statement | Canonical formula, signed calculus/version, typed context/assumptions, logical index, observer and theorem role. Separate statement ID from canonical statement digest according to policy. |
| Proof object | Schema/version, theory/rule-table/profile/observer/statement digests, exact ordered premises, substitutions, witnesses, assumptions, node IDs, roots. Reject cycles, missing and extra premises, unknown IDs and scope violations. Checker transcript separately binds checker version, actual proof and verdict; a self-declared Checked flag carries no authority. |
| Rho, typing, IR | Canonical term with bound indices, ports and effects, proof/root IDs, source maps (nonsemantic spans separate where appropriate), types and refinement obligations. IR stage identities distinct from source term and typing proof. |
| Generated source, build, config, bundle | Actual source bytes, emission version, requirements/translation evidence, compiler/toolchain/target/lock/config and package digest, build attestation. Manifest binds all named inputs and required claim IDs. Independent policy chooses required claims, validates actual build and signs verdict; runtime evidence must still be separately verified. |

Proposed deterministic canonical CBOR subset: definite lengths, shortest allowed integer and length encodings, strict binary key ordering by an agreed deterministic encoding rule (recommend bytewise lexicographic encoded-key order consistent with the selected CBOR profile), unique keys checked before conversion to host maps, canonical sort keys for sets and ordered lists for genuine operands/steps, no floats, indefinite lengths or implicit text normalization. No unknown schema/critical fields or implicit policy defaults; normalize only explicitly unordered semantic sets. Decode within bounded bytes, depth, node counts and aggregate allocation budgets; distinguish duplicate set members, duplicate map keys, and repeated ordered references. Re-encode and compare exact canonical bytes plus digest. Digest rejects changed payload unless recomputed; a recomputed malicious payload is still rejected by dependent IDs/checkers/policy.

Candidate domain scheme (unfrozen): SHA-256 over a deterministic CBOR array [domain="f1r3fly.cc.artifact", kind, schema_major, canonical payload bytes], with no self-hash or signatures inside its own payload. Child references typed by artifact kind/version. Git SHA and raw input hashes identified with explicit domains; do not coerce node BLAKE3 theory/term tags to SHA-256 or alter node formats. Do not use hash alone to identify logical occurrences. Verify both content and provenance in their respective contexts.

Freshness: canonicalize binding occurrences to structural de Bruijn indices or levels plus sorts/port types, distinguish separate binders and separate premise positions, capture-avoiding substitution with explicit scope checks. Deterministic topological/index order independent of original source labels, filesystem paths, map iteration and compilation scheduling. Define permitted equations and parallel/symmetric normalizations with Dev 1; don't sort observable sequential actions or handwave alpha normalization of symmetric graphs. A shared proof DAG node denotes reusable derivation data, not reuse of linear execution. Dynamic logical occurrence allocation needs its own epoch/issuer/authorized counter or equivalent ledger contract (T18), not compile-time binder numbering. Exact algorithm and vectors await T03 approval.

Workspace proposal: cc-theory/common schema contains canonical data model, IDs, bounded decode and primitive contract declarations only; cc-kernel checks, cc-realize emits, cc-lower lowers, cc-lab independently evaluates, cc-cordial source rules from Dev 3, cc-node-adapter from Dev 4. Other crates follow spec, not first-tranche work. Do not share optimized rule generation/checker logic with cc-lab. The proposed observable CLI stages theory, check, realize, extract, lower, certify, replay, bench consume explicit immutable files, verify input dependencies and emit an artifact/diagnostics/receipt. No implicit network or earlier artifact mutation. T03 owns common schema and stage contracts only; deterministic local scripts not CI, measuring/harness branch separate by Meredith's rule. No new dependencies or chosen toolchain pending dispatch.

Future exit mutations: duplicate map key and conflicting type tags; nonminimal integer/indefinite map; invalid scope, absent premise, cyclic proof, digest substitution and recomputed foreign-profile artifact; map/set permutation/alpha renaming yields equal bytes while semantically ordered premise/step changes preserve difference; stale proof/checker/build IDs, resource exhaustion without boolean false. No tests implemented or executed.

## 4. T02 capability matrix for Dev 4

**Evidence grades:** B = stated in launch brief (unverified for actual pinned code), S = proposed specification/older snapshot (not first-drop evidence), U = unknown until read/probed. There is no source-verified or observed-run row yet. Specification REQ-L03 describes an older snapshot; the launch constraints are the controlling provisional contract.

| Area | Current reported limit or status | Evidence | Required verification before live claim |
|---|---|---|---|
| Worktree / feature | Node SHA as in §1; Rust stable 1.97.0; f1r3lang-ddl feature; feature-off check; all seven mettail pins together | B | HEAD, worktree, AGENTS/CLAUDE, rust-toolchain.toml, Cargo.lock; actual targets and feature flags. |
| Typed channel scope | Typed channels deploy-local, cannot escape deploy. Public typing not proof authority. | B/S | Ground-types, HANDOFF and concrete scope/extrusion tests. Test permitted use vs escape refused at specified stage. Cross-deploy bridge stays offline. |
| Typed term body | 256-byte cap; BLAKE3 theory/term tags (distinct from cert IDs) | B/S | Byte-count definition and exact boundary at 256/257 per existing test, tag/hash validation. Proposed bounded sidecar only after approved representation. |
| Compiler caps | 4096 parser states / 32768 kernel items / 1048576 set unions / 64 hole readings | B | Locate actual constants, failure timing/wording and boundary tests; do not assume certificate parser uses identical limits. |
| Ground types, collections, binders | HANDOFF and actual compiler govern exact support; not available. | U | Enumerate accepted sorts/collection operations, numeric encoding, binder holes, refusals and test examples from pinned source. No claim about general guard arithmetic, collection methods or broad substitutions. |
| Guard and generated-logic where | Distinct forms; crisp conditions reported; no second-drop general guard arithmetic/++ or method-call refusal; no deployed graded exact authority | B/S | Positive/negative guarded and generated where tests, exact accepted syntax, refusal stage and wording. Different guard overflow versus wrapping body arithmetic. Graded abstract/offline. |
| Joins vs sequential receive | Earlier receive-bound subject in sequential where can fail substitution; join form works per brief. | B | Locate minimal actual join and sequence tests and observed counts; do not repair or mask refusal. |
| Equations/checker | Older spec describes limited matching; actual fragment unknown | S/U | Inspect pinned equation storage/matching, verifier state/holes, node/mettail L-1 decision and unsupported equations. |
| Runtime where charges / scheduling | Arrival-based charges and primitive runtime charges fixed; play can have schedule-dependent phlo; replay records decisions and refuses false recorded COMM | B | Inspect charging sites, guard-decision/replay and contention tests, refusal wording/order; run only approved exact commands. |
| Left-in-space storage rule | CA-33 refund race protection restricted to noted v6 path | B | Read actual path, reproduce positive and negative controls without generalizing. |
| Host interface | v6 Host owns authenticated ingress, signing, storage, closure validation, play/replay, state/commit effects; design names not actual APIs | B | Dev 4 identifies types and boundaries from actual source. Don't cut casper or invoke direct RSpace. P0-B gate mandatory. |

Small typed examples: no actual node example can be represented honestly as having run; the preceding term sketch is abstract. On access, first extract (not invent) existing two-channel typed join, deploy-local send/receive, rejected extrusion, generated crisp where, failed sequential substitution control, boundary-length and numeric encoding fixtures. Record exact path/lines, command, feature/lock and counts; use isolated worktree and no source edits. Casper test invocation, if authorized and verified in repo, carries RUST_MIN_STACK=8388608, with exact test target discovered from the checkout. No timings. Recheck all provisional rows on explicitly approved second-drop/ca-canary-sync base against first-drop. Do not merge optimization branches or alter refusal/charge semantics.

## 5. Native lowering and observer interface memo

Candidate closed IR includes typed Send, Join, CheckRule, ReadContext, Persist and EmitEffect as in spec. Lowering can implement pure conservative computations (canonical parsing, checked arithmetic, typed matching, context lookup, deterministic candidate support/ordering) only under versioned contracts and bounded resources. Actual block validation and ordering require independent implementations/refinement, not opaque primitives that erase the protocol's theorem. Reject unlisted effects, unchecked FFI/unsafe, dynamic loading, ambient clocks/randomness/I/O, unbound foreign calls and hidden source effects.

Dev 4 is to identify actual host verified-input records, immutable read view, transition state, persistence/acknowledgment, proposal return and authorization gates. In the abstract model, module steps on verified events, returns next state plus proposals; host verifies and owns effects. Do not issue a native final flag or presume signature bytes are authority. Lab/shadow cannot acquire authoritative capabilities. Genesis only, no hot switching or reconfiguration. Deployment profile explicitly binds to admitted native package, not only generated type. Proposed port contract no wider than host-approved capabilities. T02 provisional until accepted base transition.

Observer and proof requirements for Dev 1/3/4:
- Model relation R(source state, target state) at initial state and every reachable concrete transition. Observable matches for logical evidence and occurrence, ordering, accepted/rejected effects and cost where included; internal serialization/administrative buffering stutters only with explicit abstraction preserving information needed by observer.
- Forward simulation plus invariant yields stated safety, not full branching-time logic preservation. For a claimed branching/weak bisimulation or OSLF formula transport, check both match directions including contention alternatives, visible label/guard/index agreement, permitted stutters and formula pullback as applicable. Counterexample: target irrevocably chooses one pending input before a join, erasing an alternative still enabled at source, can pass a trace checklist while violating branching equivalence.
- Do not infer progress from safety; prove only under named evidence availability, scheduling, admissible timing and storage assumptions. Infinite internal stutter must not masquerade as progress. For witness soundness, induction over checked constructors plus preservation/substitution and primitive contracts; for conditional realization, establish available evidence and fair scheduling/termination of each required constructor and safe collector rearming.
- Cost observer must explicitly state observed charges, refusal ordering and recorded replay decisions; if these are observable, unmatched target charging cannot be erased as administrative stutter. Deterministic compilation gives identical artifacts across compiler schedules, not equal phlo or decisions across play schedules; compare each declared recorded execution to the proper source relation. No changes to charges, events, refusal timing/wording or language meaning.
- Generalized channel later: both equal-valued sends and repeated channel inputs need distinct logical occurrences and atomic all-or-none matching. Verified decoding does not itself implement occurrence or branching semantics; pending/ready/spent and failure/retry are contractual. No cross-shard atomicity or external exactly-once claim.

## 6. Report to Manager

**TRANCHE:** Launch readiness + T02 DDL contribution (preparation only).  
**STATUS:** Provisional design recorded; factual node capability exit blocked; T03 not dispatched.  
**BRANCH:** None / no commit. Required SHAs in §1 are requested, not observed.  
**EXIT TEST:** Draft rule-to-realizer and interface schema, capability evidence register, and open assumptions produced. Not passed as a final T02 matrix because source/tests unavailable; not passed as per-rule coverage because Dev 1's schemas and T01 are not accepted. All REQ/OBL open.  
**DECISIONS LOGGED:** Recommendations in this memo only; no repo decision ID or release authority. Request Manager assign exact decision ID once scope accepted.  
**ESCALATIONS:** Provide exact pinned publications and node checkout or Git bundles/read-only access (including relevant mettail docs); provide resolved 40-character mettail docs SHA, T01 acceptance receipt and Dev 1 rule table when available. Resolve signed vs threshold semantics, witness digest scope, support/queue budgets, canonical subset and observer contract. No branch or push before approved namespace and named integration/measuring branches.  
**SURPRISES:** Direct Git certificate failure; pinned web links inaccessible. Saved proposal uses threshold semantics while more recent spec requests explicit separate signed evidence; distinguish these before realizer development. Manifest confirms proposed DAG counts; workbook remains older CI-labeled planning seed.  
**Ran:** Both read-only Git access probes failed; downloaded six saved inputs; pdftotext, SHA-256 raw bytes, manifest JSON/ZIP and workbook row inspection only (29 tranches, 49 edges, 42 requirements, 16 obligations).  
**Not run:** Rust, Cargo, node, ROCq, f1r3lang, proof checker, examples, harness, measurement, optimization, replay. Zero node tests observed.  
**Only read:** Launch brief; selected saved-document passages, workbook relevant rows, manifest counts and dependency diagram text. No pinned source or actual repository instructions checked.  
**NEXT:** Await access for pinned reading and capability verification. Address Dev 1/Dev 3/Dev 4 questions through Manager/Meredith. Await accepted T01 and explicit Manager T03 dispatch before implementation. No authoritative action.

