# For: Manager — Re: C / DDL component GSLTs, Dev 1 first vertical slice
**26 December 2026, 16:56 PST · C-DDL-R01.1 · Private research receipt**

## TRANCHE / STATUS / BRANCH

**C-DDL-R01, D1.1–D1.3 — bounded PROVISIONAL.** Passed the independent finite checker exit tests on an actual B0/BCD record table and an actual new depth-4 child. Delivered concrete DDL-form specimens (including component composition), not a native admission or GSLT-to-OSLF correspondence result. No gate closure and no host work. The next gate is the native parser/admission/image and semantic-adequacy check. The experiment shows one way of retaining *all* logical premises instead of admitting proof by carrier name.

Read-only detached objects, clean before/after. No branches, commits, pushes, builds or repository changes:

| Object | Exact HEAD | Tree |
|---|---|---|
| node second-drop-opt | 946db6b7bd119a928300b1bce529093d4afa5234 | 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11 |
| MettaIL docs | e754e9a71c5bc9ae91ce12375f8d07424401f3b4 | e1d69d68b70ebfe18b707cb8e2de94b6760409a7 |
| MettaIL actual Cargo code | 8617ef98311f49623bdb90a261fc4bb7668c216a | c90eb6bd9276210da50b0f833007902486e78828 |

Read-only private scratch under .private/c-pins; fetched exact SHAs using provisioned CA, detached. Node lock SHA-256 805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5; HANDOFF SHA-256 27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d; seven direct MettaIL pins agree. Rholang-rs dependency 360a286142421d349504fdedce0f2d5d8e78391f as a manifest/lock reference only. Common packet SHA-256 0da85bc1e1f93f38ad0e8c919b6471ae995b46bae54e5d43a3e3882283ee4e73 (uploaded and recovered copy byte-identical); 5/5 member checksums PASS. Read AX-C01 source §§2–5,9,11, W02 decision §§2–4, contract, and companion checker as reference only.

## EXIT TEST

| Exit | Disposition |
|---|---|
| Actual source | CProofSlice.theory (3508 bytes), CComponents.module (3691 bytes); 1004 literal record bodies in records.tsv. 54 distinct constructor labels in each specimen (local static check); source forms taken from pinned terms/module fixtures. NOT RUN native. |
| Independent BCD | PASS, strict M=1; 3 actual AP+ factors; exact six-body support; exact Co W. |
| Child | PASS, rebuilt W on thirteen-body closure of B4, depth 4=M+3. Not a cast. |
| K / D checks | 104 positive checks including 96 signed-judgment controls; 96/96 direct independent valuation agreement on serialized replay. 16/16 expected rejections. Includes both AP− constructors and negative candidate product. |
| Caps | All 1004 local literal record bodies ≤43 UTF-8 bytes (limit 256); file size <65536. LALR states/items/unions, native readings, budgets, installation and OSLF generation NOT RUN. |
| Native execution | NOT RUN: no cargo/rustc/rustup on PATH or in ~/.cargo/bin; no toolchain acquisition. No actual DDL install, typed COMM, generated OSLF verdict or cost/replay run. |

Exact rejection labels: missing author → exact ordered factors; duplicate author → exact ordered factors; wrong coalition tag → proof judgment index; wrong context → proof judgment index; opposite sign → proof judgment index; incomplete closure → exact closure; reflexive not strict → strict later; negative Co omitted open → exact ordered factors; cyclic record → reference cycle; missing authentication → independent auth fixture; old witness cast as child → Co conclusion index; wrong M → computed M; false positive constant → constant threshold; negative AP missing candidate → exact negative AP candidate product; wrong absence substituted for fork → absence index; missing dependency → dangling ref. These are finite checks, not an exhaustive adversarial or native verification suite. 96 K controls use 12 formulas × 4 representative (p,O) indices × 2 thresholds, the satisfying sign at each; do not mistake these for the full valuation product.

## DECISIONS LOGGED — proposed, not approved

### D1.1 — component graph and signature

    sealed external AuthBody + finite scope/frame/row inputs
                      |
              DGraph (graph evidence, L finite data)
                      |
              KProof(d:DGraph) (signed proof data)
                      |
              CPolicy(k:KProof) (strict manifest and child)
                      |
              CFL witness producer/consumer (Dev 2, not this deliverable)

Native categories Author, Id, Ref, Rec, Open, Sign, Val and builtin Int. Rec is merely a transport carrier. The *logical* sorts below are intentionally finer than Rec; verified inhabitants must be produced by the checker. Data terms are prefix constructors with delimited arguments. No arbitrary equality quotient or rewrite returning Checked is installed. Module chain inherits once; the closed theory flattens the same productions. The finite algebraic L part is list nil/cons, exact finite enumeration/lookup, sums/tags, products, equality, folds, arithmetic and structural recursion. Its equations are applied by the external algorithm, not new equations in the specimen; e.g. Cl(x)={x}∪union Cl(p), lookup/cons decomposition, min/max and negation tables. No arbitrary L implication, dependent product types, universal trace induction, service fact or proof by declared sort.

| Logical operation / data | Actual DDL record form (argument names schematic) | Independent premiss checks / intended result |
|---|---|---|
| Id/Author/Depth/Body | i(n), A/B/C/D, Int, body(i,a,d,parentRefs,payload) | canonical immutable unsigned record, independent actual ID binding; root iff d=0, parent records exact; natural depth. Symbolic fixture IDs, not content hashes. |
| AuthBody | auth(i,eventIndex) | externally simulated trusted checked event map binds domain/role/id/author/depth/parent IDs/payload; the public auth term is only a pointer, never authority. Real A1 signer/canonical bytes external. |
| Valid_D / Prev | view(bodyRefs,authRefs), ctx(meta,view,stage) | exact unique body and receipt domains; all parents present, lower depth; d=1+max; ≥3 distinct direct parent authors at d−1; every own-author ancestor pair comparable. Root/Node recursive computation, not a status trust. |
| Cl | cl(h,a,idList) | exactly recomputed union of all parent closures plus a; duplicates rejected. |
| In | path(h,a,b,idList) | In0 singleton actual a; InStep every edge actual parent, endpoint and context equality. |
| Cmp | cmpL(h,b,z,path), cmpR(...) | respectively path b→z or z→b, tagged direction. Reflexive comparison possible. |
| Abs / Fork | abs(h,a,b,cl), fork(h,b,z,abs1,abs2) | both actual valid bodies, complete exact Cl, b absent; same author and both opposite abs for fork. No absence on incomplete data. |
| AP+ | ap(h,a,b,cl,path,cmpRefs) | exact closure, actual path a→b, every z with author(z)=author(b) in Cl(a) exactly once, comparison checked. |
| AP− | apAbsent(h,a,b,abs), apFork(h,a,b,cl,fork) | closed absence or exact actual fork witness z∈Cl(a) of b-author. Logical swap of fork orientation vs AX immaterial; both directions validated. |
| ApprBy ± | apby(goal,a,ap), apbyn(goal,negativeRefs) | actual a of goal member and positive AP, or complete product over ALL actual candidates of that author. Empty valid only if complete candidate set empty. |
| exact h | ctx(meta,view,stage) | immutable table identity, external scope frame/profile/dictionary/row registry/observer/generation/invocation/prior, exact view, actual stage; p and O are separate indices in goal. |
| finite L lists/products | nil, item(Int,Ref), link(Ref,Ref), slot(Int,Ref,Ref) | checked spine; list kind and reference targets checked; product keys in canonical order, no missing/duplicate/extraneous factors. |

**Data theorem D.** On admitted finite D, by induction on depth, graph traversal produces the unique exact closures, and a path exists iff membership in the closure. Closed absence is its true complement. Same-author comparison/fork exclusive and exhaustive (fork tests both directions). AP+ ⇔ membership and every specified comparison; its negation gives exactly the disjunction AP−, constructive by finite enumeration. Hence an actual APBy witness or the complete negative product, never both. View incompleteness, unverified authentication or resource refusal leaves the judgment unestablished. The checker models A1 by a sealed external fixture map, not real signatures. A0/static fault and honest unique chain/no skips are assumptions of the all-trace theorem, not facts proved by graph syntax. Our finite graph check permits other lower-depth direct parents and ≥3 distinct preceding-depth authors, as AX A2 requires, not an accidental exactly-three restriction.

### D1.2 — exact signed K correspondence

Goal literal goal(h,p,O,sign,k,formulaRef); k=b or t, pos ≥k, neg &lt;k. No p∈O requirement. Constants f,b,t; atom(n) is an admitted ground dictionary ID; apAtom(i(b)) is derived from graph proof evidence, not a freely supplied valuation. Formula record constructors constant, atom, apAtom, notF, andF, orF, boxF, diaF, allF, exF; Co=exF(boxF(A)), Contra=allF(diaF(A)). Exact indexed constructors below. A fold's All checks every ordered key and matching goal; One checks actual admitted key and exact goal. Binary key 0/1 maps AX 1/2. Member key A/B/C/D maps 0/1/2/3.

| K introduction form | Positive W | Negative W | Precise change of index |
|---|---|---|---|
| constant | unit(goal) if c≥k | unit(goal) if c&lt;k | same h,p,O |
| ground atom | row(goal,dictionaryId) if row≥k | row if row&lt;k | external exact row h,p,O,n, complete 4×5 family |
| ApprBy | apby actual AP+ tuple | apbyn full AP− product | exact D from h; p is author; b fixed |
| notF | wrap(goal, negative child at complement threshold) | wrap(goal, positive child at complement threshold) | h,p,O unchanged, b↔t |
| andF | all(goal,slots) | one(goal,key,factor) | both subformula indices same h,p,O |
| orF | one | all | same |
| boxF | all | one | child index (h,j,O) for j∈O |
| diaF | one | all | child index (h,j,O) for j∈O |
| allF | all | one | child index (h,p,J) for J∈Q |
| exF | one | all | child index (h,p,J) for J∈Q |
| signed weakening | weak(goal,+t source) for +b | weak(goal,−b source) for −t | exact same formula/index; no other coercion |
| unpack/cut/structural L | projection of exact All, case of One with all typed branches, unwrap, substitution/cut | same | normalize at original indexed type, then check; general normalizer NOT implemented |

All rows: **native syntax candidate + externally checked**, not native rules issuing W. Exact arithmetic/semantic side conditions are external. Modality constructors are *object proof data*; not an assertion that native generated modalities are these K folds. Rewrites needed to internalize graph/proof validation would be an explicit operational finite machine (state includes full checked table, worklist, exact indices and terminal success only after checking every factor), then generated OSLF reachability/matching to checked terminal state; no rule Rec→Ok by shape. No such native state machine implemented. Weak is implemented as a checked admissible wrapper; canonical transformation/normalization and elimination are mathematical operations not a checked arbitrary input language in R01.

**Relative soundness/completeness.** Fix one immutable, independently admitted complete finite context h, with total exact typed atomic rows and finite frame Q; interpret AP via D theorem. Define v from AX K1. At constants and ground leaves truth of a signed comparison is equivalent to the checked row condition (for APBy use D theorem, including empty product). Induction on formula: neg maps threshold to the complementary value and reverses sign (v'=2−v); min≥k requires every factor, min&lt;k exhibits one actual factor; max≥k exhibits one and max&lt;k requires all. Each factor exactly changes p or O according to its connective. Thus every checked canonical constructor implies the comparison (soundness); every true signed comparison yields a finite constructor tree by the same decomposition (completeness), taking an admissible tag by finite enumeration. Structural induction on proof gives weakening; projection/case/unwrap at the defined types, and substitution preserve judgments by construction. On finite immutable acyclic reference tables, expand each handle at its expected kind, inducting in topological order: the same tree is recovered, indices and factors unchanged. Conversely any finite tree in the supported bounded range can be numbered postorder, with explicit list cells for every product, translated to a DAG, then checked by the same rules. This is adequacy of the **external checked representation relative to admitted data**, not native OSLF adequacy, not a certified kernel metaproof, not completeness under fixed physical budgets. General atom dictionary/ground-object admission and native canonical codecs remain obligations. In particular, an arbitrary record of Rec does not denote W.

**Encoding/range/identity.** Every field is an exact scalar or bounded local reference (nonnegative Int &lt;2^31 in the private verifier), so even a big product is a chain of constant-arity records. The fixture-specific independent table bound is 10,000 records, not a node limit. Each record forms one literal term body; 1004 bodies, max 43 bytes. Snapshot the table + external data, verify references resolve and no cycles anywhere, check every reachable constructor and precise index. A checked proof identity is (canonical table identity, h handle, p,O,sign,k, formula handle, proof handle); local tags and reference numbers cannot be transplanted. Table manifest SHA-256 c42fd247151d36729dd5d5680151f90c5ffc5760b5ac10d3cb62b2741ad95428; serialized fixture SHA-256 a8c9f2cbcceb5d5815eb685ca0eaaea57191d18368acdffedae2b3bf2c5799a8. SHA is custody/experiment identity, not production authentication; Python snapshot copies input, logical results live only in that invocation. Production must bind actual BLAKE3 theory identity, exact external checked data and canonical records to cryptographically verified domain/scope, and enforce bounded acquisition/decoding before work. No arbitrary hole expansion, cross-table handles or claim that 43 bytes bounds work. Native reading count/table budget still untested. A Python resource exception is not negative evidence or an accepted proof.

**Schema reconciliation needed:** local open numeric keys are incidence order (BCD=0, ACD=1, ABD=2, ABC=3, ABCD=4); AX reference Python enumerates ABC,ABD,ACD,BCD,ABCD. Same five sets, named tags must be canonical; map by actual tag, not raw integer or position. Preserve all five for universal/negative exists and only four triples for strict C. AX K0 permits complete rows indexed by O; COM-02 pointwise GZ valuations are a narrower O-independent family. The synthetic row controls use AX's explicit context index, not a claim of COM-02 pointwise adequacy. ApprBy rows are derived and O-independent. Manager to reconcile wire order/row model before publishing canonical bytes.

### D1.3 — strict C and actual source witness

In the table, body IDs 0,1,2=B0,C0,D0 and 10,11,12=B1,C1,D1. Authenticated body events are simulated and independent of derivation. Actual direct parents of each later body are [0,1,2]. Six-body view exact. Actual DDL-body excerpt (the complete literal table and declarations are in ZIP; numeric left column is the record table key, not DDL syntax):

    84  ctx(0,r(83),0)
    132 goal(r(84),B,ABCD,pos,t,r(131))
    133 goal(r(84),B,BCD,pos,t,r(130))
    157 ap(r(84),i(10),i(0),r(149),r(153),r(156))
    158 apby(r(134),i(10),r(157))
    176 ap(r(84),i(11),i(0),r(169),r(173),r(175))
    177 apby(r(159),i(11),r(176))
    195 ap(r(84),i(12),i(0),r(188),r(192),r(194))
    196 apby(r(178),i(12),r(195))
    201 all(r(133),r(200))
    202 one(r(132),0,r(201))
    207 manifest(r(84),0,BCD,i(0),r(206),r(202),1)

Anchor b=B0,min BCD=B, depth r=0. For B1 closure {B0,C0,D0,B1}, b-author filter {B0,B1}: actual B0 self and B1→B0 comparisons. For C1 and D1 respective closures include roots and self; filter {B0}; path and comparison checked separately. All exact B,C,D and One exact BCD. Strict manifest rechecks actual tuple author/depth>r, exact union of actual closures equals the entire supplied view, positive Co outer index (h,min J,I), actual chosen One tag and actual three leaf IDs equal tuple; recomputes M=max=1. The reduced five-body support with B0,C1,D1 yields a valid separate positive W (330), but strict manifest 335 is rejected solely at later-depth premise. Reflexive AP is preserved.

Child schema checked by actual fixture:

    114 ctx(0,r(113),1)
    268 one(r(208),0,r(267))
    269 child(r(207),r(114),i(40),r(268))

B4 with parents B3,C3,D3; each layer 2–3 similarly uses the three previous actual bodies. Exact C(B4) contains 13 bodies. New stage, graph-domain/anchor equality, depth 4≥1+3, actual proof rebuilt by enumeration (can use reflexive B0), no H/F classifier. ObserveC checks actual path in newly acquired complete C(y) when d(y)>M. RatifyC checks new closure and depth then enumerates all actual candidate triples and AP evidence, building new All/One at (h_y,author(y),I); old constructor bytes cannot be transported. Child schema here checks supplied newly built proof, rather than a native producer. Conditional depth metatheorem from W02/AX: at least two original honest approvers; Prev intersects these, honest chain implies observer includes b beyond M. Honest b implies all observers approve, so parents suffice at M+2. Faulty b unique F in J: at M+3, all-H preceding parent quorum carries two actual H approvers plus b reflexive, or faulty parent z includes b; its own-author consistency and three preceding-depth parents beyond M ensure all those actual parents approve inside its closure. In both cases finite search yields a triple. This is graph-only all-valid-y induction under A0,A1,A2 and honest chain, not inferred from the single B4 run and not an exact original strict-pack recovery guarantee. G-only strict-pack counterexample and raw causal-log incompatibility retained; no raw ancestor drop or new effect policy.

## ESCALATIONS — Manager to route, not direct dispatch

**Dev 2:** use explicit proposal type CheckedW(h,p,O,s,k,A,proofRef) distinct from UnverifiedRec(table,ref), exact context and slot result type. Use independent checked leaf outcomes before building All/One, and same exact domain/generation/invocation/stage, one-shot authority distinct from proof handle. W02 B1–B4 lease, owner generation close vs local mark, literal mode transitions and future staging are external obligations, not satisfied by a proof-data constructor. Missing/incomplete, Refused, Budget, Cancel/Retired distinct from finite negative W. Logical product keys aren't runtime result-slot authority. No arbitrary result-label trust.

**Dev 3:** primitive interface valid/closure/path/cmp/fork/AP+/AP−/ApprBy ±, then strict triple and bound, as above. Distinguish D-only closure acquisition/verify from S selection manifest and live occurrence; old negative not monotone. RatAt is reflexive, not revalidation of original Q^C. Anchor identity exact. Real signatures/authenticated canonical IDs stay service primitive.

**Dev 4 exact feasibility requests:** (1) run standalone parse/install and bounded literal parser on the supplied NativeProbe.rs.txt in a permitted isolated test environment; report first exact refusal, actual LALR counts, distinct readings and work limits, stored hash, generated image; also module parse/elaboration separately, comparison of presentation after explicit naming. (2) determine supported route, if any, from module export canonical value to node installation, without changing current standalone install contract. (3) show a minimal actual checked finite rewrite-state machine with table chunks and generated OSLF accepted terminal, rejecting wrong h/tag/body and budget exhaustion without negative W; identify gap if faithful graph dereference/evidence mechanism not present. Do not equate bare constructor parsing or where matching with validity, or patch source/limits. This slice does not request host implementation, protocol branch, new consensus or live action.

## SURPRISES / source grounds

- Node rholang/tests/f1r3lang_ddl/{UnivAlg.module,Rholang.module}, f1r3lang_ddl.rs: actual Theory params, inheritance, labelled judgement syntax, exports are visibility, module parse/elaborate separate. Node rholang/src/rust/interpreter/f1r3lang_ddl.rs:16–34 (module source resolver), 241–282 (source gates/refusal), 369–436 (grammar admission, name match, canonical storage). MettaIL-code mettail-elab/src/lib.rs:198–261 (stable named unique module exports, canonical module), 272–315 (standalone theory parameter rejection). The diagnostic recommends installing a module that applies parameters; node install path takes a single closed Theory. No proof of node module installation or source-equivalence of module vs flattened install tags.
- Minimal exact blocker: IntrinsicRefusal.theory mirrors rholang/tests/f1r3lang_theory_install.rs:425–460. R(x:Elem): if intrinsic is_one(x) => (b:Flag) then (One) ~> (Two); pinned refusal starts “rewrites with an intrinsic premise are not supported” (10:...). Same unconditional R: (One) ~> (Two) is expected to install by that test. Source inspection only, NOT RUN. No hidden intrinsic graph/AP checker in DDL. Genuine conditional *rewrite* premise syntax exists in f1r3lang_oslf/regex_nullable.theory, e.g. NullableCoreStep : if S ~> T then (NullableCore S) ~> (NullableCore T); not an arbitrary host predicate. Operational rewrite implementation is open.
- Native proof shape ≠ derivation: e.g. goal(...)+unit for false constant, or One with wrong tag, are transport grammar terms; external rejection demonstrated. Native OSLF image generated by default declaration on actual stored canonical theory hash, f1r3lang_oslf.rs:53–82, check verdict :921–977. Logical modal image operational, not automatically K min/max or graded rows. Unresolved/budget are distinct in check; Decide maps non-budget unresolved to DoesNotHold for operational guard (not semantic negative). Existing f1r3lang_oslf.rs tests, regex_nullable and withheld fixtures only read; no assumption of total termination/completeness.
- Actual caps: lalr/src/build.rs:11–13, 4096 states/32768 kernel items/1048576 unions. Node f1r3lang_ddl.rs:636–675, 720–756: 256 term-body bytes (holes count shortest spelling), 64 distinct readings, per-byte parse units 128*(body+1) and returned results allowance 64+4*body; use capped parse_term_template_readings_of, not test helper that bypasses cap. Node stored value/tag BLAKE3 separate from proof ID.
- Smallest where-pattern blocker from f1r3lang_where_e2e.rs:1105–1174: collection nested in typed where pattern wrap(box([${_}])) refused as not first-order; ordinary receive pattern box([${x},${y}]) supported by test; outer wrap(${_}) can match whole collection. A typed guard of form c matches (Boxes:E`wrap(${_})`) is a shape check, not dereference or proof checker. G-8 (rule 4) narrows actual typed where surface, ordinary term matches refused. G-7 method guard refusal example length, no arbitrary calls. f1r3lang_where_binders.rs:96–166 tests refusal for binder-reachable sorts. No unsupported dependent typing or arbitrary host invocation disguised as DDL syntax.
- G-6 arithmetic/operator error fail closed; CA-35 closed-template equality charged, every evaluated guard including failures charged; G-9 and guard_record_carrier_spec.rs:369–420 different carrier/order logs and costs, own replay agrees, not equality of independent play logs. O-1–O-5 decisions are optimizations, not new semantics. Full replay/host adjudication remains Dev4; no changes to refusal/cost/ordering/replay, no use of live network for tests.

## Ran / Not run / Only read / NEXT

**Ran:** exact detached source fetch/pin verification and clean checks, common archive digest and 5 member checks, private Python 3.12.16 (standard library) `python slice.py` and `python verify_saved.py`; output run.txt / replay.txt; package hashes and ZIP integrity. The checker is original to this slice, compares formula valuation independently of proof reconstruction, and uses AX as specification rather than running the AX companion as an oracle.

**Not run:** native DDL/module parser, standalone installation, admission counts, BLAKE3 image generation, native guarded receipt/rewrite/OSLF correspondence, crypto, network, host runtime, native cost/replay, service and all-execution liveness. AX general L normalizer and full T trace semantics are not encoded; no general proof assistant claim. Manager-supplied native test counts not my rerun. No attempt to obtain another toolchain or change any pin.

**Only read:** above exact fixtures, implementations, tests, HANDOFF, decisions (G6–G9, CA35, O1–O5 selectively), common W02/AX. The entire replay/records/casper implementation and full design tree remain later Dev4 scope; no claim reviewed every mechanism.

**NEXT:** Manager reconcile numeric keys, context/valuation identity and trusted/event/checked slot API; invite independent reviewer scrutiny of this finite relative proof; Dev4 native admission probe; then specify a bounded native validation-machine-to-generated-OSLF soundness theorem or faithful external checker interface with measured acquisition/verification limits. No gate acceptance before review. Preserve prior COM-02/CM v6/SRC/Q2.2 negative results, W02 B1–B4, and blocked integration.

**Accompanying private ZIP:** For-Manager_Re-C-DDL-R01-Dev1-Private-Specimens_2026-12-26_1656.zip (SHA-256 93d421f0b71c77a7348e6c41f910bd8b0385499b35e12c3cdd13a79803dc48fb). Includes both DDL specimens, raw literal record table and exact serialized fixture, independent checker and saved-fixture verifier, minimal refusal input, uncompiled native probe draft, logs, README and checksums. No upstream source changes.
