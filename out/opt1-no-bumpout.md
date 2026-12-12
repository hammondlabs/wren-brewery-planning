# Option 1 - No bump-out, move canning line out 2 ft

Plan: `opt1-no-bumpout` (extends `baseline`)

## Pros
- Only option if we can't bump out.

## Cons
- Need to either move the CO2 tank or extend all cellar pipes ~6 ft to reach the manifolds.
- No additional space.
- Ability to use the CIP and centrifuge before the canning line moves may be limited.
- Sub panel may need to be moved to avoid interaction with the second manifold.

## Notes
- Pad is in the same spot as Option 2 (east edge ~6 ft off the west wall, centered N-S on Option 2's S manifold). The pipes cross a ~6 ft pipe bridge and enter through cored wall penetrations.
- Manifolds sit on the inside face of the west wall: N manifold (4x2) just south of the sub panel, S manifold (8x2) just north of the building column. Automation panel 3x2 south of the column.
- The beer aisle lands on the column, so the beer lines jog ~4.6 ft north on the bridge. The CIP lines jog ~1.2 ft south. Hop lines wrap the pad's north edge to the N manifold.
- Canning line shifted ~2 ft east (temporary) for a 2 ft work strip in front of the manifolds. CIP cart and hop skid sit on the floor and connect by hose until the canning line moves for good.

## Changes vs baseline
- MOVE cl_turn: (2, 2) -> (4, 2)
- MOVE cl_twist: (3, 5.5) -> (5, 5.5)
- MOVE cl_filler: (2, 15.5) -> (4, 15.5)
- MOVE cl_paktec: (2.8, 23.5) -> (4.8, 23.5)
- MOVE cl_swap: (2, 30.5) -> (4, 30.5)
- MOVE cl_packout: (2, 36.5) -> (4, 36.5)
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
- ADD manifold2 (N manifold 4x2)
- ADD manifold1 (S manifold 8x2)
- ADD plc_panel (Automation panel 3x2)
- ADD work_strip (2 ft work strip)
- ADD cip_cart (CIP cart (temp, hoses))
- ADD hop_skid (Hop skid (temp, hoses))
- ADD pipe_bridge (Pipe bridge ~6 ft)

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
| cl_depal |  | 6x4.25 ft | (15, 1) | existing | confirmed | TBD | TBD | TBD | CAN-I-BUS depal (base trim) |
| cl_overhead |  | 9.5x0.6 ft | (5.5, 2.6) | existing | estimate | TBD | TBD | TBD | Single-file conveyor, overhead ~10 ft |
| cl_turn |  | 3.5x3.5 ft | (4, 2) | move | estimate | TBD | TBD | TBD | 90 deg turn, ~3.5 ft radius |
| cl_twist |  | 1.5x10 ft | (5, 5.5) | move | estimate | TBD | TBD | TBD | Twist rinser (drops ~10 ft to filler) |
| cl_filler |  | 4x8 ft | (4, 15.5) | move | estimate | TBD | TBD | TBD | Filler |
| cl_paktec |  | 2.4x7 ft | (4.8, 23.5) | move | estimate | TBD | TBD | TBD | Conveyor + PakTech |
| cl_packout |  | 4x4 ft | (4, 36.5) | move | estimate | TBD | TBD | TBD | Packout table |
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
| OFV1 | ofv120 | 120 BBL, Ø8.33 ft | (-31.83, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OFV2 | ofv120 | 120 BBL, Ø8.33 ft | (-31.83, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OFV3 | ofv120 | 120 BBL, Ø8.33 ft | (-31.83, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OFV4 | ofv120 | 120 BBL, Ø8.33 ft | (-31.83, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| OFV5 | ofv120 | 120 BBL, Ø8.33 ft | (-22, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OFV6 | ofv120 | 120 BBL, Ø8.33 ft | (-22, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OFV7 | ofv120 | 120 BBL, Ø8.33 ft | (-22, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OFV8 | ofv120 | 120 BBL, Ø8.33 ft | (-22, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| OBT1 | ofv120 | 120 BBL, Ø8.33 ft | (-12.17, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OBT2 | ofv120 | 120 BBL, Ø8.33 ft | (-12.17, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OBT3 | ofv120 | 120 BBL, Ø8.33 ft | (-12.17, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OBT4 | ofv120 | 120 BBL, Ø8.33 ft | (-12.17, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| chiller_new | chiller | 17.92x3.75 ft | (24.4, -13.35) | new | confirmed | 230 | 3 | MCA 214.8 / MOC 299.6 | New chiller GD-50H 17.9x3.75 |
| panel_new | panel | 3x1 ft | (68.5, -1) | new | assumed | TBD | TBD | TBD | New panel (or SES spaces?) |
| manifold2 | manifold | 2x4 ft | (0, 12.2) | new | confirmed | TBD | TBD | TBD | N manifold 4x2 |
| manifold1 | manifold | 2x8 ft | (0, 16.75) | new | confirmed | TBD | TBD | TBD | S manifold 8x2 |
| plc_panel |  | 2x3 ft | (0, 26.2) | new | estimate | TBD | TBD | TBD | Automation panel 3x2 |
| cip_cart |  | 4x7 ft | (10, 33) | new | estimate | TBD | TBD | TBD | CIP cart (temp, hoses) |
| hop_skid |  | 3x6 ft | (10.5, 25.5) | new | estimate | TBD | TBD | TBD | Hop skid (temp, hoses) |

## Auto checks
- TIGHT: chiller to swamp_cooler clear gap 3.6 ft (< 4.0 ft wanted)
- TIGHT: chiller to chiller_new clear gap 4.0 ft (< 4.0 ft wanted)
- TIGHT: ro to chiller_new clear gap 1.3 ft (< 4.0 ft wanted)
- TIGHT: co2_tank to OBT1 clear gap 2.6 ft (< 3.0 ft wanted)
- TIGHT: cellar_pad to co2_tank clear gap 0.5 ft (< 3.0 ft wanted)
- TIGHT: cellar_pad to co2_vap clear gap 2.0 ft (< 3.0 ft wanted)
- SETBACK: cellar_pad to property line: 21.9 ft (closest pad corner)
- SETBACK: cellar_pad to outer dashed line: 11.5 ft (closest pad corner)
- SETBACK: cellar_pad to inner dashed line (assumed setback): 6.8 ft (closest pad corner)
