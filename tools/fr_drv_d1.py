# -*- coding: utf-8 -*-
"""Code de la route, partie 1 : panneaux, feux, agents et marquages au sol (drv.py fr signalisation)."""
import drv
import fr_drv_signs as S
import fr_drv_q as Q
from sci_common import item
from us_dmv import near

DANGER, INTER, PRESC, INDIC = S.keys("danger"), S.keys("intersection"), S.keys("prescription"), S.keys("indication") + S.keys("localisation")
ALL = list(S.SIGNS)
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def U(*a, **k):
    return drv.U("fr", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "Tu conduis une voiture.", "Tu as deux passagers.", "Tu conduis une voiture empruntée.", "Tu prends une leçon avec ton moniteur.",
       "Tu prends une leçon avec ta monitrice.", "Tu vas au travail.", "Tu rentres de vacances."]
GENP = GEN + ["Tu es en permis probatoire."]
WX = ["", "Il fait nuit.", "Il pleut.", "Il y a du brouillard.", "C’est tôt le matin.", "Le soleil est bas et éblouissant."]


# ---------- barème des excès de vitesse (voiture), d’après le Code de la route ----------
def fine(over, lim):
    """(amende en euros ou None, points, sanction du permis)"""
    if over < 20:
        return (68 if lim > 50 else 135), (0 if over < 5 else 1), None
    if over < 30:
        return 135, 2, None
    if over < 40:
        return 135, 3, "une suspension du permis jusqu’à 3 ans est possible"
    if over < 50:
        return 135, 4, "rétention immédiate et suspension du permis"
    return None, 6, "rétention immédiate et suspension du permis ; l’infraction est beaucoup plus lourde"


def pts(p):
    return "aucun point" if p == 0 else ("1 point" if p == 1 else "%d points" % p)


# ================================================================ panneaux de danger
DAN_QA = [
    ("Quelle forme ont les panneaux de danger ?", "Un triangle pointe en haut, à bord rouge", ["Un cercle à bord rouge", "Un triangle pointe en bas", "Un carré à fond bleu"],
     "Les panneaux de danger (famille A) sont des triangles pointe en haut, à fond blanc et bord rouge."),
    ("À quelle distance environ du danger se trouve un panneau de danger hors agglomération ?", "Environ 150 mètres", ["Environ 20 mètres", "Environ 500 mètres", "Juste à l’endroit du danger"],
     "Hors agglomération, le panneau est placé à environ 150 m du danger ; en agglomération, à environ 50 m."),
    ("À quelle distance environ du danger se trouve un panneau de danger en agglomération ?", "Environ 50 mètres", ["Environ 150 mètres", "Environ 300 mètres", "Après le danger"],
     "En agglomération, on roule moins vite : le panneau est placé à environ 50 m du danger."),
    ("Que te demande un panneau de danger ?", "Être plus attentif et adapter sa vitesse", ["S’arrêter immédiatement", "Klaxonner pour prévenir les autres", "Allumer les feux de route"],
     "Un panneau de danger n’interdit rien : il demande de la vigilance et une vitesse adaptée."),
    ("Un panonceau « 300 m » est placé sous un panneau de danger. Que signifie-t-il ?", "Le danger commence à environ 300 mètres",
     ["Le danger dure sur 300 mètres", "La vitesse est limitée à 30 km/h", "Il faut garder 300 mètres d’écart"],
     "Un panonceau de distance indique à quelle distance se trouve le danger."),
    ("Un panonceau « sur 2 km » est placé sous un panneau de danger. Que signifie-t-il ?", "Le danger s’étend sur environ 2 kilomètres",
     ["Le danger commence dans 2 kilomètres", "La vitesse est limitée à 20 km/h", "Il y a une sortie dans 2 kilomètres"],
     "Un panonceau d’étendue indique la longueur de la section dangereuse."),
    ("Que fais-tu au panneau « Endroit fréquenté par les enfants » près d’une école ?", "Ralentir et être prêt à freiner",
     ["Klaxonner pour faire reculer les enfants", "Accélérer pour passer vite", "Allumer les feux de détresse"],
     "Des enfants peuvent surgir entre les voitures. Rouler doucement permet de s’arrêter à temps."),
    ("Un chevreuil surgit devant toi. Que fais-tu ?", "Freiner fortement en gardant les roues droites",
     ["Donner un grand coup de volant", "Accélérer pour passer avant lui", "Fermer les yeux et attendre"],
     "Un écart brusque peut finir contre un arbre ou en face. Mieux vaut freiner fort en gardant la trajectoire."),
    ("Quand les animaux sauvages traversent-ils le plus souvent ?", "À l’aube et au crépuscule", ["En plein midi", "Seulement l’hiver", "Seulement quand il pleut"],
     "Le risque de collision avec un animal sauvage est le plus fort au lever et au coucher du soleil."),
    ("Que signifie le panneau « Chaussée particulièrement glissante » ?", "La route peut être glissante, surtout par temps de pluie",
     ["Il y a une station de lavage", "Les pneus neige sont obligatoires", "Le dépassement est interdit"],
     "Ralentis et évite les freinages et les coups de volant brusques."),
    ("Que fais-tu avant une descente dangereuse ?", "Rétrograder avant la descente et utiliser le frein moteur",
     ["Mettre au point mort pour économiser", "Freiner sans arrêt jusqu’en bas", "Passer la vitesse la plus haute"],
     "Le frein moteur retient la voiture. Freiner sans arrêt fait chauffer les freins, qui deviennent moins efficaces."),
    ("Quelle est la couleur du fond d’un panneau de danger temporaire, par exemple pour des travaux ?", "Jaune", ["Blanc", "Bleu", "Vert"],
     "Les panneaux temporaires ont un fond jaune. Ils sont prioritaires sur les panneaux permanents."),
    ("Que signifie la croix de Saint-André ?", "La position d’un passage à niveau sans barrière ; les trains sont prioritaires",
     ["Une intersection où tu es prioritaire", "Une interdiction de tourner", "La fin de toutes les interdictions"],
     "Devant une croix de Saint-André, tu t’arrêtes si un train approche et tu ne traverses que si la voie est libre."),
    ("Que fais-tu quand les feux rouges clignotent à un passage à niveau ?", "S’arrêter : un train approche", ["Passer vite avant que les barrières ne descendent",
     "Ralentir mais continuer", "Klaxonner et passer"], "Les feux rouges clignotants signalent l’arrivée d’un train : arrêt absolu."),
]
DAN_TF = [
    "les panneaux de danger sont des triangles pointe en [haut|bas|gauche|droite]",
    "hors agglomération, un panneau de danger est placé à environ [150|20|500|1 000] mètres du danger",
    "en agglomération, un panneau de danger est placé à environ [50|150|300|500] mètres du danger",
    "le risque de rencontrer des animaux sauvages est le plus fort [à l’aube et au crépuscule|en plein midi|seulement en été|seulement la nuit de pleine lune]",
    "sur une chaussée glissante, il faut éviter [les freinages et les coups de volant brusques|de ralentir|de tenir le volant à deux mains|de regarder loin]",
    "avant une descente dangereuse, on [rétrograde|passe au point mort|accélère|coupe le moteur]",
    "un panonceau de distance sous un panneau de danger indique [à quelle distance se trouve le danger|la vitesse maximale|où stationner|la durée des travaux]",
    "les panneaux de travaux temporaires ont un fond [jaune|blanc|bleu|vert]",
    "à un passage à niveau, les feux rouges clignotants annoncent [l’arrivée d’un train|la fin des travaux|un parking|une route prioritaire]",
    "la croix de Saint-André indique un passage à niveau [sans barrière|avec barrières|fermé pour toujours|réservé aux piétons]",
    "face à un animal sauvage sur la route, il vaut mieux [freiner fort en restant droit|donner un coup de volant|accélérer|fermer les yeux]",
    "le panneau AB1 annonce une intersection où s’applique [la priorité à droite|ta priorité|un stop|un sens interdit]",
    ("un panneau de danger demande plus de vigilance", "un panneau de danger oblige toujours à s’arrêter"),
    ("sur une chaussée rétrécie, il faut s’attendre à croiser un autre véhicule", "sur une chaussée rétrécie, tu es toujours prioritaire"),
]

HAZ = [("autres-dangers", "Un danger sans panneau particulier"), ("enfants", "Des enfants qui peuvent traverser"), ("animaux-sauvages", "Des animaux sauvages"),
       ("chaussee-glissante", "Une chaussée glissante"), ("travaux", "Des travaux"), ("pietons", "Un passage pour piétons"), ("cyclistes", "Des cyclistes qui débouchent"),
       ("pn-sans-barriere", "Un passage à niveau sans barrière"), ("pn-barrieres", "Un passage à niveau avec barrières"), ("descente", "Une descente dangereuse"),
       ("chaussee-retrecie", "Une chaussée qui se rétrécit"), ("cassis", "Une bosse ou un creux sur la chaussée"), ("feux", "Des feux tricolores"),
       ("virage-droite", "Un virage à droite"), ("succession-virages", "Plusieurs virages, le premier à gauche"), ("priorite-droite", "Une intersection avec priorité à droite"),
       ("giratoire", "Un carrefour giratoire")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "De quel danger ce panneau te prévient-il ?", a, w,
                "Panneau %s « %s » : %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    """temps pour arriver au danger"""
    agglo = R.random() < 0.35
    d = 50 if agglo else 150
    v = R.choice([30, 40, 50]) if agglo else R.choice([60, 70, 80, 90, 110])
    k = R.choice(DANGER[:12])
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Environ %d secondes" % s
    w = ["Environ %d secondes" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    return item(S.one(k) + "Tu roules à %d km/h %s et tu vois ce panneau, placé à la distance habituelle du danger. "
                "En combien de temps environ arrives-tu au danger si tu ne ralentis pas ?" % (v, "en agglomération" if agglo else "hors agglomération"),
                a, w[:3], "Le panneau est à environ %d m du danger. %d km/h ≈ %.1f m/s (on divise par 3,6). %d ÷ %.1f ≈ %d secondes."
                % (d, v, ms, d, ms, s))


def dist_where(R, lv):
    k = R.choice(DANGER[:14])
    agglo = R.random() < 0.5
    z = R.choice([None, None, 100, 200, 300, 400, 500, 800])
    if z:
        opts = ["Environ %d mètres après le panneau" % x for x in (50, 100, 150, 200, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Sous ce panneau, un panonceau indique « %d m ». Où commence le danger ?" % z,
                    "Environ %d mètres après le panneau" % z, opts[:3], "Le panonceau de distance indique où se trouve le danger : à environ %d m." % z)
    a = "Environ 50 mètres avant le danger" if agglo else "Environ 150 mètres avant le danger"
    w = [x for x in ["Environ 50 mètres avant le danger", "Environ 150 mètres avant le danger", "Juste à l’endroit du danger", "Environ 1 kilomètre avant le danger"] if x != a]
    return item(S.one(k) + "Tu roules %s. Il n’y a pas de panonceau. Où ce panneau est-il placé en général ?" % ("en agglomération" if agglo else "hors agglomération"),
                a, w, "Hors agglomération, les panneaux de danger sont à environ 150 m du danger ; en agglomération, à environ 50 m.")


# ================================================================ prescription, intersection et priorité
PRE_QA = [
    ("Que dois-tu faire à un stop ?", "Marquer un arrêt complet à la ligne et céder le passage, même si la route est libre",
     ["S’arrêter seulement si un véhicule arrive", "Rouler au pas sans s’arrêter si c’est libre", "Klaxonner et passer doucement"],
     "Au panneau AB4, l’arrêt est obligatoire : roues immobiles à la ligne d’effet, puis céder le passage."),
    ("Que dois-tu faire au panneau « Cédez le passage » ?", "Céder le passage et s’arrêter seulement si c’est nécessaire",
     ["S’arrêter toujours trois secondes", "Accélérer pour s’insérer", "Klaxonner pour avertir"],
     "Au panneau AB3a, l’arrêt n’est obligatoire que si un véhicule arrive sur la route que tu croises."),
    ("Quelle forme a le panneau « Cédez le passage » ?", "Un triangle pointe en bas", ["Un octogone", "Un triangle pointe en haut", "Un losange jaune"],
     "C’est le seul panneau en forme de triangle pointe en bas."),
    ("Que signifient les panneaux ronds à bord rouge ?", "Une interdiction", ["Une obligation", "Un danger", "Une indication"],
     "Les panneaux ronds à bord rouge interdisent ; les panneaux ronds à fond bleu obligent."),
    ("Que signifient les panneaux ronds à fond bleu ?", "Une obligation", ["Une interdiction", "Un danger", "Un lieu touristique"],
     "Un panneau rond bleu oblige, par exemple à tourner à droite ou à suivre une piste cyclable."),
    ("Avec le panneau « Stationnement interdit », peux-tu t’arrêter pour déposer un passager ?", "Oui, l’arrêt reste permis",
     ["Non, l’arrêt est interdit aussi", "Oui, mais seulement la nuit", "Non, sauf avec les feux de détresse"],
     "Le panneau B6a1 interdit le stationnement mais permet l’arrêt, par exemple pour laisser monter ou descendre quelqu’un."),
    ("Avec le panneau « Arrêt et stationnement interdits », peux-tu déposer un passager ?", "Non, même l’arrêt est interdit",
     ["Oui, pendant une minute", "Oui, si tu restes au volant", "Oui, avec les feux de détresse"],
     "Le panneau B6d interdit à la fois l’arrêt et le stationnement."),
    ("Quelle différence entre l’arrêt et le stationnement ?", "À l’arrêt, le conducteur reste au volant ou tout près pour faire monter, descendre ou charger",
     ["L’arrêt dure toujours plus d’une heure", "Le stationnement se fait moteur allumé", "Il n’y a aucune différence"],
     "L’arrêt est une immobilisation courte, conducteur aux commandes ou à proximité. Sinon, c’est du stationnement."),
    ("Qui est prioritaire dans un carrefour à sens giratoire signalé par le panneau « Cédez le passage » ?", "Les véhicules déjà engagés sur l’anneau",
     ["Les véhicules qui entrent dans l’anneau", "Les véhicules venant de droite à l’entrée", "Les véhicules les plus gros"],
     "Le panneau AB25 avec le cédez-le-passage : tu cèdes le passage aux véhicules qui tournent déjà sur l’anneau."),
    ("Dans quel sens tourne-t-on dans un carrefour giratoire en France ?", "Dans le sens inverse des aiguilles d’une montre",
     ["Dans le sens des aiguilles d’une montre", "Dans les deux sens", "Par la gauche du terre-plein"],
     "En France, on circule à droite : on fait le tour de l’anneau en le gardant à sa gauche."),
    ("Jusqu’où s’applique la priorité donnée par le panneau AB2 ?", "Seulement à la prochaine intersection", ["Jusqu’à la fin de l’agglomération", "Sur 10 kilomètres", "Jusqu’au prochain feu"],
     "Le panneau AB2 te donne la priorité à la prochaine intersection seulement. Le losange AB6 donne la priorité sur toute la route."),
    ("Que signifie le panneau « Fin de toutes les interdictions » ?", "Toutes les interdictions signalées avant, comme une limite de vitesse, prennent fin",
     ["Il n’y a plus aucune règle", "L’autoroute se termine", "La priorité à droite ne s’applique plus"],
     "Après le panneau B31, les règles générales s’appliquent de nouveau, par exemple 80 km/h sur une route à double sens."),
    ("Peux-tu dépasser un cyclomoteur quand le panneau « Interdiction de dépasser » est placé ?", "Oui, les deux-roues peuvent être dépassés",
     ["Non, aucun dépassement n’est permis", "Oui, mais seulement à plus de 90 km/h", "Non, sauf la nuit"],
     "Le panneau B3 interdit de dépasser les véhicules à moteur autres que les deux-roues sans side-car."),
    ("Dans une zone 30, peux-tu rouler à 40 km/h si la rue est vide ?", "Non, 30 km/h est la limite dans toute la zone", ["Oui, jusqu’à 50 km/h", "Oui, la nuit", "Oui, sur les grandes rues de la zone"],
     "La limite s’applique jusqu’au panneau de sortie de zone."),
]
PRE_TF = [
    "au stop, il faut [toujours marquer l’arrêt|s’arrêter seulement s’il y a du trafic|ralentir sans s’arrêter|s’arrêter seulement la nuit]",
    "le panneau stop est un [octogone|triangle|cercle|carré]",
    "le panneau « Cédez le passage » est un triangle pointe en [bas|haut|gauche|droite]",
    "les panneaux ronds à bord rouge [interdisent|obligent|préviennent d’un danger|indiquent un service]",
    "les panneaux ronds à fond bleu [obligent|interdisent|préviennent d’un danger|indiquent un parking]",
    "le panneau B6a1 interdit [le stationnement mais pas l’arrêt|l’arrêt et le stationnement|seulement l’arrêt|la circulation]",
    "le panneau B6d interdit [l’arrêt et le stationnement|seulement le stationnement|le dépassement|la circulation des piétons]",
    "dans un giratoire avec cédez-le-passage, sont prioritaires les véhicules [déjà sur l’anneau|qui entrent|venant de droite|les plus rapides]",
    "dans un giratoire, on tourne [dans le sens inverse des aiguilles d’une montre|dans le sens des aiguilles d’une montre|dans un sens au choix|par le centre]",
    "le panneau AB2 donne la priorité [à la prochaine intersection seulement|sur toute la route|jusqu’à la sortie de la ville|aux véhicules venant de droite]",
    "le losange jaune AB6 indique [une route prioritaire|un danger|un parking|une zone 30]",
    "le panneau B3 interdit de dépasser [les véhicules à moteur autres que les deux-roues sans side-car|les piétons|les vélos uniquement|les voitures garées]",
    ("après le panneau B31, les règles générales de vitesse s’appliquent de nouveau", "après le panneau B31, il n’y a plus de limite de vitesse"),
    ("la limitation d’une zone 30 vaut jusqu’au panneau de sortie de la zone", "la limitation d’une zone 30 vaut seulement jusqu’au premier carrefour"),
]

LIMS = [30, 50, 70, 80, 90, 110]


def speed_scene(R, lv):
    lim = R.choice(LIMS)
    over = R.choice([3, 4, 6, 8, 12, 14, 17, 19, 21, 24, 27, 29, 31, 34, 38, 41, 44, 48, 52, 58])
    v = lim + over
    eur, p, sanc = fine(over, lim)
    k = R.randrange(4)
    if k == 0:
        a = "De %d km/h" % over
        w = ["De %d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("vitesse-%d" % lim) + "Ta vitesse retenue après ce panneau est de %d km/h. De combien dépasses-tu la limite ?" % v, a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1 and eur:
        a = "%d €" % eur
        w = [x for x in ["35 €", "68 €", "135 €", "375 €", "750 €"] if x != a]
        R.shuffle(w)
        return item(S.one("vitesse-%d" % lim) + "Tu dépasses de %d km/h cette limitation (vitesse retenue). Quel est le montant de l’amende forfaitaire ?" % over, a, w[:3],
                    "Excès de moins de 20 km/h : 68 € si la limite est supérieure à 50 km/h, 135 € si elle est de 50 km/h ou moins. "
                    "De 20 à 49 km/h : 135 €. Ici : %s." % a)
    if k <= 2:
        a = pts(p)[:1].upper() + pts(p)[1:]
        w = [x for x in ["Aucun point", "1 point", "2 points", "3 points", "4 points", "6 points"] if x != a]
        R.shuffle(w)
        return item(S.one("vitesse-%d" % lim) + "Tu roules à %d km/h (vitesse retenue) là où ce panneau limite la vitesse à %d km/h. Combien de points perds-tu ?" % (v, lim),
                    a, w[:3], "Excès de moins de 5 km/h : aucun point ; moins de 20 km/h : 1 point ; 20 à 29 : 2 points ; 30 à 39 : 3 points ; "
                              "40 à 49 : 4 points ; 50 et plus : 6 points. Ici, %d km/h de trop : %s." % (over, pts(p)))
    if sanc is None:
        a = "Non, seulement une amende" + (" et un retrait de points" if p else "")
    elif over < 40:
        a = "Oui : une suspension du permis jusqu’à 3 ans est possible"
    else:
        a = "Oui : rétention immédiate et suspension du permis"
    opts = ["Non, seulement une amende", "Non, seulement une amende et un retrait de points", "Oui : une suspension du permis jusqu’à 3 ans est possible",
            "Oui : rétention immédiate et suspension du permis", "Oui : annulation automatique du permis"]
    w = pick3(R, opts, a)
    return item("Tu dépasses de %d km/h une limitation à %d km/h (vitesse retenue). Ton permis risque-t-il une suspension ?" % (over, lim), a, w,
                "À partir de 30 km/h d’excès, une suspension est possible ; à partir de 40 km/h, le permis est retenu sur place puis suspendu. Ici : %d km/h." % over)


STAT = [("arret-interdit", "Arrêt et stationnement interdits"), ("stationnement-interdit", "Stationnement interdit")]
WANT = [("déposer un passager", "arret"), ("faire monter un enfant", "arret"), ("décharger des cartons en restant près de la voiture", "arret"),
        ("laisser la voiture une heure pour faire des courses", "stat"), ("aller acheter du pain en laissant la voiture", "stat"),
        ("laisser la voiture toute la nuit", "stat"), ("charger une valise dans le coffre en restant à côté", "arret")]


def halt_scene(R, lv):
    key, nm = R.choice(STAT)
    want, x = R.choice(WANT)
    if key == "arret-interdit":
        a, why = "Non", "Le panneau B6d interdit l’arrêt et le stationnement : tu ne peux même pas t’arrêter un instant."
    elif x == "arret":
        a, why = "Oui", "C’est un arrêt (conducteur au volant ou tout près). Le panneau B6a1 interdit le stationnement, pas l’arrêt."
    else:
        a, why = "Non", "Laisser la voiture sans rester à proximité, c’est stationner. Le panneau B6a1 l’interdit."
    w = {"Oui": ["Non", "Seulement avec les feux de détresse", "Seulement avec un disque de stationnement"],
         "Non": ["Oui", "Seulement avec les feux de détresse", "Seulement avec un disque de stationnement"]}[a]
    return item(S.one(key) + "Ce panneau est placé ici. Tu veux %s. Est-ce permis ?" % want, a, w, why)


ROUND = [("arrives à l’entrée de l’anneau", "Céder le passage aux véhicules qui tournent déjà sur l’anneau"),
         ("veux prendre la première sortie", "Mettre le clignotant à droite et rester sur la voie de droite"),
         ("veux prendre une sortie plus loin", "Mettre le clignotant à droite juste avant ta sortie"),
         ("veux faire demi-tour", "Faire le tour en gardant l’anneau à ta gauche, puis clignotant à droite avant la sortie")]


def roundabout(R, lv):
    i = R.randrange(len(ROUND))
    want, a = ROUND[i]
    w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ["Passer avant les véhicules qui tournent sur l’anneau", "Tourner dans le sens des aiguilles d’une montre"], a)
    return item(S.one("giratoire") + "Tu arrives à ce carrefour, signalé aussi par le panneau « Cédez le passage ». Tu %s. Que fais-tu ?" % want,
                a, w, "Avec le cédez-le-passage, les véhicules sur l’anneau sont prioritaires. On tourne dans le sens inverse des aiguilles d’une montre "
                      "et on met le clignotant à droite avant de sortir.")


# ================================================================ indication, localisation et panonceaux
IND_QA = [
    ("Quelle est la vitesse maximale en agglomération si aucun panneau ne dit autre chose ?", "50 km/h", ["30 km/h", "60 km/h", "70 km/h"],
     "En agglomération, la vitesse est limitée à 50 km/h, sauf panneau contraire (zone 30, par exemple)."),
    ("À partir d’où commence la limite de 50 km/h en agglomération ?", "Au panneau d’entrée d’agglomération", ["Aux premières maisons", "Au premier feu", "Au centre-ville"],
     "Les règles de l’agglomération commencent au panneau d’entrée, même si aucune maison n’est encore visible."),
    ("De quelle couleur est le panneau d’entrée d’agglomération en France ?", "Blanc avec un bord rouge", ["Jaune avec un bord noir", "Bleu avec un bord blanc", "Vert avec un bord blanc"],
     "Le panneau EB10 porte le nom de la ville en noir sur fond blanc bordé de rouge."),
    ("Quelle est la vitesse maximale sur autoroute par temps sec pour un conducteur expérimenté ?", "130 km/h", ["110 km/h", "120 km/h", "150 km/h"],
     "Sur autoroute, la limite est de 130 km/h par temps sec et de 110 km/h par temps de pluie."),
    ("Qui ne peut pas circuler sur une autoroute ?", "Les piétons, les cycles et les cyclomoteurs", ["Les voitures avec une remorque", "Les autocars", "Les camping-cars"],
     "L’autoroute est interdite aux piétons, aux cycles, aux cyclomoteurs et aux véhicules qui ne peuvent pas rouler assez vite."),
    ("Quelle est la vitesse maximale dans une zone de rencontre ?", "20 km/h", ["30 km/h", "10 km/h", "50 km/h"],
     "Dans une zone de rencontre, la vitesse est limitée à 20 km/h et les piétons sont prioritaires sur tous les véhicules."),
    ("Dans une zone de rencontre, qui est prioritaire ?", "Les piétons", ["Les voitures", "Les cyclistes seulement", "Les véhicules venant de droite seulement"],
     "Les piétons peuvent marcher sur la chaussée et sont prioritaires, mais ne doivent pas gêner inutilement les véhicules."),
    ("De quelle couleur sont les panneaux de direction vers une autoroute ?", "Bleus", ["Verts", "Blancs", "Marron"],
     "Bleu : autoroute. Vert : itinéraire principal. Blanc : itinéraire local. Marron : tourisme."),
    ("De quelle couleur sont les panneaux d’un itinéraire principal (grand itinéraire) ?", "Verts", ["Bleus", "Blancs", "Jaunes"],
     "Les grands itinéraires sont indiqués sur fond vert."),
    ("Que signifie un panneau à fond jaune ?", "Une signalisation temporaire, par exemple des travaux ou une déviation",
     ["Une route prioritaire", "Un lieu touristique", "Une autoroute payante"],
     "La signalisation temporaire a un fond jaune et prime sur la signalisation permanente."),
    ("À quoi sert un panonceau ?", "Il complète ou précise le panneau placé au-dessus", ["Il annule toujours le panneau", "Il ne concerne que les piétons", "C’est une publicité"],
     "Un panonceau précise par exemple une distance, une durée, des horaires ou les véhicules concernés."),
    ("Que fais-tu devant un passage pour piétons quand un piéton veut traverser ?", "S’arrêter et le laisser traverser",
     ["Klaxonner et continuer", "Accélérer pour passer avant lui", "Ralentir seulement s’il est déjà au milieu"],
     "Tu dois céder le passage au piéton qui manifeste clairement son intention de traverser. Ne pas le faire coûte 135 € et 6 points."),
    ("Qu’indique le panneau « Impasse » ?", "Une route sans issue", ["Une rue à sens unique", "Un parking", "La fin de l’autoroute"],
     "Le panneau C13a indique une route sans issue pour les véhicules."),
    ("Que signifie le panneau carré bleu avec une flèche blanche vers le haut ?", "La rue est à sens unique", ["Il faut aller tout droit", "Il y a une autoroute", "La route est prioritaire"],
     "Le panneau C12 indique une circulation à sens unique dans le sens de la flèche."),
]
IND_TF = [
    "en agglomération, la vitesse maximale est de [50|30|60|70] km/h si aucun panneau ne dit autre chose",
    "sur autoroute, la vitesse maximale par temps sec est de [130|110|120|150] km/h",
    "sur autoroute, la vitesse maximale par temps de pluie est de [110|100|120|90] km/h",
    "dans une zone de rencontre, la vitesse est limitée à [20|30|10|50] km/h",
    "dans une zone de rencontre, sont prioritaires [les piétons|les voitures|les livreurs|les bus seulement]",
    "les panneaux de direction vers l’autoroute ont un fond [bleu|vert|blanc|marron]",
    "les grands itinéraires sont indiqués sur fond [vert|bleu|jaune|rouge]",
    "les lieux touristiques sont indiqués sur fond [marron|bleu|vert|rouge]",
    "le panneau d’entrée d’agglomération a un fond [blanc à bord rouge|jaune à bord noir|bleu|vert]",
    "un panonceau [précise le panneau placé au-dessus|annule le panneau|remplace un feu|ne concerne que les piétons]",
    "l’autoroute est interdite [aux piétons, aux cycles et aux cyclomoteurs|aux voitures avec remorque|aux autocars|aux camping-cars]",
    "ne pas céder le passage à un piéton coûte [6 points|1 point|3 points|2 points]",
    ("la limite de 50 km/h commence au panneau d’entrée d’agglomération", "la limite de 50 km/h commence aux premières maisons"),
    ("la signalisation temporaire à fond jaune prime sur la signalisation permanente", "la signalisation temporaire n’est qu’un conseil"),
]

HOR = [("8 h – 19 h sauf dimanche", (0, 5), (8, 19)), ("lundi au vendredi 7 h – 18 h", (0, 4), (7, 18)), ("9 h – 19 h sauf dimanche", (0, 5), (9, 19)),
       ("lundi au samedi 8 h – 20 h", (0, 5), (8, 20)), ("6 h – 22 h", (0, 6), (6, 22))]


def panonceau(R, lv):
    txt, (d0, d1), (h0, h1) = R.choice(HOR)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 15, 17, 18, 19, 20, 21, 22, 23])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "Non, l’interdiction s’applique en ce moment" if on else "Oui, l’interdiction ne s’applique pas à cette heure"
    w = [x for x in ["Non, l’interdiction s’applique en ce moment", "Oui, l’interdiction ne s’applique pas à cette heure",
                     "Oui, mais seulement avec un disque de stationnement", "Non, l’interdiction vaut à toute heure"] if x != a]
    return item(S.one("stationnement-interdit") + "Sous ce panneau, un panonceau indique « %s ». Nous sommes %s, il est %d h %02d. Peux-tu stationner une heure ?"
                % (txt, JOURS[d], h, m), a, w,
                "Le panonceau limite l’interdiction à ces horaires. %s %d h %02d est %s." % (JOURS[d].capitalize(), h, m, "dans ces horaires" if on else "hors de ces horaires"))


PLUIE = [(130, 110), (110, 100), (90, 80), (80, 70)]
ROADS = [(130, "sur autoroute"), (110, "sur une route à deux chaussées séparées par un terre-plein central"),
         (90, "sur une route à double sens limitée à 90 km/h par le département"), (80, "sur une route à double sens sans séparateur central")]


def pluie(R, lv):
    lim, road = R.choice(ROADS)
    wet = dict(PLUIE)[lim]
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % wet
        w = ["%d km/h" % x for x in sorted({lim, wet - 10, wet + 10 if wet + 10 != lim else wet - 20, 50}) if x != wet]
        return item("Tu roules %s et il pleut. Quelle est la vitesse maximale pour une voiture ?" % road, a, w[:3],
                    "Par temps de pluie : 130 → 110, 110 → 100, 90 → 80 et 80 → 70 km/h. Ici : %d km/h." % wet)
    if k == 1:
        a = "50 km/h"
        w = ["70 km/h", "80 km/h", "%d km/h" % wet if wet not in (70, 80) else "30 km/h"]
        return item("Tu roules %s. Un brouillard épais réduit la visibilité à moins de 50 mètres. Quelle est la vitesse maximale ?" % road, a, w,
                    "Quand la visibilité est inférieure à 50 m, la vitesse est limitée à 50 km/h sur toutes les routes, autoroute comprise.")
    a = "%d km/h" % lim
    w = ["%d km/h" % x for x in sorted({wet, lim + 10, lim - 30, 50}) if x != lim]
    R.shuffle(w)
    return item("Tu roules %s. La chaussée est sèche et tu as ton permis depuis 10 ans. Quelle est la vitesse maximale ?" % road, a, w[:3],
                "Par temps sec, sans panneau contraire, la limite est de %d km/h sur cette route." % lim)


DIR = [("vers une autoroute", "Bleu"), ("vers un grand itinéraire", "Vert"), ("vers un village voisin (itinéraire local)", "Blanc"),
       ("vers un château à visiter", "Marron"), ("pour une déviation pendant des travaux", "Jaune")]


def direction(R, lv):
    wo, a = R.choice(DIR)
    w = pick3(R, ["Bleu", "Vert", "Blanc", "Marron", "Jaune", "Rouge"], a)
    return item("En France, quelle est la couleur de fond d’un panneau de direction %s ?" % wo, a, w,
                "Bleu : autoroute. Vert : itinéraire principal. Blanc : itinéraire local. Marron : tourisme. Jaune : signalisation temporaire.")


ORT = [("agglomeration", "50 km/h au plus"), ("zone-30", "30 km/h au plus dans toute la zone"), ("zone-rencontre", "20 km/h au plus, les piétons étant prioritaires"),
       ("autoroute", "130 km/h au plus par temps sec"), ("fin-agglomeration", "80 km/h au plus sur une route à double sens sans séparateur")]


def ort_speed(R, lv):
    k, a = R.choice(ORT)
    w = pick3(R, [x[1] for x in ORT] + ["90 km/h au plus dans tous les cas"], a)
    return item(S.one(k) + "Tu conduis une voiture sans remorque, tu as ton permis depuis longtemps et il fait sec. Quelle vitesse s’applique après ce panneau, sauf autre indication ?",
                a, w, "Après le panneau %s « %s » : %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], a))


# ================================================================ feux, agents et marquages
MARK_QA = [
    ("Que signifie le feu jaune fixe ?", "S’arrêter, sauf si l’arrêt ne peut plus se faire en sécurité",
     ["Accélérer pour passer avant le rouge", "Le vert va bientôt s’allumer", "Seuls les véhicules qui tournent peuvent passer"],
     "Le feu jaune fixe impose l’arrêt, sauf si tu es trop près pour t’arrêter sans danger."),
    ("Que signifie un feu jaune clignotant ?", "Prudence : les règles de priorité et les panneaux s’appliquent",
     ["Tu es toujours prioritaire", "Il faut toujours s’arrêter", "Le feu rouge va s’allumer"],
     "Un feu jaune clignotant demande de la prudence. Ce sont alors les panneaux ou la priorité à droite qui règlent le passage."),
    ("Que signifie une flèche jaune clignotante à côté d’un feu rouge ?", "Tu peux passer dans la direction de la flèche en cédant le passage aux piétons et aux véhicules",
     ["Tu dois t’arrêter comme au feu rouge", "Tu peux passer sans faire attention", "Seuls les bus peuvent passer"],
     "La flèche jaune clignotante autorise le passage dans sa direction, à condition de céder le passage aux autres usagers."),
    ("Dans quel ordre s’allument les feux tricolores en France ?", "Vert, jaune, rouge, puis vert", ["Vert, jaune, rouge, rouge et jaune, vert", "Rouge, vert, jaune, rouge", "Vert, rouge, jaune, vert"],
     "En France, il n’y a pas de phase rouge et jaune : le vert suit directement le rouge."),
    ("Qui faut-il suivre en priorité ?", "Les ordres de l’agent, puis les feux, puis les panneaux, puis les règles générales",
     ["Les feux avant l’agent", "Les panneaux avant les feux", "La priorité à droite avant tout"],
     "Les injonctions des agents l’emportent sur toute autre signalisation et sur les règles de circulation."),
    ("Un agent lève le bras verticalement. Que fais-tu ?", "S’arrêter, sauf si tu es déjà engagé dans le carrefour", ["Passer", "Tourner seulement à droite", "Faire demi-tour"],
     "Le bras levé verticalement signifie « attention, arrêt » pour tous les usagers, sauf ceux déjà engagés qui doivent dégager le carrefour."),
    ("Un agent est face à toi, bras tendu horizontalement. Que fais-tu ?", "S’arrêter", ["Passer", "Klaxonner", "Passer à droite de l’agent"],
     "Les usagers qui arrivent face ou dos à l’agent doivent s’arrêter ; ceux qui arrivent de côté peuvent passer."),
    ("Peux-tu franchir une ligne continue ?", "Non", ["Oui, pour dépasser", "Oui, si personne n’arrive en face", "Oui, la nuit"],
     "Une ligne continue ne doit jamais être franchie ni chevauchée."),
    ("Que signale une ligne discontinue à traits longs et intervalles courts (ligne d’avertissement) ?", "L’approche d’une ligne continue ou d’un danger",
     ["Une voie réservée aux bus", "La fin de l’agglomération", "Un parking"],
     "La ligne d’avertissement annonce une ligne continue : il ne faut plus commencer de dépassement."),
    ("Que signifie une ligne jaune continue le long du trottoir ?", "L’arrêt et le stationnement sont interdits", ["Le stationnement est payant", "Seul le stationnement est interdit", "C’est une voie de bus"],
     "Ligne jaune continue : arrêt et stationnement interdits. Ligne jaune discontinue : stationnement interdit."),
    ("Que signifie une ligne jaune discontinue le long du trottoir ?", "Le stationnement est interdit", ["L’arrêt et le stationnement sont interdits", "Le stationnement est gratuit", "C’est une piste cyclable"],
     "La ligne jaune discontinue interdit le stationnement, mais l’arrêt reste permis."),
    ("Peux-tu rouler ou t’arrêter sur une zone hachurée blanche (zébras) ?", "Non, elle ne doit pas être utilisée", ["Oui, pour stationner", "Oui, pour dépasser", "Oui, la nuit"],
     "Les zébras délimitent une zone où il ne faut ni circuler, ni s’arrêter, ni stationner."),
    ("Où t’arrêtes-tu à un stop ?", "À la ligne d’effet, une ligne blanche continue", ["Au milieu du carrefour", "Sur le passage pour piétons", "N’importe où avant le panneau"],
     "Au stop, la ligne d’effet est continue ; au cédez-le-passage, elle est discontinue."),
    ("Que signifient des flèches de rabattement sur la chaussée ?", "Qu’il faut se rabattre : une ligne continue ou une réduction de voies approche",
     ["Qu’il faut tourner à la prochaine intersection", "Qu’il y a un parking", "Que la vitesse augmente"],
     "Les flèches de rabattement demandent de reprendre sa voie de droite."),
]
MARK_TF = [
    "en France, après le feu rouge vient directement le feu [vert|jaune|rouge et jaune|jaune clignotant]",
    "au feu jaune fixe, il faut [s’arrêter si c’est possible sans danger|accélérer|klaxonner|se garer]",
    "un feu jaune clignotant demande [de la prudence|toujours l’arrêt|la priorité pour toi|une vitesse plus élevée]",
    "la flèche jaune clignotante permet de passer en [cédant le passage|étant prioritaire|klaxonnant|allumant les feux de route]",
    "les ordres d’un agent passent [avant toute autre signalisation|après les feux|après les panneaux|après la priorité à droite]",
    "le bras levé verticalement d’un agent signifie [arrêt pour tous, sauf ceux déjà engagés|passage pour tous|tourner à droite|accélérer]",
    "une ligne continue [ne doit jamais être franchie|peut être franchie pour dépasser|peut être chevauchée|se franchit la nuit]",
    "une ligne discontinue [peut être franchie si c’est sans danger|ne peut jamais être franchie|indique un parking|est réservée aux bus]",
    "une ligne jaune continue le long du trottoir interdit [l’arrêt et le stationnement|seulement le stationnement|la circulation des vélos|les piétons]",
    "une ligne jaune discontinue le long du trottoir interdit [le stationnement|l’arrêt et le stationnement|le dépassement|la circulation]",
    "au stop, la ligne d’effet est [continue|discontinue|jaune|en zigzag]",
    "au cédez-le-passage, la ligne d’effet est [discontinue|continue|jaune|absente]",
    ("la ligne d’avertissement annonce une ligne continue", "la ligne d’avertissement autorise toujours à dépasser"),
    ("on ne doit ni circuler ni s’arrêter sur une zone hachurée", "une zone hachurée sert à stationner un court instant"),
]

AGENT = [("lève le bras verticalement", "S’arrêter avant le carrefour", "Le bras levé verticalement signifie l’arrêt pour tous, sauf pour les usagers déjà engagés."),
         ("a les bras tendus à l’horizontale et tu arrives face à lui", "S’arrêter", "Face ou dos à l’agent : arrêt."),
         ("a les bras tendus à l’horizontale et tu arrives dans son dos", "S’arrêter", "Face ou dos à l’agent : arrêt."),
         ("a les bras tendus à l’horizontale et tu arrives par son côté", "Passer si la voie est libre", "Les usagers qui arrivent par le côté de l’agent peuvent passer."),
         ("te fait signe de la main d’avancer", "Passer en restant prudent", "Le geste de l’agent t’autorise à passer, même si un feu est rouge.")]


def agent(R, lv):
    pose, a, why = R.choice(AGENT)
    feu = R.choice(["", " Le feu est vert.", " Le feu est rouge.", " Il y a un stop sur ta route.", " Tu es sur une route prioritaire."])
    same = {"S’arrêter": "S’arrêter avant le carrefour", "S’arrêter avant le carrefour": "S’arrêter",
            "Passer si la voie est libre": "Passer en restant prudent", "Passer en restant prudent": "Passer si la voie est libre"}
    w = pick3(R, [x for x in ["S’arrêter avant le carrefour", "S’arrêter", "Passer si la voie est libre", "Suivre seulement le feu", "Passer en restant prudent",
                              "Tourner obligatoirement à droite", "Klaxonner et passer"] if x != same.get(a)], a)
    return item("Un agent règle la circulation au carrefour. Il %s.%s Que fais-tu ?" % (pose, feu), a, w,
                "Les ordres de l’agent passent avant les feux et les panneaux. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 80])
    reac = v / 10 * 3
    brake = (v / 10) ** 2
    stop = reac + brake
    if abs(d - stop) < 5:
        return None
    can = d > stop
    a = "M’arrêter, car je peux le faire sans danger avant la ligne" if can else "Passer, car je ne peux plus m’arrêter sans danger"
    w = [x for x in ["M’arrêter, car je peux le faire sans danger avant la ligne", "Passer, car je ne peux plus m’arrêter sans danger",
                     "Accélérer fort pour passer avant le rouge", "M’arrêter au milieu du carrefour"] if x != a]
    return item("Tu roules à %d km/h. Le feu passe au jaune alors que tu es à %d m de la ligne d’arrêt. Ta distance d’arrêt est d’environ %d m. Que fais-tu ?"
                % (v, d, round(stop)), a, w,
                "Distance d’arrêt ≈ distance parcourue pendant le temps de réaction (dizaines × 3 = %d m) + distance de freinage (dizaines au carré = %d m) = %d m. "
                "Si elle est plus courte que la distance jusqu’à la ligne (%d m), tu dois t’arrêter ; sinon, tu passes." % (round(reac), round(brake), round(stop), d))


def flash(R, lv):
    k = R.randrange(3)
    img = S.light_svg([None, "on", None], True)
    if k == 0:
        a = "Passer avec prudence en respectant les panneaux et la priorité à droite"
        w = ["M’arrêter comme à un feu rouge", "Passer : je suis prioritaire", "Attendre que le feu passe au vert"]
        sit = R.choice(["Aucun panneau n’est placé avant le carrefour.", "Il est 2 h du matin.", "Les feux semblent en panne."])
        return item(img + "Le feu jaune clignote. %s Que fais-tu ?" % sit, a, w,
                    "Le feu jaune clignotant demande de la prudence ; il ne donne pas la priorité. Sans panneau, la priorité à droite s’applique.")
    side = R.choice(["à droite", "à gauche"])
    who = R.choice(["Des piétons traversent la rue où tu vas entrer.", "La rue où tu vas entrer est libre.", "Un cycliste arrive en face."])
    if "libre" in who:
        a = "Tourner %s avec prudence" % side
    else:
        a = "Céder le passage, puis tourner %s" % side
    w = pick3(R, ["Tourner %s avec prudence" % side, "Céder le passage, puis tourner %s" % side, "Rester arrêté jusqu’au feu vert", "Tourner %s sans regarder" % side,
                  "Aller tout droit malgré le feu rouge"], a)
    return item("Le feu est rouge, mais une flèche jaune clignotante vers %s est allumée. %s Que fais-tu ?" % (side.replace("à ", "la "), who), a, w,
                "La flèche jaune clignotante permet de passer dans sa direction, à condition de céder le passage aux piétons et aux véhicules.")


UNITS = [
    U("panneaux-de-danger", 1, "Panneaux de danger : virages, passages à niveau, animaux et travaux", "Panneaux de danger",
      "Code de la route : les panneaux de danger (famille A), leur distance au danger, les panonceaux, les passages à niveau, les animaux et les travaux. 1000 questions corrigées.",
      "Un triangle prévient : sois plus attentif", "Reconnaître les panneaux de danger, savoir où ils sont placés et comment réagir aux virages, aux animaux, aux travaux et aux passages à niveau.",
      "Panneaux de danger (famille A), croix de Saint-André et comportement face au danger",
      ["Les <b>panneaux de danger</b> sont des triangles pointe en haut à bord rouge. Ils n’interdisent rien, mais demandent <b>plus de vigilance</b>.",
       "Hors agglomération, ils sont à environ <b>150 m</b> du danger ; en agglomération, à environ <b>50 m</b>. Un panonceau peut indiquer une autre distance.",
       "Les panneaux <b>temporaires</b> (travaux) ont un fond <b>jaune</b> et passent avant les panneaux permanents."],
      [("Tu roules à 90 km/h hors agglomération et tu vois un panneau de danger. Combien de secondes avant le danger ?",
        ["Le panneau est à environ 150 m", "90 km/h ÷ 3,6 = 25 m/s", "150 ÷ 25 = 6 secondes"], "Environ 6 secondes")],
      ["Ne pas ralentir parce que le danger n’est pas encore visible.", "Donner un coup de volant devant un animal au lieu de freiner.",
       "Passer à un passage à niveau quand les feux rouges clignotent."],
      [("Un panneau de danger m’oblige-t-il à m’arrêter ?", "Non. Il demande d’être plus attentif et d’adapter sa vitesse."),
       ("Que faire après une collision avec un animal sauvage ?", "Allumer les feux de détresse, mettre le gilet, placer le triangle, appeler le 17 ou le 112 et ne pas emporter l’animal.")],
      dict(qa=DAN_QA, tf=DAN_TF, topic="les panneaux de danger"),
      [(14, ctx(Q.meaning(DANGER), GEN)), (10, ctx(Q.action(DANGER), GEN)), (8, ctx(Q.name(DANGER), GEN)), (12, Q.pick(DANGER, ALL)), (8, Q.odd_kind(DANGER, ALL)),
       (6, Q.pair(DANGER)), (4, Q.number(DANGER)), (8, ctx(hazard, WX)), (12, ctx(dist_where, GEN)), (12, ctx(dist_time, GEN))]),
    U("panneaux-de-prescription-et-de-priorite", 2, "Prescription et priorité : stop, cédez le passage et interdictions", "Prescription et priorité",
      "Code de la route : stop, cédez le passage, route prioritaire, giratoire, interdictions, obligations, arrêt et stationnement interdits, limitations de vitesse et amendes. 1000 questions.",
      "Rond à bord rouge interdit, rond bleu oblige", "Stop et cédez le passage, giratoire, arrêt ou stationnement interdits, limitations de vitesse, amendes et retraits de points.",
      "Panneaux d’intersection et de priorité (AB), panneaux de prescription (B), limitations de vitesse et sanctions",
      ["<b>Rond à bord rouge</b> : interdiction. <b>Rond à fond bleu</b> : obligation.",
       "<b>Stop</b> : arrêt toujours obligatoire. <b>Cédez le passage</b> : arrêt seulement si nécessaire.",
       "<b>B6a1</b> interdit le stationnement mais permet l’arrêt ; <b>B6d</b> interdit l’arrêt et le stationnement."],
      [("Tu roules à 74 km/h (vitesse retenue) sur une route limitée à 50 km/h. Que risques-tu ?", ["74 − 50 = 24 km/h de trop", "De 20 à 29 km/h : 135 € et 2 points"],
        "135 € et 2 points")],
      ["Au stop, rouler au pas sans marquer l’arrêt.", "Penser que l’arrêt est interdit sous le panneau B6a1.", "Passer avant les véhicules déjà sur l’anneau d’un giratoire."],
      [("Quelle différence entre arrêt et stationnement ?", "À l’arrêt, le conducteur reste au volant ou tout près, le temps de faire monter, descendre ou charger. Sinon, c’est un stationnement."),
       ("Perd-on des points pour un petit excès de vitesse ?", "Depuis 2024, un excès de moins de 5 km/h ne fait plus perdre de point, mais l’amende reste due.")],
      dict(qa=PRE_QA, tf=PRE_TF, topic="les panneaux de prescription et de priorité"),
      [(10, ctx(Q.meaning(PRESC + INTER), GEN)), (9, ctx(Q.action(PRESC + INTER), GEN)), (6, Q.name(PRESC + INTER)), (10, Q.pick(PRESC + INTER, ALL)),
       (5, Q.odd_kind(PRESC + INTER, ALL)), (5, Q.pair(PRESC + INTER)), (4, Q.group_of(ALL)), (4, Q.shape), (24, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)),
       (8, ctx(roundabout, GEN))]),
    U("panneaux-d-indication-et-de-direction", 3, "Indication et direction : agglomération, autoroute et zones", "Indication et direction",
      "Code de la route : panneaux d’indication et de localisation, entrée d’agglomération, autoroute, zone 30, zone de rencontre, couleurs des panneaux de direction et panonceaux. 1000 questions.",
      "Les panneaux carrés et rectangulaires informent", "Entrée d’agglomération et 50 km/h, autoroute, zone 30 et zone de rencontre, vitesses par temps de pluie, couleurs des directions et panonceaux.",
      "Panneaux d’indication (C), de localisation (E), de direction et panonceaux ; vitesses selon la route et la météo",
      ["Le panneau d’<b>entrée d’agglomération</b> est blanc à bord rouge : dès ce panneau, la vitesse est limitée à <b>50 km/h</b>.",
       "Vitesses par temps sec et par pluie : autoroute <b>130 / 110</b>, route à chaussées séparées <b>110 / 100</b>, route à double sens <b>80 / 70</b> (ou 90 / 80). "
       "Visibilité de moins de 50 m : <b>50 km/h</b> partout.",
       "Couleurs des directions : <b>bleu</b> autoroute, <b>vert</b> itinéraire principal, <b>blanc</b> itinéraire local, <b>marron</b> tourisme, <b>jaune</b> temporaire."],
      [("Sous un panneau de stationnement interdit, un panonceau indique « 8 h – 19 h sauf dimanche ». C’est dimanche à 10 h. Peux-tu stationner ?",
        ["Le dimanche n’est pas concerné"], "Oui, l’interdiction ne s’applique pas")],
      ["Attendre les premières maisons pour ralentir à 50 km/h.", "Garder 130 km/h sur autoroute sous la pluie.", "Oublier que les piétons sont prioritaires en zone de rencontre."],
      [("Quelle vitesse sur une route à double sens hors agglomération ?", "80 km/h en général, 70 km/h par temps de pluie. Le département peut la porter à 90 km/h (80 km/h sous la pluie) sur certaines routes."),
       ("Qui peut circuler sur l’autoroute ?", "Les véhicules à moteur capables de rouler assez vite. Les piétons, les cycles et les cyclomoteurs sont interdits.")],
      dict(qa=IND_QA, tf=IND_TF, topic="les panneaux d’indication"),
      [(10, ctx(Q.meaning(INDIC + ["zone-30", "zone-rencontre"]), GEN)), (8, ctx(Q.action(INDIC + ["zone-30", "zone-rencontre"]), GEN)), (6, Q.name(INDIC)),
       (8, Q.pick(INDIC, ALL)), (5, Q.odd_kind(S.keys("indication"), ALL)), (4, Q.pair(INDIC)), (6, Q.shape), (14, ctx(panonceau, GEN)), (16, ctx(pluie, GEN)),
       (8, ctx(direction, GEN)), (12, ctx(ort_speed, GEN))]),
    U("feux-agents-et-marquages", 4, "Feux, agents de circulation et marquages au sol", "Feux, agents et marquages",
      "Code de la route : feux tricolores, feu jaune clignotant, flèche jaune, gestes des agents, lignes continues et discontinues, lignes jaunes et zébras. 1000 questions corrigées.",
      "Vert, jaune, rouge, puis vert", "Feux et feu jaune, flèche jaune clignotante, gestes des agents et ordre des priorités, lignes blanches et jaunes, zébras.",
      "Signaux lumineux, injonctions des agents, marquages au sol et ordre de priorité des règles",
      ["En France, les feux passent du <b>vert au jaune puis au rouge</b>, et du rouge directement au vert. Au jaune, on s’arrête si c’est possible sans danger.",
       "<b>Ordre de priorité</b> : agent, puis feux, puis panneaux, puis règles générales comme la priorité à droite.",
       "<b>Ligne continue</b> : jamais franchie. <b>Ligne discontinue</b> : franchissable si c’est sans danger. <b>Ligne jaune continue</b> au trottoir : arrêt et stationnement interdits."],
      [("Le feu est vert, mais un agent lève le bras verticalement. Que fais-tu ?", ["Les ordres de l’agent passent avant les feux", "Bras levé : arrêt"],
        "Je m’arrête avant le carrefour")],
      ["Accélérer au feu jaune alors qu’on peut s’arrêter.", "Croire qu’un feu jaune clignotant donne la priorité.", "Franchir une ligne continue pour dépasser un tracteur."],
      [("Peut-on passer au feu jaune ?", "Seulement si tu es trop près de la ligne pour t’arrêter sans danger."),
       ("Que faire si l’agent et le feu donnent des ordres différents ?", "Suivre l’agent : ses injonctions l’emportent sur les feux.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="les feux et les marquages"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (22, ctx(Q.lane, GEN)), (16, ctx(agent, GEN)), (16, ctx(yellow_scene, GEN)), (14, ctx(flash, GEN))]),
]
