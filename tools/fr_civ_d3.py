# -*- coding: utf-8 -*-
"""Examen civique, partie 3 : droits et devoirs (drv.py fr-civ droits-et-devoirs)."""
import drv
import fr_cit_c as C
from sci_common import item
from fr_civ_d1 import NAMES, BOYS, MOIS
from fr_civ_d2 import nb


def U(*a, **k):
    return drv.U("fr-civ", *a, **k)


# ================================================================ 6. Droits et libertés
LIB = [
    ("la liberté d’expression", "dire et écrire ce que l’on pense, dans le respect de la loi"),
    ("la liberté de conscience", "croire en une religion, changer de religion ou n’en avoir aucune"),
    ("la liberté de réunion", "se réunir pacifiquement avec d’autres personnes"),
    ("la liberté d’association", "créer une association ou y adhérer librement"),
    ("la liberté de la presse", "publier des journaux et des informations sans censure préalable"),
    ("le droit de grève", "cesser collectivement le travail pour défendre des revendications professionnelles"),
    ("la liberté syndicale", "adhérer au syndicat de son choix ou à aucun"),
    ("le droit de propriété", "posséder des biens et en disposer"),
    ("la présomption d’innocence", "être considéré comme innocent tant que la justice ne t’a pas déclaré coupable"),
    ("le droit à un procès équitable", "être jugé par un tribunal indépendant, avec un avocat pour te défendre"),
    ("le respect de la vie privée", "être protégé contre la diffusion de ton image ou de tes informations sans accord"),
    ("le droit de manifester", "défiler sur la voie publique après une déclaration en préfecture ou en mairie"),
]
G_LIB = {
    "un usage de la liberté d’expression permis": ["critiquer le Gouvernement dans un journal", "publier son opinion sur un réseau social sans insulter",
                                                     "écrire un livre sur ses idées politiques", "faire un dessin humoristique sur un responsable politique",
                                                     "signer une pétition", "participer à un débat public"],
    "un abus puni par la loi": ["insulter une personne à cause de son origine", "diffuser de fausses accusations qui portent atteinte à l’honneur d’une personne",
                                "appeler à la violence contre un groupe", "faire l’apologie du terrorisme", "menacer quelqu’un de mort sur Internet",
                                "harceler un camarade en ligne"],
}
NUM = [
    ("15", "le SAMU, pour une urgence médicale"),
    ("17", "la police ou la gendarmerie"),
    ("18", "les sapeurs-pompiers"),
    ("112", "le numéro d’urgence européen, valable dans toute l’Union européenne"),
    ("114", "le numéro d’urgence par SMS pour les personnes sourdes ou qui ne peuvent pas parler"),
    ("115", "le SAMU social, pour une personne sans abri"),
    ("119", "Allô enfance en danger"),
    ("3919", "l’écoute des femmes victimes de violences"),
]
SC_URG = [
    ("Ton voisin a un malaise et ne respire presque plus.", "Le 15"),
    ("Un incendie se déclare dans la cuisine de ton immeuble.", "Le 18"),
    ("Tu vois quelqu’un essayer d’entrer par effraction chez ton voisin.", "Le 17"),
    ("Tu es en vacances en Italie et tu as besoin des secours.", "Le 112"),
    ("Une personne sans abri a très froid dans la rue en hiver.", "Le 115"),
    ("Un enfant de ton quartier semble être maltraité par ses parents.", "Le 119"),
    ("Une amie te dit que son conjoint la frappe et elle veut parler à quelqu’un.", "Le 3919"),
    ("Tu es sourd et tu dois prévenir les secours.", "Le 114"),
    ("Un accident de voiture a lieu et une personne est coincée dans le véhicule.", "Le 18"),
    ("Ton enfant a avalé un produit ménager et se sent très mal.", "Le 15"),
    ("On vient de te voler ton sac avec violence dans la rue.", "Le 17"),
    ("Il y a une forte odeur de gaz dans ton immeuble.", "Le 18"),
]
SC_URG_OPTS = ["Le 15", "Le 17", "Le 18", "Le 112", "Le 114", "Le 115", "Le 119", "Le 3919"]
DR_QA = [
    ("À partir de quel âge un Français peut-il voter ?", "18 ans", ["16 ans", "21 ans", "25 ans"], "La majorité est fixée à 18 ans depuis 1974."),
    ("Le vote est-il obligatoire en France ?", "Non, c’est un droit et un devoir civique, mais il n’est pas obligatoire", ["Oui, sous peine d’amende",
     "Oui, seulement pour l’élection présidentielle", "Oui, pour les fonctionnaires"], "Voter est un devoir civique, mais personne n’est puni s’il ne vote pas."),
    ("Le vote est-il secret ?", "Oui, on vote seul dans l’isoloir", ["Non, on vote à main levée", "Seulement pour les élections municipales",
     "Non, le maire connaît le vote de chacun"], "Le secret du vote protège la liberté de l’électeur."),
    ("Que faut-il faire pour organiser une manifestation sur la voie publique ?", "La déclarer à l’avance en préfecture ou en mairie",
     ["Demander l’accord du président de la République", "Rien, aucune démarche n’est prévue", "Payer une taxe"], "L’autorité peut l’interdire en cas de risque grave pour l’ordre public."),
    ("Qui décide si une personne est coupable d’un délit ?", "Un juge, après un procès", ["La police", "La victime", "Le maire"],
     "Avant le jugement, la personne est présumée innocente."),
    ("Une personne placée en garde à vue a-t-elle droit à un avocat ?", "Oui", ["Non, jamais", "Seulement si elle est française", "Seulement si elle paie à l’avance"],
     "Elle peut aussi faire prévenir un proche et voir un médecin. Un avocat commis d’office peut être désigné."),
    ("Qui peut aider à payer un avocat quand on a de faibles revenus ?", "L’État, grâce à l’aide juridictionnelle", ["Le maire seul", "La banque", "L’employeur"],
     "La demande se fait auprès du tribunal."),
    ("Quel est le numéro d’urgence européen ?", "Le 112", ["Le 911", "Le 15", "Le 999"], "Il fonctionne dans toute l’Union européenne."),
    ("Quel numéro appeler pour les pompiers ?", "Le 18", ["Le 15", "Le 17", "Le 115"], "Les pompiers interviennent pour les incendies et les accidents."),
    ("Le droit de grève est-il garanti en France ?", "Oui, par la Constitution", ["Non, la grève est interdite", "Seulement le dimanche", "Seulement pour les médecins"],
     "Il est inscrit dans le préambule de la Constitution de 1946, qui fait partie de la Constitution actuelle."),
    ("Peut-on publier une photo d’une personne sans son accord ?", "Non, en principe il faut son accord", ["Oui, toujours", "Oui, si elle est étrangère",
     "Oui, si on la publie seulement sur Internet"], "Chacun a droit au respect de sa vie privée et à son image."),
]
DR_TF = [
    "en France, on peut voter à partir de [18|16|21|25] ans",
    "le numéro du SAMU est le [15|17|18|115]",
    "le numéro de la police ou de la gendarmerie est le [17|15|18|112]",
    "le numéro des sapeurs-pompiers est le [18|15|17|119]",
    "le numéro d’urgence européen est le [112|911|999|119]",
    "le numéro pour un enfant en danger est le [119|115|3919|17]",
    "pour une personne sans abri, on peut appeler le [115|119|18|3919]",
    "la majorité est fixée à 18 ans depuis [1974|1945|1968|1981]",
    ("Une personne est présumée innocente tant qu’elle n’a pas été jugée coupable.", "Une personne arrêtée par la police est toujours coupable."),
    ("Le vote est secret.", "Chacun doit dire publiquement pour qui il a voté."),
    ("On peut créer une association librement.", "Pour créer une association, il faut l’accord du président de la République."),
    ("Les insultes racistes sont punies par la loi.", "La liberté d’expression permet d’insulter les autres à cause de leur origine."),
    ("Toute personne a droit à un avocat pour se défendre.", "Seules les personnes riches ont droit à un avocat."),
    ("Une manifestation doit être déclarée à l’avance.", "Une manifestation doit être autorisée par le Premier ministre."),
]


def vote_maker(R, lv):
    n = R.choice(BOYS)
    y = R.randint(2027, 2060)
    m = R.randint(1, 12)
    d = R.randint(1, 28)
    em = R.randint(1, 12)
    ed = R.randint(1, 28)
    b = y - 18 + R.choice([-1, 0, 0, 1])
    ok = (b + 18, m, d) < (y, em, ed)
    q = "%s est français, né le %d %s %d. Une élection a lieu le %d %s %d. Pourra-t-il voter, s’il est inscrit sur les listes électorales ?" % (
        n, d, MOIS[m - 1], b, ed, MOIS[em - 1], y)
    a = "Oui, il aura 18 ans" if ok else "Non, il n’aura pas encore 18 ans"
    w = ["Non, il n’aura pas encore 18 ans" if ok else "Oui, il aura 18 ans", "Oui, s’il a l’accord de ses parents", "Non, il faut avoir 21 ans"]
    e = "Il faut avoir 18 ans au plus tard la veille du scrutin. %s a 18 ans le %d %s %d." % (n, d, MOIS[m - 1], b + 18)
    return item(q, a, w, e)


# ================================================================ 7. Devoirs du citoyen et justice
DEV = [
    ("payer ses impôts", "contribuer aux dépenses publiques selon ses moyens"),
    ("respecter la loi", "obéir aux règles votées par le Parlement, même quand on n’est pas d’accord"),
    ("scolariser ses enfants", "faire instruire ses enfants de 3 à 16 ans"),
    ("se faire recenser", "se déclarer à la mairie entre ses 16 ans et la fin du troisième mois qui suit, pour un jeune Français"),
    ("participer à la journée défense et citoyenneté", "suivre la JDC, obligatoire pour les jeunes Français après le recensement"),
    ("être juré d’assises", "juger des crimes avec des magistrats si l’on est tiré au sort"),
    ("déclarer ses revenus", "remplir chaque année la déclaration de revenus, même avec le prélèvement à la source"),
    ("respecter les autres", "ne pas porter atteinte à leur dignité, à leur sécurité ni à leurs biens"),
    ("porter assistance", "aider une personne en danger ou appeler les secours, si on peut le faire sans risque"),
]
TRIB = [
    ("le conseil de prud’hommes", "les conflits entre un salarié et son employeur"),
    ("le tribunal judiciaire", "les conflits entre particuliers, comme un divorce ou une dette importante"),
    ("le tribunal administratif", "les conflits entre un citoyen et une administration"),
    ("la cour d’assises", "les crimes les plus graves, avec des jurés tirés au sort"),
    ("le tribunal correctionnel", "les délits, comme le vol ou les violences"),
    ("le tribunal de police", "les contraventions les plus graves"),
    ("la cour d’appel", "un deuxième examen de l’affaire quand on conteste un jugement"),
    ("la Cour de cassation", "le contrôle de la bonne application du droit par les juges"),
    ("le juge des enfants", "les mineurs en danger et les mineurs qui commettent des infractions"),
]
SC_TRIB = [
    ("Ton employeur ne t’a pas payé tes heures supplémentaires.", "Le conseil de prud’hommes"),
    ("La préfecture a refusé ton titre de séjour et tu veux contester cette décision.", "Le tribunal administratif"),
    ("Une personne a commis un meurtre.", "La cour d’assises"),
    ("Une personne a volé un téléphone dans un magasin.", "Le tribunal correctionnel"),
    ("Un couple marié veut divorcer.", "Le tribunal judiciaire"),
    ("Tu n’es pas d’accord avec le jugement rendu en première instance.", "La cour d’appel"),
    ("Tu as été licencié et tu penses que ton licenciement est injustifié.", "Le conseil de prud’hommes"),
    ("La mairie a refusé ton permis de construire et tu penses que c’est illégal.", "Le tribunal administratif"),
    ("Un adolescent de 15 ans a commis un vol avec violence.", "Le juge des enfants"),
]
SC_TRIB_OPTS = ["Le conseil de prud’hommes", "Le tribunal administratif", "La cour d’assises", "Le tribunal correctionnel", "Le tribunal judiciaire",
                "La cour d’appel", "Le juge des enfants", "Le Conseil constitutionnel"]
G_INFR = {
    "un crime": ["un meurtre", "un viol", "un vol à main armée", "un acte de terrorisme", "un enlèvement"],
    "un délit": ["un vol simple", "une conduite en état d’ivresse", "des violences volontaires", "une escroquerie", "un harcèlement", "une conduite sans permis"],
    "une contravention": ["un stationnement interdit", "un excès de vitesse léger", "le fait de jeter un papier par terre", "un feu rouge grillé",
                          "un défaut de titre de transport"],
}
DV_QA = [
    ("Jusqu’à quel âge l’instruction est-elle obligatoire en France ?", "Jusqu’à 16 ans", ["Jusqu’à 14 ans", "Jusqu’à 12 ans", "Jusqu’à 21 ans"],
     "Elle est obligatoire de 3 à 16 ans ; ensuite, la formation est obligatoire jusqu’à 18 ans."),
    ("À partir de quel âge l’instruction est-elle obligatoire ?", "3 ans", ["6 ans", "2 ans", "5 ans"], "Depuis 2019, l’instruction est obligatoire dès 3 ans."),
    ("À quel âge un jeune Français doit-il se faire recenser ?", "À 16 ans", ["À 18 ans", "À 14 ans", "À 21 ans"],
     "Il faut se faire recenser à la mairie dans les trois mois qui suivent ses 16 ans."),
    ("Qui juge les crimes en France ?", "La cour d’assises", ["Le tribunal de police", "Le maire", "Le conseil de prud’hommes"],
     "Elle comprend des magistrats et des jurés tirés au sort."),
    ("Qui juge un conflit entre un salarié et son employeur ?", "Le conseil de prud’hommes", ["La cour d’assises", "Le tribunal administratif", "Le préfet"],
     "Il est composé de représentants des salariés et des employeurs."),
    ("Depuis 2019, comment l’impôt sur le revenu est-il le plus souvent payé ?", "Par prélèvement à la source", ["Par chèque une fois tous les cinq ans",
     "En espèces à la mairie", "Il n’existe plus"], "L’impôt est retenu chaque mois sur le salaire ; il faut quand même déclarer ses revenus chaque année."),
    ("Faut-il déclarer ses revenus chaque année, même avec le prélèvement à la source ?", "Oui", ["Non, plus jamais", "Seulement tous les dix ans",
     "Seulement si on est propriétaire"], "La déclaration permet de calculer le bon montant de l’impôt."),
    ("Que risque une personne qui ne porte pas secours à une personne en danger, alors qu’elle pouvait le faire sans risque ?", "Une sanction pénale",
     ["Rien du tout", "Une simple remarque du maire", "Une médaille"], "La non-assistance à personne en danger est un délit."),
    ("À partir de quel âge peut-on être tiré au sort comme juré d’assises ?", "23 ans", ["18 ans", "30 ans", "16 ans"],
     "Il faut aussi être français et inscrit sur les listes électorales."),
    ("Qu’est-ce que la JDC ?", "La journée défense et citoyenneté, obligatoire pour les jeunes Français", ["Une fête nationale", "Un examen pour le permis de conduire",
     "Un impôt sur le revenu"], "Elle a lieu après le recensement, en général avant 18 ans."),
    ("Que doivent faire les parents pour leurs enfants de 3 à 16 ans ?", "Les faire instruire, à l’école ou, dans certains cas autorisés, en famille",
     ["Rien, l’école est facultative", "Les faire travailler", "Les inscrire à un club de sport"], "L’instruction en famille demande une autorisation."),
]
DV_TF = [
    "l’instruction est obligatoire de [3 à 16 ans|6 à 14 ans|2 à 12 ans|5 à 21 ans]",
    "un jeune Français doit se faire recenser à [16|18|14|21] ans",
    "les crimes sont jugés par [la cour d’assises|le tribunal de police|le conseil de prud’hommes|le maire]",
    "un conflit avec son employeur est jugé par [le conseil de prud’hommes|la cour d’assises|le tribunal administratif|le préfet]",
    "un conflit avec une administration est jugé par [le tribunal administratif|le conseil de prud’hommes|la cour d’assises|le juge des enfants]",
    "on peut être juré d’assises à partir de [23|18|30|16] ans",
    "le prélèvement à la source existe depuis [2019|2002|1990|2024]",
    ("Chacun contribue aux dépenses publiques selon ses moyens.", "Seules les entreprises paient des impôts."),
    ("Ne pas porter secours à une personne en danger peut être puni.", "On n’a jamais l’obligation d’aider une personne en danger."),
    ("Un jugement peut être contesté devant la cour d’appel.", "Un jugement ne peut jamais être contesté."),
    ("La formation est obligatoire pour les jeunes de 16 à 18 ans.", "Un jeune de 16 ans n’a plus aucune obligation de se former."),
    ("Les parents sont responsables de l’instruction de leurs enfants.", "L’instruction des enfants dépend seulement de leur choix personnel."),
]


def instr_maker(R, lv):
    n = R.choice(NAMES)
    a = R.randint(2, 19)
    if 3 <= a < 16:
        r = "Oui, l’instruction est obligatoire de 3 à 16 ans"
    elif a in (16, 17):
        r = "L’instruction n’est plus obligatoire, mais la formation l’est jusqu’à 18 ans"
    else:
        r = "Non, aucune obligation ne s’applique à cet âge"
    opts = ["Oui, l’instruction est obligatoire de 3 à 16 ans", "L’instruction n’est plus obligatoire, mais la formation l’est jusqu’à 18 ans",
            "Non, aucune obligation ne s’applique à cet âge", "Oui, mais seulement si les parents le veulent"]
    q = "L’enfant de %s a %d ans à la rentrée scolaire. Doit-il être instruit ou formé ?" % (n, a)
    return item(q, r, [x for x in opts if x != r], "Instruction obligatoire de 3 à 16 ans, puis obligation de formation jusqu’à 18 ans.")


def recens_maker(R, lv):
    n = R.choice(BOYS)
    y = R.randint(2008, 2040)
    m = R.randint(1, 9)
    d = R.randint(1, 28)
    a = y + 16
    q = "%s, de nationalité française, est né le %d %s %d. En quelle année doit-il se faire recenser à la mairie ?" % (n, d, MOIS[m - 1], y)
    return item(q, str(a), [str(a + 2), str(a - 2), str(a + 5)],
                "Il faut se faire recenser dans les trois mois qui suivent ses 16 ans : %d + 16 = %d." % (y, a))


def jure_maker(R, lv):
    n = R.choice(BOYS)
    a = R.randint(18, 40)
    ins = R.random() < 0.8
    ok = a >= 23 and ins
    q = "%s est français, a %d ans et %s inscrit sur les listes électorales. Peut-il être tiré au sort comme juré d’assises ?" % (n, a, "est" if ins else "n’est pas")
    if ok:
        r = "Oui"
    elif not ins:
        r = "Non, il faut être inscrit sur les listes électorales"
    else:
        r = "Non, il faut avoir au moins 23 ans"
    opts = ["Oui", "Non, il faut être inscrit sur les listes électorales", "Non, il faut avoir au moins 23 ans", "Non, il faut être magistrat"]
    return item(q, r, [x for x in opts if x != r], "Pour être juré : être français, avoir au moins 23 ans et être inscrit sur les listes électorales.")


def pas_maker(R, lv):
    s = R.randrange(1500, 4500, 50)
    t = R.choice([0.9, 1.5, 2.3, 3.6, 4.5, 5.8, 7.5, 9.0, 11.0])
    a = round(s * t / 100.0, 2)
    f = lambda x: ("%.2f" % x).replace(".", ",") + " €"
    q = "Ton salaire net avant impôt est de %s € ce mois-ci et ton taux de prélèvement à la source est de %s %%. Combien est prélevé pour l’impôt ?" % (
        nb(s), ("%.1f" % t).replace(".", ","))
    w = [f(a * 10), f(a / 10.0), f(s - a)]
    return item(q, f(a), w, "%s × %s %% = %s." % (nb(s), ("%.1f" % t).replace(".", ","), f(a)))


UNITS = [
    U("droits-et-libertes", 6, "Droits et libertés : examen civique", "Droits et libertés",
      "Questions d’entraînement à l’examen civique sur les libertés fondamentales, le droit de vote, la présomption d’innocence et les numéros d’urgence.",
      "Libres, dans le respect de la loi", "Liberté d’expression et ses limites, vote à 18 ans, manifestations, avocat, présomption d’innocence, 15, 17, 18 et 112.",
      "Les droits et libertés fondamentaux et les numéros d’urgence",
      ["Chacun a la <b>liberté d’expression</b>, de <b>conscience</b>, de <b>réunion</b> et d’<b>association</b>. Ces libertés ont des limites : injures racistes, menaces et appels à la violence sont punis.",
       "Les citoyens votent à partir de <b>18 ans</b>, en <b>secret</b>. Toute personne est <b>présumée innocente</b> et a droit à un <b>avocat</b>.",
       "Numéros d’urgence : <b>15</b> SAMU, <b>17</b> police ou gendarmerie, <b>18</b> pompiers, <b>112</b> urgence européenne, <b>115</b> sans-abri, <b>119</b> enfance en danger."],
      [("Un incendie se déclare dans ton immeuble. Qui appelles-tu ?", ["Les pompiers interviennent pour les incendies", "Leur numéro est le 18"], "Le 18")],
      ["Confondre le 15 (SAMU), le 17 (police) et le 18 (pompiers).", "Croire que la liberté d’expression permet d’insulter ou de menacer.",
       "Croire qu’une personne arrêtée est déjà coupable."],
      [("Le 112 fonctionne-t-il en France ?", "Oui. Le 112 fonctionne en France et dans toute l’Union européenne, même depuis un téléphone sans carte SIM."),
       ("Puis-je manifester sans être français ?", "Oui. La liberté de manifester concerne tout le monde, dans le respect de la loi et de l’ordre public.")],
      dict(qa=DR_QA, tf=DR_TF, topic="les droits et libertés", w_roman=3, w_count=1),
      [C.pr(LIB, "Que permet %s ?", "Quel droit permet de %s ?", 18), C.pr(NUM, "Que joint-on en composant le %s ?", "Quel numéro appeler pour %s ?", 12),
       (18, C.scen(SC_URG, SC_URG_OPTS, "Quel numéro appelles-tu ? %s")), (24, vote_maker)]
      + C.grp(G_LIB, 22, 14)),
    U("devoirs-du-citoyen-et-justice", 7, "Devoirs du citoyen et justice : examen civique", "Devoirs et justice",
      "Questions d’entraînement à l’examen civique sur les devoirs (impôts, instruction, recensement, JDC, jury) et sur l’organisation de la justice.",
      "Droits et devoirs vont ensemble", "Impôts, instruction de 3 à 16 ans, recensement à 16 ans, juré d’assises à 23 ans, crimes, délits et contraventions, tribunaux.",
      "Les devoirs du citoyen et l’organisation de la justice",
      ["Chacun doit <b>respecter la loi</b>, <b>payer ses impôts</b> selon ses moyens et <b>porter assistance</b> à une personne en danger.",
       "L’<b>instruction</b> est obligatoire de <b>3 à 16 ans</b>, la formation jusqu’à 18 ans. Les jeunes Français se font <b>recenser à 16 ans</b> et suivent la <b>JDC</b>.",
       "La justice distingue <b>crimes</b> (cour d’assises), <b>délits</b> (tribunal correctionnel) et <b>contraventions</b> (tribunal de police). Les prud’hommes jugent les conflits du travail."],
      [("Ton employeur ne te paie pas tes heures supplémentaires. Quel tribunal ?", ["C’est un conflit du travail", "Il relève du conseil de prud’hommes"],
        "Le conseil de prud’hommes")],
      ["Croire que l’école s’arrête à 14 ans ; l’instruction est obligatoire jusqu’à 16 ans.", "Confondre le tribunal administratif (administration) et les prud’hommes (travail).",
       "Croire que le prélèvement à la source dispense de déclarer ses revenus."],
      [("Que faire si on reçoit une convocation comme juré ?", "Il faut répondre : être juré est un devoir civique. Une dispense est possible pour un motif grave."),
       ("Qui paie l’impôt sur le revenu ?", "Les foyers dont les revenus dépassent un certain seuil. Les autres doivent quand même faire leur déclaration.")],
      dict(qa=DV_QA, tf=DV_TF, topic="les devoirs et la justice", w_roman=3, w_count=1),
      [C.pr(DEV, "Que signifie le devoir de %s ?", "Quel devoir consiste à %s ?", 14), C.pr(TRIB, "Que juge %s ?", "Quelle juridiction juge %s ?", 14),
       (16, C.scen(SC_TRIB, SC_TRIB_OPTS, "Quelle juridiction est compétente ? %s")), (18, instr_maker), (12, recens_maker), (16, jure_maker), (7, pas_maker)]
      + C.grp(G_INFR, 20, 14)),
]
