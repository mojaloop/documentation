"""Redrawn diagrams for docs/technical/reference-architecture/refarch/assets (and introduction/assets)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/refarch/assets")
LIME = "#d0e842"
AMBER = "#fec300"
OLIVE = "#dbc13d"
PANEL = "#dfe9ee"


def card(b, x, y, lines, fill=LIME, w=185, h=96, size=9):
    """Rounded card: first line(s) bold title, then plain lines. lines = [(text, bold), ...]."""
    b.rect(x, y, w, h, fill=fill, r=18)
    n = len(lines)
    for i, (t, bold) in enumerate(lines):
        b.text(x + w / 2, y + h / 2 + (i - (n - 1) / 2) * 10.5, t, size=size, weight="bold" if bold else "normal",
               fill="#333")


def panel(b, x, y, w, h, r=90):
    b.rect(x, y, w, h, fill=PANEL, r=r)


def heading(b, x, y, bold, rest, size=14):
    b.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" dominant-baseline="central" fill="#333">'
          f'<tspan font-weight="bold">{bold}</tspan> {rest}</text>')


def T(s):
    return (s, True)


def N(s):
    return (s, False)


B_ = ("", False)
XS = [147, 385, 623, 861, 1099, 1337]

n = "ML2RA_in_RefArchOver_Core_Apr22c_1670"
if want(n):
    b = Board(1670, 744, "Reference architecture overview - Core")
    panel(b, 3, 6, 1662, 733, r=110)
    heading(b, 835, 50, "Core", "-&gt; What brings value, we absolutely have to control it")
    rows = [
        [[T("Participant Lifecycle Management"), T("(& certification)"), B_, N("Core")], [T("Settlements"), B_, N("Core")],
         [T("Liquidity Position Management"), B_, N("Core")], [T("Fee and Interchange Calculation"), B_, N("Core")],
         [T("Multi Currency"), T("(inc. Settlements)"), B_, N("Core")],
         [T("Inter-scheme connections (inc"), T("settlements):"), T("cross-border"), B_, N("Core")]],
        [[T("Account Lookup / Discovery"), B_, N("(incl oracle management)"), B_, N("Core")],
         [T("Agreement (Quoting)"), B_, N("Core")], [T("Transfers"), B_, N("Core")], [T("Transactions"), B_, N("Core")],
         [T("Support for bulk"), B_, N("(transactions, quoting and lookup - and"), N("scheduling of execution)"), B_,
          N("Core")],
         [T("Scheduling"), N("(time based events or api calls)"), B_, N("Core")]],
        [[T("Ledger / Balances"), B_, N("Core")],
         [T("Auditing"), N("(Everything that happens in the system is"), N("recorded)"), B_, B_, N("Core")],
         [T("3rd Party Payment Inititiation"), B_, N("Core")], [T("Participant"), T("Self Service"), B_, N("Core")],
         [T("Scheme Rule/Patterns Management &"), T("Enforcement"), T("(behaviour)"), B_, N("Core")],
         [T("Notification / Alerts Triggering"), B_, N("Core")]],
    ]
    for r, y in zip(rows, (103, 258, 414)):
        for x, c in zip(XS, r):
            card(b, x, y, c)
    card(b, 623, 570, [T("Platform Management"), N("(tech ops, inc. UI)"), B_, N("Generic")])
    card(b, 861, 570, [T("Transaction Monitoring & Suspicious"), T("Activity Reporting, for Fraud"), B_,
                       N("Generic")], fill=AMBER)
    b.save(P(n))

n = "ML2RA_in_RefArchOver_Generic_Apr22c_1670"
if want(n):
    b = Board(1670, 629, "Reference architecture overview - Generic")
    panel(b, 3, 5, 1662, 619, r=110)
    heading(b, 835, 43, "Generic", "-&gt; We still need it but can probably use a ready made solution")
    r1 = [([T("Notifications / Alerts"), T("Delivery"), B_, N("Generic")], LIME), ([T("FRMS"), B_, N("Generic")], LIME),
          ([T("Forensic Event Log Access &"), T("Management"), B_, N("Generic")], LIME),
          ([T("Callbacks"), T("& delivery"), B_, T("(for transfers and quotes)"), B_, N("Core")], LIME),
          ([T("Operational Activity Monitoring for"), T("Fraud"), B_, N("Generic")], AMBER),
          ([T("Scheme-mandated transaction patterns"), B_, N("Core")], LIME)]
    r2 = [([T("Support DFSPs to deliver on their AML"), T("Obligations"), B_, N("Generic")], AMBER),
          ([T("Participant Invoicing"), B_, N("(Hub provides enough data)"), B_, N("Generic")], LIME),
          ([T("Support Query/Case Management /"), T("Helpdesk"), B_, N("Generic")], LIME),
          ([T("Platform Monitoring"), B_, N("Generic")], LIME),
          ([T("Identity management"), B_, T("(ie. User, groups and applications"), T("Management)"), B_,
            N("Generic")], AMBER),
          ([T("Authentication"), N("(users and apps)"), B_, N("Generic")], AMBER)]
    for (c, f), x in zip(r1, XS):
        card(b, x, 116, c, fill=f)
    for (c, f), x in zip(r2, XS):
        card(b, x, 272, c, fill=f)
    card(b, 742, 428, [T("Platform Security,"), T("inc. IDS"), B_, N("Generic")], fill=AMBER)
    b.save(P(n))

n = "ML2RA_in_RefArchOver_Supporting_Apr22c_1670"
if want(n):
    b = Board(1670, 504, "Reference architecture overview - Supporting")
    panel(b, 3, 5, 1426, 495, r=110)
    heading(b, 716, 36, "Supporting", "-&gt; Complements the core, no ready made solution exists, we need to design it")
    r1 = [[T("Reporting"), B_, N("Supporting")], [T("Participant"), T("Self service UI"), B_, N("Supporting")],
          [T("Hub UI"), B_, N("Supporting")], [T("Compliance/ Assurance Reporting"), B_, N("Supporting")],
          [T("Process Monitoring"), T("(and SLA's)"), B_, N("Supporting")]]
    for c, x in zip(r1, XS):
        card(b, x + 1, 119, c)
    card(b, 267, 287, [T("OpenAPI"), B_, N("??")], fill=OLIVE)
    card(b, 505, 294, [T("Authorization"), N("(verify what is defined in Access Policy)"), B_, N("Supporting")],
         fill=AMBER)
    card(b, 743, 294, [T("Application"), T("Management & security"), N("(marketplace)"), B_, N("Supporting")],
         fill=AMBER)
    card(b, 981, 294, [T("Duplicate identifier management"), N("(account lookup)"), B_, N("Supporting")])
    b.save(P(n))

n = "ML2RA_in_RefArchOver_NFRs_Apr22c_1670"
if want(n):
    b = Board(1670, 856, "Reference architecture overview - NFRs")
    panel(b, 4, 5, 1536, 846, r=140)
    b.text(772, 53, "NFR's", size=14, weight="bold", fill="#333")
    b.text(772, 70, "(cross-cutting concerns)", size=14, fill="#333")
    grey = [(91, 114, [T("Secure by design"), B_, N("Encryption at rest and in transit")]),
            (94, 231, [T("Scalable and Performant"), B_, N("(Need KPIs)")]),
            (94, 348, [T("Portable"), B_, N("(cloud or data-center)")]),
            (88, 465, [T("Resilient"), B_, N("(Need KPIs)")]), (88, 582, [T("API's first")]),
            (88, 698, [T("Partcipant Support Systems (for DFSP"), T("& Overlay Service)")])]
    for x, y, c in grey:
        b.rect(x, y, 185, 96, fill=MID, r=18)
        n_ = len(c)
        for i, (t, bold) in enumerate(c):
            b.text(x + 92, y + 48 + (i - (n_ - 1) / 2) * 10.5, t, size=9, weight="bold" if bold else "normal",
                   fill="#fff")

    def tile(x, y, lines, h=58, w=137):
        b.rect(x, y, w, h, fill=AMBER, stroke="#c9a000", r=12)
        b.text(x + w / 2, y + h / 2, lines, size=9, fill="#333", lh=10)

    tile(299, 111, "Certificate Management System", h=103)
    b.rect(299, 156, 137, 58, fill=AMBER, stroke="#c9a000", r=12)
    b.text(368, 185, "Certificate Download", size=9, fill="#333")
    b.text(368, 140, "Certificate Management System", size=9, fill="#333")
    tile(448, 111, ["FSP IOP Account Linking", "Consent Managment"])
    tile(596, 111, ["PISP Account Linking Consent", "Managment"], w=148)
    tile(755, 111, "Key Management System", w=148)
    tile(914, 111, ["Information protection, encryption,", "etc"], w=148)
    tile(299, 229, ["Adequate performance ?? what", "is the number"])
    for x, top, bottom in [(299, ["Download SDKs & Tools to get", "started"], "Certificate Download"),
                           (597, "Read API Documentation", "API Documentation"),
                           (745, "Support Queries", ["Developer Support Query", "Manageent"]),
                           (893, "SDKs & Tools", ["DFSP Team Access", "Management"])]:
        b.rect(x, 697, 137, 99, fill=AMBER, stroke="#c9a000", r=12)
        b.rect(x, 738, 137, 58, fill=AMBER, stroke="#c9a000", r=12)
        b.text(x + 68, 725, top, size=9, fill="#333", lh=10)
        b.text(x + 68, 767, bottom, size=9, fill="#333", lh=10)
    for x, t in [(448, ["Developer API Key", "Management"]), (1042, ["Developer API Key", "Management"]),
                 (1191, ["Test Scripts, Testing tools &", "Certification"]),
                 (1339, ["Developer Registration &", "Onboarding"])]:
        tile(x, 697, t)
    b.save(P(n))

n = "ML2RA_in_RefArchOver_newUnclassified_Apr22c_1670"
if want(n):
    b = Board(1670, 210, "Reference architecture overview - New / Unclassified")
    panel(b, 4, 5, 1426, 202, r=36)
    b.text(717, 22, "New / Unclassified Problems - TODO", size=14, weight="bold", fill="#333")
    card(b, 148, 58, [T("Access Policy Management"), B_, N("Supporting")], fill=AMBER)
    b.save(P(n))

OHS_G = "#8fd14f"
BLUE2 = "#2d9bf0"
GREEN2 = "#1ac01a"


def ohs(b, cx, cy, text="OHS", w=None):
    w = w or (len(text) * 9 + 8)
    b.rect(cx - w / 2, cy - 10, w, 20, fill=OHS_G)
    b.text(cx, cy, text, size=14, fill="#333")


def tag(b, x, y, kind, w=74):
    fill, lines = {"impl": (BLUE2, ["Implementation", "differs in current", "system"]),
                   "miss": (GREEN2, ["Missing Some", "Functionality", "in current system"]),
                   "cur": ("#f24726", ["Missing in current", "system"]),
                   "adopt": ("#7a2bb0", ["Implemented in", "Adopter Spaces"])}[kind]
    b.rect(x, y, w, 32, fill=fill, r=5)
    b.text(x + w / 2, y + 16, lines, size=8, fill="#fff", lh=10)


def warn(b, cx, cy):
    b.add(f'<polygon points="{cx},{cy - 16} {cx + 15},{cy + 12} {cx - 15},{cy + 12}" fill="#d8135e"/>')
    b.text(cx, cy + 3, "!", size=13, fill="#fff", weight="bold")


def yb(b, x, y, w, h, title, size=8):
    b.node(x, y, w, h, title, size=size, ty=10, r=22)


def deprecated(b, x, y, w, h, title, body_head, body):
    b.rect(x, y, w, h, fill="#777", r=22)
    b.text(x + w / 2, y + 9, title, size=8, weight="bold", fill="#333")
    b.rect(x + 12, y + 24, w - 24, h - 40, fill="#f24726", r=12)
    b.text(x + w / 2, y + 36, body_head, size=8, weight="bold", fill="#fff")
    b.text(x + w / 2, y + 36 + 12 + (len(body) - 1) * 5, body, size=8, fill="#fff", lh=10)


def lbl(b, x, y, t, angle=0):
    b.text(x, y, t, size=14, angle=angle, halo=True, fill="#333")


n = "ML2RA_in_RefArchOver_SolutionSpace_Apr22a"
if want(n):
    b = Board(1801, 814, "Reference architecture - solution space")
    b.rect(5, 8, 1790, 800, fill="#e6e6e6", stroke="#666", r=110)
    # top row
    b.rect(263, 17, 62, 32, fill="#4d4dbb", r=6)
    b.text(294, 33, ["FSP or", "Operator"], size=9, fill="#fff", lh=10)
    yb(b, 46, 77, 185, 94, "Settlements BC")
    ohs(b, 137, 70)
    tag(b, 220, 55, "impl")
    tag(b, 220, 90, "miss")
    yb(b, 351, 70, 185, 91, ["Liquidity Cover Monitoring", "& Settlement Risk Management"])
    b.rect(366, 101, 156, 47, fill="#f24726", r=12)
    b.text(444, 109, "This BC is not needed anymore", size=8, weight="bold", fill="#fff")
    b.text(444, 134, ["This now done by the Participant", "Lifecycle Management BC"], size=8, fill="#fff", lh=10)
    ohs(b, 443, 63)
    tag(b, 525, 55, "impl")
    yb(b, 870, 50, 185, 99, ["Participant Lifecycle", "Management"])
    ohs(b, 961, 156)
    tag(b, 1046, 28, "impl")
    tag(b, 1046, 66, "miss")
    yb(b, 1429, 50, 185, 100, "Account Lookup & Discovery BC")
    ohs(b, 1521, 157)
    tag(b, 1599, 24, "miss")
    b.rect(1655, 91, 71, 59, fill="#777", r=12)
    b.text(1690, 120, ["Oracle(s)", "", "Could be", "external", "System(s)"], size=8, fill="#fff", lh=10)
    b.path("M1614,103 C1630,110 1640,120 1653,120", dotted=True)
    # middle
    deprecated(b, 87, 225, 184, 95, "Fee and Interchange Calculation BC", "This BC is not needed anymore",
               ["See the google doc for more"])
    ohs(b, 172, 328)
    tag(b, 263, 210, "impl")
    tag(b, 263, 258, "miss")
    yb(b, 702, 245, 185, 93, "Accounts and Balances BC")
    warn(b, 860, 236)
    tag(b, 881, 225, "impl")
    tag(b, 881, 265, "miss")
    ohs(b, 793, 348)
    yb(b, 1086, 316, 185, 94, ["Transfers & Transactions", "BC"])
    warn(b, 1246, 306)
    tag(b, 1267, 300, "impl")
    tag(b, 1267, 335, "miss")
    ohs(b, 1178, 417)
    yb(b, 1452, 261, 185, 98, "Agreement (Quoting) BC")
    ohs(b, 1545, 369)
    deprecated(b, 165, 443, 183, 94, "Bulk Support BC", "This BC is not needed anymore",
               ["Split/join is performed at Interop", "APIs, bulk support will exist in the",
                "target BC's (transfers, agreemnts", "and lookups)"])
    tag(b, 341, 426, "miss")
    tag(b, 341, 468, "impl")
    ohs(b, 256, 548)
    yb(b, 1528, 480, 185, 95, ["3rd party initiated payments", "BC"])
    tag(b, 1697, 463, "cur")
    # bottom
    yb(b, 132, 613, 185, 93, "Scheduling BC")
    tag(b, 302, 597, "cur")
    ohs(b, 223, 716)
    warn(b, 541, 565)
    tag(b, 504, 585, "cur")
    tag(b, 504, 621, "impl")
    tag(b, 504, 659, "miss")
    tag(b, 504, 698, "adopt")
    yb(b, 670, 598, 185, 92, ["Liquidity Cover Monitoring", "& Settlement Risk Management"])
    tag(b, 845, 583, "impl")
    tag(b, 845, 619, "miss")
    ohs(b, 761, 698)
    yb(b, 1056, 611, 182, 92, "FSP Interop APIs BC")
    warn(b, 1206, 600)
    for x, t in [(1074, ["ISO External", "API"]), (1150, ["FSPIOP", "External API"])]:
        b.rect(x, 632, 68, 30, fill="#eee", r=6)
        b.text(x + 34, 647, t, size=8, weight="bold", fill="#333", lh=10)
    ohs(b, 1107, 673, "OHS + PL")
    ohs(b, 1184, 673, "OHS + PL")
    yb(b, 1400, 629, 184, 99, "Third Party API BC", size=7)
    for x, t in [(1413, ["PISP  Mojaloop", "External API"]), (1494, ["PISP ISO", "External API"])]:
        b.rect(x, 664, 76, 35, fill="#eee", r=6)
        b.text(x + 38, 681, t, size=8, weight="bold", fill="#333", lh=10)
    ohs(b, 1450, 705)
    ohs(b, 1531, 706)
    # connectors (approximated from the original board)
    G = "#888"
    for d in ["M137,60 C137,30 170,25 262,30", "M443,53 C443,30 420,25 326,30",
              "M137,172 C137,200 300,210 450,240 C550,260 600,330 702,350",
              "M455,161 C455,220 520,260 600,300 C650,330 700,345 780,350",
              "M960,166 C960,250 960,500 970,700",
              "M985,156 C1100,160 1300,170 1420,160 C1490,155 1510,150 1520,147",
              "M961,166 C900,170 800,160 700,180 C600,200 560,250 520,320 C450,420 420,480 330,545",
              "M174,345 C180,390 400,380 600,400 C800,420 1000,420 1165,417",
              "M174,345 C180,370 300,370 450,385 C600,395 700,420 780,365",
              "M793,365 C800,420 900,450 1000,445 C1080,440 1150,430 1165,420",
              "M280,548 C500,540 700,520 900,515 C1100,510 1180,500 1180,430",
              "M280,548 C500,540 800,530 1000,525 C1300,515 1540,500 1545,385",
              "M280,548 C500,545 900,540 1200,535 C1450,520 1520,250 1520,170",
              "M1180,430 C1200,520 1300,600 1280,680 C1260,740 1180,740 1150,705",
              "M961,170 C1000,300 1100,380 1170,410",
              "M1545,385 C1530,480 1480,560 1380,600 C1250,650 1160,690 1150,705",
              "M1521,170 C1500,300 1450,450 1350,550 C1250,630 1170,690 1150,705",
              "M1521,170 C1600,250 1700,300 1760,400 C1800,500 1700,620 1620,575",
              "M1620,575 C1620,700 1700,780 1300,790 C900,800 400,800 300,780 C200,770 223,730 223,730",
              "M1620,575 C1640,700 1600,760 1490,740 C1490,720 1490,720 1492,730",
              "M762,715 C770,780 900,790 1050,775 C1130,760 1150,740 1150,705",
              "M256,565 C250,600 50,590 40,700 C35,780 200,800 600,800 C900,800 1100,780 1150,705",
              "M280,548 C400,580 500,660 560,760 C600,800 900,790 1150,705",
              "M1360,160 C1400,170 1600,350 1700,500"]:
        b.path(d, dotted=True, end=False, color=G)
    b.arrow([(1147, 720), (1147, 705)], color=G)
    lbl(b, 513, 273, "Cus  Sup", angle=40)
    lbl(b, 574, 290, "Cust Sup", angle=40)
    lbl(b, 594, 390, "Cus Sup", angle=25)
    lbl(b, 513, 425, "Cus Sup", angle=-45)
    lbl(b, 970, 438, "Cust Sup", angle=90)
    lbl(b, 1303, 187, "Cust Sup", angle=-12)
    lbl(b, 770, 510, "Cus Sup")
    lbl(b, 714, 527, "Cus Sup")
    lbl(b, 661, 539, "Cus Sup")
    lbl(b, 1252, 578, "Cust Sup", angle=55)
    lbl(b, 485, 738, "Cus Sup", angle=55)
    lbl(b, 951, 765, "Cust Sup", angle=-5)
    lbl(b, 1625, 735, "Partnership", angle=-55)
    b.save(P(n))
