"""Redrawn diagrams for the reporting and scheduling bounded contexts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

PR, want = spec("docs/technical/reference-architecture/boundedContexts/reporting/assets")
PS, _ = spec("docs/technical/reference-architecture/boundedContexts/scheduling/assets")
VIOLET = "#7b3fa0"


def tool(b, x, y, w, h, lines, size=12):
    b.node(x, y, w, h, lines, fill=DARK, ty="mid", size=size, r=18)


def svc(b, x, y, w, h, title, body, size=9):
    b.rect(x, y, w, h, fill=MID, r=14)
    b.text(x + w / 2, y + 16, title, size=size, fill="#fff", weight="bold", lh=12)
    b.note(x + 11, y + h - 60 if body else y, w - 22, 50, body, size=size, bullets=False)


n = "ML2RA_Rpts_functionalOverview_Apr22-b"
if want(n):
    b = Board(1700, 576, "Reporting - Functional Overview")
    b.banner(300, 6, 550, 63, "Functional Overview", size=24)
    b.node(56, 121, 202, 167, "Client BC", size=13, ty=14, r=40)
    b.node(488, 121, 202, 167, "Reporting BC", size=13, ty=14, r=40)
    b.node(525, 174, 128, 62, ["Client BC", "Reporting", "Service/Component"], fill=MID, ty="mid", size=10, r=10)
    cylinder(b, 859, 165, 113, 76, ["Reporting Data", "Store"], size=12)
    tool(b, 776, 322, 279, 92, ["Reporting or dashboard", "Tool"], size=13)
    b.actor(915, 515, None, w=94, h=96)
    b.text(910, 563, "User or Operator", size=13)
    b.arrow([(277, 152), (474, 152)], "domain events", size=13, dotted=True, lpos="on")
    b.arrow([(276, 201), (474, 201)], "client pushed data", size=13, lpos="on")
    b.arrow([(474, 239), (272, 239)], "reporting bc pulled data", size=13, lpos="on", lxy=(381, 238))
    bubble(b, 318, 277, 73, 73, ["Multiple ways", "for client BC", "data to reach", "Reporting BC"])
    b.arrow([(690, 205), (857, 204)])
    b.arrow([(916, 322), (916, 243)])
    b.arrow([(916, 465), (916, 416)])
    bubble(b, 981, 102, 125, 62, ["This data structure is the", "contract to the clients", "(reports and dashboards)"])
    bubble(b, 1016, 236, 142, 73, ["Initial (inc.) reports and", "dashboards have to be", "discussed with product &",
                                   "Business Operations", "Workstream"])
    b.save(PR(n))

n = "ML2RA_Rpts_eventBasedReporting_Apr22-b"
if want(n):
    b = Board(1700, 674, "Event Based Reporting")
    b.banner(338, 12, 550, 63, "Event Based Reporting", size=24)
    bubble(b, 901, 5, 174, 85, "Preferred way!", size=20, r=14)
    for y, t in [(144, "Transfers BC"), (330, "Quotes BC"), (523, "BC X")]:
        b.node(17, y, 119, 158 if t != "BC X" else 114, t, size=12, ty=12, r=26)
    b.node(491, 137, 167, 531, "Reporting BC", size=12, ty=14, r=34)
    for y, t in [(167, ["Transfers Reporting", "Service"]), (357, ["Quotes Reporting", "Service"]),
                 (545, ["Audit Reporting Service"])]:
        b.rect(508, y, 133, 91, fill=MID, r=14)
        b.text(575, y + 16 if len(t) == 2 else y + 11, t, size=10, fill="#fff", weight="bold", lh=12)
        b.note(519, y + 31, 111, 49, "Translate event and persist important data in reporting model", size=9,
               bullets=False)
    bubble(b, 381, 137, 73, 50, ["Maybe we only", "need the", "completed", "transfers"], color=VIOLET)
    s = 14
    b.arrow([(155, 208), (441, 208)], "TransferPrepared", dotted=True, size=s)
    b.arrow([(159, 255), (442, 255)], "TransferFulfiled", dotted=True, size=s)
    b.arrow([(143, 370), (466, 370)], "QuoteReceived", dotted=True, size=s)
    b.arrow([(140, 442), (463, 442)], "QuoteAccepted", dotted=True, size=s)
    b.arrow([(145, 578), (467, 578)], "Create Audit Entry(s)", dotted=True, size=s)
    cylinder(b, 850, 289, 113, 76, ["Reporting Data", "Store"], size=10)
    b.arrow([(641, 229), (849, 326)], color="#999")
    b.arrow([(641, 406), (849, 328)], color="#999")
    b.arrow([(641, 590), (849, 330)], color="#999")
    tool(b, 1119, 243, 113, 168, ["Reporting or", "dashboard", "Tool"], size=12)
    b.arrow([(963, 327), (1117, 327)])
    b.save(PR(n))


def other_bc(b, x, y, w=119, h=89, api=True):
    b.node(x, y, w, h, "Other BC", size=12, ty=10, r=20)
    if api:
        b.note(x + 57, y + 25, 52, 27, "API", size=10, bullets=False)
    bubble(b, x - 24, y + 52 if api else y + 77, 65, 53, ["API abstracts", "and hides", "local data", "structures"],
           color=VIOLET)


n = "ML2RA_Rpts_pullReporting_Apr22-b"
if want(n):
    b = Board(1700, 356, "Pull Reporting")
    b.banner(303, 6, 550, 63, "Pull Reporting", size=24)
    other_bc(b, 30, 191)
    bubble(b, 393, 136, 73, 55, ["This cannot go", "directly to a", "BC's data", "source"], color=VIOLET)
    b.node(494, 94, 167, 255, "Reporting BC", size=12, ty=14, r=34)
    b.rect(505, 154, 145, 162, fill=MID, r=24)
    b.text(578, 172, ["Bounded context X", "Reporting Service"], size=10, fill="#fff", weight="bold", lh=12)
    b.note(514, 192, 128, 58, "Gets data that is not available through events", size=11, bullets=False)
    b.note(535, 264, 97, 43, "Transform the data and store it", size=10, bullets=False)
    b.arrow([(578, 251), (583, 263)])
    b.arrow([(481, 216), (161, 216)], "Get Data (api call)", size=15)
    b.arrow([(158, 237), (481, 237)])
    cylinder(b, 853, 206, 113, 76, ["Reporting Data", "Store"], size=12)
    b.arrow([(650, 280), (852, 245)], color="#777")
    bubble(b, 898, 111, 84, 84, ["This data", "structure is the", "contract to the", "clients (reports",
                                 "and dashboards)"])
    tool(b, 1122, 161, 113, 167, ["Reporting or", "dashboard", "Tool"], size=12)
    b.arrow([(966, 245), (1120, 245)])
    b.save(PR(n))

n = "ML2RA_Rpts_pushReporting_Apr22-b"
if want(n):
    b = Board(1700, 332, "Push Reporting")
    b.banner(302, 8, 550, 63, "Push Reporting", size=24)
    other_bc(b, 30, 189, api=False)
    b.node(493, 119, 167, 205, "Reporting BC", size=12, ty=14, r=34)
    b.rect(513, 185, 128, 101, fill=MID, r=20)
    b.text(577, 203, ["Bounded context X", "Reporting Service"], size=10, fill="#fff", weight="bold", lh=12)
    b.note(519, 222, 117, 43, "puts data in reporting data store", size=11, bullets=False)
    b.arrow([(159, 239), (481, 239)], "Sends Data", size=14)
    cylinder(b, 852, 203, 113, 76, ["Reporting Data", "Store"], size=12)
    b.arrow([(641, 242), (850, 241)], color="#777")
    bubble(b, 894, 98, 84, 84, ["This data", "structure is the", "contract to the", "clients (reports",
                                "and dashboards)"])
    tool(b, 1118, 157, 113, 167, ["Reporting or", "dashboard", "Tool"], size=12)
    b.arrow([(966, 241), (1116, 241)])
    b.save(PR(n))

LIGHT = "#fff9c4"


def numbered(b, x, y, w, h, items, size=12):
    b.rect(x, y, w, h, fill=GREY)
    for i, t in enumerate(items):
        b.text(x + 18, y + 15 + i * 17, f"{i + 1}. {t}", size=size, anchor="start")


def sched_board(n, title, h, req, err_items, sched_note, alert_note, top=None):
    b = Board(1817, h, title)
    b.banner(500, 8, 792, 89, title, size=36)
    y0 = 176 if not top else 186
    b.node(4, y0, 231, 254, "Bounded Context A", size=10, ty=16, r=50)
    b.node(575, y0, 231, 254, "Scheduling BC", fill=LIGHT, size=10, ty=16, r=50)
    b.note(613, y0 + 74, 155, 47, sched_note, size=12, bullets=False)
    b.node(1581, y0 if not top else 203, 231, 219, "Notifications Bounded Context", size=10, ty=15, r=50)
    b.note(1619, y0 + 89 if not top else 292, 155, 29, "Alert administrator", size=12, bullets=False)
    if top:
        numbered(b, 287, 148, 248, 82, top)
    b.arrow([(236 if not top else 247, y0 + 110), (574 if not top else 562, y0 + 110)], req, size=16,
            lxy=(413, y0 + 82) if isinstance(req, list) else (412, y0 + 96))
    b.arrow([(574, y0 + 161), (236, y0 + 161)], "Confirmation Response", size=16, lpos="below")
    b.arrow([(574, y0 + 204), (236, y0 + 204)], "Error Response", size=16, lpos="below")
    numbered(b, 272, y0 + 230, 248, 47, err_items)
    b.note(819, y0 + 47 if not top else 254, 154, 47, alert_note, size=12, bullets=False)
    b.arrow([(809, y0 + 106 if not top else 313), (1567, y0 + 106 if not top else 313)], "Raise Alert", size=16)
    b.save(PS(n))


n = "schedulingCreateReminder_20211021"
if want(n):
    sched_board(n, "Create reminder", 460, ["Create Reminder", "Inc. payload and transport"],
                ["Malformed instruction", "Error in handling instruction"],
                "Validate and persist the reminder information", "Unable to persist the reminder information")

n = "schedulingDeleteRecurringReminder_20211021"
if want(n):
    sched_board(n, "Delete (Recurring) Reminder", 465, "Delete recurring reminder",
                ["Malformed instruction", "Error in handling instruction"],
                "Validate and update the reminder information", "Unable to process the instruction",
                top=["Malformed instruction", "Missing reminder", "Past reminder", "Error in handling instruction"])

n = "schedulingReminderTriggered_20211021"
if want(n):
    b = Board(1817, 425, "Reminder Triggered")
    b.banner(499, 8, 792, 89, "Reminder Triggered", size=36)
    b.node(596, 164, 231, 254, "Scheduling BC", fill=LIGHT, size=10, ty=16, r=50)
    b.rect(643, 262, 154, 81, fill=GREY)
    b.text(649, 276, "When time comes:", size=12, anchor="start")
    b.note(653, 284, 140, 58, ["Calls client BC or sends event with payload"], size=12, fill="none")
    b.node(1579, 164, 231, 254, "Bounded Context A", size=10, ty=16, r=50)
    b.note(1621, 240, 155, 29, "Do work", size=12, bullets=False)
    numbered(b, 1236, 129, 246, 63, ["Unreachable destination", "Error in handling instruction", "Tardiness"])
    b.arrow([(832, 243), (1549, 243)], "Execute http callback with payload", size=16)
    b.rect(1198, 270, 21, 17, fill=GREY)
    b.text(1208, 279, "OR", size=12)
    b.arrow([(836, 343), (1553, 343)], "Publish event with payload", size=16, dotted=True)
    b.save(PS(n))
