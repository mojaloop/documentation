"""Redrawn diagrams for assorted docs/technical pages (API spec figures, BizOps, SDK scheme adapter, bulk)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

PA, want = spec("docs/technical/api/assets")

n = "sequence-diagram-figure-1"
if want(n):
    b = Board(2032, 446, "Bulk transfer states")
    S = 18

    def state(x, y, t):
        b.rect(x, y, 175, 123, fill="#fff", stroke="#000", r=14, sw=3)
        b.text(x + 87, y + 62, t, size=S, weight="bold")

    def lab(x, y, lines):
        b.rect(x - 58, y - len(lines) * 13, 116, len(lines) * 26, fill="#fff")
        b.text(x, y, lines, size=S, lh=25)

    b.add('<circle cx="89" cy="218" r="61" fill="#fff" stroke="#000" stroke-width="3"/>')
    state(303, 156, "RECEIVED")
    state(628, 156, "PENDING")
    state(1176, 15, "ACCEPTED")
    state(1498, 15, "PROCESSING")
    state(1832, 15, "COMPLETED")
    state(1176, 303, "REJECTED")
    b.add('<polygon points="999,174 1043,218 999,262 955,218" fill="#fff" stroke="#000" stroke-width="3"/>')
    for x1, x2, y in [(150, 300, 218), (478, 625, 218), (805, 952, 218), (1097, 1173, 77), (1351, 1495, 77),
                      (1673, 1829, 77), (1097, 1173, 365)]:
        b.arrow([(x1, y), (x2, y)], color="#000", sw=1.5)
    b.path("M999,174 L999,146", end=False, color="#000")
    b.path("M999,262 L999,312", end=False, color="#000")
    lab(217, 222, ["Payee FSP", "receives", "the bulk", "transfer", "from  the", "Payer FSP"])
    lab(543, 222, ["Payee FSP", "validates", "the bulk", "transfer"])
    lab(869, 222, ["Payee FSP", "finishes", "validation", "of the bulk", "transfer"])
    lab(1037, 81, ["Payee FSP", "accepts to", "process", "the bulk", "transfer"])
    lab(1416, 81, ["Payee FSP", "starts to", "transfer", "funds to", "the Payees"])
    lab(1746, 81, ["Payee FSP", "completes", "transfer of", "funds to", "the Payees"])
    lab(1037, 367, ["Payee FSP", "rejects to", "process the", "bulk transfer"])
    b.save(PA(n))


# ====================================================================== draw.io style helpers
DIO = {"red": ("#f8cecc", "#b85450"), "blue": ("#dae8fc", "#6c8ebf"), "green": ("#d5e8d4", "#82b366"),
       "yellow": ("#fff2cc", "#d6b656"), "purple": ("#e1d5e7", "#9673a6"), "white": ("#ffffff", "#000000"),
       "grey": ("#f5f5f5", "#666666")}


def dbox(b, x, y, w, h, text, style="white", r=8, size=12, bold=False, dash=None, sw=1):
    f, s = DIO[style]
    b.rect(x, y, w, h, fill=f, stroke=s, r=r, sw=sw, dash=dash)
    if text:
        b.text(x + w / 2, y + h / 2, text, size=size, weight="bold" if bold else "normal", lh=size * 1.3)


def group(b, x, y, w, h, label, r=24, ly=None, size=11):
    b.rect(x, y, w, h, fill="none", stroke="#000", r=r, dash="4,3")
    b.text(x + w / 2, ly or (y + h - 12), label, size=size, lh=size * 1.3)


def port(b, x, y, text, w=63, h=20):
    dbox(b, x, y, w, h, text, "yellow", r=3, size=11)


def larr(b, pts, both=False, dashed=False, color="#000"):
    b.arrow(pts, start=both, dotted=dashed, color=color)


PS, _ = spec("docs/technical/technical/sdk-scheme-adapter/assets")
PU = lambda sub, n: os.path.join(ROOT, "docs/technical/technical/sdk-scheme-adapter/usage", sub, n + ".svg")
PV, _ = spec("docs/.vuepress/public")


def callout(b, x, y, w, h, lines, anchor, size=13):
    """Rounded yellow note with dotted red border and a dotted red leader to 'anchor'."""
    b.rect(x, y, w, h, fill="#ffffc0", stroke="#ff0000", r=16, sw=2.5, dash="2,4")
    b.text(x + 10, y + 16, lines, size=size, anchor="start", valign="top", lh=size * 1.4)
    b.path(anchor, end=False, color="#ff0000", sw=2.5, dash="2,4")


n = "overview-drawio"
if want(n):
    b = Board(811, 741, "SDK scheme adapter bulk overview")
    b.rect(0.5, 0.5, 810, 449, fill="#f5f5f5", stroke="#666")
    b.text(12, 24, "Outbound", size=20, anchor="start")
    callout(b, 197, 22, 465, 143, ["This is async request.", "This will wait for SDK scheme adapter to guarantee the "
                                   "processing", "of the request.", "- Schema validation (Should fail the whole batch)",
                                   "- Wait for 202s / sync failures from mojaloop switch", "- Put in kafka topic"],
            "M316,165 L316,193 L230,193 L230,220")
    b.add('<circle cx="230" cy="220" r="4" fill="#fff" stroke="#f00" stroke-width="2"/>')
    dbox(b, 40, 210, 120, 50, "Core Connector", "blue", size=12)
    dbox(b, 314, 210, 180, 50, "SDK Scheme Adapter", "green", size=12)
    larr(b, [(160, 222), (312, 222)])
    larr(b, [(314, 248), (160, 248)])
    b.text(203, 261, "Callback", size=13)
    dbox(b, 284, 251, 120, 30, ["De-multiplex per", "fsp"], "white", size=13)
    larr(b, [(494, 222), (719, 222)], dashed=True)
    larr(b, [(719, 249), (494, 248)], dashed=True)
    b.text(660, 202, "Outbound bulk requests to mojaloop", size=16)
    callout(b, 109, 341, 362, 100, ["Callback only occurs once all de-multiplexed", "responses are received from switch",
                                    "Only the messages with 202 messages will have", "callbacks"],
            "M249,250 L249,295 L291,295 L291,341")
    b.add('<circle cx="249" cy="250" r="4" fill="#fff" stroke="#f00" stroke-width="2"/>')
    b.rect(0.5, 490.5, 810, 250, fill="#f5f5f5", stroke="#666")
    b.text(12, 520, "Inbound", size=20, anchor="start")
    dbox(b, 340, 620, 180, 50, "SDK Scheme Adapter", "green", size=12)
    dbox(b, 278, 600, 120, 30, ["De-multiplex per", "individual transfer"], "white", size=13)
    dbox(b, 599, 620, 180, 50, "Core Connector", "blue", size=12)
    larr(b, [(78, 645), (338, 645)], dashed=True)
    b.text(162, 662, "Incoming bulk requests to payeefsp", size=16)
    larr(b, [(520, 645), (597, 645)])
    b.save(PS(n))

n = "scheme-adapter-to-scheme-adapter-overview"
if want(n):
    b = Board(611, 381, "Scheme adapter to scheme adapter")
    group(b, 0, 1, 210, 260, "Payer", r=30, ly=249)
    group(b, 400, 1, 210, 260, "Payee", r=30, ly=249)
    dbox(b, 40, 22, 120, 56, "Scheme Adapter", "red", bold=True)
    dbox(b, 440, 22, 120, 56, "Scheme Adapter", "red", bold=True)
    dbox(b, 35, 137, 130, 56, "Mock DFSP Service")
    dbox(b, 435, 137, 130, 56, "Mojaloop Simulator")
    for x in (100, 500):
        larr(b, [(x, 78), (x, 136)], both=True)
    larr(b, [(160, 50), (439, 50)], both=True)
    port(b, 167, 26, "Port: 4000")
    port(b, 372, 26, "Port: 4000")
    port(b, 32, 86, "Port: 4001")
    port(b, 32, 119, "Port: 3000")
    port(b, 32, 194, "Port: 3000")
    port(b, 431, 86, "Port: 4001")
    port(b, 431, 119, "Port: 3000")
    port(b, 431, 194, "Port: 3003")
    dbox(b, 35, 314, 130, 61, ["Curl request to initiate", "transfer (1step)"], r=0, size=11)
    dbox(b, 400, 304, 200, 77, ["Scenarios based curl request to", "quote, accept transfer", "(2 step)"], r=0, size=11)
    larr(b, [(100, 313), (100, 195)])
    larr(b, [(500, 303), (500, 216)])
    b.save(PU("scheme-adapter-to-scheme-adapter", n))

n = "scheme-adapter-and-local-k8s-overview"
if want(n):
    b = Board(736, 346, "Scheme adapter and local K8s")
    group(b, 1, 45, 149, 300, "Mojaloop K8s Cluster", r=14, ly=333)
    group(b, 381, 45, 354, 141, "Payer", r=14, ly=174)
    dbox(b, 110, 66, 94, 40, "Nginx Ingress", size=11)
    for y, t in [(116, "ALS"), (166, ["Quoting"]), (215, ["Central", "Ledger"]), (265, ["Payee", "(Simulator)"])]:
        dbox(b, 10, y, 80, 40, t, size=11)
    dbox(b, 401, 65, 160, 80, ["Scheme Adapter", "(8.6.0+)"], "red", bold=True, size=11)
    dbox(b, 591, 80, 130, 50, "Mock DFSP Service", size=11)
    larr(b, [(561, 105), (590, 105)], both=True)
    larr(b, [(401, 86), (205, 86)])
    b.add('<path d="M234,1 L353,1 L353,46 L310,46 L290,79 L295,46 L234,46 z" fill="#fff2cc" stroke="#d6b656"/>')
    b.text(293, 23, ["Requests to multiple", "endpoints with", "different hostnames"], size=11, weight="bold",
           lh=14)
    for y in (126, 183, 235):
        b.path(f"M90,{y} C200,{y - 10} 200,170 230,160 C280,150 330,140 398,128")
    b.save(PU("scheme-adapter-and-local-k8s", n))

n = "scheme-adapter-and-wso2-api-gateway-overview"
if want(n):
    b = Board(571, 443, "Scheme adapter and WSO2 API gateway")
    group(b, 1, 21, 149, 220, ["Public Hosted Mojalooop", "Switch"], r=24, ly=220)
    group(b, 370, 1, 200, 321, ["Payer side setup with public IP, a", "domain name and server and client",
                                "SSL certificates generated for", "mutual TLS"], r=24, ly=285)
    dbox(b, 15, 53, 120, 30, "WS02 API", "purple", r=4, size=11)
    dbox(b, 15, 128, 120, 55, ["Mojaloop K8S", "Cluster"], r=8, size=11)
    larr(b, [(75, 84), (75, 127)], both=True)
    dbox(b, 400, 38, 140, 58, "Scheme Adapter", "red", bold=True, size=11)
    dbox(b, 405, 160, 130, 46, "Mojaloop Simulator", r=8, size=11)
    larr(b, [(470, 97), (470, 158)], both=True)
    larr(b, [(136, 67), (398, 67)], both=True)
    b.rect(165, 58, 150, 18, fill="#fff")
    b.text(241, 67, "Encrypted SSL Connection", size=11)
    dbox(b, 320, 12, 50, 45, ["Port: 4000", "TLS"], "yellow", r=6, size=11)
    port(b, 476, 103, "Port: 4001", w=57, h=22)
    port(b, 400, 213, "Port: 3003", w=63, h=22)
    dbox(b, 370, 373, 200, 70, ["Scenarios based curl request to", "quote, accept transfer", "(2 step)"], r=0, size=11)
    larr(b, [(470, 372), (470, 208)])
    b.save(PU("scheme-adapter-and-wso2-api-gateway", n))

# ---------------------------------------------------------------- BizOps micro-frontend deployment
n = "BizOps-Framework-Micro-frontend-deploy"
if want(n):
    b = Board(609, 481, "BizOps framework micro-frontend deployment")
    for x, w, f, t in [(157, 150, "#fff5ea", ["Source code repository", "e.g. Github", "",
                                              "Manage security and", "release process using pull", "requests"]),
                       (307, 100, "#eef8ee", ["CICD tool", "e.g. Git Actions", "", "Implement Atomic", "deployments"]),
                       (407, 170, "#eef3fb", ["Content delivery network", "(CDN)", "e.g.", "",
                                              "Manages distribution of static", "markup files."])]:
        b.rect(x, 0, w, 481, fill=f, stroke="#ddd")
        b.text(x + w / 2, 8, [t[0]], size=11, weight="bold", valign="top")
        b.text(x + w / 2, 22, t[1:], size=11, valign="top", lh=14)
    for y, title, st in [(100, "Shell application", ("#d6b656", "#fff2cc")),
                         (231, "Tracing a transfer - micro frontend", ("#b85450", "#f8cecc")),
                         (360, "...  micro frontend", ("#82b366", "#d5e8d4"))]:
        b.add(f'<rect x="127" y="{y}" width="480" height="110" rx="14" fill="{st[1]}" fill-opacity="0.5" '
              f'stroke="{st[0]}" stroke-width="3"/>')
        b.text(367, y + 13, title, size=11, weight="bold")
        b.rect(176, y + 40, 72, 30, fill="#fff", stroke="#000", sw=2)
        b.text(212, y + 55, "Merged PR", size=11)
        b.add(f'<circle cx="358" cy="{y + 55}" r="16" fill="#fff" stroke="#000" stroke-width="2"/>')
        b.text(358, y + 55, "Build", size=11)
        b.rect(456, y + 40, 72, 30, fill="#fff", stroke="#000", sw=2)
        b.text(492, y + 55, "Deployed", size=11)
        larr(b, [(248, y + 55), (340, y + 55)], dashed=True)
        larr(b, [(375, y + 55), (454, y + 55)], dashed=True)
    b.text(226, 190, "Shell app + config", size=11)
    b.text(496, 190, "Shell app + config", size=11)
    for y in (322, 452):
        b.text(222, y, "Microfront end app", size=11)
        b.text(495, y, "Microfront end app", size=11)
    b.path("M545,190 C575,195 570,270 530,286", dotted=True)
    b.path("M548,190 C590,200 580,400 530,414", dotted=True)
    b.actor(31, 262, None, w=40, h=64)
    b.text(31, 312, ["Mojaloop", "Community", "Contributor"], size=11, lh=14)
    for y in (155, 286, 414):
        larr(b, [(50, 250), (174, y)], dashed=True)
    b.save(PV(n))
