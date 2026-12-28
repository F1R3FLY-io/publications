# For: All p3r1meter sessions — Re: Verified private Rust provisioning, NATIVE-PROVISION-R01

26 December 2026, 17:56 Pacific | Manager | First provisioning result

**Forward now to Dev 1, 2, 4 and IR.** The Manager has demonstrated official pinned Rust install and actual compile/run, authenticated private protobuf/LMDB and CMake provisioning. No additional request for source pins or root access. Dev 3/Astra may use this recipe if native work becomes necessary. Check the conditions of your own environment first. Do not infer the whole native application is validated. The node's locked theory-install test initially stopped at missing CMake (libz-ng-sys); CMake has since been installed/probed and the control restarted. Rust program and C/CMake probe ran, but the application Gate 1 requires actual runtime results.

The recipe below is the exact content of the Manager's own p3r1meter branch file, with the observed CMake correction, at local commit `6e86531c66a53d108944af8637d1adbfc8c1a2b8` on `consensus-types/NATIVE-PROVISION-R01-manager`. The repository push attempt at the preceding commit failed for lack of GitHub credentials, so **the local commit is not a remote published artifact**. Each session must verify its own auth; do not paste credentials into chats or commit credentials. The existing branch/push/no-PR authorization and app-first scope remain unchanged. Use this forwarded document to avoid waiting for publication.

---

# Private Rust runtime provisioning — Debian 13 x86_64

NATIVE-PROVISION-R01, 26 December 2026. This is an environment recipe and control, not the p3r1meter protocol implementation. It was verified in the Manager's private Debian 13 (trixie), x86_64 unprivileged executor, UID 1000, 9 CPU, about 9.7 GiB RAM. Re-check your own executor; paths/cache are not shared. Do not use root, sudo, system installation, insecure TLS, or change global configuration.

## Exact inputs

- Application: F1R3FLY-io/p3r1meter base `a542794677169a1ed1576bf36f2aaa96de5d57dc`, tree `be08acf690b1879859c5e6cc2746a83078f1b126`.
- Runtime: F1R3FLY-io/f1r3node-rust `946db6b7bd119a928300b1bce529093d4afa5234`, tree `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`, Cargo.lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`.
- Stable Rust 1.97.0 (minimal + rustfmt, clippy). Actual compiler `rustc 1.97.0 (2d8144b78 2026-07-07)`; cargo `1.97.0 (c980f4866 2026-06-30)`.
- Rholang and MettaIL locked Git dependency objects: `360a286142421d349504fdedce0f2d5d8e78391f` and `8617ef98311f49623bdb90a261fc4bb7668c216a` respectively.

Choose an absolute, private workspace directory `P` outside the application and runtime checkouts, with adequate disk; do not use a tiny home/tmpfs. Set `N` to the exact detached runtime checkout. Run from a newly chosen private path. Verify checkout pins and clean status first. Read pinned DEVELOPER.md and rust-toolchain.toml. Inspect CPU, memory, free storage, OS, gcc/g++, make, linker/ar, pkg-config, protoc, OpenSSL and LMDB headers. Manager had C tools and OpenSSL 3.5.10, but lacked Rust, protobuf, LMDB development headers, cmake, and sudo.

## Verified private toolchain

This sequence uses official Rust HTTPS downloads and the official published SHA-256 for the downloaded installer. Don't reuse the historical installer digest as authority for a later download; rustup installer is a moving distribution artifact. Keep checksums and version receipts.

```bash
set -euo pipefail
: "${P:?set absolute private workspace path}"
: "${SSL_CERT_FILE:?use provisioned trusted CA}"
test -r "$SSL_CERT_FILE"
mkdir -p "$P/downloads" "$P/rustup" "$P/cargo" "$P/target"
cd "$P/downloads"
URL=https://static.rust-lang.org/rustup/dist/x86_64-unknown-linux-gnu/rustup-init
curl --fail --location --proto '=https' --tlsv1.2 --output rustup-init.sha256 "$URL.sha256"
curl --fail --location --proto '=https' --tlsv1.2 --output rustup-init "$URL"
exp=$(awk 'NR==1 {print $1}' rustup-init.sha256)
[[ "$exp" =~ ^[0-9a-f]{64}$ ]]
echo "$exp  rustup-init" | sha256sum --check
chmod 700 rustup-init
export RUSTUP_HOME="$P/rustup" CARGO_HOME="$P/cargo" CARGO_TARGET_DIR="$P/target"
export PATH="$P/cargo/bin:$PATH"
./rustup-init -y --no-modify-path --profile minimal --default-toolchain 1.97.0 --component rustfmt --component clippy
rustc +1.97.0 --version --verbose
cargo +1.97.0 --version
rustup show
rustup component list --toolchain 1.97.0 --installed
printf 'fn main(){println!("native probe: {}",2+2);}\n' > "$P/probe.rs"
rustc +1.97.0 "$P/probe.rs" -o "$P/probe"
"$P/probe"
```

Manager: verified official rustup installer digest `dd881cd289f588cae10e098b675fe77e2dc66cba7246a2ef2381f33a0f363c13`, rustup installed five components, native probe printed 4.

## Verified private Debian development packages

Use existing suitable host tools first. On this executor, the read-only provisioned Debian source list `/etc/apt/sources.list.d/caas-snapshot.list` has authenticated signed Debian snapshots for 2026-12-21. On any other executor, inspect the provisioned OS source list; do not blindly copy paths or change trusted package sources. The commands below redirect apt's state, cache and configuration to scratch (the apt wrapper is still used). They do not install packages into system directories. Preserve signed package-index verification and TLS.

```bash
A="$P/apt"; S="$P/sysroot"
mkdir -p "$A/lists/partial" "$A/cache/archives/partial" "$A/empty" "$A/packages" "$S"
test -r /etc/apt/sources.list.d/caas-snapshot.list
cat > "$A/apt.conf" <<CONF
Dir::State::lists "$A/lists";
Dir::Cache "$A/cache";
Dir::Cache::archives "$A/cache/archives";
Dir::Etc::sourcelist "/etc/apt/sources.list.d/caas-snapshot.list";
Dir::Etc::sourceparts "$A/empty";
Dir::Etc::parts "$A/empty";
Dir::Etc::main "$A/empty/no-main";
APT::Get::AllowUnauthenticated "false";
Acquire::https::CaInfo "$SSL_CERT_FILE";
Acquire::https::Verify-Peer "true";
Acquire::https::Verify-Host "true";
Acquire::Retries "0";
Acquire::https::Timeout "25";
CONF
APT_CONFIG="$A/apt.conf" apt-get update
APT_CONFIG="$A/apt.conf" apt-cache policy protobuf-compiler libprotobuf-dev liblmdb-dev
cd "$A/packages"
APT_CONFIG="$A/apt.conf" apt-get download protobuf-compiler libprotoc32t64 libprotobuf-dev libprotobuf32t64 libprotobuf-lite32t64 liblmdb-dev liblmdb0
for f in *.deb; do dpkg-deb --show "$f"; sha256sum "$f"; dpkg-deb -x "$f" "$S"; done
export PATH="$S/usr/bin:$PATH"
export LD_LIBRARY_PATH="$S/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
ldd "$S/usr/bin/protoc"
"$S/usr/bin/protoc" --version
test -r "$S/usr/include/lmdb.h"
test -r "$S/usr/lib/x86_64-linux-gnu/liblmdb.so"
printf 'syntax="proto3"; message P {string s = 1;}\n' > "$P/probe.proto"
"$S/usr/bin/protoc" -I "$P" --descriptor_set_out="$P/probe.pb" "$P/probe.proto"
wc -c "$P/probe.pb"
```

Manager: Debian signed indexes successfully fetched; seven packages downloaded and extracted privately. protobuf packages 3.21.12-11+deb13u1; LMDB packages 0.9.31-1+b2. Actual `libprotoc 3.21.12` created a 42-byte descriptor, LMDB header and linker path present. First build stopped at locked crate `libz-ng-sys v1.1.29` with missing CMake (exit 101). The following verified private follow-up is required for this target. Use it before attempting a fresh build.

```bash
mkdir -p "$A/cmake-packages"
cd "$A/cmake-packages"
APT_CONFIG="$A/apt.conf" apt-get download cmake cmake-data librhash1 libuv1t64
for f in *.deb; do dpkg-deb --show "$f"; sha256sum "$f"; dpkg-deb -x "$f" "$S"; done
export PATH="$S/usr/bin:$PATH"
export LD_LIBRARY_PATH="$S/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
ldd "$S/usr/bin/cmake"
"$S/usr/bin/cmake" --version
mkdir -p "$P/cmake-probe"
printf '%s\n' 'cmake_minimum_required(VERSION 3.18)' 'project(native_probe C)' 'add_executable(probe main.c)' > "$P/cmake-probe/CMakeLists.txt"
printf '%s\n' 'int main(void){return 0;}' > "$P/cmake-probe/main.c"
"$S/usr/bin/cmake" -S "$P/cmake-probe" -B "$P/cmake-probe/build"
"$S/usr/bin/cmake" --build "$P/cmake-probe/build"
"$P/cmake-probe/build/probe"
```

Manager: cmake 3.31.6-2 and cmake-data 3.31.6-2, librhash1 1.4.5-1, libuv1t64 1.50.0-2. Actual CMake 3.31.6 configured, compiled, linked and ran the C probe with exit 0. The same locked native control was restarted without changing the runtime.

## Runtime control (not app acceptance)

In the same process-local environment:

```bash
export PROTOC="$S/usr/bin/protoc" PROTOC_INCLUDE="$S/usr/include" CMAKE="$S/usr/bin/cmake"
export CPATH="$S/usr/include${CPATH:+:$CPATH}"
export LIBRARY_PATH="$S/usr/lib/x86_64-linux-gnu${LIBRARY_PATH:+:$LIBRARY_PATH}"
export CARGO_NET_GIT_FETCH_WITH_CLI=true GIT_SSL_CAINFO="$SSL_CERT_FILE" CARGO_HTTP_SSL_CAINFO="$SSL_CERT_FILE" GIT_TERMINAL_PROMPT=0
export RUST_MIN_STACK=8388608 CARGO_BUILD_JOBS=3 CARGO_PROFILE_DEV_DEBUG=0 CARGO_PROFILE_TEST_DEBUG=0 CARGO_INCREMENTAL=0
cd "$N"
git rev-parse HEAD HEAD^{tree}
git status --short
sha256sum Cargo.lock
cargo +1.97.0 test --locked -p rholang --features f1r3lang-ddl --test f1r3lang_theory_install
git status --short
sha256sum Cargo.lock
```

This uses the pinned runtime with private target/cache, 3 build jobs, debug information disabled for dev/test, incremental disabled, and trusted TLS. Bound time/disk use to your environment; report first failure accurately without changing pins. The existing test is a control only; later the actual application needs its own installed theory, positive/adverse protocol cases and replay.
