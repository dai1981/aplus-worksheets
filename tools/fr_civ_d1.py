# -*- coding: utf-8 -*-
"""Examen civique, partie 1 : principes et valeurs de la République (drv.py fr-civ principes-et-valeurs-de-la-republique)."""
import datetime as dt
import drv
import fr_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("fr-civ", *a, **k)


NAMES = ["Amina", "Lucas", "Fatou", "Hugo", "Mariam", "Thomas", "Leïla", "Karim", "Inès", "Paul", "Sofia", "Yanis", "Chloé", "Omar", "Nadia", "Julien"]
BOYS = ["Lucas", "Hugo", "Thomas", "Karim", "Paul", "Yanis", "Omar", "Julien", "Mamadou", "Antoine", "Mehdi", "Nicolas", "Samir", "Bilal", "Théo", "Ibrahim"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]

# ================================================================ 1. Devise, symboles et laïcité
SYMB = [
    ("la devise de la République", "« Liberté, Égalité, Fraternité »"),
    ("l’hymne national", "La Marseillaise"),
    ("le drapeau", "le drapeau tricolore bleu, blanc, rouge"),
    ("Marianne", "la figure féminine qui représente la République"),
    ("la fête nationale", "le 14 juillet"),
    ("le principe de la République", "« gouvernement du peuple, par le peuple et pour le peuple »"),
    ("la langue de la République", "le français"),
    ("le coq gaulois", "un symbole traditionnel de la France, souvent utilisé dans le sport"),
    ("le bonnet phrygien", "le bonnet rouge que porte Marianne, symbole de la liberté"),
]
VALEUR = [
    ("la liberté", "chacun peut agir, penser et s’exprimer dans le respect de la loi et des autres"),
    ("l’égalité", "tous les citoyens ont les mêmes droits et les mêmes devoirs devant la loi"),
    ("la fraternité", "la solidarité et l’entraide entre tous les membres de la société"),
    ("la laïcité", "l’État est neutre face aux religions et garantit la liberté de croire ou de ne pas croire"),
    ("la souveraineté nationale", "le pouvoir appartient au peuple, qui l’exerce par ses représentants et par le référendum"),
    ("l’indivisibilité", "la République est une seule et même nation sur tout son territoire"),
    ("la démocratie", "les citoyens choisissent leurs représentants par des élections libres"),
    ("la République sociale", "l’État aide les personnes en difficulté et protège la santé et l’éducation"),
]
G_SYM = {
    "un symbole officiel de la République": ["le drapeau tricolore", "La Marseillaise", "la devise « Liberté, Égalité, Fraternité »", "le 14 juillet",
                                             "Marianne", "le sceau de la République"],
    "un mot de la devise de la République": ["Liberté", "Égalité", "Fraternité"],
}
G_LAIC = {
    "un comportement permis par la laïcité": ["prier dans un lieu de culte", "changer de religion", "ne croire en aucun dieu", "critiquer une religion dans le respect de la loi",
                                              "porter un signe religieux dans la rue", "célébrer une fête religieuse en famille"],
    "un comportement interdit par la loi": ["porter un signe religieux ostensible comme élève d’une école publique", "cacher son visage dans l’espace public",
                                            "refuser un soin à une personne à cause de sa religion", "obliger quelqu’un à changer de religion",
                                            "imposer une prière à ses collègues au travail dans un service public", "menacer une personne à cause de sa religion"],
}
SY_QA = [
    ("Quelle est la devise de la République française ?", "Liberté, Égalité, Fraternité", ["Travail, Famille, Patrie", "Unité, Paix, Progrès", "Justice, Ordre, Liberté"],
     "La devise figure dans l’article 2 de la Constitution et sur les bâtiments publics."),
    ("Quel est l’hymne national de la France ?", "La Marseillaise", ["Le Chant des partisans", "L’Internationale", "La Madelon"],
     "Écrite en 1792 par Rouget de Lisle, elle est l’hymne national depuis 1795, puis de nouveau depuis 1879."),
    ("Quelles sont les couleurs du drapeau français ?", "Bleu, blanc, rouge", ["Bleu, blanc, vert", "Rouge, blanc, noir", "Bleu, jaune, rouge"],
     "Le drapeau tricolore est l’emblème national."),
    ("Quelle est la date de la fête nationale française ?", "Le 14 juillet", ["Le 1er mai", "Le 11 novembre", "Le 8 mai"],
     "Elle rappelle la prise de la Bastille en 1789 et la fête de la Fédération en 1790."),
    ("Qui représente la République française sur les timbres et dans les mairies ?", "Marianne", ["Jeanne d’Arc", "Napoléon", "Le président de la République"],
     "Marianne porte souvent un bonnet phrygien, symbole de liberté."),
    ("Que dit l’article 1er de la Constitution sur la République ?", "Elle est indivisible, laïque, démocratique et sociale",
     ["Elle est royale, catholique et centralisée", "Elle est fédérale et religieuse", "Elle est laïque mais réservée aux citoyens nés en France"],
     "L’article 1er dit aussi que tous les citoyens sont égaux devant la loi."),
    ("Quelle loi a séparé les Églises et l’État ?", "La loi du 9 décembre 1905", ["La loi du 14 juillet 1789", "La loi de 1958", "La loi de 1981"],
     "Depuis 1905, la République ne reconnaît, ne salarie et ne subventionne aucun culte."),
    ("Que signifie la laïcité pour l’État ?", "L’État est neutre et ne favorise aucune religion", ["L’État interdit toutes les religions",
     "L’État choisit une religion officielle", "L’État paie les responsables religieux"], "La laïcité protège aussi la liberté de chacun de croire ou de ne pas croire."),
    ("Un agent de la mairie à son guichet peut-il porter un signe religieux ?", "Non, les agents publics doivent être neutres", ["Oui, toujours",
     "Oui, s’il travaille le dimanche", "Seulement s’il est maire"], "La neutralité s’applique aux agents du service public, pas aux usagers."),
    ("Un usager peut-il porter un signe religieux dans une mairie ?", "Oui, s’il ne cache pas son visage", ["Non, jamais", "Seulement avec une autorisation du préfet",
     "Seulement le samedi"], "Les usagers sont libres ; seule la dissimulation du visage est interdite dans l’espace public."),
    ("Depuis 2004, que n’ont pas le droit de porter les élèves des écoles, collèges et lycées publics ?", "Des signes religieux ostensibles",
     ["Des vêtements de couleur", "Des chaussures de sport", "Un cartable"], "La loi du 15 mars 2004 protège la neutralité de l’école publique."),
    ("Est-il permis de cacher son visage dans l’espace public ?", "Non, c’est interdit depuis 2010", ["Oui, partout", "Oui, mais seulement à la mairie",
     "Oui, dans les transports"], "La loi du 11 octobre 2010 interdit la dissimulation du visage dans l’espace public."),
    ("Quelle est la langue de la République ?", "Le français", ["L’anglais", "Le latin", "Toutes les langues régionales à égalité"],
     "L’article 2 de la Constitution le dit. Les langues régionales font partie du patrimoine de la France."),
]
SY_TF = [
    "la devise de la République est [« Liberté, Égalité, Fraternité »|« Travail, Famille, Patrie »|« Paix, Ordre, Progrès »|« Unité, Force, Justice »]",
    "l’hymne national est [La Marseillaise|Le Chant des partisans|L’Internationale|La Madelon]",
    "la fête nationale française est le [14 juillet|1er mai|11 novembre|8 mai]",
    "la loi de séparation des Églises et de l’État date de [1905|1789|1958|1946]",
    "le drapeau français est [bleu, blanc, rouge|bleu, blanc, vert|rouge, blanc, noir|bleu, jaune, rouge]",
    "la figure féminine qui représente la République s’appelle [Marianne|Jeanne|Clotilde|Victoire]",
    "La Marseillaise a été écrite en [1792|1789|1848|1905] par Rouget de Lisle",
    "la langue de la République est [le français|l’anglais|le latin|le breton]",
    ("La République ne reconnaît et ne finance aucun culte.", "La République choisit une religion officielle."),
    ("La laïcité garantit la liberté de croire ou de ne pas croire.", "La laïcité interdit de pratiquer une religion."),
    ("Les agents du service public doivent rester neutres.", "Un agent de la mairie peut faire de la propagande religieuse à son guichet."),
    ("Chacun peut changer de religion ou n’en avoir aucune.", "En France, on doit garder la religion de ses parents."),
    ("La République est indivisible, laïque, démocratique et sociale.", "La République est fédérale et religieuse."),
    ("Il est interdit de cacher son visage dans l’espace public.", "On peut cacher son visage partout dans la rue."),
]
SC_LAIC = [
    ("Une enseignante d’une école publique porte un voile pendant ses cours.", "Ce n’est pas permis : elle doit être neutre"),
    ("Une mère d’élève porte une croix autour du cou en venant chercher son enfant.", "C’est permis"),
    ("Un employé de la préfecture affiche un symbole religieux sur son guichet.", "Ce n’est pas permis : il doit être neutre"),
    ("Un homme prie dans une mosquée le vendredi.", "C’est permis"),
    ("Un élève de lycée public vient en cours avec une grande croix bien visible.", "Ce n’est pas permis : la loi de 2004 l’interdit"),
    ("Une femme se promène dans la rue avec le visage entièrement caché.", "Ce n’est pas permis : la loi de 2010 l’interdit"),
    ("Une famille célèbre Noël, l’Aïd ou Hanoucca à la maison.", "C’est permis"),
    ("Un patient refuse d’être soigné par un médecin femme pour des raisons religieuses à l’hôpital public.", "Ce n’est pas permis : l’hôpital ne choisit pas selon la religion"),
    ("Un étudiant à l’université porte une kippa.", "C’est permis"),
    ("Un maire fait installer un signe religieux dans la salle du conseil municipal.", "Ce n’est pas permis : la mairie doit être neutre"),
]
SC_LAIC_OPTS = ["C’est permis", "Ce n’est pas permis : elle doit être neutre", "Ce n’est pas permis : il doit être neutre",
                "Ce n’est pas permis : la loi de 2004 l’interdit", "Ce n’est pas permis : la loi de 2010 l’interdit",
                "Ce n’est pas permis : l’hôpital ne choisit pas selon la religion", "Ce n’est pas permis : la mairie doit être neutre"]

FETES = [("la fête nationale", 7, 14), ("la fête du Travail", 5, 1), ("l’armistice de 1918", 11, 11), ("la victoire de 1945", 5, 8),
         ("le jour de l’An", 1, 1), ("Noël", 12, 25), ("l’Assomption", 8, 15), ("la Toussaint", 11, 1)]


def fete_maker(R, lv):
    n, m, d = R.choice(FETES)
    if R.random() < 0.35:
        w = ["le %s %s" % ("1er" if x[2] == 1 else x[2], MOIS[x[1] - 1]) for x in FETES if x[0] != n]
        R.shuffle(w)
        a = "le %s %s" % ("1er" if d == 1 else d, MOIS[m - 1])
        return item("Quelle est la date de %s, jour férié en France ?" % n, C.cp(a), [C.cp(x) for x in w[:3]], "%s est %s." % (C.cp(n), a))
    y = R.randint(2027, 2060)
    wd = dt.date(y, m, d).weekday()
    w = [JOURS[(wd + k) % 7] for k in (1, 2, 5)]
    dd = "1er" if d == 1 else str(d)
    return item("En %d, quel jour de la semaine tombe %s (le %s %s) ?" % (y, n, dd, MOIS[m - 1]), C.cp(JOURS[wd]), [C.cp(x) for x in w],
                "Le %s %s %d est un %s." % (dd, MOIS[m - 1], y, JOURS[wd]))


def bastille_maker(R, lv):
    y = R.randint(2027, 2099)
    k = R.choice(["b", "f", "m", "l"])
    if k == "b":
        a = y - 1789
        q = "Le 14 juillet %d, combien d’années se seront écoulées depuis la prise de la Bastille ?" % y
        e = "%d − 1789 = %d." % (y, a)
    elif k == "f":
        a = y - 1905
        q = "En %d, depuis combien d’années la loi de séparation des Églises et de l’État existe-t-elle ?" % y
        e = "%d − 1905 = %d." % (y, a)
    elif k == "m":
        a = y - 1792
        q = "En %d, depuis combien d’années La Marseillaise a-t-elle été écrite ?" % y
        e = "%d − 1792 = %d." % (y, a)
    else:
        a = y - 1958
        q = "En %d, depuis combien d’années la Constitution de la Ve République existe-t-elle ?" % y
        e = "%d − 1958 = %d." % (y, a)
    return item(q, "%d ans" % a, ["%d ans" % (a + d) for d in (-10, 1, 10)], e)


# ================================================================ 2. Égalité et lutte contre les discriminations
DDHC = [
    ("l’article 1er de la Déclaration de 1789", "les hommes naissent et demeurent libres et égaux en droits"),
    ("l’article 4 de la Déclaration de 1789", "la liberté consiste à pouvoir faire tout ce qui ne nuit pas à autrui"),
    ("l’article 9 de la Déclaration de 1789", "tout homme est présumé innocent jusqu’à ce qu’il ait été déclaré coupable"),
    ("l’article 10 de la Déclaration de 1789", "nul ne doit être inquiété pour ses opinions, même religieuses"),
    ("l’article 11 de la Déclaration de 1789", "la libre communication des pensées et des opinions est un des droits les plus précieux"),
    ("l’article 13 de la Déclaration de 1789", "chacun contribue aux dépenses publiques selon ses moyens"),
    ("l’article 17 de la Déclaration de 1789", "la propriété est un droit inviolable et sacré"),
]
CRITERE = ["l’origine", "le sexe", "la religion", "l’âge", "le handicap", "l’orientation sexuelle", "l’état de santé", "l’apparence physique",
           "le lieu de résidence", "la situation de famille", "les opinions politiques", "le nom de famille", "la grossesse", "l’identité de genre"]
NONCRIT = ["les diplômes demandés pour le poste", "l’expérience professionnelle utile", "le respect des horaires de travail", "la maîtrise d’un logiciel exigé",
           "le permis de conduire pour un poste de chauffeur", "les compétences pour le métier"]
EGAL = [
    ("1944", "les femmes obtiennent le droit de vote"),
    ("1965", "les femmes peuvent travailler et ouvrir un compte en banque sans l’autorisation de leur mari"),
    ("1975", "la loi Veil autorise l’interruption volontaire de grossesse"),
    ("1972", "la loi pose le principe de l’égalité de salaire entre femmes et hommes"),
    ("2000", "la loi sur la parité favorise l’égal accès des femmes et des hommes aux mandats électoraux"),
    ("2013", "le mariage est ouvert aux couples de même sexe"),
    ("1848", "l’esclavage est définitivement aboli dans les colonies françaises"),
    ("1981", "la peine de mort est abolie"),
    ("2024", "la liberté de recourir à l’IVG est inscrite dans la Constitution"),
]
ACTEUR = [
    ("le Défenseur des droits", "une autorité indépendante qui aide gratuitement les victimes de discrimination"),
    ("le 3919", "le numéro gratuit et anonyme pour les femmes victimes de violences"),
    ("le 119", "le numéro pour signaler un enfant en danger"),
    ("le 17", "le numéro de la police ou de la gendarmerie en cas d’urgence"),
    ("le conseil de prud’hommes", "le tribunal qui juge les conflits entre salariés et employeurs"),
    ("l’inspection du travail", "le service de l’État qui contrôle que les employeurs respectent le droit du travail"),
    ("une association antiraciste", "une association qui peut accompagner une victime de racisme"),
]
G_DISC = {
    "une discrimination interdite par la loi": ["refuser un logement à cause de l’origine", "payer moins une femme pour le même travail",
                                               "refuser un emploi à une femme enceinte à cause de sa grossesse", "refuser l’entrée d’un restaurant à cause de la couleur de peau",
                                               "refuser un stage à cause du nom de famille", "licencier un salarié à cause de sa religion"],
    "une décision permise": ["choisir le candidat qui a le diplôme demandé", "refuser un logement à une personne qui n’a pas fourni les documents demandés",
                             "demander le même tarif à tous les clients", "choisir le candidat le plus expérimenté", "refuser l’entrée à une personne qui menace les clients"],
}
EG_QA = [
    ("En quelle année a été adoptée la Déclaration des droits de l’homme et du citoyen ?", "1789", ["1792", "1848", "1905"],
     "Elle a été adoptée le 26 août 1789 et fait partie de la Constitution."),
    ("Que dit l’article 1er de la Déclaration de 1789 ?", "Les hommes naissent et demeurent libres et égaux en droits",
     ["Le roi décide de toutes les lois", "Seuls les citoyens riches peuvent voter", "Chacun doit suivre la religion de l’État"],
     "C’est la base du principe d’égalité."),
    ("Depuis quand les femmes ont-elles le droit de vote en France ?", "Depuis 1944", ["Depuis 1789", "Depuis 1905", "Depuis 1968"],
     "L’ordonnance du 21 avril 1944 leur donne le droit de vote ; elles votent pour la première fois en 1945."),
    ("Une femme et un homme font le même travail. Comment doivent-ils être payés ?", "Au même salaire", ["L’homme doit gagner plus",
     "La femme doit gagner plus", "Cela dépend de leur religion"], "L’égalité salariale est une obligation légale."),
    ("Qu’est-ce qu’une discrimination ?", "Traiter une personne moins bien à cause d’un critère interdit, comme l’origine ou le sexe",
     ["Choisir un candidat pour ses compétences", "Demander un justificatif de domicile", "Refuser une personne qui arrive en retard à un examen"],
     "La loi liste plus de vingt critères interdits."),
    ("Qui peut aider gratuitement une victime de discrimination ?", "Le Défenseur des droits", ["Le président de la République seul", "Le maire de Paris", "Une banque"],
     "Le Défenseur des droits est une autorité indépendante."),
    ("Quel numéro appeler si une femme est victime de violences conjugales ?", "Le 3919", ["Le 119", "Le 115", "Le 15"],
     "Le 3919 est gratuit et anonyme, 24 heures sur 24. En cas de danger immédiat, appeler le 17."),
    ("En quelle année la peine de mort a-t-elle été abolie en France ?", "1981", ["1945", "1968", "2002"],
     "La loi portée par Robert Badinter a été votée en 1981."),
    ("Une personne mariée peut-elle épouser une deuxième personne en France ?", "Non, la polygamie est interdite", ["Oui, avec l’accord du maire",
     "Oui, si sa religion le permet", "Oui, si les deux épouses sont d’accord"], "Le mariage en France est monogame."),
    ("À partir de quel âge peut-on se marier en France ?", "18 ans", ["16 ans", "15 ans", "21 ans"],
     "Depuis 2006, l’âge minimum est 18 ans pour les femmes comme pour les hommes. Un mariage forcé est un délit."),
    ("Qui exerce l’autorité parentale sur un enfant ?", "Les deux parents ensemble", ["Seulement le père", "Seulement la mère", "Le grand-père"],
     "Le père et la mère ont les mêmes droits et devoirs envers l’enfant."),
]
EG_TF = [
    "la Déclaration des droits de l’homme et du citoyen date de [1789|1792|1848|1905]",
    "les femmes ont obtenu le droit de vote en [1944|1789|1905|1968]",
    "la peine de mort a été abolie en [1981|1945|1968|2002]",
    "l’esclavage a été définitivement aboli en [1848|1789|1905|1945]",
    "le mariage a été ouvert aux couples de même sexe en [2013|1999|1981|2004]",
    "on peut se marier en France à partir de [18|16|15|21] ans",
    "le numéro pour les femmes victimes de violences est le [3919|119|115|15]",
    "la loi Veil sur l’IVG date de [1975|1968|1981|1944]",
    ("Les femmes et les hommes ont les mêmes droits.", "Le mari décide seul pour sa femme."),
    ("Refuser un logement à cause de l’origine est puni par la loi.", "Un propriétaire peut refuser un locataire à cause de sa religion."),
    ("Le mariage forcé est interdit en France.", "Les parents peuvent obliger leur fille à se marier."),
    ("Les violences au sein du couple sont punies par la loi.", "Les violences dans le couple sont une affaire privée que la loi ne punit pas."),
    ("Le père et la mère exercent ensemble l’autorité parentale.", "Seul le père décide pour les enfants."),
    ("Une victime de discrimination peut saisir le Défenseur des droits.", "Une victime de discrimination ne peut rien faire."),
]


def crit_maker(R, lv):
    n = R.choice(NAMES)
    job = R.choice(["d’aide-soignant", "de vendeur", "de comptable", "de cuisinier", "de chauffeur", "de secrétaire", "d’agent d’accueil", "de boulanger"])
    if R.random() < 0.75:
        c = R.choice(CRITERE)
        q = "Un employeur refuse %s pour un poste %s à cause de %s. Est-ce permis ?" % (n, job, c)
        a = "Non, c’est une discrimination interdite"
        e = "%s fait partie des critères de discrimination interdits par la loi." % C.cp(c)
    else:
        c = R.choice(NONCRIT)
        q = "Un employeur choisit un autre candidat que %s pour un poste %s à cause de %s. Est-ce permis ?" % (n, job, c)
        a = "Oui, c’est un critère objectif lié au poste"
        e = "Un employeur peut choisir selon des critères objectifs liés au travail."
    w = ["Non, c’est une discrimination interdite", "Oui, c’est un critère objectif lié au poste", "Oui, si le maire est d’accord", "Seulement dans une petite entreprise"]
    return item(q, a, [x for x in w if x != a][:3], e)


def age_mar_maker(R, lv):
    n = R.choice(NAMES)
    a = R.randint(14, 30)
    ok = a >= 18
    q = "%s a %d ans et veut se marier en France. Est-ce possible ?" % (n, a)
    return item(q, "Oui" if ok else "Non, il faut avoir 18 ans", ["Non, il faut avoir 18 ans" if ok else "Oui", "Oui, avec l’accord des parents seulement",
                                                                    "Oui, si la religion le permet"],
                "On peut se marier en France à partir de 18 ans.")


UNITS = [
    U("devise-symboles-et-laicite", 1, "Devise, symboles et laïcité : examen civique", "Devise, symboles et laïcité",
      "Questions d’entraînement à l’examen civique sur la devise, le drapeau, La Marseillaise, Marianne, le 14 juillet et le principe de laïcité.",
      "Liberté, Égalité, Fraternité", "Les symboles de la République, la fête nationale, la loi de 1905 sur la laïcité et la neutralité des services publics.",
      "Les valeurs et les symboles de la République et le principe de laïcité",
      ["La devise est <b>« Liberté, Égalité, Fraternité »</b>. L’hymne est <b>La Marseillaise</b>, le drapeau est <b>bleu, blanc, rouge</b>, la fête nationale est le <b>14 juillet</b>.",
       "La République est <b>indivisible, laïque, démocratique et sociale</b> (article 1er de la Constitution). <b>Marianne</b> la représente.",
       "La <b>laïcité</b> (loi de <b>1905</b>) : l’État est neutre et chacun est libre de croire ou de ne pas croire. Les <b>agents publics</b> sont neutres, les <b>usagers</b> sont libres."],
      [("Un usager peut-il porter un signe religieux à la mairie ?", ["La neutralité vaut pour les agents, pas pour les usagers", "Il ne doit pas cacher son visage"],
        "Oui")],
      ["Confondre la neutralité des agents publics et la liberté des usagers.", "Croire que la laïcité interdit les religions ; elle garantit la liberté de culte.",
       "Confondre le 14 juillet (fête nationale) et le 11 novembre (armistice de 1918)."],
      [("La laïcité interdit-elle de porter un signe religieux dans la rue ?", "Non. Chacun peut montrer sa religion dans la rue. Seul le fait de cacher son visage est interdit."),
       ("Pourquoi le 14 juillet ?", "Il rappelle la prise de la Bastille le 14 juillet 1789 et la fête de la Fédération le 14 juillet 1790.")],
      dict(qa=SY_QA, tf=SY_TF, topic="les valeurs et les symboles de la République", w_roman=3, w_count=1),
      [C.pr(SYMB, "Qu’est-ce que %s ?", "De quoi s’agit-il : %s ?", 14), C.pr(VALEUR, "Que signifie %s ?", "Quel principe correspond à cette définition : %s ?", 18),
       (16, C.scen(SC_LAIC, SC_LAIC_OPTS, "Est-ce permis ? %s")), (22, fete_maker), (14, bastille_maker)]
      + C.grp(G_SYM, 10, 6) + C.grp(G_LAIC, 20, 7)),
    U("egalite-et-lutte-contre-les-discriminations", 2, "Égalité et discriminations : examen civique", "Égalité et discriminations",
      "Questions d’entraînement à l’examen civique sur la Déclaration de 1789, l’égalité femmes-hommes, les discriminations interdites et l’aide aux victimes.",
      "Égaux en droits", "Déclaration de 1789, égalité entre femmes et hommes, critères de discrimination, Défenseur des droits, 3919 et 119.",
      "L’égalité des droits et la lutte contre les discriminations",
      ["Selon la <b>Déclaration de 1789</b>, les hommes naissent et demeurent <b>libres et égaux en droits</b>.",
       "Les <b>femmes et les hommes</b> ont les mêmes droits : vote depuis <b>1944</b>, même salaire pour le même travail, autorité parentale partagée, mariage à <b>18 ans</b>, sans contrainte.",
       "Une <b>discrimination</b> traite une personne moins bien à cause d’un critère interdit (origine, sexe, religion, âge, handicap…). Le <b>Défenseur des droits</b> aide les victimes."],
      [("Un employeur refuse une candidate parce qu’elle est enceinte. Est-ce permis ?", ["La grossesse est un critère interdit", "C’est une discrimination"], "Non")],
      ["Croire qu’un employeur peut choisir selon la religion ou l’origine.", "Confondre le 3919 (violences faites aux femmes) et le 119 (enfance en danger).",
       "Croire que les violences dans le couple sont une affaire privée ; elles sont punies par la loi."],
      [("Que faire si je suis victime de discrimination ?", "Garde des preuves, contacte le Défenseur des droits (gratuit) ou porte plainte à la police ou à la gendarmerie."),
       ("Le mariage religieux suffit-il ?", "Non. Seul le mariage civil, à la mairie, a une valeur légale. Il doit avoir lieu avant toute cérémonie religieuse.")],
      dict(qa=EG_QA, tf=EG_TF, topic="l’égalité et les discriminations", w_roman=3, w_count=1),
      [C.pr(DDHC, "Que dit %s ?", "Quel texte dit cela : %s ?", 14), C.pr(EGAL, "Que s’est-il passé en %s ?", "En quelle année : %s ?", 16),
       C.pr(ACTEUR, "Qu’est-ce que %s ?", "Qui est-ce : %s ?", 14), (30, crit_maker), (10, age_mar_maker)]
      + C.grp(G_DISC, 18, 12)),
]
