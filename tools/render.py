#!/usr/bin/env python3
"""Render brewery plan YAML files to SVG/PNG/DXF drawings plus a schedule & check report.

Usage:  python3 tools/render.py              # render every plan in plans/
        python3 tools/render.py plans/options/p1-b-bumpout.yaml
"""
import copy, datetime, html, math, subprocess, sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"
CATALOG = yaml.safe_load((ROOT / "data/catalog.yaml").read_text())

PX = 8          # pixels per foot in the SVG
MARGIN = 60     # px
STATUS_COLOR = {"existing": "#333", "new": "#1f6fd1", "move": "#e07b00", "remove": "#c62828"}
LINE_COLOR = {"glycol": "#00897b", "product": "#8e24aa", "cip": "#f9a825", "hop": "#2e7d32", "drain": "#6d4c41", "boundary": "#999"}


# ---------------------------------------------------------------- loading
def merge_items(base, over):
    idx = {it["id"]: i for i, it in enumerate(base)}
    for it in over:
        if it["id"] in idx:
            tgt = base[idx[it["id"]]]
            tgt.update(copy.deepcopy(it))
        else:
            idx[it["id"]] = len(base)
            base.append(copy.deepcopy(it))
    return base


def load_plan(path):
    path = Path(path)
    doc = yaml.safe_load(path.read_text())
    items, notes, removes = [], [], []
    if doc.get("extends"):
        parent = load_plan(ROOT / "plans" / f"{doc['extends']}.yaml")
        items = parent["items"]
    for inc in doc.get("include", []):
        inc_doc = yaml.safe_load((ROOT / "plans" / inc).read_text())
        merge_items(items, inc_doc.get("items", []))
    merge_items(items, doc.get("items", []))
    removes = doc.get("remove", [])
    for it in items:
        if it["id"] in removes:
            it["status"] = "remove"
    notes = doc.get("notes", [])
    view = doc.get("view") or (parent["view"] if doc.get("extends") else None)
    return {"view": view, "name": doc.get("name", path.stem), "title": doc.get("title", path.stem),
            "extends": doc.get("extends"), "notes": notes, "items": items, "source": path,
            "pros": doc.get("pros", []), "cons": doc.get("cons", [])}


def resolve(item, offset=(0, 0)):
    """Fill in catalog dims, absolute coordinates, defaults. Returns list of flat items."""
    it = copy.deepcopy(item)
    it.setdefault("status", "existing")
    ox, oy = offset
    kind = it["kind"]
    if kind == "tank":
        spec = CATALOG["tanks"][it["type"]]
        it.setdefault("d", spec["d"]); it.setdefault("size", spec["label"])
        it.setdefault("confidence", spec.get("confidence", "confirmed"))
        it["cx"], it["cy"] = it["at"][0] + ox, it["at"][1] + oy
        return [it]
    if kind == "box":
        spec = CATALOG["boxes"].get(it.get("type"), {})
        for k in ("w", "h", "clearance", "confidence"):
            if k in spec: it.setdefault(k, spec[k])
        it.setdefault("label", spec.get("label", it["id"]))
    if kind == "valve":
        it.setdefault("w", 1.0); it.setdefault("h", 1.0)
    if kind in ("box", "wall", "opening", "area", "door", "pad", "valve"):
        it["x"] += ox; it["y"] += oy
        it.setdefault("confidence", "confirmed")
        return [it]
    if kind in ("line", "surface"):
        it.setdefault("confidence", "confirmed")
        it["points"] = [[x + ox, y + oy] for x, y in it["points"]]
        return [it]
    if kind == "group":
        gx, gy = it["at"][0] + ox, it["at"][1] + oy
        kids = []
        for ch in it["items"]:
            ch = dict(ch); ch.setdefault("status", it["status"]); ch["group"] = it["id"]
            kids += resolve(ch, (gx, gy))
        if not it.get("pad", True):
            return kids
        kids_t = [k for k in kids if k["kind"] == "tank"]
        xs0 = [k["cx"] - k["d"] / 2 for k in kids_t]; xs1 = [k["cx"] + k["d"] / 2 for k in kids_t]
        ys0 = [k["cy"] - k["d"] / 2 for k in kids_t]; ys1 = [k["cy"] + k["d"] / 2 for k in kids_t]
        m = it.get("pad_margin", 0)
        pad = {"id": it["id"] + "_pad", "kind": "pad", "status": it["status"], "label": it.get("label", ""),
               "x": min(xs0) - m, "y": min(ys0) - m, "w": max(xs1) - min(xs0) + 2 * m,
               "h": max(ys1) - min(ys0) + 2 * m, "confidence": it.get("confidence", "confirmed")}
        return [pad] + kids
    raise ValueError(f"unknown kind {kind}")


def flatten(plan):
    out = []
    for it in plan["items"]:
        out += resolve(it)
    return out


# ---------------------------------------------------------------- geometry checks
def bbox(it):
    if it["kind"] == "tank":
        r = it["d"] / 2
        return it["cx"] - r, it["cy"] - r, it["cx"] + r, it["cy"] + r
    if "x" in it:
        return it["x"], it["y"], it["x"] + it["w"], it["y"] + it["h"]
    xs = [p[0] for p in it["points"]]; ys = [p[1] for p in it["points"]]
    return min(xs), min(ys), max(xs), max(ys)


def gap(a, b):
    """Clear distance between two equipment footprints (negative = overlap)."""
    if a["kind"] == "tank" and b["kind"] == "tank":
        return math.dist((a["cx"], a["cy"]), (b["cx"], b["cy"])) - (a["d"] + b["d"]) / 2
    if a["kind"] == "tank" or b["kind"] == "tank":
        t, r = (a, b) if a["kind"] == "tank" else (b, a)
        x0, y0, x1, y1 = bbox(r)
        dx = max(x0 - t["cx"], 0, t["cx"] - x1); dy = max(y0 - t["cy"], 0, t["cy"] - y1)
        return math.hypot(dx, dy) - t["d"] / 2
    ax0, ay0, ax1, ay1 = bbox(a); bx0, by0, bx1, by1 = bbox(b)
    dx = max(bx0 - ax1, ax0 - bx1); dy = max(by0 - ay1, ay0 - by1)
    if dx < 0 and dy < 0:
        return max(dx, dy)
    return math.hypot(max(dx, 0), max(dy, 0))


def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(ax + t * dx - px, ay + t * dy - py)


def setback_report(items):
    """Min distance from each pad corner to each named boundary line (straight segments only)."""
    pads = [i for i in items if i["kind"] == "pad"]
    lines = [i for i in items if i["kind"] == "line" and i.get("style") == "boundary" and i.get("setback_name")]
    out = []
    for pd in pads:
        x0, y0, x1, y1 = bbox(pd)
        corners = [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]
        for ln in lines:
            pts = ln["points"]
            d = min(seg_dist(c, pts[k], pts[k + 1]) for c in corners for k in range(len(pts) - 1))
            out.append(f"SETBACK: {pd['id']} to {ln['setback_name']}: {d:.1f} ft (closest pad corner)")
    return out


def checks(items, min_tank_gap=0.5):
    eq = [i for i in items if i["kind"] in ("tank", "box") and i["status"] != "remove"]
    msgs_pad = []
    for pd in [i for i in items if i["kind"] == "pad"]:
        for e in eq:
            if e.get("group") == pd.get("group") and e.get("group"):
                continue
            g = gap(pd, e)
            need = e.get("clearance", 0)
            if g < 0:
                msgs_pad.append(f"OVERLAP: {pd['id']} and {e['id']} overlap by {-g:.1f} ft")
            elif g < need:
                msgs_pad.append(f"TIGHT: {pd['id']} to {e['id']} clear gap {g:.1f} ft (< {need:.1f} ft wanted)")
    msgs = []
    for i, a in enumerate(eq):
        for b in eq[i + 1:]:
            if a.get("cluster") and a.get("cluster") == b.get("cluster"):
                continue
            if a.get("zone") and b.get("zone") and a["zone"] != b["zone"]:  # e.g. inside vs outside the wall
                continue
            g = gap(a, b)
            need = max(a.get("clearance", 0), b.get("clearance", 0))
            if a["kind"] == b["kind"] == "tank":
                need = max(need, min_tank_gap)
            if g < 0:
                msgs.append(f"OVERLAP: {a['id']} and {b['id']} overlap by {-g:.1f} ft")
            elif g < need:
                msgs.append(f"TIGHT: {a['id']} to {b['id']} clear gap {g:.1f} ft (< {need:.1f} ft wanted)")
    return msgs + msgs_pad


# ---------------------------------------------------------------- SVG
def esc(s):
    return html.escape(str(s))


# ---------------------------------------------------------------- label placement
def text_w(t, size, bold=False):
    return len(t) * size * (0.60 if bold else 0.54)


def text_box(x, y, t, size, anchor, bold=False):
    w = text_w(t, size, bold)
    x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
    return (x0 - 1, y - size * 0.82, x0 + w + 1, y + size * 0.22)


def ov(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0.0


class Labels:
    """Collects labels with candidate spots, then places them greedily so they don't collide.
    A candidate is (x, y, anchor, leader) or (x, y, anchor, leader, spec) where spec may set
    size, lines (wrapped text) and rot (rotate 90 deg, for tall narrow footprints)."""
    def __init__(self, view):
        self.items, self.view, self.obst = [], view, []

    def add(self, text, size, color, cands, prio, anchor_box=None, bold=False, fixed=False, extra="", lines=None):
        if text:
            self.items.append(dict(text=text, size=size, color=color, cands=cands, prio=prio, abox=anchor_box,
                                   bold=bold, fixed=fixed, extra=extra, lines=lines))

    @staticmethod
    def _geom(L, cand, size):
        x, y, anchor, leader = cand[:4]
        spec = cand[4] if len(cand) > 4 else {}
        size = spec.get("size", size)
        if L["lines"]:  # tanks: fixed multi-line block, first line sets the box width
            rows = L["lines"]
        else:
            rows = [(t, size, L["bold"]) for t in spec.get("lines", [L["text"]])]
        lh = rows[0][1] * 1.15
        w = max(text_w(t, sz, bd) for t, sz, bd in rows)
        h = lh * (len(rows) - 1) + rows[0][1] * 1.04
        if spec.get("rot"):
            bb = (x - h / 2, y - w / 2, x + h / 2, y + w / 2)
        else:
            x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
            bb = (x0 - 1, y - rows[0][1] * 0.82, x0 + w + 1, y - rows[0][1] * 0.82 + h)
        return bb, rows, lh, spec

    def place(self):
        out, placed = [], []
        vx0, vy0, vx1, vy1 = self.view
        for L in sorted(self.items, key=lambda l: l["prio"]):
            best = None
            sizes = [L["size"]] if L["fixed"] else [L["size"], max(7, L["size"] - 2)]
            for si, size in enumerate(sizes):
                cands = list(L["cands"])
                if not L["fixed"] and L["abox"]:
                    cands += leader_cands(L["abox"], L["text"], size, L["bold"])
                for ci, cand in enumerate(cands):
                    bb, rows, lh, spec = self._geom(L, cand, size)
                    lab = sum(ov(bb, q) for q in placed)
                    shp = sum(ov(bb, q) for q in self.obst if q != L["abox"])
                    outv = 0 if (bb[0] >= vx0 and bb[2] <= vx1 and bb[1] >= vy0 and bb[3] <= vy1) else 1e6
                    score = lab * 20 + shp * 0.15 + outv + ci * 3 + si * 60 + (40 if cand[3] else 0)
                    if best is None or score < best[0]:
                        best = (score, cand, bb, rows, lh, spec)
                    if L["fixed"]:
                        break
                if best and best[0] < 60 * (si + 1):
                    break
            _, cand, bb, rows, lh, spec = best
            x, y, anchor, leader = cand[:4]
            placed.append(bb)
            if leader and L["abox"]:
                ab = L["abox"]
                lx = min(max((bb[0] + bb[2]) / 2, ab[0]), ab[2]); ly = min(max((bb[1] + bb[3]) / 2, ab[1]), ab[3])
                tx = min(max(lx, bb[0]), bb[2]); ty = min(max(ly, bb[1]), bb[3])
                out.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{L["color"]}" stroke-width="0.7" opacity="0.7"/>')
            rot = f' transform="rotate(-90 {x:.1f} {y:.1f})"' if spec.get("rot") else ""
            if spec.get("rot"):  # center the rotated block on (x, y)
                y0 = y + rows[0][1] * 0.35 - lh * (len(rows) - 1) / 2
            else:
                y0 = y
            for k, (t, sz, bold) in enumerate(rows):
                yy = y0 + (12 if L["lines"] else lh) * k
                fw = ' font-weight="bold"' if bold else ""
                common = f'x="{x:.1f}" y="{yy:.1f}" font-size="{sz}" text-anchor="{"middle" if spec.get("rot") else anchor}"{fw}{rot}'
                halo_extra = L["extra"].replace(' opacity="0.6"', '')
                out.append(f'<text {common}{halo_extra} fill="white" stroke="white" stroke-width="3" stroke-linejoin="round" opacity="0.85">{esc(t)}</text>')
                out.append(f'<text {common}{L["extra"]} fill="{L["color"]}">{esc(t)}</text>')
        return out


def inside_cands(text, x0, y0, x1, y1, sizes=(10, 9, 8, 7)):
    """Best ways to fit text inside a footprint: one line, wrapped, or rotated for tall boxes."""
    w, h = x1 - x0 - 4, y1 - y0 - 3
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    out = []
    for sz in sizes:
        lh = sz * 1.15
        if text_w(text, sz) <= w and sz * 1.04 <= h:
            out.append((cx, cy + sz * 0.35, "middle", False, {"size": sz}))
            break
        for n in (2, 3):
            rows = wrap(text, max(4, int(len(text) / n + 3)))
            if len(rows) <= n and max(text_w(r, sz) for r in rows) <= w and lh * (len(rows) - 1) + sz * 1.04 <= h:
                out.append((cx, cy + sz * 0.35 - lh * (len(rows) - 1) / 2, "middle", False, {"size": sz, "lines": rows}))
                break
        else:
            if h > w and text_w(text, sz) <= h and sz * 1.04 <= w:
                out.append((cx, cy, "middle", False, {"size": sz, "rot": True}))
            else:
                continue
        break
    return out


def leader_cands(ab, text, size, bold):
    cx, cy = (ab[0] + ab[2]) / 2, (ab[1] + ab[3]) / 2
    out = []
    for r in (18, 34, 55, 80):
        for dx, dy, anc in ((1, 0, "start"), (-1, 0, "end"), (0, -1, "middle"), (0, 1, "middle"),
                            (1, -1, "start"), (1, 1, "start"), (-1, -1, "end"), (-1, 1, "end")):
            x = (ab[2] + r) if dx > 0 else (ab[0] - r) if dx < 0 else cx
            y = (ab[1] - r * 0.6) if dy < 0 else (ab[3] + r * 0.6 + size) if dy > 0 else cy + size * 0.35
            out.append((x, y, anc, True))
    return out


def render_svg(plan, items, warnings, stamp):
    xs0, ys0, xs1, ys1 = zip(*[bbox(i) for i in items if i.get("extent", True)])
    minx, miny, maxx, maxy = min(xs0) - 3, min(ys0) - 3, max(xs1) + 22, max(ys1) + 3  # +22: room for side labels
    if plan.get("view"):
        minx, miny, maxx, maxy = plan["view"]
    draw_w = (maxx - minx) * PX
    side = 330
    W = draw_w + 2 * MARGIN + side
    H = max((maxy - miny) * PX + 2 * MARGIN + 40, 700)
    X = lambda x: MARGIN + (x - minx) * PX
    Y = lambda y: MARGIN + 40 + (y - miny) * PX
    s = []
    LB = Labels((X(minx), Y(miny), X(maxx), Y(maxy)))
    for it in items:  # shapes that labels should avoid covering
        if it['kind'] in ('box', 'tank'):
            b = bbox(it); LB.obst.append((X(b[0]), Y(b[1]), X(b[2]), Y(b[3])))
    a = s.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" '
      f'viewBox="0 0 {W:.0f} {H:.0f}" font-family="Helvetica, Arial, sans-serif">')
    a('<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
      '<line x1="0" y1="0" x2="0" y2="6" stroke="#bbb" stroke-width="1"/></pattern></defs>')
    a(f'<rect width="100%" height="100%" fill="white"/>')
    a(f'<text x="{MARGIN}" y="32" font-size="20" font-weight="bold">{esc(plan["title"])}</text>')
    # 10 ft grid
    g0 = math.floor(minx / 10) * 10
    for gx in range(int(g0), int(maxx) + 1, 10):
        a(f'<line x1="{X(gx)}" y1="{Y(miny)}" x2="{X(gx)}" y2="{Y(maxy)}" stroke="#eee"/>')
        a(f'<text x="{X(gx)+2}" y="{Y(miny)-3}" font-size="9" fill="#aaa">{gx}\'</text>')
    for gy in range(int(math.floor(miny / 10) * 10), int(maxy) + 1, 10):
        a(f'<line x1="{X(minx)}" y1="{Y(gy)}" x2="{X(maxx)}" y2="{Y(gy)}" stroke="#eee"/>')
        a(f'<text x="{X(minx)+2}" y="{Y(gy)-2}" font-size="9" fill="#aaa">{gy}\'</text>')

    a(f'<clipPath id="plan"><rect x="{X(minx)}" y="{Y(miny)}" width="{(maxx-minx)*PX}" height="{(maxy-miny)*PX}"/></clipPath><g clip-path="url(#plan)">')
    order = {"surface": -1, "area": 0, "wall": 1, "pad": 2, "opening": 3, "door": 3, "line": 4, "valve": 4.5, "box": 5, "tank": 6}
    for it in sorted(items, key=lambda i: order[i["kind"]]):
        c = STATUS_COLOR[it["status"]]
        unsure = it.get("confidence", "confirmed") != "confirmed"
        dash = ' stroke-dasharray="6 4"' if unsure or it["status"] == "remove" else ""
        op = ' opacity="0.45"' if it["status"] == "remove" else ""
        k = it["kind"]
        if k == "wall":
            fill = "#f3f7fd" if it["status"] == "new" else "none"
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" '
              f'fill="{fill}" stroke="{c}" stroke-width="4"{dash}{op}/>')
            x0, y0, x1, y1 = X(it["x"]), Y(it["y"]), X(it["x"] + it["w"]), Y(it["y"] + it["h"])
            LB.add(it.get("label", it["id"]), 11, c, [(x0 + 6, y0 + 14, "start", False), (x0 + 6, y0 - 4, "start", False),
                   (x0 + 6, y1 + 13, "start", False), (x1 - 6, y0 + 14, "end", False)], 2)
        elif k == "pad":
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" '
              f'fill="url(#hatch)" stroke="{c}" stroke-width="1.5"{dash}/>')
            x0, y0, x1, y1 = X(it["x"]), Y(it["y"]), X(it["x"] + it["w"]), Y(it["y"] + it["h"])
            LB.add(it["label"], 11, c, [(x0 + 4, y1 + 13, "start", False), (x0 + 4, y0 - 4, "start", False),
                   (x0 + 4, y1 - 5, "start", False)], 3)
        elif k == "area":
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" '
              f'fill="#888" fill-opacity="0.06" stroke="#888" stroke-width="1" stroke-dasharray="4 3"/>')
            x0, y0, x1, y1 = X(it["x"]), Y(it["y"]), X(it["x"] + it["w"]), Y(it["y"] + it["h"])
            LB.add(it.get("label", it["id"]), 9, "#777", [(x0 + 3, y0 + 11, "start", False), (x1 - 3, y0 + 11, "end", False),
                   (x0 + 3, y1 - 4, "start", False), (x1 - 3, y1 - 4, "end", False), ((x0 + x1) / 2, (y0 + y1) / 2, "middle", False)], 6,
                   extra=' font-style="italic"')
        elif k == "door":
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{max(it["w"],0.6)*PX}" height="{max(it["h"],0.6)*PX}" fill="white" stroke="{c}" stroke-width="2"/>')
            if it.get("label"):
                LB.add(it["label"], 8, c, [(X(it["x"] + it["w"] / 2), Y(it["y"] + it["h"] / 2) + 3, "middle", False)], 0, fixed=True)
        elif k == "opening":
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" fill="white" stroke="none"/>')
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" fill="none" stroke="{c}" stroke-dasharray="2 3"/>')
        elif k == "surface":  # filled site polygon (paving, slab)
            pts = " ".join(f"{X(x)},{Y(y)}" for x, y in it["points"])
            a(f'<polygon points="{pts}" fill="{it.get('fill', '#b0b0b0')}" fill-opacity="0.25" stroke="#8a8a8a" stroke-width="1"/>')
            lx, ly = it.get("label_at", it["points"][0])
            LB.add(it.get("label", it["id"]), 9, "#666", [(X(lx), Y(ly), "start", False), (X(lx), Y(ly) + 14, "start", False),
                   (X(lx), Y(ly) - 14, "start", False)], 5, extra=' font-style="italic"')
        elif k == "valve":  # bowtie at x,y; dir h (flow E-W) or v (flow N-S)
            cx, cy, r = X(it["x"]), Y(it["y"]), 0.6 * PX
            if it.get("dir", "h") == "h":
                pts = f"{cx-r},{cy-r} {cx+r},{cy+r} {cx+r},{cy-r} {cx-r},{cy+r}"
            else:
                pts = f"{cx-r},{cy-r} {cx+r},{cy-r} {cx-r},{cy+r} {cx+r},{cy+r}"
            a(f'<polygon points="{pts}" fill="white" stroke="{c}" stroke-width="1.5"/>')
            if it.get("label"):
                LB.add(it["label"], 9, c, [(cx + r + 3, cy + 3, "start", False), (cx - r - 3, cy + 3, "end", False),
                       (cx, cy - r - 3, "middle", False), (cx, cy + r + 10, "middle", False)], 2, anchor_box=(cx - r, cy - r, cx + r, cy + r))
        elif k == "line":
            col = LINE_COLOR.get(it.get("style"), c)
            pts = " ".join(f"{X(x)},{Y(y)}" for x, y in it["points"])
            a(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="10 4"/>')
            cands = []
            segs = list(zip(it["points"][:-1], it["points"][1:]))
            segs.sort(key=lambda sg: -math.dist(*sg))
            for (x0, y0), (x1, y1) in segs:
                for f in (0.5, 0.3, 0.7):
                    mx, my = X(x0 + (x1 - x0) * f), Y(y0 + (y1 - y0) * f)
                    if abs(x1 - x0) >= abs(y1 - y0):   # horizontal-ish: above / below
                        cands += [(mx, my - 5, "middle", False), (mx, my + 13, "middle", False)]
                    else:                               # vertical-ish: right / left
                        cands += [(mx + 6, my + 3, "start", False), (mx - 6, my + 3, "end", False)]
            LB.add(it.get("label", ""), 9, col, cands, 4)
        elif k == "box":
            cl = it.get("clearance", 0)
            if cl and it["status"] != "remove":
                a(f'<rect x="{X(it["x"]-cl)}" y="{Y(it["y"]-cl)}" width="{(it["w"]+2*cl)*PX}" height="{(it["h"]+2*cl)*PX}" '
                  f'fill="none" stroke="{c}" stroke-width="0.8" stroke-dasharray="2 3" opacity="0.6"/>')
            a(f'<rect x="{X(it["x"])}" y="{Y(it["y"])}" width="{it["w"]*PX}" height="{it["h"]*PX}" '
              f'fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"{dash}{op}/>')
            lbl = it.get("label", it["id"]) + (" ?" if unsure else "")
            x0, y0, x1, y1 = X(it["x"]), Y(it["y"]), X(it["x"] + it["w"]), Y(it["y"] + it["h"])
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            cands = inside_cands(lbl, x0, y0, x1, y1)
            cands += [(x1 + 4, cy + 4, "start", False), (x0 - 4, cy + 4, "end", False),
                      (cx, y0 - 4, "middle", False), (cx, y1 + 12, "middle", False),
                      (x1 + 4, y0 + 8, "start", False), (x1 + 4, y1 - 2, "start", False),
                      (x0 - 4, y0 + 8, "end", False), (x0 - 4, y1 - 2, "end", False)]
            LB.add(lbl, 10, c, cands, 1 if it["status"] != "existing" else 1.5, anchor_box=(x0, y0, x1, y1),
                   extra=' opacity="0.6"' if it["status"] == "remove" else "")
            if it["status"] == "remove":
                a(f'<line x1="{X(it["x"])}" y1="{Y(it["y"])}" x2="{X(it["x"]+it["w"])}" y2="{Y(it["y"]+it["h"])}" stroke="{c}" stroke-width="2"/>')
        elif k == "tank":
            a(f'<circle cx="{X(it["cx"])}" cy="{Y(it["cy"])}" r="{it["d"]/2*PX}" fill="{c}" fill-opacity="0.07" '
              f'stroke="{c}" stroke-width="2"{dash}{op}/>')
            LB.add(it["id"], 12, c, [(X(it["cx"]), Y(it["cy"]), "middle", False)], 0, bold=True, fixed=True,
                   lines=[(it["id"], 12, True), (it["size"], 9, False)])

    s.extend(LB.place())
    a('</g>')
    # scale bar
    sx, sy = MARGIN, H - 22
    a(f'<rect x="{sx}" y="{sy}" width="{10*PX}" height="6" fill="#333"/><rect x="{sx+10*PX}" y="{sy}" width="{10*PX}" height="6" fill="white" stroke="#333"/>')
    a(f'<text x="{sx}" y="{sy-4}" font-size="10">0</text><text x="{sx+20*PX}" y="{sy-4}" font-size="10" text-anchor="end">20 ft</text>')

    # side panel: legend, notes, checks
    px0 = MARGIN + draw_w + 40
    y = MARGIN + 40
    def line(txt, size=11, color="#333", bold=False):
        nonlocal y
        for chunk in wrap(txt, 52):
            a(f'<text x="{px0}" y="{y}" font-size="{size}" fill="{color}"{" font-weight=\"bold\"" if bold else ""}>{esc(chunk)}</text>')
            y += size + 4
    line("LEGEND", 12, bold=True)
    for st, col in STATUS_COLOR.items():
        line(f"■ {st}", 11, col)
    line("- - dashed outline = dimension/position not confirmed", 10)
    line("? = assumed / estimated", 10)
    y += 10
    if plan.get("pros") or plan.get("cons"):
        line("PROS", 12, "#2e7d32", bold=True)
        for n in plan.get("pros", []):
            line("+ " + n, 11, "#2e7d32")
        y += 6
        line("CONS", 12, "#c62828", bold=True)
        for n in plan.get("cons", []):
            line("- " + n, 11, "#c62828")
        y += 10
    line("NOTES", 12, bold=True)
    for n in plan["notes"]:
        line("• " + n, 10)
    y += 10
    line("AUTO CHECKS", 12, bold=True)
    for w in warnings or ["none"]:
        line("• " + w, 10, "#c62828" if w.startswith("OVERLAP") else "#333")
    y += 10
    line(stamp, 9, "#888")
    a("</svg>")
    return "\n".join(s)


def wrap(t, n):
    words, cur, out = t.split(), "", []
    for w in words:
        if len(cur) + len(w) + 1 > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]


# ---------------------------------------------------------------- DXF
def render_dxf(items, path):
    try:
        import ezdxf
    except ImportError:
        return False
    doc = ezdxf.new(units=2)  # feet
    msp = doc.modelspace()
    for st, col in [("existing", 7), ("new", 5), ("move", 30), ("remove", 1)]:
        doc.layers.add(f"{st.upper()}", color=col)
    for it in items:
        layer = it["status"].upper()
        k = it["kind"]
        # DXF is y-up; flip y so it matches the drawing
        if k == "tank":
            msp.add_circle((it["cx"], -it["cy"]), it["d"] / 2, dxfattribs={"layer": layer})
            msp.add_text(it["id"], height=1, dxfattribs={"layer": layer}).set_placement((it["cx"], -it["cy"]))
        elif k in ("box", "wall", "pad", "opening", "area", "door", "valve"):
            x, y, w, h = it["x"], -it["y"], it["w"], it["h"]
            msp.add_lwpolyline([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], close=True, dxfattribs={"layer": layer})
            msp.add_text(it.get("label", it["id"]), height=0.8, dxfattribs={"layer": layer}).set_placement((x + 0.5, y - 1.2))
        elif k in ("line", "surface"):
            msp.add_lwpolyline([(x, -y) for x, y in it["points"]], close=(k == "surface"), dxfattribs={"layer": layer})
    doc.saveas(path)
    return True


# ---------------------------------------------------------------- schedule / diff
def schedule(plan, items, base_items, warnings):
    rows = [i for i in items if i["kind"] in ("tank", "box")]
    md = [f"# {plan['title']}", "", f"Plan: `{plan['name']}`" + (f" (extends `{plan['extends']}`)" if plan["extends"] else ""), ""]
    if plan.get("pros") or plan.get("cons"):
        md += ["## Pros"] + [f"- {n}" for n in plan["pros"]] + ["", "## Cons"] + [f"- {n}" for n in plan["cons"]] + [""]
    md += ["## Notes"] + [f"- {n}" for n in plan["notes"]] + [""]
    if base_items is not None:
        b = {i["id"]: i for i in base_items}
        md += ["## Changes vs baseline"]
        for i in items:
            if i["kind"] in ("line", "surface"):
                continue
            o = b.get(i["id"])
            if o is None:
                md.append(f"- ADD {i['id']} ({i.get('label', i.get('size',''))})")
            elif i["status"] == "remove":
                md.append(f"- REMOVE/RELOCATE {i['id']}")
            elif bbox(i) != bbox(o):
                md.append(f"- MOVE {i['id']}: {fmt_pos(o)} -> {fmt_pos(i)}")
        md.append("")
    md += ["## Equipment schedule",
           "| ID | Type | Size / footprint | Position (ft) | Status | Confidence | Volts | Phase | FLA/MCA | Notes |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for i in rows:
        size = i.get("size") or f'{i["w"]}x{i["h"]} ft'
        dims = f'{size}, Ø{i["d"]} ft' if i["kind"] == "tank" else size
        md.append(f"| {i['id']} | {i.get('type','')} | {dims} | {fmt_pos(i)} | {i['status']} | "
                  f"{i.get('confidence','confirmed')} | {i.get('volts','TBD')} | {i.get('phase','TBD')} | {i.get('amps','TBD')} | {i.get('label','')} |")
    md += ["", "## Auto checks"] + [f"- {w}" for w in warnings or ["none"]]
    return "\n".join(md) + "\n"


def fmt_pos(i):
    if i["kind"] == "tank":
        return f'({i["cx"]:g}, {i["cy"]:g})'
    return f'({i["x"]:g}, {i["y"]:g})'


# ---------------------------------------------------------------- main
def git_stamp():
    try:
        h = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "plans", "data"], capture_output=True, text=True).stdout.strip()
        return (h or "uncommitted") + ("+edits" if dirty else "")
    except Exception:
        return "no-git"


def main(paths):
    OUT.mkdir(exist_ok=True)
    if not paths:
        paths = [ROOT / "plans/baseline.yaml"] + sorted((ROOT / "plans/options").glob("[!_]*.yaml"))
    base_items = flatten(load_plan(ROOT / "plans/baseline.yaml"))
    stamp = f"rendered {datetime.date.today()} from {git_stamp()} - ROUGH PLANNING DRAWING, NOT FOR CONSTRUCTION"
    gallery = []
    for p in paths:
        plan = load_plan(p)
        items = flatten(plan)
        warnings = checks(items) + setback_report(items)
        svg = render_svg(plan, items, warnings, stamp)
        name = plan["name"]
        (OUT / f"{name}.svg").write_text(svg)
        try:
            import cairosvg
            cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f"{name}.png"), scale=1.5)
        except ImportError:
            pass
        render_dxf(items, OUT / f"{name}.dxf")
        (OUT / f"{name}.md").write_text(schedule(plan, items, None if name == "baseline" else base_items, warnings))
        gallery.append((name, plan["title"]))
        print(f"{name}: {len(warnings)} check warnings")
    idx = ["<!doctype html><meta charset=utf-8><title>Brewery plan options</title>",
           "<style>body{font-family:sans-serif;margin:20px}img{max-width:100%;border:1px solid #ccc}</style>"]
    for name, title in gallery:
        idx.append(f'<h2>{esc(title)}</h2><p><a href="{name}.md">schedule</a> · <a href="{name}.dxf">DXF</a></p><img src="{name}.svg">')
    (OUT / "index.html").write_text("\n".join(idx))


if __name__ == "__main__":
    main(sys.argv[1:])
