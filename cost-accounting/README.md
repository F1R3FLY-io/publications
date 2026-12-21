# Cost accounting references

Use [F1R3Lang Cost Accounting](f1r3lang-cost-accounting.pdf) and its [TeX source](f1r3lang-cost-accounting/f1r3lang-cost-accounting.tex) for the design decisions below.
The node's accounting plan records how the design maps to Casper. A design decision by itself does not authorize a protocol change.

## Reading the funding examples

| Reference | Funding condition | Design result |
| --- | --- | --- |
| D24 | The component wallets fund a compound seal. | Each component pays the full charge. |
| D25 | The joint wallet holds REV at block start. | The joint wallet pays once. |

For example, consider two components and a charge of three units. Assume sufficient balances.
Under D24, each component pays three units. Under D25, the funded joint wallet pays three units in total.
The example describes the alternatives in the paper. The Casper review determines their application.

## Related work

- [Cost-accounted rho](cost-accounted-rho.pdf) provides background on the calculus.
- [Per-COMM cost and scaling](per-comm-cost-and-scaling.pdf) covers the cost of communication.
- [Seal attribution and memoization](seal-attribution-memoization.pdf) covers related accounting work.

## Revision review

Use [the existing feedback discussion](https://github.com/F1R3FLY-io/publications/pull/3) for material within its scope.
Identify the paper revision and decision number for each question.
Use [EPIC-001](../docs/ToDos.md) to record the disposition.
If the source changes, verify the corresponding PDF and update references to the accepted revision.

## Node reference

```yaml cross-reference
reference:
  purpose: evidence
  repository: https://github.com/F1R3FLY-io/f1r3node-rust
  checkout: ../../f1r3node-rust
  revision: 5b389827a69a77320230ad9a6b01d3089a46dca8
  path: docs/plans/cost-accounting-direction.md
  url: https://github.com/F1R3FLY-io/f1r3node-rust/blob/5b389827a69a77320230ad9a6b01d3089a46dca8/docs/plans/cost-accounting-direction.md
```
