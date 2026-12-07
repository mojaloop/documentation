"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/settlements/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/settlements/assets")


def operator(b, x, y, w=91, h=92, size=10):
    b.node(x, y, w, h, ["Operator OR", "process"], fill=MID, ty="mid", size=size, weight="normal", r=16)


def pale(b, x, y, w, h, lines, size=10):
    b.rect(x + 3, y + 5, w, h, fill="#ddd")
    b.rect(x, y, w, h, fill=PALE)
    b.text(x + w / 2, y + h / 2, lines, size=size)


# ---------------------------------------------------------------- bootstrap
n = "ML2RA_SET-ucBootStrapSettleModViaConfig_Mar22-b"
if want(n):
    b = Board(1537, 473, "Bootstrap (Startup) Settlement Model via Configuration")
    b.banner(373, 6, 785, 74, "Bootstrap (Startup) Settlement Model via Configuration", size=28)
    b.node(550, 143, 141, 250, "Settlements BC", size=9, ty=12, r=24)
    b.note(561, 196, 120, 62, ["On Startup fetch Configuration from Platform Configuration"], size=9)
    b.note(561, 300, 120, 62, ["Create accounts based on SettlementModel for each Participant"], size=9)
    b.node(840, 119, 109, 87, "Platform Configuration BC", size=9, ty=10, r=18)
    b.rect(917, 154, 140, 52, fill=GREEN)
    b.text(922, 165, "SettlementModel", size=10, anchor="start")
    b.text(932, 180, "•  name", size=10, anchor="start")
    b.text(932, 195, "•  List of Account Types", size=10, anchor="start")
    b.node(856, 236, 109, 87, "Participant LifeCycle Management BC", size=9, ty=10, r=18)
    b.node(840, 362, 141, 105, "Accounts and Balances BC", size=9, ty=10, r=18)
    b.path("M682,195 C700,170 730,160 835,161", color="#555")
    b.text(676, 140, ["Fetch SettlementModel", "Config"], size=14, anchor="start", angle=-8, lh=20)
    b.path("M691,278 C760,277 800,278 853,279", color="#555")
    b.text(770, 266, "Fetch all Participants", size=14)
    b.path("M691,335 C730,370 760,400 836,406", color="#555")
    b.text(760, 388, ["Create", "Settlement", "Accounts for", "each", "Participant", "based on", "Account Type"],
           size=14, angle=35, lh=19)
    b.save(P(n))

# ---------------------------------------------------------------- deferred net settlement
n = "ML2RA_SET-ucDeferNetSettle_Mar22-a-P1-2"
if want(n):
    b = Board(1523, 1195, "Deferred Net Settlement - batches - 19 Oct 2021")
    b.banner(453, 6, 591, 63, "Deferred Net Settlement - batches - 19 Oct 2021", size=24)
    b.note(355, 97, 118, 63, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=9, fill=GREEN, bullets=False)
    b.rect(533, 113, 403, 20, fill="#eee")
    b.text(735, 123, "TODO: Add the sync of participant info change to update settlements cache??", size=11)
    b.node(483, 152, 119, 1026, "Settlements BC", size=9, ty=10, r=22)
    b.node(960, 152, 119, 1026, ["Accounts and Balances", "BC"], size=9, ty=10, r=22)
    b.node(1173, 152, 119, 280, "Transfers BC", size=9, ty=10, r=22)
    b.node(1395, 160, 119, 1026, ["Liquidity Cover", "Monitoring &", "Settlement Risk", "Management BC"], size=9,
           ty=10, r=22)
    s = 11
    b.arrow([(1173, 220), (606, 220)], "TransferCommittedFulfiled", dotted=True, size=15, lxy=(890, 207))
    b.note(491, 217, 102, 101, "Try to find an existing batch for the criteria matching the transfer, if not found "
           "create one before sending the journal entry", size=9, bullets=False)
    b.rect(93, 260, 364, 19, fill="#eee")
    b.text(275, 269, "A default rule must exist to catch all other conditions", size=14)
    b.arrow([(457, 269), (489, 269)])
    b.arrow([(606, 246), (945, 246)], "Create account  X,Y,Z for batch (if not existing)", size=s, lpos="on")
    b.arrow([(606, 304), (945, 304)], "Create settlement journal entry in account X", size=s)
    b.arrow([(945, 330), (606, 330)], "Resp", size=s)
    b.note(969, 304, 101, 23, "Create entries", size=9, bullets=False)
    operator(b, 6, 427, 91, 92)
    b.arrow([(113, 449), (453, 449)], "Get settlement batches & detail, with filters", size=s)
    b.arrow([(454, 485), (116, 485)], "resp", size=s)
    b.note(496, 448, 98, 36, "Get local batches entries (filters)", size=9, bullets=False)
    b.arrow([(610, 456), (949, 456)], "Get list of settlement batch account's balance", size=s)
    b.arrow([(946, 478), (610, 478)], "Resp", size=s, lpos="below")
    b.note(969, 458, 101, 23, "Filter and return", size=9, bullets=False)
    pale(b, 224, 520, 113, 59, ["emergency, not the", "usual closing for", "settlement"])
    operator(b, 6, 579, 91, 92)
    b.arrow([(115, 623), (456, 623)], "Trigger Closing of batch(s)", size=s)
    b.text(276, 631, "(this is the emergency procedure)", size=s)
    b.note(496, 611, 98, 36, "Mark batches as disabled / closed", size=9, bullets=False)
    operator(b, 6, 732, 91, 92)
    b.arrow([(110, 737), (449, 737)], "Trigger Settlement of a batch", size=s)
    b.arrow([(110, 766), (449, 766)], "Trigger Settlement of a batch list", size=s, lpos="on")
    b.arrow([(444, 829), (105, 829)], "Response with settlement matrix", size=s)
    b.note(490, 688, 106, 273, ["Mark batches as disabled / closed", "Update settlement batch' state to \"waiting "
                                "for settlement\"/pending", "Get settlement account's positions",
                                "Create settlement matrix", "If settlement model is settled automatically, move "
                                "funds from unsettled to settled accounts"], size=9)
    b.arrow([(604, 744), (943, 744)], ["Close accounts related to the batches being", "closed"], size=s,
            lxy=(762, 726))
    b.arrow([(945, 761), (606, 761)], "Resp", size=s, lpos="below")
    b.arrow([(608, 815), (947, 815)], "Get account position x", size=s)
    b.arrow([(947, 831), (608, 831)], "Resp", size=s, lpos="below")
    b.actor(43, 976, None, w=86, h=92)
    b.text(39, 1030, "Operator", size=10)
    b.arrow([(108, 972), (464, 972)], "Signal that settlement is complete", size=s)
    b.note(493, 971, 98, 193, ["Create account entries", "Update settlement state for all participants",
                               "Reflect the settlement closing in participant's accounts",
                               "Update settlement to closed"], size=9)
    b.arrow([(603, 1045), (941, 1045)], ["Update each participant's settlement and", "position accounts"], size=s,
            lxy=(763, 1026))
    b.arrow([(941, 1069), (603, 1069)], "Resp", size=s, lpos="below")
    b.note(969, 1036, 101, 49, "Create the correct entries on the 2 accounts", size=9, bullets=False)
    b.save(P(n))


def lcm(b, x, y, w, h, size=9, lines=("Liquidity Cover", "Monitoring &", "Settlement Risk", "Management BC")):
    b.node(x, y, w, h, list(lines), size=size, ty=10, r=24)


def green_model(b, x, y, w=134, h=52):
    b.rect(x, y, w, h, fill=GREEN)
    b.text(x + 6, y + 11, "SettlementModel", size=10, anchor="start")
    b.text(x + 14, y + 26, "•  name", size=10, anchor="start")
    b.text(x + 14, y + 40, "•  List of Account Types", size=10, anchor="start")


# ---------------------------------------------------------------- immediate gross settlement
n = "ML2RA_SET-ucInstantGrossSettle_Mar22-a"
if want(n):
    b = Board(1529, 339, "Immediate Gross Settlement")
    b.banner(553, 6, 393, 62, "Immediate Gross Settlement", size=26)
    operator(b, 4, 141, 91, 92)
    b.node(495, 114, 118, 213, "Settlements BC", size=9, ty=12, r=22)
    b.note(504, 160, 98, 63, ["Is this transfer settled gross?", "If so, generate journal entries"], size=9)
    b.note(832, 97, 118, 37, "This event needs to carry the necessary info", size=9, bullets=False)
    b.node(974, 121, 118, 211, ["Accounts and Balances", "BC"], size=9, ty=12, r=22)
    lcm(b, 1403, 116, 118, 213)
    b.arrow([(952, 172), (631, 172)], "PayeeFundsCommitted", dotted=True, size=15, lxy=(790, 158))
    b.arrow([(636, 221), (950, 221)])
    b.text(677, 239, ["Create entries to journal from position", "account to settlement account"], size=12,
           anchor="start", lh=17)
    b.save(P(n))

# ---------------------------------------------------------------- abort settlement
n = "settleAbortSettle_20210827"
if want(n):
    b = Board(1763, 402, "Abort Settlement")
    b.banner(657, 5, 447, 71, "Abort Settlement", size=28)
    b.node(3, 180, 103, 104, "Operator OR process", fill=MID, ty="mid", size=8, r=18)
    b.node(591, 150, 135, 241, "Settlements BC", size=8, ty=10, r=24)
    b.note(600, 203, 117, 125, ["Clear all reservations against participant settlement accounts..",
                                "Change status on settlement windows", "Update settlement state"], size=9)
    b.note(975, 130, 115, 49, ["This event needs to carry the necessary info"], size=9)
    b.node(1135, 157, 136, 242, "Accounts and Balances BC", size=8, ty=10, r=24)
    lcm(b, 1622, 153, 136, 241, size=8, lines=("Liquidity Cover Monitoring &", "Settlement Risk Management",
                                                "BC"))
    b.arrow([(139, 234), (543, 234)], "AbortThisSettlement", size=13)
    b.arrow([(747, 214), (1112, 214)])
    b.rect(788, 196, 276, 38, fill="#fff")
    b.text(791, 205, ["Reverse journal entries associated with", "payments"], size=13, anchor="start", lh=18)
    b.arrow([(1108, 271), (751, 271)], "Resp", size=13, dotted=True, lpos="below")
    b.save(P(n))

# ---------------------------------------------------------------- create/update settlement model
n = "settleCreateUpdateModel_20210827"
if want(n):
    b = Board(1172, 508, "Create/Update SettlementModel")
    b.banner(294, 3, 583, 71, "Create/Update SettlementModel", size=28)
    b.node(3, 232, 103, 105, "Operator", fill=MID, ty="mid", size=9, r=18)
    b.sticky(183, 200, 134, 79, "Should we even support this operation and rather enforce all settlementModel "
             "configurations via the Platform Config BC?", fill=RED, size=9, color="#000")
    b.node(776, 233, 135, 241, "Settlements BC", size=8, ty=10, r=24)
    b.note(786, 323, 117, 61, ["Create accounts based on SettlementModel for each Participant"], size=9)
    b.node(1022, 120, 106, 85, ["Participant LifeCycle", "Management BC"], size=8, ty=10, r=18)
    b.node(1032, 233, 137, 241, "Accounts and Balances BC", size=8, ty=10, r=24)
    b.note(1047, 308, 107, 34, "create accounts and limits", size=9, bullets=False)
    b.node(183, 395, 105, 82, ["Platform Configuration", "BC"], size=8, ty=8, r=16)
    green_model(b, 194, 440)
    green_model(b, 453, 328)
    b.arrow([(108, 284), (774, 288)], "Create/UpdateSettlementModel", size=13)
    b.path("M108,284 C140,284 140,330 140,380 C140,420 150,437 180,437", color="#555")
    b.text(155, 360, "Create/UpdateSettlementModel", size=13, angle=90)
    b.arrow([(290, 419), (774, 421)], "SettlementModelConfigCreated/Updated", dotted=True, size=13)
    b.path("M913,310 C960,310 960,250 975,200 C985,170 1000,160 1020,160", color="#555")
    b.text(955, 235, "Fetch all Participants", size=13, angle=-75)
    b.path("M913,427 C960,430 1000,420 1030,421", color="#555")
    b.text(928, 388, ["Create", "Settlement", "Accounts for", "each", "Participant", "based on", "Account Type"],
           size=13, anchor="start", valign="top", lh=18)
    b.save(P(n))

# ---------------------------------------------------------------- settlement accounts for new participants
n = "settleCreateSettleAccountsNewPart_20210827"
if want(n):
    b = Board(894, 366, "Create Settlement related accounts for newly created Particpants")
    b.banner(3, 6, 888, 70, "Create Settlement related accounts for newly created Particpants", size=26)
    b.node(371, 116, 136, 241, "Settlements BC", size=8, ty=10, r=24)
    b.note(381, 213, 117, 75, ["Create accounts for each SettlementModel for newly created Participant"], size=9)
    b.node(674, 262, 135, 100, "Accounts and Balances BC", size=8, ty=10, r=18)
    b.arrow([(85, 189), (368, 189)], "ParticipantCreated", size=16, dotted=True)
    b.arrow([(509, 301), (670, 301)], dotted=True)
    b.rect(548, 248, 106, 110, fill="#fff")
    b.text(551, 250, ["Create", "Settlement", "Accounts for", "Participant for", "each", "settlementModel"], size=12,
           anchor="start", valign="top", lh=17.5)
    b.save(P(n))
