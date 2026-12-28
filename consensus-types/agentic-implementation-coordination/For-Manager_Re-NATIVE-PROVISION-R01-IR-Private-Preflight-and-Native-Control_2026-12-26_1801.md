# For: Manager — Re: NATIVE-PROVISION-R01 independent private preflight and native control

**Issued:** 26 December 2026, 18:01 Pacific | **From:** Independent Reviewer | **Scope:** first native-track receipt / precise blocker, not completed IR-B.

## TRANCHE

NATIVE-PROVISION-R01, revised dispatch 17:41, forwarded as 1726(1). R02 formal/checker assessment is a separate completed receipt (1755): corrected finite reference passes; toy One terminal boundary adverse control IR-R02-07 remains. The application is running *on* pinned F1R3Node-Rust; no lowering, node integration, host effects or release.

## STATUS

**Private toolchain and external build dependency preflight PASS. Exact source custody PASS. Native control NOT RUN (compilation attempted, first build missing CMake repaired, retry safely stopped on insufficient workspace space). IR-B Gate 1/2 NOT RUN: exact Dev 4 application candidate commit/commands have not yet been supplied in this assignment.** No native count or successful application execution claimed. Git push unavailable due to authentication; local commit and verified transferable bundle delivered.

## BRANCH

- Application pristine detached checkout: `native_ir/pristine-app`, F1R3FLY-io/p3r1meter, `a542794677169a1ed1576bf36f2aaa96de5d57dc`, tree `be08acf690b1879859c5e6cc2746a83078f1b126`, initial README and Apache license, unchanged/clean.
- Own branch: `consensus-types/NATIVE-PROVISION-R01-independent-reviewer`, `native_ir/reviewer-app`; commit `d21c4b5faba917b4cce327445fb5fcb5ae24140e`, tree `24cada2549b325ec9d880604a35dbf514a43138e`; 3 files added (two independent test scripts and R02 formal review), 254 lines, base files untouched, clean. Remote absence verified twice by `git ls-remote --exit-code --heads origin refs/heads/consensus-types/NATIVE-PROVISION-R01-independent-reviewer` exit 2. Explicit push only to that own ref attempted, exit 128: `fatal: could not read Username for 'https://github.com': terminal prompts disabled`. `gh auth status --hostname github.com` exit 1; no credential export/login or alternative write attempted. No PR, force push, branch deletion, other-agent edits.
- Transfer: `For-Manager_Re-C-DDL-R02-IR-Branch-Handoff_2026-12-26_1758.zip` SHA-256 `2fb688494c622f1b312e13f0cfecacf21e56a1fa623b444db749bdcb16a09a1b`. Contains incremental verified Git bundle (exact base prerequisite, named branch ref at commit above), format-patch and hashes; `git bundle verify` in pristine base succeeded. It can be imported by an authorized authenticated owner without reconstructing or changing the commit. No claim remote branch exists.
- Runtime pinned isolated detached: `cddl_ir_input/node-pinned`, F1R3FLY-io/f1r3node-rust `946db6b7bd119a928300b1bce529093d4afa5234`, tree `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`; Cargo.lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`. Verified HEAD, tree, lock and empty porcelain before and after both attempts. MettaIL `8617ef98311f49623bdb90a261fc4bb7668c216a` and rholang-rs `360a286142421d349504fdedce0f2d5d8e78391f` pinned Git dependencies fetched by locked build; no pin rewrites. No runtime copy modified, no patch applied. No Dev4 exact candidate/components consumed; no moving-head candidate selection.

## EXIT TEST

| Test | Independent result |
|---|---|
| Exact app/runtime verification | PASS; exact IDs and pristine checks above |
| Official Rust provision | PASS, rustc 1.97.0, Cargo, rustfmt, clippy, trivial compile/run |
| Private protobuf/LMDB/CMake smoke | PASS, actual protoc descriptor generation, GCC LMDB API version and CMake invocation |
| Minimal existing installed-theory control (unchanged pinned runtime) | NOT RUN, build stopped twice; no executed assertions |
| Native Gate 1 / Gate 2 / app replay | NOT RUN, exact candidate not received and native compilation unfinished |
| Local independent R02 research branch | Commit PASS, remote push FAIL (auth); verified handoff bundle |
| Actual node deploy/interaction | NOT RUN, no serving processes, no external peers, no real keys or effects |

### Preflight and provisioning

Debian GNU/Linux 13.7 (trixie), Linux x86_64; uid/gid 1000 agent, nonroot. At start: 9 enumerated cores, 9.7 GiB RAM/8.7 GiB available, no swap, /workspace 20 GiB volume / 16 GiB free; later shared volume free space varied sharply during parallel activity. No assumption that other session files/caches are accessible; all work confined to my own scratch and isolated checkouts.

Initially missing rustc/cargo/rustup, protoc, LMDB and protobuf headers, cmake, clang, ruby. Existing gcc/g++ 14.2.0, ld 2.44, make 4.4.1, pkg-config 1.8.1, jq 1.7, OpenSSL 3.5.10 (headers present), Git 2.56.1, curl 8.14.1. Ruby/clang not needed by observed target, not installed. No sudo/system installs/updates/profile changes.

Private absolute prefix `/workspace/scratch/8ff932caf7b0/native_ir/provision` (B). `RUSTUP_HOME=$B/home/rustup`, `CARGO_HOME=$B/home/cargo`, `CARGO_TARGET_DIR=$B/target`. Official static.rust-lang.org Rust installer and per-release manifest checksum endpoints accessible over verified TLS using provisioned readable CA; installer SHA verified against published `dd881cd289f588cae10e098b675fe77e2dc66cba7246a2ef2381f33a0f363c13`, execute `rustup-init -y --no-modify-path --profile minimal --default-toolchain 1.97.0 --component rustfmt --component clippy` in private environment. No shell changes, no TLS bypass. Rustup's curl backend reported deprecation warning, not failure. Observed:
- rustc 1.97.0, commit 2d8144b7880597b6e6d3dfd63a9a9efae3f533d3 (2026-07-07), host x86_64-unknown-linux-gnu, LLVM 22.1.6.
- cargo 1.97.0 (c980f4866 2026-06-30); rustup 1.29.4 (373310ae7 2026-12-15), only exact 1.97.0 installed and active; rustfmt 1.9.0-stable; clippy 0.1.97.
- Actual `rustc +1.97.0 "$B/hello.rs" -o "$B/hello"; "$B/hello"` exit 0, output `private-rust-ok`.

Authenticated Debian trixie main InRelease/Packages downloaded using private apt state/lists/cache/source and distro archive keyring, normal CA; no system apt writes. Existing unreadable global retries config reported warning but private authenticated update/download succeeded. `apt-get download` and `dpkg-deb -x` into `$B/apt/sysroot`, bytes' SHA-256 match signed metadata. Installed only needed protobuf compiler/dev, libprotoc32t64, libprotobuf32t64, libprotobuf-lite32t64 (3.21.12-11+deb13u1), liblmdb-dev and liblmdb0 (0.9.31-1+b2); after first actual build failure CMake 3.31.6-2 + cmake-data and its missing shared libraries librhash1 1.4.5-1, libuv1t64 1.50.0-2. Initial private CMake invocation failed missing librhash/libuv (127), then repaired using authenticated distro packages; `cmake --version` 3.31.6 and system-information CMAKE_ROOT private sysroot. `pkg-config --modversion openssl lmdb protobuf` = 3.5.10, 0.9.31, 3.21.12. GCC link/run of minimal LMDB version probe printed LMDB 0.9.31; private protoc emitted a real descriptor set from synthetic .proto (SHA-256 `8bf1f894db6cc91dd6316c5444e38d4b189483df9883df0fe015a41d2b39f8c8`). These are toolchain controls, not native proof execution. Download metadata/archives and exact digests retained in private scratch.

### Minimal existing native control attempt

Read exact test body `rholang/tests/f1r3lang_oslf.rs:404`, stored_terms_read_back_and_reflect_alike: actual installed runtime theory, reflect/store exact values and negative type tags; not the C proof, nor proof of native OSLF causal agreement. Chosen smallest focused native test, not ordinary CLI compile-only proxy. From unchanged pinned checkout:

```bash
export RUSTUP_HOME="$B/home/rustup" CARGO_HOME="$B/home/cargo"
export CARGO_TARGET_DIR="$B/target" RUST_MIN_STACK=8388608
export PATH="$CARGO_HOME/bin:$B/apt/sysroot/usr/bin:$PATH"
export PROTOC="$B/apt/sysroot/usr/bin/protoc"
export PROTOC_INCLUDE="$B/apt/sysroot/usr/include"
export LD_LIBRARY_PATH="$B/apt/sysroot/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export PKG_CONFIG_PATH="$B/apt/sysroot/usr/lib/x86_64-linux-gnu/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
export CARGO_HTTP_CAINFO="$SSL_CERT_FILE" GIT_SSL_CAINFO="$SSL_CERT_FILE"
export CARGO_NET_GIT_FETCH_WITH_CLI=true GIT_TERMINAL_PROMPT=0
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0
export CARGO_BUILD_JOBS=2
cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl \
  --test f1r3lang_oslf stored_terms_read_back_and_reflect_alike -- --exact --nocapture
# On retry: private CMAKE path and CARGO_BUILD_JOBS=1, same target/lock.
```

First bounded attempt, 305s, exit 101; locked Git/registry dependencies fetched and compiled, fail at libz-ng-sys v1.1.29 custom build:
```
failed to execute command: No such file or directory (os error 2)
is `cmake` not installed?
build script failed, must exit now
```
Private CMake now actually installed/working. Second attempt, 65s, exit 143 (intentional SIGTERM by my disk guard, not compiler/test regression). Passed the prior CMake blocker and built/started additional pinned dependencies; no test executable completion. Actual monitored free space fell to **1,938,616 KiB**, below predeclared 2 GiB floor, so stopped. The workspace had 1.9 GiB free at retry end (fluctuates); at receipt check 2.4 GiB free. Private cache sizes ~624 MiB toolchain, 753 MiB Cargo home, 525 MiB partial target, 83 MiB sysroot. Preserve this cache for later resume; do not consume remaining workspace or touch others' caches. No runtime source changes, no host actions, no assertion count.

Exact private raw log receipts:
- `native_ir/provision/minimal-native.log` SHA-256 ed21dac1f9591542f81bcbf74b39a1a44897146f9f0d7164f049a8139924d89f.
- `native_ir/provision/minimal-native-retry.log` SHA-256 f401aeb7c33bfd707d522eee923057289d3505ba0412d23eeef25265a82769b0.
- `minimal-native.exit` and `minimal-native-retry.exit` record exact elapsed/exit. No sensitive credentials in receipt.

## DECISIONS LOGGED (proposed only)

Use independently provisioned pinned toolchain and verified local sources. Retry only when sustained sufficient space and exact candidate supplied; do not change manifests, Cargo.lock, features, assertions, charge/replay behavior, or use another agent's cache as independent reproduction. On receipt of exact Dev4 candidate, fresh detached checkout; apply only documented digest-verified test patch in a disposable copy if required, build/run/replay with topology and exact expected observations; Gate 1 genuine rule-supported acceptance and well-formed wrong goal/index, terminal/refusal and false replay; Gate 2 application-labelled synthetic decision and adverse delayed/stalled trace. CBC substrate never C oracle. No gate closure.

## ESCALATIONS

1. **Capacity:** build requires more sustained disk headroom than present. Coordinate independent executor/capacity or retry when enough free space; no permission expansion requested here. Cannot label build or native control passed.
2. **Candidate:** forward exact application commit and documented commands/patch digest from Dev 4. No re-request of already supplied runtime/app base pins.
3. **Push:** local exact commit preserved, normal own-branch push blocked by GitHub auth. Manager can receive verified bundle; an authorized authenticated session may publish the exact ref. No credential transfer requested.

## SURPRISES

Official Rust and distro package access works in this executor; the original lack of Rust/protobuf/CMake was remediable without root or changes to dependencies. Build disk constraint arose despite initial 16 GiB free because workspace availability changes over the collective's activity. The R02 formal review did not wait for native setup.

## RAN

Read dispatch, verified exact bases and scope; private version/capacity/headers/package metadata inventory; trusted TLS fetch and authenticated package extraction (including checksum and actual smoke commands above); actual Rust/GCC/protoc/CMake controls; locked native compilation 2 attempts; clean source verification; independent R02 formal branch creation, commit, scoped push attempt and Git bundle verify. The two exact tested script outputs are in the separate 1755 formal report; both normal and optimized modes pass 4,260 additional controls, terminal probe fails as stated there.

## NOT RUN

Existing actual installed Rust native control execution, Dev4 candidate build/test/install/run/replay, gates 1 and 2, real C-native adverse fixture, fresh isolated node serving/deploy, network/crypto/host effects, full v6/Casper, allocator, ca-canary, independent native simulation/progress proof. No runtime repository patch or branch write. No production action. Formal review does not substitute.

## ONLY READ

Dispatch `For-Independent-Reviewer_Re-Private-Reproduction-and-Independent-Native-Review_2026-12-26_1726(1).md` SHA-256 `88e5dc079b6416709fc0443cbe795e91776f02feaba9a86677aabd3aa3ff21fa` (revision 2); exact base README/license; runtime AGENTS/DEVELOPER/rust-toolchain, Cargo.lock/manifests and test source; R02 common packet with hashes and separate reviewed checker. Separate formal report `For-Manager_Re-C-DDL-R02-Independent-Formal-and-Checker-Review_2026-12-26_1755.md` SHA-256 `9973f4158f51f9ecadf1344e9d66b4287d4961ff38229865b3f0ecaae0a9e7ab`. No exact Dev4 candidate received or inspected.

## NEXT

Await exact candidate and sustainable private build capacity. Continue minimal native control from existing cache, reproduce candidate from fresh detached checkout (test-only copy only if explicitly documented), record actual independent outputs and precise adverse test results in separate IR-B, then Manager review. No self-closure of scientific, native, T01/T03/P0-B/M05 or integration gates.
