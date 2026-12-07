"""Redrawn docs/product/features/Interscheme/InterschemeAccounts-Clearing.png as SVG."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *
from xml.sax.saxutils import escape

P, want = spec("docs/product/features/Interscheme")
BL = ("#b1ddf0", "#10739e")
GR = ("#d5e8d4", "#82b366")
YE = ("#fff2cc", "#d6b656")
RE = ("#f8cecc", "#b85450")
PU = ("#d0cee2", "#56517e")
POS = ("#dae8fc", "#6c8ebf")
SET = ("#ffe6cc", "#d79b00")
VIOLET = "#9673a6"


def box(b, x, y, w, h, c, dash=None):
    b.rect(x, y, w, h, fill=c[0], stroke=c[1], sw=2, dash=dash)


def ledger(b, x, y, c, w=100, h=98):
    box(b, x, y, w, h, c)
    b.add(f'<path d="M{x},{y + 25} H{x + w} M{x + w / 2},{y + 25} V{y + h}" stroke="#000" stroke-width="2"/>')


def capital(b, cx, cy):
    b.add(f'<circle cx="{cx}" cy="{cy}" r="80" fill="{GR[0]}" stroke="{GR[1]}" stroke-width="2"/>')
    b.text(cx, cy, ["working", "capital"], size=22, lh=30)


def rich(b, x, y, parts, size=22, lh=29):
    for i, (bold, plain) in enumerate(parts):
        b.add(f'<text x="{x}" y="{y + i * lh}" font-size="{size}" dominant-baseline="central">'
              f'<tspan font-weight="bold">{escape(bold)}</tspan>{escape(plain)}</text>')


def flow(b, d, color=VIOLET):
    b.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" marker-end="url(#fl{color[1:]})"/>')


def dot(b, x, y, color=VIOLET):
    b.add(f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>')


n = "InterschemeAccounts-Clearing"
if want(n):
    b = Board(2342, 1322, "Interscheme accounts - clearing")
    cols = [VIOLET, "#005700", "#d79b00", "#6f0000"]
    b.add("<defs>" + "".join(f'<marker id="fl{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" '
                             f'markerHeight="9" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
                             for c in cols) + "</defs>")
    # participants
    box(b, 21, 21, 400, 298, BL)
    b.text(221, 55, "Payer DFSP", size=36)
    capital(b, 221, 201)
    box(b, 1881, 21, 400, 298, BL)
    b.text(2081, 55, "Payee DFSP", size=36)
    capital(b, 2081, 190)
    # rules
    b.text(1097, 33, "The Account Updating Rule that must be applied for each ledger entry", size=24, weight="bold")
    for i, (t, c) in enumerate([("If the debtor participant is not in the scheme, substitute with it’s proxy "
                                 "representative", "#000"),
                                ("If the creditor participant is not in the scheme, substitute with it’s proxy "
                                 "representative", "#000"),
                                ("If both debtor participant and creditor participant have been substituted with the "
                                 "same", "#b20000")]):
        b.text(718, 89 + i * 31, "•", size=22, anchor="start")
        b.text(745, 89 + i * 31, t, size=22, anchor="start", fill=c)
    b.text(745, 183, "proxy representative, then do nothing.", size=22, anchor="start", fill="#b20000")
    # scheme A
    box(b, 21, 421, 700, 320, YE)
    b.text(370, 711, "Jurisdictional Scheme A (A)", size=36)
    for x, c in [(61, POS), (181, SET), (461, SET), (581, POS)]:
        ledger(b, x, 461, c)
    b.text(160, 589, "Payer DFSP", size=22)
    b.text(360, 550, ["(A)", "Jurisdictional", "currency"], size=22, lh=29)
    b.text(580, 610, ["International", "Payments", "(Proxy AR)"], size=22, lh=29)
    dot(b, 140, 507)
    flow(b, "M140,507 C250,480 450,495 620,520")
    # regional
    box(b, 801, 301, 700, 640, GR)
    b.text(1150, 336, "Regional Scheme (R)", size=36)
    b.add('<path d="M801,401 H1501 M1155,401 V941" stroke="#000" stroke-width="2" stroke-dasharray="12,8"/>')
    b.rect(801, 301, 700, 640, fill="none", stroke="#000", sw=2, dash="12,8")
    b.text(950, 430, ["Jurisdiction A", "International Payments"], size=22, lh=30)
    b.text(1350, 430, ["Jurisdiction B", "International Payments"], size=22, lh=30)
    for x, c in [(841, POS), (961, SET), (1241, SET), (1361, POS)]:
        ledger(b, x, 461, c)
    b.text(1154, 645, "FXP", size=22)
    for x, y, c in [(1045, 665, SET), (1165, 665, SET), (1045, 785, POS), (1165, 785, POS)]:
        ledger(b, x, y, c)
    b.text(900, 793, ["(A)", "Jurisdictional", "currency"], size=22, lh=29)
    b.text(1380, 787, ["(B)", "Jurisdictional", "currency"], size=22, lh=29)
    dot(b, 919, 527)
    flow(b, "M919,527 C1000,580 1040,700 1060,838")
    dot(b, 1241, 861)
    flow(b, "M1241,861 C1250,720 1290,580 1400,540")
    # proxies
    for cx, t in [(765, ["proxy", "AR"]), (1545, ["proxy", "RB"])]:
        b.add(f'<ellipse cx="{cx}" cy="{540 if cx < 1000 else 537}" rx="44" ry="80" fill="#fff" stroke="#000" '
              f'stroke-width="2"/>')
        b.text(cx, 540 if cx < 1000 else 537, t, size=22, lh=29)
    # scheme B
    box(b, 1581, 421, 700, 320, RE)
    b.text(1930, 711, "Jurisdictional Scheme B (B)", size=36)
    for x, c in [(1621, POS), (1741, SET), (2021, SET), (2141, POS)]:
        ledger(b, x, 461, c)
    b.text(1720, 610, ["International", "Payments", "(Proxy BR)"], size=22, lh=29)
    b.text(1930, 550, ["(B)", "Jurisdictional", "currency"], size=22, lh=29)
    b.text(2128, 589, "Payee DFSP", size=22)
    dot(b, 1701, 521)
    flow(b, "M1701,521 C1800,495 1950,500 2170,545")
    # FXP
    box(b, 951, 1001, 400, 320, PU)
    capital(b, 1151, 1170)
    b.text(1150, 1291, "FXP", size=36)
    # explanation boxes
    b.rect(1651, 321, 690, 120, fill="#fff", stroke="#000", sw=2)
    rich(b, 1657, 366, [("Quote (B$): (proxied) ", "Payer DFSP --> Payee DFSP"),
                        ("Transfer (B$): ", "Proxy RB (Payer DFSP) --> Payee DFSP")])
    b.rect(1, 733, 620, 228, fill="#fff", stroke="#000", sw=2)
    rich(b, 5, 804, [("FX Quote: ", "Payer DFSP --> FXP"), ("Quote (B$): ", "Payer DFSP --> (proxied) Payee DFSP"),
                     ("FX Transfer (A$): ", " Payer DFSP --> Proxy AR (FXP)"), ("Transfer (B$): ", "no ledger record")])
    b.rect(981, 921, 684, 160, fill="#fff", stroke="#000", sw=2)
    rich(b, 985, 958, [("FX Quote: ", "Payer DFSP --> FXP"), ("Quote (B$): ", "Payer DFSP --> Payee DFSP"),
                       ("FX Transfer (A$): ", " Proxy AR (Payer DFSP) --> FXP"),
                       ("Transfer (B$): ", "FXP --> Proxy RB (Payee DFSP)")])
    # key
    b.rect(1841, 781, 432, 500, fill="#fff", stroke="#000", sw=2)
    b.text(2072, 815, "Key", size=36, weight="bold", underline=True)
    for i, (t, c) in enumerate([("Prefunding", "#005700"), ("Clearing", "#4c0099"), ("Settlement", "#d79b00"),
                                ("Capital Flows", "#6f0000")]):
        y = 891 + i * 60
        b.text(1940, y, t, size=22, fill=c)
        mc = c if c != "#4c0099" else VIOLET
        dot(b, 2040, y, mc)
        flow(b, f"M2040,{y} C2100,{y - 10} 2200,{y - 20} 2220,{y + 18}", mc)
    ledger(b, 1913, 1129, POS, w=58, h=56)
    b.text(1995, 1156, "POSITION", size=22, anchor="start")
    ledger(b, 1913, 1196, SET, w=58, h=56)
    b.text(1993, 1222, "SETTLEMENT", size=22, anchor="start")
    b.save(P(n))
