# Phase 1 / E - Bump-out with real equipment sizes, fitted around panel + column

Plan: `p1-e-bumpout-fit` (extends `baseline`)

## Notes
- Equipment in the prior brewery's order, south to north: south (beer) manifold 8x2, CIP skid 7x4, north (CIP/hop) manifold 4x2, hop skid 6x3.
- Wall cuts avoid the canning sub panel (Y 10-12) and the building column (Y 25-25.7), so there are three openings: hop skid north of the panel; CIP skid + north manifold between panel and column; south manifold south of the column.
- The south opening stops ~3 ft short of the CO2 vaporizer. One continuous ~4.5 ft deep lean-to outside covers all three openings (~35 ft long).
- Pad as in D (south edge flush with the building, ~8.5 ft off the wall for CO2 clearance). Its center aisle lands on the south manifold and the CIP row gap on the north manifold, so the pipe runs are straight across a ~4 ft pipe bridge.
- Manifolds sit flush against the lean-to's west (outside) wall, per Bill. About 2.5 ft of open floor stays between them and the building wall line.
- Operators work from inside behind the canning line (2 ft strip, narrows to ~1 ft at the column).

## Changes vs baseline
- MOVE ro: (23.7, -18.5) -> (23.5, -22.6)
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
- ADD chiller_new (New chiller GD-50H 17.9x3.75)
- ADD panel_new (New panel (or SES spaces?))
- ADD v_new_iso (Isolation valves (S+R))
- ADD v_cross (Crossover valves)
- ADD arch_parking (Parking stalls per arch draft (approx))
- ADD leanto (Lean-to ~4.5 x 35)
- ADD open_n (Wall cut)
- ADD open_m (Wall cut)
- ADD open_s (Wall cut)
- ADD hop_skid (Hop skid 6x3)
- ADD manifold2 (N manifold 4x2)
- ADD cip_cart (CIP skid 7x4)
- ADD manifold1 (S manifold 8x2)
- ADD pipe_bridge (Pipe bridge ~4 ft)
- ADD work_strip (2 ft work strip)

## Equipment schedule
| ID | Type | Size / footprint | Position (ft) | Status | Confidence | Volts | Phase | FLA/MCA | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT1 | bt90 | 90 BBL BT, Ø8.2 ft | (25.1, 8.8) | existing | confirmed | TBD | TBD | TBD |  |
| BT2 | bt60 | 60 BBL BT, Ø6.8 ft | (33.2, 8.9) | existing | confirmed | TBD | TBD | TBD |  |
| FV4 | fv60 | 60 BBL, Ø5.8 ft | (40.1, 8.9) | existing | estimate | TBD | TBD | TBD |  |
| grist | grist | Malt grist, Ø8.0 ft | (47.6, 11.3) | existing | confirmed | TBD | TBD | TBD |  |
| FV10 | fv120 | 120 BBL, Ø8.33 ft | (55.7, 22.5) | existing | estimate | TBD | TBD | TBD |  |
| FV3 | fv60 | 60 BBL, Ø5.8 ft | (63.5, 22.5) | existing | confirmed | TBD | TBD | TBD |  |
| FV2 | fv60 | 60 BBL, Ø5.8 ft | (69.9, 22.8) | existing | confirmed | TBD | TBD | TBD |  |
| FV1 | fv60 | 60 BBL, Ø5.8 ft | (76.3, 22.8) | existing | confirmed | TBD | TBD | TBD |  |
| FV8 | fv100 | 100 BBL, Ø7.1 ft | (54.85, 33) | existing | confirmed | TBD | TBD | TBD |  |
| FV7 | fv100 | 100 BBL, Ø7.1 ft | (62.55, 33) | existing | confirmed | TBD | TBD | TBD |  |
| FV6 | fv30 | 30 BBL, Ø5.4 ft | (69.4, 33.2) | existing | confirmed | TBD | TBD | TBD |  |
| FV5 | fv30 | 30 BBL, Ø5.4 ft | (75.4, 33.2) | existing | confirmed | TBD | TBD | TBD |  |
| FV9 | fv90 | 90 BBL, Ø7.6 ft | (33.5, 30.9) | existing | confirmed | TBD | TBD | TBD |  |
| BT3 | fv120 | 120 BBL, Ø8.33 ft | (25.8, 21.3) | existing | estimate | TBD | TBD | TBD |  |
| FV11 | fv60 | 60 BBL, Ø5.8 ft | (25.5, 29.5) | existing | estimate | TBD | TBD | TBD |  |
| HLT | liquor | HLT/CLT, Ø6.8 ft | (55.8, 43) | existing | confirmed | TBD | TBD | TBD | HLT/CLT |
| CLT | liquor | HLT/CLT, Ø6.8 ft | (63.3, 43) | existing | confirmed | TBD | TBD | TBD | HLT/CLT |
| brewhouse |  | 12x17.9 ft | (37.5, 27.5) | existing | confirmed | TBD | TBD | TBD | 30 BBL 3-vessel brewhouse |
| brewhouse2 |  | 8x9.2 ft | (29.5, 36.2) | existing | confirmed | TBD | TBD | TBD |  |
| boiler |  | 4x9 ft | (23.5, 35.4) | existing | confirmed | TBD | TBD | TBD | Boiler |
| wrapper |  | 6.7x9 ft | (16.2, 37.5) | existing | confirmed | TBD | TBD | TBD | Pallet wrapper |
| cl_depal |  | 9.04x6.54 ft | (11.9, 1) | existing | confirmed | TBD | TBD | TBD | CAN-I-BUS depal (mid/high trim?) |
| cl_overhead |  | 7.4x0.6 ft | (4.5, 2.6) | existing | estimate | TBD | TBD | TBD | Single-file conveyor, overhead ~10 ft |
| cl_turn |  | 1.5x1.5 ft | (3, 2.3) | existing | estimate | TBD | TBD | TBD | 90 deg turn |
| cl_twist |  | 1.5x3.2 ft | (3, 3.8) | existing | estimate | TBD | TBD | TBD | Twist rinser (drop to filler) |
| cl_filler |  | 4x8 ft | (2, 7) | existing | estimate | TBD | TBD | TBD | Filler |
| cl_paktec |  | 2.4x7 ft | (2.8, 15) | existing | estimate | TBD | TBD | TBD | Conveyor + PakTech |
| cl_packout |  | 4x4 ft | (2, 28) | existing | estimate | TBD | TBD | TBD | Packout table |
| cl_pallet1 |  | 3.33x4 ft | (2, 32.5) | existing | estimate | TBD | TBD | TBD | Pallet (filled) |
| cl_pallet2 |  | 3.33x4 ft | (2, 37) | existing | estimate | TBD | TBD | TBD | Pallet (filled) |
| centrifuge |  | 6.6x5.8 ft | (11, 15) | new | confirmed | TBD | TBD | 21 kW + 4 kW (TBD) | Centrifuge (Brew 250) |
| subpanel_w |  | 0.8x2 ft | (0.2, 10) | existing | confirmed | TBD | TBD | TBD | Sub panel (canning/depal/cartoner) |
| column_w |  | 1x0.67 ft | (0, 25) | existing | confirmed | TBD | TBD | TBD | Bldg column |
| pallet_rack |  | 3.6x9.5 ft | (84, 11.3) | existing | confirmed | TBD | TBD | TBD | Rack |
| air_dryer |  | 3x2.5 ft | (39.5, 0.5) | existing | estimate | TBD | TBD | TBD | Air dryer |
| ro_filtration |  | 6.5x3 ft | (47, 0.5) | existing | estimate | TBD | TBD | TBD | RO/filtration |
| panels_inside |  | 9x1 ft | (70, 0.5) | existing | estimate | 480 / 208 | 3 | TBD | Interior panels (HA/LA/LB?) |
| chiller |  | 16.5x6.5 ft | (46.3, -16.1) | existing | confirmed | TBD | TBD | TBD | Glycol chiller (current) |
| swamp_cooler |  | 4x6 ft | (50.3, -6) | existing | confirmed | TBD | TBD | TBD | Swamp cooler |
| air_comp |  | 7.8x4.1 ft | (38.7, -4.1) | existing | confirmed | TBD | TBD | TBD | Air compressor encl. |
| ro |  | 8x8 ft | (23.5, -22.6) | move | confirmed | TBD | TBD | TBD | RO tank relocated (behind new chiller) |
| ext_panels |  | 8x2.1 ft | (72, -2.1) | existing | confirmed | 480 | 3 | 800 (SES, 2010) | Ext. elec panels / SES |
| xfmr_util |  | 7.1x6.3 ft | (67.8, -18.9) | existing | confirmed | TBD | TBD | TBD | Utility transformer |
| silo | grist | Grain silo, Ø9.3 ft | (102.1, -6.7) | existing | confirmed | TBD | TBD | TBD |  |
| co2_tank |  | 5.5x5.5 ft | (-5.5, 43.5) | existing | confirmed | TBD | TBD | TBD | Liquid CO2 tank (skid 5.5x5.5) |
| co2_vap |  | 4x4 ft | (-4, 38.5) | existing | confirmed | TBD | TBD | TBD | CO2 vaporizer 4x4 |
| OFV1 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 44.47) | new | confirmed | TBD | TBD | TBD |  |
| OFV2 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 34.63) | new | confirmed | TBD | TBD | TBD |  |
| OFV3 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 19.8) | new | confirmed | TBD | TBD | TBD |  |
| OFV4 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 9.97) | new | confirmed | TBD | TBD | TBD |  |
| OFV5 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 44.47) | new | confirmed | TBD | TBD | TBD |  |
| OFV6 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 34.63) | new | confirmed | TBD | TBD | TBD |  |
| OFV7 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 19.8) | new | confirmed | TBD | TBD | TBD |  |
| OFV8 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 9.97) | new | confirmed | TBD | TBD | TBD |  |
| OBT1 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 44.47) | new | confirmed | TBD | TBD | TBD |  |
| OBT2 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 34.63) | new | confirmed | TBD | TBD | TBD |  |
| OBT3 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 19.8) | new | confirmed | TBD | TBD | TBD |  |
| OBT4 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 9.97) | new | confirmed | TBD | TBD | TBD |  |
| chiller_new | chiller | 17.92x3.75 ft | (24.4, -13.35) | new | confirmed | 230 | 3 | MCA 214.8 / MOC 299.6 | New chiller GD-50H 17.9x3.75 |
| panel_new | panel | 3x1 ft | (68.5, -1) | new | assumed | TBD | TBD | TBD | New panel (or SES spaces?) |
| hop_skid |  | 3x6 ft | (-3, 3) | new | confirmed | TBD | TBD | TBD | Hop skid 6x3 |
| manifold2 | manifold | 2x4 ft | (-4.5, 12.5) | new | confirmed | TBD | TBD | TBD | N manifold 4x2 |
| cip_cart |  | 4x7 ft | (-4, 17.3) | new | confirmed | TBD | TBD | TBD | CIP skid 7x4 |
| manifold1 | manifold | 2x8 ft | (-4.5, 26.5) | new | confirmed | TBD | TBD | TBD | S manifold 8x2 |

## Auto checks
- TIGHT: chiller to swamp_cooler clear gap 3.6 ft (< 4.0 ft wanted)
- TIGHT: chiller to chiller_new clear gap 4.0 ft (< 4.0 ft wanted)
- TIGHT: ro to chiller_new clear gap 1.3 ft (< 4.0 ft wanted)
- SETBACK: cellar_pad to property line: 19.1 ft (closest pad corner)
- SETBACK: cellar_pad to outer dashed line: 8.7 ft (closest pad corner)
- SETBACK: cellar_pad to inner dashed line (assumed setback): 4.0 ft (closest pad corner)
