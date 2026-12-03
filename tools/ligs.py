"""Coding ligatures for DisplayGalmuri drawn on the dot grid (Lumi 2026-12-03 "let's look at ligatures"): each one as
wide as the letters it replaces (8 columns a letter), the level strokes running on across the cells, on the
capitals' middle (row 7; = and its kin on rows 5 and 9, the 7 x 13 box's two thirds)."""
import numpy as np

MID, UP, DN = 7, 5, 9            # the minus's row; the equals' two rows


def canvas(n):
    return np.zeros((16, 8 * n), bool)


def hline(g, r, c0, c1):
    g[r, c0:c1 + 1] = True


def slant(g, a, b):
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        g[round(y0 + (y1 - y0) * i / n), round(x0 + (x1 - x0) * i / n)] = True


def head_right(g, x, r, size=4):
    """an arrowhead pointing right with its point at (x, r)"""
    slant(g, (x - size, r - size), (x, r)); slant(g, (x - size, r + size), (x, r))


def head_left(g, x, r, size=4):
    slant(g, (x + size, r - size), (x, r)); slant(g, (x + size, r + size), (x, r))


def arrow(n, right=True, left=False, double=False):
    g = canvas(n); w = 8 * n
    x0 = 4 if left else 0; x1 = w - 5 if right else w - 2
    if double:
        hline(g, UP, x0 + 1 if left else 0, x1 - 1 if right else x1); hline(g, DN, x0 + 1 if left else 0, x1 - 1 if right else x1)
        if right: head_right(g, w - 2, MID, 5)
        if left: head_left(g, 1, MID, 5)
    else:
        hline(g, MID, 1 if left else 0, w - 2 if right else w - 1)
        if right: head_right(g, w - 2, MID)
        if left: head_left(g, 1, MID)
    return g


def eq(n, lines=(UP, DN), slash=False):
    g = canvas(n); w = 8 * n
    for r in lines: hline(g, r, 0, w - 2)
    if slash:
        c = w // 2 - 1
        slant(g, (c + 3, 2), (c - 3, 12))
    return g


def le(n, ge=False, eqlines=1):
    """≤ / ≥ over n cells: the point of the angle on the left (≤) or right (≥), a bar under it"""
    # (⩽ ⩾: the angle at 2:1, ten columns over five rows each way, rows 1-11, its point on row 6; the bar under it
    # slanted along the lower arm, two rows down, Lumi 2026-12-03: "<\\ and >/")
    g = canvas(n)
    a, b = (13, 3) if not ge else (1, 11)
    slant(g, (a, 1), (b, 6)); slant(g, (b, 6), (a, 11))
    slant(g, (b, 8), (a, 13))
    return g


LIGS = {
    "->": lambda: arrow(2), "<-": lambda: arrow(2, right=False, left=True), "<->": lambda: arrow(3, left=True),
    "-->": lambda: arrow(3), "<--": lambda: arrow(3, right=False, left=True),
    "=>": lambda: arrow(2, double=True), "<=>": lambda: arrow(3, left=True, double=True),
    "==>": lambda: arrow(3, double=True), "<==": lambda: arrow(3, right=False, left=True, double=True),
    "==": lambda: eq(2), "===": lambda: eq(3, (4, 7, 10)), "!=": lambda: eq(2, slash=True), "!==": lambda: eq(3, (4, 7, 10), slash=True),
    "<=": lambda: le(2), ">=": lambda: le(2, ge=True),
}

if __name__ == "__main__":
    import ascii7 as A
    from newdigits import draw
    from PIL import Image, ImageDraw, ImageFont
    cell = lambda ch: np.array([[x == "#" for x in r] for r in A.G[ch]])
    lab = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 18)
    ims = []
    for k, f in LIGS.items():
        a = draw([cell(c) for c in k], 6); b = draw([f()], 6)
        im = Image.new("RGB", (a.width + b.width + 160, max(a.height, b.height)), (255, 255, 255))
        im.paste(a, (70, 0)); im.paste(b, (a.width + 140, 0))
        ImageDraw.Draw(im).text((6, 40), k, font=lab, fill=(0, 0, 0)); ImageDraw.Draw(im).text((a.width + 80, 40), "→", font=lab, fill=(0, 0, 0))
        ims.append(im)
    cols = 3; rows = (len(ims) + cols - 1) // cols
    W = max(i.width for i in ims); H = max(i.height for i in ims)
    big = Image.new("RGB", (cols * (W + 10), rows * (H + 8)), (255, 255, 255))
    for i, im in enumerate(ims): big.paste(im, ((i % cols) * (W + 10), (i // cols) * (H + 8)))
    big.save("../look/ligs.png")
