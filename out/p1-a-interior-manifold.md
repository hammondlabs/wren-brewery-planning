# Phase 1 / A - Manifold inside, along south wall

Plan: `p1-a-interior-manifold` (extends `baseline`)

## Notes
- Siting is a placeholder (south wall) until we pick the cellar side; see auto checks for conflicts with current equipment.
- Manifold sits inside the existing south wall; product lines penetrate the wall to the pad.
- Canning line must relocate BEFORE the cellar can go live (production disruption).

## Changes vs baseline
- MOVE ro: (23.7, -18.5) -> (10, -34)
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
- ADD chiller_new (New chiller (assumed same size as current))
- ADD panel_new (New panel (or SES spaces?))
- ADD manifold (Manifold (inside))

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
| ro |  | 8x8 ft | (10, -34) | move | confirmed | TBD | TBD | TBD | RO tank relocated (destination TBD) |
| ext_panels |  | 13x2.1 ft | (67, -2.1) | existing | confirmed | 480 | 3 | 800 (SES, 2010) | Ext. elec panels / SES |
| xfmr_util |  | 7.1x6.3 ft | (67.8, -18.9) | existing | confirmed | TBD | TBD | TBD | Utility transformer |
| silo | grist | Grain silo, Ø9.3 ft | (102.1, -6.7) | existing | confirmed | TBD | TBD | TBD |  |
| OFV1 | fv120 | 120 BBL, Ø8.5 ft | (6, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV2 | fv120 | 120 BBL, Ø8.5 ft | (17.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV3 | fv120 | 120 BBL, Ø8.5 ft | (29, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV4 | fv120 | 120 BBL, Ø8.5 ft | (40.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV5 | fv120 | 120 BBL, Ø8.5 ft | (52, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV6 | fv120 | 120 BBL, Ø8.5 ft | (63.5, 63) | new | estimate | TBD | TBD | TBD |  |
| OFV7 | fv120 | 120 BBL, Ø8.5 ft | (6, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OFV8 | fv120 | 120 BBL, Ø8.5 ft | (17.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT1 | fv120 | 120 BBL, Ø8.5 ft | (29, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT2 | fv120 | 120 BBL, Ø8.5 ft | (40.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT3 | fv120 | 120 BBL, Ø8.5 ft | (52, 74.5) | new | estimate | TBD | TBD | TBD |  |
| OBT4 | fv120 | 120 BBL, Ø8.5 ft | (63.5, 74.5) | new | estimate | TBD | TBD | TBD |  |
| chiller_new | chiller | 16.5x6.5 ft | (25.5, -18.1) | new | assumed | TBD | TBD | TBD | New chiller (assumed same size as current) |
| panel_new | panel | 3x1 ft | (84, -2.5) | new | assumed | TBD | TBD | TBD | New panel (or SES spaces?) |
| manifold | manifold | 14x3 ft | (30, 45.5) | new | assumed | TBD | TBD | TBD | Manifold (inside) |

## Auto checks
- TIGHT: BT1 to BT2 clear gap 0.1 ft (< 0.5 ft wanted)
- OVERLAP: FV4 and grist overlap by 1.1 ft
- OVERLAP: FV10 and FV3 overlap by 1.2 ft
- TIGHT: FV3 to FV2 clear gap 0.1 ft (< 0.5 ft wanted)
- OVERLAP: FV2 and FV1 overlap by 0.0 ft
- TIGHT: FV8 to FV7 clear gap 0.2 ft (< 0.5 ft wanted)
- TIGHT: FV7 to FV6 clear gap 0.3 ft (< 0.5 ft wanted)
- TIGHT: FV6 to FV5 clear gap 0.3 ft (< 0.5 ft wanted)
- TIGHT: brewhouse to manifold clear gap 0.1 ft (< 4.0 ft wanted)
- TIGHT: brewhouse2 to manifold clear gap 0.1 ft (< 4.0 ft wanted)
- TIGHT: boiler to manifold clear gap 2.7 ft (< 4.0 ft wanted)
- TIGHT: chiller to swamp_cooler clear gap 3.8 ft (< 4.0 ft wanted)
