"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/transfers/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/transfers/assets")
LIME = "#cee741"
FCRM_GREEN = "#8fd14f"


def plm_small(b, x, y, w=147, h=69, text="Query Participant Notification Callbacks URIs", size=9, bullets=False):
    b.node(x, y, w, h, ["Participant Lifecycle Management"], size=size, ty=8, r=10, weight="normal")
    if text:
        b.note(x + 7, y + 17, w - 14, h - 24, [text] if bullets else text, size=size, bullets=bullets)


def notif_col(b, x, y, w, h, ny, size=9):
    b.node(x, y, w, h, "Notifications BC", size=size, ty=10, r=22)
    b.note(x + 6, ny, w - 12, 56, ["Retry Management", "Delivery Report"], size=size)


def fcrm_solution(b, x, y, w=130, h=605):
    """Actio Financial Crime Risk Management Solution block with its vertical pipeline graphic."""
    b.node(x, y, w, h, ["Actio Financial Crime", "Risk Management", "Solution"], fill=FCRM_GREEN, size=9, ty=10,
           r=26)
    gx, gy, gh = x - 12, y + 62, 160
    b.rect(gx, gy, 150, gh + 10, fill="#e6f5d9", stroke="#6c6", sw=1)
    labels = ["Transaction Monitoring Service API", "Data preparation", "Transaction Evaluation", "",
              "Investigation Services API"]
    for i, lab in enumerate(labels):
        if not lab:
            continue
        bx = gx + 2 + i * 27 if i < 3 else gx + 130
        b.rect(bx, gy + 4, 18, gh, fill="#9f9", stroke="#393", sw=1)
        b.text(bx + 9, gy + 4 + gh / 2, lab, size=8, angle=-90)
    b.add(f'<ellipse cx="{gx + 103}" cy="{gy + 55}" rx="16" ry="5" fill="#2c2" stroke="#060"/>'
          f'<rect x="{gx + 87}" y="{gy + 55}" width="32" height="34" fill="#2c2" stroke="none"/>'
          f'<ellipse cx="{gx + 103}" cy="{gy + 89}" rx="16" ry="5" fill="#2c2" stroke="#060"/>')
    b.text(gx + 103, gy + 22, ["Evaluation", "results"], size=5, lh=6)
    b.text(gx + 103, gy + 140, ["Evaluation", "data"], size=5, lh=6)
    b.path(f"M{gx + 92},{gy + 30} C{gx + 100},{gy + 32} {gx + 103},{gy + 40} {gx + 103},{gy + 48}", color="#333")
    b.path(f"M{gx + 103},{gy + 96} C{gx + 103},{gy + 115} {gx + 110},{gy + 125} {gx + 122},{gy + 130}",
           color="#333")


# ---------------------------------------------------------------- perform transfer (universal mode)
n = "ML2RA_Trf_ucPerformTrfUniMode_Mar22a"
if want(n):
    b = Board(1837, 852, "Perform Transfer (Universal Mode)")
    b.banner(207, 5, 483, 63, "Perform Transfer (Universal Mode)", size=24)
    dfsp(b, 3, 224, 92, 78, "Payer", dark=True, size=9)
    dfsp(b, 3, 419, 92, 148, "Payee", size=9)
    dfsp(b, 3, 701, 92, 79, "Payer", dark=True, size=9)
    b.node(605, 88, 147, 65, "Settlements BC", size=9, ty=8, r=12)
    b.note(611, 106, 136, 38, "Inspect the prepare and return prepare with accounts", size=9, bullets=False)
    b.node(428, 215, 106, 603, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(818, 214, 118, 605, "Transfers BC", size=9, ty=10, r=20)
    b.node(1143, 288, 126, 531, ["Accounts and Balances", "BC"], size=9, ty=10, r=20)
    b.node(1283, 262, 72, 557, ["Scheduling", "BC"], size=9, ty=8, r=14)
    b.node(1369, 214, 104, 605, ["Financial Crime Risk", "Listener"], fill=LIME, size=9, ty=10, r=20)
    fcrm_solution(b, 1578, 214)
    b.node(1112, 110, 147, 45, "Participant Lifecycle Management", size=9, ty=8, r=10, weight="normal")
    s = 9.5
    b.arrow([(100, 252), (418, 251)], "POST /transfers", size=s)
    b.arrow([(415, 305), (100, 307)], "202 resp", size=s)
    b.note(434, 267, 94, 90, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(535, 268), (608, 125)], dotted=True)
    b.text(580, 170, "TransferPrepareRequested", size=s)
    b.arrow([(752, 120), (818, 278)], dotted=True)
    b.text(773, 171, "TransferPrepareAccountsAllocated", size=s)
    b.sticky(933, 84, 136, 72, "This response carries the accounts, so the transfers BC can request the correct "
             "ledger entries to be created", fill=PALE, size=9)
    b.note(823, 236, 112, 140, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state",
                                ("This state should include the 4 accounts as provided by the settlements",
                                 "bold")], size=9)
    b.arrow([(937, 262), (1112, 134)])
    b.text(1032, 197, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=14)
    b.arrow([(937, 273), (1368, 240)], "TransferPrepareAccepted", dotted=True, size=s, lxy=(1146, 251))
    b.arrow([(937, 283), (1280, 283)], "CreateScheduleReminder", size=s, lxy=(1104, 274))
    b.note(1287, 293, 63, 77, "Starts a process to schedule a Timeout event", size=9, bullets=False)
    b.arrow([(937, 334), (1140, 334)])
    b.text(1036, 320, ["Debit: payer liquidity", "Credit: payer reserved"], size=s, lh=14)
    b.arrow([(1140, 367), (939, 367)], "Success", size=s, lpos="below")
    b.note(1155, 323, 117, 87, ["Validate accounts for each participant", "Validate position for payer participant",
                                "Reserve funds for Payer"], size=9)
    b.rect(1006, 392, 157, 34, fill=GREEN)
    b.text(1084, 409, ["this response must inc. the", "position of the affected account"], size=9, lh=13)
    b.rect(720, 346, 98, 46, fill=GREEN)
    b.text(724, 369, ["this event must inc.", "the position of the", "affected account"], size=9, anchor="start",
           lh=13)
    b.note(1375, 277, 92, 62, ["Collect data", "Prepare review request"], size=9)
    b.arrow([(1477, 308), (1565, 308)])
    b.text(1485, 293, ["submit transfer", "data"], size=s, anchor="start", lh=13)
    b.arrow([(1712, 268), (1820, 266)], dotted=True)
    b.text(1770, 273, "TransferEvaluatedByFCRMS", size=s)
    b.arrow([(1576, 484), (1476, 484)], dotted=True)
    b.text(1520, 476, "TransferEvaluatedByFCRMS", size=s)
    b.arrow([(818, 403), (535, 403)], "TransferPrepared", dotted=True, size=s, lxy=(675, 394))
    b.note(823, 386, 112, 48, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(434, 406, 94, 61, ["Construct and send notify/callback request"], size=9)
    b.arrow([(537, 426), (568, 426)], start=True)
    plm_small(b, 568, 409)
    notif_col(b, 206, 339, 117, 158, 438)
    b.arrow([(424, 444), (323, 444)], "NotifyRequested", dotted=True, size=s, lxy=(372, 436))
    b.arrow([(200, 462), (106, 462)], "POST /transfers", size=s, lxy=(158, 453))
    b.arrow([(325, 491), (424, 491)], "NotifyReport", dotted=True, size=s, lxy=(372, 482))
    b.note(434, 476, 94, 36, ["Compensating action?"], size=9)
    b.arrow([(546, 499), (818, 499)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(655, 490))
    b.note(823, 450, 112, 99, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(106, 551), (418, 551)], "PUT /transfers/{ID}", size=s)
    b.rect(206, 562, 124, 22, fill=GREEN)
    b.text(268, 573, "transferState=committed", size=9)
    b.note(434, 527, 94, 138, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(537, 582), (818, 581)], "TransferFulfilCommittedRequested", dotted=True, size=s, lxy=(673, 573))
    b.note(823, 560, 112, 86, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    b.arrow([(942, 629), (1137, 629)])
    b.text(1034, 612, ["Debit: payer reserved", "Credit: payee liquidity"], size=s, lh=14)
    b.arrow([(1140, 652), (939, 652)], "Success", size=s, lpos="below")
    b.note(1150, 580, 113, 72, ["Validate accounts for each participant", "Commit funds for Payee"], size=9)
    b.rect(1073, 656, 169, 34, fill=GREEN)
    b.text(1157, 673, ["this response must inc. the position", "of the affected account"], size=9, lh=13)
    b.arrow([(818, 684), (543, 684)], "TransferCommittedFulfiled", dotted=True, size=s, lxy=(675, 675))
    b.note(823, 657, 112, 51, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(937, 694), (1283, 690)], "DeleteScheduleReminder", size=s, lpos="below")
    b.note(1290, 656, 61, 77, "Cancel process for scheduled Timeout event", size=9, bullets=False)
    b.arrow([(937, 709), (1037, 773)], dotted=True)
    b.text(1014, 748, "TransferCommittedFulfiled", size=s)
    plm_small(b, 983, 773, w=145, h=72, text=None, bullets=False)
    b.note(990, 790, 131, 50, ["Check Thresh-holds", "Send notification (if required)"], size=9)
    b.note(434, 686, 94, 47, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(537, 707), (568, 707)], start=True)
    plm_small(b, 568, 696, w=148, h=58)
    notif_col(b, 205, 596, 113, 199, 731)
    b.arrow([(415, 717), (330, 717)], "NotifyRequested", dotted=True, size=s, lxy=(376, 711))
    b.arrow([(200, 749), (106, 749)], ["PUT /transfers/{id}", "Callback"], size=s, lxy=(150, 734))
    b.arrow([(325, 781), (418, 781)], "NotifyReport", dotted=True, size=s, lxy=(374, 771))
    b.note(434, 768, 94, 32, "Compensating action?", size=9, bullets=False)
    b.arrow([(546, 800), (818, 800)], "TransferFulfilCommittedCallbackReport", dotted=True, size=s, lxy=(688, 791))
    b.note(823, 746, 112, 59, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P(n))

# ---------------------------------------------------------------- query (GET) transfer
n = "ML2RA_Trf_ucQueryTrfGET_Mar22a"
if want(n):
    b = Board(1837, 494, "Query (GET) Transfer")
    b.banner(206, 4, 272, 63, "Query (GET) Transfer", size=24)
    dfsp(b, 3, 149, 92, 80, "Payer", dark=True, size=9)
    dfsp(b, 3, 304, 92, 141, "Payer", dark=True, size=9)
    b.node(428, 130, 107, 359, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(829, 130, 114, 359, "Transfers BC", size=9, ty=10, r=20)
    b.node(1149, 54, 125, 45, "Participant Lifecycle Management", size=8, ty=8, r=10, weight="normal")
    s = 13
    b.arrow([(98, 172), (408, 172)], "GET /transfers/{id}", size=s)
    b.arrow([(408, 212), (98, 213)], "202 resp", size=s)
    b.note(434, 177, 94, 90, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(537, 190), (829, 191)], "TransferQueryReceived", dotted=True, size=s)
    b.note(830, 150, 108, 87, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(940, 149), (1147, 76)])
    b.text(948, 110, ["GetParticipantsTransfersData", "(If not cached)"], size=s, anchor="start", lh=19)
    b.arrow([(1276, 78), (1410, 79)], "PUT /transfers/{ID}", size=s, lxy=(1343, 66))
    b.arrow([(829, 247), (537, 247)], "TransferQueryResponse", dotted=True, size=s)
    b.note(830, 243, 108, 24, "Get Transfer", size=9, bullets=False)
    b.note(434, 310, 94, 61, ["Construct and send notify/callback request"], size=9)
    b.arrow([(537, 335), (568, 335)], start=True)
    plm_small(b, 568, 321, w=148, h=56)
    notif_col(b, 207, 253, 103, 191, 365)
    b.arrow([(427, 360), (320, 360)], "NotifyRequested", dotted=True, size=s, lxy=(372, 347))
    b.arrow([(195, 373), (102, 373)], ["PUT /transfers/", "{Id}"], size=s, lxy=(150, 350))
    b.arrow([(321, 400), (420, 400)], "NotifyReport", dotted=True, size=s, lxy=(368, 388))
    b.note(434, 384, 94, 36, ["Compensating action?"], size=9)
    b.arrow([(537, 422), (829, 421)], "TransferQueryResponseCallbackReport", dotted=True, size=s)
    b.note(832, 401, 106, 36, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))

# ---------------------------------------------------------------- bulk (WIP overview)
n = "ML2RA_Trf_ucPerformTrfBulk_2022-03-22-a"
if want(n):
    b = Board(1837, 820, "Perform Transfer - Bulk")
    b.banner(291, 3, 520, 64, "Perform Transfer - Bulk", size=24)
    b.rect(487, 86, 128, 23, fill=ORANGE)
    b.text(551, 97, "WIP", size=8)
    b.node(391, 140, 213, 169, "Accounts and Balances BC", size=9, ty=12, r=34)
    b.node(857, 140, 213, 169, "Settlements BC", size=9, ty=12, r=34)
    b.node(391, 372, 213, 169, "Transfers & Transactions BC", size=9, ty=12, r=34)
    b.node(781, 372, 205, 169, "Participant Lifecycle Management", size=9, ty=12, r=34)
    b.node(32, 617, 261, 76, "Notifications BC", size=9, ty=8, r=14)
    b.node(367, 617, 261, 76, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=8, r=14)
    b.node(809, 617, 261, 76, "Operational API", ["/Admin (platform admin)", "/Settlements", "/Participants", "/..."],
           size=9, ty=8, r=14)
    b.node(451, 782, 93, 34, "DFSP", fill=MID, ty="mid", size=9, r=6)
    b.actor(1023, 768, None, w=94, h=96)
    t = 14
    b.path("M857,186 C820,200 830,230 760,222 C700,215 650,206 606,207", dotted=False)
    b.path("M708,262 C740,245 790,228 855,225", dotted=True)
    b.path("M940,617 C950,560 1030,540 1027,450 C1020,360 900,310 760,265 C700,232 650,225 606,224")
    b.text(760, 275, "Http", size=t, halo=True)
    b.text(622, 264, ["Events", "for real-time", "settlements", " (if wanted)"], size=t, anchor="start",
           valign="top", lh=20)
    b.path("M630,338 C610,370 600,400 575,395 C560,390 560,375 565,370", dotted=True)
    b.path("M485,310 L485,370", dotted=True)
    b.text(460, 318, "Events", size=t, halo=True)
    b.path("M534,370 L534,312", dotted=True)
    b.text(533, 360, "Events", size=t, halo=True)
    b.path("M273,372 L273,604", dotted=True)
    b.text(273, 394, "Events", size=t, halo=True)
    b.path("M367,655 C310,650 280,600 250,560 C220,520 190,510 170,520 C150,530 150,580 162,615", dotted=True)
    b.text(220, 535, "Events", size=t, halo=True)
    b.path("M604,457 L779,457", dotted=True)
    b.rect(645, 437, 100, 40, fill="#fff")
    b.text(647, 445, ["Events", "(Transactions)"], size=t, anchor="start", valign="top", lh=20)
    b.path("M497,617 C497,560 540,545 640,535 C700,520 740,495 779,490", dotted=True)
    b.text(643, 532, "Events", size=t, halo=True)
    b.path("M497,617 L497,543")
    b.text(473, 582, "Events", size=t, halo=True)
    b.path("M897,617 C890,590 884,570 884,543")
    b.text(868, 578, "Http", size=t, halo=True)
    b.path("M940,617 C940,560 1060,560 1067,460 C1070,380 980,370 964,312")
    b.text(1053, 422, "Http", size=t, halo=True)
    b.path("M162,693 C165,760 200,795 449,799")
    b.text(232, 781, ["Http", "Callback"], size=t, anchor="start", valign="top", lh=20)
    b.path("M497,782 L497,693")
    b.text(496, 728, ["Http", "Req"], size=t, valign="top", lh=20)
    b.path("M544,799 C700,805 760,810 820,807 C900,800 940,760 940,693")
    b.text(803, 808, "Http", size=t, halo=True)
    b.path("M940,693 C940,740 950,770 977,769")
    b.save(P(n))

# ---------------------------------------------------------------- perform transfer with payee confirmation
n = "ML2RA_Trf_ucPerformTrfPayeeConfirm_Mar22a-P1-2"
if want(n):
    b = Board(1837, 988, "Perform Transfer With Payee Confirmation")
    b.banner(205, 4, 525, 63, "Perform Transfer With Payee Confirmation", size=24)
    dfsp(b, 3, 207, 83, 82, "Payer", dark=True, size=9)
    dfsp(b, 3, 400, 83, 147, "Payee", size=9)
    dfsp(b, 3, 681, 83, 79, "Payer", dark=True, size=9)
    dfsp(b, 3, 796, 83, 147, "Payee", size=9)
    b.node(598, 86, 157, 64, "Settlements BC", size=9, ty=8, r=12)
    b.note(608, 107, 137, 34, "Inspect the prepare and return prepare with accounts", size=9, bullets=False)
    b.node(429, 207, 106, 776, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(818, 208, 125, 775, "Transfers BC", size=9, ty=10, r=20)
    b.node(1144, 208, 125, 586, ["Accounts and Balances", "BC"], size=9, ty=10, r=20)
    b.node(1188, 101, 147, 48, ["Participant Lifecycle Management"], size=9, ty=8, r=10, weight="normal")
    s = 14
    b.arrow([(100, 238), (416, 237)], "POST /transfers", size=s)
    b.arrow([(416, 277), (100, 280)], "202 resp", size=s)
    b.note(434, 247, 94, 88, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(537, 247), (598, 115)], dotted=True)
    b.text(572, 170, "TransferPrepareRequested", size=s)
    b.arrow([(755, 118), (818, 262)], dotted=True)
    b.text(780, 173, "TransferPrepareAccountsAllocated", size=s)
    b.note(823, 240, 115, 75, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(945, 264), (1186, 127)])
    b.text(1071, 192, "GetParticipantsTransfersData", size=s)
    b.text(1088, 221, "(If not cached)", size=s)
    b.arrow([(955, 304), (1126, 305)])
    b.text(970, 271, ["Debit: payer liquidity", "Credit: payer reserved"], size=s, anchor="start", lh=20)
    b.arrow([(1126, 336), (963, 335)], "Success", size=s, lpos="below")
    b.note(1150, 252, 114, 115, ["Validate accounts for each participant", "Validate position for payer participant",
                                 "Reserve funds for Payer"], size=9)
    b.arrow([(818, 352), (537, 352)], "TransferPrepared", dotted=True, size=s)
    b.note(823, 322, 115, 50, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(434, 385, 94, 61, ["Construct and send notify/callback request"], size=9)
    b.arrow([(537, 395), (568, 395)], start=True)
    plm_small(b, 568, 378, w=148, h=64)
    notif_col(b, 206, 322, 111, 169, 417)
    b.arrow([(416, 423), (323, 423)], "NotifyRequested", dotted=True, size=s, lxy=(374, 410))
    b.arrow([(195, 438), (95, 438)], "POST /transfers", size=s, lxy=(149, 426))
    b.arrow([(325, 466), (420, 466)], "NotifyReport", dotted=True, size=s, lxy=(374, 453))
    b.note(434, 458, 94, 33, ["Compensating action?"], size=9)
    b.arrow([(546, 477), (818, 477)], "TransferPrepareCallbackReport", dotted=True, size=s)
    b.note(823, 432, 115, 103, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(98, 528), (416, 528)], "PUT /transfers/{ID}", size=s)
    b.rect(199, 537, 118, 22, fill=GREEN)
    b.text(258, 548, "transferState=reserved", size=9)
    b.note(434, 511, 94, 140, ["Validate request structure", ("Valid semantics of request", "xout"), CRYPTO],
           size=9)
    b.arrow([(546, 562), (818, 561)], "TransferFulfilReservedRequested", dotted=True, size=s)
    b.note(823, 549, 115, 85, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    b.arrow([(955, 591), (1133, 591)])
    b.text(968, 559, ["Debit: payer reserved", "Credit: payee liquidity"], size=s, anchor="start", lh=20)
    b.arrow([(1132, 615), (961, 615)], "Success", size=s, lpos="below")
    b.note(1150, 570, 114, 76, ["Validate accounts for each participant", "Commit funds for Payee"], size=9)
    b.arrow([(818, 663), (537, 663)], "TransferReservedFulfiled", dotted=True, size=s)
    b.note(823, 643, 115, 48, ["Validate Transfer", "Update Transfer state"], size=9)
    b.note(434, 664, 94, 61, ["Construct and send notify/callback request"], size=9)
    b.arrow([(537, 692), (568, 692)], start=True)
    plm_small(b, 571, 676, w=148, h=62)
    notif_col(b, 206, 575, 111, 198, 700)
    b.arrow([(427, 699), (322, 699)], "NotifyRequested", dotted=True, size=s, lxy=(373, 687))
    b.arrow([(195, 728), (94, 728)], ["PUT /transfers/", "{id} Callback"], size=s, lxy=(139, 706))
    b.arrow([(323, 749), (424, 749)], "NotifyReport", dotted=True, size=s, lxy=(372, 737))
    b.note(434, 739, 94, 33, ["Compensating action?"], size=9)
    b.arrow([(546, 780), (818, 780)], "TransferFulfilReservedCommittedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(682, 767))
    b.note(823, 733, 115, 61, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.arrow([(537, 808), (568, 808)], start=True)
    plm_small(b, 571, 795, w=148, h=62)
    notif_col(b, 206, 784, 111, 199, 838)
    b.arrow([(428, 836), (321, 836)], "NotifyRequested", dotted=True, size=s, lxy=(373, 824))
    b.arrow([(197, 850), (94, 850)], ["PATCH /transfers/", "{id} Callback"], size=s, lxy=(146, 828))
    b.arrow([(321, 884), (428, 884)], "NotifyReport", dotted=True, size=s, lxy=(373, 872))
    b.arrow([(535, 910), (818, 911)], "TransferFulfilReservedCommittedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(677, 897))
    b.note(823, 869, 115, 61, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P(n))


def settle_box(b, x, y, w=147, h=65):
    b.node(x, y, w, h, "Settlements BC", size=9, ty=8, r=12)
    b.note(x + 7, y + 17, w - 14, 40, "Inspect the prepare and return prepare with accounts", size=9, bullets=False)


def plm_top(b, x, y, w=147, h=48):
    b.node(x, y, w, h, ["Participant Lifecycle Management"], size=9, ty=8, r=10, weight="normal")


# ---------------------------------------------------------------- duplicate POST (resend)
n = "ML2RA_Trf_ucPerformTrfDuplicPostResend_Mar22a"
if want(n):
    b = Board(1837, 557, "Perform Transfer - Duplicate POST (Resend)")
    b.banner(208, 3, 536, 64, "Perform Transfer - Duplicate POST (Resend)", size=24)
    dfsp(b, 3, 232, 92, 79, "Payer", dark=True, size=9)
    dfsp(b, 3, 377, 92, 140, "Payer", dark=True, size=9)
    settle_box(b, 608, 88)
    plm_top(b, 1091, 105)
    b.node(430, 211, 106, 341, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(830, 193, 114, 359, "Transfers BC", size=9, ty=10, r=20)
    s = 13
    b.arrow([(102, 257), (419, 257)], "POST /transfers", size=s)
    b.arrow([(419, 296), (102, 296)], "202 resp", size=s)
    b.note(436, 253, 94, 88, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(537, 253), (608, 120)], dotted=True)
    b.text(583, 166, "TransferPrepareRequested", size=s)
    b.arrow([(756, 123), (830, 255)], dotted=True)
    b.text(786, 177, "TransferPrepareAccountsAllocated", size=s)
    b.note(834, 217, 108, 76, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(945, 258), (1089, 132)])
    b.text(1040, 182, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=18)
    b.arrow([(830, 311), (537, 311)], "TransferQueryResponse", dotted=True, size=s, lxy=(682, 298))
    b.note(834, 300, 108, 22, "Get Transfer", size=9, bullets=False)
    cnote(b, 686, 313, 143, 90, ["Transfer Duplicate exists, and", "Duplicate Hashes match.", "",
                                 "Transfer State is final, i.e.", "committed, aborted,", "timedout, etc."], size=9)
    b.note(436, 396, 94, 49, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(537, 424), (571, 424)], start=True)
    plm_small(b, 573, 410, w=153, h=57)
    notif_col(b, 205, 377, 102, 140, 437)
    b.arrow([(418, 434), (313, 434)], "NotifyRequested", dotted=True, size=s, lxy=(370, 421))
    b.arrow([(200, 464), (98, 464)], ["PUT /transfers/", "{id}"], size=s, lxy=(150, 442))
    b.arrow([(322, 485), (418, 485)], "NotifyReport", dotted=True, size=s, lxy=(362, 473))
    b.note(436, 468, 94, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(537, 500), (830, 501)], "TransferQueryResponseCallbackReport", dotted=True, size=s)
    b.note(834, 471, 108, 22, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))

# ---------------------------------------------------------------- duplicate POST (ignore)
n = "ML2RA_Trf_ucPerformTrfDuplicPostIgnor_Mar22a"
if want(n):
    b = Board(1837, 445, "Perform Transfer - Duplicate POST (Ignore)")
    b.banner(205, 5, 524, 64, "Perform Transfer - Duplicate POST (Ignore)", size=24)
    dfsp(b, 3, 248, 92, 79, "Payer", dark=True, size=9)
    settle_box(b, 467, 87, w=162, h=79)
    b.node(204, 231, 104, 176, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(834, 220, 110, 220, "Transfers BC", size=9, ty=10, r=20)
    s = 13
    b.arrow([(98, 266), (201, 266)], "POST /transfers", size=s)
    b.arrow([(198, 309), (98, 310)], "202 resp", size=s)
    b.note(208, 277, 96, 88, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(310, 268), (467, 126)], dotted=True)
    b.text(385, 198, "TransferPrepareRequested", size=s)
    b.arrow([(630, 128), (834, 285)], dotted=True)
    b.text(726, 201, "TransferPrepareAccountsAllocated", size=s)
    b.note(840, 262, 100, 104, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.note(840, 375, 100, 22, "Get Transfer", size=9, bullets=False)
    cnote(b, 718, 294, 113, 104, ["Transfer Duplicate", "exists, and Duplicate", "Hashes match.", "",
                                  "Transfer State is", "intermediate, i.e.", "received, prepared."], size=9)
    b.save(P(n))

# ---------------------------------------------------------------- payee FSP rejects transfer
n = "ML2RA_Trf_ucPerformTrfPayeeFspReject_Mar22a"
if want(n):
    b = Board(1837, 825, "Perform Transfer - PayeeFSP Rejects Transfer")
    b.banner(232, 3, 560, 64, "Perform Transfer - PayeeFSP Rejects Transfer", size=24)
    dfsp(b, 5, 234, 92, 79, "Payer", dark=True, size=9)
    dfsp(b, 5, 419, 92, 149, "Payee", size=9)
    dfsp(b, 5, 705, 92, 79, "Payer", dark=True, size=9)
    settle_box(b, 679, 85)
    plm_top(b, 1219, 103)
    b.node(448, 221, 106, 591, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(915, 214, 120, 606, "Transfers BC", size=9, ty=10, r=20)
    b.node(1245, 288, 125, 532, ["Accounts and Balances", "BC"], size=9, ty=10, r=20)
    s = 14
    b.arrow([(115, 248), (436, 248)], "POST /transfers", size=s)
    b.arrow([(436, 298), (113, 300)], "202 resp", size=s)
    b.note(453, 262, 96, 90, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(557, 276), (683, 158)], dotted=True)
    b.text(626, 209, "TransferPrepareRequested", size=s)
    b.arrow([(813, 162), (915, 300)], dotted=True)
    b.text(838, 199, "TransferPrepareAccountsAllocated", size=s)
    b.note(919, 267, 110, 74, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1037, 304), (1219, 129)])
    b.text(1152, 200, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=19)
    b.arrow([(1046, 335), (1236, 335)])
    b.text(1062, 302, ["Debit: payer liquidity", "Credit: payer reserved"], size=s, anchor="start", lh=20)
    b.arrow([(1236, 366), (1046, 366)], "Success", size=s, lpos="below")
    b.note(1250, 328, 116, 115, ["Validate accounts and currency", "Ensure journal doesn't alter account balance "
                                 "beyond limits", "Record new journal entries"], size=9)
    b.arrow([(915, 403), (558, 403)], "TransferPrepared", dotted=True, size=s, lxy=(733, 390))
    b.note(919, 368, 110, 47, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(453, 405, 96, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(558, 426), (591, 426)], start=True)
    plm_small(b, 593, 414, w=147, h=53)
    notif_col(b, 232, 337, 105, 162, 421)
    b.arrow([(446, 447), (343, 447)], "NotifyRequested", dotted=True, size=s, lxy=(392, 434))
    b.arrow([(223, 459), (111, 459)], "POST /transfers", size=s, lxy=(167, 447))
    b.note(453, 468, 96, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(557, 502), (915, 500)], "TransferPrepareCallbackReport", dotted=True, size=s)
    b.note(919, 465, 110, 100, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(111, 551), (453, 551)], "PUT /transfers/{id}/error", size=s)
    b.rect(228, 557, 114, 20, fill=GREEN)
    b.text(285, 567, "Payee Rejects Transfer", size=8)
    b.note(453, 530, 96, 140, ["Validate request structure", ("Valid semantics of request", "xout"), CRYPTO],
           size=9)
    b.arrow([(561, 585), (915, 582)], "TransferRejectRequested", dotted=True, size=s)
    b.note(919, 573, 110, 49, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(1042, 630), (1239, 630)])
    b.text(1065, 598, ["Debit: payer reserved", "Credit: payer liquidity"], size=s, anchor="start", lh=20)
    b.arrow([(1239, 660), (1040, 662)], "Success", size=s, lpos="below")
    b.note(1250, 608, 116, 76, ["Validate accounts for each participant", "Release Payer FSP funds"], size=9)
    b.arrow([(915, 683), (558, 685)], "TransferRejectRequestProcessed", dotted=True, size=s)
    b.note(919, 659, 110, 48, ["Validate Transfer", "Update Transfer state"], size=9)
    b.note(453, 686, 96, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(558, 709), (591, 709)], start=True)
    plm_small(b, 593, 698, w=147, h=53)
    notif_col(b, 232, 597, 105, 214, 716)
    b.arrow([(446, 722), (343, 722)], "NotifyRequested", dotted=True, size=s, lxy=(392, 710))
    b.arrow([(223, 752), (111, 752)], ["PUT /transfers/{ID}/", "error Callback"], size=s, lxy=(165, 730))
    b.arrow([(345, 788), (441, 788)], "NotifyReport", dotted=True, size=s, lxy=(392, 775))
    b.note(453, 767, 96, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(557, 806), (915, 806)], "TransferRejectRequestProcessedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(735, 793))
    b.note(919, 750, 110, 61, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P(n))


def sched_col(b, x, y, w, h):
    b.node(x, y, w, h, "Scheduling BC", size=9, ty=10, r=24)


def ab_col(b, x, y, w, h):
    b.node(x, y, w, h, ["Accounts and Balances", "BC"], size=9, ty=8, r=24)


def ab_exchange(b, x1, x2, y, lines, labx):
    b.arrow([(x1, y), (x2, y - 1)])
    b.text(labx, y - 33, lines, size=14, anchor="start", lh=20)


# ---------------------------------------------------------------- timeout (prepare)
n = "ML2RA_Trf_ucPerformTrfTimeoutPrepare_Mar22a"
if want(n):
    b = Board(1837, 834, "Perform Transfer - Timeout (Prepare)")
    b.banner(233, 4, 465, 64, "Perform Transfer - Timeout (Prepare)", size=24)
    dfsp(b, 4, 227, 92, 600, "Payer", dark=True, size=9)
    settle_box(b, 682, 92)
    plm_top(b, 1316, 114)
    b.node(449, 228, 106, 590, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(916, 218, 120, 610, "Transfers BC", size=9, ty=10, r=20)
    ab_col(b, 1241, 291, 126, 537)
    sched_col(b, 1501, 217, 126, 613)
    s = 14
    b.arrow([(118, 254), (437, 253)], "POST /transfers", size=s)
    b.arrow([(437, 307), (118, 308)], "202 resp", size=s)
    b.note(454, 269, 96, 90, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(561, 284), (686, 154)], dotted=True)
    b.text(631, 209, "TransferPrepareRequested", size=s)
    b.arrow([(818, 158), (910, 290)], dotted=True)
    b.text(855, 204, "TransferPrepareAccountsAllocated", size=s)
    b.note(920, 276, 110, 74, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1038, 235), (1314, 139)])
    b.text(1176, 192, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=15)
    b.arrow([(1038, 258), (1501, 262)], "CreateScheduleReminder", size=s, lxy=(1264, 247))
    b.note(1507, 260, 115, 49, "Starts a process to schedule a Timeout event", size=9, bullets=False)
    ab_exchange(b, 1041, 1238, 331, ["Debit: payer liquidity", "Credit: payer reserved"], 1062)
    b.arrow([(1241, 359), (1038, 362)], "Success", size=s, lpos="below")
    b.note(1247, 319, 116, 98, ["Validate accounts for each participant", "Validate position for payer participant",
                                "Reserve funds for Payer"], size=9)
    b.note(920, 371, 112, 62, ["Validate Transfer", "Update transfer state to reflect Timeout"], size=9, fill=RED,
           color="#fff")
    b.note(1507, 413, 115, 34, "Fire-off a Transfer Timedout Event", size=9, bullets=False)
    b.arrow([(1501, 427), (1036, 428)], "TimeoutTransfer", size=s, lxy=(1161, 415))
    b.sticky(920, 438, 112, 32, "Ignored due to Transfer State being timedout", fill=RED, size=8)
    b.sticky(920, 478, 112, 50, "Event response created from TransferTimedout", fill=RED, size=9)
    ab_exchange(b, 1041, 1238, 506, ["Debit: payer reserved", "Credit: payer liquidity"], 1065)
    b.arrow([(1237, 527), (1040, 529)], "Success", size=s, lpos="below")
    b.note(1247, 486, 116, 63, ["Validate accounts for each participant", "Release Payer funds"], size=9)
    b.arrow([(916, 567), (558, 567)], "TransferPrepareRequestTimedout", dotted=True, size=s, lxy=(734, 554))
    b.note(920, 538, 112, 50, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(453, 583, 98, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(557, 602), (588, 602)], start=True)
    plm_small(b, 589, 587, w=147, h=58)
    notif_col(b, 241, 515, 99, 196, 617)
    b.arrow([(446, 622), (343, 622)], "NotifyRequested", dotted=True, size=s, lxy=(391, 608))
    b.arrow([(230, 638), (106, 638)], ["PUT /transfers/{id}", "/error"], size=s, lxy=(155, 615))
    b.arrow([(346, 664), (443, 664)], "NotifyReport", dotted=True, size=s, lxy=(398, 651))
    b.note(453, 647, 98, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(557, 689), (916, 689)], "TransferPrepareRequestTimedoutCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(735, 676))
    b.note(920, 656, 112, 105, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.save(P(n))

# ---------------------------------------------------------------- timeout (pre-committed)
n = "ML2RA_Trf_ucPerformTrfTimeoutPreCommit_Mar22b-P1-2"
if want(n):
    b = Board(1837, 1045, "Perform Transfer - Timeout (Pre-Committed)")
    b.banner(241, 5, 550, 64, "Perform Transfer - Timeout (Pre-Committed)", size=24)
    dfsp(b, 3, 189, 92, 80, "Payer", dark=True, size=9)
    dfsp(b, 3, 410, 92, 149, "Payee", size=9)
    dfsp(b, 1, 697, 92, 81, "Payer", dark=True, size=9)
    dfsp(b, 1, 912, 92, 80, "Payee", size=9)
    settle_box(b, 680, 89)
    plm_top(b, 1308, 110)
    b.node(443, 217, 106, 823, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(909, 208, 120, 832, "Transfers BC", size=9, ty=10, r=20)
    ab_col(b, 1236, 283, 126, 534)
    sched_col(b, 1451, 217, 126, 611)
    s = 14
    b.arrow([(113, 244), (432, 242)], "POST /transfers", size=s)
    b.note(448, 260, 96, 76, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(558, 280), (685, 150)], dotted=True)
    b.text(630, 204, "TransferPrepareRequested", size=s)
    b.arrow([(816, 152), (909, 286)], dotted=True)
    b.text(837, 182, "TransferPrepareAccountsAllocated", size=s)
    b.note(913, 262, 110, 74, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1030, 230), (1306, 134)])
    b.text(1168, 187, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=15)
    b.arrow([(1030, 255), (1449, 255)], "CreateScheduleReminder", size=s, lxy=(1231, 243))
    b.note(1457, 260, 115, 50, "Starts a process to schedule a Timeout event", size=9, bullets=False)
    ab_exchange(b, 1030, 1227, 323, ["Debit: payer liquidity", "Credit: payer reserved"], 1055)
    b.arrow([(1235, 353), (1030, 355)], "Success", size=s, lpos="below")
    b.note(1242, 313, 116, 114, ["Validate accounts for each participant", "Validate position for payer participant",
                                 "Reserve funds for Payer"], size=9)
    b.arrow([(909, 393), (549, 393)], "TransferPrepared", dotted=True, size=s, lxy=(719, 380))
    b.note(913, 361, 112, 48, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(448, 401, 98, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(552, 419), (584, 419)], start=True)
    plm_small(b, 585, 405, w=147, h=56)
    notif_col(b, 238, 332, 97, 160, 418, size=8)
    b.arrow([(441, 440), (339, 440)], "NotifyRequested", dotted=True, size=s, lxy=(390, 427))
    b.arrow([(217, 455), (111, 455)], "POST /transfers", size=s, lxy=(167, 442))
    b.arrow([(345, 484), (433, 484)], "NotifyReport", dotted=True, size=s, lxy=(391, 471))
    b.note(448, 466, 98, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(549, 500), (909, 499)], "TransferPrepareCallbackReport", dotted=True, size=s)
    b.note(913, 418, 112, 96, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.note(1457, 412, 115, 34, "Fire-off a Transfer Timedout Event", size=9, bullets=False)
    b.sticky(1041, 487, 125, 34, "Transfer state is changed to reflect \"timeout\"", fill=GREEN, size=9)
    b.arrow([(1451, 524), (1030, 525)], "TimeoutTransfer", size=s, lxy=(1246, 512))
    b.note(913, 525, 112, 50, ["Validate Transfer", "Update transfer state"], size=9, fill=RED, color="#fff")
    b.rect(216, 550, 127, 22, fill=GREEN)
    b.text(279, 561, "transferState=committed", size=9)
    ab_exchange(b, 1030, 1227, 578, ["Debit: payer reserved", "Credit: payer liquidity"], 1057)
    b.arrow([(1235, 595), (1030, 597)], "Success", size=s, lpos="below")
    b.note(1242, 603, 116, 75, ["Validate accounts for each participant", "Release Payer funds"], size=9)
    b.note(448, 521, 98, 141, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(549, 587), (909, 585)], "TransferFulfilCommittedRequested", dotted=True, size=s)
    b.sticky(788, 600, 125, 34, "Validation fails due to \"timeout\" state", fill=GREEN, size=9)
    b.note(913, 591, 112, 84, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    b.arrow([(900, 671), (561, 671)], "TransferFulfilCommitRequestTimedout", dotted=True, size=s, lxy=(720, 659))
    b.note(913, 692, 112, 48, ["Validate Transfer", "Update Transfer state"], size=9)
    rows = [(689, 702, 593, 714, 742, 777, 761),
            (905, 918, 808, 929, 961, 993, 975)]
    for i, (cy, py, nby, nr, put, rep, comp) in enumerate(rows):
        b.note(448, cy, 98, 48, "Construct and send notify/callback request", size=9, bullets=False)
        b.arrow([(552, 702 if i == 0 else 876), (584, 702 if i == 0 else 876)], start=True)
        plm_small(b, 585, 689 if i == 0 else 864, w=147, h=56)
        notif_col(b, 233, nby, 98, 198, nby + 120, size=8)
        b.arrow([(441, nr), (335, nr)], "NotifyRequested", dotted=True, size=s, lxy=(388, nr - 13))
        b.arrow([(215, put), (106, put)], ["PUT /transfers/{id}", "Callback"], size=s, lxy=(168, put - 23))
        b.arrow([(335, rep), (433, rep)], "NotifyReport", dotted=True, size=s, lxy=(384, rep - 13))
        b.note(448, comp, 98, 36, "Compensating action?", size=9, bullets=False)
    b.rect(91, 812, 127, 22, fill=GREEN)
    b.text(155, 823, "Notify all Participants", size=9)
    b.arrow([(549, 838), (909, 834)], "TransferFulfilCommitRequestTimedoutCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(729, 822))
    b.note(913, 825, 112, 22, "Persist Delivery Report", size=9, bullets=False)
    b.arrow([(549, 1013), (909, 1009)], "TransferFulfilCommitRequestTimedoutCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(729, 997))
    b.note(913, 999, 112, 22, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))


def prepare_part(b, fx, tx, y_post, s=14, title_dy=0):
    """POST/202 + validation note + settlements round trip, for the shorter transfer boards."""
    b.arrow([(112, y_post), (432, y_post - 1)], "POST /transfers", size=s)
    b.arrow([(432, y_post + 55), (112, y_post + 57)], "202 resp", size=s)


# ---------------------------------------------------------------- timeout (post-committed)
n = "ML2RA_Trf_ucPerformTrfTimeoutPostCommit_Mar22a"
if want(n):
    b = Board(1837, 832, "Perform Transfer - Timeout (Post-Committed)")
    b.banner(226, 3, 562, 64, "Perform Transfer - Timeout (Post-Committed)", size=24)
    dfsp(b, 3, 215, 92, 80, "Payer", dark=True, size=9)
    dfsp(b, 3, 409, 92, 149, "Payee", size=9)
    settle_box(b, 677, 88)
    b.node(1310, 112, 149, 45, ["Participant Lifecycle", "Management"], size=9, ty=6, r=10, weight="normal")
    b.node(443, 215, 108, 612, "FSP Interop APIs BC", size=9, ty=10, r=20)
    b.node(911, 206, 120, 621, "Transfers BC", size=9, ty=10, r=20)
    ab_col(b, 1236, 279, 126, 548)
    sched_col(b, 1453, 215, 126, 612)
    s = 14
    prepare_part(b, 443, 911, 241)
    b.note(448, 248, 99, 76, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(555, 280), (680, 150)], dotted=True)
    b.text(705, 229, "TransferPrepareRequested", size=s)
    b.arrow([(816, 152), (905, 287)], dotted=True)
    b.text(841, 187, "TransferPrepareAccountsAllocated", size=s)
    b.note(916, 261, 110, 76, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1032, 230), (1308, 135)])
    b.text(1170, 189, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=15)
    b.arrow([(1032, 253), (1449, 253)], "CreateScheduleReminder", size=s, lxy=(1234, 241))
    b.note(1459, 260, 115, 50, "Starts a process to schedule a Timeout event", size=9, bullets=False)
    ab_exchange(b, 1033, 1233, 326, ["Debit: payer liquidity", "Credit: payer reserved"], 1058)
    b.arrow([(1237, 355), (1035, 357)], "Success", size=s, lpos="below")
    b.note(1242, 313, 116, 116, ["Validate accounts for each participant", "Validate position for payer participant",
                                 "Reserve funds for Payer"], size=9)
    b.arrow([(905, 389), (553, 389)], "TransferPrepareAccepted", dotted=True, size=s, lxy=(728, 377))
    b.note(916, 358, 110, 50, ["Validate Transfer", "Update transfer state"], size=9)
    b.note(448, 399, 99, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(552, 417), (584, 417)], start=True)
    plm_small(b, 585, 403, w=149, h=60)
    notif_col(b, 231, 337, 99, 160, 419, size=8)
    b.arrow([(441, 438), (339, 438)], "NotifyRequested", dotted=True, size=s, lxy=(389, 425))
    b.arrow([(216, 455), (111, 455)], "POST /transfers", size=s, lxy=(163, 443))
    b.arrow([(337, 482), (436, 482)], "NotifyReport", dotted=True, size=s, lxy=(388, 469))
    b.note(448, 462, 99, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(555, 497), (905, 497)], "TransferPrepareCallbackReport", dotted=True, size=s)
    b.note(916, 428, 110, 102, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(111, 545), (432, 545)], "PUT /transfers/{ID}", size=s)
    b.rect(217, 554, 127, 22, fill=GREEN)
    b.text(280, 565, "transferState=committed", size=9)
    b.note(448, 525, 99, 130, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(555, 571), (905, 569)], "TransferFulfilCommittedRequested", dotted=True, size=s)
    b.note(916, 568, 110, 90, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    ab_exchange(b, 1033, 1233, 590, ["Debit: payer reserved", "Credit: payer liquidity"], 1057)
    b.arrow([(1233, 600), (1035, 601)], "Success", size=s, lpos="below")
    b.note(1242, 568, 116, 74, ["Validate accounts for each participant", "Release Payer funds"], size=9)
    b.arrow([(1453, 650), (1033, 650)], "TimeoutTransfer", dotted=True, size=s, lxy=(1240, 637))
    b.note(1459, 410, 115, 36, "Fire-off a Transfer Timedout Event", size=9, bullets=False)
    b.arrow([(907, 679), (553, 681)], "?", dotted=True, size=s, lxy=(728, 667))
    b.note(916, 667, 110, 49, ["Validate Transfer", "Update Transfer state"], size=9)
    b.sticky(1041, 666, 126, 143, "Do we validate the incoming Fulfil Request against the Transfers BC clock, or we "
             "rely soley on the Transfer BC state <-- which may be modified by a \"TransferTimedout\" event sent by "
             "the Scheduling BC (see previous use-case)?", fill=RED, size=9)
    cnote(b, 1338, 666, 127, 50, ["IGNORED because", "Transfer state IS NOT", "TIMEDOUT?"], size=9, fill=RED)
    b.save(P(n))

# ---------------------------------------------------------------- duplicate POST (none matching)
n = "ML2RA_Trf_ucPerformTrfTimeoutDuplicPostNoMatch_Mar22a"
if want(n):
    b = Board(1847, 709, "Perform Transfer - Duplicate POST (None Matching)")
    b.banner(235, 4, 634, 64, "Perform Transfer - Duplicate POST (None Matching)", size=24)
    dfsp(b, 3, 242, 92, 80, "Payer", dark=True, size=9)
    dfsp(b, 3, 474, 92, 149, "Payee", size=9)
    settle_box(b, 660, 99)
    b.node(443, 243, 107, 460, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(910, 233, 120, 470, "Transfers BC", size=9, ty=10, r=20)
    s = 14
    b.arrow([(112, 264), (432, 263)], "POST /transfers", size=s)
    b.arrow([(432, 313), (112, 315)], "202 resp", size=s)
    b.note(447, 290, 99, 76, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(551, 272), (665, 160)], dotted=True)
    b.text(605, 218, "TransferPrepareRequested", size=s)
    b.arrow([(800, 165), (910, 283)], dotted=True)
    b.text(841, 206, "TransferPrepareAccountsAllocated", size=s)
    b.note(915, 290, 110, 76, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    b.rect(1033, 287, 127, 52, fill=GREEN)
    b.text(1097, 301, "Transfer Duplicate exists,", size=9)
    b.text(1097, 314, "and Duplicate Hashes", size=9)
    b.add('<text font-size="9" text-anchor="middle" dominant-baseline="central" x="1097" y="328">'
          '<tspan font-weight="bold">DONT</tspan> match.</text>')
    b.arrow([(910, 407), (550, 409)], "TransferPrepareDuplicateCheckFailed", dotted=True, size=s, lxy=(737, 396))
    b.note(447, 490, 99, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(551, 488), (578, 488)], start=True)
    plm_small(b, 579, 474, w=148, h=58)
    notif_col(b, 234, 414, 99, 185, 521, size=8)
    b.arrow([(443, 523), (343, 523)], "NotifyRequested", dotted=True, size=s, lxy=(388, 510))
    b.arrow([(208, 523), (106, 523)], ["PUT /transfers/", "{id}/error"], size=s, lxy=(155, 501))
    b.arrow([(343, 567), (441, 567)], "NotifyReport", dotted=True, size=s, lxy=(384, 555))
    b.note(447, 555, 99, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(551, 583), (910, 583)], "TransferPrepareDuplicateCheckFailedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(731, 570))
    b.note(915, 571, 110, 22, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))


def plm_lifecycle(b, x, y, w=147, h=58, text="Query Participant Notification Callbacks URIs"):
    b.node(x, y, w, h, ["Participant Lifecycle"], size=9, ty=8, r=10, weight="normal")
    b.note(x + 6, y + 17, w - 12, h - 24, text, size=9, bullets=False)


def plm_top2(b, x, y, w=147, h=46):
    b.node(x, y, w, h, ["Participant Lifecycle", "Management"], size=9, ty=6, r=10, weight="normal")


def dont_match(b, x, y, w, h, who):
    cnote(b, x, y, w, h, [f"{who} Participant is either", "unable to Transact or", "does not exist"], size=9)


# ---------------------------------------------------------------- payer FSP insufficient liquidity
n = "ML2RA_Trf_ucPayerFspInsufficientLiquid_Mar22a"
if want(n):
    b = Board(1837, 550, "Perform Transfer - Payer FSP Insufficient Liquidity")
    b.banner(222, 4, 610, 64, "Perform Transfer - Payer FSP Insufficient Liquidity", size=24)
    dfsp(b, 3, 210, 92, 318, "Payer", dark=True, size=9)
    settle_box(b, 655, 104)
    plm_top2(b, 1314, 107)
    b.node(448, 211, 107, 317, "FSP Interop APIs BC", size=9, ty=10, r=20)
    b.node(916, 201, 119, 327, "Transfers BC", size=9, ty=10, r=20)
    b.node(1240, 273, 126, 255, ["Accounts and Balances", "BC"], size=9, ty=8, r=24)
    sched_col(b, 1458, 210, 126, 318)
    s = 14
    b.arrow([(117, 237), (437, 236)], "POST /transfers", size=s)
    b.arrow([(437, 290), (117, 292)], "202 resp", size=s)
    b.note(453, 244, 99, 78, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(555, 272), (660, 165)], dotted=True)
    b.text(624, 200, "TransferPrepareRequested", size=s)
    b.arrow([(800, 168), (916, 280)], dotted=True)
    b.text(814, 184, "TransferPrepareAccountsAllocated", size=s)
    b.note(920, 250, 110, 74, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1036, 221), (1312, 129)])
    b.text(1178, 129, "GetParticipantsTransfersData", size=s)
    b.text(1218, 188, "(If not cached)", size=s)
    b.arrow([(1036, 248), (1455, 248)], "CreateScheduleReminder", size=s, lxy=(1238, 236))
    b.note(1464, 254, 115, 50, "Starts a process to schedule a Timeout event", size=9, bullets=False)
    ab_exchange(b, 1043, 1238, 321, ["Debit: payer liquidity", "Credit: payer reserved"], 1062)
    b.arrow([(1238, 351), (1040, 353)], "Fail: Exceeds limits", size=s, lpos="below")
    b.note(1246, 301, 116, 115, ["Validate accounts for each participant", "Validate position for payer participant",
                                 "Reserve funds for Payer"], size=9, fill=RED, color="#fff")
    b.sticky(670, 305, 120, 50, "Error 4001\nPayer FSP insufficient liquidity", fill=RED, size=9)
    b.arrow([(916, 382), (557, 384)], "TransferPrepareLiquidityCheckFailed", dotted=True, size=s, lxy=(733, 371))
    b.note(920, 343, 110, 65, ["Validate Transfer", "Update transfer state to \"ABORTED\""], size=9)
    b.note(1464, 401, 115, 36, "Fire-off a Transfer Timedout Event", size=9, bullets=False)
    b.note(452, 393, 99, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(557, 412), (590, 412)], start=True)
    plm_lifecycle(b, 590, 401)
    notif_col(b, 222, 332, 99, 160, 418, size=8)
    b.arrow([(437, 414), (330, 414)], "NotifyRequested", dotted=True, size=s, lxy=(382, 402))
    b.arrow([(212, 450), (106, 450)], ["PUT /transfers", "/{id}/error"], size=s, lxy=(160, 427))
    b.arrow([(337, 470), (432, 470)], "NotifyReport", dotted=True, size=s, lxy=(382, 458))
    b.note(452, 452, 99, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(555, 518), (914, 490)], "TransferPrepareLiquidityCheckFailedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(720, 510))
    b.note(920, 418, 110, 100, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.sticky(213, 497, 127, 50, "Should we send an Error to the Payer if they are unable to Transact?", fill=ORANGE,
             size=9)
    b.save(P(n))

# ---------------------------------------------------------------- invalid payer participant
n = "ML2RA_Trf_ucTransferPrepValidationFail-InvalidPayer_Mar22a"
if want(n):
    b = Board(1843, 691, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)")
    b.banner(244, 6, 967, 64, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)",
             size=24)
    dfsp(b, 7, 226, 92, 80, "Payer", dark=True, size=9)
    b.rect(5, 346, 445, 306, fill="none", stroke=RED, dash="6,4", sw=1.5)
    b.sticky(30, 355, 127, 49, "Should we send an Error to the Payer if they are unable to Transact?", fill=ORANGE,
             size=9)
    dfsp(b, 5, 475, 92, 149, "Payer", dark=True, size=9)
    settle_box(b, 697, 86, w=143, h=72)
    plm_top2(b, 1278, 100, w=127)
    b.node(486, 227, 107, 460, "FSP Interop APIs BC", size=9, ty=10, r=20)
    b.node(953, 217, 120, 470, "Transfers BC", size=9, ty=10, r=20)
    s = 14
    b.arrow([(130, 254), (450, 253)], "POST /transfers", size=s)
    b.arrow([(447, 299), (127, 301)], "202 resp", size=s)
    b.note(490, 256, 99, 78, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(593, 258), (702, 155)], dotted=True)
    b.text(645, 207, "TransferPrepareRequested", size=s)
    b.arrow([(836, 157), (953, 270)], dotted=True)
    b.text(878, 196, "TransferPrepareAccountsAllocated", size=s)
    b.note(958, 271, 110, 76, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    dont_match(b, 1077, 278, 127, 50, "Payer")
    b.arrow([(1074, 259), (1276, 123)])
    b.text(1175, 197, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=15)
    b.arrow([(953, 392), (596, 394)], "TransferPrepareInvalidPayerCheckFailed", dotted=True, size=s, lxy=(781, 380))
    b.note(490, 450, 99, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(596, 469), (627, 469)], start=True)
    plm_lifecycle(b, 627, 455)
    notif_col(b, 244, 398, 99, 172, 490, size=8)
    b.arrow([(461, 484), (356, 484)], "NotifyRequested", dotted=True, size=s, lxy=(406, 471))
    b.arrow([(232, 518), (108, 518)], ["PUT /transfers/", "{id}/error"], size=s, lxy=(169, 496))
    b.arrow([(361, 542), (457, 542)], "NotifyReport", dotted=True, size=s, lxy=(404, 530))
    b.note(490, 524, 99, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(593, 568), (953, 568)], "TransferPrepareInvalidPayerCheckFailedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(773, 555))
    b.note(958, 554, 110, 22, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))

# ---------------------------------------------------------------- invalid payee participant
n = "ML2RA_Trf_ucTransferPrepValidationFail-InvalidPayee_Mar22a"
if want(n):
    b = Board(1837, 672, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payee Participant)")
    b.banner(244, 4, 683, 100, "", size=24)
    b.text(585, 36, "Perform Transfer - Transfer Prepare Validation Failure", size=24, fill="#222")
    b.text(585, 72, "(Invalid Payee Participant)", size=24, fill="#222")
    dfsp(b, 5, 206, 92, 80, "Payer", dark=True, size=9)
    dfsp(b, 5, 452, 92, 149, "Payer", dark=True, size=9)
    plm_top2(b, 1278, 104, w=127)
    b.node(486, 206, 107, 460, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=20)
    b.node(953, 197, 120, 470, "Transfers BC", size=9, ty=10, r=20)
    s = 14
    b.arrow([(118, 233), (438, 231)], "POST /transfers", size=s)
    b.arrow([(438, 286), (118, 288)], "202 resp", size=s)
    b.note(490, 255, 99, 76, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(593, 262), (953, 262)], "TransferPrepareRequested", dotted=True, size=s)
    b.note(958, 253, 110, 90, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    dont_match(b, 815, 267, 127, 50, "Payee")
    b.arrow([(1074, 219), (1276, 127)])
    b.text(1175, 180, ["GetParticipantsTransfersData", "(If not cached)"], size=s, lh=15)
    b.arrow([(953, 371), (596, 373)], "TransferPrepareInvalidPayeeCheckFailed", dotted=True, size=s, lxy=(781, 359))
    b.note(490, 439, 99, 48, "Construct and send notify/callback request", size=9, bullets=False)
    b.arrow([(596, 448), (627, 448)], start=True)
    plm_lifecycle(b, 627, 434)
    notif_col(b, 240, 371, 105, 160, 468, size=8)
    b.arrow([(461, 461), (356, 461)], "NotifyRequested", dotted=True, size=s, lxy=(410, 449))
    b.arrow([(216, 496), (112, 496)], ["PUT /transfers/", "{id}/error"], size=s, lxy=(167, 474))
    b.arrow([(361, 520), (457, 520)], "NotifyReport", dotted=True, size=s, lxy=(410, 508))
    b.note(490, 503, 99, 36, "Compensating action?", size=9, bullets=False)
    b.arrow([(593, 547), (953, 547)], "TransferPrepareInvalidPayeeCheckFailedCallbackReport", dotted=True, size=s,
            lsize=13, lxy=(773, 534))
    b.note(958, 533, 110, 36, "Persist Delivery Report", size=9, bullets=False)
    b.save(P(n))
