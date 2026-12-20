# -*- coding: utf-8 -*-
"""Code de la route, partie 3 : permis et points, alcool et distractions, passagers et usagers vulnérables, météo, nuit, accidents et équipements (drv.py fr conducteur-et-securite)."""
import drv
from sci_common import item
from us_dmv import near
from fr_drv_d1 import ctx, pick3, GEN
from fr_drv_d2 import num, opts_m, lateral


def U(*a, **k):
    return drv.U("fr", *a, **k)


GENL = ["", "Tu as ton permis B.", "Tu conduis depuis quelques années.", "Tu prépares l’examen du code.", "Tu révises le code de la route."]


def n2(x):
    return ("%.2f" % (round(x * 100) / 100.0)).rstrip("0").rstrip(".").replace(".", ",")


def pts(p):
    return "aucun point" if p == 0 else ("1 point" if p == 1 else "%d points" % p)


def Pts(p):
    t = pts(p)
    return t[:1].upper() + t[1:]


# ================================================================ permis probatoire et points
PER_QA = [
    ("Combien de points a un permis de conduire en fin de période probatoire ?", "12 points", ["6 points", "10 points", "15 points"],
     "Le capital maximal est de 12 points. Il est atteint à la fin de la période probatoire, sans infraction."),
    ("Combien de points a un permis probatoire au départ ?", "6 points", ["12 points", "3 points", "8 points"],
     "Le jeune conducteur commence avec 6 points, puis gagne des points chaque année sans infraction."),
    ("Combien de temps dure la période probatoire sans apprentissage anticipé de la conduite (AAC) ?", "3 ans", ["1 an", "2 ans", "5 ans"],
     "Sans AAC, la période probatoire dure 3 ans ; avec l’AAC (conduite accompagnée), elle dure 2 ans."),
    ("Combien de temps dure la période probatoire après la conduite accompagnée (AAC) ?", "2 ans", ["3 ans", "1 an", "6 mois"],
     "Après l’AAC, le jeune conducteur gagne 3 points par an et atteint 12 points en 2 ans."),
    ("Combien de points gagne chaque année un jeune conducteur sans AAC et sans infraction ?", "2 points", ["1 point", "3 points", "6 points"],
     "Sans AAC : 6, puis 8, 10 et 12 points au bout de 3 ans sans infraction."),
    ("À quel âge peut-on passer le permis B en France ?", "Dès 17 ans", ["Dès 16 ans", "Dès 18 ans seulement", "Dès 15 ans"],
     "Depuis 2024, on peut passer et obtenir le permis B dès 17 ans. La conduite accompagnée commence dès 15 ans."),
    ("Dès quel âge peut-on commencer la conduite accompagnée (AAC) ?", "15 ans", ["14 ans", "16 ans", "18 ans"],
     "L’apprentissage anticipé de la conduite peut commencer dès 15 ans."),
    ("Combien de bonnes réponses faut-il pour réussir l’examen du code (ETG) ?", "Au moins 35 sur 40", ["Au moins 30 sur 40", "Au moins 20 sur 40", "Au moins 40 sur 40"],
     "L’épreuve théorique générale compte 40 questions ; il faut au moins 35 bonnes réponses."),
    ("Combien de temps l’examen du code reste-t-il valable pour passer l’épreuve de conduite ?", "5 ans", ["1 an", "2 ans", "10 ans"],
     "Le code est valable 5 ans, dans la limite de 5 présentations à l’épreuve pratique."),
    ("Combien de points peut rapporter un stage de sensibilisation à la sécurité routière ?", "Jusqu’à 4 points", ["Jusqu’à 6 points", "Jusqu’à 2 points", "Tous les points"],
     "Un stage volontaire permet de récupérer jusqu’à 4 points, au plus une fois par an."),
    ("Que se passe-t-il quand un permis n’a plus aucun point ?", "Il est invalidé et le conducteur ne peut plus conduire", ["Il est prolongé d’un an", "Il redevient probatoire automatiquement",
     "Rien, il faut seulement payer"], "Un permis à 0 point est invalidé ; il faut attendre, puis repasser le permis."),
    ("Quel signe doit être placé à l’arrière de la voiture pendant la période probatoire ?", "Le disque « A »", ["Le disque « L »", "Un triangle rouge", "Un autocollant « 80 »"],
     "Le disque « A » (apprenti) doit être apposé à l’arrière pendant toute la période probatoire."),
    ("Que doit faire un jeune conducteur qui perd 3 points ou plus en une fois ?", "Suivre un stage de sensibilisation obligatoire", ["Repasser le code immédiatement",
     "Rien de particulier", "Changer de voiture"], "En période probatoire, une infraction qui fait perdre au moins 3 points oblige à suivre un stage dans les 4 mois."),
]
PER_TF = [
    "un permis a au maximum [12|6|10|15] points",
    "un permis probatoire commence avec [6|12|3|8] points",
    "sans AAC, la période probatoire dure [3 ans|2 ans|1 an|5 ans]",
    "après l’AAC, la période probatoire dure [2 ans|3 ans|1 an|6 mois]",
    "sans AAC, un jeune conducteur gagne [2 points|1 point|3 points|4 points] par an sans infraction",
    "après l’AAC, un jeune conducteur gagne [3 points|2 points|1 point|6 points] par an sans infraction",
    "on peut obtenir le permis B dès [17|16|18|15] ans",
    "l’examen du code compte [40|30|50|20] questions",
    "pour réussir le code, il faut au moins [35|30|25|40] bonnes réponses",
    "un stage de sensibilisation permet de récupérer jusqu’à [4|6|2|12] points",
    "pendant la période probatoire, le disque [« A »|« L »|« P »|« J »] est placé à l’arrière",
    "pour plusieurs infractions commises en même temps, on perd au maximum [8|6|12|4] points",
    ("un permis à 0 point est invalidé", "un permis à 0 point reste valable 6 mois"),
    ("le code reste valable 5 ans pour passer l’épreuve de conduite", "le code reste valable toute la vie"),
]

OFF = [("utiliser un téléphone tenu en main", 3), ("ne pas boucler sa ceinture", 3), ("griller un feu rouge", 4), ("ne pas marquer l’arrêt à un stop", 4),
       ("refuser la priorité à un autre véhicule", 4), ("ne pas céder le passage à un piéton qui traverse", 6), ("franchir une ligne continue", 3),
       ("chevaucher une ligne continue", 1), ("circuler sur la bande d’arrêt d’urgence", 3), ("ne pas respecter la distance de sécurité", 3),
       ("rouler en sens interdit", 4), ("conduire avec des écouteurs", 3), ("rouler 12 km/h au-dessus de la limite de 90 km/h", 1),
       ("rouler 25 km/h au-dessus de la limite de 80 km/h", 2), ("rouler 33 km/h au-dessus de la limite de 50 km/h", 3), ("stationner de façon dangereuse dans un virage", 3)]


def punkte(R, lv):
    o, p = R.choice(OFF)
    a = Pts(p)
    w = [x for x in ["1 point", "2 points", "3 points", "4 points", "6 points", "8 points"] if x != a]
    R.shuffle(w)
    return item("Combien de points fait perdre l’infraction suivante : %s ?" % o, a, w[:3], "%s : %s." % (o[:1].upper() + o[1:], pts(p)))


def punkte_sum(R, lv):
    n = R.choice([2, 3])
    offs = R.sample(OFF, n)
    tot = sum(p for _, p in offs)
    start = R.choice([12, 12, 10, 8, 6])
    rest = max(0, start - tot)
    k = R.randrange(2)
    lst = " ; ".join(o for o, _ in offs)
    if k == 0:
        r = opts_m(R, tot, [tot + 1, tot - 1, tot + 3, max(1, tot - 3), tot * 2], "points")
        if not r:
            return None
        return item("À des dates différentes, un conducteur commet ces infractions : %s. Combien de points perd-il au total ?" % lst, r[0], r[1],
                    " + ".join(str(p) for _, p in offs) + " = %d points." % tot)
    a = "%d point%s" % (rest, "s" if rest > 1 else "") if rest else "0 point : le permis est invalidé"
    w = ["%d points" % x for x in sorted({start, start - tot + 2, start - tot - 2, tot}) if 1 < x <= 12 and x != rest]
    w += ["0 point : le permis est invalidé"] if rest else []
    w = [x for x in dict.fromkeys(w) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Un conducteur a %d points. À des dates différentes, il commet : %s. Combien de points lui reste-t-il ?" % (start, lst), a, w[:3],
                "%d − (%s) = %d.%s" % (start, " + ".join(str(p) for _, p in offs), start - tot, " Un permis à 0 point est invalidé." if not rest else ""))


def probatoire(R, lv):
    aac = R.random() < 0.4
    y = R.randrange(1, 4) if not aac else R.randrange(1, 3)
    p = min(12, 6 + (3 if aac else 2) * y)
    a = "%d points" % p
    w = ["%d points" % x for x in sorted({6, 8, 9, 10, 12, 15}) if x != p]
    R.shuffle(w)
    return item("Tu as obtenu ton permis il y a %d an%s, %s, et tu n’as commis aucune infraction. Combien de points a ton permis ?"
                % (y, "s" if y > 1 else "", "après une conduite accompagnée (AAC)" if aac else "sans conduite accompagnée"), a, w[:3],
                "Départ : 6 points, puis +%d par année sans infraction%s : 6 + %d × %d = %d (maximum 12)." % (3 if aac else 2, " (AAC)" if aac else "", 3 if aac else 2, y, p))


def same_time(R, lv):
    offs = R.sample(OFF, 3)
    tot = sum(p for _, p in offs)
    if tot <= 8:
        return None
    a = "8 points"
    w = [x for x in dict.fromkeys(["%d points" % tot, "6 points", "12 points", "4 points", "10 points"]) if x != a]
    return item("Lors d’un même contrôle, un conducteur est verbalisé pour : %s. Combien de points peut-il perdre au maximum ?" % " ; ".join(o for o, _ in offs), a, w[:3],
                "Ces infractions font %d points, mais quand plusieurs infractions sont commises en même temps, on perd au plus 8 points." % tot)


# ================================================================ alcool, drogues et distractions
ALC_QA = [
    ("Quel est le taux d’alcool maximal autorisé pour un conducteur expérimenté ?", "0,5 g par litre de sang (0,25 mg par litre d’air expiré)",
     ["0,8 g par litre de sang", "0,2 g par litre de sang", "1 g par litre de sang"], "Au-delà de 0,5 g/L de sang, soit 0,25 mg/L d’air expiré, c’est une infraction."),
    ("Quel est le taux d’alcool maximal pour un conducteur en permis probatoire ?", "0,2 g par litre de sang (0,1 mg par litre d’air expiré)",
     ["0,5 g par litre de sang", "0,8 g par litre de sang", "Aucune limite"], "En pratique, le jeune conducteur ne doit pas boire du tout avant de conduire : un seul verre peut suffire à dépasser 0,2 g/L."),
    ("Qu’est-ce qui fait baisser le taux d’alcool dans le sang ?", "Seulement le temps", ["Un café bien fort", "Une douche froide", "Manger beaucoup après avoir bu"],
     "Le corps élimine l’alcool lentement, environ 0,10 à 0,15 g/L par heure. Rien n’accélère cette élimination."),
    ("Que risques-tu avec un taux entre 0,5 et 0,8 g/L de sang ?", "135 € d’amende, 6 points et l’immobilisation du véhicule", ["Un simple avertissement", "68 € et 1 point",
     "Rien si tu conduis prudemment"], "C’est une contravention : 135 €, 6 points retirés, et souvent suspension du permis."),
    ("Que risques-tu avec un taux de 0,8 g/L de sang ou plus ?", "C’est un délit : jusqu’à 4 500 €, 2 ans de prison et 6 points", ["135 € et 3 points", "Un simple avertissement",
     "68 € sans retrait de points"], "Au-delà de 0,8 g/L, c’est un délit jugé par le tribunal, avec suspension ou annulation possible du permis."),
    ("Que risques-tu si tu conduis après avoir consommé du cannabis ?", "C’est un délit : jusqu’à 4 500 €, 2 ans de prison et 6 points", ["135 € et 1 point",
     "Rien si tu as consommé la veille", "Seulement une amende de 35 €"], "Conduire après usage de stupéfiants est un délit, même si on se sent bien."),
    ("Que risques-tu pour l’usage d’un téléphone tenu en main en conduisant ?", "135 € et 3 points", ["35 € sans point", "68 € et 1 point", "750 € et 6 points"],
     "Tenir son téléphone en main en conduisant coûte 135 € et 3 points, même à l’arrêt au feu rouge."),
    ("Peux-tu téléphoner avec des écouteurs ou une oreillette en conduisant ?", "Non, c’est interdit", ["Oui, toujours", "Oui, en agglomération", "Oui, s’ils sont sans fil"],
     "Tout système porté à l’oreille est interdit en conduisant (135 € et 3 points)."),
    ("À quelle fréquence faut-il faire une pause sur un long trajet ?", "Toutes les 2 heures environ", ["Toutes les 6 heures", "Une fois par jour", "Seulement en cas de panne"],
     "Une pause d’au moins un quart d’heure toutes les 2 heures limite la fatigue."),
    ("Quel signe montre que tu es fatigué au volant ?", "Des bâillements et des yeux qui piquent", ["Une envie de chanter", "Une bonne humeur", "Une meilleure vue"],
     "Bâillements, yeux qui piquent, nuque raide, difficulté à garder sa trajectoire : il faut s’arrêter et se reposer."),
    ("Que signifie un pictogramme rouge (niveau 3) sur une boîte de médicament ?", "Ne pas conduire", ["Conduire avec prudence", "Aucun effet sur la conduite", "Conduire seulement de jour"],
     "Niveau 1 jaune : soyez prudent. Niveau 2 orange : soyez très prudent. Niveau 3 rouge : attention, danger, ne pas conduire."),
    ("Que faire si on est fatigué sur l’autoroute ?", "S’arrêter sur une aire et dormir un peu", ["Ouvrir la fenêtre et continuer", "Mettre la musique fort", "Rouler plus vite pour arriver plus tôt"],
     "Seul le sommeil combat la fatigue. Une sieste de 15 à 20 minutes peut suffire à repartir."),
]
ALC_TF = [
    "le taux d’alcool maximal pour un conducteur expérimenté est de [0,5|0,8|0,2|1] g par litre de sang",
    "le taux d’alcool maximal en permis probatoire est de [0,2|0,5|0,8|0,1] g par litre de sang",
    "0,5 g par litre de sang correspond à [0,25|0,5|1|0,1] mg par litre d’air expiré",
    "le corps élimine environ [0,10 à 0,15|1 à 1,5|0,5 à 0,8|0,01] g d’alcool par litre de sang par heure",
    "un taux entre 0,5 et 0,8 g/L de sang fait perdre [6 points|3 points|1 point|4 points]",
    "à partir de 0,8 g/L de sang, l’alcool au volant est [un délit|une simple amende|toléré|sans sanction]",
    "le téléphone tenu en main au volant coûte [3 points|1 point|6 points|4 points]",
    "les écouteurs et l’oreillette au volant sont [interdits|permis|conseillés|permis en ville]",
    "sur un long trajet, on fait une pause toutes les [2|6|8|12] heures environ",
    "un pictogramme rouge de niveau 3 sur un médicament signifie [ne pas conduire|conduire prudemment|aucun danger|conduire de nuit]",
    "seul [le temps|le café|la douche|un repas] fait baisser le taux d’alcool",
    "conduire après usage de stupéfiants fait perdre [6 points|3 points|1 point|2 points]",
    ("la fatigue et l’alcool allongent le temps de réaction", "un café annule l’effet de l’alcool"),
    ("un seul verre peut suffire à dépasser 0,2 g/L", "un jeune conducteur peut boire deux verres sans risque"),
]


def blood(R, lv):
    n = R.choice([1, 2, 3, 4, 5])
    h = R.choice([0, 1, 2, 3, 4])
    young = R.random() < 0.4
    t = max(0.0, n * 0.25 - 0.15 * h)
    lim = 0.2 if young else 0.5
    if abs(t - lim) < 0.03:
        return None
    k = R.randrange(2)
    if k == 0:
        if t == 0:
            return None
        ws = [x for x in dict.fromkeys(round(c, 2) for c in [n * 0.25, t + 0.15, t + 0.3, t - 0.15, 0.15 * h, t + 0.1]) if x > 0 and abs(x - t) > 0.01]
        R.shuffle(ws)
        if len(ws) < 3:
            return None
        r = (n2(t) + " g/L", [n2(x) + " g/L" for x in ws[:3]])
        return item("On compte environ 0,25 g/L par verre standard et on élimine environ 0,15 g/L par heure. Tu bois %d verre%s, %s. Quel est ton taux estimé ?"
                    % (n, "s" if n > 1 else "", "puis tu prends le volant aussitôt" if h == 0 else "puis tu attends %d heure%s" % (h, "s" if h > 1 else "")), r[0], r[1],
                    "%d × 0,25 = %s g/L ; %d × 0,15 = %s g/L ; %s − %s ≈ %s g/L." % (n, n2(n * 0.25), h, n2(0.15 * h), n2(n * 0.25), n2(0.15 * h), n2(t)))
    ok = t < lim
    a = "Oui, mon taux estimé est sous la limite" if ok else "Non, mon taux estimé dépasse la limite"
    w = [x for x in ["Oui, mon taux estimé est sous la limite", "Non, mon taux estimé dépasse la limite", "Oui, si je bois un café", "Oui, si je roule doucement"] if x != a]
    return item("%s On compte environ 0,25 g/L par verre et 0,15 g/L éliminé par heure. Tu as bu %d verre%s %s. Peux-tu conduire ?"
                % ("Tu es en permis probatoire (limite 0,2 g/L)." if young else "Tu as ton permis depuis 10 ans (limite 0,5 g/L).", n, "s" if n > 1 else "",
                   "à l’instant" if h == 0 else "il y a %d heure%s" % (h, "s" if h > 1 else "")), a, w,
                "Taux estimé : %s g/L. Limite : %s g/L. Ce n’est qu’une estimation : le plus sûr est de ne pas boire avant de conduire." % (n2(t), n2(lim)))


def conv(R, lv):
    if R.random() < 0.5:
        g = R.choice([0.2, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2])
        a = "%s mg/L d’air expiré" % n2(g / 2)
        w = ["%s mg/L d’air expiré" % n2(x) for x in sorted({g, g * 2, g / 4, g / 2 + 0.2}) if abs(x - g / 2) > 0.01]
        return item("Un taux de %s g par litre de sang correspond à combien dans l’air expiré ?" % n2(g), a, w[:3],
                    "On divise par 2 : %s g/L de sang = %s mg/L d’air expiré." % (n2(g), n2(g / 2)))
    m = R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
    a = "%s g/L de sang" % n2(m * 2)
    w = ["%s g/L de sang" % n2(x) for x in sorted({m, m * 4, m / 2, m * 2 + 0.3}) if abs(x - m * 2) > 0.01]
    return item("L’éthylomètre indique %s mg par litre d’air expiré. À combien cela correspond-il dans le sang ?" % n2(m), a, w[:3],
                "On multiplie par 2 : %s mg/L d’air = %s g/L de sang." % (n2(m), n2(m * 2)))


def sanction(R, lv):
    t = R.choice([0.3, 0.4, 0.6, 0.7, 0.9, 1.1, 1.4])
    young = R.random() < 0.35
    lim = 0.2 if young else 0.5
    if t < lim:
        a = "Pas d’infraction liée au taux"
    elif t < 0.8:
        a = "Contravention : 135 € et 6 points"
    else:
        a = "Délit : jusqu’à 4 500 €, 2 ans de prison et 6 points"
    w = [x for x in ["Pas d’infraction liée au taux", "Contravention : 135 € et 6 points", "Délit : jusqu’à 4 500 €, 2 ans de prison et 6 points", "Amende de 35 € sans point"] if x != a]
    return item("%s Un contrôle mesure %s g d’alcool par litre de sang. Quelle est la sanction prévue ?" % (
        "Tu es en permis probatoire." if young else "Tu as ton permis depuis longtemps.", n2(t)), a, w,
        "Limite : %s g/L. De la limite à 0,8 g/L : contravention (135 €, 6 points). À partir de 0,8 g/L : délit." % n2(lim))


def phone(R, lv):
    s = R.choice([("téléphoner en tenant ton téléphone à la main", "Interdit : 135 € et 3 points"),
                  ("écrire un message à l’arrêt à un feu rouge, moteur allumé", "Interdit : 135 € et 3 points"),
                  ("téléphoner avec une oreillette Bluetooth", "Interdit : 135 € et 3 points"),
                  ("suivre le GPS fixé sur un support, sans le manipuler", "Permis"),
                  ("regarder une vidéo sur un écran placé dans ton champ de vision", "Interdit : 1 500 € et 3 points"),
                  ("téléphoner après t’être garé sur une place de stationnement, moteur coupé", "Permis")])
    a = s[1]
    w = pick3(R, ["Interdit : 135 € et 3 points", "Permis", "Interdit : 1 500 € et 3 points", "Interdit : 35 € sans point", "Permis seulement en agglomération"], a)
    return item("En conduisant, tu veux %s. Est-ce permis ?" % s[0], a, w,
                "Téléphone tenu en main ou système à l’oreille : 135 € et 3 points, même à l’arrêt au feu. Écran autre que l’aide à la conduite : 1 500 € et 3 points. "
                "Le GPS sur un support est permis ; téléphoner une fois garé moteur coupé aussi.")


def fatigue(R, lv):
    d = R.choice([300, 400, 500, 600, 700, 800, 900])
    v = R.choice([90, 100, 110])
    h = d / v
    n = int(h // 2)
    if h % 2 == 0:
        n -= 1
    if n < 1:
        return None
    a = "Au moins %d" % n
    w = ["Au moins %d" % x for x in sorted({max(0, n - 1), n + 1, n + 2, 0}) if x != n]
    R.shuffle(w)
    return item("Tu dois parcourir %d km à environ %d km/h de moyenne. Avec une pause toutes les 2 heures, combien de pauses fais-tu au minimum ?" % (d, v), a, w[:3],
                "Durée ≈ %d ÷ %d ≈ %s h de route. Une pause toutes les 2 heures : au moins %d pause%s." % (d, v, num(h), n, "s" if n > 1 else ""))


# ================================================================ passagers et usagers vulnérables
PAS_QA = [
    ("Jusqu’à quel âge un enfant doit-il être installé dans un siège adapté (dispositif de retenue) ?", "Jusqu’à 10 ans", ["Jusqu’à 3 ans", "Jusqu’à 6 ans", "Jusqu’à 14 ans"],
     "Un enfant de moins de 10 ans doit être attaché dans un dispositif adapté à son poids et à sa taille."),
    ("Un enfant de moins de 10 ans peut-il voyager à l’avant ?", "Non, sauf exceptions (bébé dos à la route avec airbag désactivé, voiture sans places arrière…)",
     ["Oui, toujours", "Oui, s’il porte la ceinture", "Oui, sur les trajets courts"], "Les enfants de moins de 10 ans voyagent à l’arrière, sauf cas prévus par le code."),
    ("Tu installes un siège bébé dos à la route à l’avant. Que dois-tu faire ?", "Désactiver l’airbag passager", ["Laisser l’airbag activé", "Mettre le siège face à la route", "Retirer la ceinture"],
     "Un airbag qui se déclenche devant un siège dos à la route peut gravement blesser le bébé."),
    ("Un passager de 15 ans n’a pas bouclé sa ceinture. Qui est sanctionné ?", "Le conducteur", ["Le passager", "Les parents seulement", "Personne"],
     "Le conducteur doit s’assurer que les passagers de moins de 18 ans sont attachés. Un passager majeur paie sa propre amende."),
    ("Quelle sanction pour un conducteur qui ne porte pas sa ceinture ?", "135 € et 3 points", ["35 € sans point", "68 € et 1 point", "750 € et 6 points"],
     "Ne pas boucler sa ceinture coûte 135 € et 3 points au conducteur."),
    ("Que doit faire un automobiliste devant un sas vélo au feu rouge ?", "S’arrêter avant le sas, sur la première ligne", ["S’arrêter dans le sas", "Passer au rouge",
     "Klaxonner pour faire avancer les vélos"], "Le sas vélo est réservé aux cyclistes : la voiture s’arrête avant."),
    ("Que signifie le panonceau « Cédez-le-passage cycliste au feu » ?", "Les cyclistes peuvent passer au feu rouge dans la direction indiquée en cédant le passage",
     ["Les voitures peuvent passer au rouge", "Les vélos sont interdits", "Les vélos sont toujours prioritaires"],
     "Ce panonceau ne concerne que les cyclistes ; l’automobiliste respecte le feu."),
    ("Dans une rue à sens unique avec le panonceau « sauf cycles », que peux-tu rencontrer ?", "Des cyclistes qui roulent en sens inverse", ["Uniquement des piétons", "Des voitures en sens inverse",
     "Aucun véhicule"], "C’est un double sens cyclable : les vélos peuvent circuler dans les deux sens."),
    ("Quel âge minimum pour conduire une trottinette électrique ?", "14 ans", ["12 ans", "16 ans", "18 ans"],
     "Les engins de déplacement personnel motorisés sont interdits aux moins de 14 ans et limités à 25 km/h."),
    ("Où une trottinette électrique peut-elle circuler en agglomération ?", "Sur les pistes et bandes cyclables, ou sur la chaussée là où la vitesse est limitée à 50 km/h au plus",
     ["Sur le trottoir", "Sur l’autoroute", "Partout, y compris dans les parcs sans règle"], "Le trottoir est interdit aux trottinettes électriques, sauf à la main."),
    ("Un car scolaire est arrêté avec ses feux de détresse. Que fais-tu ?", "Je ralentis fortement : des enfants peuvent traverser", ["Je klaxonne", "Je le dépasse vite",
     "Je continue à la même vitesse"], "Un enfant peut surgir devant ou derrière le car."),
    ("Comment ouvrir sa portière pour voir les cyclistes arriver ?", "Avec la main opposée à la portière, ce qui oblige à se retourner", ["D’un coup sec", "Sans regarder", "En klaxonnant d’abord"],
     "Cette « ouverture à la hollandaise » fait tourner le buste et la tête vers l’arrière."),
]
PAS_TF = [
    "un enfant doit être installé dans un siège adapté jusqu’à [10|3|6|14] ans",
    "devant un siège bébé dos à la route à l’avant, on [désactive l’airbag|laisse l’airbag activé|retire la ceinture|met le siège face à la route]",
    "pour un passager mineur non attaché, est sanctionné [le conducteur|le passager|personne|le propriétaire de la voiture]",
    "ne pas boucler sa ceinture coûte au conducteur [3 points|1 point|6 points|2 points]",
    "au feu rouge, la voiture s’arrête [avant le sas vélo|dans le sas vélo|après le feu|sur le passage piéton]",
    "les trottinettes électriques sont interdites aux moins de [14|12|16|18] ans",
    "les trottinettes électriques sont limitées à [25|45|15|50] km/h",
    "sur le trottoir, la trottinette électrique est [interdite, sauf à la main|permise|conseillée|permise jusqu’à 25 km/h]",
    "dans une rue à sens unique « sauf cycles », les vélos peuvent rouler [dans les deux sens|seulement dans le sens unique|sur le trottoir|nulle part]",
    "pour dépasser un cycliste hors agglomération, on laisse au moins [1,5 m|1 m|50 cm|3 m]",
    "ne pas céder le passage à un piéton coûte [6 points|3 points|1 point|4 points]",
    "pour voir les cyclistes, on ouvre la portière avec la main [opposée|la plus proche|gauche toujours|droite toujours]",
    ("le panonceau « Cédez-le-passage cycliste au feu » ne concerne que les cyclistes", "le panonceau « Cédez-le-passage cycliste au feu » permet aux voitures de passer au rouge"),
    ("près d’un car scolaire arrêté, il faut s’attendre à des enfants qui traversent", "un car scolaire arrêté n’impose aucune prudence particulière"),
]

AGES = [(1, "dans un siège dos à la route"), (3, "dans un siège face à la route avec harnais"), (6, "sur un siège rehausseur avec dossier"), (9, "sur un rehausseur"),
        (11, "avec la ceinture, comme un adulte, s’il est assez grand"), (12, "avec la ceinture, comme un adulte, s’il est assez grand")]


def child(R, lv):
    age, how = R.choice(AGES)
    k = R.randrange(2)
    if k == 0:
        front = age < 10
        a = "Non, il doit voyager à l’arrière" if front else "Oui, avec la ceinture bien réglée"
        if age < 2:
            a = "Seulement dos à la route avec l’airbag passager désactivé"
        w = [x for x in ["Non, il doit voyager à l’arrière", "Oui, avec la ceinture bien réglée", "Seulement dos à la route avec l’airbag passager désactivé",
                         "Oui, s’il est sur les genoux d’un adulte"] if x != a]
        return item("Ton passager a %d an%s. Les places arrière sont libres. Peut-il s’asseoir à l’avant ?" % (age, "s" if age > 1 else ""), a, w,
                    "Avant 10 ans, l’enfant voyage à l’arrière, sauf un bébé dos à la route avec l’airbag désactivé. Jamais sur les genoux d’un adulte.")
    a = how[:1].upper() + how[1:]
    w = [x[1][:1].upper() + x[1][1:] for x in AGES if x[1] != how] + ["Sur les genoux d’un adulte"]
    w = list(dict.fromkeys(w))
    R.shuffle(w)
    return item("Comment installer en général un enfant de %d an%s en voiture ?" % (age, "s" if age > 1 else ""), a, w[:3],
                "Le dispositif dépend de la taille et du poids : dos à la route pour les bébés, puis siège à harnais, puis rehausseur jusqu’à environ 10 ans.")


BELT = [("toi, le conducteur, tu n’as pas bouclé ta ceinture", "Moi, le conducteur : 135 € et 3 points"),
        ("ton passager de 16 ans n’a pas bouclé sa ceinture", "Moi, le conducteur : 135 €"),
        ("ton passager de 30 ans n’a pas bouclé sa ceinture", "Le passager : 135 €"),
        ("ton enfant de 5 ans voyage sans siège adapté", "Moi, le conducteur : 135 €")]


def belt(R, lv):
    s, a = R.choice(BELT)
    w = [x for x in ["Moi, le conducteur : 135 € et 3 points", "Moi, le conducteur : 135 €", "Le passager : 135 €", "Personne, ce n’est pas obligatoire"] if x != a]
    return item("Lors d’un contrôle, %s. Qui est sanctionné, et comment ?" % s, a, w,
                "Le conducteur répond des passagers de moins de 18 ans ; un passager majeur paie lui-même. Le conducteur perd 3 points seulement pour sa propre ceinture.")


VUL = [("un cycliste roule devant toi dans une rue étroite en agglomération", "Rester derrière jusqu’à pouvoir laisser au moins 1 m en le dépassant"),
       ("une personne âgée commence à traverser lentement hors d’un passage piéton", "Ralentir, m’arrêter si besoin et la laisser traverser"),
       ("un enfant joue au ballon au bord du trottoir", "Ralentir et être prêt à freiner"),
       ("un cavalier marche sur l’accotement hors agglomération", "Ralentir, ne pas klaxonner et laisser au moins 1,5 m en le dépassant"),
       ("une trottinette électrique arrive sur la piste cyclable à ta droite au moment où tu tournes à droite", "La laisser passer avant de tourner"),
       ("un troupeau de vaches traverse la route", "M’arrêter et attendre que le troupeau ait traversé")]


def vulnerable(R, lv):
    s, a = R.choice(VUL)
    w = pick3(R, [x[1] for x in VUL] + ["Klaxonner pour qu’il se pousse", "Le frôler, car il est sur ma route"], a)
    return item("%s. Que fais-tu ?" % (s[:1].upper() + s[1:]), a, w,
                "Les usagers vulnérables (piétons, cyclistes, cavaliers, enfants) n’ont pas de carrosserie : on ralentit, on garde de la distance et on leur laisse le passage.")


TIME = ["", "C’est la sortie de l’école.", "Il fait nuit.", "Il pleut.", "C’est samedi matin, jour de marché.", "Tu es un peu en retard.",
        "Il y a du vent.", "Il est 8 h du matin."]
EDPM = [("ton voisin de 13 ans veut rouler en trottinette électrique sur la piste cyclable", "Non, c’est interdit avant 14 ans"),
        ("ta cousine de 16 ans roule en trottinette électrique sur la piste cyclable à 20 km/h", "Oui, c’est permis"),
        ("un adulte roule en trottinette électrique sur le trottoir", "Non, le trottoir lui est interdit, sauf à la main"),
        ("deux amis montent ensemble sur la même trottinette électrique", "Non, une trottinette électrique ne transporte qu’une personne"),
        ("un adulte pousse sa trottinette électrique à la main sur le trottoir", "Oui, c’est permis"),
        ("un adulte roule en trottinette électrique à 35 km/h sur la piste cyclable", "Non, elle est limitée à 25 km/h")]


def edpm(R, lv):
    s, a = R.choice(EDPM)
    w = pick3(R, [x[1] for x in EDPM] + ["Oui, s’il porte un casque"], a)
    w = [x for x in w if not (x.startswith("Oui") and a.startswith("Oui"))] or w
    w = (w + [x for x in ["Non, c’est interdit avant 14 ans", "Oui, s’il porte un casque", "Non, elle est limitée à 25 km/h"] if x != a and x not in w])[:3]
    return item("En ville, %s. Est-ce permis ?" % s, a, w,
                "Trottinette électrique : à partir de 14 ans, 25 km/h au plus, une seule personne, pas sur le trottoir (sauf à la main).")


DOOR = [("ouvrir ta portière côté route après t’être garé", "Regarder dans le rétroviseur puis ouvrir avec la main opposée en me retournant"),
        ("faire descendre un enfant", "Le faire descendre côté trottoir"),
        ("tourner à droite alors qu’un cycliste arrive à ta droite", "Contrôler l’angle mort et laisser passer le cycliste"),
        ("doubler un car scolaire arrêté avec ses feux de détresse", "Ralentir fortement et m’attendre à des enfants qui traversent"),
        ("passer devant un passage piéton où une personne attend", "M’arrêter et la laisser traverser")]


def door(R, lv):
    s, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Faire vite pour ne gêner personne", "Klaxonner pour prévenir"], a)
    return item("Tu dois %s. Que fais-tu ?" % s, a, w, "Piétons, cyclistes et enfants sont vulnérables : regarde avant d’agir, ralentis et laisse-leur le passage.")


# ================================================================ météo, nuit, accidents et équipements
MET_QA = [
    ("Quand utilises-tu les feux de brouillard arrière ?", "Seulement par brouillard ou chute de neige", ["Par temps de pluie", "La nuit sur autoroute", "Dans un tunnel éclairé"],
     "Les feux de brouillard arrière éblouissent : ils ne servent que par brouillard ou neige, jamais pour la pluie seule."),
    ("Quelle est la portée des feux de croisement ?", "Environ 30 mètres", ["Environ 100 mètres", "Environ 10 mètres", "Environ 300 mètres"],
     "Les feux de croisement éclairent environ 30 m ; les feux de route au moins 100 m."),
    ("Quand dois-tu passer des feux de route aux feux de croisement ?", "Quand je croise ou suis un autre véhicule", ["Seulement en agglomération", "Jamais la nuit", "Seulement sous la pluie"],
     "On passe en feux de croisement pour ne pas éblouir ceux qui arrivent en face ou que l’on suit."),
    ("Que fais-tu en cas d’aquaplaning ?", "Lever le pied et tenir fermement le volant, sans freiner brusquement", ["Freiner fort", "Accélérer", "Donner un coup de volant"],
     "Les pneus ne touchent plus la route : on relâche l’accélérateur et on garde le volant droit jusqu’à ce qu’ils accrochent de nouveau."),
    ("Quelle est la profondeur minimale des rainures des pneus ?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"],
     "En dessous de 1,6 mm, le pneu est usé et ne chasse plus l’eau : il faut le changer."),
    ("Quels équipements sont obligatoires dans une voiture ?", "Un gilet de haute visibilité et un triangle de présignalisation", ["Un extincteur et une trousse de secours",
     "Un éthylotest électronique", "Des chaînes toute l’année"], "Le gilet et le triangle sont obligatoires ; le gilet doit être accessible sans sortir de la voiture."),
    ("À quelle distance poser le triangle de présignalisation ?", "Au moins 30 mètres avant le véhicule ou l’obstacle", ["5 mètres", "Juste à côté de la voiture", "1 kilomètre"],
     "Le triangle se place à au moins 30 m, si on peut le faire sans danger. Sur autoroute, on y renonce si c’est dangereux."),
    ("Que signifient les trois lettres PAS en premiers secours ?", "Protéger, Alerter, Secourir", ["Prévenir, Attendre, Soigner", "Partir, Appeler, Sortir", "Pousser, Aider, Soulever"],
     "On protège d’abord pour éviter un suraccident, puis on alerte les secours, puis on secourt les victimes."),
    ("Quel numéro composer pour joindre les secours depuis toute l’Europe ?", "Le 112", ["Le 15", "Le 3018", "Le 0800"],
     "Le 112 fonctionne dans toute l’Union européenne. En France : 15 (SAMU), 17 (police), 18 (pompiers), 114 (par SMS)."),
    ("Que fais-tu pour une victime inconsciente qui respire ?", "La mettre en position latérale de sécurité (PLS)", ["Lui donner à boire", "La faire marcher", "La laisser sur le dos sans surveiller"],
     "La PLS évite que la victime s’étouffe. On surveille sa respiration jusqu’à l’arrivée des secours."),
    ("Que fais-tu pour un motard accidenté qui porte son casque ?", "Ne pas retirer son casque, sauf s’il ne respire pas", ["Retirer le casque tout de suite", "Le relever pour qu’il marche",
     "Lui donner à boire"], "Retirer le casque peut aggraver une blessure de la colonne vertébrale."),
    ("Quand a lieu le premier contrôle technique d’une voiture neuve ?", "Dans les 6 mois avant ses 4 ans", ["Après 1 an", "Après 10 ans", "Jamais pour une voiture neuve"],
     "Le premier contrôle technique a lieu avant les 4 ans de la voiture, puis tous les 2 ans."),
]
MET_TF = [
    "les feux de brouillard arrière servent [seulement par brouillard ou neige|par temps de pluie|la nuit sur autoroute|dans les tunnels]",
    "les feux de croisement éclairent à environ [30|100|10|300] mètres",
    "la profondeur minimale des rainures d’un pneu est de [1,6|0,5|3|5] mm",
    "le triangle de présignalisation se place à au moins [30|5|1|300] mètres",
    "le gilet de haute visibilité doit être [accessible sans sortir de la voiture|rangé dans le coffre|porté seulement la nuit|facultatif]",
    "le numéro d’urgence européen est le [112|15|17|18]",
    "le SAMU se joint au [15|17|18|114]",
    "les pompiers se joignent au [18|15|17|112 seulement]",
    "une victime inconsciente qui respire est mise en [position latérale de sécurité|position assise|position debout|position sur le ventre]",
    "en cas d’aquaplaning, on [lève le pied et tient le volant|freine fort|accélère|donne un coup de volant]",
    "le premier contrôle technique a lieu avant les [4|2|6|10] ans de la voiture",
    "après le premier contrôle, la voiture repasse le contrôle technique tous les [2|4|3|5] ans",
    ("on ne retire pas le casque d’un motard accidenté, sauf s’il ne respire pas", "on retire toujours le casque d’un motard accidenté"),
    ("en premiers secours, on protège d’abord la zone de l’accident", "en premiers secours, on déplace d’abord les blessés"),
]

LIGHTS = [("Il fait nuit sur une route de campagne sans éclairage et personne n’arrive en face", "Les feux de route"),
          ("Il fait nuit sur une route de campagne et une voiture arrive en face", "Les feux de croisement"),
          ("Un brouillard épais réduit la visibilité à 40 m", "Les feux de croisement et les feux de brouillard"),
          ("Il pleut fort de jour, mais il n’y a pas de brouillard", "Les feux de croisement"),
          ("Tu suis une voiture de près la nuit hors agglomération", "Les feux de croisement"),
          ("Tu traverses un tunnel", "Les feux de croisement")]


def phares(R, lv):
    s, a = R.choice(LIGHTS)
    w = pick3(R, ["Les feux de route", "Les feux de croisement", "Les feux de croisement et les feux de brouillard", "Les feux de brouillard arrière seuls",
                  "Aucun feu", "Les feux de détresse"], a)
    return item("%s. Quels feux allumes-tu ?" % s, a, w,
                "Feux de route sur route non éclairée quand personne n’est ébloui ; feux de croisement quand on croise ou suit quelqu’un, sous la pluie et dans les tunnels ; "
                "feux de brouillard seulement par brouillard ou neige.")


CALL = [("une voiture est en feu", "Le 18 (pompiers)"), ("un blessé grave ne réagit plus", "Le 15 (SAMU)"), ("tu es témoin d’un délit de fuite", "Le 17 (police ou gendarmerie)"),
        ("tu es sourd ou tu ne peux pas parler", "Le 114 (par SMS)"), ("tu es à l’étranger, dans un autre pays européen", "Le 112")]


def call(R, lv):
    s, a = R.choice(CALL)
    w = [x for x in ["Le 18 (pompiers)", "Le 15 (SAMU)", "Le 17 (police ou gendarmerie)", "Le 114 (par SMS)", "Le 112"] if x != a]
    R.shuffle(w)
    return item("Sur la route, %s. Quel numéro est le plus adapté ?" % s, a, w[:3],
                "15 : SAMU. 17 : police ou gendarmerie. 18 : pompiers. 112 : urgence européenne, depuis tout pays. 114 : par SMS, pour les personnes sourdes ou qui ne peuvent pas parler.")


PAS_STEPS = ["Protéger", "Alerter", "Secourir"]
PAS_ACT = [("allumer les feux de détresse et placer le triangle", "Protéger"), ("appeler le 15 ou le 112", "Alerter"), ("mettre une victime inconsciente qui respire en PLS", "Secourir"),
           ("enfiler le gilet avant de sortir de la voiture", "Protéger"), ("indiquer le lieu exact et le nombre de blessés au téléphone", "Alerter"),
           ("comprimer une plaie qui saigne beaucoup", "Secourir"), ("couper le contact des voitures accidentées", "Protéger")]


def pas(R, lv):
    s, a = R.choice(PAS_ACT)
    w = [x for x in PAS_STEPS if x != a] + ["Attendre"]
    return item("Sur un accident, tu dois %s. À quelle étape de « PAS » cela correspond-il ?" % s, a, w,
                "Protéger (éviter un suraccident), Alerter (prévenir les secours avec un message précis), Secourir (gestes de premiers secours).")


def triangle(R, lv):
    v = R.choice([50, 70, 80, 90])
    d = R.choice([10, 20, 30, 40, 60])
    ok = d >= 30
    a = "Oui, au moins 30 m" if ok else "Non, il faut au moins 30 m"
    w = [x for x in ["Oui, au moins 30 m", "Non, il faut au moins 30 m", "Oui, 5 m suffisent", "Non, il faut au moins 500 m"] if x != a]
    return item("Ta voiture est en panne sur une route limitée à %d km/h. Tu poses le triangle à %d m derrière elle. Est-ce suffisant ?" % (v, d), a, w,
                "Le triangle se place à au moins 30 m du véhicule, et plus loin si un virage ou une côte cache la voiture. Sur autoroute, on ne le pose que si c’est sans danger.")


def conso(R, lv):
    c = R.choice([5, 6, 7, 8])
    d = R.choice([150, 200, 300, 400, 450, 600])
    p = R.choice([1.7, 1.8, 1.9])
    L = c * d / 100
    if R.random() < 0.5:
        r = opts_m(R, L, [L * 2, L / 2, c * d / 10, L + 5], "L")
        if not r:
            return None
        return item("Ta voiture consomme %d L aux 100 km. Combien de litres faut-il pour faire %d km ?" % (c, d), r[0], r[1],
                    "%d × %d ÷ 100 = %s L." % (c, d, num(L)))
    cost = round(L * p, 2)
    ws = [x for x in dict.fromkeys(round(c_, 2) for c_ in [cost * 2, cost / 2, cost + 10, L, cost * 1.5]) if abs(x - cost) > 0.5]
    R.shuffle(ws)
    r = (n2(cost) + " €", [n2(x) + " €" for x in ws[:3]])
    return item("Ta voiture consomme %d L aux 100 km et le carburant coûte %s € le litre. Combien coûte un trajet de %d km ?" % (c, n2(p), d), r[0], r[1],
                "%d × %d ÷ 100 = %s L ; × %s € = %s €." % (c, d, num(L), n2(p), n2(cost)))


def tyre(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0])
    ok = mm >= 1.6
    a = "Non, le pneu est encore au-dessus du minimum" if ok else "Oui, il est sous le minimum de 1,6 mm"
    w = [x for x in ["Non, le pneu est encore au-dessus du minimum", "Oui, il est sous le minimum de 1,6 mm", "Non, le minimum est de 0,5 mm", "Oui, le minimum est de 5 mm"] if x != a]
    return item("Les rainures de ton pneu mesurent %s mm. Dois-tu le changer obligatoirement ?" % num(mm), a, w,
                "La loi impose au moins 1,6 mm. Mais l’adhérence sur route mouillée baisse bien avant : on conseille de changer vers 3 mm.")


UNITS = [
    U("permis-probatoire-et-points", 1, "Permis probatoire et points : capital, retraits et récupération", "Permis et points",
      "Code de la route : permis à points, période probatoire, conduite accompagnée, retraits de points par infraction, stage, invalidation et examen du code. 1000 questions corrigées.",
      "6 points au départ, 12 au bout de 2 ou 3 ans", "Capital de points du jeune conducteur, retraits par infraction, maximum de 8 points à la fois, stage de récupération et examen du code.",
      "Permis à points, période probatoire, sanctions en points et épreuve théorique générale",
      ["Le permis probatoire commence avec <b>6 points</b> : +2 par an sans infraction (3 ans), ou <b>+3 par an</b> après la conduite accompagnée (2 ans), jusqu’à <b>12</b>.",
       "Chaque infraction coûte des points : téléphone en main <b>3</b>, feu rouge ou stop <b>4</b>, piéton non respecté <b>6</b>. Plusieurs infractions en même temps : <b>8 points</b> au plus.",
       "Un <b>stage</b> rend jusqu’à <b>4 points</b>. À <b>0 point</b>, le permis est invalidé."],
      [("Tu as ton permis depuis 2 ans, sans AAC, sans infraction. Combien de points ?", ["6 au départ", "+2 par an : 6 + 2 × 2 = 10"], "10 points")],
      ["Croire qu’on a 12 points dès l’obtention du permis.", "Additionner les points de plusieurs infractions commises en même temps au-delà de 8.",
       "Penser qu’un stage rend tous les points."],
      [("Comment récupérer ses points sans stage ?", "En ne commettant aucune nouvelle infraction pendant un certain délai (6 mois pour un point perdu pour une petite infraction, 2 ou 3 ans pour retrouver tout le capital)."),
       ("Que faire après une perte de 3 points en permis probatoire ?", "Suivre le stage de sensibilisation obligatoire dans les 4 mois.")],
      dict(qa=PER_QA, tf=PER_TF, topic="le permis à points"),
      [(18, ctx(punkte, GENL)), (22, ctx(punkte_sum, GENL)), (16, probatoire), (8, ctx(same_time, GENL))]),
    U("alcool-drogues-et-distractions", 2, "Alcool, drogues, téléphone et fatigue au volant", "Alcool et distractions",
      "Code de la route : taux d’alcool, permis probatoire, sanctions, stupéfiants, téléphone et écrans, oreillettes, fatigue et médicaments. 1000 questions corrigées.",
      "0,5 g/L, et 0,2 g/L en permis probatoire", "Taux d’alcool et conversion sang/air, estimation du taux, sanctions, drogues, téléphone, écrans, fatigue et pictogrammes des médicaments.",
      "Alcool, stupéfiants, médicaments, téléphone et fatigue : règles et sanctions",
      ["Limite d’alcool : <b>0,5 g/L de sang</b> (0,25 mg/L d’air), et <b>0,2 g/L</b> en permis probatoire. Pour passer du sang à l’air, on <b>divise par 2</b>.",
       "De la limite à 0,8 g/L : <b>135 € et 6 points</b>. À partir de 0,8 g/L : <b>délit</b>. Seul le <b>temps</b> fait baisser le taux.",
       "Téléphone tenu en main ou oreillette : <b>135 € et 3 points</b>. Fatigue : une pause toutes les <b>2 heures</b>."],
      [("Tu bois 3 verres. Combien d’heures pour revenir à 0,5 g/L, en comptant 0,25 g/L par verre et 0,15 g/L éliminé par heure ?",
        ["3 × 0,25 = 0,75 g/L", "0,75 − 0,5 = 0,25 g/L à éliminer", "0,25 ÷ 0,15 ≈ 1,7 heure"], "Près de 2 heures (et bien plus pour revenir à 0)")],
      ["Croire qu’un café ou une douche fait baisser le taux.", "Téléphoner avec une oreillette en pensant que c’est permis.", "Lutter contre le sommeil en ouvrant la fenêtre au lieu de s’arrêter."],
      [("Combien de temps attendre après avoir bu ?", "Il n’y a pas de règle sûre : l’élimination varie selon les personnes. Le plus sûr est de ne pas boire du tout avant de conduire."),
       ("Le GPS est-il permis ?", "Oui, s’il est fixé et sert d’aide à la conduite. Les autres écrans dans le champ de vision du conducteur sont interdits.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="l’alcool et les distractions"),
      [(20, ctx(blood, GEN)), (10, ctx(conv, GEN)), (14, ctx(sanction, GEN)), (14, ctx(phone, GEN)), (10, ctx(fatigue, GEN))]),
    U("passagers-et-usagers-vulnerables", 3, "Passagers, enfants et usagers vulnérables", "Passagers et usagers vulnérables",
      "Code de la route : ceinture, sièges enfants et airbag, responsabilité du conducteur, cyclistes, sas vélo, trottinettes électriques, piétons et cars scolaires. 1000 questions corrigées.",
      "Ceinture pour tous, siège adapté avant 10 ans", "Ceinture et sanctions, sièges enfants et airbag, cyclistes et sas vélo, double sens cyclable, trottinettes, piétons et cars scolaires.",
      "Sécurité des passagers et partage de la route avec les usagers vulnérables",
      ["Tout le monde boucle sa <b>ceinture</b>. Le conducteur répond des passagers de <b>moins de 18 ans</b>.",
       "Avant <b>10 ans</b>, l’enfant voyage dans un siège adapté, à l’arrière (sauf bébé dos à la route avec <b>airbag désactivé</b>).",
       "Cyclistes : au moins <b>1 m</b> en agglomération et <b>1,5 m</b> hors agglomération pour les dépasser ; la voiture s’arrête <b>avant le sas vélo</b>."],
      [("Ton passager de 17 ans n’a pas bouclé sa ceinture. Qui paie ?", ["Il a moins de 18 ans", "Le conducteur en est responsable"], "Le conducteur (135 €)")],
      ["Installer un siège bébé dos à la route devant un airbag activé.", "S’arrêter dans le sas vélo.", "Ouvrir sa portière sans regarder derrière."],
      [("Un enfant peut-il voyager sur les genoux d’un adulte ?", "Non, jamais : en cas de choc, l’adulte ne peut pas le retenir."),
       ("Les trottinettes électriques peuvent-elles rouler sur le trottoir ?", "Non. Elles roulent sur les pistes cyclables ou sur la chaussée ; sur le trottoir, on les pousse à la main.")],
      dict(qa=PAS_QA, tf=PAS_TF, topic="les passagers et les usagers vulnérables"),
      [(16, ctx(ctx(child, GEN), TIME)), (10, ctx(ctx(belt, GEN), TIME)), (18, ctx(ctx(vulnerable, GEN), TIME)), (12, ctx(ctx(lateral, GEN), TIME)), (10, ctx(edpm, GEN)), (10, ctx(ctx(door, GEN), TIME))]),
    U("meteo-nuit-accidents-et-equipements", 4, "Météo, nuit, accidents et équipements du véhicule", "Météo, accidents et équipements",
      "Code de la route : feux de route, de croisement et de brouillard, pluie et aquaplaning, premiers secours (PAS, numéros d’urgence, PLS), gilet, triangle, pneus et contrôle technique. 1000 questions.",
      "Protéger, Alerter, Secourir", "Choisir ses feux, rouler sous la pluie, réagir à un accident, numéros d’urgence, gilet et triangle, pneus, contrôle technique et consommation.",
      "Éclairage, conditions météorologiques, premiers secours, équipements obligatoires et entretien du véhicule",
      ["<b>Feux de route</b> sur route sombre si personne n’est ébloui ; <b>feux de croisement</b> quand on croise ou suit quelqu’un ; <b>brouillard arrière</b> seulement par brouillard ou neige.",
       "Face à un accident : <b>Protéger</b> (feux de détresse, gilet, triangle à au moins 30 m), <b>Alerter</b> (15, 17, 18 ou 112), <b>Secourir</b>.",
       "Pneus : au moins <b>1,6 mm</b> de rainures. Contrôle technique : avant les <b>4 ans</b> de la voiture, puis tous les <b>2 ans</b>."],
      [("Ta voiture consomme 6 L aux 100 km. Combien de litres pour 350 km ?", ["6 × 350 ÷ 100"], "21 L")],
      ["Allumer les feux de brouillard arrière sous la pluie.", "Retirer le casque d’un motard accidenté.", "Sortir de la voiture sur l’autoroute sans gilet."],
      [("Le triangle est-il obligatoire sur l’autoroute ?", "Il doit être dans la voiture, mais on ne le pose que si c’est possible sans danger."),
       ("Que dire en appelant les secours ?", "Le lieu exact, la nature de l’accident, le nombre de victimes et leur état, et les dangers éventuels (feu, carburant).")],
      dict(qa=MET_QA, tf=MET_TF, topic="la météo, les accidents et les équipements"),
      [(14, ctx(phares, GEN)), (10, ctx(call, GEN)), (10, ctx(pas, GEN)), (10, ctx(triangle, GEN)), (14, ctx(conso, GEN)), (10, ctx(tyre, GEN))]),
]
