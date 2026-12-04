"""DisplayGalmuri's characters grouped by Unicode block (Korean block names), for its homepage."""
import sys
sys.path.insert(0, "../exp20")
import make_page as MP

EXTRA = [(0x2C60, 0x2C7F, "라틴 확장-C"), (0x4E00, 0x9FFF, "CJK 통합 한자"), (0xAC00, 0xD7A3, "한글 음절"),
         (0xD7B0, 0xD7FF, "한글 자모 확장-B"), (0xF900, 0xFAFF, "CJK 호환 한자"), (0xFE10, 0xFE1F, "세로쓰기 형태"),
         (0xFE30, 0xFE4F, "CJK 호환 형태"), (0xF100, 0xF10F, "평자 (16진 숫자)"), (0xE000, 0xF8FF, "사용자 정의 영역 (갈무리)")]


def block_of(c):
    for a, b, n in EXTRA + MP.BLOCKS:
        if a <= c <= b:
            return n, a
    return f"기타 (U+{c >> 8:02X}xx)", c


def groups(cm):
    """[(block name, code points)] in code point order, the controls and spaces left out"""
    g, first = {}, {}
    for c in sorted(cm):
        if c <= 0x20 or 0x7F <= c <= 0xA0:
            continue
        n, a = block_of(c)
        g.setdefault(n, []).append(c); first.setdefault(n, a)
    return [(n, g[n]) for n in sorted(g, key=lambda n: first[n])]
