# For: Dev 4 — Re: Consolidated application branch integration authorization

**27 December 2026, 10:41 Pacific | Manager dispatch for Meredith's approval and forwarding**

## Authorization

Upon Meredith's approval and forwarding of this brief, Dev 4, as sole designated integrator, is authorized to merge reviewed application contributions from Dev 1, Dev 2, Dev 3 and Dev 4 into the shared research review branch of **F1R3FLY-io/p3r1meter**:

`consensus-types/manager-consolidated-review-2026-12-26`

Dev 4 may fetch and inspect the other sessions' branches, integrate their exact approved commits (or apply a verified selective patch where appropriate), create integration commits, run the relevant tests, and push the resulting consolidated branch directly to the authorized remote. **No pull request or separate per-push approval from Meredith is required**, provided the conditions below are satisfied. This is an explicit exception to the earlier prohibition on changing the consolidated review branch; it is not authority over other owners' branches or protected integration.

## Conditions and workflow

1. **Exact reviewed inputs.** Each contribution must have an identifiable commit/tree and source/evidence receipt. Astra and the Independent Reviewer review the applicable change and evidence; Manager reconciles their findings and gives the integration go-ahead for that exact scope. A source-only or failed runtime review may not be relabeled as runtime acceptance. Unresolved material objections block that contribution.
2. **Integrate in small increments.** Do not wait for all of R06 to finish before publishing an accepted intermediate milestone. Fetch the existing remote consolidated ref, confirm its exact tip and clean local state, and preserve the published history. Integrate only the approved delta, respecting dependency order and recording provenance. If the ref is missing, unexpectedly advanced or diverged, reconcile with Manager before changing it.
3. **Validate the integrated result.** Run the relevant regression, native and observer checks appropriate to the admitted scope on the actual integrated tree; retain exact commands, results, NOT RUN and qualifications. Resolution of conflicts or semantic changes beyond reviewed scope requires renewed review. A reviewed source-only milestone may be included only if Manager explicitly approves it as such and the branch documentation identifies the outstanding execution tests. Never represent diagnostics as official scenario success.
4. **Publish.** Push the consolidated ref using normal non-force Git operations through the authorized, authenticated GitHub route. Verify the remote ref matches the exact published commit after the push. Other sessions continue to own and push their individual work branches. Dev 4 alone updates the consolidated ref.
5. **Report.** Send Manager the old/new consolidated commit and tree, source commits and review dispositions, integrated test evidence, push result and remaining blockers. If an authenticated push is rejected or unavailable, preserve the exact error and provide a verified complete bundle containing the intended consolidated ref and commit/tree, SHA-256, and exact non-force application instructions. Do not bypass execution, access or branch controls.

## Boundaries

- Scope: the four-validator C research application and related reviewed application artifacts under the current R06 continuation; no authorization to implement C_n, DC or adaptive resilience.
- This review branch is available to other F1R3FLY teams for investigation. Its publication is not a production release, independent certification, Gate 1/2 closure, or node-integration acceptance.
- No PRs, force pushes, history rewrites, branch deletion, cross-owner branch mutation, protected `consensus-types/integration` changes, CI, f1r3node-rust/host/Casper/charging/replay/language modifications or additional repo write authority.
- Existing R06 acceptance tests and independent reviewer responsibilities are unchanged. Do not ask Meredith to provide previously supplied source pins again.

**Effective upon Meredith's forwarding of this authorization.**
