"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/quotingAgreement/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/quotingAgreement/assets")


def plm_col(b, x, y, h, w=133):
    b.node(x, y, w, h, "Participant Lifecycle Management", size=8, ty=10, r=26)


def get_qdata(b, x1, x2, y):
    b.arrow([(x1, y), (x2, y)], "GetParticipantsQuoteData", size=16)
    b.text((x1 + x2) / 2, y + 12, "(If not cached)", size=16)


# ---------------------------------------------------------------- calculate quote happy path
n = "qtaCalculateQuoteHappyPath_20210825"
if want(n):
    b = Board(1737, 855, "Calculate Quote - Happy path")
    b.banner(722, 3, 411, 67, "Calculate Quote - Happy path", size=28)
    dfsp(b, 3, 199, 98, 103, "Payer", size=8)
    dfsp(b, 3, 364, 98, 226, "Payee", dark=True, size=8)
    dfsp(b, 3, 668, 98, 103, "Payer", size=8)
    fsp_col(b, 456, 190, 661, w=132, size=8)
    b.node(957, 190, 134, 661, "Agreement (Quoting) BC", size=8, ty=10, r=26)
    plm_col(b, 1596, 190, 661)
    b.node(231, 353, 106, 104, "Notifications BC", size=8, ty=8, r=20)
    b.node(231, 655, 106, 104, "Notifications BC", size=8, ty=8, r=20)
    b.sticky(835, 162, 114, 61, "TODO: At this point, a fully duplicated request ina final state is considered a get "
             "request", fill=RED, size=8)
    b.note(1099, 124, 116, 74, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=8, fill=GREEN)
    b.sticky(1420, 165, 111, 82, "we need this call to accept an array of participant IDs and return relevant "
             "participant data, including status flags", fill=ORANGE, size=8, color="#fff")
    s = 16
    b.arrow([(120, 235), (414, 235)], "POST /quotes", size=s)
    b.link(113, 254, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(113, 265, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=8)
    b.note(464, 236, 115, 34, ["Validate semantics and format"], size=8)
    b.arrow([(595, 257), (934, 257)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(967, 249, 115, 73, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=8)
    get_qdata(b, 1101, 1557, 287)
    b.arrow([(944, 313), (596, 313)], "QuoteRequestAccepted", dotted=True, size=s)
    b.arrow([(1551, 359), (596, 358)], start=True)
    b.text(767, 368, "Query Participant Notification Callbacks URIs", size=11)
    b.note(470, 353, 103, 96, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(453, 386), (342, 386)], "NotifyRequested", dotted=True, size=s, lxy=(397, 372))
    b.arrow([(236, 409), (105, 409)], "POST /quotes", size=s, lxy=(178, 395))
    b.arrow([(342, 438), (453, 438)], "NotifyReport", dotted=True, size=s, lxy=(387, 423))
    b.arrow([(593, 438), (943, 438)], "QuoteReceivedCallbackReport", dotted=True, size=s)
    b.note(967, 422, 115, 47, ["if persisted, update the state of the agreement"], size=8)
    b.arrow([(113, 555), (437, 555)], "PUT /quotes", size=s)
    b.note(464, 546, 115, 34, ["Validate semantics and format"], size=8)
    b.arrow([(598, 568), (936, 568)], "QuoteResponseReceived", dotted=True, size=s)
    b.note(967, 557, 115, 100, ["Validate FSPs", "Check for duplicates", "Process any rules/domain logic",
                                "if persisted, update the state of the agreement"], size=8)
    get_qdata(b, 1111, 1567, 567)
    b.arrow([(945, 649), (598, 649)], "QuoteResponseAccepted", dotted=True, size=s)
    b.arrow([(1557, 668), (601, 667)], start=True)
    b.text(773, 677, "Query Participant Notification Callbacks URIs", size=11)
    b.note(475, 648, 103, 96, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(453, 682), (342, 682)], "NotifyRequested", dotted=True, size=s, lxy=(396, 668))
    b.arrow([(236, 709), (105, 709)], "PUT /quotes", size=s, lxy=(171, 695))
    b.arrow([(342, 737), (456, 737)], "NotifyReport", dotted=True, size=s, lxy=(393, 722))
    b.arrow([(597, 736), (948, 736)], "QuoteAcceptedCallbackReport", dotted=True, size=s)
    b.save(P(n))

# ---------------------------------------------------------------- get quote happy path
n = "qtaGetQuoteHappyPath"
if want(n):
    b = Board(1776, 425, "Get Quote - Happy Path")
    b.banner(718, 5, 411, 67, "Get Quote - Happy Path", size=28)
    dfsp(b, 3, 179, 98, 211, "Payer and Payee", size=8)
    fsp_col(b, 491, 136, 280, w=132, size=8)
    b.node(1005, 140, 134, 280, "Agreement (Quoting) BC", size=8, ty=10, r=26)
    plm_col(b, 1640, 140, 280)
    b.node(231, 291, 104, 103, "Notifications BC", size=8, ty=8, r=20)
    s = 16
    b.arrow([(128, 207), (472, 207)], "GET /quote", size=s)
    b.link(184, 223, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(184, 234, "api/documents/API%20Definition%20v1.1.html#6531-get-quotesid", size=8)
    b.note(498, 201, 114, 34, ["Validate semantics and format"], size=8)
    b.arrow([(637, 212), (976, 212)], "QuoteQueryReceived", dotted=True, size=s)
    b.note(1014, 212, 115, 73, ["Validate Request Event", "Validate", "Get local persisted state or error"], size=8)
    get_qdata(b, 1141, 1597, 242)
    b.arrow([(985, 286), (638, 286)], "QuoteQueryResponse", dotted=True, size=s)
    b.arrow([(1578, 320), (636, 320)], start=True)
    b.text(810, 329, "Query Participant Notification Callbacks URIs", size=11)
    b.note(506, 306, 102, 94, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(473, 335), (364, 335)], "NotifyRequested", dotted=True, size=s, lxy=(418, 320))
    b.arrow([(358, 378), (473, 378)], "NotifyReport", dotted=True, size=s, lxy=(405, 364))
    b.arrow([(236, 365), (105, 365)], ["PUT /quotes", "Callback"], size=s, lxy=(166, 364))
    b.save(P(n))

# ---------------------------------------------------------------- invalid quote request
n = "qtaCalculateQuoteInvalidQuoteRequest_20210825"
if want(n):
    b = Board(1576, 596, "Calculate Quote - Invalid Quote Request")
    b.banner(238, 5, 1107, 87, "Calculate Quote - Invalid Quote Request", size=34)
    dfsp(b, 10, 221, 127, 134, "Payer")
    dfsp(b, 3, 398, 127, 133, "Payer")
    fsp_col(b, 596, 210, 380, w=171, size=10)
    b.node(1245, 210, 174, 380, "Agreement (Quoting) BC", size=10, ty=13, r=30)
    b.note(1425, 128, 149, 96, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=11, fill=GREEN)
    b.sticky(1425, 326, 149, 45, "Request is not valid in this scenario", fill=ORANGE, size=11)
    s = 21
    b.arrow([(162, 268), (541, 268)], "POST /quotes", size=s)
    b.link(152, 292, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=10)
    b.link(152, 307, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=10)
    b.note(607, 268, 149, 46, ["Validate semantics and format"], size=11)
    b.arrow([(778, 298), (1215, 298)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(1257, 297, 149, 94, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=11)
    b.arrow([(1230, 391), (781, 391)], "InvalidQuoteRequest", dotted=True, size=s, lpos="below", color=ERR,
            lcolor=ERR)
    b.note(613, 373, 133, 124, ["Validate request structure", "Valid semantics of request"], size=13)
    b.node(298, 383, 136, 134, "Notifications BC", size=10, ty=12, r=30)
    b.arrow([(582, 419), (441, 419)], "NotifyRequested", dotted=True, size=s, lxy=(512, 400))
    b.arrow([(304, 454), (135, 454)], "PUT /quotes", size=s, color=ERR, lcolor=ERR, lxy=(220, 435))
    b.arrow([(441, 489), (588, 489)], "NotifyReport", dotted=True, size=s, lxy=(509, 470))
    b.arrow([(780, 530), (1236, 530)], "InvalidQuoteRequestCallbackReport", dotted=True, size=s)
    b.save(P(n))

# ---------------------------------------------------------------- invalid FSPs
n = "qtaCalculateQuoteInvalidFSPs_20210825"
if want(n):
    b = Board(1737, 490, "Calculate Quote - Invalid FSPs")
    b.banner(726, 3, 411, 67, "Calculate Quote - Invalid FSPs", size=28)
    dfsp(b, 8, 199, 98, 103, "Payer", size=8)
    dfsp(b, 3, 336, 98, 103, "Payer", size=8)
    fsp_col(b, 461, 190, 295, w=132, size=8)
    b.node(962, 190, 134, 295, "Agreement (Quoting) BC", size=8, ty=10, r=26)
    plm_col(b, 1600, 190, 295)
    b.node(231, 324, 104, 103, "Notifications BC", size=8, ty=8, r=20)
    b.note(1104, 125, 116, 74, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=8, fill=GREEN)
    b.sticky(1445, 140, 111, 82, "we need this call to accept an arrayof participant IDs and return relevant "
             "participant data, including status flags", fill=ORANGE, size=8, color="#fff")
    s = 16
    b.arrow([(125, 236), (419, 236)], "POST /quotes", size=s)
    b.link(118, 255, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(118, 266, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=8)
    b.note(469, 236, 115, 34, ["Validate semantics and format"], size=8)
    b.arrow([(600, 258), (938, 258)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(972, 258, 115, 73, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=8)
    get_qdata(b, 1117, 1572, 264)
    b.arrow([(1572, 302), (1117, 302)], "one or both not valid", size=s, color=ERR, lcolor=ERR, lpos="below")
    b.arrow([(949, 331), (604, 331)], "InvalidFSPInQuoteRequest", dotted=True, size=s, lpos="below", color=ERR,
            lcolor=ERR)
    b.note(475, 318, 102, 94, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(458, 352), (340, 352)], "NotifyRequested", dotted=True, size=s, lxy=(395, 337))
    b.arrow([(236, 379), (104, 379)], "PUT /quotes", size=s, color=ERR, lcolor=ERR, lxy=(169, 364))
    b.arrow([(340, 407), (456, 407)], "NotifyReport", dotted=True, size=s, lxy=(393, 392))
    b.arrow([(613, 460), (963, 460)], "InvalidFSPInQuoteRequestCallbackReport", dotted=True, size=s)
    b.save(P(n))

# ---------------------------------------------------------------- invalid scheme rules (request)
n = "qtaCalculateQuoteInvalidSchemeRulesRequest_20210825"
if want(n):
    b = Board(1786, 522, "Calculate Quote - Invalid Scheme Rules detected in Request")
    b.banner(472, 4, 927, 69, "Calculate Quote - Invalid Scheme Rules detected in Request", size=28)
    dfsp(b, 3, 190, 102, 107, "Payer", size=8)
    dfsp(b, 3, 358, 102, 107, "Payer", size=8)
    fsp_col(b, 472, 181, 336, w=137, size=8)
    b.node(990, 181, 139, 336, "Agreement (Quoting) BC", size=8, ty=10, r=26)
    plm_col(b, 1645, 203, 305, w=138)
    b.node(239, 346, 109, 107, "Notifications BC", size=8, ty=8, r=20)
    b.note(1137, 112, 120, 77, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=9, fill=GREEN)
    b.sticky(1127, 212, 119, 63, "Scheme rule validation problem. Ex: Quote/period limit reached", fill=ORANGE,
             size=9, color="#fff")
    s = 17
    b.arrow([(125, 228), (428, 228)], "POST /quotes", size=s)
    b.link(117, 247, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(117, 259, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=8)
    b.note(481, 229, 119, 35, ["Validate semantics and format"], size=9)
    b.arrow([(616, 250), (966, 250)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(1000, 251, 119, 102, ["Validate Request Event", "Validate FSPs", "Check for duplicates",
                                 "Validate scheme rules"], size=9)
    get_qdata(b, 1145, 1616, 279)
    b.arrow([(1616, 318), (1145, 318)])
    b.arrow([(975, 339), (611, 341)], "RuleViolatedInQuoteRequest", dotted=True, size=s, lpos="below", color=ERR,
            lcolor=ERR)
    b.note(492, 339, 105, 98, ["Validate request structure", "Valid semantics of request"], size=9)
    b.arrow([(467, 375), (354, 375)], "NotifyRequested", dotted=True, size=s, lxy=(410, 360))
    b.arrow([(244, 403), (109, 403)], "PUT /quotes", size=s, color=ERR, lcolor=ERR, lxy=(177, 388))
    b.arrow([(354, 431), (471, 431)], "NotifyReport", dotted=True, size=s, lxy=(408, 416))
    b.arrow([(620, 464), (983, 464)], "RuleViolatedInQuoteRequestCallbackReport", dotted=True, size=s)
    b.save(P(n))

# ---------------------------------------------------------------- invalid scheme rules (response)
n = "qtaCalculateQuoteInvalidSchemeRulesResponse_20210825"
if want(n):
    b = Board(1604, 829, "Calculate Quote - Invalid Scheme Rules detected in response")
    b.banner(471, 4, 889, 62, "Calculate Quote - Invalid Scheme Rules detected in response", size=26)
    dfsp(b, 7, 149, 90, 95, "Payer", size=8)
    dfsp(b, 7, 301, 90, 208, "Payee", dark=True, size=8)
    dfsp(b, 3, 584, 90, 95, "Payee", dark=True, size=8)
    dfsp(b, 3, 728, 90, 95, "Payer", size=8)
    fsp_col(b, 425, 140, 685, w=121, size=7)
    b.node(887, 140, 124, 685, "Agreement (Quoting) BC", size=7, ty=9, r=24)
    plm_col(b, 1477, 140, 685, w=123)
    for y in (291, 572, 716):
        b.node(218, y, 96, 96, "Notifications BC", size=7, ty=7, r=18)
    b.note(1018, 80, 107, 68, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=8, fill=GREEN)
    s = 15
    b.arrow([(115, 182), (386, 182)], "POST /quotes", size=s)
    b.link(108, 199, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=7)
    b.link(108, 210, "api/documents/API%20Definition%20v1.1.html#6532-post-quotes", size=7)
    b.note(432, 183, 107, 31, ["Validate semantics and format"], size=8)
    b.arrow([(553, 202), (865, 202)], "QuoteRequestReceived", dotted=True, size=s)
    b.note(896, 202, 106, 66, ["Validate Request Event", "Validate FSPs", "Check for duplicates"], size=8)
    get_qdata(b, 1020, 1441, 230)
    b.arrow([(876, 254), (556, 254)], "QuoteRequestAccepted", dotted=True, size=s)
    b.arrow([(1435, 297), (555, 296)], start=True)
    b.text(712, 304, "Query Participant Notification Callbacks URIs", size=10)
    b.note(438, 292, 95, 88, ["Validate request structure", "Valid semantics of request"], size=8)
    b.arrow([(422, 322), (320, 322)], "NotifyRequested", dotted=True, size=s, lxy=(371, 309))
    b.arrow([(224, 343), (103, 343)], "POST /quotes", size=s, lxy=(170, 329))
    b.arrow([(318, 369), (423, 369)], "NotifyReport", dotted=True, size=s, lxy=(361, 356))
    b.arrow([(551, 370), (876, 370)], "QuoteReceivedCallbackReport", dotted=True, size=s)
    b.note(896, 354, 106, 44, ["if persisted, update the state of the agreement"], size=8)
    b.arrow([(108, 477), (408, 477)], "PUT /quotes", size=s)
    b.note(432, 469, 107, 31, ["Validate semantics and format"], size=8)
    b.arrow([(556, 489), (868, 489)], "QuoteResponseReceived", dotted=True, size=s)
    b.note(896, 479, 106, 92, ["Validate FSPs", "Check for duplicates", "Process any rules/domain logic",
                               "if persisted, update the state of the agreement"], size=8)
    b.sticky(1003, 450, 106, 43, "Scheme rule validation problem. Ex: Invalid terms detected", fill=ORANGE, size=8,
             color="#fff")
    get_qdata(b, 1109, 1450, 489)
    b.arrow([(881, 555), (552, 555)], "RuleViolatedInQuoteResponse", dotted=True, size=s, color=ERR, lcolor=ERR,
            lpos="below")
    b.note(447, 559, 77, 89, "return error to payer and to payee", size=13, bullets=False)
    b.arrow([(1440, 608), (558, 607)], start=True)
    b.text(717, 616, "Query Participant Notification Callbacks URIs", size=10)
    b.arrow([(419, 598), (316, 598)], "NotifyRequested", dotted=True, size=s, lxy=(366, 584))
    b.arrow([(218, 622), (95, 622)], "PUT /quotes", size=s, lxy=(157, 608))
    b.arrow([(316, 648), (420, 648)], "NotifyReport", dotted=True, size=s, lxy=(363, 635))
    b.arrow([(555, 675), (878, 675)], "RuleViolatedInQuoteResponseCallbackReport", dotted=True, size=s)
    b.arrow([(1450, 749), (571, 748)], start=True)
    b.text(728, 757, "Query Participant Notification Callbacks URIs", size=10)
    b.arrow([(419, 740), (316, 740)], "NotifyRequested", dotted=True, size=s, lxy=(366, 727))
    b.arrow([(218, 766), (97, 766)], "PUT /quotes", size=s, lxy=(157, 752))
    b.arrow([(316, 791), (420, 791)], "NotifyReport", dotted=True, size=s, lxy=(363, 777))
    b.arrow([(555, 809), (878, 809)], "RuleViolatedInQuoteResponseCallbackReport", dotted=True, size=s)
    b.save(P(n))
