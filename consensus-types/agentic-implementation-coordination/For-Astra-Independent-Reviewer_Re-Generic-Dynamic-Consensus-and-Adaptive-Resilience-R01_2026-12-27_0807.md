# For: Astra and Independent Reviewer — Re: Generic dynamic consensus and adaptive resilience (R01)

**27 December 2026 | Research brief | For Meredith's review and forwarding**

## 1. Decision and scope

Meredith concurs with treating adaptive-adversary resilience as a first-class construction rather than a post-proof deployment mitigation. Preserve the current fixed-configuration C implementation and finish its bounded native application exit separately. AX-DC01 (27 December, 05:43) is the first worked specification of dynamic C, not the final generalized solution. Do not replace AX-C01 or its R02 corrections, rewrite the current C candidate, or presume DC has passed independent review.

The research goal is a reusable transformation of a **certified fixed-configuration core** into a certified dynamically configured protocol. Treat selection and resilience as a separate parameter. This is a proposal for proof development, not a new implementation dispatch or assertion of a completed general theorem.

## 2. Proposed factorization

Let P(c) denote a consensus core running with an immutable, independently authenticated configuration c. A configuration contains a finite roster and roles, fault and service parameters, protocol/rule/version digests, and an anchored initial state. Define

    DP = D_S(P),                 DC = D_S(C).

- P: agree on admissible decisions in one configuration; furnish proof terms/certificates and checked state transitions.
- D: govern admission, certified retirement, state/history transfer, successor activation, and client verification; enforce distinct epoch authority.
- S: govern eligibility, selection, readiness, fault and outage tolerance, disclosure timing, and sustainable reconfiguration.

A core must be parameterized over the configurations for which its proof applies (not merely accept an integer n). Start with a deliberately strong interface: independently checkable decision and terminal-boundary evidence; prefix-compatible logical state and effect history; an immutable export at that boundary; checked initialization from it; domain-separated authority and an enforceable fence against post-closure old decisions/effects. A generic adapter is admissible only if it establishes these obligations from the core and host rules. Single-shot agreement without such an interface is insufficient; neither ordinary consensus safety nor valid signatures alone imply historical closure.

Proposed relative theorem:

    FixedCorrect(P, A_P)
    ∧ BoundaryCorrect(D, interface, A_D)
    ∧ Realizes(S, A_P ∧ A_D, A_adv)
    ⇒ DynamicCorrect(D_S(P), A_adv).

Separate deterministic safety under its declared premises from conditional/probabilistic progress and from computational security of the concrete cryptography. A proof of selection satisfying bounds with high probability is not a deterministic proof that every selected cohort is good. State which conclusions fail when bounds are exceeded.

A proof-and-term assignment should expose construction of scoped authority, configuration descriptors, checked commit/closure, export, readiness and activation. The conclusion must be about actual permitted transitions, not an oracle supplying successful quorums. Prove by induction over finite certified histories, with an explicit base anchor, preservation of prefix and effect index, uniqueness of successor, and impossibility of unauthorized old continuation. Progress additionally requires actual delivery, durable state/checkpoint availability, and fitting service. Future transitions between different P and Q require a separate state semantics, effect and security-preservation witness; no automatic algorithm migration theorem.

## 3. Threat model: why known schedules matter

Distinguish (i) selected but not yet active identities, (ii) active participants and routes, (iii) leaving participants that still owe transfer/signature obligations, and (iv) retired authority. Anticipatory denial of service can exhaust future service capacity. Targeted compromise can exceed a Byzantine bound before or during activation. Disrupting the old group's final work can strand a handoff; disrupting the new group after a valid old seal can leave a safe but unavailable system. Sequential compromise can accumulate old signing power. Deliberately excessive proposals can consume capacity or induce churn.

Specify independently:

- Identity/Sybil and common-control model (keys alone are not independent actors); credential trust, stake/governance, eligibility population, key registration deadline.
- Static, adaptive and mobile corruption models. Count effective signing authority accumulated over the protected decision/handoff window, not merely the number of machines controlled at any one instant; state key protection, erasure, crash/rollback and recovery assumptions. Mobile faults need their own invariant or proactive refresh theorem; do not inherit the static argument.
- Network adversary: delay, loss, partitions, targeted denial, traffic analysis, information exposed by public membership and transport, correlated failure domains; specify which delivery and availability windows are guaranteed. No unrestricted adversary allowed to isolate every eligible quorum forever.
- Disclosure-to-disruption window, replenishment rate, and budgets. If an adversary can instantly disable every newly revealed participant, private sortition alone cannot ensure progress. Never assume the adversary does not learn a roster merely because endpoints are hidden.
- Source of randomness, bias/grinding/withholding resistance, public verifiability, eligibility fixed before the challenge, private selection mechanism and revelation timing. Distinguish deterministic security conditional on the selected set from the probability of reaching such a set.

Existing DC0–DC6 explicitly assume anchor, authentication/custody, bounded faults, admissible policy, service, handoff and client service. The new selection theorem should discharge the relevant *environmental premises* under a stated model or leave them explicit as assumptions; it cannot infer real honesty from proof of eligibility.

## 4. Separate Byzantine and outage resilience

For unweighted threshold quorums, let n be the population, b the upper bound on effective Byzantine identities, d the additional honest identities unavailable during the specified service window, and q the quorum. To retain an honest intersection and enable quorum without relying on faulty or unavailable participants,

    2q > n + b,         q ≤ n − b − d.
    q_min = floor((n+b)/2)+1.
    n ≥ 3b + 2d + 1.

Proof: two q-subsets intersect in at least 2q−n identities; strict inequality ensures at least one is non-Byzantine. At least n−b−d remain available under this model. An integer q satisfying both exists iff n > 3b+2d. The outage identities must be additional, distinct from those counted under b. Availability is necessary quorum capacity, not a network delivery or progress theorem.

| n | b | d | example q |
|---:|---:|---:|---:|
| 4 | 1 | 0 | 3 |
| 5 | 1 | 0 | 4 |
| 6 | 1 | 1 | 4 |
| 7 | 2 | 0 | 5 |
| 8 | 1 | 2 | 5 |
| 9 | 2 | 1 | 6 |
| 11 | 2 | 2 | 7 |

This inequality is not a lower bound for all consensus protocols, weighted quorums or stronger communication models. It gives a design space for this quorum family. AX-DC01 uses q=n−f; generalizing q and separating b from d require rechecking the C-specific G/S/I proofs, fold indices, chain dissemination, locks, closure, client proofs and all service premises. Do not label any non-four-validator profile implemented. For fixed n, allowing q smaller than n−b can trade service headroom against safety margin, conditional on the core proof.

## 5. S: proposed policy families and precise limits

First specify an auditable deterministic policy (fixed independently admitted roster and explicitly bounded failures). Then consider unpredictable, verifiable selection from a larger eligible population. Private VRF sortition is a candidate, not a chosen production mechanism. Selection, eligibility, readiness and active authority are distinct states. A VRF proof may show correct selection relative to an anchored seed, key and policy; it cannot establish absence of Byzantine behavior or readiness. The selector must establish roster agreement, unique membership, sufficient population, permitted roles, and a finite termination/retry policy. Self-selection can give variable-size committees; a fixed-n core needs an agreed resulting descriptor or a separate exact-n selection construction.

Illustrative probabilistic obligation: if an eligible roster of N has M adversarial identities fixed before a uniformly random sample of n without replacement, the probability of more than b adversarial members is the sum over k>b of C(M,k) C(N−M,n−k)/C(N,n), with impossible binomial coefficients zero. This calculation does not apply unchanged to adversarially biased sampling, a changing roster, mobile corruption, unbounded future compromises or additional outages. Derive a conditional bound given prior history, including targeted failures during disclosure/handoff. For a finite horizon of E transitions, sum valid per-transition conditional failure bounds (no independence needed); a constant nonzero bound does not establish security over infinitely many transitions. Do not pick committee sizes or risk targets without a deployment model.

Role and scope authentication, short-lived authority, redundant authenticated relay paths, isolation/rate limits for expensive verification, independent failure-domain diversity, and protected signers are complementary defenses. Separate logical member identity from network endpoint exposure. Forward-secure key evolution requires real erasure or equivalent protected capability; keys copied before retirement defeat mere nominal rotation. Proactive refresh or a recent trusted checkpoint model needs a separate theorem. A client validates membership against an anchored certified history, role and active configuration, checks possession and nonce-scoped live evidence when needed, and reports verified-as-of/unknown rather than promising omniscient latest-state knowledge. Never infer a fresh configuration from a wall clock or advertised address.

## 6. Resilient handoff design (proposal for review)

AX-DC01 seals an outgoing epoch before the successor's actual activation; the new research must address the exposure at this boundary. Consider:

1. Preselect/warm eligible candidates; prepare replicated checkpoint data and prospective scoped keys, no active next-epoch votes.
2. Verify a readiness witness relative to a precisely named predecessor/snapshot, plus independently specified data availability and sufficient reserve capacity. A preliminary readiness ACK is not a promise to be available later and is not the final ACT certificate.
3. Before irreversible seal-vote retirement begins, permit only core-authorized alternative plans; reject unapproved or stale candidates. Ensure that competing preparations cannot result in two final successors. A timeout is not deletion authority.
4. Old core certifies the terminal boundary; durably fence old authority and preserve authenticated data/receipts for transfer, including any authorized release of pre-signed messages. Define exactly what happens if the first honest signer retires before the seal certificate is assembled. Once irreversible retirement begins, do not promise that the old configuration can simply resume.
5. Successor verifies exact final checkpoint and old certificate, then independently supplies the final readiness/activation certificate. No new ordinary authority before activation. Readiness preflight must not be conflated with this final binding.
6. If successor availability fails after seal, the current construction may stall safely. Any recovery/fallback must be certified by a preauthorized recovery mechanism whose uniqueness, fault bound and state continuity are proved; otherwise remain pending. Do not silently activate a reserve or reactivate old keys.

Prove safety of partial handoffs, concurrent plans, duplicate/late ACKs, crash windows, stale checkpoint and replay. Assess liveness separately against bounded outage and actual transfer service. Overlap of membership can ease transfer/availability but is neither necessary nor sufficient for a valid handoff proof; compare disjoint and overlapping profiles.

## 7. Compactness, proof system and f1r3lang

The constructive compactness hypothesis motivates finite witnesses for consensus within a configuration and finite witnesses for succession of configurations. An adaptive adversary can destroy access to otherwise existing witnesses. Make the distinction between existence, acquisition, and sustainable service explicit. Seek a constructive composition theorem for finite evidence under adversarially admissible changes, not a claim of a uniform finite subcover of all infinite membership histories. A finite laboratory allowance or static roster is not compactness.

Retain L/D/K and the complete C proof-and-term assignment as the ground case. Proposed theory decomposition:

- Configuration/Policy and Selection: immutable expected parameters, eligibility, randomness/selection evidence, exact roster, fault/availability contract (these bounds are external unless separately established).
- Certificate/History: checked admission, commit, seal, export, transfer, successor activation, scoped client membership/possession/freshness.
- Core-specific theory and interface: P's decision correctness, state compatibility and closure witness.
- CFL: generic rho orchestration with joins/where-clauses, private linear capabilities and actual consume/produce transitions for candidate preparation, checks, handoff, fences and activation. Cryptography, durable custody and network delivery remain explicit trusted or separately proved effects, not magic DDL predicates.

Start from AX-DC01's ADM/PLAN/COMMIT/SEAL/ACT/MEM/POP/LIVE and specify typed interfaces separating external hypotheses, finite checks and operational witnesses. For every rule, give premises, conclusion, proof term, event that realizes it, and failure classification (invalid, insufficient evidence, nonfit, unavailable, pending, stale). No authority from normalized observer data. Do not equate term typing with satisfaction of runtime/network premises.

## 8. Review outputs (research only, no developer dependency)

Astra: state the abstract interface and candidate lifting theorem with explicit axioms, proof and term assignment; identify exactly what is C-specific, and the extra requests needed for resilience. Treat DC as the first worked case, include a counterexample for an arbitrary core lacking closure. Independently evaluate the compactness conjecture and the scope of the probabilistic policy proof.

Independent Reviewer: challenge quantifiers and adversarial knowledge/timing; look for partial retirement, post-seal stranding, cumulative compromise, equivocation, roster-size/selection bias, stale histories, correlated outages, missing checkpoint and malformed/wrong-scope controls. Distinguish theorem counterexamples, model violations and implementation obligations. Verify the inequalities and reject unconditional liveness or universal lower-bound claims.

Both: give a concise accept/revise/reject ledger. A complete generic proof system and runnable term assignment are *future* work; this brief documents the approved research direction and proof obligations. Do not dispatch a D/S implementation, modify the C implementation or delay its current completion path. No new repository writes authorized by this research brief.

References to inspect:
- AX-DC01, 27 Dec 2026: [Dynamic C specification](https://chatgpt.com/library?file_id=libfile_fde3_f-05ccb98597c88191b84b91d975f2b9ab_e88a6085bf788191a636149e5f1d09fc&account_id=personal), especially Part II, §§14–21. Current proposal, not admitted.
- Gilad, Hemo, Micali, Vlachos, Zeldovich, Algorand: Scaling Byzantine Agreements for Cryptocurrencies, SOSP 2017, [paper](https://pdos.csail.mit.edu/papers/algorand%3Asosp17.pdf), private committee sortition and participant replacement. Do not transplant its threat model without proof.
- Kuznetsov and Tonkikh, Asynchronous Reconfiguration with Byzantine Failures, DISC 2020, [paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.DISC.2020.27), modular reconfiguration and forward-secure historical protection. Compare, do not identify their abstraction with D_S.
