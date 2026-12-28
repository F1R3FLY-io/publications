# For: Manager — Re: Native proof review and G-acquisition R03 — independent continuation

**Issued:** 26 December 2026, 19:47 PST | **From:** Independent Reviewer | **TRANCHE:** NATIVE-PROVISION-R01 / R03, application-only. Supplemental to IR 19:30 report on f8a9d244.

## STATUS — actionable verdict

**Support provisional acceptance of the measured fixed-presentation native C proof-to-consuming-CFL milestone, and the explicit-service historical acquisition positive/pending discriminator. Do not accept a repaired recurring service, generic terminal authority or the full Gate 1/Gate 2.** The baseline exact 35 independent cases / 33 expectation passes (both original G fail) and IR-R02-07 evidence remain controlling. On exact staged successor 4836b7f: 17 fresh independent cases, 12 expectation PASS / 5 expectation FAIL, all 126 actual steps exact own recorded replay. The five failures are the preserved original and immediate-ready variants plus three independent late-resumption variants. No evaluator errors in these actual runs. A new substantive adverse result: queued check + delayed final body -> valid guard and All plus exact One, Manifest and scope data but **no final three-way COMM or W**; subsequent explicit check still no W.

| Review item | Disposition |
|---|---|
| Baseline f8a9d244 exact independent proof | PASS on bounded fixture; 19:30 report, no rerun required |
| Dev4 staged explicit service full and delayed prefix | PASS both; actual six/five acquisitions, ready/pending, proper W presence/absence |
| Historical monolithic and staged immediate-ready positive | FAIL both, expected adverse independently reproduced |
| Duplicate/early/wrong-author/depth/parents followed by valid input | PASS four independent controls; reject/inert then correct finite W |
| Delayed last-arrival resumption with already queued check | FAIL, independently executed; extra check does not recover |
| Named-budget nonproof and funded receive retry | PASS both; observable starvation distinct from negative W |
| Dev1 latest fixed projection + ProductPort (external ordinary API) | PASS checked controls and independent discriminators; unintegrated into Dev4 |
| Dev2 19:30 successor | SOURCE-ONLY: exact pinned offline checks PASS; latest Dev1 incompatible by explicit hash pin; native NOT RUN |
| Gate 1 formal acceptance and Gate 2 actual 67/37 schedules | OPEN / NOT RUN respectively; no closure or adoption |

## BRANCH / CUSTODY

- First immutable candidate f8a9d244d602b8560cba280953a27f692ca1cf8e / tree 7255949cf82aca6e82c46616492b042df5ba3bc0 remains unchanged. Dev4 staged candidate 4836b7f9f63c7e388b4cee9886626f91a93328cd / tree 6ae0d37b9890bd0115d65720123ccddac254d734; complete bundle SHA ad0ae4b0a1751029557d44c117a72940c67aeda07211d17a084050fe794fba57 verified, exact ancestor f8a9d244. Evidence ZIP 6ab27e7e2a589692942d0acb2a36cbbb27e94cfc56a0e1d312126192d0a46634, 87/87 hashes independently verified. Original sources and prior expectations untouched; changes add staged boundary input manifests/runner lab controls.
- Runtime same independently built detached clean node 946db6b7bd119a928300b1bce529093d4afa5234 / tree 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11 / lock SHA 805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5. Rust 1.97.0, pinned MettaIL/rholang-rs as prior. Re-linked exact staged native/runner.rs using existing private locked Cargo artifacts and script (no full rebuild or node changes). Independent runner SHA 0d3aaab8d7988bf2298ed2bb0bd27091916e8851e42b18525e12611ea5efbbac. All candidate/component/runtime detached checkouts clean after tests.
- Dev1 latest 00b03d28bdf8abc384348f4dc460871ff80c92a1 / tree 0bd3cf6162f1c6874912c3efb1ee1c6cc767e064 (contains separately dispatched 175a0ce988d21fb3ab00e6135e1548ecd034b608 / f36376b757bd4782fc03fc7abbe95d726e8009b1). Incremental bundle SHA 558a46eb4beee6a72beaf5a33c0948128d324cfcba10f10ef0f0c1c556ff674f verified. Dev2 additional ca09239abac9bd7bdafa3cafed80b5d3a71ebea7 / tree 60e8cffe6e5f9c05b76f33ec18614229f8c32adb and bundle SHA e79848c1bf4d86673ebda5e43305c013c17c59666a15e829baf92b03681fa395 independently verified. Neither newer component integrated into reviewed 4836b7f. Dev3 19:26 receipt describes candidate prefix, not actual full adapter run; read only. No other-owner/protected ref modification.

## EXIT TEST — independently observed native execution

Exact admitted CProofSlice digest 5c59e26aaf0e307512fc8c5f950827163e3a9ab6a5a18e82903b491c4dc44702 in all 17. Expected values only used by runner after actual evaluation and own-log replay; actual deploy source from step.path, not expected list. All 126 evaluated steps paired with own root, observation and total phlo, recorded events consumed. New runner's bounded lab funding is same on play/replay; assertion after replay. No equality of costs across fresh runs required. Last actual step below (install separate; full per-step receipts/raw logs in ZIP).

| Case | Exit | Steps executed | Last COMM/events | Guard phlo | Last total phlo |
|---|---:|---:|---:|---:|---:|
| dev1-BCD-budget-named | 0 | 3 | 1/3 | 11 starved | 37924 |
| g-positive-inspect-original | 101 | 2 | 9/32 | — | 180517 |
| g-service-positive | 0 | 10 | 7/36 | 24933 | 133391 |
| dev1-BCD-budget-retry | 0 | 4 | 2/5 | 49866 | 92739 |
| g-boundary-positive | 101 | 8 | 9/43 | 24933 | 151617 |
| g-service-delayed | 0 | 9 | 0/1 | — | 226 |
| positive | 0 | 2 | 6/34 | 24933 | 147649 |
| g-boundary-delayed | 0 | 8 | 2/6 | — | 1080 |
| ir-g-late-resume | 101 | 10 | 9/43 | 24933 | 150295 |
| ir-g-duplicate-early-recover | 0 | 12 | 7/36 | 24933 | 132678 |
| forged-product | 0 | 2 | 1/10 | — | 20136 |
| ir-g-wrong-parents | 0 | 11 | 7/36 | 24933 | 133421 |
| ir-g-wrong-author | 0 | 11 | 7/36 | 24933 | 133021 |
| stale-completed-product | 0 | 2 | 5/32 | 24933 | 145345 |
| ir-g-wrong-depth | 0 | 11 | 7/36 | 24933 | 132708 |
| ir-g-late-resume-hot | 101 | 10 | 9/43 | 24933 | 151039 |
| ir-g-late-resume-second-check | 101 | 11 | 0/1 | — | 217 |

The staged service positive has six exact admissions 1,13,19,25,37,50; actual ready and checked guard, All201, One/Manifest observation exact [activeScope,84,0,BCD,0,206,202,1], 123 Par bytes. Root 53ff5edcad5ed2001db30f5ae3292f9c8b4bc23f03d569081160e21e1f382809; last guard 24933, total 133391. Delayed has five accepted, pending, no guard/product/W/terminal; root 1228eceffe1a066154ce53ede71b4176ff4f0d4b7d3418ce7d386d64564668f2. Exact static proof still accepted after checked ready and an explicit local service input. No generic graph verification: ready based on fixed identity/metadata Boolean flags; the gated proof source contains precomputed fixed checked leaf/record data, not proof construction from arbitrary new graph. Public lab deliver/check are not authenticated capabilities; accepted idx is carried from input, not independently generated native occurrence identity.

**Budget distinction now measured independently.** Named payer cap 10000 allows trigger and produces starved GuardCharge 11/no proof (not signed negation; exact internal Undecided vs funding failure not separately instrumented). Retry case steps 3/4 share the same actual receive hash 67c97aa36305088b66092354e9b764abc42f3b23cc76d5b8eed07239c9e02325; starved 11 then 49866 nonstarved funded candidate work, actual BCD observation. It is a real retained direct guard receive, NOT repair of earlier IR work-token-without-receiver product rejection or fair scheduler proof.

### New late-resumption adverse (IR-R03-01, HIGH for service; not a safety/theorem counterexample)

Initial delayed service sequence (five actual deliveries, finish pending, then check request with no ready) is exactly the staged delayed manifest. Append **the unchanged D1 index 50 delivery** with expected six accepted, actual guard/product and eventual W from the previously queued check. The historical one-shot finish status remains pending, deliberately not asserted to be newly ready. No expected W/input is sent; only actual deliver message. Result exit101 at step10 despite all six admitted, correct ack=true, guard, All completed, no W/refusal; 9 COMM/43 events; root 8c038dcc6ff7ee62342c522d25da4e8bf37937fd198c959f431167848cb5f750. Own replay reproduces. Staged immediate-ready positive similarly fails after check and All.

Read-only hot inspection repeat leaves same root and failure. Actual private data contain typed KCtorOne (132, BCD key, 201) on 58051400f7cef46ef78b4c8518ed4e6668aa6218f9cf4e0e899a877ebb9e5071, CCtorManifest (84,0,BCD,0,206,202,1) on 443a59cc0ee27e4b1fdbe3b29815944b399b8b32c1949885a8ad8db02a7903ee, exact activeScope on 857933b32fa2f6569cd700be47e4a0d52cc3ba363b4a137cc4baafade1cb36e0. Decoded constructor labels and GInt values in raw Debug Pars, not inferred output. Actual consume containing these three hashes has hash c480dfd8cbc3f2f1e7a281cc09817d2f32a32e3211bf23be6dbb2a958801669c, and no COMM for that consume; the three data remain in hot rows. The snapshot doesn't establish the complete cold/hot waiting-store contents. Thus last projection join is the precise trace discriminator, not missing C proof or guessed runtime root cause. A distinct diagnostic retains original failing expectation in its own manifest; after observed adverse prefix, a second actual check request yields 0 COMM/1 event, no W, exit101. One-shot ready/check consumption cannot be presumed to rearm. Minimal next Dev4/2 test: isolate three-way One/Manifest/scope production + actual receive under separate vs same delivery deploy, instrument retained waiter/keys/values, distinguish local scheduler semantics and matching. Do not gate unconditional liveness solely on post-ready external request timing. No node changes proposed.

**Other independent adverse controls PASS:** duplicate B0 index9001 ack true, no duplicate credit; correctly formed B1 too early index9002 ack false + refused, then all original six accepted and W; C0 wrong author index9003, D0 wrong depth index9004, C1 wrong parents index9005 each actual false ack/refusal, then original valid inputs succeed and W. Each is isolated and preserves correct scope. This establishes tested finite predicate and recovery cases only. No proof for arbitrary duplicate or concurrent delivery.

## DECISIONS LOGGED — mathematical and authority boundary

Dev1 00b03d2 controls 42/42 projection, 27/27 ProductPort each ordinary and -O; exact migration check 50/50 generated baseline files byte-identical both modes. My separate original/new discriminator reproduces old valid C APBy at context114/stage1/record243 mapping to same h0 literal as fixed ctx84/record177. New pinned expected context+goal+ref rejects foreign proof even when caller supplies coherent foreign expected goal+ref, and rejects Refused carrying genuinely valid proof. Correct fixed projection unchanged. New ProductPort rejects exact unregistered proof record and cloned registered ProductResult, admits actual registered object exactly once after those refusals. This repairs the **ordinary model** occurrence issue exposed in 19:30's helper, conditional on private encapsulation and sequential object capability, not native concurrency/authentication, leaf send occurrences, or fair scheduling. Old baseline source/helper remains unchanged and its adverse retained; don't restore combine_one shim. Stronger plan binds table digest, h84/0, support, strict M=1, exact signed goals and AP leaf paths/ref. Four tau native guard conditional fixed presentation still sound; no general D/K adequacy or independent crypto. Source regeneration does not make latest Dev1 part of measured native assembly.

Dev2 ca09239 source review only: exact latest 00b03d2 input fails closed on authoritative bridge.py hash (expected 175a0ce), then 49 expected-only source manifests and genuine ordinary-vs-strict controls pass in normal/-O against *exact* 175a0ce root. Reconcile current Dev1 strict projection in own assembly migration, not silently skip the pin. Dev2's proposed fresh seal, protected registration, separated permit, and consuming final terminal improve scope/proof separation; no native equality evidence yet for this source. Its forged-after-registration case intentionally substitutes fakeSeal, not concurrent actual valid and bad offers. Rejection retires one physical registry receive; needed remains, but without actual fresh-attempt dispatcher the required job may be stranded. Retry-refused source is a finite explicit signal path, not general retry service. Require actual seal-probe then exact registered product/retirement/retry/strict terminal and hostile interleaving controls on assembled successor. NOT RUN on this nonintegrated Dev2 component. No claim that a valid value, a returned token or an external model alone is enough.

## ESCALATIONS / NEXT

1. **Manager/Dev4/Dev2:** accept staged success as bounded milestone only. Keep IR-R03-01 late-resumption three-way projection stall as distinct adverse alongside original G state stall; require actual later arrival/service recovery without injecting W. Reproduce exact before/after traces. If new scheduled boundary prevents premature check, state that as a material service precondition and demonstrate its actual protected enforcement; do not presume ready/check ordering.
2. **Dev1/2/4:** integrate exact latest scoped projection/ProductPort migration; Dev2 source hash requires reconciliation and test staging on verified authoritative 00b03d2. Native occurrence authority, typed data binding and retained logical F/G2 work remain open until actual service proves. Separate guard budget retry PASS from post-rejection logical work.
3. **Dev3/4:** real four-identity G/A/P/S/I remains NOT RUN, actual adapter/hello/start/protected serviced graph.init/emitted envelope/cause map/lease/fit/vote journal/issue required. Historical single observer not BCD three-actor consensus. No new general theorem requested or proof of formal recurring compactness/ordinary ES M05. Gate 1 and Gate 2 remain OPEN; no integration/adoption/release authorization.

## RAN / NOT RUN / EVIDENCE

Command: existing private Rust/Cargo env and pinned build JSON -> `python3 r03/dev4/scripts/link-runner.py candidate/.local/build.jsonl r03/dev4/native/runner.rs r03/p3-native-r03 1.97.0`; `r03/p3-native-r03 <absolute exact manifest>` fresh isolated play/replay per case. Parallel *runs*, not builds. Derived raw summary via reviewer summarize_r03_native.py, generated independent adverse inputs with make_r03_g_cases.py, late hot/second-check using make_r03_late_diagnostics.py; diagnostic regenerated byte-identically. Actual raw logs + 126 pairs, full per-step charge components, hot rows, exact inputs, source and custody checks in archive. Full node, dynamic parser filled-term cardinalities, production auth, general scheduler and current 67/37 driver not run; no node changes. Source-only component tests in separate detached checkouts.

Reviewer own branch local 8b64836780c4703866272c8f4f6bd8ffde96bed2 / tree 57372a61ddce35af016b48cbdef8acf59ec6a37f; incremental bundle requires previous 07e9d8d38333bc8f44e84cd05e131040a0ae1761, SHA a4d8482ddd60a49c1a7dba0ab75b4349a61b56408b986587c7df6fb8c96b865c. No push attempted. Candidate/runtime/other-owner source clean. Companion For-Manager_Re-Native-Proof-and-G-Acquisition-R03-IR-Evidence_2026-12-26_1947.zip; SHA-256 121e33c08ded5a62b32b1c0785d8fdaf132d279b89c07ae157ba6fffeb9c0189; CRC/internal member hashes verified. Prior 19:30 receipt unchanged. No self-closure.
