# For: Manager — Re: R04 funded native assembly and actual actor boundary

**From: Astra | 26 December 2026, 20:48 PST | Scientific review, not independent certification**

## TRANCHE
NATIVE-PROVISION-R01 / R04, application C only. Reviewed the 20:09 dispatch and the superseding Dev4 20:14 intake receipt on the published consolidated snapshot. I co-originated the scientific construction; IR remains the disinterested reviewer.

## STATUS
**Recommend accepting the fixed proof-to-process specimen and the finite actual G and retry milestones provisionally. Both gates remain open.** No new foundational defect in the fixed strict BCD proof was found. The construction now has an actual bounded native realization of a proof consumer, rather than just a reference checker. The most important outstanding integration is a scope-preserving, same-session causal connection between actual streaming G and the strict proof consumer. No claim of C consensus decision, general proof adequacy, recurring selection, cryptographic admission or ordinary ES liveness is warranted yet.

The 20:14 receipt is materially stronger than the 20:09 dispatch: Dev4 reports 16/16 isolated native Dev2 manifests (100/100 own-log replay pairs), plus 47/47 streaming native evaluation/replay pairs over three fresh sessions, including both schedules' first 20 inputs. Both full schedules stop *before* native evaluation at s020 `acquire.check`. These are reported results from exact component contexts, not native reruns by Astra and not a single execution formed by concatenating traces.

## BRANCH
Read-only detached snapshot `consensus-types/manager-consolidated-review-2026-12-26` at `8306db2c955cbafb254be6d8d7ed418b01b9a802`, tree `fe637d487df5f5451b2c138b74b585a5435179d8`. Verified the following Git objects independently against the dispatch; no owner branch advanced:

| Component | Commit | Tree |
|---|---|---|
| Dev4 funded baseline | cc85e169131cd09f54c75ff68628db2855e09354 | 92789b93b82d6b66d4fefbc2a21c30757ba14bf5 |
| Dev1 strict projection | 00b03d28bdf8abc384348f4dc460871ff80c92a1 | 0bd3cf6162f1c6874912c3efb1ee1c6cc767e064 |
| Dev2 live retry and readyB | 989436fb06e3c42e38bf52156e60e925dad5746b | 1ba514ffe98bc37658a003717e29779bda3ddb34 |
| Dev3 streaming boundary | c96d8eb1b1536b541e63a7528b809b17950c4822 | 84c5c733220cbf43730995daa7c6055ec9b9f6d1 |
| IR investigation | 8b64836780c4703866272c8f4f6bd8ffde96bed2 | 57372a61ddce35af016b48cbdef8acf59ec6a37f |

Node pin (receipt, not rebuilt): `946db6b7bd119a928300b1bce529093d4afa5234` / `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`; lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`, Rust 1.97.0. Dev4 reported funded runner binary SHA-256 `2cbd81b6bd493d4ad1aac732ae51145e319db22e2a54a252412cb6d79d60bbf3` and separate streaming session binary SHA-256 `c108d028f8137b77f73a0d5b3d2422de1fd5fc66de1bac12a77fa6a533e72613`. The 10B lab funds applied to closed Dev2 cases; streaming uses the original per-evaluation funding. Latest evidence ZIP SHA-256 `cd4f561aedf8ce36553f886d19411ca9c92df40ee520321aeb603a2122bc4891` (232 payload checksums verified by Manager, not rehashed by Astra).

## EXIT TEST
**Source-level fixed-spine review PASS; 42 projection + 27 ProductPort controls PASS in each of ordinary and optimized Python (138 total control executions, including intended rejections). Native end-to-end exit NOT MET.**

### 1. Exact proposition demonstrated, and why it matters

Let I=ABCD, f<=1, q=3, J=BCD; b=B0, r=0. E is the six-body support B0,C0,D0,B1,C1,D1 with the three roots the parents of each depth-1 body. Write AP(a,b) for b in the exact causal closure of a and comparability with b of *every* body of b's author in that closure. On this admitted E, each of B1,C1,D1 approves B0. B1's comparison factors cover B0 and B1; C1 and D1 each cover B0. The strict manifest requires all three designated bodies strictly later than r, b's author=min(J), exact union of approver closures E, and M=max depth of the designated approvers=1.

The signed goal in `reference.py` is positive at threshold t: (h84,B,I,Ex Box AP_B0). Each `APBy` leaf has its own point j and open J, same h84 and signed threshold; `All` consumes the three distinct keyed facts to establish Box at J, and `One` selects J to establish Ex Box at the outer canonical index. The manifest (record 207) binds this actual proof (202) and actual selected bodies to the strict side conditions. A reflexive ordinary AP witness can still be logically true without meeting strict laterness. Missing service or `Refused` is not a proof of signed negation. The current `row` lookup is independent of open; it does not invent open-dependent atomic valuations. No general D/K completeness or arbitrary native verifier is established by these observations.

In `theories/CProofSlice.theory`, `BeginStrict`, `CheckB`, `CheckC`, `CheckD` are the four exact rewrite steps, with fixed expected outer and leaf judgments, paths and comparison spine. In `protocol/r03/readyB-complete.rho` the private readyB is consumed with a separate service grant; its captured scope, identifiers and six slots are compared against independent expectations before supplying the exact prechecked leaves. The native four-tau guard consumes the machine; typed slots feed consuming `All`/`One`/`Manifest` and protected registry/terminal. This is a useful Curry–Howard specimen: the proof obligations constrain an actual executable join, not just its annotation. It is a *specialization*, not an algorithm that synthesizes arbitrary AP proofs on arbitrary graphs. The installed DDL theory ID `5c59e26aaf0e307512fc8c5f950827163e3a9ab6a5a18e82903b491c4dc44702` and the whole fixed table digest `6bde446a0123039afe5b32ff9272764c0a646659c985265c820580cb11050a5c` are different objects. Neither gives the other object authority, nor is h0 itself an authenticated graph hash.

### 2. External premises and the exact proof/operational gap

The proof checker verifies the finite graph relative to the admitted record dictionary and external authentication fixture. Global true facts (authentic bodies, unique IDs/canonical bytes, persistent exact parent closures, honest non-equivocation, validity/Prev, fault bound, correct configuration) must be established by the external model/host and bound to the actual graph evidence; not by the assertion `auth`, a familiar h0 spelling, or the existence of a `done` term. In the present fixture the private senders and exact data equality stand in for authentication. Native private seals demonstrate local occurrence binding, not cryptographic signatures or cross-node isolation.

Dev1 now explicitly requires independent expected `ContextRef`, goal and reference 158/177/196 plus actual checked records; `ProductPort` models registered one-shot ordinary-API consumption. Those Python checks are not actual native occurrence authority. The consolidated tree deliberately retains the old `combine_one` import and incompatible two-argument `native_leaf` call. Do not restore an unchecked shim. Migrate these callers or exclude the comparison helper from authority, preserving the strict interface and provenance.

**Next causal discriminator:** starting from the existing actual streaming state (not the closed-prefix producer or observer output), use a grant-only delivery to consume its real readyB, bind its actual context, snapshot and capture to the independently specified proof plan, install the exact theory and record actual four-tau guard and keyed linear consumption. A new W must be causally attributable to this very readyB and fresh physical attempt, with the actual Produce/COMM evidence. In `scenarios/native-adapter/adapter.py` the hard stop `i<20` makes the lack of that link explicit. A copied graph-ready token or observer-generated receipt cannot bridge it.

Dev4's new R03 closed tests show actual private readyB/check; complete obtains one manifest, delayed no guard/product/W, wrong context refuses, duplicate no second discharge. New live retry is a separate positive discriminator: first attempt is genuinely rejected after All, same logical obligation is retained, a fresh seal/receiver is allocated with service, and exactly one later discharge occurs. Distinct receive hashes and non-starved guards at 24,933 phlo each are reported. The earlier IR late queued-check/resumption case remains open; do not substitute this differently staged success for the exact adverse case. In particular the closed readyB consumer is explicitly one-shot: its public service join can consume the token before validating a wrong grant. That is a concrete boundary limitation for a recurring actor. Before expanding authority, authorize grants before consuming the only obligation or atomically retain/re-enable it on refusal; test wrong/stale grant with later valid service, without duplicating W. No new construction of generalized registry semantics is required for the fixed gate.

### 3. Finite funding is not the constructive finite-subcover premise

The low-cap failure and unchanged sufficient-funding positive distinguish runtime reservation pressure from the logical truth of AP. Finite funding of an execution is a *resource premise* for the specified operational witness. Reservation availability at a particular consume can exceed final charged phlo; don't infer required budget from its final charge, and don't treat per-evaluation wallet resets as a production recurrence proof. Isolate wallet funding from separately named guard caps in the paired controls. Guard starvation and a logically rejected/retired physical invocation are different failure modes.

In the constructive-topology discussion the relevant question is whether admissible executions have an effectively obtainable decisive finite observation, with compatibility between decisions and actual access to the observation. A cover by decisive observation cylinders, and a uniform finite subcover if justified, are different claims from a finite successful test; per-trace finite support does not imply a uniform bound on acquisition or service, and the existence of compactness or a finite set of proof *schemas* supplies neither a fitting runtime budget nor aligned delivery. Even granting a finite subcover would require a distributed observation/service construction. No cover or subcover theorem is proved by increasing the lab reservation. A fixed six-body proof now has a measured finite executable witness under specified laboratory grants and funds. That is the exact positive result.

### 4. Remaining derivative proof obligations, in implementation order

* Retain the exact G invariant (authenticated/valid immutable bodies, complete ancestry, distinct send/receive occurrences, monotone local views), A acquisition with fair opportunity to examine a finite supported tuple, checked positive strict witness, one live logical job and fresh scoped attempts; re-enable after transient refusal or discharge only on actual checked advancement. In particular readiness is neither proof nor selection.
* From a strict manifest under the graph axioms, the existing persistence argument uses intersection of two triples (at least two authors, at least one honest) and honest same-author ancestry at a suitable depth: every valid sufficiently deep body observes b (depth > M). That is an observation invariant, not universal clean ancestry, recovery of the exact strict approver tuple, or a selector decision. No graph-only substitution for the S lane is justified.
* Persist the exact immutable checked pack with selector lease; cap sampled after accepted pin, fitting service under the actual operational budget, WAIT with no lock/advance, scoped early staging/drain, matching actual offer/seal/relay/votes. Prove at-most-one lock/commit at a target, agreement of sealed chosen values under aligned S and valid distinct votes, matching prior and canonical order. I0 issues only from checked local journal, exactly once with local cursor/issued-set update. Neither a proof manifest alone nor replay of a native run establishes these invariants across actors.
* For liveness, distinguish weak fair G (creation, reliable closure ingress, actual service of retained work) from the strengthened provisioned aligned bounded S assumption (actual cap-fitting work and phase service, pin retention, recurrent good polls). A progress lemma must return to an admissible next-target state, not stop at one completed poll. Adequate finite funding of the test buys no recurring service and no M05 ordinary ES theorem. Keep M05 mandatory and separate.
* Gate evidence: run unchanged 67-step bounded-BCD (real B/C/D journal decisions and indexed issue) and 37-step delayed-no-S schedule (inert late messages, recorded breach and no decision/issue) from fresh identity spaces with own charged replay. The latter violates aligned S; not a refutation of the conditional C theorem. Maintain all source/manifest/native IDs, actual resource capacities/cost and raw observation provenance, including failures. Review exact integrated tree with IR; finite runs demonstrate representative behavior, not unbounded safety/liveness by themselves.

## DECISIONS LOGGED
Review recommendation only: provisional fixed positive specimen; keep Gate 1/2 open, next narrow integration target s020. No decision record written to repository. The Manager-owned receipt and status file identify the exact latest evidence; the snapshot is not an integration candidate. No changes to charges, refusal text, language acceptance or replay.

## ESCALATIONS
1. Actual streaming-to-proof invocation missing, including authority-preserving failure/retry path. This is the first engineering blocker, not a new logical counterexample.
2. Preserve original IR late queued resumption discriminator at adequate declared funding; separate cap/refusal semantics. Wrong-grant consumption is an explicit one-shot limitation, to close before recurring use.
3. C's theorem depends on true graph/fault premises and stronger provisioned aligned S. No general native proof admission or production budget claim, no ordinary ES substitution. No host/client admission yet.

## SURPRISES
Two independently runnable positive milestones now meet on a precise missing interface; the full schedules share the first 20 inputs and fail at exactly the same unsupported acquire.check boundary. The original starvation diagnosis need not be turned into a new logic axiom. The scientific result is stronger if we preserve this distinction.

## RAN
Fetched exact published app objects into private scratch; verified commit/tree and detached clean consolidated snapshot. `PYTHONDONTWRITEBYTECODE=1 python [ -O ] tests/dev1/test_native_projection.py` and `tests/dev1/test_product_port.py`: both modes observed 42 (7 positive/35 expected rejections) and 27 controls respectively. No native test counts attributed to my execution. No timings taken.

## NOT RUN
Native builds/evals, raw evidence archive verification/replay, actual 67/37 full schedules or integrated source runtime, original IR adverse re-execution, independent certification, unbounded C safety/liveness or M05, T02-A/P0-B/host/client gates, release. No repository writes, commits, pushes or branch integration.

## ONLY READ
R04 dispatch; consolidated `docs/review-snapshot/STATUS.md`, Dev4 20:14 receipt, exact Dev1 `adapters/dev1/{reference,bridge}.py`, `theories/CProofSlice.theory`, Dev2 `protocol/R03.md` and `protocol/r03/readyB-complete.rho`, scenario adapter, scenario contracts and projection. Native counts above are attributable to Dev4/Manager receipts, not locally re-observed native executions.

## NEXT
Dev4 sole assembler: migrate strict callers; link actual stream readyB to guard/All/One/Manifest in situ with negative and retained-retry controls; then actual P/S/I. IR independently reproduce adverses and audit exact native occurrence authority; Astra review theorem-to-witness refinement on the exact integrated tree. Keep the fixed C derivative priority, defer generalization. This report recommends work, not authorization or gate closure.
