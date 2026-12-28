# F1R3FLY | T01 v0.2 contributor revision — typed realizer and constructors

**For:** Manager Agent (via Meredith)  
**From:** Dev 2 — Term Assignment  
**Re:** M-C01-01-DEV2-R02  
**Timestamp:** 2026-12-25_1016 PST  
**Disposition:** Private proposal for Dev 1 comparison and Dev 3 integration. Not T01 acceptance or T03 dispatch. No publication/deployment permission.

## 0. Session report (Meredith's reporting order)

**TRANCHE:** T01 v0.2 revision contribution, A08–A15 and supporting A07/A10.  
**STATUS:** Draft constructor/primitive/refusal and extraction contract complete for comparison. Exact repo pins rechecked from clean detached checkouts. Await Dev 1's revised interface, Dev 3's integrated source profile, Manager reconciliation and independent review. No requirements or proof obligations closed.  
**BRANCH:** None; three private detached checkouts at exact commits (HEAD/tree receipts §8). No work branch, source modification, commit, PR, issue, CI or push.  
**EXIT TEST:** Explicit finite indexed rule crosswalk, nested Rat/SR, one-shot typed process, independent fit, conditional extraction and all-step observer/refinement statements, open issue matrix, pin receipt and controls. 6,067 bounded math assertions observed; not actual checker, term, Cordial source or host tests.  
**DECISIONS LOGGED:** Recommendations only: narrow executable grammar; pointwise GZ and explicit causal data bridge; distinct parent key/child judgment/piece ID; one-shot local result; no opaque protocol oracle; exact ES progress remains required. No numeric T03 budgets or encoding frozen.  
**ESCALATIONS:** Dev 1 compare precise index/atom contract, negative judgments and conflict policy; Dev 3 freeze root/parents, source validity, election, cutoff, strict-ancestry ordering, timer/creation/relay/recovery/observer schemas; Manager reconcile any incompatible interfaces. Client equivalence and P0-B remain separate. No need to re-supply pins: trusted CA resolved earlier Git access.  
**SURPRISES:** Pinned POPL draft allows open-relative primitive values and uses "unknown" for the middle value, not the exact GZ v2 E0 semantics. Two inspected join runtime fixtures assert no evaluation errors rather than the expected guarded output, so do not establish firing or correct binder order by those assertions alone. Node lock contains 13 MettaIL packages at one pin, seven direct dependency declarations, and three rholang-rs packages at its pin.  
**Ran:** Both supplied packet manifest checks 8/8 each, exact-SHA fetch/checkout, lock/source reads and digests; independent bounded mathematical controls §7/9. No timings.  
**Not run:** Rust/Cargo, node, Rocq, DDL, replay, kernel, compiler, executable realizer, formal or runtime tests; no existing test claims upgraded. No implementation/harness branch.  
**Only read:** Exact reference passages of GZ v2, ST v5, CM v6; selected pinned publication/text sources, node and MettaIL docs/code; Dev 4 receipt (inherited evidence clearly separate).  
**NEXT:** Route through Manager to Dev 1 and Dev 3; Dev 3 owns single integrated v0.2. Wait for explicit T01 approval and separate T03 dispatch with approved workspace and exact base. No live integration before P0-B.

## 1. Model, semantic choice and shared typed interface (A08–A11)

Exact reference anchors: Gabbay & Zanolini [arXiv:2502.00892v2](https://arxiv.org/html/2502.00892v2), §2, Figs. 1, 5–6; Gabbay [arXiv:2303.09287v5](https://arxiv.org/html/2303.09287v5), Definition 1.1.2 and semitopology definitions; Keidar, Naor, Poupko, Shapiro [arXiv:2205.09174v6](https://arxiv.org/pdf/2205.09174v6), Definitions 17–25 and eventual synchrony variant. Meredith selected the ES three-round paper v6. Fixed F, depth-zero bootstrap, direct previous-depth parents, agreed election and strict ancestry with canonical-ID priority are Manager's working E0 choices, not assertions of literal paper wording or client equivalence. Dev 3 owns precise source variants.

**Changes vs Dev 2 v0.1:** retire generic signed duals and conditional implication/MP/time/recursion sketches from initial rule coverage; adopt exact coherent threshold semantics plus separate support ledger; fix pointwise valuation, causal nested data bridge, full constructor/permission/refusal crosswalk; separate mathematical adequacy, checker fit and executable correctness; all-step instead of visible-step-only refinement. Replace T02 v0.1 access limitations only where statically rechecked. No actual dependent DDL typing, deployment, proof or implementation claimed.

### 1.1 Frame, pointwise valuation and signs

Model M specifies finite nonempty distinct authenticated I, Oset containing ∅ and I, closed under unions; Q=Oset without ∅, exact declared enumeration/membership. No intersection axiom or p∈O requirement. Example Qq={J⊆I : |J|≥q}, q=floor((n+f)/2)+1, is not general definition. Fixed F⊆I of |F|≤f is ghost universally quantified in safety, not runtime data. D is a finite validated immutable closed view, not a mutable inbox. A valuation ν assigns primitive atoms at stage and point with explicit typed arguments under fixed D. Compounds can depend on open O, not primitive atoms. Grammar:

    A ::= atom(args) | f | b | t | not A | and(A,A) | or(A,A)
        | box_member A | diamond_member A | exists_open A | forall_open A

Only typed equality/membership and declared source-data atoms with sound contracts. No implication introduction/MP, general object-level quantification over values, truth tests T/B/F, temporal NEXT/PREV, fixed points, unrestricted reflection/recursion or unapproved equations in initial executable fragment. Co and Contra are expansions. Finite dependent products/sums over validated source data are typed metalanguage, not full first-order GZ. Protocol loops are explicit state-machine transition schemas, not recursive logical derivations.

L={f,b,t}, f<b<t; negation reverses order and fixes b. Conjunction min, disjunction max. At fixed h containing stage/ν/D:

    Box A       = min_{j∈O} V(h,j,O,A)
    Diamond A   = max_{j∈O} V(h,j,O,A)
    Exists A    = max_{J∈Q} V(h,p,J,A)
    Forall A    = min_{J∈Q} V(h,p,J,A)
    Co A        = Exists(Box A)
    Contra A    = Forall(Diamond A)

Spatial operations change only p or O, never h or valuation. For k=b,t, W^+_k(i,A) denotes V(i,A)≥k and W^-_k denotes V(i,A)<k. bar(b)=t, bar(t)=b, opp swaps signs. Negation swaps both sign and threshold. Definite true +t, false -b, middle +b AND -t. Weaken +t→+b and -b→-t only. GZ b means broken, not no evidence; designated b,t does not authorize exact effects (require definite truth plus gates).

### 1.2 Operational evidence ledger

Separate authenticated candidate utterance/provenance from independently validated evidence sets E(k,s) for fully indexed assertion. Four states per threshold: neither, positive only, negative only, both. Keep both threshold pairs; definite pair (+t,-b) alone cannot distinguish certified middle from absence. Complete coherent ledger:

| v | (e_b+,e_b−) | (e_t+,e_t−) |
|---|---|---|
| f | (0,1) | (0,1) |
| b | (1,0) | (0,1) |
| t | (1,0) | (1,0) |

Partial validated ledger coherent iff some v satisfies all present claims (absence unconstrained): no +b with -b, +t with -t, or +t with -b. Derived weaker claims need not have arrived as stored records. Authenticated contradictory utterances need not be validated semantic facts. Preserve provenance; quarantine genuinely incompatible validated support at the same exact required index as contract violation, withhold dependent authority; no explosion or inference from global absence of conflict. Fork blocks can legitimately coexist; different snapshot/subject assertions are not contradictions. A later fork outside C(a) cannot revise earlier immutable Ap. Neither missing member, timeout, invalid proof, cap, refusal nor checker unserved constitutes semantic negative. Operational support status not fourth GZ value.

### 1.3 Proposed interface to compare with Dev 1

    Domain = (sourceModel, theory, ruleTable, profile, shard, genesis,
              epoch, membership, statementVocabulary)
    h = (Domain, stage, decisionOrWave, snapshot, valuation, observer,
         subject, scope)
    i = (h, p:I, O:Q)
    J = (i, formula Aθ, threshold k:{b,t}, sign s:{+,-})
    W(J) = indexed witness type; θ well-sorted within Γ
    MemberIdx(h,p,O,j) = (h,j,O), j∈O
    OpenIdx(h,p,O,J0) = (h,p,J0), J0∈Q
    ProofNode = (ruleId, statementId, conclusion J, ordered premise refs,
                 typed θ, typed witness, provenance/contract refs, assumptions)
    All_D(T) = Π(j∈D). T(j)
    One_D(T) = Σ(j∈D). T(j)

Symbolic metalanguage, not wire format or actual host API. Statement ID names typed statement with hypotheses; digest later binds exact definition and parameters, not just human label. Hash equality is content binding under explicit encoding/crypto assumptions, not type/scope equality by fiat. Exact assertion key includes all J. Collector grouping is separately parent target key plus checked slot-to-child-J map (§3.4). No substitution or reindexing of h, p, O, epoch, subject, formula or sign by convenience. Atom-only open invariance may be used only via separately proved coercion, not arbitrary compound reindexing.

Dev 1 v0.1 §§2.3/3 agrees on abstract h,p,O and W, exact min/max duals and products/sums. Specific proposed additions for comparison: parent-vs-child index and piece ID; closed primitive proof-status split; nested typed RatAt bridge; one-shot ownership/terminal statuses; no implicit open-sensitive atoms or truth tests. Await Dev 1 v0.2; no agreement presumed.

## 2. Complete admitted-rule and refusal crosswalk (A08–A12)

### 2.1 Judgments and ordered premises

Γ contains reusable immutable checked evidence and pure values. Δ contains disjoint linear/affine capabilities (private one-shot result issuers, active continuations, occurrence reservations, state token, not host keys or I/O handles).

    M; Frame; Contracts; Γ ⊢ d : W(J)
    Γ; Δ ⊢ R[d](r) : offers W(J) at private one-shot result r

Proof DAG must be acyclic; a separate branch invariant certificate may have cycles only with independently checked successor coverage. All_D(d_j) exact dependent product, One_D(j,d) tagged dependent sum, Wrap(tag,d) unary. Every rule carries annotation of conclusion J, premises and relevant primitive/assumption refs. Ordered product keys: binary syntax positions [1,2], quantified domain in exact declared total key order (wire serialization to be approved later). Exact arity/keys, each once, check before construction. Sum has actual in-domain tag plus one child. A different operand order is not map permutation. No omitted/extra child or unvalidated leaf.

| Family | +k immediate typed premises and constructor | −k immediate typed premises and constructor |
|---|---|---|
| ATOM | Leaf(primitive, W^+_k(i,A)); validate exact independent predicate, provenance and signed inequality. | Leaf(primitive, W^-_k(i,A)); independent negative contract or genuine closed-domain refutation, not signature/missing positive. |
| CONST c | Unit iff c≥k; zero premises. | Unit iff c<k; zero premises. Wrong inequality refuses constructor. |
| NEG B | Wrap(neg, W^-_bar(k)(i,B)). | Wrap(neg, W^+_bar(k)(i,B)). |
| AND(B,C) | All over [1,2] of W^+_k(i,B), W^+_k(i,C). | One of W^-_k(i,chosen child). |
| OR(B,C) | One of W^+_k(i,chosen child). | All over [1,2] of W^-_k(i,B), W^-_k(i,C). |
| BOX_MEMBER B | All over O of W^+_k((h,j,O),B) for each j∈O. | One over O of W^-_k((h,j,O),B). |
| DIAMOND_MEMBER B | One over O of W^+_k((h,j,O),B). | All over O of W^-_k((h,j,O),B). |
| EXISTS_OPEN B | One over Q of W^+_k((h,p,J0),B) for chosen J0. | All over exact Q of W^-_k((h,p,J0),B). |
| FORALL_OPEN B | All over exact Q of W^+_k((h,p,J0),B). | One over Q of W^-_k((h,p,J0),B). |
| THRESHOLD | Wrap(weaken, W^+_t(i,B)) gives W^+_b; no reverse. | Wrap(weaken, W^-_b(i,B)) gives W^-_t; no reverse. |

Co+ = One_Q(J0,All_J0(W^+_k((h,j,J0),B))); Co− = All_Q(One_J0(j_J,W^-_k((h,j_J,J0),B))). Negative Co requires actual negative member for **every nonempty open**, not one failed quorum or q negative identities. Contra+ = All_Q(One_J0 of positive); Contra− = One_Q(J0,All_J0 of negative). Finite source-data product uses exact declared domain (unit for empty product; empty sum impossible); modal domains nonempty. A basis/hitting-set optimization requires a proved equivalence (pointwise uniformity or formula-specific); no default shortcut.

### 2.2 Elimination, structural, cut and refusal

| Rule | Exact proof data / result | Realizer and rejection |
|---|---|---|
| VAR / ASSUME | Γ binding exact W(J) or pure type; imported assumption ID explicitly approved. | Copy validated reusable data. Unknown/unvalidated/free variable or assumption refuses; no linear copy. |
| ALL-PROJ | All_D and checked j∈D; result T(j) at original index. | Fresh receive and projection. No arbitrary member/index. |
| ONE-CASE | One_D; all branches j∈D typechecked under local tag and payload T(j); common output type or dependent package binding chosen j. | Run exactly selected branch after receiving tagged payload. Reject absent/extra/duplicate branches or escaping local tag/capability. |
| DEPENDENT UNPACK | Actual (j,v) binds j and v:T(j); type substitution, output contains no free private witness. | As case; validate actual tag, cannot select alternate index. |
| UNWRAP NEG | Exact neg wrapper; yields opposite-sign complementary-threshold input. | Unary unwrap at original annotated index; not arbitrary contradiction elimination. |
| CUT / LET | Γ⊢d:T, Γ,x:T⊢e:U; disjoint Δ; result U[d/x] when dependent, otherwise U. | Fresh cut, atomic receive then scoped substitution; recheck type/index. Reusable value may repeat; linear capability not contracted. |
| EQ/MEMBER/ENUM | Well-sorted equality under admitted total equality, exact domain membership and enumeration. | Pure checked data/proof, rejection on wrong sort/tag or unsupported equation. |
| EXCHANGE/WEAKEN/CONTRACT | Reusable Γ only; affine disposal explicitly typed; ghost structural proof remains ghost. | Resource split/disposal checked; no capability duplication or runtime honest-identity oracle. |

Substitute simultaneously, capture avoiding (α-rename or structural bound indices), exact sorted environment and consistent repeated pattern assignment, no free names outside Γ. Context transport is not term substitution, especially changed open, closure, target or valuation. All malformed arities/premises/index changes, unbound variables, unsupported MP/time/fixpoint/truth-test/quantifier or arbitrary classical derivation refuse, no fabricated W. No unrestricted equations, scope extrusion or unbounded name reflection. Protocol invariant proofs separately checked, not inference of runtime identity or circular derivation.

### 2.3 One-shot typed process (abstract, not actual DDL)

    R[All_D(d_j)](r) =
      new (x_j:T(j))_{j∈D} in
        (par_j R[d_j](x_j) |
         join(v_j ← x_j)_{j∈D} { emit_once(r, All_D(v_j)) })
    R[One_D(j,d)](r) =
      new x:T(j) in (R[d](x) | join(v←x){emit_once(r,One_D(j,v))})
    R[cut(d,x.e)](r) =
      new y:T in (R[d](y) | join(x←y){R[e](r)})
    R[case(d,branches)](r) =
      new y:Sum in (R[d](y) | join(tagged←y){dispatch its checked branch})

Unary wrap, threshold weaken, projection, unwrap use corresponding private one-input continuation; constant/validated atom/var emit_once only when valid data available. Empty source-data All emits unit. One-shot new binds fresh private ports; each evaluation has distinct issuance/control instance, send/receive capabilities, occurrence ID, even if another evaluation reuses the same immutable proof DAG data. Δ split among concurrent children; all branch type derivations account for resources, selected branch alone activated. No leakage or replication of captured state token. Equal payload is not equal occurrence.

Atomic join selects one distinct unconsumed occurrence per binder (even repeated port); compute single consistent simultaneous typed substitution and pure guard at same immutable index; consume/reserve all and activate continuation once. Failed match/guard consumes none in this **abstract** machine, no W; if a diagnostic transition specified, distinguish from semantic false. This is not node metering/refusal semantics. Sequential destructive lowering risks erased alternatives/partial consumption, rejected without proved atomic equivalence. No ambient effects.

Abstract invocation state/outcomes (not wire codes or existing CA refusal strings):
- Awaiting/Ready/Active are nonterminal. Missing member/incomplete parent/unavailable data or unscheduled step => Pending, not negative. Per-candidate invalidity rejects candidate with diagnostic; collector remains alive if source permits.
- Result(W(J),issuance,occurrence) terminal only on validated original premises and exact type. W^- is successful negative judgment result, not refusal.
- Malformed/type/scope/invalid primitive/unsupported rule/version/equation/conflicting required validated support => classified Refused; bounded work/cap/allocation/storage failure => Exhausted or operational failure. Terminal failure consumes its issuance with no W, safely cancels/quarantines owned scope and prevents child continuation from issuing a result/effect. No adversarial message can mint port or capability. Retry of same logical issuance returns same receipt/result or pending without new occurrence. New invocation after failure requires explicit permitted new issuance; durability across crash separately proved.
- PermissionDenied or no static admission/shadow independent from W; no host effect based on result bit. Diagnostic labels distinct from semantic falsity. No changes to actual CA texts, cost or refusal order.

**Local operational soundness (T01.S11/CM-R01 local half):** For every admitted coherent M and well-typed derivation with valid Γ, sound independent primitives and enumeration/guard contracts, disjoint private Δ, from R[d](r) every finite prefix of every allowed interleaving preserves typed scopes, unique issuances, each unused occurrence consumable at most once, exact indexed premises and at most one terminal result/diagnostic. Any emitted W inhabits original conclusion. No unauthorized output/effect, including invalid/unavailable candidate and cancellation steps. Proof skeleton: leaf validation, induct over constructors and concurrent controls; all/one/cut/proj/case rely on fresh disjoint ports, atomic consumption and scope-preserving substitution; check invariant preserved by every step, not only successful result. No actual mechanized preservation claim.

**Conditional realization:** For a finite derivation with demanded leaves eventually supplied valid values, terminating pure operations, continuously enabled private joins/constructor steps fairly scheduled, sufficient retention/queue/verification/other budgets and no fatal diagnostic, R[d] eventually emits. Induction over finite demanded constructor tree; filled private slots persist until fair join. Dynamic collection requires some admissible complete support persistently available, fair validation/selection and sufficient resources (§3.4). No network/good-wave/source liveness derived from local witness soundness.

## 3. Exact nested causal data bridge (A10; R01-05/06)

### 3.1 Primitive contracts, closure and scope

Fix candidate E0 domain, target authenticated b and complete finite validated closed D. Blocks canonical identity, membership/epoch/genesis/shard/author signature and source validity separate. C(a) is **reflexive** ancestry from actual authenticated parent pointers, not inbox. Check every parent, no cycles, depth derived, exact source root/parent/repelling/election conditions per Dev 3. Incomplete ancestry pending. Preserve distinct authentic forks (by author not overwriting). Correct-author-chain invariant across crash/recovery to be proved from source; fixed F/H ghost quantified, not a primitive.

    AuthBlock(D,a) : authentic canonical typed a in D
    CompleteView(D) : exact content and graph closure certificate
    COf(D,a) : (C(a), CompleteView(C(a)), proof of exact reflexive
                ancestry, Incl(C(a),D))
    Incl(E,D) : both CompleteView, same Domain, E⊆D with exact
                canonical content for entries and preserved parent edges

Compute/check COf from finite graph independently, not an opaque consensus decision. Inclusion compares exact validated IDs and retained contents/pointers, not a digest or pooled inbox alone. C(a) immutable as D grows. Positive Rat(E,b) transport to D only with Incl and rechecking selected approvals actually in D, original C(a) unchanged. Negative Rat(E,b) not generally lifted. A larger Rat(D,b) cannot be relabeled as Rat(C(c),b): construct/check the inner pack using specific members actually in C(c) and exact original C(a). Same C(a) proof payload may be reused after certified closure equality and enclosing membership checks. No general W index coercion.

| Contract | Independently checkable meaning, limits | Owner |
|---|---|---|
| AUTH/ID/MEMBER | Canonical bytes/domain/origin signature and author membership, not transport peer; authentication of statement doesn't imply truth. | Host ingress and crypto contract Dev 4; source eligibility Dev 3. |
| EQ/ENUM/REACH/DEPTH/INCL | Exact finite domain, sorts/equality, reachability and reflexive closure, depth and exact inclusion. Derived from authenticated complete data. | Mathematical source Dev 3/1; runtime check/realizer Dev 2, verified host data Dev 4. |
| Fork/Ap | Same author distinct incomparable blocks; positive Ap membership and exact all-no-fork in C(a); false via closed nonmembership or concrete fork. | Derived checked construction below, not opaque `Ap` API. |
| Election/source-valid/cutoff | Declared E0 root, direct-parent, repelling, derived depth/election, exact source cutoff and complete slice; actual algorithms and source relations independent of checker. | Dev 3; host authentication is not these predicates. |
| RatAt/Final | **Not primitive.** Must construct nested inner evidence and exact election/cutoff/source validity product. | Dev 1/2/3; T07/T12. |
| Receipts/permissions | Scoped actual host verdict, expected intent/state/watermark binding, separate static admission and gate. | Dev 4/independent policy; no source theorem supplied by host. |

Model atom denotation defined by mathematical predicate on complete admitted view, independent of checker acceptance. Crisp source atoms f/t where defined; b only through an explicit reviewed coherent primitive contract. Ill-typed/unavailable data isn't automatically f. Negative closed facts are relative only.

### 3.2 Typed packs including closed negative cases

Write Auth(D,a,i) for AuthBlock(D,a) and Author(a)=i; b is known authenticated target even if outside a particular closure; all a,c in complete D, requisite source validity checked.

    Ap(a,b) = Member(b,C(a)) × All_{z∈C(a)} NonFork(b,z)
    ApFalse(a,b) =
       One[absent: ClosedNotMember(b,C(a)),
           fork: Σ(z∈C(a)). CheckedFork(b,z)]
    Approver(D,b,i) = Σ(a∈D). Auth(D,a,i) × Ap(a,b)
    Rat(D,b) = Σ(J∈Q). Π(i∈J). Approver(D,b,i)
    RatAt(c,b | D) = AuthBlock(D,c) × COf(D,c) × Rat(C(c),b)
    Ratifier(D,b,i) = Σ(c∈D). Auth(D,c,i) × COf(D,c) × Rat(C(c),b)
    SR(D,b) = Σ(K∈Q). Π(i∈K). Ratifier(D,b,i)

Every outer witness identifies actual c by distinct author i, own C(c) and inner actual J_i and approvals. Inner supports may differ and need not be disjoint from each other/outer authors; distinctness within each support. Alternatives by same author never add slots. ApFalse absent requires complete C(a), not missing network; fork arm concrete z in same closure. Different valid contexts not contradictions.

For negative Rat on complete D, A_i(D) enumerates exactly authored valid candidate blocks in D (source eligibility as declared). Then:

    RatFalse(D,b) = Π(J∈Q). Σ(i∈J).
                     Π(a∈A_i(D)). ApFalse(a,b)

SRFalse same outer product over all K, chosen i, all its candidate c, each COf(D,c) × RatFalse(C(c),b). Negative RatAt for admitted c is explicit COf and RatFalse at own C(c). Empty candidate family is justified only by complete closed enumeration; no timeout. Actual crisp signed thresholds use these independent f/t proofs, not blanket reverse weakening for arbitrary three-valued judgments. Negative packs provide no exact commit authority. Ill-typed/absent c in D in this restricted typed API refuses rather than manufacturing RatAt false.

Final candidate at depth r and specified w=3: actual authenticated source-valid elected block b∈D, checked election/depth, complete slice D≤r+w−1 (depth/strict ancestry preserve closure), SR of that slice at b. Inclusive cutoff, late outer block refused, inner pack constrained to its own C(c) in slice. No Final oracle. Predecessor, strict-ancestry order through excluded vertices and tie-break are checked Dev 3 source algorithms, not host theorem or extracted from majority signature count. Source agreement and ES progress separate/open.

### 3.3 Fixed valuation parameterized atom bridge

For h=(D,ν,...) define RatAt(c,b) as a typed atom with actual c,b arguments. Denotation independently is existence of J∈Q with every j having an admitted a∈C(c) by j satisfying mathematical Ap(a,b). Pointwise (in this version independent of p). For a member-indexed version define ByRatifier(p,c,b) as Author(c)=p and RatAt(c,b); analogous ApAt(a,b)/ByApprover(p,a,b). Selection of actual blocks via finite typed source-data Σ/Π, not arbitrary GZ quantification. RatAt evidence constructor must validate full dependent inner pack, not opaque primitive. GZ compound evaluation holds h fixed. RatAt payload contains the COf-derived inner typed data domain C(c); projection is explicit, not IdxMember/IdxOpen or implicit valuation modification. If an inner logical judgment is represented at h_c=(D'=C(c),ν_c defined by source restriction/definition), derive and prove the specific link of its Rat proof to RatAt(c,b) at h; no generic W(h_c)→W(h). Dev 1 compare this exact candidate; alternative closure-index reindex needs separate theorem/approval.

    R[Approver(D,b,j;a)] emits (a, Auth(D,a,j), C(a),
       member b, All_z NonFork(b,z))
    R[Rat(D,b;J)] emits (J, All_j∈J Approver(D,b,j))
    R[Ratifier(D,b,i;c)] obtains COf(D,c), runs fresh inner
       collector at C(c), receives Rat(C(c),b), emits
       (c, Auth(D,c,i), COf(D,c), inner)
    R[SR(D,b;K)] emits (K, All_i∈K Ratifier(D,b,i))

Use same All/One/fresh join macros, check each typed dependency. Never infer repeated unqualified Co means SR. Upper layer can count c only on its own inner proof. Need independent source quorum/honest-chain/closure/order invariants for safety. This is design, not native or DDL implementation.

### 3.4 Dynamic collector and replay identity

Parent target key: domain, exact stage/decision/wave/closure/observer/valuation/subject, parent formula/threshold/sign and typed statement/operands/schema, invocation/issuance. Separately child slot map: for each candidate open J, j↦full child J (h,j,J,formula,...); for Rat j↦Approver(D,b,j); SR i↦Ratifier(D,b,i), binding actual c and C(c). Per-piece ID includes actual tagged witness, authenticated block/member, exact child type and provenance/digest. Semantic slot and identity different from piece digest, logical occurrence different from hash.

Private state token serializes receive/validate/insert/select/emit:
1. Validate exact child context and scope, author and primitive evidence before inserting. Invalid candidate rejected, not negative. Track conflicting provenance safely; do not erase forks.
2. Insert idempotently by same piece identity. Alternatives from one author may be stored/chosen, never multiple slots. Separate supports per open for open-sensitive compounds; pointwise uniformity optimization only after proof. For universal product count **every** declared key, not q.
3. Check if any admissible complete support exists; choose canonical-key total order among currently available supports and alternatives (exact later policy; no frozen byte format). No preselection of honest signer set, no waiting forever on unavailable preferred member. If none, return state token/rearm; pending. If eligible, atomically consume private one-shot issuance and emit pack once. Resource policy retains evidence required for safety; overflow/backpressure/exhaustion not false. Progress conditional on durable support, fair validation/selection, enough resources.
4. Replay records actual chosen support, exact per-member proofs/context, issued occurrence, any recorded guard/effect decisions. Retry same logical issuance idempotent. Deterministic serialization of a chosen pack does not mean schedule-independent choice, equal costs or source ordering. Different valid packs may inhabit same W but bytes, cost and observation can differ. Observer-level equivalence requires separately proved contract. Actual replay preserves recorded decisions.

No global unknown fault-set oracle, count-only quorum or pooling nested closures. Product-domain finite but openings/alternatives/nested proofs can be large. Independent fitting requirement §4.

## 4. Mathematical adequacy, implementation and independent resource-fit (A11)

Separate statements, all open:
1. **Schema soundness T01.S03:** finite frame, coherent pointwise model, valid Γ, independently sound primitive and enumeration/substitution contracts ⇒ each typed derivation W(J) implies the signed inequality. Structural induction: constants and atom contract; dual sign/threshold for negation; exact min/max and finite ranges; typed projection/case/cut preserve interpretation. No closed evidence availability or checker termination required for soundness.
2. **Mathematical finite completeness T01.S04a:** exact declared finite carriers and an algorithm supplying a valid inhabitant for every true signed atom judgment (including negative at given threshold), not merely decidable truth ⇒ every true admitted signed formula has a finite witness. Structural descent: actual tag for existential choice, exact product for universal, duality; typed data-domain products/sums similarly under complete closed source data. Not completeness of general entailment, arbitrary proof search, full GZ/3μQL/OSLF/DDL or reachability.
3. **Checker soundness T01.S03-impl:** if actual bounded checker accepts canonical artifact d, then independent decoding determines an admitted well-typed derivation with valid primitive premises and explicit assumptions; thus (1). Acceptance is not definition of truth. Refuse malformed, unsupported or exhausted separately.
4. **Checker fitting completeness T01.S04b:** for a supported valid derivation d with allowed canonical encoding, supplied valid leaves and independently defined Fit(policy,d,input,invocation), checker terminates and accepts. Need independent conservative bound covering actual implementation. Existence of fitting witness does not imply search finds it without a separate bounded search theorem. A finite true formula can exceed budgets.

Independent Fit is not "checker accepts." At T03 separately pin policy, codec and resource interpretation. Measure a decoded mathematical witness tree/DAG and environment with independent reference structural traversal and checked arithmetic, conservative worst-case work and space, exact primitive contracts. Fit iff supported schema and each independently specified resource quantity ≤ explicit policy budget; correctness/validity separate. In particular:

| Measure | Conservative bound/condition (symbolic, no numeric budget or codec decision) |
|---|---|
| Input/encoded/output bytes and parser | Actual canonical encoded lengths including variable-sized signatures, closure references, premise edges, maps/terms, indices, substitutions, typing/source maps; preflight bound lengths/depth/arity/integers/aggregate allocation before decoding or allocation, bound parser/tokens/steps, canonicality recheck. Need encoding-specific proof. |
| Formula/proof, recursion, sharing | Count nodes, edges, support entries (nested), distinct exact contexts, depth and substitutions; fully expanded structural bound as safe baseline. Memoization only by checked identical typed context and pure proof node; never share linear execution; reject cyclic proof DAG, bounded stack or explicit traversal. |
| Products, alternatives | All_D cost=enumeration/packing overhead + sum child bounds; One_D membership+tag+chosen child; static max covers choices, actual search bound counts every considered alternative; unary adds overhead; case typechecks all branches, runs selected only. Exact open enumeration can be exponential. |
| Primitive leaf work | Bound input bytes, signature/hash/graph traversal checks, actual equality/inclusion/parent maps, fork/depth/source predicates, resource of sorting/pure guard; naive graph traversal <= vertices+edges per traversal with visited-set, multiply by actual number of reachability/fork pairs and leaf checks, not unit-cost cryptography/storage. No opaque Final hiding work. |
| Live resources | Separate port/control/occurrence and reservation count, pending scope, result-issuance table, context and per-identity alternatives, queue/retention/storage/concurrency, work and cleanup limits. At most |I| counted slots per quorum ≠ bound on retained proof evidence. Finite observation not finite reachable-state space. |
| Arithmetic and exhaustion | Checked counts/products/sums/index conversions and overflow preflight, no unsafe allocation or unsupported default. Fail safe with diagnostic distinct from semantic false. Work/deadline/queue conditions for source progress distinct from checker completeness. |

The actual checker must relate these bounds to decoder/allocator/verification steps and refusal behavior; actual realizer needs separate worst-case live resource/refinement. No current CA cap/charge changed or reinterpreted as certificate budget. Source history cannot be discarded to fit absent approved compaction theorem. Safety across exhaustion; progress conditional.

## 5. Curry–Howard extraction, host boundary and observer theorem skeleton (A07, A12–15)

### 5.1 Four different artifacts

A source theorem of global safety about a defined protocol, a local derivation W(J), a process realizing that judgment, and an executable module implementing all protocol source transitions are **not interchangeable**. The first is not a program; proof of Co does not generate leader selection, wave creation, relay, ordering or recovery.

Let X = approved exact source S with Init, admissible labeled transition relation, observer and fault/synchrony contract; typed constructive transition schemas (pre-state/input, independently checked side conditions, actual evidence and computation, poststate, typed effect intent, pending/refusal and failure branches); primitive registry with independently justified implementations; declared choices; representation/resource profile. For each transition schema d provide explicit constructive data and algorithm for a corresponding legal S action or permitted path. Its type and annotations express actual permitted state/effect, not a proof axiom that it works. Require coverage of **all** source/environment alternatives for claimed branch correspondence. Core implementation needs no oracle for source agreement/order/progress.

Additional choices supplied to certified construction, not inferred by proof search: root/bootstrap and author-chain rules; exact election/eligible leader policy, depth/parent/tip/repelling; create/advance/skip/wave/timer/deadline/reset; authenticated relay/retry/closure and recovery input rules; scheduler and fairness premises; concrete support selection and tie-break incl strict ancestry through excluded vertices; ordering/anchor recursion and exclusion; deploy occurrence validity projection and journal/ack/retention/resource failure. Define explicit algorithms and proof obligations; network and external choices are typed inputs, never ghost F/H or ambient clock. Dev 3 owns source semantics and their proofs, Dev 4 owns actual host semantics and approved refinement; no generic host Final or sort-correctness oracle.

Proposed theorem contract:

    CheckRules(X,d_schema) ∧ ClosedPrimitiveContracts(X)
    ∧ TypedSchemaCoverage(S,d_schema) ∧ ChoiceContracts(X)
    ∧ TermTypingAndLocalRealization(X,R[d_schema])
    ∧ GhostErasureOK(X) ∧ CheckedLowering(X,R,IR,Native)
    ∧ InitRel ∧ AllStepRel ∧ ObservationAndPermissionRel
    ----------------------------------------------------------------
    Elab(X,d_schema) yields (P,typed effect-indexed IR,source map,
                            proof/assumption + translation certificates);
    all admitted runs of actual IR/native emit only sound indexed W,
    preserve scoped resources/permissions and refine S every step.
    With independent S safety proof, projected visible histories satisfy
    that exact S safety property.

Existence/algorithm Elab only for admitted constructive schemas. Source proof, semantic rule checking, typed process, generated IR, actual executable, translation and admission obligations independently checkable. Ghost erasure allowed only after checking and erasure theorem no runtime choice, relevant validation, branch or effect prerequisite depends on erased data; global honest intersection existential and invariant proof are ghost, actual selected threshold/counterexample/closure support is not erasable into unchecked Boolean. Pure constructor payload may use validated bounded evidence refs once representation approved. Independent source evaluator T05/T09 must not import checker/emitter optimizations. Prove actual lowering, initialization, every concrete step, not trace-only testing or source theorem for unrelated code. Trusted primitive/crypto/codec/runtime/build/storage components explicit and reviewed.

Conditional progress transfers only under independent S ES proof (not assumption that final leader eventually arrives), matched delivery/fairness/enablement, election/wave/timing/availability, sufficient resources/retention and successful durable host responses/recovery, and argument ruling out divergent internal stutter starving required enabled behavior (e.g. rank or finite paths). Witness-production theorem does not prove good-wave creation, dissemination or whole-protocol progress. If branch or constructive schema not realizable, refuse/narrow and escalate; do not weaken safety or required ES progress.

### 5.2 Closed offline IR and authority/recovery (A07/A15)

    CoreStep(privateState, VerifiedEvent, ImmutableBoundedReadView)
      -> (nextPrivateState, ordered proposed intents, evidence/diagnostic)

VerifiedEvent is generic host-authenticated scope/object/author and actual parent data/receipt/tick, Pending/Rejected/Failed distinct; source eligibility/closure/election/order checked separately against approved E0 rules. No global history oracle or CBC elections reused implicitly. Local IR Send/Join private occurrence operations, CheckRule pure checked evidence, ReadContext bounded immutable verified view; Persist = PersistIntent, EmitEffect = EffectIntent **requests only**. SignIntent, SendIntent, OrderIntent, AwaitAck/Diagnostic typed proposed data, not ambient I/O. Host validates separately, approves/refuses, owns actual signing/transport/store/play/replay/finality/state commit and completion receipts. Wait for actual authenticated completion of expected intent, not assumption request succeeded. No unsafe, arbitrary FFI/dynamic loading, file/network/time/randomness, keys, RSpace writes, or host capability minting by public typed name.

Three identity levels (A07/R01-09): 
- Source author vs transport peer; block identity vs logical source ordering occurrence, exact closure/context, selected witness/wave. Equal payloads in distinct blocks are distinct occurrences.
- Deploy/COMM/execution: explicit source-to-deploy occurrence projection/duplicate validity policy, actual execution attempt, recorded COMM, refusal and guard/charge/refund; ordered proposal not executed outcome, block hash not deploy ID.
- Effects/durability: effect ID and prior/new source order watermark, actual validation/commit and durable state/record/ack watermark. Host receipts map exact source suffix to actual accepted/rejected execution and committed result, not identity equality by fiat. No arbitrary external exactly-once.

Hash domains: proposed certificate artifact IDs domain-separated SHA-256, node theory/term BLAKE3, existing RSpace roots/v6 execution-record digests Blake2b256; Git object IDs, raw receipt hashes, logical occurrence IDs distinct. No silent unification or hash equality as occurrence identity.

Crash/retry safety across every boundary: durable author-chain/signing intent before signature escapes, no competing intent signed; restart restores compatible domain and original receipt/intent or quarantine. Source order intent, validated execution record, state/effect watermark must be atomic or proven recoverable; retry same occurrence only if durable expected outcome matches, no duplicate authorized commit. Source history retention/compaction independently justified. Conditional recovery liveness requires eventual restarts or responsive quorum, available durable contents, successful transactions and fair retry; failure halts unsafe effects. Abstract one-shot theorem does not prove storage/host recovery. No host flag/author signature authorizes source safety.

Static independent admission selects mandatory exact claim statements and hypotheses, primitive/trust assumptions and proof closure; pinned checker, actual executable bytes, source/IR/translation evidence, build/compiler/toolchain/lock/config/profile/genesis/epoch/host feature and authenticated verdict all bound. Reproducibility not compiler correctness, signature not proof. Deny on tampered, unsupported, ambiguous, stale/mismatched/unclosed artifacts or unsupported resource policy. Dynamic validation of each actual indexed witness and host permission still mandatory after admission. Lab/shadow cannot acquire authoritative writes/finality; exact fresh genesis only, no hot switching/reconfiguration or graded-to-exact coercion. Dev 4 T02/P0-B runtime/host refinement and T22/T25 independent gates separate.

### 5.3 Observer contract and all-step safety (A13)

Proposed named observers:
- O_ev: exact immutable semantic context and support/diagnostic status, actual selected witness identity only where observer requires. Semantic equal proof payloads not operational equality.
- O_safe (Dev 3 Osrc to be mapped): source admissible inputs/outcomes, source order/decision/occurrence, proposed effects and permission/rejection labels, not host actual state commit.
- O_host: agreed source extension and actual host labels, ingress/refusal wording, **when** refusal occurs, actual ordered play/replay/COMM/guard and substitution, charge/phlo/refund/recorded decision, state and durable commit/receipt. Cannot erase mismatched observable cost/refusal/order, no cross-schedule equal phlo inference from deterministic compiled bytes. Requires approved host base and model.

Let c R a relate concrete state to source with exact scope, values/occurrences/history, permitted control/effects. Every concrete initial state relates to legal initial; **every** applicable concrete transition c--l→c' incl parse fail, pending validation, caps/resource exhaustion, timers, fault/reorder, crash/recovery/replay and private/hidden steps has a permitted finite abstract path a→*a' with exact projected visible sequence, c' R a', no forbidden effects; all safety-relevant intermediate effects and transaction boundaries accounted for. A stutter requires a'=a, relation/invariant preservation, no unauthorized observable/effect. Bad(c)⇒Bad(a), so independent source no-Bad ⇒ concrete no-Bad. Coverage of all abstract branches when claiming stronger correspondence, not inferred from target-to-source. For complete finite graph, independently enumerated all successors, safe set contains initial and closed under every successor; omitted successor fails even if observed traces identical. For unbounded source use inductive symbolic rule coverage. No reverse matching or liveness from forward simulation.

### 5.4 Formula transport (A14)

Strict Boolean Hennessy–Milner transfer requires atomic equality, both successor directions for translated labels and related contexts (equality mapped successor sets is sufficient strict functional special case). Structural induction gives source iff target for translated Boolean diamonds/boxes/negation; label coalescing separately justified. GZ spatial fragment also needs related h (stage, valuation, snapshot, subject, substitutions), pointwise atom equality, both directions for member ranges and nonempty-open ranges, linked p/O contexts under specific reindexing. Then extrema over matched denotations and negation transfer-threshold truth. Same LTS and atom data alone insufficient: I={1,2,3}, A true only at 1, frame with opens {1},I versus only I gives different Co(A). Specify formula translation/pullback. Weak or stutter encoding requires exact preserved vocabulary, matching directions, divergence/fairness conditions; no automatic strong/branching equivalence or arbitrary GSLT/weighted OSLF theorem. Early reservation may erase an alternative not exposed by a trace list. Source-to-native safety simulation not adequate for general formula equality. Dev 1/3/4 reconcile explicit relations/labels.

## 6. A08–A15 / prior R01 issue and theorem/REQ/OBL matrix

Dispositions are draft responses, all OPEN. T01.S names from Dev 1 and CM-* Dev 3 are thematic crosswalk, not identity of statements. Keep exact statements/assumptions/digests separate.

| Review issue / prior question | Proposed response and registry crosswalk | Spec trace & open owner |
|---|---|---|
| A08 R01-03/04 | §§1–2 exact finite pointwise grammar, signed duals and complete constructor/refusal; T01.S01–S04 | REQ-K01/K02/K06/K07; OBL-K01/K03. Dev 1 reconcile and independent review, T04–T06 later. |
| A09 R01-03 | §1 separate candidate/validated and coherent partial ledger; S02/S03/S04 | REQ-K02/K03; OBL-K01. Dev 1/2 exact conflict and primitive policy. |
| A10 R01-05/06 | §3 COf/Incl, derived dependent RatAt, actual nested and negative packs, per-slot IDs; S06/S11, CM-R01 and S01/S03 | REQ-K06/K07/M01/M02/L01; OBL-M01/K03/L01. Dev 3 predicates, Dev 1 index/family; Dev 2 T07/T12. |
| A11 R01-04/12 | §4 three adequacy layers + checker fitting theorem, no budgets/codec frozen; S03/S04 | REQ-A01/A02/A03/K01–K05; OBL-A01/K01/K03. T03 dispatch, Dev 1/2 independent checker/fit. |
| A12 R01-04/05/06/09 | §§2.3/5 exact one-shot and proof-indexed transition extraction, proof erasure and permissions; S11/S12, CM-R01/R02 | REQ-K06/K07/L01/L02; OBL-K03/L01. T07/T12/T13/T15; Dev 3 source and Dev 4 host. |
| A13 R01-07/10 | §5.3 init, all-step, bad reflection and independent successor coverage; S10/S12, CM-B01/R02 | REQ-K08/K09/M03; OBL-K02/M02. Dev 1/3/4 T08/T15. |
| A14 R01-07 | §5.4 both directions strict Boolean and matched spatial contexts; S13, CM-R03 | REQ-K09; OBL-K02/L01. Dev 1 proof; Dev 2 lowering, general OSLF open. |
| A15 R01-09/11/12/13 | §5.2 identity/hash, static/dynamic distinction, immutable read/intent only; source pin recheck §8; S12/S15, CM-H01/A01 | REQ-S01/S02/P01–P04/N01–N04/L03; OBL-A01/P01/N01/N02/L01. Dev 4 T02 and P0-B/T22/T24; independent policy. |
| A07 support R01-08/09 | §5.2 durable recovery split, source/effect mapping; S14, CM-P04/H01 | REQ-M05/N01–N04; OBL-M03/N01/N02. Dev 3/4, no durability inferred from one-shot. |
| A01–A06 via A10 R01-01/02/08/10 | Exact root/parent/election/order/ES source choices depend on Dev 3; applies to CM-S01–S08/P01–P03 | Source safety/progress proof open; Dev 3 owns integrated v0.2. |

R01-13: accepted T01 and separately approved workspace may precede P0-B for offline implementation; this revision is not either approval. Keep coded/generalized/graded extension proof claims separate. No T03–T29 work dispatched.

## 7. Bounded controls and expected discriminating failures

Executed math-only script §9 tests arithmetic identities, compatible ledgers and explicit finite range/counterexample facts independently of any checker/emitter. Frame I={0,1,2}, Q={{0,1},{1,2},I}, all 27 pointwise three-valued assignments, 3 points and 3 opens, both signs and thresholds. 6,067 **assertions**, no proof kernel/realizer/compiler/host evidence. Nested DAG intentionally closure-only not a valid E0 blocklace (direct-parent q not instantiated); shows pooling a misleading witness, not counterexample to actual Cordial. No source/protocol test claims. Future controls below NOT RUN except stated math assertions.

| ID | Control | Expected outcome / evidence |
|---|---|---|
| C1 | All nine pairs ∧/∨, both sign/threshold NEG, weakening; mutate sign/threshold | Math ran; actual ill-typed premise rejection NOT RUN. |
| C2 | Four per-threshold operational pairs, 16 combined partial ledger patterns; late candidate vs validated contradiction at same J, distinct snapshot/forks | Math ran 8 coherent/8 conflicting. Actual late/candidate behavior NOT RUN; no arbitrary conclusion/authority. |
| C3 | Exact finite member/open, Co/Contra; omit universal member/counterexample, duplicate or wrong open/tag, force p∈J | Math extrema and missing negative-Co counterexample ran. Actual checker NOT RUN; missing data pending, actual negative distinct. |
| C4 | Swap operand, wrong scope/epoch/sign/threshold, unbound/captured binder, free Σ tag, unsupported rule/MP/time/fixpoint, malformed/duplicate critical keys | Refuse artifact/type, no W or effect. NOT RUN. |
| C5 | Multiple valid pieces same author, arrival permutations, cross-context piece reuse, duplicate signature/candidate | 120 permutations bounded prefix distinct-author oracle, 4 possible supports asserted. No runtime collector/replay tests. |
| C6 | Valid per-ratifier SR; mutate inner C(c), replace with pooled union, wrong cutoff or author, closed refutation vs missing parent | Closure-only negative/pooled counterexample ran; proper E0 source/validator NOT RUN. Reject mismatched inner view, pending absent data. |
| C7 | Equal value distinct occurrences, repeated join channel, reused occurrence, race, duplicate cap, partial take, terminal retry/restart/mismatched receipt | All-or-none, one issuance only, no double effect. Actual process/recovery NOT RUN. |
| C8 | Small syntax with oversized nested witness; bytes/leaf/parser/work/queue budget, checked count overflow, cycle, supported truth over budget | Refuse/exhaust distinct from semantic false, no authorization. NOT RUN. |
| C9 | Independent successor relation with unsafe unseen branch, omit it; shrink open range with identical LTS/atoms; early reservation destroys choice | Finite omission and spatial mismatch math ran; actual branch certification/bisimulation NOT RUN. |
| C10 | Valid W but no admission/shadow or changed binary/config/profile/epoch; direct persist vs intent, sign/ack misuse, crash/watermark mismatches | Withhold authority. Actual host/admission NOT RUN. |
| C11 | Pinned node feature on/off, guard true/false replay, exact refusal/cost and CA-33 controlled pair | Source/tests inspected. Zero Rust tests, Dev 4 T02-A/runtime owner. No mutation. |

## 8. Pin recheck, capability source map and evidence custody

### 8.1 Input custody and exact pins

Dev 2 packet SHA256SUMS 8/8. Second user-attached Dev 3 packet also 8/8, same evidence; dispatch read for shared context and dependencies only, not taking Dev 3 role. Prior evidence not independent proof. Raw file SHA-256 from first packet:

        c9482cde8fd8914c1b6464310142e69936b7e06620fc5dcf897261204ad3c21f  For-Dev-2_Re-T01-Typed-Realizer-and-Constructor-Revision_2026-12-25_0948.md
    4d6736eae1da90c353331d090d1098c714c779138369c8711e0672261675cd1b  evidence/For-Manager_Re-T01-Independent-Review_2026-12-25_0927(1).md
    714bb2ecd399c9729e95ddf9d5c697d095ca380cd523d3212cb9fb111a075083  evidence/F1R3FLY_T02A_Dev4_First_Drop_Receipt_R01.md
    633b9a500c03c55b42bd947ef679fcf534b07886014519f0a908daa6fc8544fb  evidence/F1R3FLY_T01_T02_Manager_Reconciliation_R01.md
    a33b2773d8e8e09e18f6bd3ab090a6dbc866b4992c6d72a133a537f560319009  evidence/F1R3FLY_T01_Source_Profile_and_Theorem_Registry_v0.1(1).md
    9c85fce9a69e95a5bca846f9e5887aa5f6557f3d56d59465fcc6562d924513ce  evidence/Dev2_Initial_Readiness_and_T02_Preparation(1).md
    8d008997f70a1c84fcb463e2ff3df4019af8fbca27a6c6d12c3cbfdf9c68c22c  evidence/F1R3FLY_T01_Dev1_Semantic_Observer_Memo_v0.1(1).md
    aaa4bdb8735cd11945e88150535f03344cb31613f167d56300d86d403269baa7  evidence/pinned_fixture_transcript.txt

Pin verification: SSL_CERT_FILE provisioned and readable; GIT_SSL_CAINFO="$SSL_CERT_FILE", GIT_TERMINAL_PROMPT=0. Private scratch git init and remote definition, git fetch --depth=1 --no-tags origin exact SHA, git checkout --detach FETCH_HEAD, git rev-parse HEAD HEAD^{tree}, git status --porcelain=v1. The informational remote HEAD probe did not select base. No bypass TLS, no repo edits, no branch creation or push. Node AGENTS.md/CLAUDE.md read, selected ToDos.md, CONTRIBUTING.md, Glossary.md and FX-8b references; not external GitLab policy (no changes). No AGENTS/CLAUDE files found in publications/MettaIL checkouts.

| Repository | Observed HEAD | Observed tree |
|---|---|---|
| publications | 6d9840ad580bc931927d267ae036d3c658cd4a00 | 061386f95f0a85e3a71b71aa45dcbb7ce8a795c0 |
| f1r3node-rust | 575e9d9e98e9786ed273b57335e3a1358b1cdb8c | a8b3478e6a7b41144504d39c143fcc522d6c8820 |
| mettail-rust docs | e754e9a71c5bc9ae91ce12375f8d07424401f3b4 | e1d69d68b70ebfe18b707cb8e2de94b6760409a7 |

Node rust-toolchain.toml 1.97.0. rholang/Cargo.toml lines 30–36 seven direct MettaIL deps all 8617ef98311f49623bdb90a261fc4bb7668c216a. Parsed Cargo.lock: 13 MettaIL packages at same exact rev; three rholang-rs packages all 360a286142421d349504fdedce0f2d5d8e78391f. No separate checkout of Cargo dependencies, docs revision not asserted to equal code at dependency pin without diff. No Cargo run. Exact arXiv version URLs read selected passages, no raw PDF hash claimed for web retrieval. More general manuscript/source reading remains open; no full review implied.

Selected pinned hashes (raw file SHA-256, not certificate artifact IDs):

    4aab176f751f0f65089dba64bc2bf6a90250c885c277fd2031b8a4926e74bf2f  node/Cargo.lock
    ace3c79c83f29843ef6e7ca3fb9057f61bca516dc6d985044a51c4f42de1fa71  node/rust-toolchain.toml
    27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d  node/docs/f1r3lang-ca/HANDOFF.md
    76fa5e1dbc8bd63aa4abbbde843bc7febe014ac3edd57f3e66c9f2c709c58df8  node/docs/f1r3lang-ca/design/ground-types.md
    2ea12b808c33d1a118867ac9981642cf663a2c72e09f1f0db1446d7c76108928  node/docs/f1r3lang-ca/design/collections-in-terms.md
    1d7d11bfdad22884136c4645c3628a4d8b5cba83bbe6bd4e1802233dbb01f93a  mettail/docs/f1r3lang-ca/decisions/L-1.md
    532368b8775775d07a341598fbb55d669be3419c0269d82436eaf99766ea945c  publications/consensus-types/devplan/Certified_Consensus_Development_Specification.tex
    752c9be29ac2e1fa22545af4fefc6f9acd033f3da2e5e7497744dd3d9771999c  publications/consensus-types/devplan/requirements.csv
    4e4ae499605c7e2df6bc85f3a50df99885d3fed4bcb8a2e5cc1cb65c522dce8a  publications/consensus-types/devplan/SOURCE_SNAPSHOT.md
    90c57a4277f6d042914f06cc8aeb250d94f7a7b098bc3c13f780302c36ad0044  publications/consensus-types/POPL28/Proofs_as_Channels.tex
    5929792336b73ac503bc12f378b2517826e6465a10fa236d7e35a28a08c959ce  publications/consensus-types/POPL28/checks.py

Selected pinned publication excerpts inspected: POPL28/Proofs_as_Channels.tex lines 83–183 and relevant branch/transport passages, omnibus-position-paper/F1R3FLY_Consensus_Position_Paper.tex §§2,3.1–3.2,8.1; devplan/Certified_Consensus_Development_Specification.tex and requirements.csv relevant A/K/M/L/P/OBL passages; oslf/oslf-checker-spec.tex overview/section markers only. checks.py hashed, not run. Correct E0 language against exact GZ rather than claim POPL open-dependent primitive or unknown terminology originates in GZ. Research attribution Meredith, Astra co-originated claims (review not independent final acceptance); Dev 1/3 sources and Dev 4 static engineering receipt; AI-assisted Dev 2 memo, independent review needed.

### 8.2 Pinned source capability map (S static inspected, D documentary, R inherited receipt, X not run)

Paths node-relative unless noted. No actual runtime claim; actual DDL representation/sidecar remains offline. Glossary anchors docs/Glossary.md#execution-attempt, #deploy-admission, #block-validation, #commit, #finality-event: source order separate from these host observations.

| Area | Source / signature or evidence | Consequence |
|---|---|---|
| Install/theory | S rholang/src/rust/interpreter/f1r3lang_ddl.rs:132 elaborate_theory(&str)→Result<ElaboratedLanguage,String>, :372 grammar_admission(&GrammarCoreV1)→Result<(),String>, :434 theory_install_outcome(&str,&[u8])→Result<StoredTheory,String>; :486 record agreement, :507 async install; :136–140 fingerprint. D HANDOFF. | Theory install not proof certificate or GZ checker. |
| Grammar/body caps | D HANDOFF 4096 states/32768 items/1048576 unions; R Dev 4 MettaIL lalr/src/build.rs:11–13; S node f1r3lang_ddl.rs:636–656 256 bytes/64 readings/128 work units per byte/4 returned parses per byte, template_bytes includes shortest hole spelling not arbitrary rendered payload bytes. | CA constants distinct from proof budgets, no guaranteed typed proof body fit. |
| Types/scope | D HANDOFF:15 scalar,6 collection,1 opaque process; ByteArray/Zipper holes only, bare ground value not top term; design notes selected. S compiler/sort_check.rs:1090 subject, :1143 send, :1287 receive, :1308 receive_on; sort_check_spec.rs:437/443 and :956. | Typed channel scoped to deploy, no application-wide typed ports, public type not authority. No actual dependent family encoding assumed. |
| Guard/where | S guard.rs:274/:293/:306 decide variants, :387/:399/:407 arrival/charge; f1r3lang_oslf.rs:634 WhereVerdict Holds/DoesNotHold/Undecided(WhereCause), :650 resolve, :692 check(&Par,&[Par],&Cost)→(WhereVerdict,i64). D HANDOFF guards and MettaIL L-1 38–48. | First-drop expression vs generated logic distinct; guard errors/undecided do not establish W−. Int-only arithmetic, no ++/method execution, no second-drop semantics. |
| Join vs sequence | S where_examples_compile.rs:35,52,79 ordinary two-bind atomic joins; D HANDOFF:102 earlier-bound subject sequential where fails substitution, join form reports works. | Branch-specific F-two-bind-condition control not run; no assumed fix. Runtime examples comments not proof they fire, see below. |
| Replay/charges/storage | S rspace++/src/rspace/replay_rspace.rs:498 guard_replay and :562+ leftover check; guard_replay_commit_spec.rs:209/224/236 false/true/honest guard assertions read; v6/executor.rs:267,340 calls charge_storage_left_in_space. D ground-types CA-33 note; R Dev 4 exact two-payer fixture not obtained at pin. | No runtime or generalized CA-33 guarantee; schedule-dependent play, exact recorded replay. Charges/refusal text/order locked. |
| Generic auth and host execution | S casper/src/rust/blocks/ingest/checked_block.rs:29 CheckedBlock::check(BlockMessage,&'static str)→Result<Self,(Box<BlockMessage>,IntegrityFailure)> verifies format/hash/signature; :47 block; casper/src/rust/validator_identity.rs:30 signature(&[u8])→Signature, :42 sign_block(&BlockMessage)→BlockMessage; v6/executor.rs:608 execute, :683 replay, :694 replay_recorded definitions; v6/record.rs:11 domain_digest Blake2b256. | Generic auth not source validity or complete CM closure. Host owns signatures, actual record/replay/commit. No approved new adapter trait. |
| Other actual host call graph | R Dev 4 receipt Appendix A maps receipt_verifier.rs:147, block_ingest/intake worker, validation, v6 create/engine/store/core, finalization and candidate PR #651. Not independently re-audited entire graph. | Use only provisional T02A-host/0.1 abstract contract. No PR or design name as real approved API. |
| Refusals | D MettaIL docs/f1r3lang-ca/decisions/L-1.md:235–342 items 38–48, HANDOFF:78, pinned source locations. | No change to charges/event/refusals/language or timing; escalate if ever required. |

Small actual source examples **only read**:
- sort_check_spec.rs:437 scoped typed sends/receives acceptance compile fixture; :443 direct typed-name extrusion variants, :956 indirect process escape rejection. No compilation/runtime executed.
- where_examples_compile.rs:35 compiles ordinary atomic two-bind join, :52 and :79 runtime tests each assert absence of evaluation errors; despite names/comments, neither shown assertion observes guarded continuation/stdout firing. Recommend Dev 4 later add independent positive observable and swapped-input negative control under approved test brief, no modification here. This is evidence-quality observation not runtime defect proof.
- guard_replay_commit_spec.rs:209–249 asserts recorded false COMM refusal, true-root match, honest no COMM. Only read.
- Independently located 14/14 named rholang test targets in Dev 4 Appendix C by file existence, zero tests executed. No feature-off build, exact CA-33 pair, sequential reproducer, term-body boundary vectors. Dev 4 actual engineering receipt/runtime gate still provisional; approved new base recheck mandatory.

## 9. Exact reproduced bounded mathematical control

Command actually run: python3 work/illustrative_math_controls.py | tee work/illustrative_math_controls.out ; sha256sum of script and stdout. No timings. The earlier intermediate version ran 4,117 assertions; superseded by final 6,067 version adding direct open and threshold weakening controls and removing unused variables. Both observed no failed assertion. Only offline illustrative mathematics, not T03 implementation, not a harness branch. The script and stdout follow, preserving exact bytes with trailing newline when extracting the fenced block (hashes raw SHA-256).

    9f6e2445eecd6abb99e437f076fa6a31cdcf381c93e8bb932836546cad728679  work/illustrative_math_controls.py
    88881e81d80de26fba18e6571640063a12f6eb2075c5930e82485e3061a1a6aa  work/illustrative_math_controls.out

```python
# Independent, bounded mathematical sanity controls ONLY.
# No checker, realizer, host interface, production or Cordial profile code.
from itertools import product, permutations
V = (0,1,2)
K = (1,2)
S = (False,True)
def signed(v,k,s): return (v >= k) == s
counts = {}
def check(group, assertion):
    assert assertion, group
    counts[group] = counts.get(group,0)+1
for v,k,s in product(V,K,S):
    check('negation',signed(2-v,k,s)==signed(v,3-k,not s))
for v in V:
    check('threshold weaken',not signed(v,2,True) or signed(v,1,True))
    check('threshold weaken',not signed(v,1,False) or signed(v,2,False))
for x,y,k,s in product(V,V,K,S):
    p,q=signed(x,k,s),signed(y,k,s)
    check('and',signed(min(x,y),k,s)==((p and q) if s else (p or q)))
    check('or',signed(max(x,y),k,s)==((p or q) if s else (p and q)))
# Bits: +b,-b,+t,-t. A partial ledger is coherent iff a compatible v exists;
# omitted implications can be derived, not demanded as stored records.
claims=[(1,True),(1,False),(2,True),(2,False)]
good=bad=0
for bits in product((0,1),repeat=4):
    compatible=any(all(not bit or signed(v,*claim)
                       for bit,claim in zip(bits,claims)) for v in V)
    pb,nb,pt,nt=bits
    conflict=(pb and nb) or (pt and nt) or (pt and nb)
    check('ledger',compatible== (not conflict))
    good+=compatible; bad+=not compatible
print('ledger partial patterns coherent/conflict:',good,bad)
print('one-threshold operational pairs:',list(product((0,1),repeat=2)))
I=(0,1,2)
Q=((0,1),(1,2),(0,1,2))
# Direct extrema vs signed witness conditions, including the chosen member;
# exact context ranges checked for the examples, not a general checker.
for vals in product(V,repeat=len(I)):
  for p,O,k,s in product(I,Q,K,S):
    mem=[vals[i] for i in O]
    co=max(min(vals[i] for i in J) for J in Q)
    dc=min(max(vals[i] for i in J) for J in Q)
    check('member box',signed(min(mem),k,s)==(all(signed(x,k,s) for x in mem) if s else any(signed(x,k,s) for x in mem)))
    check('member diamond',signed(max(mem),k,s)==(any(signed(x,k,s) for x in mem) if s else all(signed(x,k,s) for x in mem)))
    # Open quantifiers applied to open-sensitive member expressions.
    opens=[min(vals[i] for i in J) for J in Q]
    check('exists open',signed(max(opens),k,s)==(any(signed(x,k,s) for x in opens) if s else all(signed(x,k,s) for x in opens)))
    check('forall open',signed(min(opens),k,s)==(all(signed(x,k,s) for x in opens) if s else any(signed(x,k,s) for x in opens)))
    check('exists open/co',signed(co,k,s)==(any(all(signed(vals[i],k,s) for i in J) for J in Q) if s else all(any(signed(vals[i],k,s) for i in J) for J in Q)))
    check('forall open/contra',signed(dc,k,s)==(all(any(signed(vals[i],k,s) for i in J) for J in Q) if s else any(all(signed(vals[i],k,s) for i in J) for J in Q)))
# Only one negative open does not prove negative Co, and open reindexing can alter a compound.
v=(2,2,0)
check('missing negative Co',any(min(v[i] for i in J)<2 for J in Q) and max(min(v[i] for i in J) for J in Q)==2)
v=(2,0,0)
check('open reindex mismatch',max(v[i] for i in Q[0])!=max(v[i] for i in Q[1]))
check('spatial frame mismatch',max(min(v[i] for i in J) for J in ((0,),I))!=min(v))
# Distinct authors vs distinct pieces; first available mathematical quorum,
# not a collector implementation. Permute 5 unique pieces (two same author).
pieces=((0,'a'),(0,'a2'),(1,'b'),(2,'c'),(3,'d'))
selected=set()
for seq in permutations(pieces):
    prefix=next(seq[:j] for j in range(1,len(seq)+1) if len({a for a,_ in seq[:j]})>=3)
    authors=tuple(sorted({a for a,_ in prefix}))
    check('distinct slots permutations',len(authors)==3)
    selected.add(authors)
check('schedule-dependent support',len(selected)==4)
# A closure-only illustrative DAG, deliberately NOT valid Cordial blocks.
# All closures see target, all blocks are nonforking by ancestry per author.
# The three individual ratifier closures lack q=3 distinct approving authors.
parent={'b':(),**{f'a{i}':('b',) for i in (1,2,3)},**{f'c{i}':(f'a{i}',) for i in (1,2,3)}}
author={'b':0,**{f'{x}{i}':i for i in (1,2,3) for x in ('a','c')}}
def closure(a):
    return {a}.union(*(closure(p) for p in parent[a]))
def approves(a):
    C=closure(a)
    return 'b' in C and not any(x!='b' and author[x]==0 and 'b' not in closure(x) and x not in closure('b') for x in C)
def support(D):
    return {author[a] for a in D if approves(a)}
outer=[f'c{i}' for i in (1,2,3)]
D=set().union(*(closure(c) for c in outer))
for c in outer: check('nested inner closure lacks support',len(support(closure(c)))<3)
check('pooled closure misleading',len(support(D))>=3 and sum(len(support(closure(c)))>=3 for c in outer)<3)
# Independent finite successor relation; malicious certificate omits branch.
succ={0:{1,2},1:set(),2:set()}
safe={0,1}
cert={0,1}
check('omitted successor',all(x in safe for x in cert) and not all(succ[x]<=cert for x in cert))
for k,n in counts.items(): print(f'{k}: {n}/{n}')
print('TOTAL assertions:',sum(counts.values()))
```

Executed stdout:

```text
ledger partial patterns coherent/conflict: 8 8
one-threshold operational pairs: [(0, 0), (0, 1), (1, 0), (1, 1)]
negation: 12/12
threshold weaken: 6/6
and: 36/36
or: 36/36
ledger: 16/16
member box: 972/972
member diamond: 972/972
exists open: 972/972
forall open: 972/972
exists open/co: 972/972
forall open/contra: 972/972
missing negative Co: 1/1
open reindex mismatch: 1/1
spatial frame mismatch: 1/1
distinct slots permutations: 120/120
schedule-dependent support: 1/1
nested inner closure lacks support: 3/3
pooled closure misleading: 1/1
omitted successor: 1/1
TOTAL assertions: 6067
```

**Return decision:** proposed only, all obligations open. Manager routes to Dev 1 and Dev 3 for comparison and integration; independent reviewer must scrutinize integrated statements and exact contracts. No T03 work, host cut, authority, or repository modification.
