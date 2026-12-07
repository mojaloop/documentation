"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/security/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/security/assets")
LIGHT = "#fff9c4"


def gtext(b, x, y, w, h, parts, size=14):
    """Grey box with mixed bold/plain lines: parts = [(text, bold?), ...]."""
    b.rect(x, y, w, h, fill=GREY)
    for i, (t, bold) in enumerate(parts):
        b.text(x + 8, y + 18 + i * size * 1.5, t, size=size, anchor="start", weight="bold" if bold else "normal")


def plain(b, x, y, w, h, title, sub=None, fill=YELLOW, size=14, r=26, color="#333"):
    b.rect(x, y, w, h, fill=fill, r=r)
    b.text(x + w / 2, y + 16, title, size=size, fill=color, valign="top", lh=size * 1.4)
    if sub:
        b.text(x + w / 2, y + 55, sub, size=size, fill=color)


def grey_ext(b, x, y, w, h, title):
    b.rect(x, y, w, h, fill=MID, r=24)
    b.text(x + w / 2, y + 16, title, size=14, fill="#fff", weight="bold")
    b.text(x + w / 2, y + 55, "Internal or external", size=14, fill="#fff")


n = "ML2RA_SecAuth-ucBcBootstrap-OncePerNewVer_Apr22_1829"
if want(n):
    b = Board(1829, 436, "BC Bootstrap (Once Per Deployment Of New Version)")
    b.banner(160, 6, 1297, 99, "BC Bootstrap (Once Per Deployment Of New Version)", size=40)
    b.node(354, 192, 329, 189, "Each BC", size=14, ty=18, r=40, tcolor="#333")
    gtext(b, 404, 258, 256, 57, [("At bootstrap:", True), ("Sends the list of possible privileges", False)])
    b.node(953, 145, 463, 283, "Security BC", fill=LIGHT, size=14, ty=22, r=60, tcolor="#333")
    plain(b, 1057, 202, 256, 171, "Authorization Service", r=40)
    b.note(1077, 268, 214, 37, "Store list of privileges by BC", size=14, bullets=False)
    b.arrow([(698, 253), (940, 251)])
    b.save(P(n))

n = "ML2RA_SecAuth-ucBcStartup_Apr22_1829"
if want(n):
    b = Board(1829, 565, "BC Startup")
    b.text(807, 18, "Last Update 07Dec2021 (aime)", size=30, fill="#f24726", weight="bold")
    b.banner(160, 53, 1297, 99, "BC Startup", size=40)
    b.node(354, 202, 329, 341, "Each BC", size=14, ty=18, r=60, tcolor="#333")
    gtext(b, 433, 246, 191, 101, [("At startup and", True), ("intervals:", True), ("Get Authentication", False),
                                  ("issuer public key(s)", False)])
    gtext(b, 433, 398, 191, 121, [("At startup, intervals", True), ("and upon receiving", True),
                                  ("change events:", True), ("Get list of role / privilege", False),
                                  ("association", False)])
    b.node(953, 185, 463, 374, "Security BC", fill=LIGHT, size=14, ty=22, r=60, tcolor="#333")
    plain(b, 981, 240, 156, 103, ["Authentication", "Service"], r=20)
    plain(b, 1189, 240, 125, 109, "IAM", "Adapter", r=20)
    plain(b, 981, 402, 156, 103, ["Authorization", "Service"], r=20)
    plain(b, 1189, 397, 125, 108, "Crypto", "Adapter", r=20)
    grey_ext(b, 1634, 240, 181, 126, "IAM")
    grey_ext(b, 1634, 405, 181, 126, "Crypto and KMS")
    b.arrow([(694, 290), (937, 290)])
    b.arrow([(699, 453), (942, 453)])
    b.arrow([(1432, 300), (1620, 299)])
    b.arrow([(1432, 462), (1620, 461)])
    b.save(P(n))

n = "ML2RA_SecAuth-ucRolePriviledgeAssoc_Apr22_1829"
if want(n):
    b = Board(1829, 636, "Role / Privilege Association")
    b.banner(160, 5, 1297, 99, "Role / Privilege Association", size=40)
    b.actor(66, 395, None, w=146, h=147)
    b.rect(34, 471, 64, 21, fill=GREY)
    b.text(66, 481, "Operator", size=14)
    b.node(953, 153, 569, 476, "Security BC", fill=LIGHT, size=14, ty=32, r=80, tcolor="#333")
    b.node(1004, 202, 287, 375, "Authorization Service", size=14, ty=23, r=60, tcolor="#333")
    b.note(1053, 265, 189, 58, "Update user/group/app info in IAM if external", size=14, bullets=False)
    b.note(1053, 512, 189, 37, "Update Role/Privilege list", size=14, bullets=False)
    plain(b, 1311, 321, 126, 109, "IAM", "Adapter", r=20)
    grey_ext(b, 1634, 321, 181, 126, "IAM")
    s = 22
    b.arrow([(155, 290), (904, 286)], "Create User / App / Groups / Roles", size=s)
    b.arrow([(154, 422), (908, 420)], "Associate users/groups/apps with roles", size=s)
    b.arrow([(162, 552), (909, 548)], "Associate privileges to a role", size=s)
    b.arrow([(1443, 388), (1629, 388)])
    b.arrow([(1303, 544), (1733, 542)], "(Changed events)", dotted=True, size=s, lxy=(1515, 523))
    b.save(P(n))

n = "ML2RA_SecAuth-ucExampleApiQueryCall_Apr22_1829"
if want(n):
    b = Board(1829, 630, "Example API Query/Call")
    b.banner(160, 7, 1306, 100, "Example API Query/Call", size=40)
    b.actor(66, 212, None, w=146, h=147)
    b.rect(34, 273, 64, 21, fill=GREY)
    b.text(66, 283, "Operator", size=14)
    for y in (316, 517):
        b.rect(51, y, 30, 24, fill=GREY)
        b.text(65, y + 12, "OR", size=16, fill="#333")
    b.node(5, 366, 123, 125, "DFSP", fill=MID, size=14, ty=14, r=24)
    b.rect(5, 567, 123, 60, fill=YELLOW, r=12)
    b.text(66, 597, ["Any Bounded", "Context"], size=14, fill="#333", lh=20)
    b.arrow([(177, 340), (914, 341)])
    b.text(546, 321, "create / update / disable participant request", size=22)
    b.text(531, 358, "Includes access token (jwt)", size=22)
    b.node(953, 190, 463, 391, "Each BC", size=14, ty=28, r=80, tcolor="#333")
    b.rect(991, 261, 386, 248, fill=GREY)
    lines = [("Verify the JWT token:", 0), ("valid & issuer signature", 1),
             ("(pub key was fetched and cached at startup and", 1), ("intervals)", 2), ("", 0),
             ("Verify claims:", 0), ("role/privileges match the request/call", 1),
             ("(role privilege list was fetched and cached at", 1), ("startup and intervals)", 2), ("", 0),
             ("If all OK, the request can continue", 0)]
    for i, (t, lvl) in enumerate(lines):
        y = 280 + i * 21.2
        if lvl == 1:
            b.text(1017, y, "•", size=14, anchor="start")
        b.text(1000 if lvl == 0 else 1032, y, t, size=14, anchor="start")
    b.save(P(n))
