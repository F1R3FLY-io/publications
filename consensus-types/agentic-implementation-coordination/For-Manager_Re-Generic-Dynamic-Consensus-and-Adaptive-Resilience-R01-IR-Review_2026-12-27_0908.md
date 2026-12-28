# For: Manager — Re: Generic dynamic consensus and adaptive resilience R01 — independent review

**27 December 2026, Pacific | Independent Reviewer | Research only; not a C completion dependency**

**Disposition:** Accept the research direction and quorum arithmetic; revise the generic interface before stating a lifting theorem; reject any unconditional adaptive-security, liveness, or compactness conclusion. AX-DC01 is a valuable worked conditional instance, not an admitted general theorem or executable dynamic system. I find no counterexample satisfying the specific AX-DC01 historical-closure premises, but do find a counterexample to a superficially plausible weaker generic interface and a client-progress specification gap.

## 1. Sources and review scope

Manager R01 forwarded brief, 2026-12-27 0807. AX-DC01, 0543, exact PDF SHA-256 b1d64ae7bb12e5fc6690c165bf4c93a237a484be8c6afb051995310e959b6a33, Part II §§14–21 (printed pp. 22–34), [Library source](https://chatgpt.com/library?file_id=libfile_fde3_f-05ccb98597c88191b84b91d975f2b9ab_e88a6085bf788191a636149e5f1d09fc&account_id=personal). Reviewed the actual DC0–DC6 assumptions, ADM/PLAN/COMMIT/SEAL/ACT/MEM/POP/LIVE definitions, transitions, Lemmas 11–16 and conditional theorem. No rewrite to AX-C01, its R02 repairs, C application, or repository. No numerical deployment risk estimate.

Independent literature cross-check:

- Gilad et al., [Algorand: Scaling Byzantine Agreements for Cryptocurrencies](https://pdos.csail.mit.edu/papers/algorand%3Asosp17.pdf), SOSP 2017, §§5.1–5.3 (role/weight/seed, binomial sortition and registration), §7 (BA* committee replacement). Their private selection is weighted, role-specific, random-size and tied to a different protocol; disclosure and replacement are part of the security model. Not a proof of fixed-n uniform selection or security for long-lived DC handoff committees.
- Kuznetsov & Tonkikh, [Asynchronous Reconfiguration with Byzantine Failures](https://doi.org/10.4230/LIPIcs.DISC.2020.27), DISC 2020, pp. 27:2, 27:4, 27:10–12, §§3.3, 4.1–4.3 ([PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol179-disc2020/LIPIcs.DISC.2020.27/LIPIcs.DISC.2020.27.pdf)). Historical signature protection, authenticated transfer, tentative configurations, and a second confirmation against slow-reader attacks are relevant; their dynamic-object results and availability assumptions do not prove D_S(P). Their authors explicitly distinguish their techniques from a universal translation.

## 2. What the generic theorem must actually quantify over

I support P/D/S separation, provided it is a relative construction over *admitted typed configurations* and actual environment traces, not merely an adapter from an arbitrary static agreement theorem. Start with a deliberately strong interface; refine the following necessary components rather than assuming a protocol has them.

| Obligation | Required semantic content |
|---|---|
| Anchor/configuration | Independent trust anchor, immutable canonical configuration identifier, verified roster/role/rule/security and initial state. Same configuration cannot use inconsistent policy or verifier. |
| Active core | For each admitted c, exact domain-separated, independently checkable certificates and persistent slot/prior agreement through all actual allowed transitions within the declared fault model. No reliance on all honest actors seeing the same input before a proved service premise. |
| Terminal boundary | Unique terminal logical journal extension, including Data vs Seal exclusion at same position, certified export binds the exact logical prefix, effect index, configuration descriptor, successor policy and complete state bytes. Different certificate subsets for the same logical value are not a fork. |
| Historical closure | Every independently acceptable later verification of a sealed epoch is compatible with its terminal prefix, including after unprotected old keys are compromised. A physical fence forbidding new operations by an honest old process alone is too weak. Need the invariant proved below or equivalent stronger key/verification model. |
| Install/activation | Verify actual exported bytes against independently expected commitment and check state/effect mapping; successor readiness is bound to this exact seal and successor descriptor. No ordinary next-epoch authority before matching ACT. No alternative authority from timeout, cache, speculative plan or prospective key. |
| Effects/custody | Durable old-scope closure, protected keys, replay/rollback/crash handling, durable signed outbox and data availability as explicit obligations. Logical unique effect index does not by itself guarantee physical exactly-once effects; restore/resend requires durable idempotence or atomic effect transaction. |
| Progress | Separate guarded contract: actual convergent delivery, local fitting work, availability through retirement and installation, finite offered seal/acquisition, bounded/fair retries if promised, continuing core. Never infer from a successful certificate or safety. |

A defensible shape (notation proposal, not established proof):
- For every admitted configuration c and every allowed concrete trace under safety environment A_safe(c), FixedSafe(P,c), BoundarySafe(D,P,c) and verified realization of A_safe imply prefix-compatibility of any two finite accepted anchored histories, unique logical successor of every sealed boundary, and no accepted post-closure old extension. Induct on first logical divergence, applying active certificate uniqueness or historical closure at that epoch, then deterministic checkpoint/ACT verification. Proof at the level of canonical logical history, not signature-set byte equality.
- Progress is separate: for every stable persistent eligible target and appropriate finite handoff, under **actual** continued phase, fitting-work, data and transport service A_prog, eventual checked progress (or explicitly allowed certified cancellation). For a client add challenge/tip coordination assumption (§6 below). No unconditional infinite churn, fairness among arbitrary requests, availability through arbitrary outages, or migration P→Q.
- For stochastic/cryptographic S, first prove deterministic conditional obligations on good traces, then bound probability that the environment is not good over the stated finite horizon plus computational failure probability. Specify the adversary class and adaptivity, not just a probability over independently drawn sets. Failures of progress premises may safely stall; violation of effective Byzantine/custody assumptions invalidates safety guarantee too.

A finite proof term witnesses actual scoped transitions, not a proof that environmental contracts hold. At most this is a conditional proof scheme; no claim that every P admits D or S.

## 3. Critical counterexample: old signing history survives retirement

**Classification: genuine counterexample to weaker generic lifting, NOT to AX-DC01 Lemma 14 as stated.**

Let n=4, q=3, b=1. A, B, C are honest during the old epoch, D Byzantine. At old slot j:
1. B votes y (one valid vote and lock), while A,C,D actually certify x. No conflicting active-era quorum exists, and ordinary certificate uniqueness holds.
2. Suppose the core permits a correct B to catch up by importing a checked x certificate and advancing without having voted x at j. This can be consistent with ordinary static agreement, checked transfer and honest active service.
3. Later B,C,D certify a seal for the x history. Honest B,C irreversibly retire old signing authority before releasing their seal votes.
4. After closure, unprotected A and already Byzantine D can sign y with their old authority. B's earlier legitimate signed y is still available. {A,B,D} yields an apparent historically valid quorum for y. No signature by retired B or C was newly forged; no second active-era quorum was needed.

Thus single-slot agreement, correct import/export, a terminal seal and post-seal fencing of honest retiring participants do not alone imply *historical verification safety*. Even a perfectly exercised key-erasure implementation cannot erase a signature already published. A verifier accepting old certificates without an additional restriction sees the alternative prefix.

AX-DC01 §18 explicitly forbids catch-up bypass and requires every protected seal voter to advance only through its own matching checked lock/commit; Lemma 14 uses that history. In step 2 above the alleged core violates this invariant, so the example does not refute the specified DC construction. This is exactly why the generic D-interface should expose the historical condition rather than leaving it in a tacit C-specific argument.

Sufficient threshold proof shape: let H be the genuinely protected seal-voter set, |H|≥q−b. Any alternative old quorum intersects H because n−(q−b)<q. At a new old slot H cannot produce new signatures after retirement; at the first historical divergent slot H never released a conflicting signature before retirement, and cannot now forge one. The second clause is indispensable. This proof needs authenticated slot/prior/role/epoch contents and correct lifetime counting of effective authorities. For non-threshold cores require equivalent property of certificate families. Alternative mechanisms may discharge closure (e.g. verifier constrained by independently anchored checkpoint, or a stronger per-slot history/retirement proof), but must establish historical verification soundness, not merely promise fresh keys. Per-slot erasure alone does not automatically erase previously legitimate conflicting signatures either.

## 4. Quorum arithmetic — verified

For symmetric unweighted threshold families, every pair of q-subsets of an n-set intersects in at least max(0,2q−n); a guaranteed nonfaulty overlap for arbitrary b Byzantine identities requires 2q>n+b. To form q without relying on any Byzantine signer or another d distinct unavailable honest signers requires q≤n−b−d. Therefore

    q_min = floor((n+b)/2)+1;
    q_min ≤ n−b−d  iff  n>3b+2d
                                iff  n≥3b+2d+1.

Necessity for this specified worst-case quorum family follows by choosing minimally intersecting subsets and loading their intersection with faulty identities if possible, or by withholding all counted faulty/unavailable participants; not an impossibility result for all consensus protocols. Sufficiency is for quorum **capacity/intersection**, not decision/progress. Honest here means non-equivocating throughout the relevant protected interval, not "currently healthy."

| n | b | d | proposed q (=q_min in all these examples) | min overlap | guaranteed available |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 0 | 3 | 2 | 3 |
| 5 | 1 | 0 | 4 | 3 | 4 |
| 6 | 1 | 1 | 4 | 2 | 4 |
| 7 | 2 | 0 | 5 | 3 | 5 |
| 8 | 1 | 2 | 5 | 2 | 5 |
| 9 | 2 | 1 | 6 | 3 | 6 |
| 11 | 2 | 2 | 7 | 3 | 7 |

Every row checks. For phases with different thresholds q1 and q2 over the *same* configuration and required honest intersection, substitute q1+q2>n+b, and separate each availability condition. Different configurations need not intersect if uniquely certified transfer and historical closure hold. Overlap can help actual transfer, never substitutes for a fence.

Important difference from AX-DC01: q=n−f, DC2 uses epoch-long static F_e and continuing H. With q=n−b fixed there is no guaranteed extra honest outage tolerance (d>0 makes availability inequality fail), even when increasing n. Changing threshold requires rechecking G/S/I, f+1 dissemination, Prev/closure, fold/coalition sizing, locks, authority, client quorum proofs, and local resource/phase assumptions. Do **not** silently substitute q_min in the existing proof or four-validator implementation. Weighted, asymmetric, phase-specific, or domain-dependent failure families need their own intersection/service argument. Distinct d excludes all counted b; counting a failed Byzantine twice is invalid.

## 5. Adversarial quantifiers and selection

### 5.1 Corruption, disclosure, correlation

DC2 assumes a static proof-side fault set *across each active epoch and its handoff*; identities can change in later epochs. This is stronger than "at most b corrupt at any instant." An adversary sequentially compromising A then B then C can retain signatures/keys and assemble a quorum at n=4,b=1 while controlling only one machine at once. This is a **model violation** not a counterexample to DC2. Effective authority includes copied keys and prior adversarial signing power. Specify separate bounds for registration, candidate preflight, reveal, active decisions, retirement, outbox transfer and successor activation; declare the compromise/erasure/rollback model and overlapping windows. A proactive refresh or mobile-adversary construction must prove its own continuity: a merely nominal new epoch key is no defense if copiable old authority survives. Protected old keys are especially essential to Lemma 14.

Specify the adversary's filtration/knowledge before randomness, during candidate-private selection, on public proofs and network exposure, and at votes/seal/ACT. A malicious network observer may learn candidate addresses from traffic before formal announcement. If reveal instantly permits disabling every selected signer before its protected service completes, there is no availability theorem from private selection. Quantify disclosure-to-compromise/disable latency and its relation to guaranteed service windows, disruption replenishment, corruption budget, collateral availability and adversarial communication. Do not assume independence of operators, credentials, infrastructure or routes; one domain shock can remove many honest identities at once and violate d. Even if enough identities are nominally up, partition/capacity may prevent actual timely quorum communications. DC4 requires stronger protected service than ordinary eventual synchrony, and DC5 actual transfers.

### 5.2 Sampling and conditional probability

For fixed eligible identities N, fixed pre-sample adversarial subset M, and exact uniformly sampled n-subset independent of that subset selection, the stated hypergeometric bad-tail is correct:

    Pr[X>b] = sum_{k>b} choose(M,k) choose(N−M,n−k) / choose(N,n).

Sum over feasible k, impossible coefficients zero. This does not apply unchanged to weights, Bernoulli selection, grinding, changing roster, compromised keys detectable only after selection, or future corruption. If a fixed set of unavailable honest identities is also sampled, the joint count is multivariate hypergeometric only under analogous fixed-subset and exact-uniform hypotheses. Correlated or target-dependent failures after disclosure need a separate conditional law/bound. Define Bad_i as the entire failed environment obligation at opportunity i, including effective Byzantine/outage excess and required old/new handoff/availability windows, not just initial selection. Progress premise failures must be distinguished from security premise failures; avoid adding undefined probabilities to deterministic contracts.

Let F_{i−1} be the full relevant preceding history, including outcomes of unsuccessful draws and adaptive decisions. If Pr(Bad_i | F_{i−1})≤ε_i almost surely on each permitted history at a bounded attempt opportunity, then Pr(any Bad_i in 1..E)≤Σ ε_i by conditional expectation and union bound, without independence. Can use the same argument with a bounded stopping time and conditional bounds over all visited opportunities. Include negligible cryptographic failure separately under a computational model. A bound over *accepted* transitions alone is not justified by a bound per attempted sample when acceptance is adversarially selective: e.g. if an attacker may reject good draws and accept only bad ones, the conditional bad probability of an accepted draw can be 1, even though each raw draw has probability ε. Need a certified, bounded, auditable retry/abort policy or analyzed conditional selection law. An unbounded number of independent positive-risk draws has probability approaching 1 of at least one bad draw; without independence, a constant nonzero per-draw upper bound still supplies no infinite-horizon guarantee. Do not choose N,n or risk target without actual deployment assumptions.

### 5.3 Roster agreement and grinding

A correct VRF proof is eligibility relative to a specific key, seed, role and policy, not readiness or honesty. Algorand §5's binomial weighted mechanism does not give a fixed exact-n identity set. Self-selected committee size can be too small or too large; receiver-local truncation under message delays yields conflicting rosters. Need independently committed membership population and registration before challenge; immutable seed/round/role/epoch; unbiased or bounded-bias sampling mechanism including seed-selection and withheld-reveal behavior; agreed finite roster, no duplicate authority or representation ambiguity; actual admitted proof of readiness separate from selection. Candidate keys under common control and multiple weights must be counted under an explicit Sybil/governance model. Do not deploy until stated adversary model covers timing.

## 6. Handoff and client: adverse traces and obligations

| Case | Result / classification | Required treatment |
|---|---|---|
| First honest RetireVote, no seal cert | Partial retirement may permanently remove quorum capacity if remaining honest work cannot fit or deliver, e.g. n4 b1, another honest unavailable; safe stall, not violation if DC4/5 false. | Define pending partial state; no timeout unlock or reissue of old authority. Partial retirement must be recoverable only through actually available durable prior outbox or separately certified mechanism. |
| Crash around retirement | Release-before-erasure permits old key equivocation after later compromise; erase-before-durable-publication/retention may lose the indispensable seal vote. | Implement DC1 as genuinely crash-consistent protected transition plus durable signed outbox and checkpoint, retry exact presigned bytes only. Prove anti-rollback and effect/custody atomicity. These are implementation/refinement obligations, not magic atomic rho terms. |
| Valid old seal, successor cannot install or attest | No new ACT, old authority closed, safe unavailable gap. | Prove old data service through actual successor installation and readiness. No revival or activation of an unapproved reserve by timeout. A certified recovery path requires preauthorized unique continuation and same prefix/effects/security. |
| Competing warm plans, stale ACKs, duplicates | Preparation != authority. Two different successor plans cannot both certify one old terminal position given strict lock/active safety and historical closure. Conflicting premature locks may stall; ordinary ES alone is not DC4. | Scope ACK by old seal/snapshot, prospective descriptor/role, invocation, purpose; one-shot acquisition/activation and idempotent retry, no premature active votes. Preparatory readiness cannot count as final ACT. |
| Missing checkpoint bytes / data corruption | Authentic hash proves equality if bytes supplied; not availability. A q readiness certificate does not guarantee future availability. | Exact independently expected commitment and checked parse/state/effect import; actual authenticated retrieval and durable retention, relay cannot grant voting power. Maintain data availability through recovery/client interval explicitly. |
| Delayed old/partial client history | Historical MEM is not present authority; delayed LIVE may attest an interval before retirement. A POP from malicious member proves possession only. | Nonce unpredictable, fresh and session-/role-/configuration-/purpose-bound; no reuse/preplay; independent anchor and History validation. Return verified-as-of/unknown, not latest or honest. |
| Post-seal fresh old LIVE or equivocation | Under DC1/2 and Lemma14 protected quorum intersection, new old q proof impossible for challenge generated after seal; accumulating signatures from an earlier nonce interval cannot upgrade to latest state. | Client challenge lifecycle and actual signature events; if keys copied or nonce predictable, premise violation. |
| Malformed/wrong-scope | Invalidity must not consume unrelated prospective job or legitimate grant; replay or cross-epoch transplant must not create authority. | Check independent expected schema, domain, epoch, prior, role, index, content/codec, signer set, nonce and guard; finite size/admission resource limits, invalid-first-then-valid and duplicate tests, not fabricated successful transition. |

**Client progress gap (revise).** AX-DC01 DC6 in §14 assumes an authentic history/checkpoint source and service of eligible challenges. §16 LIVE requires q matching attestations at the *same* tip and configuration, not merely q well-formed signatures. Under continuous checked journal advances, independently serviced eligible challenges can receive honest responses at incompatible certified tips (or across retirement), even with meaningful service and no forged signature. Example q3, A,B,C respond to the same fresh nonce on consecutive distinct tips; Byzantine D withholds. Repeated unconstrained advances can sustain the pattern. No same-tip q is obtained. This is not a counterexample to Lemma16 soundness; if the advertised progress theorem includes LIVE completion under just DC6, the premise needs strengthening. Provide a finite protected common-tip challenge service condition, or prove a compatible-prefix attestation construction with a carefully weaker conclusion. In particular, no globally latest knowledge follows merely from quorum signatures or an authenticated checkpoint. If DC6 was intended to include actual compatible quorum service, spell the requirement out and avoid circularity (a delivery/processing premise, not “certificate eventually exists”).

**DC-specific proof check.** §§17–19: exclusive votes and f+1 authenticated chain phases with actual dissemination/validation, deterministic finite set selection, aligned bounded local work and service, q votes and irreversibility; DC4 is substantive and may require very large finite service bounds with equivocation. Lemma12 conditions do not follow from ordinary ES. Lemma13 and Lemma14 relative proofs look defensible under declared transitions; Lemma15 induction useful. §19 stable-target progress is conditional; f>1 fixed faulty-anchor bound remains open as acknowledged, no generic AP or churn theorem. DC5 must independently supply exact bytes and actual fetch/install/outbox service rather than infer availability from a certificate. No proof obligation here requires changing C.

## 7. Proof/term interface and compactness

Keep L/D/K plus finite typed C as ground case, with indexed families for immutable c and history position; no automatic casts between configurations or P/Q cores. Generic certificate checks can be pure, finite and reusable; live ownership and authorization are linear operational resources. Specify each rule's independent expected index and actual event:
- ADM and PLAN: check roster/policy/configuration and plan bound to certified current prefix; produce non-active candidate evidence, not authority from arbitrary input or an observer.
- COMMIT and SEAL: checked independently sourced certificate with exact prior and content, plus unique live terminal slot and actual protected vote/retire transition; reusable sealed evidence distinct from spent authority.
- Export/Install: verify actual bytes with expected digest and core-interface state/effect witness; produce scoped install evidence only after actual check. Wrong data, stale scope, insufficient threshold, resource nonfit, unavailability and pending are distinct.
- ACT: checked old seal plus actual successor install/READY evidence and unique local activation capability consumes one-shot pending state; only then ordinary epoch-scoped process starts. A reusable ACT certificate can be verified by many clients; not reusable authorization to duplicate effects.
- MEM/POP/LIVE: independently trusted history, exact membership/role, session challenge, actual permitted live response and nonce lifecycle; scoped quorum must be constructed from observed actual payloads, not generated by proof search as an oracle.

Curry–Howard objective: finite derivation witnesses and typed rho orchestration with actual joins, checks, authoritative capability consumption, and side effects. A typed term must not claim external crypto/security/fault/service hypotheses are proved by DDL. A future proof should show preservation/refinement of the relevant allowed transition system, plus resource-sensitive/fitting evaluation under separately proved service. Rho linearity of a buffered token is not durable key erasure or anti-rollback without trusted effects.

Constructive compactness: distinguish (i) existence of finite witnesses in a good configuration; (ii) actual constructive acquisition given available data and service; (iii) sustainable repeatable service under changes. Finite validated history composition by induction is reasonable; neither current finite fixture/allowance nor compactness of each fixed configuration gives a uniform finite subcover over infinite dynamic histories. Need topology/cover, constructive extraction assumptions and adversarially protected access before any general compactness theorem. Adaptive denial can destroy access to witnesses that exist mathematically.

## 8. Accept / revise / reject ledger

| ID | Disposition | Matter |
|---|---|---|
| IR-DC-01 | ACCEPT direction | P/D/S relative factorization, independent trust anchor, proof/authority separation, AX-DC01 first worked case. |
| IR-DC-02 | ACCEPT arithmetic | Exact unweighted threshold feasibility and table; scope to worst-case symmetric quorums; no universal lower bound. |
| IR-DC-03 | REVISE before theorem | Explicit historical signing-prefix compatibility and post-retirement verifier safety; counterexample §3 to weaker core interface. |
| IR-DC-04 | REVISE | State partial retirement, crash/rollback/outbox and post-seal pending recovery as actual transitions/contracts; do not assume inevitable ACT. |
| IR-DC-05 | REVISE | Explicit client LIVE compatible-tip service for progress; preserve interval-only soundness. Distinguish stale evidence and future authority. |
| IR-DC-06 | REVISE | Define adversary filtration, effective authority window, disclosure/disruption and common-control/correlation; bound all attempts plus actual handoff service, not just draw. |
| IR-DC-07 | ACCEPT conditional math / REVISE implementation | Hypergeometric and finite-horizon union bound given exact assumptions; prove roster/selection/retry agreement and environmental realization; no risk figures now. |
| IR-DC-08 | REJECT claims | Arbitrary static core lifting, instantaneous mobile-b guarantee, VRF = honesty, unconditional liveness, universal quorum bound or uniform compactness over infinite histories. No such conclusions authorized. |
| IR-DC-09 | OPEN future proof | Generic typed rules and actual term soundness/refinement, computational security, protected custody, separate b,d expansion, generic migration and recurrent progress. Not R06 exit tasks. |

**Recommendation to Manager:** commission the narrower abstract interface and proof decomposition with the two precise repairs (IR-DC-03 and 05) as first-class obligations; choose a deterministic admitted roster policy as baseline, then give an explicitly quantified stochastic/adaptive S theorem. Do not adopt a production VRF, dynamic roster or recovery mechanism at this stage. No D/S implementation dispatch, repository change, or C/R06 gate change. Independent review of later exact generic theorem and term assignment remains necessary.
