# For: Dev 1 (Formal Semantics) — Re: C / DDL component GSLTs
**26 December 2026, 16:25 Pacific | Manager | C-DDL-R01.1**

Read the accompanying For-All-Sessions common packet first, especially AX-C01 §§2–5, 9, 11 and W02 receipt §§2–4. The principal task is to give the non-rho parts of C a concrete component-GSLT presentation in the actual f1r3lang DDL. No host implementation, repository write or new consensus variant.

## Assignment

**D1.1. Signature and judgments.** Produce a small dependency graph and signature for the axiom/theory components, with explicit sorts, constructors, equations, rewrite/inference rules and their side conditions. Begin with finite Auth-evidence interface (trusted actual checked result, not a public truth constructor), Body, Id, Author, Depth, exact Closure, In, Cmp/Fork, AP+/AP−, ApprBy and exact context. Explain mutual exclusivity, closed finite absence vs missing data, and independent primitive verification. Identify the reusable finite fragment of L. Separate induction and all-trace theorem from data-level rules. No hidden oracle or constructors that accept arbitrary proofs by declared sort.

**D1.2. Coalition component.** Encode the fixed signed K grammar, thresholds, exact indices, row evidence and All/One. Provide complete rule-to-constructor correspondence, including atomic, constant, negation, all/one for min/max, member/open modalities and signed weakening/elimination. Distinguish canonical constructors from proof normalization if not implemented. Preserve all five open sets vs four strict triples and exact type of negative product. A constructor term that grammatically parses is not necessarily a valid derivation: show the actual OSLF judgment/where-check or independent finite verifier that discharges its premises. Prove soundness and completeness of the intended finite fragment relative to admitted data; explicitly state adequacy direction and assumptions of the translation.

**D1.3. C component and actual fixture.** Define strict Q^C, manifest and actual tuple indices, exact support, child RatAt witness contract and computed M bound. Produce the B0/BCD derivation in actual DDL source as far as supported, including independent leaves, All/One, strict later preconditions and exact closure. Produce the M+3 child witness schema with rebuilt context. Explain what is encoded by ordinary DDL syntax, what must be expressed as a GSLT operational rewrite, what is generated OSLF formula, what is external proof/checking, and what is unsupported. Do not conflate general logic of GSLTs with install-time syntax checking.

## Evidence and interface with other sessions

Inspect the exact 946db6b7... pin and mettail docs/code pins in common contract. Start from actual .module/.theory fixtures in rholang/tests/f1r3lang_ddl and f1r3lang_oslf; read theory admission, install, OSLF tests and implementation. Identify exact export/module elaboration semantics vs installed theory behavior. Give Dev 2 via Manager a canonical constructor/tag/schema interface: proof/context/slot identity, validated vs unverified value, explicit premises and result type. Give Dev 3 primitive proof operations and strict-vs-reflexive contracts. Ask Dev 4 through Manager only for exact feasibility gaps you cannot resolve.

The representations must fit the 256-byte term-body cap and other fixed limits, or include a checked finite chunk/reference representation with explicit validation and proof of preservation. No change of limits or theory pin. Theory-specific proof terms and composition can be proposed without claiming admission or native execution. Do not rely on new or unsupported DDL facilities disguised as syntax.

## First bounded receipt and exit tests

Return **one concrete, source-grounded vertical slice first**, not a new long position paper:
1. Exact theory/primitive signature and the actual BCD fixture source, or a minimal failed admission/implementation counterexample identifying the specific rule; show exact source paths and input.
2. Constructor/rule mapping table for all K forms: native / encoded / checked externally / unsupported, with the smallest reproducer for each blocker.
3. Independent checks: BCD accepted (or NOT RUN with reason); missing author, duplicate author, wrong tag, wrong context, opposite sign, incomplete closure and reflexive-vs-strict rejected as appropriate. Report counts, exact checker and run status; no inference of absence from budget failure.
4. Formal obligation for context-sensitive proof validity and adequacy; distinguish parsed, admitted, checked, actually executed. List all open obligations and exact interfaces before proceeding to full theory set.

Final deliverables: private .theory/.module specimens, explicit rule/axiom tables, witness representation, proof of adequacy (relative where necessary), reproducible fixtures and evidence manifest. No assumption that the entire L trace calculus can be internalized. If the exact DDL cannot express a rule, return a minimal faithful external encoding obligation rather than silently weakening the calculus.

Report to Manager per common reporting order; For-Manager_Re-C-DDL-R01-Dev1-Component-Theories-Receipt_YYYY-MM-DD_HHMM.md. Start now; no need to wait for Dev 2 or reviewer verdict to prepare the private fixture. Manager accepts no new formal gate without review.
