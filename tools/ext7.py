"""DisplayGalmuri's other half-width glyphs fitted to ascii7's 7 x 13 box (Lumi 2026-12-03): accented letters on
ascii7's letters (a capital pressed to 11 rows, rows 3-13, under a mark on rows 1-2; a small letter's mark on rows
2-3), extra16's hand-drawn letters and signs stretched from their 11-row capitals and 8-row x-height to 13 and 9 rows,
box drawing and blocks as extra16 draws them. cells(cp) -> [(row, col)] in the cell, or None."""
import unicodedata
import numpy as np
import ascii7 as A7
import extra16 as E

PRESS = [0, 1, 2, 3, 5, 6, 7, 9, 10, 11, 12]          # a capital's 13 rows kept when pressed to 11


def _grid(rows):
    return np.array([[x == "#" for x in r] for r in rows])


def accented(ch):
    d = unicodedata.normalize("NFD", ch)
    base, marks = d[0], d[1:]
    if not marks or base not in A7.G or any(m not in E.ABOVE and m not in E.BELOW for m in marks):
        return None
    g = _grid(A7.G[base]).copy()
    tall = base.isupper() or base in "bdfhklt"
    if any(m in E.ABOVE for m in marks):
        if tall:
            body = g[1:14][PRESS]
            g[1:14] = False; g[3:14] = body
        if base in "ij":
            g[3] = False                            # (the dot of i j leaves for the mark)
    for m in marks:
        if m in E.ABOVE:
            r0 = 1 if tall else 2
            for i, row in enumerate(E.ABOVE[m]):
                for c, x in enumerate(row):
                    if x == "#": g[r0 + i, c] = True
        else:
            for i, row in enumerate(E.BELOW[m]):
                for c, x in enumerate(row):
                    if x == "#": g[14 + i, c] = True
    return [(r, c) for r, c in zip(*np.nonzero(g))]


# extra16's drawings: capitals on rows 2-12, x-height rows 5-12, descenders 13-14 (the old 11-row box)
CAP_ROWS = [2, 3, 4, 4, 5, 6, 7, 8, 8, 9, 10, 11, 12]      # new rows 1-13 taken from these old rows
XH_ROWS = [5, 6, 7, 8, 8, 9, 10, 11, 12]                    # new rows 5-13


def own(cp):
    pts = E.OWN.get(chr(cp))
    if pts is None:
        return None
    old = np.zeros((16, 8), bool)
    for r, c in pts: old[r, c] = True
    ch = chr(cp)
    if not unicodedata.category(ch).startswith("L"):
        return list(pts)                                   # (signs keep their place: their middle is the capitals')
    top = min(r for r, c in pts)
    new = np.zeros((16, 8), bool)
    if top <= 2:
        for i, r in enumerate(CAP_ROWS): new[1 + i] = old[r]
    else:
        for i, r in enumerate(XH_ROWS): new[5 + i] = old[r]
    new[14:16] = old[13:15]                                # descenders
    return [(r, c) for r, c in zip(*np.nonzero(new))]


def cells(cp):
    if 0x2500 <= cp <= 0x259F:
        return E.cells(cp)
    import latin7
    hand = latin7.cells(chr(cp))           # (the Latin-1 and Extended-A glyphs drawn dot by dot in the 7 x 13 box)
    if hand is not None:
        return hand
    return own(cp) if chr(cp) in E.OWN else accented(chr(cp))
