"""DisplayGalmuri (Lumi 2026-12-03): GalmuriMono11's pixels drawn as round dots, a dot-matrix face. Two fonts:
  DisplayGalmuri       the lit dots only (works everywhere)
  DisplayGalmuri LED   a colour font (COLR v0 + CPAL): under every glyph the cell's unlit dots in palette colour 0,
                       the lit dots in the text colour. Palette 0 is a see-through grey; 1 amber, 2 green, 3 red.
                       In CSS: color sets the lit dots, @font-palette-values override-colors 0 the unlit ones.
Each dot is one component of a shared "dot" glyph, so 20,000 glyphs stay small.
usage: build_dg.py out_dir"""
import sys, os, math
import numpy as np
from fontTools.ttLib import TTFont, newTable
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.ttLib.tables import otTables
from fontTools.colorLib.builder import buildCOLR, buildCPAL
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pix_dots as P

SRC = os.environ.get("GALMURI_MONO11", os.path.join(os.path.dirname(os.path.abspath(__file__)), "dl_galmuri/x/GalmuriMono11.ttf"))
SRC14 = os.environ.get("GALMURI14", os.path.join(os.path.dirname(os.path.abspath(__file__)), "dl_galmuri/x/Galmuri14.ttf"))
import ascii7 as A7
import ext7 as X7
UNIT = 100                 # GalmuriMono11: a pixel is 100 units (12 px em, UPM 1200)
# (the cell 8 x 16 half width and 16 x 16 full width, Lumi 2026-12-03: GalmuriMono11's 6 x 14 and 12 x 14 set in the
# middle, one dot of margin above and below and one (half) or two (full) at each side; the baseline under row 13)
# (1 em = 14.55 dots: 1.1 times 1.002's size, where the whole 16-dot cell was the em and text looked small in the
# Windows font preview, Lumi 2026-12-03; the line is 16 dots, 1.1 em)
# (the baseline under row 13: one row of ascent over the 평자, two of descent, Lumi 2026-12-03; the Latin set on it)
UPM, ASC, DESC = 1455, 1400, -200
LOWER = 1      # rows the half-width Latin and signs move down to stand on that baseline (box drawing and blocks stay)
ROWS = 16
HALF, FULL = 8, 16
PUA_PZ, PUA_GJ = 0xF100, 0xF110      # 평자 0-F (U+F110-F11F held the 갖은자 until 1.005) (Galmuri uses U+E000-E0DB and U+F020-F03D)
R = 0.42 * UNIT            # a dot's radius at 400 (0.84 of the pitch: the dots almost touch, the grid stays visible)
R_THIN, R_BLACK = 0.225 * UNIT, 0.55 * UNIT   # at 100 and 900
VER = "Version 1.005"
COPY = ("Copyright (c) 2019-2025 Lee Minseo (Galmuri, quiple@quiple.dev). "
        "Copyright 2026 dj-lumiere (the dot-matrix version).")
LIC = "This Font Software is licensed under the SIL Open Font License, Version 1.1."
LIC_URL = "https://openfontlicense.org"
PALETTES = [(0.5, 0.5, 0.5, 0.22),                  # 0: see-through grey, on light and dark backgrounds alike
            (0x3a / 255, 0x26 / 255, 0x18 / 255, 1.0),   # 1: amber LED's unlit dots
            (0x12 / 255, 0x2e / 255, 0x1c / 255, 1.0),   # 2: green
            (0x38 / 255, 0x14 / 255, 0x14 / 255, 1.0)]   # 3: red


def dot_glyph():
    """a circle of radius R about (0, 0), four quadratic arcs (TrueType, clockwise)"""
    pen = TTGlyphPen(None); k = R * math.tan(math.pi / 8)
    pts = [(R * math.cos(a), R * math.sin(a)) for a in np.radians(np.arange(0, -360, -45))]
    # (eight on-curve points round the circle, each arc's off-curve point at the corner of its tangents)
    on = [(R * math.cos(a), R * math.sin(a)) for a in np.radians(np.arange(0, -360, -90))]
    pen.moveTo(on[0])
    for i in range(4):
        a0 = -90 * i
        c = R / math.cos(math.radians(22.5))
        m1 = (c * math.cos(math.radians(a0 - 22.5)), c * math.sin(math.radians(a0 - 22.5)))
        mid = (R * math.cos(math.radians(a0 - 45)), R * math.sin(math.radians(a0 - 45)))
        m2 = (c * math.cos(math.radians(a0 - 67.5)), c * math.sin(math.radians(a0 - 67.5)))
        end = on[(i + 1) % 4]
        pen.qCurveTo(m1, mid); pen.qCurveTo(m2, end)
    pen.closePath()
    return pen.glyph()


def composite(cells, dot="dot"):
    g = Glyph(); g.numberOfContours = -1; g.components = []
    for r, c in cells:
        comp = GlyphComponent(); comp.glyphName = dot
        comp.x = int(round((c + 0.5) * UNIT)); comp.y = int(round(ASC - (r + 0.5) * UNIT)); comp.flags = 0
        g.components.append(comp)
    if not g.components:
        g = Glyph(); g.numberOfContours = 0
    return g


def build(out_dir, led):
    src = TTFont(SRC); cm = src.getBestCmap()
    order = [".notdef", "dot", "dot.off", "grid.half", "grid.full"]
    # ("dot" carries the weight axis; "dot.off" draws the LED font's unlit dots and keeps its size at every weight)
    glyphs = {".notdef": composite([]), "dot": dot_glyph(), "dot.off": dot_glyph()}
    adv = {".notdef": (HALF * UNIT, 0), "dot": (0, 0), "dot.off": (0, 0)}
    glyphs["grid.half"] = composite([(r, c) for r in range(ROWS) for c in range(HALF)], "dot.off"); adv["grid.half"] = (HALF * UNIT, 0)
    glyphs["grid.full"] = composite([(r, c) for r in range(ROWS) for c in range(FULL)], "dot.off"); adv["grid.full"] = (FULL * UNIT, 0)
    import hexdigits as HX
    extra = {PUA_PZ + v: ("half", [(y, x) for x, y in HX.pz(v)]) for v in range(16)}
    # (the 갖은자 dropped in 1.005, Lumi 2026-12-04: the 평자 themselves cannot be forged by adding strokes now)
    cmap, layers, lit = {}, {}, []
    for cp in sorted(cm):
        if cp < 0x20 or 0xD800 <= cp <= 0xDFFF:
            continue
        g = P.grid(SRC, chr(cp), UNIT)
        if g is None:
            continue
        name = f"uni{cp:04X}" if cp <= 0xFFFF else f"u{cp:05X}"
        if name in glyphs:
            continue
        full = g.shape[1] > 6
        # (the cell filled, Lumi 2026-12-03: printable ASCII drawn by hand at 평자's height, full-width glyphs from
        # Galmuri14 (14 x 14 ink in the 16 x 16 cell), the rest GalmuriMono11's glyph set in the middle)
        g14 = P.grid(SRC14, chr(cp), UNIT) if full else None
        # (the Latin in a 7 x 13 box like the 평자, on the baseline under row 13: ascii7, and ext7 for accented Latin,
        # the hand-drawn letters and signs, box drawing and blocks)
        e16 = None if full or chr(cp) in A7.G else X7.cells(cp)
        if not full and chr(cp) in A7.G:
            cells = [(r, c) for r, row in enumerate(A7.G[chr(cp)]) for c, ch in enumerate(row) if ch == "#"]
        elif e16 is not None:
            cells = list(e16)
        elif g14 is not None and g14.shape[1] == 15:
            cells = [(r, c) for r, c in zip(*np.nonzero(g14[:16, :15]))]
        else:
            dx = 2 if full else 1
            cells = [(r + 1 + (0 if full else LOWER), c + dx) for r, c in zip(*np.nonzero(g[:14]))]
        w = (FULL if full else HALF) * UNIT
        glyphs[name] = composite(cells); adv[name] = (w, 0)
        g = np.zeros((ROWS, FULL if full else HALF), bool)
        for r, c in cells:
            g[r, c] = True
        order.append(name); cmap[cp] = name
        if led:
            grid = "grid.full" if full else "grid.half"
            # (the unlit dots first, in palette colour 0; the lit dots over them in the text colour)
            # (the lit dots as a glyph of their own: a layer naming its own base glyph lost dots in FreeType)
            glyphs[name + ".lit"] = composite([(r, c) for r, c in zip(*np.nonzero(g[:ROWS]))]); adv[name + ".lit"] = (w, 0)
            lit.append(name + ".lit")
            layers[name] = [(grid, 0), (name + ".lit", 0xFFFF)]
    for cp, (kind, cells) in sorted(extra.items()):
        name = f"uni{cp:04X}"; w = (FULL if kind == "full" else HALF) * UNIT
        glyphs[name] = composite(cells); adv[name] = (w, 0); order.append(name); cmap[cp] = name
        if led:
            glyphs[name + ".lit"] = composite(cells); adv[name + ".lit"] = (w, 0); lit.append(name + ".lit")
            layers[name] = [("grid.full" if kind == "full" else "grid.half", 0), (name + ".lit", 0xFFFF)]
    # (coding ligatures, Lumi 2026-12-03: each as wide as the letters it replaces, so the columns stay; ligs.py)
    import ligs as LG
    fea = []
    for seq, draw_lig in LG.LIGS.items():
        n = len(seq); g = draw_lig()
        name = "lig." + "_".join(f"{ord(c):04X}" for c in seq)
        cells = [(r, c) for r, c in zip(*np.nonzero(g))]
        glyphs[name] = composite(cells); adv[name] = (n * HALF * UNIT, 0); order.append(name)
        if led:
            grid = f"grid.x{n}"
            if grid not in glyphs:
                glyphs[grid] = composite([(r, c) for r in range(ROWS) for c in range(n * HALF)], "dot.off")
                adv[grid] = (n * HALF * UNIT, 0); order.append(grid)
            glyphs[name + ".lit"] = composite(cells); adv[name + ".lit"] = (n * HALF * UNIT, 0); lit.append(name + ".lit")
            layers[name] = [(grid, 0), (name + ".lit", 0xFFFF)]
        fea.append("    sub " + " ".join(cmap[ord(c)] for c in seq) + f" by {name};")
    order += lit
    fam = "DisplayGalmuri LED" if led else "DisplayGalmuri"
    ps = fam.replace(" ", "") + "-Regular"
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({n: adv[n] for n in order})
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC, lineGap=0)
    fb.setupNameTable({"familyName": fam, "styleName": "Regular", "uniqueFontIdentifier": f"{VER};{ps}",
                       "fullName": f"{fam} Regular", "psName": ps, "version": VER, "copyright": COPY,
                       "licenseDescription": LIC, "licenseInfoURL": LIC_URL,
                       "designer": "Lee Minseo (Galmuri); dj-lumiere (dots)"})
    fb.setupOS2(version=4, sTypoAscender=ASC, sTypoDescender=DESC, sTypoLineGap=0, usWinAscent=ASC, usWinDescent=-DESC,
                fsType=0, achVendID="NONE", fsSelection=0x40 | 0x80, xAvgCharWidth=HALF * UNIT)
    # (marked fixed pitch with a monospaced PANOSE, as Kkomi Pen Mono is: Windows Terminal lists only those; the
    # full-width 16 x 16 cell is two half cells, as in every CJK monospace font)
    fb.setupPost(isFixedPitch=1)
    fb.font["OS/2"].panose.bFamilyType = 2; fb.font["OS/2"].panose.bProportion = 9
    # (the code pages Galmuri declares: Latin 1 and 2, Cyrillic, Greek, Turkish, Japanese, Korean; with none, GDI and
    # the Windows font preview drew nothing)
    fb.font["OS/2"].ulCodePageRange1 = 0x000A001F; fb.font["OS/2"].ulCodePageRange2 = 0
    # (weight = the lit dot's size, Lumi 2026-12-03: 100 a dot 45% of the pitch across, 400 84%, 900 110% so neighbours
    # touch and a stroke reads as one line; only "dot" varies, every glyph is made of it, so the axis costs nothing)
    from fontTools.ttLib.tables.TupleVariation import TupleVariation
    fb.setupFvar(axes=[("wght", 100, 400, 900, "Weight")],
                 instances=[dict(location={"wght": w}, stylename=n) for w, n in
                            ((100, "Thin"), (200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"),
                             (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold"), (900, "Black"))])
    g = fb.font["glyf"]["dot"]; coords = list(g.coordinates)
    def deltas(k):
        return [(round(x * (k - 1)), round(y * (k - 1))) for x, y in coords] + [(0, 0)] * 4
    fb.setupGvar({"dot": [TupleVariation({"wght": (-1.0, -1.0, 0.0)}, deltas(R_THIN / R)),
                          TupleVariation({"wght": (0.0, 1.0, 1.0)}, deltas(R_BLACK / R))]})
    fb.setupStat([dict(tag="wght", name="Weight", values=[dict(value=w, name=n, flags=(2 if w == 400 else 0)) for w, n in
                  ((100, "Thin"), (200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"),
                   (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold"), (900, "Black"))])])
    fb.font["head"].flags |= 1 << 3
    if led:
        fb.font["COLR"] = buildCOLR(layers, version=0)
        fb.font["CPAL"] = buildCPAL([[c for c in PALETTES[i:i + 1]] for i in range(len(PALETTES))])
    for n in order:
        g = fb.font["glyf"][n]
        if g.numberOfContours != 0:
            g.recalcBounds(fb.font["glyf"])
            # (the left side bearing is the ink's left edge: left at 0, FreeType moved the colour layers by it)
            fb.font["hmtx"][n] = (fb.font["hmtx"][n][0], g.xMin)
    os.makedirs(out_dir, exist_ok=True)
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
    body = "\n".join(sorted(fea, key=lambda s: -s.count(" uni")))          # (the longest first)
    addOpenTypeFeaturesFromString(fb.font, "languagesystem DFLT dflt;\nlanguagesystem latn dflt;\n"
                                  f"lookup ligs {{\n{body}\n}} ligs;\nfeature liga {{ lookup ligs; }} liga;\n"
                                  "feature calt { lookup ligs; } calt;\n")
    path = os.path.join(out_dir, ps + ".ttf"); fb.save(path)
    print(path, len(order), "glyphs", os.path.getsize(path) // 1024, "KB")


if __name__ == "__main__":
    out = sys.argv[1]
    build(out, led=False)
    build(out, led=True)
