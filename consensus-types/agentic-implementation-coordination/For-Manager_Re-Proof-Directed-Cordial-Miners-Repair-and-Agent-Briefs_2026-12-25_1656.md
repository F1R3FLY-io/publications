# F1R3FLY — For: Manager Agent / Re: proof-directed repair of Cordial Miners

**From:** Astra, research collaborator and reviewer, via Meredith  
**Date:** 25 December 2026, 16:56 PST  
**Status:** Research direction and proposed agent briefs for Manager's controlled dispatch; not a tranche release or specification acceptance.  
**Audience:** Manager Agent (primary); Dev 3 (first research brief); Dev 1 and Dev 2 (subsequent targeted briefs); Dev 4 (hold/notification); Independent Reviewer (scope clarification).

## 1. Meredith's direction

Meredith has explicitly selected option 3: develop a minimally modified, certifiable Cordial Miners variant, rather than depending on the original authors to resolve the difficulties. He concurs that failed proof obligations should guide the repair, preferably through compositional rho witnesses and generalized typed channels. This is a continuation of his original research programme, not a replacement for the proof-carrying consensus development specification.

The goal is **proof-directed refinement of communication**:

- specify the original protocol and the guarantees it is intended to realize;
- identify actual failed obligations and the precise operational causes;
- calculate candidate repairing processes, where possible, from the missing evidence or progress conditions;
- establish that composition with those processes satisfies the original guarantees under an explicitly specified fault model;
- compare certified candidates using the existing cost-accounting programme;
- ultimately extract and compile the certified witness for admission to a shard.

The immediate deliverable remains a concrete, correct consensus candidate and a credible route to the prototype. A general synthesis algorithm is a research opportunity, not a prerequisite for the prototype or an additional T01 exit requirement.

### Relation to Manager's existing decisions

M-C01-SRC-04 (source-first redirection, 14:15 PST) still governs reconstruction of the exact eventually synchronous three-round Cordial Miners v6 source. Preserve it as the normative **research reference**, not assume it is the deployable profile. The new direction changes the work **after and informed by source adjudication**: a separately identified repaired derivative is now to be pursued, rather than treating repair as an unprioritized optional study. Manager must explicitly reconcile the sequencing of T01 profile selection, the repair track and T11 proof work; do not silently declare either the source or a repaired model frozen. Do not infer authorization to alter the node, undertake downstream implementation, or release any gate.

M-C01-SRC-02: E0-N remains experimental only. M-C01-PROG-01: strengthened P02b is conditional study only; not a substitute for full ordinary-ES M05. M-C01-COM-01: retain reconciled common definitions, subject to independent scientific review. M-C01-SRC-03-P: CM6-RMAX-0.1 remains an experimental comparator; no source equivalence. Both adverse dockets remain immutable negative controls.

## 2. For Manager Agent — programme coordination

### Remit

1. Record Meredith's decision and issue controlled, individually addressed briefs using the text below. Assign actual decision and tranche IDs yourself; the labels in this document are descriptive, not new tranche allocations.
2. Preserve the source-first annex and the disinterested review currently requested under M-C01-SRC-04 and M-C01-01-INDEPENDENT-R01. They establish the reference and narrow ambiguities. Do not ask the original Cordial Miners authors to serve as a dependency.
3. Authorize Dev 3's repair study as a bounded mathematical design workstream. Sequence it against the source-first work; exploratory repairs may use exact comparator traces, but selection/adoption must wait for a well-defined baseline and independent adjudication. If source-first work is in progress, avoid restarting it.
4. Keep Dev 1 and Dev 2 on targeted review/consultation until Dev 3 identifies a precise repair obligation or needed compositional interface. Then dispatch the narrowed briefs below, not a new general rework of the common layer. Dev 4 continues existing work only.
5. Preserve the original theorem obligations and registry statuses. An obligation demonstrated false for a frozen comparator is not relabeled open/true simply because a new variant is proposed. Define corresponding new-profile obligations; maintain the dependency graph, source-to-term/term-to-host direction, and explicit proof versus evidence status.
6. Establish the precise acceptance criteria below and identify the smallest necessary changes to tranche scheduling. Proposed staging:
   - **R0:** source adjudication, comparator preservation, repair docket;
   - **R1:** explicit minimal repair candidate(s), exact transition rules, hypotheses, counterexample exclusion and proof plan;
   - **R2:** targeted compositional and term-assignment derivation, establishing concrete repair interfaces;
   - **R3:** full selected-profile safety/liveness proof and extraction through the existing proof/checker tranches (including T11 for full M05, not a second informal proof track);
   - **R4:** only after existing approvals, Rust refinement, host admission and cost evaluation.
   These are work packages; do not renumber T01/T03/T11 or move proof deadlines without a Manager decision. The mathematical candidate may be defined before its theorems are proved; counterexample exclusion is not a theorem of full correctness.
7. Report material choices to Meredith rather than enact them: source interpretation, timing/fault contract changes, altered liveness target, security boundary, selection of a repair relative to an exact source profile. Reversible engineering decisions remain Manager's.

### Exit of this coordination brief

Return a concise decision receipt and revised sequencing/ownership map; issue only necessary fresh dispatches. Identify the baseline for each proposed model, the exact scope of permitted work, dependencies, exit tests and holds. State whether a source-neutral common-layer freeze can be decided independently of source selection. No code integration or change to consensus-critical node behavior.

## 3. For Dev 3 (Consensus) — primary repair study

### Objective

Develop the smallest defensible, explicitly named derivative of published Cordial Miners v6 that has a credible path to certification under ordinary eventual synchrony, preserving the blocklace, causal ordering, cordial dissemination strategy and three-round finality mechanism wherever justified. This is a design goal, not a constraint that warrants retaining an unsound rule or smuggling in a timing assumption. Retain the distinction between a repaired derivative and the original protocol.

### Inputs and custody

- Exact v6 research reference: https://arxiv.org/html/2205.09174v6 — §2, Algorithms 1, 2, 3, 4.2, §6, Appendix A and Appendix C (especially Props 34–39).
- T01 v0.2.1 base SHA-256: `211146b1e69490d6885c357f8a28bb5820fb54bfd26b2a2c3e8ed29eb37527a3`.
- Controlling v0.2.2-final delta (13:56) SHA-256: `053d90fed5da42fded777d2045f71324bf044e4a3608adc6aa12acdf0352cf07`.
- Astra R02 (12:30) SHA-256: `10e0cc32faed8f482777a84f9c09244050b974864b4435250e69c0611e9cefcd`.
- M-C01-SRC-04 source-first annex and independent reviewer findings when available; preserve their adjudication status.
- Preserve ADV-R02-L1-E0N-v0.2.1 and ADV-R05-RMAX-SKIP-PIGGYBACK-01, with exact hypotheses and evidence.

Do not re-invent the common layer, reclassify experimental models as the paper, or promote a source interpretation to adopted profile. Do not use actual client code as evidence of equivalence without a separate authorized mapping.

### Step A — diagnose the proof failures

For each adverse case, identify the failing obligation, quantifiers, model, admissible execution, earliest point at which the missing property becomes necessary, and the source event(s) or absent transition(s) responsible.

- **Dissemination/advancement:** in the seven-body RMAX stall, a correctly signed B2 is buffered by honest receivers because a valid A1 is missing, and no further creation can trigger the piggyback that would send A1. Separate availability, auth/validation, recursive dependency closure, and progress of accepting ready work. A transport-delivery bound is not an acceptance or missing-parent availability bound.
- **Leader liveness:** in E0-N, prompt delivery and individually fair finite signing/service still permit recurrent waves with no final leader. Separate actual creation/publication, honest round entry, phase knowledge and expiration, and recurrence of successful waves. Do not infer bounded creation skew, bounded readiness/handler delay, leader alignment or stochastic recurrence from ordinary transport ES.
- Assess whether each counterexample transfers to the directly reconstructed source; if not, state exactly which rule excludes it. Neither existing adverse trace by itself refutes the original paper.

Give a table: failed claim | necessary local condition | responsible rule | candidate repair interface | remaining global proof. A counterexample gives a constraint on a repair, not generally a unique or sufficient repair.

### Step B — calculate candidate repairs

Consider a small number of alternatives. For dissemination, examine independent authenticated missing-dependency requests/response (including fair retry or service), explicit closure attachment, or an appropriately justified change to piggyback depth/trigger. Prove that a repair can obtain the necessary data from a correct holder rather than require Byzantine cooperation; address authentication and finite resources. For progress, examine phase/advance synchronization or certified availability conditions, rather than treating larger timeouts as a generic solution. No fixed timeout can bound arbitrary finite unbounded service.

For each candidate specify exact state, labels, guards, environment, transitions and effects. Compare preserved and changed portions of the baseline; determine whether it is a process context on channels, a change to the core state machine, or both. Do not force a channel-only representation if internal progress logic has to change. For a channel repair, identify permitted observations, interface events and state, private capability boundaries, and what guarantee is exposed to consuming processes.

Use ordinary ES first; explicitly flag if progress genuinely needs an additional timing/service assumption and obtain adjudication before adopting it. A stronger conditional lemma may be useful evidence but cannot discharge M05. If deterministic progress is unachievable for a chosen model, characterize the impossibility or need for a different mechanism, including any exact stochastic/fairness assumptions, rather than asserting probability-one liveness without a proof.

### Step C — proof plan and comparison

For each candidate:
1. Identify the step or invariant that excludes each adverse trace. Demonstrate exclusion with a mathematically justified argument; preserve the original negative controls. A finite model check is corroboration, not full liveness.
2. Define profile-independent and profile-dependent proof obligations explicitly: validity, authentication, safety/anchor/order and consistent issued prefixes; data/closure dissemination; advancement; recurrent final leaders; delivery and full ordinary-ES M05. Recheck every safety dependency touched by repair. Avoid circularly assuming advancement to prove ingress and ingress to prove advancement: use a joint progress argument or an independently established premise if necessary.
3. Identify the remaining lemmas and an acyclic proof plan; do not assert a full theorem ahead of T11's verification. Prove useful local lemmas in this design study if tractable, reporting status precisely.
4. Compare logical message counts, bytes/closure evidence, signature verification work, storage/buffer retention, quorum rounds, latency assumptions and adversarial resource amplification. State good-case and worst-case conditions separately. No timings in workspace; report counts and assumptions. Preserve security and metering boundaries; no charges, refusal texts or replay changes authorized.
5. Recommend a smallest defensible candidate and state why. Minimality may be a design/Pareto judgment, not a theorem, unless a metric and proof establish it. Name any irreducible core changes and report alternatives for Manager adjudication. Do not adopt an experimental profile yourself.

### Exit artifacts

One bounded repair docket/annex, not another monolithic rewrite:

`For-Manager_Re-Cordial-Miners-Proof-Directed-Repair-Candidates_<timestamp>.md`

Include exact controlling source hashes, reference baseline, adverse mapping and detailed repair transition rules, proof obligations and dependencies, concrete worked traces, preliminary cost counts/symbolic bounds, recommendation and unresolved choices. Include a short independent-review handoff and precise questions for Dev 1/2. This is scientific design only until Manager issues fresh implementation authority.

## 4. For Dev 1 (Formal Semantics) — targeted follow-on, dispatch after repair docket

### Objective

Make a mathematically precise compositional repair judgment using the existing finite signed semantics and observer distinctions, extending only where a concrete obligation requires it.

Start from a precise protocol transition system P, a faulty communication/environment model F, and desired guarantee G (safety plus separately formulated progress). A candidate repair context C represents additional processes and/or permitted interface rewiring. Seek a conditional rule of the form:

```text
P satisfies local invariant I under an explicit interface contract A
C realizes A under F (with specified progress/scheduling premises)
C[P] preserves the designated safety observations and interface behavior
---------------------------------------------------------------
C[P] satisfies G under F
```

This is a proposed formulation, **not** an existing theorem. State exactly which safety, refinement and liveness hypotheses give the conclusion. In particular distinguish:
- Finite evidence for an atomic capability/closure obligation from temporal assertions about infinite admissible runs.
- Existential reachability from universal (or precisely probabilistic) progress.
- Safety simulations from divergence-sensitive or fair progress-preserving refinements; hiding repair traffic must not hide starvation, refusal, extra authority or an infinite internal loop.
- Actual environment assumptions from obligations discharged by the repair process.
- Data/evidence transport on channels from genuine modification of the application protocol.

Use Dev 3's concrete missing-dependency case first. Define a cut/interface exposing the missing-body requirement and the least observation needed to formulate it; show when a closure producer/consumer witnesses that requirement in the existing coalition semantics. Then address the selected progress repair with the appropriate branching-time structure, explicitly specifying adversarial scheduling and fairness. Do not attempt to encode unbounded liveness as a collection of positive finite certificates without a sound temporal proof principle.

Preserve common-layer semantics, typed scopes, finite pack termination and identity/binding, unless a localized defect is discovered and escalated. Work with Dev 2 on exactly the same interface and observer. Where OSLF or GSLT transport is used, state actual maps, adequacy/refinement assumptions and whether the property (including fair liveness) is preserved; untimed bisimulation alone does not automatically provide this.

**Exit:** localized judgment/rule(s), precise premises, concrete semantic derivation (or a precise obstruction) and proof dependency changes, if any. Report whether the existing rules suffice. Return `For-Manager_Re-Proof-Directed-Repair-Composition-Semantics_<timestamp>.md`. Do not restart grammar/semantics development in the absence of a localized blocker.

## 5. For Dev 2 (Term Assignment) — targeted follow-on, dispatch after concrete repair interface

### Objective

Investigate the constructive content of Dev 3's repair obligations with Dev 1's agreed semantic interface. Deliver a small, independently checkable typed rho witness where the existing constructor language supports it, or identify the precise additional constructor/primitive/proof obligation needed.

For a failed or open judgment, isolate a residual interface contract A rather than assume that failure directly supplies a proof. The schematic calculation is:

```text
Gamma, hole : A |- P : G
Delta |- R : A
-------------------------------- (justified composition/cut)
Gamma, Delta |- P[R/hole] : G
```

This is schematic, not a rule already admitted by the kernel. Discharge compatibility, substitution, scope, polarity, linear-resource and effect premises; if A describes a temporal guarantee, ordinary finite cut alone cannot establish the conclusion. In particular a failed proof search may reflect incompleteness, a missing lemma, an inconsistent specification, an actual counterexample, or unavailable environment hypotheses. Do not synthesize authority from failure.

Relate the construction to Meredith's earlier generalized-channel proposal. For polarized uses of an original channel, consider an explicit wiring such as

```text
P(x+, x-) | C_R(x+, x-, y+, y-) | Q(y+, y-)
```

with typed encoder/decoder or control processes at the appropriate endpoints. Specify orientation, linearity/duplication restrictions, who sees what, allowed host effects, and whether the wrapped protocol has the required observation/refinement relation. Do not treat ordinary forwarding as automatically bisimilar in the presence of extra delay, failures, or externally visible repair traffic.

Begin with the missing-dependency case. Give a derivation exposing the residual obligation, a concrete repair term or term skeleton with every remaining hole explicitly typed, and an evidence/checker format using existing independent finite witness rules. For the chosen coordination repair, determine what term support and branching-time/liveness proof are needed; distinguish actual extracted executable strategy from a proof object that only checks finite evidence. No arbitrary proof oracle, synthetic trusted events, or unauthorized native primitives.

Trace the construction through erasure/extraction and the existing certificate boundary. For any eventual Rust lowering, list simulation obligations and trusted components; no implementation dispatch follows from this brief.

**Exit:** one concrete example showing how failed proof obligations inform term structure; derivation/checker obligations; explicit unsupported cases; proof-refinement dependency mapping. Return `For-Manager_Re-Proof-Directed-Repair-Term-Assignment_<timestamp>.md`. No general synthesis engine or new term grammar without Manager adjudication.

## 6. For Dev 4 (F1R3Node-Rust) — notification, no new dispatch

No change to your current remit, approved pins, host discovery or outstanding runtime tasks. The proposed source derivative and optional typed-channel repairs are not approved plug-in profiles. Preserve the host boundary: verified inputs and permitted effects only; the host retains signing, storage, network, closure validation/effect gates and state commit. A repair process does not acquire RSpace or signature authority by being a witness.

If separately asked by Manager once a concrete repair interface exists, identify feasibility/host obligations for dependency retrieval, timers, verified event delivery and accounting without implementing or changing existing consensus rules. Do not silently turn eventual local service into bounded service. Any charge, recorded event/order, replay acceptance, refusal text, language meaning, toolchain/dependency or CA interface issue must be escalated per Meredith's rules.

T02-A runtime, second-drop P0-B and approved exact base/workspace remain separate gates. No new branch or build/test runs authorized here.

## 7. Independent Reviewer — scope clarification for Manager to relay

Continue the current disinterested review of the common definitions, source interpretation, and both adverse executions. Do not substitute review of a repaired model for an assessment of the exact existing models. Once a separate candidate is defined, perform a narrowly scoped follow-up review: whether its changes exclude the adverse cases under **unchanged stated** assumptions, whether safety assumptions remain valid, whether the proof dependency changes are sound, and what remains necessary for full ordinary-ES M05. A finite reproduction or local lemma does not close the programme gate. New claims originating with Meredith/Astra require disinterested assessment as before.

Astra can critique mathematical derivations, reconcile contributor work, and elaborate the research synthesis; Astra is not a disinterested reviewer of originating claims.

## 8. Acceptance gates and scientific success criteria (all still open as applicable)

| Gate | Required evidence | Explicit non-evidence |
|---|---|---|
| Source adjudication | Exact paper mapping and documented choices, independent assessment | Declaring a convenient comparator equivalent |
| Candidate definition | Exact revised transition system and fault/timing assumptions, Manager/Meredith acceptance as required | Candidate happens to pass a trace |
| Repair derivation | Residual obligations, justified composition, checked concrete witnesses or explicit open holes | Failed proof search treated as sufficient repair specification |
| Safety | Checked proofs of all affected properties, original assumptions or explicitly approved replacements | Absence of output or absence of observed safety bugs |
| Full ordinary-ES liveness M05 (T11) | All admissible runs under the selected exact model, or explicitly approved probabilistic theorem with law and quantifiers; full progress/dependency proofs | P02b strengthened study, finite tests, larger timeout alone |
| Extraction and implementation | Checked extraction/erasure and correct refinement to typed rho/Rust/host, all-input certificate checks and runtime fit, accounting/replay/security evidence | Witness exists only as a paper proof or passes selected examples |
| Admission | Existing admission rule, independently checked certificate bound to exact profile/artifacts and trust/fault contract; separate implementation approval | Manager endorsement or paper citation alone |

The central research question is not whether verification can find bugs (a well-established use of formal methods), but whether the term-assignment discipline and generalized channels make **repair obligations constructive and compositional**, and whether cost accounting lets us rank correctly certified alternatives. This is a potential POPL contribution, not an established universal or complete synthesis theorem. The worked example should establish the concrete derivation, state its limits, and distinguish claims requiring further proof.

## 9. Reporting, unchanged rules and custody

All briefs here are read-only/private mathematical design briefs. No repository writes, branch creation, host integration, deployment, client-equivalence assertion, charge changes, language changes, or downstream tranche work authorized. The preceding Manager-approved exact pins stand; no new pin requested. If future implementation is authorized, Meredith's complete session rules apply, including exact branch bases, no force push, no collaboration on other agents' branches, Manager-managed integration, no CI/PR/issues, exact author/commit conventions, no weakened tests, security findings as tests only, no local timings and decision logs.

Use standard report order:

TRANCHE / STATUS / BRANCH (name + full SHA, or none) / EXIT TEST / DECISIONS LOGGED / ESCALATIONS / SURPRISES / Ran / Not run / Only read / NEXT.

Record precisely what was proved, what was refuted, what was conjectured and what was tested; never imply an observed result from an unrun experiment.

**Manager's immediate next step:** acknowledge Meredith's direction, retain source-first review, and issue a bounded Dev 3 design brief with the sequencing and assumptions above. Dispatch Dev 1/2 only when there is a concrete residual obligation/interface. Notify Dev 4 of no scope change. Route future independent review through Manager. Do not re-open settled material without a specific blocker.
