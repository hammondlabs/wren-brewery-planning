# Existing building + current interior tanks (as-is)

Plan: `baseline`

## Notes
- Building shell, rooms, doors, services and slab drains from the 2010-11 permit set (S2.0, A-2.2.1, A-5.2.1, M-2.1.2, P-2.1.1, E-3, site grading). Scanned sheets: positions +/- 1-2 ft.
- Things marked 'per 2010 plans' may have changed since. Verify in the field.
- Interior tanks are from Bill's Dec 2026 sketch, ROUGH. Placed assuming sketch top = north and BT1 near the NW corner: confirm.
- Coordinates: feet. Origin = NW outside corner of building. x east, y south (north is up).
- Elec service per E-3: 800A 277/480V 3ph 4W SES. Feeders 150/3 (to 112.5 kVA xfmr, panels LA/LB 208/120V), 200/3 (panel HA 480V), plus 400/3 and 200/3 SPACES. 2010 code load ~238A @480V.
- Drawings show eave 22 ft, roof ~26'-10" (single slope). Bill reports ~28 ft: verify.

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
| ro | ro_tank | 6x6 ft | (48, -8) | existing | assumed | TBD | TBD | TBD | RO? |

## Auto checks
- TIGHT: chiller_existing to ses clear gap 3.5 ft (< 4.0 ft wanted)
- TIGHT: chiller_existing to ro clear gap 2.0 ft (< 4.0 ft wanted)
