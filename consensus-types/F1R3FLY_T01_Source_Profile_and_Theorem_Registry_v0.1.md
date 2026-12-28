# F1R3FLY — T01 source profile, threat model and theorem registry

**Revision:** T01-draft-0.1 · 24 December 2026 · Dev 3 (Consensus)  
**Disposition:** PROPOSED / NOT ACCEPTED / offline specification only  
**Accountable owner:** Dev 3. **Independent review:** Manager to assign Astra/formal reviewer and client lead; Meredith decides.  
**Decision record:** proposed content for `docs/f1r3lang-ca/decisions/T01.md`, not written into a repo.  
**Authority:** none. All REQ/OBL claims remain open; no T03, T09 or T16 dispatch implied by this document.

## 1. Source lock and evidence ledger

The candidate is **Cordial Miners, eventually synchronous Byzantine atomic broadcast**, Keidar, Naor, Poupko and Shapiro, arXiv:2205.09174v6 (22 September 2023), [versioned primary text](https://arxiv.org/html/2205.09174v6), Algorithms 1–3 and 4.2, Definitions 14–29 and Appendix C. This is a paper-profile proposal, NOT a claim of client implementation equivalence. The asynchronous five-round/shared-coin variant is excluded.

| Input | Immutable revision / verification |
|---|---|
| F1R3FLY-io/publications | `6d9840ad580bc931927d267ae036d3c658cd4a00`, shallow detached checkout verified; clean |
| F1R3FLY-io/f1r3node-rust | `575e9d9e98e9786ed273b57335e3a1358b1cdb8c`, shallow detached checkout verified; clean |
| F1R3FLY-io/mettail-rust documentation | `e754e9a71c5bc9ae91ce12375f8d07424401f3b4`, resolved remote ref and fetched detached; comparison with pin shows only docs/f1r3lang-ca/decisions/L-1.md changed (15 inserted lines) |
| MettaIL node direct dependencies | `8617ef98311f49623bdb90a261fc4bb7668c216a`; verified seven direct entries in rholang/Cargo.toml, and lockfile sources (additional transitive packages at same pin) |
| rholang-rs | `360a286142421d349504fdedce0f2d5d8e78391f` verified from Cargo.lock; not separately checked out |
| Node toolchain | rust-toolchain.toml 1.97.0, minimal, rustfmt/clippy; feature f1r3lang-ddl from HANDOFF. No Rust build or feature-off check run. |
| Client protocol | **BLOCKED**: no client source revision, membership/validity/election contract, or recovery/transport specification supplied. Do not substitute the prior PR head or a paper. |
| Dev 1 observer / Dev 4 host / Dev 2 schema | **OPEN**: independent contracts requested through Manager; this memo proposes an interface for comparison only. |

The node's `docs/cordial-miners/README.md` and `GLOSSARY.md` at the verified revision identify Cordial Miners as cited only, tier coming_soon. They cite paper v6. That is not evidence of a merged adapter. The node's new second-drop/ca-canary sync has not been supplied or reconciled. No host boundary cut, no code changes, no commits, no pushes. The namespace and integration/measuring branches are not confirmed.

Primary research snapshot references, paths relative to publications/consensus-types at its locked SHA:

- `devplan/Certified_Consensus_Development_Specification.tex`: S01–S02, K08–K09, M01–M05, L01–L03, N01–N04, P01–P04; OBL-A01, K01–K03, M01–M03, L01, N01–N02, P01. `devplan/requirements.csv` is the tracking seed; every row is PLANNED.
- `Consensus_Case_Studies.tex`: §§ The source protocol as a coalition theory; deterministic safety derivation; cross-view ordering; worked finite witness; liveness and realization.
- `Certified_Consensus_Proposal.tex`: signed evidence, proof/operational adequacy and admission boundary (proposed).
- `POPL28/Proofs_as_Channels.tex`: branching-time witnesses and transport; deterministic nested causal coalitions; separate proof-indexed channel and graded claims. README and TEST_RESULTS are provenance, not mechanized proofs.
- `omnibus-position-paper/F1R3FLY_Consensus_Position_Paper.tex`: admission rule, exact/coded/graded/channel separation, open obligations.
- `error-correction-codes/Proof_Directed_Code_Extraction.tex` Theorems A–C; `generalized-channels/Generalized_Channels.tex`; `temporal-error-correction/Temporal_Error_Correction.tex`: extension contracts only.
- `consensus-types.pdf` and `quorum-note.tex`: semitopological motivation, not source protocol guarantees. Existing herd, swarm and graded_poll examples are not consensus proofs.
- Node `docs/f1r3lang-ca/HANDOFF.md`, ground-types.md and collections-in-terms.md; pinned MettaIL L-1 items 38–48. First-drop limits, refusal text and when refusal occurs, charge/storage/recorded order are not ours to change. Typed channels may not escape their deploy. Generated evidence can use bounded sidecar references only if the eventual bridge is verified. No new semantics, charges, or language features assumed.

Workbook planning seed (Library, version 0): F1R3FLY_Consensus_Development_Tranches.xlsx; reviewed T01/T03/T09/T10/T11/T15/T16 rows and intended gates. Plan is neither implementation authority nor acceptance. The PDF/ZIP planning companions are located but not compared in this first piece. Secondary primary-source Snowman v1 retrieval was inaccessible via web; not material to T01 exact profile, reserve for T20. Reading of contextual OSLF/cost-accounting/GSLT material and full auxiliary manuscripts remains in progress; do not infer full review from this bibliography.

### Digests of material T01 inputs (SHA-256 of bytes; not canonical certificate IDs)

| Input | SHA-256 |
|---|---|
| launch prompt | 63d19d352530eee65fac2162783cdbaae52323b6da610a43513f357b67410e6c |
| node Cargo.lock | 4aab176f751f0f65089dba64bc2bf6a90250c885c277fd2031b8a4926e74bf2f |
| development spec .tex | 532368b8775775d07a341598fbb55d669be3419c0269d82436eaf99766ea945c |
| requirements.csv | 752c9be29ac2e1fa22545af4fefc6f9acd033f3da2e5e7497744dd3d9771999c |
| case studies .tex | 5c208c0be38b67e5d9b58645afcb245bcf4bd6820048f6c80d2beafa1e24060a |
| cordial_witness.py | 62f370c4c7edaf9304526306e4e0c95edb01a3f71bfabb4e10c931ed92e7d01a |
| POPL28 manuscript | 90c57a4277f6d042914f06cc8aeb250d94f7a7b098bc3c13f780302c36ad0044 |
| POPL28/checks.py | 5929792336b73ac503bc12f378b2517826e6465a10fa236d7e35a28a08c959ce |
| node HANDOFF.md | 27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d |
| node Cordial README | 45b81b37aaf121b013070831863a876d90fff4d668346b273e73ebd9aa68a796 |
| node Cordial GLOSSARY | 07079b4dccf660dfbf9fd71ef1ddcbc8c0d42d63a8b79da174b7af15a1251a59 |

T03 must supply canonical domain-separated SHA-256 IDs for statements, schema, profiles, proof objects and builds. These file digests do not replace them or existing node BLAKE3 theory/term hashes.

## 2. Proposed exact uncoded source profile E0

### 2.1 Population, adversary, crypto

Fix a single shard, protocol version, genesis, epoch e, population Π of n distinct authenticated public-key identities, n ≥ 3, integer 0 ≤ f < n/3. Static equal voting power. Let F range over all subsets of Π of size at most f; in each execution all cumulative corruptions, including adaptive corruption, belong to one such F. Define H = Π ∖ F. H is ghost proof information, not a runtime input. No mobile adversary, key reset, dynamic memberships, stake weighting, or cross-shard quorum.

For q = floor((n+f)/2)+1 and Q = {J ⊆ Π : |J| ≥ q}, two facts:

- 2q−n > f, so for any J,K ∈ Q and any admissible F, (J ∩ K) ∖ F ≠ ∅.
- q ≤ n−f, so H can itself make a quorum. Proof: n > 3f gives (n+f)/2 < n−f, an integer.

Fixtures (4,1,3) and (7,2,5), same formulas but separate concrete profile IDs. For the latter two 5-sets intersect in at least three identities, at least one outside F. Neither fact establishes agreement on its own. Use the nonempty coalition family as opens plus ∅ for the semitopology, never authorize an empty quorum. All counts are by authenticated author.

Adversary controls message interleaving, arbitrary delays, packet duplication, reorder, equivocation/omission by faulty signers, and scheduling within defined fairness where progress is claimed. Byzantine signers may construct two individually well-formed conflicting blocks. Malicious/nonmember/forged bytes may arrive but cannot become accepted blocks. Safety quantifies over all finite reachable prefixes, not just eventually synchronous runs; no bound on delay is needed. Crypto contract abstracts binding of hash and canonical encoding, authentic author/signature and domain separation; any real claim must state computational assumptions and the abstraction's failure probability. No claim of information-theoretic authenticity.

### 2.2 Profiles and exclusions

E0 is full-payload atomic broadcast of block occurrences (not payload equivalence, transactional validity, or clock order). Propose fixed prospective permutation election L(3k) = order[k mod n], with order fixed by configuration; L(d) undefined for d mod 3 ≠ 0. Exact ordering of keys, genesis encoding and client election unresolved. A two-wave test may use a permutation beginning A,D, but this is not the production membership order. Every infinitely correct identity is elected infinitely often under the fixed permutation. No coin and no probability needed for this fairness fact.

Propose no permanent loss of an honest miner's committed authored chain, closed blocklace/evidence or output watermark; safety either survives a restart through checked durable restoration or the node does not resume signing/committing. Progress initially assumes the H nodes stay running after some finite time with sufficient capacity and durable evidence, so crash-stop cannot reduce responding H below q. A crash with loss of chain history cannot be interpreted as fresh genesis in the same epoch. Crash/restart as a total durable refinement is open.

Source validity means authenticated, structurally legal, fully available payload bytes subject to a deterministic profile predicate V; no invented Rholang execution validity. A block occurrence identified by (genesis, shard, epoch, block canonical ID), not merely equal payload. Propose block-level agreement and no duplicates. If one deploy can appear in several blocks, deduplicating deploy/transaction occurrences, validating state-dependent deploys and defining batch order is an additional explicit projection and host theorem, not a consequence of blocklace ordering. Client payload validity, canonical codec/IDs, execution effect mapping, signed header scope and allowed application-specific filters are open.

## 3. Immutable causal state and checked predicates

Notation: G is the global history of accepted source-valid blocks from a single run. It may contain conflicting Byzantine branches; every honest author's blocks form a single causal chain. G is an inductive ghost history, not a requirement to collect it. D_p ⊆ G is miner p's finite closed validated local blocklace; pending bytes/pointers are separate from D_p. Every entry is immutable:

`Block = (domain, genesis, shard, epoch, author, payload_or_binding, finite parent-ID set, signature)`

Canonical bytes/IDs and signature scope must bind all fields. Depth is derived, not voted on. Retain conflicting authentic evidence keyed by block ID, never overwrite by author; identity aliases, noncanonical parents/duplicates, cycles, cross-domain ancestry, signature mismatch, parent digest mismatch and incompatible same-ID bytes cannot enter D_p. A missing parent is Pending/Unknown, not false or valid. A malformed complete closure is invalid; quarantine/refusal class is abstract, not an existing node refusal string.

Let C(b) = {b} ∪ ⋃_{a∈parents(b)} C(a), unique and finite once complete. b ⪰ a iff a ∈ C(b), strict ≻ for b ≠ a. depth(b)=0 for an initial block, otherwise 1+max depth(parent). A view D is closed iff C(b)⊆D for every b∈D. D≤h consists of all b in D with depth(b)≤h, itself closed. Same-author distinct blocks x,y equivocate iff neither is in the other's closure (not merely equal-depth conflict).

**Cordiality:** for b at depth d>0, at least q distinct authors of direct parent blocks at depth d−1; d=0 is the explicit root exception. This is stronger than just counting direct parents of any depth. Each root is still authenticated and payload-valid. **Repelling/validity:** C(b) recursively valid, and no pair of blocks by b.author in C(b) equivocate. This does NOT preclude a Byzantine author making forks, each internally valid. Honest production additionally keeps its previous authored block in ancestry and uses the agreed tip rule, limits and dissemination procedure. Source Algorithms 1/3 and Definitions 25/26/29 leave details requiring the decisions in §7.

For a closed finite context C:

- **Ap(a,b)** iff b∈C(a) and no x∈C(a) equivocates with b. This is a decided negative check over committed complete ancestry, not knowledge that no equivocation exists elsewhere. Approval of a fixed block by a fixed witness is immutable. Approval is not transitive.
- **Rat(C,b)** iff there exists J∈Q and a family (a_i) indexed by i∈J with a_i∈C, author(a_i)=i, Ap(a_i,b). Ratifier c ratifies b iff Rat(C(c),b).
- **SR(C,b)** iff there exists J∈Q with family (c_i, R_i) for i∈J, c_i∈C, author(c_i)=i, R_i a proof of Rat(C(c_i),b). R_i's inner witness IDs must lie in that ratifier's closure. Outer and every inner pack deduplicate independently; reuse only with checked context inclusion. There is no obligation that the inner coalitions be equal.
- **Final(D,b)** iff b∈D, L(depth(b))=author(b), and SR(D≤(depth(b)+2),b). Wave [3k,3k+2] in derived depth, not wall time; later arrival of a within-cutoff block can establish evidence; an outer block of depth>cutoff never can. Timer expiry is not finality.

Context ID must bind domain/epoch/observer block ID and exact immutable closure commitment, rule/profile, proposition and witness index. A proof produced using a different observer's context is not transferable simply because all its blocks are present in a later ambient view. Positive/negative signed evidence are distinguished; unsupported inference yields unknown, conflicting evidence cannot grant authority. Only a complete closed-domain fact permits a definitive negative. No globally assumed closed network inbox.

### 3.1 Ordering

Define E(z) = greatest-depth strictly earlier elected block x in C(z) with Rat(C(z),x); null if none. Ratifiable forks at equal depth cannot coexist in one admissible G (proof target CM-S03). Do not select arbitrarily on ambiguity. Null closure and output are empty.

`T(z) = T(E(z)) ++ sort({x ∈ C(z) ∖ C(E(z)) : Ap(z,x)})`

Sort is a fixed causal topological order on included blocks: every included ancestor before its included descendant, choosing smallest canonical block-ID bytes among currently eligible blocks. This is the proposed deterministic refinement of the paper's fixed xsort. For finite fixtures, a different fixed (depth, symbolic ID) order is used by the example script; do not compare byte ordering until canonical IDs and tie-breaking are pinned. Sort only within each segment; globally resorting across already delivered segment boundaries is invalid. Causality is precedence among included source occurrences, not a requirement that every excluded Byzantine ancestor be delivered. Null output when no final exists; otherwise τ(D)=T(greatest-depth Final(D,·)). A recursive predecessor may be ratified but not super-ratified; recompute predecessor using only C(z). Each recursive edge strictly decreases depth.

Proof dependencies (mathematical argument to mechanize, not a closed Rocq proof):

1. Honest chain implies two approvals of equivocating x,y by same honest author are impossible: their witness blocks are comparable, so the later observes both forks. Honest intersection then excludes two ratifiable forks, also across different closed views of one G.
2. A final leader b at r is ratified by every subsequent cordial elected block z at depth d≥r+3. Intersect its direct preceding-depth parent author set with b's outer ratifier author set. Honest common author's parent a at depth d−1 observes its earlier ratifier c of depth≤r+2 (equal depth means same block). Inclusion C(c)⊆C(a)⊆C(z) transports immutable **inner** approval witnesses, not the outer projection or a transitive approval assertion.
3. If b final and z later elected, b remains an E(z) candidate. Maximum-depth predecessor cannot skip below b. If equal depth, uniqueness forces b; if later, recurse. Thus T(b) prefix T(z).
4. For D⊆D' closed subsets of one G, Final evidence persists (specific closure witnesses unchanged); latest final either unchanged or later. Hence τ(D) prefix τ(D'). For D1,D2 not necessarily nested, apply to their closed union within one admissible G. This union is a proof device, NOT a way to assemble missing inner witnesses or merge unrelated possible worlds.
5. Closure differences on the nested predecessor chain are disjoint. The approved subset of each segment excludes conflicts in that segment; a later anchor observes earlier delivered blocks, so it cannot approve an incompatible fork. Ancestors of earlier delivered blocks lie in the earlier anchor's closure; no later segment can deliver an ancestor of an earlier delivered block. Hence no duplicates, causal order among included blocks and equivocation exclusion. Client effect-level uniqueness is separate.

## 4. Source transition system and observer (proposal for Dev 1/4 reconciliation)

State S = (profile, F-ghost, G-ghost, per-p D_p, pending, authored history, round/deadline, known-neighbor last block, network multiset, candidate proof packs, ordered output O_p, staged/durable cursors, running/crashed/quarantined status). Round/deadline is not the block depth; receipt times never decide truth of Ap/Rat/SR. All authoritative effects belong to host, and no exact module step can sign/send/write to RSpace directly.

| Event class | Proposed guard and transition | Visibility and invariant |
|---|---|---|
| Genesis / initialize | matching immutable domain and configuration, empty history/output, one root creation enabled per correct author | public genesis/profile; commit disabled absent separate admission |
| External authenticated input / pending receipt | host authenticates packet; immutable candidate bytes by ID, schedule arbitrary; queue incomplete, ignore exact duplicate | acceptance/invalid/pending diagnostic distinct; no witness merely from receipt |
| Validate and insert | complete recursive closure, valid signatures, same domain, derived depth, validity, cordiality and repelling; atomically enlarge D_p (or no change) | private causal state; closure remains closed and compatible with G |
| Adversary create/send/drop/delay/fork | any allowed Byzantine behavior; authentic signed blocks only from F; forged bytes may be injected but not accepted | quantified environment edge; no reliance on knowing F |
| Advance / create request | depth target from eligible complete round per source; gate: cordial round plus phase-specific leader/ratification/SR predicate OR its timeout, with cordiality outside disjunction. Require own durable prior chain in chosen ancestry. At first wave bootstrap explicit root. | propose block/sign intent, public signed block only after host checks; no earlier-state signature reuse |
| Disseminate / retry | announce created block plus missing eligible ancestry based on peer's last valid block; fair retries/parent retrieval; do not presume knowledge from unsigned claims | send intent with validated IDs; host handles network, duplicate transport internal |
| Election | deterministic agreed L from profile, no mutable leader flag; reject unsupported round/config | derived private fact binding evidence |
| Witness formation | typed Ap/Rat/SR packs in immutable contexts, distinct authors and cutoff; fail closed if unknown/invalid/over budget | verified proof evidence; no output solely on Final flag |
| Order / proposal | recompute τ over latest closed D_p; require O_p prefix τ(D_p); propose exactly remaining suffix with witness, base watermark and epoch-bound occurrence IDs; zero suffix = no effect | public source semantic ordered occurrence, not execution-state commit |
| Host effect acknowledgement | host validates separately and atomically persists committed watermark/occurrence record and resulting state binding; idempotent retry | abstract committed effect (proposed refinement label only); host owns apply/replay |
| Timer / network/environment | clock monotone in timer model; timeout from eligible cordial round, never creates proof; network may delay/reorder indefinitely for safety | timer private until effect, all admissible branches quantified |
| Crash / recover / fail | crash stops effects; recover only matching profile and authenticated complete durable chain/evidence, watermark and pending effect state; else quarantine/no signing/writes | public lifecycle/failure; no rewind or duplicate effect |

Proposed timer semantics is deliberately NOT yet an executable rule: §7 records ambiguity in Algorithm 4 and proof gap in post-GST alignment. Needed exact client specification: which round is selected on higher-depth arrivals, if skipping permitted, deadline reset/persistence, when sign/create becomes atomic, tips/parent coverage and last-block tie break. We cannot choose these in code under T01.

Proposed two layers of observation:
- **Source branching observer Osrc:** atoms indexed by immutable contexts (authenticity/valid closure, Ap, Rat, SR, final leader, delivered prefix, output/capability permission) plus labels for validated ingress, authored block, semantic suffix, fault/environment/crash/recovery, refusal classes. Internal message retries, cache/collector scheduling and duplicate packets may be hidden only under a declared weak abstraction; preserve distinctions needed by selected formulas. Include enabled transitions, not just logged transitions. All precise indices and observables require Dev 1 approval.
- **Host projection Ohost:** origin domain/epoch, ordered occurrence IDs and payload bindings, suffix/watermark, runtime evidence and effect outcome, execution digest/replay record. Distinguish proposed source output from host-authorized commit. No assumption that equivalent block order entails equal play phlo, execution state or replay on the actual node. For host code, charge, refusal and event record remain exact, as do replay constraints; Dev 4 must establish mapping at accepted transition baseline.

For any proposed concrete state x and related source state s, a concrete transition producing an authoritative observable must match a source transition sequence with same projected observation, or be explicitly permitted stutter only with no changed observable and no unauthorized effect. Initial correspondence and inductive invariant preservation cover every concrete branch. This is forward simulation for specified safety, not bisimulation or liveness. A strict observer-preserving claim needs both successor directions and atomic agreement (POPL28 § branching-time); weak observer claim additionally needs a precise weak relation, divergence and fairness conditions. For progress require matched fairness/response and no infinite implementation stutter blocking a source delivery.

## 5. Statement registry (provisional names, exact propositions for review; all OPEN)

These are candidate *statement identities*, not T03 canonical digests, and not proof objects. Quantification over all admissible G, closed D, reachable states and faults is explicit. Safety hypotheses A-S = fixed authenticated profile, binding/integrity primitives, n/f/q, globally cumulative fault bound, honest chain, closure/validity as established by transitions; no synchrony/fairness/termination. A-P additional premises below. OBL links are contributions, not closure evidence.

| ID | Proposed statement / quantifiers | Assumptions or proof inputs | REQ / OBL / owner |
|---|---|---|---|
| CM-S01 | For all D_p reachable at all finite prefixes, D_p is closed valid subset of one G; each H author has comparable authored blocks. No forged/context-mismatched ID accepted; local monotonic growth or fail-closed cessation. | A-S initial + all transition cases including crash; crypto, canonical identity, persistence contracts | M01/M03; M01/M02; T09/T10 |
| CM-S02 | For all J,K∈Q,F admissible, (J∩K) ∖ F nonempty, and cardinality(Π ∖ F) ≥ q. | n/f/q; arithmetic | M02; M01; T10 |
| CM-S03 | If x and y equivocate in G, Rat(D1,x) and Rat(D2,y) cannot both hold for closed D1,D2⊆G. Same-wave ratifiable/final leader uniqueness. | S01,S02, immutable Ap and honest chain | M02/M04; M01/M02; T10 |
| CM-S04 | If Final(D,b), z is elected at d≥depth(b)+3 in G, then Rat(C(z),b). | S01–S03, preceding-depth direct parent quorum, cutoff and causal transport | M02/M04; M02; T10 |
| CM-S05 | For final b and later elected z in G, b occurs in E recursion of z; T(b) prefix T(z). E is well-founded and single-valued on valid closed input. | S03,S04; depth and elected uniqueness | M04; M02; T10 |
| CM-S06 | For closed D⊆D'⊆G, τ(D) prefix τ(D'); for closed D1,D2⊆G outputs are comparable by prefix. O_p produced by reachable ordering transitions equals an authorized prefix of τ(D_p). | S01–S05; closure immutability, same deterministic xsort and profile; no progress | M03/M04,K08; M02/K02; T10 |
| CM-S07 | Every delivered block is in validated G, has bound full payload, author/elected-window witness where appropriate, and appears once. No two delivered blocks equivocate; if two delivered blocks are causally related the ancestor precedes descendant; each segment is canonical. | S01–S06, disjoint closure differences, fixed sort, block-level V | M04; M02; T10 |
| CM-S08 | For all reachable p,q∈H and times t,u (including equal and different local views), emitted source sequences are prefix-comparable, valid, no duplicates and causal; safety even without delivery. | S01–S07 plus exhaustive transition/observer rules | M04,K08; M02/K02; T10 |
| CM-P01 | Under A-P, all H-authored valid blocks eventually enter every H local view and receive later H-authored observing blocks. | source dissemination, delivery/retries, retention, fair create, no unproved tip/skip assumption; paper Props 34–36 | M05; M03; T11 |
| CM-P02 | Under A-P, for every horizon d there exists r>d with a final leader in global history, eventually evidenced in each H local view. | post-GST round coordination lemma, agreed fair prospective election, advance and timer rules, quorum capacity; paper Prop 38 | M05; M03; T11 |
| CM-P03 | Under A-S,A-P and P01,P02, every valid block created/sent by H eventually occurs in every H output; every suffix emitted eventually if host also live. | paper Props 5,11,12; final witness arrival in finite closed prefix, non-equivocating correct author, fair output; explicit block not arbitrary client request | M05; M03; T11 |
| CM-P04 | Recover on same profile only with complete causal history or certified sufficient retained equivalent, monotone authored chain and watermark. Every acknowledged committed occurrence durable and applied at most once; pending effects retried or quarantined consistently. | approved durable transaction/idempotence, data availability, boot checks; host refinement separate | M05,N02,N03; M03/N01; T11/T24 |
| CM-B01 | An invariant covers initial state and every admissible transition (including adversary, environmental and crash), implies S08 and allowed capabilities. Any finite exploration with no abstraction proof is bounded only. | actual GSLT/transition rule ID table and observer, no dropped successor | K08,M03; K02/M02; T08/T10 |
| CM-R01 | All emitted witness packages construct exactly indexed Ap/Rat/SR/Final sound under primitives; every available admissible witness realized under declared finite search fair/termination premises. | selected constructive schemas, proof checker soundness, independent evaluator, collector identities, no protocol oracle | K06/K07,M02,L01; K03/M01/L01; T07/T12/T15 |
| CM-R02 | For every concrete source-related IR/native transition, observations match source step sequence or approved stutter and relation persists, including permitted effects and internal side conditions. | source rules, generated proof-indexed IR, verified primitive contracts, restricted lowering, actual observer | K09,L01/L02,M03; K02/M02/L01; T13/T15 |
| CM-R03 | If full logic transport claimed, matched successors in both directions, atomic valuations equal on shared observation vocabulary, hence formula pullback; progress transfer needs independent fairness/divergence theorem. | chosen GSLT morphism relation, Dev 1 observer; R02 alone insufficient | K09; K02/L01; T08/T15 |
| CM-H01 | Every host-authorized semantic commit binds exact source evidence, ordered occurrence suffix, prior watermark, profile, replay and concrete state digest; only host can execute after separate admission. No shadow commit; retained CBC/F1R3Skein behavior. | accepted T02/P0-B, Dev 4 host refinement, replay charges/event order, T15 | N01/N03/N04; N01/N02; T24 |
| CM-A01 | For declared release policy, runtime authority implies independent verification of all required closed statement identities, admitted primitive assumptions and exact build/config/epoch binding; all missing/tampered/ambiguous/out-of-budget cases fail closed. Dynamic proof checks additional. | T03 IDs, pinned Rocq, no unapproved axioms/admits, genuine package, policy allow-list, independent human approval | S01/S02,P01–P04,N01/N02; A01/P01/N01; T22/T25 |

A-P (conditional progress; unresolved operational details): at least q honest eligible responsive members in H; finite GST after which honest-to-honest transmissions of complete bounded messages delivered within Δ, accurate monotone local timers with phase deadlines > validated bound (include processing/creation/retrieval delay or prove bound); fair processing/authenticated retry and parent retrieval, no unbounded queue or storage starvation; finite closure available/retained until every required effect and recovery checkpoint; honest authors actually create/propose eligible blocks and do not starve accepted source payload; eventually running H with persistent authored ancestry and watermark; same prospective election covering all members. Need T11 to prove round alignment/advancement and dissemination from these operational premises for the approved algorithm, not assume a final leader as an axiom. Infinite withholding, permanent crash beyond budget, disk loss, or saturation may violate A-P but must not invalidate A-S/permit wrong commits.

No claim of universal deploy validity, transaction inclusion, execution-state equality, total arbitrary application progress or clock-based finality.

### Extension boundaries — not exact gate dependencies

- **CM-C01 (T16, C01/OBL-C01):** For distinct messages m,m' and admissible witnesses w,w', two-world observation sets disjoint iff for every admissible erasure set E and faults F1,F2 there exists differing projected coordinate outside E∪F1∪F2. Construct checked decoder or ambiguity witness; code distance for arbitrary errors differs from known erasures. No inference from CM-S08 alone.
- **CM-C02 (T17, C02/C03/OBL-C02):** A valid receipt quorum for one fully validated payload/descriptor/code profile/domain implies ≥q−f correct distinct holders with retained binding openings. Conditional retrieval yields k verified distinct coordinates and exact unique payload, only with approved receipt/commitment/codec contracts. 7/2/5 proposes k=3, GF(7) [7,3,5], not a bandwidth claim. Do not infer from header agreement that fragments exist.
- **CM-CH01 (T19, H01–H04/OBL-H01):** For polarized typed ports, logical occurrence send/receive/commit trace and atomic consumption/refinement preserved, with equal payloads still distinct occurrences. Exact delivery or refusal; no graded coercion; not implemented as application-wide typed channels on first drop.
- **CM-G01 (T20, G01/G02/OBL-G01):** exact rational slot-indexed grades and consecutive temporal runs/reset, and a conditional false-qualification bound only under explicit conditional sampling/adversary assumptions. An observed grade is not probability of finality; no authority, no implication to exact BAB or lossless payload coding. Pinned Snowman variant still to verify.

## 6. Fixtures and required mutations

Existing pinned finite example reproduced below. New fixture plans only, no harness code yet; Manager's separate measuring/harness branch rule applies. For each mutation verify intended reason (specific abstract invalidity, no finalization, or distinguishable observation), not just a crash.

| ID | Fixture / mutation | Expected result |
|---|---|---|
| F01 | n=4/f=1/q=3, elected A0 and D3; D1=C({A2,B2,C2}), D2=C({B5,C5,D5}); A2 absent from D2, D3 absent from D1 | verify A0 nested proof with outer A2,B2,C2; each inner A0,B1,C1. Rat(C(D3),A0), both finals on their own view, later stream extends first |
| F02 | Under A2, substitute B2 for B1 in its inner approval pack | invalid: B2 approves A0 in ambient view but B2∉C(A2); outer witness invalid |
| F03 | duplicate author blocks/ID, same author in separate inner pack entries | cannot reach q distinct within that pack |
| F04 | missing parent, malformed parent encoding, cycle, impossible claimed depth, invalid signature, wrong epoch/shard, identity collision, unrecognized election | pending only for missing data, invalid/bound reject for complete malformed evidence; no effect |
| F05 | only witness for finality is late depth r+3 ratifier vs r+2 cutoff; then deliver a genuine r+2 witness late in wall time | first cannot count; second may count, if all other premises hold. Timer alone never finalizes |
| F06 | two authentic internally valid forks by D, with honestly disjoint approval sets; q=2 mutant and q=3 normal | accepted equivocation evidence where structurally valid; no conflicting finality at q=3; mutant detects two competing finals |
| F07 | non-nested views, skipped earlier final by replacing predecessor recursion, earliest vs latest ratified predecessor, change sort/exclusion, use ambient rather than immutable closure | reject altered output / prefix or equivocation property; fixtures must expose mutants rather than assume all do |
| F08 | equal payload in distinct blocks, prior ordered prefix repeated after receipt, replay same occurrence | distinguish source occurrences; no duplicate block output, host occurrence effect idempotence separately |
| F09 | network withholding forever, pre/post-GST, faulty leader, expedited receive vs timeout, out-of-order ancestor/descendant, slow leader round and jump in completed round | safety across all paths; progress only if A-P and reconciled round rule hold; retain counterexample if post-GST gap |
| F10 | crash just before/after sign, persist, emit or acknowledgement; wrong profile/epoch; missing durable watermark, saturated pending queues | no double sign/fork or duplicate authorized effect; refuse or quarantine unsafe recovery; no blanket progress during failure |
| F11 | two LTSs equal finite traces but different shared successor; omit unvisited transition or invariant guard | branch certificate/transport checker detects, not merely log replay |
| F12 | q=5 n=7 f=2 distinct holder sets; outside exact gate, 0000/1100 raw ambiguous observation after possible faults | algebraic extraction refuses ambiguity; receipt/projection proof independent |
| F13 | mutate theorem/source/profile/observer/compiler/package/host capability between verification and startup; stale verdict; open proof | deny authoritative capability; runtime evidence against actual artifact independently |

F01 example uses symbolic ID sort; T09 must define exact canonical fixture IDs and oracle without importing generated/native code. Mutations F03–F13 not all executed. F06 prior example q=2 never licenses weaker scope.

## 7. Source clarification / proof gaps to resolve before acceptance

These are source-comparison and proof obligations, not reports that the paper has been refuted. Ask client to confirm exact code/paper variant or mark differences. Annotate paper locations in reviewed model.

1. **Genesis and correct-block predicate.** Appendix A Definition 25 presents special round 1 although depths in Definition 20 and algorithms/waves use 0. Definition 26 text is inconsistent/typo in HTML; Alg 1 line 22 uses no self-equivocation. Alg 1 line 22 counts all direct parent authors without explicit previous-depth/initial-root guard; Def 25 specifies previous round. Case-study normalizes depth 0 and checks parent quorum at d−1. Recommend explicit E0 convention (§3), confirm PDF/client and sign root rule. This is a deliberate clarification with effect on acceptance, not an implementation choice.
2. **Honest creation/repelling.** Alg 1 tip rule permits at most two tips per author while source proof 39 reasons about repelling known equivocators. Validating own author's no-fork recursively is not alone a fully specified tip-selection policy. Need last-block tie rule, parent selection in presence of forks, strict preservation of own previous author block and dissemination of all required missing ancestors. Define behavior at bootstrap, skips and retries. Do not reject valid fork evidence itself or silently prune it. T10 requires invariants; T11 must prove eventual repulsion/dissemination, not assume authors honest from valid block.
3. **ES timer/round rule.** Alg 3 lines 63–66 calls es_advance_round then create_block(completed_round()); Alg 4.2 lines 79–86 returns a max eligible round, phase 0 code does not visibly constrain the block to depth r and prose does. Timeout parenthesization, returned round vs actual creation round, progress from empty view, and jumps when high rounds arrive require exact transition definition. Propose phase-specific correct-depth leader gate, no bypass of cordial round predicate. Escalate any source/acceptance changes; do not code according to guess.
4. **Progress is more than reliable delivery / leader frequency.** Appendix C Prop 38 assumes correct miners aligned in a post-GST wave and that correct leader's messages are sent in time; Δ only bounds delivery after send. If the leader is late creating or nodes skip rounds, an earlier timeout may not suffice. Deterministic rotation does not by itself prove coordinated good waves, and pseudorandom election in the proof is not the defined round-robin implementation. Prove a round alignment/lockstep or catch-up lemma from clarified timer, processing, fairness and scheduling assumptions, or narrow the liveness profile explicitly with Meredith's approval. Do not claim a latency bound. Props 34–36 need enabled-create persistence and finite dissemination, including buffer closure and retries. Prop 12 needs entire finite super-ratification witness, not existence of leader block alone, to conclude finite-prefix delivery.
5. **Safety proof independence and boundaries.** Appendix C Prop 37 uses limit-view dissemination; for safety without progress use common admissible G and finite unions (case studies). Prop 3 proof boundary text r'>r+w leaves immediately next wave to establish separately by d−1≥r+w−1. In Prop 9 proof prose surrounding predecessor depth cases, reconstruct the maximum-depth argument explicitly (§3), including intermediate ratified but not final leaders. No proof relies on arrival order or eventual dissemination for prefix safety.
6. **Application validity / resource and recovery.** Paper source blocks and order do not assign deploy validity, effect semantics, signature API, proof resource limits, state digest, durable recovery, phlo, or host admission. Need Dev 4 exact ports and source-to-host interpretation; Dev 1 observer and logic; Dev 2 canonical fields. With finite resources the mathematical model's growing blocklace cannot be silently pruned; either retain enough proof/causal data with verified compaction or make capacity failure a progress exception and cease unsafe effects.
7. **Client equivalence.** No client variant supplied; compare source rule-by-rule including distinct author/fault budget, payload validity, rounds/leader/election, source clock model, threshold, genesis, ordering, retention, crashes, and actual signed executable inputs. Any deviation changes profile and proof assumptions, must be resolved before source lock. No equivalence to PR #651 or node design inferred.

## 8. Decisions D01–D07 (correspond to spec, proposed)

| Decision | Recommendation | Required decision/reviewer |
|---|---|---|
| D01 Trust architecture | Pinned Rocq kernel for checked source invariants, progress and refinement. Finite checks/mutations secondary. Explicit approved assumptions for crypto, identities, scheduler and storage, no unchecked axioms or admits. | Meredith/Manager; Dev 1 and independent Rocq reviewer |
| D02 Release boundary | Host owns signing, network, storage, execution, commit, replay. Closed module with typed witness/effect intents only. Separate static proof/actual-build/configuration admission and dynamic evidence verification. No implementation API guessed. | Meredith, Dev 4, independent security review |
| D03 First fragment | E0 paper profile, finite signed kernel and constructive immutable-context witnesses, symbolic branching safety, no full OSLF completeness. Approve exact observer and canonical schema before downstream work. | Meredith, Manager, Dev 1/2; client lead must confirm source |
| D04 Exact admission before optimization | Shadow/lab allowed only offline/provisional contracts with no commit capability. T25 requires M04 and M05 separately closed and refinement/host binding. If progress open, no advertised certified medium. | Meredith and independent review |
| D05 Efficiency empirical | Full-payload initial validation before receipt; optional coded/channel extensions separate gate. No unearned bandwidth or latency claim; source projection separate from availability. | Meredith/Manager; coding reviewer |
| D06 No graded commit authority | Advisory only, graded cuts don't become exact evidence; conditional risk only and no lossless payload claim. | Meredith; probability reviewer |
| D07 Integration order | No source edit/host cut until approved namespace, dispatch, exact second-drop + ca-canary baseline receipt and accepted T02. T03 and later work await accepted T01. No rebase/push/CI modifications. | Meredith, Manager, CA team and independent reviewers |

## 9. Actual read-only checks and evidence

Git version 2.56.1; Python 3.12.16. Used TLS CA bundle supplied by workspace after initial Git remote lookup failed certificate validation. Did not disable SSL verification. Git fresh private shallow repositories fetched by exact SHA and checkout detached FETCH_HEAD; verified git rev-parse HEAD, git status --short, read AGENTS.md/CLAUDE.md, Cargo.lock, rust-toolchain.toml, rholang/Cargo.toml and relevant docs. MettaIL sparse checkout at full doc SHA and git diff --name-only from the dependency pin; no source changes. No repository commits/pushes. Web primary arXiv v6 read. Workbook read from Library. Initial web GitHub pinned file opens unsuccessful; Git fetch succeeded. MettaIL L-1 items 38–48 inspected only for scope; refusal paths not exercised.

Reproduction from verified publications checkout:

```sh
cd consensus-types
python3 -B cordial_witness.py
python3 -B POPL28/checks.py
```

Observed outputs (bounded, synthetic; no tests of real signatures, timing, network, persistence, transaction validity, or generated Rust):

```text
Misbound inner approval proof (outside ratifier ancestry): REJECTED
A0 outer: A2, B2, C2, each inner A0, B1, C1
Non-nested views: view1-only A2; view2-only B3 B4 B5 C3 C4 C5 D0 D1 D2 D3 D4 D5
tau(view 1): ('A0',)
tau(view 2): ('A0', 'B0', 'C0', 'D0', 'A1', 'B1', 'C1', 'D1', 'B2', 'C2', 'D2', 'D3')
Prefix, later-leader ratification: PASS
Negative control q=2: incompatible final leaders Dx0 and Dy0: DETECTED
Same malformed blocklace at certified q=3: REJECTED
Honest intersection: 125 ordered quorum/fault cases: PASS

Logic: 1296 signed judgments, 648 valid derivations; 2 malformed mutations rejected.
Agreement: 513 admissible vote/fault assignments; q=2 counterexample.
Branching: equal finite traces distinguished; omitted successor rejected.
Adapter: 10 reachable states, 13 steps; duplicate-identity and replay transitions rejected.
Code: 343 words, minimum distance 5, 35 injective 3-coordinate projections.
```

The first three data lines above condensed from actual stdout; remaining lines reproduced as observed. Both commands returned exit code 0. The Cordial script also printed illustrative Snowman binomial numbers, not claimed as source or finality proof. No benchmark timings taken or reported. Both checked-out worktrees clean after scripts. The pre-existing examples are not T09 independent reference stepper, nor T10/T11, nor a certification of the published proofs.

**Not run:** Rust build/tests, feature-off, CA-33 tests, STE/reference checker, node/adapter execution, adversarial schedule exploration, Rocq, canonical artifact checker, any new fixtures, any client implementation. No claim about second-drop or optimization merges.

## 10. Handoff and required decisions

**Exit:** source-profile/registry draft and fixture plan produced; T01 not accepted. REQ-S01 provisional, REQ-S02/P02 and OBL-A01 remain open. All other registry items open and subject to actual proof/checker IDs. Manager must assign distinct reviewer, collect source/observer/host/schema receipts, and record the pending transition gate.

Meredith / Manager: supply (i) exact client Cordial repo and full commit or explicit instruction that v6 paper profile is the source and client comparison remains a separate blocked integration; (ii) client choices for genesis/depth, election, valid payload/deploy occurrence and sorting, timer/advance/skip, tip/repelling rules, dissemination, retention/crash profile; (iii) Dev 1 observer memo, Dev 4 host assumptions and Dev 2 schema proposal; (iv) confirmed namespace and branch names/dispatch after review; (v) new exact host base when supplied by CA team. Ask independent reviewer to challenge CM-S04/S05/S07 and CM-P01/P02 first.

Then return T01 revision incorporating approved decisions and corrections. Wait for Manager/Meredith approval; T09/T16 require accepted T03. Do not change scope.

**Provenance:** Draft prepared by Dev 3 (ChatGPT/Codex) for Lucius Gregory Meredith, with cited primary paper by Keidar, Naor, Poupko, Shapiro and pinned F1R3FLY research proposals. This is not an independent reviewer verdict or scholarly authorship claim.
