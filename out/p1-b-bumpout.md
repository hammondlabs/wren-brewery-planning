# Phase 1 / B - Bump-out lean-to on the west wall houses both manifolds

Plan: `p1-b-bumpout` (extends `baseline`)

## Notes
- Lean-to (~12 x 25 ft) off the west wall; manifolds, CIP cart and dry hop skid live in it. Pad shifts 12 ft west.
- Canning line stays running during the transition: only pipe penetrations through the existing wall, routed high over the line.
- When the canning line moves later, the wall section can open up fully.
- Needs architect/structural review of the wall cut in the 22-27 ft metal shell, and pad + lean-to vs. west setback.

## Changes vs baseline
- MOVE ro: (23.7, -18.5) -> (4, -34)
- ADD cellar_pad (Cellar pad 31'-6" x 45'-10" (architect designs))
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
- ADD chiller_new (New chiller (assumed same size as current))
- ADD panel_new (New panel (or SES spaces?))
- ADD leanto (Lean-to ~12x25 (TBD))
- ADD manifold1 (Manifold 1 beer)
- ADD manifold2 (Manifold 2 CIP/hop)
- ADD aisle_m (4 ft aisle)
- ADD cip_cart (CIP cart)
- ADD hop_skid (Dry hop skid)

## Equipment schedule
| ID | Type | Size / footprint | Position (ft) | Status | Confidence | Volts | Phase | FLA/MCA | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT1 | bt90 | 90 BBL BT, Ø8.2 ft | (25.1, 8.8) | existing | confirmed | TBD | TBD | TBD |  |
| BT2 | bt60 | 60 BBL BT, Ø6.8 ft | (32.7, 8.9) | existing | confirmed | TBD | TBD | TBD |  |
| FV4 | fv60 | 60 BBL, Ø5.8 ft | (39.8, 8.9) | existing | estimate | TBD | TBD | TBD |  |
| grist | grist | Malt grist, Ø8.0 ft | (45.1, 11.3) | existing | confirmed | TBD | TBD | TBD |  |
| FV10 | fv120 | 120 BBL, Ø8.5 ft | (58, 22.5) | existing | estimate | TBD | TBD | TBD |  |
| FV3 | fv60 | 60 BBL, Ø5.8 ft | (64, 22.5) | existing | confirmed | TBD | TBD | TBD |  |
| FV2 | fv60 | 60 BBL, Ø5.8 ft | (69.9, 22.8) | existing | confirmed | TBD | TBD | TBD |  |
| FV1 | fv60 | 60 BBL, Ø5.8 ft | (75.7, 22.8) | existing | confirmed | TBD | TBD | TBD |  |
| FV8 | fv30 | 30 BBL, Ø5.4 ft | (56.8, 33.1) | existing | estimate | TBD | TBD | TBD |  |
| FV7 | fv100 | 100 BBL, Ø7.1 ft | (63.2, 32.7) | existing | estimate | TBD | TBD | TBD |  |
| FV6 | fv30 | 30 BBL, Ø5.4 ft | (69.7, 33.2) | existing | confirmed | TBD | TBD | TBD |  |
| FV5 | fv30 | 30 BBL, Ø5.4 ft | (75.4, 33.2) | existing | confirmed | TBD | TBD | TBD |  |
| FV9 | fv90 | 90 BBL, Ø7.6 ft | (33.5, 30.9) | existing | confirmed | TBD | TBD | TBD |  |
| BT3 | fv120 | 120 BBL, Ø8.5 ft | (25.8, 21.3) | existing | estimate | TBD | TBD | TBD |  |
| FV11 | fv60 | 60 BBL, Ø5.8 ft | (25.5, 29.5) | existing | estimate | TBD | TBD | TBD |  |
| HLT | liquor | HLT/CLT, Ø6.8 ft | (55.8, 43) | existing | confirmed | TBD | TBD | TBD | HLT/CLT |
| CLT | liquor | HLT/CLT, Ø6.8 ft | (63.1, 43) | existing | confirmed | TBD | TBD | TBD | HLT/CLT |
| brewhouse |  | 12x17.9 ft | (37.5, 27.5) | existing | confirmed | TBD | TBD | TBD | 30 BBL 3-vessel brewhouse |
| brewhouse2 |  | 8x9.2 ft | (29.5, 36.2) | existing | confirmed | TBD | TBD | TBD |  |
| boiler |  | 4x9 ft | (23.5, 35.4) | existing | confirmed | TBD | TBD | TBD | Boiler |
| wrapper |  | 6.7x9 ft | (16.2, 37.5) | existing | confirmed | TBD | TBD | TBD | Pallet wrapper |
| can_north |  | 17x4.5 ft | (4, 1) | existing | confirmed | TBD | TBD | TBD | Depal + conveyor (over cold box door) |
| can_west |  | 6x26 ft | (1, 6) | existing | confirmed | TBD | TBD | TBD | Rinse>filler>PakTech>packout |
| pallet_rack |  | 3.6x9.5 ft | (84, 11.3) | existing | confirmed | TBD | TBD | TBD | Rack |
| air_dryer |  | 3x2.5 ft | (39.5, 0.5) | existing | estimate | TBD | TBD | TBD | Air dryer |
| ro_filtration |  | 6.5x3 ft | (47, 0.5) | existing | estimate | TBD | TBD | TBD | RO/filtration |
| panels_inside |  | 9x1 ft | (70, 0.5) | existing | estimate | 480 / 208 | 3 | TBD | Interior panels (HA/LA/LB?) |
| chiller |  | 16.5x6.5 ft | (46.3, -18.1) | existing | confirmed | TBD | TBD | TBD | Glycol chiller (current) |
| swamp_cooler |  | 4.2x7.8 ft | (50.3, -7.8) | existing | confirmed | TBD | TBD | TBD | Swamp cooler |
| air_comp |  | 7.8x4.1 ft | (38.7, -4.1) | existing | confirmed | TBD | TBD | TBD | Air compressor encl. |
| ro |  | 8x8 ft | (4, -34) | move | confirmed | TBD | TBD | TBD | RO tank relocated (destination TBD) |
| ext_panels |  | 13x2.1 ft | (67, -2.1) | existing | confirmed | 480 | 3 | 800 (SES, 2010) | Ext. elec panels / SES |
| xfmr_util |  | 7.1x6.3 ft | (67.8, -18.9) | existing | confirmed | TBD | TBD | TBD | Utility transformer |
| silo | grist | Grain silo, Ø9.3 ft | (102.1, -6.7) | existing | confirmed | TBD | TBD | TBD |  |
| OFV1 | ofv120 | 120 BBL, Ø8.33 ft | (-37.83, 42.17) | new | confirmed | TBD | TBD | TBD |  |
| OFV2 | ofv120 | 120 BBL, Ø8.33 ft | (-37.83, 32.33) | new | confirmed | TBD | TBD | TBD |  |
| OFV3 | ofv120 | 120 BBL, Ø8.33 ft | (-37.83, 17.5) | new | confirmed | TBD | TBD | TBD |  |
| OFV4 | ofv120 | 120 BBL, Ø8.33 ft | (-37.83, 7.67) | new | confirmed | TBD | TBD | TBD |  |
| OFV5 | ofv120 | 120 BBL, Ø8.33 ft | (-28, 42.17) | new | confirmed | TBD | TBD | TBD |  |
| OFV6 | ofv120 | 120 BBL, Ø8.33 ft | (-28, 32.33) | new | confirmed | TBD | TBD | TBD |  |
| OFV7 | ofv120 | 120 BBL, Ø8.33 ft | (-28, 17.5) | new | confirmed | TBD | TBD | TBD |  |
| OFV8 | ofv120 | 120 BBL, Ø8.33 ft | (-28, 7.67) | new | confirmed | TBD | TBD | TBD |  |
| OBT1 | ofv120 | 120 BBL, Ø8.33 ft | (-18.17, 42.17) | new | confirmed | TBD | TBD | TBD |  |
| OBT2 | ofv120 | 120 BBL, Ø8.33 ft | (-18.17, 32.33) | new | confirmed | TBD | TBD | TBD |  |
| OBT3 | ofv120 | 120 BBL, Ø8.33 ft | (-18.17, 17.5) | new | confirmed | TBD | TBD | TBD |  |
| OBT4 | ofv120 | 120 BBL, Ø8.33 ft | (-18.17, 7.67) | new | confirmed | TBD | TBD | TBD |  |
| chiller_new | chiller | 16.5x6.5 ft | (25.5, -18.1) | new | assumed | TBD | TBD | TBD | New chiller (assumed same size as current) |
| panel_new | panel | 3x1 ft | (84, -2.5) | new | assumed | TBD | TBD | TBD | New panel (or SES spaces?) |
| manifold1 | manifold | 3x8 ft | (-11.5, 21) | new | assumed | TBD | TBD | TBD | Manifold 1 beer |
| manifold2 | manifold | 3x8 ft | (-11.5, 8.6) | new | assumed | TBD | TBD | TBD | Manifold 2 CIP/hop |
| cip_cart |  | 3x4.5 ft | (-4, 6) | new | assumed | TBD | TBD | TBD | CIP cart |
| hop_skid |  | 4x4.5 ft | (-4.5, 12) | new | assumed | TBD | TBD | TBD | Dry hop skid |

## Auto checks
- TIGHT: BT1 to BT2 clear gap 0.1 ft (< 0.5 ft wanted)
- OVERLAP: FV4 and grist overlap by 1.1 ft
- OVERLAP: FV10 and FV3 overlap by 1.2 ft
- TIGHT: FV3 to FV2 clear gap 0.1 ft (< 0.5 ft wanted)
- OVERLAP: FV2 and FV1 overlap by 0.0 ft
- TIGHT: FV8 to FV7 clear gap 0.2 ft (< 0.5 ft wanted)
- TIGHT: FV7 to FV6 clear gap 0.3 ft (< 0.5 ft wanted)
- TIGHT: FV6 to FV5 clear gap 0.3 ft (< 0.5 ft wanted)
- TIGHT: chiller to swamp_cooler clear gap 3.8 ft (< 4.0 ft wanted)
