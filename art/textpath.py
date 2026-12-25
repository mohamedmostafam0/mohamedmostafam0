"""Archivo text as SVG outlines, shaped with HarfBuzz (kerning, variable axes).

GitHub's image proxy won't load webfonts inside an SVG, so every word in the
README art is drawn as glyph outlines. build.sh downloads the font (OFL).
"""
import os

import uharfbuzz as hb

FONT_PATH = os.environ.get(
    "ARCHIVO_TTF", os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "Archivo.ttf"))

with open(FONT_PATH, "rb") as fh:
    _BLOB = hb.Blob(fh.read())
_FACE = hb.Face(_BLOB)
UPEM = _FACE.upem

_fonts = {}


def _font(wght, wdth):
    key = (wght, wdth)
    if key not in _fonts:
        f = hb.Font(_FACE)
        f.set_variations({"wght": wght, "wdth": wdth})
        _fonts[key] = f
    return _fonts[key]


class _RelPen:
    """Pen that writes compact path data in font units (y up), relative commands."""

    def __init__(self, ox):
        self.ox = ox
        self.d = []
        self.cur = (0, 0)
        self.start = (0, 0)

    def _rel(self, p):
        x, y = round(p[0] + self.ox), round(p[1])
        dx, dy = x - self.cur[0], y - self.cur[1]
        return (x, y), dx, dy

    def _pair(self, dx, dy):
        s = str(dx)
        t = str(dy)
        return s + ("" if t.startswith("-") else " ") + t

    def moveTo(self, p):
        (x, y), dx, dy = self._rel(p)
        self.d.append("m" + self._pair(dx, dy))
        self.cur = (x, y)
        self.start = (x, y)

    def lineTo(self, p):
        (x, y), dx, dy = self._rel(p)
        if dx == 0 and dy == 0:
            return
        if dy == 0:
            self.d.append("h" + str(dx))
        elif dx == 0:
            self.d.append("v" + str(dy))
        else:
            self.d.append("l" + self._pair(dx, dy))
        self.cur = (x, y)

    def qCurveTo(self, *pts):
        pts = list(pts)
        if len(pts) == 1:
            self.lineTo(pts[0])
            return
        for i in range(len(pts) - 1):
            c = pts[i]
            if i < len(pts) - 2:
                n = pts[i + 1]
                e = ((c[0] + n[0]) / 2, (c[1] + n[1]) / 2)
            else:
                e = pts[i + 1]
            cx, cy = round(c[0] + self.ox), round(c[1])
            ex, ey = round(e[0] + self.ox), round(e[1])
            self.d.append("q" + self._pair(cx - self.cur[0], cy - self.cur[1]) + " " + self._pair(ex - self.cur[0], ey - self.cur[1]))
            self.cur = (ex, ey)

    def curveTo(self, *pts):
        a, b, c = [(round(p[0] + self.ox), round(p[1])) for p in pts]
        cx, cy = self.cur
        self.d.append("c" + " ".join(self._pair(p[0] - cx, p[1] - cy) for p in (a, b, c)))
        self.cur = c

    def closePath(self):
        self.d.append("z")
        self.cur = self.start

    def endPath(self):
        pass


def text_el(text, x, y, size, wght=600, wdth=100, tracking=0.0, anchor="start", attrs="", halo_px=0, halo=None):
    """A <path> for text, outlines in font units under a transform. Returns (svg, width_px)."""
    font = _font(wght, wdth)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    s = size / UPEM
    pen = _RelPen(0)
    xu = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        pen.ox = xu + pos.x_offset
        font.draw_glyph_with_pen(info.codepoint, pen)
        xu += pos.x_advance
        if i < n - 1:
            xu += tracking * UPEM
    width = xu * s
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    d = "".join(pen.d)
    d = "M" + d[1:] if d.startswith("m") else d
    h = ""
    if halo:
        h = f' stroke="{halo}" stroke-width="{halo_px / s:.0f}" stroke-linejoin="round" paint-order="stroke"'
    sc = f"{s:.5f}".rstrip("0")
    el = f'<path transform="translate({x:.1f} {y:.1f}) scale({sc} -{sc})"{h} {attrs} d="{d}"/>'
    return el, width


class GlyphBook:
    """Defines each glyph once per SVG (font units) and places text with <use>."""

    def __init__(self, prefix="g"):
        self.prefix = prefix
        self.ids = {}
        self.defs_list = []

    def _gid(self, font_key, gid):
        key = (font_key, gid)
        if key not in self.ids:
            font = _font(*font_key)
            pen = _RelPen(0)
            font.draw_glyph_with_pen(gid, pen)
            d = "".join(pen.d)
            if not d:
                self.ids[key] = None
                return None
            d = "M" + d[1:] if d.startswith("m") else d
            ident = f"{self.prefix}{len(self.defs_list)}"
            self.defs_list.append(f'<path id="{ident}" d="{d}"/>')
            self.ids[key] = ident
        return self.ids[key]

    def text(self, text, x, y, size, wght=600, wdth=100, tracking=0.0, anchor="start", attrs="", halo=None, halo_px=0,
             flush=False):
        """flush=True puts the first glyph's ink, not its advance box, at x."""
        font = _font(wght, wdth)
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(font, buf, {"kern": True, "liga": True})
        s = size / UPEM
        if flush and buf.glyph_infos:
            ext = font.get_glyph_extents(buf.glyph_infos[0].codepoint)
            if ext:
                x -= ext.x_bearing * s
        uses = []
        xu = 0.0
        n = len(buf.glyph_infos)
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            ident = self._gid((wght, wdth), info.codepoint)
            if ident:
                gx = round(xu + pos.x_offset)
                uses.append(f'<use href="#{ident}"' + (f' x="{gx}"' if gx else "") + "/>")
            xu += pos.x_advance
            if i < n - 1:
                xu += tracking * UPEM
        width = xu * s
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        sc = f"{s:.5f}".rstrip("0")
        tf = f'transform="translate({x:.1f} {y:.1f}) scale({sc} -{sc})"'
        body = "".join(uses)
        out = ""
        if halo:
            # halo as its own layer under the fill, so one glyph's halo never cuts the next
            out = (f'<g {tf} fill="{halo}" stroke="{halo}" stroke-width="{halo_px / s:.0f}" '
                   f'stroke-linejoin="round" opacity=".78">{body}</g>')
        return out + f'<g {tf} {attrs}>{body}</g>', width

    def defs(self):
        return "".join(self.defs_list)
