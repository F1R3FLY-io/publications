# For: Manager — Re: C-DDL-R01 / Independent review of axioms and adequacy (IR-A)

**Issued:** 2026-12-26 16:58 Pacific | **From:** Independent Reviewer | **Scope:** first independent disposition, before fresh Astra/Dev receipts.

## TRANCHE

C-DDL-R01.IR, Stage IR-A. Exact AX-C01 (1538) and W02 decision (1525), C principal candidate, V ablation, R optional provenance policy. This is a private research review, not T01 reopening, source modification, branch/integration/host authorization or a formal gate closure.

## STATUS

**Conditional mathematical PASS; exact finite checker/admission FAIL; native adequacy NOT RUN. Recommend proceeding with C as the research subject while holding acceptance of the exact AX-C01 checker and COM-02 binding.** No counterexample found to the mathematical C fork/depth statements or the explicit conditional trace argument. Two service-to-transition bridges require explicit interpretation/closure before the trace derivation is used as a native adequacy theorem. The Python checker is an illustrative symbolic model, not a trust boundary, and currently admits counterexamples to its stated exact witness/manifest contract. No repair of protocol, no change to C/R selection, no evidence of original CM v6 ordinary eventual-synchrony M05.

## BRANCH

Read-only isolated scratch: `cddl_ir_input/node-pinned`, detached HEAD `946db6b7bd119a928300b1bce529093d4afa5234`; tree `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`; clean. Fetched exact SHA over verified TLS using provisioned CA; shallow checkout, no ancestry claim. Cargo.lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`; historical HANDOFF.md `27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d`. Matching MettaIL `8617ef98311f49623bdb90a261fc4bb7668c216a` and rholang-rs `360a286142421d349504fdedce0f2d5d8e78391f` lock pin strings, not independently built dependencies. No working branch.

## EXIT TEST

| Item | Disposition | Evidence |
|---|---|---|
| L/D/K mathematics, Thm 1 | PASS relative to admitted exact immutable independently checked data | Constructive syntax induction and graph certificate audit; COM-02 drift below |
| Python canonical checker | Baseline PASS, adversarial FAIL | 22,800 baseline cases = 11,400 inhabited accepted, 11,400 uninhabited refused; four distinct adverse admission/contract controls plus ordering mismatch |
| Lemmas 2–5 / Thms 6–7 | Conditional PASS of proof argument; PROVISIONAL exact trace contract | Reconstructed below, with open wake/retirement service bridges |
| Thms 8–9 | PASS as mathematical results on valid actual complete closures/authenticated unique H chains | Explicit depth/intersection proof; independent fork AP− control |
| Lemma 10 / W02 B1–B4 | PROVISIONAL abstract invariant; native NOT RUN | Paper interleaving audit; no executable native simulation or linearity proof |
| Native DDL, OSLF, CFL, replay/host | Source feasibility inspected; executable NOT RUN | Exact node pin and test source inspection only |

### 1. Axioms, rules and dependency audit (AX pp. 2–14, 18)

**L** uses hypotheses, constructive intuitionistic product/sum/implication introduction/elimination, quantifiers, equality/substitution, cut/structural context rules, finite constructors, natural/list recursion and induction. Proof-side H is permitted as a parameter of A0; it is not a term-side classifier. Finite equality, path/closure, order, membership and finite sums/products are decidable on *admitted complete* inputs. No excluded middle for arbitrary trace eventuality is needed. The derivation is ordinary informal constructive mathematics in L, not a checked proof-assistant proof of its foundations.

**Graph D.** A0 fixes I=ABCD, q=3, at most one static F, nonempty Q (four triples and I); two triples intersect in at least two including an H. A1 binds authentic body/role/identity and genuine authorized honest signing events, not merely parseable certificates. A2 requires exact complete recursively authenticated DAG closure, depth/Prev quorum and same-author comparability inside an author's own closure, including F. In0/InStep path composition; Cl/Abs on independently complete closure; Root/Node; AP+ actual membership and exhaustive same-author comparison; AP− actual absence or incomparable same-author pair; ApprBy positive existential over actual author bodies, negative exact product over all of them. Reflexive AP deliberately permitted. No absence from incomplete data. Honest uniqueness/chain/no-skips is from T-G/A1, not imposed on F globally. Primitive validation must implement these rules, not a Boolean oracle or a proof constructor that simply asserts success.

**K.** K0 independent/effective total rows (AP row derived in D), K1 exact three-value min/max and order-reversing negation, K2 signed thresholds at immutable (h,p,O) with p possibly outside O. W is proof data; separate from operational occurrence. Proof of Thm 1: at leaves exact signed comparisons with independent evidence decide the inequality. For min, +k iff all factors >=k, −k iff some factor <k; for max the dual. For negation change sign and k to 3−k in numeric f=0,b=1,t=2 notation. Each branch is finite; recurse on strict syntax subformula, retaining h and updating exactly the stipulated member/open index; All has all exact slots, One has actual tag. Thus derivation ⇒ signed truth and signed truth ⇒ constructed proof, with dual signs disjoint at the same index/threshold. All five opens, including I, for full universal/negative-existential rules, four strict J only for C policy. Pure constructive result is relative to rows: see IR-01/02 for conformity to the *settled* fragment.

**Operational nonlogical axioms.** They are obligations on actual labelled runs, not available as free DDL constructors.

| Axiom | Legitimate role and boundary |
|---|---|
| G0 | continuing no-crash H, unbounded non-Zeno time, actual fair finite protected work with persistent enabling inputs; actual authorized retirement only |
| G1 | actual complete authenticated closure send/deliver/check/accept from each H creation, independently of later creation; retention, nonstarvation |
| G2 | actual immutable finite snapshot, finite enumeration/check/pack/storage fitting and fair service or checked retirement; retain/retry required logical work |
| G3 | actual local target/result/retire/descriptor delivery, bounded lease-transfer work, reordering allowed, G/S isolation |
| S0 | provisioned aligned, recurrent, non-Zeno polls; per-phase L>skew+dispatch+delivery+check, slack for commit before earliest next entry |
| S1 | actual admitted H-origin/relay/vote delivery and independent checking at all intended H before relevant close; staged expected messages drained |
| S2 | monotone unbounded usable content caps, sufficient separate wrapper/relay/vote/fetch/descriptor budget, protected checking/dispatch and isolation |
| S3 | actual enabled protected clock/lock/sign/receipt/journal/entry service within bounds; does not assert guards become true |
| I0 | fair actual journal-entry/next indexed emit and cursor steps; no assumption an entry exists |

T-G creates root once, extends actual head at d using all represented greatest-depth representatives in cut ≤d, own head included, actual preceding-depth author quorum; independently checks and enqueues complete per-peer closure. Receive validation and immutable snapshot separate. T-A scans finite snapshot and exact tuple with generation/mode/invocation; T-P proves, packages, leases, acknowledges and retires. T-S three phases of actual offers, relay, seal/common min or WAIT, lock, vote, check, commit then next poll. T-I orders exact anchor-closure difference by depth/canonical ID and emits one index/cursor step. None of these defines Trace as a run which already agrees or progresses. S is strong *selection-only provisioned service*, not ordinary unknown-GST. G has no uniform delivery-time bound. No requirement of same DAG view at decision.

### 2. Independent reconstruction of the conditional trace result

- **Lemma 2** (A0–2, T-G, G0–1): induct on actual H creates; own head authorized once at each depth, preceding quorum and recursive validity give next valid Node; unique chain/no-skip. Induct on d: H depth-d creates yield finite G1 acceptance indices by all H; finite maximum, inspect prefix: either d+1 already created or persistent Wake enabled. With actual fair Wake, create d+1. For honest x, after each H accepts x choose a later own depth above both x and its then-head; maximal per-author representative is x or H descendant, then own-chain extension preserves observation. Finite max across H computes D(x).
- **Lemma 3** (plus T-A/P, G2–3, D/K): choose proof-side H triple J; b=x[min J,r]; take actual a_j at depths >max(r,D(b)). Since b is H, observation implies approval. G1 gives finite support horizon over all finite closures/destinations. Actual strict tuple and exact union E produce W and manifest. Inspect finite prefix through horizon for checked commitment/advance; otherwise actual target notice and service of residual finite scan/job, including checked retirement or next actual snapshot. Snapshot after horizon contains persistent tuple; finite search reaches it or earlier positive tuple. Required live work is retained/retried until fitting, package and selector lease transfer occurs, or actual checked advance. Obtain actual live retained pin or actual checked commitment; do not decide an infinite proposition about whether r remains live. Four J occurrence-cylinder schemas cover persistent fixed-target acquisitions, not arbitrary open covers.
- **Lemma 4** (A0–1, T-S, S0–3): common binding at start. Take any actual admitted content at any H seal. H origin signed unique scoped offer → all H got it by close. F origin in a H phase-1 record → that H actually countersigns and sends. F origin in any accepted two-signer chain → relay is H and its actual authenticated phase-1 record authorizes actual broadcast. All H independently check the same logical content. Symmetric inclusion, no first-wins truncation in phase 2 or late single additions. Equal finite sets, not assumed common set.
- **Lemma 5**: common min or WAIT; WAIT locks nobody. Positive case ≥3 H actual matching votes after unique target lock; own insertion and early-drain receipt guards triggered, S services actual checked certificate/commit before next entry. Induction from genesis gives common logical successor; certificate receipt subsets can differ. Two incompatible valid certs at r intersect in an H signer, prohibited by A1 and one target lock (even without S); local commit guard rules out repeat. Without S, a locked poll can stall.
- **Theorem 6** (full recurrence derivation): Base r=0 initial. Given actual common start for r, Lemma 3 supplies finite commit or retained eligible pin m. In first case Lemma 5 gives all H commits; second case compute actual size s of m, S2 gives later fitting e, S0 actual finite start. Inspect finite prefix to that start: if committed, as above; else all prior polls WAIT and r,a remain common. Pin cannot be lost at WAIT/nonfit. Actual fitting offer, Lemmas 4–5 yield nonempty common set and actual commits before next poll. T-S next binding r+1 gives induction witness. No DNE or uniform time claim. This remains conditional on IR-05.
- **Theorem 7** (Thm 6 + Lemma 2 + T-I/I0): compare logical journal projection (r, prior, logical m ID, exact complete anchor closure), *not receipt bytes*. By finite inductive difference/topological order, issued IDs downclosed and unique; H output prefixes of common indexed sequence, ancestors first. For actual honest x choose depth r with r−1≥D(x); any valid selected depth-r anchor, even F, has H preceding parent observing x. Thm 6 provides actual entry, I0 gives finite prior-entry and current cursor service, hence actual emit. No application effect, storage commit, consumer-arrival order or original CM tau conclusion.

**Service closure IR-05 (HIGH, exact operational adequacy, not mathematical refutation):** T-G says Wake and T-A says Idle/Wake or Step; G0 services actual persistently enabled protected jobs. Bind the *enabled state guard itself* to actual retained fair wake/scan/issue work independent of subsequent external arrivals. Under a mailbox-only alternative that never enqueues initial/recurrent Wake, all roots can be received, then no further creation despite fair delivery of existing jobs; that interpretation is not the proof's intended guard-fair abstract semantics. Likewise G0/G2 allow retirement, and T-A's exact Refused/Retired branch says retry/next/retire. Infinite retirement of the same required target without checked advance or eventually serviced retained retry would make per-attempt fairness insufficient. Text about required logical tuple retry and checked advance points to the correct interpretation. Minimal closure: make this explicit in T and job admission, prohibit terminal abandonment of still-required work, and prove scheduler projection produces actual enabled work and eventual fitting completion or checked advance of the logical obligation, not desired conclusion. Close with annotated run/invariant and fair delayed-Wake, repeated refusal/cancellation controls. No additional synchronization requested.

### 3. Actual finite controls and hard discrepancies

Reference checker source is unchanged. Baseline `python3 axiom_c_checker.py`: 95 formulae × 20 indices × 4 signed thresholds × 3 contexts = 22,800; exact output and controls match reported receipt. These are builder/checker controls, not independent exhaustive verification of composite semantics. BCD silent A fixture E={B0,C0,D0,B1,C1,D1}, B1/C1/D1 all point to B0/C0/D0. At B1, exact B-author filter B0,B1: reflexive B0 path and B1→B0; C1 and D1 filter B0 and actual paths. Each +t ApprBy at (hE,j,BCD); All(BCD) at (hE,B,BCD), One(BCD) at (hE,B,I). Actual checked Q with strictly later tuple and exact support. Substituting B0 for B1 yields checked logical W but rejected strict Q. Baseline wrong sign/context/tag/author, missing/duplicate slots, false closed absence and malformed arity refused; B4 child context rebuild passes and old proof cast refused.

Independent AP− control: add incomparable A0,Aq0, roots B0,C0,D0; B1 parents A0,B0,C0, C1 parents Aq0,C0,D0, D1 parents Aq0,B0,D0; B2 parents B1,C1,D1,A0. valid(D)=True, check_ap(D,('fork','B2','A0','Aq0'),'B2','A0',False)=True; counterfeit absence ('absent','B2','A0') refused. Distinguish nonapproval by fork from absence.

| Finding / severity | Reproduction, violated premise, minimal correction and closure |
|---|---|
| **IR-01 HIGH — K0 COM-02 drift** | Accepted COM-02 base §6.1 uses independent V(n_s,p,P,args), independent of O; AX §4.1 allows arbitrary Row(h,p,O,P(args),v); checker explicitly tests O-varying values. Make all P rows f except (A,ABD)=t; at (A,ABC) checker accepts −b P and +t existsopen P (both True). Impossible simultaneously for O-independent P on the nonempty Q. Restore equality of replicated rows across opens, or declare separately versioned extension with Manager adjudication. Close by exact compatibility proof, changed table generator/admission and rejection control. Thm 1 for richer tables still true, C ApprBy unaffected. |
| **IR-02 MEDIUM — exact order drift** | COM-02 §6.1 incidence-vector lexicographic 0 before 1 yields BCD,ACD,ABD,ABC,ABCD. Checker Q gives ABC,ABD,ACD,BCD,ABCD. Truth unaffected, canonical slot payload/order and proof identity differ. AX paper exact canonical order and existing contract must be reconciled; use incidence order or explicit typed translation, rerun full-domain slot controls. |
| **IR-03 HIGH — wrong manifest index accepted** | AX §5.1 requires outer (hE,min J,I). On baseline BCD fixture, build manifest proof with (A,I), (B,ABC), (A,ABC); all three ordinary check=True and manifest_check=True. This is a strict C manifest type violation even though formulas are logically true. Add exact outer p=min(J), o=I check; bind profile/domain/target/scope/anchor/tuple and immutable context at independent admission, not an opaque scope label. Repeat three failures plus baseline. |
| **IR-04 HIGH — immutable view not immutable** | Body frozen dataclass does not enforce tuple parent type. Context copies dict shallowly. D with A0,Aq0,B0,C0 roots, B1 parent **list** ['A0','B0','C0']; create h; +t ApprBy(A0) for B checks True. Mutate list first element to Aq0; valid D still True; same h.id; −b for same atom/index checks True and old positive now refuses. No contradiction of D/K on genuinely immutable views; violation of its premise by accepted representation. Deep-freeze and type-check every body and canonical row before hashing; assert is not an admission boundary. Check post-construction mutation cannot change truth or ID, reject mutable/noncanonical values and malformed numeric types; test with optimization enabled too. |
| **IR-06 HIGH — malformed carried proof goal accepted** | For expected g=+b const b (k=1, a=('const',1)), replace carried Proof.goal with k=True, a=('const',True). wf(carried,h)=False, Python carried==g=True, check(h,g,proof)=True. Checker validates expected g, not carried exact typed goal. Enforce canonical typed equality, well-formed carried goal/payload/slot keys at every recursion; reject bool/int/float conflation and malformed decoding, not just equality-based matching. Close using these adversarial controls. |

Repro core for IR-01/02/03/06 (from extracted source directory; import intentionally runs baseline):
```python
import axiom_c_checker as m
from dataclasses import replace
h = m.Context("row-control", {}, {(p,o,"P"): 2 if (p,o)==("A",tuple("ABD"))
                                   else 0 for p in m.I for o in m.Q})
for s,k,a in [("-",1,("atom","P")),("+",2,("existsopen",("atom","P")))]:
    g=m.goal(h,"A",tuple("ABC"),s,k,a); print(m.check(h,g,m.build(h,g)))
print(m.Q, tuple(sorted(m.Q,key=lambda j:tuple(int(i in j) for i in m.I))))
D={p+"0":m.Body(p,(),0) for p in "BCD"}
D.update({p+"1":m.Body(p,("B0","C0","D0"),1) for p in "BCD"})
h=m.Context("C:r0:scope0",D,{}); J=tuple("BCD"); A=("B1","C1","D1")
for p,o in [("A",m.I),("B",tuple("ABC")),("A",tuple("ABC"))]:
    g=m.goal(h,p,o,"+",2,("existsopen",("box",("apby","B0"))))
    w=m.manifest_build(h,g,J,A,"B0")
    print(m.check(h,g,w),m.manifest_check(h,g,J,A,"B0",0,w))
g=m.goal(h,"B",m.I,"+",1,("const",1))
w=m.build(h,g); bad=replace(g,k=True,a=("const",True))
print(m.wf(bad,h),bad==g,m.check(h,g,replace(w,goal=bad)))
```
IR-04 minimal separate control (same imports):
```python
parents=["A0","B0","C0"]
D={"A0":m.Body("A",(),0),"Aq0":m.Body("A",(),0),
   "B0":m.Body("B",(),0),"C0":m.Body("C",(),0),
   "B1":m.Body("B",parents,1)}
h=m.Context("mutability",D,{}); old=h.id
g=m.goal(h,"B",m.I,"+",2,("apby","A0")); w=m.build(h,g)
assert m.check(h,g,w)
parents[0]="Aq0"
n=m.goal(h,"B",m.I,"-",1,("apby","A0"))
print(m.valid(D),old==h.id,m.check(h,n,m.build(h,n)),m.check(h,g,w))
# True True True False
```
Not claiming cryptographic collision, attack on the Rust VM, or a general mechanized counterexample to AX mathematics. Symbolic Auth and externally admitted scope are expressly limited in source. The corrections above enforce the stated contract, not a protocol redesign.

### 4. Bounded persistence and provenance (Thms 8–9)

**Thm 8:** intersect actual manifest triples: at least one common H j. Its a_j,a'_j comparable on authentic unique chain, say a_j is in closure of a'_j. b then in that latter closure by actual AP path composition. AP+ exact same-author comparison product for b' contains comparison b,b'. Finite comparable-by-path witness, including equality. Independent of S; not globally fork-free ancestry.

**Thm 9:** M=max actual approver depths, ≥r+1. At least two approver authors H. For actual valid y at d>M, Prev distinct quorum intersects those two; its corresponding H parent at d−1≥M contains that H approver, hence b. Honest b: at d≥M+2 every preceding-depth parent observes and approves b, so three actual authors. Faulty b (sole F, in J): at d≥M+3, if all preceding parents H, their closures contain the other two H approvers and b; use reflexive b as third author. Otherwise F preceding parent z at d−1>M observes b; own-author comparability of z forces every same-author body in C(z) comparable with b. Each of z's three distinct preceding-depth parents at d−2>M observes b and has closure included in C(z), therefore approves b. Both cases construct actual AP evidence and All/One in new h_y at (author(y),I); no H classifier in executable enumeration. Actual independent complete new closure required, not cast of h_E. Bound is sufficient, not claimed minimal; depth not wall-clock.

Keep W02 separation: C's selected F pack (A1,B1,C1) can exist only in S; A0,A'0 fork, B1/C1 approve A0, D1 sees fork; later H bodies contain both roots, no new strict H approval of A0, A1 never published via G. Thus only B,C strict approvers in G; reflexive b enables three-author *object* ratification. R adds actual strictly later carriers of exact inner tuple, ≥2 H carriers with G1 eventual complete delivery; C does not imply such recovery, nor recovery of original outer receipts. Raw fork control §3 plus honest inclusion and complete ancestry forces both A roots into indexed log; stronger C/R evidence does not eliminate them. No dropping of evidence or changed CM tau. No arbitrary compactness or ordinary eventual-synchrony theorem inferred.

### 5. Process and representation audit / future IR-B acceptance criteria

**W02 B1–B4 paper interleavings** (reasoned cases, not run):
- B1 acquire scanner hold → selector independently acquires immutable content lease → matching ACK → scanner releases; WAIT/nonfit keeps target lease; frozen poll has extra hold; advance releases target but in-flight hold retains content. ACK before selector acquisition would erase last content and is disallowed. Require checked reference resolution, owner-specific release and independently executable retention test.
- B2 owner generation advances first; old worker deposits Ok before async registry retirement mark. Owner rejects stale generation/mode/invocation, registry marks locally, drains pending preallocated one-use slots with Retired, terminal already consumed cannot recur. If registry mark precedes Ok, no new Ok. Check dependent verifier dispatch active mark, permit disposal, exact terminal result and no stale signature/pin. Owner and registry cannot be modelled as one atomic global cancellation.
- B3 Checking(v) accepts only ProofOk(v) once → Packaging(w); late SnapshotReady or PackageReady(v) inert; PackageReady(w) → PinPending(id), retry matching descriptor; AcceptedPin(id) only with acquired selector lease → Pinned. Transient refusal retains required logical tuple, no scan reset; full finite checks off selector token, bounded descriptor work only. Test wrong-mode, duplicate ACK and delayed same-invocation responses.
- B4 H1 completed WAIT or checked commit can stage exact prospective next binding before own next open; H2 early next offer/relay/vote gets bounded in-lane staging, not discarded merely because H1 old binding frozen. No future inferred from packet. On local open preserve full independent checks/roles and drain; receiptGuard after own vote and staged insertion. Wrong future binding, late single offer, forged relay fail. Without S, no automatic recovery.
  
At abstract level, linear actor/state token and one-use restricted send/receive capability split across parallel terms, join exact distinct slots, consume once and return only checked W (Lemma 10 induction on proof tree). This is a *proposed* subcalculus invariant; ordinary typed channels do not enforce linearity or dependent proposition indexes. No proof data authorizes a signature, actual occurrence or host effect. No cancellation result is negative W. Native structural equivalence, duplicate communications, freshness/authority and fair completion require actual simulation and explicit controls.

**Exact pinned source evidence (read, not executed).** 
- `rholang/tests/f1r3lang_ddl/UnivAlg.module` demonstrates real module syntax `Theory Monoid(s: EmptySet)`, named Terms judgement `Mult . x:Elem, y:Elem |- "(" x "*" y ")" : Elem;`, Equations, Replacements and joins; `f1r3lang_ddl.rs` test source parses/elaborates. `f1r3lang_oslf/regex_nullable.theory` has actual Rewrites incl. conditional `if S ~> T then (NullableCore S) ~> (NullableCore T)`. Not an implementation of arbitrary dependent judgement validity. Module elaboration ≠ deployed theory install ≠ OSLF derivability.
- HANDOFF and `f1r3lang_ddl.rs` constants TERM_BODY_BYTES=256, DISTINCT_PARSES=64, theory source cap 65,536 bytes; HANDOFF/admission tests LALR caps 4096 states, 32768 kernel items, 1048576 set unions. BLAKE3 theory/tag scheme, tag prefix f1r3lang-theory:. Native `new s : T in { ... }`, terms with surface form T:Sort followed by a backtick-delimited body with typed holes; top-level ground data not typed term; typed channel cannot escape deploy historically. Avoid assuming reference graph/proof payload size unlimited or that typed terms can be mixed as arbitrary untyped data. Distinguish AX SHA toy ID, native theory tag, exact manifest, body/auth identity, signature, event occurrence.
- `f1r3lang_theory_install.rs` tests single install/name mismatch/rebuild from stored value; `f1r3lang_admission.rs` named refusal and replay rechecks admission; `f1r3lang_where_binders.rs` binder restrictions. G-6 operators and G-7 guard method refusal source; `guard_method_refusal_spec.rs` typed receive tests reject method/lambda/application/Pi/path map. G-8 matches vs OSLF where-form; O-2 reach-back test in `compile_concurrent_spec.rs`. Ordinary guard errors (incl overflow/NaN, under not) fail closed, not negative proof; no claim all Rho operators allowed. CA-35 closed template equality charge and resource exhaustion; `f1r3lang_where_e2e.rs` budget/refusal/seal tests. Preserve exact refusal text, payment of every evaluation including failed ones, finite work-before-charge, guard purity; no request to change scheduler.
- `guard_replay_commit_spec.rs`: false recorded COMM refuses, true replays same root, operator/byte-array checks; `guard_record_carrier_spec.rs` and G-9: arrival-dependent send/receive record carrier, one recorded deploy replays its own log, independent runs not required equal. `casper/tests/guard_record_block_hash_spec.rs` tests block hash binding of phlo/carrier; event own ID insufficient. No claim native replay/effect observed by this reviewer.

**Required acceptance checklist for later receipts (not satisfied by this IR-A):**

1. Dev1: concrete DDL L/D/K modules/theories, exact identity/export/import maps, grammar and explicit rewrite/check premises; soundness and constructive completeness of generated OSLF checking *for intended fragment*, not syntax admission; independently exact negative certificates, graph/row immutability, canonical index order, all five opens. Fix IR-01–04/06 or adjudicate exact semantics. Finite L proof data only; induction/quantified execution reasoning external.
2. Dev2: actual native CFL term assignment of BCD proof and malformed/refusal cases, literal independently checked reduction, type/scope/slot/authority preservation including every W02 interleaving. Demonstrate join and exact proposition-index binding above theory channel, capability provenance separate from data, no cross-deploy typed-channel mobility. Distinguish true/false/missing/budget/refused/retired; guards and all charge/replay behavior above. Explicit native admission/compilation/test counts, otherwise NOT RUN.
3. Dev3: exact GSLT transition/observer with forward and relevant backward simulation of source-labelled events; faithful local fairness, fit/retry/cancel, B1–B4, G/S isolation, no hidden H classifier. IR-05 closure, actual checked emit/journal not receipt-byte equality. Conditional progress from declared provisioned S, no GST claim.
4. Dev4: pinned host capability and boundary evidence; no serving/live tests. Represent bounded values or checked chunk/reference scheme under all actual parser/work caps; validate complete closure, domain/id/size/proof/reference; no digest-as-proof. Explicit simulated external signatures/network/storage/time/issuance fixtures, not native host authority. Test recorded false COMM, altered/moved/removed guard records, carrier replay and costs. CA-37 nondeterministic cancellation/void diagnostic reproduction or containment, CA-36 random merge cross-implementation evidence, CA-33 storage-rule dependency (v6 left-in-space verify), 256-bit REV canary-sync blockage, fresh genesis/no mixed nodes, allocator and parallel-accounting gaps remain open. Report observed vs supplied test evidence.
5. Cross-layer: demonstrate exact proof-to-CFL reduction and adequate GSLT/OSLF judgment with same independently checked BCD data; malformed index and strict-reflexive negative controls, exact role/lease/one-shot authority, distinct graph/manifest/signed selection/guard/COMM/deploy/effect identities. Show correct bounds/refusal when evidence missing, invalid or too large. No native progress solely from pure proof data, no application-state commitment inferred from indexed observer.

## DECISIONS LOGGED (proposed only)

IR-A disposition: endorse Theorems 1 (relative), 8–9 on stated premises; conditional L2–5/T6–7 argument subject to precise guard-service interpretation; abstract Lemma 10 conditional, not native acceptance. Preserve original CM REF/SRC-06/Q2.2 and settled COM-02; repair or explicitly version drift, do not silently accept it. Hold precise checker/admission trust boundary and native adequacy until required evidence. C remains selected research derivative, R option only if exact provenance recovery becomes requirement. No implementation or acceptance gate authorized.

## ESCALATIONS

Manager: route IR-01/02 to common-layer reconciliation and IR-03/04/06 to AX checker owner; request IR-05 exact operational binding in Dev3 and scheduler/capability projection in Dev2/4. These are concrete contract defects or proof obligations, not requests for a stronger selection service than already decided. No new Meredith decision needed unless Manager proposes changing settled COM-02 or material service assumptions. Do not self-accept corrected artifact; narrow independent recheck. Keep IR-B separate after first receipt.

## SURPRISES

The reference controls pass even though the checker accepts an off-index strict C manifest, a mutable context whose valuation changes under an unchanged ID, and a malformed carried goal equal in Python. More fundamentally, the test valuation varies with O, unlike COM-02. These are fixable research-interface defects, not evidence that C consensus or its mathematical depth theorem is false. The pin is accessible and exact; no need to request existing pins again.

## Ran

- `sha256sum -c SHA256SUMS` in common packet: **5/5 OK**. Attached ZIP equals shared copy byte-for-byte.
- Exact original checker (Python 3), 22,800 signed controls and included C/negative/child-context controls, all passed; separate independent AP− fork, wrong manifest index, mutable-view, carried-goal and K0/order controls summarized above. Ordinary Python execution; optimized mode not run.
- Independent constructive proof reconstruction and finite hand interleaving reasoning, not a mechanized theorem run.
- Read-only exact `git fetch --depth=1` at named SHA using trusted CA, `git rev-parse HEAD HEAD^{tree}`, `git status --porcelain` clean, lock/HANDOFF SHA, pin string and source inspection. No repo modifications.

## Not run

Rust/Cargo, DDL grammar admission or native install/OSLF proof checks for C, CFL reduction or native W02 schedule tests, live node/host/cryptographic signature/network/replay/benchmark runs, full Casper suite, cargo-deny, allocator verification or dependency builds. Manager's reported second-drop 2541/0/4, comparison 2515/0/4, v6 185/0/9 are supplied results, not my executions. No independent runtime result or source-equivalence proof.

## Only read

Exact dispatch `For-Independent-Reviewer_Re-C-Axioms-DDL-CFL-Independent-Review_2026-12-26_1625(1).md` SHA-256 `04cbcfc00d6e80f0c1d6945d1b6df50e7fd64c4225e7dbf6d0f01ee66c93ef39`; attached `For-All-Sessions_Re-C-CFL-DDL-Common-Research-Packet_2026-12-26_1625(2).zip` SHA-256 `0da85bc1e1f93f38ad0e8c919b6471ae995b46bae54e5d43a3e3882283ee4e73`. Packet component hashes:

| Input | SHA-256 |
|---|---|
| For-All-Sessions_Re-C-CFL-DDL-Common-Research-Contract_2026-12-26_1625.md | 931a69697cac39ea1f3b383632d0316b1a98029c37b329c0f3741da7c570e9d7 |
| For-Meredith-Astra-and-Independent-Reviewer_Re-H1-W02-Research-Receipt-and-Contract-Decision_2026-12-26_1525.md | 3807ff2f4b698172eb866f942fc530d8d2db2dbe786ddf3d3d0f7debc68f7607 |
| For-Meredith_Re-AX-C01-Axiomatic-Proof-System-and-C-Derivation_2026-12-26_1538.pdf | 7770da45a3e08b1a1f52d3733a01087770eedd17eca78e91cd55b7b8318203dd |
| For-Meredith_Re-AX-C01-Axiomatic-Proof-System-and-C-Derivation-Source_2026-12-26_1538.zip | 95f1da047a0f3cc4c3e99e4b5e9ad63dcf19eca11f7988490f7596158babb7a7 |
| inner axiom_c_checker.py | bfc6863ff717b4755895f19251fc233cca1d57d5bca3458207c39d17d62ce631 |

Prior exact COM-02 base (v0.2.1 SHA `211146b1e69490d6885c357f8a28bb5820fb54bfd26b2a2c3e8ed29eb37527a3`) and v0.2.2-final delta (`053d90fed5da42fded777d2045f71324bf044e4a3608adc6aa12acdf0352cf07`), §6 only, as settled comparison. Node AGENTS, HANDOFF, listed native source snippets and decisions/tests. No fresh Astra or Dev receipts read; no reliance on their new findings.

## NEXT

Send this first IR-A receipt to Manager through Meredith. Independently review narrowly corrected exact artifacts and, once Manager provides reconciled Dev1–4 receipts, produce distinct IR-B with executed/native evidence and disposition. No source edits, downstream dispatch, T03/T21/T22/T24, runtime, integration, release or formal gate closure.
