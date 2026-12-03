"""DisplayGalmuri's other half-width glyphs in the 8 x 16 cell (Lumi 2026-12-03), beside ascii16:
  accented Latin   the new base letter and a mark (rows 0-1 over a capital, rows 2-3 over a small letter)
  letters and signs drawn by hand (Æ Ø ß ± × ÷ ° « » ...)
  box drawing and blocks generated from their Unicode names, reaching the cell's edges so they join
cells(cp) -> [(row, col)] or None (then the glyph comes from Galmuri)."""
import unicodedata
import ascii16 as A

# (marks two rows tall: over a capital on rows 0-1, over a small letter on rows 2-3; below on rows 13-14)
ABOVE = {"̀": ["..#....", "...#..."], "́": ["....#..", "...#..."], "̂": ["...#...", "..#.#.."],
         "̃": ["..##.#.", ".#..#.."], "̈": [".......", "..#.#.."], "̊": ["..###..", "..#.#.."],
         "̌": ["..#.#..", "...#..."], "̄": [".......", ".#####."], "̆": [".#...#.", "..###.."],
         "̇": [".......", "...#..."], "̋": ["...#.#.", "..#.#.."]}
BELOW = {"̧": ["...#...", "..##..."], "̨": ["....#..", "....##."], "̦": ["...#...", "..#...."]}

OWN = {}


def own(ch, rows, top):
    rows = rows.split(); assert all(len(r) == 7 for r in rows), ch
    OWN[ch] = [(top + i, c) for i, r in enumerate(rows) for c, x in enumerate(r) if x == "#"]


C, X = 2, 5
own("Æ", "..####. .#.#... .#.#... .#.#... .#.#... .####.. .##.... .#.#... .#.#... .#.#... .#.###.", C)
own("æ", ".##.##. ...#..# ..####. .#.#... .#.#... .#.#... .#.#..# ..#.##.", X)
own("Ø", "..###.# .#...#. .#..##. .#..##. .#.#.#. .#.#.#. .#.#.#. .##..#. .##..#. .#...#. #.###..", C)
own("ø", "..###.# .#..##. .#.#.#. .#.#.#. .#.#.#. .##..#. .#...#. #.###..", X)
own("ß", "..##... .#..#.. .#..#.. .#..#.. .#.#... .#.##.. .#...#. .#...#. .#...#. .#...#. .#.##..", C)
own("Ð", ".####.. .#...#. .#...#. .#...#. .#...#. ####.#. .#...#. .#...#. .#...#. .#...#. .####..", C)
own("ð", "..#.#.. ...#... ..#.#.. .....#. ..####. .#...#. .#...#. .#...#. .#...#. .#...#. ..###..", C)
own("Þ", ".#..... .#..... .####.. .#...#. .#...#. .#...#. .#...#. .####.. .#..... .#..... .#.....", C)
own("þ", ".#..... .#..... .#..... .####.. .#...#. .#...#. .#...#. .#...#. .#...#. .#...#. .####.. .#..... .#.....", C)
own("Œ", "..####. .#.#... .#.#... .#.#... .#.#... .#.###. .#.#... .#.#... .#.#... .#.#... ..####.", C)
own("œ", "..#.##. .#.#..# .#.#..# .#.###. .#.#... .#.#... .#.#..# ..#.##.", X)
own("ı", "..##... ...#... ...#... ...#... ...#... ...#... ...#... ..###..", X)
own("Ł", ".#..... .#..... .#..... .#..... .#.#... .##.... #...... .#..... .#..... .#..... .#####.", C)
own("ł", "..##... ...#... ...#... ...#... ...#.#. ...##.. ..##... .#.#... ...#... ...#... ..###..", C)
own("Đ", ".####.. .#...#. .#...#. .#...#. .#...#. ####.#. .#...#. .#...#. .#...#. .#...#. .####..", C)
own("đ", ".....#. ...#### .....#. ..####. .#...#. .#...#. .#...#. .#...#. .#...#. .#...#. ..####.", C)
own("Ħ", ".#...#. ####### .#...#. .#...#. .#...#. .#####. .#...#. .#...#. .#...#. .#...#. .#...#.", C)
own("ħ", ".#..... ####... .#..... .####.. .#...#. .#...#. .#...#. .#...#. .#...#. .#...#. .#...#.", C)
own("¡", "...#... ....... ...#... ...#... ...#... ...#... ...#... ...#... ...#... ...#... ...#...", X - 1)
own("¿", "...#... ....... ...#... ...#... ...#... ...#... ..#.... .#..... .#..... .#...#. ..###..", X - 1)
own("±", "...#... ...#... ...#... .#####. ...#... ...#... ...#... ....... .#####.", 4)
own("×", ".#...#. ..#.#.. ...#... ..#.#.. .#...#.", 6)
own("÷", "...#... ....... .#####. ....... ...#...", 6)
own("°", "..###.. ..#.#.. ..###..", C)
own("·", "...#...", 8)
own("«", "...#..# ..#..#. .#..#.. ..#..#. ...#..#", 6)
own("»", "#..#... .#..#.. ..#..#. .#..#.. #..#...", 6)
own("¢", "...#... ..####. .#.#... .#.#... .#.#... .#.#... ..####. ...#...", 4)
own("£", "...##.. ..#..#. ..#.... ..#.... .####.. ..#.... ..#.... ..#.... .##.... #.#..#. .#.##..", C)
own("¥", ".#...#. .#...#. ..#.#.. ..#.#.. .#####. ...#... .#####. ...#... ...#... ...#... ...#...", C)
own("§", "..###.. .#...#. .#..... ..##... .#..#.. .#...#. ..#..#. ...##.. .....#. .#...#. ..###..", C)
own("©", "..###.. .#...#. #.###.# #.#...# #.#...# #.###.# .#...#. ..###..", 3)
own("®", "..###.. .#...#. #.##..# #.#.#.# #.##..# #.#.#.# .#...#. ..###..", 3)
own("¬", ".#####. .....#. .....#.", 7)
own("µ", ".#...#. .#...#. .#...#. .#...#. .#...#. .#..##. .##.#.# .#..... .#.....", X)
own("¶", "..####. .###.#. .###.#. .###.#. ..##.#. ...#.#. ...#.#. ...#.#. ...#.#. ...#.#. ...#.#.", C)
own("¦", "...#... ...#... ...#... ...#... ...#... ....... ....... ...#... ...#... ...#... ...#... ...#...", C)
own("ª", "..##... ....#.. ..###.. .#..#.. ..###.. ....... .####..", C)
own("º", "..##... .#..#.. .#..#.. ..##... ....... .####..", C)
own("¹", "..#.... .##.... ..#.... ..#.... .###...", C)
own("²", ".##.... ...#... ..#.... .#..... .###...", C)
own("³", ".##.... ...#... ..#.... ...#... .##....", C)
own("¨", "..#.#..", C)
own("´", "....#.. ...#...", C)
own("¯", ".#####.", C)
own("¸", "...#... ..##...", 13)
own("¤", ".#...#. ..###.. ..#.#.. ..###.. .#...#.", 6)
own("€", "...###. ..#.... .#..... ####... .#..... ####... .#..... ..#.... ...###.", 3)
own("₩", "#.....# #.....# #..#..# ####### #.#.#.# ####### #.#.#.# ##...## #.....#", 3)
own("‘", "....#.. ...#... ...#...", C)
own("’", "...#... ...#... ..#....", C)
own("“", "...#.#. ..#.#.. ..#.#..", C)
own("”", "..#.#.. ..#.#.. .#.#...", C)
own("–", ".#####.", 8)
own("—", "#######", 8)
own("…", "....... .#.#.#.", 11)
own("•", "..##... .####.. .####.. ..##...", 6)
own("′", "...#... ...#... ..#....", C)
own("″", "..#.#.. ..#.#.. .#.#...", C)


def _letter(ch):
    """a base letter's dots from ascii16, the dot of i and j left off when a mark goes over"""
    rows = A.G.get(ch)
    if rows is None:
        return None
    pts = [(r, c) for r, row in enumerate(rows) for c, x in enumerate(row) if x == "#"]
    return pts


def accented(ch):
    d = unicodedata.normalize("NFD", ch)
    base, marks = d[0], d[1:]
    if not marks or base not in A.G or any(m not in ABOVE and m not in BELOW for m in marks):
        return None
    pts = _letter(base)
    if base in "ij" and any(m in ABOVE for m in marks):
        top = min(r for r, c in pts); pts = [(r, c) for r, c in pts if r != top]
    cap = base.isupper() or base in "bdfhklt"
    for m in marks:
        if m in ABOVE:
            r0 = 0 if cap else 2
            if base in "bdfhkl":
                r0 = 0
            pts += [(r0 + i, c) for i, row in enumerate(ABOVE[m]) for c, x in enumerate(row) if x == "#"]
        else:
            pts += [(13 + i, c) for i, row in enumerate(BELOW[m]) for c, x in enumerate(row) if x == "#"]
    return sorted(set(pts))


# box drawing: light = one dot on column 3 / row 7, heavy = two (3-4 / 7-8), double = two apart (2 and 4 / 6 and 8)
DIRS = {"UP": "u", "DOWN": "d", "LEFT": "l", "RIGHT": "r", "HORIZONTAL": "lr", "VERTICAL": "ud"}
WEIGHTS = {"LIGHT": "l", "HEAVY": "h", "DOUBLE": "d", "SINGLE": "l"}


def _arms(name):
    t = name.replace("BOX DRAWINGS ", "").split()
    arms, pending, cur = {}, [], None
    for w in t:
        if w in WEIGHTS:
            if pending and all(arms.get(x) is None for x in pending):
                for x in pending:
                    arms[x] = WEIGHTS[w]
                pending = []
            cur = WEIGHTS[w]
        elif w in DIRS:
            pending = list(DIRS[w])
            for x in pending:
                arms[x] = cur if cur and t.index(w) > 0 and t[t.index(w) - 1] in WEIGHTS else None
            if arms[pending[0]] is not None:
                pending = []
    last = cur or "l"
    return {k: (v or last) for k, v in arms.items()}


def box(cp):
    name = unicodedata.name(chr(cp), "")
    pts = set()
    if "DIAGONAL" in name:
        import numpy as np
        if "UPPER RIGHT TO LOWER LEFT" in name or "CROSS" in name:
            pts |= {(int(round(15 - y)), int(round(y * 7 / 15))) for y in np.linspace(0, 15, 31)}
        if "UPPER LEFT TO LOWER RIGHT" in name or "CROSS" in name:
            pts |= {(int(round(y)), int(round(y * 7 / 15))) for y in np.linspace(0, 15, 31)}
        return sorted(pts)
    dash = 2 if "DOUBLE DASH" in name else 3 if "TRIPLE DASH" in name else 4 if "QUADRUPLE DASH" in name else 0
    arc = "ARC" in name
    name = name.replace(" ARC", "").replace(" DOUBLE DASH", "").replace(" TRIPLE DASH", "").replace(" QUADRUPLE DASH", "")
    a = _arms(name)
    if not a:
        return None
    has = lambda k: k in a
    for k, w in a.items():
        if w == "d":
            if k == "r":
                pts |= {(6, c) for c in range(4 if has("u") else 2 if has("d") else 3, 8)}
                pts |= {(8, c) for c in range(4 if has("d") else 2 if has("u") else 3, 8)}
            if k == "l":
                pts |= {(6, c) for c in range(0, (2 if has("u") else 4 if has("d") else 3) + 1)}
                pts |= {(8, c) for c in range(0, (2 if has("d") else 4 if has("u") else 3) + 1)}
            if k == "d":
                pts |= {(r, 2) for r in range(8 if has("l") else 6 if has("r") else 7, 16)}
                pts |= {(r, 4) for r in range(8 if has("r") else 6 if has("l") else 7, 16)}
            if k == "u":
                pts |= {(r, 2) for r in range(0, (6 if has("l") else 8 if has("r") else 7) + 1)}
                pts |= {(r, 4) for r in range(0, (6 if has("r") else 8 if has("l") else 7) + 1)}
            continue
        rows = (7, 8) if w == "h" else (7,)
        cols = (3, 4) if w == "h" else (3,)
        for rr in rows:
            if k == "r":
                pts |= {(rr, c) for c in range(3, 8)}
            if k == "l":
                pts |= {(rr, c) for c in range(0, 4 + (1 if w == "h" else 0))}
        for cc in cols:
            if k == "d":
                pts |= {(r, cc) for r in range(7, 16)}
            if k == "u":
                pts |= {(r, cc) for r in range(0, 8 + (1 if w == "h" else 0))}
    if dash:
        # (a dashed line: only every other run of dots along it)
        n = 16 if ("u" in a or "d" in a) else 8; seg = n / dash
        pts = {(r, c) for r, c in pts if ((r if n == 16 else c) % seg) < seg * 0.6}
    if arc:
        pts.discard((7, 3))
        if has("d") and has("r"): pts.add((8, 4))
        if has("d") and has("l"): pts.add((8, 2))
        if has("u") and has("r"): pts.add((6, 4))
        if has("u") and has("l"): pts.add((6, 2))
        pts -= {(7, 3), (8, 3), (7, 4), (6, 3), (7, 2)} - ({(7, 4)} if has("r") else set()) - ({(7, 2)} if has("l") else set()) \
            - ({(8, 3)} if has("d") else set()) - ({(6, 3)} if has("u") else set())
    return sorted(pts)


def blocks(cp):
    allc = [(r, c) for r in range(16) for c in range(8)]
    ch = chr(cp); name = unicodedata.name(ch, "")
    if cp == 0x2588: return allc
    if "SHADE" in name:
        k = {"LIGHT": 4, "MEDIUM": 2, "DARK": 1}[name.split()[0]]
        if k == 1: return [(r, c) for r, c in allc if (r + c) % 4 != 0]
        if k == 2: return [(r, c) for r, c in allc if (r + c) % 2 == 0]
        return [(r, c) for r, c in allc if r % 2 == 0 and (c + r // 2) % 2 == 0]
    if name.startswith("UPPER HALF"): return [(r, c) for r, c in allc if r < 8]
    if name.startswith("LOWER") and "BLOCK" in name:
        frac = {"ONE EIGHTH": 1, "ONE QUARTER": 2, "THREE EIGHTHS": 3, "HALF": 4, "FIVE EIGHTHS": 5, "THREE QUARTERS": 6, "SEVEN EIGHTHS": 7}
        for k, v in frac.items():
            if k in name: return [(r, c) for r, c in allc if r >= 16 - 2 * v]
    if name.startswith("LEFT") and "BLOCK" in name:
        frac = {"ONE EIGHTH": 1, "ONE QUARTER": 2, "THREE EIGHTHS": 3, "HALF": 4, "FIVE EIGHTHS": 5, "THREE QUARTERS": 6, "SEVEN EIGHTHS": 7}
        for k, v in frac.items():
            if k in name: return [(r, c) for r, c in allc if c < v]
    if name.startswith("RIGHT HALF"): return [(r, c) for r, c in allc if c >= 4]
    if name.startswith("UPPER ONE EIGHTH"): return [(r, c) for r, c in allc if r < 2]
    if name.startswith("RIGHT ONE EIGHTH"): return [(r, c) for r, c in allc if c == 7]
    if name.startswith("QUADRANT"):
        q = {"UPPER LEFT": lambda r, c: r < 8 and c < 4, "UPPER RIGHT": lambda r, c: r < 8 and c >= 4,
             "LOWER LEFT": lambda r, c: r >= 8 and c < 4, "LOWER RIGHT": lambda r, c: r >= 8 and c >= 4}
        parts = name.replace("QUADRANT ", "").split(" AND ")
        return [(r, c) for r, c in allc if any(q[p](r, c) for p in parts if p in q)]
    return None


def cells(cp):
    ch = chr(cp)
    if ch in OWN:
        return OWN[ch]
    if 0x2500 <= cp <= 0x257F:
        return box(cp)
    if 0x2580 <= cp <= 0x259F:
        return blocks(cp)
    return accented(ch)
