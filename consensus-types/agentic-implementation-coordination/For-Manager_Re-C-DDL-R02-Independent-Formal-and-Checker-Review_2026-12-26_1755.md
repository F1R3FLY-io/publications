# For: Manager — Re: C-DDL-R02 independent formal and checker review

**Issued:** 26 December 2026, 17:55 Pacific | **From:** Independent Reviewer | **Assignment:** R02 narrow review, separate from IR-B native p3r1meter reproduction.

## TRANCHE

C-DDL-R02 / NATIVE-PROVISION-R01 (17:41 revision 2), formal track. Read exact R02 shared correction packet; prior IR-A findings remain controlling for original AX-C01, not silently overwritten.

## STATUS

**Recommend narrow acceptance of the mathematical erratum and the corrected checker as a symbolic, bounded reference on admitted immutable ordinary API inputs. Hold the executable toy One terminal boundary and all native adequacy/authority claims.** The previously demonstrated IR-01/02/03/04/06 defects are corrected in this checked fragment. IR-05's paper service/transition bridge is now precise enough for the conditional derivation; realization of that service remains open. The new adverse test is against R02's *toy terminal helper*, not a counterexample to C or the corrected paper terminal algebra.

## BRANCH

App base a542794677169a1ed1576bf36f2aaa96de5d57dc, tree be08acf690b1879859c5e6cc2746a83078f1b126, F1R3FLY-io/p3r1meter. Owned branch consensus-types/NATIVE-PROVISION-R01-independent-reviewer. The two test files and this review are independent work; no underlying node patch, no Dev4 candidate changes. This receipt is source content; its enclosing commit and later push status are recorded by Manager transfer receipt. Runtime (separate clean isolated detached checkout) 946db6b7bd119a928300b1bce529093d4afa5234 / tree 5450d0e17e7c39b7d4aa02cec7eb6af813eaab11 / Cargo.lock SHA-256 805ff5ed333f3b6f1c4a4d09c7dcff023cc78dd5cc7c74adbe982dedc26b0de5. No native result in this formal report.

## EXIT TEST

| Target | Independent result |
|---|---|
| Packet integrity | 13/13 SHA-256 listed files verified. Original checker hash matches my IR-A. |
| Original controls | Reproduced original adverse outputs unchanged (byte-identical output). |
| R02 supplied signed controls, ordinary and optimized | Each 22,800 judgments (11,400 inhabited checked; 11,400 uninhabited refused); 54 explicit controls. Both outputs match supplied bytes. |
| Scheduler/terminal supplied toy controls | 16 and 8 pass, outputs byte-identical. No general fairness/linearity inference. |
| Independently authored checker tests | 396 AP signed checks + 3,840 signed judgments (1,920 inhabited checked, 1,920 uninhabited refused) + 24 additional canonical/graph/adverse checks = 4,260 per mode. Python 3.12.16 normal and -O both PASS (exit 0). Three independently constructed finite graph fixtures, worklist closure/approval oracle separate from checker functions. |
| Independently authored One terminal probe | FAIL, exit 1 (two concrete boundary mismatches). Eight supplied toy controls still pass. See IR-R02-07. |
| Native app Gate 1, 2 and RSpace replay | NOT RUN here. Separate IR-B, no candidate commit in dispatch. |

### Narrow dispositions on prior findings

- **IR-01/02 PASS.** R02 requires one independent atomic value per (p, atom) replicated at all five opens; inconsistent or incomplete replicated rows reject. K0 restored V independent of O at fixed h/stage/arguments. Q now BCD, ACD, ABD, ABC, ABCD, member order ABCD, binary keys 1,2. Exact p,O still indices: no cast. Existing L/D/K mathematical induction unaffected. Named tag translation, not equality of unrelated local encodings. The supplied independent semantic oracle uses pointwise rows; my separate oracle additionally computes AP and Co on actual finite graph fixtures.
- **IR-03 PASS, relative to independently supplied expected Scope, (J,A,b,r), and admitted expected context h.** check_manifest compares received context ID with h.id, compares exact expected claim tuple, then manifest_check enforces min(J), I, +t, Co ApprBy, exact actual leaf tuple, strict depths and exact support union; scope C and exact r required. Off-index ordinary true W is not a strict C manifest. I rebuilt a coherent manifest in another admitted immutable context with same symbolic scope and claim but different row family: each independently checked against its own expected context passes, cross-binding against the original h fails. Wrong expected prior and bool target refuse. **Boundary:** caller must not populate h/expected_scope/expected_claim from the unchecked incoming object. h is the independent expected admitted context; this API is not an authenticated wire decoder, a proof of domain authenticity, a capability check, or an implementation of every COM-02 context field. Digest not proof. Lower-level manifest_check alone is not the caller-facing check_manifest binding.
- **IR-04 PASS under stipulated ordinary sealed API.** Exact type restrictions on Body/Scope/record keys/parents/depth/row types, copy before hash, reconstruct frozen/slots records and mapping proxies, no assertion-only validation. Original mutable list input rejected and original caller-container replacement stable in supplied tests. My further tests reject subclass aliases, generation float and tuple subclasses. Not hostile in-process memory isolation, arbitrary codec admission, hash collision proof or resource theorem.
- **IR-06 PASS.** Goal equality recursively checks carried and expected well-formed exact typed goals. All/One exact slots and payload containers; no Python bool/int/float alias. AP path edges, full exhaustive exact comparable-author product, negative candidate product and fork vs absence checked. My tests include nonexistent edge shortcut of a genuine indirect approved path, malformed path type, missing author comparison, missing/duplicate negative candidate and string subclass in carried goal. Finite checker builds only from admitted complete input. Refusal of checker computation is not production of negative W. Resource/depth limits and explicit missing vs invalid distinctions remain implementation obligations.
- **IR-05 paper binding PASS (conditional), native obligation OPEN.** Explicit enabled internal AdmitWork now arises from durable actor guard, not future mailbox event. Fairness applies to actual guard-entry as well as logical retained jobs. Only actual finite completion/discharge, checked target advance or proved guard disabling can discharge obligation; transient refusal must retry required tuple, not advance or restart cursor. G2 now demands actual eventually fitting terminal computation of continuously required finite logical job or checked advancement, not repeated capacity-only instants. Thus residual finite cursor induction after support horizon terminates until valid tuple/actual advance; package/pin lease retained; select strictly later phase-1 sample after accepted pin and fit via monotone caps. S0/S1/S2/S3 service still explicit provisioned selection, I0 actual issue; no inference of ordinary ES, consensus or progress from Trace_T. Quantified L axioms universally closed over sorted parameters with eigenvariable conditions; no decidability asserted over infinite runs. This repairs the original proof bridge without adding network timing. Supplied Job toy controls establish only their finite cases; they do not implement invalid-tuple discharge, full generation identity, phase sampling, or prove scheduler projection. No native or all-run verification.
- **Terminal paper erratum PASS, toy controls PROVISIONAL/FAIL at adapter boundary.** Corrected All/One consume *Results*, not bare W; exact independently checked live slot binds expected goal and scope, missing pending, refusal/retirement not W, active admission before dependent dispatch. This is correct. The test helper nevertheless fails new probes below; it cannot evidence full enforcement of that contract.

### IR-R02-07 — narrow executable terminal gap

Severity **HIGH if used as proof/result adapter; MEDIUM for expressly toy control**. In exact terminal_controls.py, function one(result,scope,active=True) returns the unmodified result when its scope mismatches; it wraps any tuple with prefix ("Ok",scope) into an Ok regardless of product evidence.

Actual independently executed:

```python
old=tuple(t.Result(t.Kind.OK,j,"old","checked:"+j) for j in "BCD")
product=t.combine(tuple("BCD"),old,"old")
t.one(product,"new")
# ('Ok','old',('checked:B','checked:C','checked:D'))
t.one(("Ok","new",("unverified",)),"new")
# ('Ok','new',('BCD',('unverified',)))
```

First control uses a real old-scope product emitted by the toy Combine, plausible delayed completion after owner advancement. It does **not** generate a new correctly scoped W, but wrongly returns a terminal Ok when expected scope differs; an exact downstream admission can still refuse it. Second is outside the closed intended combine→one dataflow and demonstrates that an exposed tuple API alone is not checked capability/goal evidence. A closed, typed transition whose only inputs are active independently checked product results would rule out both; proof of that premise is required. Neither refutes the stronger paper rule or original C theorem.

**Minimal correction:** either enforce expected active scope and independent product/goal/slot provenance in helper (wrong scope inert/rejected, forged label rejected), or explicitly state restricted input invariant and prove it for every actual dispatch, including owner/registry race. Do not convert stale input into current scoped Refused/Retired without authority; do not emit negative W from error. Add stale *completed product* and unverified-product controls plus end-to-end independent expected binding and duplicate/old invocation. Keep toy and native scopes separate. Closure is corrected helper/control or exact input-invariant demonstrator and actual native terminal behavior when candidate exists. No R02 architecture redesign requested.

## DECISIONS LOGGED (proposed)

Narrow corrected finite checker and L/D/K/paper service erratum suitable for working reference on exact premises. Hold IR-R02-07 terminal control, native GSLT/CFL/replay/host authority and general liveness, and do not self-close a formal gate. Preserve adverse original evidence, selected principal C, DDL vs CFL roles, independent actual expected bindings and source observer boundaries.

## ESCALATIONS

Manager: route IR-R02-07 to the terminal helper owner/Dev2/4 for exact scoped result boundary; no need to change paper theorem. Require actual Dev4 p3r1meter candidate SHA, documented test-only runtime patch/digest if needed, build/reproduction instructions, component provenance. Do not interpret reported other-session results as my observations.

## SURPRISES

The corrected checker survived all independent finite controls in both modes, including exact graph-negative evidence and coherent wrong-context rebuild. All supplied terminal controls pass despite stale/forged One product holes. This is precisely why native tests must exercise independent expected product identities, not only a happy-path generated value.

## RAN

Inputs: `For-All-Sessions_Re-C-DDL-R02-Targeted-Correction-and-Native-Slice_2026-12-26_1716.zip` SHA-256 26342f1c7e4b9fc8156682fb81d0f42e3d2b6dad52d7989d10793b3bf7e06369. Extracted and `sha256sum -c SHA256SUMS` 13/13 OK. Key source hashes: original bfc6863ff717b4755895f19251fc233cca1d57d5bca3458207c39d17d62ce631; R02 cbef56078ecb16c858de0ef6e090432096844842193eb4d125558269c96e592e; terminal 6039fbf99e45199de78c316b7cfeb90741fe383d8b0bc41e197e56f39a5e2505; scheduler 0e47c70725986846c15467ceb0c5de96d5d605a5ec0f2687d2b6f54a79cb9d15; supplied controls 8e49097e88ef724f19d0ee9fa68140791796c7377158be1084f51654c7a6ff3d.

From extracted folder with PYTHONDONTWRITEBYTECODE=1, Python 3.12.16:
- `python3 reproduce_original.py` (3.527s), `python3 controls_r02.py` (5.542s), `python3 -O controls_r02.py` (4.041s), `python3 scheduler_controls.py` (0.096s), `python3 terminal_controls.py` (0.084s). All exit 0, diff against respective supplied outputs empty.
- From reviewer app branch, `python3 tests/independent-reviewer/check_r02.py /absolute/extracted/packet` (6.312s); `python3 -O tests/independent-reviewer/check_r02.py /absolute/extracted/packet` (8.076s). Both exit 0; exact counts above; hashes checked by test.
- `python3 tests/independent-reviewer/probe_terminal_boundary.py /absolute/extracted/packet`: expected adverse negative control, exit 1, two mismatches above. No source rewrites to make regression pass.

## NOT RUN

No candidate native DDL/CFL/application or replay execution in this formal track, no proof-assistant elaboration of L, no authentication/host or all-run scheduler proof.

## ONLY READ

R02 erratum and checker/scheduler/terminal controls, original checker and prior IR-A exact COM-02 bindings. Latest forwarded provisioning/app assignment (revision 2), exact bases. Other agents' fresh candidate/test verdicts not consulted for these independent results.

## NEXT

Send narrow result; independent IR-B requires Dev4 exact candidate and documented instructions. Native preflight/control, actual candidate reproduction, separate Gate 1 and Gate 2 verdicts; no PR, shared-branch modifications or self-closure.
