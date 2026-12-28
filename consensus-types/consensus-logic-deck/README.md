# Proof-carrying consensus: how the logic evolved, what generates it, and what it says about mind

F1R3FLY.io research briefing, 28 December 2026. Continues `ProofCarryingConsensusStatus.pdf` (26 December).

## Contents

- `F1R3FLY_Consensus_Logic_Evolution.pdf` / `.tex`: the deck, 22 slides, 16:9.
- `pingpong.tex`: the five interaction (ping-pong) diagrams as TikZ macros, used by the deck.
- `ping-pong-diagrams.pdf` / `.tex`: the same five diagrams as standalone pages. Copies as PDF and PNG are in `ping-pong-diagrams/`.
- `ping-pong-diagrams/extracted/`: the diagram regions cropped from the status briefing exactly as
  they appear there (slides 6, 11, 12, 13, 14), as one vector PDF and five PNG files.
- `assets/`: brand fonts and the F1R3FLY.io lockups.

## Build

From this directory, twice each:

    xelatex F1R3FLY_Consensus_Logic_Evolution.tex
    xelatex ping-pong-diagrams.tex

## Notes on the diagrams

- The status briefing PDF has missing glyphs wherever a subscript or arrow was used (they show as
  boxes in every viewer tried). The extracted crops keep that defect. The redrawn diagrams restore
  the subscripts by inference: B0, C0, D0 for depth-0 bodies, B1, C1, D1 for depth 1, e0 and e1 for
  poll epochs.
- Slide 6 of the status briefing is a box-and-arrow figure, not an interaction diagram. It is
  redrawn here as an interaction diagram from that slide and from the description of adverse case
  ADV-REF-A-PREV-PREFIX-STALL-01.
- Obstructions: diagram 1 (reference progress stall) and diagram 5 (selection bound violated).
  Diagrams 2 to 4 show the corrected protocol's G, A/P and S interactions.
