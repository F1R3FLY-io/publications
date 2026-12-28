# For: Manager — Re: Funded Native Assembly R04 — Independent Review

**From:** Independent Reviewer (IR)  
**Issued:** 2026-12-26 2052 PST  
**In reply to:** M-C01 native assembly R04, 2009; Dev4 1952 and 2014 receipts

## TRANCHE

R04 priority 3: independent finite-capacity discrimination, exact IR-R03-01 retest, isolated native ReadyB / rejected-work service. No protocol changes, node work or integration acceptance.

## STATUS

**PASS, bounded laboratory funding diagnosis.** Recommend reclassifying IR-R03-01's exact late-join failure from unexplained projection stall to reproduced reservation-capacity failure, conditional on adequate capacity *during the evaluation that enables the join*. Original adverse traces remain valid at 1B; not a general progress theorem. **PASS, isolated latest Dev2 controls. BLOCKED for actual same-session streaming graph-to-proof handoff; both native gates remain open.**

## BRANCH

| Exact checkout | Commit | Tree |
|---|---|---|
| Dev4 funded runner | `cc85e169131cd09f54c75ff68628db2855e09354` | `92789b93b82d6b66d4fefbc2a21c30757ba14bf5` |
| Dev2 R03 | `989436fb06e3c42e38bf52156e60e925dad5746b` | `1ba514ffe98bc37658a003717e29779bda3ddb34` |
| Dev3 streaming (Git identity only) | `c96d8eb1b1536b541e63a7528b809b17950c4822` | `84c5c733220cbf43730995daa7c6055ec9b9f6d1` |
| IR own test-only successor | `d2f37b1ba371c78af7b8f811a36be4dee407303e` | `226cdf7cc350133b0e5092e4a74db9a35e046338` |

IR parent `8b64836780c4703866272c8f4f6bd8ffde96bed2`; incremental bundle inside evidence, SHA-256 `4c4fedf91ada1fa91d29a4ecd82a77ff3774a5fdffe1a505aaa4dfdffc1ab433`. No push or foreign-owner ref changes. Exact clean detached checkouts, component objects independently verified from Meredith's consolidated bundle; no implied merge or assembly. Runtime `946db6b7bd119a928300b1bce529093d4afa5234`, tree `5450d0e17e7c39b7d4aa02cec7eb6af813eaab11`, lock SHA-256 `805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5`, Rust 1.97.0; relink only. Runner source SHA-256 `1a0ef9a99dea368c87a61e6cf434b7bbcb9cbb2b10873ea342bb9e8cb6604c71`, linked binary `9384f5e0fd09d5ebc8d34669c4bfa174f116a85bad251f26289178a1639184aa`. Theory bytes digest `5f1697024ee803e63db6fc3cadab73e46cabb46dd85c78c9839b7c9537a81dd7` (matches Dev1 `00b03d2`, Dev4 and Dev4's Dev2 source export); actual installed ID `5c59e26aaf0e307512fc8c5f950827163e3a9ab6a5a18e82903b491c4dc44702`. Not the separate fixture-table digest `6bde446a0123039afe5b32ff9272764c0a646659c985265c820580cb11050a5c`.

## EXIT TEST

**1. Independent cap discrimination.** All rows use explicit non-global named guard funding. Source bytes and assertions unchanged; step counts below exclude installation.

| Case | 1B deployer: COMM / events; available after | 10B deployer: COMM / events; available after |
|---|---|---|
| Parallel ordinary 12 | 9 / 42; 99,998,830 — FAIL | 12 / 48; 8,799,998,440 — PASS |
| Sequential ordinary 12 | 9 / 38; 99,998,830 — FAIL | 12 / 48; 8,799,998,440 — PASS |
| Historical G positive | 9 / 32; 99,998,830 — FAIL | 33 / 114; 6,699,969,516 — PASS |
| Historical G delayed | 9 / 32; 99,998,830 — FAIL | 22 / 67; 7,799,997,140 — PASS |

Named guard cap fixed at 1B across all four pairs; historical G additionally crossed both deployer capacities with named guard cap 10B. At each fixed deployer capacity **identical post-roots, observations and guard records** for both guard caps. Historical low-cap cases stop before any guard; high positive has one nonstarved 24,933-phlo guard and W; high delayed has pending history without guard/W. Ordinary parallel and sequential controls fail without any guards. Source audit: pinned `MembraneMeter::comm_needs` reserves priced firing limit and follow-up/data costs, `hold` checks held total against funding, availability subtracts held, and `take` settles the run's holds. Runner PHLO=100M, no intra-evaluation refill. These reservations are not actual phlo consumed: high ordinary parallel total cost 8,693, sequential 27,071 (eval + booked). Raising only deployer cap changes admission of actual firings, not the Rho source, proof, or accounting rule.

**2. Exact IR-R03-01 late queued-check and hot witness.** Prior source paths relocated only after verifying byte identity against `4836b7f9`; cap and path aside, all original assertions preserved, including hot inspection hash list. Step 9 still has queued check/no W. Step 10 (late D1 at 50):

| Named guard fixed 1B | 1B deployer | 10B deployer |
|---|---|---|
| Actual COMM/events | 9 / 43 | 10 / 45 |
| Available after | 99,972,733 | 8,999,972,409 |
| Named guard | same receive, 24,933 nonstarved | same receive, 24,933 nonstarved |
| All / expected W | All, no W (FAIL) | All, exactly one W (PASS) |
| Post-root | `8c038dcc6ff7ee62342c522d25da4e8bf37937fd198c959f431167848cb5f750` | `2accf15ab819ef3437bd21d030dc32bd52d9d08269fcb56ed64b7e7491ebd164` |

Guard receive `1a83eb519ae28feb2a29935ee61d12eac55de859ffaf4cc82d3a46f0ce5dac10` in both. Extra high-cap COMM is **exact formerly waiting three-way projection consume** `c480dfd8cbc3f2f1e7a281cc09817d2f32a32e3211bf23be6dbb2a958801669c`, not a different service or synthesized observation. Manifest / One / scope channel hashes respectively `443a59cc0ee27e4b1fdbe3b29815944b399b8b32c1949885a8ad8db02a7903ee`, `58051400f7cef46ef78b4c8518ed4e6668aa6218f9cf4e0e899a877ebb9e5071`, `857933b32fa2f6569cd700be47e4a0d52cc3ba363b4a137cc4baafade1cb36e0`. Raw low hot rows still contain these data and waiting consume; high inspection no longer returns those rows; actual additional COMM consumes those exact Produce identities and emits W. Both own replays match.

Original second-check diagnostic (expect *no W* at step 10, W at 11) intentionally **not modified**: low reaches 11, 0 COMM/1 log, no W, FAIL; high exits 101 at step 10 because W is already present, not because a high-cap projection failed. New explicitly separate funded duplicate-check uses original successful hot expectation at 10, then original second check at 11, asserts exactly the original one W: PASS, 0 COMM/1 log at 11. No post-failure opportunistic cap change. This discharges the particular diagnostic under its stated high-cap premise, not arbitrary stalled-work recovery.

**3. Latest Dev2 controls** (isolated exact `989436f`, 10B deployer/1B named guard): 7/7 PASS, 22 matched play/replay pairs, including theory installation. Fresh independent seal-probe passed first with actual `[0,true],[1,false]`. ReadyB complete graph 52 COMM/259 logs, no W until separate grant; actual private captured token and native service 8/42, one W and one discharge B.scan19.check0. Delayed graph 47/236, check 0/1, no W; wrong context check 1/3, rejection [B,19,19], no W; duplicate grant 0/1, same single W/discharge. Actual live retry rejection B.reject0, 6/38, guarded All, same job retained, no W; separate service B.retry1, 8/42, distinct guarded scope/receive, actual final W and one discharge of logical job `556311c2ccbbe1c2558e375f8dcb48d840f0ea7871e18e89bcff8b883ec3cf9d`; duplicate 0/1 no second discharge. Both guards 24,933 nonstarved with distinct receive hashes as in Dev4. Four inherited R02 forgery controls run from latest tree's unchanged R02 sources PASS, 8 pairs, no unauthorized W; not new live-stream controls. Named budget negative and same-receive retry PASS, 7 pairs: explicit 10,000 guard cap yields 11/starved even with 10B deployer; funded retry same receive 49,866/nonstarved, separate from logical retry.

## DECISIONS LOGGED

These are IR recommendations, not Manager acceptance: preserve all original failures; close only the unexplained attribution of the specific IR-R03-01 join at sufficient *per-evaluation* cap. Retain finite lab cap and explicit guard-starvation controls. Accept isolated ReadyB and retry as bounded evidence, not same-session native actor-boundary acceptance. Neither changed algorithm nor additional compactness, D/K, ordinary liveness, coalition-logic or production resource theorem follows.

## ESCALATIONS

First unsupported actual streaming operation remains **s020 acquire.check(B, transient_refusal)** per Dev4 2014; fail closed before native evaluation, not measured native transient rejection. Both 20-input prefixes allegedly have 50 source-mapped observations and six A envelopes pending; these cannot be spliced onto isolated closed ReadyB/retry evidence. Need exact integrated successor with native private readyB consumed by strict typed proof/registered port and actual retained retry in *one session*; subsequent actual A/P/S/I and full schedules remain open. Do not dispatch or close either gate on this receipt.

## SURPRISES

Original second-check diagnostic fails at sufficient funding **because success occurs too early for its adverse precondition**, not because funded progress failed. Low-cap second check does not recover despite a fresh meter; no claim that merely adding capacity to already stalled work re-triggers the old join.

## RAN

32 primary manifests, 22 PASS and 10 intentionally preserved assertion failures: 2 ordinary 1B + 4 G 1B (two guard caps) + 3 IR late 1B + 1 high legacy second-check. 129/129 observed native evaluation/own-log replay pairs (721 COMM, 3,039 recorded events across play), including failed assertions reached after replay; equality of post-root, observed arrays, combined eval+booked phlo, availability, recorded event consumption; additional first isolated seal-probe 2/2 pairs. Every manifest/source hash, original assertions, raw native logs, hot rows, exits, verified per-step summaries and incremental IR test-only bundle included. No full rebuild. Evidence archive `For-Manager_Re-Funded-Native-Assembly-R04-IR-Evidence_2026-12-26_2052.zip` SHA-256 `5f568d93e0ce598d42cc9b383e35ee31a5eb48aa52d5daf08674385092b9dbe1`, 225/225 indexed payloads verified, archive 226 entries.

## NOT RUN

No independent execution of actual streaming 4/20-input prefix; no approved exact integrated Dev2 + Dev3 + Dev1 successor; no same-session streaming proof/retained retry, 67/37 full schedules, genuine decisions/issue or delayed no-decision, general retry and retirement/concurrency, complete runtime suite, generic proof/admissibility, resource sufficiency/production, M05. No integration, node/host changes, P0-B, T21/T22/T24 or release.

## ONLY READ

Dev4 1952 funding receipt/archive (verified), Dev4 2014 ReadyB/streaming receipt/archive (verified), Dev3 exact streaming commit identity, relevant pinned runtime reservation implementation and Dev2 native source, R04 dispatch and prior IR review. Streaming counts above explicitly attributed to Dev4, not independent native replay. No assumption that closed ReadyB proof consumes the live stream's actual private token.

## NEXT

Manager to adjudicate narrow IR-R03-01 attribution and bounded isolated pass, while requiring exact same-session actor-boundary intake and fresh IR/Astra review on the eventual integrated tree. Preserve finite funding limits and negative controls, actual occurrence identity and explicit assumptions. No gate state change requested.
