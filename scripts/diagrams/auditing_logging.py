"""Redrawn diagrams for the auditing and logging bounded contexts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

PA, want = spec("docs/technical/reference-architecture/boundedContexts/auditing/assets")
PL, _ = spec("docs/technical/reference-architecture/boundedContexts/logging/assets")
LIGHT = "#fff9c4"


def hnote(b, x, y, w, h, head, items, size=11):
    """Grey note with a plain heading line followed by indented bullets."""
    b.rect(x, y, w, h, fill=GREY)
    b.text(x + 6, y + 13, head, size=size, anchor="start")
    b.note(x + 10, y + 20, w - 10, h - 20, items, size=size, fill="none")


def big(b, x, y, w, h, title, fill=YELLOW, size=19):
    b.node(x, y, w, h, title, fill=fill, size=size, ty=12, r=30)


n = "ML2RA_Audit_bcFunctionalOverview_Mar22_1450"
if want(n):
    b = Board(1450, 675, "Functional/Component Overview")
    b.banner(226, 6, 552, 63, "Functional/Component Overview", size=24)
    big(b, 9, 133, 202, 167, "Security BC")
    b.note(63, 202, 92, 30, "KMS services", size=12, bullets=False)
    big(b, 432, 133, 202, 167, "Auditing BC")
    b.node(871, 155, 161, 124, ["Append only store", "(e.g. ElasticSearch)"], fill=MID, ty="mid", size=10,
           weight="normal", r=24)
    big(b, 358, 485, 224, 90, "Client BC")
    b.note(403, 513, 134, 48, ["Create Audits", "Query Audits"], size=12)
    big(b, 720, 496, 258, 75, "Operational API")
    b.text(849, 553, "(audit specific endpoint)", size=18)
    b.actor(985, 634, None, w=94, h=80)
    b.arrow([(432, 217), (212, 217)])
    b.text(316, 207, ["FetchPublicKeys /", "GetPublicKey", "(caching supported)"], size=11, lh=18)
    b.arrow([(634, 217), (870, 217)], "Store Audits", size=11, lpos="above")
    b.path("M470,485 C470,450 480,420 500,400 C520,370 530,340 533,302", dotted=True)
    b.text(440, 387, ["Events", "or", "Direct requests"], size=14, anchor="start", valign="top", lh=21)
    b.path("M533,302 C540,350 600,380 650,410 C700,440 680,520 718,533")
    b.text(640, 403, "Audit", size=13, halo=True)
    b.path("M849,571 C850,630 880,640 936,640")
    b.save(PA(n))

n = "ML2RA_Audit_ucAuditingBCStartup_Mar22_1450"
if want(n):
    b = Board(1450, 249, "Auditing BC Startup")
    b.banner(194, 7, 552, 63, "Auditing BC Startup", size=24)
    big(b, 453, 110, 160, 131, "Auditing BC", fill=LIGHT)
    b.rect(475, 159, 118, 58, fill=GREY)
    b.text(481, 172, ["Startup, intervals or", "events:"], size=11, anchor="start", lh=14)
    b.text(493, 204, "•  Get all pub keys", size=11, anchor="start")
    big(b, 865, 110, 160, 128, "Security BC", fill=LIGHT)
    b.note(887, 154, 118, 43, "Key Management Services", size=11, bullets=False)
    b.node(1189, 133, 143, 85, ["External Key Store", "or", "Key management"], fill=MID, ty="mid", size=10,
           weight="normal", r=18)
    b.arrow([(619, 178), (857, 178)], "Get All BC's Pub Keys", size=14)
    b.arrow([(1027, 176), (1187, 176)], "get keys", size=14)
    b.save(PA(n))


def security_kms(b, x, y, w=160, h=126):
    big(b, x, y, w, h, "Security BC", fill=LIGHT)
    hnote(b, x + 22, y + 28, 118, 88, "KMS Service", ["Fetch public keys", "Validate key-request"], size=11)


n = "ML2RA_Audit_ucSyncRPCAudit_Mar22_1450"
if want(n):
    b = Board(1450, 467, "Sync/RPC Audit")
    b.banner(214, 8, 552, 63, "Sync/RPC Audit", size=24)
    security_kms(b, 455, 113)
    big(b, 455, 280, 160, 177, "Auditing BC", fill=LIGHT)
    b.note(477, 323, 118, 123, ["Validate Audit", "Persist audit entry", "Validate BC Signature",
                                "Add own signature"], size=11)
    b.node(34, 284, 160, 176, "Bounded Context A", size=12, ty=12, r=30)
    b.note(46, 335, 140, 73, ["Something audit worthy happened", "Send RPC audit call", "Locally sign Audit"],
           size=11)
    b.node(889, 306, 161, 124, ["Append only store", "", "Maybe an ElasticSearch", "store?"], fill=MID, size=10,
           ty=8, r=24, weight="normal")
    b.arrow([(209, 362), (430, 362)], ["Create Audit Entry", "(or batch of entries)"], size=14, lxy=(313, 362))
    b.path("M618,344 C700,340 710,300 710,250 C710,180 680,150 618,150")
    b.text(705, 243, ["GetPublicKey", "(caching supported)"], size=14, lh=20)
    b.arrow([(618, 409), (887, 408)])
    b.save(PA(n))

n = "ML2RA_Audit_ucEventBasedAudit_Mar22_1450"
if want(n):
    b = Board(1450, 521, "Event Based Audit")
    b.banner(216, 6, 552, 63, "Event Based Audit", size=24)
    security_kms(b, 472, 84, h=137)
    big(b, 472, 237, 160, 278, "Auditing BC", fill=LIGHT)
    b.note(494, 282, 118, 117, ["Validate Audit", "Persist audit entry", "Validate BC Signature",
                                "Add own signature"], size=11)
    b.note(494, 409, 118, 89, "Event listener that is Persisting audit entries\n(and signing and encrypted if needed)",
           size=11, bullets=False)
    b.node(4, 251, 225, 248, "Bounded Context A", size=12, ty=12, r=34)
    b.note(12, 299, 157, 57, ["Component X publishes event, signaling that something happened"], size=11)
    b.note(33, 371, 151, 27, ["Locally sign Audit"], size=11)
    b.note(52, 412, 163, 72, ["Component Y (local audit handler) consumes that event and publishes an audit event"],
           size=11)
    b.node(889, 338, 161, 124, ["Append only store", "", "Maybe an ElasticSearch", "store?"], fill=MID, size=10,
           ty=8, r=24, weight="normal")
    b.arrow([(235, 373), (455, 373)], ["Create Audit Entry", "(or batch of entries)"], size=14, dotted=True,
            lxy=(350, 372))
    b.path("M635,402 C720,400 730,350 730,290 C730,200 700,155 632,153")
    b.text(729, 274, ["Get Public Key", "(caching supported)"], size=14, lh=20)
    b.arrow([(635, 426), (887, 428)])
    b.save(PA(n))

n = "ML2RA_Logging_ucEventBasedLogging_Apr22-b-1450"
if want(n):
    b = Board(1450, 376, "Event Based Logging")
    b.banner(241, 6, 363, 63, "Event Based Logging", size=24)
    b.node(62, 141, 221, 227, "Bounded Context A", size=11, ty=12, r=40)
    b.node(556, 141, 221, 227, "Logging BC", fill=LIGHT, size=11, ty=12, r=40)
    b.note(597, 222, 140, 43, "Event listener that is Persisting log entries", size=11, bullets=False)
    b.node(991, 141, 134, 227, "ELK or equivalent", fill=MID, size=10, ty=12, r=24, weight="normal")
    b.arrow([(285, 254), (554, 254)], ["Log Entry Event", "(or batch of entries)"], size=14, dotted=True,
            lxy=(427, 254))
    b.arrow([(779, 254), (989, 254)])
    b.save(PL(n))
