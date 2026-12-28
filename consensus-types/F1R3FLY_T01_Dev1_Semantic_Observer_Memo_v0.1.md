# F1R3FLY · T01 semantic and observer contribution
**Private review draft v0.1 · 24 December 2026 · Dev 1 (Formal Semantics)**

**To:** Dev 3 (T01 accountable owner), Manager Agent, Meredith, and Astra (independent review).  
**Disposition:** PROVISIONAL OFFLINE / BLOCKED ON PINNED SOURCE AND REVIEW.  
**Scope:** T01 only; proposed mathematical contracts, statement/assumption inventory and negative controls. No T04 dispatch, kernel, implementation branch, node interface change, release authority, or assertion of accepted review. The version below identifies this memo, not a canonical artifact-format version.

## 0. Decisions requested

1. Freeze the first exact target as the eventually synchronous Cordial Miners source profile (proposed wavelength 3), static authenticated shard membership, n > 3f, q = floor((n+f)/2)+1, and the source ordering algorithm. Use (4,1,3) and (7,2,5) as **lab examples**, not limits on the theorem. Dev 3 must pin the client variant, wave origin, election, admissibility, payload and output semantics before this profile is final.
2. Adopt two separate planes: (i) an explicitly coherent, closed, three-valued semantics with constructive threshold evidence; (ii) an operational ledger of separately proven positive and negative observations with provenance. Do not interpret absence, diagnostic failure or contradictory evidence as an authorized decision.
3. Adopt two observer contracts: exact source safety via concrete-to-abstract refinement; richer host/replay/accounting observer via separate obligations. Any claimed GSLT/OSLF bisimulation or formula transport is stronger and must be separately proved.
4. Accept the **abstract offline signature and mandatory negative controls** below as candidate contracts only, after Dev 2/Dev 4 review through Manager. No assertion that a DDL encoding realizes them at the first drop.
5. Supply the pinned research and node checkouts (or immutable source archives with full SHA and verified provenance, repository instructions and lockfiles) and reconcile the subsequent base. Keep T01, T02 and all dependent release obligations open pending review.

### Two source-level corrections to settle

The actual v2 of Gabbay–Zanolini, *A declarative approach to specifying Paxos using three-valued modal fixpoint logic* (GZ), calls the third value **broken**; it is not simply an absent network witness. GZ's primitive predicate valuations depend on stage and point, **not directly on the current open** (Fig. 5, atomic clause). Derived formulas can depend on the open through modalities. The Library POPL draft instead permits open-indexed atomic valuations and names the middle value u/unknown (lines 83–102). These are workable generalizations/conventions if explicitly declared, but not literally the pinned GZ atom semantics. Recommendation: start with pointwise atoms, keep all indices in derived judgments, and version any open-relative primitive atom as an extension with its own semantics and proof. Distinguish a positively certified middle value from missing or conflicting evidence. This does not alter the source logic, language, or consensus rules.

## 1. Provenance and boundary of this memo

Requested immutable inputs (as declared in the dispatch, **not locally verified**):

| Repository | Requested revision | Actual disposition |
|---|---|---|
| F1R3FLY-io/publications | 6d9840ad580bc931927d267ae036d3c658cd4a00 | Git access failed TLS certificate verification; pinned tree and raw files not obtainable through web retrieval |
| F1R3FLY-io/f1r3node-rust | 575e9d9e98e9786ed273b57335e3a1358b1cdb8c | Same TLS failure; no checkout, no lockfile inspection; HANDOFF inaccessible |
| F1R3FLY-io/mettail-rust | dependency 8617ef98311f49623bdb90a261fc4bb7668c216a; docs abbreviated e754e9a7 | Not checked out; full docs SHA unresolved; no assertion of sameness |
| F1R3FLY-io/rholang-rs | 360a286142421d349504fdedce0f2d5d8e78391f | Cargo-only pin from dispatch; not checked out |

The worktree was private scratch. No relevant git working tree, applicable repository instructions, Cargo.lock or rust-toolchain.toml were available for these repositories. No source files edited. The first-drop assertions below are **dispatch constraints**, not findings from code. Do not bypass TLS or trust an unverified moving head.

Recovered Library copies and locally read the relevant source sections, README/snapshot, requirements.csv, POPL checks.py and prior TEST_RESULTS.txt; inspected planning manifest and workbook T01 rows. These are research/planning precursors, not a verified match to requested revisions. Notably the spec SOURCE_SNAPSHOT.md references publications 4d4b675d618019c5957b4f01a172fa4a815955af and a different historic node base d47206accaf1b14529b4830324a6ee1ee3c59efb. Its descriptions of node/DDL interfaces are therefore not authority for first drop.

| Library source package (exact observed bytes) | SHA-256 |
|---|---|
| F1R3FLY_Certified_Consensus_Development_Specification_Source.zip | 1288111f666ad943eedc64ff792da2c50966e6ecd9b90d130c9f11f32ba96bf8 |
| F1R3FLY_Consensus_Position_Paper_LaTeX.zip | 23edecf88e6c0496f9a6e097b607344020e31be9ad7c967cebee0809c0686b67 |
| F1R3FLY_Proof_Carrying_Consensus_Source.zip | 143dc995e021c98bfa949b14adaa94b4478f5421a8390186354a8654842778ad |
| Proofs_as_Channels_POPL_Source.zip | 05f1920b59244d38c254565452c79a38e463d27aace52532b517aa75fddf8ce9 |
| F1R3FLY_Consensus_Tranche_Manifest.zip | 16d58450ebe67d2d762da2c4f1872ad0707df0ab2b3601d9573885651f29e1e3 |
| F1R3FLY_Consensus_Development_Tranches.xlsx | adaa8c64a077bda2d3a40694f151bd55656298e5cb2e35a106a4060f14036908 |
| F1R3FLY_Consensus_Tranche_Dependencies.pdf | 07811b0527a8a64ae10b44aa1a57c3d113c727bbf98c2c48a271be5785529c4f |

Reading anchors (line numbers in these **Library ZIP sources**, not GitHub line assertions):

- Specification, Certified_Consensus_Development_Specification.tex: 169–184 K01–K05; 186–201 K06–K09; 204–232 M01–M05; 279–308 L01–L03/N01–N04; 380–397 OBL-A01/K01–03/M01–03/L01/P01/N01–02. requirements.csv labels all of these planned. Manifest: 29 tranches, 49 edges, 42 requirements, 16 obligations. Workbook Agent briefs row 8: T01 requires source/profile and exclusions, theorem registry and D01–D07; primary REQ-S01, supporting S02/P02, OBL-A01. Launch dispatch supersedes old shared ownership with Dev 3 accountable.
- Position paper F1R3FLY_Consensus_Position_Paper.tex: 212–249 artifact admission; 254–302 threshold-signed join; 318–363 nested Cordial certificates and source prefix theorem; 603–610, 629–654 ideal occurrence semantics and conditional stuttering; 777–808 lowering and admission agenda.
- Proof-carrying proposal Certified_Consensus_Proposal.tex: 153–200 labelled frame and spatial semantics, 203–258 thresholds and sequent distinction, 283–340 reindexing/coalition/contraquorum, 343–398 frame axioms vs honest intersection and availability. These are proposed derivations, not node behavior.
- POPL Proofs_as_Channels.tex: 78–95 presentation and observer; 99–152 constructive finite adequacy; 156–182 realizer and dynamic collection; 188–217 safety, branch witnesses and strict transport; 223–262 nested causal proof. README and TEST_RESULTS explicitly state finite checks are not general proofs.

Primary external mathematics read through the public versioned sources (relevant portions only):

- Murdoch Gabbay, [Semitopology, arXiv:2303.09287v5](https://arxiv.org/html/2303.09287v5), Def. 1.1.2 (HTML lines 194ff), finite examples §2.1, Lemma 2.1.2. A semitopology need not be a topology.
- Gabbay and Zanolini, [arXiv:2502.00892v2](https://arxiv.org/html/2502.00892v2), Def. 2.1.1 and Fig. 1 (HTML lines 375–423), Def. 3.3.2/Fig. 5 (lines 1014–1026), Def. 3.4.1/Fig. 6 (derived expressions), Def. 3.6.1 (lines 1335–1377), Lemma 4.1.3, Prop. 5.2.3. The new work here is a constructive evidence interpretation of selected finite clauses, not an attribution of the proposed checker to GZ.
- Keidar, Naor, Poupko and Shapiro, [Cordial Miners, arXiv:2205.09174v6 / DISC 2023](https://arxiv.org/html/2205.09174v6), §§4–6, Algorithm 2, Props. 3, 9, Theorem 8, Defs. 17–26 (HTML 519–546), Theorem 13. Source semantics, rather than a new simplified vote-counting algorithm, must govern T01.

Required but unavailable to this session: pinned central consensus-types.pdf and quorum-note.tex, separate Cordial case study, OSLF operational-semantics-in-logical-form.tex / oslf-checker-spec.tex / who-is-looking.tex, GSLT-intro/omnibus.pdf, drafts/Hypercube/main.pdf, cost-accounting sources, actual HANDOFF/design/decisions and first-drop checker tests, MettaIL L-1, repository instructions, lockfile, full docs SHA. f1r3lang.ai agent reference retrieval also failed. No claims of reading them. Request access; until then no pinned-source or first-drop adequacy claim. Full provenance, licenses and contribution attribution of the research remain those of their authors; this memo is AI-assisted proposed work, not independent scientific validation.

## 2. Abstract source theory and selected fragment

### 2.1 Proposed signature (T01.Sem.0.1; not executable DDL)

A GSLT presentation is a many-sorted binding signature Σ, equations E, generating directed rewriting graph R, with substitutions and observer context family O. Its term model modulo E can be infinite. Distinguish:

- **Source mathematical level:** arbitrary context-enriched operational theory and observer-relative equivalence.
- **Proposed T01 model:** finite presentation of first-order values, finite private asynchronous process fragment, explicit indexed finite observations and source protocol transition schemata. A finite observation instance need not exhaust protocol executions.
- **Actual first-drop DDL:** syntax/compiler/kernel/refusal/cost behavior to be established from the pinned code; neither this grammar nor equations are declared available in it.

Candidate value sorts: Shard, Genesis, Epoch, Profile, Theory, Author, KeyId, BlockId, Digest, Round, Wave, Domain, OccId, PortId, EvidenceRef, FormulaId, ObserverId, SnapshotId, EffectId, PayloadRef, Bool, Unit; finite List/Set/Map constructors with unique canonical keys, tagged sums and dependent evidence families as **metalanguage**. OccId is scoped to a logical issuing event and domain, not a payload hash or author; a retry refers to its original occurrence. Two equal values may be issued twice. A digest is an opaque binding identifier (collision resistance/authentication a declared assumption where used); no hash equality proof by fiat. Distinct namespaces for certificate-artifact domain-separated SHA-256 (REQ-A03, proposal) and existing node BLAKE3 theory/term tags (dispatch); actual node identifier formats unresolved.

Schematic typed constructors, names indicative only:

    AuthId(shard, genesis, epoch, membershipDigest, author, verificationKeyId)
    Block(header, signature); header = (shard, genesis, epoch, author,
         parentBlockIds, payloadBinding, declared/derivedRound, otherSourceFields)
    ClosedView(snapshotId, immutableRoots, closedBlockMap)
    Evidence(index, atom, threshold, sign, support, provenance)
    Occurrence(domain, occId, port, value, issuerContext)
    P ::= 0 | par(P,P) | out(port, value) | new port.P
        | join((pat_j <- port_j)_(j in J), g, P)
    State ::= (activeControls, occurrenceMultiset, usedIds, protocolState, hostAbstraction)

Here par(P,P) denotes parallel composition; new is hygienic lexical allocation at abstract level; ground typed patterns and closed pure guards only. Finite syntax, no arbitrary name reflection, replication, recursion in proof realizer, mobile authority, general symbolic equational search, negative receive or unbounded dynamic ports. Protocol state machine can loop via explicit transition rules; this is not a finite-state guarantee. Product/sum witness values and proof annotations can be represented offline, not assumed dependent DDL types.

**Equations E** of the process fragment: parallel associativity, commutativity, unit 0, alpha-equivalence of bound variables/ports; immutable finite-set equality extensional, maps equal iff same keys and values; constructor equality is sort-tagged, free unless a specifically admitted equation says otherwise. Canonical representatives flatten/sort finite parallel subterms by structural key modulo alpha, and normalize typed data by total canonical algorithms. No equation identifying equal-payload occurrences, modifying recorded order, collapsing a join into sequential receives, commuting effects or rewriting digest domains. Equational congruence must be respected by rewrites and observers. A finite syntactic E does not imply decidable E-equivalence; selected equations only after certified termination/confluence (or a proved canonical quotient algorithm). No claim this E is the MettaIL first-drop matching engine.

**Directed rewrites R** (illustrative pure abstract one-shot store):

- Send: an enabled out(x,v) control emits a fresh, scoped occurrence o=(id,x,v,issuer), adds that token once and records id as issued; remove the send control. Retry of issuing event is idempotent, not a new send.
- Join/COMM: select exactly one token for each typed pattern, pairwise distinct IDs even for repeated port names. Compute a single consistent simultaneous substitution θ, evaluate guard g[θ] in the same immutable context; only definite valid true enables this transition. Atomically remove every selected occurrence and activate P[θ] once. None consumed on failed match/guard. Other competing matches remain possible branches. This abstraction does not model the metering of failed observations or first-drop replay refusals; see §6.
- Context: permit the rewrites under admitted parallel composition/restriction with scoped capabilities and equation compatibility; no arbitrary transitions inside inactive continuation bodies. Fresh port scope cannot escape. Internal proof-data projections/tag constructors are pure total constructions from valid typed evidence.
- Protocol actions use separate Dev 3-owned R_CM over source states, see §5. A host effect proposal is not effect execution; an effect cannot emerge from a logical equation. No transition from non-authoritative modes to authoritative writes.

**Substitution discipline:** sorts and name/control scope checked before instantiation; α-rename or use de Bruijn indices for binders; simultaneous capture-avoiding substitution from finite typed environments; duplicate variable assignments must unify exactly under admitted equality; ground output must have no unbound names. Evidence variable use (reusable immutable data) is distinct from linear consumption of occurrence/continuation capabilities (one-shot). A context substitution that changes shard, epoch, observer, snapshot, formula, support or threshold is not ordinary term substitution and needs an explicit indexed transport proof. Digest binding never substitutes for sort/context checks. No arbitrary reflection. This is a proposal for T01 abstraction, not a kernel or DDL implementation.

### 2.2 Profile and frame

Let I be a finite nonempty set of distinct authenticated author identities fixed by genesis and epoch, and let Oset be a family of subsets containing ∅ and I and closed under arbitrary unions (finite here). Actionable Q = Oset without ∅. No intersection closure; do not implicitly demand p ∈ O for every evaluation context. Frame validity consists of these axioms and exact membership in Q; equality of identities is resolved by checked membership/authentication, not message text.

Proposed Cordial profile Q_q = {J ⊆ I : |J| ≥ q}; this is an example of the semitopology, **not the definition**. For (n,f,q)=(4,1,3), |Q|=5; for (7,2,5), |Q|=29. Declare static fault family F={B⊆I : |B|≤f}, n>3f, no membership reconfiguration, one genesis-selected module. For all B∈F and J,K∈Q, |J∩K|≥2q−n>f gives a nonfaulty author in the intersection. Availability separately needs ∀B∈F ∃J∈Q with J∩B=∅, which follows from q≤n−f here; it does not guarantee messages, progress, or agreement.

For non-cardinality semitopologies, explicitly enumerate nonempty opens or prove a finite representation correct; give a membership decision and complete iteration contract. Basis and count optimizations are valid only for specified pointwise predicates and proved monotonicity/uniformity. Never treat overlap as an open, or a shared possibly Byzantine author as honest. Quorum intersection is not a protocol invariant by itself: must show the correct author follows its causal invariant across all transitions and recovery.

### 2.3 Authenticated local evidence and nested causal indices

An observation index is immutable:

    i = (theoryRef, profileRef, shard, genesis, epoch, membershipRef,
         decisionOrWave, stage, snapshotId, observerId, point, open,
         valuationRef, subjectId, scope)

stage is a logical index, not wall clock; round/depth and wave are separately derived by source rules. A snapshotId binds exact validated content and closure, not a changing inbox. Source atoms are pointwise at a fixed snapshot; for primitive predicates the open argument is carried but irrelevant unless an explicitly versioned extension is approved. Formula/observer/source identifiers are symbolic here; T03 defines canonical bytes and domains, not this memo.

For a block a, C(a) is its complete reflexive ancestry within an authenticated closed view of one admissible global history G. Valid closure checks recursively fetch and verify every parent, no cycles, canonical identity/payload binding, source-derived depth, membership/epoch/shard, required source cordiality/repelling/election conditions. Pending blocks and incomplete parents are never treated as closed. A source history may contain different incomparable signed blocks of a Byzantine author; never overwrite by author. Every correct author's blocks are assumed a chain in G and must remain so under admitted crash/recovery; the correct-author set is a quantified ghost, not available to collectors.

Fork(b,b') ≡ b≠b' ∧ sameAuthor(b,b') ∧ neither ancestor of the other.

    Ap(a,b) ≡ b∈C(a) ∧ ∀b'∈C(a). ¬Fork(b,b')
    Rat(D,b) ≡ Σ(J∈Q). Π(i∈J). Σ(a∈D).
               Author(a)=i × Ap(a,b)
    SR(D,b) ≡ Σ(K∈Q). Π(i∈K). Σ(c∈D).
               Author(c)=i × Rat(C(c),b)
    Final(D,b) ≡ LeaderAt(b, depth(b), election) × ValidSource(b,D)
                 × SR(D_{≤depth(b)+w−1}, b)

D closed; D_{≤k} is the source prefix by checked depth and itself closed since strict ancestry increases depth. The dependent sums carry actual witnesses, products are keyed by distinct authorized authors. Outer ratifier c has its **own** snapshot C(c) for inner proof, not D and not a mutable merged view. All indices, author identity, block membership, cutoffs and ancestry are checked. The negative conjunct of Ap is justified only by complete C(a); it does not mean no fork was ever created. A true Ap(a,b) persists because C(a) immutable; a newly arrived fork outside C(a) does not change that fact. A negative Rat in D cannot be lifted to larger D merely by inclusion. An inner proof can be transported to a larger certified view only when its positive witness and exact original approval contexts are preserved.

Proof sketch (source-level, unmechanized): if competing forks both ratify in one admissible global history, the positive quorum witnesses share a correct approving author. Its approving blocks are comparable. The later sees both forks, contradicting its approval. For final b and later cordial leader z whose preceding depth is ≥ depth(b)+w−1, intersect an outer ratifier quorum of b with z's source preceding-depth acknowledgment quorum. Shared correct author's parent lies no earlier than its ratifier; strict depth and the chain premise give ancestry (at equal depth, identity). The ratification is transported by inclusion into C(z). Hence earlier final anchor is ratified by subsequent leaders. The exact predecessor recursion, deterministic sort, exclusion, input validity, nonduplication and emission remain Dev 3 source obligations; no atomic-broadcast theorem is accomplished by these two lemmas alone. Source §§4–5 and Defs. 18–25 require checking the precise meaning of cordial acknowledgment versus direct parent, round origin, election, deterministic tie-break and repelling in the **client** variant.

## 3. Signed spatial semantics

### 3.1 Finite coherent truth versus operational evidence

On an admitted closed coherent snapshot define V(i,a)∈{f,b,t}, ordered f<b<t, using GZ terminology b=broken. b is a certified semantic value, *not* a fallback when a message is missing. Negation exchanges f/t and fixes b; ∧=min, ∨=max. GZ validity designates b,t, whereas a concrete exact authority requires t plus separately checked effect conditions. Use grammar:

    A ::= atom(args) | f | b | t | ¬A | A∧A | A∨A
        | box_member A | diamond_member A | exists_open A | forall_open A

Exact finite equality/membership may be primitive atoms with declared decidable contracts. Closed first-order finite sums/products over a declared snapshot support block selection; general value quantification is not admitted. No unrestricted fixpoints, time operators, implication search, T/B modalities (unless expressly expanded/approved), arbitrary interior, unbounded reflection, or aggregation across contexts. The operational branching safety fixpoint in §5 is a *separate* Boolean property of an LTS, not an identification with GZ temporal μ logic.

Let h denote all unchanged index components other than point p and current open O; v_{h,p,O}(A) is denotation (valuation held fixed).
    
    v(box_member A; h,p,O)     = min_{j∈O} v(A;h,j,O)
    v(diamond_member A; h,p,O) = max_{j∈O} v(A;h,j,O)
    v(exists_open A; h,p,O)    = max_{J∈Q} v(A;h,p,J)
    v(forall_open A; h,p,O)    = min_{J∈Q} v(A;h,p,J)

These are the primitive/dual spatial clauses of GZ Fig. 5–6; in particular open quantification changes O but retains p. Define Co A=exists_open box_member A (max over J of min over j∈J). It is global (no p∈J premise). Define Contra A=forall_open diamond_member A (every open has an actual witness). Local Co is a distinct proposed operator restricting J to those containing p; not admitted by using Co's rule unchanged. Negative Co means all candidate opens have a counterexample; not one unsuccessful search. The dual identity ¬Co A=Contra ¬A follows from involutive order-reversal. The same member-level witness cannot be reindexed by convenience.

For k∈{b,t} and s∈{+,-} define threshold judgments J_k^+(A,i): v_i(A)≥k and J_k^-(A,i): v_i(A)<k. Let bar(b)=t, bar(t)=b. Then J_k^s(¬A,i) iff J_bar(k)^opposite(s)(A,i). Thus positive definite is +_t, definite negative is -_b, the exact middle is +_b and -_t, and +_t⇒+_b; -_b⇒-_t. Do not infer either direction of a complement from missing proof. Threshold signs refer to complementary inequalities on coherent values; source logical negation exchanges threshold as well as sign.

**Operational signed extension (explicitly not GZ):** for each fully indexed atom and threshold maintain separate finite sets of candidate/validated evidence references E_k^+, E_k^-. A received signature may establish an utterance but not the truth of its content; the primitive registry determines admissibility of leaves. At each threshold the pair e_k=(has validated positive support, has validated negative support) records neither, positive only, negative only, or both. The definite pair requested by REQ-K02 is e=(has +_t, has -_b). Keep the evidence lists and per-threshold bits as well, so both absent does not conflate a proved middle value with missing evidence. A coherent complete atom has threshold pairs:
    
| v | e_b | e_t | definite e |
|---|---|---|---|
| f | (0,1) | (0,1) | (0,1) |
| b | (1,0) | (0,1) | (0,0) |
| t | (1,0) | (1,0) | (1,0) |

The b row is available only via an appropriate closed primitive, not by observing (0,0) on definite e. A contradictory threshold pair (1,1), or violations of cross-threshold coherence (e.g. +_t and -_b) flag conflict. Keep both records; negative signed records do not cancel positive ones. Operational support propagation can use the same constructor table on the two signs independently (no closed-world inference), including in conflict-marked evidence logs. This is a **proof-availability semantics**, not a four-valued claim about GZ truth. For an exact claim, require all used atom evidence validated against one coherent model/context and no contradictory required support, reject/quarantine any incoherence of that support; do not disqualify the entire valid history merely because a separately represented Byzantine author sent two forks. Do not infer arbitrary propositions from contradictory claims. Independently authenticated utterances about opposing forks are different assertions with their own context and support. No designated/broken or graded score, raw + bit or lack of negatives alone is sufficient authority.

A complete consistent threshold ledger collapses to the above three-valued denotation; by structural induction the constructor interpretation agrees exactly on the pointwise atomic subfragment of GZ. In partial coherent ledgers checked derivations remain sound but witnesses may be unavailable. In inconsistent ledgers the exact semantic claim is withheld, even if some raw supports exist. This reconciliation is proposed for Manager/Dev 2 review, not a closed REQ-K02 decision.

### 3.2 Judgments and candidate rule table

Judgment record (logical signature, not wire format):

    M; Frame; Assumptions; Γ ⊢ d : W(i, obs, Aθ, k, sign)
    node = (candidateRuleId, statementId, typedConclusion,
            formulaRef, sourceModelRef, observationIndex, observerRef,
            typedSubstitution θ, premiseRefs, supportByIndex,
            primitiveAuthorityRef? / assumptionRefs, witnessPayload)

M binds the source model/theory, profile and finite snapshot; obs is the permitted observer; Γ contains verified reusable evidence variables, not a ledger of consumed tokens. θ is the scoped well-sorted substitution, whose domain/free variables and result type are checked. statementId names the exact theorem statement including its assumptions, parameters and quantifiers; the T03 format should digest their canonical forms, not trust this human-readable identifier. Evidence leaf support binds specific immutable evidence references, source block/occurrence/author, index and primitive contract; rule-specific expected premise arity, support keys, context, scope, acyclicity and budget must be checked. No user-defined rule text executes. All IDs below are proposed descriptions only.

Constructive witness families (for fixed k, unchanged indices except stated):

| Candidate rule family | Positive witness | Negative witness |
|---|---|---|
| ATOM | typed validated E_k^+ | typed validated E_k^- |
| CONST | unit if literal ≥ k | unit if literal < k |
| NEG | wrap W^-_{bar(k)}(A) | wrap W^+_{bar(k)}(A) |
| AND | exact two-element product of positives | tagged negative of either conjunct |
| OR | tagged positive of either disjunct | exact two-element product of negatives |
| BOX_MEMBER | product of positives for all j∈O at (h,j,O) | tagged j∈O with negative there |
| DIAMOND_MEMBER | tagged j∈O with positive there | product of negatives for all j∈O |
| EXISTS_OPEN | tagged J∈Q with positive at (h,p,J) | product of negatives for every J∈Q |
| FORALL_OPEN | product of positives for every J∈Q | tagged J∈Q with negative |
| THRESHOLD | +_t implies +_b | -_b implies -_t |

Products demand exact keys/arity and checked closure of the enumerated index set; sums demand an actual in-domain tagged witness. Empty quantifiers if ever admitted over values use min∅=t, max∅=f; member/open domains here nonempty. Co introduction fuses EXISTS_OPEN with BOX_MEMBER, produces actual J and product indexed by precisely J. Negative Co requires all J, each with an actual negative member (at that J). Eliminate products by typed projections, sums by complete case analysis or a dependent result binding the chosen index; do not export an existential's private index free. Cut is typed substitution; no unrestricted classical proof-to-code rule. Separate finite structural frame premises (membership, exact finite enumeration, union checks) from protocol-specific validity, e.g. honest intersection + causal chain. No use of assumed honesty as a runtime oracle. Protocol axioms must be proved from R_CM or be explicit reviewed premises of conditional theorems.

Primitive authority registry proposal (all contracts open; no new runtime primitive granted):

| Primitive family | Result/obligation | Authority/limit |
|---|---|---|
| EQ/MEMBER/ENUM | total exact equality/sort/membership and finite-domain closure under profile | mathematical checked data, no host crypto or effect implicit |
| AUTH/ID | canonical authenticated author, signature and digest/domain binding | host/external verified contract; authentication ≠ asserted truth |
| CLOSURE/DEPTH | immutable complete closed DAG, validated parent graph and depth | host validity gate + source validation/refinement required; incomplete is pending |
| AP/FORK | exact approval and fork decision at immutable C(a) | derived finite relation (not black box); negative domain certificate |
| LEADER/CORDIAL/REPEL | source election, orderly depth and admissibility facts | Dev 3 defines exact client semantics; Dev 4 validates host correspondence |
| OCCURRENCE | issued/consumed uniqueness, context and linearization evidence | source/host relation; cannot obtain authority by public-channel access |
| EFFECT/STATE | explicit actual host verdict, durable watermark/state digest and authorized effect identity | host only; core proposes, verified authorization separate |
| NEG_CLOSED | definitive negative fact relative to complete immutable domain | must provide exact quantified support or validated finite predicate; no timeout-as-false |

No oracle for Final, consensus validity, honest author identity or agreement; Rat/SR derive from atomic support. A source theorem with primitive contracts is conditional; no unapproved axioms/Admitted needed or permitted in later Rocq work.

### 3.3 Semantic statement and resource boundary

**SEM-SOUND.** For any admitted coherent finite M, well-indexed typed formula and valid interpretation of Γ, if a derivation of W(i,obs,Aθ,k,s) is accepted by the proposed/intended constructive rules with every leaf and side condition validated against M, then J_k^s(Aθ,i) holds. No closed-world completeness premise is needed for soundness. This is a mathematical statement about the rule schema, not the correctness of an unimplemented checker.

**SEM-FINITE-COMPLETE.** For an admitted closed finite M with decidable atom semantics *and a constructive valid inhabitant algorithm for every true signed atom judgment*, if J_k^s(Aθ,i) holds, there exists a finite well-typed witness of W. For a bounded checker, the converse is restricted to instances whose witness and verification bounds fit the admitted resource policy; arbitrary budget exhaustion does not refute a true judgment. No claim about arbitrary proof search, full entailment of GZ/3μQL or deciding arbitrary finitely presented GSLTs/DDL.

Proof sketch: structural induction on A. Literal and atom cases use exact semantics/contract. Order reversal proves negation sign/threshold exchange. Finite min≥k iff all arguments ≥k; min<k iff some argument <k; dual for max. Indexed products and tagged sums exactly represent those witnesses, so soundness follows irrespective of missing witnesses and completeness follows when leaf construction, finite enumeration and choices are decidable. Typed elimination and cut preserve interpretation; use closed valuation of Γ. Resource bound can be computed structurally for this selected formula tree (one plus sum over universal children, maximum over existential choices, leaf proof sizes and index/domain serialization); recursion is on formula size and declared finite domain, not proof-search over arbitrary terms. A verified checker and independent evaluator remain T04/T05/T06 work, not dispatched here.

**Finite fragment policy:** freeze the shape of the finite lab instance (explicit I, Q, fault family, finite closed DAG D, finite occurrence set, bounded formula syntax, observer labels). Suggested private offline first fixtures only: n≤7, |Q|≤29 for these two cardinality profiles, at most 256 blocks per snapshot, depth≤32, formula depth≤16, at most 64 formula constructors, at most 4,096 proof/witness nodes and 16,384 premise edges, at most 32,768 cumulative quantified support entries per check, artifact bytes≤4 MiB, bounded per-record bytes and checked arithmetic. All numbers other than n/q example and derived Q size are **proposed lab choices**, not consensus constraints or budgets for the real implementation. An instance outside them is unsupported in this fixture profile, not mathematically false; even an instance within input caps may exhaust witness budget and receive diagnostic. A future bounded completeness claim must pre-admit a provable upper bound on witness sizes/cost or explicitly quantify over represented judgments. Preflight bytes, counts, depth, lengths, multiplication, support keys and queue limits, no recursive parsing of adversarial DAGs; reject cycles, malformed or unsupported syntax, unknown versions and exhausted budget distinctly. No claim of exhaustively exploring all histories with these caps. Dev 2/Manager select canonical policy before T03; Dev 4 checks runtime constraints. No new refusal wording/ordering or charges.

## 4. Source threat model and protocol-specific assumptions

Selected source profile proposal: eventually synchronous w=3; fixed genesis/shard/epoch/membership, authenticated nonforgeable author binding and collision-resistant content binding, bounded Byzantine set B∈F static within an execution, arbitrary delays/reordering/duplication, withholding and equivocation allowed. Byzantine actors can issue arbitrary signed own messages and invalid parents; they cannot forge a correct author's signatures or bypass host authorization in model. Correct machine steps on verified events; no assumption of fairness for safety, no correctness inferred from membership or correct identity known to a recipient.

A source state comprises global ghost history G, local validated views D_i⊆G, pending unclosed inputs, message network abstraction, election/round state, causal author chain state, committed output prefixes/watermarks, and durable/recovery state; any actual host-specific state added by approved interface. Never represent by only one live trace or collapse all local views into omniscient state. Correct-source validity conditions of closure, depth, election, cordiality and repelling and correct-author chain must be established by rules and recovery, not assumed for unchecked messages. Byzantine faults and invalid-input decisions are not silently filtered away from the transition universe.

Conditional progress requires the source eventual-synchrony post-GST delivery and scheduler/leader contract, correct responsive quorum, correct process fairness, verified evidence eventually available, resources within bounds and durable recovery/retention. Assumption about post-GST actual timeouts must be pinned to source; no unconditional deterministic asynchronous termination. Finite rejection is not liveness, infinite internal divergence cannot be ignored in progress proof. A crash may interrupt between persist/emit/callback; safe retry and restored author-chain/watermark need explicit rules. No exactly-once external effect assertion.

## 5. Branching certificate and observer

### 5.1 Full transition coverage, not a trace checklist

Define source labelled transition system L=(S,Init,Λ,→,VObs) from the exact source theory R_CM plus environment, observer and host abstraction. Proposed action **schemata** below are an obligation on Dev 3/Dev 4, not a replacement protocol implementation:

| Class | Coverage obligation |
|---|---|
| Init and admission | every allowed genesis/config/init state, no prior authority, correct identity/profile and initial watermark |
| Network and adversary | arbitrary delay, reorder, duplicate, invalid/missing parent/signature, equivocate, withholding, deliver/retrieve; validation, pending and rejection branches |
| Correct source | emit/extend valid block, receive/validate closure, election and timer transitions, source eligibility/round advancement, distinct-author causal witness construction, final-leader selection |
| Schedule | every applicable choice of interleaving, matching tokens/guard result, multiple possible valid supports, resource exhaustion and enabled/disabled effects |
| Order/effect | legal deterministic source ordering from final anchor; prefix/watermark, deploy occurrence identity, proposal then host authorization/rejection/execution; no direct write |
| Recovery | crash at each durability/effect boundary, restore validated state and author history, idempotent repeated input/effect, replay/refusal, reject inconsistent binding |

For every permitted fault set and every reachable s, include each applicable edge s→_a t; guards checked against prestate and event, not just event logs. Proof object catalog should bind source transition schema/decoder/profile, state and invariant, all quantifiers, exact rule premises or certified complete successor enumeration. A visited edge list or producer's claimed list of successors is not authoritative enumeration.

Proposed invariant Inv(s): authenticated same-profile immutable closed views of a common admissible history; correct-author chain; valid support and index/occurrence binding; no two ratifiable forks; earlier final anchor propagated; valid deterministic prefix-compatible ordered outputs with no duplicates; durability of watermark and safety across restart; side-effect proposals only checked valid source conclusions, host gates and phase separation respected. Split into independently checked named lemmas so no invariant atom stands as proof of itself. Exact application validity/conflict closure and durable host state agreement are separate clauses, not inferred from prefix alone.

Proof obligation:

    (∀s∈Init. Inv(s))
    ∧ (∀B∈F, s,a,t. Inv(s) ∧ AdmissibleStep_B(s,a,t) ⇒ Inv(t))
    ∧ (∀s. Inv(s) ⇒ Safe(s))
    ⇒ ∀ reachable s. Safe(s).

Safe includes all correct ordered-delivery prefixes pairwise prefix-compatible in one admissible history, source integrity/validity, unique occurrence semantics, permitted effect only, and declared host state obligations after refinement. The proof must quantify arbitrary finite prefixes (hence all safety violations have a finite bad prefix). On finite authoritative graphs a branch certificate B containing all Init suffices if invariant holds on B and every actual successor of B lies in B. Equivalently each init satisfies νX.(Inv ∧ ⋀_{a∈Λ}[a]X); proof is post-fixed-point inclusion and finite reachable-set converse. Cyclic invariant certificate may encode finite closure; not an acyclic proof DAG of formulas or free cyclic derivations. For unbounded S, induction or a proved finite abstraction preserving relevant branching and error observations replaces enumeration. Do not call a bounded exploration proof unbounded. A source proof about two views assumes same history G; cannot join arbitrary unrelated histories. Liveness: separate temporal/ranking/conditional theorem, including nondivergence or fairness where required. No proof of progress follows from local witness, trace agreement or box closure.

### 5.2 Observers and transport

Freeze explicit observer contracts (proposed names), not an omniscient observer available to runtime:

- **O_ev**: point/open/immutable causal snapshot indexed formula semantics (§2–3), including support and diagnostic status. Only actual local closure plus validated certificates. Global ghost used in theorems = different observer/scope.
- **O_safe**: public exact source observer records scoped input/validity/outcome where contract calls for it, author/epoch/occurrence, source decisions and final leader, ordered delivery (order, identity, payload binding, prior/new watermark), valid effect IDs, rejection vs authorized effect. No observer grants write authority.
- **O_host**: additionally records all approved consensus-critical host labels: authenticated ingress and validation/refusal and when, exact ordered play/replay/COMM record and substitution and whether guard holds, charge/phlo/refund/ledger and state/commit outcome, durable recovery/watermark, finality/commit record. Preserve exact existing externally visible semantics and sequence; no abstraction may turn visible label into τ merely because it is inconvenient. Precise host label set/source observation extension requires T02 and new base; until then O_host is provisional and O_safe theorem has no accounting-equivalence claim.
- Internal control steps, private port renaming, proof packing and algorithm-internal work may be hidden as τ only if proven not to affect observations/effects of the named observer. Resource/charge/refusal/order differences may not be hidden under O_host. No arbitrary side-channel equivalence claim.

For each approved boundary (source→constructive IR→restricted Rust→host integration), propose relations R_{S,IR}, R_{IR,Rust}, R_{Rust,H} (orientation below). Bind mapped data/identity, contexts, labels, evidence and permitted effects; each deployed state relates to the source state carrying the relevant exact observer. For safety, **every concrete** initial/state/transition must map to a legal abstract one (or justified stutter). Despite the source-to-target compilation direction, this is target-to-source transition coverage:

    c R a, c --l--> c'  ⇒ ∃a'. a --map(l)--> a' (or a'=a for allowed τ)
                                               ∧ c' R a'
    c∈Init_concrete ⇒ ∃a∈Init_abstract. c R a
    c R a ⇒ Bad_concrete(c) implies Bad_abstract(a),
            with visible history/labels exactly mapped for stated safety.

If one concrete step corresponds to multiple abstract steps use a certified finite path with matched visible sequence and safety-relevant intermediate effects; prove no concrete escape step at transactional boundaries. Composition transfers named prefix/integrity/safety properties over O_safe; extra host observations require a source extension with appropriate semantics, not erasure. It does not imply reverse matching, liveness or full modal truth equivalence. Concrete-to-source stuttering can collapse divergence; explain well-founded progress separately.

For a **strict** Boolean source observer map f:S→S', ℓ:Λ→Λ' with common atom vocabulary, equality of mapped successor sets ∀s,l: f[Succ_l(s)]=Succ_{ℓ(l)}(f(s)) and atomic observation equality is a sufficient special case. Require a well-defined context/substitution mapping preserving witness scopes/equations and corresponding permitted contexts; protect label distinctions or prove equivalence for any label coalescing. More generally an observation-respecting relation needs the two matching directions (each source successor matched in target, each target successor matched in source) and atomic valuation agreement, over exactly translated labels and contexts. For weak equivalence define saturation (τ* visible τ*) and appropriate treatment of τ; divergence and fairness need extra conditions. Formula translation φ↦φ' must be checked so source satisfaction iff target satisfaction of translation (pullback); structural induction on Boolean Hennessy–Milner formulas using both directions handles diamond/box and negation. The finite invariant formula also transports if Inv observation matches and all relevant labels are translated. Strong/raw step modalities are not automatically preserved by weak equivalence. Under image-finiteness the Boolean Hennessy–Milner converse uses finite distinguishing conjunctions. This is the special-case transport in POPL lines 204–217; **not** a general GSLT/weighted OSLF morphism theorem. Need actual context action, weighting algebra, formulas and adequacy hypotheses from pinned OSLF; no claim from source-to-target forward implication alone. The general logic of all observers is open.

## 6. First-drop DDL / host boundary: unresolved execution claims

| Construct | Proposed abstract/offline use | Actual first-drop disposition |
|---|---|---|
| Finite first-order constructors, typed channels, crisp where, joins | abstract signature and indexed one-shot match | dispatch says constrained implementation exists; exact sorts, constructors, templates, binders, scope, type/refusal and matching semantics need read-only code/docs/tests; not run |
| Evidence products/sums, proof DAGs, scoped references and closure contracts | explicit typed offline data/sidecar; no unbounded terms | actual representation unknown; no proof terms assumed to fit 256-byte term body |
| Guard after prior sequential receive | use a single abstract join with simultaneous capture-avoiding substitution | dispatch reports prior sequential where may fail substitution while join form works; verify cases at approved pin, not repaired or simulated as available |
| Arithmetic and method-call guards | omit unsupported operators from proposed executable fragment | second-drop arithmetic/++ and method-call refusal not on pin; do not assume guard overflow/body wrapping equivalence |
| Typed channel scope / generalized channels | private lexical ports and abstract shared occurrence semantics only | dispatch says typed channels deploy-local; no application-wide typed channel, mobile/sealed capabilities or distributed cut claim |
| Graded where | excluded; grade monitor later with separate semantics | crisp generated-logic where vs first-drop guard expression distinct; graded logic not exact authority, not treated as deployed |
| Equations/normalization | certified finite selected abstract subset | matching/normalization and any semantic or charge effect must be checked against actual compiler/kernel; no catch-all |
| Observer/accounting | O_host covers visible recorded events; abstract O_safe may omit costs only with stated scope | exact behavior/refusal/recording unresolved; no changes and no schedule-independent phlo assertion |

Dispatch invariants to reproduce after access and only under authorized tests: stable Rust 1.97.0, f1r3lang-ddl on and off as applicable, RUST_MIN_STACK=8388608 for Casper; caps 4096 parser states, 32768 kernel items, 1048576 set unions, 64 hole readings, 256-byte term body; BLAKE3 theory/term tags; replay refuses recorded COMM with false guard; first-drop charge/refusal/recorded order preserved, L-1 items 38–48. Arrival-based where and reducer run-time charges remain fixed. Deterministically compiled bytes across schedules do not prove deterministic play/phlo; contended guard-decision schedules may spend different phlo and recorded replay must reproduce that execution. Left-in-space v6 storage rule addresses referenced CA-33 refund race only on that path; positive and negative tests needed. No changes to any of these. First drop must be reconciled with second drop and ca-canary sync and optimization branches' actual interface/accounting differences before casper-boundary edits; integration gate provisional. The v6 executor remains host signing/ingress/authenticated closure/storage/play/replay/commit authority; closed module receives verified events and proposes sealed effects, not RSpace writes or native bypass. Shadow/lab no authoritative effect. Static certificate admission binds exact executable/profile/genesis separately from dynamic checked evidence; the latter never compensates for absent former.

## 7. Statement and assumption inventory (proposed T01 identifiers)

Legend: S = mathematical sketch here/research snapshot, not mechanized; O = open required obligation; B = blocked on pinned input. **Nothing** is accepted, reviewed or released. All statements quantify the matching source/profile/index and named observer; no arbitrary theorem may be added to required policy by declaration.

| Statement ID | Statement to be frozen | Assumptions / dependencies | Evidence/status |
|---|---|---|---|
| T01.S01 Frame | finite semitopology and admissible-open enumeration correct; no intersection axiom | A01 | S; open REQ-S01/K01 |
| T01.S02 Threshold | two-threshold semantics and reindexing rules agree with finite GZ pointwise fragment | A01–A03 | S, bounded POPL sanity; O K02 |
| T01.S03 Sound | SEM-SOUND §3.3 | A01–A04 | S; O OBL-K01 |
| T01.S04 Finite complete | SEM-FINITE-COMPLETE incl. constructible decidable evidence and bounds | A01–A05 | S; O OBL-K01 |
| T01.S05 Honest intersection | every admissible quorum pair has a common correct author; availability separate | A01,A06 | arithmetic sketch/finite examples; O Dev 3 source |
| T01.S06 Approval closure | Ap computed on exact immutable C(a), preserves truth of unchanged relative facts; no global absence | A02,A07,A08 | S; O OBL-M01 |
| T01.S07 No fork ratification | two distinct incomparable same-author forks cannot both ratify in one admissible G | S05,S06,A09 | S; O OBL-M02 |
| T01.S08 Anchor | final leader ratified by subsequent cordial leader with valid preceding-depth quorum and cutoff | S05–07,A07–A10 | S; O OBL-M02 |
| T01.S09 Full atomic-broadcast safety | every correct output prefix valid, nonduplicating, prefix-compatible, application validity as pinned | S07–08,A10,A11 | O Dev 3 T09/T10; not proved here |
| T01.S10 Branch | all Init and applicable AdmissibleStep preserve Inv; Inv⇒Safe | A06–A11,A13 | S general inductive template; O instance OBL-K02 |
| T01.S11 Term realization | emitted witnesses sound and single-result; conditional progress for available leaves and fair private joins | S03,A04,A12,A14 | O Dev 2 T07 and OBL-K03 |
| T01.S12 Safety refinement | all concrete steps match source or justified stutter preserving specified O_safe; O_host separate | S09,S10,A12–A15 | B/O T02,T08,T13,T15,T24 |
| T01.S13 Strict observer transport | both directions + valuations/context and formula pullback give equivalence for translated Boolean observer fragment | A16 | S special case; B for broader GSLT/OSLF |
| T01.S14 Progress/recovery | conditional source liveness and recovery/refinement with explicit fairness, resources, durable state assumptions | A06,A07,A09–A15 | O Dev 3/Dev 4; no assertion from safety |
| T01.S15 Admission/authority | actual package/profile/genesis binding and verified static certificate required before any authoritative host execution; valid per-event runtime evidence and host gate | A04,A13,A15,A17 | B/O independent admission policy T22/T25 |

| Assumption ID | Exact premise / source of authority | Required owner/verification |
|---|---|---|
| A01 | static finite I, declared Q exact and valid, finite enum complete and decidable, nonempty actionable opens | Dev 3 profile, Dev 1 checker later |
| A02 | snapshot / index / source / observer / valuation / epoch / shard binding exact; no conflation across contexts | Dev 3/2, T03 canonical format |
| A03 | coherent 3-valued interpretation with pointwise primitive atoms; extension/version separately declared | Dev 1 + Dev 2 independent semantics, Astra review |
| A04 | validated primitive contracts imply exact typed signed judgments; candidate assertion alone not truth; trusted registry explicit | Dev 1/2/3/4 by primitive; independent review |
| A05 | closed finite domain and total constructive evidence for each true atomic sign, enough checkable resource budget when claiming bounded completeness | Dev 1/2, T05/T06 |
| A06 | static B∈F; n>3f, correct identity unique, sound authentication/nonforgeable binding; no unknown identities or reconfiguration | Dev 3 profile, Dev 4 ingress |
| A07 | complete validated immutable DAG, parent hash binding/no cycles, depth increases on strict ancestry; valid closed subsets | Dev 3/4 |
| A08 | closed domain certifies negative relative facts only, all fold/enumeration algorithms exact | Dev 3/1 |
| A09 | correct author's blocks totally ordered by ancestry in common admissible G, persists over crash/recovery; no ghost honesty oracle | Dev 3 prove R_CM, Dev 4 refine durability |
| A10 | pinned source cordiality/repelling, election, wave indexing and exact ordering/exclusion with deterministic tie-break | Dev 3 |
| A11 | source stepper covers environment/Byzantine/scheduler/recovery transitions; output validity and application semantics exact | Dev 3 + Manager |
| A12 | typed scoped/one-shot joins, total guards on valid input, idempotent issuance and distinct consumption; no hidden unauthorized effect | Dev 2, Dev 1 proof relation |
| A13 | all permitted initial and applicable transitions represented; no hiding bad observations; finite abstraction justified or induction | Dev 3/4/1 |
| A14 | progress-only post-GST/election/delivery, fairness, termination, evidence availability/retention, sufficient resources; no fairness for safety | Dev 3/2/4 |
| A15 | exact pinned first-drop and approved changed-node semantics, certified observer map, host verification, persist/commit/replay/accounting; closed module no authoritative I/O | Dev 4, T02/P0-B |
| A16 | observer contexts, substitutions, labels, atoms and applicable weights preserved; both matching directions for claimed equivalence; strict Boolean only unless stronger hypotheses proved | Dev 1/2/4, independent formal review |
| A17 | static admission validates exact executable/build/profile/genesis and all required proof dependencies; dynamic evidence distinct; shadow denies authority | Dev 4 + independent Manager/Astra/Meredith approval |

Trust inventory: mathematical rule checker and independent evaluator to be developed; crypto and canonical encodings, host ingress/closure validity, election/source predicates, durability/effect boundary, Rust compiler/artifact-binding and observer relations require explicit trust or verified refinement. No unrestricted core externals, proof-by-author-signature, unapproved axioms, false-guard replay acceptance or new language/refusal/cost semantics.

## 8. Negative controls (expected verdicts; most are unrun test specifications)

### NC-BRANCH-EQUAL (reproduced via existing POPL check)
Two rooted LTSs, all states identical Boolean observation labels:

    S:  s -a-> u ; u -b-> z ; u -c-> z
    T:  r -a-> v ; r -a-> w ; v -b-> z ; w -c-> z

Finite prefix traces of both are {ε, a, ab, ac}. Strong modal formula ⟨a⟩(⟨b⟩⊤ ∧ ⟨c⟩⊤) holds at s but not r, because neither a-successor of r has both possibilities. Do not combine witnesses for different intermediate states. Reject an assertion that equal traces imply branch equivalence/transport.

### NC-BRANCH-OMIT (reproduced via existing POPL check)
For T, authoritative adjacency has r→v and r→w. Mutation certificate B={r,v,z} omits w. It must fail even if recorded sample includes only a,b. Checker must compare to independent successor enumeration, not claimed certificate edges. Additional proposed mutation: mark w bad but omit its transition, check invariant guard removal must fail; adding disabled/nonadmissible edges also fails when certificate claims exact coverage.

### Proposed additional controls (specified, not executed)

| ID | Mutation / countermodel | Expected rejection or distinction |
|---|---|---|
| NC-MISSING | no evidence for atom A; producer fabricates -_b or semantic b | reject missing primitive evidence; neither positive nor negative is supported |
| NC-CONFLICT | validated conflicting signs at same threshold/index; producer treats raw + bit as authority, or from both asserts unrelated X | refuse exact support / quarantine inconsistent claim; no explosion or last-writer-wins |
| NC-NOT | coherent A=b, forge +_t(¬A) from -_t(A) rather than -_b(A) | reject threshold mismatch |
| NC-QUORUM-NEG | frame P={1,2,3}, opens {12,23,123}, pointwise values A(1)=f,A(2)=t,A(3)=t, attempt -_t(Co A) via failed 12 only | Co A=t witnessed by 23; reject negative proof missing other opens |
| NC-OPEN-SENSITIVE | on same frame use diamond_member P at current open with pointwise values (t,f,f) | true at 12, false at 23; reindexing witness without checked context invalid; derived formula may depend on open even when atom is pointwise |
| NC-OPEN-LOCAL | open 23 witnesses Co from p=1; mutate local witness requiring p∈23 | global rule accepts if premises valid; local rejects wrong membership; not a majority or universal-knowledge conclusion |
| NC-COALITION-AUTHOR | count three signatures from one author as quorum q=3 | reject duplicate author even if occurrence/signature bytes differ |
| NC-QUORUM-INTERSECT | n=4,f=1,q reduced 3→2; votes for conflicting values by {A,B} and {B,C}, B faulty | bounded POPL vote case reproduced; source requirement fails; genuine full Cordial fork fixture not run |
| NC-CAUSAL-UNION | outer distinct authors A,B,C; each selected c_i has only two approver authors in C(c_i) but union of available approvers is {A,B,C}; forge SR by flattening into three approvals | reject: each requires separate Rat(C(c_i),b), not union. Schematic support counterexample, not asserted an admissible full blocklace instance |
| NC-CLOSURE | parent omitted, bad signature/author/depth/epoch, fork in C(a) overlooked; label negative claim by inbox completeness | reject invalid or pending closure; Ap cannot be decided from incomplete data |
| NC-WAVE | one outer c lies at depth >r+w−1; reuse inner proof across ratifiers | reject cutoff/context mismatch |
| NC-OCCURRENCE | equal payloads on two tokens, repeated channel join demands two, mutation reuses same ID or consumes partial then guard fails | reject repeated/partial take; distinguish logical evidence copy from token reuse |
| NC-CAP | exceed support/node/depth budget or corrupt proof DAG cycle; substitute out-of-scope wrong sort | refuse/diagnostic, not false evidence; no silent accepts |
| NC-REPLAY | recorded false guard COMM, reordered record, changed phlo/refund result or refusal timing; assumption of schedule-independent play | actual first-drop and later base behavior must be checked; mutation must fail against O_host. No new node test or altered refusal here |
| NC-ADMISSION | correct local witness with wrong package/profile/epoch or lab shadow | no authoritative effect, even if witness is valid |

## 9. Actual bounded run and review packet

Ran in private scratch after reading checks.py (no repo edit, no new harness):

    python3 -B - <<'PY'
    import checks
    checks.test_logic()
    checks.test_agreement()
    checks.test_branch()
    PY

Run from extracted POPL source directory. SHA-256 of checks.py: 5929792336b73ac503bc12f378b2517826e6465a10fa236d7e35a28a08c959ce.

Observed stdout (exit 0):

    Logic: 1296 signed judgments, 648 valid derivations; 2 malformed mutations rejected.
    Agreement: 513 admissible vote/fault assignments; q=2 counterexample.
    Branching: equal finite traces distinguished; omitted successor rejected.

These are bounded paper fixtures. Their atom oracle is a closed toy valuation, not authenticated node evidence; agreement enumerates simplified vote assignments, not Cordial executes; branching covers a toy graph, not a protocol or full observer transport proof. This is not independent T05 evaluator or T06 proof checker. Did not run test_adapter or test_code (outside T01), node builds/tests, existing DDL/MettaIL tests, Cordial case study, Rocq/general mechanization or measurements. No timing claims. Negative controls beyond the actually reproduced checks above are test specifications, not observed results. No branch, commit, push, PR, issue or CI changes; no derivation checker implemented; no downstream work.

## 10. Questions routed through Meredith/Manager before acceptance

- **Meredith/Manager:** please attach or grant access to the exact research and node checkout/archive with full SHAs, repository instructions, lockfiles, plus the pinned MettaIL docs full SHA and relevant L-1 text, and later accepted node baseline receipt. Confirm namespace and branch policy/decision ID; until then private scratch only, no commits. Libraries are research precursors, not substitutable for pins.
- **Dev 3 (T01 owner):** confirm exact eventually synchronous client protocol version, election and wave/depth genesis convention, global fault/history and authenticated closure, correct-author persistence, cordiality (acknowledgment vs direct parent), repelling, exact predecessor/order tie-break, application validity, output granularity and effect schema. Supply exact source transition enumeration/schemes and invariant statements for shared observer review. Confirm source and profile digest only after reconciliation. If actual source differs, version this memo with reviewed changes.
- **Dev 2 via Manager:** review threshold vs definite sign mapping and pointwise primitive atom correction; agree format-independent typed judgment indices incl. open/snapshot and proof-availability diagnostics, explicit finite evidence constructors, typed substitutions and distinct occurrence scope. Independently implement semantics only on dispatch. Which typed channel/ground constructors, collection types, operators, binders/templates and join/where forms at first drop have verified direct implementations? Which are offline? Supply exact code/test references; do not treat placeholders as validated runtime primitives.
- **Dev 4 via Manager:** confirm actual first-drop and replacement-base limits for DDL terms and scoped typed channels, prior-receive where defect, unsupported syntax, charge/refusal semantics; give host ownership/authority, ingress/closure validation, effect receipt, per-event replay labels and persistence/commit stages from actual pinned definitions and tests. Supply positive and negative CA-33 cases when authorized; verify optimization branch interface/accounting assumptions against accepted new base. No cutting casper boundary before P0-B.
- **Astra/Manager:** independently review the proposed signed extension vs GZ actual v2 atom/middle-value semantics, rule table, conditional completeness/resource claim, causal index trap, both observer matching directions, assumptions not hidden as ghost or trusted primitives, observed vs proposed tests, and open source proofs. Review acceptance is artifact-specific; request corrections/retest if any contract fails.

**Recommendation:** accept this only as provisional semantic contribution to T01 discussion, not T01 exit or a command to dispatch T03/T04. Wait for Meredith/Manager's source access, reviewed/profile-frozen T01 and explicit next dispatch before expanding scope.
