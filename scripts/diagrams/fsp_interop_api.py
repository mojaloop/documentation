"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/fspInteropApi/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from board import *

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
A = os.path.join(ROOT, "docs/technical/reference-architecture/boundedContexts/fspInteropApi/assets")
P = lambda n: os.path.join(A, n + ".svg")
ONLY = sys.argv[1:]


def want(n):
    return not ONLY or n in ONLY


def fsp_col(b, x, y, h, w=158):
    b.node(x, y, w, h, "FSP Interop APIs BC", "(Transactional APIs)", size=11)


def dfsp(b, x, y, w, h, who, dark=False):
    b.node(x, y, w, h, ["DFSP", who], fill=DARK if dark else MID, ty="mid", size=11, weight="normal", r=28)


def notif(b, x, y, w=126, h=124):
    b.node(x, y, w, h, "Notifications BC", size=10, ty=12)


# ---------------------------------------------------------------- 0-0-0
if want("0-0-0-notifications"):
    b = Board(1368, 402, "Notifications - Callbacks")
    b.banner(455, 26, 536, 107, "Notifications - Callbacks", size=40)
    b.node(13, 207, 156, 135, "DFSP", fill=DARK, ty="mid", size=12, weight="normal")
    b.node(445, 207, 168, 135, "Notifications BC", size=12, ty=14)
    b.note(455, 252, 148, 44, ["Retry Management", "Delivery Report"], size=11)
    b.node(820, 207, 180, 135, "FSP Interop APIs BC", "(Transactional APIs)", size=12, ty=14)
    b.note(829, 265, 162, 68, ["Construct and send notify/callback request"], size=12)
    b.node(1101, 207, 251, 135, "Participant Lifecycle Management BC", size=12, ty=14)
    b.note(1127, 260, 214, 50, ["Query Participant Notification Callbacks URIs"], size=12)
    b.arrow([(445, 274), (171, 274)], ["METHOD {{path}}", "Callback"], size=22, lxy=(300, 232))
    b.arrow([(820, 241), (614, 241)], "NotifyRequested", dotted=True, size=22, lxy=(717, 218))
    b.arrow([(614, 309), (820, 309)], "NotifyReport", dotted=True, size=22, lxy=(717, 328))
    b.arrow([(1002, 273), (1101, 273)], start=True)
    b.save(P("0-0-0-notifications"))

# ---------------------------------------------------------------- 1-1
if want("1-1-calculate-quote-happy-path"):
    b = Board(1320, 835, "Calculate Quote - Happy path")
    b.banner(392, 4, 490, 81, "Calculate Quote - Happy path", size=32)
    dfsp(b, 19, 138, 117, 124, "Payer")
    dfsp(b, 19, 335, 117, 269, "Payee", dark=True)
    dfsp(b, 19, 696, 117, 124, "Payer")
    fsp_col(b, 558, 127, 720)
    b.node(1155, 127, 165, 720, "Agreement (Quoting) BC", size=10)
    notif(b, 291, 321)
    notif(b, 291, 680)
    b.arrow([(159, 182), (508, 182)], "POST /quotes")
    b.link(150, 210, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(150, 223, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes")
    b.note(569, 182, 136, 42, ["Validate semantics and format"], size=11)
    b.arrow([(724, 208), (1126, 208)], "QuoteRequestReceived", dotted=True)
    b.note(1166, 197, 137, 88, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=11)
    b.arrow([(1138, 274), (726, 274)], "QuoteRequestAccepted", dotted=True)
    b.arrow([(1320, 328), (726, 328)], "Query Participant Notification Callbacks URIs", size=13, lxy=(930, 341))
    b.note(575, 322, 126, 114, ["Validate request structure", "Valid semantics of request"], size=12)
    b.arrow([(553, 362), (418, 362)], "NotifyRequested", dotted=True, lpos="above")
    b.arrow([(286, 389), (143, 389)], "POST /quotes")
    b.arrow([(420, 422), (555, 422)], "NotifyReport", dotted=True)
    b.arrow([(722, 424), (1140, 424)], "QuoteReceivedCallbackReport", dotted=True)
    b.note(1166, 403, 137, 57, ["if persisted, update the state of the agreement"], size=11)
    b.arrow([(150, 563), (538, 563)], "PUT /quotes")
    b.note(569, 550, 136, 42, ["Validate semantics and format"], size=11)
    b.arrow([(728, 578), (1131, 578)], "QuoteResponseReceived", dotted=True)
    b.note(1166, 563, 137, 118, ["Validate FSPs", "Check for duplicates", "Process any rules/domain logic",
                                 "if persisted, update the state of the agreement"], size=11)
    b.arrow([(1142, 675), (728, 675)], "QuoteResponseAccepted", dotted=True)
    b.arrow([(1320, 696), (734, 696)], "Query Participant Notification Callbacks URIs", size=13, lxy=(930, 341))
    b.note(581, 673, 122, 112, ["Validate request structure", "Valid semantics of request"], size=12)
    b.arrow([(550, 714), (420, 714)], "NotifyRequested", dotted=True)
    b.arrow([(296, 746), (148, 746)], "PUT /quotes")
    b.arrow([(423, 778), (555, 778)], "NotifyReport", dotted=True)
    b.arrow([(726, 778), (1144, 778)], "QuoteAcceptedCallbackReport", dotted=True)
    b.save(P("1-1-calculate-quote-happy-path"))


# ---------------------------------------------------------------- 0-1 / 0-2
def party_assoc(name, w, h, title, verb, anchor, received, done, dy):
    b = Board(w, h, title)
    b.banner(507, 8 + dy, 558, 99, title, size=40)
    dfsp(b, 31, 223, 145, 311, "Payer and Payee")
    b.node(688, 124 + dy, 195, 475 - dy, "FSP Interop APIs BC", "(Transactional APIs)", size=12, ty=14)
    b.node(1448, 124 + dy, 197, 405 - dy // 2 + 50, "Account Lookup & Discovery BC", size=12, ty=14)
    b.note(1448, 196 + dy, 197, 66, ["This BC will subscribe partipant events and keep a minimum list of participant IDs "
                                     "and enabled state (cache)"], size=11, bullets=False)
    b.note(1456, 318, 169, 90, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)"], size=13)
    b.arrow([(230, 285), (664, 285)], f"{verb} /participants", size=24)
    b.link(222, 305, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(222, 322, f"api/documents/API%20Definition%20v1.1.html#{anchor}")
    b.arrow([(906, 294), (1405, 294)], received, dotted=True, size=24)
    b.arrow([(1430, 461), (891, 461)], done, dotted=True, size=24)
    b.arrow([(1650, 546), (893, 546)], "Query Participant Notification Callbacks URIs", size=17, lxy=(1145, 560))
    b.node(414, 423, 156, 154, "Notifications BC", size=12, ty=14)
    b.note(710, 446, 150, 140, ["Validate request structure", "Valid semantics of request"], size=15)
    b.arrow([(708, 475), (549, 475)], "NotifyRequested", dotted=True, size=22, lxy=(632, 452))
    b.arrow([(543, 555), (708, 555)], "NotifyReport", dotted=True, size=22, lxy=(611, 533))
    b.arrow([(409, 522), (216, 522)], ["PUT /participants", "Callback"], size=24, lxy=(315, 483))
    b.save(P(name))


if want("0-1-party-participant-associate"):
    party_assoc("0-1-party-participant-associate", 1650, 602, "Party / Participant Associate", "POST",
                "6233-post-participantstypeid", "ParticipantAssociationRequestReceived",
                "ParticipantAssociationCreated", 0)
if want("0-2-party-participant-disassociate"):
    party_assoc("0-2-party-participant-disassociate", 1658, 604, "Party / Participant Disassociate", "DELETE",
                "6234-delete-participantstypeid", "ParticipantDisassociateReceived",
                "ParticipantDisassociated", 20)

# ---------------------------------------------------------------- 0-3
if want("0-3-get-participant"):
    b = Board(1635, 578, "Get Participant")
    b.banner(611, 10, 319, 99, "Get Participant", size=40)
    dfsp(b, 12, 191, 145, 311, "Payer and Payee")
    b.node(673, 148, 195, 414, "FSP Interop APIs BC", "(Transactional APIs)", size=12, ty=14)
    b.node(1431, 154, 197, 414, "Account Lookup & Discovery BC", size=12, ty=14)
    b.note(1431, 209, 197, 66, ["This BC will subscribe partipant events and keep a minimum list of participant IDs "
                                "and enabled state (cache)"], size=11, bullets=False)
    b.note(1436, 287, 170, 90, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)"], size=13)
    b.arrow([(212, 253), (645, 253)], "GET /participants", size=24)
    b.link(220, 275, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(220, 292, "api/documents/API%20Definition%20v1.1.html#6231-get-participantstypeid")
    b.arrow([(888, 262), (1388, 262)], "ParticipantQueryReceived", dotted=True, size=24)
    b.arrow([(1385, 443), (873, 443)], "ParticipantQueryResponse", dotted=True, size=24)
    b.arrow([(1635, 524), (869, 524)], "Query Participant Notification Callbacks URIs", size=17, lxy=(1113, 538))
    b.node(396, 391, 155, 154, "Notifications BC", size=12, ty=14)
    b.arrow([(672, 443), (530, 443)], "NotifyRequested", dotted=True, size=22, lxy=(605, 420))
    b.arrow([(522, 523), (672, 523)], "NotifyReport", dotted=True, size=22, lxy=(593, 501))
    b.arrow([(390, 490), (197, 490)], ["PUT /participants", "Callback"], size=24, lxy=(296, 451))
    b.save(P("0-3-get-participant"))

# ---------------------------------------------------------------- 0-4
if want("0-4-get-party"):
    b = Board(1312, 748, "Get Party")
    b.banner(530, 11, 175, 79, "Get Party", size=32)
    dfsp(b, 13, 170, 115, 103, "Payer", dark=True)
    dfsp(b, 13, 340, 115, 158, "Payee")
    dfsp(b, 13, 562, 115, 99, "Payer", dark=True)
    fsp_col(b, 540, 136, 606, w=155)
    b.node(1144, 136, 158, 606, "Account Lookup & Discovery BC", size=10, ty=12)
    b.arrow([(168, 241), (512, 241)], "GET /parties")
    b.arrow([(703, 253), (1120, 253)], "PartyQueryReceived", dotted=True, lxy=(812, 236))
    b.note(1155, 236, 136, 114, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)",
                                 "Maybe cache the GET request"], size=11)
    b.arrow([(1120, 327), (708, 327)], "PartyInfoRequested", dotted=True, lxy=(1005, 310))
    b.arrow([(1312, 349), (705, 349)])
    b.node(305, 316, 124, 121, "Notifications BC", size=10, ty=12)
    b.arrow([(540, 376), (408, 376)], "NotifyRequested", dotted=True, lxy=(463, 358))
    b.arrow([(301, 374), (146, 374)], "GET /parties", lxy=(231, 357))
    b.arrow([(408, 420), (540, 420)], "NotifyReport", dotted=True, lxy=(462, 403))
    b.arrow([(151, 478), (507, 478)], "PUT /parties", lxy=(216, 461))
    b.arrow([(709, 506), (1111, 506)], "PartyInfoAvailable", dotted=True, lxy=(792, 489))
    b.note(1149, 499, 134, 56, ["Check cached GET request, if ok respond with PUT"], size=11)
    b.arrow([(1113, 555), (711, 555)], "PartyQueryResponse", dotted=True, lxy=(1009, 538))
    b.arrow([(1312, 626), (708, 626)], ["Query Participant Notification Callbacks URIs", "(cacheable)"], size=14,
            lxy=(940, 601))
    b.node(293, 548, 124, 121, "Notifications BC", size=10, ty=12)
    b.arrow([(527, 590), (400, 590)], "NotifyRequested", dotted=True, lxy=(466, 572))
    b.arrow([(289, 606), (135, 606)], ["PUT /parties", "Callback"], lxy=(203, 577))
    b.arrow([(397, 653), (527, 653)], "NotifyReport", dotted=True, lxy=(450, 635))
    b.save(P("0-4-get-party"))

ERR = "#e0533b"

# ---------------------------------------------------------------- 1-2
if want("1-2-get-quote-happy-path"):
    b = Board(1378, 525, "Get Quote - Happy Path")
    b.banner(433, 15, 490, 81, "Get Quote - Happy Path", size=32)
    dfsp(b, 18, 201, 117, 251, "Payer and Payee")
    fsp_col(b, 599, 150, 334)
    b.node(1210, 155, 160, 333, "Agreement (Quoting) BC", size=10, ty=12)
    b.arrow([(167, 234), (578, 234)], "GET /quote")
    b.link(234, 253, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(234, 269, "api/documents/API%20Definition%20v1.1.html#6531-get-quotesid")
    b.note(607, 225, 137, 42, ["Validate semantics and format"], size=11)
    b.arrow([(773, 241), (1177, 241)], "QuoteQueryReceived", dotted=True)
    b.note(1222, 240, 138, 87, ["Validate Request Event", "Validate", "Get local persisted state or error"], size=11)
    b.arrow([(1187, 328), (773, 328)], "QuoteQueryResponse", dotted=True)
    b.arrow([(1378, 369), (771, 369)], "Query Participant Notification Callbacks URIs", size=14, lxy=(980, 380))
    b.note(618, 350, 121, 114, ["Validate request structure", "Valid semantics of request"], size=12)
    b.node(289, 334, 126, 124, "Notifications BC", size=10, ty=12)
    b.arrow([(578, 386), (443, 386)], "NotifyRequested", dotted=True, lxy=(512, 368))
    b.arrow([(443, 437), (578, 437)], "NotifyReport", dotted=True, lxy=(497, 421))
    b.arrow([(296, 422), (139, 422)], ["PUT /quotes", "Callback"], lxy=(219, 420))
    b.save(P("1-2-get-quote-happy-path"))

# ---------------------------------------------------------------- 1-3
if want("1-3-calculate-quote-invalid-quote-request"):
    b = Board(1472, 551, "Calculate Quote - Invalid Quote Request")
    b.banner(145, 4, 1019, 80, "Calculate Quote - Invalid Quote Request", size=32)
    dfsp(b, 28, 186, 117, 124, "Payer")
    dfsp(b, 21, 349, 117, 123, "Payer")
    fsp_col(b, 567, 176, 350)
    b.node(1165, 176, 160, 350, "Agreement (Quoting) BC", size=10, ty=12)
    b.sticky(1330, 100, 137, 88, "", fill=GREEN)
    b.note(1330, 100, 137, 88, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=11, fill=GREEN)
    b.sticky(1328, 284, 139, 41, "Request is not valid in this scenario", fill=ORANGE, size=11)
    b.arrow([(168, 230), (518, 230)], "POST /quotes")
    b.link(159, 253, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(159, 266, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes")
    b.note(577, 230, 137, 42, ["Validate semantics and format"], size=11)
    b.arrow([(734, 258), (1136, 258)], "QuoteRequestReceived", dotted=True)
    b.note(1176, 258, 137, 85, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=11)
    b.arrow([(1150, 343), (737, 343)], "InvalidQuoteRequest", dotted=True, lpos="below", color=ERR, lcolor=ERR)
    b.note(583, 326, 122, 114, ["Validate request structure", "Valid semantics of request"], size=12)
    b.node(293, 335, 125, 123, "Notifications BC", size=10, ty=12)
    b.arrow([(553, 368), (423, 368)], "NotifyRequested", dotted=True, lxy=(490, 351))
    b.arrow([(299, 400), (143, 400)], "PUT /quotes", color=ERR, lcolor=ERR, lxy=(221, 383))
    b.arrow([(425, 433), (558, 433)], "NotifyReport", dotted=True, lxy=(488, 416))
    b.arrow([(738, 470), (1153, 470)], "InvalidQuoteRequestCallbackReport", dotted=True)
    b.save(P("1-3-calculate-quote-invalid-quote-request"))


def invalid_quote(name, w, h, title, banner, err, report, checks, sticky=None):
    b = Board(w, h, title)
    b.banner(*banner, title, size=32)
    dfsp(b, 53, 206 - 30 * (sticky is not None) + 0, 116, 123, "Payer")
    dfsp(b, 46, 368, 116, 123, "Payer")
    fsp_col(b, 592, 195 - 32 * (sticky is not None), 352 + 5 * (sticky is not None))
    b.node(1189, 195 - 32 * (sticky is not None), 160, 352 + 5 * (sticky is not None), "Agreement (Quoting) BC",
           size=10, ty=12)
    y0 = 0 if sticky is None else -32
    b.arrow([(192, 249 + y0), (542, 249 + y0)], "POST /quotes")
    b.link(184, 271 + y0, "https://docs.mojaloop.io/mojaloop-specification/fspiop-")
    b.link(184, 285 + y0, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes")
    b.note(602, 250 + y0, 137, 42, ["Validate semantics and format"], size=11)
    b.arrow([(757, 275 + y0), (1160, 275 + y0)], "QuoteRequestReceived", dotted=True)
    b.note(1200, 277 + y0, 137, 86 + 30 * (sticky is not None), checks, size=11)
    if sticky:
        b.sticky(1036, 262, 136, 71, sticky, fill=ORANGE, size=11, color="#fff")
    b.arrow([(1174, 346 + 17 * (sticky is None)), (763, 346 + 17 * (sticky is None))], err, dotted=True,
            lpos="below", color=ERR, lcolor=ERR)
    b.note(608, 346, 131, 114, ["Validate request structure", "Valid semantics of request"], size=12)
    b.node(320, 353, 126, 124, "Notifications BC", size=10, ty=12)
    b.arrow([(582, 388), (452, 388)], "NotifyRequested", dotted=True, lxy=(518, 370))
    b.arrow([(324, 420), (168, 420)], "PUT /quotes", color=ERR, lcolor=ERR, lxy=(248, 403))
    b.arrow([(452, 452), (587, 452)], "NotifyReport", dotted=True, lxy=(514, 435))
    b.arrow([(773, 516 - 25 * (sticky is not None)), (1189, 516 - 25 * (sticky is not None))], report,
            dotted=True)
    b.save(P(name))


if want("1-4-calculate-quote-invalid-fsps"):
    invalid_quote("1-4-calculate-quote-invalid-fsps", 1353, 553, "Calculate Quote - Invalid FSPs",
                  (426, 0, 490, 80), "InvalidFSPInQuoteRequest", "InvalidFSPInQuoteRequestCallbackReport",
                  ["Validate Request Event", "Validate FSPs", "Check for duplicates"])
if want("1-5-calculate-quote-invalid-scheme-rules-request"):
    invalid_quote("1-5-calculate-quote-invalid-scheme-rules-request", 1361, 571,
                  "Calculate Quote - Invalid Scheme Rules detected in Request", (142, 18, 1067, 81),
                  "RuleViolatedInQuoteRequest", "RuleViolatedInQuoteRequestCallbackReport",
                  ["Validate Request Event", "Validate FSPs", "Check for duplicates", "Validate scheme rules"],
                  sticky="Scheme rule validation problem. Ex: Quote/period limit reached")

# ---------------------------------------------------------------- 1-6
if want("1-6-calculate-quote-invalid-scheme-rules-response"):
    b = Board(1066, 837, "Calculate Quote - Invalid Scheme Rules detected in response")
    b.banner(61, 18, 914, 64, "Calculate Quote - Invalid Scheme Rules detected in response", size=24)
    dfsp(b, 25, 137, 94, 98, "Payer")
    dfsp(b, 25, 293, 94, 214, "Payee", dark=True)
    dfsp(b, 22, 584, 94, 98, "Payee", dark=True)
    dfsp(b, 22, 732, 94, 98, "Payer")
    b.node(455, 128, 126, 707, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(932, 128, 128, 707, "Agreement (Quoting) BC", size=9, ty=10, r=24)
    for y in (283, 572, 719):
        b.node(238, y, 99, 97, "Notifications BC", size=8, ty=10, r=22)
    s = 15
    b.arrow([(137, 171), (415, 171)], "POST /quotes", size=s)
    b.link(130, 188, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(130, 199, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=8)
    b.note(463, 173, 110, 32, ["Validate semantics and format"], size=9)
    b.arrow([(587, 191), (908, 191)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(942, 191, 108, 76, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=9)
    b.arrow([(918, 244), (591, 244)], "QuoteRequestAccepted", dotted=True, size=s)
    b.arrow([(1066, 288), (589, 288)], "Query Participant Notification Callbacks URIs", size=11, lxy=(760, 297))
    b.note(474, 283, 92, 90, ["Validate request structure", "Valid semantics of request"], size=10)
    b.arrow([(451, 314), (348, 314)], "NotifyRequested", dotted=True, size=s, lxy=(400, 300))
    b.arrow([(248, 337), (123, 337)], "POST /quotes", size=s, lxy=(180, 322))
    b.arrow([(345, 363), (455, 363)], "NotifyReport", dotted=True, size=s, lxy=(390, 349))
    b.arrow([(587, 364), (920, 364)], "QuoteReceivedCallbackReport", dotted=True, size=s)
    b.note(940, 348, 108, 44, ["if persisted, update the state of the agreement"], size=9)
    b.arrow([(131, 475), (440, 475)], "PUT /quotes", size=s)
    b.note(463, 465, 110, 33, ["Validate semantics and format"], size=9)
    b.arrow([(591, 487), (911, 487)], "QuoteResponseReceived", dotted=True, size=s)
    b.note(940, 477, 108, 118, ["Validate FSPs", "Check for duplicates", "Process any rules/domain logic",
                               "if persisted, update the state of the agreement"], size=9)
    b.sticky(810, 498, 108, 54, "Scheme rule validation problem. Ex: Invalid terms detected", fill=ORANGE, size=9,
             color="#fff")
    b.arrow([(925, 553), (587, 553)], "RuleViolatedInQuoteResponse", dotted=True, size=s, color=ERR, lcolor=ERR,
            lxy=(767, 566))
    b.note(478, 557, 81, 94, "return error to payer and to payee", size=13, bullets=False)
    b.arrow([(1066, 607), (594, 607)], "Query Participant Notification Callbacks URIs", size=11, lxy=(757, 617))
    b.arrow([(451, 598), (343, 598)], "NotifyRequested", dotted=True, size=s, lxy=(396, 585))
    b.arrow([(243, 623), (119, 623)], "PUT /quotes", size=s, lxy=(180, 609))
    b.arrow([(343, 649), (451, 649)], "NotifyReport", dotted=True, size=s, lxy=(392, 635))
    b.arrow([(589, 677), (923, 677)], "RuleViolatedInQuoteResponseCallbackReport", dotted=True, size=s)
    b.arrow([(1066, 754), (606, 754)], "Query Participant Notification Callbacks URIs", size=11, lxy=(767, 763))
    b.arrow([(451, 745), (343, 745)], "NotifyRequested", dotted=True, size=s, lxy=(396, 731))
    b.arrow([(243, 771), (119, 771)], "PUT /quotes", size=s, lxy=(180, 757))
    b.arrow([(343, 797), (451, 797)], "NotifyReport", dotted=True, size=s, lxy=(392, 783))
    b.arrow([(589, 816), (923, 816)], "RuleViolatedInQuoteResponseCallbackReport", dotted=True, size=s)
    b.save(P("1-6-calculate-quote-invalid-scheme-rules-response"))


def plm(b, x, y, w=178, h=55, size=9):
    b.node(x, y, w, h, "Participant Lifecycle Management", size=size, ty=8, r=12)
    b.note(x + 14, y + 18, w - 28, h - 26, ["Query Participant Notification Callbacks URIs"], size=size)


def notif_full(b, x, y, w, h, ny, size=9):
    b.node(x, y, w, h, "Notifications BC", size=size, ty=10, r=24)
    b.note(x + 6, ny, w - 12, 30, ["Retry Management", "Delivery Report"], size=size - 1)


CRYPTO = ("Validation crypto condition & fullment", "strike")
CRYPTO_OK = ("Validation crypto condition & fullment", "green")

# ---------------------------------------------------------------- 2-1
if want("2-1-perform-transfer-universal-mode"):
    b = Board(1255, 922, "Perform Transfer (universal mode)")
    b.banner(468, 2, 295, 119, "", size=30)
    b.text(486, 41, "Perform Transfer", size=30, anchor="start")
    b.text(486, 83, "(universal mode)", size=30, anchor="start")
    dfsp(b, 16, 202, 111, 96, "Payer", dark=True)
    dfsp(b, 16, 440, 111, 179, "Payee")
    dfsp(b, 16, 782, 111, 96, "Payer", dark=True)
    b.node(837, 38, 179, 78, "Settlements BC", size=9, ty=10, r=16)
    b.note(872, 56, 117, 48, "Inspect the prepare and return prepare with accounts", size=9, bullets=False)
    b.node(550, 202, 130, 712, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=12, r=24)
    b.node(1112, 190, 143, 732, "Transfers BC", size=9, ty=12, r=24)
    s = 18
    b.arrow([(153, 235), (536, 235)], "POST /transfers", size=s)
    b.note(560, 242, 112, 58, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(690, 268), (842, 114)], "TransferPrepareRequested", dotted=True, size=s, lxy=(770, 183))
    b.arrow([(1007, 117), (1112, 276)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1045, 172))
    b.arrow([(537, 298), (152, 298)], "202 resp", size=s)
    b.note(1131, 230, 115, 126, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state",
                                 ("This state should include the 4 accounts as provided by the settlements", "bold")],
           size=9)
    b.sticky(1030, 376, 58, 28, "this event must inc. the position of the affected account", fill=GREEN, size=5)
    b.note(1127, 375, 115, 46, ["Validate Transfer", "Update transfer state"], size=9)
    b.arrow([(1112, 420), (681, 420)], "TransferPrepared", dotted=True, size=s)
    b.note(557, 422, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(682, 444), (720, 444)], start=True)
    plm(b, 722, 430)
    notif_full(b, 303, 341, 120, 192, 472)
    b.arrow([(547, 470), (420, 470)], "NotifyRequested", dotted=True, size=s, lxy=(428, 453))
    b.arrow([(288, 490), (167, 490)], "POST /transfers", size=s, lxy=(226, 473))
    b.arrow([(420, 524), (540, 524)], "NotifyReport", dotted=True, size=s, lxy=(425, 508))
    b.note(557, 499, 115, 34, ["Compensating action?"], size=9)
    b.arrow([(682, 539), (1112, 539)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(864, 522))
    b.note(1127, 507, 115, 98, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(160, 599), (540, 599)], "PUT /transfers/{ID}", size=s)
    b.sticky(279, 602, 136, 24, "transferState=committed", fill=GREEN, size=9)
    b.note(557, 574, 115, 98, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(682, 637), (1112, 637)], "TransferFulfilCommittedRequested", dotted=True, size=s, lxy=(894, 620))
    b.note(1127, 628, 115, 85, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    b.note(1131, 725, 111, 46, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(1112, 761), (681, 761)], "TransferCommittedFulfiled", dotted=True, size=s, lxy=(893, 744))
    b.note(557, 760, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(682, 798), (720, 798)], start=True)
    plm(b, 722, 772)
    notif_full(b, 297, 651, 120, 242, 816)
    b.arrow([(537, 802), (418, 802)], "NotifyRequested", dotted=True, size=s, lxy=(421, 786))
    b.arrow([(288, 838), (157, 838)], ["PUT /transfers/{id}", "Callback"], size=s, lxy=(224, 808))
    b.arrow([(418, 879), (540, 879)], "NotifyReport", dotted=True, size=s, lxy=(416, 863))
    b.note(557, 856, 115, 34, ["Compensating action?"], size=9)
    b.note(1127, 843, 115, 58, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.arrow([(678, 903), (1112, 903)], "TransferFulfilCommittedCallbackReport", dotted=True, size=s, lxy=(910, 887))
    b.save(P("2-1-perform-transfer-universal-mode"))

# ---------------------------------------------------------------- 2-2
if want("2-2-perform-transfer-payee-confirmation"):
    b = Board(1320, 1088, "Perform Transfer with Payee Confirmation")
    b.banner(226, 7, 632, 76, "Perform Transfer with Payee Confirmation", size=30)
    dfsp(b, 58, 130, 111, 96, "Payer", dark=True)
    dfsp(b, 58, 368, 111, 179, "Payee")
    dfsp(b, 58, 710, 111, 96, "Payer", dark=True)
    dfsp(b, 58, 848, 111, 179, "Payee")
    b.node(867, 7, 179, 78, "Settlements BC", size=9, ty=10, r=16)
    b.note(904, 25, 115, 48, "Inspect the prepare and return prepare with accounts", size=9, bullets=False)
    b.node(593, 130, 129, 946, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1154, 120, 144, 956, "Transfers BC", size=9, ty=10, r=24)
    s = 18
    b.arrow([(195, 162), (578, 162)], "POST /transfers", size=s)
    b.note(600, 171, 115, 58, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(722, 237), (870, 83)], "TransferPrepareRequested", dotted=True, size=s, lxy=(793, 160))
    b.arrow([(1037, 85), (1154, 257)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1079, 147))
    b.arrow([(578, 227), (194, 227)], "202 resp", size=s)
    b.note(1171, 188, 115, 58, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.note(1168, 303, 115, 46, ["Validate Transfer", "Update transfer state"], size=9)
    b.arrow([(1154, 310), (723, 310)], "TransferPrepared", dotted=True, size=s, lxy=(935, 293))
    b.note(598, 350, 117, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(723, 373), (762, 373)], start=True)
    plm(b, 763, 359)
    notif_full(b, 345, 268, 120, 194, 398)
    b.arrow([(590, 398), (465, 398)], "NotifyRequested", dotted=True, size=s, lxy=(469, 381))
    b.arrow([(329, 418), (204, 418)], "POST /transfers", size=s, lxy=(267, 401))
    b.arrow([(465, 450), (580, 450)], "NotifyReport", dotted=True, size=s, lxy=(458, 434))
    b.note(598, 427, 117, 34, ["Compensating action?"], size=9)
    b.arrow([(722, 466), (1154, 466)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(905, 449))
    b.note(1166, 436, 117, 98, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(202, 526), (580, 526)], "PUT /transfers/{ID}", size=s)
    b.sticky(323, 530, 138, 24, "transferState=reserved", fill=GREEN, size=9)
    b.note(598, 503, 117, 98, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(727, 566), (1154, 566)], "TransferFulfilReservedRequested", dotted=True, size=s, lxy=(931, 549))
    b.note(1166, 556, 117, 85, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=9)
    b.note(1171, 652, 117, 46, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(1154, 691), (723, 691)], "TransferReservedFulfiled", dotted=True, size=s, lxy=(935, 674))
    b.note(598, 688, 117, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(723, 716), (762, 716)], start=True)
    plm(b, 763, 700)
    notif_full(b, 339, 580, 120, 242, 744)
    b.arrow([(590, 731), (459, 731)], "NotifyRequested", dotted=True, size=s, lxy=(463, 714))
    b.arrow([(329, 766), (199, 766)], ["PUT /transfers/{id}", "Callback"], size=s, lxy=(265, 736))
    b.arrow([(459, 807), (600, 807)], "NotifyReport", dotted=True, size=s, lxy=(457, 791))
    b.note(598, 784, 117, 34, ["Compensating action?"], size=9)
    b.arrow([(722, 832), (1154, 832)], "TransferFulfilReservedCommittedCallbackReport", size=s,
            dotted=True, lsize=17, lxy=(943, 816))
    b.note(1166, 770, 117, 62, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.arrow([(722, 866), (762, 866)], start=True)
    plm(b, 763, 851)
    notif_full(b, 339, 835, 120, 240, 894)
    b.arrow([(590, 897), (459, 897)], "NotifyRequested", dotted=True, size=s, lxy=(463, 881))
    b.arrow([(312, 914), (181, 914)], ["PATCH /transfers/{id}", "Callback"], size=s, lxy=(247, 885))
    b.arrow([(459, 957), (592, 957)], "NotifyReport", dotted=True, size=s, lxy=(458, 939))
    b.arrow([(718, 987), (1150, 987)], "TransferFulfilReservedCommittedCallbackReport", size=s,
            dotted=True, lsize=17, lxy=(943, 971))
    b.note(1173, 938, 115, 60, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P("2-2-perform-transfer-payee-confirmation"))


def settlements(b, x, y, w=179, h=78, size=9):
    b.node(x, y, w, h, "Settlements BC", size=size, ty=10, r=16)
    b.note(x + 36, y + 19, w - 62, h - 30, "Inspect the prepare and return prepare with accounts", size=size,
           bullets=False)


def cnote(b, x, y, w, h, lines, size=11, fill=GREEN):
    """Sticky with centred, explicitly broken lines."""
    b.rect(x, y, w, h, fill=fill)
    b.text(x + w / 2, y + h / 2, lines, size=size)


# ---------------------------------------------------------------- 2-3
if want("2-3-query-get-transfer"):
    b = Board(1432, 682, "Query (GET) Transfer")
    b.banner(528, 28, 370, 86, "Query (GET) Transfer", size=36)
    dfsp(b, 41, 171, 125, 108, "Payer", dark=True)
    dfsp(b, 41, 394, 125, 191, "Payer", dark=True)
    b.node(640, 171, 145, 475, "FSP Interop APIs BC", "(Transactional APIs)", size=10, ty=12, r=26)
    b.node(1269, 157, 162, 489, "Transfers BC", size=10, ty=14, r=26)
    s = 20
    b.arrow([(195, 207), (625, 207)], "GET /transfers/{id}", size=s)
    b.note(648, 217, 129, 66, ["Validate request structure", "Valid semantics of request"], size=10)
    b.arrow([(797, 243), (1267, 243)], "TransferQueryReceived", dotted=True, size=s)
    b.note(1288, 236, 127, 64, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=10)
    b.arrow([(625, 280), (193, 280)], "202 resp", size=s)
    b.arrow([(1268, 317), (786, 317)], "TransferQueryResponse", dotted=True, size=s)
    b.note(1286, 308, 129, 24, ["Get Transfer"], size=10)
    b.note(648, 416, 129, 54, ["Construct and send notify/callback request"], size=10)
    b.arrow([(788, 441), (830, 441)], start=True)
    plm(b, 832, 427, w=200, h=62, size=10)
    notif_full(b, 363, 325, 135, 218, 472, size=10)
    b.arrow([(636, 470), (499, 470)], "NotifyRequested", dotted=True, size=s, lxy=(503, 452))
    b.arrow([(345, 493), (205, 493)], "PUT /transfers/{Id}", size=s, lxy=(275, 476))
    b.arrow([(493, 530), (627, 530)], "NotifyReport", dotted=True, size=s, lxy=(496, 512))
    b.note(648, 503, 129, 40, ["Compensating action?"], size=10)
    b.arrow([(786, 556), (1267, 556)], "TransferQueryResponseCallbackReport", dotted=True, size=s, lxy=(1047, 537))
    b.note(1286, 512, 129, 39, ["Persist Delivery Report"], size=10)
    b.save(P("2-3-query-get-transfer"))

# ---------------------------------------------------------------- 2-4
if want("2-4-perform-transfer-duplicate-post"):
    b = Board(1259, 645, "Perform Transfer - Duplicate POST (Resend)")
    b.banner(26, 49, 650, 77, "Perform Transfer - Duplicate POST (Resend)", size=30)
    dfsp(b, 19, 202, 111, 96, "Payer", dark=True)
    dfsp(b, 33, 426, 111, 172, "Payer", dark=True)
    settlements(b, 840, 55)
    b.node(554, 202, 129, 424, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=12, r=24)
    b.node(1114, 190, 145, 436, "Transfers BC", size=9, ty=12, r=24)
    s = 18
    b.arrow([(157, 235), (540, 235)], "POST /transfers", size=s)
    b.note(561, 242, 115, 58, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(693, 287), (843, 131)], "TransferPrepareRequested", dotted=True, size=s, lxy=(877, 230))
    b.arrow([(1010, 131), (1114, 296)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1048, 189))
    b.arrow([(540, 298), (155, 298)], "202 resp", size=s)
    b.note(1131, 259, 117, 58, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.arrow([(1114, 333), (684, 333)], "TransferQueryResponse", dotted=True, size=s, lxy=(897, 316))
    b.note(1131, 323, 113, 24, ["Get Transfer"], size=9)
    cnote(b, 977, 340, 137, 113, ["Transfer Duplicate exists,", "and Duplicate Hashes", "match.", "",
                                  "Transfer State is final, i.e.", "committed, aborted,", "timedout, etc."], size=10)
    b.note(561, 422, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(684, 445), (722, 445)], start=True)
    plm(b, 724, 431)
    notif_full(b, 306, 341, 120, 192, 472)
    b.arrow([(550, 469), (425, 469)], "NotifyRequested", dotted=True, size=s, lxy=(430, 453))
    b.arrow([(288, 490), (149, 490)], "PUT /transfers/{id}", size=s, lxy=(222, 473))
    b.arrow([(424, 521), (540, 521)], "NotifyReport", dotted=True, size=s, lxy=(425, 506))
    b.note(561, 499, 115, 34, ["Compensating action?"], size=9)
    b.arrow([(683, 545), (1114, 545)], "TransferQueryResponseCallbackReport", dotted=True, size=s, lxy=(927, 527))
    b.note(1128, 518, 117, 36, ["Persist Delivery Report"], size=9)
    b.save(P("2-4-perform-transfer-duplicate-post"))

# ---------------------------------------------------------------- 2-5
if want("2-5-perform-transfer-duplicate-post-ignor"):
    b = Board(1438, 646, "Perform Transfer - Duplicate POST (Ignore)")
    b.banner(295, 0, 799, 91, "Perform Transfer - Duplicate POST (Ignore)", size=36)
    dfsp(b, 40, 396, 140, 121, "Payer", dark=True)
    settlements(b, 906, 142, w=225, h=98, size=11)
    b.node(547, 369, 162, 270, "FSP Interop APIs BC", "(Transactional APIs)", size=11, ty=14, r=28)
    b.node(1251, 355, 182, 284, "Transfers BC", size=11, ty=14, r=28)
    s = 22
    b.arrow([(180, 424), (544, 424)], "POST /transfers", size=s)
    b.note(556, 418, 144, 76, ["Validate request structure", "Valid semantics of request"], size=11)
    b.arrow([(722, 432), (913, 238)], "TransferPrepareRequested", dotted=True, size=s, lxy=(814, 334))
    b.arrow([(1119, 238), (1251, 440)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1167, 310))
    b.arrow([(546, 489), (180, 489)], "202 resp", size=s)
    b.note(1273, 441, 145, 76, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=11)
    b.note(1273, 532, 145, 28, ["Get Transfer"], size=11)
    cnote(b, 1068, 440, 172, 142, ["Transfer Duplicate exists,", "and Duplicate Hashes", "match.", "",
                                   "Transfer State is", "intermediate, i.e. received,", "prepared."], size=12)
    b.save(P("2-5-perform-transfer-duplicate-post-ignor"))

# ---------------------------------------------------------------- 2-6
if want("2-6-perform-transfer-payeefsp-rejects-transfer"):
    b = Board(1274, 904, "Perform Transfer - PayeeFSP Rejects Transfer")
    b.banner(131, 9, 674, 77, "Perform Transfer - PayeeFSP Rejects Transfer", size=30)
    dfsp(b, 35, 176, 111, 96, "Payer", dark=True)
    dfsp(b, 35, 413, 111, 179, "Payee")
    dfsp(b, 35, 755, 111, 96, "Payer", dark=True)
    settlements(b, 845, 9)
    b.node(569, 176, 128, 710, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1131, 166, 143, 732, "Transfers BC", size=9, ty=10, r=24)
    s = 18
    b.arrow([(172, 208), (556, 208)], "POST /transfers", size=s)
    b.note(577, 216, 115, 58, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(700, 240), (848, 85)], "TransferPrepareRequested", dotted=True, size=s, lxy=(771, 161))
    b.arrow([(1015, 87), (1118, 246)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1053, 143))
    b.arrow([(555, 272), (172, 272)], "202 resp", size=s)
    b.note(1148, 233, 115, 60, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.note(1145, 347, 115, 46, ["Validate Transfer", "Update transfer state"], size=9)
    b.arrow([(1131, 393), (700, 393)], "TransferPrepared", dotted=True, size=s, lxy=(913, 377))
    b.note(577, 395, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(700, 418), (738, 418)], start=True)
    plm(b, 740, 404)
    notif_full(b, 322, 314, 120, 193, 445)
    b.arrow([(566, 443), (440, 443)], "NotifyRequested", dotted=True, size=s, lxy=(446, 427))
    b.arrow([(305, 463), (182, 463)], "POST /transfers", size=s, lxy=(244, 447))
    b.arrow([(440, 495), (557, 495)], "NotifyReport", dotted=True, size=s, lxy=(440, 479))
    b.note(577, 472, 115, 34, ["Compensating action?"], size=9)
    b.arrow([(700, 511), (1128, 511)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(883, 495))
    b.note(1145, 482, 117, 98, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(178, 572), (558, 572)], "PUT /transfers/{id}/error", size=s)
    b.sticky(297, 575, 138, 24, "Payee Rejects Transfer", fill=GREEN, size=9)
    b.note(577, 548, 115, 98, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(700, 611), (1128, 611)], "TransferRejectRequested", dotted=True, size=s, lxy=(913, 594))
    b.note(1145, 602, 115, 48, ["Validate Transfer", "Update Transfer state"], size=9)
    b.note(1150, 697, 113, 48, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(1131, 735), (700, 735)], "TransferRejectRequestProcessed", dotted=True, size=s, lxy=(912, 718))
    b.note(577, 734, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(700, 760), (738, 760)], start=True)
    plm(b, 740, 745)
    notif_full(b, 316, 625, 120, 242, 790)
    b.arrow([(553, 776), (433, 776)], "NotifyRequested", dotted=True, size=s, lxy=(440, 760))
    b.arrow([(305, 811), (178, 811)], ["PUT /transfers/{ID}/error", "Callback"], size=15, lxy=(230, 788))
    b.arrow([(433, 853), (557, 853)], "NotifyReport", dotted=True, size=s, lxy=(434, 836))
    b.note(577, 829, 115, 34, ["Compensating action?"], size=9)
    b.arrow([(697, 877), (1128, 877)], "TransferRejectRequestProcessedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(912, 861))
    b.note(1145, 817, 117, 58, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P("2-6-perform-transfer-payeefsp-rejects-transfer"))

# ---------------------------------------------------------------- 2-7
if want("2-7-perform-transfer-timeout-prepare"):
    b = Board(1265, 898, "Perform Transfer - Timeout (prepare)")
    b.banner(221, 7, 572, 76, "Perform Transfer - Timeout (prepare)", size=30)
    dfsp(b, 22, 166, 112, 723, "Payer", dark=True)
    settlements(b, 838, 5)
    b.node(556, 167, 130, 711, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1118, 156, 145, 733, "Transfers BC", size=9, ty=10, r=24)
    s = 18
    b.arrow([(159, 199), (543, 199)], "POST /transfers", size=s)
    b.note(564, 205, 115, 61, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(692, 236), (842, 82)], "TransferPrepareRequested", dotted=True, size=s, lxy=(776, 145))
    b.arrow([(1009, 83), (1112, 245)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1045, 140))
    b.arrow([(543, 264), (159, 264)], "202 resp", size=s)
    b.note(1135, 223, 115, 62, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9)
    b.note(1126, 346, 129, 48, ["Validate Transfer", "Update transfer state to reflect Timeout"], size=9, fill=RED,
           color="#fff")
    b.sticky(1124, 416, 138, 40, "Ignored due to Transfer State being timedout", fill=RED, size=9)
    b.sticky(1122, 468, 138, 40, "Event response created from TransferTimedout", fill=RED, size=9)
    b.note(1133, 525, 115, 48, ["Validate Transfer", "Update transfer state"], size=9)
    b.arrow([(1118, 576), (687, 576)], "TransferPrepareRequestTimedout", dotted=True, size=s, lxy=(900, 559))
    b.note(561, 593, 117, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(685, 617), (722, 617)], start=True)
    plm(b, 725, 603)
    notif_full(b, 307, 513, 120, 193, 644)
    b.arrow([(552, 642), (427, 642)], "NotifyRequested", dotted=True, size=s, lxy=(431, 626))
    b.arrow([(291, 662), (164, 662)], "PUT /transfers/{id}/error", size=14, lxy=(229, 650))
    b.arrow([(427, 695), (545, 695)], "NotifyReport", dotted=True, size=s, lxy=(425, 678))
    b.note(561, 671, 117, 34, ["Compensating action?"], size=9)
    b.arrow([(686, 721), (1116, 721)], "TransferPrepareRequestTimedoutCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(900, 705))
    b.note(1130, 680, 116, 98, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.save(P("2-7-perform-transfer-timeout-prepare"))


def prepare_head(b, k, fx, tx, dx, y0, s, settle, prepared_label="TransferPrepared"):
    """Common prepare phase used by the transfer diagrams.
    k: scale for note text; fx: FSP column x; tx: Transfers column x; dx: DFSP x; y0: POST arrow y."""
    sz = 9 * k
    nw = 128 * k
    b.arrow([(dx + 150, y0), (fx - 12, y0)], "POST /transfers", size=s)
    b.note(fx + 8, y0 + 10, nw, 60 * k, ["Validate request structure", "Valid semantics of request"], size=sz)
    b.arrow([(fx - 13, y0 + 73 * k), (dx + 152, y0 + 74 * k)], "202 resp", size=s)
    return sz, nw


# ---------------------------------------------------------------- 2-8
if want("2-8-perform-transfer-timeout-pre-committed"):
    b = Board(1432, 1323, "Perform Transfer - Timeout (pre-committed)")
    b.banner(207, 23, 737, 85, "Perform Transfer - Timeout (pre-committed)", size=36)
    dfsp(b, 43, 196, 124, 107, "Payer", dark=True)
    dfsp(b, 43, 462, 124, 201, "Payee")
    dfsp(b, 43, 846, 124, 107, "Payer", dark=True)
    dfsp(b, 47, 1138, 124, 107, "Payee")
    settlements(b, 963, 23, w=199, h=87, size=10)
    b.node(642, 196, 145, 1111, "FSP Interop APIs BC", "(Transactional APIs)", size=10, ty=11, r=26)
    b.node(1271, 183, 160, 1124, "Transfers BC", size=10, ty=12, r=26)
    s = 20
    sz = 10
    b.arrow([(197, 231), (626, 231)], "POST /transfers", size=s)
    b.note(650, 242, 128, 66, ["Validate request structure", "Valid semantics of request"], size=sz)
    b.arrow([(800, 280), (966, 107)], "TransferPrepareRequested", dotted=True, size=s, lxy=(880, 195))
    b.arrow([(1154, 110), (1270, 289)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1196, 174))
    b.arrow([(626, 303), (197, 306)], "202 resp", size=s)
    b.note(1291, 260, 129, 68, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=sz)
    b.note(1287, 388, 129, 53, ["Validate Transfer", "Update transfer state"], size=sz)
    b.arrow([(1271, 433), (789, 431)], "TransferPrepared", dotted=True, size=s, lxy=(1026, 414))
    b.note(650, 441, 128, 53, ["Construct and send notify/callback request"], size=sz)
    b.arrow([(790, 467), (832, 467)], start=True)
    plm(b, 834, 452, w=199, h=62, size=10)
    notif_full(b, 365, 350, 134, 217, 496, size=10)
    b.arrow([(637, 494), (498, 494)], "NotifyRequested", dotted=True, size=s, lxy=(504, 477))
    b.arrow([(347, 517), (209, 517)], "POST /transfers", size=s, lxy=(277, 500))
    b.arrow([(498, 553), (630, 553)], "NotifyReport", dotted=True, size=s, lxy=(497, 536))
    b.note(650, 528, 128, 39, ["Compensating action?"], size=sz)
    b.arrow([(789, 576), (1270, 576)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(992, 558))
    b.note(1288, 481, 129, 110, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=sz)
    b.arrow([(204, 638), (630, 638)], "PUT /transfers/{ID}", size=s)
    b.sticky(337, 644, 155, 27, "transferState=committed", fill=GREEN, size=10)
    b.note(650, 612, 128, 110, ["Validate request structure", "Valid semantics of request", CRYPTO], size=sz)
    b.note(1292, 603, 129, 53, ["Validate Transfer", "Update transfer state"], size=sz, fill=RED, color="#fff")
    b.arrow([(789, 692), (1270, 691)], "TransferFulfilCommittedRequested", dotted=True, size=s, lxy=(1021, 673))
    b.note(1288, 673, 129, 96, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=sz)
    b.sticky(1107, 710, 154, 45, "Validation fails due to \"timeout\" state", fill=GREEN, size=11)
    b.note(1288, 783, 129, 50, ["Validate Transfer", "Update Transfer state"], size=sz)
    b.arrow([(1270, 828), (791, 829)], "TransferFulfilCommitRequestTimedout", dotted=True, size=s, lxy=(1029, 810))
    for (ny, py, nby, nh, cy, ry, ary, rpy) in [
        (821, 836, 703, 268, 883, 869, 909, 955),
        (1121, 1071, 994, 268, 1183, 1161, 1201, 1247),
    ]:
        b.note(650, ny, 128, 53, ["Construct and send notify/callback request"], size=sz)
        b.arrow([(790, py + 16 if ny == 821 else py + 15), (832, py + 16 if ny == 821 else py + 15)], start=True)
        plm(b, 834, py, w=199, h=62, size=10)
        b.node(359 if ny == 821 else 362, nby, 133, nh, "Notifications BC", size=10, ty=10, r=26)
        b.note(366 if ny == 821 else 370, cy, 119, 35, ["Retry Management", "Delivery Report"], size=9)
        b.arrow([(625, ry), (492, ry)], "NotifyRequested", dotted=True, size=s, lxy=(497, ry - 18))
        b.arrow([(346, ary), (203, ary)], ["PUT /transfers/{id}", "Callback"], size=s, lxy=(275, ary - 34))
        b.arrow([(492, rpy), (630, rpy)], "NotifyReport", dotted=True, size=s, lxy=(490, rpy - 18))
        b.note(650, rpy - 25, 128, 40, ["Compensating action?"], size=sz)
    b.sticky(168, 999, 155, 29, "Notify all Participants", fill=GREEN, size=11)
    b.arrow([(789, 1034), (1270, 1030)], "TransferFulfilCommitRequestTimedoutCallbackReport", dotted=True,
            size=s, lsize=17, lxy=(1028, 1018))
    b.note(1288, 1009, 133, 38, ["Persist Delivery Report"], size=sz)
    b.arrow([(789, 1270), (1270, 1266)], "TransferFulfilCommitRequestTimedoutCallbackReport", dotted=True,
            size=s, lsize=17, lxy=(1028, 1254))
    b.note(1288, 1238, 133, 38, ["Persist Delivery Report"], size=sz)
    b.save(P("2-8-perform-transfer-timeout-pre-committed"))

# ---------------------------------------------------------------- 2-9
if want("2-9-perform-transfer-timeout-post-commit"):
    b = Board(1447, 852, "Perform Transfer - Timeout (post-committed)")
    b.banner(192, 16, 751, 85, "Perform Transfer - Timeout (post-committed)", size=36)
    dfsp(b, 57, 186, 124, 107, "Payer", dark=True)
    dfsp(b, 57, 452, 124, 201, "Payee")
    settlements(b, 970, 15, w=199, h=87, size=10)
    b.node(656, 186, 145, 680, "FSP Interop APIs BC", "(Transactional APIs)", size=10, ty=11, r=26)
    b.node(1284, 173, 163, 693, "Transfers BC", size=10, ty=12, r=26)
    s = 20
    sz = 10
    b.arrow([(211, 222), (640, 220)], "POST /transfers", size=s)
    b.note(664, 230, 128, 68, ["Validate request structure", "Valid semantics of request"], size=sz)
    b.arrow([(806, 272), (973, 99)], "TransferPrepareRequested", dotted=True, size=s, lxy=(1015, 206))
    b.arrow([(1161, 104), (1278, 280)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1202, 166))
    b.arrow([(640, 294), (210, 297)], "202 resp", size=s)
    b.note(1303, 250, 130, 68, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=sz)
    b.note(1300, 378, 129, 53, ["Validate Transfer", "Update transfer state"], size=sz)
    b.arrow([(1280, 420), (803, 421)], "TransferPrepareAccepted", dotted=True, size=s, lxy=(1039, 403))
    b.note(664, 431, 128, 53, ["Construct and send notify/callback request"], size=sz)
    b.arrow([(803, 458), (846, 458)], start=True)
    plm(b, 848, 443, w=199, h=62, size=10)
    notif_full(b, 380, 341, 133, 216, 487, size=10)
    b.arrow([(652, 486), (513, 486)], "NotifyRequested", dotted=True, size=s, lxy=(518, 469))
    b.arrow([(360, 508), (222, 508)], "POST /transfers", size=s, lxy=(291, 490))
    b.arrow([(513, 545), (643, 545)], "NotifyReport", dotted=True, size=s, lxy=(511, 527))
    b.note(664, 518, 128, 40, ["Compensating action?"], size=sz)
    b.arrow([(806, 567), (1280, 567)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(1006, 550))
    b.note(1302, 473, 130, 110, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=sz)
    b.arrow([(218, 630), (643, 630)], "PUT /transfers/{ID}", size=s)
    b.sticky(351, 635, 155, 27, "transferState=committed", fill=GREEN, size=10)
    b.note(664, 603, 128, 110, ["Validate request structure", "Valid semantics of request", CRYPTO], size=sz)
    b.arrow([(806, 665), (1280, 662)], "TransferFulfilCommittedRequested", dotted=True, size=s, lxy=(1039, 645))
    b.note(1300, 664, 130, 96, ["Validate Transfer", "Update Transfer state", CRYPTO_OK], size=sz)
    b.note(1300, 771, 130, 53, ["Validate Transfer", "Update Transfer state"], size=sz)
    b.arrow([(1280, 811), (803, 812)], "?", dotted=True, size=s, lxy=(1039, 794))
    b.save(P("2-9-perform-transfer-timeout-post-commit"))

# ---------------------------------------------------------------- 2-10
if want("2-10-perform-transfer-duplicate-none-matching"):
    b = Board(1430, 848, "Perform Transfer - Duplicate POST (None Matching)")
    b.banner(283, 0, 761, 75, "Perform Transfer - Duplicate POST (None Matching)", size=30)
    dfsp(b, 49, 283, 111, 96, "Payer", dark=True)
    dfsp(b, 49, 580, 111, 180, "Payee")
    settlements(b, 865, 120)
    b.node(583, 283, 129, 553, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1145, 271, 144, 565, "Transfers BC", size=9, ty=10, r=24)
    s = 18
    b.arrow([(185, 315), (568, 315)], "POST /transfers", size=s)
    b.note(590, 323, 115, 58, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(718, 350), (868, 197)], "TransferPrepareRequested", dotted=True, size=s, lxy=(791, 274))
    b.arrow([(1035, 199), (1140, 358)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1073, 255))
    b.arrow([(568, 380), (185, 381)], "202 resp", size=s)
    b.note(1162, 341, 115, 60, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    b.rect(1285, 340, 137, 54, fill=GREEN)
    b.text(1353, 352, "Transfer Duplicate exists,", size=10)
    b.text(1353, 367, "and Duplicate Hashes", size=10)
    b.add('<text font-size="10" text-anchor="middle" dominant-baseline="central" x="1353" y="382">'
          '<tspan font-weight="bold">DONT</tspan> match.</text>')
    b.arrow([(1145, 481), (713, 484)], "TransferPrepareDuplicateCheckFailed", dotted=True, size=s, lxy=(938, 466))
    b.note(590, 563, 115, 46, ["Construct and send notify/callback request"], size=9)
    b.arrow([(705, 586), (742, 586)], start=True)
    plm(b, 741, 572)
    notif_full(b, 323, 481, 120, 194, 612)
    b.arrow([(567, 611), (442, 611)], "NotifyRequested", dotted=True, size=s, lxy=(447, 594))
    b.arrow([(307, 631), (180, 631)], "PUT /transfers/{id}/error", size=14, lxy=(244, 618))
    b.arrow([(441, 663), (560, 663)], "NotifyReport", dotted=True, size=s, lxy=(441, 646))
    b.note(590, 640, 115, 34, ["Compensating action?"], size=9)
    b.arrow([(713, 693), (1145, 693)], "TransferPrepareDuplicateCheckFailedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(930, 677))
    b.note(1158, 676, 117, 34, ["Persist Delivery Report"], size=9)
    b.save(P("2-10-perform-transfer-duplicate-none-matching"))

# ---------------------------------------------------------------- 2-11
if want("2-11-perform-transfer-payer-insuficiant-liquidity"):
    b = Board(1408, 813, "Perform Transfer - Payer FSP insufficient liquidity")
    b.banner(334, 17, 812, 86, "Perform Transfer - Payer FSP insufficient liquidity", size=34)
    dfsp(b, 18, 287, 124, 429, "Payer", dark=True)
    settlements(b, 931, 116, w=200, h=88, size=10)
    b.node(617, 287, 145, 429, "FSP Interop APIs BC", "(Transactional APIs)", size=10, ty=11, r=26)
    b.node(1245, 274, 162, 442, "Transfers BC", size=10, ty=12, r=26)
    s = 20
    sz = 10
    b.arrow([(171, 324), (601, 322)], "POST /transfers", size=s)
    b.note(624, 333, 128, 66, ["Validate request structure", "Valid semantics of request"], size=sz)
    b.arrow([(767, 375), (933, 201)], "TransferPrepareRequested", dotted=True, size=s, lxy=(966, 318))
    b.arrow([(1122, 205), (1238, 382)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1163, 267))
    b.arrow([(601, 395), (171, 398)], "202 resp", size=s)
    b.note(1265, 351, 128, 68, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=sz)
    b.sticky(945, 428, 130, 54, "Error 4001\nPayer FSP insufficient liquidity", fill=RED, size=10)
    b.note(1262, 480, 129, 54, ["Validate Transfer", "Update transfer state to \"ABORTED\""], size=sz)
    b.arrow([(1245, 519), (764, 522)], "TransferPrepareLiquidityCheckFailed", dotted=True, size=s, lxy=(1000, 502))
    b.note(624, 533, 128, 53, ["Construct and send notify/callback request"], size=sz)
    b.arrow([(764, 560), (806, 560)], start=True)
    plm(b, 808, 544, w=199, h=62, size=10)
    notif_full(b, 340, 441, 133, 218, 588, size=10)
    b.arrow([(614, 587), (473, 587)], "NotifyRequested", dotted=True, size=s, lxy=(478, 569))
    b.arrow([(320, 609), (180, 609)], ["PUT", "/transfers/{id}/error"], size=s, lxy=(252, 576))
    b.arrow([(472, 646), (604, 646)], "NotifyReport", dotted=True, size=s, lxy=(472, 628))
    b.note(624, 620, 128, 40, ["Compensating action?"], size=sz)
    b.arrow([(762, 669), (1245, 663)], "TransferPrepareLiquidityCheckFailedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(1005, 685))
    b.note(1262, 573, 129, 110, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=sz)
    b.sticky(329, 735, 155, 61, "Should we send an Error to the Payer if they are unable to Transact?", fill=ORANGE,
             size=11)
    b.save(P("2-11-perform-transfer-payer-insuficiant-liquidity"))

# ---------------------------------------------------------------- 2-12
if want("2-12-perform-transfer-prepare-rejected"):
    b = Board(1327, 866, "Perform Transfer - Transfer Prepare Rejected")
    b.banner(303, 0, 701, 73, "Perform Transfer - Transfer Prepare Rejected", size=30)
    dfsp(b, 27, 98, 117, 101, "Payer", dark=True)
    dfsp(b, 27, 347, 117, 188, "Payee")
    dfsp(b, 27, 704, 117, 101, "Payer", dark=True)
    b.node(586, 98, 135, 744, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1172, 86, 151, 768, "Transfers BC", size=9, ty=12, r=24)
    s = 18
    b.arrow([(170, 131), (571, 131)], "POST /transfers", size=s)
    b.note(594, 140, 121, 63, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(733, 167), (1172, 166)], "TransferPrepareRequested", dotted=True, size=s, lxy=(947, 149))
    b.note(1191, 158, 120, 64, [("Validate transfer (dupe check)", "bold"), "Validate Participants",
                                "Create initial state"], size=9, fill=RED, color="#fff")
    b.arrow([(571, 199), (170, 202)], "202 resp", size=s)
    b.note(1188, 277, 121, 51, ["Validate Transfer", "Update transfer state"], size=9)
    b.arrow([(1172, 325), (723, 325)], "TransferPrepareRequestRejected", dotted=True, size=s, lxy=(945, 309))
    b.note(594, 328, 121, 49, ["Construct and send notify/callback request"], size=9)
    b.arrow([(723, 352), (763, 352)], start=True)
    plm(b, 765, 337, w=187, h=58)
    notif_full(b, 328, 242, 126, 203, 380)
    b.arrow([(583, 378), (452, 378)], "NotifyRequested", dotted=True, size=s, lxy=(458, 361))
    b.arrow([(312, 399), (178, 399)], "POST /transfers", size=s, lxy=(246, 382))
    b.arrow([(452, 433), (577, 433)], "NotifyReport", dotted=True, size=s, lxy=(451, 416))
    b.note(594, 409, 121, 36, ["Compensating action?"], size=9)
    b.arrow([(723, 450), (1172, 450)], "TransferPrepareCallbackReport", dotted=True, size=s, lxy=(913, 433))
    b.note(1188, 419, 121, 103, ["Update Transfer state", "Persist Delivery Report", "Handle compensating actions"],
           size=9)
    b.arrow([(178, 512), (575, 512)], "PUT /transfers/{id}/error", size=s)
    b.sticky(302, 516, 144, 25, "Payee Rejects Transfer", fill=GREEN, size=9)
    b.note(594, 488, 121, 103, ["Validate request structure", "Valid semantics of request", CRYPTO], size=9)
    b.arrow([(727, 553), (1172, 552)], "TransferRejectRequested", dotted=True, size=s, lxy=(946, 536))
    b.note(1188, 545, 121, 50, ["Validate Transfer", "Update Transfer state"], size=9)
    b.note(1193, 644, 121, 50, ["Validate Transfer", "Update Transfer state"], size=9)
    b.arrow([(1172, 683), (723, 683)], "TransferRejectRequestProcessed", dotted=True, size=s, lxy=(945, 665))
    b.note(594, 682, 121, 49, ["Construct and send notify/callback request"], size=9)
    b.arrow([(723, 711), (763, 711)], start=True)
    plm(b, 765, 695, w=187, h=58)
    notif_full(b, 321, 569, 126, 253, 741)
    b.arrow([(569, 727), (445, 727)], "NotifyRequested", dotted=True, size=s, lxy=(451, 710))
    b.arrow([(312, 763), (175, 763)], ["PUT /transfers/{ID}/error", "Callback"], size=14, lxy=(237, 740))
    b.arrow([(445, 806), (577, 806)], "NotifyReport", dotted=True, size=s, lxy=(445, 789))
    b.note(594, 782, 121, 36, ["Compensating action?"], size=9)
    b.arrow([(723, 831), (1172, 831)], "TransferRejectRequestProcessedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(945, 815))
    b.note(1188, 768, 121, 61, ["Update Transfer state", "Persist Delivery Report"], size=9)
    b.save(P("2-12-perform-transfer-prepare-rejected"))

# ---------------------------------------------------------------- 2-13
if want("2-13-perform-transfer-prepare-validation-failure-invalid-payer-participant"):
    b = Board(1405, 864, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)")
    b.banner(178, 9, 1214, 79, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)",
             size=30)
    dfsp(b, 107, 267, 117, 101, "Payer", dark=True)
    b.rect(62, 417, 559, 384, fill="none", stroke=RED, dash="6,4", sw=1.5)
    b.sticky(93, 428, 145, 56, "Should we send an Error to the Payer if they are unable to Transact?", fill=ORANGE,
             size=10)
    dfsp(b, 107, 578, 117, 188, "Payer", dark=True)
    settlements(b, 954, 101, w=188, h=83)
    b.node(665, 267, 136, 578, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1253, 255, 152, 590, "Transfers BC", size=9, ty=12, r=24)
    s = 18
    b.arrow([(250, 300), (652, 299)], "POST /transfers", size=s)
    b.note(673, 308, 121, 63, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(801, 343), (958, 181)], "TransferPrepareRequested", dotted=True, size=s, lxy=(877, 262))
    b.arrow([(1133, 183), (1243, 350)], "TransferPrepareAccountsAllocated", dotted=True, size=s, lxy=(1172, 242))
    b.arrow([(652, 368), (250, 370)], "202 resp", size=s)
    b.note(1271, 327, 121, 64, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    cnote(b, 1108, 337, 144, 57, ["Payer Participant is either", "unable to Transact or", "does not exist"], size=10)
    b.arrow([(1253, 475), (803, 477)], "TransferPrepareInvalidPayerCheckFailed", dotted=True, size=s, lxy=(1037, 458))
    b.note(673, 559, 121, 49, ["Construct and send notify/callback request"], size=9)
    b.arrow([(796, 583), (830, 583)], start=True)
    plm(b, 831, 569, w=187, h=58)
    notif_full(b, 394, 473, 126, 203, 610)
    b.arrow([(650, 608), (517, 608)], "NotifyRequested", dotted=True, size=s, lxy=(524, 591))
    b.arrow([(378, 630), (246, 630)], "PUT /transfers/{id}/error", size=14, lxy=(313, 617))
    b.arrow([(517, 664), (641, 664)], "NotifyReport", dotted=True, size=s, lxy=(517, 647))
    b.note(673, 639, 121, 36, ["Compensating action?"], size=9)
    b.arrow([(803, 695), (1253, 695)], "TransferPrepareInvalidPayerCheckFailedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(1028, 679))
    b.note(1268, 678, 121, 36, ["Persist Delivery Report"], size=9)
    b.save(P("2-13-perform-transfer-prepare-validation-failure-invalid-payer-participant"))

# ---------------------------------------------------------------- 2-14
if want("2-14-perform-transfer-prepare-validation-failure-invalid-payee-participant"):
    b = Board(1323, 765, "Perform Transfer - Transfer Prepare Validation Failure (Invalid Payee Participant)")
    b.banner(222, 4, 857, 125, "", size=30)
    b.text(650, 46, "Perform Transfer - Transfer Prepare Validation Failure", size=30, fill="#222")
    b.text(650, 90, "(Invalid Payee Participant)", size=30, fill="#222")
    dfsp(b, 24, 167, 117, 101, "Payer", dark=True)
    dfsp(b, 24, 477, 117, 188, "Payer", dark=True)
    b.node(583, 167, 135, 578, "FSP Interop APIs BC", "(Transactional APIs)", size=9, ty=10, r=24)
    b.node(1170, 155, 152, 590, "Transfers BC", size=9, ty=12, r=24)
    s = 18
    b.arrow([(167, 201), (568, 200)], "POST /transfers", size=s)
    b.note(590, 209, 121, 63, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(718, 237), (1170, 237)], "TransferPrepareRequested", dotted=True, size=s, lxy=(939, 220))
    b.note(1187, 227, 121, 64, ["Validate transfer (dupe check)", "Validate Participants", "Create initial state"],
           size=9, fill=RED, color="#fff")
    cnote(b, 1025, 243, 144, 57, ["Payee Participant is either", "unable to Transact or", "does not exist"], size=10)
    b.arrow([(568, 268), (167, 270)], "202 resp", size=s)
    b.arrow([(1170, 375), (720, 377)], "TransferPrepareInvalidPayeeCheckFailed", dotted=True, size=s, lxy=(953, 358))
    b.note(590, 459, 121, 49, ["Construct and send notify/callback request"], size=9)
    b.arrow([(711, 483), (747, 483)], start=True)
    plm(b, 748, 469, w=187, h=58)
    notif_full(b, 312, 374, 126, 203, 510)
    b.arrow([(567, 509), (436, 509)], "NotifyRequested", dotted=True, size=s, lxy=(441, 493))
    b.arrow([(296, 530), (162, 530)], "PUT /transfers/{id}/error", size=14, lxy=(229, 517))
    b.arrow([(436, 565), (556, 565)], "NotifyReport", dotted=True, size=s, lxy=(434, 548))
    b.note(590, 540, 121, 36, ["Compensating action?"], size=9)
    b.arrow([(718, 597), (1170, 597)], "TransferPrepareInvalidPayeeCheckFailedCallbackReport", dotted=True, size=s,
            lsize=17, lxy=(944, 581))
    b.note(1185, 578, 121, 36, ["Persist Delivery Report"], size=9)
    b.save(P("2-14-perform-transfer-prepare-validation-failure-invalid-payee-participant"))
