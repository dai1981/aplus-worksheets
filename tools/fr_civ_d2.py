# -*- coding: utf-8 -*-
"""Examen civique, partie 2 : système institutionnel et politique (drv.py fr-civ systeme-institutionnel-et-politique)."""
import drv
import fr_cit_c as C
from sci_common import item
from fr_civ_d1 import NAMES, BOYS


def U(*a, **k):
    return drv.U("fr-civ", *a, **k)


def nb(n):
    return "{:,}".format(n).replace(",", " ")


# ================================================================ 3. La Constitution et le président de la République
INST = [
    ("le président de la République", "le chef de l’État, élu pour cinq ans au suffrage universel direct"),
    ("le Premier ministre", "le chef du Gouvernement, nommé par le président de la République"),
    ("le Gouvernement", "le Premier ministre et les ministres, qui conduisent la politique de la Nation"),
    ("le Conseil des ministres", "la réunion des ministres présidée par le président de la République"),
    ("le Conseil constitutionnel", "l’institution qui vérifie que les lois respectent la Constitution"),
    ("le Conseil d’État", "le conseiller juridique du Gouvernement et la plus haute juridiction administrative"),
    ("la Cour de cassation", "la plus haute juridiction de l’ordre judiciaire"),
    ("la Cour des comptes", "l’institution qui contrôle l’utilisation de l’argent public"),
    ("le Parlement", "l’Assemblée nationale et le Sénat, qui votent les lois et contrôlent le Gouvernement"),
    ("le Défenseur des droits", "l’autorité indépendante qui défend les droits des citoyens face aux administrations"),
]
POUVOIR = [
    ("nommer le Premier ministre", "le président de la République"),
    ("dissoudre l’Assemblée nationale", "le président de la République"),
    ("être le chef des armées", "le président de la République"),
    ("conduire la politique de la Nation", "le Gouvernement"),
    ("voter les lois", "le Parlement"),
    ("renverser le Gouvernement par une motion de censure", "l’Assemblée nationale"),
    ("contrôler que les lois respectent la Constitution", "le Conseil constitutionnel"),
    ("juger les conflits entre l’administration et les citoyens", "les tribunaux administratifs"),
    ("diriger le Gouvernement", "le Premier ministre"),
    ("représenter l’État dans le département", "le préfet"),
]
G_POUV = {
    "une partie du pouvoir exécutif": ["le président de la République", "le Premier ministre", "les ministres", "le Gouvernement"],
    "une partie du pouvoir législatif": ["l’Assemblée nationale", "le Sénat", "les députés", "les sénateurs"],
    "une partie du pouvoir judiciaire": ["la Cour de cassation", "les cours d’appel", "les tribunaux judiciaires", "les juges", "les cours d’assises"],
}
CP_QA = [
    ("Depuis quelle année la France vit-elle sous la Ve République ?", "Depuis 1958", ["Depuis 1946", "Depuis 1789", "Depuis 1981"],
     "La Constitution a été adoptée par référendum le 28 septembre 1958 et promulguée le 4 octobre 1958."),
    ("Qui a fondé la Ve République ?", "Le général de Gaulle", ["François Mitterrand", "Napoléon III", "Jules Ferry"], "Charles de Gaulle a été son premier président."),
    ("Pour combien d’années le président de la République est-il élu ?", "Cinq ans", ["Sept ans", "Quatre ans", "Six ans"],
     "C’est le quinquennat, adopté par référendum en 2000 et appliqué depuis 2002."),
    ("Comment le président de la République est-il élu ?", "Au suffrage universel direct par les citoyens", ["Par les députés", "Par les maires",
     "Par le Conseil constitutionnel"], "C’est le cas depuis le référendum de 1962."),
    ("Combien de mandats consécutifs un président peut-il faire ?", "Deux au maximum", ["Un seul", "Trois", "Autant qu’il veut"],
     "Cette règle existe depuis la révision constitutionnelle de 2008."),
    ("Que se passe-t-il si aucun candidat n’a la majorité absolue au premier tour de l’élection présidentielle ?",
     "Un second tour a lieu entre les deux candidats arrivés en tête", ["L’Assemblée nationale choisit le président", "Le candidat arrivé en tête est élu",
     "On recommence l’élection un an plus tard"], "Le second tour a lieu deux semaines après le premier."),
    ("Qui nomme le Premier ministre ?", "Le président de la République", ["L’Assemblée nationale", "Le Sénat", "Les citoyens par un vote"],
     "Le Gouvernement est ensuite responsable devant l’Assemblée nationale."),
    ("Où siège le président de la République ?", "Au palais de l’Élysée", ["À l’hôtel Matignon", "Au palais Bourbon", "Au palais du Luxembourg"],
     "Le Premier ministre travaille à l’hôtel Matignon."),
    ("Où travaille le Premier ministre ?", "À l’hôtel Matignon", ["Au palais de l’Élysée", "Au palais Bourbon", "Au palais de Versailles"],
     "Matignon est à Paris, dans le 7e arrondissement."),
    ("Qui remplace le président de la République s’il ne peut plus exercer ses fonctions ?", "Le président du Sénat", ["Le Premier ministre",
     "Le président de l’Assemblée nationale", "Le ministre de l’Intérieur"], "Il assure l’intérim jusqu’à une nouvelle élection."),
    ("Combien de membres nommés le Conseil constitutionnel compte-t-il ?", "Neuf", ["Cinq", "Douze", "Quinze"],
     "Ils sont nommés pour neuf ans ; les anciens présidents de la République peuvent aussi y siéger."),
    ("Quel texte est la loi fondamentale de la France ?", "La Constitution du 4 octobre 1958", ["Le Code civil de 1804", "Le traité de Rome",
     "La loi de 1905"], "La Constitution organise les pouvoirs publics et garantit les droits."),
    ("Comment s’appelle la séparation entre pouvoir exécutif, législatif et judiciaire ?", "La séparation des pouvoirs", ["La laïcité", "La décentralisation",
     "La souveraineté nationale"], "Montesquieu a défendu cette idée au XVIIIe siècle."),
]
CP_TF = [
    "le président de la République est élu pour [cinq|sept|quatre|six] ans",
    "la Ve République a été fondée en [1958|1946|1981|1962]",
    "le président de la République siège au [palais de l’Élysée|palais Bourbon|palais du Luxembourg|château de Versailles]",
    "le Premier ministre est nommé par [le président de la République|l’Assemblée nationale|le Sénat|le Conseil d’État]",
    "un président peut faire au maximum [deux|un|trois|quatre] mandats consécutifs",
    "le Conseil constitutionnel compte [neuf|cinq|douze|quinze] membres nommés",
    "si le président ne peut plus exercer ses fonctions, l’intérim est assuré par [le président du Sénat|le Premier ministre|le président de l’Assemblée nationale|le maire de Paris]",
    "le premier président de la Ve République est [Charles de Gaulle|François Mitterrand|Georges Pompidou|Jacques Chirac]",
    ("Le président de la République est élu au suffrage universel direct.", "Le président de la République est élu par les députés."),
    ("Le Gouvernement est responsable devant l’Assemblée nationale.", "Le Gouvernement ne peut jamais être renversé."),
    ("Le président de la République peut dissoudre l’Assemblée nationale.", "Le Premier ministre peut dissoudre le Sénat."),
    ("Le président de la République est le chef des armées.", "Le ministre de l’Économie est le chef des armées."),
    ("Le Conseil constitutionnel vérifie que les lois respectent la Constitution.", "Le Conseil constitutionnel vote les lois."),
]


def elu_maker(R, lv):
    n = R.choice(BOYS)
    a = R.randint(15, 32)
    roles = [("voter à l’élection présidentielle", 18), ("être candidat à l’élection présidentielle", 18), ("être élu député", 18),
             ("être élu sénateur", 24), ("être élu conseiller municipal", 18), ("devenir maire", 18), ("voter aux élections municipales", 18)]
    r, mn = R.choice(roles)
    ok = a >= mn
    q = "%s est français et a %d ans. Peut-il %s ?" % (n, a, r)
    a1 = "Oui" if ok else "Non, il faut avoir au moins %d ans" % mn
    w = ["Non, il faut avoir au moins %d ans" % mn if ok else "Oui", "Non, il faut avoir au moins %d ans" % (21 if mn != 21 else 25),
         "Oui, mais seulement avec l’accord du préfet"]
    return item(q, a1, w, "Il faut avoir au moins %d ans pour %s." % (mn, r))


def mandat_maker(R, lv):
    y = R.randint(2027, 2080)
    k = R.choice(["un", "deux", "pause"])
    if k == "un":
        q = "Une présidente a été élue en %d pour un premier mandat. Peut-elle se présenter de nouveau en %d ?" % (y, y + 5)
        a, e = "Oui, pour un second mandat", "Un président peut faire deux mandats consécutifs."
    elif k == "deux":
        q = "Un président a été élu en %d puis réélu en %d. Peut-il se présenter à l’élection de %d ?" % (y, y + 5, y + 10)
        a, e = "Non, il a déjà fait deux mandats consécutifs", "Depuis 2008, on ne peut pas faire plus de deux mandats consécutifs."
    else:
        q = "Un président a fait deux mandats, de %d à %d, puis a quitté l’Élysée. Peut-il se présenter de nouveau en %d ?" % (y, y + 10, y + 15)
        a, e = "Oui, car ses mandats ne seraient plus consécutifs", "La limite concerne deux mandats consécutifs."
    w = ["Oui, pour un second mandat", "Non, il a déjà fait deux mandats consécutifs", "Oui, car ses mandats ne seraient plus consécutifs",
         "Non, un président ne peut faire qu’un seul mandat", "Oui, sans aucune limite"]
    return item(q, a, [x for x in w if x != a][:3], e)


CAND = ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau", "Simon", "Laurent", "Lefebvre", "Michel"]


def tour_maker(R, lv):
    n = R.randint(3, 6)
    for _ in range(40):
        cut = sorted(R.sample(range(1, 100), n - 1))
        v = [b - a for a, b in zip([0] + cut, cut + [100])]
        if min(v) >= 2 and len(set(v)) == n:
            break
    else:
        return None
    if R.random() < 0.3:
        v[0] = R.randint(51, 60)
        rest = 100 - v[0]
        k = n - 1
        base = [rest // k] * k
        base[0] += rest - sum(base)
        for i in range(k - 1):
            d = R.randint(0, max(0, base[i] - 2))
            base[i] -= d
            base[i + 1] += d
        v[1:] = base
        if len(set(v)) < n or min(v) < 1:
            return None
    names = R.sample(CAND, n)
    rows = sorted(zip(v, names), reverse=True)
    txt = ", ".join("Mme ou M. %s %d %%" % (b, a) for a, b in sorted(zip(v, names), key=lambda x: x[1]))
    q = "Premier tour d’une élection présidentielle : %s. Que se passe-t-il ?" % txt
    if rows[0][0] > 50:
        a = "%s est élu ou élue dès le premier tour" % rows[0][1]
        w = ["Second tour entre %s et %s" % (rows[0][1], rows[1][1]), "%s est élu ou élue dès le premier tour" % rows[1][1], "L’Assemblée nationale choisit le président"]
        e = "%s a la majorité absolue (plus de 50 %%) et est élu dès le premier tour." % rows[0][1]
    else:
        a = "Second tour entre %s et %s" % (rows[0][1], rows[1][1])
        w = ["%s est élu ou élue dès le premier tour" % rows[0][1], "Second tour entre %s et %s" % (rows[0][1], rows[2][1]),
             "Second tour entre %s, %s et %s" % (rows[0][1], rows[1][1], rows[2][1])]
        e = "Personne n’a plus de 50 %%. Seuls les deux premiers vont au second tour : %s et %s." % (rows[0][1], rows[1][1])
    return item(q, a, w, e)


def an_maker(R, lv):
    y = R.randint(2027, 2080)
    k = R.choice(["p", "l", "s", "m", "r", "e"])
    if k == "p":
        q, d = "Une élection présidentielle a eu lieu en %d. En quelle année aura lieu la suivante, si le mandat va jusqu’au bout ?" % y, 5
    elif k == "l":
        q, d = "Les députés ont été élus en %d. Sans dissolution, en quelle année auront lieu les prochaines élections législatives ?" % y, 5
    elif k == "s":
        q, d = "Une sénatrice a été élue en %d. En quelle année se termine normalement son mandat ?" % y, 6
    elif k == "m":
        q, d = "Le conseil municipal a été élu en %d. En quelle année auront lieu les prochaines élections municipales ?" % y, 6
    elif k == "r":
        q, d = "Les conseillers régionaux ont été élus en %d. En quelle année se termine normalement leur mandat ?" % y, 6
    else:
        q, d = "Les députés européens ont été élus en %d. En quelle année auront lieu les prochaines élections européennes ?" % y, 5
    a = y + d
    w = sorted({y + x for x in (4, 5, 6, 7, 3) if y + x != a})
    R.shuffle(w)
    return item(q, str(a), [str(x) for x in w[:3]], "Ce mandat dure %d ans : %d + %d = %d." % (d, y, d, a))


# ================================================================ 4. Le Parlement et la loi
PARL = [
    ("l’Assemblée nationale", "la chambre de 577 députés élus au suffrage universel direct"),
    ("le Sénat", "la chambre de 348 sénateurs élus au suffrage universel indirect"),
    ("le Congrès", "la réunion de l’Assemblée nationale et du Sénat à Versailles"),
    ("un projet de loi", "un texte de loi proposé par le Gouvernement"),
    ("une proposition de loi", "un texte de loi proposé par des députés ou des sénateurs"),
    ("une motion de censure", "un vote par lequel les députés peuvent renverser le Gouvernement"),
    ("un amendement", "une modification proposée à un texte de loi en discussion"),
    ("la navette parlementaire", "l’aller-retour d’un texte entre l’Assemblée nationale et le Sénat"),
    ("un référendum", "un vote direct des citoyens sur un texte ou une question"),
    ("les grands électeurs", "les élus locaux qui élisent les sénateurs"),
    ("la promulgation", "la signature d’une loi par le président de la République pour la rendre applicable"),
    ("le Journal officiel", "la publication où paraissent les lois pour qu’elles s’appliquent"),
]
G_LIEU = {
    "un lieu où siège une institution nationale": ["le palais Bourbon", "le palais du Luxembourg", "le palais de l’Élysée", "l’hôtel Matignon", "le Palais-Royal"],
    "un lieu touristique sans institution politique nationale": ["la tour Eiffel", "le Mont-Saint-Michel", "l’Arc de triomphe", "la cathédrale de Chartres",
                                                                 "le château de Chambord"],
}
PL_QA = [
    ("Combien de députés siègent à l’Assemblée nationale ?", "577", ["348", "450", "925"], "Les députés sont élus pour cinq ans."),
    ("Combien de sénateurs siègent au Sénat ?", "348", ["577", "300", "100"], "Les sénateurs sont élus pour six ans."),
    ("Où siège l’Assemblée nationale ?", "Au palais Bourbon", ["Au palais du Luxembourg", "À l’hôtel Matignon", "Au palais de l’Élysée"],
     "Le palais Bourbon est à Paris, au bord de la Seine."),
    ("Où siège le Sénat ?", "Au palais du Luxembourg", ["Au palais Bourbon", "Au château de Versailles", "À l’hôtel de ville de Paris"],
     "Le Sénat est installé dans le jardin du Luxembourg, à Paris."),
    ("Comment les sénateurs sont-ils élus ?", "Au suffrage universel indirect, par des élus locaux", ["Directement par tous les citoyens",
     "Par le président de la République", "Par tirage au sort"], "Ces élus sont appelés grands électeurs."),
    ("Comment le Sénat est-il renouvelé ?", "Par moitié tous les trois ans", ["En entier tous les cinq ans", "Par tiers chaque année",
     "Seulement quand le président le décide"], "Chaque sénateur est élu pour six ans."),
    ("Qui peut renverser le Gouvernement ?", "L’Assemblée nationale, par une motion de censure", ["Le Sénat, par un vote simple",
     "Le Conseil constitutionnel", "Les maires"], "La motion doit être votée par la majorité absolue des députés."),
    ("Qui vote les lois en France ?", "Le Parlement : l’Assemblée nationale et le Sénat", ["Le président de la République seul",
     "Le Conseil d’État", "Les préfets"], "En cas de désaccord, l’Assemblée nationale peut avoir le dernier mot."),
    ("Qui peut proposer une loi ?", "Le Gouvernement et les parlementaires", ["Seulement le président de la République", "Seulement les maires",
     "Seulement le Conseil constitutionnel"], "Un texte du Gouvernement est un projet de loi, un texte des parlementaires une proposition de loi."),
    ("Comment peut-on modifier la Constitution ?", "Par un référendum ou par un vote du Congrès à la majorité des trois cinquièmes",
     ["Par une simple décision du Premier ministre", "Par un décret du maire de Paris", "Par un vote du Sénat seul"], "C’est l’article 89 de la Constitution."),
    ("Pour combien de temps les députés sont-ils élus ?", "Cinq ans", ["Six ans", "Sept ans", "Quatre ans"],
     "Le président de la République peut dissoudre l’Assemblée avant la fin du mandat."),
    ("Comment s’appelle le texte de loi proposé par le Gouvernement ?", "Un projet de loi", ["Une proposition de loi", "Un décret", "Un arrêté municipal"],
     "Les textes venant des députés ou sénateurs s’appellent des propositions de loi."),
]
PL_TF = [
    "l’Assemblée nationale compte [577|348|450|925] députés",
    "le Sénat compte [348|577|300|100] sénateurs",
    "les députés sont élus pour [cinq|six|sept|quatre] ans",
    "les sénateurs sont élus pour [six|cinq|neuf|quatre] ans",
    "l’Assemblée nationale siège au [palais Bourbon|palais du Luxembourg|palais de l’Élysée|château de Versailles]",
    "le Sénat siège au [palais du Luxembourg|palais Bourbon|palais de l’Élysée|Palais-Royal]",
    "le Parlement réuni en Congrès siège à [Versailles|Strasbourg|Lyon|Marseille]",
    "le Sénat est renouvelé par moitié tous les [trois|cinq|six|deux] ans",
    ("Les députés sont élus au suffrage universel direct.", "Les députés sont nommés par le président de la République."),
    ("Les sénateurs sont élus par des grands électeurs.", "Les sénateurs sont élus directement par tous les citoyens."),
    ("Le Parlement vote les lois et contrôle le Gouvernement.", "Le Parlement nomme les juges de la Cour de cassation."),
    ("Une loi est promulguée par le président de la République.", "Une loi est promulguée par le maire de chaque commune."),
    ("Une motion de censure adoptée oblige le Gouvernement à démissionner.", "Une motion de censure dissout le Sénat."),
]


def censure_maker(R, lv):
    v = R.randint(220, 360)
    ok = v >= 289
    q = "Une motion de censure obtient %d voix à l’Assemblée nationale (577 sièges, aucun siège vacant). Est-elle adoptée ?" % v
    a = "Oui, le Gouvernement doit démissionner" if ok else "Non, il faut au moins 289 voix"
    w = ["Non, il faut au moins 289 voix" if ok else "Oui, le Gouvernement doit démissionner", "Oui, l’Assemblée nationale est dissoute",
         "Non, il faut l’accord du Sénat"]
    return item(q, a, w, "Il faut la majorité absolue des membres : 289 voix sur 577. Ici, %d voix." % v)


def congres_maker(R, lv):
    tot = R.randint(700, 900)
    yes = R.randint(int(tot * 0.45), int(tot * 0.75))
    need = -(-3 * tot // 5)
    ok = yes >= need
    q = "Au Congrès, %s parlementaires votent sur une révision de la Constitution : %s votent pour, les autres contre. Le texte est-il adopté ?" % (nb(tot), nb(yes))
    a = "Oui, il a les trois cinquièmes des voix" if ok else "Non, il n’a pas les trois cinquièmes des voix"
    w = ["Non, il n’a pas les trois cinquièmes des voix" if ok else "Oui, il a les trois cinquièmes des voix", "Oui, il suffit de la moitié des voix",
         "Non, il faut l’unanimité"]
    return item(q, a, w, "Il faut au moins les 3/5 des suffrages exprimés : %s voix sur %s. Ici, %s." % (nb(need), nb(tot), nb(yes)))


# ================================================================ 5. Collectivités territoriales et Union européenne
COLL = [
    ("la commune", "la plus petite collectivité, dirigée par un maire et un conseil municipal"),
    ("le département", "la collectivité dirigée par le conseil départemental, qui gère notamment l’aide sociale et les collèges"),
    ("la région", "la collectivité dirigée par le conseil régional, qui gère notamment les lycées et les trains régionaux"),
    ("le préfet", "le représentant de l’État dans le département ou la région"),
    ("le maire", "l’élu qui dirige la commune et est officier d’état civil"),
    ("le conseil municipal", "l’assemblée élue par les habitants de la commune"),
    ("l’intercommunalité", "un regroupement de communes pour gérer ensemble certains services"),
    ("la décentralisation", "le transfert de compétences de l’État vers les collectivités territoriales"),
    ("la préfecture", "l’administration de l’État où l’on traite les titres de séjour"),
    ("la mairie", "le bâtiment de la commune où l’on se marie et où l’on déclare une naissance"),
]
G_COMP = {
    "une compétence de la commune": ["l’état civil", "les écoles maternelles et élémentaires", "la gestion des cimetières", "le permis de construire",
                                     "l’entretien des rues de la ville", "la cantine des écoles primaires"],
    "une compétence du département": ["les collèges", "le revenu de solidarité active (RSA)", "l’aide sociale à l’enfance", "les routes départementales",
                                      "l’aide aux personnes âgées"],
    "une compétence de la région": ["les lycées", "les trains régionaux", "le développement économique régional", "la formation professionnelle"],
    "une compétence de l’État": ["la défense nationale", "la police nationale", "la monnaie", "la justice", "la politique étrangère"],
}
UE_OUI = ["l’Allemagne", "l’Italie", "l’Espagne", "la Belgique", "les Pays-Bas", "le Luxembourg", "le Portugal", "l’Autriche", "la Pologne", "la Grèce", "l’Irlande",
          "la Suède", "le Danemark", "la Finlande", "la Croatie", "la Roumanie", "la Bulgarie", "la Hongrie", "la Tchéquie", "la Slovaquie", "la Slovénie",
          "l’Estonie", "la Lettonie", "la Lituanie", "Malte", "Chypre"]
UE_NON = ["la Suisse", "la Norvège", "le Royaume-Uni", "l’Islande", "la Turquie", "la Serbie", "l’Ukraine", "le Maroc", "l’Algérie", "la Tunisie", "le Canada",
          "le Japon", "la Russie", "l’Albanie"]
G_UE = {"un pays membre de l’Union européenne": UE_OUI, "un pays qui ne fait pas partie de l’Union européenne": UE_NON}
CO_QA = [
    ("Combien de régions compte la France, outre-mer compris ?", "18", ["13", "22", "101"], "13 régions en métropole et 5 en outre-mer."),
    ("Combien de départements compte la France ?", "101", ["95", "18", "36"], "96 en métropole et 5 en outre-mer."),
    ("Environ combien de communes y a-t-il en France ?", "Environ 35 000", ["Environ 3 500", "Environ 350", "Environ 350 000"],
     "La France est l’un des pays d’Europe qui compte le plus de communes."),
    ("Qui élit le maire ?", "Le conseil municipal", ["Le préfet", "Le président de la République", "Les habitants dans un vote séparé"],
     "Les habitants élisent le conseil municipal, qui élit ensuite le maire."),
    ("Pour combien d’années les conseillers municipaux sont-ils élus ?", "Six ans", ["Cinq ans", "Quatre ans", "Sept ans"],
     "Les élections municipales ont lieu tous les six ans."),
    ("Qui représente l’État dans un département ?", "Le préfet", ["Le maire", "Le président du conseil départemental", "Le député"],
     "Il est nommé par le président de la République en Conseil des ministres."),
    ("Où se trouve le Parlement européen ?", "À Strasbourg", ["À Paris", "À Lyon", "À Genève"], "Il a aussi des activités à Bruxelles et à Luxembourg."),
    ("Combien de pays sont membres de l’Union européenne ?", "27", ["25", "28", "30"], "Le Royaume-Uni a quitté l’Union européenne en 2020."),
    ("Depuis quand les pièces et billets en euros circulent-ils en France ?", "Depuis le 1er janvier 2002", ["Depuis 1957", "Depuis 1992", "Depuis 2010"],
     "L’euro a remplacé le franc."),
    ("Quel traité de 1957 a créé la Communauté économique européenne ?", "Le traité de Rome", ["Le traité de Versailles", "Le traité de Lisbonne",
     "Le traité de Maastricht"], "La France fait partie des six pays fondateurs."),
    ("Un citoyen européen qui vit en France peut-il voter aux élections municipales ?", "Oui", ["Non, jamais", "Seulement s’il est né en France",
     "Seulement à Paris"], "Les citoyens de l’Union européenne peuvent voter aux élections municipales et européennes."),
    ("Quelles sont les cinq régions d’outre-mer ?", "Guadeloupe, Martinique, Guyane, La Réunion et Mayotte",
     ["Corse, Bretagne, Alsace, Savoie et Provence", "Guadeloupe, Tahiti, Corse, Québec et Haïti", "Martinique, Madagascar, Sénégal, Maroc et Réunion"],
     "Ce sont à la fois des départements et des régions."),
]
CO_TF = [
    "la France compte [18|13|22|101] régions, outre-mer compris",
    "la France compte [101|95|18|36] départements",
    "le maire est élu par [le conseil municipal|le préfet|le président de la République|le Sénat]",
    "les conseillers municipaux sont élus pour [six|cinq|quatre|sept] ans",
    "l’Union européenne compte [27|25|28|30] pays membres",
    "le Parlement européen se trouve à [Strasbourg|Paris|Lyon|Genève]",
    "l’euro est utilisé en France depuis [2002|1957|1992|2010]",
    "l’État est représenté dans le département par [le préfet|le maire|le député|le juge]",
    ("La France fait partie des pays fondateurs de la construction européenne.", "La France est entrée dans l’Union européenne en 2004."),
    ("Les lycées sont gérés par les régions.", "Les lycées sont gérés par les communes."),
    ("Les collèges sont gérés par les départements.", "Les collèges sont gérés par l’Union européenne."),
    ("Le maire est aussi officier d’état civil.", "Le préfet célèbre les mariages à la mairie."),
    ("Le Royaume-Uni a quitté l’Union européenne.", "La Suisse est membre de l’Union européenne."),
]
SC_GUI = [
    ("Tu veux déclarer la naissance de ton enfant.", "À la mairie"),
    ("Tu veux te marier civilement.", "À la mairie"),
    ("Tu veux renouveler ton titre de séjour.", "À la préfecture"),
    ("Tu dois inscrire ton enfant à l’école maternelle.", "À la mairie"),
    ("Tu veux demander le revenu de solidarité active (RSA).", "Au département ou à la CAF"),
    ("Ton enfant entre au lycée et tu as une question sur les transports scolaires régionaux.", "À la région"),
    ("Tu veux obtenir un permis de construire pour un garage.", "À la mairie"),
    ("Tu demandes la nationalité française par décret.", "À la préfecture"),
    ("Tu veux faire établir un acte de décès pour un proche.", "À la mairie"),
]
SC_GUI_OPTS = ["À la mairie", "À la préfecture", "Au département ou à la CAF", "À la région", "Au Sénat", "Au Conseil constitutionnel"]


UNITS = [
    U("constitution-et-president-de-la-republique", 3, "La Constitution et le président : examen civique", "Constitution et président",
      "Questions d’entraînement à l’examen civique sur la Ve République, le président de la République, le Gouvernement et la séparation des pouvoirs.",
      "Président élu pour 5 ans, 2 mandats", "Constitution de 1958, élection présidentielle en deux tours, Élysée et Matignon, Gouvernement et Conseil constitutionnel.",
      "La Constitution de la Ve République, le président et le Gouvernement",
      ["La <b>Ve République</b> est née en <b>1958</b>. La Constitution organise les pouvoirs : <b>exécutif</b>, <b>législatif</b> et <b>judiciaire</b>.",
       "Le <b>président de la République</b> est élu pour <b>5 ans</b> au suffrage universel direct, <b>deux mandats consécutifs</b> au maximum. S’il n’y a pas de majorité absolue, il y a un <b>second tour</b> entre les deux premiers.",
       "Le président nomme le <b>Premier ministre</b> (Matignon). Le Gouvernement conduit la politique de la Nation et est responsable devant l’<b>Assemblée nationale</b>."],
      [("Premier tour : A 31 %, B 28 %, C 25 %, D 16 %. Que se passe-t-il ?", ["Personne n’a plus de 50 %", "Les deux premiers vont au second tour"],
        "Second tour entre A et B")],
      ["Croire que le président est élu pour sept ans ; c’est cinq ans depuis 2002.", "Confondre l’Élysée (président) et Matignon (Premier ministre).",
       "Croire que trois candidats peuvent aller au second tour de la présidentielle."],
      [("Le président peut-il faire trois mandats ?", "Pas trois mandats consécutifs. Depuis 2008, la Constitution limite à deux mandats consécutifs."),
       ("Qui gouverne au quotidien ?", "Le Gouvernement, dirigé par le Premier ministre, conduit la politique de la Nation ; le président fixe les grandes orientations.")],
      dict(qa=CP_QA, tf=CP_TF, topic="les institutions de la Ve République", w_roman=3, w_count=1),
      [C.pr(INST, "Qu’est-ce que %s ?", "De quelle institution s’agit-il : %s ?", 16), C.pr(POUVOIR, "Qui peut %s ?", "Que peut faire %s ?", 14),
       (24, elu_maker), (14, mandat_maker), (14, tour_maker), (14, an_maker)]
      + C.grp(G_POUV, 14, 10)),
    U("parlement-et-lois", 4, "Le Parlement et les lois : examen civique", "Parlement et lois",
      "Questions d’entraînement à l’examen civique sur l’Assemblée nationale, le Sénat, la fabrication des lois, la motion de censure et le référendum.",
      "577 députés et 348 sénateurs", "Assemblée nationale et Sénat, élections législatives et sénatoriales, projets et propositions de loi, Congrès et référendum.",
      "Le Parlement, les élections législatives et sénatoriales et la fabrication des lois",
      ["Le <b>Parlement</b> a deux chambres : l’<b>Assemblée nationale</b> (577 députés, 5 ans, palais Bourbon) et le <b>Sénat</b> (348 sénateurs, 6 ans, palais du Luxembourg).",
       "Les députés sont élus <b>directement</b> ; les sénateurs <b>indirectement</b> par des grands électeurs. Le Parlement vote les lois et contrôle le Gouvernement.",
       "L’Assemblée peut renverser le Gouvernement par une <b>motion de censure</b> (289 voix). La Constitution se modifie par <b>référendum</b> ou par le <b>Congrès</b> (3/5 des voix)."],
      [("Une motion de censure obtient 300 voix. Est-elle adoptée ?", ["Il faut la majorité absolue des 577 membres", "289 voix suffisent"], "Oui")],
      ["Inverser le nombre de députés (577) et de sénateurs (348).", "Croire que les sénateurs sont élus par tous les citoyens.",
       "Confondre projet de loi (Gouvernement) et proposition de loi (parlementaires)."],
      [("Qui a le dernier mot si l’Assemblée et le Sénat ne sont pas d’accord ?", "Après la navette, le Gouvernement peut demander à l’Assemblée nationale de statuer définitivement."),
       ("Qu’est-ce que le Congrès ?", "C’est la réunion des députés et des sénateurs à Versailles, par exemple pour réviser la Constitution.")],
      dict(qa=PL_QA, tf=PL_TF, topic="le Parlement", w_roman=3, w_count=1),
      [C.pr(PARL, "Qu’est-ce que %s ?", "Comment appelle-t-on cela : %s ?", 22), (14, censure_maker), (10, congres_maker), (18, an_maker), (18, elu_maker), (8, tour_maker)]
      + C.grp(G_LIEU, 10, 8)),
    U("collectivites-territoriales-et-union-europeenne", 5, "Collectivités et Union européenne : examen civique", "Collectivités et Europe",
      "Questions d’entraînement à l’examen civique sur les communes, départements et régions, le maire et le préfet, et l’Union européenne.",
      "Commune, département, région, État", "Qui fait quoi : mairie, département, région, préfecture ; l’Union européenne, l’euro et le Parlement européen.",
      "Les collectivités territoriales et l’Union européenne",
      ["La France compte environ <b>35 000 communes</b>, <b>101 départements</b> et <b>18 régions</b>. Le <b>maire</b> est élu par le conseil municipal, élu pour 6 ans.",
       "Chacun a ses compétences : la <b>commune</b> (état civil, écoles), le <b>département</b> (collèges, RSA), la <b>région</b> (lycées, trains régionaux), l’<b>État</b> (défense, justice).",
       "La France a fondé la construction européenne. L’<b>Union européenne</b> compte <b>27 pays</b>, l’<b>euro</b> circule depuis <b>2002</b> et le Parlement européen siège à <b>Strasbourg</b>."],
      [("Où déclare-t-on la naissance d’un enfant ?", ["L’état civil est une compétence de la commune", "Le maire est officier d’état civil"], "À la mairie")],
      ["Croire que le maire est élu directement par les habitants ; il est élu par le conseil municipal.", "Confondre collèges (département) et lycées (région).",
       "Croire que la Suisse ou la Norvège font partie de l’Union européenne."],
      [("Où faire une demande de titre de séjour ?", "Auprès de la préfecture, souvent en ligne sur le site de l’administration numérique pour les étrangers en France (ANEF)."),
       ("Un étranger non européen peut-il voter en France ?", "Non. Seuls les citoyens français votent à toutes les élections ; les citoyens européens votent aux municipales et aux européennes.")],
      dict(qa=CO_QA, tf=CO_TF, topic="les collectivités et l’Europe", w_roman=3, w_count=1),
      [C.pr(COLL, "Qu’est-ce que %s ?", "De quoi s’agit-il : %s ?", 18), (18, C.scen(SC_GUI, SC_GUI_OPTS, "Où vas-tu ? %s")), (10, an_maker)]
      + C.grp(G_COMP, 24, 14) + C.grp(G_UE, 20, 14)),
]
