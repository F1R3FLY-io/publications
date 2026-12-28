# F1R3FLY | T01 independent scientific review — R01

**For:** Manager Agent

**From:** Astra (Reviewer)

**Re:** M-C01-ASTRA-T01-R01 — paper-v6 research profile and constructive semantic contracts

**Timestamp:** 2026-12-25 09:27 PST

**Disposition:** REVISE AND RESUBMIT T01 v0.2. Conditional endorsement of the mathematical architecture; no profile freeze, theorem closure, implementation dispatch or release approval.

## 1. Executive disposition

The team has done good work. In particular, the decomposition into immutable causal certificates, constructive threshold witnesses, source branching safety, explicit refinement, and separately conditional progress is scientifically defensible. The anchor argument can be made rigorous even at the first possible following wave. Nothing in this review requires abandoning the programme.

There are, however, unresolved choices at the level of the exact formal system, not just routine implementation details. The main ones are (i) the ES operational advance/create/timer contract and its progress theorem; (ii) the relationship between GZ's fixed-context spatial semantics and Cordial's nested causal contexts; and (iii) the exact source/target theorem and authority interfaces. I recommend fixing these together in a single T01 v0.2, not dispatching parallel implementations against different interpretations.

**Keep the research and deployment gates separate.** Accept Meredith's selection of the eventually synchronous, three-round Cordial Miners paper v6 as the research target; client implementation equivalence, actual DDL encoding, and real host admission remain separate. No need to wait for the T02-A engineering receipt or second drop to settle the mathematics. No requirement to finish T10/T11/T15 in T01: the present exit test is an unambiguous profile and precisely stated open obligations, not the completion of those proofs. However, a missing operational definition is not an acceptable open proof of an already specified theorem. Avoid a schedule that requires actual host equivalence before offline research can move.

I use **affirmative** for an appropriate statement/design or a mathematical lemma for which I supply/check an argument; **conditional** for a viable statement dependent on explicit corrections or proofs; **reject** for an inference or formulation that cannot be accepted as stated. These are review recommendations, not Rocq proof receipts or manager approvals. “Freeze” below means the offline research contract; “later” means proof/engineering/admission gates. All material claims remain open in the tracker until their own exit evidence is separately reviewed.

**Independence disclosure:** I helped Meredith develop the research proposals underlying this programme, including the constructive coalition, nested causal, code extraction, and channel ideas. I am independent of the Dev 1/2/3 submissions in this packet, not independent of all originating scientific claims. This review therefore cannot close my own material claims. Obtain a qualified reviewer independent of their development for final scientific/kernel acceptance of those results, as well as a separate security/artifact reviewer for node admission. No self-certification.

## 2. Evidence and source anchors

I extracted the supplied review packet into private scratch. All six manifest checks passed, including the five evidence files whose raw-byte SHA-256 values are listed by the Manager. File contents, not the mere names, were inspected. The verified evidence digests are:

| Input | SHA-256 |
|---|---|
| Dispatch | 4c5f481ab407b82415709c4498de25fc4d4c3d71724933bc38aca20716b9bb64 |
| Dev 3 source profile v0.1 | a33b2773d8e8e09e18f6bd3ab090a6dbc866b4992c6d72a133a537f560319009 |
| Dev 1 semantic observer v0.1 | 8d008997f70a1c84fcb463e2ff3df4019af8fbca27a6c6d12c3cbfdf9c68c22c |
| Dev 2 readiness memo v0.1 | 9c85fce9a69e95a5bca846f9e5887aa5f6557f3d56d59465fcc6562d924513ce |
| Manager reconciliation R01 | 633b9a500c03c55b42bd947ef679fcf534b07886014519f0a908daa6fc8544fb |
| Fixture transcript | aaa4bdb8735cd11945e88150535f03344cb31613f167d56300d86d403269baa7 |

Primary-version checks (I consulted the actual versioned HTML clauses, not only the submitted summaries):

- **CM:** Keidar, Naor, Poupko and Shapiro, [Cordial Miners, arXiv:2205.09174v6](https://arxiv.org/html/2205.09174v6), §§4–6; Algorithms 1–3, 4.2; Appendix A Definitions 14–29; Appendix C Propositions 3, 5, 9–12, 34–39 and Lemma 31 as applicable. Specific anchors accompany the findings below.
- **GZ:** Gabbay and Zanolini, [A declarative approach to specifying Paxos using three-valued modal fixpoint logic, arXiv:2502.00892v2](https://arxiv.org/html/2502.00892v2), §2, Fig. 1; Definition 3.3.2/Fig. 5 and Definition 3.4.1/Fig. 6. These define the actual denotation, not our evidence system.
- **ST:** Gabbay, [Semitopology, arXiv:2303.09287v5](https://arxiv.org/html/2303.09287v5), Definition 1.1.2. A finite semitopology here is a specialization; not an assumption of topology or intersection closure.
- Internal sources: Dev 3 §§2–8, Dev 1 §§2–7, Dev 2 §§2–5, reconciliation R01-01–13. The Manager/Dev 3 report exact publications pin 6d9840ad580bc931927d267ae036d3c658cd4a00, node pin 575e9d9e98e9786ed273b57335e3a1358b1cdb8c and MettaIL docs pin e754e9a71c5bc9ae91ce12375f8d07424401f3b4. I have not independently fetched those trees in this review. REQ/OBL mappings below are from the packet, not a fresh audit of requirements.csv. Dev 1/2 must re-read their pinned inputs, using the approved trust configuration; private precursor snapshots are not source-lock evidence.

## 3. Source fidelity and safety findings

### A01 — Profile identity, roots and valid closure (R01-01/02/08; CM-S01; REQ-M01/M03, OBL-M01/M02)

**Severity: high; conditional; freeze blocker until exact choices recorded.** CM Definitions 14–20, 25–26, 29; Algorithms 1 and 3; Dev 3 §§2–4, 7.

The candidate's derived depth, reflexive causal closure, same-author incomparable fork predicate and explicit distinction between physical arrival and validated local inclusion are correct design choices. CM's Appendix A root/round convention and wording of correct block are internally awkward compared with the algorithms and depth definition. Do not silently resolve by treating every depth-one block as exempt or by checking any q direct parents irrespective of their depths.

Recommend the following as explicit E0 choices for Meredith, not decisions made by the reviewer:

1. Roots have no parents, depth zero, validated domain/author/payload; no preceding-depth quorum required. Each correct author has a unique durable root creation per epoch. Authentic Byzantine root forks may be separately structurally valid. An initial empty inbox is a separate state with explicitly enabled bootstrap; do not evaluate max of an empty set as a fake completed round. For d>0 require q distinct direct parent authors at depth d−1. Definition 14 acknowledges a direct pointer; Definition 16 observes a path. Even if phrased as observation at depth d−1, strict depth implies that such witnesses are direct parents. Algorithm 1's undifferentiated parent count is not an adequate substitute.
2. Separate predicates ValidBlock, SelfConsistentClosure, and CorrectAuthor. A well-formed block from a faulty author is not a correct author. CM Definition 29's recursive repelling check is compatible with retaining competing, individually admissible forks. Do not infer that merely validating a block has repelled every known equivocator from future tips. Freeze the full creation policy (prefix tips, selected among at most two per author, which known equivocations may be omitted and why, own previous block mandatory), last-block selection, and explicit treatment of receipt, buffer, and aborted signing. Prove that the policy guarantees both required previous-depth quorum and inclusion of the last own block, even with a skipped eligible depth. In particular, two arbitrary selected tips per faulty author need not preserve all omitted ancestors; verify the actual dissemination contract rather than asserting all prior local blocks are observed without qualification.
3. Separate structurally valid/fully closed block, authenticated author, and payload-domain validity V. Full payload availability/binding and deterministic V are E0 obligations, not source-paper application-validation or external-effects guarantees. Freeze block occurrence identity, canonical encoding *contract*, signature scope and hash assumption; precise serialization/IDs are later T03 work. Pending/missing data cannot enter D_p; malformed complete closure is rejected. Distinguish protocol validation from host envelope authentication, no hidden oracle.
4. For E0 prefer a fixed set F (bounded adversarial identities selected for the execution); security quantifies all such F. If cumulative adaptive corruption is included, define F as the eventual union over a run, H=never corrupted and proofs for any fixed admissible bound on the total union. A past honest signing event by a later compromised identity must not be used as a never-corrupted witness; no mobile faults, horizon-dependent retroactive membership, or runtime ghost honesty. If A-S denotes fixed cryptographic/environment/transition assumptions, do not include “the correct chain and valid closed history hold” as assumptions **of the proof establishing them**. Name them as invariant conclusions of CM-S01; the subsequent combinatorial lemmas may assume them.

Maintain a ghost common admissible G per execution, not a global synchronizer or a runtime check. Explain how G accounts for generated valid blocks that are not yet delivered; no finite-prefix proof may depend on eventual acceptance of such a block. The source observer can be versioned independently of real host state.

### A02 — Quorum mathematics and fork exclusion (R01-03/05/08/10; CM-S02/S03; REQ-M02/M04, OBL-M01/M02)

**Severity: foundational; affirmative as a conditional mathematical lemma; later mechanization.** CM Definitions 17–22, Lemma 31; Dev 3 §3; Dev 1 §2.3.

For integer q=floor((n+f)/2)+1, 2q>n+f, so for J,K of size at least q their intersection contains more than f identities; at least one h∉F. The strict inequality n>3f gives q≤n−f, hence a quorum of H exists. These statements are independent of schedules. Directly checked cardinalities: (4,1,3) has 5 actionable opens, (7,2,5) has 29. Availability in this arithmetic sense is not dissemination.

If distinct incomparable same-author blocks x,y both have Rat in some finite closed views D1,D2 of the **same G**, obtain approval blocks a_x,a_y by the common honest author h. If a_x=a_y, it cannot approve both. Otherwise the honest chain makes them comparable. The later observes both x and y, violating its claimed Ap. Thus two fork targets cannot both be ratified in one admissible G, even across non-nested views. This does not require a unique choice of approval witnesses or transitive approval. Rat for a leader is a block property with quorum evidence; a mere quorum of signed claims about approval is insufficient.

SR implies Rat since its nonempty outer family contains a valid inner pack in the same ambient closed domain. At an elected depth a unique agreed author is specified; distinct blocks by this author at that depth are incomparable by strict depth increase. So at most one ratifiable and hence final leader at that depth. Do not generalize this to "at most one leader block exists": equivocation evidence must be representable. Retain the weaker-q negative control; the impossibility argument uses 2q−n>f, not a majority slogan.

### A03 — Immediate following wave: propagation (R01-05/08/10; CM-S04; REQ-M02/M04, OBL-M02)

**Severity: foundational; affirmative conditional lemma; later mechanization.** CM Proposition 3, Definitions 22–25, Fig. 2; Dev 3 §3 and Dev 1 §2.3.

Let b be final at r and z a valid cordial elected block at d>r, so d≥r+3 in E0. Let J be authors of selected outer ratifiers c_i for b, each of depth ≤r+2 with Rat(C(c_i),b). Let K be the q distinct previous-depth parent authors of z. Pick h∈J∩K outside F. Its parent a_h has depth d−1, whereas c_h has depth ≤r+2≤d−1. By chain comparability and strict depth increase, either c_h=a_h if depths coincide or c_h is a strict ancestor of a_h. Thus C(c_h)⊆C(a_h)⊆C(z). The inner approval witnesses of that ratifier remain valid in C(z), so Rat(C(z),b).

This proves the immediate case d=r+3 as well as all later waves. No wait for propagating the entirety of the earlier outer certificate, no eventual delivery assumption and no transitive approval. The conclusion is *ratification by z*, not necessarily SR by z, nor approval of b by z. Require actual known closure inclusions; a union of outer contexts cannot manufacture an inner pack.

Negative fixture: positive at exactly d=r+3 with equal-depth honest parent/ratifier; mutate the preceding-depth test or the cutoff to admit a c_h at depth d or later, so the proof's ancestry implication no longer follows. Demand a mutant that actually distinguishes the property, not simply a syntactic change. Also retain the provided misbound B2-in-A2 case and a correctly timed wall-clock-late block, distinct from a depth-late witness. Cutoff is a property of the DAG, not the receipt clock.

### A04 — Anchor recursion, prefix and causal order (R01-02/09/10; CM-S05/S06/S07/S08; REQ-M03/M04/K08, OBL-K02/M02)

**Severity: foundational; affirmative on the denotational lemmas; conditional on exact source order/emission contracts.** CM §5, Algorithm 2, Definition 6, Propositions 9–12; Dev 3 §3.1.

Let E(z) be the greatest-depth strictly earlier elected block in C(z) ratified by C(z), or null. In the same admissible G, finite closed C(z) gives a finite candidate set; same-depth ties are impossible among ratifiable leaders by A02. Define T(null)=empty and C(null)=empty; recurse by strict depth. Fix b final at depth r. For any later valid cordial elected z, A03 makes b a candidate for E(z). Therefore E(z) has depth at least r. If equal, E(z)=b by A02; if greater, apply the same argument to E(z). It is valid, elected and cordial, and has strictly smaller depth than z. Induction on depth terminates at b, so the recursive concatenation T(b) is a prefix of T(z). This proof does not require E(z) itself to have been final. Handle z=b separately.

For D⊆D', Final(D,b) persists in D' because each finite witness refers to its own immutable closures with the same cutoff; do not replace original Ap with a fresh closure of another observer. A later selected final either equals the old one or has greater depth. It follows that τ(D)≼τ(D'). For non-nested finite closed D1,D2 within one G, their union is finite closed; both outputs prefix τ(D1∪D2). This is a mathematical device, not a realiser that merges local contexts or independently possible runs.

For a recursive sequence of anchors c_0,...,c_k in increasing depth, the C(c_i) are nested. Each segment draws from C(c_i)\C(c_{i−1}), so no repeated block occurrence. Within a segment Ap(c_i,·) excludes any competing fork. If x was emitted by an earlier anchor, every later anchor observes x, so cannot approve an incompatible y. If an earlier emitted block x has ancestor y, then y was already in that earlier anchor's closure, so no later segment can emit y after x. Within a segment an agreed topological sort preserves ancestry among included blocks (including paths through excluded blocks, not merely direct edges of the induced subgraph). This establishes nonduplication, fork exclusion, causal order and prefix compatibility. It does not assert that all ancestors of every delivered block must be delivered. Source blocks have domain-valid payload bindings, not necessarily individually ratified leaders.

**Required freeze corrections:**

- Source xsort is a fixed causal order (CM §5). Recommend the proposed bytewise canonical-ID tie break among eligible blocks on the strict ancestry partial order restricted to the included set. With an excluded intermediary, preserve ancestor precedence; simply deleting vertices and their incident arcs can lose it. The symbolic depth+ID fixture is a different allowed fixed sort; do not silently equate it with the chosen exact sort. T03 pins codec/order vectors. No resorting historical segments on later arrivals.
- Prove each valid elected anchor approves itself (no self-equivocation in C(anchor)); justify the Algorithm 2 shortcut using already-output anchor identity **only** with the appropriate prefix/complete-segment watermark invariant. Separate the pure τ from incremental delivery. A partly persisted/emitted segment needs explicit cursor and retry semantics; Algorithm 2's optimization must not suppress undelivered suffix or re-emit old occurrences.
- Replace ambiguous S07 "author/elected-window witness where appropriate" by statement of the precise anchor/segment witness, Ap and validity for every emitted block, and separately finality evidence for the latest selected anchor. A general delivered block need not itself have an election-window or quorum certificate. Specify temporal prefix across all correct outputs and a monotone immutable issued prefix, not just two instantaneous recomputed sequences. S08 is BAB safety, not BAB liveness or source→application validity.
- Add discriminating controls: two already valid anchors with a non-final ratified intermediate; equal-depth honest intersection at the next wave; nonnested views; a late admissible competitor outside a previously committed closure; an excluded middle ancestor in a topological order; partial output crash and retry; shared payload in two separate occurrences. Do not require every mutant to produce an agreement violation: distinguish exact order contract failure, no finality or wrong acceptance.

## 4. Conditional progress — principal scientific risk

### A05 — Source phase/timer contract and post-GST alignment (R01-02/08; CM-P01/P02; REQ-M05, OBL-M03)

**Severity: critical; reject inference from fair election plus bounded transmission alone; conditional theorem and freeze blocker for unresolved operational premises.** CM Algorithms 1/3/4.2, §6.2, Propositions 34–38, 39; Dev 3 §§4–5, 7.

The submitted source discrepancy is real. Algorithm 4.2 returns a maximum eligible round, while Algorithm 3 then uses completed_round() to create the block rather than explicitly consuming that result. The phase-zero block selection in the pseudocode lacks a visibly exact depth test, the logical parentheses require interpretation, and the receive-triggered pseudocode needs bootstrap/timeout/internal scheduling semantics. §6.2 specifies prospective deterministic leader election; Proposition 38's argument invokes a probabilistic leader choice and begins from a post-GST round in which honest miners are already aligned. A known rotating leader is an acceptable research selection, not a proof of good waves.

Recommend defining a pure explicit phase function for eligible local r:

- cordial(r) AND (phase_predicate(r) OR expired(r)).
- r mod 3 = 0: exact elected block of depth r available.
- r mod 3 = 1: Rat of the elected depth-(r−1) block in the closed cutoff view.
- r mod 3 = 2: SR of the elected depth-(r−2) block within cutoff.

No phase timeout can bypass cordiality or count as proof. Commit to an exact operational rule for selecting r, deadline start (when that local round first becomes cordial), monotonic clock/drift and early advancement, round creation target, and when a creation request becomes irrevocably eligible. If r is selected, creation at r+1 must use the specified prefix and satisfy prior-own-ancestor and previous-depth quorum. If the actual design uses a different completed_round(), show why the phase test still guards that actual target. Choose catch-up/skip rules, timer wakeups even when no message arrives, fairness for validation/creation/signing/timers/retry, boot and late arrivals. Define how queued work and finite capacity enter safety vs progress. No hidden rule change made here.

**Why the existing proof gap matters.** Consider n=4, f=1, q=3 and one wave whose elected honest leader is L. Two other honest miners and the faulty member can supply a preceding-depth quorum without L's new block. If L's local creation/processing is scheduled late, the peers can reach the end of their local first-phase timeout and create successor blocks not observing L. They can also progress before the requisite later approval packs arrive. Eventual delivery bounds measured *from send* do not bound the lag before L sends. Ordinary eventual fairness permits every such delayed creation eventually, yet permits delays longer than individual timers. With skips, L may fail to create the elected-depth block at all. The same policy can target successive known correct leaders. This is a schematic challenge to the weak timed premises, **not** a constructed counterexample to a fully specified v6 operational transition system; the exact skip and scheduler rules still need to be fixed. Dev 3's A-P rightly anticipates a bounded processing/creation/retrieval contract, but presence of a phrase about a valid bound is not the missing round-alignment theorem. Even bounded local service must account for relative round-entry skew, the earliest timeout, early phase release, and completion of parent retrieval. Do not replace this obligation with an assumption of infinitely many final leaders.

**Suggested theorem decomposition (T11):**

1. Prove no permanent stall of required correct miners, or a precisely stated progress quorum, from operational rules and fairness/response capacity including idle timer transitions. A transiently enabled action may be lost as higher rounds arrive; ordinary fairness is not enough to preserve a particular eligible create. If skip supported, prove the weaker appropriate monotone advancement property.
2. Prove eventual closed delivery and mutual observation (A06 below); distinguish transmission of bytes from validation/parent-complete admission. Prove or explicitly avoid reliance on eventual expulsion of equivocators. The recursive repelling validity check alone is not a dissemination theorem.
3. For the chosen timeout, scheduling and network model, derive infinitely many qualifying correct-led windows in which at least q correct members actually create the required rounds. A sufficient *local* window condition for a good wave r is: the correct leader creates b at r; each of q correct r+1 creators has b in its complete ancestry when creating its block; each of q distinct r+2 creators observes complete approvals by q distinct authors from the prior phase. Since b's author is never corrupt, each r+1 observation approves b. Each r+2 block then ratifies b; those q ratifiers constitute SR at the cutoff. This is a simple constructive sufficient lemma from phase delivery/creation, not an operational proof of its infinitely repeated antecedent. Derive windows using bounds on actual phase-entry skew, leader creation/ingress and closure-ready delivery, and phase gating; address the adversary's use of early progress and prospective knowledge. A sufficient synchronizer, explicit no-skip restriction for correct-led phases, or strengthened synchrony contract might be needed; these are source-profile choices for Meredith, not reviewer mandates to alter the algorithm.
4. Combine that proof with fair output and finite supporting witness delivery. If necessary, formally label an interim *conditional-on-good-windows* research theorem. This can be useful offline, provided Meredith expressly approves the narrowed theorem and the stronger implementation-level ES liveness obligation remains open. It is not a certified atomic broadcast module and not a substitute for M05 at the exact admission gate.

There is no need to complete this timed proof before T03 schema work if v0.2 precisely specifies the transition rules and quantified open premises, and clearly assigns the proof to T11. There is a need to resolve the source choices before calling the profile frozen. No latency claim, no safety assumption about GST.

### A06 — Dissemination and delivery, including Byzantine-authored delivered occurrences (CM-P01/P03; REQ-M05, OBL-M03)

**Severity: high; conditional; freeze statement correction, T11 proof.** CM Definition 27, Propositions 5, 11, 12, 34–36; Dev 3 §§3–5.

Strengthen P01 to state mutual dissemination explicitly: for each b valid and authored by a never-corrupted member, and each h∈H, b eventually enters D_h and there exists a later h-block that strictly observes b. Merely saying “receives later H-authored observing blocks” is ambiguous about per-author quantification. Need finite closure retrieval/retention and creation of an observing block even with skipped depths and capped tip selection. For any finite final proof used by P02, eventual evidence in every H view requires the full support including any Byzantine-authored ancestors/ratifiers, not merely receiving the leader. A chosen good-wave construction with honest outer/inner authors plus complete ancestry relay suffices. More generally require dissemination of valid complete evidence retained at a correct participant. No assumption that all Byzantine private forks must be revealed.

For honest-authored b, choose, for each h∈H, a block a_h observing b after dissemination. Finiteness of H gives a maximum depth m. For a later final leader z with depth d>m, its parent author quorum intersects H, and the selected honest parent lies at depth d−1≥m, hence observes a_h by the honest-chain argument. Thus z observes b. In the finite E recursion of z, take the first anchor observing b. Since b's author never equivocates, it approves b; b is in the relevant closure difference and enters T(z). The complete finite final witness eventually enters each correct D by P02, not merely z itself. Monotonic τ and fair suffix emission then yield eventual delivery. This is an independent conditional proof skeleton, not a proof of P01/P02.

Add a separate agreement-termination consequence often needed for BAB: if any correct participant emits occurrence x (possibly authored by a faulty member), every continuing correct participant eventually emits x under the progress hypotheses. At that emission there is a finite final anchor b with x in T(b). An arbitrarily later final z has T(b) as a prefix by A04. Once its finite final evidence becomes available everywhere, fair suffix emission yields x everywhere. This is stronger than instant prefix comparability, and does not assume that every faulty source request is ever delivered. Distinguish correct-block validity/liveness, eventual delivery agreement for already delivered blocks, and client proposal inclusion. No claim over arbitrary deploys.

### A07 — Recovery, finite resources and authority (CM-P04/H01; REQ-M05/N01–N04, OBL-M03/N01/N02)

**Severity: high; conditional; abstract crash contract at freeze, actual T24/host proof later.** Dev 3 §4, Dev 1 A07/A09/A14/A15, Dev 2 §5; handoff constraints; CM does not specify a node durable-effect protocol.

Split P04 into safety and conditional liveness. For safety, across every crash point, require a durable author-chain/signing intent before an external signature can escape and before competing intents can be signed; on restart restore compatible domain and exact intent/receipt or quarantine. Persist ordered-prefix intent, commit record, and corresponding state/effect watermark in an explicitly atomic or proven recoverable transaction. Test crashes between intent, durable signing, transmission, apply, watermark, ack; replay of an already-used intent; lost or mismatched storage. Retrying a source occurrence should not duplicate an authorized state commit. Arbitrary nontransactional external I/O cannot be promised exactly once just from a watermark. Conditional liveness adds eventual restarts or continuing responsive quorum, available durable contents or a proved sufficient compaction/refinement, successful transactions and fair retries. Without these, halt unsafe effects and record liveness failure. Source history growth beyond lab caps cannot silently discard ancestry; no compaction theorem by fiat.

For E0, separate source ordered occurrence/intent from host authorization, execution validation, replay state and durable commit. A block hash is not a deploy identity; equal payloads can be distinct blocks, repeated deploys can be distinct block occurrences. Dev 4 later defines projection and actual durable linearization and checks accounting, guard, replay, refusal, and state/digest semantics. Nothing here cuts the Casper host boundary.

## 5. Constructive semantics and term assignment

### A08 — GZ clause audit (R01-03/04; T01.S01–S04; REQ-K01/K02/K06–K07, OBL-K01/K03)

**Severity: high; affirmative on the finite coherent semantics; conditional on frozen rule coverage.** GZ §2, Figures 1, 5–6; ST Definition 1.1.2; Dev 1 §§2–3, Dev 2 §2.

Dev 1's correction is justified. GZ's primitive predicate valuation is indexed by stage and point with valuation fixed, not by the current open. The middle value is broken, not the absence of evidence. At (n,p,O,valuation), nonempty O, the member modality changes p over O and retains O; the open modality changes O over nonempty declared opens and retains p. There is no requirement p∈O for every context. Adopt for E0 the explicit finite grammar of constants, pointwise atoms, negation, min/max connectives and member/open min/max modalities. Restriction to nonempty actionable opens and finite declared carrier is a profile restriction. The quorum family with empty set adjoined is union closed and includes the full population; no intersection axiom. General finite semitopology requires exact open enumeration/representation, not the cardinality formula.

For k=b,t let +_k assert v≥k and -_k assert v<k. Negation reverses the order and fixes b, so:
  +_k(¬A) iff -_{bar k}(A), and -_k(¬A) iff +_{bar k}(A), with bar b=t, bar t=b.
For example v=b is +_b and -_t, not +_t or -_b. Definite truth is +_t; definite falsity -_b. GZ's designated values are b and t, whereas authoritative exact effects require definite truth of the relevant predicate plus proof and effect gates. No contradiction between this policy and the source logic.

Finite min≥k requires a product over **all** children; min<k requires a tagged counterexample. Finite max≥k requires a tagged witness; max<k requires a complete product. Apply separately at the member/open domains. This yields the table by structural induction, provided leaves genuinely evidence the stated coherent model. Equality/membership may be checked primitive contracts. For Co=exists_open box_member, the positive constructor returns an actual open and complete member product; negative returns for **each** declared open a tagged negative member at that open. No forced inclusion of the original p. Empty opens not actionable. Elimination of dependent sums must keep witness indices in scope; substitution/cut must preserve them. Pin exact finite formula set, ordered premises, index changes, side conditions and constructors; exclusion of implication introduction/MP, object-language unbounded quantifiers, temporal operators, general fixpoints, and other truth tests from first realized rule table is sensible. Derived formula abbreviations may expand only into the admitted grammar; don't advertise an unsupported eliminator. The finite dependent products/sums over validated source block data are separate typed data/protocol operations, not proof of full first-order GZ.

**Counterexample to unlicensed reindexing:** I={1,2,3}, opens ∅,{1,2},{2,3},I; A true at point 1, false elsewhere. Diamond_member A is t at {1,2} but f at {2,3}, even though the primitive A valuation is pointwise. Preserving a point/atom alone therefore does not license changing the open of an arbitrary nested formula. No basis optimization for open-sensitive formula without a proved equivalence.

### A09 — Three-valued denotation versus operational signed ledger (R01-03, REQ-K02; T01.S02/S03/S04)

**Severity: high; affirmative to the separation; conditional on coherence policy.** Dev 1 §3.1, Dev 2 §2.1, GZ Figures 1 and 5.

Keep independent per-threshold sets of evidence references, not a default truth assignment. The definite (+_t,-_b) pair alone cannot distinguish certified middle from no evidence. Maintain both threshold pairs and their validation status; +_t⇒+_b, -_b⇒-_t. Both signs at one threshold, or contradictory cross-threshold supports, cannot denote any one coherent v. Contradictory authenticated utterances are not contradictory semantic facts unless independently validated against the same exact indexed proposition. A complete consistent valid ledger determines the three-valued interpretation; partial evidence may be a sound subset without determining a unique value. Propagate availability as an operational relation, not as a four-valued GZ theorem. State what a checker does on conflict of candidate vs validated support, and scope conflict to the exact index and required proof. Do not require global absence of contradictions, which an asynchronous adversary can withhold; instead validate exact immutable local support and authoritative protocol conditions. Late evidence about other closures cannot revoke the old Ap fact, and genuine two-fork history is not itself a malformed ledger.

No negative from missing data, unknown result, timeout, invalid positive proof, cap exhaustion or generic signature. Negative source evidence is a checked finite closed-domain refutation or other explicitly proved primitive contract. A false predicate and a refusal to establish that predicate are different. Add controls for four operational pair states, all nine pairwise truth combinations, both threshold negation mappings, cross-threshold conflicts, late contradictory claims, unsupported constructors, and unavailable universal member versus a genuine negative member.

### A10 — Nested immutable context bridge: do not identify SR with repeated unqualified Co (R01-05/06; CM-R01, T01.S06/S11; REQ-K06/K07/M02/L01, OBL-M01/K03/L01)

**Severity: high; conditional; freeze blocker for exact rule meaning.** GZ Fig. 5 fixed valuation under modal reindexing; CM Definition 22; Dev 1 §2.3/§3, Dev 2 §2.4, Dev 3 §3.

The Cordial dependent witness shape is correct:
  Rat(D,b) = sum over J∈Q of product over j∈J of (specific a∈D by j, Ap(a,b)).
  SR(D,b) = sum over K∈Q of product over i∈K of (specific c∈D by i, Rat(C(c),b)).
Every inner pack has its own chosen open and causal snapshot, and independent authenticated distinct author accounting. This does not follow by simply applying Co twice to an unindexed approval atom. GZ's modalities leave the valuation and immutable snapshot fixed and only reindex point/open. The step from D to C(c) changes the causal snapshot. A sound bridge is either a fixed valuation over explicitly parameterized atoms Ap(a,b), RatAt(c,b) whose definitions include checked closure identity and a separate typed dependent witness derivation, or a declared checked closure-indexed reindexing rule with its own semantics and preservation proof. Do not use an opaque RatAt/Final oracle: its derivation must construct the inner evidence. Make the index algebra and checked inclusion lemmas explicit, and show how rule-to-term elaboration realizes these dependent products, not just the propositional Co table. All support is typed with epoch/domain, target, immutable closure commitment, observer, valuation, relevant point/open and authenticated block identity. For a particular approval witness a, closure is globally determined by authenticated parent pointers, not by available inbox content.

At collection time distinguish shared logical statement/context key (including the threshold/sign and exact operand/parameter scope) from individual evidence piece identity/digest. A generic existential-over-opens collector may maintain support for each proper context, or a justified pointwise uniformity. A universal product is keyed by the *entire* enumerated domain, not q of it. Multiple valid blocks by an author can supply alternative proofs but not extra slots. Canonical choice among current supports is not schedule-independent selection: record the actual selected proof where replay-critical, and distinguish witness observational equivalence from equality of bytes. Exclusions and missing alternatives affect conditional progress, not logical complement.

### A11 — Soundness, finite completeness and budgets (R01-04/12; T01.S03/S04; REQ-K01–K07, OBL-K01/K03)

**Severity: high; affirmative as finite schema theorem; conditional for checker/implementation.** Dev 1 §3.3/§7, Dev 2 §§2–3.

Separate three theorems: (1) soundness of derivation schemas relative to well-typed coherent models, exact enumeration, validated atom/primitive contracts and substitutions; (2) mathematical finite completeness relative to an algorithm that produces a valid witness for every true signed atom in a complete finite model; (3) implementation checker correctness and completeness for exactly encoded supported instances whose witnesses/verification fit the resource policy. The structural induction for (1) and (2) is straightforward using A08, but an assumed decidable atom without a constructible certificate does not imply (2). Define semantic validity independently of checker acceptance; proof-of-acceptance tautology is not soundness. For (3) prove a conservative bound including support entries, serialized sizes (including leaf evidence), parser/decoder, sharing, recursion stack, checked count arithmetic, and actual verification work, or quantify over an independently defined fitting witness. Even a small formula and n=7 can generate many products. Proposed caps are provisional lab choices only; no changes to existing CA constants. Finite DDL/GSLT presentation is not finite reachable-state space or general decidable matching/proof search. No full 3μQL/OSLF completeness claim.

T03 should pin domain-separated statement/profile/theory/observer/rule/assumption identities; exact ordered premises, canonical allowed encodings and typed binders, strict parsing, bounds and refusal classes in the *offline artifact* schema; distinguish ordinary cryptographic digests from logical occurrence IDs. Separate schema data and independent evaluation from shared checker/realizer algorithms. Reject inconsistent or resource-exhausted artifacts without producing a semantic false. No need to freeze a particular CBOR subset or numerical budgets in T01, beyond explicit requirements and the mathematical completeness/domain contract; exact API choices under separate T03 dispatch. Preserve node BLAKE3 tags, dependency pins and existing refusal texts.

### A12 — Realization, proof witnesses versus executable correctness (R01-04/05/06/09; T01.S11, CM-R01/R02; REQ-K06/K07/L01/L02, OBL-K03/L01)

**Severity: high; conditional; freeze contract, later construction/refinement.** Dev 2 §§2/5, Dev 1 §3.2, Dev 3 registry.

The one-shot result-port convention, fresh private joins for products, tagged sums, typed eliminators, scoped dependent binders, reusable proof data vs linear capabilities and explicit cut/substitution are appropriate. Require an actual rule coverage/refusal crosswalk from Dev 1/2. For every admitted derivation D, R[D] with typed resources and independently validated leaves must emit only a well-indexed inhabitant of the conclusion and at most once; proof DAG reuse cannot duplicate effect permissions. Show both guard/matching correctness and all interleavings preserving scope, consumption and result identity. Conditional witness production additionally requires leaves forthcoming, fair enabled joins, finite product/collector termination and no resource exhaustion; a constructor that silently never emits is not a satisfactory progress realizer.

**The central Curry–Howard burden:** a proof of a proposition about an already defined algorithm, a derivation of a local spatial judgment, a process realizing that judgment, and a module implementing the entire source transition system are not interchangeable. A global proof of prefix safety does not automatically generate a runnable state machine that creates waves, signs blocks and relays messages. Make the extraction theorem have precise premises and conclusion: the constructive, proof-indexed transition/rule schemas (including input and primitive contracts, ghost erasure and runtime permissions) elaborate to a typed process/IR; every emitted witness is sound, and all concrete transition branches refine the specified source; progress transfers only under separately matched conditions. If executable scheduling/algorithm decisions are supplied as additional design input, record them as part of the certified construction, not results obtained solely by proof search. This is how the formula/proof/term “checksum” becomes substantive. A black-box primitive implementing Final, sorting correctness or agreement would make the advertised extraction vacuous. Certification covers the actual executable, not just a witness-producing process.

Dev 2's proposed Persist and EmitEffect IR instructions must denote **typed host requests**, not ambient IO/authoritative effects. ReadContext is a bounded immutable verified view. Sign/send/commit/replay require host ownership and the exact effect gate. No ghost correct-party witness or unstated imported consensus predicate may be used as runtime input. A concrete module can be supplied with host-verified authenticity and closure data; protocol-specific closure/order semantics still need validation and proof, not host oracle substitution.

## 6. Branching, observer/refinement and admission

### A13 — Branch completeness vs trace coverage (R01-07/10; T01.S10/S12, CM-B01/R02; REQ-K08/K09/M03, OBL-K02/M02)

**Severity: high; affirmative on induction principle; reject any restriction to only observable steps.** Dev 1 §5; Dev 3 §4 final observer paragraph; Dev 2 §5.

Dev 1's initial-state and all-steps inductive invariant is the proper shape. For an explicitly complete finite transition graph, a post-fixed-point reachable-state closure certificate establishes Boolean safety (or use νX.(Inv ∧ all-label boxes X)), with independently recognized successors. For arbitrary source runs use inductive transition schemas or a proved appropriate abstraction, not a finite log. Negative successor-omission fixture must derive admissible transitions independently of the witness producer. A branch certificate and acyclic logical derivation DAG are different objects.

Dev 3's formulation centered on a concrete step producing an authoritative observable is too weak if read literally. A hidden transition may corrupt closure, author-history, a watermark, or a result capability before a later visible step. Require **every** applicable concrete transition, including faults, parse refusal, validation pending, schedule choices, cap exhaustion, timer, crash, replay, and private/internal steps, to preserve relation and effect permissions. An allowed stutter needs both related-state preservation and no unauthorized observable or effect. Initial correspondence and bad-state *reflection* (concrete bad implies abstract bad) matter, as does exact history/label projection. Forward simulation may map to finite abstract paths, provided observable intermediates and transactional boundaries correspond. This suffices for the named safety properties; no claim of arbitrary modal logic equivalence. Make normative O_ev/O_safe distinct and map Osrc appropriately; O_host only on an approved source extension and actual host baseline.

### A14 — Stronger formula transport across GSLTs (T01.S13, CM-R03; REQ-K09, OBL-K02/L01)

**Severity: high; affirmative to Boolean strict special case; conditional/reject broad transport without the frame/context hypotheses.** Dev 1 §5.2/A16, Dev 2 §5, GZ Fig. 5–6.

Both successor directions and atomic observation equality transfer Boolean Hennessy–Milner formulas in the stated strict case by induction. A map with equality of translated successor sets is one way to obtain this. If a concrete step collapses several abstract steps or administrative actions are hidden, identify exactly the weak/modal vocabulary preserved; an ordinary weak trace match is not strong or branching bisimulation. Divergence/fairness requirements are additional for liveness. If the declared projection hides a charged guard or changes refusal/recorded COMM semantics it is not O_host-equivalent.

An ordinary LTS bisimulation on state/transition labels **does not alone** transport GZ's spatial modalities. On otherwise identical transition systems with points 1,2,3 and A true only at point 1, use one semitopology with actionable opens {1},I and another with only I. Co A has t in the first and f in the second. Same transition graph and pointwise atom data do not preserve this formula. Require the context relation to match the member ranges and nonempty open-quantifier ranges in both directions with related indices and valuations (or a proved formula-specific alternative). Include stage, subject/closure and substitutions. An induction using min/max and these matched ranges then transfers the selected three-valued finite fragment and threshold truth. A broader GSLT/OSLF theorem requires the actual sort/context and morphism action, logical adequacy, relevant labels/weights and pullback conditions; do not infer it from forward simulation or from a finite DDL presentation. For this tranche freeze exactly which relation/property each boundary claims; proofs later T08/T15. This is essential if the research story concerns branching-time witnesses rather than linear observations.

### A15 — Real host and static/dynamic certification (R01-09/11/12/13; T01.S15, CM-H01/A01; REQ-S01/S02/P01–P04/N01–N04, OBL-A01/P01/N01/N02)

**Severity: critical for admission; conditional abstract contract; real deployment blocked, not offline research freeze once interface is stated.** Dev 3 §4/§5/§8, Dev 2 §3/§5, Dev 1 §6; manager handoff.

Require an independently chosen, versioned set of mandatory theorem statements and accepted primitive/trust assumptions. Bind the verified proofs, profile, actual compiler/lowering and source-to-code relation, native executable bytes, toolchain/lock/configuration, genesis, enabled host features, and authenticated admission verdict. Reproducible build alone is not compiler correctness; a signature by an admitting service alone is not proof; a proof about other code/profile is irrelevant. Explicitly enumerate trusted/unverified components and assumptions and separate formal theorems, observed bounded checks, and reviewed external contracts. Deny authoritative capability on mismatch, unclosed required proofs, unsupported version, ambiguity, unvalidated dynamic event support or stale verdict. Dynamic per-event evidence verification and host capability validation remain mandatory after immutable package admission.

No live signing/I/O/storage/closure manipulation/state commit/replay by the module. Host remains responsible for verified ingress, permitted effects, closure/state commit and runtime replay. Avoid circular consensus trust: host generic ingress/authenticity and authorized effect gate do not replace the certified protocol's own decision/order theorem. Neither correct branch timing nor a local proof pack licenses changing existing CA charges/replay/refusals/language. First drop has no agreed second-drop guard repertoire or sequential earlier-receive where behavior; no typed-channel escape or unverified bridge. Keep DDL examples abstract/offline. Dev 4's T02-A receipt has its own engineering review; P0-B requires the new exact base. Preserve feature-off compatibility and existing protocols, fresh genesis only. No changes to toolchain or dependency pins. Release policy cannot downgrade required progress silently.

## 7. Registry disposition and dependency repair

Use the following as a proposed crosswalk, not canonical aliases or closure evidence. Reasons and required action are in the findings above. “Affirmative” for an elementary lemma does not close its later proof obligation.

| Statement(s) | Recommendation | Exact dependency/repair (owner) |
|---|---|---|
| T01.S01 | Affirmative | ST frame axioms/domain enumeration independent of intersection/availability; Dev 1. |
| T01.S02 | Affirmative, conditional operational extension | A08–09; actual GZ vs support ledger, exact reindex rule, Dev 1/2. |
| T01.S03 | Conditional | A09–11; define independently sound primitives, typed context/substitution and proof semantics, Dev 1/2. |
| T01.S04 | Conditional | A11; constructive atomic inhabitants and resource-qualified checker completeness, Dev 1/2. |
| CM-S01 | Conditional | A01/A07; establish inductive closure and honest-chain, do not assume invariant conclusion; Dev 3/4. |
| CM-S02 / T01.S05 | Affirmative | A02 arithmetic, availability named separately; Dev 3/1. |
| T01.S06 | Affirmative as relative Ap lemma | A01/03/10; distinct from overall CM-S01; Dev 1/3. |
| CM-S03 / T01.S07 | Affirmative | A02 under CM-S01/S02 and immutable witnesses; Dev 3. |
| CM-S04 / part T01.S08 | Affirmative | A03 immediately next wave and later; Dev 3. |
| CM-S05 / part T01.S08 | Affirmative on well-formed G | A04; define E, T and deterministic xsort; Dev 3. |
| CM-S06 | Conditional | Pure τ prefix affirmed; emitted prefix and cursor theorem separately from τ; Dev 3/4. |
| CM-S07 | Conditional | A04 clarified exact segment/order/validity; restrict to block occurrences; Dev 3. |
| CM-S08 / T01.S09 | Conditional | A01–04 all-step preservation, source safety only; remove unspecified application validity; Dev 3. |
| CM-P01 | Conditional | A05/06 explicit mutual dissemination, unbounded required creation/observation and closed delivery; Dev 3. |
| CM-P02 | Reject as inference from weak timing/fairness, conditional repaired statement | A05 exact transition and quantified synchrony/scheduler; prove good-wave recurrence T11 or adjudicated narrowed interim theorem; Dev 3. |
| CM-P03 | Conditional | A06 finite witness and fair suffix; split honest occurrence validity and eventual agreement for already delivered occurrences; Dev 3. |
| CM-P04 / part T01.S14 | Conditional | A07 split invariant and conditional recovery liveness; source vs host; Dev 3/4. |
| CM-B01 / T01.S10 | Affirmative template, conditional instance | A13 all admissible branches and true initialization, Dev 3/1. |
| CM-R01 / T01.S11 | Conditional | A10–12 separate typed witness derivation, constructive transition-protocol code and availability; Dev 1/2/3. |
| CM-R02 / T01.S12 | Conditional | A12–13 every concrete step, source/IR/native observer relation and permissions; Dev 1/2/3/4. |
| CM-R03 / T01.S13 | Conditional | A14 restrict Boolean result; frame/range hypotheses for spatial fragment, separate general OSLF and progress; Dev 1/2. |
| CM-H01 / T01.S12/S15 | Conditional | A07/A15 actual host refinement, no node authority; Dev 4. |
| CM-A01 / T01.S15 | Conditional | A15 admission across actual artifacts and policy, not signature alone; Dev 4/Manager/independent reviewer. |

Additional statements: explicitly isolate a certified declaration of immutable source model/context and projection from runtime evidence availability; enumerate local proof-to-realizer soundness and conditional termination separately; add the eventual-delivery agreement lemma A06 and recovery safety vs progress split. T01.S14 includes CM-P01–P04 but is not a canonical single statement or a proven equivalence. T01.S01–S04 need separate registry rows. Link all to exact hypotheses and dependency graph, no theorem ID assumed to equal a REQ or canonical hash. Verify no circularity (e.g. S01 depends only on transition/initial/auth contracts, not S08; P02 only on round/dissemination lemmas not P03; host evidence from verified ingress not assumed finality). The overall scientific target is source BAB safety AND liveness, plus source-to-realizer correctness, not only a bag of witness constructors.

### Extension boundary (not T01 or T25 closure)

- **CM-C01:** Conditional. The two-world separation condition is correct for the stated known/common erasure set E and independently possible Byzantine F1,F2, fixed code/observation projection and error model. For a differing coordinate outside E∪F1∪F2 both worlds expose incompatible correct symbols. In the converse, if every differing surviving coordinate is covered, construct a common observation with each faulty world selecting the other's required symbol on singly-faulty coordinates (or arbitrary common on doubly-faulty coordinates). This assumes affected coordinates can be adversarially changed as stipulated; authenticated restrictions may shrink the observation sets. If different erasure patterns are not themselves observed, quantify the respective E1/E2 and observation equivalence appropriately; do not assert the same iff with no common-mask hypothesis. No inference from consensus safety alone.
- **CM-C02:** Conditional. A quorum of 5 among 7 with ≤2 faulty guarantees ≥3 never-faulty holders under the cumulative fault model, but not actual retrievable valid shards without verified binding, distinct coordinates, retention and availability. Full payload/codec correctness independent of header agreement. T16/T17, no bandwidth claim.
- **CM-CH01:** Conditional, no host permission. Prove an actual typed context- and occurrence-preserving refinement, atomically consume matching linear tokens, separate equal payloads, certificate and effects. No inference from decoding uniqueness alone. T19.
- **CM-G01:** Conditional, advisory only. Exact grade/slot/reset semantics and a probability theorem under specified conditional sampling/adversary behavior are independent of exact Cordial; grade is not a finality probability and cannot license effect. T20; not a reviewed Avalanche proof.

## 8. Decision register and next review gate

| Decision | Reviewer position (not authority) |
|---|---|
| D01 | Affirmative architecture: pinned Rocq kernel, explicit assumptions/trust, independent checker/evaluator and theorem review; no unchecked admits. Keep proof object validity separate from primary paper fidelity and code correctness. |
| D02 | Affirmative: host-owned effect boundary with checked requests, actual artifact/static admission and independently checked dynamic evidence; T02/P0-B actual API proof pending. |
| D03 | Conditional: choose E0 research-only profile and finite threshold fragment; adjudicate root, exact input/creation/election/order/timer semantics, indexed nested constructs, fault model and explicit progress hypotheses. No need to prove all later claims to freeze their statements. |
| D04 | Affirmative: exact-first, no authoritative shadow mode and no liveness waiver at admission; optimization cannot alter listed consensus semantics. |
| D05 | Affirmative: quantitative costs later measured under separately specified budget/receipt/availability models. No coded optimization on exact gate. |
| D06 | Affirmative: graded advisory only, separate theorem/policy. |
| D07 | Amend per R01-13: P0-B blocks real host boundary cut and integration, not separately approved offline proof/artifact work following accepted T01, approved exact cc-* root/base SHA and named dispatch. No branch operation or code in this review. |

**Required resubmission (Dev 3 accountable; Dev 1 and Dev 2 contributors):**

1. R01-01/02/08 — exact E0 source variant sheet: paper locations vs explicit normalizations/refinements/extensions; root, validity, previous-depth/repelling and tip selection, agreed canonical election/order, full transition cases including create, phase r, timeout start/wakeup, catch-up/skip/retry and crash, fixed/cumulative faults. Provide precise progress statement and hypotheses; separate unresolved *proof* from unresolved operational definition. If needed ask Meredith to approve a narrowed interim progress theorem; don't claim certified BAB.
2. R01-03/04/05/06/12 — agreed finite rule/refusal and typed constructor tables, pointwise valuation, threshold/ledger firewall and checked nested closure-index algebra; distinguish primitive/data contracts from constructive rule premises; universal vs existential collectors, independent member evidence IDs, finite completeness vs capped verification. Dev 1/2 recheck actual pin, record gaps honestly. T03 schema/budgets remain a separately authorized design/implementation task.
3. R01-07/09/10 — exact observer family, all-step safety and permission contract, strict Boolean vs spatial vs general GSLT transport, source block vs application effect projection, recovery split; incorporate A01–A15 registry revisions and discriminating negative controls. Each theorem has statement, formal parameters, hypotheses, dependencies, and proof/engineering owner. No proof closure by signatures or transcript.
4. R01-11/13 — separate first-drop capabilities/actual host engineering evidence and P0-B from T01 mathematical profile; do not wait for client/second-drop before offline scientific revisions. Accept source pins as already supplied; report actual access failure rather than request repeats. Ask Meredith only for unresolved material source choices and the independently approved cc-* workspace root/repository and exact initial SHA necessary before T03.
5. Manager obtains independent opinion on claims I helped originate and routes v0.2 to review; adjudicate source decisions. After satisfactory v0.2 and workspace receipt, Manager may issue a specific offline T03 brief. No automatic release of T04/T09/T11/T25, no actual host integration until separately approved.

**Practical recommendation:** keep Dev 3's mathematical revision moving now, with Dev 1/2 addressing exact finite semantics/indexed constructor coverage and Dev 4 proceeding only under its existing T02-A/P0-B constraints. Do not unnecessarily serialize this behind the real-node handoff. Conversely do not let parallel work settle mutually inconsistent logic, oracle boundaries or timing semantics in code.

## 9. Session report (Meredith's reporting order)

**TRANCHE:** C01 / T01 independent scientific review, M-C01-ASTRA-T01-R01.

**STATUS:** Review complete on immutable R01 packet; recommend revise/resubmit T01 v0.2; no authorizations, all proof and implementation obligations remain open. Independent reviewer limitation in §1.

**BRANCH:** None; no commit; review artifact only. No repository changes.

**EXIT TEST:** Verified six packet payloads against SHA-256 manifest; independently checked relevant CM v6 and GZ v2 source clauses; conditional mathematical arguments and candidate negative controls above. Review deliverable complete; T01 owner exit not satisfied. No independent executable fixture or proof-kernel receipt.

**DECISIONS LOGGED:** A01–A15 review findings and D01–D07 recommendations in this document only. No new material source choices enacted.

**ESCALATIONS:** T01 exact round/bootstrap/advance/timeout/skip and good-wave hypothesis; nested causal index/valuation bridge; source/application and all-step observer contracts; source choices to Meredith; independent origin-claim reviewer; standalone workspace approval before code. Host/client/P0-B separately blocked.

**SURPRISES:** CM v6 ES not a sufficient fully defined timed transition spec for an implementation certificate as written; source/progress gap explicitly distinct from safety. Source order via ancestry relation must survive exclusion of intermediate blocks. Spatial formula preservation needs more than LTS successor equivalence.

**Ran:** Archive listing/extraction and raw SHA-256 manifest checks; read-only text inspection; versioned primary-source retrieval. No timing measurements. Arithmetic and proof arguments in this review are hand-checked mathematical reasoning, not program executions. Fixture transcript from prior agents was read, not independently reproduced (bounded checks only).

**Not run:** No git fetch/checkout, toolchain/build/node/test/CI, proof checker/Rocq, model checking, independent fixture harness, compilation or client integration. No code, branch, push, merge, downstream dispatch or timing. No claim of observed real-node behavior.

**Only read:** Packet dispatch, Dev 1/2/3 relevant sections, manager register and fixture transcript; versioned CM, GZ and ST clauses identified above. Did not reread the pinned publications repo, complete actual DDL/CA source, or the Dev 4 engineering receipt in this scientific review. Source SHA and reported fixture executions remain attributed to their original agents.

**NEXT:** Meredith forwards this document to Manager Agent. Manager coordinates T01 v0.2, explicit source decisions and independent review of the originating scientific claims. No T03 without accepted profile and approved exact standalone workspace; no Casper cut without P0-B.
