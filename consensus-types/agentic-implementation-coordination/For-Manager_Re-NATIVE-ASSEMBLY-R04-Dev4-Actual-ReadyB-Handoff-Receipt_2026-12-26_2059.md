# For: Manager — Re: NATIVE-ASSEMBLY-R04 / Dev4 actual readyB handoff

**26 December 2026, 20:59 Pacific | Dev4 | application-only receipt**

## TRANCHE

NATIVE-PROVISION-R01 / R04 (Manager continuation of 20:09; dispatch SHA-256 `622a5d5a6cf2b43cdb2c96f5aac372589c4d70d3089c18f2734563b8dbc3f93f`). Sole application assembler; no runtime or protected integration authority invoked.

## STATUS

**PARTIAL PASS — actual funded streaming actor prefix and actual same-session graph-to-proof boundary demonstrated, including rejected-product retry. Full schedule BLOCKED at s020; no gate closure.** The checked actual private readyB reached the native C leaf guard and consuming typed All/One/Manifest. The retry used a new physical receiver and named payer, with exactly one valid terminal. No claim of a general protocol proof, liveness, distributed authority or consensus.

## BRANCH

F1R3FLY-io/p3r1meter, own local `consensus-types/NATIVE-PROVISION-R01-dev-4`.

| Exact intake | Commit | Tree |
|---|---|---|
| Dev4 funded baseline | cc85e169131cd09f54c75ff68628db2855e09354 | 92789b93b82d6b66d4fefbc2a21c30757ba14bf5 |
| Dev1 strict projection | 00b03d28bdf8abc384348f4dc460871ff80c92a1 | 0bd3cf6162f1c6874912c3efb1ee1c6cc767e064 |
| Dev2 live native service | 989436fb06e3c42e38bf52156e60e925dad5746b | 1ba514ffe98bc37658a003717e29779bda3ddb34 |
| Dev3 streaming | c96d8eb1b1536b541e63a7528b809b17950c4822 | 84c5c733220cbf43730995daa7c6055ec9b9f6d1 |
| IR read-only | 8b64836780c4703866272c8f4f6bd8ffde96bed2 | 57372a61ddce35af016b48cbdef8acf59ec6a37f |

Ordinary no-conflict provenance merges: `2fa71df46e2792962823baa061518c3a12712ffb`, `4d6f55aa0534de4995979b8ad4632ab82c1d6a76`, `6c9c232bc6e93d44cf5c7d043d3c7f543a314530`. No IR merge. Subsequent app commits: strict callers `49305528ffabd1c3d0b11d8a8d380b8c8beb1c1f`; funded stream `d637572291b3980e9d602e90e518c2b58dc4f910`; handoff `f5418322e3f5a26b27d594a2bc913bbc8be44491`; unsuccessful typed export probe `dafc9eb25746ea74d6edfb70c21dd040008a5d5b`; corrected and measured `3325af3bd76d04df4c1cbd0458eedeed1e624ace`, tree `1cdfb17c45a913e2e88e2e2abf303dfa1489561d`. Final HEAD `e845057057b16f5ab8d1b285579098690dd5f4dd`, tree `dfee804b630b94fe285fdc4cb9fc89cb0070edda` differs from measured code only by `scenarios/native-adapter/R04.md`. Clean local checkout. Complete-history bundle independently cloned and checked, no authenticated publication from this workspace.

Node unchanged and detached: `946db6b7bd119a928300b1bce529093d4afa5234` / tree `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`; Cargo.lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`; Rust 1.97.0. Runtime verification before/after; no new Cargo build.

## EXIT TEST

| Actual outcome | Receipt |
|---|---|
| Fresh 4-input start/delivery smoke (1B/1B) | PASS prefix only; 5/5 eval/replays |
| Fresh bounded-BCD and delayed-no-S 20-input prefixes (1B/1B) | PASS prefix only; 21/21 each; B/C/D acquisition/scan; six silent A queue entries pending |
| Latest closed Dev2 seal + readyB complete/delayed/wrong-context/duplicate + retry/duplicate | 7/7 expected outcomes, independently rerun on merged app |
| Actual same-session direct, retry, wrong-context, delayed, named-starved | 5/5 expected bounded outcomes, repeated after corrected attribution; 116/116 final eval/replays |
| Same-receive named guard funding retry (original control, separate) | PASS, 4/4 eval/replay |
| Official bounded-BCD + delayed-no-S, 10B/1B | Both stop before s020 native evaluation: unsupported acquisition transient refusal. 21/21 prefix evaluations each. Neither full schedule run. |

Native theory installation digest **5c59e26aaf0e307512fc8c5f950827163e3a9ab6a5a18e82903b491c4dc44702**; fixed table digest **6bde446a0123039afe5b32ff9272764c0a646659c985265c820580cb11050a5c** (separately checked). Frozen original f8a9d244 source+manifest comparison 50/50 exact: 46 regenerated, 4 original historical G files hash checked/restored rather than regenerated using the new scenario projector. No changed frozen byte retained.

Actual stream and proof are in one native session; no injected expected W. Common 20 inputs (18 for missing-ready) followed by separately named lab grant-only operations, not substituted schedule outcomes. The actual readyB/grant capture has 14 fields, all independently matched to fixture and actual private scopes. Body IDs from actual captured graph, independent table/context/goal/refs. Native guarded leaf, sealed registry, All/One/Manifest and consuming terminal; actual four-tau guarded machine COMM and opaque typed joins corroborated by companion-channel identity.

- Direct: eval 23 actual guard receive hash `ac8f290f8a14c2a46a4ae8404088d4fe880a89fd61a63015882b3bc591714cbc`, guard paid 24,933; named availability 999,975,067; total eval 167,468 phlo; duplicate 391 phlo and no second discharge. Terminal consume `c45460bf4301e82405c564a27c45f1f721a632d44e9a077ee2130ff271cf8633`. Raw event indices factor join 21, guard machine COMM 30, slots registry 36, product seal 41, All-consuming join 43, terminal 48 (debug grouping, not global reducer order).
- Retry: first eval 23 actual guard `004595f6a9a91d6cef44e4ab07b0d88641f9aaa1b3a2d7b0ea871a15b047b7ed`, cost 293,857; deliberately invalid private product seal after guarded All; one retained job and one private retrySignal, retained join evidence. Eval 24 consumes exact later grant+job+signal; fresh receive `f93518398756dcf4ce76297d7f77f151344dc0aaff7b64cd9c2001bc804ae58b`, distinct payer availability 999,975,067, first payer at fresh eval cap, total 168,408 phlo; exactly one valid terminal. Duplicate inert, 391 phlo.
- Wrong context: change only actual producer context 84→128; no native leaf or terminal; service 1,812 phlo. Delayed: no actual readyB after 18 schedule inputs, check pending, no proof.
- Named starvation: explicit 10,000 guard cap, actual 11 phlo starved, 9,989 remains; no native machine COMM or proof; job stays pending. Separate historical funding retry: same receive `67c97aa36305088b66092354e9b764abc42f3b23cc76d5b8eed07239c9e02325` first starved 11 then nonstarved 49,866 when separately funded.

Actual roots on latest controls: direct+duplicate `bea98ced0dfa255aab6b5d655b0f78453026630ca8c0dac9d2a5800b30e78775`; retry+duplicate `a106f2f3305504345d4650291955eaadb0d51d2708f14beb6d916e5db342aea9`; wrong context `0aded4be5623670b3b2b88c140d0d9ea077bd36c3aed98bb4a7179ffd387d97e`; delayed `78d96ef5bbc0ae0849acef9fb138691c50e7d6c933a2805fe41a5f8afde69c02`; starvation `2fd56913400afca280d574c80f7a3d3d342e5aef00f2ffc03b9f936374a1d906`. All exact observations, occurrence hashes, raw play/replay, balances, manifests and source in evidence ZIP.

## DECISIONS LOGGED

- `scenarios/native-adapter/build_session.py` and session tail now link the exact cc85 funded support prefix, no runtime changes. Explicit independent default deployer/guard 1B, maximum 20B, fixed per eval and identical during own replay. Ordinary deployer and exact named payer availability captured rather than inferred from total charge. No automatic within-eval recap.
- Strict `native_leaf(c,x,g,r)` and registered external `ProductPort`; removed obsolete unchecked combine_one caller. ProductPort remains external reference, **not** occurrence authority. Native typed registry is separate.
- `scenarios/native-adapter/handoff.py`, `measure_handoff.py`: same lexical private actors and native checked service, diagnostic grant-only controls rather than counterfeit official s020 implementation. No normalized PROOF_OK/WORK_ADMIT/PREALLOC_SLOTS/SLOT_TERMINAL. Native opaque typed names and seal not exported. Ordinary private companion-channel descriptors used solely for laboratory observation: registry+checkedInput+3 opaque typed channels identifies five-way slot join; registry+opaque product identifies two-way seal; permit+opaque All identifies two-way consumption; finalPermit+registry+needed+2 opaque channels identifies five-way terminal. Actual guard receive hash = machine COMM. No individual opaque-name label synthesis.

SHA-256:
| Source/build/binary | Hash |
|---|---|
| Exact cc85 native runner support source | 1a0ef9a99dea368c87a61e6cf434b7bbcb9cbb2b10873ea342bb9e8cb6604c71 |
| Cached build JSONL | 8f1991431254f9df55b7761e38757d90d0de80f90bfcddf591d6832086bcda6f |
| Cached closed native binary | 2cbd81b6bd493d4ad1aac732ae51145e319db22e2a54a252412cb6d79d60bbf3 |
| Initial funded generated streaming Rust | 9d062b06b72d548340fb9ca7dba77a43608ada342e72480f6f453253ce3b3550 |
| Initial funded streaming binary | c462751ccedb11d271d805e6a793e30890e7d3bd5859f678ecabb379087689a8 |
| Latest attributed generated streaming Rust | d3ff7bdfa628ccb9be794541f472b4f06be7de5cdc0f5bb03b710204cd2a52be |
| Latest attributed streaming binary | b3fb9b3fc600a1d67c1149ad554234ca339279af8bc21a7ba586da513f1e45c2 |

## ESCALATIONS

Official first unsupported step = s020 B acquire.check transient_refusal on both schedules. Neither wrong-seal logical rejection nor matcher-level insufficient reservation implements this scoped resource contract; need actual causal admission/refusal/retire/retry service, then full acquisition/pack, pin/lease/capacity WAIT+fit, selection/offer/seal/votes, checked B/C/D journal and issue. IR late projection stall/resumption is not resolved here; IR/Astra review of measured exact tree still required. No general proof or production authority.

## SURPRISES

Stronger typed-name extrusion attempt rejected by pinned compiler in two actual bootstrap evals (rule 5: typed channel leafB used as a value; may only be sent on and received from). Each install replay passed, bootstrap failure had no replay. Preserved adverse logs and commit, corrected with ordinary companion descriptors and reran all five controls. Historical G files were initially regenerated by changed projector; corrected before commit using frozen originals, verified all 50 exactly. Neither count obscured.

## RAN

Independent raw audit (all stages including intermediate/failed probes; do not add to prior R03 counts):

| Suite | Successful evaluation + own replay | Actual eval errors without replay | COMM | raw IO+COMM | actual total phlo of matched evals |
|---|---:|---:|---:|---:|---:|
| 18 streaming sessions | 344 | 2 | 569 | 4,317 | 8,540,364 |
| 8 closed cases | 26 | 0 | 277 | 1,370 | 3,706,276 |
| Total | 370 | 2 | 846 | 5,687 | 12,246,640 |

370/370 successful play/replay pairs matched root, observations, total phlo and recorded wallet availability; no replay mismatch. 372 actual evaluate invocations including two unreplayed compiler failures. Three official adapter s020 refusals (one intermediate, two final) are **not** evaluator invocations. Closed tests 8/8; final bounded handoff controls 5/5; structural/reference tests 220 execution instances (110 ordinary and 110 optimized Python: 42+27+14+9+18 each). Raw per-run counts and actual roots: `audit.tsv` in ZIP. Frozen comparison 50/50. Bundle clone and git fsck checked.

## NOT RUN

Full unchanged schedules 67/37 steps, latter states listed above; independent gate review; additional IR late queued-check tests; general distributed resource/actor/liveness acceptance; new node build or host modifications, P0-B, T21/T22/T24, no Casper cut, no Gate 1 or Gate 2 closure. No PR/CI, force push, foreign writes or protected integration push.

## ONLY READ

IR exact 8b64836: verified archive 45/45 payload checksums and incremental bundle prerequisites. Its missing parent recovered through exact Manager consolidated object `8306db2c955cbafb254be6d8d7ed418b01b9a802`, read-only detached intake, no merge. Node pinned source/build receipts read and checked; no edits. Frozen f8a9d244 remains immutable.

## NEXT

Manager/Dev2/Dev3: separate the real scoped transient-resource refusal/retire/retry mechanism from the bounded logical rejection and funding controls; authorize and implement app-side remaining actual schedule actions; Dev1 audit strict proof/capture/terminal boundaries; IR independently reproduce measured actual handoff and late queued projection controls; Astra review finite C interpretation. No gate closure, and no authorization implied for node work.

Handoff deliverables (complete branch history; no need to checkout moving head):

- `For-Manager_Re-NATIVE-ASSEMBLY-R04-Dev4-Actual-ReadyB-Handoff_2026-12-26_2059.bundle` — SHA-256 `46b970aa9671f898a4749b63249bdde98d1fadb6d65479f131af2aecf0e6aa50`.
- `For-Manager_Re-NATIVE-ASSEMBLY-R04-Dev4-Actual-ReadyB-Evidence_2026-12-26_2059.zip` — SHA-256 `80b50a25310793fe11e14d982e2c17be8aa4e65f817a249c32c40a5f0305382b`, 334 verified payload entries, 8,276,135 bytes, generated Rust + build receipt + raw logs, binaries represented by their hashes rather than embedded.

Local origin is an earlier bundle, not authenticated GitHub. Manager can intake the complete bundle and inspect exact branch, rather than infer publication.
