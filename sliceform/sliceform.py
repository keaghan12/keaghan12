"""Multi-plane sliceform generator (quick test).

Slices a 3D form with three families of vertical sheets whose normals are
0/60/120 degrees apart. Every crossing line is vertical, so all sheets
assemble by dropping straight down: A first, then B, then C.

Outputs: sheets.json (for the 3D viewer) and cut_sheets.svg (laser file).
"""
import json
import math
from pathlib import Path

import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import LineString, Polygon, box
from shapely.ops import polygonize, unary_union

T = 3.0          # material thickness, mm
KERF = 0.15      # laser kerf, mm (slots are narrowed by this)
SPACING = 34.0   # distance between parallel sheets, mm
ANGLES = [0.0, 60.0, 120.0]          # sheet-normal directions, degrees
OFFSETS = [0.0, 0.0, 0.5]            # family C shifted half a pitch: no triple crossings
MIN_PART = 25.0  # drop sheets smaller than this (mm) in either dimension
OUT = Path(__file__).parent


def make_form():
    """An organic pebble about 230 x 190 x 150 mm with a flat base."""
    m = trimesh.creation.icosphere(subdivisions=5)
    v = m.vertices
    th = np.arctan2(v[:, 1], v[:, 0])
    ph = np.arccos(np.clip(v[:, 2], -1, 1))
    r = 1 + 0.16 * np.sin(3 * th + 0.6) * np.sin(ph) ** 2 + 0.12 * np.cos(2 * ph + 0.8)
    v = v * r[:, None] * np.array([115.0, 95.0, 85.0])
    v[:, 2] = np.maximum(v[:, 2], -55.0)   # flat base so it stands
    m.vertices = v
    return m


def section_polygon(mesh, n, tdir, d):
    """Cross-section of the mesh on plane n.p = d, in sheet coords (u, z)."""
    sec = mesh.section(plane_origin=n * d, plane_normal=n)
    if sec is None:
        return None
    lines = [LineString(np.c_[p @ tdir, p[:, 2]]) for p in sec.discrete if len(p) > 2]
    polys = list(polygonize(unary_union(lines)))
    if not polys:
        return None
    return max(polys, key=lambda p: p.area)


def main():
    mesh = make_form()
    reach = np.linalg.norm(mesh.vertices[:, :2], axis=1).max()

    sheets = []
    for fam, (ang, off) in enumerate(zip(ANGLES, OFFSETS)):
        a = math.radians(ang)
        n = np.array([math.cos(a), math.sin(a), 0.0])
        tdir = np.array([-math.sin(a), math.cos(a), 0.0])
        k = int(reach // SPACING) + 1
        for i in range(-k, k + 1):
            d = (i + off) * SPACING
            poly = section_polygon(mesh, n, tdir, d)
            if poly is None:
                continue
            x0, y0, x1, y1 = poly.bounds
            if min(x1 - x0, y1 - y0) < MIN_PART:
                continue
            sheets.append(dict(fam=fam, ang=ang, d=d, n=n, tdir=tdir, poly=poly, raw=poly))

    # Cut a half-lap slot at every crossing. Lower family is slotted from the
    # top, higher family from the bottom, meeting at the midpoint.
    n_slots = 0
    for i, s1 in enumerate(sheets):
        for s2 in sheets[i + 1:]:
            if s1["fam"] == s2["fam"]:
                continue
            lo, hi = (s1, s2) if s1["fam"] < s2["fam"] else (s2, s1)
            p = np.linalg.solve(np.array([lo["n"][:2], hi["n"][:2]]), [lo["d"], hi["d"]])
            u_lo, u_hi = p @ lo["tdir"][:2], p @ hi["tdir"][:2]
            cos = abs(lo["n"] @ hi["n"])
            w = T * (1 + cos) / math.sqrt(1 - cos * cos) - KERF  # skewed crossing needs a wider slot
            spans = []
            for s, u in ((lo, u_lo), (hi, u_hi)):
                hit = s["raw"].intersection(box(u - w / 2, -1e4, u + w / 2, 1e4))
                spans.append(None if hit.is_empty else (hit.bounds[1], hit.bounds[3]))
            if None in spans:
                # one sheet doesn't reach the crossing; clear the other so nothing collides
                for s, u, sp in ((lo, u_lo, spans[0]), (hi, u_hi, spans[1])):
                    if sp:
                        s["poly"] = s["poly"].difference(box(u - w / 2, -1e4, u + w / 2, 1e4))
                continue
            z0, z1 = min(spans[0][0], spans[1][0]), max(spans[0][1], spans[1][1])
            mid = (max(spans[0][0], spans[1][0]) + min(spans[0][1], spans[1][1])) / 2
            lo["poly"] = lo["poly"].difference(box(u_lo - w / 2, mid, u_lo + w / 2, z1 + 1))
            hi["poly"] = hi["poly"].difference(box(u_hi - w / 2, z0 - 1, u_hi + w / 2, mid))
            n_slots += 1

    # Keep the main piece of each sheet (slots near an edge can shave off slivers).
    parts = []
    for s in sheets:
        g = s["poly"]
        if g.geom_type != "Polygon":
            g = max(g.geoms, key=lambda q: q.area)
        x0, y0, x1, y1 = g.bounds
        if min(x1 - x0, y1 - y0) < MIN_PART:
            continue
        s["poly"] = g
        parts.append(s)
    for fam in range(len(ANGLES)):
        for j, s in enumerate([q for q in parts if q["fam"] == fam]):
            s["name"] = f"{'ABC'[fam]}{j + 1}"

    # Viewer data
    data = dict(thickness=T, sheets=[
        dict(name=s["name"], fam=s["fam"], ang=s["ang"], d=s["d"],
             pts=[[round(x, 2), round(y, 2)] for x, y in s["poly"].exterior.coords])
        for s in parts])
    (OUT / "sheets.json").write_text(json.dumps(data))

    # Cut sheet: simple row layout, cut lines red, labels blue (engrave)
    gap, max_w = 6.0, 600.0
    x = y = gap
    row_h = 0.0
    items = []
    for s in parts:
        g = affinity.scale(s["poly"], yfact=-1, origin=(0, 0))  # SVG y points down
        x0, y0, x1, y1 = g.bounds
        w, h = x1 - x0, y1 - y0
        if x + w + gap > max_w:
            x, y, row_h = gap, y + row_h + gap, 0.0
        g = affinity.translate(g, x - x0, y - y0)
        items.append((s["name"], g))
        x += w + gap
        row_h = max(row_h, h)
    total_h = y + row_h + gap
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{max_w}mm" height="{total_h:.0f}mm" '
           f'viewBox="0 0 {max_w} {total_h:.0f}">']
    for name, g in items:
        pts = " ".join(f"{px:.2f},{py:.2f}" for px, py in g.exterior.coords)
        c = g.representative_point()
        svg.append(f'<polygon points="{pts}" fill="none" stroke="#e00" stroke-width="0.2"/>')
        svg.append(f'<text x="{c.x:.1f}" y="{c.y:.1f}" font-size="6" font-family="sans-serif" '
                   f'text-anchor="middle" fill="#06c">{name}</text>')
    svg.append("</svg>")
    (OUT / "cut_sheets.svg").write_text("\n".join(svg))

    # Sanity check: no two crossing sheets occupy the same space.
    clashes = 0
    for i, s1 in enumerate(parts):
        for s2 in parts[i + 1:]:
            if s1["fam"] == s2["fam"]:
                continue
            p = np.linalg.solve(np.array([s1["n"][:2], s2["n"][:2]]), [s1["d"], s2["d"]])
            zs = []
            for s in (s1, s2):
                u = p @ s["tdir"][:2]
                hit = s["poly"].intersection(LineString([(u, -1e4), (u, 1e4)]))
                zs.append(hit)
            a, b = zs
            if not a.is_empty and not b.is_empty:
                ov = min(a.bounds[3], b.bounds[3]) - max(a.bounds[1], b.bounds[1])
                if ov > 0.01:
                    clashes += 1
    counts = [sum(s["fam"] == f for s in parts) for f in range(len(ANGLES))]
    print(f"sheets per family: {counts}, slots: {n_slots}, clashes: {clashes}, "
          f"cut layout: {max_w:.0f} x {total_h:.0f} mm")


if __name__ == "__main__":
    main()
