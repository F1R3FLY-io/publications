# For: Manager Agent — Re: Generic dynamic consensus and adaptive resilience (R01)

**From:** Astra — scientific reviewer and originating collaborator  
**Date:** 27 December 2026, 09:04 PST  
**Disposition:** Accept research direction; revise the interface before claiming the lifting theorem. No implementation or gate change.  
**Basis:** Manager R01, AX-DC01 Part II §§14–21, existing fixed-C programme; comparative reading of Algorand (2017) and Kuznetsov–Tonkikh (2020).

## 1. Main scientific result and recommendation

The factorization into a fixed certified core, lifecycle transformer and resilience policy is sound as a research direction. In particular, it makes adaptive resilience a hypothesis to be established by the construction, rather than an engineering precaution appended after proving a static protocol. But a fence that prevents *future* signatures is not, by itself, a historical fence. We need to prove that the signatures already released, combined with subsequently compromised nonretired authority, cannot construct an incompatible historical certificate. The distinction is central to the generic theorem: DC's own-vote advance discipline is not a dispensable detail of its implementation.

I propose a strengthened interface, **CloseableCore**, whose objects are fixed-configuration consensus cores with independently checkable histories, terminal cuts and enforceable authority retirement. A core satisfying ordinary agreement need not inhabit this interface. A proposed adapter must supply the missing proofs; it may not assert their existence by typing the adapter.

The candidate result is a **relative lifting theorem**, with a deterministic safety component, separately quantified progress hypotheses, and an optional probabilistic/computational selection theorem. This is a mathematical proposal, not a completed mechanically checked proof. AX-DC01 is the first substantial worked instance, conditional on its premises; it is not yet an independently admitted protocol. Retain C and its current application exit unchanged. There is no dependency from R06 to this proposal.

## 2. Typed interface and semantic obligations

Avoid overloading D in the ground L/D/K development: write D_life for the lifecycle transformation and S_policy for the configuration policy, distinct from C's internal selection/service machinery. Let c be a canonical descriptor containing domain, epoch, predecessor commitment, roster and role keys, immutable n/b/q and other permitted parameters, core/rule/version digests, and anchored initialization. All identifiers below are canonical structured commitments with domain separation, not concatenations of ambiguous fields.

For each admissible c, P(c) has an operational transition system, including its adversary and host interfaces. The fixed-c theorem must range over the actual profile, not just over a parameter n. Abstract its committed logical entries as

    h = (i, prior, kind, payload, stateRoot, effectRoot);
    kind ∈ {Data, Close}.

The position i is a logical journal position; epoch-local target indices and application output positions may differ. A Close adds a journal entry but need not add an application output. Define a logical entry identity independent of the particular sufficient subset of signatures certifying it. Two certificates for the same entry are not a fork. Raw encoding, signer identity and scope still must be checked.

Required interface:

| Operation | Input and output | Required semantic obligation |
|---|---|---|
| VerifyEntry | exact c, prefix, candidate, evidence → checked entry or refusal | Certificate validity binds to the exact prior, index, transition and effects. Accepted entries have a legal fixed-core history; no bypass through observer normalization. |
| DecideClose | authorized plan at an exact prefix → terminal entry | Close is in, or is proven to refine, the same decision order as Data. It selects a unique successor description and fixed cut. No external seal can override an independently live core. |
| Export | checked terminal entry and immutable state → X | Canonical state and logical history commitments, issued/consumed request identities, effect index and unresolved obligations. Noncanonical or incomplete checkpoint is refused. |
| Fence | exact c and terminal entry → protected retirement evidence | No old live authority after closure; no reconstruction of a conflicting historical prefix under declared mobile/adaptive and key-custody assumptions. Includes crash/rollback and durable outbox behavior. |
| Init | successor descriptor, certificate and X → prospective state | Checked state/effect continuity, exact root and authority scope; no agreement or ordinary effects yet. |
| Activate | old closure and actual installed-ready evidence → active authority | Unique successor and start condition; each actor verifies evidence and its own local installation. |
| VerifyClient | trusted anchor, presented history/provenance/evidence → scoped result | Verifies the historical chain and distinguishes membership, possession and bounded live evidence. No inference of latest state from a clock or endpoint. |

For actual effectful execution, extend X with a durable effect journal and a global logical request/issue namespace. A successor may release a pending old obligation only via an explicit authorized handoff with stable effect identity, deduplication and fencing. Pure certificate equality alone cannot guarantee exactly-once arbitrary external I/O. That requires an appropriate transactional or idempotent recipient contract; otherwise report the weaker guaranteed semantics.

**Axioms/proof obligations, not built-in predicates:**

- **A0 Anchor:** trusted genesis, canonical encoding and cryptographic binding; one accepted domain and initial profile. Admission evidence establishes the actual core/profile theorem, not merely the existence of a protocol hash.
- **A1 Core refinement:** each active epoch projects to a permitted run of P(c) from verified initialization. Core agreement, validity, state and effect preservation hold under the declared safety premises. If P uses timing for safety, retain those timing premises.
- **A2 Cut uniqueness:** a Close is a terminal decision in the same order; it fixes a single successor and immutable X. Competing plans and ordinary entries cannot occupy its slot. Ordinary accepted continuations cannot follow the cut.
- **A3 HistoricalFence:** for any actual certified terminal prefix π of c, every certificate or chain for c obtainable later by an admissible adversary and acceptable to the anchored verifier is compatible with π and contains no authorized continuation past its cut. This is about actual signing history, future attainable credentials and accepted evidence, not merely checking the terminal signatures. The allowed release of already authorized messages is scoped and preserves this property.
- **A4 Transition fidelity:** only exact, verified X can initialize the chosen successor; no activation before required retirement/closure evidence and actual ready installation. Keys, role capabilities and effects are scoped; activation cannot manufacture old authority.
- **A5 Host correspondence:** every authoritative commit, retirement and effect transition realizes the witness semantics, with durable atomicity and replay guarantees appropriate to its scope. Unverified messages and failed checks cannot confer authority.
- **A6 Adversary contract:** explicitly enumerate the effective signing identities, fault and service windows, protected key/custody behavior, and cryptographic assumptions supporting A0–A5. A finite eligibility proof does not establish these environmental propositions.

A3 deserves a noncircular proof internal to each core/adapter. Do not discharge it by assuming that an already-retired core remains safe under the same static fault bound forever. Section 4 gives a sufficient quorum discipline and a counterexample to a weaker one.

## 3. Candidate lifting theorem

Define a certified finite history inductively from the anchor. Within a descriptor it appends checked Data entries, or a unique terminal Close; after the Close it may extend only via the exact successor admission/initialization/activation boundary. Actual trace projection forgets preparatory messages but retains authoritative decisions, transition evidence and issued effects. Client acceptance runs the same scoped verifier. Safety means prefix comparability of accepted logical histories and preservation of the effect and state invariant; it does not promise that all clients see the same length.

**T-Dyn-Safety (candidate).** For a family of fixed profiles P(c), assume A0–A6, including the separately proved active and historical safety properties for every admitted descriptor in the actual trace. Under the cryptographic idealization in A0, all finite accepted histories of D_life,S_policy(P) are prefix-comparable; each legal next epoch derives from its predecessor's unique terminal decision, and no unauthorized old activity extends an accepted history or issues effects.

**Proof sketch.** Compare two finite accepted histories from the same anchor and consider their first divergent logical position. If both are entries in the same active epoch, A1 and A2 prohibit incompatible certified entries. If the certificates are seen at different times, including after retirement, active safety up to the cut and A3 prohibit a historical divergence. These cases also exclude a Data/Close fork. If both leave an epoch, the identical Close fixes one successor descriptor, root, prior chain and logical effect base; A4 requires checked initialization and exact activation, so different valid signer subsets cannot define different successors. If a purported continuation remains in the old epoch, A2/A3 reject it. Iterating establishes comparability of finite histories, without induction over an infinite roster history. A5 gives the actual-transition invariant by induction on authoritative host events: effects derive from an authorized state transition with stable sequence/identity, no preparation adds active authority, and retirement removes authority. Pending release is only a transition already covered by the effect journal. The theorem requires historical verifiers to enforce the same cut/chain rules, not just verify isolated signatures.

No old/new membership overlap is used. Safety can therefore support a disjoint membership transition, provided transfer, authority and custody assumptions really hold. Overlap does not imply these assumptions.

**T-Dyn-Progress (conditional candidate).** For any persistent admissible request (or authorized stable handoff target), under the fixed-core progress premises, actual fitting admission and service, sufficient protected signing and checkpoint custody, actual completion of all mandatory handoff phases, fair retransmission/client service, and a policy that does not indefinitely preempt the target, the trace eventually contains its certified outcome or an explicitly authorized terminal disposition. To establish this, chain the fixed-core progress result for the decision/close, a transport/custody lemma for obtaining exact X, an installation/READY acquisition lemma and a start/continuation lemma. All must quantify over actual enabled and scheduled operations, not an assumed oracle returning a quorum. Where progress relies on a protected time window, require enough time and resources for every specified phase, including retries. An unbounded recurrence claim additionally needs a replenishing sustainable service invariant and target fairness across epochs; per-epoch success does not alone give per-request completion.

Safe pending is a valid safety state, not a progress theorem. In particular, ordinary eventual synchrony does not establish these enhanced resource and churn premises. Nothing here discharges M05/T11.

**Relative probabilistic corollary.** If S_policy establishes the necessary environmental bounds over a finite horizon with conditional failure probabilities bounded by ε_e, and the concrete host and cryptography refine the ideal model except with probability at most ε_crypto, then the probability of safety failure is at most ε_crypto + Σ_e ε_e, for the failures counted by those bounds. A comparable progress probability requires bounds on the *service* failures in addition to safety conditions. This is a union bound over first failures, not a proof of deterministic honesty or eventual synchrony. If any premise is exceeded, the theorem ceases to guarantee the corresponding result; some traces may still be correct.

The Manager's relative implication is thus usable as a theorem schema, provided BoundaryCorrect includes A2–A5, and Realizes is a theorem about particular environmental conditions rather than a circular claim that S guarantees a successful consensus outcome. Same-P reconfiguration only. A change from P to Q needs a separately certified state/effect/security refinement, not simply a new digest.

## 4. Why a generic core needs more than agreement and a future fence

**Countermodel A (no terminal semantics).** A fixed core agrees on x and then, legally, on y. An unrelated lifecycle process declares a seal after x, installs x in a successor, which decides z at the next logical index. The old and new cores each obey their local agreement theorem, but the paired histories diverge at y/z. A seal that does not participate in the old core's decision/effect order cannot establish CloseableCore.

**Countermodel B (historical reconstruction despite protected retirement).** Use n=4, b=1, q=3, with A Byzantine and B,C,D honest in the active epoch. Use a fixed core with one vote per slot and certificate-based catch-up.

1. At slot 0, x has valid certificate {A,B,C}. D had already voted for incompatible y, but no second certificate exists under the active fault bound.
2. D catches up to the certified x without having voted for x. This is compatible with the usual static safety argument: any two contemporaneously certified values would need a non-Byzantine double voter.
3. A subsequent seal over the x history is certified by {A,C,D}. C and D both irreversibly retire their old authority and preserve their outboxes; no fresh old votes from either are possible.
4. B was not in the protected retire quorum. In a later epoch its old key is compromised. The adversary combines A's signature for y, B's newly forged-in-old-scope signature for y, and D's authentic historical vote for y. The resulting {A,B,D} certificate is incompatible with the actual historical x; no fresh C or D signature was needed.

The active core was safe during its declared static fault window; the future-signing fence on C,D worked. The historical verifier accepting old certificates alone nevertheless admits conflicting prefixes. This is a counterexample to the weaker lifting theorem, not an attack on AX-DC01. Requiring the complete certified chain and appropriate cut comparison may rule out some client acceptance paths, but a client that does not already know the authentic close still needs a historical trust argument. A recent trusted checkpoint is a different client theorem.

**Sufficient historical intersection discipline (quorum instance).** Let R be a set of at least q−b protected honest seal signers that remain unable to create new old-scope signatures (including through rollback/recovery), and whose actual released old signatures cannot support an incompatible certified entry at each prior logical position. Every q-signer certificate intersects R, because 2q>n+b. If every certifying path for an old entry needs such a quorum, then any incompatible historical certificate requires at least one impossible signature. Also require that protected actors never authorize a post-cut entry even before retirement; apply the same proof to each authority role or mixed proof path. Protected signing state and data must survive faults per the selected model. This is a genuine historical-fence proof under those premises, not a finite check that some signer is honest.

AX-DC01 §17–18 provides a strong candidate realization: advancement follows one's own matching committed vote, not mere catch-up; old slot Data and Seal share the same lock; irreversible old-key retirement and retained seal-vote outbox occur before release. The protected seal signers have personally voted for each earlier adopted entry. Lemma 14's historical argument relies on precisely this obligation plus custody. A generic adapter may instead establish per-slot forward-secure, protected quorum authority, or a suitable historical checkpoint theorem, but must prove the corresponding verifier and signature properties. Never silently weaken the own-vote discipline as a catch-up optimization.

This is the most important feedback from dynamic consensus to the proof system: closure is not a proposition about the terminal snapshot alone; it is a temporal/branching invariant over the reachable signing histories and subsequent adversarial capabilities. Its witness must expose the construction of that invariant.

## 5. Operational boundary: prepare, retire, activate

A proposed deterministic lifecycle state machine is

    Active(c) → Preparing(c,plan) → ClosingPending(c,plan)
              → Sealed(c,z,X) → Installing(c',z,X) → Active(c').

These labels summarize distributed local states, not a centralized global clock. Individual prospective actors can prepare independently, and individual old actors can begin irrevocable retirement before a seal quorum is assembled. Define a local durable transition that writes lock, retired state and exact signed seal outbox before offering that signature to transport. Recovery can retransmit the same signature; it cannot choose another final plan or produce ordinary old votes. Before irreversible retirement begins, candidate preparations may change only through old-core-authorized plan decisions and scope checks; no timeout deletes an old decision.

Warm prospective actors without ordinary voting authority. Preflight readiness ACKs may refer to a predecessor and snapshot/reserve, but are not final READY signatures. The old core fixes exact final X and successor. Prospective actors verify closure, transfer and X; they then sign scoped READY with actual installation, and verify the resulting ACT and local installation before ordinary activity. The certified Close may be fused with retirement voting as in DC, or a core may first decide a terminal entry and then certify fencing; the latter design requires a separately proved rule barring new old entries/effects even during the fence gap.

**Failure windows.**

- A partial retirement followed by loss of communication can leave an old epoch unable either to finish sealing or to resume ordinary consensus. ClosingPending must be a legitimate safety state. Protected outbox delivery and enough continuing old signers are explicit progress obligations.
- Suppose the four-member successor is {B,C,D,E}, q=3; E is Byzantine and D additionally unavailable. Even if the initial preflight found sufficient candidates, only B,C remain usable. A valid old seal can permanently strand the new epoch until service returns. Neither a timeout nor earlier readiness authorizes resurrection of the old epoch.
- Reordered or duplicated READY traffic must bind exact c', z, root, role and phase. A stale checkpoint cannot produce a valid install witness. A prospective ACK must not become a vote through retyping/normalization.
- Any fallback after the cut must itself be part of a unique certified recovery mechanism with anchored state, fault and effect continuity. Reserve names in a plan are not by themselves an activation theorem. For the first design, stop safely rather than implementing speculative fallback.

State transfer includes persistent authenticated checkpoint storage under a stated availability model. It could later exploit independently verified erasure coding; neither extracted logical redundancy nor a commitment alone makes bytes available. Retain, drain or explicitly migrate outstanding requests and authorized effects. Otherwise the prefix theorem need not establish their eventual delivery.

## 6. Proof rules and rho witnesses: proposed layer

Use a proof-and-term judgment of the form Γ; Δ ⊢ M : A, relative to explicit environmental assumptions Θ. Γ contains reusable finite evidence and checked descriptors, Δ contains private scoped linear authority/custody tokens. Each validator or host enclosure owns its local Δ; there is no global shared linear token or globally atomic join across the network. Let W(φ) denote independently checkable finite proof records, and Authority(c,role,phase) an operational capability whose construction and use are proved against the host. No finite W(Honest(i)) or W(WillDeliver) is assumed. Realizability is a relation on trace transitions under Θ, not just a syntactic equality of rho terms.

Candidate rule schemas (witness names below are typed macro interfaces, not claimed compilable DDL):

| Rule | Premises → conclusion | Term / realizing event | Failure |
|---|---|---|---|
| ADM | anchor, checked eligible descriptor/profile certificate and policy evidence → W(admissible c) | checkAdm; actual authentication, uniqueness, exact bounds checks | malformed/wrong scope/unsupported profile invalid |
| PREPARE | W(admissible c'), authorized old scope, resources → prospective local preparation token | prepare; allocate private prospective state, preflight ACK scoped to snapshot | nonfit/unavailable, pending |
| PLAN | active core at exact prefix, valid candidate plan, P decision evidence → W(authorized plan) | plan; old core commits/locks plan as specified | stale/competing invalid, insufficient pending |
| COMMIT | authorized active slot, verified evidence, matching local lock/transition → W(entry), next state | commit; actual guarded consume/produce and durable transition | invalid, stale, pending/nonfit |
| SEAL | exact authorized terminal plan and old same-slot lock, protected retirement vote quorum → W(close) | seal; irreversibly retire individual signer before signed outbox release, verify quorum | insufficient pending, wrong scope invalid; never unlock retired token |
| FENCE | W(close), proved retirement/custody semantics → W(fenced boundary) relative to Θ | fence; verify finite evidence of retirement construction, enforce gate and recovery | missing evidence pending; false cryptographic/host premise outside guarantee |
| EXPORT | checked close, frozen state and complete effect/request index → W(checkpoint X, root) | export; durable canonical data commitment and custody record | unavailable/nonfit, invalid root |
| INSTALL | W(close), W(checkpoint), exact c', local prospective token → installed token | install; fetch actual bytes, validate, initialize | unavailable pending, malformed/stale invalid |
| READY | installed token, genuine prospective role key, exact scope → W(ready_i(c',z,root)) | ready; authenticated actual installation and scoped outbox | invalid/pending/nonfit |
| ACT | valid old boundary and distinct q' valid READY records → W(act c') | act; independently check quorum and scope | insufficient pending, invalid duplicate/wrong-root |
| ACTIVATE | W(act c'), own installed token, verified local start → active token for c' | activate; consume installed authority, enable ordinary gate | pending, duplicate/stale invalid |
| ISSUE | active authorized entry, effect index and issue token → durable authorized effect record | issue; atomically record/dedup then effect-gate delivery or explicit recovery | nonfit, already issued, invalid scope |
| MEM | trusted anchor and checked chain containing descriptor → W(member at epoch, role) | mem; verify historical chain | unknown/invalid, not an active power |
| POP | W(member), session-bound nonce, valid role proof → W(possession at nonce) | pop; actual challenge and authentication | stale/invalid/unavailable |
| LIVE | W(active chain), q distinct nonce-scoped actual live-state proofs within declared validation interval → W(live evidence as of interval) | live; actual scoped attestations, client check | stale/insufficient → unknown, never latest oracle |

A rule distinguishing invalid evidence from pending acquisition must be part of the semantics. Insufficient evidence is not evidence of negation; nonfit is a resource outcome and does not discharge proof obligations. Local order: check before consuming a valid work token, or use a protected retry transition preserving its exact permitted state. For an irreversible transition require atomic custody; there is no retry that recreates pre-retirement authority. Finite proof values may be duplicated, authority cannot.

Schematic local rho implementations (notation is abstract, not asserting support for these primitives in the current CA drop):

    for (st <- privateState; req <- inbox)
      where CheckScopeAndFit(st, req) {
        ProtectedStep(st, req, privateState, durableOutbox)
      }

    for (installed <- privateInstalled; act <- activationEvidence)
      where VerifyAct(act, installed.descriptor, installed.seal, installed.root) {
        ProtectedActivate(installed, privateActive)
      }

These macros need small-step definitions covering the false guard, work preservation, duplicates, failed crypto, crash/replay and actual outbox conditions. Join consumption and where truth alone do not prove atomic durable custody or service. If a check is performed on a consumed value, reissuing it must be justified by a linear transition proof. For actual compiler work use immutable canonical DDL theories, separate runtime capabilities, a verified scope grammar and checkable proof certificates; no new parser, refusal, charge or replay behavior implied by this research.

At the coalition-logic level the extension is indexed by a descriptor and operational phase: a coalition able to witness a decision locally is not automatically a coalition able to witness a historical cut or successor availability. A generic typing rule can compose the three constructions only when their boundary witnesses match the same cut and effect state. In branching-time terms, require the authority safety invariant on *all* reachable branches under the declared adversary; progress is a conditional temporal judgment under service, not a formula inferred from the existence of a witness on one favorable branch. Preserve L/D/K and the existing C witness construction as the ground theory rather than pretending the existing proof system already supplies these rules.

## 7. Worked DC case and what remains C-specific

AX-DC01 §§14–21 gives a concrete cut schema: an exact anchored At(c,t,r,a,X) and prospective descriptor D'; z = Id(seal,c,t,r,a,Id(P)); c' = Id(config,domain,e+1,c,z,D'). The seal identifier does not depend on future certificate bytes, avoiding a cyclic commitment. Old Data and Seal share the old scoped slot lock, and COMMIT verifies the appropriate poll and q distinct old votes. The seal advances the journal, not application output. The successor begins at its own local target zero, prior=z, with inherited application state and issued set. ACT uses q' distinct prospective *installed* READY signatures at exact root and seal, plus local installation and verified start. MEM remains historical, POP nonce-scoped, LIVE interval-scoped. Do not send old graph-depth or AP supports across the cut.

DC0–DC6 map to the axioms: anchor; actual scoped authentication/protected retirement; the declared old and prospective fault windows; an independently finite policy; fitting G/S/I service and aligned non-Zeno phases; old custody and new actual installation/start; client service. In particular DC2's static F_e for an epoch needs to cover old handoff duties too. The varying F_e across epochs is not unrestricted mobile signing power. DC1's own-vote/custody assumptions support historical safety as in §4. Section 17.1 uses f+1 authenticated dissemination phases with timely chains, followed by a vote. That requires actual honest relay delivery, retention of valid timely alternatives and finite fitting work; adversarial valid alternative chains can make cost grow rapidly. Do not infer a polynomial cost guarantee or service from the existence of a finite chain.

**C-ground case:** n=4, b=1, q=3, additional honest outage d=0. Two quorums intersect in at least two; at least one is honest under DC2. Any seal's protected honest signers number at least two; every size-three old certificate intersects them. This supplies the combinatorial part of the historical argument; their actual own-vote advance and protected erasure supply its temporal part. The core's G/S/I, AP/frame syntax, correct folds, persistence/locks and actual service lemmas still have to furnish their original obligations. A different q, n or b is a new proof profile, not an implementation parameter validated by arithmetic. In particular f>1 needs the corresponding core proof; current results cannot be interpolated from the four-validator case. Pending local graph bodies require explicit drain or migration if their eventual inclusion is claimed, since a logical state checkpoint is not a complete graph transfer theorem.

No overlap of old/new identities was used for this safety argument; disjoint custody and transfer require actual separately available old and new service. The current bounded native C candidate remains intact; none of these generic interfaces is an instruction to modify it.

## 8. S_policy: adaptive resilience is a theorem obligation

For unweighted quorums, 2q>n+b guarantees an honest intersection; q≤n−b−d allows progress without relying on effective Byzantine identities or the additional unavailable honest identities. With integer q the feasible condition is n≥3b+2d+1. This is a calculation for this quorum family, not a universal consensus lower bound. The n=4,b=1,d=0,q=3 case has no extra honest service headroom; illustrative n=6,b=1,d=1,q=4 has at least two intersecting signers (one honest) and four otherwise available honest participants. Neither capacity statement establishes actual message delivery or C correctness at those parameters.

First define an auditable deterministic S with an independently admitted exact roster and explicit bounds. In the next step, consider a selection theorem with an anchored independently trusted eligible set, identity/common-control policy, fixed eligibility before challenge, and unbiased unpredictable randomness. Draw an exact n distinct identities under a specified distribution and have the existing authority certify the descriptor or check a deterministic selection from the anchored seed. A new committee must not circularly vote itself into existence. Separate candidate selection, readiness and active authority, and define the finite retry/termination and exposure model. Self-selection by VRF may yield a random-size set; a proof of eligibility is not roster agreement nor a proof of actual honesty, independence or readiness.

For N eligible identities, M fixed adversarial before a uniform n-subset draw, K the number adversarial selected,

    Pr[K=k] = binom(M,k) binom(N−M,n−k) / binom(N,n).

If after disclosure at most a additional effective identities can be compromised over the entire protected signing window, the event K+a>b is conservatively bounded by the upper tail above b−a (using zero for impossible binomial terms). This needs a separately justified bound a on *accumulated* authority, including credential copies and old signing keys; simultaneous machine control alone is irrelevant. The condition d on additional honest outages and actual service windows needs a separate argument, including shared network/control domains. Exposure covers preparation, old final work, transfer, activation, active rounds and unfinished custody duties. Window start/end, compromise/disruption latency, adversary replenishment, protected signer recovery and the old/new overlap of duties must all be defined. An adversary able instantly to suppress every revealed quorum defeats progress even with hidden preselection.

Condition on prior history with no earlier failure, fixed eligibility and the actual permitted randomness protocol. If Pr[first failure at e | good history through e−1]≤ε_e uniformly over such histories (equivalently bound the corresponding conditional event), union/first-failure analysis gives Pr[any failure through E]≤Σ ε_e. No independence assumption needed. Grinding, selective withholding and readiness-filtered resampling change the conditional distribution; specify and prove any retry bound (e.g. at most m eligible attempts each with valid conditional risk, union bound mε). A constant nonzero upper bound cannot certify indefinite security; with independent repeated failure risk bounded below by a positive constant, eventual failure probability tends to one. A justified summable sequence of risk budgets would support a different unbounded-horizon claim, not assumed here. No committee size or production risk target chosen.

The literature comparison supports this separation. Gilad et al., *Algorand* (SOSP 2017), uses private cryptographic sortition and participant replacement at protocol steps/messages to reduce the window for targeted corruption; its timing, selection and dissemination assumptions are material. A persistent C actor with graph and multiple rounds is not automatically protected in the same way; private choice is not continuing private service. Kuznetsov–Tonkikh, *Asynchronous Reconfiguration with Byzantine Failures* (DISC 2020), offers a particularly relevant modular comparison and forward-secure treatment of superseded configurations and slow clients. Their object/reconfiguration model is not identical to the proposed lifecycle and cannot simply be cited to discharge C's historical or host obligations.

## 9. Constructive compactness — narrow the conjecture

Use a topology of finite observation cylinders on admissible executions. Historical proof records, once valid, have persistent evidence meaning relative to their anchor; live authority is not monotone and should not be made so to obtain a convenient topology. Consider U_N = executions on which a decisive admissible witness has actually been acquired by event N. These sets are increasing unions of finite-observation cylinders, subject to the exact observable acquisition and scope semantics. Even if every admissible fair run eventually reaches such a witness, the cover {U_N} need not have a finite subcover. The elementary model has arbitrary finite waiting followed by one decision: a^k b… for every k≥0. Each execution has a finite witness, but no uniform N; the infinite wait limit a^ω is excluded by the liveness restriction. That restriction need not be closed or compact. A finite roster or finite laboratory allocation does not repair this issue.

The constructive result worth pursuing is **finite certified-history composition**: every executed finite succession of certified decisions/closures has a finite compositional witness, obtained by the checked rules above, and each next step's actual acquisition is conditional on its independently specified service. If each finite local eligible frame supports the C/K proof, expose the effective enumeration and check, then separately prove its operational acquisition under adequate service. A mathematical finite subcover neither computes a local admissible witness under adversarial visibility nor guarantees it will be delivered. Uniform bounds may follow from a genuinely uniform resource/timing bound or separately proved compactness plus suitable effectiveness; neither ordinary fairness nor indefinite membership variation supplies them. This leaves the constructive-coalition insight intact while rejecting a stronger unwarranted global compactness inference.

## 10. Disposition ledger and research exits

| Claim | Disposition |
|---|---|
| P / D_life / S_policy factorization | ACCEPT research architecture |
| Relative lifting from a strong state/effect/cut interface | ACCEPT as candidate theorem; revise to explicit A3 historical fence and host correspondence; independent review required |
| Arbitrary fixed agreement core automatically lifts | REJECT (countermodel A) |
| Future-signing retirement alone ensures historical safety | REJECT (countermodel B) |
| AX-DC01's own-vote plus protected-quorum historical argument | ACCEPT as a plausible sufficient construction under its exact assumptions; verify all role paths and key/custody semantics independently |
| Quorum inequalities and conditional hypergeometric bound | ACCEPT under stated model; do not generalize core proof or infer service |
| Private selection guarantees honesty or liveness | REJECT |
| Unconditional progress, arbitrary post-seal fallback, or infinite-horizon guarantee from constant risk | REJECT |
| Finite witness composition | ACCEPT as constructive target; reject universal finite subcover and existence-implies-acquisition |
| Proof and term rule schemas | REVISE into fully specified judgments and operational semantics before any runnable claims |
| Current C application, T03/P0-B/client/live release or admission gate | UNCHANGED; not authorized here |

Recommended next research packet for Manager/Meredith:

1. Freeze a **draft** CloseableCore interface and explicit historical-fence lemma, including the catch-up countermodel. Ask the independent reviewer to challenge the precise quantifiers and actual permitted signature paths. This proof obligation should be visible at both the formula and term-assignment levels.
2. Work the complete four-actor DC case by derivation against the pinned AX-DC01, separating assumptions, reusable evidence and local operational authority; exhibit adverse partial-retirement, stale install and postseal-service traces. Preserve the existing C proof system. No native implementation task.
3. Specify the deterministic policy and an existential transition/service acquisition lemma first. Then study an independently anchored exact-n randomized selector and disclosure/compromise/outage windows, with explicit finite-horizon risk and resource costs. Re-prove new C profiles rather than changing q in a certificate.
4. Only after these reviews consider the wider DDL/GSLT presentation and typed generalized channels, with independently checkable closure/history and authority refinements. Different P/Q migration, proactive refresh, weighted committees, and automatic recovery remain distinct research obligations.

**Originating-claim disclosure:** I helped originate the programme's proof-term and dynamic lifting proposals. This is substantive scientific analysis, not disinterested independent sign-off. I read the Manager brief and AX-DC01's relevant sections, and consulted the two external papers for comparison. I did not run a model checker, formally mechanize the new theorem, test a D/S runtime, certify DC, or alter any repository. All proof sketches and countermodels are paper-level; the separate reviewer should inspect them.

### Sources

- Manager, *Generic dynamic consensus and adaptive resilience*, R01, 27 Dec 2026.
- AX-DC01, *Dynamic C*, 27 Dec 2026, Part II §§14–21, notably §§17–18 and Lemmas 13–14: https://chatgpt.com/library?file_id=libfile_fde3_f-05ccb98597c88191b84b91d975f2b9ab_e88a6085bf788191a636149e5f1d09fc&account_id=personal
- Gilad, Hemo, Micali, Vlachos and Zeldovich, *Algorand: Scaling Byzantine Agreements for Cryptocurrencies*, SOSP 2017: https://pdos.csail.mit.edu/papers/algorand:sosp17.pdf
- Kuznetsov and Tonkikh, *Asynchronous Reconfiguration with Byzantine Failures*, DISC 2020: https://doi.org/10.4230/LIPIcs.DISC.2020.27
