# Wren House Prescott - facility plan as code

Layouts live as plain-text data (YAML, real dimensions in feet). A script turns them into
drawings, so every option is a small, reviewable text diff and git keeps the history.

```
data/catalog.yaml          equipment types: tank diameters, footprints, clearances
plans/baseline.yaml        the building as it is today (shell from 2010 permit set + current tanks)
docs/existing-conditions.md what was pulled from the 2010 drawings, and what to verify
docs/phase1-decisions.md    Phase 1 decisions, equipment notes, code notes, open questions
plans/options/*.yaml       each option = baseline + changes (add / move / remove)
plans/options/_*.yaml      shared chunks included by several options (e.g. Phase 1 scope)
plans/options/archive/      superseded Phase 1 working options (A-O); not rendered by default
tools/render.py            renders everything into out/
out/                       generated: <plan>.svg/.png drawing, .dxf (CAD/SketchUp import), .md schedule + diff + checks
```

## Workflow
1. `pip install pyyaml cairosvg ezdxf` (cairosvg/ezdxf optional: PNG and DXF output)
2. Edit YAML -> `python3 tools/render.py` -> open `out/index.html`.
3. Try an idea: copy an option file (or make a git branch), change positions, render, compare.
4. Decide: promote the winner into `baseline.yaml` (or a `phase1.yaml`), tag it (`git tag phase1-decided`), start the next phase from there.

## Conventions
- Origin = NW outside corner of the building. x east, y south, north is up (matches the 2010 permit drawings).
- `status`: existing | new | move | remove (drawn black / blue / orange / red).
- `confidence`: confirmed | estimate | assumed. Anything not confirmed draws dashed with a `?`.
- A `group` (the outdoor cellar) moves as one unit: change its `at`. Its internal layout is fixed.
- Auto checks flag overlaps and gaps under the wanted clearance (2 ft tank-to-tank, catalog clearances for equipment).
- Electrical columns in the schedule read `volts`/`phase`/`amps` from each item; fill them in to build the load schedule.

Drawings are rough planning sketches, not for construction. The architect owns pad, structure and permit design.
