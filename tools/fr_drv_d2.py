# -*- coding: utf-8 -*-
"""Code de la route, partie 2 : priorités, vitesses et distances, dépassement et autoroute, arrêt et stationnement (drv.py fr regles-de-circulation)."""
import drv
import fr_drv_signs as S
from sci_common import item
from us_dmv import near
from fr_drv_d1 import ctx, pick3, GEN, WX, halt_scene


def U(*a, **k):
    return drv.U("fr", *a, **k)


def num(x):
    x = round(x, 1)
    s = ("%d" % x) if x == int(x) else ("%.1f" % x).replace(".", ",")
    return s


def opts_m(R, a, cand, unit="m"):
    w = [c for c in dict.fromkeys(round(c, 1) for c in cand) if c > 0 and abs(c - a) > 0.4]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return "%s %s" % (num(a), unit), ["%s %s" % (num(c), unit) for c in w[:3]]


VEH = ["une voiture", "un camion", "une moto", "une camionnette", "un autobus", "un taxi", "un camping-car"]


# ================================================================ priorités et intersections
PR_QA = [
    ("Qui est prioritaire à une intersection sans panneau ni feu ?", "Le véhicule qui vient de droite", ["Le véhicule qui vient de gauche", "Le plus gros véhicule", "Le premier qui klaxonne"],
     "Sans signalisation, la priorité à droite s’applique."),
    ("Tu sors d’un parking, d’un garage ou d’un chemin de terre. Qui est prioritaire ?", "Les usagers qui circulent sur la route", ["Toi, si tu viens de droite", "Le plus rapide", "Personne"],
     "Quand on sort d’un lieu non ouvert à la circulation publique ou d’un chemin de terre, on cède le passage à tous les usagers de la route."),
    ("Tu tournes à gauche à une intersection. Une voiture arrive en face et va tout droit. Qui passe en premier ?", "La voiture qui vient en face",
     ["Toi, car tu as mis ton clignotant", "Celui qui vient de droite", "Le plus petit véhicule"],
     "Pour tourner à gauche, on laisse passer les véhicules qui arrivent en sens inverse."),
    ("Deux véhicules face à face veulent tous les deux tourner à gauche. Comment tournent-ils en général ?", "En passant l’un devant l’autre, par la gauche du centre",
     ["En se contournant par l’arrière", "Celui qui a klaxonné passe le premier", "Ils attendent tous les deux"],
     "En général, deux véhicules qui tournent à gauche face à face passent l’un devant l’autre, sauf marquage contraire."),
    ("Tu tournes à droite. Un cycliste roule tout droit à ta droite sur une bande cyclable. Que fais-tu ?", "Je le laisse passer avant de tourner",
     ["Je passe : je suis plus gros", "Je klaxonne pour qu’il s’arrête", "Je tourne en même temps que lui"],
     "Avant de tourner, regarde dans le rétroviseur et par-dessus l’épaule (angle mort) et laisse passer les cyclistes qui vont tout droit."),
    ("Tu tournes dans une rue. Des piétons la traversent. Que fais-tu ?", "J’attends qu’ils aient traversé", ["Je passe entre eux", "Je klaxonne", "Je passe s’ils ne sont pas sur un passage piéton"],
     "En tournant, tu dois céder le passage aux piétons qui traversent la chaussée où tu entres."),
    ("Un véhicule de pompiers arrive avec gyrophare et sirène. Que fais-tu ?", "Je facilite son passage en me rangeant, sans danger", ["Je continue normalement",
     "Je le suis pour avancer plus vite", "Je m’arrête au milieu de la route"],
     "Les véhicules d’intérêt général prioritaires (pompiers, police, gendarmerie, SAMU) qui utilisent leurs avertisseurs spéciaux ont la priorité de passage."),
    ("Que fais-tu quand les barrières d’un passage à niveau commencent à se baisser ?", "Je m’arrête avant le passage à niveau", ["J’accélère pour passer",
     "Je traverse doucement", "Je klaxonne et je passe"], "Barrières qui se baissent ou feux rouges clignotants : arrêt absolu."),
    ("Ta voiture tombe en panne sur un passage à niveau. Que fais-tu d’abord ?", "Faire sortir tout le monde et s’éloigner des voies",
     ["Rester dans la voiture et attendre", "Essayer de réparer sur place", "Ouvrir le capot et attendre"],
     "La priorité est de faire évacuer les passagers loin des voies, puis d’alerter (téléphone près du passage, 112)."),
    ("En agglomération, un autobus signale qu’il quitte son arrêt. Que fais-tu ?", "Je le laisse partir", ["Je le dépasse vite", "Je klaxonne", "Je passe s’il est lent"],
     "En agglomération, il faut céder le passage aux transports en commun qui quittent leur arrêt en le signalant."),
    ("Qui est en général prioritaire à une intersection avec un tramway ?", "Le tramway", ["La voiture venant de droite", "Le plus rapide", "Celui qui klaxonne"],
     "Le tramway est en général prioritaire, sauf signalisation contraire."),
    ("Comment s’engager dans une intersection embouteillée ?", "Ne pas s’y engager si on risque d’y rester bloqué", ["S’y engager pour garder sa place", "Klaxonner pour passer",
     "Passer même au feu rouge"], "Ne t’engage pas si tu risques de rester immobilisé dans le carrefour et de gêner la circulation transversale."),
    ("Que fait-on avant de tourner, en plus du clignotant ?", "On contrôle le rétroviseur et l’angle mort", ["On klaxonne", "On allume les feux de détresse", "On accélère"],
     "Rétroviseur, clignotant, angle mort : ce contrôle évite de surprendre un cycliste ou un deux-roues."),
]
PR_TF = [
    "à une intersection sans signalisation, est prioritaire le véhicule venant de [droite|gauche|face|derrière]",
    "en sortant d’un parking ou d’un chemin de terre, on cède le passage [à tous les usagers de la route|seulement aux piétons|seulement aux véhicules de droite|à personne]",
    "pour tourner à gauche, on laisse passer les véhicules [venant en face|venant de derrière|stationnés|garés à droite]",
    "les véhicules prioritaires utilisent [gyrophare et sirène|les feux de détresse|les feux de brouillard|le klaxon seul]",
    "à un passage à niveau, les feux rouges clignotants imposent [l’arrêt|de ralentir|de klaxonner|d’accélérer]",
    "en agglomération, on cède le passage [aux bus qui quittent leur arrêt|aux voitures qui se garent|aux camions qui reculent|aux taxis]",
    "en tournant, on cède le passage aux [piétons qui traversent|véhicules garés|véhicules qui suivent|bus à l’arrêt]",
    "avant de tourner, on contrôle [le rétroviseur et l’angle mort|seulement le compteur|le rétroviseur intérieur seulement|uniquement la radio]",
    "le tramway est en général [prioritaire|non prioritaire|interdit en ville|soumis à la priorité à droite]",
    "on ne s’engage pas dans une intersection si on risque [d’y rester bloqué|d’être en retard|de ralentir|de voir le feu passer au vert]",
    ("deux véhicules face à face qui tournent à gauche passent en général l’un devant l’autre", "deux véhicules face à face qui tournent à gauche se contournent toujours par l’arrière"),
    ("en cas de panne sur un passage à niveau, on fait d’abord évacuer les passagers", "en cas de panne sur un passage à niveau, on reste dans la voiture"),
]

MYSIGN = [("sans panneau ni feu", None), ("avec un stop sur ta route", "stop"), ("avec un panneau « Cédez le passage » sur ta route", "cedez"),
          ("avec le panneau AB2 sur ta route (tu es prioritaire à cette intersection)", "prio"), ("en suivant une route prioritaire (losange jaune)", "prio")]
OTHER = [("de droite", "droite"), ("de gauche", "gauche"), ("en face, qui va tout droit", "face")]
MOVE = [("aller tout droit", "tout droit"), ("tourner à gauche", "gauche"), ("tourner à droite", "droite")]


def crossing(R, lv):
    ms, kind = R.choice(MYSIGN)
    od, o = R.choice(OTHER)
    mv, m = R.choice(MOVE)
    veh = R.choice(VEH)
    if o == "face":
        if m != "gauche":
            return None
        first = "lui"
        why = "Quand tu tournes à gauche, tu laisses passer les véhicules qui viennent en face et vont tout droit."
    elif kind in ("stop", "cedez"):
        first, why = "lui", "Avec %s, tu dois céder le passage aux véhicules de la route que tu croises." % ("un stop" if kind == "stop" else "un cédez-le-passage")
    elif kind == "prio":
        first, why = "moi", "Avec ce panneau, les véhicules qui arrivent sur la route transversale doivent te céder le passage."
    else:
        first = "lui" if o == "droite" else "moi"
        why = "Sans panneau, la priorité à droite s’applique : %s." % ("le véhicule de droite passe en premier" if o == "droite" else "le véhicule de gauche doit te laisser passer")
    a = {"lui": "Je laisse passer l’autre véhicule", "moi": "Je passe en premier, en restant prudent"}[first]
    w = [x for x in ["Je laisse passer l’autre véhicule", "Je passe en premier, en restant prudent", "Celui qui klaxonne passe en premier",
                     "Nous passons en même temps"] if x != a]
    return item("Tu arrives à une intersection %s. Tu veux %s. %s arrive %s. Qui passe en premier ?" % (ms, mv, veh[:1].upper() + veh[1:], od),
                a, w, why)


EMERG = [("un camion de pompiers avec gyrophare bleu et sirène", True), ("une ambulance du SAMU avec gyrophare bleu et sirène", True),
         ("une voiture de police avec gyrophare et sirène", True), ("une dépanneuse avec un feu orange clignotant", False),
         ("un véhicule de déneigement avec un feu spécial orange", False), ("une ambulance sans gyrophare ni sirène", False)]


def emergency(R, lv):
    who, prio = R.choice(EMERG)
    a = "Je facilite son passage en me rangeant sans danger" if prio else "Je le laisse passer si besoin, mais il n’a pas la priorité de passage"
    w = [x for x in ["Je facilite son passage en me rangeant sans danger", "Je le laisse passer si besoin, mais il n’a pas la priorité de passage",
                     "Je ne change rien, j’ai la priorité", "Je m’arrête au milieu de la route"] if x != a]
    return item("Dans ton rétroviseur, tu vois %s. Que fais-tu ?" % who, a, w,
                "Les véhicules d’intérêt général prioritaires (pompiers, police, gendarmerie, SAMU) ont la priorité quand ils utilisent leurs avertisseurs spéciaux. "
                "Un feu orange signale seulement un véhicule lent ou gênant : il n’est pas prioritaire.")


def rail(R, lv):
    k = R.randrange(3)
    if k == 0:
        st = R.choice(["Les feux rouges clignotent.", "Les demi-barrières commencent à se baisser.", "La sonnerie retentit et les feux rouges clignotent."])
        a = "Je m’arrête avant le passage à niveau"
        w = ["J’accélère pour passer avant le train", "Je traverse au pas", "Je contourne les demi-barrières"]
        return item("Tu arrives à un passage à niveau. %s Que fais-tu ?" % st, a, w, "Feux rouges clignotants ou barrières qui se baissent : arrêt absolu, le train arrive.")
    if k == 1:
        a = "Je ne m’engage pas tant que je ne peux pas dégager entièrement les voies"
        w = ["Je m’arrête sur les voies en attendant", "Je m’engage pour garder ma place", "Je klaxonne pour faire avancer la file"]
        return item("Devant un passage à niveau, la circulation est bloquée de l’autre côté. Que fais-tu ?", a, w,
                    "On ne s’engage sur un passage à niveau que si l’on peut le dégager sans s’arrêter.")
    a = "Faire sortir les passagers et s’éloigner des voies, puis alerter"
    w = ["Rester dans la voiture pour la surveiller", "Pousser la voiture seul en restant sur les voies", "Attendre la dépanneuse assis au volant"]
    return item("Ta voiture cale sur un passage à niveau et ne redémarre pas. Que fais-tu d’abord ?", a, w,
                "La vie d’abord : on évacue et on s’éloigne des voies, puis on alerte avec le téléphone près du passage ou le 112.")


# ================================================================ vitesses et distances
V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]


def reac(v):
    return v / 10 * 3


def brk(v, wet=False):
    return (v / 10) ** 2 * (1.5 if wet else 1)


def calc(R, lv):
    v = R.choice(V if lv > 0.3 else V[:7])
    k = R.randrange(6)
    if k == 0:
        a = reac(v)
        r = opts_m(R, a, [brk(v), a * 2, a / 2, a + 6, a - 3, v / 2])
        if not r:
            return None
        return item("D’après la règle simple, quelle distance parcours-tu pendant le temps de réaction (environ 1 seconde) à %d km/h ?" % v, r[0], r[1],
                    "On multiplie le chiffre des dizaines par 3 : %d × 3 = %s m." % (v // 10, num(a)))
    if k == 1:
        a = brk(v)
        r = opts_m(R, a, [reac(v), a / 2, a * 2, (v / 10) * 2, a + 10, v])
        if not r:
            return None
        return item("D’après la règle simple, quelle est la distance de freinage sur route sèche à %d km/h ?" % v, r[0], r[1],
                    "On met le chiffre des dizaines au carré : %d × %d = %s m." % (v // 10, v // 10, num(a)))
    if k == 2:
        a = brk(v, True)
        r = opts_m(R, a, [brk(v), reac(v), a * 2, a / 2, a + reac(v)])
        if not r:
            return None
        return item("D’après la règle simple, quelle est la distance de freinage sur route mouillée à %d km/h ?" % v, r[0], r[1],
                    "Sur route mouillée, la distance de freinage est environ 1,5 fois plus longue : %d × %d × 1,5 = %s m." % (v // 10, v // 10, num(a)))
    if k == 3:
        a = reac(v) + brk(v)
        r = opts_m(R, a, [brk(v), reac(v) + brk(v, True), reac(v) * 2, a + 15, a - 10])
        if not r:
            return None
        return item("D’après la règle simple, quelle est la distance d’arrêt sur route sèche à %d km/h ?" % v, r[0], r[1],
                    "Distance parcourue pendant la réaction %s m + distance de freinage %s m = %s m." % (num(reac(v)), num(brk(v)), num(a)))
    if k == 4:
        a = reac(v) + brk(v, True)
        r = opts_m(R, a, [reac(v) + brk(v), brk(v, True), reac(v), a + 12, a - 8])
        if not r:
            return None
        return item("D’après la règle simple, quelle est la distance d’arrêt sur route mouillée à %d km/h ?" % v, r[0], r[1],
                    "Réaction %s m + freinage sur route mouillée %s m = %s m." % (num(reac(v)), num(brk(v, True)), num(a)))
    a = v / 10 * 6
    r = opts_m(R, a, [reac(v), v / 2, v, a + 12, a / 2])
    if not r:
        return None
    return item("Tu roules à %d km/h. Quelle distance minimale garder avec le véhicule qui te précède (2 secondes) ?" % v, r[0], r[1],
                "En 2 secondes, on parcourt environ le chiffre des dizaines × 6 : %d × 6 = %s m." % (v // 10, num(a)))


def compare(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    if v2 > 130:
        return None
    if R.random() < 0.5:
        a = "Elle est multipliée par %d" % (f * f)
        w = ["Elle est multipliée par %d" % x for x in (2, 3, 4, 6, 8, 9, 12) if x != f * f]
        R.shuffle(w)
        return item("Tu passes de %d km/h à %d km/h. Comment change ta distance de freinage ?" % (v1, v2), a, w[:3],
                    "La distance de freinage augmente comme le carré de la vitesse : vitesse × %d, freinage × %d (%s m au lieu de %s m)."
                    % (f, f * f, num(brk(v2)), num(brk(v1))))
    a = "Elle est multipliée par %d" % f
    w = ["Elle est multipliée par %d" % x for x in (2, 3, 4, 6, 9) if x != f]
    R.shuffle(w)
    return item("Tu passes de %d km/h à %d km/h. Comment change la distance parcourue pendant ton temps de réaction ?" % (v1, v2), a, w[:3],
                "Elle augmente dans la même proportion que la vitesse : %s m au lieu de %s m." % (num(reac(v2)), num(reac(v1))))


def mps(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    a = v / 3.6
    t = R.choice([1, 2, 3, 4])
    if R.random() < 0.4:
        r = opts_m(R, a, [v / 3, v / 10, a * 2, a + 5, v / 2], "mètres par seconde")
        if not r:
            return None
        return item("Combien de mètres parcours-tu en une seconde à %d km/h ?" % v, r[0], r[1], "km/h ÷ 3,6 = m/s : %d ÷ 3,6 = %s m/s." % (v, num(a)))
    d = a * t
    r = opts_m(R, d, [d / 2, d * 2, v / 10 * 3, d + 10, a])
    if not r:
        return None
    return item("Tu roules à %d km/h et tu regardes ton téléphone pendant %d seconde%s. Quelle distance parcours-tu sans regarder la route ?"
                % (v, t, "s" if t > 1 else ""), r[0], r[1], "%d ÷ 3,6 = %s m/s ; × %d s = %s m." % (v, num(a), t, num(d)))


SIT = [("en agglomération, sans panneau", "50 km/h", "50 km/h"), ("sur une route à double sens sans séparateur, hors agglomération", "80 km/h", "80 km/h"),
       ("sur une route à deux chaussées séparées par un terre-plein central", "110 km/h", "100 km/h"), ("sur autoroute, par temps sec", "130 km/h", "110 km/h"),
       ("sur autoroute, sous la pluie", "110 km/h", "110 km/h"), ("sur une route à double sens sans séparateur, sous la pluie", "70 km/h", "70 km/h"),
       ("dans un brouillard qui réduit la visibilité à 40 m", "50 km/h", "50 km/h"), ("dans une zone de rencontre", "20 km/h", "20 km/h")]


def speed_sit(R, lv):
    sit, exp, young = R.choice(SIT)
    yg = R.random() < 0.4
    a = young if yg else exp
    who = "Tu as ton permis depuis 6 mois (permis probatoire)." if yg else "Tu as ton permis depuis 12 ans."
    w = pick3(R, ["20 km/h", "50 km/h", "70 km/h", "80 km/h", "90 km/h", "100 km/h", "110 km/h", "130 km/h"], a)
    return item("%s Quelle est ta vitesse maximale %s ?" % (who, sit), a, w,
                "Vitesses maximales : agglomération 50 ; route à double sens 80 (70 sous la pluie) ; route à chaussées séparées 110 (100 sous la pluie) ; "
                "autoroute 130 (110 sous la pluie) ; visibilité de moins de 50 m : 50 km/h. En permis probatoire : 110 sur autoroute et 100 sur les routes à chaussées séparées. "
                "Ici : %s." % a)


def gap(R, lv):
    v = R.choice([70, 80, 90, 110, 130])
    k = R.randrange(3)
    if k == 0:
        a = "Au moins 2 traits"
        w = ["Au moins 1 trait", "Au moins 4 traits", "Au moins 6 traits"]
        return item("Sur autoroute, des chevrons ou des traits sont peints sur la bande d’arrêt d’urgence pour contrôler les distances. Combien faut-il en voir entre toi et le véhicule de devant ?",
                    a, w, "Garder au moins 2 traits correspond à au moins 2 secondes d’écart.")
    if k == 1:
        a = "Au moins 2 secondes"
        w = ["Au moins 0,5 seconde", "Au moins 1 seconde", "Au moins 6 secondes"]
        return item("Tu roules à %d km/h. Quel temps minimal doit séparer ta voiture de celle qui te précède ?" % v, a, w,
                    "La distance de sécurité correspond à au moins 2 secondes de trajet. Ne pas la respecter coûte 135 € et 3 points.")
    d = R.choice([15, 20, 25, 30, 40, 50])
    need = v / 10 * 6
    if abs(d - need) < 6:
        return None
    ok = d >= need
    a = "Oui, l’écart est suffisant" if ok else "Non, l’écart est trop court"
    w = [x for x in ["Oui, l’écart est suffisant", "Non, l’écart est trop court", "Oui, s’il fait jour", "Non, il faut 200 m dans tous les cas"] if x != a]
    return item("Tu roules à %d km/h à %d m de la voiture de devant. Respectes-tu la distance de sécurité de 2 secondes ?" % (v, d), a, w,
                "À %d km/h, on parcourt environ %s m en 2 secondes. %d m est %s." % (v, num(need), d, "suffisant" if ok else "trop court"))


SP_QA = [
    ("Quelle est la vitesse maximale sur une route à double sens sans séparateur central, hors agglomération ?", "80 km/h, sauf panneau contraire",
     ["90 km/h dans tous les cas", "70 km/h", "100 km/h"], "La limite générale est de 80 km/h ; le département peut la relever à 90 km/h sur certaines routes."),
    ("Quelle est la vitesse maximale sur autoroute pour un conducteur en permis probatoire ?", "110 km/h", ["130 km/h", "90 km/h", "100 km/h"],
     "Les conducteurs en permis probatoire sont limités à 110 km/h sur autoroute, 100 km/h sur les routes à chaussées séparées et 80 km/h ailleurs hors agglomération."),
    ("Que devient la vitesse maximale sur autoroute quand il pleut ?", "110 km/h", ["130 km/h", "90 km/h", "100 km/h"],
     "Par temps de pluie, les vitesses baissent : 130 → 110, 110 → 100, 80 → 70 km/h."),
    ("Quelle est la vitesse maximale quand la visibilité est inférieure à 50 m ?", "50 km/h", ["70 km/h", "30 km/h", "80 km/h"],
     "Brouillard, neige ou forte pluie réduisant la visibilité à moins de 50 m : 50 km/h sur toutes les routes."),
    ("Que comprend la distance d’arrêt ?", "La distance parcourue pendant le temps de réaction plus la distance de freinage",
     ["Seulement la distance de freinage", "Seulement la distance de réaction", "La distance jusqu’au prochain feu"],
     "Distance d’arrêt = distance de réaction + distance de freinage."),
    ("Combien dure environ le temps de réaction d’un conducteur attentif ?", "Environ 1 seconde", ["Environ 0,1 seconde", "Environ 5 secondes", "Environ 10 secondes"],
     "Il faut environ 1 seconde pour voir le danger et appuyer sur le frein. Fatigue, alcool ou téléphone l’allongent."),
    ("Si tu roules deux fois plus vite, la distance de freinage est…", "environ quatre fois plus longue", ["deux fois plus longue", "la même", "trois fois plus longue"],
     "La distance de freinage augmente comme le carré de la vitesse."),
    ("Quel temps minimal de sécurité garder avec le véhicule qui précède ?", "2 secondes", ["1 seconde", "5 secondes", "10 secondes"],
     "L’intervalle de sécurité est d’au moins 2 secondes. Sur autoroute, cela correspond à au moins 2 traits de la bande d’arrêt d’urgence."),
    ("Que fait l’alcool au temps de réaction ?", "Il l’allonge", ["Il le raccourcit", "Il ne change rien", "Il le supprime"],
     "Avec l’alcool, la fatigue ou le téléphone, on réagit plus tard et on parcourt plus de distance avant de freiner."),
    ("Que doit-on faire de sa vitesse dans un virage serré ?", "La réduire avant le virage", ["La réduire au milieu du virage", "Accélérer dans le virage", "La garder et freiner fort dans le virage"],
     "On adapte sa vitesse avant d’entrer dans le virage, en ligne droite, pour ne pas freiner en courbe."),
]
SP_TF = [
    "la distance de freinage augmente comme [le carré de la vitesse|la moitié de la vitesse|la racine de la vitesse|le temps de trajet]",
    "le temps de réaction d’un conducteur attentif est d’environ [1 seconde|0,1 seconde|5 secondes|10 secondes]",
    "l’intervalle de sécurité minimal est de [2 secondes|1 seconde|5 secondes|10 secondes]",
    "sur route mouillée, la distance de freinage est [plus longue|plus courte|la même|nulle]",
    "en permis probatoire, la vitesse maximale sur autoroute est de [110|130|90|100] km/h",
    "sur autoroute, sous la pluie, la vitesse maximale est de [110|130|90|100] km/h",
    "sur une route à double sens hors agglomération, sous la pluie, la vitesse maximale est de [70|80|60|90] km/h",
    "quand la visibilité est inférieure à 50 m, la vitesse maximale est de [50|70|30|90] km/h",
    "la règle simple de la distance de réaction est : chiffre des dizaines [multiplié par 3|au carré|divisé par 2|plus 10]",
    "la règle simple de la distance de freinage sur route sèche est : chiffre des dizaines [au carré|multiplié par 3|plus 10|divisé par 2]",
    "ne pas respecter la distance de sécurité coûte [3 points|1 point|6 points|4 points]",
    ("la fatigue allonge le temps de réaction", "la fatigue raccourcit le temps de réaction"),
    ("la distance d’arrêt est la somme de la distance de réaction et de la distance de freinage", "la distance d’arrêt est égale à la distance de freinage seule"),
]


# ================================================================ dépassement et autoroute
DEP_QA = [
    ("Par quel côté dépasse-t-on en général ?", "Par la gauche", ["Par la droite", "Par le côté le plus libre", "Par le trottoir"],
     "On dépasse par la gauche. On peut dépasser par la droite un véhicule qui a signalé qu’il tourne à gauche et s’est placé au centre."),
    ("Quand peux-tu dépasser par la droite ?", "Quand le véhicule de devant a signalé qu’il tourne à gauche et s’est déporté", ["Dès que la voie de droite est libre", "Jamais",
     "Quand le véhicule de devant roule trop lentement"], "Le dépassement par la droite est permis surtout quand le véhicule devant tourne à gauche, ou quand les files sont denses."),
    ("Quelle distance latérale laisser en dépassant un cycliste hors agglomération ?", "Au moins 1,5 mètre", ["Au moins 50 centimètres", "Au moins 1 mètre", "Au moins 3 mètres"],
     "On laisse au moins 1 m en agglomération et au moins 1,5 m hors agglomération pour dépasser un cycliste ou un piéton."),
    ("Quelle distance latérale laisser en dépassant un cycliste en agglomération ?", "Au moins 1 mètre", ["Au moins 50 centimètres", "Au moins 1,5 mètre", "Au moins 2 mètres"],
     "En agglomération, au moins 1 m ; hors agglomération, au moins 1,5 m."),
    ("Peux-tu dépasser en haut d’une côte sans visibilité ?", "Non, sauf si une ligne permet de rester sur sa voie sans empiéter à gauche", ["Oui, en klaxonnant",
     "Oui, si tu vas vite", "Oui, la nuit avec les feux de route"], "Le dépassement est interdit quand la visibilité vers l’avant est insuffisante, en haut de côte ou dans un virage."),
    ("Peux-tu dépasser juste avant un passage pour piétons ?", "Non, si un piéton s’y engage ou peut s’y engager", ["Oui, toujours", "Oui, en klaxonnant", "Oui, si tu es pressé"],
     "Un véhicule arrêté devant un passage piéton peut cacher un piéton : ne le dépasse pas."),
    ("Comment s’insérer sur l’autoroute ?", "Utiliser la voie d’accélération et céder le passage à ceux qui sont déjà sur l’autoroute",
     ["S’arrêter au bout de la voie d’accélération", "Entrer directement sur la voie de gauche", "Forcer le passage, car on est prioritaire"],
     "Sur la voie d’accélération, on prend de la vitesse, on met le clignotant et on s’insère sans gêner ceux qui circulent sur l’autoroute."),
    ("Quand peux-tu utiliser la bande d’arrêt d’urgence ?", "Seulement en cas d’urgence ou de panne", ["Pour dépasser un bouchon", "Pour téléphoner", "Pour faire une pause"],
     "La bande d’arrêt d’urgence est réservée aux urgences. Y circuler coûte 135 € et 3 points."),
    ("Quelle est la vitesse minimale sur la voie de gauche d’une autoroute, de jour, par temps sec, sur route fluide ?", "80 km/h", ["50 km/h", "100 km/h", "110 km/h"],
     "Sur la voie la plus à gauche, il faut rouler au moins à 80 km/h quand la circulation est fluide et la visibilité bonne."),
    ("Ta voiture tombe en panne sur l’autoroute. Que fais-tu en premier ?", "Allumer les feux de détresse et enfiler le gilet avant de sortir",
     ["Placer le triangle au milieu de la voie", "Rester assis dans la voiture", "Traverser l’autoroute pour chercher de l’aide"],
     "Feux de détresse, gilet de haute visibilité avant de sortir, puis tout le monde derrière la glissière et appel par borne orange ou 112."),
    ("Que fais-tu si tu as manqué ta sortie sur l’autoroute ?", "Je continue jusqu’à la sortie suivante", ["Je fais marche arrière sur la bande d’arrêt d’urgence", "Je fais demi-tour",
     "Je m’arrête pour réfléchir"], "Marche arrière et demi-tour sont interdits sur autoroute."),
    ("Quand rabats-tu après avoir dépassé ?", "Quand je vois dans mon rétroviseur intérieur le véhicule dépassé", ["Immédiatement après l’avoir dépassé de un mètre",
     "Quand il klaxonne", "Seulement au prochain carrefour"], "On se rabat sans gêner : le véhicule dépassé doit être visible en entier dans le rétroviseur intérieur."),
]
DEP_TF = [
    "en règle générale, on dépasse par la [gauche|droite|bande d’arrêt d’urgence|voie de bus]",
    "pour dépasser un cycliste hors agglomération, on laisse au moins [1,5 m|50 cm|1 m|3 m]",
    "pour dépasser un cycliste en agglomération, on laisse au moins [1 m|50 cm|1,5 m|2 m]",
    "sur autoroute, la vitesse minimale sur la voie de gauche est de [80|50|100|110] km/h quand la circulation est fluide",
    "circuler sur la bande d’arrêt d’urgence coûte [3 points|1 point|6 points|4 points]",
    "sur autoroute, la marche arrière est [interdite|permise sur la bande d’arrêt d’urgence|permise la nuit|permise si on a manqué sa sortie]",
    "en cas de panne sur autoroute, on enfile le gilet [avant de sortir du véhicule|après avoir placé le triangle|seulement la nuit|une fois rentré chez soi]",
    "sur autoroute, on demande du secours par [une borne orange ou le 112|un signe aux autres conducteurs|les feux de route|le klaxon]",
    "on se rabat quand on voit le véhicule dépassé dans [le rétroviseur intérieur|le rétroviseur droit seulement|l’angle mort|le pare-brise]",
    "on peut dépasser par la droite un véhicule qui [tourne à gauche et s’est déporté|roule lentement|klaxonne|a les feux de détresse]",
    ("on ne dépasse pas quand la visibilité vers l’avant est insuffisante", "on peut dépasser en haut de côte si on klaxonne"),
    ("sur la voie d’accélération, on cède le passage aux véhicules qui circulent sur l’autoroute", "sur la voie d’accélération, on est prioritaire"),
]

NO_OV = [("devant toi, la ligne est continue", False, "Une ligne continue interdit de dépasser."),
         ("tu arrives en haut d’une côte sans visibilité", False, "Sans visibilité vers l’avant, le dépassement est interdit."),
         ("le panneau « Interdiction de dépasser » est placé et devant toi roule un camion", False, "Le panneau B3 interdit de dépasser les véhicules à moteur autres que les deux-roues."),
         ("le panneau « Interdiction de dépasser » est placé et devant toi roule un cyclomoteur", True, "Le panneau B3 permet de dépasser les deux-roues sans side-car."),
         ("la ligne est discontinue, la route est dégagée sur 600 m et devant toi roule un tracteur", True, "Ligne discontinue et bonne visibilité : le dépassement est possible."),
         ("un véhicule est arrêté devant un passage pour piétons", False, "Il peut cacher un piéton qui traverse : ne le dépasse pas."),
         ("le véhicule derrière toi a déjà mis son clignotant pour te dépasser", False, "On ne dépasse pas quand on est soi-même en train d’être dépassé."),
         ("tu approches d’une intersection où tu n’es pas prioritaire", False, "Le dépassement est interdit aux intersections, sauf si tu es prioritaire.")]


def no_over(R, lv):
    s, ok, why = R.choice(NO_OV)
    a = "Oui, si c’est sans danger" if ok else "Non, je reste derrière"
    w = [x for x in ["Oui, si c’est sans danger", "Non, je reste derrière", "Oui, si je klaxonne", "Oui, avec les feux de détresse"] if x != a]
    return item("Hors agglomération, %s. Peux-tu dépasser ?" % s, a, w, why)


def ov_calc(R, lv):
    v1 = R.choice([70, 80, 90])
    v2 = v1 - R.choice([20, 30, 40])
    L = R.choice([40, 50, 60])
    dv = (v1 - v2) / 3.6
    t = L / dv
    if t > 12:
        return None
    k = R.randrange(2)
    if k == 0:
        a = "Environ %d secondes" % round(t)
        w = ["Environ %d secondes" % x for x in sorted({max(1, round(t / 2)), round(t * 2), round(t) + 3, max(1, round(t) - 2), round(t) + 6}) if x != round(t)]
        R.shuffle(w)
        return item("Tu roules à %d km/h et dépasses un véhicule qui roule à %d km/h. Pour le dépasser, tu dois gagner %d m sur lui. Combien de temps dure environ le dépassement ?"
                    % (v1, v2, L), a, w[:3], "Différence de vitesse : %d km/h ≈ %s m/s. %d ÷ %s ≈ %d secondes." % (v1 - v2, num(dv), L, num(dv), round(t)))
    d = round(v1 / 3.6 * round(t))
    r = opts_m(R, d, [round(d / 2), d * 2, L, d + 100, d - 60])
    if not r:
        return None
    return item("Ton dépassement dure environ %d secondes à %d km/h. Quelle distance parcours-tu pendant ce dépassement ?" % (round(t), v1), r[0], r[1],
                "%d km/h ≈ %s m/s ; × %d s ≈ %s m. Il faut une route libre sur plus de deux fois cette distance, car un véhicule peut arriver en face."
                % (v1, num(v1 / 3.6), round(t), num(d)))


def lateral(R, lv):
    who = R.choice(["un cycliste", "un piéton qui marche au bord de la route", "un cavalier", "une personne en trottinette électrique"])
    agg = R.random() < 0.5
    a = "Au moins 1 m" if agg else "Au moins 1,5 m"
    w = [x for x in ["Au moins 50 cm", "Au moins 1 m", "Au moins 1,5 m", "Au moins 3 m"] if x != a]
    return item("Tu dépasses %s %s. Quel espace latéral minimal dois-tu laisser ?" % (who, "en agglomération" if agg else "hors agglomération"), a, w,
                "On laisse au moins 1 m en agglomération et au moins 1,5 m hors agglomération pour dépasser un piéton, un cycliste ou un cavalier.")


SIDE = [("devant toi, une voiture a mis son clignotant à gauche et s’est placée au centre de la chaussée pour tourner", True,
         "On peut dépasser par la droite un véhicule qui tourne à gauche et s’est déporté."),
        ("en agglomération, tu suis un tramway qui roule au milieu de la chaussée et il y a assez de place à droite", True, "Un tramway se dépasse en général par la droite."),
        ("sur l’autoroute, la voie de gauche est occupée par une voiture lente et la voie de droite est libre", False,
         "Sur l’autoroute, on ne dépasse pas par la droite quand la circulation est fluide : on attend que la voie de gauche se libère."),
        ("sur une route à double sens, un camion roule lentement et l’accotement à droite est large", False, "On ne dépasse jamais en roulant sur l’accotement."),
        ("sur l’autoroute, la circulation est en files denses et ta file de droite avance plus vite", True,
         "Quand la circulation est en files ininterrompues, les files peuvent avancer à des vitesses différentes."),
        ("sur une route à double sens, la voiture de devant roule à 60 km/h sans tourner", False, "On dépasse par la gauche, pas par la droite.")]


def ov_side(R, lv):
    s, ok, why = R.choice(SIDE)
    a = "Oui, c’est permis ici" if ok else "Non, pas par la droite ici"
    w = [x for x in ["Oui, c’est permis ici", "Non, pas par la droite ici", "Oui, si je klaxonne d’abord", "Oui, avec les feux de détresse"] if x != a]
    return item("%s. Peux-tu dépasser par la droite ?" % s[:1].upper() + s[1:], a, w, why)


def ov_safe(R, lv):
    v1 = R.choice([70, 80, 90])
    t = R.choice([5, 6, 7, 8])
    v3 = R.choice([70, 80, 90])
    D = R.choice([200, 250, 300, 350, 400, 450, 500])
    need = (v1 + v3) / 3.6 * t
    if abs(D - need) < 25:
        return None
    ok = D > need
    a = "Oui, il reste assez de place" if ok else "Non, la voiture d’en face arrivera avant la fin du dépassement"
    w = [x for x in ["Oui, il reste assez de place", "Non, la voiture d’en face arrivera avant la fin du dépassement",
                     "Oui, si je fais un appel de phares", "Oui, la voiture d’en face ralentira"] if x != a]
    return item("Tu veux dépasser à %d km/h. Le dépassement durera environ %d secondes. Une voiture arrive en face à %d km/h, à %d m de toi. Peux-tu commencer le dépassement ?"
                % (v1, t, v3, D), a, w, "Les deux véhicules se rapprochent de %d + %d = %d km/h ≈ %s m/s. En %d s : environ %s m. %s"
                % (v1, v3, v1 + v3, num((v1 + v3) / 3.6), t, num(need), "C’est moins que %d m." % D if ok else "C’est plus que %d m : trop risqué." % D))


STEPS = ["Allumer les feux de détresse", "Se garer le plus à droite possible", "Enfiler le gilet de haute visibilité", "Faire passer les passagers derrière la glissière", "Appeler les secours"]


def panne_order(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x != a and x != STEPS[i]] + ["Ouvrir le capot pour réparer"]
    R.shuffle(w)
    return item("Tu tombes en panne sur l’autoroute. Dans l’ordre habituel, quelle action vient juste après : « %s » ?" % STEPS[i], a, w[:3],
                "L’ordre habituel : %s." % " → ".join(STEPS))


AUTO = [("tu as manqué ta sortie", "Continuer jusqu’à la sortie suivante"),
        ("tu as un pneu crevé", "Feux de détresse, se garer sur la bande d’arrêt d’urgence, gilet et passagers derrière la glissière"),
        ("tu es fatigué et tu bâilles souvent", "S’arrêter sur la prochaine aire pour se reposer"),
        ("tu veux t’insérer depuis la voie d’accélération", "Mettre le clignotant et céder le passage aux véhicules sur l’autoroute"),
        ("un bouchon se forme devant toi", "Ralentir et allumer les feux de détresse pour prévenir ceux qui suivent"),
        ("tu as dépassé un camion et la voie de droite est libre", "Revenir sur la voie de droite")]


def autoroute(R, lv):
    s, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Faire marche arrière sur la bande d’arrêt d’urgence", "Rester sur la voie de gauche"], a)
    return item("Sur l’autoroute, %s. Que fais-tu ?" % s, a, w,
                "Sur autoroute, la marche arrière et le demi-tour sont interdits, la bande d’arrêt d’urgence est réservée aux urgences, et l’on circule sur la voie de droite.")


# ================================================================ arrêt et stationnement
ST_QA = [
    ("Quelle est l’amende pour un stationnement sur un trottoir ?", "135 €", ["35 €", "68 €", "1 500 €"],
     "Le stationnement très gênant (trottoir, passage piéton, piste cyclable, arrêt de bus, place handicapé) coûte 135 €."),
    ("Que risques-tu pour un arrêt ou stationnement dangereux, par exemple dans un virage sans visibilité ?", "135 € et 3 points", ["35 € sans point", "68 € et 1 point", "750 € et 6 points"],
     "Un arrêt ou stationnement dangereux coûte 135 € et 3 points, et le véhicule peut être mis en fourrière."),
    ("Peux-tu stationner sur une place réservée aux personnes handicapées sans la carte ?", "Non, c’est interdit (135 €)", ["Oui, 5 minutes", "Oui, la nuit", "Oui, si tu restes au volant"],
     "Ces places sont réservées aux titulaires de la carte mobilité inclusion stationnement."),
    ("Combien de temps peux-tu stationner au même endroit sur la voie publique au maximum ?", "7 jours", ["24 heures", "48 heures", "30 jours"],
     "Au-delà de 7 jours, le stationnement est abusif et le véhicule peut être enlevé."),
    ("Dans une zone bleue, que dois-tu faire pour stationner ?", "Placer un disque de stationnement bien visible avec mon heure d’arrivée",
     ["Payer au parcmètre", "Laisser mes feux de détresse allumés", "Rien de particulier"], "En zone bleue, le disque indique ton heure d’arrivée ; la durée permise est affichée par la commune."),
    ("Que fais-tu avant d’ouvrir ta portière côté route ?", "Je regarde dans le rétroviseur et je me retourne pour voir les cyclistes", ["J’ouvre en grand d’un coup", "Je klaxonne",
     "Je n’ai rien à faire"], "Une portière ouverte sans regarder peut renverser un cycliste. Ouvrir avec la main opposée oblige à se retourner."),
    ("Dans une montée, quelle vitesse engages-tu en stationnant ?", "La première", ["La marche arrière", "Le point mort", "La cinquième"],
     "En montée, on engage la première ; en descente, la marche arrière. Le frein à main est toujours serré."),
    ("Dans une descente, quelle vitesse engages-tu en stationnant ?", "La marche arrière", ["La première", "Le point mort", "La troisième"],
     "La vitesse engagée retient la voiture si le frein à main lâche."),
    ("De quel côté stationner dans une rue à double sens ?", "À droite, dans le sens de la circulation", ["À gauche, face aux voitures", "Au milieu de la chaussée", "Sur le trottoir"],
     "Dans une rue à double sens, on stationne à droite. Dans une rue à sens unique, on peut aussi stationner à gauche, sauf interdiction."),
    ("Peux-tu t’arrêter sur un passage pour piétons pour déposer un passager ?", "Non", ["Oui, pendant une minute", "Oui, avec les feux de détresse", "Oui, la nuit"],
     "L’arrêt et le stationnement sur un passage pour piétons sont très gênants (135 €)."),
    ("Que fais-tu en quittant ta voiture stationnée ?", "Couper le moteur, serrer le frein à main et fermer à clé", ["Laisser le moteur tourner", "Laisser les clés sur le contact",
     "Laisser les vitres ouvertes"], "Une voiture bien immobilisée et fermée évite les accidents et les vols."),
]
ST_TF = [
    "le stationnement sur un trottoir coûte [135|35|68|1 500] €",
    "un arrêt ou stationnement dangereux coûte [3 points|1 point|6 points|4 points]",
    "au-delà de [7 jours|24 heures|48 heures|30 jours] au même endroit, le stationnement est abusif",
    "en zone bleue, le disque indique [l’heure d’arrivée|l’heure de départ|le numéro de la voiture|le nom du conducteur]",
    "en montée, on stationne avec [la première|la marche arrière|le point mort|la cinquième] engagée",
    "en descente, on stationne avec [la marche arrière|la première|le point mort|la troisième] engagée",
    "dans une rue à double sens, on stationne [à droite|à gauche|au milieu|sur le trottoir]",
    "avant d’ouvrir la portière côté route, on regarde [dans le rétroviseur et derrière soi|seulement devant|seulement le tableau de bord|seulement le volant]",
    "le stationnement sur une piste cyclable est [très gênant|permis|gênant seulement la nuit|conseillé]",
    "l’arrêt sur un passage pour piétons est [interdit|permis une minute|permis avec les feux de détresse|permis la nuit]",
    ("en quittant sa voiture, on coupe le moteur et on serre le frein à main", "en quittant sa voiture, on laisse le moteur tourner"),
    ("une place pour personnes handicapées est réservée aux titulaires de la carte", "une place pour personnes handicapées est libre pendant 5 minutes"),
]

WHERE = [("sur un trottoir", "Non, c’est très gênant (135 €)"), ("sur un passage pour piétons", "Non, c’est très gênant (135 €)"),
         ("sur une piste cyclable", "Non, c’est très gênant (135 €)"), ("à un arrêt de bus", "Non, c’est très gênant (135 €)"),
         ("dans un virage sans visibilité hors agglomération", "Non, c’est dangereux (135 € et 3 points)"),
         ("en haut d’une côte sans visibilité", "Non, c’est dangereux (135 € et 3 points)"),
         ("sur un emplacement marqué en zone bleue, avec ton disque", "Oui, pendant la durée permise"),
         ("sur une place de parking libre, le long du trottoir à droite", "Oui, si aucun panneau ne l’interdit")]


def park_where(R, lv):
    s, a = R.choice(WHERE)
    w = pick3(R, ["Non, c’est très gênant (135 €)", "Non, c’est dangereux (135 € et 3 points)", "Oui, pendant la durée permise", "Oui, si aucun panneau ne l’interdit",
                  "Oui, avec les feux de détresse"], a)
    return item("Peux-tu stationner ta voiture %s ?" % s, a, w,
                "Très gênant (trottoir, passage piéton, piste cyclable, arrêt de bus) : 135 €. Dangereux (virage, sommet de côte sans visibilité) : 135 € et 3 points. %s" % a)


def disque(R, lv):
    h = R.choice([8, 9, 10, 11, 13, 14, 15, 16])
    m = R.choice([0, 10, 15, 20, 30, 40, 45, 50])
    dur = R.choice([60, 90, 120])
    end = h * 60 + m + dur
    a = "À %d h %02d" % (end // 60, end % 60)
    w = ["À %d h %02d" % (x // 60, x % 60) for x in sorted({end - 30, end + 30, end + 60, h * 60 + m + 60 if dur != 60 else end - 15}) if x != end]
    R.shuffle(w)
    return item("Tu arrives dans une zone bleue à %d h %02d et tu règles ton disque sur cette heure. La durée permise est de %s. Au plus tard, quand dois-tu repartir ?"
                % (h, m, {60: "1 heure", 90: "1 h 30", 120: "2 heures"}[dur]), a, w[:3],
                "%d h %02d + %s = %d h %02d." % (h, m, {60: "1 h", 90: "1 h 30", 120: "2 h"}[dur], end // 60, end % 60))


def slope(R, lv):
    up = R.random() < 0.5
    a = "La première" if up else "La marche arrière"
    w = [x for x in ["La première", "La marche arrière", "Le point mort", "La cinquième"] if x != a]
    return item("Tu stationnes dans une rue en %s. Quelle vitesse engages-tu en plus du frein à main ?" % ("montée (l’avant de la voiture vers le haut)" if up else
                                                                                                    "descente (l’avant de la voiture vers le bas)"), a, w,
                "En montée, la première ; en descente, la marche arrière. Le moteur retient alors la voiture si le frein à main lâche.")


def time_gain(R, lv):
    d = R.choice([20, 30, 40, 50, 60, 100])
    v1, v2 = R.choice([(110, 130), (80, 90), (70, 80), (100, 110), (90, 110)])
    t1, t2 = d / v1 * 60, d / v2 * 60
    g = t1 - t2
    a = "Environ %d minute%s" % (round(g), "s" if round(g) > 1 else "") if round(g) >= 1 else "Moins d’une minute"
    opts = sorted({max(1, round(g)) * 3, round(g) + 5, round(g) * 10 if round(g) else 10, round(g) + 2})
    w = ["Environ %d minutes" % x for x in opts if x != round(g) and x > 1]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Tu dois faire %d km. Combien de temps gagnes-tu en roulant à %d km/h au lieu de %d km/h, sans aucun arrêt ?" % (d, v2, v1), a, w[:3],
                "À %d km/h : %d ÷ %d × 60 ≈ %s min. À %d km/h : ≈ %s min. Gain ≈ %s min, pour une distance d’arrêt bien plus longue et un risque plus élevé."
                % (v1, d, v1, num(t1), v2, num(t2), num(g)))


AS = [("tu laisses descendre un passager, moteur allumé, sans quitter le volant", "C’est un arrêt"),
      ("tu charges des courses dans le coffre en restant à côté de la voiture", "C’est un arrêt"),
      ("tu laisses la voiture devant la boulangerie le temps d’acheter du pain", "C’est un stationnement"),
      ("tu restes au volant pendant que ton ami monte avec ses bagages", "C’est un arrêt"),
      ("tu laisses la voiture pour aller voir un film", "C’est un stationnement"),
      ("tu gares la voiture devant chez toi pour la nuit", "C’est un stationnement"),
      ("tu t’immobilises une minute pour déposer un colis à la porte, à côté de ta voiture", "C’est un arrêt")]


def arret_stat(R, lv):
    s, a = R.choice(AS)
    w = [x for x in ["C’est un arrêt", "C’est un stationnement", "Ce n’est ni l’un ni l’autre", "C’est un arrêt seulement la nuit"] if x != a]
    return item("Tu immobilises ta voiture : %s. Est-ce un arrêt ou un stationnement ?" % s, a, w,
                "L’arrêt est une immobilisation courte pour faire monter, descendre ou charger, le conducteur restant au volant ou à proximité. Sinon, c’est un stationnement.")


UNITS = [
    U("priorites-et-intersections", 1, "Priorités : intersections, véhicules prioritaires et passages à niveau", "Priorités et intersections",
      "Code de la route : priorité à droite, tourner à gauche, céder le passage aux piétons et cyclistes, véhicules prioritaires, bus, tramway et passages à niveau. 1000 questions corrigées.",
      "Sans panneau, la priorité est à droite", "Priorité à droite, panneaux de priorité, tourner à gauche, piétons et cyclistes, véhicules prioritaires, tramway et passages à niveau.",
      "Règles de priorité aux intersections, véhicules prioritaires et passages à niveau",
      ["Sans panneau ni feu, la <b>priorité à droite</b> s’applique.",
       "Pour <b>tourner à gauche</b>, on laisse passer les véhicules qui viennent en face. En tournant, on cède le passage aux <b>piétons</b> et aux <b>cyclistes</b>.",
       "Les véhicules <b>prioritaires</b> (pompiers, police, gendarmerie, SAMU) passent en premier quand ils utilisent gyrophare et sirène."],
      [("Tu vas tout droit à une intersection sans panneau. Une voiture arrive de gauche. Qui passe ?", ["Sans panneau : priorité à droite", "La voiture vient de gauche"],
        "Je passe en premier, en restant prudent")],
      ["Croire que la grande route est toujours prioritaire sans panneau.", "Tourner à droite sans regarder l’angle mort.", "S’engager sur un passage à niveau sans pouvoir le dégager."],
      [("Le véhicule venant de gauche doit-il toujours me laisser passer ?", "Seulement si aucun panneau ne te demande de céder le passage. Avec un stop ou un cédez-le-passage, c’est toi qui cèdes."),
       ("Une dépanneuse avec un feu orange est-elle prioritaire ?", "Non. Le feu orange signale un véhicule lent ou gênant ; seuls les véhicules d’intérêt général prioritaires avec avertisseurs ont la priorité.")],
      dict(qa=PR_QA, tf=PR_TF, topic="les priorités"),
      [(36, ctx(crossing, GEN)), (12, ctx(emergency, GEN)), (12, ctx(rail, GEN))]),
    U("vitesses-et-distances", 2, "Vitesses et distances : limites, distance d’arrêt et sécurité", "Vitesses et distances",
      "Code de la route : vitesses maximales selon la route, la météo et le permis probatoire, distance de réaction, de freinage et d’arrêt, intervalle de 2 secondes. 1000 questions.",
      "Vitesse × 2 = freinage × 4", "Vitesses maximales, permis probatoire, pluie et brouillard, calcul de la distance d’arrêt, conversion en m/s et intervalle de sécurité.",
      "Vitesses maximales autorisées, distance d’arrêt et distance de sécurité",
      ["<b>Distance de réaction</b> (environ 1 seconde) : chiffre des dizaines × 3. <b>Distance de freinage</b> sur route sèche : chiffre des dizaines au carré.",
       "Sur route mouillée, la distance de freinage est environ <b>1,5 fois</b> plus longue. Si la vitesse double, le freinage est <b>quatre fois</b> plus long.",
       "Garde au moins <b>2 secondes</b> avec le véhicule de devant, soit environ chiffre des dizaines × 6 en mètres."],
      [("Quelle est la distance d’arrêt sur route sèche à 90 km/h ?", ["Réaction : 9 × 3 = 27 m", "Freinage : 9 × 9 = 81 m", "27 + 81 = 108 m"], "Environ 108 m")],
      ["Oublier la distance de réaction dans la distance d’arrêt.", "Penser que la distance de freinage double quand la vitesse double.",
       "Rouler à 130 km/h sur autoroute en permis probatoire."],
      [("Les règles de calcul sont-elles exactes ?", "Non. Ce sont des règles simples pour estimer l’ordre de grandeur ; la distance réelle dépend des pneus, de la route et du conducteur."),
       ("Quelle vitesse en permis probatoire ?", "110 km/h sur autoroute, 100 km/h sur les routes à chaussées séparées, 80 km/h sur les autres routes hors agglomération.")],
      dict(qa=SP_QA, tf=SP_TF, topic="les vitesses et les distances"),
      [(26, ctx(calc, GEN)), (10, ctx(compare, GEN)), (10, ctx(mps, GEN)), (14, speed_sit), (12, ctx(gap, GEN)), (10, ctx(time_gain, GEN))]),
    U("depassement-et-autoroute", 3, "Dépassement et autoroute : règles, interdictions et panne", "Dépassement et autoroute",
      "Code de la route : dépasser par la gauche, interdictions de dépasser, distances latérales avec les cyclistes, insertion sur l’autoroute, bande d’arrêt d’urgence et panne. 1000 questions.",
      "Dépasser seulement si c’est sûr et permis", "Dépasser par la gauche, interdictions, 1 m et 1,5 m avec les cyclistes, insertion sur l’autoroute, panne et bande d’arrêt d’urgence.",
      "Règles de dépassement, circulation sur autoroute et conduite à tenir en cas de panne",
      ["On dépasse <b>par la gauche</b>, seulement si la visibilité est suffisante et la ligne le permet.",
       "Pour dépasser un cycliste ou un piéton, laisse au moins <b>1 m en agglomération</b> et <b>1,5 m hors agglomération</b>.",
       "Sur autoroute : voie d’accélération, voie de droite, au moins <b>80 km/h</b> sur la voie de gauche quand c’est fluide, et bande d’arrêt d’urgence pour les urgences seulement."],
      [("Tu roules à 90 km/h et dépasses un tracteur à 50 km/h. Tu dois gagner 50 m. Combien de temps ?", ["Différence : 40 km/h ≈ 11 m/s", "50 ÷ 11 ≈ 5 secondes"],
        "Environ 5 secondes")],
      ["Se rabattre trop tôt devant le véhicule dépassé.", "Dépasser un cycliste en le frôlant.", "Faire marche arrière sur la bande d’arrêt d’urgence après avoir manqué sa sortie."],
      [("Peut-on dépasser par la droite sur autoroute ?", "Non, sauf quand la circulation est en files denses et que la file de droite avance plus vite."),
       ("Faut-il poser le triangle sur l’autoroute ?", "Seulement si on peut le faire sans danger. La priorité est le gilet, les feux de détresse et l’abri derrière la glissière.")],
      dict(qa=DEP_QA, tf=DEP_TF, topic="le dépassement et l’autoroute"),
      [(18, ctx(no_over, GEN)), (12, ctx(ov_calc, GEN)), (12, ctx(lateral, GEN)), (14, ctx(autoroute, GEN)), (12, ctx(ov_side, GEN)), (16, ctx(ov_safe, GEN)), (6, panne_order)]),
    U("arret-et-stationnement", 4, "Arrêt et stationnement : lieux interdits, zone bleue et amendes", "Arrêt et stationnement",
      "Code de la route : arrêt et stationnement interdits, gênants, très gênants ou dangereux, amendes, zone bleue et disque, stationnement en pente et ouverture des portières. 1000 questions.",
      "Arrêt court au volant, sinon c’est stationner", "Où l’arrêt et le stationnement sont interdits, amendes et points, zone bleue et disque, vitesse engagée en pente et portière.",
      "Arrêt et stationnement : lieux interdits, sanctions, zone bleue et immobilisation du véhicule",
      ["<b>Très gênant</b> (trottoir, passage pour piétons, piste cyclable, arrêt de bus, place handicapé) : <b>135 €</b>. <b>Dangereux</b> (virage, sommet de côte sans visibilité) : <b>135 € et 3 points</b>.",
       "En <b>zone bleue</b>, le disque indique l’heure d’arrivée ; la durée permise est affichée sur place.",
       "En stationnant : moteur coupé, frein à main serré, <b>première</b> en montée, <b>marche arrière</b> en descente."],
      [("Tu arrives en zone bleue à 9 h 40, la durée permise est de 1 h 30. Jusqu’à quand peux-tu rester ?", ["9 h 40 + 1 h 30"], "Jusqu’à 11 h 10")],
      ["S’arrêter une minute sur un passage piéton.", "Ouvrir sa portière sans regarder derrière.", "Laisser une voiture au même endroit plus de 7 jours."],
      [("Que risque-t-on sur une place handicapé ?", "135 € et la mise en fourrière possible du véhicule."),
       ("Le stationnement en zone bleue est-il payant ?", "Non. Il est gratuit mais limité dans le temps, avec un disque de stationnement.")],
      dict(qa=ST_QA, tf=ST_TF, topic="l’arrêt et le stationnement"),
      [(18, ctx(park_where, GEN)), (16, ctx(disque, GEN)), (10, ctx(slope, GEN)), (12, ctx(halt_scene, GEN)), (14, ctx(arret_stat, GEN))]),
]
