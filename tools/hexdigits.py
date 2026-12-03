"""평자 and 갖은자, the sixteen hexadecimal digits of the 8 x 16 terminal (Lumi's "8×16 단말기 화면" page, its pz() and
gj() as they are): (x, y) pixels, x across, y down from the cell's top row. 평자 is half width (8 x 16, ink 7 x 14),
갖은자 full width (16 x 16, ink 15 x 14). The branches: upper left 8, upper right 4, lower left 2, lower right 1."""


def pz(v):
    p = [(3, y) for y in range(1, 15)]
    if v == 0:
        p += [(2, 4), (4, 4), (1, 5), (5, 5), (0, 6), (6, 6), (0, 7), (6, 7), (0, 8), (6, 8), (0, 9), (6, 9), (1, 10), (5, 10), (2, 11), (4, 11)]
        return p
    arm = [(2, 6), (1, 5), (0, 4), (0, 3), (0, 2), (0, 1)]
    for bit, right, low in ((8, 0, 0), (4, 1, 0), (2, 0, 1), (1, 1, 1)):
        if v & bit:
            p += [((6 - x) if right else x, (15 - y) if low else y) for x, y in arm]
    return p


def gj(v):
    p = [(x, 1) for x in range(15)] + [(x, 14) for x in range(15)]
    for y in range(2, 14):
        p += [(0, y), (14, y), (7, y)]
    one = [(6, 6), (5, 5), (4, 4), (4, 3), (3, 2), (4, 2), (5, 2)]
    zero = [(6, 6), (5, 5), (3, 2), (4, 2), (5, 2), (3, 3), (5, 3), (3, 4), (4, 4), (5, 4)]
    for bit, right, low in ((8, 0, 0), (4, 1, 0), (2, 0, 1), (1, 1, 1)):
        for x, y in (one if v & bit else zero):
            p.append(((14 - x) if right else x, (15 - y) if low else y))
    return sorted(set(p))
