# For: Manager — Re: NATIVE-PROVISION-R01 Dev 4 bounded C assembly and IR-R02-07
**26 December 2026, 19:05 Pacific | Dev 4 | local verified candidate; no remote write**

## 1. Tranche / status

**NATIVE-PROVISION-R01: PARTIAL PASS; finite C proof/admission slice executed; G scenario FAIL; full scenario NOT RUN; no Gate 1/2 closure.** This is within the existing Rev 2 application-only dispatch. Actual installed-theory native rule guard, closed CFL typed record production, scoped product/owner admission and replay are now demonstrated at the pinned runtime. The historical G-prefix process stalls in both variants. No host cut, no Casper change, no production identity/auth, no client equivalence, no P0-B adoption, no lowering or new implementation authorization.

## 2. Branch / exact intake

Application repo F1R3FLY-io/p3r1meter, base `a542794677169a1ed1576bf36f2aaa96de5d57dc`, tree `be08acf690b1879859c5e6cc2746a83078f1b126`.

| Exact intake | Commit | Tree | Bundle SHA-256 |
|---|---|---|---|
| Dev4 latest (successor of Manager 3975b8 control) | 5fdd1304ca3d84998da40efd3cc089021600dd79 | 0efede3fc0568a91da1508720bdd2ae56269cf9f | 7e2aadb5804bd8ab1d9bf436a0721b4eb1b306a9156923566c65d5441ef5d818 |
| Dev1 exact current theory/probe | e13b9e7fcdedb3b68f1eb1048e05d9c4e7d49860 | b5f5d3aa331d962710dad8e585d31ea92154a0ba | 5983f3ce80c4ed5651134b5377521dff5551218faafe0977e85d68cc15833966 |
| Dev2 CFL | 1c1f09527b3146ed96296ded4c4b603a36367ce8 | d030f5fbcb64035e0e94469ef060b3c97a0f8fd3 | 70b0d5cd1f230e302090258998bb30eccb3f60403d5a5329e4140762fe4e3123 |
| Dev3 schedules | 65561da29d4d2d4f10295920c5cf2d80a87bb567 | 3824ccfa234c6dc9efe4683b25f2ac385fc87aff | ad4b8cc1eddcb5e49f4d244eae399754e627a257fa4af3e48640555d4b2de412 |
| Manager recipe | 6e86531c66a53d108944af8637d1adbfc8c1a2b8 | 54d9769dd5c2d5e89d6b1baef14bd3c85e56904c | f8a6026917035017d43ebab4d0908d4f28c293a4d76a447af821bd611f1db0be |

Dev2 outer ZIP SHA 8c5b221eb2e1ec9d56aecbc7a31a478bd3829222e2daadda927fe8e747d70fc5; both attached copies bit-identical. Bundle verification, exact tree checks, and source ancestor checks PASS; original disjoint component paths preserved in four exact merges. Merge checkpoint 36a01b8051de9a0b70f3c53dc9b4bda11a944780 tree b6aaf7fb2b79adb43b760f526c25a8709bd24d7d. Dev4 own candidate commits d63e982471207f665147aa8daf1821fa5b39cab8 (assembly/admission/runner; initial parser failure preserved) and **f8a9d244d602b8560cba280953a27f692ca1cf8e** (application boolean syntax correction).

**Deliverable branch:** `consensus-types/NATIVE-PROVISION-R01-dev-4`, HEAD f8a9d244d602b8560cba280953a27f692ca1cf8e, tree 7255949cf82aca6e82c46616492b042df5ba3bc0, clean. Complete-history verified bundle SHA-256 b88b3afe8866e3339a620702da6d40db9782656feb577c2fd08c61bc331eb453, fresh private clone reproduces commit/tree. No push attempted in this dispatch; bundle retained for authorized owner review, not a remote ref or bypass. No main, other-session branches, PR, issue, CI or protected ref touched.

## 3. Exit test

- Runtime pin: detached 946db6b7bd119a928300b1bce529093d4afa5234; tree 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11; lock SHA 805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5. Clean before/after all runs. Exact Cargo MettaIL pin 8617ef98311f49623bdb90a261fc4bb7668c216a and rholang-rs 360a286142421d349504fdedce0f2d5d8e78391f. Verified TLS CA; no TLS bypass, no system install.
- Fresh workspace recovery: private official Rust 1.97.0 (2d8144b7880597b6e6d3dfd63a9a9efae3f533d3), Cargo 1.97.0 c980f4866; provisioned checksum-verified rustup and signed Debian 13 snapshot recipe (CMake 3.31.6, protobuf 3.21.12, LMDB 0.9.31). Private directories only. Locked `cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl --test f1r3lang_theory_install --no-run --message-format=json` built in 7m16s; exact artifact-linked external runner compiled and linked without node edits. 14 GiB free at completion; above 2 GiB floor. Runner SHA 8627a0c5b2d1a706c511a7fafb2e85d921c4778421847b05dbc6eeee7a856afc. Build JSON SHA 8f1991431254f9df55b7761e38757d90d0de80f90bfcddf591d6832086bcda6f.
- Actual exact Dev1 installed CProofSlice theory SHA 5f1697024ee803e63db6fc3cadab73e46cabb46dd85c78c9839b7c9537a81dd7, 5,870 UTF-8 bytes, installation actual accepted digest 5c59e26aaf0e307512fc8c5f950827163e3a9ab6a5a18e82903b491c4dc44702. All 20 final cases ran a fresh in-memory play+replay, 20/20 installation accepted and replayed; each had independent expected observation. Install source 11,897 bytes, 3 COMM/11 events, total 78,343 phlo, accepted Par 50 bytes; shared install root 45b8998dd7880e070dfba0258392fddb77ccc2ef8312f5acab166208fefb0e5b.
- Actual 17/17 assembled closed proof/admission controls PASS, 1/1 direct Dev1 BCD native guard PASS; 2/2 historical G-prefix expectation FAIL. 20/20 application evaluation steps had no evaluator errors and own-log replay consumed recorded events, same post-root, same observations and total phlo including booked work; the two G tests failed independent expectations **after** successful replay. Two earlier CFL parser attempts failed (exit 101) and are retained separately, not counted as final cases. Total final 18 pass/2 fail; 11 further direct standalone guard manifests NOT RUN in this session.

### Actual observation and accounting

Independent expected active scope digest 2f37d521038a3519030282a5c264cc7a66d3dd86fa4df5053c38b45f43c2d04b; old scope 2041116d9b0453e2b1d6bf8b452f63243bbe76394a9c1d2e87eb21c86adc5068. Exact actual positive at `p3r1meter/assembly/observation`: [activeScope,84,0,"BCD",0,206,202,1], 123 encoded ground Par bytes. Actual native guard observation ["checked","h0","B0","BCD","B1","C1","D1"], 67 bytes; completed product [activeScope,"new","All","BCD",133,201], 116 bytes. Positive input 5,447 source bytes (SHA 9099d70fbe0f4c4f7b402593bc7aea0062b21277b552ea5116dbd68ec296f8c4).

App positive play cost 6,608 plus booked work 141,785 = **148,393 phlo**; replay 29,759 plus 118,634 = 148,393. 6 COMM, 34 logged events, one recorded nonstarved guard charge 24,933. Root 22c2dfb70b768a98b1d0d1baf3b9fcd0b5cb39ca5fb7a7a22c800a3192fe9b93 both play/replay. Direct Dev1 480-byte rho probe: 1 COMM/4 events, 52,811 total (1,172+51,639 vs replay 10,297+42,514), guard 24,933 nonstarved, positive ground Par 72 bytes.

Full per-case measured application step (excludes install; roots abbreviated here, full in evidence). W denotes logical signed witness manifest observation, not cryptographic signature or decision. Guard charge and total phlo are different accounting quantities; no claim of equal individual debit allocation, production fee or performance. All 20 rows replayed.

| Case | Verdict | COMM/events | Total phlo | Guard charge | Post-root prefix | Actual observations |
|---|---|---:|---:|---|---|---|
| dev1-BCD-positive | PASS | 1/4 | 52,811 | 24933/nonstarved | 00448e07d2e3 | checked positive |
| duplicate-B-old-invocation | PASS | 6/35 | 148,437 | 24933/nonstarved | cfb56be4a435 | 1 W, 1 guard, 1 product |
| duplicate-product | PASS | 6/36 | 150,977 | 24933/nonstarved | 6b40e78b9ab7 | 1 W, 1 guard, 1 product |
| duplicate-stale-product | PASS | 5/34 | 148,020 | 24933/nonstarved | aaf0da0793dc | 0 W, 1 guard, 1 product; product-rejected |
| forged-bad-proof | PASS | 1/10 | 20,136 | — | 34de5037e4dd | 0 W, 0 guard, 0 product; product-rejected |
| forged-done | PASS | 2/17 | 93,651 | 9/nonstarved | 88be2689671b | 0 W, 0 guard, 0 product |
| forged-product | PASS | 1/10 | 20,136 | — | 34de5037e4dd | 0 W, 0 guard, 0 product; product-rejected |
| g-delayed | FAIL_EXPECTATION | 9/32 | 177,733 | — | 97e243b825a9 | 0 W, 0 guard, 0 product; 2 acquisition; no status |
| g-positive | FAIL_EXPECTATION | 9/32 | 180,517 | — | a833a740494c | 0 W, 0 guard, 0 product; 2 acquisition; no status |
| missing-D | PASS | 0/10 | 85,988 | — | d0dab8c0f1d8 | 0 W, 0 guard, 0 product |
| old-factor-on-active-slot | PASS | 1/14 | 82,078 | — | a612097a30c7 | 0 W, 0 guard, 0 product; misbound-factor |
| positive | PASS | 6/34 | 148,393 | 24933/nonstarved | 22c2dfb70b76 | 1 W, 1 guard, 1 product |
| refused | PASS | 1/13 | 74,675 | — | da78f0d419ff | 0 W, 0 guard, 0 product; refused |
| retired-owner | PASS | 6/36 | 148,115 | 24933/nonstarved | 552b17cabf23 | 0 W, 1 guard, 1 product; product-rejected; owner retired |
| retired | PASS | 1/13 | 74,675 | — | c1d90143111f | 0 W, 0 guard, 0 product; retired |
| stale-completed-product | PASS | 5/32 | 145,406 | 24933/nonstarved | 764ef9903375 | 0 W, 1 guard, 1 product; product-rejected |
| wrong-native-path | PASS | 2/17 | 152,959 | 18145/nonstarved | 4ee28718fa0a | 0 W, 0 guard, 0 product |
| wrong-product-goal | PASS | 5/32 | 145,806 | 24933/nonstarved | 4e170841482a | 0 W, 1 guard, 1 product; product-rejected |
| wrong-product-role | PASS | 5/32 | 145,806 | 24933/nonstarved | 4e170841482a | 0 W, 1 guard, 1 product; product-rejected |
| wrong-product-slot | PASS | 5/32 | 145,788 | 24933/nonstarved | 4e170841482a | 0 W, 1 guard, 1 product; product-rejected |

## 4. Decisions logged / provisional contract

1. Dev2's copied R01 theory had numeric slots, no generated checker; did not install it. Use exact Dev1 typed R02 theory (keyMember and keyOpen) and reference fixture; preserve old copy for provenance. Scope semantic input is the exact Dev1 table digest 6bde446a0123039afe5b32ff9272764c0a646659c985265c820580cb11050a5c, fixture scope check-0 and distinct lab invocation new/old, context 84/stage 0, target 0. Outer expected goal 132 (B,ABCD,pos,t,r(131)); product 133 (B,BCD,pos,t,r(130)); leaves 134/159/178, proofs 158/177/196, B1/C1/D1 ref 10/11/12; actual slot records 200/199/198, nil 197; All 201, One 202, tuple 206, manifest 207. Exact rule chain BeginStrict, CheckB, CheckC, CheckD, strict d0/d1, native guarded typed NLeaf -> NMachine -> done(h0,B0,BCD,B1,C1,D1). External immutable table/graph/synthetic auth was independently checked; fixed finite graph, not arbitrary proofs. Native bounded checker, not general generated OSLF proof adequacy, graph auth, or a signed cryptographic proof.
2. Source map: `assembly/admission.py::Admission.admit` checks expected scope/invocation/context, role/slot/product goal and independently expected proof ref, recomputes actual immutable All proof and One. `assembly/generate.py::program` translates actual Dev1 leaf data and emits private factor metadata/typed leaf join, native 4-step where, actual keyed slots, checkedInput and consuming registry. Only successful guard + slot join can register All proof; `product` and `allTerm` together with `registry` and `needed` form the one-shot admission. Check incoming envelope vs independent active expected new scope, goal 133, role All, slot BCD, proof 201 and registry's matching actual fields. Atomic token consumption gates actual typed One and Manifest; receive extracts actual manifest fields. Invalid returns token and required work; no W output. No external/public admission channel; controlled forged injection exercises private product receive without actual registry authority. `native/runner.rs::run/observe` records actual log, guard charges, root/cost, actual bytes and replay.
3. IR-R02-07 bounded native positive, stale completed product (real old guard/All), duplicate active and stale, old factor on active and isolated retired slot, forged same-scope exact-looking All and wrong ref, wrong goal/role/slot, actual controlled retirement before product, refusal/retired/missing, wrong native path and forged done all matched expectations. Retired-owner serializes actual retirement via same registry token BEFORE delivering completed product; no general asynchronous persistent registry, real concurrent owner transition or fair retry proof. No signed W from non-Ok, missing or rejected inputs; duplicate yields one W. Do not close IR finding globally from closed fixture.
4. Updated external runner supports actual ground list/integer, per-channel data, encoded lengths and indexed observations. Only explicitly indexed G-acquisition list sorted by source index; not reducer chronology. Log output is actual Debug event record and receipt, not a standalone binary replay serialization; replay was actually executed using the in-memory log. No external state-machine or expected-event injection.
5. G historical Dev2 R01 projected event inputs, via `protocol/adapter/scenario.py::build`: 1 B0, 13 C0, 19 D0, 25 B1, 37 C1, 50 D1; delayed prefix intentionally omits 50. Current Dev3 67/37 step schedules are not those historical inputs. Exact guard slice and G-prefix actor share a ready receive; only actual ready can enable the proof program.

## 5. Escalations / first concrete blockers

- Both G-prefix cases fail: actual g-accepted only indices 1 and 13, no g-refused, no g-status, no guard/All/W. Expected positive six accepted and ready + W; expected delayed five accepted and pending, no W. Actual 9 COMM/32 events in both, actual replay matches despite failed expectations. G-positive 180,517 total phlo, root a833a740494cb0d141c4172194aa5f780c62864b41eb4170302fa268a0ccc0f6; G-delayed 177,733 total, root 97e243b825a990ceaac833e86a07279a38862df89f04b282cbc87fba63f91133. Exact first source-map diagnosis: after second advance, state channel hash 3ca414f90c1e7e0c512027886645ad5339e5898151252ddf8d01605b29d6599a produced; third deliver COMM on persistent deliver hash 0100ada83ce6db1c92ef1f2c519c60926964cd6d99231acd4226853f1ebe381a then state consume, **no matching state COMM**. This is a source-correlated trace limitation, not proven runtime defect; isolate state token body, pattern, and native dispatcher/ack interaction next. Do not change node semantics, expected outputs, or fabricate acquisition transitions.
- Dev3 current driver `python scenarios/drive.py bounded-BCD` and delayed-no-S each exit 2, exact NOT_RUN_NATIVE / "native app adapter required", 67 and 37 input steps. First missing interface: actual native app subprocess hello/start, distinct A/B/C/D actor capabilities, graph.init protected service and per-actor actual source/legal event extraction. G-prefix single B observer not equivalent. No full T-G/A/P/S/I, selector pins/leases, actual vote/lock/check commit, indexed issue, OBS or client equivalence. Dev3 observer must not mistake checked transport or stale/forged result for proof.
- Secure repository-scoped Git auth remains separate. This dispatch retained local verified branch and bundle, no remote push; no egress workaround. Full active owner registry race, production credentials, client base acceptance, general COM-02/native kernel and independent Astra/IR review remain open.

## 6. Surprises

Exact first integrated parser failure at line 17 col 86 ("UnexpectedVar" at whoB after &&), multiple related errors, and || syntax errors; forged case similar. Pinned rholang-rs grammar requires "and"/"or". Preserved both failed attempts and corrected only generated application syntax (commit f8a9d24); preserved guarded modality <||> and all predicates/expected observations. No weakened tests. Native G replay faithfully reproduces a stall, which is not a passing scenario. Prior Dev1 standalone MettaIL 12/12 results are input evidence, not conflated with node runtime tests.

## 7. RAN

- Exact component custody, complete bundle verify/fresh clone, source digests, branch ancestor checks, clean node before and after.
- Private provisioning, locked external runner build (existing test target --no-run), actual native 20 fresh cases + 2 earlier parser failures. 18/20 final expected-case PASS, 2 FAIL. 40/40 final play/replay evaluations (install + app per case) reproduced actual observations, root and total phlo with complete event consumption, irrespective of expected-case verdict.
- External reference product admission 14/14 per Python ordinary and -O (8 reject/6 positive-inert-absence). Dev1 crosscheck: 3/3 actual translated leaves, 1/1 strict manifest, adverse 4/4 per mode. Dev2 original reference bridge 14/14 per mode; exact provenance hashes PASS. Generated candidates deterministic ordinary/-O; no source diff. Dev3 observer structural suite 18/18 per mode; actual driver exit 2 both schedules.
- Direct actual Dev1 native BCD positive, integrated 17 bounded controls, actual G prefix two attempts; raw logs, per-step structured summary, package SHA, build JSON, input hashes and source SHA manifest included in evidence ZIP.

## 8. NOT RUN / only read

- This fresh build used --no-run for the existing 21-test suite; earlier Manager and Dev4 control receipts already report 21/21 and Dev4 guard replay 7/7. Not recounted here. Eleven remaining exact Dev1 direct node probe manifests NOT RUN (Dev1 previous standalone 12/12 not host test); separate direct full 1,113 record parser probe NOT RUN. Legacy Dev2 old numeric-key transport not separately native run. No full node/client networks, live integration, native actor schedule adapter/reviewer reproduction, T21/T22/T24, Casper, P0-B, base change, public peers, measuring branch, or performance gate. Read Manager coordination/recipe, exact Dev1/2/3 receipts, theory, R02 checker and schedule/observer contracts. No changes to pinned node or lock.

## 9. Next / Manager route

Accept this as an **application-specific finite native proof/admission receipt for independent review only**, not Gate 1/2. Dev2/4 and Dev3: examine the actual G stall against exact event log and reproduce protected state token/ack behavior without relaxing source inputs; Manager to coordinate scope/owner-registry race and complete driver adapter. Dev1 verify typed admission/guard mapping (fixture h0 versus full context and actual external graph/auth boundary); Dev2 confirm corrected exact product handoff; Dev3 bind real per-actor emissions to observer schema. Astra scientific review and IR independent reproduction on exact candidate when authorized/capacity. No live integration/base change until explicit separate Manager dispatch.

Attachments for owner review: exact verified branch bundle; evidence ZIP SHA-256 d9fc405b6bc844ea991368622211ff85085f904ce62b6c1b23efed92ccc10dba. Evidence includes raw native trace logs plus structured summary and recorded initial parser errors. No binaries or credentials included.
