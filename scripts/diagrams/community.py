"""Redrawn docs/community/contributing/assets/{consequential,critical}-change-process.jpg as SVG."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/community/contributing/assets")
PALEBLUE = ("#dae8fc", "#6c8ebf")


def person(b, cx, top, h=160):
    k = h / 160
    b.add(f'<g transform="translate({cx} {top}) scale({k:.3f})"><circle cx="0" cy="13" r="13" fill="#000"/>'
          '<path d="M-27,30 h54 a5,5 0 0 1 5,5 v62 h-12 v-55 h-4 v115 h-15 v-62 h-2 v62 h-15 v-115 h-4 v55 h-12 '
          'v-62 a5,5 0 0 1 5,-5 z" fill="#000"/></g>')


def council(b, cx, cy):
    """Simplified council chamber: curved benches with seated members."""
    b.add(f'<path d="M{cx - 92},{cy + 12} Q{cx},{cy - 40} {cx + 92},{cy + 12} L{cx + 92},{cy + 48} '
          f'Q{cx},{cy - 10} {cx - 92},{cy + 48} z" fill="#000"/>'
          f'<path d="M{cx - 92},{cy + 2} Q{cx},{cy - 50} {cx + 92},{cy + 2}" fill="none" stroke="#000" '
          f'stroke-width="8"/>')
    for i in range(8):
        x = cx - 80 + i * 23
        y = cy - 22 - 14 * (1 - abs(i - 3.5) / 3.5)
        b.add(f'<circle cx="{x}" cy="{y}" r="6" fill="#000"/><path d="M{x - 8},{y + 13} a8,6 0 0 1 16,0 z" '
              f'fill="#000"/>')


def meeting(b, cx, cy):
    """Two seated people talking (speech bubble)."""
    b.add(f'<ellipse cx="{cx}" cy="{cy - 58}" rx="18" ry="12" fill="#000"/>'
          f'<path d="M{cx - 6},{cy - 48} l-4,9 l10,-7 z" fill="#000"/>')
    for s in (-1, 1):
        x = cx + s * 32
        b.add(f'<circle cx="{x}" cy="{cy - 24}" r="10" fill="#000"/>'
              f'<path d="M{x - 10 * s},{cy - 12} h{14 * s} v30 h{-12 * s} l{-8 * s},40 h{-6 * s} l{6 * s},-48 z" '
              f'fill="#000"/>'
              f'<path d="M{x + 22 * s},{cy - 20} l{4 * s},40 l{-6 * s},40 M{x + 24 * s},{cy + 20} h{-30 * s}" '
              f'stroke="#000" stroke-width="5" fill="none"/>')


def gh(b, cx, cy):
    """Repository badge (dark disc) marking a tracked artefact."""
    b.add(f'<circle cx="{cx}" cy="{cy}" r="19" fill="#fff" stroke="#000" stroke-width="2"/>'
          f'<circle cx="{cx}" cy="{cy}" r="15" fill="#1b1f23"/>'
          f'<path d="M{cx - 7},{cy - 2} l1,-8 l4,4 h4 l4,-4 l1,8 a8,8 0 0 1 -14,0 z M{cx - 3},{cy + 6} v7 '
          f'M{cx + 3},{cy + 6} v7" fill="#fff" stroke="#fff" stroke-width="1.5"/>')


def doc(b, x, y, lines, w=141, h=170, badge=True, check=False, size=16, stack=0):
    for i in range(0, stack + 1):
        dx = i * 10
        b.add(f'<path d="M{x + dx},{y + dx} H{x + dx + w - 26} L{x + dx + w},{y + dx + 26} V{y + dx + h} '
              f'H{x + dx} z" fill="#fff" stroke="#000"/><path d="M{x + dx + w - 26},{y + dx} V{y + dx + 26} '
              f'H{x + dx + w}" fill="none" stroke="#000"/>')
    o = stack * 10
    b.text(x + o + w / 2, y + o + h / 2, lines, size=size, lh=size * 1.35)
    if badge:
        gh(b, x + o + w - 11, y + o + h - 8)
    if check:
        b.add(f'<path d="M{x - 30},{y + 52} l14,18 l38,-50" fill="none" stroke="#b9e0a5" stroke-width="7" '
              f'stroke-linecap="round" opacity="0.9"/>')


def step(b, n, y, text):
    b.add(f'<circle cx="85" cy="{y}" r="25" fill="#ffe6cc" stroke="#d79b00"/>')
    b.text(85, y, str(n), size=28)
    b.text(125, y, text, size=16, anchor="start")


def ar(b, x1, y1, x2, y2, label=None):
    b.add(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#000" stroke-width="3" marker-end="url(#ah)"/>')
    if label:
        b.text((x1 + x2) / 2, y1 - 20, label, size=16)


def fat(b, x, y, label, w=115, h=60):
    b.add(f'<path d="M{x},{y + 14} H{x + w - 40} V{y} L{x + w},{y + h / 2} L{x + w - 40},{y + h} V{y + h - 14} '
          f'H{x} z" fill="{PALEBLUE[0]}" stroke="{PALEBLUE[1]}"/>')
    b.text(x + (w - 40) / 2 + 10, y + h / 2, label, size=16)


def cycle(b, cx, cy):
    """Review / Discuss / Ammend cycle of three curved arrows."""
    f, s = PALEBLUE
    for d in [f"M{cx - 60},{cy + 50} C{cx - 120},{cy + 20} {cx - 100},{cy - 40} {cx - 80},{cy - 70} l-28,10 "
              f"l30,-58 l20,62 l-26,-12 C{cx - 80},{cy - 30} {cx - 90},{cy + 20} {cx - 40},{cy + 55} z",
              f"M{cx - 70},{cy - 95} C{cx - 40},{cy - 140} {cx + 20},{cy - 110} {cx + 40},{cy - 80} l16,-18 "
              f"l15,64 l-62,-12 l20,-12 C{cx + 10},{cy - 100} {cx - 30},{cy - 115} {cx - 70},{cy - 95} z",
              f"M{cx + 85},{cy - 5} C{cx + 110},{cy + 50} {cx + 60},{cy + 90} {cx - 10},{cy + 100} l5,22 "
              f"l-65,-35 l42,-40 l2,20 C{cx + 50},{cy + 70} {cx + 85},{cy + 40} {cx + 85},{cy - 5} z"]:
        b.add(f'<path d="{d}" fill="{f}" stroke="{s}"/>')
    b.text(cx - 85, cy - 5, "Review", size=16, angle=-80)
    b.text(cx + 15, cy - 75, "Discuss", size=16, angle=40)
    b.text(cx + 10, cy + 70, "Ammend", size=16, angle=-20)


def build(n, kind):
    critical = kind == "critical"
    W = 1895 if critical else 1576
    b = Board(W, 1746, f"{kind.title()} change process")
    prop = ["Critical Change", "Proposal"] if critical else ["Consequential", "Change Proposal"]
    members = "Design Authority Members" if critical else "Design Authority Member(s)"
    # step 1
    step(b, 1, 45, "Propose a product change to the Mojaloop Product Council...")
    person(b, 106, 112)
    b.text(106, 300, "Contributor(s)", size=16)
    doc(b, 200, 116, ["Product Council", "Ticket"])
    ar(b, 368, 208, 525, 207, "Propose")
    council(b, 627, 210)
    b.text(627, 275, "Mojaloop Product Council", size=16)
    doc(b, 653, 93, ["Mojaloop", "Product", "Roadmap"], w=68, h=83, badge=False, size=13)
    ar(b, 728, 208, 875, 206, "Agree")
    doc(b, 898, 120, ["Product Council", "Ticket"], check=True)
    # step 2
    step(b, 2, 415, "Propose code changes to the Mojaloop Design Authority...")
    person(b, 106, 475)
    b.text(106, 663, "Contributor(s)", size=16)
    doc(b, 200, 483, ["Product Council", "Ticket"], check=True)
    b.add('<path d="M384,550 v42 M364,571 h40" stroke="#000" stroke-width="1.5"/>')
    doc(b, 423, 483, prop)
    ar(b, 590, 571, 747, 570, "Propose")
    council(b, 849, 572)
    b.text(849, 638, "Mojaloop Design Authority", size=16)
    ar(b, 950, 571, 1097, 569, "Assign")
    if critical:
        person(b, 1140, 482)
        person(b, 1215, 482)
        b.text(1177, 668, members, size=16)
    else:
        person(b, 1140, 482)
        b.text(1140, 670, members, size=16)
    # step 3
    step(b, 3, 778, "Take part in a design review...")
    meeting(b, 176, 905)
    b.text(176, 990, ["Contributor(s) &", members], size=16, lh=22)
    cycle(b, 430, 930)
    fat(b, 576, 877, "Agree")
    if critical:
        person(b, 756, 812)
        person(b, 831, 812)
        b.text(793, 998, members, size=16)
        ar(b, 899, 908, 1079, 906, "Sign-off")
        doc(b, 1103, 810, prop, check=True)
    else:
        doc(b, 727, 816, prop, check=True)
    # step 4
    step(b, 4, 1122, "Implement and review your code changes...")
    person(b, 106, 1189)
    b.text(106, 1377, "Contributor(s)", size=16)
    doc(b, 182, 1197, prop, check=True)
    ar(b, 355, 1282, 512, 1281, "Implement")
    doc(b, 540, 1195, "Pull Request", stack=2)
    meeting(b, 841, 1270)
    b.text(841, 1354, ["Contributor(s) &", members], size=16, lh=22)
    cycle(b, 1088, 1293)
    fat(b, 1234, 1239, "Merge")
    doc(b, 1385, 1178, "Pull Request", stack=2, check=True)
    if critical:
        ar(b, 1670, 1262, 1562, 1262, "Record")
        person(b, 1714, 1184)
        person(b, 1789, 1184)
        b.text(1750, 1370, members, size=16)
    # traceable record
    b.text(393, 1489, "Fully traceable change record", size=16)
    b.add('<path d="M80,1493 q-10,0 -10,10 v95 q0,12 -8,12 q8,0 8,12 v90 q0,10 10,10 M724,1493 q10,0 10,10 v95 '
          'q0,12 8,12 q-8,0 -8,12 v90 q0,10 -10,10" fill="none" stroke="#000"/>')
    doc(b, 130, 1523, ["Product Council", "Ticket"], check=True)
    doc(b, 330, 1523, prop, check=True)
    doc(b, 533, 1523, "Pull Request", stack=2, check=True)
    b.save(P(n))


if want("consequential-change-process"):
    build("consequential-change-process", "consequential")
if want("critical-change-process"):
    build("critical-change-process", "critical")
