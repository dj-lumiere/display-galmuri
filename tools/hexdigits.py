"""평자 and 갖은자, the sixteen hexadecimal digits of Lumi's world (2026-12-03), both half width (an 8 x 16 cell,
ink in columns 0-6, rows 1-14). pz(v) and gj(v) -> [(x, y)] pixels, y down.
  평자   eight base shapes for 0-7 (O ϟ ɣ ε step ζ ✕-closed bracket-leg) and the same shapes crossed by an upright
         stem for 8-F (the stem is the eights bit; 8 is 0's ring turned lozenge)
  갖은자 a stem with a top mark (the high two bits) and a bottom mark (the low two), each a bar, ∧, ∨ or ring, both
         always there, so no digit becomes another by adding a stroke (value = top x 4 + bottom)"""


def line(a, b):
    (x0, y0), (x1, y1) = a, b; pts = []
    dx, dy = abs(x1 - x0), -abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx + dy
    while True:
        pts.append((x0, y0))
        if (x0, y0) == (x1, y1): return pts
        e2 = 2 * e
        if e2 >= dy: e += dy; x0 += sx
        if e2 <= dx: e += dx; y0 += sy


BASE = {
    0: [[(2, 1), (4, 1), (5, 2), (6, 4), (6, 11), (5, 13), (4, 14), (2, 14), (1, 13), (0, 11), (0, 4), (1, 2), (2, 1)]],
    1: [[(6, 1), (0, 6), (6, 9), (0, 14)]],
    2: [[(1, 1), (5, 8), (5, 12), (4, 14), (2, 14), (1, 12), (1, 8), (5, 1)]],
    3: [[(5, 2), (4, 1), (2, 1), (1, 2), (1, 5), (3, 7), (1, 9), (1, 12), (2, 14), (4, 14), (5, 13)]],
    4: [[(1, 14), (1, 8), (5, 8), (5, 1)]],
    5: [[(1, 1), (5, 1), (1, 9), (1, 13), (2, 14), (5, 14), (6, 13)]],
    6: [[(0, 1), (6, 14), (6, 1), (0, 14)]],
    7: [[(6, 1), (1, 1), (1, 7), (6, 14)]],
}
LOZENGE = [[(3, 1), (0, 7), (0, 8), (3, 14), (6, 8), (6, 7), (3, 1)]]


def pz(v):
    pts = set()
    for path in (LOZENGE if v == 8 else BASE[v & 7]):
        for a, b in zip(path, path[1:]):
            pts.update(line(a, b))
    if v >= 8:
        pts.update((3, y) for y in range(1, 15))
    return sorted(pts)


def _mark(kind, cy):
    if kind == 0:
        return [(x, cy) for x in range(1, 6)]
    if kind == 1:
        return line((1, cy + 1), (3, cy - 1)) + line((3, cy - 1), (5, cy + 1))
    if kind == 2:
        return line((1, cy - 1), (3, cy + 1)) + line((3, cy + 1), (5, cy - 1))
    return [(2, cy - 2), (3, cy - 2), (4, cy - 2), (1, cy - 1), (5, cy - 1), (1, cy), (5, cy), (1, cy + 1), (5, cy + 1), (2, cy + 2), (3, cy + 2), (4, cy + 2)]


def gj(v):
    pts = {(3, y) for y in range(1, 15)}
    pts.update(_mark(v >> 2, 4)); pts.update(_mark(v & 3, 11))
    return sorted(pts)
