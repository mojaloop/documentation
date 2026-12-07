"""Tiny helper library for hand-redrawn BPMN-style diagrams as editable SVG."""
from xml.sax.saxutils import escape

FONT = "'Fira Sans', 'Helvetica Neue', Arial, sans-serif"
LH = 14  # line height


class D:
    def __init__(self, w, h):
        self.w, self.h, self.el = w, h, []

    # ---------- primitives ----------
    def add(self, s):
        self.el.append(s)

    def text(self, x, y, lines, size=11.5, anchor="middle", fill="#000", rotate=False,
             weight="normal", halo=False, lh=LH):
        if isinstance(lines, str):
            lines = [lines]
        n = len(lines)
        y0 = y - (n - 1) * lh / 2
        extra = ' stroke="#fff" stroke-width="4" paint-order="stroke"' if halo else ""
        tr = f' transform="rotate(-90 {x} {y})"' if rotate else ""
        spans = "".join(
            f'<tspan x="{x}" y="{y0 + i * lh:.1f}">{escape(l)}</tspan>' for i, l in enumerate(lines))
        self.add(f'<text font-size="{size}" text-anchor="{anchor}" dominant-baseline="central" '
                 f'fill="{fill}" font-weight="{weight}"{extra}{tr}>{spans}</text>')

    def rect(self, x, y, w, h, fill="#fff", stroke="#000", sw=1):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def line(self, pts, arrow=True, dashed=False, label=None, lpos=None, color="#000"):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        dash = ' stroke-dasharray="4,3"' if dashed else ""
        mk = ' marker-end="url(#arr)"' if arrow else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1"{dash}{mk}/>')
        if label:
            lx, ly = lpos if lpos else ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
            self.text(lx, ly, label, size=11, halo=True)

    # ---------- BPMN shapes ----------
    def pool(self, title, lanes, header=50, label_w=20, left=0):
        """lanes: list of (name or [lines], y0, y1)."""
        x0 = left + label_w
        self.rect(left + 0.5, 0.5, self.w - 1, self.h - 1, fill="#fff")
        self.rect(left + 0.5, 0.5, label_w, self.h - 1, fill="#f2f2f2")
        self.text(left + label_w / 2, self.h / 2, title, rotate=True)
        for name, y0, y1 in lanes:
            self.rect(x0 + 0.5, y0 + 0.5, header, y1 - y0, fill="#777", stroke="#000")
            self.rect(x0 + header + 0.5, y0 + 0.5, self.w - x0 - header - 1, y1 - y0, fill="none")
            if name:
                self.text(x0 + header / 2, (y0 + y1) / 2, name, fill="#fff", rotate=True)

    def task(self, x, y, w, h, label, sub=False, fill="#fff", stroke="#000", size=11.5):
        self.rect(x + 0.5, y + 0.5, w, h, fill=fill, stroke=stroke)
        if sub:
            for xx in (x + 12.5, x + w - 11.5):
                self.add(f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y + h}" stroke="#000"/>')
        self.text(x + w / 2, y + h / 2, label, size=size)

    def gateway(self, cx, cy, label, r=40):
        self.add(f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}" '
                 f'fill="#fff" stroke="#000"/>')
        self.text(cx, cy, label)

    def _caption(self, cx, cy, r, label):
        if label:
            lines = [label] if isinstance(label, str) else label
            self.text(cx, cy + r + 9 + (len(lines) - 1) * LH / 2, lines)

    def link(self, cx, cy, label=None, r=22):
        """Intermediate link event: double circle with outlined arrow."""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r - 3}" fill="none" stroke="#000"/>')
        p = [(-11, -5), (1, -5), (1, -10), (11, 0), (1, 10), (1, 5), (-11, 5)]
        self.add('<polygon points="' + " ".join(f"{cx + a},{cy + b}" for a, b in p) +
                 '" fill="#fff" stroke="#000"/>')
        self._caption(cx, cy, r, label)

    def message(self, cx, cy, label=None, r=22):
        """Message start event: circle with envelope."""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000"/>')
        self.envelope(cx, cy, 24, 16)
        self._caption(cx, cy, r, label)

    def envelope(self, cx, cy, w, h, filled=False):
        x, y = cx - w / 2, cy - h / 2
        fill, line = ("#000", "#fff") if filled else ("#fff", "#000")
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#000"/>')
        self.add(f'<path d="M{x},{y} L{cx},{cy + h * 0.15} L{x + w},{y}" fill="none" stroke="{line}" stroke-width="1.5"/>')

    def message_end(self, cx, cy, label=None, labove=False):
        """Message end/throw shown as a black envelope without circle."""
        self.envelope(cx, cy, 38, 26, filled=True)
        if label:
            lines = [label] if isinstance(label, str) else label
            if labove:
                self.text(cx, cy - 22 - (len(lines) - 1) * LH / 2, lines)
            else:
                self.text(cx, cy + 22 + (len(lines) - 1) * LH / 2, lines)

    def cancel_end(self, cx, cy, label=None, r=22):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width="3"/>')
        k = 11
        for s in ("#000", "#fff"):
            w = 7 if s == "#000" else 5
            self.add(f'<path d="M{cx - k},{cy - k} L{cx + k},{cy + k} M{cx + k},{cy - k} L{cx - k},{cy + k}" '
                     f'stroke="{s}" stroke-width="{w}" stroke-linecap="butt"/>')
        self._caption(cx, cy, r, label)

    def terminate_end(self, cx, cy, label=None, r=20):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width="3"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r - 8}" fill="#000"/>')
        self._caption(cx, cy, r, label)

    # ---------- output ----------
    def svg(self, title=None):
        t = f"<title>{escape(title)}</title>" if title else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">{t}'
                '<defs><marker id="arr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" '
                'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/>'
                '</marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>'
                + "\n".join(self.el) + "</svg>\n")

    def save(self, path, title=None):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.svg(title))
