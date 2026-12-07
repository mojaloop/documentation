"""Redrawn diagrams for docs/technical/reference-architecture/boundedContexts/accountLookupAndDiscovery/assets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import *

P, want = spec("docs/technical/reference-architecture/boundedContexts/accountLookupAndDiscovery/assets")


def oracle(b, x, y, w, h, size=7):
    b.node(x, y, w, h, ["Oracle(s)", "", "Could be external", "System(s)"], fill=MID, ty="mid", size=size,
           weight="normal", r=14)
    # ty=mid uses lh=1.8*size; acceptable for this small block


def ald_cache_note(b, x, y, w, h, size):
    b.note(x, y, w, h, ["This BC will subscribe partipant events and keep a minimum list of participant IDs and "
                        "enabled state (cache)"], size=size, bullets=False)


# ---------------------------------------------------------------- BC overview
n = "ML2RA_bc_accLookDiscvry_Apr22-b400"
if want(n):
    b = Board(1830, 599, "Account Lookup & Discovery BC - overview")
    b.node(406, 40, 202, 153, "Participant Lifecycle Management", size=12, ty=13, r=30)
    b.node(802, 19, 201, 153, "Account Lookup & Discovery BC", size=12, ty=13, r=30)
    for y in (7, 98):
        b.node(1112, y, 92, 84, ["Oracle(s)", "", "Could be", "external", "System(s)"], fill=MID, ty="mid", size=10,
               weight="normal", r=14)
    b.node(362, 378, 195, 71, "Notifications BC", size=12, ty=9, r=14)
    b.node(663, 378, 195, 71, "FSP Interop APIs BC", "(Transactional APIs)", size=12, ty=9, r=14)
    b.node(964, 389, 196, 65, "Operational API", ["/Admin (platform admin)", "/Oracles"], size=12, ty=9, r=14)
    b.node(553, 555, 103, 38, "DFSP", fill=MID, ty="mid", size=12, weight="normal", r=6)
    b.actor(1186, 550, None, w=106, h=97)
    b.path("M1005,87 C1050,85 1070,50 1110,49", dotted=True)
    b.path("M1005,104 C1050,106 1070,140 1110,140", dotted=True)
    b.path("M610,117 C700,105 730,96 800,95", dotted=True, start=True)
    b.path("M761,377 C765,320 800,290 830,270 C870,240 895,220 895,174", dotted=True, start=True)
    b.text(830, 272, "Events", size=15, angle=-35, halo=True)
    b.path("M1062,388 C1062,330 1000,300 980,280 C930,240 912,220 912,174")
    b.text(982, 280, "Http", size=15, angle=40, halo=True)
    b.path("M663,412 C620,400 610,320 541,318 C480,318 460,340 459,377", dotted=True)
    b.text(541, 317, "Events", size=15, halo=True)
    b.path("M459,450 C460,520 470,575 551,574")
    b.text(479, 534, ["Http", "Callback"], size=15, anchor="start", lh=22)
    b.text(449, 534, "", size=1)
    b.path("M657,573 C730,570 760,520 760,450")
    b.text(731, 537, ["Http", "Req"], size=15, lh=22)
    b.path("M657,574 C850,575 1062,575 1062,456")
    b.text(902, 569, "Http", size=15, halo=True)
    b.path("M1062,456 C1065,520 1090,555 1133,555")
    b.save(P(n))


# ---------------------------------------------------------------- associate / disassociate
def assoc(n, w, h, title, banner, verb, anchor, received, done, oracle_verb, fsp, ald, plmx, ys):
    b = Board(w, h, title)
    b.banner(*banner, title, size=44)
    dfsp(b, ys["dx"], ys["dy"], 145, ys["dh"], "Payer and Payee", size=12)
    b.node(fsp, 202 if ys["top"] else 200, 195, ys["colh"], "FSP Interop APIs BC", "(Transactional APIs)", size=12,
           ty=14, r=40)
    b.node(ald, 202 if ys["top"] else 200, 197, ys.get("aldh", ys["colh"]), "Account Lookup & Discovery BC", size=12, ty=14, r=40)
    b.node(plmx, 202 if ys["top"] else 200, 197, ys["colh"], "Participant Lifecycle Management",
           size=12, ty=14, r=40)
    ald_cache_note(b, ald, ys["cache"], 197, 66, 12)
    b.note(ald + 8, ys["val"], 168, 90, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)"],
           size=14)
    y = ys
    b.arrow([(y["dx"] + 200, y["post"]), (fsp - 25, y["post"])], f"{verb} /participants", size=24)
    b.link(y["dx"] + 202, y["post"] + 20, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=12)
    b.link(y["dx"] + 202, y["post"] + 37, f"api/documents/API%20Definition%20v1.1.html#{anchor}", size=12)
    b.arrow([(fsp + 220, y["recv"]), (ald - 40, y["recv"])], received, dotted=True, size=24)
    b.arrow([(ald + 200, y["gpi"]), (plmx - 5, y["gpi"])], "GetParticipantInfo", size=24)
    b.text((ald + plmx) / 2 + 100, y["gpi"] + 18, "(If not cached)", size=24)
    b.arrow([(ald + 20 + 200, y["orc"]), (ald + 450, y["orc"])], oracle_verb, size=24)
    b.arrow([(ald + 450, y["orc"] + 45), (ald + 220, y["orc"] + 45)])
    oracle(b, ald + 470, y["orc"] - 22, 115, 98, size=8)
    b.arrow([(ald - 18, y["done"]), (fsp + 205, y["done"])], done, dotted=True, size=24)
    b.arrow([(plmx - 30, y["q"]), (fsp + 205, y["q"])], start=True)
    b.text(fsp + 455, y["q"] + 14, "Query Participant Notification Callbacks URIs", size=17)
    nx = fsp - 273
    b.node(nx, y["nb"], 155, 152, "Notifications BC", size=12, ty=14, r=36)
    b.note(fsp + 22, y["nv"], 150, y["nvh"], ["Validate request structure", "Valid semantics of request"],
           size=y["nvs"])
    b.arrow([(fsp + 20, y["nr"]), (nx + 135, y["nr"])], "NotifyRequested", dotted=True, size=24,
            lxy=(nx + 215, y["nr"] - 22))
    b.arrow([(nx + 128, y["nrep"]), (fsp + 20, y["nrep"])], "NotifyReport", dotted=True, size=24,
            lxy=(nx + 196, y["nrep"] - 22))
    b.arrow([(nx - 5, y["put"]), (y["dx"] + 185, y["put"])], ["PUT /participants", "Callback"], size=24,
            lxy=(nx - 100, y["put"] - 40))
    return b


if want("aldPartyParticipantAssoc_20220919"):
    b = assoc("aldPartyParticipantAssoc_20220919", 2576, 717, "Party / Participant Associate", (1075, 27, 557, 99),
              "POST", "6233-post-participantstypeid", "ParticipantAssociationRequestReceived",
              "ParticipantAssociationCreated", "Post", 684, 1441, 2320,
              dict(dx=28, dy=301, dh=311, top=True, colh=473, aldh=405, cache=274, val=397, post=363, recv=372, gpi=416,
                   orc=512, done=539, q=624, nb=501, nv=523, nvh=140, nvs=14, nr=553, nrep=632, put=600))
    b.note(1694, 202, 169, 109, ["Get rules from platform config cross-cutting concern for all config and rules"],
           size=14, fill=GREEN)
    b.note(2058, 491, 200, 116, "This call should query the oracle about the possibility of being notified of "
           "changes so we can cache on our side. Or, if we can cache lookup responses and for how long.\nThis could "
           "also be a configuration", size=12, bullets=False)
    b.save(P("aldPartyParticipantAssoc_20220919"))

if want("aldPartyParticipantDisassoc_20220919"):
    b = assoc("aldPartyParticipantDisassoc_20220919", 2576, 643, "Party / Participant Disassociate",
              (1033, 52, 608, 99), "DELETE", "6234-delete-participantstypeid", "ParticipantDisassociateRequestReceived",
              "ParticipantAssociationRemoved", "Delete", 671, 1424, 2353,
              dict(dx=17, dy=240, dh=309, top=False, colh=410, cache=260, val=335, post=301, recv=310, gpi=353,
                   orc=486, done=490, q=571, nb=439, nv=481, nvh=80, nvs=13, nr=490, nrep=572, put=537))
    b.save(P("aldPartyParticipantDisassoc_20220919"))

# ---------------------------------------------------------------- get participant
n = "aldGetParticipant_20210825"
if want(n):
    b = Board(1827, 424, "Get Participant")
    b.banner(823, 5, 227, 70, "Get Participant", size=28)
    dfsp(b, 3, 151, 103, 222, "Payer and Payee", size=8)
    fsp_col(b, 474, 120, 295, w=139, size=8)
    b.node(1014, 124, 141, 295, "Account Lookup & Discovery BC", size=8, ty=10, r=26)
    b.node(1682, 124, 140, 295, "Participant Lifecycle Management", size=8, ty=10, r=26)
    b.node(276, 293, 111, 110, "Notifications BC", size=8, ty=8, r=20)
    ald_cache_note(b, 1124, 151, 142, 47, 8)
    b.note(1019, 220, 120, 63, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)"], size=9)
    s = 17
    b.arrow([(146, 195), (454, 195)], "GET /participants", size=s)
    b.link(151, 212, "https://docs.mojaloop.io/mojaloop-specification/fspiop-", size=8)
    b.link(151, 224, "api/documents/API%20Definition%20v1.1.html#6231-get-participantstypeid", size=8)
    b.arrow([(628, 201), (983, 201)], "ParticipantQueryReceived", dotted=True, size=s)
    b.arrow([(1158, 233), (1636, 233)], "GetParticipantInfo", size=s)
    b.text(1390, 245, "(If not cached)", size=17)
    b.arrow([(1170, 327), (1335, 327)], "Get", size=s)
    b.arrow([(1331, 351), (1167, 351)])
    b.node(1348, 286, 83, 70, ["Oracle(s)", "Could be external System(s)"], fill=MID, ty="mid", size=6,
           weight="normal", r=12)
    b.arrow([(982, 331), (616, 331)], "ParticipantQueryResponse", dotted=True, size=s)
    b.arrow([(1636, 388), (380, 388)], start=False)
    b.text(788, 398, "Query Participant Notification Callbacks URIs", size=13)
    b.arrow([(473, 330), (372, 330)], "NotifyRequested", dotted=True, size=s, lxy=(422, 316))
    b.arrow([(273, 364), (135, 364)], ["PUT /participants", "Callback"], size=s, lxy=(205, 337))
    b.arrow([(368, 388), (473, 388)], "NotifyReport", dotted=True, size=s, lxy=(416, 372))
    b.save(P(n))

# ---------------------------------------------------------------- get party
n = "aldGetParty_20210825"
if want(n):
    b = Board(1812, 630, "Get Party")
    b.banner(852, 2, 154, 70, "Get Party", size=28)
    dfsp(b, 2, 119, 103, 91, "Payer", dark=True, size=8)
    dfsp(b, 2, 269, 103, 141, "Payee", size=8)
    dfsp(b, 2, 466, 103, 89, "Payer", dark=True, size=8)
    fsp_col(b, 470, 90, 536, w=137, size=8)
    b.node(1006, 90, 140, 536, "Account Lookup & Discovery BC", size=8, ty=10, r=26)
    b.node(1668, 83, 140, 532, "Participant Lifecycle Management", size=8, ty=10, r=26)
    b.node(261, 249, 110, 106, "Notifications BC", size=8, ty=8, r=20)
    b.node(251, 454, 110, 107, "Notifications BC", size=8, ty=8, r=20)
    s = 17
    b.arrow([(140, 182), (447, 182)], "GET /parties", size=s)
    b.arrow([(615, 192), (985, 192)], "PartyQueryReceived", dotted=True, size=s, lxy=(711, 177))
    b.note(1015, 178, 121, 89, ["Validate FSP", "Validate valid Oracle for party ID type and (?currency)",
                                "Maybe cache the GET request"], size=9)
    b.arrow([(1153, 203), (1318, 203)], "Get", size=s)
    b.arrow([(1318, 258), (1153, 258)])
    b.node(1327, 195, 83, 70, ["Oracle(s)", "Could be external System(s)"], fill=MID, ty="mid", size=6,
           weight="normal", r=12)
    b.arrow([(985, 258), (618, 258)], "PartyInfoRequested", dotted=True, size=s, lxy=(882, 243))
    b.arrow([(1648, 277), (618, 277)], start=True)
    b.text(1376, 288, "Query Participant Notification Callbacks URIs", size=13, anchor="start")
    b.text(1376, 306, "(cacheable)", size=13, anchor="start")
    b.arrow([(470, 300), (357, 300)], "NotifyRequested", dotted=True, size=s, lxy=(402, 286))
    b.arrow([(257, 300), (120, 300)], "GET /parties", size=s, lxy=(195, 286))
    b.arrow([(352, 341), (470, 341)], "NotifyReport", dotted=True, size=s, lxy=(400, 326))
    b.arrow([(124, 392), (440, 392)], "PUT /parties", size=s, lxy=(182, 377))
    b.arrow([(620, 418), (977, 418)], "PartyInfoAvailable", dotted=True, size=s, lxy=(694, 402))
    b.note(1009, 412, 120, 49, ["Check cached GET request, if ok respond with PUT"], size=9)
    b.arrow([(977, 461), (622, 461)], "PartyQueryResponse", dotted=True, size=s, lxy=(886, 446))
    b.arrow([(462, 490), (346, 490)], "NotifyRequested", dotted=True, size=s, lxy=(404, 476))
    b.arrow([(247, 506), (112, 506)], ["PUT /parties", "Callback"], size=s, lxy=(186, 479))
    b.arrow([(341, 547), (462, 547)], "NotifyReport", dotted=True, size=s, lxy=(390, 532))
    b.arrow([(1652, 523), (620, 523)], start=True)
    b.text(696, 494, "Query Participant Notification Callbacks URIs", size=13, anchor="start")
    b.text(696, 511, "(cacheable)", size=13, anchor="start")
    b.save(P(n))
