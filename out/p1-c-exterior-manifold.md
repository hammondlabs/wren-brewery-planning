# Phase 1 / C - Manifold outdoors on the pad

Plan: `p1-c-exterior-manifold` (extends `baseline`)

## Notes
- Manifold on the cellar pad under a canopy; only CIP/utility lines enter the building.
- Canning line stays. Downside: operators work outside; freeze protection needed in Prescott winters.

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
- ADD manifold (Manifold (outdoor, under canopy))
- ADD canopy (Canopy (TBD))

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
| OFV1 | fv120 | 120 BBL, Ø9.5 ft | (6, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV2 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV3 | fv120 | 120 BBL, Ø9.5 ft | (29, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV4 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV5 | fv120 | 120 BBL, Ø9.5 ft | (52, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV6 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 70) | new | estimate | TBD | TBD | TBD |  |
| OFV7 | fv120 | 120 BBL, Ø9.5 ft | (6, 81.5) | new | estimate | TBD | TBD | TBD |  |
| OFV8 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 81.5) | new | estimate | TBD | TBD | TBD |  |
| OBT1 | fv120 | 120 BBL, Ø9.5 ft | (29, 81.5) | new | estimate | TBD | TBD | TBD |  |
| OBT2 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 81.5) | new | estimate | TBD | TBD | TBD |  |
| OBT3 | fv120 | 120 BBL, Ø9.5 ft | (52, 81.5) | new | estimate | TBD | TBD | TBD |  |
| OBT4 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 81.5) | new | estimate | TBD | TBD | TBD |  |
| chiller_new | chiller | 8x4 ft | (75, 10) | new | assumed | TBD | TBD | TBD | New chiller |
| panel_new | panel | 3x1 ft | (75, 20) | new | assumed | TBD | TBD | TBD | New 200-400A panel |
| manifold | manifold | 14x3 ft | (29, 57) | new | assumed | TBD | TBD | TBD | Manifold (outdoor, under canopy) |

## Auto checks
- none
