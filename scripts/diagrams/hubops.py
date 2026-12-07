"""Redrawn HubOperations process diagrams (docs/.vuepress/public) as editable SVG."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpmn import D
from board import spec

P, want = spec("docs/.vuepress/public")


class Big(D):
    """BPMN helper variant for the large-print HubOps boards."""
    FS = 34

    def t(self, x, y, lines, size=None, **kw):
        size = size or self.FS
        self.text(x, y, lines, size=size, lh=size * 1.36, **kw)

    def box(self, x, y, w, h, lines, size=None):
        self.rect(x, y, w, h, sw=2.5)
        self.t(x + w / 2, y + h / 2, lines, size)

    def circ(self, cx, cy, r, lines, size=None):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#000" stroke-width="2.5"/>')
        self.t(cx, cy, lines, size)

    def dia(self, cx, cy, rx, ry, lines, size=None):
        self.add(f'<polygon points="{cx},{cy - ry} {cx + rx},{cy} {cx},{cy + ry} {cx - rx},{cy}" fill="#fff" '
                 f'stroke="#000" stroke-width="2.5"/>')
        self.t(cx, cy, lines, size)

    def ln(self, pts, label=None, lpos=None, size=None):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        self.add(f'<path d="{d}" fill="none" stroke="#000" stroke-width="2.5" marker-end="url(#arr)"/>')
        if label:
            self.text(lpos[0], lpos[1], label, size=size or self.FS * 0.9, halo=True)

    def lanes(self, title, lanes, label_w=65, header=65, size=None):
        size = size or self.FS
        self.rect(0.5, 0.5, self.w - 1, self.h - 1, fill="#fff", sw=2.5)
        self.rect(0.5, 0.5, label_w, self.h - 1, fill="#f2f2f2", sw=2.5)
        self.text(label_w / 2, self.h / 2, title, size=size, rotate=True)
        for name, y0, y1 in lanes:
            self.rect(label_w + 0.5, y0 + 0.5, header, y1 - y0, fill="#777", sw=2.5)
            self.rect(label_w + header + 0.5, y0 + 0.5, self.w - label_w - header - 1, y1 - y0, fill="none", sw=2.5)
            self.text(label_w + header / 2, (y0 + y1) / 2, name, size=size, fill="#fff", rotate=True)


n = "defect_triage"
if want(n):
    d = Big(2196, 1680)
    d.lanes("Defect Triage Process", [("Hub Operations Team", 0, 614), ("Mojaloop Support Triage Team", 614, 1291),
                                       ("Product Manager", 1291, 1680)])
    d.circ(265, 166, 96, ["DFSP", "reports", "bug"])
    d.box(453, 50, 322, 229, ["Hub Support", "Engineer logs", "incident in Hub", "Operator's", "Service Desk tool"])
    d.box(869, 69, 258, 194, ["Standard Ops", "process of", "investigation", "L1 > L2 > L3"])
    d.dia(1346, 166, 129, 129, "Known bug?")
    d.box(1610, 69, 358, 194, ["Update existing", "incident ticket and", "communicate to", "DFSP"])
    d.box(1217, 373, 258, 193, ["Reproduce", "bug in a lower", "environment"])
    d.box(485, 357, 487, 224, ["Create ticket in Mojaloop", "Support Service Desk tool", "and update DFSP within",
                               "agreed timelines"])
    d.circ(1789, 453, 129, ["Close ticket", "following", "successful", "deployment,", "update client", "accordingly"], size=26)
    d.box(533, 720, 390, 194, ["Share incident ID,", "link, and bug", "summary with Triage", "team"])
    d.dia(1346, 817, 129, 129, ["Bug", "accepted?"])
    d.box(1610, 720, 358, 194, ["Update existing", "incident ticket and", "communicate to", "Hub Operator"])
    d.box(1217, 1049, 258, 194, ["Product", "Manager is", "assigned"])
    for x, w, t in [(307, 355, ["Create ticket in", "Product Delivery", "team Product", "backlog to track"]),
                    (791, 258, ["Allocate to", "sprint"]),
                    (1146, 355, ["Communicate", "resolution plan", "back to Mojaloop", "Support team"]),
                    (1613, 355, ["Plan release as per", "release", "management", "process"])]:
        d.box(x, 1394, w, 194, t)
    d.ln([(362, 166), (451, 166)])
    d.ln([(776, 166), (867, 166)])
    d.ln([(1128, 166), (1215, 166)])
    d.ln([(1476, 166), (1608, 166)], "Yes", (1543, 166))
    d.ln([(1346, 296), (1346, 371)], "No", (1346, 333))
    d.ln([(1216, 469), (974, 469)])
    d.ln([(729, 582), (729, 718)])
    d.ln([(924, 817), (1215, 817)])
    d.ln([(1476, 817), (1608, 817)], "No", (1543, 817))
    d.ln([(1346, 947), (1346, 1047)], "Yes", (1346, 998))
    d.ln([(1216, 1146), (485, 1146), (485, 1388)])
    d.ln([(663, 1491), (789, 1491)])
    d.ln([(1050, 1491), (1144, 1491)])
    d.ln([(1502, 1491), (1611, 1491)])
    d.ln([(1969, 1491), (2065, 1491), (2065, 453), (1920, 453)])
    d.save(P(n), "Defect triage process")


# ====================================================================== flat grey boards (Google-Slides style)
from board import Board

G = "#eeeeee"
GS = "#cccccc"


def gbox(b, x, y, w, h, lines, size=14, align="middle", r=0):
    b.rect(x, y, w, h, fill=G, stroke=GS, r=r)
    if align == "middle":
        b.text(x + w / 2, y + h / 2, lines, size=size, fill="#222", lh=size * 1.3)
    else:
        b.text(x + 8, y + 10, lines, size=size, fill="#222", lh=size * 1.3, anchor="start", valign="top")


def gcirc(b, cx, cy, r, lines, size=14):
    b.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{G}" stroke="{GS}"/>')
    b.text(cx, cy, lines, size=size, fill="#222", lh=size * 1.3)


def gdia(b, cx, cy, rx, ry, lines, size=14):
    b.add(f'<polygon points="{cx},{cy - ry} {cx + rx},{cy} {cx},{cy + ry} {cx - rx},{cy}" fill="{G}" stroke="{GS}"/>')
    b.text(cx, cy, lines, size=size, fill="#222", lh=size * 1.3)


def ga(b, pts, label=None, lxy=None, size=14):
    b.arrow(pts, label, size=size, lxy=lxy, color="#555")


def bullets(b, x, y, items, size=14, lh=18, w=None):
    """Bulleted list; items may be str or list of wrapped lines; '_' prefix underlines first word."""
    yy = y
    for it in items:
        lines = it if isinstance(it, list) else [it]
        b.text(x, yy, "●", size=size * 0.7, anchor="start", fill="#222")
        for j, l in enumerate(lines):
            b.text(x + 24, yy + j * lh, l, size=size, anchor="start", fill="#222")
        yy += lh * len(lines)


n = "problem_mgmt"
if want(n):
    b = Board(919, 343, "Problem management process")
    gcirc(b, 66, 49, 40, ["Problem is", "declared"])
    gcirc(b, 853, 49, 40, ["End of", "process"])
    gbox(b, 7, 133, 119, 64, ["Open problem", "record"])
    gbox(b, 159, 118, 147, 95, "")
    b.text(232, 138, ["Categorize and", "prioritize problem:"], size=14, fill="#222", lh=18)
    b.text(167, 167, ["- Identify service", "  impacted", "- Assign priority"], size=14, anchor="start", lh=18,
           valign="top",
           fill="#222")
    gbox(b, 340, 133, 119, 64, ["Diagnose", "problem"])
    gbox(b, 495, 133, 119, 64, ["Raise Known", "Error Record"])
    gdia(b, 704, 165, 56, 56, ["Is there a", "workaround?"])
    gbox(b, 793, 133, 120, 64, ["Resolve the", "problem", "permanently"])
    gbox(b, 644, 264, 121, 64, ["Document and", "communicate", "workaround"])
    ga(b, [(66, 89), (66, 131)])
    ga(b, [(126, 165), (157, 165)])
    ga(b, [(306, 165), (338, 165)])
    ga(b, [(459, 165), (493, 165)])
    ga(b, [(614, 165), (646, 165)])
    ga(b, [(760, 165), (791, 165)], "No", (768, 154))
    ga(b, [(704, 221), (704, 262)], "Yes", (725, 228))
    ga(b, [(765, 296), (853, 296), (853, 199)])
    ga(b, [(853, 131), (853, 91)])
    b.save(P(n))

n = "release_process"
if want(n):
    b = Board(690, 540, "Release process")
    gcirc(b, 45, 43, 38, "Start")
    gbox(b, 307, 0, 187, 95, ["Mojaloop Support team", "spin up internal temp", "environment matching Hub",
                              "PRD env setup and", "application versions"], size=13)
    gbox(b, 532, 7, 150, 79, ["Mojaloop Product", "Delivery team", "produce new release"], size=13)
    gdia(b, 401, 182, 81, 68, ["Mojaloop", "Support team", "deploy and test", "Mojaloop core", "release in temp",
                               "environment"], size=13)
    gbox(b, 532, 145, 150, 74, ["Investigate, pull in", "Mojaloop Developer", "support"], size=13)
    gbox(b, 122, 145, 150, 74, ["Product Delivery", "team of other", "component produce", "new release"], size=13)
    gdia(b, 401, 349, 81, 68, ["Mojaloop", "Support team", "deploy and test", "other product", "release in temp",
                               "environment"], size=13)
    gbox(b, 122, 313, 150, 74, ["Investigate, pull in", "Developer support", "for other component"], size=13)
    gcirc(b, 401, 489, 44, ["Ready for", "release to", "Hub DEV", "environment"], size=13)
    ga(b, [(83, 43), (131, 43), (131, 17), (305, 17)])
    ga(b, [(532, 46), (496, 46)])
    ga(b, [(401, 95), (401, 112)])
    ga(b, [(482, 182), (530, 182)], "FAIL", (502, 167))
    ga(b, [(606, 145), (606, 88)])
    ga(b, [(401, 250), (401, 279)], "PASS", (425, 259))
    ga(b, [(320, 349), (274, 349)], "FAIL", (292, 358))
    ga(b, [(196, 313), (196, 221)])
    ga(b, [(196, 145), (196, 46), (305, 46)])
    ga(b, [(401, 417), (401, 443)], "PASS", (425, 428))
    b.save(P(n))

n = "incident_mgmt_single_image"
if want(n):
    b = Board(960, 540, "Incident management in a single image")
    gbox(b, 11, 18, 322, 123, "")
    b.text(34, 44, "●", size=10, anchor="start")
    b.add('<text x="50" y="44" font-size="14" dominant-baseline="central"><tspan text-decoration="underline">'
          'Severity</tspan> is a measure of the</text>')
    b.text(50, 62, ["effect/impact of an incident on business", "processes."], size=14, anchor="start",
           valign="top", lh=18)
    b.text(34, 99, "●", size=10, anchor="start")
    b.add('<text x="50" y="99" font-size="14" dominant-baseline="central"><tspan text-decoration="underline">'
          'Priority</tspan> is a category that identifies the</text>')
    b.text(50, 117, "relative importance of an incident.", size=14, anchor="start")
    gbox(b, 425, 18, 191, 85, ["An incident is an unplanned", "interruption to a service or",
                               "reduction in the Quality of", "Service."])
    gbox(b, 724, 18, 222, 123, "")
    bullets(b, 744, 36, [["To restore normal service", "operations as quickly as", "possible"],
                         ["To minimize the adverse", "impact on business", "operations"]])
    gbox(b, 724, 157, 222, 91, "")
    bullets(b, 744, 176, ["User/Customer", "Change management", "Automation", "Monitoring"])
    gbox(b, 724, 264, 222, 112, "")
    bullets(b, 744, 284, ["Resolved/closed incident", "Root Cause Analysis", "Implemented change",
                          "Knowledge base article", "Release management"])
    gbox(b, 724, 394, 222, 126, "")
    bullets(b, 744, 412, ["Incident logging", "Incident categorization", ["Investigation and", "diagnosis"],
                          "Resolution and recovery", "Closure"])
    gbox(b, 11, 227, 240, 292, "")
    bullets(b, 29, 241, ["Mean Time To Repair (MTTR)", ["# of incidents responded to", "within agreed SLA"],
                         ["% of incidents resolved", "within agreed SLA"], "% of overdue incidents",
                         "% of repeated incidents", ["Average incident closure", "duration"], "Old incident backlog",
                         ["Incidents completed without", "escalation"], ["Average # of incidents",
                                                                          "solved by Service Desk"],
                         ["% of incidents resolved", "within deadline/target"]])
    gbox(b, 269, 399, 214, 120, "")
    bullets(b, 287, 414, ["IN PROGRESS", "ESCALATED", "PENDING", "RESOLVED", "CANCELLED", "CLOSED"])
    gbox(b, 492, 434, 214, 85, "")
    bullets(b, 512, 459, ["Change management", "Release management", "Incident communication"])
    gbox(b, 390, 237, 136, 66, ["Incident", "management"], size=20)
    b.el[-1] = b.el[-1].replace('font-weight="normal"', 'font-weight="bold"')
    for (d, lx, ly, t) in [("M458,237 C450,180 410,130 330,82", 396, 131, ["Basic", "concepts"]),
                           ("M458,237 C470,180 520,170 521,104", 523, 121, "Definition"),
                           ("M526,268 C600,260 620,160 722,80", 694, 117, "Purpose"),
                           ("M526,268 C620,268 640,210 722,203", 692, 189, "Input"),
                           ("M526,268 C620,268 640,320 722,320", 690, 301, "Output"),
                           ("M526,268 C560,300 620,420 722,457", 684, 397, ["Process", "activities"]),
                           ("M458,303 C470,360 560,380 600,432", 557, 391, ["Interface", "with other",
                                                                             "processes"]),
                           ("M458,303 C440,340 380,350 375,397", 358, 336, ["Incident", "record", "status"]),
                           ("M390,270 C320,270 300,340 253,372", 274, 340, "KPIs")]:
        b.path(d, color="#555")
        b.text(lx, ly, t, size=14, weight="bold", lh=18)
    b.save(P(n))


# ---------------------------------------------------------------- security incident process (BPMN, grey)
def st(b, x, y, w, h, lines, icon=None, size=11):
    b.rect(x, y, w, h, fill="#f2f2f2", stroke="#999", r=6, sw=2)
    b.text(x + w / 2, y + h / 2, lines, size=size, fill="#222", lh=size * 1.3)
    if icon == "mail":
        b.add(f'<rect x="{x + 6}" y="{y + 5}" width="16" height="11" fill="#999"/>'
              f'<path d="M{x + 6},{y + 5} L{x + 14},{y + 11} L{x + 22},{y + 5}" stroke="#fff" fill="none"/>')
    elif icon == "manual":
        b.add(f'<path d="M{x + 6},{y + 8} h10 a3,3 0 0 1 0,6 h-10 z" fill="none" stroke="#999"/>')
    elif icon == "table":
        b.add(f'<rect x="{x + 6}" y="{y + 5}" width="16" height="10" fill="none" stroke="#999"/>'
              f'<path d="M{x + 6},{y + 9} h16 M{x + 12},{y + 5} v10" stroke="#999"/>')


def gw(b, cx, cy, r=20):
    b.add(f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}" fill="#f2f2f2" stroke="#999" '
          f'stroke-width="2"/>')


def ev(b, cx, cy, r, sw=2):
    b.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#eee" stroke="#999" stroke-width="{sw}"/>')


def sa(b, pts, label=None, lxy=None):
    b.arrow(pts, label, size=11, lxy=lxy, color="#999", lcolor="#222")


n = "security_incident_process"
if want(n):
    b = Board(1627, 1052, "Security incident management process")
    b.rect(8, 8, 1612, 1036, fill="#f7f7f7", stroke="#999")
    b.add('<path d="M58,8 V1044" stroke="#999"/>')
    b.text(33, 525, "Security Incident Management process", size=11, weight="bold", fill="#222", angle=-90)
    for x in (162, 548, 1098):
        b.add(f'<path d="M{x},8 V1044" stroke="#999" stroke-dasharray="2,4"/>')
    for x, t in [(246, "L1"), (768, "L2"), (1282, "L3")]:
        b.rect(x, 57, 156, 60, fill="#eee", stroke="#999", r=6, sw=2)
        b.text(x + 78, 87, [f"{t} Security", "activities"], size=14, weight="bold", fill="#222", lh=20)
    # L1
    ev(b, 91, 330, 30)
    b.text(116, 398, ["Suspected Security", "Event received", "through", "ServiceDesk"], size=11, lh=14)
    st(b, 185, 190, 109, 44, "Triage request")
    gw(b, 239, 320)
    b.text(277, 289, ["Is it an", "incident?"], size=11, lh=14)
    st(b, 348, 221, 188, 42, "Open Security Incident Report")
    st(b, 348, 301, 188, 39, ["Determine incident severity and", "categorize incident"])
    st(b, 340, 385, 189, 59, ["Take basic actions to reduce", "impact/fix the issue, e.g. change",
                              "passwords, lock down access"], icon="manual")
    st(b, 180, 435, 121, 47, ["Perform event follow-", "up"])
    gw(b, 435, 547)
    b.text(372, 555, ["Are measures", "taken", "successful?"], size=11, lh=14)
    ev(b, 240, 581, 15)
    b.text(240, 614, "Close issue", size=11)
    st(b, 389, 677, 139, 42, "Escalate to L2 Security")
    sa(b, [(121, 330), (149, 330), (149, 212), (183, 212)])
    sa(b, [(239, 234), (239, 298)])
    sa(b, [(259, 320), (308, 320), (308, 242), (346, 242)], "Yes", (326, 273))
    sa(b, [(239, 340), (239, 433)], "No", (252, 400))
    sa(b, [(441, 263), (441, 299)])
    sa(b, [(441, 340), (441, 360), (434, 360), (434, 383)])
    sa(b, [(434, 444), (434, 525)])
    sa(b, [(240, 482), (240, 564)])
    sa(b, [(435, 567), (435, 581), (257, 581)], "Yes", (370, 591))
    sa(b, [(455, 547), (468, 547), (468, 665), (376, 665), (376, 698), (387, 698)], "No", (481, 576))
    # L2
    sa(b, [(529, 698), (573, 698), (573, 257), (592, 257)])
    st(b, 594, 237, 188, 38, ["Review incident severity,", "recategorize if necessary"])
    gw(b, 845, 253)
    b.text(884, 224, ["Is it a Major", "incident?"], size=11, lh=14)
    sa(b, [(782, 256), (825, 253)])
    st(b, 921, 263, 168, 38, "Update Security Incident Report")
    sa(b, [(865, 253), (890, 253), (890, 282), (919, 282)], "Yes", (905, 284))
    st(b, 647, 330, 194, 64, ["Review and update mitigation items,", "contain, collect evidence"])
    sa(b, [(845, 273), (845, 300), (744, 300), (744, 328)], "No", (788, 295))
    st(b, 891, 352, 179, 30, "Inform stakeholders", icon="mail")
    sa(b, [(1005, 301), (1005, 325), (980, 325), (980, 350)])
    sa(b, [(891, 362), (843, 362)])
    st(b, 629, 435, 229, 32, "Root Cause analysis and fix", icon="manual")
    sa(b, [(744, 394), (744, 433)])
    gw(b, 762, 570)
    b.text(697, 574, ["Are measures", "taken", "successful?"], size=11, lh=14)
    sa(b, [(744, 467), (744, 520), (762, 520), (762, 548)])
    st(b, 893, 447, 175, 36, "Escalate to L3 Security team", icon="mail")
    sa(b, [(782, 570), (873, 570), (873, 474), (891, 474)], "No", (861, 510))
    st(b, 683, 664, 203, 52, ["Update Security Incident Report", "document"])
    sa(b, [(762, 590), (762, 626), (784, 626), (784, 662)], "Yes", (788, 619))
    st(b, 676, 740, 217, 32, "Update stakeholders", icon="mail")
    sa(b, [(784, 716), (784, 738)])
    st(b, 676, 804, 216, 34, "End system or service lock down", icon="manual")
    sa(b, [(784, 772), (784, 802)])
    st(b, 705, 884, 159, 37, ["Update response plans with", "lessons learned"])
    sa(b, [(784, 838), (784, 882)])
    sa(b, [(705, 902), (240, 902), (240, 598)])
    # L3
    gw(b, 1315, 450)
    b.text(1376, 424, ["Has L3 resolved the", "issue?"], size=11, lh=14)
    sa(b, [(1068, 465), (1157, 465), (1157, 417), (1315, 417), (1315, 428)])
    st(b, 1130, 535, 202, 32, "Update Security Incident Report")
    sa(b, [(1295, 450), (1232, 450), (1232, 533)], "Yes", (1277, 462))
    st(b, 1390, 527, 180, 38, "Inform business teams", icon="mail")
    sa(b, [(1335, 450), (1480, 450), (1480, 525)], "No", (1433, 443))
    st(b, 1123, 625, 216, 55, ["Identify and communicate lessons", "learned"], icon="mail")
    sa(b, [(1232, 567), (1232, 623)])
    st(b, 1123, 706, 217, 32, "Update stakeholders", icon="mail")
    sa(b, [(1232, 680), (1232, 704)])
    st(b, 1120, 784, 223, 41, ["Modify and revise breach policies as", "necessary"])
    sa(b, [(1232, 738), (1232, 782)])
    st(b, 1408, 629, 157, 60, ["Route back to Major incident", "process"])
    sa(b, [(1480, 565), (1480, 605), (1486, 605), (1486, 627)])
    st(b, 1396, 780, 180, 48, ["Decision maybe required to", "engage disaster recovery plans"], icon="table")
    sa(b, [(1486, 689), (1486, 778)])
    ev(b, 1303, 958, 15)
    b.text(1303, 991, "Close issue", size=11)
    sa(b, [(1232, 825), (1232, 888), (1303, 888), (1303, 941)])
    sa(b, [(1486, 828), (1486, 958), (1320, 958)])
    b.save(P(n))


# ---------------------------------------------------------------- release management overview
def wbox(b, x, y, w, h, lines, size=34, fill="#fff", stroke="#000", sw=3, color="#000"):
    b.rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw)
    b.text(x + w / 2, y + h / 2, lines, size=size, lh=size * 1.27, fill=color)


def band(b, x, y, w, h, text, fill):
    tip = 48
    b.add(f'<path d="M{x},{y} H{x + w - tip} V{y - 27} L{x + w},{y + h / 2} L{x + w - tip},{y + h + 27} '
          f'V{y + h} H{x} z" fill="{fill}" stroke="#000" stroke-width="3"/>')
    b.text(x + (w - tip) / 2 + 30, y + h / 2, text, size=44)


def ka(b, pts):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    b.add(f'<path d="{d}" fill="none" stroke="#000" stroke-width="3" marker-end="url(#ah)"/>')


n = "release_mgmt"
if want(n):
    b = Board(2528, 1456, "Release management")
    b.rect(843, 2, 1683, 1452, fill="none", stroke="#000", sw=2.5, dash="8,8")
    b.text(1684, 52, "Hub Operator environments", size=44)
    band(b, 910, 136, 1578, 66, "Release process", "#b9e0a5")
    band(b, 910, 1322, 1578, 66, "DFSP onboarding", "#cce5ff")
    b.rect(2, 307, 305, 152, fill="#fff", stroke="#000", sw=3)
    b.text(150, 341, "mojaloop", size=44, fill="#1e7ba0")
    b.text(153, 402, ["OSS", "Product Delivery"], size=32, lh=40)
    wbox(b, 2, 511, 305, 152, ["Product Delivery", "for extensions or", "other components"], size=32)
    wbox(b, 2, 715, 305, 152, ["Customizations by", "Hub Operator's", "Product Delivery", "team"], size=29)
    wbox(b, 486, 397, 305, 380, ["Integration and", "validation in", "Mojaloop Support", "environment"], size=34)
    for y in (383, 587, 790):
        ka(b, [(307, y), (484, 587)])
    ka(b, [(791, 587), (958, 587)])
    G = dict(fill="#e6e6e6", stroke="#b3b3b3", sw=3)
    wbox(b, 960, 511, 305, 152, "Development", **G)
    wbox(b, 1368, 511, 305, 152, ["User Acceptance", "Testing"], **G)
    wbox(b, 960, 863, 305, 152, "Simulator", color="#555", **G)
    wbox(b, 1368, 863, 305, 152, "Sandbox", **G)
    wbox(b, 1773, 863, 305, 152, "Staging", **G)
    wbox(b, 2184, 868, 305, 152, "Production", **G)
    ka(b, [(1267, 587), (1366, 587)])
    ka(b, [(1674, 587), (1928, 587), (1926, 861)])
    ka(b, [(1772, 939), (1675, 939)])
    ka(b, [(2081, 944), (2182, 944)])
    T = dict(size=29, lh=43)
    b.text(1105, 359, ["Fast changing target for", "continuous integration", "pipelines. Gives developers",
                       "fast test feedback on new", "code submissions. Developer", "and QA access only."], **T)
    b.text(1525, 428, ["Test environment for", "Hub Operator to", "validate releases."], **T)
    b.text(1525, 1078, ["Test environment for", "early DFSP integration."], **T)
    b.text(1928, 1162, ["Pre-production", "environment that", "mirrors Production as", "closely as possible.",
                        "Validation of releases", "and DFSP integration."], **T)
    b.text(2338, 1078, ["Live production", "environment."], **T)
    b.save(P(n))


# ---------------------------------------------------------------- release service components
def rbox(d, x, y, w, h, fill, stroke, lines=None, size=34):
    d.rect(x, y, w, h, fill=fill, stroke=stroke, sw=3)
    if lines:
        d.t(x + w / 2, y + h / 2, lines, size)


def dbl(d, x1, x2, y):
    d.add(f'<path d="M{x1},{y - 13} H{x2} M{x1},{y + 13} H{x2}" stroke="#000" stroke-width="3"/>')


def path(d, pts, r=24, arrow=True):
    """Orthogonal connector with rounded corners."""
    s = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        dx0, dy0 = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        dx1, dy1 = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
        s += f" L{x1 - dx0 * r},{y1 - dy0 * r} Q{x1},{y1} {x1 + dx1 * r},{y1 + dy1 * r}"
    s += f" L{pts[-1][0]},{pts[-1][1]}"
    mk = ' marker-end="url(#arr)"' if arrow else ""
    d.add(f'<path d="{s}" fill="none" stroke="#000" stroke-width="3"{mk}/>')


n = "release_service_components"
if want(n):
    d = Big(2296, 1611)
    d.rect(0.5, 0.5, 2295, 1610, fill="#fff", sw=3)
    d.rect(0.5, 0.5, 60, 1610, fill="#ededed", sw=3)
    d.text(30, 805, "Release Management", size=34, rotate=True)
    for (y0, y1, name) in [(0, 537, ["Mojaloop OSS Release"]), (537, 1073, ["Product Release",
                                                                           "of extension/other component"]),
                           (1073, 1611, ["Mojaloop Support Team Release"])]:
        d.rect(61, y0 + 0.5, 150, y1 - y0, fill="#808080", sw=3)
        d.add(f'<path d="M61,{y1} H2296" stroke="#000" stroke-width="3"/>')
        d.text(136, (y0 + y1) / 2, name, size=34, fill="#fff", rotate=True, lh=46)
    PUR, PUS = "#d0cee2", "#56517e"
    BLU, BLS = "#b1ddf0", "#10739e"
    GRY, GRS = "#e6e6e6", "#000"
    for x in (299, 776, 1252, 1729):
        rbox(d, x, 94, 298, 148, PUR, PUS, ["Mojaloop OSS PI", "Release"])
    for a, b2 in [(597, 776), (1073, 1252), (1550, 1729)]:
        dbl(d, a, b2, 170)
    for x, y in [(716, 299), (1148, 299), (1613, 302), (2026, 302)]:
        rbox(d, x, y, 90, 90, PUR, PUS)
    for x in (507, 1014, 1520):
        rbox(d, x, 657, 298, 148, BLU, BLS, ["Product Release", "of extension/", "other component"])
    for a, b2 in [(805, 1014), (1312, 1520)]:
        dbl(d, a, b2, 734)
    rbox(d, 924, 865, 90, 90, BLU, BLS)
    rbox(d, 1238, 865, 90, 90, GRY, GRS)
    rbox(d, 1410, 865, 90, 90, BLU, BLS)
    dbl(d, 1328, 1410, 917)
    rbox(d, 2026, 895, 90, 90, GRY, GRS)
    for x in (716, 1223, 1729):
        rbox(d, x, 1193, 298, 148, GRY, GRS, ["Release by", "Mojaloop Support", "Team"])
    for a, b2 in [(1014, 1223), (1520, 1729)]:
        dbl(d, a, b2, 1271)
    rbox(d, 1086, 1401, 90, 90, GRY, GRS)
    rbox(d, 1610, 1401, 90, 90, GRY, GRS)
    # connectors
    path(d, [(522, 242), (522, 507), (656, 507), (656, 655)])
    path(d, [(731, 657), (731, 507), (850, 507), (850, 245)])
    path(d, [(972, 249), (972, 507), (1163, 507), (1163, 655)])
    path(d, [(1476, 242), (1476, 269), (1669, 269), (1669, 302)], arrow=False)
    path(d, [(1669, 392), (1669, 655)])
    path(d, [(1238, 344), (1455, 344), (1455, 863)])
    path(d, [(448, 242), (448, 1267), (714, 1267)])
    path(d, [(889, 249), (889, 1044), (1053, 1044), (1053, 1230), (1221, 1230)])
    path(d, [(656, 805), (656, 1044), (791, 1044), (791, 1191)])
    path(d, [(1014, 910), (1130, 910), (1130, 1399)])
    path(d, [(1282, 955), (1280, 1191)])
    path(d, [(1455, 955), (1455, 1044), (1372, 1044), (1372, 1191)])
    path(d, [(1446, 1193), (1446, 1133), (1878, 1133), (1878, 245)])
    for x, y, t in [(520, 442, "pull"), (853, 451, "contributions"),
                    (1431, 450, ["pull mid-PI", "release", "e.g. bugfix"]), (1130, 1007, "hotfix"),
                    (1290, 1014, ["custom", "feature"]), (1458, 1001, "bugfix"),
                    (1821, 1016, ["contribute bugfixes,", "features, etc."])]:
        lines = [t] if isinstance(t, str) else t
        w = max(len(l) for l in lines) * 32 * 0.52 + 10
        h = len(lines) * 40
        d.rect(x - w / 2, y - h / 2, w, h, fill="#fff", stroke="none", sw=0)
        d.text(x, y, t, size=32, lh=40)
    d.save(P(n), "Release service components")
