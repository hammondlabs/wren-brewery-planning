# Phase 1 / B - Bump-out lean-to houses the manifold

Plan: `p1-b-bumpout` (extends `baseline`)

## Notes
- Lean-to sits east of the canning line so the line can keep running.
- Cut a section of south wall, add a lean-to; manifold lives in the lean-to.
- Canning line stays put during the transition; it can move later on its own schedule.
- Cellar pad shifts south by the lean-to depth. Needs architect/structural review of the 28 ft shell opening.

## Changes vs baseline
- MOVE ro: (75, 10) -> (84, 28)
- ADD cellar_pad (Outdoor cellar pad (architect designs pad))
- ADD OFV1 (120 BBL)
- ADD OFV2 (120 BBL)
- ADD OFV3 (120 BBL)
- ADD OFV4 (120 BBL)
- ADD OFV5 (120 BBL)
- ADD OFV6 (120 BBL)
- ADD OFV7 (120 BBL)
- ADD OFV8 (120 BBL)
- ADD OBT1 (120 BBL)
- ADD OBT2 (120 BBL)
- ADD OBT3 (120 BBL)
- ADD OBT4 (120 BBL)
- ADD chiller_new (New chiller)
- ADD panel_new (New 200-400A panel)
- ADD leanto (Bump-out lean-to (~22x12, TBD))
- ADD wall_opening (Wall cut)
- ADD manifold (Manifold (in lean-to))

## Equipment schedule
| ID | Type | Size / footprint | Position (ft) | Status | Confidence | Volts | Phase | FLA/MCA | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT1 | fv90 | 90 BBL, Ø8.5 ft | (6, 7) | existing | estimate | TBD | TBD | TBD |  |
| BT2 | fv60 | 60 BBL, Ø7.5 ft | (17, 7) | existing | estimate | TBD | TBD | TBD |  |
| BT3 | fv120 | 120 BBL, Ø9.5 ft | (6, 29) | existing | estimate | TBD | TBD | TBD |  |
| FV1 | fv60 | 60 BBL, Ø7.5 ft | (61, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV2 | fv60 | 60 BBL, Ø7.5 ft | (50, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV3 | fv60 | 60 BBL, Ø7.5 ft | (39, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV4 | fv60 | 60 BBL, Ø7.5 ft | (28, 7) | existing | estimate | TBD | TBD | TBD |  |
| FV5 | fv30 | 30 BBL, Ø6.0 ft | (61, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV6 | fv30 | 30 BBL, Ø6.0 ft | (50, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV7 | fv100 | 100 BBL, Ø9.0 ft | (39, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV8 | fv100 | 100 BBL, Ø9.0 ft | (28, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV9 | fv90 | 90 BBL, Ø8.5 ft | (17, 29) | existing | estimate | TBD | TBD | TBD |  |
| FV10 | fv120 | 120 BBL, Ø9.5 ft | (28, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV11 | fv60 | 60 BBL, Ø7.5 ft | (6, 40) | existing | estimate | TBD | TBD | TBD |  |
| canning | canning_line | 40x6 ft | (6, 47) | existing | assumed | TBD | TBD | TBD | Canning line |
| chiller_existing | chiller | 8x4 ft | (75, 2) | existing | assumed | TBD | TBD | TBD | Existing chiller (outside) |
| ro | ro_tank | 6x6 ft | (84, 28) | move | assumed | TBD | TBD | TBD | RO tank - relocated (destination TBD) |
| OFV1 | fv120 | 120 BBL, Ø9.5 ft | (6, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV2 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV3 | fv120 | 120 BBL, Ø9.5 ft | (29, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV4 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV5 | fv120 | 120 BBL, Ø9.5 ft | (52, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV6 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 78) | new | estimate | TBD | TBD | TBD |  |
| OFV7 | fv120 | 120 BBL, Ø9.5 ft | (6, 89.5) | new | estimate | TBD | TBD | TBD |  |
| OFV8 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 89.5) | new | estimate | TBD | TBD | TBD |  |
| OBT1 | fv120 | 120 BBL, Ø9.5 ft | (29, 89.5) | new | estimate | TBD | TBD | TBD |  |
| OBT2 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 89.5) | new | estimate | TBD | TBD | TBD |  |
| OBT3 | fv120 | 120 BBL, Ø9.5 ft | (52, 89.5) | new | estimate | TBD | TBD | TBD |  |
| OBT4 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 89.5) | new | estimate | TBD | TBD | TBD |  |
| chiller_new | chiller | 8x4 ft | (75, 10) | new | assumed | TBD | TBD | TBD | New chiller |
| panel_new | panel | 3x1 ft | (75, 20) | new | assumed | TBD | TBD | TBD | New 200-400A panel |
| manifold | manifold | 14x3 ft | (52, 58) | new | assumed | TBD | TBD | TBD | Manifold (in lean-to) |

## Auto checks
- none
