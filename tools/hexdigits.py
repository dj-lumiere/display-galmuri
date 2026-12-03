"""평자 and 갖은자, the sixteen hexadecimal digits of Lumi's world (2026-12-03), both half width (an 8 x 16 cell,
ink in columns 0-6, rows 1-14). pz(v) and gj(v) -> [(x, y)] pixels, y down.
  평자   eight base shapes for 0-7 (O ϟ ɣ ξ step ζ ✕-closed bracket-leg) and the same shapes crossed by an upright
         stem for 8-F (the stem is the eights bit; 8 is 0's ring turned lozenge), as Lumi drew them dot by dot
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


# (평자 as Lumi drew them dot by dot in an 8 x 16 grid, 2026-12-03, all sixteen as drawn: ink in columns 0-6 and
# rows 1-13; 8-F are 0-7 with the stem on column 3, each shape adjusted round it)
PZ_ROWS = {
    0: "........ ..###... .#...#.. #.....#. #.....#. #.....#. #.....#. #.....#. #.....#. #.....#. #.....#. #.....#. .#...#.. ..###... ........ ........",
    1: "........ ......#. .....#.. ....#... ...#.... ..#..... .#...... #######. .....#.. ....#... ...#.... ..#..... .#...... #....... ........ ........",
    2: "........ #.....#. .#...#.. ..#.#... ...#.... ..#.#... .#...#.. #.....#. #.....#. #.....#. #.....#. #.....#. .#...#.. ..###... ........ ........",
    3: "........ ..#####. .#...... #....... .#...... ..#####. .#...... #....... .#...... ..#####. .#...... #....... .#...... ..#####. ........ ........",
    4: "........ ......#. ......#. ......#. ......#. ......#. ......#. #######. #....... #....... #....... #....... #....... #....... ........ ........",
    5: "........ #######. .....#.. ....#... ...#.... ..#..... .#...... #....... #....... #....... #....... #.....#. .#...#.. ..###... ........ ........",
    6: "........ #.....#. .#...##. .#...##. ..#.#.#. ..#.#.#. ...#..#. ...#..#. ...#..#. ..#.#.#. ..#.#.#. .#...##. .#...##. #.....#. ........ ........",
    7: "........ #######. #....... #....... #....... #....... #....... #....... .#...... ..#..... ...#.... ....#... .....#.. ......#. ........ ........",
    8: "........ ...#.... ..###... ..###... .#.#.#.. .#.#.#.. #..#..#. #..#..#. #..#..#. .#.#.#.. .#.#.#.. ..###... ..###... ...#.... ........ ........",
    9: "........ ...#..#. ...#.#.. ...##... ...#.... ..##.... .#.#.... #######. ...#.#.. ...##... ...#.... ..##.... .#.#.... #..#.... ........ ........",
    10: "........ #..#..#. .#.#.#.. ..###... ...#.... ..###... .#.#.#.. #..#..#. #..#..#. #..#..#. #..#..#. #..#..#. .#.#.#.. ..###... ........ ........",
    11: "........ ..#####. .#..#... #...#... .#..#... ..#####. .#..#... #...#... .#..#... ..#####. .#..#... #...#... .#..#... ..#####. ........ ........",
    12: "........ ...#..#. ...#..#. ...#..#. ...#..#. ...#..#. ...#..#. #######. #..#.... #..#.... #..#.... #..#.... #..#.... #..#.... ........ ........",
    13: "........ #######. ...#.#.. ...##... ...#.... ..##.... .#.#.... #..#.... #..#.... #..#.... #..#.... #..#..#. .#.#.#.. ..###... ........ ........",
    14: "........ #..#..#. .#.#.##. .#.#.##. ..###.#. ..###.#. ...#..#. ...#..#. ...#..#. ..###.#. ..###.#. .#.#.##. .#.#.##. #..#..#. ........ ........",
    15: "........ #######. #..#.... #..#.... #..#.... #..#.... #..#.... #..#.... .#.#.... ..##.... ...#.... ...##... ...#.#.. ...#..#. ........ ........",
}


def pz(v):
    pts = {(c, r) for r, row in enumerate(PZ_ROWS[v].split()) for c, x in enumerate(row) if x == "#"}
    if v == 0:
        # (a small + in the middle, Lumi 2026-12-03, so 마 is not the letter O)
        pts |= {(2, 7), (3, 7), (4, 7), (3, 6), (3, 8)}
    if v == 15:
        # (the stem the full height, Lumi 2026-12-03: a straight line runs to its end)
        pts |= {(3, r) for r in range(1, 14)}
    if v == 8:
        # (a true lozenge, Lumi 2026-12-03: its points on rows 1 and 13 and columns 0 and 6, 1:2 sides, the stem through it)
        side = [3, 2, 2, 1, 1, 0, 0, 0, 1, 1, 2, 2, 3]
        pts = {(c, r + 1) for r, c in enumerate(side)} | {(6 - c, r + 1) for r, c in enumerate(side)} | {(3, r) for r in range(1, 14)}
    return sorted(pts)


def _mark(kind, cy):
    # (seven wide on columns 0-6 like the 평자, Lumi 2026-12-03: a bar, a 1:1 ∧ or ∨ over four rows, a ring)
    if kind == 0:
        return [(x, cy) for x in range(7)]
    if kind == 1:
        return line((0, cy + 1), (3, cy - 2)) + line((3, cy - 2), (6, cy + 1))
    if kind == 2:
        return line((0, cy - 1), (3, cy + 2)) + line((3, cy + 2), (6, cy - 1))
    return ([(x, cy - 2) for x in range(1, 6)] + [(x, y) for x in (0, 6) for y in range(cy - 1, cy + 2)]
            + [(x, cy + 2) for x in range(1, 6)])


def gj(v):
    # (rows 1-13 like the 평자: the stem, a top mark about row 4 and a bottom mark about row 10)
    pts = {(3, y) for y in range(1, 14)}
    pts.update(_mark(v >> 2, 4)); pts.update(_mark(v & 3, 10))
    return sorted(pts)
