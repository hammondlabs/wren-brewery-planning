# Phase 1 decisions and open questions (as of Dec 12, 2026)

This file records what was decided in the planning thread that isn't obvious from the YAML. Dimensions are in feet. The coordinates match the plans (origin at the NW outside building corner, x east, y south).

## The three viable options
Each sheet is titled and shows Bill's pros and cons: `out/opt1-*.png`, `out/opt2-*.png`, `out/opt3-*.png`.

| Option | File | Summary |
|---|---|---|
| 1 | `plans/options/opt1-no-bumpout.yaml` | No bump-out. The manifolds go inside the west wall and the canning line moves out 2 ft. The pad is ~6 ft off the wall, the same distance as Option 2, but positioned north so the CIP and beer lines run straight. The N manifold is north of the sub panel. |
| 2 | `plans/options/opt2-bumpout-centrifuge-north.yaml` | 6 ft x ~36 ft lean-to, with the centrifuge at the north end and the hop skid at the south. The pad sits entirely on today's asphalt. |
| 3 | `plans/options/opt3-bumpout-centrifuge-south.yaml` | 6 ft x ~33 ft lean-to, with the hop skid at the north end and the centrifuge at the south. This is the closest copy of the original install, and the outside piping is unchanged. The pad's NW corner runs ~4 ft north, off the asphalt. |

Rules shared by all options:
- The cellar group is fixed: 3x4 tanks of 120 BBL, 8'-4" OD, on a 31'-6" x 45'-10" pad, rotated 90 deg CCW from the prior install, with the brights facing the building.
- The pad is centered N-S on the S (beer) manifold.
- The manifolds sit flush against the lean-to's west wall, or against the building wall in Option 1.
- The order along the wall follows the prior brewery: N manifold, CIP cart, S manifold, with the automation panel (3x2) south of them.
- The architect and engineers design the pad and the lean-to. Bill gives them the manifold placement.

## Lean-to approach (Options 2 and 3)
- Self-supporting. A high-side beam sits on new posts behind the sub panel and behind the building column, with one more post at each end. The lean-to's roof is flashed and sealed to the existing siding, but it doesn't bear on it.
- Keep wall cuts clear of the end-wall bracing and the column. Keep them below the ~8 ft west-wall girt, which stays in place (see existing-conditions.md).
- Goal: the permit scope must not open the city's review of the existing 2010 building and operations. Prescott is on the 2024 I-codes, including the IEBC. Raise this at a pre-application meeting.

## Code notes
- "FF = 4996.40" on the 2010 sheets is the finished-floor **elevation**, not the floor area. The building is ~4,500 sf, plus the ~470 sf cold box.
- Sprinklers (2024 IBC 903.2): brewing beer (16% alcohol or less) is F-2, which has no area trigger. Beer storage is S-2, also with no trigger. F-1/S-1 trigger at a 12,000 sf fire area. A-2 (a taproom) triggers at a 5,000 sf fire area or 100 occupants. Additions are counted together with the existing fire area. So the ~5,000 sf line matters for a Phase 4 taproom, not Phase 1. Prescott's local fire code amendments were not checked; ask at pre-app.

## Equipment notes
- **New chiller:** G&D GD-50H-2C-RA. 230V/3ph, MCA 214.8 A, MOC 299.6 A, 500 gal, 2x25 HP. Footprint 45" x 215" x 102" H (G&D 2019 catalog). Its south edge lines up with the current chiller, with the RO tank NW of it (~1.3 ft gap). **Open:** "RA" suggests a remote air-cooled condenser, and its location is not yet drawn.
- **Glycol:** the new chiller's S/R runs south, jogs to the north wall west of the 10 ft rollup, then runs west along the wall over the cold box to the cellar. There are isolation valves on both chillers and a valved S/R crossover across the chiller tops, so each chiller can run its own loop or both can be bridged.
- **Electrical:** a new panel placeholder sits just west of the 8 ft wide SES. The 2010 SES had 400/3 and 200/3 spaces (see existing-conditions.md); check whether they are still open.
- **Alfa Laval Brew 250 centrifuge** (new, arriving the week of Dec 14): module ~6.6 x 5.8 ft, 6.7 ft H, ~4,850 lb, 21 kW + 4 kW solids pump. **Electrical details TBD** until it arrives. It sits temporarily next to the canning line. Its permanent spot is decided together with the canning line move.
- **CO2:** the liquid tank is on a 5.5x5.5 skid at the exterior SW corner, running 18 in past the 4 ft sidewalk. The vaporizer (4x4) is just north of it. **Open:** the clearance the CO2 supplier needs from the pad (0.6 ft in Options 1-2, ~2 ft in Option 3).

## Canning line (groups `canline_north` / `canline_west` in baseline.yaml)
In order: SKA Fab CAN-I-BUS depal (6x4.25, base trim assumed) -> single-file conveyor hung ~10 ft up across the cold box door -> 90 deg turn (3-4 ft radius) -> twist rinser dropping ~10 ft to the filler -> filler (ends 1-2 ft short of the column) -> conveyor + PakTech -> swap space (labeler / cartoner / nothing) -> packout table. Everything after the depal is a **placeholder size**. The line's permanent new location is TBD.

## Open questions
- Bill's tape measurements: north wall to the chiller, chiller to the fence, RO tank diameter, cold box size.
- CAN-I-BUS trim (base assumed), filler make/model and size, PakTech conveyor and packout table lengths.
- Remote condenser location for the new chiller.
- CO2 clearance to the pad.
- Chiller and centrifuge electrical, to build the load schedule and size the new panel.
- S manifold and CIP cart sizes may be a little large (the 0.3 ft overlap flagged in Options 2 and 3).
- The two unlabeled dashed lines inside the west property line (treated as an assumed setback).
- Eave height: the 2010 sheets say ~22 ft, Bill says ~28 ft.
