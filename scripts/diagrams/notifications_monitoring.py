"""Redrawn diagrams for the notificationsAndAlerts and platformMonitoring bounded contexts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

PN, want = spec("docs/technical/reference-architecture/boundedContexts/notificationsAndAlerts/assets")
PM, _ = spec("docs/technical/reference-architecture/boundedContexts/platformMonitoring/assets")
FAINT = "#c8c8c8"


def left_banner(b, x, y, w, h, text, size=36):
    b.rect(x, y, w, h, fill="#e3e3e3")
    b.text(x + 20, y + h / 2, text, size=size, anchor="start", fill="#222")


def notify_board(n, w, h, title, src_title, src_sub, req, resp, dest, ys, size=36):
    b = Board(w, h, title)
    left_banner(b, ys["bx"], ys["by"], ys["bw"], 90, title, size=size)
    b.node(47, ys["src"], 150, h - ys["src"] - 15, src_title, src_sub, size=10, ty=12, r=30)
    b.note(60, ys["c1"], 124, 38, ["Constructs Notification"], size=9)
    b.note(60, ys["c2"], 124, 50, ["Handles logic for Compensating action"], size=9)
    b.node(416, ys["nb"], 140, ys["nbh"], "Notifications BC", size=10, ty=10, r=26)
    b.note(425, ys["rm"], 124, 24, ["Retry Management"], size=9)
    b.note(425, ys["dr"], 124, 24, ["Delivery Report"], size=9)
    b.node(881, ys["dst"], 131, 211, dest, fill="#777", ty="mid", size=10, weight="normal", r=24)
    b.arrow([(198, ys["req"]), (414, ys["req"])], req, dotted=ys["dot"], size=21)
    b.arrow([(558, ys["api"]), (879, ys["api"])], ys["api_label"], size=21, lpos="below")
    b.arrow([(879, ys["api"] + 60), (558, ys["api"] + 60)], "sync response", size=21, lpos="below", lcolor=FAINT)
    b.arrow([(414, ys["rep"]), (198, ys["rep"])], resp, dotted=ys["dot"], size=21, lpos="below")
    b.note(257, ys["inc"], 123, 38, "Includes response from Payee FSP", size=9, bullets=False)
    b.save(PN(n))


n = "sendAsyncNotificationWithDeliveryReport"
if want(n):
    notify_board(n, 1024, 584, "Send async notifications with delivery report", "FSP Interop APIs BC",
                 "(Transactional APIs)", "NotifyRequested", "NotifyReport", ["DFSP", "Payee"],
                 dict(bx=16, by=16, bw=775, src=169, c1=275, c2=433, nb=239, nbh=228, rm=303, dr=394, dst=247,
                      req=297, api=329, rep=430, inc=472, dot=True, api_label="FSPIOP API Request"))

n = "sendSyncNotificationWithDeliveryReport"
if want(n):
    notify_board(n, 1029, 635, "Send sync notifications with delivery report", "BC", None, "SendNotification",
                 ["SendNotification", "Response"], "Destination",
                 dict(bx=14, by=14, bw=775, src=218, c1=325, c2=483, nb=288, nbh=228, rm=353, dr=443, dst=297,
                      req=348, api=379, rep=480, inc=547, dot=False, api_label="API  Request"))


def alert(n, w, h, b_x, nb_x, dfsp_x, match, ys):
    b = Board(w, h, "Alert Notification")
    left_banner(b, ys["bx"], ys["by"], ys["bw"], 84, "Alert Notification", size=34)
    b.node(b_x, ys["top"], 141, 253, "BC", size=10, ty=12, r=26)
    b.node(nb_x, ys["top"], 130, 253, "Notifications BC", size=10, ty=12, r=26)
    b.note(nb_x + 8, ys["m"], 116, 75, ["Match " + match + " Event to registered Alerts", "Generate Notification"],
           size=9)
    b.note(nb_x + 8, ys["p"], 116, 22, ["Persist Alert Report"], size=9)
    b.node(dfsp_x, ys["d"], 122, 197, ["DFSP", "Payee"], fill="#777", ty="mid", size=10, weight="normal", r=24)
    b.arrow([(b_x + 143, ys["ev"]), (nb_x - 2, ys["ev"])], ["Canonical Event", "Produced by BC"], dotted=True,
            size=20, lxy=(b_x + 230, ys["ev"] - 40))
    b.arrow([(nb_x + 132, ys["api"]), (dfsp_x - 2, ys["api"])], "FSPIOP API Request", size=20, lpos="below")
    b.arrow([(dfsp_x - 2, ys["api"] + 56), (nb_x + 132, ys["api"] + 56)], "sync response", size=20, lpos="below",
            lcolor=FAINT)
    return b


n = "alertRegistration"
if want(n):
    b = alert(n, 1063, 499, 40, 389, 825, "Domain",
              dict(bx=22, by=4, bw=729, top=205, m=266, p=402, d=266, ev=262, api=345))
    b.save(PN(n))

n = "alertNotification"
if want(n):
    b = alert(n, 1063, 499, 33, 374, 802, "Canonical",
              dict(bx=14, by=15, bw=714, top=213, m=272, p=406, d=272, ev=268, api=348))
    b.save(PN(n))

# ---------------------------------------------------------------- platform monitoring use case example
n = "useCaseExample"
if want(n):
    b = Board(1425, 744, "Platform monitoring - use case example")
    dfsp(b, 1, 169, 116, 100, "Payer", dark=True, size=10)
    dfsp(b, 1, 478, 116, 185, "Payee", size=10)
    b.node(848, 1, 185, 81, "Settlements BC", size=10, ty=10, r=16)
    b.note(885, 21, 120, 49, "Inspect the prepare and return prepare with accounts", size=10, bullets=False)
    b.node(555, 171, 134, 573, "FSP Interop APIs BC", "(Transactional APIs)", size=10, ty=10, r=24)
    b.node(1138, 158, 149, 586, "Transfers BC", size=10, ty=12, r=24)
    s = 20
    b.arrow([(143, 202), (541, 201)], "POST /transfers", size=s)
    b.arrow([(541, 270), (143, 271)], "202 resp", size=s)
    b.note(562, 209, 120, 63, ["Validate request structure", "Valid semantics of request"], size=10)
    b.arrow([(696, 239), (851, 80)], dotted=True)
    b.text(772, 160, "TransferPrepareRequested", size=s)
    b.arrow([(1025, 82), (1134, 247)], dotted=True)
    b.text(1063, 140, "TransferPrepareAccountsAllocated", size=s)
    b.note(1155, 228, 122, 66, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    b.rect(1282, 228, 143, 57, fill=GREEN)
    b.text(1353, 241, "Transfer Duplicate exists,", size=11)
    b.text(1353, 256, "and Duplicate Hashes", size=11)
    b.add('<text font-size="11" text-anchor="middle" dominant-baseline="central" x="1353" y="271">'
          '<tspan font-weight="bold">DONT</tspan> match.</text>')
    b.arrow([(1136, 375), (690, 377)], "TransferPrepareDuplicateCheckFailed", dotted=True, size=s)
    b.note(562, 458, 120, 50, ["Construct and send notify/callback request"], size=10)
    b.arrow([(681, 483), (717, 483)], start=True)
    b.node(719, 468, 185, 57, "Operational API (Admin)", size=10, ty=7, r=12, weight="normal")
    b.note(734, 484, 158, 36, ["Query Participant Notification Callbacks URIs"], size=10)
    b.arrow([(905, 495), (919, 495)], start=True)
    b.node(920, 468, 185, 57, "Participant Lifecycle Management", size=10, ty=7, r=12, weight="normal")
    notif_full(b, 286, 374, 124, 201, 511, size=10)
    b.arrow([(540, 508), (410, 508)], "NotifyRequested", dotted=True, size=s, lxy=(414, 491))
    b.arrow([(270, 529), (137, 529)], "PUT /transfers/{id}/error", size=15, lxy=(197, 516))
    b.arrow([(410, 562), (530, 562)], "NotifyReport", dotted=True, size=s, lxy=(408, 546))
    b.note(562, 539, 120, 39, ["Compensating action?"], size=10)
    b.arrow([(690, 595), (1136, 595)], "TransferPrepareDuplicateCheckFailedCallbackReport", dotted=True, size=s,
            lsize=18, lxy=(915, 578))
    b.note(1152, 576, 119, 36, ["Persist Delivery Report"], size=10)
    b.save(PM(n))
