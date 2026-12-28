# For: Manager — Re: NATIVE-PROVISION-R01 / Dev 4 first application receipt
**26 December 2026 | Pacific | Dev 4 | Revision-2 application dispatch**

## TRANCHE
NATIVE-PROVISION-R01, own-branch p3r1meter assembly, exact pinned runtime. Forwarded approval of revised brief construed as dispatch; no Casper boundary cut, P0-B base acceptance, ca-canary sync, host/language/accounting change, or production deployment.

## STATUS
**Exact source custody verified; private Rust toolchain installed and smoke test passed; actual locked runtime control build PASS (28/0/0 existing tests across two targets); external W transport control PASS, actual C fixture not supplied; application source scaffold committed locally; remote push BLOCKED by GitHub authentication; C gates 1/2 OPEN.** No claim that the W control is a C proof or that node CBC finality establishes C agreement. Independent review required.

## BRANCH
- App remote F1R3FLY-io/p3r1meter, base a542794677169a1ed1576bf36f2aaa96de5d57dc, tree be08acf690b1879859c5e6cc2746a83078f1b126, clean detached checkout verified, original LICENSE and README only. Exact remote owned-branch absence confirmed before creation (ls-remote --exit-code returned 2). Branch `consensus-types/NATIVE-PROVISION-R01-dev-4`.
- Local HEAD 5fdd1304ca3d84998da40efd3cc089021600dd79, tree 0efede3fc0568a91da1508720bdd2ae56269cf9f, clean. No remote mutation: authorized HTTPS push returned exit 128, literal `fatal: could not read Username for 'https://github.com': No such device or address`. Subsequent exact branch lookup exit 2 (still absent). Do not route around access or supply credentials to another session. Source/read fetch worked.
- Fallback Git bundle For-Manager_Re-NATIVE-PROVISION-R01-Dev4-Validated-Native-Control_2026-12-26_1805.bundle, SHA-256 7e2aadb5804bd8ab1d9bf436a0721b4eb1b306a9156923566c65d5441ef5d818. Bundle verification and fresh clone HEAD/tree/clean status validated. Entire application history, no compiled binaries/cache or node code. Retrieve and instantiate it with `git clone -b consensus-types/NATIVE-PROVISION-R01-dev-4 FILE.bundle app`; this intentionally has a local bundle origin, not a remote push receipt. Manager can independently review and arrange authorized write access.
- Runtime private detached baseline 946db6b7bd119a928300b1bce529093d4afa5234 tree 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11; Cargo.lock SHA-256 805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5 before and after attempt(s). Exact pin matches prior source receipt. No node source edits, no harness patch or new runtime target, no production/manifests/lock change. 7 MettaIL direct / 13 lock entries 8617ef98311f49623bdb90a261fc4bb7668c216a; rholang-rs 3 lock entries 360a286142421d349504fdedce0f2d5d8e78391f; PathMap Cargo git pin fd901102484fb9498abe7534639fbbcbd9b41159 also fetched.
- Dev1/2/3 application component commits consumed: **none**. Exact owned-branch listing initially empty (no refs); no component receipt received from Manager in this dispatch. Prior research specimens not substituted for coherent accepted R02 components. No PR, CI, merge to main, force push, mutation of anyone else's branch.

## EXIT TEST
### A. Private environment and custody
Debian GNU/Linux 13.7 (trixie), x86_64, kernel 6.18.64, uid/gid 1000 agent, 9 visible CPU, 9.7 GiB RAM at preflight, no swap; workspace volume 20G, 17G free at start. No root/sudo/global config, no new container. Initially no Rust/Cargo/rustup, cmake, protoc, ruby, LMDB or protobuf headers. Existing gcc/g++ 14.2.0, ld 2.44, GNU make 4.4.1, pkg-config 1.8.1, OpenSSL 3.5.10 (headers available), jq 1.7, curl 8.14.1, git 2.56.1, Python 3. Trusted SSL_CERT_FILE readable, normal TLS throughout.

Provisioned official `https://static.rust-lang.org/rustup/dist/x86_64-unknown-linux-gnu/rustup-init` and official .sha256 via TLS; SHA-256 dd881cd289f588cae10e098b675fe77e2dc66cba7246a2ef2381f33a0f363c13 matched. Private `RUSTUP_HOME=$BASE/rustup CARGO_HOME=$BASE/cargo` rustup-init -y --no-modify-path --profile minimal --default-toolchain 1.97.0 --component rustfmt --component clippy. Verified rustc 1.97.0 2d8144b7880597b6e6d3dfd63a9a9efae3f533d3 (2026-07-07, LLVM 22.1.6), cargo 1.97.0 (c980f4866 2026-06-30), rustfmt 1.9.0-stable, clippy 0.1.97; rustup show active exact x86_64-unknown-linux-gnu toolchain. Compiled and ran a trivial main, literal `private toolchain OK`. No shell profile changes.

Private APT_CONFIG only, signed official https://deb.debian.org/debian trixie main using installed Debian archive keyring; fetched InRelease and package indexes (exit 0), `apt-get download` then `dpkg-deb -x` into private sysroot, no installation into OS. Packages:
- protobuf-compiler, libprotobuf-dev, libprotobuf32t64, libprotobuf-lite32t64, libprotoc32t64 3.21.12-11+deb13u1; libprotoc 3.21.12 verified. protobuf-compiler SHA-256 62c6085aeeb8cbcb16747fcf7170aaddcff344874a3aa60a272e423cbeb89b3a.
- liblmdb-dev / liblmdb0 0.9.31-1+b2; header & library verified; dev digest c0111d7f6e1f59c048e8cc5e929621d7b68d8ebd2ac668e39239ea3c03b5d9dd.
- cmake/cmake-data 3.31.6-2, librhash1 1.4.5-1, libuv1t64 1.50.0-2 (after exact build failure); cmake 3.31.6 verified, cmake digest dee2fc94973325240604ffbca677a3f16b462fb6520946bd81be1ecbac770a02. Package indexes warned private missing optional config directory, not a signature failure. No unauthorized dependency or compiler substitutions.
- Scope locations: BASE=/workspace/scratch/8e98a499acb9/native-private; runtime /workspace/scratch/8e98a499acb9/c-ddl-private/node; tool/cache outside clean runtime. PATH includes $BASE/cargo/bin:$BASE/debian/sysroot/usr/bin; LD_LIBRARY_PATH sysroot usr/lib/x86_64-linux-gnu; PKG_CONFIG_PATH sysroot corresponding pkgconfig; PROTOC and PROTOC_INCLUDE exact private sysroot. No shared-executor claim.

### B. Native tests and actual control
Command repeated with exact same node HEAD and Cargo.lock:
```bash
export RUSTUP_HOME="$BASE/rustup" CARGO_HOME="$BASE/cargo" CARGO_TARGET_DIR="$BASE/target"
export PATH="$CARGO_HOME/bin:$BASE/debian/sysroot/usr/bin:$PATH"
export RUST_MIN_STACK=8388608 CARGO_BUILD_JOBS=3
export CARGO_PROFILE_DEV_DEBUG=0 CARGO_PROFILE_TEST_DEBUG=0
export CARGO_NET_GIT_FETCH_WITH_CLI=true GIT_SSL_CAINFO="$SSL_CERT_FILE" CARGO_HTTP_SSL_CAINFO="$SSL_CERT_FILE"
export LD_LIBRARY_PATH="$BASE/debian/sysroot/usr/lib/x86_64-linux-gnu"
export PKG_CONFIG_PATH="$BASE/debian/sysroot/usr/lib/x86_64-linux-gnu/pkgconfig"
export PROTOC="$BASE/debian/sysroot/usr/bin/protoc" PROTOC_INCLUDE="$BASE/debian/sysroot/usr/include"
cd "$P3_RUNTIME"
cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl --test f1r3lang_theory_install
```
Attempt 1 exit 101 at libz-ng-sys v1.1.29 build script, elapsed 2m30.487s. Exact error `failed to execute command: No such file or directory (os error 2)` and `is cmake not installed?`. No test binary executed, no pass/fail/ignored count. Resolved private CMake as above, then retried. **Retry exit 0: 21 passed, 0 failed, 0 ignored, 0 measured, 0 filtered; 5.06s test execution; 7m45.968s full command.** Installation accepted and looked up, mismatched names/source/options/intrinsic/record hash refused, out-of-phlo and replay charges checked; play_equals_replay_and_a_second_node_rebuilds_the_image_from_the_stored_value passed. In particular `charge::play_and_replay_make_the_same_charges_for_each_outcome` passed. Counts are Cargo output, not static source annotations (21 vs earlier 15 top-level annotations, nested charge tests add six).
Additional existing target `cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl --test guard_replay_commit_spec` exit 0: **7 passed, 0 failed, 0 ignored, 0 measured, 0 filtered; 33.47s execution, 43.868s command**. Forged recorded false guard COMM and operator variant refused on replay; honest false guard no COMM; true and operator true same root; bound byte array and both sealed modes passed. Tests include the two distinct no-hold controls. Total native existing test targets 28/0/0 (not full suite). Node SHA/tree/lock verified clean again. Test logs bundled.

### C. Application assembly and replay path
First commit 3975b8ec98e07367e32ba8a9bc011a23d25614aa (10 files, +527/-1); tested executable-source candidate commit 48d1a65f0844775a550f2e5823276173c0cce312 (11 files, +610/-1 against base), strengthened guard assertions and docs/native-control-receipt.md. Final HEAD 5fdd1304ca3d84998da40efd3cc089021600dd79 adds only documentation clarification and subsequent guard replay test count (11 files, +613/-1 total against base); identical executable source to tested candidate. Base LICENSE unchanged. Final candidate supersedes initial bundle; first push failure still blocks remote delivery, not retried without a change in authentication. Added runtime.json exact manifest, .gitignore, scripts/runtime.sh (fetch exact detached baseline, verify HEAD/tree/lock/clean, control, locked build, run), scripts/link-runner.py (link external rustc consumer from Cargo compiler-artifact and native link-path JSON, fails closed ambiguous artifacts), native/runner.rs (external pinned runtime API harness), tests/controls/{W.ddl,join-positive.rho,join-negative.rho,scenario.json}; expanded README with private prerequisites, build/bootstrap/run/inspect/replay and honest gate limits.

Ordinary file CLI path rholang/src/rholang_cli.rs:320–335 runs Compiler::source_to_adt before evaluate_with_term; not sufficient for installed-theory acceptance. External runner uses cargo test --locked -p rholang --features f1r3lang-ddl --test f1r3lang_theory_install --no-run --message-format=json, same pinned crates; no runtime patch. RSpace InMemoryStoreManager creates play/replay, noop external services, two Tokio workers, synthetic ALICE [4;65] and lab-only Funding. Each scenario step has independent expected observation and fresh channel; actual install fixed URI receives theory UTF-8 bytes, ack parsed (bool+hash or refusal text), then typed rho eval separately. Actual log is taken, COMM/guard charge records, pre/post root, source bytes and costs reported as JSON; replay_charged recomputes costs, check_replay_data verifies consumed record, root/observation/total cost plus booked work equality asserted. Debug-format log is *not* portable canonical replay encoding; in-memory rig consumes actual log; same process and shared in-memory store, not independent network nodes or C agreement. Nothing uses actual node consensus as C oracle.

```bash
scripts/runtime.sh verify
scripts/runtime.sh control f1r3lang_theory_install
scripts/runtime.sh build
scripts/runtime.sh run tests/controls/scenario.json
```
W smoke: install W, positive join (w(a) matched against earlier bound a, expects true, exactly 1 COMM in final fixture), well-formed negative (w(b) mismatches earlier a, expects no observation). Independent expectations literal in JSON. **Actual W control PASS, twice**. First link attempt failed closed at ambiguous serde_json (two feature variants of the same locked 1.0.157 package). App-only link recipe changed to build existing locked install-test target --no-run (no new target/test or runtime edits) and explicitly select exact serde_json arbitrary_precision/default/raw_value/std variant for app JSON, not passed across runtime API. Direct rustc-linked harness succeeded. Final `scripts/runtime.sh build` exit 0, 9.066s; final `run tests/controls/scenario.json` exit 0, 4.158s; manifest independently asserts exactly 1/0 join COMM and one non-starved guard record each. Actual observations:

| Step, input / executed source bytes | Expected → observed | COMM / log events | actual guard charge | play evaluator + booked | replay evaluator + booked | same total |
|---|---|---|---|---|---|---|
| install W, 138 / 409 | accepted → accepted | 3 / 11 | none | 409 + 3514 | 535 + 3388 | 3923 |
| positive w(a), 166 / 166 | true → true | 1 / 5 | 446, not starved | 383 + 3150 | 1124 + 2409 | 3533 |
| negative w(b), 166 / 166 | no observation → [] | 0 / 3 | 446, not starved | 383 + 4020 | 967 + 3436 | 4403 |

Actual W installed theory hash 4c81fa3fd216389abf78115b8f842c8a424671a898cd147ecc3202aa40d62a82. Initial root c4942db60b51dcbb4d9b0bff7542ce4bbfc9631594f93d1113d2d7bf05208979. Same actual play/replay roots after each step: 129f1db603346029e3e58e79724f1fcc12b8cfad2a2a8d3f54277f8933ae3a99; 2c48d9a217ab23d35c354a9b78c3dc1362ec3547cebdb491b62d7e1ae630f66b; 1136a9762760df79742252cc9b9c150e12fab3f7110eb3a7ac6458b666d7582c. Actual raw trace in evidence zip; replay consumed actual recorded log (not independent fresh play). Source/body bytes measured, filled proof size NOT MEASURED since no C term/proof compiled. No budget starvation on negative case. Raw evaluator vs booked components differ (same aggregate), not asserted equal individually.

**Surprise from the two real executions:** prior run (before strengthening assertions, same W input and runner semantics) positive total 3376 (383 + 2993 vs 967 + 2409 replay); later positive total 3533; same post-root and guard charge 446. Both exact own replays passed. 157 phlo difference across fresh plays is observed; not proof of why or a performance claim. This demonstrates why independent play cost equality is not a valid assumption and replay/attribution identities must be explicit. This control cannot supply strict C BCD AP factors, signed open/terminal rules, role/slot/scope/goal or W vs refused/pending proofs. Neither W success nor native theory admission confers native C proof correctness.

Gate 1 C strict BCD native rule-checking + replay and Gate 2 application C scenario **not passed**. Astra preflight review (17:50) calls for independent context/goal, complete support/strict AP manifest, wrong scope/member/open, missing/duplicate slot, malformed negative, cancellation/terminal semantics and no failed guard mistaken for negation. Await exact Dev1/2/3 contribution commits/rule interfaces. No unreviewed redesign or fake checked derivation. No isolated Casper network node invoked; no actual deploy API, network acceptance, Byzantine tolerance, liveness or external host-authority claim.

## DECISIONS LOGGED
- Exact app source branch point; exact runtime read-only pin and locked compile. External runner builds with locked workspace artifacts rather than altering production, adding a workspace member or solving unpinned external Cargo dependencies.
- Toolchain provisioning succeeded under private path and verified sources. Remediated CMake only because real build required it; do not provision unrelated packages or bypass access.
- Preserve exact local commit in complete verified Git bundle for Manager/IR because write access failed; not a claim of remote delivery.
- Distinguish transport/control runner from C semantics, in-memory replay vs independent execution, laboratory synthetic funding vs actual REV settlement, and observed vs expected result. No self-closure of independent review.

## ESCALATIONS
1. GitHub HTTPS write authentication unavailable in this session: Manager must arrange approved write access or independently import/reproduce the exact bundle, with no credential transfer or branch mutation. No need for Meredith to re-supply pins.
2. Dev1/2/3 exact application branch/commit receipts and compatible C-DDL-R02 theory interfaces + actor program + independent accepted/adverse fixture required via Manager. Review exact native rule-checking, not merely transport.
3. Native execution PASS (28/0/0 existing tests across two targets); external W transport control PASS, actual C fixture not supplied; no live node/production/Casper cut. CA-37 replay error string, client variant equivalence, future REV 256-bit, host-gate contract, ca-canary-sync acceptance and formal/operational review remain blockers separate from app.

## SURPRISES
Fresh W positive total phlo differed by 157 across two independent plays despite equal root, observation, non-starved guard charge; own replay verified for both. Attribution split cost/booked differed on play vs replay even within a run but total matched. Do not claim independent determinism.
Rust download succeeded although prior session had no compiler; exact official Rust installer and signed private Debian package extraction worked. First concrete build failure required CMake for a locked zlib-ng dependency; remediated without node changes. Public repo read access does not grant HTTPS write capability. Existing CLI's precompile route is not sufficient; external linked runner preserves locked workspace instead.

## RAN
Exact detached app fetch/HEAD/tree/status and branch absence lookup, own checkout/commit, push (exit 128) and absence recheck; exact runtime HEAD/tree/lock status; official Rust checksum/installation and smoke compile/run; signed Debian APT metadata/download/extract, versions; focused control build(s) recorded above; bash syntax and Python compile/JSON parse checks; rustfmt of external runner source; git diff --check; complete bundle verification and fresh clone. Final external runner build/execute/replay twice (first link ambiguity fixed only in p3r1meter source); exact guard counts and negative no COMM; final clean runtime and app confirmation; additional guard replay target 7/0/0; complete final bundle fresh clone. Available volume fell to about 1.3G; removed only own completed-build expendable incremental cache to avoid exhausting workspace; no other sessions/cache/source affected.

## NOT RUN
Other focused targets f1r3lang_ddl, f1r3lang_oslf, f1r3lang_where_binders, f1r3lang_where_e2e, guard_record_carrier_spec, casper guard_record_block_hash_spec, broader tests NOT RUN (resource-bounded first receipt, approximately 1.3G free before final archive); C BCD Gate 1, C application Gate 2, actual isolated node/Casper deploy, full v6/node tests, throughput or performance, multi-host/client equivalence and independent review; no fabricated counts.

## ONLY READ
Astra 17:50 preflight and review gates, Revision 2 brief, previous C-DDL-R01 Dev4 receipt and common contract retained, pinned runtime AGENTS/DEVELOPER instructions, CLI/compiler, installed-theory/OSLF and guard replay test harness incl. f1r3lang_theory_install, two_bind_forms_spec, Cargo pins/lock. App base contains only README and Apache LICENSE. No source edits to any reference repository.

## NEXT
Actual run evidence archive: For-Manager_Re-NATIVE-PROVISION-R01-Dev4-Native-Run-Evidence_2026-12-26_1804.zip (contains exact raw test, toolchain and W logs, not machine caches).

Manager/IR: independently import the exact candidate bundle and authorize a workable Git write route. Run first blocked native controls and fix only in-scope external runner defects; receive exact component commits through Manager and assemble the actual BCD and finite scenario without conflating expected with observed; record native logs, real charges and replay, and rejected/pending outcomes. No P0-B promotion or integration.
