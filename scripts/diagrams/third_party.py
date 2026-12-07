"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/thirdPartyApi/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/thirdPartyApi/assets")


def pisp(b, x, y, w=88, h=93, label="PISP", dark=False):
    b.node(x, y, w, h, label, fill=DARK if dark else MID, ty="mid", size=8, weight="normal", r=16)


def user(b, cx, cy, label="PISP User"):
    b.actor(cx, cy, None, w=88, h=90)
    b.rect(cx - 20, cy + 46, 40, 11, fill=GREY)
    b.text(cx, cy + 51, label, size=7)


def col(b, x, y, w, h, title, size=7):
    b.node(x, y, w, h, title, size=size, ty=10, r=26)


def nbc(b, x, y, w=64, h=92):
    b.node(x, y, w, h, ["Notifications", "BC"], size=7, ty=6, r=12)


def notify_pair(b, xr, xl, y1, y2, s=10):
    """NotifyRequested (left) and NotifyReport (right) between an API column and a Notifications BC."""
    b.arrow([(xr, y1), (xl, y1)], "NotifyRequested", dotted=True, size=s)
    b.arrow([(xl, y2), (xr, y2)], "NotifyReport", dotted=True, size=s)


def lbl_arrow(b, x1, x2, y, label, s=14, dotted=True, err=False):
    c = ERR if err else "#444"
    b.arrow([(x1, y), (x2, y)], label, dotted=dotted, size=s, lpos="on", color=c, lcolor=c)


# ---------------------------------------------------------------- PISP gets supported DFSPs
n = "ML2RA_3PaL_ucPispGetSupportedDFSPs_Feb22a"
if want(n):
    b = Board(1823, 420, "PISP Gets Supported DFSPs")
    b.banner(558, 6, 601, 60, "PISP Gets Supported DFSPs", size=24)
    user(b, 43, 175)
    pisp(b, 279, 138)
    pisp(b, 279, 312)
    col(b, 702, 105, 119, 311, "Third Party API BC")
    b.node(1159, 105, 129, 190, ["Participant Lifecycle Management"], size=7, ty=10, r=26)
    b.note(1167, 157, 104, 55, ["This configuration happens per DFSP at onboarding (or after)"], size=8)
    nbc(b, 532, 320, 64, 92)
    s = 14
    b.arrow([(94, 176), (265, 176)], "Get supported DFSPs", size=s)
    b.arrow([(399, 172), (700, 173)], "GET /services/THIRD_PARTY_DFSP", size=s, dotted=True)
    b.arrow([(697, 195), (397, 195)], "202 Accepted", size=s, dotted=True, lpos="below")
    b.arrow([(851, 168), (1153, 168)], ["GetServicesInfo", "(if not cached)"], dotted=True, size=s,
            lxy=(997, 166), lpos="on")
    b.arrow([(851, 265), (1153, 265)], "GetParticipantInfo", size=s)
    b.text(997, 276, "(If not cached)", size=s)
    b.arrow([(699, 338), (601, 338)], "NotifyRequested", dotted=True, size=10)
    b.arrow([(599, 398), (699, 399)], "NotifyReport", dotted=True, size=10)
    b.arrow([(526, 353), (388, 353)], "PUT /services/THIRD_PARTY_DFSP", size=10)
    b.arrow([(388, 379), (526, 379)], "200 resp", size=14, lpos="below")
    b.arrow([(264, 376), (91, 376)], "resp", size=14, lpos="below")
    b.save(P(n))

# ---------------------------------------------------------------- PISP gets list of accounts
n = "ML2RA_3PaL-ucPispGetDfspAccList&Id_Feb22-a"
if want(n):
    b = Board(1825, 622, "PISP Gets List Of Accounts For A DFSP + Identifier")
    b.banner(558, 5, 601, 60, "PISP Gets List Of Accounts For A DFSP + Identifier", size=24)
    user(b, 43, 186)
    pisp(b, 279, 149)
    pisp(b, 279, 287, h=178, label=["DFSP", "Payee"], dark=True)
    pisp(b, 279, 481)
    col(b, 702, 118, 119, 498, "Third Party API BC")
    col(b, 1150, 118, 138, 498, ["3rd party initiated payments", "BC"])
    b.note(1162, 175, 114, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (118, 381):
        b.node(1630, y, 119, 188, ["Participant Lifecycle", "Management"], size=7, ty=10, r=26)
        b.note(1641, y + 51, 97, 59, "This configuration happens per DFSP at onboarding (or after)", size=8,
               bullets=False)
    nbc(b, 532, 288)
    nbc(b, 532, 489)
    s = 14
    b.arrow([(91, 174), (262, 174)], ["This is my DFSP", "and Identifier"], size=s, lxy=(176, 150))
    b.arrow([(399, 184), (701, 184)], "GET /accounts/{ID}", dotted=True, size=s)
    b.arrow([(697, 206), (399, 206)], "202 Accepted", dotted=True, size=s, lpos="below")
    lbl_arrow(b, 832, 1134, 160, "ThirdpartyAccountsQueryReceived")
    b.arrow([(1299, 190), (1602, 190)], "GetParticipantInfo", size=s)
    b.text(1446, 201, "(If not cached)", size=s)
    lbl_arrow(b, 1138, 838, 269, "ThirdpartyAccountsQueryAccepted")
    notify_pair(b, 699, 601, 305, 366)
    b.arrow([(526, 320), (388, 320)], "GET /accounts/{ID}", size=10)
    b.arrow([(388, 346), (526, 346)], "200 resp", size=s, lpos="below")
    b.arrow([(390, 431), (691, 431)], "PUT /accounts/{ID}", size=s)
    lbl_arrow(b, 838, 1138, 426, "ThirdpartyAccountsQueryResponseReceived")
    b.arrow([(1299, 454), (1612, 452)], "GetParticipantInfo", size=s)
    b.text(1450, 464, "(If not cached)", size=s)
    lbl_arrow(b, 1138, 836, 497, "ThirdpartyAccountsQueryResponseAccepted")
    notify_pair(b, 699, 601, 507, 568)
    b.arrow([(526, 521), (388, 521)], "PUT /accounts/{ID}", size=10)
    b.arrow([(388, 548), (526, 548)], "200 resp", size=s, lpos="below")
    b.arrow([(264, 545), (91, 545)], "resp", size=s, lpos="below")
    b.save(P(n))


def plm_cfg(b, x, y, w=119, h=188):
    b.node(x, y, w, h, ["Participant Lifecycle", "Management"], size=7, ty=10, r=26)
    b.note(x + 10, y + 52, w - 20, 46, "This configuration happens per DFSP at onboarding (or after)", size=8,
           bullets=False)


def getpi(b, x1, x2, y, s=14):
    b.arrow([(x1, y), (x2, y)], "GetParticipantInfo", size=s)
    b.text((x1 + x2) / 2, y + 12, "(If not cached)", size=s)


def callback(b, y, label, nx=532, api=700, left=388, s=14, err=False):
    """Notifications BC round trip: API -> NBC -> participant -> 200 resp -> NotifyReport."""
    nbc(b, nx, y)
    b.arrow([(api - 1, y + 13), (nx + 69, y + 13)], "NotifyRequested", dotted=True, size=10)
    c = ERR if err else "#444"
    small = isinstance(label, str) and len(label) > 28
    b.arrow([(nx - 6, y + 28), (left, y + 28)], label, size=7.5 if small else 10, color=c, lcolor=c)
    b.arrow([(left, y + 54), (nx - 6, y + 54)], "200 resp", size=s, lpos="below")
    b.arrow([(nx + 67, y + 73), (api - 1, y + 74)], "NotifyReport", dotted=True, size=10)


def request(b, y, label, resp="202 Accepted", x1=399, x2=701, s=14, err=False):
    c = ERR if err else "#444"
    b.arrow([(x1, y), (x2, y)], label, dotted=True, size=s, color=c, lcolor=c)
    b.arrow([(x2 - 3, y + 22), (x1, y + 22)], resp, dotted=True, size=s, lpos="below")


def event_pair(b, y1, l1, y2, l2, x1=838, x2=1138, err=False):
    lbl_arrow(b, x1, x2, y1, l1, err=err)
    lbl_arrow(b, x2, x1, y2, l2, err=err)


def tp_cols(b, top, api_h, tp_h, api_title="Third Party API BC"):
    col(b, 702, top, 119, api_h, api_title)
    col(b, 1150, top, 138, tp_h, ["3rd party initiated payments", "BC"])


# ---------------------------------------------------------------- PISP consent request
n = "ML2RA_3PaL_ucPispConsentRequest_Feb22a"
if want(n):
    b = Board(1827, 846, "PISP Consent Request")
    b.banner(559, 5, 601, 60, "PISP Consent Request", size=24)
    user(b, 43, 196)
    user(b, 43, 599)
    pisp(b, 280, 155)
    pisp(b, 280, 293, h=177, label=["DFSP", "Account Holder"], dark=True)
    pisp(b, 280, 507, h=178)
    pisp(b, 280, 711, h=110, label=["DFSP", "Account Holder"], dark=True)
    tp_cols(b, 124, 717, 717)
    b.note(1166, 200, 110, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (124, 386, 595):
        plm_cfg(b, 1623, y)
    b.sticky(117, 161, 113, 35, "User selects 1 or more accounts", fill=GREEN, size=8)
    b.sticky(563, 104, 154, 48, "Post contains list of accounts along with the authorized scope to each account",
             fill=GREEN, size=8)
    b.arrow([(89, 199), (260, 199)])
    request(b, 190, "POST /consentRequests")
    event_pair(b, 167, "CreateConsentRequestReceived", 218, "CreateConsentRequestAccepted", x1=833, x2=1133)
    getpi(b, 1300, 1604, 196)
    callback(b, 297, "POST /consentRequests")
    b.arrow([(390, 436), (691, 436)], "PUT /consentRequests/{ID}", size=14)
    event_pair(b, 433, "UpdateConsentRequestReceived", 504, "UpdateConsentRequestAccepted")
    getpi(b, 1292, 1595, 459)
    b.arrow([(249, 452), (102, 543)], color="#2a9", dotted=False)
    b.text(170, 497, "OTP", size=14, angle=-32, halo=True)
    b.sticky(146, 521, 115, 59, "User completes out of band login with DFSP - either with OTP or Web Login Flow",
             fill=GREEN, size=8)
    callback(b, 499, "PUT /consentRequests/{ID}")
    b.sticky(610, 585, 80, 21, "contains token", fill=GREEN, size=8)
    b.arrow([(89, 623), (255, 623)], "OTP", size=14, lpos="on")
    request(b, 627, "PATCH /consentRequests/{ID}", resp="200")
    event_pair(b, 627, "ConsentRequestAuthReceived", 698, "ConsentRequestAuthAccepted")
    getpi(b, 1290, 1593, 667)
    callback(b, 715, "PATCH /consentRequests/{ID}")
    b.save(P(n))

# ---------------------------------------------------------------- DFSP issue consent
n = "ML2RA_3PaL_ucDfspIssueConsent_Feb22a_P1&2"
if want(n):
    b = Board(1827, 1613, "DFSP Issue Consent")
    b.banner(638, 4, 601, 60, "DFSP Issue Consent", size=24)
    user(b, 43, 355)
    user(b, 43, 1540)
    pisp(b, 279, 139, h=91, label=["DFSP", "Account Holder"], dark=True)
    pisp(b, 280, 278, h=173)
    pisp(b, 279, 482, h=188, label=["DFSP", "Account Holder"], dark=True)
    b.node(280, 687, 88, 358, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    b.note(286, 727, 75, 47, "Verify and persist consent + credential", size=8, bullets=False)
    b.note(286, 821, 75, 87, "Update the ALS with a participant entry for this auth service + CONSENT", size=8,
           bullets=False)
    pisp(b, 279, 1061, h=361, label="", dark=True)
    b.note(286, 1178, 75, 97, "Update the ALS with a participant entry for this dfsp + THIRD_PARTY_LINK", size=8,
           bullets=False)
    pisp(b, 279, 1433, h=176)
    col(b, 701, 108, 119, 699, "Third Party API BC")
    col(b, 701, 949, 119, 192, "Third Party API BC")
    col(b, 708, 1265, 119, 334, "Third Party API BC")
    col(b, 1151, 108, 138, 1475, ["3rd party initiated payments", "BC"])
    b.note(1168, 292, 104, 46, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (108, 366, 568, 924, 1299):
        plm_cfg(b, 1628, y, h=186)
    b.sticky(612, 91, 76, 58, "this contains the address, which now is the PISP", fill=GREEN, size=8)
    request(b, 173, "POST /consents")
    event_pair(b, 150, "CreateConsentReceived", 201, "CreateConsentAccepted", x1=830, x2=1133)
    getpi(b, 1298, 1601, 179)
    callback(b, 274, "POST /consents")
    b.arrow([(260, 329), (87, 331)])
    b.text(186, 328, ["Ask user to", "Create", "Credential", "on device"], size=13, lh=20)
    b.arrow([(97, 408), (260, 408)])
    b.text(190, 407, ["Resp has", "pubKey +", "signing metadata"], size=13, lh=20)
    b.arrow([(389, 413), (690, 413)], "PUT /consents/{ID}", size=14)
    event_pair(b, 409, "UpdateConsentReceived", 478, "UpdateConsentAccepted")
    getpi(b, 1298, 1601, 437)
    callback(b, 471, "PUT /consents/{ID}")
    b.sticky(609, 564, 95, 58, "this contains the address, which now is the authenticator svc", fill=GREEN, size=8)
    request(b, 626, "POST /consents", resp="200", x2=698)
    event_pair(b, 597, "CreateConsentWithCredentialReceived", 667, "CreateConsentWithCredentialAccepted")
    getpi(b, 1298, 1601, 638)
    callback(b, 681, "POST /consents")
    for (y, note_y, note) in [(840, 830, "this contains the map between the consent (id) and the FSP ID of the auth "
                                         "service"),
                              (1154, 1150, "this contains the map between the THIRD_PARTY_LINK and the FSP ID")]:
        b.rect(372, y, 351, 94, fill=GREY)
        b.text(386, y + 30, "Ref:", size=24, anchor="start", italic=True, fill="#333")
        b.text(386, y + 64, "Party / Participant Associate", size=24, anchor="start", italic=True, fill="#333")
        b.sticky(664 if y == 840 else 673, note_y, 122, 60, note, fill=GREEN, size=8)
    b.sticky(578, 944, 122, 19, "credential is now VERIFIED", fill=GREEN, size=8)
    request(b, 993, "PUT /consents/{ID}", resp="200", x2=698)
    event_pair(b, 986, "UpdateConsentWithCredentialReceived", 1056, "UpdateConsentWithCredentialAccepted")
    getpi(b, 1298, 1601, 996)
    callback(b, 1047, "PUT /consents/{ID}")
    b.sticky(597, 1303, 103, 19, "consent is now ACTIVE", fill=GREEN, size=8)
    request(b, 1350, "PATCH /consents", resp="200", x2=698)
    event_pair(b, 1380, "UpdateConsentWithStatusReceived", 1451, "UpdateConsentWithStatusAccepted")
    getpi(b, 1298, 1601, 1371)
    callback(b, 1434, "POST /consents", nx=531)
    b.arrow([(227, 1560), (94, 1561)])
    b.text(171, 1559, ["Consent", "completed"], size=13, lh=20)
    b.save(P(n))


def ref_box(b, x, y, w, h, title):
    b.rect(x, y, w, h, fill=GREY)
    b.text(x + 14, y + 30, "Ref:", size=24, anchor="start", italic=True, fill="#333")
    b.text(x + 14, y + 64, title, size=24, anchor="start", italic=True, fill="#333")


def side_msg(b, x1, x2, y, lines):
    b.arrow([(x1, y), (x2, y)])
    b.rect(min(x1, x2) + 25, y - 22, abs(x2 - x1) - 50, 44, fill="#fff")
    b.text((x1 + x2) / 2, y, lines, size=14, lh=21)


def oracle_box(b, x, y, w=70, h=58):
    b.node(x, y, w, h, ["Oracle(s)", "", "Could be", "external", "System(s)"], fill=MID, ty="mid", size=7, r=12)


# ---------------------------------------------------------------- unlink accounts - hub hosted auth
n = "ML2RA_3PaL_ucUnlinkAccounts-HubHostAuth_Feb22-a_P1&2"
if want(n):
    b = Board(1827, 1284, "Unlink Accounts - Hub Hosted Auth")
    b.banner(555, 5, 601, 60, "Unlink Accounts - Hub Hosted Auth", size=24)
    user(b, 40, 218)
    pisp(b, 276, 169, h=93, label=["DFSP", "or", "PISP"], dark=True)
    side_msg(b, 264, 84, 194, "unlink my account")
    b.node(276, 361, 88, 361, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    b.note(282, 498, 76, 60, "Update the ALS remove the participant association", size=8, bullets=False)
    pisp(b, 276, 765, h=246, label="", dark=True)
    b.text(320, 887, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.note(282, 903, 76, 95, "Update the ALS remove participant entry for this dfsp + THIRD_PARTY_LINK", size=8,
           bullets=False)
    b.node(276, 1024, 88, 93, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    pisp(b, 278, 1144, h=106)
    user(b, 40, 966)
    user(b, 40, 1197)
    col(b, 699, 138, 119, 717, "Third Party API BC")
    col(b, 699, 993, 119, 287, "Third Party API BC")
    col(b, 1150, 138, 138, 1142, ["3rd party initiated payments", "BC"])
    b.note(1168, 327, 102, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    b.node(1619, 132, 119, 200, ["Account Lookup and", "Discovery BC"], size=7, ty=10, r=26)
    b.note(1628, 174, 101, 60, "Ask the consent oracle for the id of the participant who owns this consent",
           size=8, bullets=False)
    oracle_box(b, 1755, 215)
    b.arrow([(1730, 244), (1753, 244)])
    b.sticky(1527, 52, 122, 46, "this contains the map between the consent (id) and the FSP ID", fill=GREEN, size=8)
    b.node(1619, 364, 119, 70, ["Participant Lifecycle", "Management"], size=7, ty=10, r=20)
    plm_cfg(b, 1619, 656)
    plm_cfg(b, 1619, 1032)
    request(b, 204, "DELETE /consents/{ID}", x1=396, x2=697)
    event_pair(b, 181, "DeleteConsentReceived", 376, "DeleteConsentAccepted", x1=830, x2=1133)
    b.arrow([(1299, 196), (1601, 196)], "GET /participants/CONSENT/{ID}", size=14)
    b.arrow([(1597, 229), (1299, 229)], "200 resp", dotted=True, size=14, lpos="below")
    b.sticky(1485, 262, 121, 32, "central-auth is responsible for this consentId", fill=GREEN, size=8)
    b.arrow([(1601, 301), (1298, 301)], "PUT /Participants", size=14, lxy=(1358, 289))
    getpi(b, 1290, 1595, 387)
    callback(b, 355, "DELETE /consents/{ID}", nx=529, api=697, left=385)
    ref_box(b, 366, 518, 357, 93, "Party / Participant Disassociate")
    b.sticky(594, 622, 95, 21, "status is REVOKED", fill=GREEN, size=8)
    request(b, 669, "PATCH /consents/{ID}", resp="200", x1=396, x2=697)
    event_pair(b, 687, "UpdateConsentWithStatusReceived", 758, "UpdateConsentWithStatusAccepted", x1=835, x2=1135)
    getpi(b, 1296, 1599, 724)
    b.sticky(373, 742, 95, 21, "status is REVOKED", fill=GREEN, size=8)
    callback(b, 753, "PATCH /consents/{ID}", nx=529, api=697, left=385)
    ref_box(b, 364, 859, 380, 96, "Party / Participant Disassociate")
    side_msg(b, 248, 109, 968, ["Consent", "removed"])
    b.sticky(601, 1024, 89, 21, "status is REVOKED", fill=GREEN, size=8)
    request(b, 1071, "PATCH /consents/{ID}", resp="200", x1=386, x2=688)
    event_pair(b, 1088, "UpdateConsentWithStatusReceived", 1159, "UpdateConsentWithStatusAccepted", x1=828,
               x2=1128)
    getpi(b, 1296, 1599, 1110)
    b.sticky(373, 1144, 95, 21, "status is REVOKED", fill=GREEN, size=8)
    callback(b, 1157, "PATCH /consents/{ID}", nx=529, api=697, left=385)
    side_msg(b, 248, 109, 1201, ["Consent", "removed"])
    b.save(P(n))

# ---------------------------------------------------------------- link accounts - account discovery failure
n = "ML2RA_3PaL-ucLinkAccnts-AccntDiscoveryFail_Mar22-a"
if want(n):
    b = Board(1820, 626, "Link Accounts - Account Discovery Failure")
    b.banner(578, 5, 601, 60, "Link Accounts - Account Discovery Failure", size=24)
    user(b, 43, 191)
    pisp(b, 280, 151)
    pisp(b, 280, 290, h=177, label=["DFSP", "Payee"], dark=True)
    pisp(b, 280, 483)
    tp_cols(b, 120, 498, 498)
    b.note(1168, 176, 106, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    plm_cfg(b, 1623, 120)
    plm_cfg(b, 1623, 383)
    side_msg(b, 95, 266, 194, ["This is my DFSP", "and Identifier"])
    request(b, 187, "GET /accounts/{ID}")
    event_pair(b, 163, "AccountListRequestReceived", 214, "AccountListRequestAccepted", x1=833, x2=1138)
    getpi(b, 1300, 1604, 193)
    callback(b, 290, "GET /accounts/{ID}")
    b.sticky(358, 376, 113, 33, "DFSP has no accounts for this identifier", fill=GREEN, size=8)
    b.arrow([(390, 433), (692, 433)], "PUT /accounts/{ID}/error", size=14, color=ERR, lcolor=ERR)
    event_pair(b, 429, "AccountListErrorResponseReceived", 499, "AccountListErrorResponseAccepted", err=True)
    getpi(b, 1292, 1595, 456)
    callback(b, 491, "PUT /accounts/{ID}/error", err=True)
    side_msg(b, 266, 95, 548, ["Please try another", "identifier or DFSP"])
    b.save(P(n))


def ask_user_create_credential(b, ux, x1, y):
    side_msg(b, x1, ux, y, ["Ask user to", "Create", "Credential", "on device"])
    side_msg(b, ux, x1, y + 80, ["Resp has", "pubKey +", "signing metadata"])


# ---------------------------------------------------------------- link accounts - DFSP rejects consent request
n = "ML2RA_3PaL-ucLinkAccnts-DfspRejectConsentReq_Mar22-a"
if want(n):
    b = Board(1832, 618, "Link Accounts - DFSP Rejects Consent Request")
    b.banner(554, 3, 606, 61, "Link Accounts - DFSP Rejects Consent Request", size=24)
    user(b, 33, 186)
    user(b, 33, 555)
    pisp(b, 272, 155)
    pisp(b, 272, 294, h=178, label=["DFSP", "Account Holder"], dark=True)
    pisp(b, 272, 510, h=101)
    tp_cols(b, 124, 488, 488)
    b.note(1172, 199, 96, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    plm_cfg(b, 1627, 124)
    plm_cfg(b, 1627, 389)
    b.sticky(109, 142, 114, 35, "User selects 1 or more accounts", fill=GREEN, size=8)
    b.sticky(558, 104, 154, 48, "Post contains list of accounts along with the authorized scope to each account",
             fill=GREEN, size=8)
    b.arrow([(81, 180), (254, 180)])
    request(b, 190, "POST /consentRequests", x1=392, x2=696)
    event_pair(b, 167, "CreateConsentRequestReceived", 218, "CreateConsentRequestAccepted", x1=830, x2=1135)
    getpi(b, 1302, 1606, 197)
    callback(b, 297, "POST /consentRequests", nx=527, api=697, left=382)
    b.sticky(361, 378, 150, 47, "DFSP error:\ne.g. selected account doesn't support linking", fill=RED, size=8)
    b.arrow([(383, 446), (686, 446)], "PUT /consentRequests/{ID}/error", size=14, color=ERR, lcolor=ERR)
    event_pair(b, 435, "UpdateConsentRequestErrorReceived", 506, "UpdateConsentRequestErrorAccepted", x1=835,
               x2=1140, err=True)
    getpi(b, 1293, 1597, 462)
    callback(b, 500, "PUT /consentRequests/{ID}/error", nx=527, api=697, left=382, err=True)
    side_msg(b, 268, 78, 561, ["Linking failed.", "Please try again."])
    b.save(P(n))

# ---------------------------------------------------------------- credential registration error
n = "ML2RA_3PaL-ucCredentialRegError_Mar22-a_P1&2"
if want(n):
    b = Board(1832, 1278, "Credential Registration Error")
    b.banner(552, 6, 606, 61, "Credential Registration Error", size=24)
    user(b, 33, 380)
    user(b, 33, 1228)
    pisp(b, 271, 156, h=93, label=["DFSP", "Account Holder"], dark=True)
    pisp(b, 272, 300, h=178)
    pisp(b, 271, 512, h=194, label=["DFSP", "Account Holder"], dark=True)
    b.node(271, 725, 89, 226, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    b.note(278, 817, 75, 112, "auth-service sees that the signed challenge is invalid, or the signed metadata is "
           "invalid", size=8, bullets=False, fill=RED, color="#fff")
    pisp(b, 271, 969, h=178, label="", dark=True)
    b.text(315, 1057, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.note(278, 1080, 75, 48, "dfsp must inform the pisp of the error", size=8, bullets=False, fill=RED,
           color="#fff")
    pisp(b, 271, 1181, h=92)
    col(b, 697, 125, 119, 1147, "Third Party API BC")
    col(b, 1152, 125, 138, 1147, ["3rd party initiated payments", "BC"])
    b.note(1165, 316, 114, 47, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (125, 392, 601, 832, 1041):
        plm_cfg(b, 1633, y)
    b.sticky(612, 115, 76, 60, "this contains the address, which now is the PISP", fill=GREEN, size=8)
    request(b, 192, "POST /consents", x1=392, x2=696)
    event_pair(b, 169, "CreateConsentReceived", 220, "CreateConsentAccepted", x1=830, x2=1135)
    getpi(b, 1300, 1605, 198)
    callback(b, 297, "POST /consents", nx=527, api=697, left=382)
    ask_user_create_credential(b, 79, 252, 354)
    b.arrow([(382, 440), (686, 440)], "PUT /consents/{ID}", size=14)
    event_pair(b, 437, "UpdateConsentReceived", 509, "UpdateConsentAccepted", x1=835, x2=1138)
    getpi(b, 1300, 1605, 465)
    callback(b, 500, "PUT /consents/{ID}", nx=527, api=697, left=382)
    b.sticky(604, 609, 111, 48, "this contains the address, which now is the authenticator svc", fill=GREEN,
             size=8)
    request(b, 661, "POST /consents", resp="200", x1=392, x2=696)
    event_pair(b, 632, "CreateConsentWithCredentialReceived", 703, "CreateConsentWithCredentialAccepted", x1=835,
               x2=1138)
    getpi(b, 1300, 1605, 674)
    callback(b, 718, "POST /consents", nx=527, api=697, left=382)
    b.arrow([(392, 903), (696, 903)], "PUT /consents/{ID}/error", dotted=True, size=14, color=ERR, lcolor=ERR)
    b.arrow([(693, 925), (392, 925)], "200", dotted=True, size=14, lpos="below")
    for (y1, y2) in [(896, 967), (1123, 1195)]:
        lbl_arrow(b, 835, 1138, y1, "", err=True)
        b.text(905, y1 - 20, ["UpdateConsentWith", "CredentialErrorReceived"], size=14, fill=ERR, anchor="start",
               lh=20)
        lbl_arrow(b, 1135, 833, y2, "", err=True)
        b.text(905, y2 - 20, ["UpdateConsentWith", "CredentialErrorAccepted"], size=14, fill=ERR, anchor="start",
               lh=20)
    getpi(b, 1300, 1605, 906)
    callback(b, 956, "PUT /consents/{ID}/error", nx=527, api=697, left=382)
    b.arrow([(392, 1092), (696, 1092)], "PUT /consents/{ID}/error", dotted=True, size=14, color=ERR, lcolor=ERR)
    b.arrow([(693, 1114), (392, 1114)], "200", dotted=True, size=14, lpos="below")
    getpi(b, 1300, 1605, 1114)
    callback(b, 1176, "PUT /consents/{ID}/error", nx=525, api=695, left=380, err=True)
    side_msg(b, 218, 85, 1226, ["Consent", "credential", "was rejected"])
    b.save(P(n))

# ---------------------------------------------------------------- unlink accounts - consent not found
n = "ML2RA_3PaL-ucUnlinkAccnts-ConsentNotFound_Mar22a"
if want(n):
    b = Board(1832, 484, "Unlink Accounts - Consent Not Found")
    b.banner(548, 4, 606, 61, "Unlink Accounts - Consent Not Found", size=24)
    user(b, 38, 214)
    pisp(b, 266, 170, h=308, label=["DFSP", "or", "PISP"], dark=True)
    col(b, 692, 138, 120, 340, "Third Party API BC")
    col(b, 1147, 138, 140, 340, ["3rd party initiated payments", "BC"])
    b.node(1621, 131, 120, 204, ["Account Lookup and", "Discovery BC"], size=7, ty=10, r=26)
    b.note(1629, 177, 104, 56, ["Ask the consent oracle for the id of the participant who owns this consent"],
           size=8)
    oracle_box(b, 1758, 211)
    b.arrow([(1733, 241), (1756, 241)])
    b.sticky(1553, 26, 110, 44, "this contains the map between the consent (id) and the FSP ID", fill=GREEN, size=8)
    b.node(1621, 347, 120, 72, ["Participant Lifecycle", "Management"], size=7, ty=10, r=20)
    side_msg(b, 255, 78, 192, "unlink my account")
    request(b, 206, "DELETE /consents/{ID}", x1=387, x2=690)
    lbl_arrow(b, 825, 1128, 182, "DeleteConsentReceived")
    b.arrow([(1298, 197), (1602, 197)], "GET /participants/CONSENT/{ID}", size=14)
    b.arrow([(1599, 230), (1298, 230)], "200 resp", dotted=True, size=14, lpos="below")
    b.sticky(1487, 258, 123, 34, "consentId not found in oracle", fill=RED, size=8)
    lbl_arrow(b, 1295, 1602, 304, "PUT /participants/CONSENT/{ID}/error", err=True)
    getpi(b, 1288, 1597, 371)
    lbl_arrow(b, 1132, 830, 381, "DeleteConsentFailed", err=True)
    nbc(b, 522, 384)
    b.arrow([(689, 403), (592, 403)], "NotifyRequested", dotted=True, size=10)
    b.arrow([(376, 419), (516, 419)], ["PUT /participants/", "CONSENT/{ID}/error"], dotted=True, size=10,
            color=ERR, lcolor=ERR)
    b.arrow([(376, 444), (516, 444)], "200 resp", size=14, lpos="below")
    b.arrow([(590, 464), (690, 464)], "NotifyReport", dotted=True, size=10)
    side_msg(b, 248, 66, 393, "account not found")
    b.save(P(n))


# ---------------------------------------------------------------- DFSP rejects OTP/auth token
n = "ML2RA_3PaL-ucDfspRejectsOtpAuthTokenFromPisp_Mar22-a_P1&2"
if want(n):
    b = Board(1827, 1030, "DFSP Rejects OTP/Auth Token From PISP")
    b.banner(553, 4, 604, 60, "DFSP Rejects OTP/Auth Token From PISP", size=24)
    user(b, 33, 192)
    user(b, 33, 596)
    user(b, 33, 988)
    pisp(b, 272, 155)
    pisp(b, 272, 294, h=177, label=["DFSP", "Account Holder"], dark=True)
    pisp(b, 272, 509, h=178)
    pisp(b, 272, 712, h=198, label=["DFSP", "Account Holder"], dark=True)
    b.sticky(213, 773, 81, 47, "token is incorrect or expired", fill=RED, size=8)
    pisp(b, 272, 934, h=92)
    tp_cols(b, 123, 903, 903)
    b.note(1167, 212, 102, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (123, 387, 596, 812):
        plm_cfg(b, 1623, y)
    b.sticky(109, 142, 114, 35, "User selects 1 or more accounts", fill=GREEN, size=8)
    b.sticky(557, 104, 154, 48, "Post contains list of accounts along with the authorized scope to each account",
             fill=GREEN, size=8)
    b.arrow([(81, 180), (254, 180)])
    request(b, 189, "POST /consentRequests", x1=392, x2=696)
    event_pair(b, 166, "CreateConsentRequestReceived", 217, "CreateConsentRequestAccepted", x1=828, x2=1133)
    getpi(b, 1298, 1603, 195)
    callback(b, 296, "POST /consentRequests", nx=527, api=697, left=382)
    b.arrow([(382, 437), (686, 437)], "PUT /consentRequests/{ID}", size=14)
    event_pair(b, 434, "UpdateConsentRequestReceived", 504, "UpdateConsentRequestAccepted", x1=834, x2=1138)
    getpi(b, 1290, 1595, 460)
    b.arrow([(242, 452), (93, 545)], color="#2a9")
    b.text(160, 501, "OTP", size=14, angle=-32, halo=True)
    b.sticky(138, 541, 114, 59, "User completes out of band login with DFSP - either with OTP or Web Login Flow",
             fill=GREEN, size=8)
    callback(b, 498, "PUT /consentRequests/{ID}", nx=527, api=697, left=382)
    b.sticky(603, 591, 80, 20, "contains token", fill=GREEN, size=8)
    b.arrow([(79, 625), (247, 625)], "OTP", size=14, lpos="on")
    request(b, 628, "PATCH /consentRequests/{ID}", resp="200", x1=392, x2=696)
    event_pair(b, 628, "ConsentRequestAuthReceived", 699, "ConsentRequestAuthAccepted", x1=834, x2=1138)
    getpi(b, 1290, 1595, 668)
    callback(b, 714, "PATCH /consentRequests/{ID}", nx=527, api=697, left=382)
    b.arrow([(382, 861), (686, 861)], "PUT /consentRequests/{ID}/error", size=14, color=ERR, lcolor=ERR)
    event_pair(b, 858, "UpdateConsentRequestErrorReceived", 929, "UpdateConsentRequestErrorAccepted", x1=834,
               x2=1138, err=True)
    getpi(b, 1290, 1595, 884)
    callback(b, 922, "PUT /consentRequests/{ID}/error", nx=527, api=697, left=382, err=True)
    side_msg(b, 268, 80, 990, ["Linking failed.", "Please try again."])
    b.save(P(n))

# ---------------------------------------------------------------- unlink accounts - downstream failure
n = "ML2RA_3PaL-ucUnlinkAccntsDownstrmFail_Mar22-a_P1&2"
if want(n):
    b = Board(1832, 1254, "Unlink Accounts - Downstream Failure")
    b.banner(553, 4, 604, 60, "Unlink Accounts - Downstream Failure", size=24)
    user(b, 34, 219)
    user(b, 34, 1201)
    pisp(b, 272, 169, h=93, label=["DFSP", "or", "PISP"], dark=True)
    side_msg(b, 260, 78, 195, "unlink my account")
    b.node(272, 362, 88, 361, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    b.note(279, 466, 75, 60, "Update the ALS remove the participant association", size=8, bullets=False)
    b.sticky(222, 645, 113, 61, "Error: something went wrong in the auth service, or downstream in the FSPIOP API",
             fill=RED, size=8)
    pisp(b, 272, 766, h=245, label="", dark=True)
    b.text(316, 887, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.note(281, 908, 76, 48, "Ignore if the DELETE wasn't requested", size=8, bullets=False)
    b.node(272, 1024, 88, 94, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    pisp(b, 273, 1145, h=103)
    col(b, 697, 138, 119, 1110, "Third Party API BC")
    col(b, 1150, 138, 138, 1110, ["3rd party initiated payments", "BC"])
    b.note(1168, 326, 102, 48, "no state kept\npass it back to the requester", size=8, bullets=False)
    b.node(1624, 131, 120, 201, ["Account Lookup and", "Discovery BC"], size=7, ty=10, r=26)
    b.note(1633, 176, 102, 60, "Ask the consent oracle for the id of the participant who owns this consent",
           size=8, bullets=False)
    oracle_box(b, 1758, 222)
    b.arrow([(1735, 251), (1756, 251)])
    b.sticky(1540, 37, 122, 46, "this contains the map between the consent (id) and the FSP ID", fill=GREEN, size=8)
    b.node(1624, 362, 120, 71, ["Participant Lifecycle", "Management"], size=7, ty=10, r=20)
    plm_cfg(b, 1622, 658)
    plm_cfg(b, 1622, 1038)
    request(b, 205, "DELETE /consents/{ID}", x1=392, x2=695)
    lbl_arrow(b, 828, 1131, 182, "DeleteConsentReceived")
    b.arrow([(1300, 197), (1603, 197)], "GET /participants/CONSENT/{ID}", size=14)
    b.arrow([(1600, 230), (1300, 230)], "200 resp", dotted=True, size=14, lpos="below")
    b.sticky(1487, 262, 123, 34, "central-auth is responsible for this consentId", fill=GREEN, size=8)
    b.arrow([(1604, 303), (1298, 303)], "PUT /Participants", size=14, lxy=(1360, 290))
    getpi(b, 1290, 1598, 388)
    lbl_arrow(b, 1135, 833, 377, "DeleteConsentAccepted")
    callback(b, 356, "DELETE /consents/{ID}", nx=526, api=695, left=382)
    b.rect(362, 505, 334, 128, fill=RED)
    b.text(376, 536, "Ref:", size=24, anchor="start", italic=True)
    b.text(376, 570, "Party / Participant", size=24, anchor="start", italic=True)
    b.text(376, 604, "Disassociate (error)", size=24, anchor="start", italic=True)
    request(b, 674, "PUT /consents/{ID}/error", resp="200", x1=392, x2=695, err=True)
    event_pair(b, 690, "UpdateConsentWithStatusErrorReceived", 760, "UpdateConsentWithStatusErrorAccepted", x1=833,
               x2=1136, err=True)
    getpi(b, 1305, 1610, 743)
    callback(b, 754, "PUT /consents/{ID}/error", nx=526, api=695, left=382, err=True)
    request(b, 1073, "PUT /consents/{ID}/error", resp="200", x1=382, x2=686, err=True)
    event_pair(b, 1084, "UpdateConsentWithStatusErrorReceived", 1155, "UpdateConsentWithStatusErrorAccepted", x1=833,
               x2=1136, err=True)
    getpi(b, 1298, 1603, 1112)
    b.sticky(381, 1146, 89, 21, "status is REVOKED", fill=GREEN, size=8)
    callback(b, 1159, "PUT /consents/{ID}/error", nx=526, api=695, left=382, err=True)
    side_msg(b, 245, 104, 1203, ["Failed to", "unlink accounts"])
    b.save(P(n))


def ref_flow(b, x, y, w, h, lines, size=22, fill=GREY):
    """Grey (or red) 'reference' panel: plain lines, the last one bold."""
    b.rect(x, y, w, h, fill=fill)
    n = len(lines)
    for i, t in enumerate(lines):
        b.text(x + w / 2, y + h / 2 + (i - (n - 1) / 2) * size * 1.4, t, size=size, fill="#333",
               weight="bold" if i == n - 1 else "normal")


def two_line_event(b, x1, x2, y, lines, err=False, back=False):
    c = ERR if err else "#444"
    b.arrow([(x2, y), (x1, y)] if back else [(x1, y), (x2, y)], dotted=True, color=c)
    b.rect(x1 + 50, y - 22, x2 - x1 - 100, 42, fill="#fff")
    b.text(x1 + 60, y - 1, lines, size=13, fill=c, anchor="start", lh=19)


# ---------------------------------------------------------------- third party initiated transaction request
n = "ML2RA_3PaT-ucThirdPartyInitTransactReq_Mar22-a_P1P2P3bP4"
if want(n):
    W, H = 1606, 2296
    b = Board(W, H, "Third Party Initiated Transaction Request")
    b.banner(506, 4, 546, 55, "Third Party Initiated Transaction Request", size=21)
    kw = dict(nx=482, api=636, left=350)
    R = dict(x1=360, x2=634)
    E = dict(x1=760, x2=1030)

    def gp(y):
        getpi(b, 1180, 1455, y, s=12)

    # --- get parties
    user(b, 36, 194)
    pisp(b, 251, 152, w=80, h=84)
    side_msg(b, 86, 242, 167, "Get Parties")
    side_msg(b, 244, 88, 209, "resp")
    b.arrow([(333, 193), (538, 193)], start=True)
    ref_flow(b, 539, 135, 480, 116, ["FSPIOP GET Parties flow, except hits the PISP", "API instead of the FSPIOP",
                                     "(reference)"])
    # --- create transaction request
    user(b, 36, 356)
    pisp(b, 251, 318, w=80, h=84)
    side_msg(b, 80, 236, 341, "confirm payee")
    col(b, 637, 290, 108, 450, "Third Party API BC")
    col(b, 1045, 290, 125, 450, ["3rd party initiated payments", "BC"])
    b.note(1056, 342, 103, 43, "no state kept\npass it back to the requester", size=8, bullets=False)
    plm_cfg(b, 1481, 290, w=109, h=170)
    plm_cfg(b, 1481, 529, w=109, h=182)
    request(b, 350, "POST /thirdpartyRequests/transactions", **R)
    event_pair(b, 328, "ThirdpartyTransactionRequestReceived", 376, "ThirdpartyTransactionRequestAccepted", **E)
    gp(355)
    pisp(b, 251, 444, w=80, h=161, label="", dark=True)
    b.text(291, 460, ["DFSP", "Payee"], size=8, fill="#fff", lh=17)
    b.note(258, 495, 66, 70, "Check for valid agreement\n\nCreate transaction ID", size=7.5, bullets=False)
    callback(b, 445, "POST /thirdpartyRequests/transactions", **kw)
    b.arrow([(360, 575), (626, 575)], "PUT /thirdpartyRequests/transactions/{ID}", size=13)
    two_line_event(b, 762, 1037, 584, ["UpdateThirdpartyTransaction", "RequestReceived"])
    two_line_event(b, 762, 1037, 641, ["UpdateThirdpartyTransaction", "RequestAccepted"], back=True)
    gp(595)
    pisp(b, 251, 620, w=80, h=84)
    callback(b, 627, ["PUT /thirdpartyRequests", "/transactions/{ID}"], **kw)
    # --- quote
    pisp(b, 250, 766, w=80, h=370, label=["DFSP", "Account Holder"], dark=True)
    side_msg(b, 346, 556, 801, "initiate quote")
    ref_flow(b, 557, 759, 463, 85, ["FSPIOP Agreement/Quotation Flow", "(reference)"])
    side_msg(b, 541, 353, 920, ["PUT /quotes/{ID}", "Callback"])
    ref_flow(b, 557, 876, 463, 85, ["End of quotes process", "(reference)"])
    # --- authorizations
    col(b, 636, 1025, 108, 841, "Third Party API BC")
    col(b, 1045, 1025, 125, 1271, ["3rd party initiated payments", "BC"])
    b.note(1063, 1197, 92, 43, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (1025, 1265, 1450, 1781, 2121):
        plm_cfg(b, 1481, y, w=109, h=170)
    request(b, 1083, "POST /thirdpartyRequests/authorizations", **R)
    event_pair(b, 1062, "ThirdpartyAuthRequestReceived", 1109, "ThirdpartyAuthRequestAccepted", **E)
    gp(1090)
    user(b, 34, 1255)
    pisp(b, 251, 1182, w=80, h=160)
    b.arrow([(231, 1147), (76, 1230)])
    b.text(165, 1190, ["Ask user to", "agree to terms", "and sign challenge"], size=13, angle=-30, lh=18)
    side_msg(b, 84, 232, 1302, ["Response has", "signed challenge"])
    callback(b, 1176, ["POST /thirdpartyRequests", "/authorizations"], nx=481, api=634, left=350)
    b.arrow([(351, 1308), (626, 1308)], ["PUT /thirdpartyRequests", "/authorizations/{ID}"], size=13,
            lxy=(485, 1287))
    event_pair(b, 1305, "UpdateThirdpartyAuthRequestReceived", 1369, "UpdateThirdpartyAuthRequestAccepted", **E)
    gp(1331)
    pisp(b, 251, 1373, w=80, h=171, label="", dark=True)
    b.text(291, 1384, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.note(258, 1451, 66, 31, "Verify Signed Challenge", size=8, bullets=False)
    callback(b, 1359, ["PUT /thirdpartyRequests", "/authorizations/{ID}"], nx=481, api=634, left=350)
    request(b, 1503, "POST /thirdpartyRequests/verifications", resp="200", **R)
    event_pair(b, 1478, "VerifyThirdpartyAuthRequestReceived", 1542, "VerifyThirdpartyAuthRequestReceived", **E)
    gp(1516)
    b.node(253, 1561, 77, 199, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=14)
    b.note(259, 1593, 64, 50, "Lookup the credential for this verification", size=8, bullets=False)
    b.note(259, 1657, 64, 87, "Validate that the signed challenge was signed by the private key on the user's device",
           size=8, bullets=False)
    callback(b, 1553, ["POST /thirdpartyRequests", "/verifications"], nx=481, api=634, left=350)
    request(b, 1695, "PUT /thirdpartyRequests/verifications/{ID}", resp="200", **R)
    lbl_arrow(b, 760, 1035, 1724, "VerifyThirdpartyAuthResponseReceived", s=13)
    lbl_arrow(b, 1032, 757, 1788, "VerifyThirdpartyAuthResponseAccepted", s=13)
    gp(1846)
    pisp(b, 251, 1782, w=80, h=391, label=["DFSP", "Account Holder"], dark=True)
    callback(b, 1769, ["PUT /thirdpartyRequests", "/verifications/{ID}"], nx=481, api=634, left=350)
    # --- transfer
    side_msg(b, 356, 573, 1935, "initiate transfer")
    ref_flow(b, 575, 1877, 465, 116, ["FSPIOP Transfer flow - intiated by the payer", "DFSP", "(reference)"])
    b.note(332, 2025, 57, 31, "final notification", size=8, bullets=False)
    side_msg(b, 562, 391, 2057, ["PUT /transfers", "Callback"])
    ref_flow(b, 578, 2013, 463, 85, ["End of transfers process", "(reference)"])
    col(b, 642, 2111, 108, 185, "Third Party API BC")
    request(b, 2138, "PATCH /thirdpartyRequests/transactions/{ID}", resp="200", **R)
    two_line_event(b, 760, 1035, 2196, ["NotifyThirdpartyTransaction", "CompleteReceived"])
    two_line_event(b, 760, 1035, 2260, ["NotifyThirdpartyTransaction", "CompleteAccepted"], back=True)
    gp(2188)
    user(b, 34, 2245)
    pisp(b, 251, 2196, w=80, h=80)
    callback(b, 2199, ["PATCH /thirdpartyRequests", "/transactions/{ID}"], nx=480, api=633, left=349)
    side_msg(b, 203, 84, 2238, ["Transaction", "completed"])
    b.save(P(n))

MAUVE = "#9e7f9e"

# ---------------------------------------------------------------- pay to a PISP - PISP as payee
n = "ML2RA_3PaT-ucPayToPisp-PispAsPayee_Mar22-b_P1-2"
if want(n):
    b = Board(1839, 1206, "Pay To A PISP - PISP As A Payee")
    b.banner(660, 4, 628, 63, "Pay To A PISP - PISP As A Payee", size=24)
    user(b, 37, 174, "DFSP User")
    user(b, 37, 358, "DFSP User")
    user(b, 37, 562, "DFSP User")
    user(b, 37, 1144, "PISP User")
    pisp(b, 284, 128, w=92, h=96, label="DFSP", dark=True)
    pisp(b, 284, 271, w=92, h=336, label=["Payer", "DFSP"], dark=True)
    b.node(284, 620, 92, 441, ["Payee", "DFSP"], fill=MAUVE, ty="mid", size=8, weight="normal", r=16)
    pisp(b, 284, 1088, w=92, h=107)
    s = 14
    b.arrow([(94, 147), (274, 147)])
    b.text(97, 122, ["Get Parties for alias:", "lewis@pineapplepay.com"], size=14, anchor="start", lh=21)
    b.arrow([(276, 194), (96, 194)], "resp", size=s, lpos="below")
    b.arrow([(378, 177), (613, 177)], start=True)
    ref_flow(b, 614, 128, 552, 99, ["FSPIOP GET Parties flow", "(reference)"], size=24)
    b.sticky(1135, 146, 170, 63, "PISP responds to GET Parties request with fspId of the eventual recipient of the "
             "funds", fill=GREEN, size=9)
    b.arrow([(87, 345), (266, 345)], "confirm payee", size=s)
    b.arrow([(393, 321), (613, 321)], "Initiate quotation with PayeeFSP", size=s, lxy=(498, 308))
    ref_flow(b, 614, 272, 554, 99, ["FSPIOP Agreement/Quotation Flow", "(reference)"], size=24)
    b.arrow([(619, 458), (401, 458)], ["PUT /quotes/{ID}", "Callback"], size=s, lxy=(508, 434))
    ref_flow(b, 614, 407, 554, 99, ["End of quotes process", "(reference)"], size=24)
    b.arrow([(266, 544), (87, 544)], "here are the terms", size=s)
    b.arrow([(87, 594), (266, 594)], "I agree", size=s)
    b.arrow([(395, 599), (613, 599)], "POST /transfers", size=s)
    ref_flow(b, 614, 550, 554, 99, ["FSPIOP Transfers Flow", "(reference)"], size=24)
    b.sticky(386, 650, 405, 50, "PayerDFSP knows this was a transfer to a PISP, since in the quotation, the "
             "Payee.partyIdType == \"THIRD_PARTY_LINK\" and Payee.partyIdValue is a unique identifier give to the "
             "PISP during account linking.", fill=GREEN, size=9)
    b.sticky(386, 707, 162, 50, "PayeeDFSP requests callback from the switch by setting transfer status to "
             "\"RESERVED\"", fill=GREEN, size=9)
    b.arrow([(401, 795), (619, 795)], "PUT /transfers/{ID}", size=s, lpos="on")
    ref_flow(b, 614, 854, 554, 99, ["End of transfers process", "(reference)"], size=24)
    b.arrow([(619, 903), (401, 903)], "PATCH /transfers/{ID}", size=s, lpos="on")
    b.sticky(386, 932, 207, 40, "PayeeDFSP now informs the PISP that an account link they hold was credited",
             fill=GREEN, size=9)
    b.sticky(627, 932, 181, 40, "TODO: resource name may change! Don't shoot me.", fill=RED, size=9)
    col(b, 733, 991, 125, 204, "Third Party API BC")
    col(b, 1197, 991, 144, 204, ["3rd party initiated payments", "BC"])
    plm_cfg(b, 1696, 1003, w=125, h=196)
    request(b, 1021, ["PATCH /thirdpartyRequests", "/transactions/{ID}"], resp="200", x1=408, x2=724)
    two_line_event(b, 868, 1183, 1087, ["NotifyThirdpartyTransaction", "CompleteReceived"])
    two_line_event(b, 865, 1178, 1161, ["NotifyThirdpartyTransaction", "CompleteAccepted"], back=True)
    getpi(b, 1350, 1666, 1078)
    callback(b, 1092, ["PATCH /thirdpartyRequests", "/transactions/{ID}"], nx=548, api=722, left=397)
    b.arrow([(102, 1137), (90, 1137)])
    b.text(105, 1134, ["lewis@pineapplepay.com", "has been credited!"], size=11, anchor="start", lh=16)
    b.save(P(n))



def get_parties_block(b, y, ref_x, ref_w, ref_h, ux=36, px=281, err=False):
    user(b, ux, y + 45)
    pisp(b, px, y, w=91, h=95)
    side_msg(b, ux + 56, px - 10, y + 17, "Get Parties")
    side_msg(b, px - 8, ux + 58, y + 66, "resp")
    b.arrow([(px + 93, y + 48), (ref_x - 2, y + 48)], start=True)
    ref_flow(b, ref_x, y + 48 - ref_h / 2, ref_w, ref_h,
             ["FSPIOP GET Parties /error flow, except hits" if err else "FSPIOP GET Parties flow, except hits the PISP",
              "the PISP API instead of the FSPIOP" if err else "API instead of the FSPIOP", "(reference)"],
             size=24, fill=RED if err else GREY)


def txn_request_block(b, y, R, E, kw, gp_x, plm_x, tp_x, api_x, col_h, tp_h, ux=36, px=281):
    """confirm payee -> POST /thirdpartyRequests/transactions -> accepted, plus DFSP Payee callback."""
    user(b, ux, y + 45)
    pisp(b, px, y, w=91, h=95)
    side_msg(b, ux + 50, px - 18, y + 26, "confirm payee")
    col(b, api_x, y - 32, 125, col_h, "Third Party API BC")
    col(b, tp_x, y - 32, 144, tp_h, ["3rd party initiated payments", "BC"])
    b.note(tp_x + 25, y + 28, 97, 50, "no state kept\npass it back to the requester", size=8, bullets=False)
    plm_cfg(b, plm_x, y - 32, w=124, h=196)
    request(b, y + 34, "POST /thirdpartyRequests/transactions", **R)
    event_pair(b, y + 12, "ThirdpartyTransactionRequestReceived", y + 66, "ThirdpartyTransactionRequestAccepted",
               **E)
    getpi(b, gp_x, plm_x - 25, y + 44)


# ---------------------------------------------------------------- bad party lookup
n = "ML2RA_3PaT-ucTransactReqFail-BadPartyLookup_Mar22-b"
if want(n):
    b = Board(1833, 293, "Third Party Transaction Request Failed - Bad Party Lookup")
    b.banner(535, 8, 698, 62, "Third Party Transaction Request Failed - Bad Party Lookup", size=24)
    get_parties_block(b, 172, 610, 548, 133, err=True)
    b.save(P(n))

# ---------------------------------------------------------------- bad transaction request
n = "ML2RA_3PaT-ucTransactReqFail-BadTransactReq_Mar22-b"
if want(n):
    b = Board(1833, 813, "Third Party Transaction Request Failed - Bad Transaction Request")
    b.banner(467, 5, 822, 62, "Third Party Transaction Request Failed - Bad Transaction Request", size=24)
    get_parties_block(b, 159, 604, 548, 133, ux=30, px=276)
    R = dict(x1=400, x2=713)
    E = dict(x1=850, x2=1165)
    kw = dict(nx=539, api=714, left=390)
    txn_request_block(b, 349, R, E, kw, 1337, 1680, 1181, 715, 490, 490, ux=30, px=276)
    plm_cfg(b, 1684, 590, w=124, h=204)
    pisp(b, 276, 493, w=91, h=184, label="", dark=True)
    b.text(321, 512, ["DFSP", "Payee"], size=8, fill="#fff", lh=21)
    b.note(281, 553, 81, 36, "Check for valid agreement", size=8, bullets=False)
    b.sticky(286, 615, 126, 22, "valid agreement not found", fill=RED, size=8)
    callback(b, 494, "POST /thirdpartyRequests/transactions", **kw)
    b.arrow([(390, 641), (703, 641)], ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], size=14, color=ERR,
            lcolor=ERR, lxy=(545, 617))
    two_line_event(b, 858, 1171, 653, ["UpdateThirdpartyTransaction", "RequestErrorReceived"], err=True)
    two_line_event(b, 862, 1171, 718, ["UpdateThirdpartyTransaction", "RequestErrorAccepted"], err=True, back=True)
    getpi(b, 1327, 1642, 665)
    user(b, 30, 740)
    pisp(b, 276, 694, w=91, h=95)
    callback(b, 703, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], err=True, **kw)
    side_msg(b, 258, 80, 726, ["try again, or maybe", "relink accounts"])
    b.save(P(n))


def txn_front(b, dy=0, upto="auth", put_auth=True, quote_end=True, tp_h=493):
    """Shared opening of the 'Third Party Transaction Request ...' boards (rejectedByUser frame)."""
    Y = lambda y: y + dy
    R = dict(x1=405, x2=718)
    E = dict(x1=856, x2=1168)
    kw = dict(nx=544, api=719, left=395)
    get_parties_block(b, Y(170), 608, 549, 133)
    user(b, 36, Y(400))
    pisp(b, 281, Y(361), w=91, h=95)
    side_msg(b, 86, 263, Y(386), "confirm payee")
    col(b, 720, Y(330), 124, 515, "Third Party API BC")
    col(b, 1185, Y(330), 144, tp_h, ["3rd party initiated payments", "BC"])
    b.note(1201, Y(388), 111, 50, "no state kept\npass it back to the requester", size=8, bullets=False)
    plm_cfg(b, 1683, Y(330), w=124, h=193)
    plm_cfg(b, 1681, Y(601), w=124, h=195)
    request(b, Y(397), "POST /thirdpartyRequests/transactions", **R)
    event_pair(b, Y(372), "ThirdpartyTransactionRequestReceived", Y(426), "ThirdpartyTransactionRequestAccepted", **E)
    getpi(b, 1340, 1655, Y(403))
    pisp(b, 281, Y(505), w=91, h=183, label="", dark=True)
    b.text(326, Y(522), ["DFSP", "Payee"], size=8, fill="#fff", lh=21)
    b.note(287, Y(559), 79, 74, "Check for valid agreement\n\nCreate transaction ID", size=8, bullets=False)
    callback(b, Y(505), "POST /thirdpartyRequests/transactions", **kw)
    b.arrow([(396, Y(652)), (708, Y(652))], "PUT /thirdpartyRequests/transactions/{ID}", size=14)
    two_line_event(b, 864, 1177, Y(663), ["UpdateThirdpartyTransaction", "RequestReceived"])
    two_line_event(b, 864, 1177, Y(729), ["UpdateThirdpartyTransaction", "RequestAccepted"], back=True)
    getpi(b, 1332, 1645, Y(676))
    pisp(b, 281, Y(705), w=91, h=95)
    callback(b, Y(714), ["PUT /thirdpartyRequests", "/transactions/{ID}"], **kw)
    # quote
    pisp(b, 281, Y(877), w=91, h=421 if upto == "auth" else 370, label=["DFSP", "Account Holder"], dark=True)
    side_msg(b, 390, 630, Y(915), "initiate quote")
    ref_flow(b, 630, Y(868), 529, 97, ["FSPIOP Agreement/Quotation Flow", "(reference)"], size=24)
    if quote_end:
        side_msg(b, 613, 398, Y(1051), ["PUT /quotes/{ID}", "Callback"])
        ref_flow(b, 630, Y(1001), 529, 97, ["End of quotes process", "(reference)"], size=24)
    if upto != "auth":
        return
    col(b, 720, Y(1170), 124, 711, "Third Party API BC")
    col(b, 1187, Y(1170), 144, 715, ["3rd party initiated payments", "BC"])
    b.note(1205, Y(1366), 105, 50, "no state kept\npass it back to the requester", size=8, bullets=False)
    for y in (1170, 1445, 1660):
        plm_cfg(b, 1683, Y(y), w=124, h=195)
    request(b, Y(1238), "POST /thirdpartyRequests/authorizations", **R)
    event_pair(b, Y(1214), "ThirdpartyAuthRequestReceived", Y(1268), "ThirdpartyAuthRequestAccepted", **E)
    getpi(b, 1340, 1655, Y(1244))
    user(b, 41, Y(1440))
    b.arrow([(259, Y(1310)), (91, Y(1404))])
    b.text(185, Y(1360), ["Ask user to", "agree to terms", "and sign challenge"], size=14, angle=-30, lh=19)
    pisp(b, 282, Y(1350), w=91, h=184)
    callback(b, Y(1347), ["POST /thirdpartyRequests", "/authorizations"], **kw)
    if put_auth:
        b.arrow([(396, Y(1494)), (708, Y(1494))], ["PUT /thirdpartyRequests", "/authorizations/{ID}"], size=14,
                lxy=(549, Y(1470)))
    event_pair(b, Y(1489), "UpdateThirdpartyAuthRequestReceived", Y(1563), "UpdateThirdpartyAuthRequestAccepted", **E)
    getpi(b, 1340, 1655, Y(1519))
    callback(b, Y(1556), ["PUT /thirdpartyRequests", "/authorizations/{ID}"], **kw)
    return R, E, kw


TXN = "Third Party Transaction Request "

# ---------------------------------------------------------------- downstream FSPIOP failure
n = "ML2RA_3PaT-ucTransactReqFail-DownStreamFspiopFail_Mar22-b-P1-2"
if want(n):
    b = Board(1835, 1365, TXN + "Failed - Downstream FSPIOP Failure")
    b.banner(533, 8, 810, 62, TXN + "Failed - Downstream FSPIOP Failure", size=24)
    txn_front(b, dy=-39, upto="quote", quote_end=False, tp_h=1070)
    b.arrow([(613, 1013), (398, 1013)], ["PUT /quotes/{ID}/error", "Callback"], size=14, color=ERR, lcolor=ERR,
            lxy=(500, 990))
    ref_flow(b, 630, 962, 529, 133, ["End of quotes process - failed (for some", "reason)", "(reference)"], size=24,
             fill=RED)
    col(b, 727, 1130, 124, 230, "Third Party API BC")
    plm_cfg(b, 1677, 1141, w=124, h=195)
    request(b, 1160, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], resp="200", x1=405, x2=718, err=True)
    two_line_event(b, 862, 1175, 1226, ["UpdateThirdpartyTransaction", "RequestErrorReceived"], err=True)
    two_line_event(b, 858, 1171, 1300, ["UpdateThirdpartyTransaction", "RequestErrorAccepted"], err=True, back=True)
    getpi(b, 1340, 1655, 1216)
    user(b, 34, 1282)
    pisp(b, 281, 1225, w=91, h=107)
    callback(b, 1231, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], nx=542, api=717, left=393, err=True)
    side_msg(b, 226, 88, 1274, ["Transaction", "failed"])
    b.save(P(n))

# ---------------------------------------------------------------- rejected by user
n = "ML2RA_3PaT-ucTransactReqFail-rejectedByUser_Mar22-a-P1-3"
if want(n):
    b = Board(1830, 1890, TXN + "Rejected By User")
    b.banner(571, 3, 623, 62, TXN + "Rejected By User", size=24)
    R, E, kw = txn_front(b, tp_h=493)
    b.sticky(653, 1442, 126, 50, "request body contains \"responseType\": \"REJECTED\"", fill=GREEN, size=8)
    side_msg(b, 91, 262, 1489, ["I don't want", "to proceed"])
    pisp(b, 281, 1568, w=91, h=199, label="", dark=True)
    b.text(326, 1581, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.sticky(211, 1606, 126, 34, "User has rejected. Don't proceed with tx.", fill=GREEN, size=8)
    b.note(295, 1655, 64, 50, "Verify Signed Challenge", size=8, bullets=False)
    b.sticky(653, 1650, 126, 48, "request body contains \"transactionRequestState\": \"REJECTED\"", fill=GREEN,
             size=8)
    request(b, 1720, "PATCH /thirdpartyRequests/transactions/{ID}", resp="200", **R)
    two_line_event(b, 852, 1165, 1738, ["NotifyThirdpartyTransaction", "CompleteReceived"])
    two_line_event(b, 848, 1161, 1811, ["NotifyThirdpartyTransaction", "CompleteAccepted"], back=True)
    getpi(b, 1340, 1655, 1734)
    pisp(b, 281, 1778, w=91, h=107)
    callback(b, 1781, ["PATCH /thirdpartyRequests", "/transactions/{ID}"], **kw)
    b.save(P(n))

# ---------------------------------------------------------------- DFSP timeout
n = "ML2RA_3PaT-ucTransactReqFail-dfspTimeout_Mar22-a-P1-3"
if want(n):
    b = Board(1830, 1899, TXN + "Failed - DFSP Timeout")
    b.banner(578, 6, 675, 62, TXN + "Failed - DFSP Timeout", size=24)
    R, E, kw = txn_front(b, put_auth=False, tp_h=493)
    b.sticky(75, 1446, 80, 36, "User is having lunch", fill=RED, size=8)
    pisp(b, 281, 1573, w=91, h=199, label="", dark=True)
    b.text(326, 1586, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.sticky(187, 1611, 80, 50, "DFSP timeout waiting for authorization", fill=RED, size=8)
    request(b, 1717, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], resp="200", err=True, **R)
    two_line_event(b, 852, 1165, 1783, ["UpdateThirdpartyTransaction", "RequestErrorReceived"], err=True)
    two_line_event(b, 848, 1161, 1857, ["UpdateThirdpartyTransaction", "RequestErrorAccepted"], err=True, back=True)
    getpi(b, 1340, 1655, 1774)
    user(b, 41, 1835)
    pisp(b, 281, 1782, w=91, h=107)
    callback(b, 1787, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], err=True, **kw)
    side_msg(b, 217, 80, 1832, ["Transaction", "failed"])
    b.save(P(n))

# ---------------------------------------------------------------- authorization invalid
n = "ML2RA_3PaT-ucTransactReqFail-AuthInvalid_Mar22-a-P1-3"
if want(n):
    b = Board(1830, 2349, TXN + "Failed - Authorization Was Invalid")
    b.banner(489, 7, 788, 62, TXN + "Failed - Authorization Was Invalid", size=24)
    R, E, kw = txn_front(b, tp_h=493)
    side_msg(b, 90, 260, 1481, ["Response has", "signed challenge"])
    pisp(b, 281, 1561, w=91, h=198, label="", dark=True)
    b.text(326, 1574, ["DFSP", "Account Holder"], size=8, fill="#fff", lh=10)
    b.note(287, 1651, 79, 36, "Verify Signed Challenge", size=8, bullets=False)
    request(b, 1712, "POST /thirdpartyRequests/verifications", resp="200", **R)
    event_pair(b, 1682, "VerifyThirdpartyAuthRequestReceived", 1756, "VerifyThirdpartyAuthRequestReceived", **E)
    getpi(b, 1340, 1655, 1726)
    b.node(281, 1781, 91, 226, ["Authentication /", "Authorization"], fill="#fff9c4", size=7, ty=8, r=16)
    b.note(287, 1816, 79, 60, "Lookup the credential for this verification", size=8, bullets=False)
    b.note(290, 1910, 73, 50, "Signed challenge was invalid", size=8, bullets=False, fill=RED, color="#fff")
    callback(b, 1775, ["POST /thirdpartyRequests", "/verifications"], **kw)
    request(b, 1931, ["PUT /thirdpartyRequests", "/verifications/{ID}/error"], resp="200", **R)
    two_line_event(b, 860, 1172, 1964, ["VerifyThirdpartyAuth", "ResponseErrorReceived"])
    two_line_event(b, 856, 1168, 2037, ["VerifyThirdpartyAuth", "ResponseErrorAccepted"], back=True)
    getpi(b, 1340, 1655, 1994)
    plm_cfg(b, 1683, 1923, w=124, h=195)
    plm_cfg(b, 1683, 2153, w=124, h=190)
    pisp(b, 281, 2030, w=91, h=188, label=["DFSP", "Account Holder"], dark=True)
    callback(b, 2023, ["PUT /thirdpartyRequests", "/verifications/{ID}/error"], err=True, **kw)
    request(b, 2169, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], resp="200", err=True, **R)
    two_line_event(b, 860, 1172, 2235, ["UpdateThirdpartyTransaction", "RequestErrorReceived"], err=True)
    two_line_event(b, 856, 1168, 2309, ["UpdateThirdpartyTransaction", "RequestErrorAccepted"], err=True, back=True)
    getpi(b, 1340, 1655, 2225)
    user(b, 34, 2281)
    pisp(b, 281, 2235, w=91, h=107)
    callback(b, 2247, ["PUT /thirdpartyRequests", "/transactions/{ID}/error"], err=True, **kw)
    side_msg(b, 226, 90, 2281, ["Transaction", "failed"])
    b.save(P(n))
