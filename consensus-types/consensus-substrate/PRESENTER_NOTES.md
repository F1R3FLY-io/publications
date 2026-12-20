# Consensus as a communication substrate
## Presenter notes — Tuesday, 22 December 2026
**Audience:** client already committed to heterogeneous sharding and developing Cordial Miners. **Objective:** approve a parallel proof-directed pilot without displacing current implementation. Main discussion: slides 1–24. Slides 25–27 provide technical backup.

### 1 — Cover
Open: “We've already agreed that different domains need different consensus. The question now is how we can deliver those mechanisms fast enough, and with the guarantees our clients will actually depend on.” The transport analogy is conceptual: the proposed layer uses ordinary Internet transports, and adds agreement, validity and fault-model-specific guarantees.

### 2 — A family of certified protocols
- Acknowledge the investment in Cordial Miners. Avoid characterizing the team or its performance negatively.
- Ask what will happen when the second and third protocols need to go through the same assurance and integration process. The proposed change makes their current proof and implementation assets reusable.
- Frame the choice as parallel work, not a rewrite of the pilot.

### 3 — Internet transport contracts
- The original Internet ecosystem was enabled by stable interfaces with differentiated service. TCP provides an ordered reliable byte stream; UDP has no delivery/order or duplicate-protection guarantee. QUIC is built over UDP and adds secure multiplexed streams.
- "Exactly once" is useful shorthand only for unique bytes delivered in an intact stream. A reconnect/retry can re-run an app operation; exactly-once business effects need a separate application contract.
- Services spanning many untrusted machines need something more: agreement on the values or effects that matter.

Sources: [RFC 9293 §2.2](https://www.rfc-editor.org/rfc/rfc9293.html#section-2.2), [RFC 768](https://www.rfc-editor.org/info/rfc768/), [RFC 9000](https://www.rfc-editor.org/info/rfc9000/).

### 4 — One level up
- Analogy: “supercharged TCP” is a family of higher-level contracts implemented over network transports. Some contracts protect data recovery, some certify evidence and others ensure agreement/uniqueness.
- Show that the same f1r3lang application-facing contract can be implemented by different permitted mechanisms. The current F1R3FLY consensus-neutral architecture separates reduction and ownership/order decisions. The proposed typed channels are an additional, not yet shipped, layer.
- Cross-shard effects require compatible contracts and checked handoff/ownership; two separately correct shards do not automatically give atomic cross-shard transactions.

Source: [F1R3FLY consensus-neutral execution architecture](https://github.com/F1R3FLY-io/f1r3node-rust/blob/master/docs/artifacts/f1r3fly-consensus-neutral-sm.md).

### 5 — Domain requirements
- Invite the client to refine the actual domain policies; this is a requirements matrix, not a recommendation to use a named blockchain for every workload.
- Streaming media chunks may tolerate loss, while authenticated access or payment still needs stronger guarantees. Market-data feeds and executed order matching have different contracts.
- Concurrent document merges can avoid total ordering where operations commute, but consent/permissions and noncommuting invariants may need coordination. For geospatial data, signed provenance is not proof of real-world truth; exclusive rights and shared updates may require consensus.
- Ask which operations truly require agreement on one value or one consume event.

### 6 — Coordinate conflicts
- Source RSpace execution can commute on nonconflicting names according to the architecture note. Domain-specific consensus does not remove the need for common closure on actual conflicts.
- This exhibit is a qualitative architecture, not a claim of measured throughput improvement.
- Isolation and shared failure assumptions determine whether domains can safely progress independently.

### 7 — AI acceleration
- Separate the opportunity from the threat: code generation and test creation can accelerate development, while adversaries can iterate on weaknesses and shared dependencies. Do not imply a particular client breach or quantified acceleration.
- Treat cybersecurity armageddon as a design stress scenario. NCSC's 2025 outlook and 2026 review assess increases in speed, efficiency and scale of cyber operations from AI, not a prediction that every system is already compromised.
- Use AI for candidate generation, proof search and testing; use a trust-minimized checker and human threat-model review for release decisions.

Sources: [NCSC, Impact of AI on cyber threat from now to 2027](https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027), [NCSC Annual Review 2026](https://www.ncsc.gov.uk/collection/annual-review-2026/understanding-threat/ai-impact-cyber-threat).

### 8 — Declared fault model
- Distinguish malicious faults from random errors: an equivocating validator can choose conflicting messages, and a shared cloud/provider/software dependency can create correlated failures. Quorum counts alone do not prove independence.
- Document identity and membership, maximum adversarial weight, timing, persistence, reconfiguration, network isolation and resource/DoS limits.
- Require replay protection, independent governance/recovery, least privilege and security reviews alongside fault proof. A protocol theorem does not establish secrecy or truth of real-world data.

Source: [NIST SP 800-218, Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final).

### 9 — Checked certificate
- Show the static chain: spec -> term proof -> extracted generated artifact -> verified refinement or proof-producing compilation -> version-bound manifest -> trusted loader.
- A signature proves origin/integrity of artifact, not that its semantics are correct. The checker must validate the certificate relation to the actual artifact.
- If probabilistic semantics are approved, require exact accounting and explicit effect type. If closure must be exact, require a separate exact closure capability.

### 10 — Perimeter
- A severe stress case may violate the model entirely. No guarantee of availability under arbitrary permanent network partition and no agreement theorem when its fault bound is breached. Monitoring cannot in general detect every violation.
- Fail closed for any observed invalid context/certificate; isolate and trigger a separately certified recovery process. Keep key custody and update dependencies scoped. Cryptographic agility is a requirement, not a guarantee that post-quantum cryptography makes the whole system secure.
- NIST published FIPS 203 (KEM), 204 and 205 (signatures). They are examples of standardized agility targets; benchmark and verify actual implementations.

Source: [NIST, approval of FIPS 203–205](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved).

### 11 — Three levels
- One checked proof has computational content. The first extraction is an executable consensus witness. The second uses a fault/observation or holder proof to derive a recovery procedure. The third inserts that procedure in a typed generalized channel, with its own behavior proof.
- These levels are complementary, not three mutually exclusive products. A proof of agreement alone does not automatically supply a payload encoding or a compiler proof. Need sufficient constructive witness, separation or surviving holder premises, and runtime refinement.

### 12 — Algorithm synthesis
- Intended pipeline uses Gabbay's coalition logic and graded where-clause semantics, term assignment to rho with joins, a compiler to Rust and proof certificate. This is a research program, not unrestricted proof-to-Rust synthesis deployed today.
- The client can supply CM's source invariants and refinement targets; F1R3FLY develops common proof/checking infrastructure. Use the first candidate to expose the real proof costs and reusable portions.

Source: [F1R3FLY consensus-types](https://github.com/F1R3FLY-io/publications/tree/main/consensus-types); Proof-Carrying Consensus and revised case studies, 19 Dec 2026.

### 13 — Published Cordial performance
- DISC 2023 Table 1 and Section 7 characterize the paper's theoretical protocols; compare only within synchrony regime. ES expected rounds CM 4.5 vs Bullshark 9; asynchronous CM 7.5 vs DAG-Rider 12. Good-case 3 vs 4 and 5 vs 8 respectively per paper. An interval between consecutive final leaders is not a client transaction wall-clock latency.
- Section 7 amortized bit complexity is per transaction with O(n) batching: O(n) in synchronous good case with f=O(1) for ES, O(n²) worst case at f=Θ(n). This does not say current implementation achieves these costs. Additional availability and ownership proofs/traffic may change practical costs.
- Their current protocol choice is sensible and the pilot should preserve its ordering proof.

Source: [Keidar, Naor, Poupko, Shapiro, Cordial Miners, DISC 2023, Table 1 and §7](https://doi.org/10.4230/LIPIcs.DISC.2023.26).

### 14 — Spatial code
- Seven miners, a five-holder receipt certificate, at most two Byzantine holders -> at least three distinct correct surviving holders. Under the correct-holder service and valid committed-word premises, use a [7,3,5] Reed–Solomon erasure code.
- Ideal all-seven payload distribution: 7 complete copies vs 7 fragments of size 1/3 = 7/3 payload copies. Reduction 1 − (7/3)/7 = 2/3, rounded 67%. Does not include actual network messages, metadata, signature/commitment checks, repair or repair replication. This proves a homogeneous symbol-rate result, not an optimal implementation.
- Unverified fragments are not just erased; with two unknown errors plus two missing coordinates, the ordinary [7,3,5] error/erasure guarantee fails. Require verified binding to one valid committed word and retention until recovery.

Source: Consensus as Error Correction, 20 Dec 2026, Theorems A–C and seven-miner example.

### 15 — Receipt refinement
- Ordering still uses blocklace/ratification. New availability-refined descriptor rule requires a receipt witness for every admitted body and correct-holder service. Do not alter protocol safety inadvertently by waiting where the original progress proof needs a transition.
- Measure payload savings against the cost of dispersal before admission, code validity, receipt verification, retries, and recovery. For small payloads metadata may dominate; for large payloads the advantage may be larger. No benchmark exists yet.
- The exact encoding/recovery result cannot by itself authorize a spend/consume. Source ordering and owner/host proof are still required.

### 16 — Temporal redundancy
- Different use of codes: for Snowman for partial synchrony (Algorithm 3), repeated sampled lock observations are the protected evidence, not a static arbitrary file. At k=80, a=72, hard mode uses 12 consecutive; alternative temporal mode seals 18 polls and requires 14 successes.
- Conditional upper bound θ=.0131 for unsupported poll. Original local window bound θ^12 = 2.55420380699e-23. Tail B(18,14,θ)=1.27688133716e-23. Illustrative good-poll independent p=.95 gives p^12=54.0360%, binomial B(18,14,.95)=99.8454%. These are analytic comparisons for one declared start. Both tests depend on the source eligibility/locking assumptions. Neither number is a measured per-decision or network safety probability.
- Slot counts 12×80=960 and 18×80=1,440; window completion may be more expensive even as interruption tolerance increases.

Sources: [Buchwald et al., Snowman for partial synchrony, January 2025, Algorithm 3 and §8](https://arxiv.org/abs/2501.15904); Temporal Error Correction, 20 Dec 2026.

### 17 — Soft evidence
- Prior analysis uses full graded order-statistic spectrum for effective support S (grades discount actual verified support), normalized product with ρ=9/4 and Z=2^80+(7/4)^80+(3/2)^80. Crossing threshold 1/ε where ε=.0131^12. Uniform pre-draw domination across candidate choices, Ville bound for optional stopping within a declared start. It needs separate proof at sampling, lock and host layers.
- Constant scores 70,72,74,76,78,80 cross at 40,18,12,9,7,6 polls. 68 does not cross. Multiply by 80 for draw slots. These are arithmetic scenarios conditioned on observations, not source probability of those score sequences, latency or measured throughput.
- Advisory monitor first. Good-case drift and actual liveness require additional premises; never restart the risk budget for free.

Sources: Temporal Error Correction, worked comparisons; Howard et al., [Time-uniform Chernoff bounds via nonnegative supermartingales](https://doi.org/10.1214/18-PS321), 2020.

### 18 — Generalized channel
- Polarization separates positive send and negative receive endpoints. Cπ can be distributed across nodes; the visible typed logical channel remains stable while implementation changes. A payload channel recovers original value, an evidence channel gives an observation/qualification witness, a decision channel gives authorized agreement. They are different contract types.
- Realize the original send and join semantics: proof of correct decoded bytes does not prove duplicate suppression, logical occurrence identity, exactly-once committed effect or joint atomicity. Atomic matching authority and compiler proof required.
- If implementation is chosen when a channel is created, freeze version, fault assumptions, risk and policy in capability/manifest. Cross-shard changes require checked migration.

Source: Fault-Tolerant Realizations of Cut, 20 Dec 2026.

### 19 — Joint coding and semantics
- Toy arithmetic: (a,b,a+b) preserves both values over a field after any one known erasure, provided valid coordinates. Independent repeat twice on each name uses 4 symbols; 3 is a 25% reduction on this toy group. Does not correct an unknown error or recover original pair from just the sum.
- Joint batching can wait for a missing partner; it must not block a causally needed independent output. The proof must preserve legal source traces and include service before claiming liveness.
- Even where multiple replicas decode one occurrence, only one application-level take may consume it. Reuse matching authority, not independent materialization.
- Longer-term research: causal prefix separation can protect a projection of an interaction history, with effective presentation and already-authorized event guard.

### 20 — Compare levels
- Qualitative options rather than unsupported estimates. Algorithm extraction amortizes common infrastructure; coding can reduce payload overhead but adds CPU, commitments, repair and time; the channel effect can amortize application integration but needs a more demanding end-to-end proof and matching authority.
- Different fault guarantees must not be compared simply by bytes or polls. For each variant measure whole system at equal assumptions or show why contracts differ.

### 21 — Engineering break-even
- Estimate person-hours of common kernel, proof tooling, manifest checker, code generation and runtime realization as H. For candidate i, estimate proof-specific costs A_i versus total equally-assured manual design, implementation and checking M_i. Reuse improves economics only if H+ΣA_i < ΣM_i.
- Include cross-protocol maintenance, dependency upgrades and recertification in both sides. The figures are not known; the pilot is how we collect them.
- The same compiler and shared proof infrastructure form a trusted dependency, so strict review, isolation and reproducible builds remain critical.

### 22 — Cost measurement
- Record bytes including commitments, receipts, headers, retries; CPU signatures, verification, interpolation, locks; stored metadata and retention; p50/p95/p99 end-to-end for accepted effects and recovery. Include failed/abstained attempts in denominator policy. Count emitted qualifying evidence separately from authoritative decisions.
- Compare one fixed environment, fault and error budget, common input mix and payload size range. Measure baseline uncoded CM and receipt-refined CM modes separately from Snowman monitor.
- Report proof generation/check overhead and build time independently of steady-state consensus costs. No client data supplied yet, so report pilot measurements before cost promises.

### 23 — Pilot timebox
- Suggested ten working days, subject to client access and staffing. Deliver scope-locked specification and cost baseline; a finite receipt/recovery and atomic matching reference model; a clear proof-obligation ledger and partial checker; a documented next-step recommendation. It is not a promise to finish full proof of network, compiler or production finalization.
- Client shares implementation traces, source assumptions and test infrastructure. F1R3FLY owns proof interface, extraction and integration proposal. Joint team agrees benchmarks and stop/go gates.

### 24 — Decision
- Ask explicitly: who owns proof extraction and who owns CM source invariants? Agree the fault model and acceptability of exact vs probabilistic closure.
- Ask to authorize a scoped two-week parallel workstream with a review on completion. Continue the current CM implementation. Commission the next protocol only after measuring what was reused.
- Suggested criteria: model/contract explicit, finite reference checks passing, remaining realization gaps identified, apples-to-apples baseline collected, no live irreversible effects from uncertified adapters.

### 25 — Risk backup
- Illustrative extreme finite horizon M=W0≈1.6e15 correct-poll starts (the prior paper uses at most 10,000 processes, 1,000 years, five starts/s). Per escape bound u≈1.17038e-20 and per-window observation ε≈2.5542e-23 give M(u+ε)≈1.8767e-5. Dominating risk is the lock-escape term. Lowering local false support does not proportionally lower total system-level risk.
- These are conditional guarantees from a mathematical example, not a permitted risk target for production. Every start is charged, and shared events counted once only if truly common. Source/refinement and actual operating assumptions must be checked.

### 26 — Maturity backup
- 46,585 exact arithmetic interpolation checks: 11^3 messages × 35 coordinate triples. 4,980 visible source-step simulations in finite 2,250-state model; 12,690 stutters. Model presupposes verified recovered values and atomic ledger. It is not a real network model or validated Rust compiler.
- Proofs in proposals are conditional and abstract. A proof assistant, source-state protocol refinement, network correctness, compiler and exact deployment gate remain work. No protocol upgrade or production certificate is implied.

### 27 — References
The slide lists sources intended for client follow-up. Complete companion manuscripts from the current F1R3FLY research discussion (19–20 Dec 2026), not external peer-reviewed publications:
- Proof-Carrying Consensus for F1R3FLY: From Three-Valued Coalition Logic to Certified Rho Processes and Rust Shard Engines.
- Proof-Carrying Consensus: Two Case Studies (Cordial Miners and Avalanche).
- Consensus as Error Correction: Extracting Codes from Coalition Proofs.
- Temporal Error Correction and Graded Decoding of Consensus: Proof-Directed Snowman Decoders.
- Fault-Tolerant Realizations of Cut: Proof-Directed Synthesis of Generalized Channels in Rho Calculus.

Brand assets: F1R3FLY.IO brand portal, November 2026 kit, supplied in source ZIP under assets. Fonts are League Spartan and Source Sans 3.
