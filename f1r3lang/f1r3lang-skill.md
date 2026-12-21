---
name: f1r3lang-writing
description: Write, review or debug f1r3lang (rholang 1.4, code name MeTTaIL) programs and Theory declarations that are accepted by the f1r3node-rust f1r3lang-ca line. Use when asked for f1r3lang, rholang with typed channels, a Theory, a where-condition, or a cost membrane.
---

# Writing f1r3lang

DRAFT. Describes `f1r3node-rust`, branch `f1r3lang-ca/integration` at `1bd3114`
(21 Dec 2026), built with the `f1r3lang-ddl` feature. The language is moving.
Before relying on a limit below, check the decision records in
`docs/f1r3lang-ca/` on that branch and the Technical debt tab of the
"f1r3lang issues" register; they win over this file.

f1r3lang has two sublanguages:

- **CFL** (control flow): sends, receipts, `where` guards, cost membranes.
  Inherited from rholang and extended.
- **DDL** (data definition): `Theory` declarations with `Types`, `Terms`,
  `Equations`, `Rewrites`. A theory is installed on a shard; a channel is then
  typed by it.

Naming: write "f1r3lang", "the rho calculus" (never the Greek letter), "CFL",
"DDL". "MeTTaIL" and "rholang 1.4" are old names for the same language.

## 0. Decide what you need

| The task needs | Use | Section |
|---|---|---|
| Concurrency, state on channels, Boolean guards | plain CFL, no theory | 1 |
| Structured data with its own syntax, checked statically | a Theory + typed channels | 2, 3, 4 |
| A guard about the shape or the next step of a term | a where-condition | 5 |
| Saying who pays | cost membranes | 6 |

Reach for a theory only when the data has a grammar worth declaring. Plain
tuples, lists and maps on untyped channels are still correct f1r3lang.

## 1. CFL essentials

```
x!(Q)                         // send (INSERT)
x!!(Q)                        // persistent send
for( p <- x ){ P }            // linear receipt: consumes exactly one datum
for( p <= x ){ P }            // persistent receipt: fires on every match
for( p <<- x ){ P }           // peek: reads without consuming
for( p <- x & q <- y ){ P }   // join: ONE atomic transaction over x and y
for( p <- x ; q <- y ){ P }   // sequence: two commits, NOT one transaction
for( @v <- x where v > 0 ){ P }                  // Boolean guard
contract c(@a, ret) = { ret!(a) }                // persistent receipt, sugar
match v { n where n < 13 => P   n => Q }         // guarded cases fall through
new a, b, out(`rho:io:stdout`) in { ... }
@P   quote: the name of process P        *x   dereference
```

Rules to hold on to:

- A `where` belongs to its group: `for( g1 where c1 ; g2 where c2 )`. `c2` may
  use variables bound in `g1`.
- A failed guard consumes nothing. The datum stays for another reader. The
  check is still charged (section 6).
- Use `&` when you need all-or-nothing. `;` commits the first group and leaves
  the rest as its continuation.
- Observation must not act: read with `<<-` when looking must not claim the
  datum.
- Mutual exclusion comes from a linear receipt on a state channel: take the
  state, act, put it back.

## 2. Writing a Theory that installs

Template:

```
Theory Forage() {
  Types { Specimen; Shell; Core; Outcome; }
  Exports { Specimen; Outcome; }
  Terms {
    Thin   . |- "thin"  : Shell;
    Thick  . |- "thick" : Shell;
    Rich   . |- "rich"  : Core;
    Decoy  . |- "decoy" : Core;
    Spec   . sh:Shell, c:Core |- "spec(" sh "," c ")" : Specimen;
    Probe  . s:Specimen       |- "probe(" s ")"       : Outcome;
    Yield  . |- "yield" : Outcome;
    Dud    . |- "dud"   : Outcome;
  }
  Rewrites {
    ProbeRich  : (Probe (Spec S (Rich)))  ~> (Yield);
    ProbeDecoy : (Probe (Spec S (Decoy))) ~> (Dud);
  }
}
```

A term rule is `Label . arg:Sort, ... |- concrete syntax : ResultSort;`.
The concrete syntax is quoted terminals and argument names. A binder argument
is `^x.b:[Sort -> Sort]`, with `x` then used in the syntax:
`Lam . ^x.b:[Term -> Term] |- "(" "lam" x "." b ")" : Term;`.
Equations are `lhs == rhs;` and rewrites `Name : lhs ~> rhs;` over
constructor terms `(Label arg ...)`; a congruence is
`Name : if S ~> T then (C S) ~> (C T);`. Comments start with `--` or `//`.

Checklist. Every item is an install refusal or a later trap if missed:

1. **One closed theory.** No parameters, no `Module`, no imports on chain.
   Elaborate modules client-side and install the result.
2. **The grammar must be LALR(1).** Prefer fully delimited syntax
   (`"spec(" a "," b ")"`). For infix, postfix or juxtaposition, declare
   grouping at the end of the rule: `left prefix(20)`, `right prefix(n)`,
   `nonassoc prefix(30)`. Higher binds tighter.
3. **No bags, repeats, sequences, optional parts, separated lists, zips,
   mapped parts, or binders of several names.** So no `HashBag(Proc)`,
   `ps.*sep("|")`, `...rest`. (TD-05)
4. **No token declarations by regular expression, no intrinsic premises, no
   `Options` block.** (MT-06, MT-07, MT-08)
5. **At most about 30 binary operators in one sort.** Split by precedence
   level into separate sorts if you need more. (TD-01)
6. **Source at most 65,536 bytes; name 1 to 128 bytes, equal to the declared
   name.**
7. **No keyword that extends another keyword** (`c1` and `c10`). (MT-04)
8. **Do not rely on builtin values inside terms yet.** On the cited commit a
   number or string literal inside a term is rejected and `true`/`false` are
   stored as one value (TD-31, being fixed; see section 7). Model small
   enumerations as constants (`"yes"`, `"no"`).
9. **Do not rely on equations.** They are stored and not applied: matching and
   `==` are syntactic, up to renaming of bound variables only. If correctness
   needs a normal form, normalise before sending.
10. **Do not expect rewrites to run.** They are used only by where-conditions
    (section 5). A term on a channel does not step by itself.
11. If the theory must support where-conditions, keep the guarded sorts
    **first-order**: no binder reachable from them. (TD-06)
12. A name is bound once, for good. A revision needs a new name.

## 3. Installing

```
new install(`rho:f1r3lang:theory:install`), ack in {
  install!("Forage", "<hex of the UTF-8 source>".hexToBytes(), *ack)
  | for( @r <- ack ){ @"installed"!(r) }
}
```

- Send the source as hex through `hexToBytes()`. A rholang string literal
  cannot hold the double quotes a theory is full of.
- Answer: `(true, <32-byte hash>)` or `(false, "<reason>")`. Reasons:
  `name-invalid`, `source-too-large`, `source-not-utf8`, `name-bound`,
  `name-mismatch`, `elaboration-failed: ...`, `grammar-not-admitted: ...`.
- **Use the theory in a later deploy.** The deploy that installs it cannot see
  it.
- Installed theories are public.

## 4. Typed channels and terms

```
new prey : Forage, seen in {
  prey!( Forage:Specimen`spec(thin,rich)` )
  | for( @Forage:Specimen`spec(thin,${c:Core})` <- prey ){ seen!("thin") }
}
```

- `new s : T` (or `new s : T.Sort`) types a channel. Every other channel is
  untyped and carries rho terms only.
- A term is `Theory:Sort` then a body in the theory's own syntax, opened by a
  backquote, by a fence of three backquotes, or by braces `T:X{ ... }`.
- `${x}` is a hole. In a pattern it binds; in a term being built it is filled
  from a variable bound to a term of the same theory. Write the sort,
  `${x:Sort}`, whenever the theory has more than one sort.
- To bind a whole term: `for( @T:Sort`${x}` <- s )`. A bare `@x` or `_` on a
  typed channel is refused.
- A repeated hole `${f} ... ${f}` requires both occurrences equal.
- Matching is up to renaming of bound variables: `(lam x. x)` matches
  `(lam y. y)`.

Allowed positions for a term: the argument of a send on a channel of its
theory; a receipt pattern on such a channel; the target and the cases of a
`match`; the right-hand side of a `let`; an operand of `==` / `!=` against a
term or variable of the same theory.

Never:

| Do not | Rule |
|---|---|
| send a term on an untyped channel, at any depth (in a list, tuple, map, quote) | 1 |
| send anything but a term of `T` on `s : T` | 2 |
| use a rho pattern on a typed channel, or a term pattern on an untyped one; use a remainder `...r` on a typed channel | 3 |
| use a theory-typed variable where a rho value is needed, or the reverse | 4 |
| send a typed channel, put it in a pattern, bundle it, dereference it | 5 |
| bind a typed channel to a URI: `new s : T(`uri`)` | 6 |
| write a hole that is not a single identifier | 7 |
| put a term, typed channel or theory-typed variable inside a seal `[...]` | 8 |

Also: no default case (`_ => Q`) in a `match` on a term; no `c!(t == u)`;
no free variables in a term; no hole under a binder; **a term body is at most
256 bytes** (TD-03) so build larger terms from smaller ones through holes.
To get information out of a term, match on it and send rho data.

## 5. Where-conditions of the generated logic

A guard is **either** a Boolean expression **or** a logic condition. Never
both in one guard.

```
guard ::= x matches cond                 -- x bound by @T:Sort`${x}` in this receipt
cond  ::= cond implies cond              -- loosest, right associative
        | cond or cond | cond and cond
        | not cond
        | <|K|> cond                     -- K: a template with exactly one ${[]}
        | <||> cond                      -- a step of the subject itself
        | true
        | T:Sort`...`                    -- a template
        | ( cond )
in a template:  ${_} wildcard   ${x:Sort} local variable   ${x} value bound by the receipt
```

`<|K|> phi`: put the subject in the hole of `K`; some rewrite of the theory
takes the result, in one step, to a term satisfying `phi`.

```
// structural: the shell is thin
for( @Forage:Specimen`${sp}` <- prey
       where sp matches Forage:Specimen`spec(thin,${_})` ){ P }

// behavioural: probing it would yield
for( @Forage:Specimen`${sp}` <- prey
       where sp matches (<|Forage:Outcome`probe(${[]})`|> Forage:Outcome`yield`) ){ P }
```

Rules:

- Put the condition in parentheses after `matches` whenever it contains
  `and`, `or` or `implies`. Parentheses are always allowed; use them.
- The subject must be bound by a pattern that is one hole, `@T:Sort`${x}``.
- Receipts only. Not on `match` cases or `select`.
- The subject's sort must not reach a binder (TD-06) or a collection (TD-37).
- Do not combine with a repeated hole in the same receipt.
- Do not write a condition hole `${_ : phi}` or a threshold `<|K; r|>`. Both
  parse and are refused.
- A check has three outcomes. Undecided for lack of funds starves the receipt;
  undecided otherwise counts as false.

## 6. Cost membranes

`{% P %}[s]` charges everything `P` does to the wallet at seal `s`.
Undecorated code is charged to the deployer. The innermost seal pays.

```
new d(`rho:system:deployerId`), c(`rho:system:cosignerId:0`), x in {
  {% x!(1) %}[d]
  | {% for( @v <- x where {% v == 1 %}[c] ){% P %}[d] %}[d]
  | {% x!(2) %}[d (*) c]        // compound seal
}
```

- A communication costs one unit from each side's seal (one unit if both
  sides are under the same seal). Other work is priced by the node's schedule.
- Full guarded form: `{% for( p <- x where {% cond %}[t1] ){% P %}[t2] %}[s]`.
  `t1` pays for checks, once per arrival, whether or not they hold.
- No free work: when a seal's wallet cannot pay, that work stops. An
  underfunded guard seal starves its receipt.
- Whoever installs a contract pays for the continuations it fires.
- Seal a guard only on a receipt; a sealed guard on a `match` case is not
  recognised (CA-12).
- Emit plain, undecorated code unless the task is about who pays.

## 7. Ground types (in flight; check the branch before using)

Ruled 21 Dec 2026, on tranche branches, not on the cited commit. Design notes:
`docs/f1r3lang-ca/design/ground-types.md` and `collections-in-terms.md` on
`f1r3lang-ca/N-1-collections-note`.

- Every theory may use rholang's builtin types as sorts without declaring
  them: `Bool`, `Int`, `String`, `Uri`, `ByteArray`, `Int32`, `UInt8`,
  `UInt16`, `UInt32`, `UInt64`, `BigInt`, `BigRat`, `FixedPoint`, `Float64`,
  `Float32`; the builtin collections, written `List(F1r3langTerm)` and so on;
  and `F1r3langProc` for a process.
- Values are written inline as rholang writes them. The literal fixes the
  kind: `7` is `Int`; at an `Int32` position write `7i32`.
- The top of a term on a typed channel must be a constructor of the theory.
- A sort declared with a rholang carrier (`Scalar = String`) is an alias of
  the ground sort and may have no constructors. Do not declare a sort named
  like a ground type with another meaning.
- Holes are needed only for a process, a term of another theory, a
  `ByteArray`, a `Zipper`, and any theory term used as a collection element:
  `[${a}, ${b}]`.

## 8. Do not emit

- `select`, or `contract q(@s, ...r) = ...` (quoted formal with a remainder):
  both panic the parser (RR-01, RR-02).
- Graded `where` clauses, `sim!( *P )`, `foreach`, monad declarations,
  `Replacements`, theory parameters or `Module` in anything meant to be
  installed: designed, not on this branch.
- `language!`, `Space`, symmetric receipts (`<->`), the lollipop: withdrawn
  or rejected.
- The Greek letter for the calculus.

## 9. When something is refused

| Message contains | Cause | Fix |
|---|---|---|
| `grammar-not-admitted: ... not LALR(1)` | ambiguous syntax | delimit it, or declare `left/right/nonassoc prefix(n)` |
| `grammar-not-admitted: ... has no table form yet` | a syntax item of checklist item 3 | rewrite with fixed-arity constructors |
| `more than 4096 states` / set-union cap | grammar too large | fewer operators per sort; split sorts |
| `elaboration-failed` | DDL syntax, or checklist item 4 | fix the declaration |
| `name-bound` | the name is taken | choose a new name |
| `SortError` rule 1 to 8 | section 4 table | move the term onto a typed channel, or match and send rho data |
| `TheoryError`: unknown theory | not installed, or installed in this same deploy | install in an earlier deploy |
| `TheoryError`: does not parse / parse limit | body not in the theory's syntax, over 256 bytes, or unsorted adjacent holes | fix the body; shorten; write hole sorts |
| "the sort of `x` is not known" | where-subject bound inside a larger pattern | bind it with `@T:Sort`${x}`` |
| "mixed guard" | Boolean and logic parts in one guard | split into two receipts, or express both in the logic |
| a receipt never fires though the datum is there | guard false, undecided, or starved; or an equation you assumed | check the guard; fund the guard's seal; normalise the term |

## 10. Before you hand it over

- [ ] Every channel that carries terms is declared `new s : T`; no term
      touches an untyped channel.
- [ ] Every term body is in the theory's declared concrete syntax, under 256
      bytes, with sorted holes.
- [ ] The install and the use are in different deploys.
- [ ] Each guard is purely Boolean or purely `x matches ...`.
- [ ] `&` where atomicity across channels is required.
- [ ] Nothing from section 8.
- [ ] State whether it was run. To run: add a test beside
      `casper/tests/batch1/f1r3lang_end_to_end_spec.rs` or
      `rholang/tests/f1r3lang_where_e2e.rs` and run with
      `--features f1r3lang-ddl` on stable Rust 1.97.0. If you could not run
      it, say so, and say which checks you did make.
