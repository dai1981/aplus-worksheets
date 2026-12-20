# -*- coding: utf-8 -*-
"""
Panneaux pour le code de la route (drv.py fr), dessinés dans un carré de 100 x 100.
Familles de l’instruction interministérielle sur la signalisation routière : danger (A), intersection et priorité (AB),
prescription (B), indication (C) et localisation (E). Circulation à droite, giratoire dans le sens inverse des aiguilles d’une montre.
  SIGNS[key] : group, nr (code du panneau), name, meaning, action.
  sign(key), one(key), board([keys]) comme dans de_drv_signs.
"""
import uk_drv_signs as UK
import de_drv_signs as DE
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, person, car, light

RED, BLU, BLK, WHT, YEL = UK.RED, UK.BLU, UK.BLK, UK.WHT, UK.YEL
ring, blue, tri = UK.ring, UK.blue, UK.tri
GRY = "#555"

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def mirror(g):
    return "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % g


def ytri(inner=""):
    """panneau temporaire : triangle à fond jaune"""
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 22), (83, 81), (17, 81)], YEL) + inner


def agglo(end=False):
    g = rect(4, 22, 92, 56, WHT, RED, 6, 4) + T(50, 55, "MONTVAL", 17)
    if end:
        g += path("M12 72L88 28", RED, 6)
    return g


def end_priority():
    return DE.priority_road() + poly([(20, 70), (70, 20), (80, 30), (30, 80)], BLK)


def one_way():
    return DE.square() + arrow("M50 84V36", (50, 18), -90, 14, 26, WHT)


def end_speed(v):
    return (circ(50, 50, 47, WHT, GRY, 1.5) + T(50, 63, str(v), 36, "#777")
            + "".join(path("M%d %dL%d %d" % (x1, y1, x2, y2), "#333", 2) for x1, y1, x2, y2 in [(20, 76, 76, 20), (25, 81, 81, 25), (15, 71, 71, 15)]))


def meeting():
    return (rect(4, 6, 92, 88, WHT, GRY, 1.5, 6) + rect(14, 12, 72, 54, BLU, r=3) + person(30, 22, 0.7, WHT) + car(48, 38, 0.6, WHT, BLU)
            + T(50, 77, "ZONE DE", 11) + T(50, 90, "RENCONTRE", 11))


def round_tri():
    return tri(UK.circ_arrows(BLK, 50, 58, 13, False, 4, 9))


# ---------------------------------------------------------------- danger (A)
S("autres-dangers", "danger", "A14", "Autres dangers", "un danger qui n’a pas de panneau particulier ; un panonceau peut préciser sa nature",
  "Ralentir et rechercher le danger annoncé.", uk("other-danger"))
S("virage-droite", "danger", "A1a", "Virage à droite", "un virage à droite approche", "Ralentir avant le virage.", uk("bend-right"))
S("succession-virages", "danger", "A1d", "Succession de virages dont le premier est à gauche", "plusieurs virages se suivent, le premier vers la gauche",
  "Ralentir assez tôt et garder sa droite.", uk("double-bend"))
S("cassis", "danger", "A2a", "Cassis ou dos-d’âne", "la chaussée présente une bosse ou un creux", "Ralentir pour ne pas perdre le contrôle du véhicule.", uk("uneven-road"))
S("chaussee-retrecie", "danger", "A3", "Chaussée rétrécie", "la chaussée devient plus étroite", "Ralentir et faire attention aux véhicules venant en face.", uk("road-narrows"))
S("chaussee-glissante", "danger", "A4", "Chaussée particulièrement glissante", "la chaussée peut être glissante, surtout par temps de pluie",
  "Ralentir et éviter les freinages et les coups de volant brusques.", uk("slippery-road"))
S("pn-barrieres", "danger", "A7", "Passage à niveau muni de barrières", "un passage à niveau avec barrières ou demi-barrières approche",
  "Ralentir et surveiller les barrières et les feux rouges clignotants.", uk("level-crossing-barrier"))
S("pn-sans-barriere", "danger", "A8", "Passage à niveau sans barrière ni demi-barrière", "un passage à niveau sans barrière approche",
  "Ralentir et regarder des deux côtés avant de traverser la voie ferrée.", uk("level-crossing-no-barrier"))
S("enfants", "danger", "A13a", "Endroit fréquenté par les enfants", "des enfants peuvent traverser, par exemple près d’une école",
  "Ralentir et être prêt à freiner.", uk("children"))
S("pietons", "danger", "A13b", "Passage pour piétons", "un passage pour piétons approche", "Ralentir et laisser traverser les piétons.", uk("pedestrians"))
S("animaux-sauvages", "danger", "A15b", "Passage d’animaux sauvages", "des animaux sauvages peuvent traverser, surtout à l’aube et au crépuscule",
  "Ralentir et surveiller les bas-côtés.", de("wildwechsel"))
S("descente", "danger", "A15c", "Descente dangereuse", "une forte descente approche", "Rétrograder avant la descente et utiliser le frein moteur.", uk("steep-hill-down"))
S("feux", "danger", "A17", "Annonce de feux tricolores", "des feux tricolores approchent", "Ralentir et être prêt à s’arrêter.", uk("traffic-signals"))
S("cyclistes", "danger", "A21", "Débouché de cyclistes venant de droite ou de gauche", "des cyclistes peuvent traverser ou déboucher sur la route",
  "Surveiller les cyclistes et leur laisser de la place.", uk("cycle-route"))
S("travaux", "danger", "AK5", "Travaux", "des travaux sont en cours sur la route ; ce panneau temporaire a un fond jaune",
  "Ralentir et faire attention aux ouvriers et aux engins.", lambda: ytri(UK.digger(40, 40)))
S("croix-st-andre", "danger", "G1", "Croix de Saint-André", "position d’un passage à niveau sans barrière ; les trains sont prioritaires",
  "S’arrêter si un train approche et ne traverser qu’une fois la voie libre.", DE.andreas)

# ---------------------------------------------------------------- intersection et priorité (AB)
S("priorite-droite", "intersection", "AB1", "Intersection où vous devez céder le passage aux véhicules venant de droite",
  "à la prochaine intersection, la priorité à droite s’applique", "Ralentir et laisser passer les véhicules venant de droite.", DE.x102)
S("intersection-prioritaire", "intersection", "AB2", "Intersection avec une route dont les usagers doivent vous céder le passage",
  "tu es prioritaire à la prochaine intersection seulement", "Continuer avec prudence ; la priorité ne vaut que pour cette intersection.", DE.bar301)
S("cedez", "intersection", "AB3a", "Cédez le passage à l’intersection", "tu dois céder le passage aux véhicules de la route que tu vas croiser",
  "Ralentir, s’arrêter si nécessaire et céder le passage.", DE.give_way)
S("stop", "intersection", "AB4", "Arrêt à l’intersection (stop)", "tu dois marquer l’arrêt à la ligne et céder le passage",
  "Marquer un arrêt complet à la ligne d’effet, puis céder le passage.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("route-prioritaire", "intersection", "AB6", "Indication du caractère prioritaire d’une route",
  "tu circules sur une route prioritaire à toutes les intersections suivantes", "Continuer avec prudence jusqu’au panneau de fin.", DE.priority_road)
S("fin-prioritaire", "intersection", "AB7", "Fin du caractère prioritaire d’une route", "la route n’est plus prioritaire",
  "S’attendre de nouveau à la priorité à droite ou à d’autres panneaux.", end_priority)
S("giratoire", "intersection", "AB25", "Carrefour à sens giratoire", "un giratoire approche ; avec le cédez-le-passage, les véhicules sur l’anneau sont prioritaires",
  "Ralentir, céder le passage aux véhicules sur l’anneau et tourner dans le sens inverse des aiguilles d’une montre.", round_tri)

# ---------------------------------------------------------------- prescription (B)
S("circulation-interdite", "prescription", "B0", "Circulation interdite à tout véhicule dans les deux sens", "aucun véhicule ne peut circuler sur cette route",
  "Ne pas s’engager ; un cycliste peut pousser son vélo.", lambda: ring())
S("sens-interdit", "prescription", "B1", "Sens interdit à tout véhicule", "tu ne peux pas entrer dans cette rue dans ce sens",
  "Ne pas s’engager et prendre un autre itinéraire.", uk("no-entry"))
S("interdit-gauche", "prescription", "B2a", "Interdiction de tourner à gauche à la prochaine intersection", "tu ne peux pas tourner à gauche à la prochaine intersection",
  "Aller tout droit ou à droite.", uk("no-left-turn"))
S("demi-tour-interdit", "prescription", "B2c", "Interdiction de faire demi-tour sur la route suivie jusqu’à la prochaine intersection incluse",
  "tu ne peux pas faire demi-tour", "Ne pas faire demi-tour ; chercher un autre endroit autorisé.", uk("no-u-turn"))
S("depassement-interdit", "prescription", "B3", "Interdiction de dépasser", "tu ne peux pas dépasser les véhicules à moteur autres que les deux-roues sans side-car",
  "Rester derrière le véhicule qui précède jusqu’à la fin de l’interdiction.", de("ueberholverbot"))
S("pietons-interdits", "prescription", "B9a", "Accès interdit aux piétons", "les piétons ne peuvent pas passer", "Pour un piéton : prendre un autre chemin.",
  uk("no-pedestrians"))
S("cycles-interdits", "prescription", "B9b", "Accès interdit aux cycles", "les cyclistes ne peuvent pas circuler ici", "Pour un cycliste : pousser son vélo ou prendre un autre chemin.",
  uk("no-cycling"))
for v in (30, 50, 70, 80, 90, 110):
    S("vitesse-%d" % v, "prescription", "B14", "Limitation de vitesse à %d km/h" % v, "tu ne peux pas dépasser %d km/h" % v,
      "Ne pas rouler à plus de %d km/h et adapter encore sa vitesse aux conditions." % v, speed(v))
S("stationnement-interdit", "prescription", "B6a1", "Stationnement interdit", "le stationnement est interdit, mais l’arrêt est permis",
  "Ne pas stationner ; s’arrêter brièvement pour déposer quelqu’un reste permis.", uk("no-waiting"))
S("arret-interdit", "prescription", "B6d", "Arrêt et stationnement interdits", "l’arrêt et le stationnement sont interdits",
  "Ne pas s’arrêter, même pour laisser descendre un passager.", uk("no-stopping"))
S("tourner-droite", "prescription", "B21c1", "Obligation de tourner à droite à la prochaine intersection", "tu dois tourner à droite à la prochaine intersection",
  "Tourner à droite à la prochaine intersection.", lambda: mirror(uk("turn-left")()))
S("tout-droit", "prescription", "B21b", "Direction obligatoire à la prochaine intersection : tout droit", "tu dois aller tout droit à la prochaine intersection",
  "Continuer tout droit, sans tourner.", uk("ahead-only"))
S("contournement-droite", "prescription", "B21-1", "Contournement obligatoire par la droite", "tu dois passer à droite de l’obstacle ou de l’îlot",
  "Passer à droite du panneau.", lambda: mirror(uk("keep-left")()))
S("piste-cyclable", "prescription", "B22a", "Piste ou bande cyclable obligatoire", "cette voie est réservée aux cycles ; les cyclistes doivent l’emprunter",
  "Ne pas circuler ni stationner en voiture sur la piste cyclable.", de("radweg"))
S("fin-interdictions", "prescription", "B31", "Fin de toutes les interdictions signalées aux véhicules en mouvement",
  "toutes les interdictions signalées avant (vitesse, dépassement) prennent fin", "Appliquer de nouveau les règles générales, par exemple 80 km/h hors agglomération.",
  DE.end_all)
S("fin-70", "prescription", "B33", "Fin de limitation de vitesse (70 km/h)", "la limitation à 70 km/h prend fin",
  "Reprendre la vitesse maximale autorisée par les règles générales.", lambda: end_speed(70))
S("zone-30", "prescription", "B30", "Entrée d’une zone 30", "dans toute la zone, la vitesse est limitée à 30 km/h",
  "Ne pas dépasser 30 km/h dans toute la zone et faire attention aux piétons et aux cyclistes.", DE.zone30)
S("zone-rencontre", "prescription", "B52", "Entrée d’une zone de rencontre",
  "les piétons sont prioritaires et peuvent marcher sur la chaussée ; la vitesse est limitée à 20 km/h",
  "Rouler à 20 km/h au plus et laisser la priorité aux piétons.", meeting)

# ---------------------------------------------------------------- indication (C) et localisation (E)
S("parking", "indication", "C1a", "Lieu aménagé pour le stationnement", "un parking est aménagé ici", "Stationner ici en respectant les règles indiquées.", DE.p_sign)
S("sens-unique", "indication", "C12", "Circulation à sens unique", "la rue est à sens unique dans le sens de la flèche",
  "Circuler seulement dans le sens de la flèche.", one_way)
S("impasse", "indication", "C13a", "Impasse", "la route est sans issue", "Ne s’engager que si l’on va dans cette rue.", DE.dead_end)
S("passage-pietons", "indication", "C20a", "Passage pour piétons", "un passage pour piétons se trouve ici",
  "Ralentir et céder le passage aux piétons engagés ou qui manifestent l’intention de traverser.", DE.crossing350)
S("route-acces-reglemente", "indication", "C107", "Section de route à accès réglementé", "une route à accès réglementé (voie express) commence",
  "N’y circuler qu’avec un véhicule autorisé ; les piétons, cycles et cyclomoteurs sont interdits.", DE.kfz_road)
S("autoroute", "indication", "C207", "Début d’une section d’autoroute", "une autoroute commence", "Appliquer les règles de l’autoroute, par exemple 130 km/h au plus par temps sec.",
  uk("start-motorway"))
S("fin-autoroute", "indication", "C208", "Fin d’une section d’autoroute", "l’autoroute se termine", "Reprendre les règles de la route, avec des vitesses plus basses.",
  uk("end-motorway"))
S("agglomeration", "localisation", "EB10", "Entrée d’agglomération", "tu entres dans une agglomération ; la vitesse est limitée à 50 km/h",
  "Ralentir à 50 km/h au plus.", agglo)
S("fin-agglomeration", "localisation", "EB20", "Sortie d’agglomération", "tu quittes l’agglomération ; les vitesses hors agglomération s’appliquent",
  "Appliquer les vitesses hors agglomération, par exemple 80 km/h sur une route à double sens sans séparateur.", lambda: agglo(True))

GROUP_NAMES = {"danger": "un panneau de danger", "intersection": "un panneau d’intersection et de priorité",
               "prescription": "un panneau de prescription", "indication": "un panneau d’indication"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Panneau de signalisation'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='quatre panneaux A à D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- feux (en France, pas de phase rouge et jaune) ----------
LIGHTS = [
    ("rouge", ["on", None, None], "le feu rouge fixe", "S’arrêter avant la ligne d’effet et attendre le vert."),
    ("jaune", [None, "on", None], "le feu jaune fixe", "S’arrêter, sauf si l’arrêt ne peut plus se faire dans de bonnes conditions de sécurité."),
    ("vert", [None, None, "on"], "le feu vert", "Passer si la voie est libre, en cédant le passage aux piétons quand on tourne."),
]


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='feu tricolore'>%s</svg></div>" % light(states, flash)


# ---------- marquages au sol (on roule à droite vers le haut) ----------
CENTRE = {
    "continue": ("une ligne continue", "S", False),
    "double": ("une double ligne continue", "SS", False),
    "discontinue": ("une ligne discontinue", "B", True),
    "mixte-disc": ("une ligne mixte, discontinue de ton côté", "BS", True),
    "mixte-cont": ("une ligne mixte, continue de ton côté", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='route vue de dessus avec le marquage au centre'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
