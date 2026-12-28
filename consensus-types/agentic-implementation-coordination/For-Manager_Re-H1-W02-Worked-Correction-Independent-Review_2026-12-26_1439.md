# For: Manager — Re: H1-W02 worked correction, evidence separation and independent review

**From:** Independent Reviewer, via Meredith  
**Issued:** 2026-12-26 14:39 PST  
**Evidence:** exact 12-page supplied H1-W02 PDF, SHA-256 71b49f3e7b5a89a47ec3ce606b8a6c9f1afaf200f19dbe5a1fe4cc4586bad962; read with exact reviewed W01 and IR 14:09.  
**Scope:** Conditional mathematical proof and restricted macro-level term assignment; private T01/P0-A. No production selection or dispatch.

## 1. Disposition and important further result

**W02 resolves the substantive W01 proof/term findings at the intended restricted macro abstraction, subject to one narrow retained-reference/cancellation binding and the guard precisions in §4.** The mathematical V/C/R separation is correct. I recommend acceptance of the conditional mathematical results and the worked proof-structure compilation; record the precise local ownership interpretations rather than initiating another broad proof revision. This does not certify native rho execution or ordinary M05.

**New independent consequence:** C and R have distinct *future causal* implications. With the exact n=4, f≤1, Prev and reflexive AP of W02:

- A C pack forces **every** sufficiently deep valid body to observe its selected anchor; its threshold is computable from the three actual approvers.
- Furthermore C alone forces all sufficiently deep valid bodies to **ratify** that anchor, with an explicit depth bound only three beyond the greatest approver depth, even when the anchor author is Byzantine. Thus R is not necessary merely for eventual later ratification.
- R forces every body beyond the greatest ratifier depth to carry **the very same full approval pack** in its causal closure. That is a stricter, independently extractable evidence-persistence theorem; C does not guarantee that particular pack ever becomes universally carried.

These are theorems about logical depth, not deadlines or actual receipt of future bodies. They need neither S nor a runtime fault-set oracle. This is a substantive reason to distinguish the coalition proof types, rather than assume nested SR is essential to basic consensus. I supply proof and distinguishing control below.

## 2. Independent assessment of W02 §§1–2

**Theorem 1:** correct conditional on each profile's own actual G+S service/fit contract. G1 obtains the honest designated anchor for V, G2 the approving pack for C, and G2 applied twice the R pack. The min(J) equality fixes W01 Lemma 4. Finite fair scanning of a stable target, pin retention, cap growth, S's common-set/receipt proof and fair serial issue give recurrence and causal inclusion in all three variants. The proofs of the basic log require neither C nor R. Shared selection mechanism does not mean identical physical bounds. Exact X/profile binding prevents interchange of receipts.

**Theorem 2:** correct. Two positive C packs for incomparable b,b′ of the same author have tags J,K with |J∩K|≥2, hence an honest common approver author. Its actual approving bodies a,a′ lie on one chain, possibly equal. The later closure contains the earlier target as well as the later target; its AP predicate prohibits their incomparability. R projects C by exact reconstruction. This proof is independent of S timing. I independently checked all 64 single-fault/triple-pair choices. The V control with A0 and A′1 on A′0,B0,C0 is valid: F can supply sole cap-admitted manifests at two polls while all honest scanning is finitely delayed. Neither S nor Prev requires the independently valid F anchors to be comparable.

For R there are ≥2 actual honest ratifier authors with the entire approval pack in each immutable closure; for C the A-silent first-layer example has only reflexive B0 plus at most one further approving author per body closure, hence no ratifier yet. Both are valid separating prefixes extendible with fair service. **C excludes same-author forks among selected anchors only.** Other F forks may still appear in the simple log through other anchors. This domain requirement is useful if selected anchors are author-specific commitments/checkpoints, not a substitute for transaction-level or entire-log fork exclusion.

The finite family is a positive tagged evidence search, not an arbitrary-cover theorem; V requires no approval of the tag's members. Treat any minimality count as restricted to the specific family. W02 appropriately fixes AW as effective atomic construction and retains the full Q domains, independent AV and transitive typed evidence DAG.

## 3. Additional exact theorem: what the coalition witnesses buy

Use W02's authenticated valid graph, H's unique chain, Prev for **all** nonroots, and reflexive AP. For an actual positive C pack let A_b={a_j:j∈J}, M=max_j depth(a_j), and E_C=⋃_j C(a_j). For an R pack write N=max_i depth(c_i). All maxima are obtained from finite checked data. The following quantifies over actual valid bodies y in the same admissible run; a deeper body need not be created later in wall-clock time than a local selection.

### C-persistence lemma

For every valid y with depth(y)>M, b∈C(y). Moreover:

    depth(y) ≥ M+2  and author(b) honest  ⇒ RatAt(y,b);
    depth(y) ≥ M+3                          ⇒ RatAt(y,b) for any author(b).

Proof of observation: at least two distinct a_j authors are honest. Any depth-d body with d>M has at least three distinct direct previous-depth parent authors; these intersect the ≥2 honest approver authors. Such a parent's depth d−1≥M is at least the depth of that author's a_j. The authentic H chain includes a_j, which approves and thus contains b.

If author(b) is honest, every body of depth>M observes and approves b (no authentic fork of b). At d≥M+2 the three previous-depth parents themselves give the three approving authors in C(y).

If author(b)=F's sole identity, J includes that author by the tag equality; the other two J approvers are honest. Consider d≥M+3.
1. If all previous-depth parent authors of y are H, they include both honest approver chains through a_j. Their closures contain b itself, which independently valid reflexively approves itself. The two H approvers and b give three distinct approving authors in C(y).
2. Otherwise take the immediately preceding-depth F parent z. By observation z contains b. Because z is by b's author, validity/recursive own-chain consistency means *all* that author's bodies in C(z) compare with b. The q distinct previous-depth parents of z have depth d−2>M; each contains b and, within C(z), has no b-incomparable body. Thus these parents approve b, giving an actual three-author pack inside C(z)⊆C(y).

Therefore RatAt(y,b) holds under the exact W02 definition Co ApprBy(C(y),b). This proof uses reflexive AP(b,b) in the first faulty-author case; it is not a statement for a strict nonreflexive approval variant. A caller need not know which case applies: the conservative M+3 bound is public, and finite search/checking inside actual C(y) constructs the same indexed positive Co proof. Do not infer that y itself approves b or that its outer SR/finalization is already visible in a local view.

### R-persistence lemma (exact pack)

For every valid y with depth(y)>N,

    E_C ⊆ C(y), hence RatAt(y,b) with the exact given A_b.

Proof: at least two of the c_i are honest-authored. A Prev quorum at d−1≥N intersects those authors. Its corresponding actual H parent contains that c_i by the unique chain; every given a_j and its closure are contained therein. This is a proof about the *specific* verified approval pack, not just existence of some later approving quorum. It does not imply that all outer c_i or all E_R are in C(y), or that the whole R proof can be cast into another context. Construct the inner proof at h_y using actual COf/Child and membership checks, reconstructing the APBY leaves.

This sharpens W02's ancestry-redundancy distinction. C propagates selected anchors (including faulty ones) and guarantees future ratification at a manifest-calculated bound, without trusting future graph timing. R propagates the exact approval evidence and its provenance through any valid deeper cut; it supplies the actual H-authored carriers already at selection. N may exceed M substantially: there is **no universal cheaper/earlier ratification claim for R**. G remains necessary for actual future depth/availability, and S for common selection/receipt.

### Distinguishing control: C alone does not force ratification at M+2

Let F=A; use A0 and A′0 incomparable roots, with honest roots B0,C0,D0. The following finite graph passes every independently checked Prev and recursive per-author chain condition. All H creations can obey the actual max-representative rule (receive the parent closures shown before creation, defer other H publications finitely).

| Body | Actual direct parents |
|---|---|
| A1 | A0,B0,C0 |
| A′1 | A′0,B0,D0 |
| B1,C1 | A0,B0,C0 each |
| D1 | B0,C0,D0 |
| A2 | A1,B1,D1 |
| B2,D2 | A′1,B1,C0,D1 each |
| D3 | A2,B2,C0,D2 |

C-only pack: anchor A0, tag ABC, approvers A1,B1,C1, all approve; M=1. A can offer this exact C manifest at a fitting poll, obtaining selection before D3; no graph-store insertion follows from independent S journal validation. B,D reach B2,D2 using the valid A′1 fork; C1 acceptance at B,D can be finitely delayed. D3 has q previous-depth parents A2,B2,D2 and lower C0. It observes A0 but its approving-author set for A0 is exactly {A,B}: D3, B2, D2 have both A0 and A′0, D1 has no A0, C1 is absent. Thus depth(D3)=M+2 and RatAt(D3,A0) fails. This is not a contradiction of C-persistence at M+3. Continue all honest service afterward. The checked finite graph includes the lower-depth C0 required by actual representative selection.

Also, C need not ever force the *exact chosen pack* into all later closures: use the same A1/B1/C1 approval pack, but A withholds A1 from G and offers it only via S's separate journal, then is silent. The honest B1,C1 depend on A0 but not A1. H can progress indefinitely with H-only depth quorums; no G publication contains A1. C has selected valid evidence, future H ratification can hold via different approvers, yet A1 need never appear in future graph closures. R rules this out for its approved pack using its actual two-or-more H carriers. This is a meaningful extra contract if graph-preserved certificate provenance/redundancy is required; it is not needed for the agreed closure log. V by contrast can select a wholly F-only valid branch via S with no guarantee that later G bodies observe it.

## 4. W01 term findings: review of the revised guards

| Finding | W02 disposition |
|---|---|
| R1 Stable target | Resolved: explicit Stable-Acquire and cancellation-aware composed progress. |
| R2 Reordered local target notifications | Resolved by strictly advancing authenticated watermark and actual generation/request bindings. |
| R3 Nested proof assignment | Resolved at restricted macro scale: actual Child-specific inner All/One, dependent RatBy verify, outer All/One; separate valid/failure results. |
| R4 Capability ownership and failures | Main defect resolved by linear halves, Move and terminal registry. Precisely distinguish local retirement mark from generation advance; see below. |
| R5 Bounded selector ingress/indexed observer | Correct bounded descriptor approach and receipt guard; make pin retention transfer explicit. Indexed emit, not arbitrary receive, is now exact. |

**Registry.** The single-token transition algebra preserves at-most-one terminal result: pending permit can be spent by exactly one active valid proposal or retired close, never both. A mark prevents allocation/completion at that registry; late/duplicate/wrong-type proposals cannot consume a second permit. I independently enumerated 46,656 six-operation single-slot scenarios (mark, Ok, refuse, close, wrong scope, consume), checking permit/result/consumption invariants. This models the guarded registry, not arbitrary native rho scheduling or cross-registry implementation. Keep PendingExact as an independently checked typed-result/authorized-producer guard, not a check of a raw R.type label. For unused v_i or retirement-before-allocation, use a registered sink or don't allocate and don't leave a receiving capability; close of an already terminal slot must be inert.

With independent invocations, `retire(w.g)` at Scan and a registry's local Retire transition are distinct actual events unless there is an explicitly shared atomic mark. If the notice is delayed, an old-scope valid Ok may have been deposited after Scan advanced but before the invocation received the mark. It never authorizes a new pin: actual live generation and job-mode check at every consumer is mandatory, and retirement notice must eventually drain pending slots. Define generation advance as closing further starts/pins in that generation immediately at the owner; close invocation registries by actual scoped notices; already-deposited outcomes are inert. Claim no new Ok *after that registry's mark* and no stale authority *after owner advance*, not simultaneous remote cancellation. This is consistent with W02's existing prose. No new service bound.

**Remaining binding — pin retention (p. 7–8).** The phrase retained in the pin store "until acknowledged or checked advancement" is dangerous with a reference-only latch. A literal release-on-ack reading allows each H scanner to produce a large finite m, send descriptor, receive ack and delete m. At over-cap WAIT the selectors retain only references. When usable cap grows, checkedFetchOffer cannot fetch the data. Scanners now Pinned, so no live replacement; G and S may continue empty forever. This is not a counterexample to the intended immutable-retained-reference contract; it shows precisely what the ACK must mean.

Make ACK transfer or establish an actual retention lease to the selector on the same immutable content, never delete the last content reference. Hold through WAIT and frozen in-flight poll references until checked target advance and all authorized uses complete. Reject stale descriptors without deleting a live reference. The protected cap-fitting fetch/check/dispatch consumes actual retained content, not a successful lookup oracle. Exact current target + pin/request identity determines ack kind; a duplicate of an already-latched reference may return matching AcceptedPin, but stale/refused acknowledgement cannot enter Pinned. Scanner release of its own lease is harmless only while selector lease remains. This is a narrow spelling of existing FitAndPin, not new network synchrony.

**Mode/fit guards.** Interpret callbacks as one-shot active-mode transitions, not merely equal λ. In particular Checking(proofInv)→Packaging(packInv) consumes the proof result; PackageReady requires actual active packaging invocation and advances exactly once to PinPending(pinId); only matching accepted ack reaches Pinned. Refused/Retired return to saved cursor or terminal retirement. No duplicate can restart a scan or rewind Pinned. If last tuple is a candidate, checking takes precedence over snapshot-exhausted reset. Transient resource refusal on valid support must retry the required logical finite work (e.g. retain that snapshot/tuple) under G's stated eventual-fit premise, not change invocation IDs endlessly and infer service from fairness of each single attempt. These are local guard precisions; stable-target finite search proof then survives.

**Phase open.** Within-poll early staging and receiptGuard after own vote/drain solve the prior countercontrols. For early next-poll arrivals, use the prospective exact (e+1,r′,a′) computed from the local checked commit/WAIT *before* next poll entry; under S all H have that completed record before earliest next start. Do not test only the still-frozen current binding or infer a new target from a packet. Stage within expected bounded lanes, then drain at local open. No late single additions. This is the intended W01/W02 early-staging rule. The worked e=0 WAIT, e=1 early origin/relay/vote, guarded commit and index-0 issue is a valid relative macro reduction (finite delay permits C,D scanners still incomplete). It does not claim arbitrary consumption in causal order.

## 5. Scientific recommendation

**Choose the required evidence property before generalizing.** V suffices if the sole goal is the independently valid causal-closure log. I prefer C as the research comparison if per-author selected-anchor fork exclusion and bounded-depth causal persistence are meaningful to Meredith's intended applications. The new lemma shows C even suffices for eventual graph ratification at a checked depth bound; do not retain R just because it resembles source CM. R is justified only if the exact approval-pack preservation in later causal graphs, or already-created distinct H carriers, is a desired contract. Neither variant guarantees no F fork anywhere in the log. No timing, throughput or storage advantage has been measured.

This is now a convincing conditional **methodology case study**, with a finite indexed coalition proof compiled into distinct acquisition terms and a separately explicit operational realization. Its strongest new observation is the graded evidence/graph-persistence theorem above, not arbitrary topological compactness or extraction of consensus from object logic alone. Recommend recording the narrow lease and guard interpretations in the next receipt, without another general review; the restricted mathematical macro result is ready on that basis. Formal native elaboration, proof checker, physical fit, eventual synchronizer and full original M05 remain open. Preserve COM-02, SRC-06, Q2.2 and exact historical adverse records. No selected production profile or new Dev work implied.

**Custody/executed work:** all 12 supplied W02 pages read; compared W01 SHA-256 8caab89243099691dee8159862e11c230e7748ab675c8441aab13ba60b8edaa3 and IR 14:09 hash d0b3992452a7d6d22ebb87c75ed160cf3a3914333496ba383b84143f53a56070, both verified locally. Independently ran triple-pair intersections, the exact C-vs-later-ratification graph/ancestor/parent checks, and abstract single-registry finite sequences. Other proofs/countercontrols are analytical. Did not inspect or execute Manager's companion source ZIP, run a rho VM, formal proof kernel, timed adversarial scheduler, cryptography, physical measurements or project changes. The persistence lemmas and distinguishing graph are new independent mathematical conclusions; guard/lease clarifications are proposed, not enacted.
