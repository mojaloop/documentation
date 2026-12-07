"""Helpers for redrawing Miro-style "board" diagrams (reference-architecture style) as editable SVG.

Coordinates are in the pixel space of the original image, so specs can be read straight off it.
All labels are real <text> elements, so they can be translated.
"""
from xml.sax.saxutils import escape

FONT = "'Open Sans', 'Segoe UI', Arial, sans-serif"
YELLOW = "#fff445"
GREY = "#e6e6e6"
DARK = "#1a1a1a"
MID = "#808080"
RED = "#f24726"
GREEN = "#8fd14f"
PALE = "#fff9b1"
BLUE = "#2d9bf0"
ORANGE = "#fac710"
PURPLE = "#9510ac"
LBLUE = "#a6ccf5"


def wrap(text, width, size):
    """Greedy word wrap using an average glyph width estimate."""
    cw = size * 0.47
    maxc = max(4, int(width / cw))
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            if line and len(line) + 1 + len(w) > maxc:
                out.append(line)
                line = w
            else:
                line = (line + " " + w) if line else w
        out.append(line)
    return out


class Board:
    def __init__(self, w, h, title=None):
        self.w, self.h, self.el, self.title_text = w, h, [], title

    def add(self, s):
        self.el.append(s)

    # ---------- text ----------
    def text(self, x, y, lines, size=13, anchor="middle", fill="#000", weight="normal", lh=None,
             italic=False, halo=False, underline=False, valign="middle", strike=False, angle=0):
        if isinstance(lines, str):
            lines = [lines]
        lh = lh or size * 1.3
        n = len(lines)
        y0 = y - (n - 1) * lh / 2 if valign == "middle" else y
        st = ' font-style="italic"' if italic else ""
        if halo:
            st += ' stroke="#fff" stroke-width="4" paint-order="stroke"'
        if underline or strike:
            st += ' text-decoration="%s"' % ("underline" if underline else "line-through")
        if angle:
            st += f' transform="rotate({angle} {x} {y})"'
        spans = "".join(f'<tspan x="{x}" y="{y0 + i * lh:.1f}">{escape(l)}</tspan>' for i, l in enumerate(lines))
        self.add(f'<text font-size="{size}" text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" '
                 f'font-weight="{weight}"{st}>{spans}</text>')

    def wtext(self, x, y, w, text, size=13, anchor="start", **kw):
        """Wrapped text block starting at top-left (x, y) (or centred on x if anchor=middle)."""
        lines = wrap(text, w, size)
        self.text(x, y + size * 0.65, lines, size=size, anchor=anchor, valign="top", lh=size * 1.22, **kw)
        return len(lines) * size * 1.22

    # ---------- shapes ----------
    def rect(self, x, y, w, h, fill=GREY, stroke="none", r=0, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{sw}"{d}/>')

    def banner(self, x, y, w, h, text, size=36, fill=GREY):
        self.rect(x, y, w, h, fill=fill)
        self.text(x + w / 2, y + h / 2, text, size=size, fill="#222")

    def node(self, x, y, w, h, title=None, sub=None, fill=YELLOW, r=30, size=12, tcolor=None, ty=None,
             stroke="none", weight="bold"):
        """Rounded node (BC column, DFSP block...). Title at top (or centred if ty='mid')."""
        self.rect(x, y, w, h, fill=fill, r=r, stroke=stroke)
        tc = tcolor or ("#fff" if fill in (DARK, MID, "#000", PURPLE, BLUE) else "#000")
        if title:
            if ty == "mid":
                lines = [title] if isinstance(title, str) else title
                if sub:
                    lines = lines + ([sub] if isinstance(sub, str) else sub)
                self.text(x + w / 2, y + h / 2, lines, size=size, fill=tc, weight=weight,
                          lh=size * (1.8 if len(lines) <= 2 else 1.3))
            else:
                yy = y + (ty if ty else 20)
                lines = wrap(title, w - 20, size) if isinstance(title, str) else title
                self.text(x + w / 2, yy, lines, size=size, fill=tc, weight=weight, valign="top")
                if sub:
                    self.text(x + w / 2, yy + len(lines) * size * 1.3 + 8, sub, size=size - 1, fill=tc, valign="top")

    def note(self, x, y, w, h, items, size=12, fill=GREY, bullets=True, color="#000"):
        """Grey box with bulleted (auto-wrapped) items."""
        self.rect(x, y, w, h, fill=fill)
        cy = y + 8
        ind = 20 if bullets else 8
        if isinstance(items, str):
            items = [items]
        for it in items:
            kw = {"fill": color}
            if isinstance(it, tuple):  # (text, style) style: bold | strike | green | red
                it, style = it
                kw = {"bold": {"weight": "bold", "fill": color}, "strike": {"strike": True, "fill": "#d0312d"},
                      "green": {"weight": "bold", "fill": "#2a9d6f"}, "red": {"fill": "#d0312d"},
                      "xout": {"strike": True, "fill": color}}[style]
            if bullets:
                self.text(x + 9, cy + size * 0.65, "•", size=size, anchor="start", valign="top", fill=color)
            cy += self.wtext(x + ind, cy, w - ind - 8, it, size=size, **kw) + 2

    def sticky(self, x, y, w, h, text, fill=PALE, size=13, head=None, color=None):
        self.rect(x, y, w, h, fill=fill)
        c = color or ("#fff" if fill in (RED, PURPLE, BLUE, DARK) else "#000")
        cy = y + 8
        if head:
            cy += self.wtext(x + 8, cy, w - 16, head, size=size, weight="bold", fill=c)
        self.wtext(x + 8, cy, w - 16, text, size=size, fill=c)

    def actor(self, cx, cy, label, size=13, bg="#f5f5f5", w=118, h=130):
        """Person icon on a light tile, label underneath."""
        self.rect(cx - w / 2, cy - h / 2, w, h, fill=bg)
        k = min(1.0, w / 118, h / 130)
        self.add(f'<g transform="translate({cx} {cy}) scale({k:.3f})"><circle cx="0" cy="-30" r="22" fill="#555"/>'
                 f'<path d="M-40,30 v-12 a40,32 0 0 1 80,0 v12 z" fill="#555"/></g>')
        if label:
            self.rect(cx - len(label) * size * 0.3 - 3, cy + 39, len(label) * size * 0.6 + 6, size + 5, fill="#e6e6e6")
            self.text(cx, cy + 47, label, size=size, fill="#222")

    # ---------- connectors ----------
    def arrow(self, pts, label=None, dotted=False, size=20, lpos="above", lxy=None, color="#444",
              start=False, end=True, sw=1, lcolor="#000", lsize=None):
        if isinstance(pts[0], (int, float)):
            pts = [(pts[0], pts[1]), (pts[2], pts[3])]
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        dash = ' stroke-dasharray="2,3"' if dotted else ""
        mk = (' marker-end="url(#ah)"' if end else "") + (' marker-start="url(#ah)"' if start else "")
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{dash}{mk}/>')
        if label:
            if lxy:
                lx, ly = lxy
            else:
                (x1, y1), (x2, y2) = pts[0], pts[-1]
                lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
                ly += -(size * 0.85) if lpos == "above" else (size * 0.9 if lpos == "below" else 0)
            lines = [label] if isinstance(label, str) else label
            if lxy is None and lpos == "above" and len(lines) > 1:
                ly -= (len(lines) - 1) * size * 0.65
            self.text(lx, ly, lines, size=lsize or size, fill=lcolor, halo=(lpos == "on"))

    def path(self, d, dotted=False, start=False, end=True, color="#888", sw=1, dash=None):
        """Free-form connector from an SVG path string (use for curves)."""
        da = f' stroke-dasharray="{dash or "2,3"}"' if (dotted or dash) else ""
        mk = (' marker-end="url(#ah)"' if end else "") + (' marker-start="url(#ah)"' if start else "")
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{da}{mk}/>')

    def link(self, x, y, text, size=11):
        self.text(x, y, text, size=size, anchor="start", fill="#1a5fd6", underline=True)

    # ---------- output ----------
    def svg(self):
        t = f"<title>{escape(self.title_text)}</title>" if self.title_text else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">{t}'
                '<defs><marker id="ah" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" '
                'orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="#444"/></marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>\n' + "\n".join(self.el) + "\n</svg>\n")

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.svg())
        print(path)


# ====================================================================== shared reference-architecture parts
ERR = "#e0533b"
CRYPTO = ("Validation crypto condition & fullment", "strike")
CRYPTO_OK = ("Validation crypto condition & fullment", "green")
ROOT = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(
    __import__("os").path.abspath(__file__)), "..", ".."))


def spec(asset_dir):
    """Return (P, want) for a spec module: P(name) -> svg path in asset_dir; want(name) honours CLI filters."""
    import os
    import sys
    d = os.path.join(ROOT, asset_dir)
    only = sys.argv[1:]
    return (lambda n: os.path.join(d, n + ".svg")), (lambda n: not only or n in only)


def dfsp(b, x, y, w, h, who, dark=False, size=11):
    b.node(x, y, w, h, ["DFSP", who] if who else "DFSP", fill=DARK if dark else MID, ty="mid", size=size,
           weight="normal", r=min(28, w / 4))


def fsp_col(b, x, y, h, w=158, size=11):
    b.node(x, y, w, h, "FSP Interop APIs BC", "(Transactional APIs)", size=size)


def plm(b, x, y, w=178, h=55, size=9):
    b.node(x, y, w, h, "Participant Lifecycle Management", size=size, ty=8, r=12)
    b.note(x + 14, y + 18, w - 28, h - 26, ["Query Participant Notification Callbacks URIs"], size=size)


def notif_full(b, x, y, w, h, ny, size=9):
    b.node(x, y, w, h, "Notifications BC", size=size, ty=10, r=24)
    b.note(x + 6, ny, w - 12, 30, ["Retry Management", "Delivery Report"], size=size - 1)


def settlements(b, x, y, w=179, h=78, size=9):
    b.node(x, y, w, h, "Settlements BC", size=size, ty=10, r=16)
    b.note(x + 36, y + 19, w - 62, h - 30, "Inspect the prepare and return prepare with accounts", size=size,
           bullets=False)


def cnote(b, x, y, w, h, lines, size=11, fill=GREEN, color="#000"):
    """Sticky with centred, explicitly broken lines."""
    b.rect(x, y, w, h, fill=fill)
    b.text(x + w / 2, y + h / 2, lines, size=size, fill=color)


def cylinder(b, x, y, w, h, label, fill=MID, size=12, color="#fff"):
    """Data-store cylinder."""
    ry = 4
    b.add(f'<path d="M{x},{y + ry} L{x},{y + h - ry} A{w / 2},{ry} 0 0 0 {x + w},{y + h - ry} L{x + w},{y + ry}" '
          f'fill="{fill}"/><ellipse cx="{x + w / 2}" cy="{y + ry}" rx="{w / 2}" ry="{ry}" fill="{fill}" '
          f'stroke="#ddd" stroke-width="1"/>')
    b.text(x + w / 2, y + h / 2, label, size=size, fill=color, weight="bold")


def bubble(b, x, y, w, h, lines, size=8, fill=GREEN, color="#000", r=10):
    """Rounded coloured sticky with centred text."""
    b.rect(x, y, w, h, fill=fill, r=r)
    b.text(x + w / 2, y + h / 2, lines, size=size, fill=color, lh=size * 1.25)
