# Phase 1 / A - Manifold inside, along south wall

Plan: `p1-a-interior-manifold` (extends `baseline`)

## Notes
- Manifold sits inside the existing south wall; product lines penetrate the wall to the pad.
- Canning line must relocate BEFORE the cellar can go live (production disruption).

## Changes vs baseline
- MOVE ro: (48, -8) -> (28, -8)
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
- ADD panel_new (New panel)
- ADD manifold (Manifold (inside))

## Equipment schedule
| ID | Type | Size / footprint | Position (ft) | Status | Confidence | Volts | Phase | FLA/MCA | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT1 | fv90 | 90 BBL, Ø8.5 ft | (6, 7) | existing | estimate | TBD | TBD | TBD |  |
| BT2 | fv60 | 60 BBL, Ø7.5 ft | (17, 7) | existing | estimate | TBD | TBD | TBD |  |
| FV4 | fv60 | 60 BBL, Ø7.5 ft | (28, 7) | existing | estimate | TBD | TBD | TBD |  |
| FV10 | fv120 | 120 BBL, Ø9.5 ft | (28, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV3 | fv60 | 60 BBL, Ø7.5 ft | (39, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV2 | fv60 | 60 BBL, Ø7.5 ft | (50, 18) | existing | estimate | TBD | TBD | TBD |  |
| FV1 | fv60 | 60 BBL, Ø7.5 ft | (61, 18) | existing | estimate | TBD | TBD | TBD |  |
| BT3 | fv120 | 120 BBL, Ø9.5 ft | (6, 29) | existing | estimate | TBD | TBD | TBD |  |
| FV9 | fv90 | 90 BBL, Ø8.5 ft | (17, 29) | existing | estimate | TBD | TBD | TBD |  |
| FV11 | fv60 | 60 BBL, Ø7.5 ft | (6, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV8 | fv100 | 100 BBL, Ø9.0 ft | (28, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV7 | fv100 | 100 BBL, Ø9.0 ft | (39, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV6 | fv30 | 30 BBL, Ø6.0 ft | (50, 40) | existing | estimate | TBD | TBD | TBD |  |
| FV5 | fv30 | 30 BBL, Ø6.0 ft | (61, 40) | existing | estimate | TBD | TBD | TBD |  |
| chiller_existing | chiller | 9x4.5 ft | (56, -6.5) | existing | estimate | 480 | 3 | 58 MCA (2010) | Chiller (2010) |
| ses |  | 5x2 ft | (68.5, -4) | existing | estimate | 480 | 3 | 800 | SES 800A |
| xfmr_util |  | 3x3 ft | (79.5, -5) | existing | estimate | TBD | TBD | TBD | Xfmr |
| gas_meter |  | 1.5x1.5 ft | (88, -2.5) | existing | estimate | TBD | TBD | TBD | Gas meter |
| panel_HA | panel | 3x1 ft | (75, 0.5) | existing | estimate | 480 | 3 | 200 |  |
| panel_LA | panel | 3x1 ft | (78.5, 0.5) | existing | estimate | 208 | 3 | 350 + 200 | Panels HA/LA/LB |
| ro | ro_tank | 6x6 ft | (28, -8) | move | assumed | TBD | TBD | TBD | RO moved? |
| OFV1 | fv120 | 120 BBL, Ø9.5 ft | (6, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV2 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV3 | fv120 | 120 BBL, Ø9.5 ft | (29, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV4 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV5 | fv120 | 120 BBL, Ø9.5 ft | (52, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV6 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV7 | fv120 | 120 BBL, Ø9.5 ft | (6, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OFV8 | fv120 | 120 BBL, Ø9.5 ft | (17.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT1 | fv120 | 120 BBL, Ø9.5 ft | (29, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT2 | fv120 | 120 BBL, Ø9.5 ft | (40.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT3 | fv120 | 120 BBL, Ø9.5 ft | (52, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT4 | fv120 | 120 BBL, Ø9.5 ft | (63.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| chiller_new | chiller | 9x4.5 ft | (43, -6.5) | new | assumed | TBD | TBD | TBD | New chiller |
| panel_new | panel | 3x1 ft | (36, -2) | new | assumed | TBD | TBD | TBD | New panel |
| manifold | manifold | 14x3 ft | (30, 45.5) | new | assumed | TBD | TBD | TBD | Manifold (inside) |

## Auto checks
- TIGHT: FV8 to manifold clear gap 1.4 ft (< 4.0 ft wanted)
- TIGHT: FV7 to manifold clear gap 1.0 ft (< 4.0 ft wanted)
- TIGHT: chiller_existing to ses clear gap 3.5 ft (< 4.0 ft wanted)
- TIGHT: ro to panel_new clear gap 2.0 ft (< 3.0 ft wanted)
