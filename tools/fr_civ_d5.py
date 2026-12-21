# -*- coding: utf-8 -*-
"""Examen civique, partie 5 : vivre dans la société française (drv.py fr-civ vivre-dans-la-societe-francaise)."""
import datetime as dt
import drv
import fr_cit_c as C
from sci_common import item
from fr_civ_d1 import NAMES, BOYS, MOIS, JOURS
from fr_civ_d2 import nb


def U(*a, **k):
    return drv.U("fr-civ", *a, **k)


def eur(x):
    return nb(x) + " €"


# ================================================================ 12. Travail et protection sociale
ORG = [
    ("France Travail", "l’organisme qui aide à chercher un emploi et verse les allocations chômage"),
    ("la CAF", "la caisse qui verse les allocations familiales et les aides au logement"),
    ("l’Assurance maladie", "l’organisme qui rembourse une partie des frais de santé"),
    ("l’URSSAF", "l’organisme qui collecte les cotisations sociales"),
    ("la caisse de retraite", "l’organisme qui verse la pension de retraite"),
    ("la mutuelle", "l’assurance complémentaire qui rembourse ce que l’Assurance maladie ne paie pas"),
    ("l’inspection du travail", "le service de l’État qui contrôle le respect du droit du travail"),
    ("un syndicat", "une organisation qui défend les intérêts des salariés"),
    ("la médecine du travail", "le service de santé qui suit la santé des salariés"),
    ("le conseil de prud’hommes", "le tribunal des conflits entre salarié et employeur"),
]
CONTRAT = [
    ("le CDI", "un contrat de travail à durée indéterminée, sans date de fin"),
    ("le CDD", "un contrat de travail à durée déterminée, avec une date de fin"),
    ("le contrat d’apprentissage", "un contrat qui associe travail en entreprise et formation dans un centre"),
    ("la période d’essai", "le début du contrat pendant lequel chacun peut y mettre fin plus facilement"),
    ("le bulletin de paie", "le document remis chaque mois qui détaille le salaire et les cotisations"),
    ("le SMIC", "le salaire minimum que doit recevoir un salarié"),
    ("la démission", "la décision du salarié de quitter son emploi"),
    ("le licenciement", "la décision de l’employeur de mettre fin au contrat"),
    ("la rupture conventionnelle", "la fin du contrat décidée d’un commun accord entre salarié et employeur"),
    ("l’intérim", "le travail temporaire par une agence pour le compte d’une entreprise"),
]
G_TRAV = {
    "un droit du salarié": ["être payé au moins au SMIC", "avoir cinq semaines de congés payés", "faire grève", "adhérer à un syndicat",
                            "recevoir un bulletin de paie", "être protégé contre le harcèlement"],
    "une obligation du salarié": ["respecter les horaires prévus", "exécuter le travail demandé dans le cadre du contrat", "respecter les règles de sécurité",
                                  "prévenir l’employeur en cas d’absence", "envoyer un arrêt maladie dans les délais"],
}
TR_QA = [
    ("Quelle est la durée légale du travail en France pour un temps plein ?", "35 heures par semaine", ["39 heures par semaine", "40 heures par semaine",
     "48 heures par semaine"], "Au-delà, les heures sont des heures supplémentaires, mieux payées."),
    ("Combien de semaines de congés payés un salarié à temps plein a-t-il par an ?", "Cinq semaines", ["Deux semaines", "Trois semaines", "Huit semaines"],
     "Il acquiert 2,5 jours ouvrables par mois de travail."),
    ("Quel est le seul jour férié qui doit être chômé et payé pour tous les salariés ?", "Le 1er mai", ["Le 14 juillet", "Le 11 novembre", "Le 25 décembre"],
     "Les autres jours fériés sont souvent chômés, selon l’entreprise ou la convention collective."),
    ("À partir de quel âge peut-on, en règle générale, travailler en France ?", "16 ans", ["14 ans", "12 ans", "18 ans"],
     "Des petits travaux sont possibles avant pendant les vacances, avec des règles strictes."),
    ("Quel organisme aide à trouver un emploi et verse les allocations chômage ?", "France Travail", ["La CAF", "La mairie", "La préfecture"],
     "France Travail a remplacé Pôle emploi en 2024."),
    ("Qui verse les allocations familiales ?", "La CAF", ["France Travail", "La banque", "L’employeur"], "La caisse d’allocations familiales verse aussi les aides au logement."),
    ("Quelle carte permet de se faire rembourser ses soins par l’Assurance maladie ?", "La carte Vitale", ["La carte bancaire", "La carte d’électeur",
     "La carte grise"], "Elle contient tes informations d’assuré social."),
    ("Que signifie CDI ?", "Contrat à durée indéterminée", ["Contrat de droit international", "Contrat d’insertion", "Contrat de durée incertaine"],
     "Le CDI est la forme normale du contrat de travail."),
    ("Le salaire minimum en France s’appelle :", "Le SMIC", ["Le RSA", "La CAF", "Le PEL"], "Son montant est réévalué au moins une fois par an."),
    ("Que fait un syndicat ?", "Il défend les intérêts des salariés", ["Il verse les salaires", "Il juge les conflits", "Il recrute les ministres"],
     "Chacun est libre d’adhérer au syndicat de son choix."),
    ("Que doit faire un salarié malade qui ne peut pas aller travailler ?", "Prévenir son employeur et envoyer un arrêt de travail du médecin",
     ["Rien, il peut rester chez lui sans rien dire", "Démissionner", "Envoyer un certificat de son voisin"], "L’arrêt doit être envoyé dans les 48 heures."),
]
TR_TF = [
    "la durée légale du travail est de [35|39|40|48] heures par semaine",
    "un salarié à temps plein a [cinq|deux|trois|huit] semaines de congés payés par an",
    "le seul jour férié obligatoirement chômé est le [1er mai|14 juillet|11 novembre|15 août]",
    "on acquiert [2,5|1,5|3|4] jours ouvrables de congés par mois de travail",
    "l’organisme qui aide les demandeurs d’emploi s’appelle [France Travail|la CAF|l’URSSAF|la mutuelle]",
    "les allocations familiales sont versées par [la CAF|France Travail|l’employeur|la mairie]",
    "en règle générale, on peut travailler à partir de [16|14|12|18] ans",
    "un arrêt de travail doit être envoyé dans les [48 heures|deux semaines|trois mois|six mois]",
    ("Un employeur doit payer au moins le SMIC.", "Un employeur peut payer moins que le SMIC si le salarié est étranger."),
    ("Le contrat de travail peut être un CDI ou un CDD.", "Un contrat de travail est toujours oral et sans règles."),
    ("Les heures supplémentaires sont mieux payées que les heures normales.", "Les heures supplémentaires ne sont jamais payées."),
    ("Un salarié a droit à un bulletin de paie chaque mois.", "Le bulletin de paie est remis une fois tous les cinq ans."),
    ("La carte Vitale permet le remboursement des soins.", "La carte Vitale sert à voter."),
]


def conges_maker(R, lv):
    n = R.choice(BOYS)
    m = R.randint(1, 15)
    start = R.randint(1, 12)
    j = min(30, m * 2.5)
    f = lambda x: ("%.1f" % x).replace(".0", "").replace(".", ",")
    q = "%s travaille à temps plein depuis le 1er %s, soit %d mois complet%s. Combien de jours ouvrables de congés payés a-t-il acquis ?" % (
        n, MOIS[start - 1], m, "s" if m > 1 else "")
    w = []
    for x in (m * 2, m * 3, j + 5, j - 5, m + 2, j + 2.5):
        if x > 0 and f(x) != f(j) and f(x) not in w:
            w.append(f(x))
    e = "2,5 jours par mois : %d × 2,5 = %s jours%s." % (m, f(m * 2.5), ", avec un maximum de 30 jours par an" if m * 2.5 > 30 else "")
    return item(q, "%s jours" % f(j), ["%s jours" % x for x in w[:3]], e)


def heures_maker(R, lv):
    n = R.choice(BOYS)
    h = R.randint(36, 46)
    jours = R.choice([5, 6])
    a = h - 35
    q = "%s travaille à temps plein %d heures par semaine, réparties sur %d jours. Combien d’heures supplémentaires fait-il chaque semaine ?" % (n, h, jours)
    return item(q, "%d heures" % a if a > 1 else "1 heure", ["%d heures" % x for x in (a + 4, a + 2, h)],
                "La durée légale est de 35 heures : %d − 35 = %d." % (h, a))


# ================================================================ 13. Santé, logement et vie quotidienne
LOG = [
    ("le bail", "le contrat de location signé entre le propriétaire et le locataire"),
    ("le dépôt de garantie", "la somme versée à l’entrée et rendue au départ si le logement n’est pas abîmé"),
    ("l’état des lieux", "le document qui décrit l’état du logement à l’entrée et à la sortie"),
    ("le préavis", "le délai à respecter pour quitter le logement après avoir prévenu le propriétaire"),
    ("les charges", "les dépenses communes comme l’eau ou l’entretien de l’immeuble, ajoutées au loyer"),
    ("l’assurance habitation", "l’assurance obligatoire pour le locataire contre les dégâts des eaux ou l’incendie"),
    ("l’aide personnalisée au logement (APL)", "une aide de la CAF pour payer le loyer"),
    ("la trêve hivernale", "la période du 1er novembre au 31 mars pendant laquelle les expulsions sont interdites"),
    ("le HLM", "un logement social au loyer modéré"),
    ("le règlement de copropriété", "les règles de vie communes d’un immeuble"),
]
SANTE = [
    ("le médecin traitant", "le médecin que tu choisis et déclares pour coordonner tes soins"),
    ("la carte Vitale", "la carte qui permet le remboursement des soins"),
    ("la complémentaire santé solidaire", "une aide pour payer la mutuelle quand on a de faibles revenus"),
    ("la pharmacie de garde", "la pharmacie ouverte la nuit, le dimanche et les jours fériés"),
    ("les urgences", "le service de l’hôpital pour les soins graves et urgents"),
    ("la PMI", "la protection maternelle et infantile, qui suit gratuitement les jeunes enfants et les futures mères"),
    ("le carnet de santé", "le carnet où sont notés les vaccins et le suivi médical de l’enfant"),
    ("l’Aide médicale de l’État", "une aide pour les soins des étrangers en situation irrégulière qui ont de faibles revenus"),
]
ECOLE = [
    ("l’école maternelle", "de 3 à 6 ans"), ("l’école élémentaire", "du CP au CM2, de 6 à 11 ans"), ("le collège", "de la 6e à la 3e, de 11 à 15 ans"),
    ("le lycée", "de la seconde à la terminale, de 15 à 18 ans"), ("le brevet", "le diplôme passé en fin de 3e"), ("le baccalauréat", "le diplôme passé en fin de lycée"),
]
G_VIE = {
    "un geste de civilité attendu": ["dire bonjour en entrant dans un commerce", "trier ses déchets", "respecter le calme la nuit dans un immeuble",
                                     "faire la queue à son tour", "ramasser les déjections de son chien", "céder sa place à une personne âgée dans le bus"],
    "un comportement qui peut être sanctionné": ["jeter ses déchets dans la rue", "faire du bruit fort la nuit", "fumer dans un lieu public fermé",
                                                 "voyager sans titre de transport", "stationner sur une place réservée aux personnes handicapées",
                                                 "uriner sur la voie publique"],
}
VQ_QA = [
    ("Dans quel délai faut-il déclarer la naissance d’un enfant à la mairie ?", "Dans les cinq jours qui suivent la naissance", ["Dans le mois",
     "Dans l’année", "Ce n’est pas obligatoire"], "La déclaration est faite à la mairie du lieu de naissance."),
    ("Le mariage civil doit-il avoir lieu avant la cérémonie religieuse ?", "Oui", ["Non, c’est l’inverse", "Seulement à Paris", "Ce n’est pas obligatoire"],
     "Seul le mariage civil, célébré par le maire, a une valeur légale."),
    ("Qu’est-ce que le PACS ?", "Un contrat entre deux personnes majeures pour organiser leur vie commune", ["Un mariage religieux", "Une carte de transport",
     "Une aide au logement"], "Le pacte civil de solidarité existe depuis 1999."),
    ("Pendant quelle période les expulsions locatives sont-elles en principe interdites ?", "Du 1er novembre au 31 mars", ["Du 1er juillet au 31 août",
     "Toute l’année", "Du 15 décembre au 15 janvier"], "C’est la trêve hivernale."),
    ("Pour un logement vide, quel est le montant maximal du dépôt de garantie ?", "Un mois de loyer hors charges", ["Trois mois de loyer",
     "Six mois de loyer", "Un an de loyer"], "Pour un logement meublé, il peut aller jusqu’à deux mois."),
    ("Quelle assurance est obligatoire pour un locataire ?", "L’assurance habitation", ["L’assurance vie", "L’assurance voyage", "L’assurance animaux"],
     "Elle couvre notamment les dégâts des eaux et l’incendie."),
    ("Qui faut-il déclarer comme médecin référent pour être mieux remboursé ?", "Un médecin traitant", ["Un pharmacien", "Le maire", "Un dentiste seulement"],
     "On choisit librement son médecin traitant."),
    ("Comment s’appelle le diplôme de fin de collège ?", "Le diplôme national du brevet", ["Le baccalauréat", "Le CAP", "La licence"],
     "Il se passe en fin de 3e."),
    ("Quel diplôme passe-t-on à la fin du lycée ?", "Le baccalauréat", ["Le brevet", "Le master", "Le permis de conduire"], "Il permet d’entrer dans l’enseignement supérieur."),
    ("L’école publique est-elle payante ?", "Non, elle est gratuite", ["Oui, très chère", "Seulement le lycée est gratuit", "Elle est gratuite seulement pour les Français"],
     "L’école publique est gratuite et laïque depuis les lois Ferry."),
    ("Quel est le délai de préavis du locataire pour un logement vide hors zone tendue ?", "Trois mois", ["Un an", "Une semaine", "Six mois"],
     "Il est d’un mois dans les zones tendues et pour un logement meublé."),
]
VQ_TF = [
    "la naissance doit être déclarée dans les [cinq jours|trois mois|six mois|deux ans]",
    "la trêve hivernale va du [1er novembre au 31 mars|1er juillet au 31 août|1er janvier au 31 décembre|15 décembre au 15 janvier]",
    "le PACS existe depuis [1999|1975|2013|1944]",
    "pour un logement vide, le dépôt de garantie est d’au plus [un mois|trois mois|six mois|un an] de loyer hors charges",
    "le diplôme de fin de collège est [le brevet|le baccalauréat|le CAP|la licence]",
    "l’école maternelle accueille les enfants de [3 à 6 ans|6 à 11 ans|11 à 15 ans|15 à 18 ans]",
    "le collège va de la 6e à la [3e|5e|seconde|terminale]",
    ("Le mariage civil a lieu à la mairie.", "Le mariage religieux suffit pour être marié aux yeux de la loi."),
    ("L’assurance habitation est obligatoire pour le locataire.", "Le locataire n’a jamais besoin d’assurance."),
    ("Un état des lieux est fait à l’entrée et à la sortie du logement.", "L’état des lieux est fait seulement dix ans après l’entrée."),
    ("L’école publique est gratuite.", "Les parents doivent payer l’école primaire publique."),
    ("On peut choisir librement son médecin traitant.", "Le médecin traitant est choisi par le maire."),
]


def depot_maker(R, lv):
    loyer = R.randrange(350, 1400, 10)
    meuble = R.random() < 0.4
    a = loyer * (2 if meuble else 1)
    q = "Le loyer hors charges d’un logement %s est de %s par mois. Quel est le montant maximal du dépôt de garantie ?" % ("meublé" if meuble else "vide", eur(loyer))
    w = [eur(loyer * k) for k in ((1 if meuble else 2), 3, 6)]
    return item(q, eur(a), w, "Au maximum %s de loyer hors charges pour un logement %s : %s." % ("deux mois" if meuble else "un mois", "meublé" if meuble else "vide", eur(a)))


def preavis_maker(R, lv):
    n = R.choice(BOYS)
    meuble = R.random() < 0.35
    tendue = (not meuble) and R.random() < 0.4
    m = R.randint(1, 12)
    p = 1 if (meuble or tendue) else 3
    fin = (m - 1 + p) % 12 + 1
    typ = "un logement meublé" if meuble else ("un logement vide en zone tendue" if tendue else "un logement vide hors zone tendue")
    q = "%s loue %s. Il prévient son propriétaire par lettre recommandée reçue le 10 %s. À partir de quand pourra-t-il quitter le logement sans payer de loyer en plus ?" % (
        n, typ, MOIS[m - 1])
    a = "Le 10 %s" % MOIS[fin - 1]
    w = ["Le 10 %s" % MOIS[(m - 1 + k) % 12] for k in (1, 3, 6) if k != p] + ["Le 11 %s" % MOIS[m - 1]]
    return item(q, a, w[:3], "Le préavis est de %d mois pour %s." % (p, typ))


def treve_maker(R, lv):
    y = R.randint(2027, 2060)
    m = R.randint(1, 12)
    d = R.randint(1, 28)
    ok = not (m >= 11 or m <= 3)
    q = "Un locataire a reçu une décision d’expulsion. Peut-elle être exécutée le %d %s %d ?" % (d, MOIS[m - 1], y)
    a = "Oui, ce n’est pas pendant la trêve hivernale" if ok else "Non, c’est pendant la trêve hivernale"
    w = ["Non, c’est pendant la trêve hivernale" if ok else "Oui, ce n’est pas pendant la trêve hivernale", "Non, les expulsions sont interdites toute l’année",
         "Oui, mais seulement le dimanche"]
    return item(q, a, w, "La trêve hivernale va du 1er novembre au 31 mars.")


def naiss_maker(R, lv):
    y = R.randint(2027, 2060)
    m = R.randint(1, 12)
    d = R.randint(1, 26)
    b = dt.date(y, m, d)
    last = b + dt.timedelta(days=5)
    fmt = lambda x: "le %s %d %s" % (JOURS[x.weekday()], x.day, MOIS[x.month - 1])
    q = "Un enfant est né le %s %d %s %d. Jusqu’à quel jour ses parents peuvent-ils, en principe, déclarer sa naissance à la mairie ?" % (
        JOURS[b.weekday()], d, MOIS[m - 1], y)
    w = [fmt(b + dt.timedelta(days=k)) for k in (2, 14, 30)]
    return item(q, C.cp(fmt(last)), [C.cp(x) for x in w], "La déclaration se fait dans les cinq jours qui suivent le jour de la naissance.")


UNITS = [
    U("travail-et-protection-sociale", 12, "Travail et protection sociale : examen civique", "Travail et protection sociale",
      "Questions d’entraînement à l’examen civique sur le travail en France : contrats, 35 heures, congés payés, SMIC, syndicats, CAF, France Travail et Assurance maladie.",
      "35 heures et cinq semaines de congés", "Contrats de travail, durée légale, congés payés, SMIC, droits et devoirs du salarié, protection sociale et organismes.",
      "Le monde du travail et la protection sociale",
      ["La <b>durée légale</b> du travail est de <b>35 heures</b> par semaine. Chaque mois de travail donne <b>2,5 jours</b> de congés : <b>cinq semaines</b> par an.",
       "Le salaire ne peut pas être inférieur au <b>SMIC</b>. Le contrat est souvent un <b>CDI</b> ou un <b>CDD</b>. Chacun peut adhérer à un <b>syndicat</b> et faire grève.",
       "La <b>protection sociale</b> : <b>Assurance maladie</b> (carte Vitale), <b>CAF</b> (allocations familiales, aide au logement), <b>France Travail</b> (emploi, chômage)."],
      [("Tu travailles depuis 6 mois. Combien de jours de congés as-tu acquis ?", ["2,5 jours par mois", "6 × 2,5 = 15"], "15 jours ouvrables")],
      ["Croire que la durée légale est de 39 heures ; c’est 35 heures depuis 2000.", "Confondre la CAF (allocations familiales) et France Travail (emploi).",
       "Croire qu’un employeur peut payer moins que le SMIC."],
      [("Puis-je travailler avec un titre de séjour ?", "Cela dépend de ton titre : beaucoup permettent de travailler, d’autres demandent une autorisation de travail."),
       ("Que faire si mon employeur ne me paie pas ?", "Garde tes bulletins de paie, contacte l’inspection du travail ou un syndicat, puis le conseil de prud’hommes.")],
      dict(qa=TR_QA, tf=TR_TF, topic="le travail en France", w_roman=3, w_count=1),
      [C.pr(ORG, "Qu’est-ce que %s ?", "Quel organisme est-ce : %s ?", 16), C.pr(CONTRAT, "Qu’est-ce que %s ?", "Comment appelle-t-on cela : %s ?", 18),
       (22, conges_maker), (18, heures_maker)] + C.grp(G_TRAV, 22, 14)),
    U("sante-logement-et-vie-quotidienne", 13, "Santé, logement et vie quotidienne : examen civique", "Santé, logement et vie quotidienne",
      "Questions d’entraînement à l’examen civique sur la vie quotidienne : logement et bail, santé, école, état civil, mariage et règles de civilité.",
      "Bail, carte Vitale, école, mairie", "Louer un logement, se soigner, scolariser ses enfants, déclarer une naissance, se marier ou se pacser, vivre ensemble.",
      "La vie quotidienne en France : logement, santé, école et famille",
      ["Pour <b>louer</b> : un <b>bail</b>, un <b>état des lieux</b>, un <b>dépôt de garantie</b> (un mois de loyer hors charges pour un logement vide) et une <b>assurance habitation</b>.",
       "Pour <b>se soigner</b> : la <b>carte Vitale</b>, un <b>médecin traitant</b>, et le <b>15</b> en urgence. L’<b>école publique</b> est gratuite et laïque.",
       "À la <b>mairie</b> : déclaration de naissance (dans les <b>5 jours</b>), <b>mariage civil</b> (avant toute cérémonie religieuse) ; le <b>PACS</b> organise aussi la vie commune."],
      [("Loyer d’un logement vide : 600 € hors charges. Dépôt de garantie maximal ?", ["Logement vide : un mois de loyer hors charges"], "600 €")],
      ["Croire que le mariage religieux suffit ; seul le mariage civil a une valeur légale.", "Confondre la trêve hivernale (novembre à mars) avec les vacances d’été.",
       "Oublier l’assurance habitation, obligatoire pour le locataire."],
      [("Comment trouver un logement social ?", "Tu peux déposer une demande de logement social en ligne ou à la mairie ; tu reçois un numéro unique."),
       ("Mon enfant doit-il aller à l’école maternelle ?", "L’instruction est obligatoire dès 3 ans. La plupart des enfants vont à l’école maternelle.")],
      dict(qa=VQ_QA, tf=VQ_TF, topic="la vie quotidienne", w_roman=3, w_count=1),
      [C.pr(LOG, "Qu’est-ce que %s ?", "Comment appelle-t-on cela : %s ?", 16), C.pr(SANTE, "Qu’est-ce que %s ?", "De quoi s’agit-il : %s ?", 12),
       C.pr(ECOLE, "Qu’est-ce que %s ?", "Qu’est-ce qui correspond à cela : %s ?", 8),
       (16, depot_maker), (14, preavis_maker), (7, treve_maker), (14, naiss_maker)] + C.grp(G_VIE, 20, 12)),
]
