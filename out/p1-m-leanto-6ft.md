# Phase 1 / M - 6 ft deep lean-to with the centrifuge at the north end, hop skid at the south end

Plan: `p1-m-leanto-6ft` (extends `baseline`)

## Notes
- Same pad as G/H/I. The lean-to is now ~6 ft deep and runs ~3 ft further south (~36 ft long), leaving a ~2.5 ft pipe bridge to the pad.
- Order along the wall, north to south: centrifuge (in the old hop skid spot), N manifold, CIP cart, S manifold, automation panel, then the hop skid turned 90 deg.
- Manifolds, cart and panel sit flush on the lean-to's west wall. That leaves a ~2 ft aisle inside the lean-to along the building wall.
- The hop lines run south along the pipe bridge to reach the hop skid at the south end.
- The lean-to's south end is ~2 ft from the CO2 vaporizer. That's under the 3 ft clearance target, so check what the CO2 supplier requires.
- Self-supporting. A high-side beam just outside the existing wall sits on posts behind the sub panel and the column, plus one at each end. Only flashing ties into the siding.

## Changes vs baseline
- MOVE centrifuge: (11, 15) -> (-5.9, 2.2)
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
- ADD leanto (Lean-to ~6 x 36)
- ADD open_n (Wall cut)
- ADD open_m (Wall cut)
- ADD open_s (Wall cut)
- ADD hop_skid (Hop skid 6x3 (turned))
- ADD manifold2 (N manifold 4x2)
- ADD cip_cart (CIP cart 7x4)
- ADD manifold1 (S manifold 8x2)
- ADD pipe_bridge (Pipe bridge ~2.5 ft)
- ADD work_strip (2 ft work strip)
- ADD plc_panel (Automation panel 3x2)
- ADD aisle_lt (2 ft aisle)
- ADD post_nw ()
- ADD post_sub (Post (behind sub panel))
- ADD post_col (Post (behind column))
- ADD post_s ()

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
| cl_turn |  | 3.5x3.5 ft | (2, 2) | existing | estimate | TBD | TBD | TBD | 90 deg turn, ~3.5 ft radius |
| cl_twist |  | 1.5x10 ft | (3, 5.5) | existing | estimate | TBD | TBD | TBD | Twist rinser (drops ~10 ft to filler) |
| cl_filler |  | 4x8 ft | (2, 15.5) | existing | estimate | TBD | TBD | TBD | Filler |
| cl_paktec |  | 2.4x7 ft | (2.8, 23.5) | existing | estimate | TBD | TBD | TBD | Conveyor + PakTech |
| cl_packout |  | 4x4 ft | (2, 36.5) | existing | estimate | TBD | TBD | TBD | Packout table |
| centrifuge |  | 5.8x6.6 ft | (-5.9, 2.2) | move | confirmed | TBD | TBD | 21 kW + 4 kW (TBD) | Centrifuge (Brew 250) |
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
| OFV1 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OFV2 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OFV3 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OFV4 | ofv120 | 120 BBL, Ø8.33 ft | (-34.33, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| OFV5 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OFV6 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OFV7 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OFV8 | ofv120 | 120 BBL, Ø8.33 ft | (-24.5, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| OBT1 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 42.58) | new | confirmed | TBD | TBD | TBD |  |
| OBT2 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 32.74) | new | confirmed | TBD | TBD | TBD |  |
| OBT3 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 17.91) | new | confirmed | TBD | TBD | TBD |  |
| OBT4 | ofv120 | 120 BBL, Ø8.33 ft | (-14.67, 8.08) | new | confirmed | TBD | TBD | TBD |  |
| chiller_new | chiller | 17.92x3.75 ft | (24.4, -13.35) | new | confirmed | 230 | 3 | MCA 214.8 / MOC 299.6 | New chiller GD-50H 17.9x3.75 |
| panel_new | panel | 3x1 ft | (68.5, -1) | new | assumed | TBD | TBD | TBD | New panel (or SES spaces?) |
| hop_skid |  | 6x3 ft | (-6, 33) | new | estimate | TBD | TBD | TBD | Hop skid 6x3 (turned) |
| manifold2 | manifold | 2x4 ft | (-6, 10.99) | new | confirmed | TBD | TBD | TBD | N manifold 4x2 |
| cip_cart |  | 4x7 ft | (-6, 14.66) | new | estimate | TBD | TBD | TBD | CIP cart 7x4 |
| manifold1 | manifold | 2x8 ft | (-6, 21.33) | new | confirmed | TBD | TBD | TBD | S manifold 8x2 |
| plc_panel |  | 2x3 ft | (-6, 29.8) | new | estimate | TBD | TBD | TBD | Automation panel 3x2 |
| post_nw |  | 0.5x0.5 ft | (-0.5, 0.5) | new | confirmed | TBD | TBD | TBD |  |
| post_sub |  | 0.5x0.5 ft | (-0.5, 10.75) | new | confirmed | TBD | TBD | TBD | Post (behind sub panel) |
| post_col |  | 0.5x0.5 ft | (-0.5, 25.1) | new | confirmed | TBD | TBD | TBD | Post (behind column) |
| post_s |  | 0.5x0.5 ft | (-0.5, 36) | new | confirmed | TBD | TBD | TBD |  |

## Auto checks
- TIGHT: chiller to swamp_cooler clear gap 3.6 ft (< 4.0 ft wanted)
- TIGHT: chiller to chiller_new clear gap 4.0 ft (< 4.0 ft wanted)
- TIGHT: ro to chiller_new clear gap 1.3 ft (< 4.0 ft wanted)
- TIGHT: co2_vap to hop_skid clear gap 2.5 ft (< 3.0 ft wanted)
- TIGHT: co2_vap to post_s clear gap 2.0 ft (< 3.0 ft wanted)
- OVERLAP: manifold2 and cip_cart overlap by 0.3 ft
- OVERLAP: cip_cart and manifold1 overlap by 0.3 ft
- SETBACK: cellar_pad to property line: 19.4 ft (closest pad corner)
- SETBACK: cellar_pad to outer dashed line: 9.1 ft (closest pad corner)
- SETBACK: cellar_pad to inner dashed line (assumed setback): 4.3 ft (closest pad corner)
