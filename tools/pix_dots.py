"""A pixel font's pixels read off its outlines (drawn by FreeType at 32 screen pixels a font pixel, each pixel's
centre read), for the dot-matrix face. grid(font, ch, unit) -> bool array (rows from the ascender to the descender,
columns across the advance), or None when the font lacks the character."""
import functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
S = 32


@functools.lru_cache(maxsize=None)
def _font(fn, unit):
    f = TTFont(fn); upm = f["head"].unitsPerEm
    asc, desc = f["hhea"].ascent / unit, -f["hhea"].descent / unit
    return f.getBestCmap(), f["hmtx"], int(round(asc)), int(round(asc + desc)), ImageFont.truetype(fn, int(upm / unit * S))


def grid(fn, ch, unit=100):
    cm, hmtx, asc, rows, F = _font(fn, unit)
    name = cm.get(ord(ch))
    if name is None:
        return None
    cols = max(1, int(round(hmtx[name][0] / unit)))
    img = Image.new("L", (cols * S, rows * S), 0)
    ImageDraw.Draw(img).text((0, asc * S), ch, font=F, fill=255, anchor="ls")
    a = np.asarray(img)
    return a[S // 2::S, S // 2::S][:rows, :cols] > 127
