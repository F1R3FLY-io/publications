# F1R3FLY — Constructive compactness as a protocol-calculation principle
## First mathematical proposal to Manager and Independent Reviewer

**From:** Astra, via Meredith  
**Decision:** M-C01-COMPACT-01 (26 December 2026, 10:24 PST)  
**Issued:** 26 December 2026, 10:31 PST  
**Scope:** T01/P0-A, private scientific discussion among Meredith, Manager, Astra and IR; no developer dispatch, implementation, profile adoption or theorem certification.

### Conclusion

I think Meredith's intervention identifies a useful decomposition of consensus. **Compactness is the principle that turns a potentially infinite interrogation of the possible histories into a finite, sufficient family of evidence tests. Agreement is the additional principle that makes their answers authoritative and compatible.** A distributed protocol realizes those tests as actual messages, observations and certificates. The network contract must make the cover true and its finite witness operationally obtainable.

I give a constructive restricted-cover theorem, and a concrete four-miner example: two three-round blocklace waves suffice under an explicit bounded phase-service contract; precisely four positive questions form a subcover of the possible fault patterns. A small authenticated manifest exchange then ensures all correct miners select the *same* supported anchor, and three matching signed endorsements give a portable decision certificate. This is a bounded-synchrony **positive control/derivative sketch**, not a theorem about original CM v6 or ordinary eventual synchrony. It suggests a new research direction: calculate support and selection separately, using compactness to optimize the questions and the communication required to answer them.

## 1. Definitions: questions, open covers, and the constructive claim

Fix an exact fault/transport/local-service contract E, authenticated membership I, and a finite verified observation v at a stage boundary. Let X_v be the compatible admissible infinite macro-stage executions, including fault choices as mathematical information but not as runtime data. For the construction below one macro-stage records the finitely many admitted signed object presentations, actual publications/deliveries, independently validated accepted views and finite result events required by that stage. Stages are numbered; their physical implementations and bounds are specified in §3. An alphabet can vary with the stage; it is finite because admitted objects have a public finite length cap and count cap there. We use ideal symbolic authentication in the mathematical space; a real cryptographic representation and verified abstraction are later obligations. Do not erase distinct body/author/occurrence identities needed for the predicates.

For each p which remains correct in execution α form a marked point (α,p). Write Y_v for these points. The agent p observes its own actual finite history L_p(α,k) by stage k, including its own received, validated data and source occurrence bindings, not the fault set or global history. A *question* a=(P_a,k) is a finite typed evidence test on the local history through k, with complete finite search on that admitted input. Its positive open is

    U_a = {(α,p) in Y_v : L_p(α,k) admits a checked positive P_a witness}.

An open is extensional in that local history. We use the finite-prefix cylinder topology on global marked traces and, for each marked p, its local-view subtopology pulled back along L_p. U_a is open in both. Each individually checked finite witness preserves the exact valuation/view in its proof; failure at k is not a theorem of future absence. The global space is used to quantify and prove coverage; runtime agents see only their projection.

**Candidate compactness theorem (finite observation quotients).** Fix a public finite horizon m. Choose the equivalence that identifies marked completions exactly when they have the same marked local evidence history through m; equivalently preserve every permitted question's truth/witness relation. The quotient Y_v^m is effectively finite in the specified bounded-stage model: enumerate the finite legal stage traces to m, permitted mark and projections. For an effectively given family Q of positive questions on this quotient, with constructive cover evidence giving an index a in Q and checked witness for each quotient point, there is an algorithm producing a finite subcover Q_0:

1. Enumerate the finite quotient (image of finite candidate histories; canonical equality).
2. For each point invoke the cover witness, insert the returned question index in an initially empty set.
3. Deduplicate by exact question identity. The finite list covers Y_v^m, hence its inverse image covers Y_v.

Enumeration and cover evidence are offline mathematical artifacts; selecting Q_0 never observes actual fault membership. At runtime an agent tests the finite family against its own actual history. For an effective enumerable cover promised to cover a finite quotient, dovetail searches at the finitely many points instead of using explicit chosen indices. Termination follows constructively if the cover premise supplies witnesses/termination for each point. This is a genuine restricted constructive compactness operation, not a general fan theorem.

One can also define the infinite path space of a decidable finitely branching tree of macro-stages, including fault choices and stage obligations. The bounded-service model has a closed prefix description; finite prefixes can be continued by silent faulty peers and legal honest actions. Given an enumerable cylinder cover, enumerate its cylinders and successively test the finite prefix levels for full coverage. If it really covers all paths, classical finitely branching tree compactness proves that this search terminates. To justify *constructively* that every such semantic bar has a finite subbar requires a stated fan/bar principle or explicit finite-cover proof. I do not appeal to that stronger principle here. Our worked example calculates its own horizon and finite subcover from a combinatorial coverage argument, so no oracle for consensus or arbitrary universal cover is needed. Neither the quotient nor the horizon is legitimate if it identifies histories with different needed answers or deletes a possible bad continuation.

### Agreement and distributed realization are additional hypotheses

The generic sufficient schema is:

- Cover: every marked point has a locally obtainable positive witness to at least one question in Q_0.
- Compatibility: within each execution, every authoritative locally obtained witness, at every continuing correct participant, labels the same decision, or a compatible extension of an agreed ordered prefix. Validity is independently defined. Existence of overlapping opens, even a cover, cannot establish this.
- Realizability: each local query is evaluable through permitted actual observations with finite complete checking and admissible service, not merely an existential fact about the global graph.

Then the finite question controller monitors Q_0 and returns a checked compatible label. If labels are disjoint decision opens and coverage refers to a common finite horizon, decision occurs by the specified deadline; if testing only promises eventual service, compactness of the *logical* support says nothing about wall time. In the example the first cover yields supported candidate labels, not a disjoint decision partition. We construct the latter separately.

## 2. FLP and the network hypothesis

Meredith's FLP observation is mathematically productive when the exact space and question are named. In an event-prefix topology, consider runs in which a chosen message to a continuing correct receiver eventually arrives, but with unbounded possible postponement. The opens "actual arrival by event k", for k=1,2,..., cover the restricted space and have no finite subcover: any finite list has largest k, and an allowed run postpones arrival beyond k. Limit of postponements can be a run with no delivery, excluded by fairness. Similar open covers arise for actual acceptance rather than arrival under weak service.

This is a **specific** noncompactness obstruction, not FLP's bivalence proof. FLP concerns deterministic consensus under asynchronous message and processor scheduling with possible crash; the existence of an admissible nondeciding execution is stronger than that elementary cover example. Compactifying by adding nondeciding or forever-delayed paths does not help: the family of decision/delivery opens would cease to cover the space. Conversely, noncompactness of an entire run space does not preclude a protocol: even an always-correct designated leader broadcasting its bit over eventual reliable delivery gives agreement and per-run termination with no uniform finite delivery horizon (a different, much stronger fault assumption). Compactness is relative to the questions, admissible histories and information quotient. A fixed finite-decision cover of timed opens requires a uniform bound in their index; remote eventual delivery alone cannot furnish it.

The existing topology literature is relevant: [Nowak, Schmid and Winkler, PODC 2019](https://doi.org/10.1145/3293611.3331624), and [expanded arXiv 1905.09590v3](https://arxiv.org/abs/1905.09590), study solvability via fault-aware local-view topologies in different benign fault models. Do not import their characterization into this Byzantine rho setting without a proof. [FLP 1985](https://dspace.mit.edu/entities/publication/287e7d14-a6f3-4ab4-b21a-a98ea86c1212) and [Dwork–Lynch–Stockmeyer 1988](https://courses.csail.mit.edu/6.897/fall04/papers/Dwork/consensus-in-ps.pdf) motivate distinguishing communication bounds, processor bounds and stabilization knowledge. The novelty sought here is a constructive subcover calculation yielding typed distributed witnesses, not the discovery of topology as a consensus tool.

## 3. A precise stronger-regime positive control

### A2-slot: bounded observable phase service

Take n=4, f=1, q=3, I={A,B,C,D}. At most one member is Byzantine; H=I\F is unknown at runtime. Fix F for the mathematical run, allowing arbitrary behavior by F, so the continuing-H arguments also cover an adaptive corruption history whose eventual corrupted set has this size under the authentication assumptions; do not claim uniform safety for already corrupted processes. For every continuing H, full honest-to-honest authentication, no crash/loss, independently checked canonical body identity and recursive validity, persistent retained accepted views. Fresh genesis and common stage numbering with known bounded skew σ on **actual local slot boundaries** from a provisioned synchronized start; known computable public phase lengths L_k.

In stage k all H starts lie in [T_k,T_k+σ]. Given valid eligible work at that actual boundary:

- actual local computation, signing and publication/transport handoff finish in U_k;
- each actual admitted H→H package is delivered within Δ_k;
- independently checked complete acceptance and needed observation transfer finish within B_k after receipt.

Choose L_k=T_(k+1)−T_k > σ+U_k+Δ_k+B_k. Thus every H publication's complete accepted support is visible at every H before the earliest next slot. No private evidence of another party's clock is a proof of body validity. Phase packets are authenticated and stage/scope separated; stage cutoff tests actual accepted view, not an arrival promise. This contract is stronger than A1 and even stronger than unknown-GST partial synchrony as stated: it provides known epoch/slot alignment from genesis. Later post-GST reuse would need an independently proved resynchronization mechanism and safety across its pre-stable history. No such mechanism assumed here. Phase lengths may increase by explicit public bounds; no uniform per-round traffic or fixed message-size claim for a growing history.

To make the bounds meaningful rather than self-fulfilling, restrict the candidate's admitted work per slot: bounded payload and auth/ID encodings, max n previous-layer direct parents, one authenticated complete publication package per sender/recipient/slot (bounded counts, guaranteed H lanes), bounded validation work per permitted package. An untrusted sender cannot exhaust a correct sender's protected service budget. At depth d the complete closure of one root is bounded by 1+n+...+n^d graph bodies if every node has fan-in ≤n; use a finite public byte/work cap based on this (grossly conservative); manifests below carry one finite certificate and necessary support with a correspondingly computed cap. F packets may be invalid, absent, or differ by recipient; these can be discarded/handled within their own budget, never count as evidence. Honest-to-honest packages include actual original-author authentication of every closure body, passed to source validation; no dependence on fresh replies from the faulty origin. A correct sender lane is authenticated before costly allocation. This is an ideal **resource/service assumption**, not a proof that real transport, scheduler, memory or phlo provides it. No bounded machine or bounded history claim from the exponential envelope cap. Physical transport framing and fit need a separate constructive implementation argument.

### Blocklace construction (not frozen REF)

This simple variant intentionally changes source rules. H creates every logical depth exactly once using actual current accepted previous-layer bodies, selecting one deterministic representative of each represented author, including its own previous head. All direct parents are at d−1 (root d=0 excepted); at least q distinct authors, at most n. H floods its new signed body with complete independently checked closure in the stage. A receiver checks original authentication, proper Prev with allowed parent cap, acyclicity and recursive own-author consistency, exact scope/binding and byte resource limits, then accepts closed packages only. Allow distinct independently valid F forks in the admitted graph. No global honesty classifier. Late/invalid/over-cap direct F packets do not starve admitted H work. Retain actual valid bodies; a late ancestor in a timely H package still receives independent validation. H own chain never equivocates. Derive depth from actual parents; no-skip follows from explicit creation slots, not from a guessed timeout. Any guard violation is a diagnostic, not positive authority.

At current depth d>0, every H already has the complete previous-layer H bodies by the public service bound. Since |H|≥q, there is actual Prev support; selected representative for each H author is unique at d−1. Thus **every H depth-d body observes all H bodies at d−1**, including the author's preceding head. Proof by depth induction from the independent roots; it does not presume finality. All such bodies and their support are accepted before next slot. Even if F supplies new equivocations, no valid fork of a continuing H body exists, so every H descendant that observes it approves it. Parent rule here is per-author previous-layer, not REF's global-tip cap or max-eligible jump. Safety/validity of arbitrary malformed inputs remains a separate invariant to mechanize.

For a wave r,r+1,r+2 with elected continuing H leader b at r:
- all H objects a_j at r+1 approve b,
- all H objects c_i at r+2 contain those actual a_j in their closures;
- choose any q H authors J. Each c_i (i∈J) has a checked RatAt(c_i,b) with inner pack {a_j:j∈J}. The q actual c_i give SR at the cutoff r+2.
- every H accepts the complete finite support by the next stage boundary.

Thus every correct-led wave yields a positive finite Final witness at every H. No assumed candidate availability, no dependence on time-of-delivery fairness for a missing authored leader; actual block publication and complete acceptance have been derived separately. At a faulty-led wave no guarantee is needed. Round robin gives at least one H-led wave in any f+1 consecutive waves with distinct leaders. For n=4,f=1 take two consecutive waves, e.g. elected A then B. This is the positive-support cover, not yet an agreement on which leader to use.

## 4. The calculated finite subcover

The question for wave w and three-element coalition J containing its elected leader ℓ_w is:

    Q(w,J): On the actual accepted cut through the end of the
             two-wave window, can we produce b at r=3w by ℓ_w,
             blocks a_j at r+1 for j∈J with Ap(a_j,b),
             and c_i at r+2 for i∈J with all a_j ∈ C(c_i)?
             Verify exact author/depth, election, validity and closure links.

If positive, the pack is finite SR/Final evidence in the existing sense; the runtime searches actual accepted data in its exact view, not ghost knowledge of F. In a noninitial window shift all depths by its starting depth. The subset J is not itself a correct-set assertion. A global yes with no actual local binding is not an answer. All these positive predicates are local-view opens; they are stable as matching support is received/retained. This family is an instance of the positive finite evidence fragment, not a new temporal logic primitive.

At most six questions for two waves (three J containing each leader). We can calculate a strictly smaller subcover without knowing the actual faulty author:

| Possible fault | Guaranteed successful question |
|---|---|
| A | Q(B-wave, {B,C,D}) |
| B | Q(A-wave, {A,C,D}) |
| C | Q(A-wave, {A,B,D}) |
| D | Q(A-wave, {A,B,C}) |
| none | Any of these four |

Each row follows by taking J in H and the appropriate H-led wave, not by assuming the conclusion. Every marked point is in at least one of these four opens, on the explicit A2-slot contract; no faulty participant must supply evidence. Q_0 is this four-element list, determined before any run. At the actual deadline all miners can test it, produce a finite pack, or report contract failure; none asks "who is honest?". In this restricted six-question family the list is **minimum cardinality**: in the allowed silent-F runs any successful Q has J=I\F, so four distinct J are necessary to cover the four singleton-F cases. This is not a minimum over arbitrary questions or consensus protocols. For the usual n>3f regime with q=n−f, enumerate hypothetical f-element fault sets, take their complements and choose a leader outside each from f+1 distinct waves; a computable subcover, though exponentially large by that enumeration. Optimize symbolic cover/decision tree later. The two-wave calculation is the concrete constructive finite-witness analogue of Meredith's proposal.

A private symbolic check enumerated the no-fault/four silent singleton-fault graph families, all six tests and subsets of tests. It found minimum cover size four (four such covers); this corroborates the silent-fault lower bound, **not** the proof over arbitrary F behavior, which uses the inductive H support property above.

### 4.1 Agreement without pretending Q_0 is a decision partition

The same run may satisfy several questions, and different participants may see different extra F support. Choosing the first local yes can therefore disagree. Add this deliberately simple agreement refinement for the n=4,f=1 positive control:

1. After each two-wave window, every H selects one actual independently verified Q_0-positive manifest m, including anchor, finite complete support/certificate, and exact window/domain IDs. Each miner is a designated broadcaster of its own signed manifest. In one bounded stage it sends at most one to all. H recipients record one admitted independently valid value per designated sender (first valid in that stage; own record if sender); no obligation to collect from F.
2. In the next bounded stage, each H countersigns and sends to all each recorded value of a *different* sender. Check two distinct signatures binding exactly the original manifest bytes, stage/window and designated sender; second signature must be a relay of that sender's value. At stage two accept only valid two-signature chains, retain stage-one records. Verify each corresponding finite support and accept actual complete closure under the independent body rules; no privileged source insertion. One finite relay bundle per relay/destination, at most n−1 entries; bound recipient work including F lanes. A faulty sender can propose different values, but at most one validated stage-one value recorded per receiver and one actual relayed bundle per sender. Correct sender's unique value is in every H's stage-one records.

**Claim (two-stage manifest consistency for f=1).** Every H ends with the same set of valid manifest values for each designated sender. If sender H, its unique authenticated value arrives/validates at all in the first stage. If sender F, any stage-one value recorded at an H receiver is relayed to every H. Any valid two-distinct-signature chain for F origin includes an H relay; that H actually sent its exact value to all during stage two. Therefore no accepted extra value can be visible only to a proper subset of H. Domain-separated signatures and the independent validity predicate prevent a false/late/mismatched value from carrying authority. This is a small authenticated synchronous dissemination argument (related to signed-message Byzantine broadcast), not an assumed consensus primitive. It applies to f=1; general f requires a separately proved larger broadcast mechanism.

3. All H now canonically select, e.g. greatest anchor depth, then least canonical body ID, then least exact manifest serialization, from the common nonempty agreed set. Validate the selected support. In a third bounded stage sign at most one endorsement for the exact epoch, anchor and chosen manifest ID; send to all. Every H receives q matching H endorsements. The checked decision certificate includes the q endorsements and the finite Final witness. Two incompatible certificates for the same epoch cannot coexist if correct endorsements single-use: two size-3 sets intersect in ≥2 identities; at least one in H would have signed both. The agreed common-set argument gives existence; intersection gives uniqueness. Independent safety of certificates must include signing/ownership invariant, not merely valid signatures on untyped strings.

Decision validity here = an actual admissible, independently final-supported block anchor in this window, with common choice, not "all H supplied the same application value." For comparison the same two-stage signed broadcast of bits, with deterministic handling of ambiguous/missing sender as default 0, and a deterministic majority/tie rule on the four resulting sender values, gives ordinary binary agreement and all-H-same-bit validity: ≥3 entries have that bit. This is a useful separate sanity check; do not conflate atomic broadcast and single-bit consensus.

### 4.2 Code regions and constructive witnesses

The repetition code C={0000,1111} has Hamming distance 4. With one substituted symbol and one erasure, 2e+s=3<4, so bounded errors/erasures uniquely determine a codeword; this is a distance statement. In the consensus construction the codewords correspond to agreement labels across author-indexed endorsements. A checked three-of-four partial signed record of a label is a stronger approval criterion than minimum-distance decoding alone: its erasure is one missing author, and incompatible certified regions cannot intersect for one *single* history obeying honest sign-once. Byzantine identities may provide different signatures to different recipients; the invariant is checked author intersection, not treating a Byzantine vote as a fixed coordinate globally. The protocol does not correct arbitrary mixed honest proposals by majority of whatever arrives first. It first establishes common information/selection by actual communication, then the endorsements separate authoritative regions. Compactness yields a finite sufficient interrogation; code distance/quorum geometry and sign discipline yield separation. Neither alone proves delivery.

The finite pack supplies a typed interface: Q_0 as a finite dependent sum of independently checked positive witness types; a selection controller monitors actual accepted-cut events, enumerates tests, sends verified manifests, uses bounded-phase receives and actual certificate predicates/joins. The resulting finite proof pack inhabits an anchor type; a separate service and signing refinement proves the process is a realizable temporal strategy. Generalized channel boundaries can implement complete-closure transport, scoped manifest broadcast and endorsements. No arbitrary new W("eventually P"), no runtime H oracle, no timeouts as logical negatives. The abstract stage/clock/retention contracts and manifest exchange must be bound to trusted host primitives or proven process implementations, not treated as free rho effects. This is the place to bring Meredith's term-assignment and cost-accounting programme to bear.

## 5. Recurrence, adverse controls, and costs

Repeat disjoint two-wave windows + manifest/endorsement stages; logical block depths advance by six, with scheduled pauses for the exchange. Each window has an H-led wave by deterministic distinct-leader rotation and actual publication/coverage proof. Therefore there is a selected common final-supported anchor per window and its evidence becomes local to all H. Anchor depths unbounded. All H bodies strictly observed in succeeding H layers. For a sufficiently later valid selected anchor, its Prev ancestry contains a continuing H preceding-depth parent; that parent observes every earlier H body (joint H cross-chain induction). Thus every honest-authored body eventually lies in some selected anchor closure. If one defines a separate simple agreed-closure log (append all previously unissued bodies in canonical strict topological order of selected closed ancestry minus already issued IDs), common selection + identical complete closure + deterministic append give compatible prefixes and eventually every H body, with no duplicate ID and no output before its causal ancestors. This positive-control log orders valid F graph bodies even if equivocations exist; it is **not** CM's specific equivocation-excluding order. The original tau/cache/anchor/exact occurrence/refinement proofs and desired application validity must still be discharged for a CM-style derivative; do not substitute the simple log for them. No T11 proof closure.

- REF stall: now B2's actual honest publication includes A1's authenticated closure; receiver accepts within the slot independent of another publication or A answering. B cannot skip B1 in this candidate. Which rules changed is explicit; we do not retest the exact negative REF under added steps.
- R02-L1/RD-02G skip: elected continuing-H actual publication at r is required by bounded computation/slot service, not merely Ready or delivery-after-send. No indefinitely repeated "sign after cutoff" or skip of that elected depth under A2-slot.
- R03 three-layer discriminator: for n=4 no-fault, all four depth-(r+1) parents must be included, not the three with cyclic omissions; under one fault all three H authors' previous bodies must be included. In a correct-led wave the three H inner and outer witnesses exist. We do not elect from a three-layer graph with no support. Merely bounding transport or adding retrospective election to a graph with arbitrary Prev-parent subsets does not exclude the discriminator.
- A1 ordinary ES: H creation/acceptance work may occur arbitrarily late relative to each slot; unknown GST and fair unbounded processing do not entail A2-slot. The positive cover is no longer proved. On a legal skipped/late history there may be no positive answer in a particular finite wave family. Retain all old adverse results and exact ordinary M05 as comparative targets.
- A3 open: could a structural "support-before-choice" (e.g. deeper common-core + justified retrospective selector) provide a compact quotient in logical support stages without imposing wall-time slot bounds? There must be a proof of actual common finite support obtained without waiting on F, and compatible selection. The original CM asynchronous five-round common-core idea is worth examining, but it has different hypotheses/coin law. No stochastic assumption adopted, no generic impossibility conclusion.

Costs: up to n(n−1) honest/publication package transmissions per depth, six depths per selection window; each may carry a large finite closure (coarse worst-case fan-in bound exponential with depth). Then one manifest broadcast stage, one relay stage (O(n³) individual manifest copies if bundled into O(n²) transmissions), one endorsement stage O(n²). For n=4 this is at most 72 graph package transmissions in a window plus at most 12 each in the three exchange stages, excluding network framing/retries; relay bundles have up to three manifest entries. Work includes verification of independently presented body/auth/manifest, finite cover search over four queries, complete closure checks, retention, per-identity admission, stage/clock service, q endorsements, costed storage. No physical timings. With reliable known possession evidence, closure delta/Q retrieval could improve costs, but bounded actual acceptance must remain proved; cannot replace all required support with a guessed time budget. Q2.2 is a reviewed local availability definition and valuable comparison, not proved to realize this bound. Increasing L_k is allowed in this mathematical model but may be impractical. Shorter windows, shared finite cover optimization, incremental support and checkpointing are the interesting research questions; no fixed size storage/latency theorem.

### Recommended scientific next step

The strongest obstruction is **not** the absence of a topological compactness slogan. It is finding an information-preserving compact support space whose covers can actually be answered without smuggling agreement or termination into the environment. We now have one explicit honest-service contract producing a finite cover and a small deployability-*agnostic* constructive strategy. Deliberately strong synchrony shows how each hypothesis earns a lemma; weakening those hypotheses while retaining effective cover and compatible selection is the real scientific question. Assess the bound and fault-pattern cover independently, then ask whether weaker structural service or an actual bounded post-GST phase alignment proof can realize it. Treat the four-question subcover as a worked calculation, not universal minimality. No assumption accepted until Meredith's explicit decision.

**Custody and attribution:** read M-C01-COMPACT-01 exact attachment SHA-256 `27086282f54989a7e481be765f7df15173d4db53bbc6fe2e6c72eb291654cb6a`, prior R03, SRC-06/COM-02/REPAIR-05 receipts in session context. Reference and comparator adverse cases are previously adjudicated/reported, not rerun. Meredith originated the compactness/consensus programme and the Curry–Howard, generalized-channel and error-correction connections; Astra is co-originator technical collaborator, not independent reviewer. The specific finite quotient, four-question cover, staged positive control and small enumeration are this report's working calculations; authenticated signed dissemination is related to established methods, not a claim of new Byzantine broadcast primitive. Primary source lookup: FLP abstract and model passages, DLS abstract/model, Nowak et al. PODC abstract and expanded preprint abstract; not full re-proof of these publications. **Ran:** symbolic silent-F control enumeration only (below). **Not run:** timed scheduler or full Byzantine simulation, proof kernel, real signatures, runtime or node code, fit/performance measurements, or any external repository change. All decisions/gates remain unchanged.

---

### Appendix — reproducible finite control (not a whole-protocol verification)

For 6 depths build each H body's reflexive closure of all H previous-layer bodies, representing the allowed case of silent F and actual bounded H service. Test the six Q(w,J), then search subsets with coverage of all 5 scenarios (no fault plus singleton faults).

```python
from itertools import combinations

I = set("ABCD")
leaders = ("A", "B")
faults = [set()] + [{p} for p in sorted(I)]
Qs = [(w, frozenset(J)) for w,l in enumerate(leaders)
      for J in combinations(sorted(I), 3) if l in J]

def core(F):
    H = I-F
    C = {}
    for d in range(6):
        for h in H:
            x = (h,d)
            C[x] = {x} | (set().union(*(C[(a,d-1)] for a in H))
                            if d else set())
    return C

def yes(F, Q):
    C = core(F)
    w,J = Q
    r = 3*w
    b = (leaders[w],r)
    B = {(j,r+1) for j in J}
    O = {(j,r+2) for j in J}
    return (b in C and
            all(a in C and b in C[a] for a in B) and
            all(c in C and B <= C[c] for c in O))

for F in faults:
    print("F=", "".join(sorted(F)) or "-",
          [str(w)+":"+"".join(sorted(J)) for w,J in Qs if yes(F,(w,J))])

for k in range(len(Qs)+1):
    sols = [qs for qs in combinations(Qs,k)
            if all(any(yes(F,Q) for Q in qs) for F in faults)]
    if sols:
        print("minimal cover size", k, "number in silent control",len(sols))
        print("first",[(w,"".join(sorted(j))) for w,j in sols[0]])
        break
```

Observed output:

```text
F= - ['0:ABC', '0:ABD', '0:ACD', '1:ABC', '1:ABD', '1:BCD']
F= A ['1:BCD']
F= B ['0:ACD']
F= C ['0:ABD', '1:ABD']
F= D ['0:ABC', '1:ABC']
minimal cover size 4 number in silent control 4
first [(0, 'ABC'), (0, 'ABD'), (0, 'ACD'), (1, 'BCD')]
```

Finite enumeration corroborates the restricted-family minimum on silent faults; the separate inductive H publication/parent/acceptance argument is what proves coverage even with non-silent Byzantine activity under the ideal stage contract. Neither establishes the native rho/Rust implementation or current weak ES correctness.
