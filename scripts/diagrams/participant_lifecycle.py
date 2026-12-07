"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/participantLifecycleManagement/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/participantLifecycleManagement/assets")
TEAL = "#12a985"


def head(b, title, sub=None):
    w = max(331, len(title) * 18 + 50)
    b.banner(715 - w / 2, 6, w, 87 if sub else 47, title, size=34, fill="#e6e6e6" if sub else "#f0f0f0")
    if sub:
        b.banner(549, 127, 331, 47, sub, size=34, fill="#f0f0f0")


def admin(b, x, y, w, h):
    b.node(x, y, w, h, "Operational/Admin API", size=12, ty=14, r=30)


def plm_bc(b, x, y, w, h):
    b.node(x, y, w, h, "Participant Lifecycle Management BC", size=12, ty=13, r=30)


def notif(b, x, y, w=137, h=129):
    b.node(x, y, w, h, "Notifications BC", size=12, ty=13, r=26)


def review(b, x, y):
    """The 'REVIEW' sticker used on some boards."""
    b.add(f'<ellipse cx="{x}" cy="{y}" rx="88" ry="82" fill="#4262ff"/>')
    b.text(x, y, "REVIEW", size=34, fill="#fff", weight="bold")


def init_request(n, title, includes, op, checks, sticky_side=True, trigger="Trigger checker notification",
                 resp="Response - Requires Approval", h=665):
    """Common 'Initial Request' maker board."""
    b = Board(1429, h, f"{title} - Initial Request")
    head(b, title, "Initial Request")
    b.actor(52, 305, "Maker")
    b.actor(52, 558, "Checker")
    if includes:
        b.sticky(174, 146, 179, 96, includes[1], head=includes[0], fill=RED, size=13)
    admin(b, 416, 210, 167, 227)
    plm_bc(b, 810, 210, 167, h - 222)
    notif(b, 431, 467)
    b.arrow([(118, 274), (414, 274)], op, size=19)
    b.arrow([(415, 345), (118, 345)], resp, size=19, lpos="below")
    b.arrow([(585, 271), (808, 271)])
    b.arrow([(808, 349), (585, 349)])
    b.note(821, 257, 144, 236, checks, size=13)
    b.note(821, 515, 144, 50, trigger, size=13, bullets=False)
    b.arrow([(808, 503), (569, 503)], "NotifyRequested", dotted=True, size=19)
    b.arrow([(430, 559), (118, 559)], "Notify", dotted=True, size=19)
    b.arrow([(569, 587), (808, 587)], "NotifyReport", dotted=True, size=19, lpos="below")
    return b


# ---------------------------------------------------------------- create participant: initial request
n = "ML2RA_PLM-ucCreateParticipantInit_Apr22-a_P1-1429"
if want(n):
    b = init_request(n, "Create Participant", ("Includes:", "Type of participant, Limits, thresholds, endpoints, "
                     "initial accounts"), "CreateParticipant (full structure)",
                     ["Validate request structure", "Valid semantics of request", "Duplicate check",
                      "Evaluate scheme rules", "If everything ok create a pending approval state and return a "
                      "pending resp"])
    b.sticky(985, 191, 162, 88, "Get rules from platform config cross-cutting concern for all config and rules",
             fill=GREEN, size=13)
    b.sticky(985, 290, 162, 88, "For the role check, the token needs to include a list of roles the user/app was "
             "granted", fill=PALE, size=13)
    b.save(P(n))


# ---------------------------------------------------------------- approval boards
def approval(n, h, title, get_op, approve_op, checks, trigger, pending=None, fwd=True, plm_title=None, ch=125):
    b = Board(1429, h, title)
    b.banner(549, 4, 331, 48, title, size=34, fill="#f0f0f0")
    b.actor(52, 183, "Checker")
    b.actor(52, 413, "Checker")
    b.actor(52, 606, "Maker")
    admin(b, 416, 85, 167, 392)
    plm_bc(b, 810, 85, 167, h - 90)
    notif(b, 427, 541, 137, 129)
    b.arrow([(118, 137), (414, 138)], get_op, size=19)
    b.arrow([(415, 207), (118, 205)], "Response", size=19, lpos="below")
    b.arrow([(580, 131), (806, 132)])
    b.arrow([(806, 209), (580, 209)])
    b.note(821, 140, 145, 95, pending or ["return list of operations pending approval"], size=13,
           bullets=not isinstance(pending, str))
    b.arrow([(118, 413), (414, 412)], approve_op, size=19)
    b.arrow([(583, 410), (808, 410)], approve_op if fwd else None, size=19)
    if checks:
        b.note(821, 390, 145, ch, checks, size=13)
    b.arrow([(808, 571), (566, 573)], "NotifyRequested", dotted=True, size=19)
    b.arrow([(426, 606), (118, 606)], "Notify", dotted=True, size=19)
    b.arrow([(566, 640), (808, 638)], "NotifyReport", dotted=True, size=19)
    if trigger:
        b.note(821, 566 + (ch - 125) // 2, 145, 60, trigger, size=13)
    return b


n = "ML2RA_PLM-ucCreateParticipantAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 744, "Approval", "GetPendingParticipants", "ApproveParticipant",
                 ["Validate request structure", "Valid semantics of request", "Verify make-checker"],
                 ["Trigger maker notification", "Change state to approvedT"])
    b.sticky(1087, 291, 156, 51, "If the DFSP is not of PISP type", fill=TEAL, size=13)
    b.node(1251, 361, 167, 100, "Accounts & Balances BC", size=12, ty=11, r=24)
    b.note(1265, 390, 140, 50, "create accounts and limits", size=13, bullets=False)
    b.arrow([(978, 410), (1249, 410)], ["CreateParticipantAccounts/", "WithLimits"], size=19, lxy=(1112, 379))
    b.arrow([(1249, 448), (978, 450)])
    b.node(1251, 576, 167, 122, "Settlement BC", size=12, ty=11, r=24)
    b.note(1266, 604, 137, 87, "Create Settlement/Position Accounts for each SettlementModel", size=13,
           bullets=False)
    b.arrow([(978, 638), (1249, 638)], "ParticipantCreated", dotted=True, size=19)
    b.save(P(n))

# ---------------------------------------------------------------- manage funds: initial request
n = "ML2RA_PLM-ucManageFundsInit_Apr22-a_P1-1429"
if want(n):
    b = Board(1429, 641, "Manage Funds - Initial Request")
    head(b, "Manage Funds", "Initial Request")
    b.actor(52, 303, "Maker")
    b.actor(52, 528, "Checker")
    b.sticky(196, 168, 158, 68, "Doesn't reflect an actual deposit or withdrawal", fill=RED, size=13)
    admin(b, 426, 207, 167, 228)
    plm_bc(b, 820, 207, 167, 426)
    notif(b, 441, 463)
    b.arrow([(118, 272), (424, 270)], "ManageFunds (Deposit/Withdraw)", size=19)
    b.arrow([(425, 343), (118, 342)], "Response - Requires Approval", size=19, lpos="below")
    b.arrow([(595, 269), (818, 270)])
    b.arrow([(818, 347), (595, 347)])
    b.note(831, 256, 144, 181, ["Verify FSP and account", "Decide if Maker checker verification is required",
                                "Put request in pending approval state"], size=13)
    b.note(831, 494, 144, 52, ["Trigger checker notification"], size=13)
    b.arrow([(818, 500), (581, 500)], "NotifyRequested", dotted=True, size=19)
    b.arrow([(440, 530), (118, 530)], "Notify", dotted=True, size=19)
    b.arrow([(580, 549), (818, 549)], "NotifyReport", dotted=True, size=19, lpos="below")
    b.rect(1009, 230, 409, 233, fill="none", stroke=RED, sw=2)
    b.text(1213, 244, "Updated 19 Oct 2021", size=8, weight="bold")
    b.node(1282, 274, 125, 110, ["Accounts and", "Balances BC"], size=12, ty=9, r=22)
    b.arrow([(1022, 312), (1280, 310)], ["Create entry in participant's settlements", "account (according to model)"],
            size=13, lxy=(1150, 289))
    b.arrow([(1280, 354), (1028, 406)])
    review(b, 1310, 545)
    b.save(P(n))


n = "ML2RA_PLM-ucManageFundsAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 731, "Approval", "GetPendingManageFunds", ["ApproveManageFunds", "(Deposit/Withdraw)"],
                 ["Verify request is valid", "Update the state and proceed with account instructions",
                  "Keeps track of the account mapping"], ["Trigger maker notification"],
                 pending=["List of operations pending approval"], fwd=False, ch=160)
    b.node(1242, 361, 167, 146, ["Accounts and Balances", "BC"], size=12, ty=11, r=24)
    b.arrow([(990, 407), (1240, 407)], ["ManageFundsCreditDebit/", "PairInstruction"], size=19, lxy=(1117, 376))
    b.arrow([(1240, 466), (990, 467)])
    b.save(P(n))

n = "ML2RA_PLM-ucUpdateEndpointsInit_Apr22-a_P1-1429"
if want(n):
    b = init_request(n, "Update Endpoints", None, "UpdateEndpoints",
                     ["Validate request structure", "Valid semantics of request", "Duplicate check",
                      "Evaluate scheme rules", "If everything ok create a pending approval state and return a "
                      "pending resp"], h=646)
    b.save(P(n))

n = "ML2RA_PLM-ucUpdateEndpointAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 741, "Approval", "GetPendingEndpointUpdates", "ApproveEndpointsUpdate",
                 ["Validate request structure", "Valid semantics of request", "Perform Health Check on the endpoint"],
                 ["Trigger maker notification"], pending="return list of operations pending approval", fwd=False)
    b.node(1241, 338, 167, 146, "Other BCs", size=12, ty=13, r=24)
    b.arrow([(1008, 409), (1239, 409)], ["ParticipantEndpoints/", "Updated"], dotted=True, size=19,
            lxy=(1124, 378))
    b.save(P(n))


n = "ML2RA_PLM-ucUpdateParticipantStatusInit_Apr22-a_P1-1429"
if want(n):
    b = init_request(n, "Update Participant Status", None, "UpdateParticipantState",
                     ["Validate request structure", "Valid semantics of request", "Evaluate scheme rules",
                      "If everything ok create a pending approval state and return a pending resp"], h=635)
    b.save(P(n))

n = "ML2RA_PLM-ucUpdateParticipantStatusAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 736, "Approval", "GetPendingStateUpdates", "ApproveParticipantStateUpdate",
                 ["Validate request structure", "Valid semantics of request"], [],
                 pending="return list of operations pending approval", fwd=False)
    b.node(1249, 336, 167, 146, "Other BCs", size=12, ty=13, r=24)
    b.arrow([(1033, 409), (1239, 409)], "ParticipantStateUpdated", dotted=True, size=15, lxy=(1127, 395))
    b.save(P(n))

n = "ML2RA_PLM-ucGetParticipant_Apr22-a_1429"
if want(n):
    b = Board(1429, 292, "Get Participant")
    b.banner(532, 7, 281, 87, "Get Participant", size=34)
    b.node(4, 128, 171, 155, "Other BC", size=12, ty=13, r=30, weight="normal")
    b.node(607, 128, 167, 155, "Participant Lifecycle Management", size=12, ty=13, r=30)
    b.note(620, 190, 141, 31, "Get Participant Info", size=13, bullets=False)
    b.arrow([(176, 171), (605, 171)], "GetParticipantInfo", size=19)
    b.arrow([(605, 237), (176, 237)], "Response", size=19)
    b.save(P(n))


def pale(b, x, y, w, h, lines, size=13):
    b.rect(x + 6, y + 8, w, h, fill="#ddd")  # soft shadow like the sticky notes
    b.rect(x, y, w, h, fill=PALE)
    b.text(x + 12, y + 14, lines, size=size, anchor="start", valign="top", lh=size * 1.45)


n = "ML2RA_PLM-ucAddParticipantAccountInit_Apr22-a_P1-1429"
if want(n):
    b = init_request(n, "Add Participant Accounts", None, "AddParticipantAccount",
                     ["Validate request structure", "Valid semantics of request", "Duplicate check",
                      "Evaluate scheme rules", "If everything ok create a pending approval state and return a "
                      "pending resp"], h=679)
    b.rect(188, 101, 184, 106, fill=GREEN)
    b.text(196, 117, "Account", size=13, anchor="start")
    for i, t in enumerate(["name", "currency", "accountType", "limits"]):
        b.text(210, 136 + i * 18.5, "•  " + t, size=13, anchor="start")
    pale(b, 1015, 75, 252, 136, ["Same use Case flow to be re-used", "for:", "- Update Liquidity Limits and",
                                 "Warning Thresholds", "- Update Participant Account Status", "(Enable/Disable)"])
    b.save(P(n))

n = "ML2RA_PLM-ucAddParticipantAccountAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 851, "Approval", "GetPendingParticipantsAccounts", "ApproveParticipantAccount",
                 [], ["Trigger maker notification", "Change state to approved"], fwd=False,
                 pending=["Validate request structure", "Valid semantics of request", "Verify make-checker"])
    pale(b, 1016, 172, 258, 140, ["", "Enabled/DisabledParticipantAccount", "UpdateParticipantAccountLimit",
                                  "UpdateParticipantAccountThreshold"])
    b.node(1271, 431, 119, 109, ["Accounts &", "Balances BC"], size=12, ty=10, r=20)
    b.note(1276, 472, 110, 50, "create accounts and limits", size=13, bullets=False)
    b.arrow([(1022, 457), (1253, 457)], ["CreateParticipantAccount/", "WithLimits"], size=19, lxy=(1140, 425))
    b.arrow([(1253, 500), (1024, 500)])
    b.node(1271, 619, 119, 106, ["Settlement", "BC"], size=12, ty=10, r=20)
    b.arrow([(1024, 656), (1253, 656)], "ParticipantAccountAdded", dotted=True, size=19, lpos="below")
    pale(b, 1010, 700, 257, 138, ["ParticipantAccountEnabled /", "ParticipantAccountDisabled",
                                  "ParticipantLiquidityLimitChanged", "ParticipantThresholdChanged"])
    b.save(P(n))

n = "ML2RA_PLM-ucLiquidityCoverReserveInit_Apr22-a_P1-1429"
if want(n):
    b = init_request(n, "Liquidity Cover Reservations", None, "ReserveLiquidityCover",
                     ["Verify FSP", "verify account mapping", "get the current liq position & verify",
                      "request the entries from the accounts and balances"], h=629)
    b.save(P(n))

n = "ML2RA_PLM-ucLiquidityCoverReserveAppro_Apr22-a_P2-1429"
if want(n):
    b = approval(n, 749, "Approval", ["GetPendingLiquidityCover/", "Reservations"],
                 ["ApproveLiquidityCover/", "Reservation"], [], [], fwd=False,
                 pending="return list of operations pending approval")
    b.note(821, 285, 145, 198, ["Verify FSP", "verify account mapping", "get the current liq position & verify",
                                "request the entries from the accounts and balances"], size=13)
    b.note(821, 489, 145, 181, "% Liquidity cover should be calculated at the time of being set and then the cover "
           "should be a \"static\" values based on the % that was set.", size=13, bullets=False, fill=GREEN)
    b.note(821, 677, 145, 50, ["Trigger maker notification"], size=13)
    b.node(1246, 385, 167, 209, ["Accounts and Balances", "BC"], size=12, ty=13, r=26)
    b.arrow([(1022, 430), (1227, 430)], ["Get current liquidity", "position"], size=19, lxy=(1120, 399))
    b.arrow([(1227, 448), (1022, 448)], "resp", size=19, lpos="below")
    b.arrow([(1025, 540), (1227, 540)], ["Request the entries", "to be recorded"], size=19, lxy=(1117, 509))
    b.arrow([(1227, 560), (1022, 560)], "resp", size=19, lpos="below")
    b.save(P(n))


def exceeded(n, title, banner, sticky, events, notes):
    b = Board(1429, 372, title)
    b.banner(*banner, title, size=34)
    b.rect(316, 104, 258, 51, fill=GREEN)
    b.text(445, 129, sticky, size=13)
    b.node(5, 177, 167, 100, "Transfers BC", size=12, ty=11, r=20)
    b.node(607, 130, 167, 235, "Participant Lifecycle Management", size=12, ty=12, r=30)
    b.node(1008, 170, 167, 115, "Notifications BC", size=12, ty=12, r=24)
    b.node(1288, 187, 128, 81, "DFSP", fill=MID, ty="mid", size=12, r=14)
    for (y, lab, below) in events:
        b.arrow([(172, y), (605, y)], lab, dotted=True, size=19, lpos="below" if below else "above")
    for (y, hh, t) in notes:
        b.note(634, y, 110, hh, t, size=12, bullets=False)
    b.arrow([(775, 191), (1006, 191)], "NotifyRequested", dotted=True, size=19)
    b.arrow([(1006, 260), (775, 260)], "NotifyReport", dotted=True, size=19, lpos="below")
    b.arrow([(1175, 227), (1286, 227)])
    return b


n = "ML2RA_PLM-ucLiquidityThresholdExceeded_Apr22-a_1429"
if want(n):
    b = exceeded(n, "Liquidity Threshold Exceeded", (413, 6, 517, 87),
                 ["these 2 events must inc. the position of", "the affected account"],
                 [(209, "TransferCommittedFulfiled", False), (248, "TransferReservedFulfiled", True)],
                 [(177, 46, "if the threshold was exceeded?"),
                  (247, 80, "record the fact that it was notified already, don't notify again")])
    b.save(P(n))

n = "ML2RA_PLM-ucLiquidityLimitedExceeded_Apr22-a_1429"
if want(n):
    b = exceeded(n, "Liquidity Limit Exceeded", (448, 6, 447, 87),
                 ["this event must inc. the position of the", "affected account"],
                 [(227, "TransferPrepareLiquidityCheckFailed", False)],
                 [(200, 70, "record the fact that it was notified already, don't notify again")])
    b.save(P(n))

n = "ML2RA_PLM-ucLiquidityCoverQuery_Apr22-a_1429"
if want(n):
    b = Board(1429, 767, "Liquidity Cover Queries")
    b.banner(267, 8, 767, 87, "Liquidity Cover Queries", size=34)
    admin(b, 448, 117, 167, 642)
    plm_bc(b, 842, 117, 167, 642)
    b.node(1246, 117, 167, 642, ["Accounts and Balances", "BC"], size=12, ty=13, r=30)
    rows = [(162, 187, 233, "Query current state of Liquidity Cover", "Request position of accounts", 191),
            (385, 415, 457, "Query history of Liquidity Cover", "Request position of accounts", 409),
            (621, 641, 690, "Query reservations", "Request reservation accounts", 588)]
    for (by, q, r, ql, rl, ny) in rows:
        b.node(6, by, 127, 95, ["Operator OR", "process"], fill=MID, ty="mid", size=12, weight="normal", r=18)
        b.arrow([(140, q), (433, q)], ql, size=15)
        b.arrow([(437, r), (140, r)], "resp", size=15, lpos="below")
        b.arrow([(626, q - 1), (833, q - 1)])
        b.arrow([(833, r - 12), (626, r - 12)])
        b.note(855, ny, 142, 143, ["Verify FSP", "verify account mapping",
                                   "request the info from the accounts and balances"], size=13)
        b.arrow([(1015, q - 3), (1243, q - 3)], rl, size=15)
        b.arrow([(1243, q + 30), (1013, q + 30)], "resp", size=15, lpos="below")
    b.save(P(n))
