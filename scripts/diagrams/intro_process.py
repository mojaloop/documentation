"""Redrawn docs/technical/reference-architecture/introduction/assets/process.png as SVG."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/introduction/assets")

GRADS = {"blue": ("#dae8fc", "#7ea6e0"), "green": ("#d5e8d4", "#97d077"), "orange": ("#ffcd28", "#ffa500"),
         "yellow": ("#fff2cc", "#ffd966")}

n = "process"
if want(n):
    b = Board(1389, 1105, "Reference architecture process")
    b.add("<defs>" + "".join(
        f'<linearGradient id="g{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'
        f'<stop offset="1" stop-color="{c}"/></linearGradient>' for k, (a, c) in GRADS.items()) +
        '<marker id="big" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" '
        'orient="auto"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#666"/></marker></defs>')

    def box(x, y, w, h, g, lines):
        b.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="url(#g{g})"/>')
        b.text(x + w / 2, y + h / 2, lines, size=21, lh=27)

    def link(d, label=None, lx=0, ly=0):
        b.add(f'<path d="{d}" fill="none" stroke="#666" stroke-width="5" marker-end="url(#big)"/>')
        if label:
            b.text(lx, ly, label, size=19, halo=True, lh=25)

    box(366, 17, 295, 167, "blue", "Adopters' needs")
    box(740, 17, 295, 167, "blue", "Existing Product")
    box(25, 185, 295, 167, "blue", ["Mojaloop's Principles,", "Vision & Strategy"])
    box(1071, 162, 295, 167, "blue", ["Technological", "Inovation & PoCs"])
    box(473, 388, 427, 155, "green", "Reference Architecture")
    box(473, 661, 427, 155, "orange", "Implementation Architecture")
    box(473, 934, 427, 155, "yellow", "Future Product")
    link("M321,325 L481,388", "principles", 389, 365)
    link("M553,185 L648,385", "requirements", 600, 273)
    link("M842,185 L732,385", "experience", 785, 279)
    link("M1071,307 L878,385", "opportunities", 1013, 336)
    link("M686,543 L686,656", "guides", 687, 583)
    link("M686,816 L686,929", "describes", 687, 854)
    link("M473,699 L356,699 L356,444 L468,444", "improve", 339, 559)
    link("M473,1011 L356,1011 L356,772 L468,772", ["customer", "& developer", "feedback"], 372, 883)
    b.save(P(n))
