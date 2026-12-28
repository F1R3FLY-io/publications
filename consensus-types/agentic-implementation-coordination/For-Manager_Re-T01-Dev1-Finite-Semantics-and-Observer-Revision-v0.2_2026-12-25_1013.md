# F1R3FLY | T01 — Dev 1 finite signed semantics and observer revision v0.2

**For:** Manager Agent, via Meredith  
**From:** Dev 1 — Formal Semantics  
**Re:** M-C01-01-DEV1-R02 — revision proposal responding to Astra R01  
**Timestamp:** 1013 PST, 25 December 2026  
**Authority:** PRIVATE DRAFT / READ-ONLY; not an accepted profile, proof closure, runtime admission or downstream dispatch.

## TRANCHE

T01, E0 research profile: eventually synchronous, three-round-wave Cordial Miners (CM) arXiv:2205.09174v6. GZ arXiv:2502.00892v2 and ST arXiv:2303.09287v5 are the semantic references. This is my contribution to Dev 3's single integrated v0.2, not a competing freeze. Client equivalence and P0-B are separate. All REQ/OBL and later theorem obligations remain OPEN.

## STATUS

**Revised specification ready for integration and review, conditional on joint interface reconciliation.** A08–A11, A13–A14 addressed below at definition/statement level; A01–A04/A07/A12/A15 supporting contracts supplied. A05–A06 remain Dev 3 source-progress issues; no weakening of the original ES research target. No independent adjudication or acceptance claimed. In particular Astra's disclosed participation in originating claims precludes treating its affirmative recommendations as independent final proof review.

## BRANCH

None. Three exact pins re-fetched at detached HEAD using provisioned trusted CA; clean tracked trees, no branch created, committed or pushed; no PR, issue, CI or runtime change. Work in private scratch only. Receipt in §8. Earlier v0.1 access limitations are superseded for these exact inspected files, not for runtime execution.

## EXIT TEST

The contribution required by dispatch is met **as a draft**: normative candidate rule inventory (§1), ledger (§2), immutable typed index and bridge (§3), precise theorem/contracts (§4–5), row crosswalk and review dispositions (§6), bounded controls with reproducible source (§7), pinned-source receipt (§8). Independent acceptance, exact integrated source transition/timer rules, owner agreement on constructor/index names, and approved actual host mapping remain missing. T01 exit requires definitions plus accepted statements, not completion of all proofs. T03 additionally requires expressly accepted profile, approved standalone root/repo and start SHA, and new work brief; no automatic dispatch. No T03+ activity here.

## DECISIONS LOGGED

The following are proposed normative choices **within this revision**; not changes to enacted source/interface.

### 1. Finite spatial semantics and signed rule inventory (A08; R01-03/04)

#### 1.1 Model, grammar and indices

Fix finite nonempty ordered carrier I (authorized points/authors for E0), finite set of opens T ⊆ P(I), with ∅, I ∈ T and union closure. Write Q = T minus {∅}. Declare a canonical order on I and on Q (e.g. lexicographic ordered incidence vectors); use a complete duplicate-free enumeration and membership decision, both independently checked against declared frame. The exact canonical byte encoding and comparison are later schema decisions, not node constants. Do not assume intersection closure; do not replace Q by a basis without a theorem for the precise formula. In cardinality-quorum E0 take T={∅}∪{J⊆I: |J|≥q}, q=⌊(n+f)/2⌋+1, n=|I|>3f, n≥3 under proposed profile, q≤n−f. This is one frame, not the general definition. All quantification over opens below is over Q, nonempty actionable opens.

Let h be a fixed model context:
    
    (semantic version, theory, profile, shard/genesis/epoch, membership,
     frame, model/snapshot commitment, stage n_s, observer, valuation,
     subject/decision scope, typed ground environment σ)
    i=(h,p,O),  p∈I, O∈Q.

Stage n_s is a logical stage, not population n, wall clock, inbox size, or source depth. Stage set N may be any declared set with a fixed stage for evaluation; no stage quantification/advance in this fragment. Profile decides how stage identifies source snapshot; no changing stage or model implicitly. A model is independent mathematical data with a total pointwise valuation V(n_s,p,P,args) in L={f<b<t} for each admitted typed ground atom at the fixed context, including its parameterized immutable datasets. Observer and valuation identity bind this meaning; valuation does not depend on current O, availability of proofs, receipt or checker. Models with different value assignments are different models, even if current evidence is identical. Unknown or incomplete input does not make an atom denote b. The semantics of a partially known model is the set of possible coherent completions, not a fourth mathematical truth value.

Grammar (closed after well-typed ground substitution; formulas finite trees, immutable proof DAG sharing allowed):
    
    u ::= typed ground literal | bound data variable x | registered total typed data constructor(u1,...,ur)
    A ::= f | b | t | P(u1,...,um)
        | ¬A | (A ∧ A) | (A ∨ A)
        | box_member A | diamond_member A | exists_open A | forall_open A

Only declared atoms (including checked ground equality/membership and §3 derived source atoms) and typed data constructors are admitted. All data arguments have a declared sort and validated binding; no unregistered operation or evaluator callback. Data constructors are schematic in the metalanguage: exact registry entries and codecs subject to later schema freeze. No object-language binder or unrestricted value quantifier; dependent sums/products over exact finite authenticated source data are typed proof families, not extensions of A. No implication/MP, ex falso, arbitrary truth tests, temporal next/previous, stage shifts, general μ/ν, T/B modalities, unexpanded modal operators, general higher-order reflection, arbitrary full GZ/OSLF theorem, or graded-authority coercion. Boolean all-step invariant/fixpoint in §5 is separate external LTS reasoning; not part of this grammar.

#### 1.2 Independent denotation

For all i, v_i(const)=const, v_i(P(args))=V(n_s,p,P,σ(args)); no implicit p∈O premise. v_i(¬A)=neg(v_i(A)), neg(f)=t, neg(b)=b, neg(t)=f; conjunction=min, disjunction=max.

| Formula | Exact denotation |
|---|---|
| box_member A | min over j∈O of v_(h,j,O)(A) |
| diamond_member A | max over j∈O of v_(h,j,O)(A) |
| exists_open A | max over J∈Q of v_(h,p,J)(A) |
| forall_open A | min over J∈Q of v_(h,p,J)(A) |
| Co A | macro exists_open (box_member A) |
| Contra A | macro forall_open (diamond_member A) |

Co and Contra are *only* expansions, no independent proof axiom. Co means some entire open, not a quorum containing the incoming point; Contra is every open has a member witness. By antitone involution ¬Co A=Contra ¬A. No local-Co rule admitted. GZ v2 Fig. 1, 5–6 distinguish pointwise atoms, broken semantic value and fixed valuation under spatial steps. The local p∈O clause in pinned quorum-note.tex is a different local graded convention, not an authority to change GZ here. GZ designation is b or t. Authoritative action requires definite t of required exact predicate(s), checked evidence, and independent static/dynamic effect gates (§5.5); a designated broken value is insufficient.

#### 1.3 Signed judgment and exact ordered introduction rules

Write Γ;Δ ⊢ W : s_k A @ i, for k∈{b,t}, s∈{+,-}. Denotational judgment means +_k iff v_i(A)≥k; -_k iff v_i(A)<k. Thus +_b is designation, +_t definite truth, -_b definite falsity, and -_t not definite truth. Define swap(b)=t, swap(t)=b and opp(+)=-, opp(-)=+. W is immutable typed evidence, not an authoritative effect. Γ contains reusable typed data and proof refs, Δ linear/affine occurrence capabilities (never needed to manufacture semantic truth). Result ports/resources below are linear; ordinary judgment witnesses and finite data can be read more than once. W(J) denotes the set of valid finite evidence trees with conclusion J under primitive contracts, not the output of a particular checker.

Notation: Prod(D) is an exact ordered dependent product with one premise per element of D and validated index equality; Sum(D) is a chosen tag in D plus its indexed premise. Binary order left, right. Members sorted by declared I order; opens by Q order; nested products preserve these orders, not arrival order. For a tag the tag precedes its dependent premise. Leaf and side data precede dependent children. Rule IDs below are provisional semantic constructor keys, not wire IDs. Rule row applies separately to each k; minus columns do not use absence of a plus proof.

| Rule family / constructor key | +_k ordered premises / witness | -_k ordered premises / witness | Side/index condition |
|---|---|---|---|
| CONST / C | no premises, C(value,k,+) | no premises, C(value,k,-) | exact numerical comparison; only when true |
| ATOM / A | A(primitive-id, data, support) | A(primitive-id, data, support) | independently validated typed primitive for that sign/threshold/index (incl. derived §3); no arbitrary signature |
| NEG / N | N(child:-_swap(k) A) | N(child:+_swap(k) A) | same i; one premise, not failure-as-negation |
| AND / Min2 | pair(+_k A,+_k B) | tagged left/right(-_k selected) | same i; exactly two or one, respectively |
| OR / Max2 | tagged left/right(+_k selected) | pair(-_k A,-_k B) | same i |
| BOX-M / MinM | Prod(O) of +_k A@(h,j,O) | Sum(O) of -_k A@(h,j,O) | check j and unchanged h,O |
| DIA-M / MaxM | Sum(O) of +_k A@(h,j,O) | Prod(O) of -_k A@(h,j,O) | same exact O and h |
| ALL-O / MinO | Prod(Q) of +_k A@(h,p,J) | Sum(Q) of -_k A@(h,p,J) | check J and unchanged h,p |
| EXISTS-O / MaxO | Sum(Q) of +_k A@(h,p,J) | Prod(Q) of -_k A@(h,p,J) | same exact Q and h,p |
| WEAK+/WPlus | +_t A proves +_b A | not applicable | one same-index premise |
| WEAK-/WMinus | not applicable | -_b A proves -_t A | one same-index premise |
| ASSUME / Ref | validated ref of exact +_k A@i | validated ref of exact -_k A@i | context membership, exact validated conclusion; never unchecked hypotheses for closed evidence |

Table is an exhaustive introduction inventory for the first fragment, including sign-specific rules and explicit threshold weakening. For CONST: f permits -_b,-_t; b permits +_b,-_t; t permits +_b,+_t. For NEG at k=b use opposite sign at t; at k=t opposite sign at b. No converse weakening. Co+ has tag J then all +_k member witnesses at (h,j,J); Co− has product over every J of a tag j∈J and -_k A at that exact (h,j,J). Uniform reuse only with independently established equality/parametric proof; no automatic same proof across contexts. Denotation of an open-sensitive child can differ even if primitive atom data unchanged. Product domains never silently shrink under lack of input.

**Elimination/substitution rules (typed structural operations, no logical explosion or general MP).** Product projections require valid key and preserve its dependent type. Tagged sum elimination checks the actual tag and its indexed payload; a general case combinator must have a branch for every tag with the same well-typed result family, with each branch type checked under fresh tag/payload binders. It cannot assert an arbitrary sign of a sibling. NEG wrapper may be unwrapped at exact opposite sign/threshold. Co expansion/unexpansion is definitional equality only. ASSUME/cut substitutes a valid inhabitant for an explicit hypothesis of identical full judgment/type: Γ,x:T;Δ1 ⊢ w:U and Γ;Δ2 ⊢ u:T give Γ;Δ1⊎Δ2 ⊢ w[u/x]:U[u/x], with disjoint split, respecting multiplicity (if x reusable, u has no linear capability; if linear, at most one use for affine or exactly one for linear). Data substitution σ[x↦u] is typed, capture-avoiding by alpha-renaming fresh binders; dependencies of U, premise keys, tags and indices are substituted together; no change of frame, snapshot, valuation or scope by syntactic coincidence. Fresh result ports and dependent variables are distinct; substitution must not import a capability under a binder or escape private scope. Cuts only across identical declared type after definitional well-typed substitution, not a proof-search rule. For closed authority all primitive assumptions independently validated; impossible contextual combinations never grant a closed proof.

No arithmetic/guard truth from an evaluator's generic “success”, no unproved globally trusted Final, no missing-message atom negative. Finite model equality/membership is allowed only with a total specified predicate and independent certificate constructor/verifier. Exact negative closed-set nonmembership requires exact authenticated enumeration/binding, not an absent key in a local cache.

### 2. Coherent denotation and operational ledger (A09)

Use distinct namespaces (symbolic here; canonical encodings, collision assumptions, domain separation later):
    
    CtxKey = (h,p,O) with exact data/parameter identities
    StmtKey = (CtxKey, normalized formula, sign, threshold, scope)
    ClaimCore = (CtxKey, normalized formula, scope)  # all four signed keys
    EvidenceId = id(canonical immutable evidence record, ordered child ids,
                    typed leaf bytes, constructor/version, exact conclusions)
    OccurrenceId = (domain, issuer, logical event identity) # not a proof hash

All stable semantic model keys exclude arrival state, validation status, candidate/ledger bits; they bind denotation's data/valuation. Different model or closure or open is a different key even when content is extensionally identical. A single record may implement multiple explicitly justified views but each checked conclusion bound to exact key; sharing needs validated conversion. An utterance ID/digest, evidence ID, statement ID, block ID and logical event/port/effect IDs are not interchangeable. Alternative well-typed proofs of the same statement retain their distinct EvidenceIds. For each ClaimCore, maintain four finite independent sets C_s,k (candidates) and V_s,k⊆C_s,k (independently validated support refs); validation records provenance/primitive contracts. Pending, malformed, unsupported, budget-refused and otherwise rejected are distinct statuses on attempts, not truth states. V requires actual inhabitation of signed rule type with independently justified leaves. Received authentic utterances may establish utterance facts, not their stated semantic fact.

| Truth v | +b | +t | −b | −t | designated? |
|---|---|---|---|---|---|
| f | no | no | yes | yes | no |
| b | yes | no | no | yes | yes |
| t | yes | yes | no | no | yes |

Define S(core) by presence of validated refs at the four keys (count explicit weakening derivable in semantic closure, not as fabricated evidence; a stored weakening must cite its derivation). Operational per-threshold states: neither, + only, − only, both. The definite pair (+t,−b) alone does not distinguish broken from absent. A coherent partial ledger is one whose supports are a subset of one of the three full rows, equivalently no pair {+b,−b}, {+t,−t}, {+t,−b}; implied weak signs may be materialized by the two weakening rules. Coherence alone is consistency, **not** soundness against the actual independent model. Possible values are all full rows extending S; a coherent full ledger has exactly one supported sign per threshold, with the threshold laws, and fixes its row. Partial ledgers can already fix a value (e.g. +t) while still lack explicit weak evidence. Actual validity is every ref a true support in the specified independent model. No evidence from absence; semantic b comes from the model and certified +b and −t, not undecided evaluation.

Policy scoped to the exact ClaimCore and dependent proof attempt:
- Unvalidated contradictory candidates: retain as provenance/conflicting claims if budget allows; independently validate exact needed supports, reject invalid candidates. Do not refuse a valid proof merely because adversary sends an opposing unvalidated candidate.
- Validated incoherence at identical core (including cross-threshold): this contradicts sound primitive/model assumptions. Mark core inconsistent, quarantine its involved proof/required dependent authorization path, diagnose primitive/index/model breach; no action relying on it until adjudicated. Not “both true”, not a global asynchronous absence check. A separately checked unrelated core or alternative proof not depending on affected core is not semantically refuted. If domain/build trust root is compromised, the separate admission policy may suspend broader authority.
- Known immutable valid evidence remains valid under later arrivals about *other* contexts; two authentic fork blocks in one history are data, not ledger conflict per se. Do not overwrite by author; retain alternative proofs. Only checked exact support and declared protocol gates needed for authority, not global absence of contradicting utterances.
- Parse, unsupported syntax/type, invalid or misbound proof, unavailable data, exhausted budget, conflict, semantic negative and successful verification are distinguishable result categories; no failure is cast to −_k. A certified −_b truth is distinct from refusal to certify +_t. Partial evidence may block progress, not license false or an effect.

### 3. Immutable causal algebra and dependent witness bridge (A10; A01–A04 support)

#### 3.1 Data and indices

Domain d fixes shard/genesis/epoch, author/key registry, profile, theory, frame, election, hash/encoding contracts. Authenticated block a binds canonical identifier, domain, author, parent IDs and full payload reference/binding. Depth is derived from verified parent graph (roots zero): d(a)=1+max d(parent) for nonroot. Root validation includes payload/domain/author, no parents; authentic Byzantine root forks can be structurally valid. For nonroot require q distinct direct parent authors at d(a)−1 and source validity/repelling checks as Dev 3 will specify. Fully verified C(a)={a}∪⋃_{p∈parents(a)} C(p); deterministic identity commits complete closed set and all graph/data bindings, not local inbox or optional ancestry supplied as a hint. Verification recursively checks parent authentication, no cycles, depth/previous-depth quorum, consistency and source validity; incomplete graph = pending, invalid complete graph = rejection. Separate Auth, ValidBlock, SelfConsistentClosure, PayloadV and ghost CorrectAuthor; checking a signature is not protocol validity. Author equivocations representable independently; payload V is E0 source binding/validation, not deploy/application execution validity.

D is an immutable finite closed verified sub-DAG for one domain (possibly empty). A snapshot/model descriptor binds D, target b, stage, observer, valuation and registered parameters. To state a judgment about b require authenticated valid b and its graph in the model's verified parameter dictionary; for Rat/SR need not assume b∈D, but evidence denominated to this exact known target. Do not admit an unverified block as a target for closed evidence. All data values are typed with d; a ClosureId for C(a) commits exact identity for a; SnapshotId for D commits D, not stage/receipt order. Canonical content IDs do not equate a block occurrence, deploy occurrence, COMM event or effect. A ghost G is one admissible domain history (possibly infinite); at each finite prefix use verified generated blocks and finite local D⊆G, not an oracle or assumption of eventual arrival. Fixed F⊆I with |F|≤f selected for execution, H=I minus F; quantify all such F. No adaptive/mobile extension adopted, no runtime lookup of H. Correct author chain and closure preservation are **conclusions** of CM-S01 from transitions/persistence etc., not assumptions of that theorem. Subsequent relative combinatorial lemmas may assume that invariant.

Index families:

    View(d,D)             exact closed graph and commitment
    Block(d,a)            verified authenticated block, complete C(a)
    In(a,D)               exact membership with View(d,D), Block(d,a)
    Incl(D,E)             checked D⊆E with identical block/parent/payload bytes
    Cl(a,D)               proof a∈D, exact C(a)⊆D and ClosureId(a)
    Cut(D,l)              induced closed subset of blocks of derived depth ≤l
    At(D,b)               subject-indexed immutable snapshot model
    Child(c,D,b)          c∈D, derived C(c) and Incl(C(c),D), same target/domain

In/Incl checked by enumerated authenticated data (or later proven equivalent proof of exact containment), not cardinality or cross-domain union. Reflexivity, transitivity by composition, and projections Cl(a,D) when In(a,D) from closure are admissible checked data rules. Cut closed by strict depth. For two D,E from same compatible history may reason about D∪E in mathematical lemmas with verified compatibility, but a realizer cannot create pooled proof of an inner context: an explicit separately verified View would be needed even for newly defined outer context. No generic sign/Co transport via Incl; negative Rat in smaller view may become positive in larger, and nested formulas can be open-sensitive. No changing target, observer, model, stage or valuation from inclusion. Literal parameter substitution is allowed only under typed binders and dependency preservation.

#### 3.2 Exact source predicates and constructors (proposal to Dev 2/3)

For strict ancestry use reflexive C for observation, strict ancestor = distinct in C. Fork(b,b') iff distinct authenticated blocks of same author in domain and neither observes the other. Ap(a,b) iff b∈C(a) and no b'∈C(a) forks with b. Absence here is from exact complete C(a). Ap is a relation to target, not transitive. Let ApAt(a,b,C(a)) be a ground Boolean-valued registered atom (t if Ap, f otherwise) over checked parameters, independent of p and O by explicit definition. Positive certificate AP+ = authenticated Block a,b, exact closure, In(b,C(a)), exact product over same-author blocks in C(a) with not-Fork verified comparability (or same identity). Negative AP− = verified closed nonmembership b∉C(a) OR tag b'∈C(a) with Fork evidence (known authenticated ancestry of b,b'). No AP− from missing ancestors. Boolean leaf can inhabit either applicable threshold by explicit checked Boolean value constructor; no +b→+t rule in general.

For fixed known b, define pointwise Boolean atom ApprBy(D,b) at p:
    
    v(ApprBy(D,b),p)=t iff ∃a∈D. Author(a)=p ∧ Ap(a,b), else f.

APBY+ carries tag a, In(a,D), author equality p, and AP+ with a's exact C(a). APBY− requires exact finite enumeration of every a∈D authored by p, plus AP− for each; empty product allowed when independently proved exact filtered domain empty. This is typed finite data product, NOT empty spatial quantification. Filter domain is determined by verified D/author, not received supports. Rat(D,b) := ∃J∈Q ∀j∈J ApprBy(D,b) at j; equivalently Co ApprBy(D,b) at any incoming p,O. Atom args include D, target and closure refs as needed. Its positive pack is

    RatPack(D,b) = Σ(J∈Q). Π(j∈J).
                   Σ(a:Block(d)). In(a,D) × Author(a)=j × AP+(a,b,C(a)).

All dependent checks precede use and all slots ordered by J. A negative RatPack is product over every J∈Q of one tagged j∈J and APBY− at j, b,D. No failure to collect a quorum licenses this negative. Proof checker verifies selected exact open and all keys; no additional author slots counted, and alternate blocks by an author occupy alternative proofs for the same slot.

RatAt(c,b,C(c)) is a ground Boolean-valued atom at any p,O, defined mathematically (independent of checker) as Rat(C(c),b) in the fixed pointwise valuation of that explicit closure parameter. **Not an oracle.** A constructive RATAT+ constructor must supply Child(c,D,b) for the outer context and RatPack(C(c),b) elaborated via Co ApprBy(C(c),b), exact inner model descriptor with identical domain/profile/theory/frame, subject b, source stage/observer/valuation family and explicit snapshot argument C(c). A RATAT− requires the complete corresponding negative RatPack in that exact inner context. The family V(n_s,p,P,args) evaluates all admitted explicit snapshot parameters; a new inner typed descriptor At(C(c),b) is derived by the Child rule using the same valuation family fixed on those parameters. Inner proof carries its own starting p,O (use c's author and I as proposed canonical choice for internal Co evaluation). It is not the conclusion at the outer p,O; the wrapping atom is point/open independent by its explicit source definition. The inner opening of modalities leaves the inner descriptor fixed. The outer descriptor remains unchanged. This is *dependent construction*, not a general reindex rule. No substitution C(c)↦C(c') in a proof without exact checked identity. If Dev 2 requires snapshot-indexed valuations as separate objects rather than a single parameterized family, those must be explicitly tied to this inner descriptor and preservation proved; not a silent reinterpretation of modality.

Define RatBy(D,b) at p Boolean t iff ∃c∈D by p with RatAt(c,b,C(c)), otherwise f. RATBY+ supplies actual c, author equality p, Child and RATAT+; RATBY− exact complete same-author filtered domain with RATAT− for all c. Then SR(D,b) iff Co RatBy(D,b) is t, with
    
    SRPack(D,b) = Σ(K∈Q). Π(i∈K).
                  Σ(c:Block(d)). In(c,D) × Author(c)=i ×
                  Cl(c,D) × RatPack(C(c),b).

Each outer ratifier has its own inner open and members (distinct authors **inside each** inner pack, independent of outer K and other inner products). Sharing of immutable evidence allowed only when exact indexed premises agree; cannot treat all inners as one union. SR− = product of tags/counterexamples across exact Q via RATBY−. Co alone never changes immutable closure, so SR cannot be implemented by bare Co Co ApprBy(D,b). Positive SR implies positive Rat(D,b) by choosing one nonempty outer slot and applying the checked Rat inclusion transport below, not by dropping an arbitrary modality.

Final(D,b) is typed source predicate with elected leader at r=d(b) (election fixed by profile, w=3), b∈D and ValidBlock, and SRPack(Cut(D,r+2),b). Cut exact, not receipt time. Final+ carries those premises and the inner/outer witnesses; no unqualified truth test/opaque Final. Final may later be registered as ground Boolean atom with independent complete positive/negative constructive contract: negative by checked failure of elect/valid membership on complete known input, or complete SR− at checked cut. **For present realized inventory Final is a source dependent proof type, not a general GZ atom.** If an invalid or unknown b cannot be typed, refuse; do not turn ill-typed input into semantic false. This distinction avoids making checker inability to prove finality an oracle. Rat/SR negative are about exact closed view, not impossibility in future/other view.

**Positive transport.** Incl(D,E), same domain, parameter/subject and frame, plus RatPack(D,b) yields RatPack(E,b) by mapping each explicit a membership along inclusion and retaining AP(a,b,C(a)) with exactly its old closure; construct fresh wrapper and keys for E. Same for APBY+ and SRPack by moving outer memberships, retaining each c's exact C(c) with proof of inclusion in E; construct fresh wrappers. For Final+, same cutoff and election, Cut inclusion transports SR witnesses. Base AP facts never recomputed with C(other observer). Negative Rat/SR does not transport upwards; no generic reindexing of arbitrary formulas, signs or opens. The transport is explicit proof construction justified by monotone positive dependent predicates; no logical implication connective added.

#### 3.3 Source-relative combinatorial statements (owner Dev 3, support Dev 1)

These are proposed lemmas, with proof ideas, not closed obligations. For any fixed admissible F, any J,K∈Q, |J∩K|≥2q−n>f so a common h∈H; |H|≥q (availability arithmetic only). Under CM-S01's conclusion (valid closures, never-corrupted authors form chains), Rat packs for two incomparable same-author fork targets x,y across closed D1,D2 of same G share an honest approving author. Their approval blocks comparable; later would see and be unable to approve both fork targets. Thus no both Rat; same-depth elected-block ratifiability uniqueness (not existence/uniqueness of authored forks).

For b final at depth r and any valid elected cordial z at d≥r+3, intersect b's selected outer K (each c_h at depth≤r+2) with z's q previous-depth direct author parents. For honest intersection h, c_h and its parent a_h comparable: d(c_h)≤d(a_h)=d−1, equal-depth entails identity, else ancestor. Checked C(c_h)⊆C(a_h)⊆C(z) transports that inner Rat witness to Rat(C(z),b). Includes exactly next wave with equality, no wall-clock condition. This is Rat, not SR or Ap(z,b). If cutoff or exact direct-previous-depth premise removed, ancestry proof fails; actual mutant counterexample/positive fixture assigned Dev 3. Not assumed as source transition.

Anchor E(z) is max-depth strictly earlier elected e∈C(z) with Rat(C(z),e), or null; uniqueness conditional on prior lemmas, finite depth, same election. T(null)=[]; T(z)=T(E(z)) concatenated with canonical xsort of {x∈C(z) minus C(E(z)):Ap(z,x)}, where strict ancestry restricted to eligible set determines precedence **even through excluded middle vertices**; choose least canonical ID among currently minimal eligible. C(null)=∅. E0 sort is explicit profile choice, not paper literal byte tie break; depth+ID is not in general equivalent. b final implies E recursion of later eligible z reaches b by induction on depth (b is candidate; E(z) equal b or depth greater and lower than z; no requirement intermediate final). Hence T(b) prefix T(z). Rat/SR transport yields stable old Final with cutoff, and greatest final anchor gives τ(D), pure recomputed source sequence, empty if none. Compatible D⊆E gives τ(D) prefix τ(E); compare nonnested finite views by their union in same G for proof only. Nested anchor closures ensure disjoint segments; AP excludes conflicts and strict ancestry of included elements, including cross-segment causal precedence. Every emitted block needs exact anchor/segment witness, Ap, payload V; only latest final anchor needs final cert, not every emitted block. Need separate actual transition invariant for issued prefix and partial segment cursor/watermark; already-output anchor shortcut justified only with whole-segment watermark. No claim all ancestors delivered, no deploy or external validity from source order, no liveness from these safety lemmas. Dev 3 owns exact bootstrap, election, tips/repelling, creation/advance/skips, depth and timer policy and proof; this revision proposes working choices not accepted source fidelity.

### 4. Proof, checker and term realization contracts (A11/A12)

**T01.S03 SEM-SOUND.** For every model in §1 with correct domain enumeration, every well-typed derivation in admitted inventory under independently semantically valid Γ/primitive contracts, each conclusion signed judgment holds in v. Proof strategy induction on ordered derivation, min/max equivalences (including all finite nonempty domains), negation antitone, typed substitution, threshold monotonicity, and primitive/bridge soundness proved separately by data/closure induction and finite dependent enumerations. Atom soundness hypothesis is not checker acceptance. S03 covers proof schema meaning; later primitive proof obligations can't be discharged by naming them axioms silently.

**T01.S04a SEM-FINITE-COMPLETE.** For every closed admitted finite A, exact finite coherent model/context and true signed formula, if there is a total effective terminating constructor of a valid signed evidence inhabitant for every true admitted atomic instance (including checked negative closed-domain predicates, exact data domains and parameterized bridge) and decidable finite enumerations/typing/definitional equality, there is a finite valid derivation of the judgment. Induct on syntax: min true uses every premise; min false chooses actual false member; max dual; neg swaps, constants direct. For constructive proof use exact finite denotation/leaf constructor to select tags and materialize domains. For derived source atoms finite graph and complete parent/payload data with explicitly constructive contracts (bounded snapshots only when finite) supply leaf constructor, not merely a yes/no oracle. Conditional on those assumptions, not general GZ or proof search on infinite GSLT. This theorem has no arbitrary fixed cap; finite model does not imply practical witness size.

**T01.S04b CHECK-CORRECT/FITTING-COMPLETE.** Fix independently specified supported canonical serialization/strict parser, a resource policy B with checked arithmetic and resource accounting, and an independently defined W_B(J) of encodable valid finite witnesses whose input, proof/leaf bytes, nodes/edges/entries, fanout, depth/stack, allocation and verification cost meet B. A conforming checker for all inputs returns Accept(J,e) only if e parses canonically, has exact J, all checks and resource constraints hold, and e∈W(J). For every e∈W_B(J) the checker terminates and accepts the exact encoding (under stated I/O availability/termination primitive contracts). For every true signed J with some e∈W_B(J), acceptance is achievable by supplying such e; search/generation completeness requires separate finite exhaustive search and fitting total search budget. Invalid, unavailable, unsupported, bad syntax, conflict or cap exhaustion is refusal, not truth value. W_B is independent of checker implementation/acceptance and includes parser/decoder, serialized leaf evidence and DAG sharing (cycles forbidden), lookup/compare, all verification work, recursion, integer overflow and total allocation; prove conservative bounds or independent fitting metric for later actual B. No T01 promise that 7/2/5 or formula-size cap alone bounds cert; no numeric policy now. No changes to DDL caps/fees. T03 decides independently testable encoding and accounting after authorization.

**T01.S11a REAL-SOUND-ONCE.** For every admitted typed derivation D with supplied independently valid leaves, well-indexed inputs/environment Γ, disjoint linear resource/capability context Δ, elaborated R[D](r) on fresh private one-shot result port r, in every admissible reduction/interleaving every emission on r is an inhabitant of exact conclusion and at most one emission occurs; no linear token duplication, scope escape, unauthorized host effects. Requires reduction rules, successful/failed guard meaning and result-channel confinement, primitive contracts, typed resource split and fresh binders; ghost H never runtime input. Reusable proof DAG shares data only.
    
**T01.S11b REAL-CONDITIONAL-PRODUCE.** Under additionally available valid leaves, fitting finite resources, fair enabled reductions/joins, exact finite deterministic collector domain and termination, R[D](r) emits once. A refusal/pending/timeout may block, not yield opposite sign or effect. Timeliness not established by fairness alone for source timers.

**T01.S11c EXTRACT/REFINE (central programme burden).** Given constructive proof-indexed source transition schemas with complete choices (including timer, creation, scheduling, guards, order, failure/recovery), typed input and primitive contracts, justified ghost erasure, exact rule elaboration and lowering, and the independent proof of S12 all-step refinement, the typed process/IR for these schemas implements the specified source safety and witness correctness; progress only under separately demonstrated matched response/fairness/divergence and source liveness. The proof of global prefix safety alone does not construct an algorithm or all the rule implementations; explicit executable design inputs are part of certified construction. No host consensus/order/Final primitive bypass. This dependency structure is an extraction target, not a circular definition of soundness or an implementation.

### 5. Observer and refinement contracts (A13/A14; A07/A15 support)

#### 5.1 Exact observation families (versioned abstract interfaces)

Observers are typed projections, not arbitrary erasure. Labels intentionally abstract, symbolic keys and data types subject to integration; actual host mapping pending. Each observation includes domain/profile and relevant occurrence, exact argument/closure key; failures/refusals retain class and relevant source statement key. State predicates below denote exact model facts or operational statuses as separately typed, never conflate ledger availability with truth.

| Observer | State observation and labels | Boundary / preserved history |
|---|---|---|
| O_ev | indexed truth/model, validated support identities/status, immutable inputs/closures, current exact proof/author slot/domain, result capability state, refusal classes. Labels candidate receive, validate/reject/pending/limit/conflict, collect slot/tag, emit indexed witness/consume result or typed request. | Preserve typed witness keys, designated vs definite, occurrence identities, linear resource/permission and provenance. Cache bookkeeping can stutter only when these observations and relation remain. This is witness world, not consensus source LTS. |
| Osrc | verified D_p, roots/author chain, source round/election, Ap/Rat/SR/Final in exact contexts, ordered prefix, suffix intent and source cursor, lifecycle/durable abstract state and permissions. Labels ingress/validation, author/block creation and sign/send intent, selected source ordered occurrence/suffix, source ack/retry, timer, fault/environment/crash/recover, pending/refusal. | Preserve exact source occurrence IDs/order, target and causal bindings, lifecycle, source permission/withholding history. Private retries/schedules may be hidden only by declared label map and full-step relation; timers affecting eligibility cannot be erased from relation. Includes *enabled* branches not just events logged. Osrc combines source evidence facts with protocol behavior, not quotient of O_ev by merely dropping proofs. |
| O_safe | projection of Osrc plus relevant O_ev facts and proof/permission obligations: valid closure and no forged accepted ID, authored chain, exact issued prefix and cursor, authorized source output, permission state, quarantine; at an extended host boundary durable authorized commit/watermark and at-most-once. Labels only projected source/permission/lifecycle transitions with any others permitted stutters under relation. | Predicate Safe and Bad defined below; history must preserve ordered source output and per-occurrence intent/permissions; distinguish source outcome vs host effect. O_safe is a safety projection, not arbitrary formula equivalence. |
| O_host | **PENDING** approved concrete extension/map by Dev 4: ingress/domain/profile, actual block→deploy occurrence/payload binding, execution validity/replay context, exact prior/current state digest, execution outcome, transactional effect intent+commit+watermark/ack, charge/guard refusal/COMM record and replay history, host authority and protocol config. | No assertion of host equivalence, no source order⇒same execution state/phlo. Gate, actual linearization, event mapping and storage rules need T02/P0-B approval and later proof. Modules only offline typed requests. |

O_ev and Osrc may expose different alphabets/models; no general morphism asserted. Select O_safe as safety projection on approved source LTS, and where needed separately prove compatibility of evidence and source interfaces. O_host adds dimensions; cannot infer its equivalence from matching O_safe. Source/host labels include event-specific occurrence IDs (equal payloads may recur). For actual host require exact recorded charge, refusal and COMM identity/order wherever observable; do not hide changed charge/refusal/replay semantics as administrative stutter.

#### 5.2 All-step safety and forward refinement

Define abstract transition system S=(States, Init, Step) for *all* admitted source and environment rules, including hidden steps, pending/invalid input, internal scheduling, capped/refused attempts, network arrival/loss/duplicates as source contract permits, timers, faults, crash/recovery, replay. Safe_S is conjunction: valid verified context, correct author chain under fixed ghost F; monotonically authorized source-issued sequence prefix of τ(D) in active states, pairwise prefix comparison across H/times, exact payload bindings/causal/nonduplication/no-fork; no unauthorized occurrence/permission consumption; separate optional extended durable effect conditions (only if specification includes them). Bad_S=¬Safe_S in admitted invariant vocabulary. In a halted/quarantined state with unavailable current durable view, the historical issued prefix and its last justified closed view remain in the mathematical execution history (not a reconstructed runtime oracle); it must retain correspondence to that historical view, deny further authoring/output/effects, and cannot assert a new τ(D) from lost data. Restoring active correspondence requires verified durable contents or an approved sufficient recovery refinement. A concrete state x has corresponding independently specified Safe_C/Bad_C in its own boundary vocabulary (for IR e.g. incorrect witness, authorization/linear capability release, invalid order intent, corrupted closure or cursor; for later host also incorrect committed effect). No omission of bad hidden corruption just because next visible step not yet taken.

**T01.S10 BRANCH-SAFE:** There exists Inv such that all Init states satisfy Inv; for every admissible Step(s,label,s') with Inv(s), Inv(s'); and Inv(s)⇒Safe_S(s). Then every reachable finite prefix/state (all branches, including crash points) Safe_S. Prove instance over independently specified transition schemas. For a genuinely complete finite graph can certify a closed inductive set of states containing Init, with independent successor recognition; not a list of traces, not an acyclic proof DAG, not proof for unbounded graph without proved abstraction. Equivalent external Boolean greatest-fixed-point safe-region reasoning may be used only on such declared LTS.

**T01.S12 FORWARD-SAFE:** For every concrete initial x there exists s∈Init with R(x,s), consistent initial projected state/history/permissions. For **every** R(x,s) and admitted concrete step x—l→x' (including silent/faulty/pending/limit/timer/crash/replay), there exists a finite abstract path s→*s' whose projected label/occurrence history exactly matches projection of the concrete transition at declared transaction granularity, and R(x',s'). Intermediate abstract observations/effects cannot exceed concrete authority or skip externally meaningful boundaries; if a concrete transition bundles abstract steps, justify observable chronology/atomicity. Zero-step stutter allowed only if projected state, history and permissions preserved, no unauthorized effect, and R(x',s) still holds. Require for every related pair Bad_C(x)⇒Bad_S(s), and preservation of history/permission bindings, including intermediate concrete crash points. From S10 and these premises, by induction on every concrete finite trajectory, no reachable Bad_C and projected histories refine admissible source histories. No claim of reverse matching or general modal equivalence, no liveness by stuttering indefinitely. Any separately claimed liveness requires matching fairness/divergence, response obligations and bounded/terminating internal delay where needed.

The independently specified successor control in §7 has an a-step to v and w, certificate only reports v. It must fail independent enumeration; hidden w may be bad. Trace prefix coverage cannot discharge branch safety or step matching. Every applicable reduction (e.g. private join consumes result permission before visible result) must preserve invariant and relation.

#### 5.3 Strict Boolean transport versus spatial transport

**T01.S13a BOOL-STRICT.** Fix concrete and abstract LTS labelled by shared translated Σ (exact one-step labels; no weak path collapsing), a relation R with atomic Boolean observation equality, and for every related x,s and each λ∈Σ: (forth) each x—λ→x' has s—λ→s' with R(x',s'); (back) each s—λ→s' has x—λ→x' with R(x',s'). Then for every finite Boolean Hennessy–Milner formula over constants, atoms, negation, ∧/∨ and label boxes/diamonds, related states satisfy it identically. Structural induction including empty successor sets under usual Boolean universal/existential convention. A functional map with equality of image successor sets plus pointwise equality is a sufficient special case. Not a consequence of S12. Weak/branching/logical transfer with hidden labels needs separately selected relation/vocabulary and divergence/fairness proof. Example same trace prefixes: s—a→u with u—b→z and u—c→z; r—a→v,w with v—b→z and w—c→z. Formula ⟨a⟩(⟨b⟩true∧⟨c⟩true) distinguishes. Not the same transition graph.

**T01.S13b GZ-SPATIAL.** Let R_i relate fully typed model contexts i and i' (stages, data/domain/target/closure, observer, valuation, typed substitutions, current point/open). Require atomic v equality for *every* registered translated atom with related typed substitution, constants preserved, and all four directional range conditions (organized as two pairs):
1. For every j∈O, some j'∈O' with R_i((h,j,O),(h',j',O')); and conversely each j' has such j.
2. For every J∈Q, some J'∈Q' with R_i((h,p,J),(h',p',J')); and conversely each J' has such J.
Here (1) and (2) each contain both directions; ranges retained exactly as in the semantics (no implicit p∈O), relation closed under all these reindexings and typed substitutions with matched parameters, compatible formulas and primitive values. Hence for every admitted A and its atom/data translation A', v_i(A)=v_i'(A'), and each of four threshold judgments has same semantic truth. Induction: extrema agree since range value sets equal under both-way correspondence; pointwise atomic equality and negation/min/max. No bijection required if range correspondence holds, no implicit evidence-byte transport or collector reindex. For certificate transport an additional constructive index/witness translation must preserve all dependent keys, exact enumeration and leaf contracts. A proof about LTS successor sets alone gives none of these spatial range premises.

Astra's counterexample: identical LTS (even one state, no edges), I={1,2,3}, A true only at 1. Frame T1={∅,{1},I}, T2={∅,I}. Same point data, Co A=t in T1 and f in T2. Both semitopologies; no GZ equivalence from ordinary state-label bisimulation. Separate wrong-open example T={∅,{1,2},{2,3},I}: at same p and valuation diamond_member A=t at {1,2}, f at {2,3}; p=1 at {2,3} is a legal evaluation context. No arbitrary nested reindex via atom pointwise uniformity.

**T01.S13c GENERAL-OSLF (OPEN, not claimed).** Future theorem to specify actual GSLT sorts/contexts/equations, label and weight action, finitary derivation/RPO requirements, adequate observer language and exact pullback conditions for chosen morphism or relational translation. Pinned OSLF semantics strict push-forward/successor transport is support for a restrictive special case; not a theorem for this arbitrary DDL, weak projection, graded logic, or reachability/decidable matching of finite presentation. Need actual action on terms/substitutions, labels and weights and correctness of semantics, with independent adequacy and matching. No broad proof statement beyond conditional target until exact GSLT data frozen.

#### 5.4 Lifecycle and recovery (A07; split CM-P04)

Safety for each admitted crash point: before any external signature escape and before competing intent can be signed, durably bind domain, logical intent/occurrence, exact block and compatible author chain. Restart restores same compatible domain, intent/receipt and chain or quarantines. Durable ordered-prefix intent, commit and state/effect watermark in atomic/proven recoverable transaction. Check before/after intent, signing, send, apply, watermark, ack, replay same intent and mismatched/lost storage. No rollback of an already issued authorized source prefix, no duplicate authorized state commit on retry, no signature forks by a never-corrupted author. Quarantine on unknown durable facts; no unsafe effects. Nontransactional external I/O does NOT become exactly once by watermark. No silent ancestry compaction beyond lab limits. Any compaction needs sufficient retained evidence/refinement theorem. Crash safety T01.S14a is independent of GST, fairness and successful recovery; actual transaction/storage linearization is Dev 4 later.

Conditional liveness T01.S14b separately assumes eventual restarts or continuously responsive quorum, available verified durable data or proved sufficient retained abstraction, successful transactions, fair retries/processing, fitted resources and the **actual source** ES hypotheses; requires matched source progress and no starvation/infinite blocking stutters. Failure of these may stop progress, never relax safety. Dev 3/T11 must supply operational ES phase-window and dissemination proof (A05–A06): cannot assume recurring final leaders as primitive or infer from fair election+Δ; proof of all-correct mutual observation and full finite witness dissemination, eventual correct-block delivery and agreement termination for any already delivered block (including Byzantine-authored). Actual source/output gates and host liveness separate.

#### 5.5 Offline admission and source/effect separation (A15)

No module sign/send/store/commit/replay authority. Dev 2 abstract Persist and EmitEffect are checked typed host requests; ReadContext supplies bounded immutable verified input, not ambient inbox, mutable node state, or supplied consensus oracle. Host handles authenticated ingress, capability authorization, actual signing/network, replay/stored state and durable commit; certified module must establish protocol-specific validity, decisions/order/witness semantics rather than delegating them to a generic host oracle. A source ordered block occurrence or finality proof does not imply authorized deploy/application, valid execution, charged cost, COMM or effect; actual host must validate separately. No direct RSpace or Casper cut. Certificate SHA-256 domain proposed separate from node BLAKE3 theory/term IDs and execution record digest (Dev 4 identifies Blake2b256 in record scope); all precise byte formats later, not interchangeable.

T01.S15 static/dynamic admission target: given approved independent versioned mandatory theorem/primitive/trust set (not selected by artifact producer), authoritative execution implies verified proofs of exact required statements, accepted proof assumptions with no unapproved axioms/admits, exact profile/config/genesis/epoch/feature and toolchain/lock, build provenance including compiler/lowering correctness or explicit accepted boundary, executable bytes and authenticated nonstale admission verdict. Reproducible build ≠ compiler correctness. Additionally each event requires independently checked dynamic witnesses and authorized effect capability binding, and actual host refinement/replay/durability. Missing proof, failed check, stale/mismatched/ambiguous artifact, out-of-budget, or unavailable required data denies authority. Formal theorem closure, bounded checks, trust assumptions/external contracts separately enumerated. No shadow/live authority or altered CA refusal, charges/replay/protocol constants; retain feature-off compatibility and fresh-genesis constraints. Runtime gate stays open. Dev 4 P0-B/source-client mapping separate from this offline revision.

### 6. Integration crosswalk and issue dispositions

#### 6.1 Proposed Dev 2 constructor keys / Dev 3 predicate links

Keys are proposed exactly as spelled here, not serialized IDs or implementation coverage claims. Every proof-producing row uses fresh private result r, one result capability, ordered typed immutable inputs; Γ reusable, Δ explicitly split, no duplicate capability by DAG reference. Product realizer = private distinct child ports + join per entire declared domain (or equivalent certified collector); sum realizer = tagged actual witness + checked branch. No promise first-drop node already implements these operations. Use rule ID, threshold/sign, exact normalized conclusion, ordered premise keys, binder substitution, domain enumeration/proof, primitive references, and exact evidence IDs in a future schema only after separate approval.

| Dev 1 rule / bridge | Dev 2 v0.1 §2.3–2.4 proposed key and typed operation | Dev 3 v0.1 source predicate/registry link |
|---|---|---|
| CONST | C(value,k,s), exact finite table; runtime pure evidence | generic CM-R01; no source shortcut |
| ATOM/ASSUME | A(id,data,proof), Ref(key,evidenceId); verify authorization/provenance, exact premise | ValidBlock/Auth/closure/primitive data; CM-S01/R01 |
| NEG | N(opposite sign,swapped threshold); single indexed input | generic CM-R01; no timeout conversion |
| AND+ / AND− | Min2+ Pair, Min2− Tag; exact left,right or actual child; project/tag-case | combine source premises, CM-R01 |
| OR+ / OR− | Max2+ Tag, Max2− Pair; actual tag or both negative inputs | finite source alternative/refutation only; CM-R01 |
| BOX-M+ / BOX-M− | MinM+ Prod(O), MinM− Sum(O) | Rat/SR selected author product, or negative member counterexample |
| DIA-M+ / DIA-M− | MaxM+ Sum(O), MaxM− Prod(O) | explicit member selector, negative all-members; CM-R01 |
| ALL-O+ / ALL-O− | MinO+ Prod(Q), MinO− Sum(Q) | exact all opens, Contra positive; CM-R01 |
| EXISTS-O+ / EXISTS-O− | MaxO+ Sum(Q), MaxO− Prod(Q) | Co positive Rat/SR selected open; all opens negative |
| Co/Contra | Expand only to exact nested keys above; no implicit local membership/basis | Rat(D,b), SR(D,b) using different explicit pointwise atoms |
| WEAK+/WEAK− | WPlus(+t), WMinus(−b), same key except threshold | generic signed evidence and CM-R01; no graded authority |
| Elim/cut/subst | Project(key), Cases(tag,binder,checked branches), UnwrapN, Cut(typed substitution/fresh ports/disjoint split) | all proof-indexed CM-R01/R02; no MP |
| View/Block/In/Incl/Cl/Cut(D,l) | ViewCheck, BlockCheck, Member, InclCheck, ClCheck, DepthCut; verified typed immutable data, exact domains | CM-S01/S04/S07; source transition validation, no correctness oracle |
| AP± | APPos or APNeg(tag nonmember/fork, evidence); finite exact C(a), comparability product | Ap(a,b), CM-S03/R01 |
| APBY± | ApByPos(tag a,In,author,APPos); ApByNeg(exact by-author product) | ApprBy(D,b) derived from CM Ap; CM-R01 |
| Rat± | RatPos = Co+/ApByPos structured pack; RatNeg = Co−/ApByNeg complete product | Rat(D,b), CM-S03/S04/R01 |
| Child/RATAT± | ChildCheck(c,D,b,Cl/Incl); RatAtPos/Neg(inner descriptor, corresponding Rat pack); dependent wrapper, not generic reindex | explicit Rat(C(c),b), CM-S04/R01 |
| RATBY± | RatByPos(tag c,author,Child,RatAtPos); RatByNeg(complete by-author product) | ratifier pointwise predicate for SR |
| SR± | SRPos/Neg = Co of RatBy with independent exact inner packs per c | SR(D,b), CM-S03/S04/R01 |
| Final+ | FinalPos(election,valid b,In,DepthCut,SRPos); no atom/Final oracle | Final(D,b), CM-S04–S08/R01 |
| positive inclusion transport | LiftRat/LiftSR/LiftFinal with explicit Incl/DepthCut and reconstructed new wrappers; original closures retained | CM-S04/S06, not union pooling |
| election/order/ghost intersection | exact agreed election and xsort input/output proof-indexed schemas later; honest intersection and global safety proof ghost only | CM-S02/S05–S08; no runtime ghost H, no consensus oracle |
| host requests / result | ReadContext(immutable View), PersistRequest, EmitEffectRequest and separate checked HostAck; private linear result/state tokens | CM-R02/H01; approval pending |
| excluded | reject implication/MP, NEXT/PREV, stage shift, arbitrary μ, unbounded object quantifiers, unsupported truth tests, unproved generic transport, unchecked effects | no rule/constructor, no CM theorem from refusal |

Collector state contract: for exact StmtKey (or explicit finite indexed family with each required proper key), exclusive private state token, verify each incoming evidence's validated member/key, domain and proof identity before insertion. Keep alternatives per member and reject duplicates as count increments; retain genuine fork data, separately scope candidate conflicts. For each complete admissible product choose exact ordered evidence refs among *currently available* supports by declared canonical order, record selected proof/decision for replay-critical contexts, consume terminal one-shot capability; otherwise rearm state token. For existential choose actual valid tag. Do not wait for preferred unavailable authors unless justified by source policy. Per-open product requires every listed member, not q in a bigger open. Number of alternative pieces, contexts, proof entries, bytes, queues, nested fanout and work bounded separately later. Deterministic choice of currently available proof is not schedule-independent witness choice, so observational witness equivalence and byte equality are separate. No requirement to wait for global conflict absence. This is a specification, not implemented state machine.

#### 6.2 Statement registry (disjoint provisional names, all OPEN)

The following extends prior T01.Sxx; no equality of theorem identities with CM-* asserted. Rows list dependencies (besides typed domain/crypto/model assumptions), linked REQ-/OBL- codes from pinned requirements.csv (prefixes omitted in cells) and proposed owners/tranche proof target from reconciled plan. Links indicate contribution, not closure. Explicit quantification over all admitted models/views/F and reachable branches as applicable. Suffix a/b/c splits prior combined statements; no new claim on T03 IDs.

| ID | Statement / exact dependency | CM registry link | REQ / OBL; proof owner |
|---|---|---|---|
| S01 | Every declared finite T meets §1.1 axioms and exact Q enumeration; cardinality instance union closed and contains I; no intersection requirement. | frame input | S01,K01 / A01,K01; Dev 1 |
| S02 | For each i and admitted A, threshold truth is exactly §1 table with fixed V and lawful spatial reindex; coherent full valid ledger recovers v, partial does not by default. Uses S01. | CM-R01 semantic input | K02,K04 / K01; Dev 1 |
| S03 | SEM-SOUND §4, independently valid leaves/types and checked finite enumeration; S01–S02 and §3 contracts. | CM-R01 | K01–K04,K06 / K01,K03; Dev 1/2 T04–T07 |
| S04a | SEM-FINITE-COMPLETE §4, constructive true-signed atomic inhabitants, total finite operations; S01–S03. | CM-R01 | K04 / K01; Dev 1/2 T05/T06 |
| S04b | CHECK-CORRECT/FITTING-COMPLETE §4, independent witness and resource specification, supported canonical encoding; S03; completeness conditional on fitting witness. | CM-R01, CM-A01 input | K03–K05,A02 / K01,K03,P01; Dev 2/1 T03–T06 |
| S05 | ∀F,J,K honest intersection and quorum capacity, §3.3; n>3f and q formula only. | CM-S02 | M02 / M01; Dev 1/3 T10 |
| S06 | ∀ valid a,b in same domain, AP defined exactly on C(a); data/child/inclusion rules and positive Rat/SR/Final transport as §3.1–2; assumes CM-S01 invariant for source application, not proves it. | CM-S01 input, CM-S04, CM-R01 | M01,M02,K07 / M01,M02,K03; Dev 1/3/2 T07/T10 |
| S07 | ∀ incomparable same-author forks x,y in same admissible G and finite closed views, not both Rat; same-depth elected ratifiable uniqueness; S05,S06, CM-S01 conclusions. | CM-S03 | M02,M04 / M02; Dev 3 T10 |
| S08a | ∀ b final at r,z valid elected cordial at d≥r+3, Rat(C(z),b); same G, cutoff, previous-depth direct parent condition, S05–S07 and checked inclusion. | CM-S04 | M02,M04 / M02; Dev 3 T10 |
| S08b | E recursion well-founded, uniquely chosen; earlier final b in E of later z and T(b) prefix T(z), using S07,S08a, xsort fixed. | CM-S05 | M04 / M02; Dev 3 T10 |
| S09 | Pure τ prefix over nested/compatible views; issued prefix invariant over every correct source branch/time, source-valid payload, causal order, nonduplication and fork exclusion; S06–S08, source transition/segment/cursor specification and S10 instance. No application-effect conclusion. | CM-S06,S07,S08 | M03,M04,K08 / M02,N02,K02; Dev 3 T09/T10 |
| S10 | BRANCH-SAFE §5.2, all initial and applicable source transitions incl adversarial/fault/hidden/recovery; CM-S01 independently established from actual transitions; Inv⇒Safe. | CM-B01, CM-S01 | K08,M01,M03 / K02,M02; Dev 1/3 T08/T10 |
| S11a | REAL-SOUND-ONCE §4, every admitted reduction, exact leaf/type/resource and primitive contracts; S03. | CM-R01 | K06,K07,L01 / K03,M01,L01; Dev 2 T07/T12 |
| S11b | REAL-CONDITIONAL-PRODUCE §4, available leaves, fair enabled joins, finite fitting resources, termination. | CM-R01 | K06,K07 / K03,M01; Dev 2 T07/T12 |
| S11c | EXTRACT/REFINE §4, proof-indexed *whole* transition design plus typed elaboration/lowering, primitive and ghost erasure contracts, S11a and S12; source liveness independently matched if claimed. | CM-R01/R02 | L01,L02,K06,K09,M03 / L01,K03,K02,M02,P01; Dev 2/3 T12/T13/T15 |
| S12 | FORWARD-SAFE §5.2, init, every concrete step, allowed stutter, exact projected history/permissions, Bad_C⇒Bad_S; S10 and source S09 conclusions; host extension separate. | CM-R02, CM-H01 later | K09,L01,L02,M03 / K02,L01,M02,P01; Dev 1/2/3 T08/T13/T15; Dev 4 T24 |
| S13a | BOOL-STRICT §5.3, atomic Boolean equality + two-way labelled one-step successors, finite Boolean modal formula agreement (not S12 alone). | part CM-R03 | K09 / K02,L01; Dev 1 T08/T15 |
| S13b | GZ-SPATIAL §5.3, related full contexts with two-way member/open ranges and valuation/substitution equality; finite GZ and signed semantic agreement. | separate part CM-R03 | K09,K02 / K02,L01,K01; Dev 1/2 T08/T15 |
| S13c | General GSLT/OSLF transport target §5.3 remains open pending sort/context/weight/morphism and adequacy contract; not implied by S13a/b. | CM-R03 broader | K09 / K02,L01; Dev 1/2 T08/T15 |
| S14a | Safety across all crash points, durable chain/sign intent before escape, atomic/recoverable effect transaction and no duplicate authorized commit; quarantine on mismatch §5.4. | CM-P04 safety, CM-S01, CM-H01 | M05,N02,N03 / M03,N01,N02; Dev 3/4 T11/T24 |
| S14b | Conditional liveness §5.4: all correct mutual observation, recurring good windows derived operationally, all correct-block delivery plus termination for already delivered blocks, recovery conditional on explicit premises. | CM-P01–P04 liveness | M05,N02,N04 / M03,N01; Dev 3/4 T11/T24 |
| S15 | Static/dynamic actual admission §5.5; requires accepted required theorem set, independent verification, real host refinement and event checks; static package alone insufficient. | CM-H01/CM-A01 | S01,S02,P01–P04,N01–N04 / A01,P01,N01,N02; independent admission owners T22/T25, Dev 4 T24 |

Potential dependency cycle resolved by stating S10 source invariant without presupposing S09 issued-prefix conclusion: prove invariant strengthening from precise transitions using pure τ lemmas S08 etc., then derive S09 reachable-output statement. S12 can subsequently use established S09/S10. Likewise S11c depends on independent lowering/refinement proof, not a proof of its own antecedent obtained by asserting extraction. DDL ingestion/logical adequacy, proof format, independent reference, runtime certification, and other requirements remain distinct work. Extensions CM-C/CH/G not admitted exact gate dependencies. REQ/OBL links per specification, not closure by theorem numbering.

#### 6.3 Astra issue-by-issue dispositions

| Issue | Proposed v0.2 disposition / evidence | Remaining owner and blocker |
|---|---|---|
| A01 | Working fixed-F, depth-0 roots, q previous-depth direct authors, exact authenticated C, distinctions Valid/Auth/Correct and invariant noncircular (§3.1). | Dev 3 exact creation, tips, root/correct definition and source fidelity; no acceptance. |
| A02 | Arithmetic + conditional fork and leader uniqueness; capacity≠delivery (§3.3). | Dev 3 mechanization and weaker-q mutant, preceding fixture not rerun. |
| A03 | Explicit actual checked closure inclusion, immediate next wave incl equal-depth identity (§3.3), not wall-clock. | Dev 3 positive and discriminating cutoff/parent mutant; NOT RUN this turn. |
| A04 | Strict ancestry across excluded middle, max predecessor, τ/order vs emitted cursor; illustrative mutation passed. | Dev 3 exact algorithm/anchor self-approval, cursor/crash proof and nonnested fixtures; open. |
| A05 | No inference from fairness/Δ or axiom of good windows. Source timer/skip/phase selection not resolved by semantics. | Dev 3/Manager/Meredith decide precise operational contract, retain full ES obligation. |
| A06 | Require complete mutual observation/full final witness dissemination, correct-block and already-delivered termination separate. | Dev 3 T11; no source progress proved. |
| A07 | Safety/liveness split and durability, quarantine, watermark, actual host mapping pending (§5.4). | Dev 4 concrete transaction/recovery tests; Dev 3 abstract steps. |
| A08 | Proposed full finite signed grammar/semantics/rule inventory including exact products/tags and scopes (§1), no local p∈O or implicit intersection. | Dev 2 agrees exact IDs/typing, Dev 3 includes, Astra re-review. |
| A09 | Independent truth and per-threshold support sets, candidate vs validated, conflicts exact index, full/partial coherence (§2), bounded sign tests. | Dev 2 ledger/collector/encoding, independent primitive contracts; no actual ledger tests. |
| A10 | Exact domain/C(a)/D/Child and constructive parameterized RatAt, explicit negative packs, immutable scoped keys and transport (§3, §6.1). Misbound inner/extra-slot controls. | Joint Dev 2/3 confirmation inner model/valuation family and canonical internal p,O; primitive proof and exact encodings later. |
| A11 | S03/S04a/S04b split, independently fitting witness/verification budget; no general GZ/OSLF completeness or fixed cap assumption (§4). | Dev 2/1 later proof/parser/independent reference; policy and bounds open. |
| A12 | Row-by-row mapping and typed resources, at-most-once and conditional produce/extract separately (§4, §6.1); only typed host requests. | Dev 2 exact typed reduction/elaboration/primitive and whole transition implementation proofs. |
| A13 | O_ev/O_safe/Osrc distinct, all-step relation with Bad reflection, history/permissions and branch closure (§5.1–2); independently derived successor omission control. | Dev 3 source rule coverage, Dev 2 hidden steps; Dev 4 approved actual mapping. |
| A14 | Strict Boolean two-way step case vs separate GZ both-way ranges/valuation and general OSLF gap (§5.3); Astra spatial counterexample independently evaluated. | Dev 1/2 prove actual transport for claimed vocabulary, no general GSLT claim. |
| A15 | Static/dynamic admission contract and source/host split, no runtime authority (§5.5); rechecked pins with exact source scope. | Dev 4 P0-B, independent required policy and proof/build/executable/event bindings; no host gate acceptance. |

All dispositions are drafting responses, not Astra review closure. Reviewer-originated claims require independent acceptance.

#### 6.4 Manager R01 reconciliation / changes from v0.1

| R01 | Revision disposition |
|---|---|
| 01 | Explicit E0 paper v6 research, no client equivalence; separate gate. |
| 02 | State working roots, direct parents, election/canonical strict-ancestry order as candidate; exact creation/timer/tips unresolved Dev 3 decisions. |
| 03 | Fixed pointwise valuation and exact plus/minus two thresholds; candidate/validated ledger/conflicts and full coherence specified. |
| 04 | Exhaustively selected finite rule table, exclusion/structural eliminations and dependent operations; no implication/MP/temporal/general fixpoint. |
| 05 | Exact parameterized RatAt/Child inner index and actual pack (not repeated Co). Explicit positive inclusion and negative finite refutations. |
| 06 | Distinct shared statement/context vs evidence/occurrence keys, alternatives and actual chosen proof; canonical selection not scheduling invariant. |
| 07 | Explicit O_ev/Osrc/O_safe and pending O_host; all-step, init/history/bad reflection, two separate modal transport targets. |
| 08 | Fixed F all admissible sets, ghost H; source invariant not assumed in its proof; source ES progress not narrowed. |
| 09 | Source ordered occurrence distinct from deploy/COMM/effect, typed requests only, durable transactions/recovery split. |
| 10 | Revised disjoint Sxx/CM registry with quantifiers, dependencies and owners; no theorem or obligation closed. |
| 11 | Actual exact pin read this turn, no tests, first-drop limitations stay. |
| 12 | Independent fitting checker theorem vs mathematical completeness; no lab caps elevated to policy, all failure distinct from false. |
| 13 | P0-B separate real-host gate; T03 independent work still requires accepted profile, exact approved root/SHA and fresh dispatch. |

Main changes from v0.1: previous combined S04 now S04a mathematical and S04b checker; S11 split witness correctness, conditional production and extraction; S13 split strict Boolean, indexed spatial and broader unclaimed theorem; S14 split durability safety/liveness. Explicit immutable model vs ledger and exact scoped conflict treatment; independent candidate/validated refs; finite source atom definitions/positive and negative dependent proofs; concrete Child index rule and data substitution; fixed fault domain and exact previous-depth/direct-parent assumption; strict ancestry through excluded vertices; no vague application validity or only visible-step refinement; no claim of host mapping; earlier proposed numeric lab caps not adopted. Actual re-fetch removes v0.1 pin-read blocker only. New private illustrative script independent of provided transcript; no production code.

## ESCALATIONS

1. **Interface choice to reconcile via Manager:** use single fixed parameterized valuation family at all snapshot arguments, explicit Child descriptor at C(c), c's author and I as proposed canonical inner starting point/open, then wrap to RatAt at outer index. A different snapshot-indexed valuation model is compatible only with an explicit equivalence/transport theorem; no generic reindex. Confirm with Dev 2/3. Confirm exact registry of data constructors/primitive equality, membership, complete closure and Boolean leaf proofs; no implicit Final atom. T01 must not freeze if meaning unresolved.
2. **Source algorithm:** exact root exception/derived depth, every nonroot direct previous-depth quorum, repelling/tips including last own, agreed election, max eligible phase/skip/deadline/reset, fixed xsort/occurrence and durable cursor rules still need integrated definitions. Dev 3 owns choices, fidelity and A05/A06 proof target; Meredith adjudicates material deviation. My proposed choices are not paper literal claims. Timer resolution is a definition blocker, not merely a postponed theorem.
3. **Host reality:** only static first-drop evidence; second drop/ca-canary-sync exact accepted base, independent node execution and actual host map not available. P0-B blocks real integration, not offline mathematical review. No request to re-provide pins. Dev 4 owns actual boundary, charge/refusal/replay and durability evidence. No host authority.
4. **Budget/admission:** no numerical lab caps adopted, actual fitting bound/schema and independent checker/reference to be approved only under later dispatch; required statement policy and proof/build binding independent reviewer. No unapproved trust expansion or loss of ES requirement. 
5. No cross-session direct contact assumed; Manager routes all three contributions and requests independent review. No source freeze recommendation until definition/interface issues reconciled.

## SURPRISES

- Exact source recheck succeeds with trusted CA: v0.1 read-access limitation resolved for these pins. The node's existing where-checker publicly maps some non-budget undecided cases to DoesNotHold, so treating a guard result as a semantic negative would indeed be unsound; do **not** change that protocol here. It strengthens the need for the offline independent signed proof contract.
- Fully valid negative proof of a dependent Rat/SR in a closed view can require many complete finite products, despite simple-looking Co syntax; an input cap alone is not a completeness guarantee.
- A source step can be hidden yet mutate critical permission or closure state; matching only visible steps doesn't suffice. Same transition graph/pointwise atom values can still disagree in GZ by frame differences. 
- Canonical proof order is not scheduling invariant; strict ancestry over excluded elements is different from induced-edge order. These differences are observable in bounded controls, not production results.

## Ran / Not run / Only read

### 7. Bounded illustrative controls — actual independent checks

A new, independently specified small Python script (Appendix A) was run once, no external packages, no downloaded program, no node/protocol simulation. Actual result: **136 assertions passed**; exit 0. SHA-256 of exact script: `183fe6457ab500d4d481b595bed6885cb4e6133a2a25bdf32fb7192505582756`. Inputs are explicit tiny models, toy parent graph, literal sets and adjacency maps; assertions count individual expected equalities, not number of independent proofs, protocols or Rust tests.

| Control | Expected / actual | Count |
|---|---|---:|
| Nine truth pairs (f,b,t)²; two connectives × two signs × two thresholds | min/max product/tag truth conditions agree with independent numeric min/max for all pairs; PASS | 72 |
| Negation v∈3 × thresholds 2 × signs 2 | swaps sign and threshold incl b; PASS | 12 |
| All 16 subsets of support bits +b,+t,-b,-t | consistency iff subset of full row, independent conflict condition; fully resolved iff exact row; both-sign & contradictory cross-threshold cases rejected; PASS | 32 |
| Universal with unavailable second member vs actual f | no positive or negative certified at t versus genuine negative witness; PASS | 2 |
| Wrong open and fixed point outside current open; Astra spatial counterexample | diamond at {1,2}=t vs {2,3}=f; p=1 valid outside; Co singleton+I=t, I-only=f; PASS | 5 |
| Toy A0 target, A1/B1/C1 supports, A2/B2/C2 closures | correct inner packs accepted, B2 in A2 closure rejected; extra D0 slot rejected; outer authors 3 vs duplicate 2; PASS | 7 |
| Eligible {a,z}, a<m<z, priority z before a | strict ancestry xsort a,z; induced-edge mutant z,a; PASS | 2 |
| Branching same-prefix toy graphs, independent full successor enumeration | Boolean formula distinguishes, omission of w rejected, bad w fails all-safe; PASS | 4 |
| **Total** | | **136** |

The checked full-ledger predicate is exact membership in a full support row. Candidate/validated conflict handling and refusal policies are only specified, not executed. This checks truth arithmetic and illustrative structural conditions, not actual checker or full E0 graph validation, crypto, typed substitution, asynchronous runtime, durable storage, or completeness. Toy graph checks author and parent-derived closure, not source election/repelling/timer; extra slot tested against exact declared J, duplicate outer author counted independently. No claim that the graph is a comprehensive source-fixture generator.

Additional specified negative/positive controls — **NOT RUN this turn** (later owner):
- Dev 1/2: late contradictory **candidate** against valid support at same core must not revoke independently valid proof; fabricated validated incoherence quarantines affected core/required proof; unrelated core/new closure not globally refuted. Missing, timeout, malformed, unsupported constructor, mismatched domain/model/stage/open, misbound tag, invalid leaf, exhausted budget all refuse/pending, never negative; complete exact refutation accepted. Parser rejects cyclic DAG, extra/missing product key, capture, linear capability duplication and unsupported MP/temporal syntax. No semantic sign from CA DoesNotHold/Undecided.
- Dev 3: strict immediate next wave equal-depth a_h=c_h passes; weakened previous-depth or cutoff mutant with actual loss of required ancestry must distinguish, wall-clock-late but depth-valid accepted, depth-late reject; weakened quorum fork fixture, nonnested views pure union comparison, nonfinal intermediate anchor and canonical segment invariants; late admissible competing block outside old C does not revoke old Ap; equal payload two distinct occurrences; no unsafe emission after partial cursor.
- Dev 2/3: independent successor relation includes hidden refusal, fault, cap/permission and crash branches; a supplied certificate omitting any must fail. Complete graph finite by explicit proof, not a log.
- Dev 4: crash before/after signing intent, signature escape, transmit, apply/commit, watermark/ack; replay same intent; missing/mismatched storage and profile, quarantine. At most once requires actual recoverable transaction. No arbitrary external IO exactly-once. Second-drop precise guard/refusal, accounting/replay, build and actual feature-on/off tests through separately approved executor.

No pinned fixture script rerun this turn (provided transcript and previous v0.1 tests are historical, not current receipts). No cargo/Rust tests, Rocq proof, branch/CI changes, node run, host mapping, benchmarking, DDL/matching implementation, independent compiler proof or full fixture/source stepper run. No T03 code. 

### 8. Source pin recheck and read-only evidence ledger

Packet SHA256 `18c33c83126ef47afc013a937aaabecd59ac8b808a84a862c3cb1dc8c0b2efdb`. Verified all eight SHA256SUMS entries before use:

| Evidence | SHA-256 |
|---|---|
| Dev 1 R02 dispatch | 3dcc74b17163282075cceca01dd8d9741794510c07cb394acc2ec41d93af509b |
| Astra R01 | 4d6736eae1da90c353331d090d1098c714c779138369c8711e0672261675cd1b |
| Dev 4 receipt R01 | 714bb2ecd399c9729e95ddf9d5c697d095ca380cd523d3212cb9fb111a075083 |
| Manager reconciliation R01 | 633b9a500c03c55b42bd947ef679fcf534b07886014519f0a908daa6fc8544fb |
| Dev 3 profile v0.1 | a33b2773d8e8e09e18f6bd3ab090a6dbc866b4992c6d72a133a537f560319009 |
| Dev 2 readiness v0.1 | 9c85fce9a69e95a5bca846f9e5887aa5f6557f3d56d59465fcc6562d924513ce |
| Dev 1 memo v0.1 | 8d008997f70a1c84fcb463e2ff3df4019af8fbca27a6c6d12c3cbfdf9c68c22c |
| fixture transcript | aaa4bdb8735cd11945e88150535f03344cb31613f167d56300d86d403269baa7 |

Re-fetched exact commits into clean detached shallow scratch checkouts, using `GIT_SSL_CAINFO="$SSL_CERT_FILE"`, no TLS bypass. Branch names context only; no moving-head or local branch ref created. First attempt without configured CA failed certificate-chain validation; resolved with provisioned CA, no trust downgrade. HEAD, tree, tracked cleanliness rechecked after inspection. All match Manager and Dev 4 receipt.

| Repository / branch context | Exact HEAD | Tree |
|---|---|---|
| F1R3FLY-io/publications / main | 6d9840ad580bc931927d267ae036d3c658cd4a00 | 061386f95f0a85e3a71b71aa45dcbb7ce8a795c0 |
| F1R3FLY-io/f1r3node-rust / f1r3lang-ca/integration | 575e9d9e98e9786ed273b57335e3a1358b1cdb8c | a8b3478e6a7b41144504d39c143fcc522d6c8820 |
| F1R3FLY-io/mettail-rust / f1r3lang-ca/trunk docs | e754e9a71c5bc9ae91ce12375f8d07424401f3b4 | e1d69d68b70ebfe18b707cb8e2de94b6760409a7 |

Read node AGENTS.md and CLAUDE.md; relevant ToDos excerpts. External policy links not separately fetched; no writes or commit. No applicable additional repository instructions located in inspected publications paths. This is provenance of selected source reads, not build/code verification. Exact dependency references read in Cargo.toml/lock: seven MettaIL direct pins, 13 lock entries at 8617ef98311f49623bdb90a261fc4bb7668c216a; three rholang-rs lock entries at 360a286142421d349504fdedce0f2d5d8e78391f. Neither dependency checkout compiled/tested; MettaIL docs pin is *not* Cargo dependency pin. Declared Rust toolchain 1.97.0, no compiler execution.

**Primary exact versions consulted** (read relevant actual HTML clauses, not only packet summaries):
- [GZ v2](https://arxiv.org/html/2502.00892v2), §2.1 Fig.1, Def.3.3.2 Fig.5, Def.3.4.1 Fig.6, Def.3.6.1 designation. Three values, fixed pointwise interpretation; finite nonempty actionable restriction and explicit proof ledger ours.
- [ST v5](https://arxiv.org/html/2303.09287v5), Def.1.1.2. Union closure, no intersection axiom.
- [CM v6](https://arxiv.org/html/2205.09174v6), Defs.17–25 and Alg.2; review and Dev 3 cover wider operational discrepancies. Actual elected-wave/direct-parent and tie-break choices remain explicit proposed E0 restrictions/clarifications, not asserted literal exact paper algorithm. No independent full timed proof. 

**Pinned publications source selected reads / hashes** (paths relative to publications; SHA-256 of file bytes, scope actual inspected excerpts, not full reread of all files):

| Path | SHA-256 / excerpt and relevance |
|---|---|
| oslf/operational-semantics-in-logical-form.tex | ec3f82c1d9f1032d2c453e02d54d07521f8022c8cd8002ed3a2557a61873482d — 230–281 sorts/contexts/weights; 328–363 finitary derivations and labels; 473–529 Boolean/weighted modality; 859–890 strict push-forward formula pullback. Not arbitrary GZ or general weak transport. |
| oslf/oslf-checker-spec.tex | a6681657482cdb060848111c6f623350cb5f4d62ebd3d3923318a761df9d9efa — 357–427 Boolean satisfaction vs bounded T/F/DK, 536–544 threshold/crisp, 589–596 historical charge proposal; not signed GZ. |
| oslf/who-is-looking.tex | 1adfeebe16172ca7058c299afba9beea0bb6e104a7aeb6d7848b929d72bf35a6 — 183–219 context/budget observation, 347–379 observer spectrum. |
| consensus-types/quorum-note.tex | a3141cbc7a6c0cbbb96434c549c1194059598e3fa0abeb44508878312b5704fb — 505–521 local p∈O graded convention, 627–661 availability/fault-as-observed convention; neither overrides global GZ or exact authority. |
| consensus-types/Consensus_Case_Studies.tex | 5c208c0be38b67e5d9b58645afcb245bcf4bd6820048f6c80d2beafa1e24060a — 129–236 ApprBy parameter and dependent Rat/SR/Final rules, 259–312 lemma sketches, 317–346 mutation cases. |
| consensus-types/Certified_Consensus_Proposal.tex | a0bf5c8791a206394b9a606e54909803a1e4c035014b3a1ef5eec41395f73c5b — consulted proposal context, extraction/authority separation. |
| consensus-types/POPL28/Proofs_as_Channels.tex | 90c57a4277f6d042914f06cc8aeb250d94f7a7b098bc3c13f780302c36ad0044 — branching-time and grading/extraction scope. |
| consensus-types/POPL28/checks.py | 5929792336b73ac503bc12f378b2517826e6465a10fa236d7e35a28a08c959ce — read fixture scope only, NOT RUN. |
| consensus-types/devplan/Certified_Consensus_Development_Specification.tex | 532368b8775775d07a341598fbb55d669be3419c0269d82436eaf99766ea945c — REQ/OBL boundaries, esp. 169–232, 279–308, 380–397. |
| consensus-types/devplan/requirements.csv | 752c9be29ac2e1fa22545af4fefc6f9acd033f3da2e5e7497744dd3d9771999c — all planned; crosswalk above. |
| consensus-types/omnibus-position-paper/F1R3FLY_Consensus_Position_Paper.tex | d5c16fd637245178f3cb954869016840297fa3f8336d2b62ce4a416b5765efc0 — context, not gate claim. |
| consensus-types/cordial_witness.py | 62f370c4c7edaf9304526306e4e0c95edb01a3f71bfabb4e10c931ed92e7d01a — read witness example, NOT RUN. |
| GSLT-intro/omnibus.pdf | bdfb902ed7bf184d895e13fd6ce7b99090e9e28f7c058b494ff72c079b4e37d0 — selected extracted text on logic generation, not finiteness of reachable state. |
| drafts/Hypercube/main.pdf | 7acde040164041a73db0854901f3868bb6bd403f977057d4a496493ffca8227c — selected intro/context on classifier construction, not automatic bisimulation. |

**Pinned node and MettaIL scope (actual selected file reads, static only).**
- f1r3node-rust Cargo.lock SHA-256 `4aab176f751f0f65089dba64bc2bf6a90250c885c277fd2031b8a4926e74bf2f`; docs/f1r3lang-ca/HANDOFF.md SHA-256 `27c5cc5b0b8e13ea4d40fa9e2981674f8669636a5bc5ba31d7f11be6df57f72d`. HANDOFF 31–118 includes typed channels deploy-local, ground/collection sorts and generated where tests, known guard arithmetic/++/method limits, sequential earlier-bind where failure; second drop fixes are descriptions, not present capability verified by execution. Read docs/f1r3lang-ca/design/{collections-in-terms,ground-types}.md selected representation descriptions; do not infer dependent proof calculus from these. Handoff historical candidate test counts not this turn.
- rholang/src/rust/interpreter/f1r3lang_oslf.rs:634–742, actual `WhereVerdict::{Holds,DoesNotHold,Undecided}`; Decide maps budget-undecided to Undecided and other unresolved undecided to DoesNotHold. This operational result is **not** a semantic negative atom or a GZ broken value. rholang/src/rust/interpreter/f1r3lang_ddl.rs:636–651 limits template parsing (including 256-byte/64 parsed bound), not proof budget. No change to guards/refusals.
- MettaIL docs/f1r3lang-ca/decisions/L-1.md items 38–47: collection and ground/refusal texts, comparison forms and sorting, engine results and comparison error, expression-guard refusals; protocol-sensitive strings. Selected lines read; not claiming actual code at docs pin equals Cargo dependency. Distinct BLAKE3 theory tags; CA arrival charges and event/replay semantics remain authoritative, historical uncharged OSLF checker proposal does not govern node.
- Dev 4 packet R01 static host map, verified source test-target names 14/14 and 0 executed Rust tests; those counts **are Dev 4's**, not repeated here. Real host APIs/record domain and charging details additionally from Dev 4; no independent runtime or whole ingress/effect map re-verification by Dev 1. Second-drop gaps, CA-33, replay, refusal and feature compatibility remain open. No timing claim.

## NEXT

Return this single versioned Markdown artifact and its external SHA-256 to Manager via Meredith. The artifact digest is reported in the delivery receipt, not embedded in the hashed bytes. Manager should reconcile Dev 1/2 constructor/index keys, Dev 3's exact source rule/observer spec, material source-choice decisions, and independent review before any integrated v0.2 acceptance. Dev 3 remains accountable for the single integrated profile. T02-A static receipt does not satisfy runtime exit; actual P0-B/client work stays separate. No initiation of T03 or other downstream work, no fresh request for existing pins, no branch creation. Await explicit new instructions.

### Appendix A — exact private bounded control source

This is included for reproducibility only; not a production implementation or new repo artifact. Python 3, run from isolated scratch as `python3 bounded_dev1.py`. The original exact byte digest is given in §7 (code inside the fenced block, with final LF).

```python
from itertools import product
n=0
def check(name, actual, expected):
    global n
    assert actual == expected, (name, actual, expected)
    n+=1
def sig(v,k,s): return (v>=k) if s=='+' else (v<k)
for a,b in product(range(3),repeat=2):
    for k,s in product((1,2),('+','-')):
        x,y=sig(a,k,s),sig(b,k,s)
        check(('min',a,b,k,s),sig(min(a,b),k,s), (x and y) if s=='+' else (x or y))
        check(('max',a,b,k,s),sig(max(a,b),k,s), (x or y) if s=='+' else (x and y))
for v,k,s in product(range(3),(1,2),('+','-')):
    check(('neg',v,k,s),sig(2-v,k,s),sig(v,3-k,'-' if s=='+' else '+'))
# Bit order +b,+t,-b,-t; independent consistency criterion.
valid_full=[{2,3},{0,3},{0,1}]
for bits in product((0,1),repeat=4):
    S={i for i,b in enumerate(bits) if b}
    conflict=({0,2}<=S or {1,3}<=S or {1,2}<=S)
    check(('partial',bits),any(S<=x for x in valid_full),not conflict)
    check(('full',bits),S in valid_full,not conflict and ((0 in S)!=(2 in S)) and ((1 in S)!=(3 in S)))
# Explicit availability for universal over two points, separate from truth.
def supports(vals,k):
    return (all(v is not None and v>=k for v in vals),
            any(v is not None and v<k for v in vals))
check('unavailable-universal',supports([2,None],2),(False,False))
check('genuine-negative',supports([2,0],2),(False,True))
I=frozenset((1,2,3)); val={1:2,2:0,3:0}
def diamond(O): return max(val[p] for p in O)
def co(ops): return max(min(val[p] for p in O) for O in ops)
check('wrong-open-positive',diamond({1,2}),2)
check('wrong-open-negative',diamond({2,3}),0)
check('outside-open-fixed-point',val[1],2) # at (p=1,O={2,3})
check('spatial-left',co([{1},I]),2)
check('spatial-right',co([I]),0)
# Explicit toy parent graph, author = first character. No crypto / timer model.
P={a+'0':() for a in 'ABCD'}
for d in (1,2):
    for a in 'ABC':
        P[a+str(d)]=tuple(x+str(d-1) for x in 'ABC')
def closure(a):
    return {a}.union(*(closure(p) for p in P[a]))
def ap(a,b):
    C=closure(a)
    return b in C and not any(x!=y and x[0]==y[0] and x not in closure(y) and y not in closure(x) for x in C for y in C if x[0]==b[0])
def pack(D,b,J,slots):
    return set(slots)==set(J) and all(a[0]==j and a in D and ap(a,b) for j,a in slots.items())
inner={'A':'A1','B':'B1','C':'C1'}
check('inner-in-A2',pack(closure('A2'),'A0','ABC',inner),True)
check('misbound-inner',pack(closure('A2'),'A0','ABC',dict(inner,B='B2')),False)
check('inner-in-B2',pack(closure('B2'),'A0','ABC',inner),True)
check('inner-in-C2',pack(closure('C2'),'A0','ABC',inner),True)
D=set(P)
check('extra-slot',pack(D,'A0','ABC',dict(inner,D='D0')),False)
check('independent-outer-author',len({c[0] for c in ['A2','B2','C2']}),3)
check('duplicate-outer-author',len({c[0] for c in ['A2','A1','C2']}),2)
# Priorities z then a, strict ancestry a<m<z through excluded m.
parents={'a':(), 'm':('a',), 'z':('m',)}
def anc(x,y): return x in parents[y] or any(anc(x,p) for p in parents[y])
eligible={'a','z'}; priority={'z':0,'a':1}
def sort(use_transitive):
    left=eligible.copy(); out=[]
    while left:
        ready=[y for y in left if not any((anc(x,y) if use_transitive else x in parents[y]) for x in left-{y})]
        y=min(ready,key=priority.get); out.append(y); left.remove(y)
    return out
check('strict-through-exclusion',sort(True),['a','z'])
check('induced-edge-mutant',sort(False),['z','a'])
# Independently specified successors, not certificate-produced.
g={'s':{'a':{'u'}},'u':{'b':{'z'},'c':{'z'}},'z':{}}
h={'r':{'a':{'v','w'}},'v':{'b':{'z'}},'w':{'c':{'z'}},'z':{}}
def dia(G,s,label): return bool(G[s].get(label,set()))
def formula(G,s): return any(dia(G,t,'b') and dia(G,t,'c') for t in G[s]['a'])
check('branch-left',formula(g,'s'),True)
check('branch-right',formula(h,'r'),False)
recognized=h['r']['a']; supplied={'v'}
check('omitted-successor',supplied==recognized,False)
check('bad-branch-missed',all(t!='w' for t in recognized),False)
print(f'{n} assertions passed; 9 truth pairs, 16 ledger subsets, bounded finite examples only.')
```
