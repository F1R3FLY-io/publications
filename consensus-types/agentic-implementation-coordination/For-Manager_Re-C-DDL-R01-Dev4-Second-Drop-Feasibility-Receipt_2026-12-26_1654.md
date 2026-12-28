# For: Manager — Re: C-DDL-R01.4 / Dev 4 second-drop feasibility receipt R01
**26 December 2026, Pacific | Dev 4 | private, source-only P0-B reconnaissance**

## TRANCHE
C-DDL-R01.4 / D4.1–4, targeted refresh of T02-A. Common C-CFL-DDL packet and AX-C01 proposal are inputs, not an accepted specification. No new tranche, accepted base change, host cut or downstream dispatch.

## STATUS
**Source custody VERIFIED; bounded language substrate PRESENT; C encoding/proof adequacy NOT VERIFIED; runtime NOT RUN; P0-B and live integration BLOCKED.** The second drop permits a useful next *offline* fixture: finite typed proof data, separate channels, joins and reaching guards. It does not provide an authenticated C principal/closure/selection service, dependent proof typing or a verified proof-to-host-effect gate. A final judgment must remain outside the term calculus until its exact rules and the external contract are independently accepted.

## BRANCH
Private isolated git directory only; fetched the four exact objects with the provisioned trusted CA, detached checkout at each in turn, clean status at each, now detached at 946db6b7. No TLS bypass, moving-head checkout, tracking-branch creation, edits, commits, pushes, CI, PR, issue or remote mutation. Reserved namespace consensus-types/T02 (and any subsequently authorized tranche), protected consensus-types/integration and consensus-types/measuring unchanged. Dev 4 is sole later integrator on explicit dispatch only.

## EXIT TEST
### 1. Exact input custody and delta
Repository F1R3FLY-io/f1r3node-rust; branch context is not checkout authority. Local HEAD/tree from `git rev-parse HEAD HEAD^{tree}`:

| Exact detached HEAD | Tree |
|---|---|
| 946db6b7bd119a928300b1bce529093d4afa5234 | 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11 |
| 2cdd431665690fa70e722804ce2c1bcf4273d5c9 | c65e0156037c21c8f92e2ebcb17463aa679f8bd7 |
| 575e9d9e98e9786ed273b57335e3a1358b1cdb8c | a8b3478e6a7b41144504d39c143fcc522d6c8820 |
| 6410324ed517f7001899aebee45a5f2a3006fead | 76497e60fb6bf72404de5ae610b05085e8c20b14 |

- `Cargo.lock` SHA-256 946 and 641: **805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5**. 2cdd and 575: **4aab176f751f0f65089dba64bc2bf6a90250c885c277fd2031b8a4926e74bf2f**. HANDOFF.md unchanged **27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d**. Seven direct MettaIL pins unchanged at 8617ef98311f49623bdb90a261fc4bb7668c216a; 13 lock package entries same pin; 3 rholang-rs lock entries 360a286142421d349504fdedce0f2d5d8e78391f; Rust declaration stable 1.97.0. No separate dependency build.
- Old→comparison: 44 files, +9410/-997; guard conditions/refusal, pure evaluator, reaching binding/OSLF, matcher, trace accounting/replay and tests; lock unchanged. Comparison→research: 33 files, +3825/-201; optimized metering, compiler, history cache, allocator and environment; lock, deny config, node/rholang/rho-pure-eval manifests change. **No Casper production source changed in this latter diff.**
- The raw 946 commit identifies 6410324ed517f7001899aebee45a5f2a3006fead as first and 2cdd431665690fa70e722804ce2c1bcf4273d5c9 as second parent. Direct parent headers verified; broader ancestry not proved (shallow). 641→946 two-tree delta is precisely: A casper/tests/guard_record_block_hash_spec.rs; A docs/f1r3lang-ca/decisions/G-9-guard-record-carrier.md; M docs/f1r3lang-ca/throughput/builtin-types-probe.md; A rholang/tests/guard_record_carrier_spec.rs; M rholang/tests/opt_t_p1_builtin_literal_spec.rs. No production Rust, manifest or lock difference. Hence same production **source**, NOT equivalent tested binary/environment or independent-play semantics.
- Common packet SHA-256 0da85bc1e1f93f38ad0e8c919b6471ae995b46bae54e5d43a3e3882283ee4e73, all 5 listed SHA256SUMS entries verified; uploaded copy matches earlier materialized bytes. Read common contract, W02 receipt, AX-C01 source/checker; did not independently establish their theorem or execute checker.

### 2. Actual language and checker edges (paths relative to 946)
Use prefix R = rholang/src/rust/interpreter/. Line anchors below refer to exact pinned tree; shortened type paths only.

| Edge | Source / concrete signature and restriction |
|---|---|
| Offline parsing/elaboration | R/f1r3lang_ddl.rs:16 `parse_module(source: &str) -> Result<ModuleFile, Diag>`; :22 `parse_theory(&str) -> Result<TheoryDecl, Diag>`; :29 `elaborate_module(entry: &str, sources: &[(&str,&str)]) -> Result<Presentation,String>`; :132 `elaborate_theory(&str) -> Result<ElaboratedLanguage,String>`. Offline module import tests are not dynamic node module installation. |
| Installed theory | same file :136 `language_content_commitment(&ElaboratedLanguage) -> [u8;32]`, :372 `grammar_admission(&GrammarCoreV1) -> Result<(),String>`, :434 `theory_install_outcome(name:&str,source:&[u8]) -> Result<StoredTheory,String>`; :507 async `perform_theory_install(space:&RhoISpace,cost:&_cost,state:&TheoryInstallState,name:&str,source:&[u8],recorded:Option<&[Par]>) -> Result<Vec<Par>,InterpreterError>`. Accept/refuse recomputed on replay; :486 recorded_install_agrees. Fixed URI rho:f1r3lang:theory:install, accepts named theory source bytes + ack. |
| Lifetime | R/f1r3lang_theory_store.rs:76 lookup; :109–135 name/value/claim channels; install uses claim token and stores canonical theory value/name as RSpace state. Persisted content identity is distinct from memoized image; not authorization to reinstall or mutate a live state. R/f1r3lang_ddl.rs:580 stored_theory_image. |
| Structural/actual checks | R/compiler/sort_check.rs:135 `check(&AnnProc)->Checked`, :193 check_noting; pre-normalization lexical check, R/compiler/theory_check.rs resolves actual installed theory, category, template and typed holes; R/compiler/compiler.rs skeleton and compilation. R/interpreter.rs:224 refusal path. Theory selection/tagged term reflection and matching via R/f1r3lang_ddl.rs:820–937. These check term sorts/shape, not derivability of a dependent judgment or ownership. No typed-channel URI or extrusion; term payload on plain channel refused, no arbitrary seals containing typed terms, no cast. |
| OSLF / guarded receive | R/f1r3lang_oslf.rs:63 `stored_theory_logic(&StoredTheory)->Result<TheoryLogic,String>`; :550 `unserved(&LogicImage,&SortedCondition)->Option<String>` rejects repeated pattern variables, non-first-order/unserved schema and mixed comparisons in this OSLF path; :800 `reaching_back(guard:&Par,arity:usize,earlier:&[Par])->Option<Par>`; :877 resolve; :921 `check(&self,guard:&Par,candidate:&[Par],budget:&Cost)->(WhereVerdict,i64)`. Holds / DoesNotHold / Undecided(cause); :969 maps budget undecided distinctly, other unresolved to no hold. Runtime checker over generated logic, *not* completeness/adequacy for proposed K/C or arbitrary binder/collection/dependent logic. |
| Guard/replay | R/compiler/guard_check.rs:19–55 rejects methods, lambda, application, Pi, path map in guard; R/guard.rs evaluates supported pure operations; R/f1r3lang_oslf.rs:1028 decide/:1065 work and R/reduce.rs connect to storage. rspace++/src/rspace/guard_pass.rs:40 pass enumerates eligible tuples in canonical data-hash order, charges work to budget, starves with exhaustion, not a proof that independent play order agrees. |

Bounds: theory name <=128 bytes, source <=65536 bytes (theory store and ddl); *written term body* <=256 bytes including shortest hole spelling, <=64 distinct parses, per-body parse budget 128*(bytes+1) (R/f1r3lang_ddl.rs:636–755); grammar admission further restricts table resources. Not a global 256-byte serialized proof cap: assembled values, captures and recursive proof data must be measured with real payer/budget, checker and storage limits. No arbitrary-sized proof promise. Native syntax is `new s : W`, `W:E` term literals with backticks/hole identifiers, theory-scoped fresh channels, join (&), sequential (;), nested receive. Guard comparison and OSLF matching are different supported paths, not arbitrary mixed formulas. Reaching subjects/templates refer back to nearest lexical bound variable; simultaneous join bindings supported. Unforgeable channel scope is not a durable invocation lease.

### Concrete source specimen and refused control
Existing rholang/tests/two_bind_forms_spec.rs:39–111 (source test, **NOT RUN**). Theory W with sort E; constructors a, b, w(E), p(E,E), n(Int). Install exact fixture THEORY bytes through rho:f1r3lang:theory:install with ack, then evaluate:
```rholang
new s : W, t : W, u : W in {
  for (@W:E`${c}` <- s & @W:E`${d}` <- t where d matches (W:E`w(${c})`)) {
    @"fired"!(true)
  } | s!(W:E`a`) | t!(W:E`w(a)`)
}
```
Expected fired count 1. Change final w(a) to w(b), expected 0. Existing harness uses isolated in-memory state, i64::MAX budget, seeds [1;32] install/[2;32] evaluate, typed send/receive and reaches across join; sequential earlier-subject variant present too. This is a language specimen, not C or a cost bound.

Refused replay control, rholang/tests/guard_replay_commit_spec.rs:219 `a_recorded_comm_whose_guard_does_not_hold_is_refused_on_replay`: for recorded false/true, play_then_replay(false, recorded, 1); leader intentionally commits, fired 1; follower guard false, fired 0, UnusedCommEvent, roots differ. :234 true control (both modes, honest/forced play, input 5) fired 1/1, no refusal, equal root; :246 honest false emits no COMM, fires 0/0, same root. Expected assertions, not outcomes observed. rholang/tests/guard_record_carrier_spec.rs adds paid guard-pass carrier/starved/refusal/moved/removed/changed charge tests; casper/tests/guard_record_block_hash_spec.rs commits carrier into hashed block content and tests mutation refusal. No new fixture executed.

### C capability register for Dev 1/2 (through Manager)
N = native substrate; F = candidate finite encoding under caps, not certified; E = external authenticated capability/checked contract; U = unsupported or unverified here.

| Component / exact canonical C input | Grade & realization boundary |
|---|---|
| D: finite event graph terms, author/depth, references, explicit event/anchor IDs | F: use first-order constructor sorts; within caps split data into named leaves. E: signature, canonical event bytes/hash, actual ancestry closure and unique authors/depth, fork evidence, pin/retention. Do not trust claimed fields or confuse a term content tag with an authenticated event. |
| K: context-indexed signed judgments, AP+/AP-, ApprBy, membership, five open rules | F for explicit constructor tags and separate leaves; N joins/typed transport; E exact rule/side-condition validation (including complete ancestor graph, signed negation/fork checks). U native dependent typing, implicit open certificates or theorem-level adequacy. Negative fact is not absence in tuplespace. |
| L: finite product/sum witness/rule data and bounded DDL rewrite/checking | F explicit term constructors/rule fragments; N generated first-order OSLF fragment; U general metatheoretic quantification, induction and adequacy; E assumptions G/S/I and any external checker. No admissible cast or honest classifier. |
| CFL/R: one-shot local transport, joins, reaching guard, exact pack provenance | N fresh scope, send/consume, joins, reaching matches; F explicit finite proof bundles and branch tags (must validate exact rules, no untyped extrusion); E owner generation, invocation, capability, retention and post-close lease retirement. U cross-deploy typed capability and unrestricted mobile proof channel. Not valid to grant host permission by receiving a witness. |
| BCD strict example | Six exact bodies B0,C0,D0; B1,C1,D1 each referencing all roots; b=B0, r=0, J=BCD, A silent. F encode six body references/three independent checked AP+ leaves and `All(BCD)` → `One(BCD)` explicit inclusion. E validate signatures, exact closure and *strict* later depths of B1,C1,D1. B0 reflexive AP may hold but must be refused as a later approver. Four triples/five signed opens and exact pack provenance must be frozen by Dev1/2; not a native library. M=1; depth>1 sees b; depth>=4 new checked reflexive Co in the new context (>=3 for honest anchor), never local depth→clock inference. |
| G/S/I, C selection, V ablation and authority | E bounded aligned S service separate from ordinary eventual synchrony; G0–3, S0–3, I0 assumptions and independent review. R exact provenance stronger than V ablation; compare declared records. U host C API and durable C selector. |

Suggested minimum *next* offline experiment after Manager sends accepted Dev1/2 rule table: explicit proof-data declarations, exact 6-body fixture, independent checking of 3 positive witnesses, typed join/pack, refused B0 as strict later approver, wrong context, fork/missing ancestor, false or exhausted guard. The W fixture proves only transport syntax by source inspection. Missing proof type constructors and caps measurements mean C is **not yet shown executable**. No new code or runtime fixture supplied upstream.

### 3. Host call graph and effect-gate contract
Casper paths relative to pinned tree (prefix C = casper/src/rust/). The validation/engine split and CBC/V6 commit edges remain existing host facilities, not C:
- C/engine/multi_parent_casper/validation_dispatcher.rs:307 validate_contents, :364 `engine.check_block(block,snapshot.dag())`, :365 observe on structural success; surrounding shared validation chain (hash/signature/summary, shard/parents/dependencies and other checks); observe can precede DAG insertion and is not a final execution acceptance. C/v6/engine.rs:397 `check_block(&self,block:&BlockMessage,dag:&KeyValueDagRepresentation)->Result<Result<(V6Body,Vec<R>),String>,CasperError>`; :417 `observe_block(&self,block:&BlockMessage,body:&V6Body)` counts and observes attestation. Do not call observe on merely well-formed or C-selected data. C/v6/gate.rs:377 `admit(&mut self,input:&GateInput)->Result<&GateEntry,CasperError>` is current wallet/deploy admission, not a C certificate gate.
- C/v6/backend.rs:14 ExecutionBackend, async `execute(&self,pre_root:&StateHash,block:&BlockMessage)->Result<Self::Record,CasperError>`, `replay(&self,record:&Self::Record,block:&BlockMessage)->Result<StateHash,CasperError>`, :28 execute_after and :37 replay_after additionally `&Prior`. Concrete C/v6/executor.rs:608 execute, :683 replay/:694 replay_recorded. Execution record has target/pre/post roots, envelope IDs, encode/decode/digest; C/v6/record.rs:91–113. BlockRecord carries gate, settlement, roots, system deploys, cost/void (C/v6/block_record.rs).
- C/v6/engine.rs:613 `linearize(&self)->Result<bool,CasperError>` uses order_floor, :717 async tick, :569 `state_floor(&self)->Result<Option<BlockHash>,CasperError>` requires executed roots and attestations; :789 async `create_block(&self,snapshot:&CasperSnapshot,validator:&ValidatorIdentity,selection:DeploySelection)->Result<BlockCreatorResult,CasperError>`, signs near :948. C/engine/multi_parent_casper/finalization_runner.rs:921 commit_order vs :940 commit_lfb, :745 commit_state_floor/:764 commit_lfb, :1055 validate_commit against current DAG. Ordering and executed/final state are separate; no C substitution, state floor cannot be inferred from C proof or callback.
- C/util/proto_util.rs:647 processed-deploy all bytes and :904 block hashing; C/validate.rs signature/hash validation. Guard-record content authenticated by block signature/hash *and* replay checked. R/rho_runtime.rs:267 `rig(&self,log:Log)->Result<(),InterpreterError>`, :269 `check_replay_data(&self)->Result<(),InterpreterError>`, :280 `guard_replay(&self,pre_state:&SoftCheckpoint<Par,BindPattern,ListParWithRandom,TaggedContinuation>,term_log:Range<usize>)->Result<i64,InterpreterError>` (all async). :839 recomputes guard debits for sealed mode; without seal records returns 0. Search work is separately recomputed from pre-state and the term-log range (:274). A valid hash alone is not a valid record or C decision.

| Prospective input/effect | Current available | Missing precondition / future requirement (not existing API) |
|---|---|---|
| Event accepted into graph | Existing signed block, digest, intake and dependency checks | canonical client C event→host mapping; independently checked full exact closure, author/depth/fork and ancestry; accepted, pinned bytes and graph generation; never merely a structurally valid block. |
| Proof selects anchor/order | Native terms/guards only, existing CBC linearize | one scoped external C decision/sealed input per invocation; signed rule/context version plus exact BCD-style E/pack, checked AP, strict author/depth, admissible anchor/no fork; selector holds read lease across ack, owner generation closes synchronously, retirement async, next-poll staging; stale/replayed authority fails closed. |
| Bounded availability/selection | Existing DAG storage, not S guarantee | authenticated G and separate selection transport/store, pinned callbacks leases, bounded S with explicit time/service assumptions, retention/GC contract and missing-source refusal. Do not exclude causal-log faulty forks by C anchor nonfork property. |
| Admit, execute and commit | Existing gate, backend, execution replay, ordered vs executed floors | external adapter verifies actual replay of authenticated log at exact pre-root with record/cost/charge/payer/settlement/void identity and replay post-root; accepted finality and durable order/state checks independently. Scoped one-shot authorized effect after verification, never arbitrary witness-to-host callback. |
| Sign/publish | existing ValidatorIdentity/create_block | accepted explicit boundary dispatch, exact client-equivalence evidence, identity and signature domains, authorized ordering protocol and no change to charge/refusal/replay. |

Identity discipline: C event hash/signature/author identity, graph context and proof pack, typed-theory BLAKE3 content label, RSpace roots/COMM/data identity, block hashes, v6 domain-separated record digest and deployment/seed/REV accounting are different domains. Evidence manifest SHA-256 is another; never compare equal-length digests as interchangeable. Observer consumes recorded authenticated log + **actual replay** at bound pre-root, not synthesized independent plays. Existing independent plays can choose distinct valid carriers with different search-only cost; replay is to that record, not a claim of globally deterministic multithread play.

### 4. Runtime and risk register
- CA-37 **UNRESOLVED; source path found**: R/reduce.rs:291 join_error formats Tokio JoinError (cancelled/panicked); task failure paths :320/:663 can inject diagnostic into InterpreterError. C/rholang/runtime.rs:1067 UnexpectedSystemErrors(eval_result.errors); :117–120 formats close failed text; :933–949 traced close records failure + log. C/v6/executor.rs:1024–1045 clones failed deploy into record, void d, post-root=pre-root; C/v6/block_record.rs:273–289 serializes system deploys, :418 encodes proto; models/src/rust/casper/protocol/casper_message.rs:1468–1477 serializes failed error_msg. C/rholang/replay_runtime.rs:580–585 calls replay_failed_close; :713–724 explicitly compares recomputed full failure string against recorded, refuses system_deploy_error_mismatch on difference, then checks trace consumption. C/v6/executor.rs:1179 prefix; :1189 class checks; :1342–1360 accepts expected close-failure class with root/cost validation, not the preceding string-mismatch ReplayFailure. Thus task-specific diagnostic content is potentially authoritative and can cause replay refusal/liveness failure if it differs across executions. It is not shown contained. Cancellation reachability during a close and cross-runtime reproduction NOT RUN; test exact record bytes and same-class divergent diagnostics before approval. Do not edit refusal text.
- CA-33: C/v6/executor.rs:267 and :340 enable charge_storage_left_in_space in play/replay; R/accounting/mod.rs:255 enables shared storage rule; absent rule returns default, R/accounting/storage_rule.rs tracks data/continuation payer/taken. Gate is v6 path, not global legacy semantic equivalence. Verify same charges after shared/sharded storage.
- CA-36: R/dispatch.rs:88 deterministic Blake2b512Random::merge; crypto/src/rust/hash/blake2b512_random.rs:180 merge; R/merging/rholang_merging_logic.rs:127–132. Same inputs/order is code-level deterministic intent; **no Scala/client comparison** or independent cross-order equivalence.
- O1: accounting/mod.rs AtomicI64 left/credits, AtomicU64 sequence, sharded comm ledger, storage state in 64 lock shards and hot charging; examine attribution, refunds/overflow, atomic interleavings and ledger/storage consistency at width limits and future wider REV. Current optimization not approval of post-sync 256-bit accounting.
- O2: compiler/concurrent.rs, threads.rs and theory/sort/where check paths; concurrent compile and cached read of templates. Need identical canonical normalized bytes, refusal precedence and charged work across thread counts/error cases, not elapsed time.
- O3: rspace++/src/rspace/hot_store.rs history cache: must preserve state roots, branch/reset/rollback coherence, miss/hit behavior and replay; cache optimization not new persistent authority.
- O4: node/Cargo.toml default mimalloc, exact =0.1.52 optional dependency, node/src/main.rs allocator; lock/deny changed. Verify default and no-default allocator configs, dependency/provenance audit; no guarantee memory/race behavior identical.
- O5: rho-pure-eval/src/env.rs shared environment (Arc), compiler/OSLF/reduce paths; ensure lexical shadowing, substitution of reaching templates, stable scoped content and no stale shared capture.
- Manager historical counts 2541/0/4 vs second-alone 2515/0/4; v6 185/0/9, timing at 641 (supplied, not repeated). 25 supplied single-thread exact comparisons do not prove deterministic independent multithread play. Timing/benchmark throughput and memory claims out of this receipt; no measurement accepted.

## DECISIONS LOGGED
1. Exact second-drop research snapshot accepted for **inspection only**; no P0-B promotion. C language fixture classification limited to finite data/transport; authority external.
2. Use strict BCD closure/reflexive-AP negative control and authenticated replay; split proof verification from host admission, durable order and executed state; no inferred C API or PR #651 merge/equivalence.
3. Record typed theory lifetime separately from channel/invocation scope. Refuse stale context/owner and avoid depth/time conflation. Independent reviewer must freeze exact K/C signed rules and G/S/I.
4. Runtime counts not claimed. Private commands below are a recipe, not executed or permission to provision or alter repo.

## ESCALATIONS
P0-B requires ca-canary-sync exact branch/SHA plus 256-bit REV choices, clean old/new tree comparison, independent acceptance, accepted client source and variant equivalence, replay/charge/refusal risk closure including CA-37, Manager explicit base-change authorization. C proof adequacy, signed opening rules, G/S/I (including S bounds) and W02 lease machinery require review and accepted interface. Request Dev1/2 fixture/rule table and Dev3 operational adequacy through Manager only; no need for Meredith to resupply any pins. No evidence PR #651 merged. No T21/T22/T24.

## SURPRISES
Timing commit is already first parent of merge, production source equivalence holds by two-tree diff (not ancestry/binary proof). New test carrier/hash coverage not in the timing tree; current tests are not the prior measurement. Traced close failure can carry formatted errors into a void record and replay explicitly requires matching failure text as well as class/root/cost and trace consumption. Nondeterministic diagnostic payload could therefore reject a semantically equivalent failure. Typed lexical isolation helps C but prohibits the convenient extrusion/URI and wallet-dependent term shortcuts.

## Ran
Private git init/fetch exact SHA using GIT_SSL_CAINFO="$SSL_CERT_FILE", checkout --detach, rev-parse, status --short, cat-file -p, two-tree diff --name-status/stat, Cargo manifests and lock pin enumeration/digest, HANDOFF digest, packet SHA256SUMS, source grep/read. Toolchain probe `command -v cargo rustup rustc`: none. Eight requested target files exist. Static source annotation counts (not Cargo discovery): 5/15/10/5/21/7/10/2 respectively.

## Not run
All runtime tests: **NOT RUN (pass/fail/ignored unknown, not 0/0/0)**, no builds, no host tests, no new proof/guard fixtures, no allocator/bench/client runs, no ancestry proof. Exact prospective recipe on provisioned approved Rust 1.97.0 environment, isolated checkout at 946 and approved cache; no changes to repository:
```bash
git rev-parse HEAD HEAD^{tree}
git status --short
rustc +1.97.0 --version
export CARGO_TARGET_DIR="$(mktemp -d)"
for t in f1r3lang_ddl f1r3lang_theory_install f1r3lang_oslf \
  f1r3lang_where_binders f1r3lang_where_e2e guard_replay_commit_spec \
  guard_record_carrier_spec two_bind_forms_spec; do
  cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl --test "$t" || break
done
RUST_MIN_STACK=8388608 cargo +1.97.0 test --locked -p casper \
  --features f1r3lang-ddl --test guard_record_block_hash_spec
git status --short
```
Then targeted additional guard_method_refusal_spec, guard_records_agree_spec, guard_comparison_spec, compile_concurrent_spec, int_overflow_and_nan_spec as applicable, conventional no-default node allocator check and separate DDL feature-off check; record command, environment, test count, pass/fail/ignored and exact failure. Do not install Rust or touch live node under this brief.

## Only read
AGENTS.md/CLAUDE.md, project status/contribution/related decisions and HANDOFF, Cargo files, pinned source/test/throughput docs, common packet, AX-C01/W02 research evidence. Historical first-drop T02-A retained; this refresh does not refetch publications or MettaIL docs. No independent paper/client review implied.

## NEXT
Return this bounded receipt to Manager. Await accepted Dev1/2 exact C proof fixture and Dev3/independent adequacy inputs; review finite representation/capability and replay identity offline only. Runtime evidence requires provisioned pinned toolchain. Keep P0-B blocked and protected namespace unchanged until separate Manager dispatch.
