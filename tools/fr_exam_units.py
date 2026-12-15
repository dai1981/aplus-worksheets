# -*- coding: utf-8 -*-
"""Unités du brevet et du bac pour fr_exam.py : U(slug, dom, title, short, kb, ks, std, what, src[, tab]).
src : [(sorte, classe, slug)]  m = gen_fr_maths_<classe>, t = fr_term, s = fr_sci, f = fr_fra, e = en_fr_<classe>, x = fr_exam_own (poids)."""


def U(slug, dom, title, short, kb, ks, std, what, src, tab=None):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src, tab=tab)


def m(k, *slugs):
    return [("m", k, s) for s in slugs]


def t(*slugs):
    return [("t", None, s) for s in slugs]


def s(k, *slugs):
    return [("s", k, x) for x in slugs]


def f(k, *slugs):
    return [("f", k, x) for x in slugs]


def e(k, *slugs):
    return [("e", k, x) for x in slugs]


def x(w, *names):
    return [("x", w, n) for n in names]


NC, CL, FG, GM = "Nombres et calculs", "Calcul littéral et algébrique", "Proportionnalité et fonctions", "Espace et géométrie"
DP = "Données et probabilités"

BREVET_MATHS = [
    U("nombres-et-calculs", NC, "Nombres et calculs", "Nombres et calculs",
      "Priorités, fractions, puissances : une étape à la fois.",
      "Relatifs, fractions irréductibles, puissances et notation scientifique, racines carrées, diviseurs communs.",
      "Les élèves calculent avec les nombres relatifs, les fractions, les puissances et les racines carrées, et utilisent la notation scientifique.",
      "relatifs, fractions, puissances, notation scientifique, racines carrées",
      m("4e", "multiplier-et-diviser-des-relatifs", "operations-sur-les-fractions", "puissances", "racine-carree")
      + m("3e", "fractions-irreductibles-et-diviseurs", "puissances-et-notation-scientifique", "racines-carrees-et-equation-x2-a")),
    U("calcul-litteral-et-equations", CL, "Calcul littéral et équations", "Calcul littéral",
      "Développer, factoriser, puis résoudre.",
      "Développer et factoriser, identités remarquables, programmes de calcul, équations, équations produit nul et inéquations.",
      "Les élèves développent et factorisent des expressions, utilisent les identités remarquables et résolvent des équations et des inéquations du premier degré.",
      "développer, factoriser, identités remarquables, équations, inéquations",
      m("4e", "developper-et-factoriser", "equations", "programmes-de-calcul")
      + m("3e", "developper-et-factoriser", "identites-remarquables", "equations-produit-nul-et-inequations")),
    U("fonctions", FG, "Fonctions linéaires et affines", "Fonctions",
      "Image : on calcule f(x). Antécédent : on résout f(x) = y.",
      "Image et antécédent, tableau de valeurs, représentation graphique, fonctions linéaires et affines.",
      "Les élèves déterminent des images et des antécédents et utilisent les fonctions linéaires et affines et leurs représentations graphiques.",
      "image, antécédent, graphique, fonctions linéaires et affines",
      m("4e", "fonctions-et-representations-graphiques") + m("3e", "fonctions-image-et-antecedent", "fonctions-lineaires-et-affines")
      + m("5e", "fonctions-tableaux-et-graphiques")),
    U("proportionnalite-pourcentages-et-ratios", FG, "Proportionnalité, pourcentages et ratios", "Proportionnalité",
      "Augmenter de 20 %, c’est multiplier par 1,2.",
      "Proportionnalité, coefficient multiplicateur, pourcentages d’évolution, ratios et échelles.",
      "Les élèves reconnaissent des situations de proportionnalité, calculent des pourcentages et des évolutions et utilisent ratios et échelles.",
      "proportionnalité, pourcentages, coefficients multiplicateurs, ratios, échelles",
      m("5e", "proportionnalite", "pourcentages-et-proportions") + m("4e", "proportionnalite-et-ratios", "pourcentages-et-coefficients-multiplicateurs")
      + m("3e", "pourcentages-ratios-et-echelles")),
    U("pythagore-thales-et-trigonometrie", GM, "Pythagore, Thalès et trigonométrie", "Pythagore, Thalès, trigo",
      "Rectangle : Pythagore et trigo ; parallèles : Thalès.",
      "Théorème de Pythagore et sa réciproque, cercle circonscrit, droite des milieux, théorème de Thalès, cosinus, sinus et tangente.",
      "Les élèves calculent des longueurs et des angles avec le théorème de Pythagore, le théorème de Thalès et la trigonométrie, et prouvent qu’un triangle est rectangle.",
      "Pythagore, réciproque, Thalès, cosinus, sinus, tangente",
      m("4e", "theoreme-de-pythagore", "reciproque-et-contraposee-de-pythagore", "cercle-circonscrit-au-triangle-rectangle", "droite-des-milieux")
      + m("3e", "theoreme-de-thales", "trigonometrie")),
    U("geometrie-transformations-et-reperage", GM, "Géométrie, transformations et repérage", "Géométrie",
      "Symétrie, translation, rotation : la figure garde sa forme.",
      "Angles et parallélisme, triangles, parallélogrammes, symétries, translations, vecteurs et repérage dans le plan.",
      "Les élèves utilisent les propriétés des angles, des triangles et des parallélogrammes et les transformations du plan dans un repère.",
      "angles, triangles, parallélogrammes, symétries, translations, repérage",
      m("5e", "angles-et-parallelisme", "triangles", "parallelogrammes", "symetrie-centrale", "reperage-dans-le-plan")
      + m("4e", "translations") + m("3e", "vecteurs-et-translations")),
    U("grandeurs-et-mesures", GM, "Aires, volumes et grandeurs", "Grandeurs et mesures",
      "1 dm³ = 1 L ; on convertit avant de calculer.",
      "Aires, volumes du prisme, du cylindre, de la pyramide, du cône et de la boule, sections, conversions d’unités.",
      "Les élèves calculent des aires et des volumes, étudient des sections de solides et convertissent des unités.",
      "aires, volumes, pyramide, cône, boule, conversions",
      m("5e", "aires", "volumes-et-conversions") + m("4e", "pyramides-et-cones") + m("3e", "volumes", "sphere-et-sections")),
    U("statistiques-et-probabilites", DP, "Statistiques et probabilités", "Statistiques et probabilités",
      "Médiane : la valeur du milieu de la série rangée.",
      "Moyenne, médiane, étendue, quartiles, diagrammes, probabilités d’événements et expériences à deux épreuves.",
      "Les élèves calculent des indicateurs statistiques, lisent des diagrammes et calculent des probabilités.",
      "moyenne, médiane, étendue, quartiles, probabilités",
      m("5e", "statistiques", "probabilites") + m("4e", "statistiques", "probabilites") + m("3e", "statistiques", "probabilites")),
]

G_, L_, C_, E_ = "Étude de la langue", "Lecture et compréhension", "Culture littéraire", "Écriture"

BREVET_FRANCAIS = [
    U("grammaire-et-analyse-de-la-phrase", G_, "Grammaire et analyse de la phrase", "Grammaire",
      "Une proposition = un verbe conjugué.",
      "Phrase complexe, subordonnées relatives et circonstancielles, cause, conséquence, but et concession, voix passive, discours rapporté.",
      "Les élèves analysent la phrase complexe, identifient les propositions et leurs fonctions et transforment des phrases (voix passive, discours indirect).",
      "phrase complexe, subordonnées, voix passive, discours rapporté",
      f("3e", "l-analyse-de-la-phrase-complexe", "cause-consequence-but-concession") + f("4e", "les-subordonnees-circonstancielles")
      + f("5e", "la-proposition-subordonnee-relative", "voix-active-et-voix-passive", "discours-direct-et-discours-indirect")),
    U("orthographe-et-conjugaison", G_, "Orthographe et conjugaison", "Orthographe et conjugaison",
      "Participe avec être : accord avec le sujet.",
      "Accords dans le groupe nominal et du verbe, accord du participe passé, valeurs du présent et du conditionnel, subjonctif.",
      "Les élèves maîtrisent les accords et l’accord du participe passé et emploient les temps et les modes à bon escient.",
      "accords, participe passé, présent, conditionnel, subjonctif",
      f("3e", "orthographe-grammaticale-pour-le-brevet") + f("4e", "l-accord-du-participe-passe", "les-valeurs-du-present-et-du-conditionnel", "les-hypotheses-et-le-conditionnel")
      + f("5e", "le-subjonctif-present")),
    U("litterature-et-genres", C_, "Littérature, genres et œuvres", "Littérature",
      "Le genre oriente la lecture : récit, théâtre, poésie.",
      "Autobiographie, littérature engagée, tragédie et comédie, réalisme et fantastique, roman de chevalerie.",
      "Les élèves situent des œuvres et des genres, identifient leurs caractéristiques et les interprètent.",
      "autobiographie, engagement, théâtre, réalisme, fantastique",
      f("3e", "l-autobiographie-et-l-ecriture-de-soi", "la-litterature-engagee-et-les-guerres", "la-tragedie-et-le-theatre-classique")
      + f("4e", "le-realisme-et-le-fantastique") + f("5e", "le-moyen-age-et-la-chevalerie", "la-comedie-et-moliere")),
    U("poesie-figures-et-argumentation", L_, "Poésie, figures de style et argumentation", "Poésie et argumentation",
      "Une figure de style sert le sens du texte.",
      "Versification, figures de style, thèse, arguments et exemples.",
      "Les élèves analysent la versification et les figures de style et reconnaissent la thèse, les arguments et les exemples d’un texte argumentatif.",
      "vers, rimes, figures de style, thèse, arguments",
      f("4e", "la-versification", "argumenter-these-arguments-exemples") + f("5e", "les-figures-de-style")),
]

PC, SVT = "Physique-chimie", "Sciences de la vie et de la Terre"

BREVET_SCIENCES = [
    U("matiere-atomes-et-transformations", PC, "Matière, atomes et transformations", "Matière",
      "Une transformation chimique conserve les atomes.",
      "États de la matière, mélanges, masse volumique, atomes, molécules et ions, transformations chimiques, acides et bases.",
      "Les élèves décrivent la constitution de la matière et les transformations chimiques et utilisent la masse volumique et le pH.",
      "états, mélanges, masse volumique, atomes, ions, pH",
      s("5e", "particules-et-etats-de-la-matiere", "melanges-et-solutions") + s("4e", "atomes-molecules-et-transformations-chimiques", "masse-volumique")
      + s("3e", "atomes-ions-et-noyau", "acides-bases-et-ph")),
    U("mouvement-forces-et-energie", PC, "Mouvement, forces et énergie", "Mouvement et énergie",
      "v = d ÷ t ; P = m × g ; Ec = ½ m v².",
      "Vitesse et mouvement, forces et interactions, poids et gravitation, énergie cinétique et conservation de l’énergie.",
      "Les élèves caractérisent des mouvements, modélisent des interactions par des forces et utilisent l’énergie cinétique et le poids.",
      "vitesse, forces, poids, énergie cinétique",
      s("5e", "mouvements-et-vitesse") + s("4e", "forces-et-interactions") + s("3e", "poids-et-gravitation", "energie-cinetique-et-conservation")),
    U("electricite-lumiere-et-signaux", PC, "Électricité, lumière et signaux", "Électricité et signaux",
      "U = R × I ; P = U × I ; E = P × t.",
      "Circuits en série et en dérivation, tension, intensité, loi d’Ohm, puissance et énergie électrique, lumière et son.",
      "Les élèves étudient des circuits électriques, appliquent la loi d’Ohm et les relations de puissance et décrivent la propagation de la lumière et du son.",
      "circuits, loi d’Ohm, puissance, énergie, lumière, son",
      s("5e", "circuits-en-serie-et-en-derivation", "la-lumiere-et-sa-propagation") + s("4e", "tension-intensite-et-loi-d-ohm", "le-son-et-les-signaux")
      + s("3e", "puissance-et-energie-electrique")),
    U("corps-humain-et-sante", SVT, "Corps humain et santé", "Corps humain",
      "Les organes coopèrent pour apporter nutriments et dioxygène.",
      "Digestion, circulation, puberté et reproduction, système nerveux et réflexes, immunité et vaccination.",
      "Les élèves expliquent le fonctionnement des organes et des systèmes du corps humain et les défenses de l’organisme.",
      "digestion, circulation, puberté, système nerveux, immunité",
      s("5e", "digestion-et-nutriments", "le-coeur-et-la-circulation") + s("4e", "puberte-et-reproduction-humaine")
      + s("3e", "systeme-nerveux-et-reflexes", "immunite-et-vaccination")),
    U("vivant-genetique-et-evolution", SVT, "Vivant, génétique et évolution", "Génétique et évolution",
      "Les gènes portés par l’ADN déterminent les caractères.",
      "Respiration et milieux de vie, reproduction sexuée et asexuée, ADN, chromosomes et gènes, évolution et sélection naturelle.",
      "Les élèves relient caractères, gènes et chromosomes et expliquent la diversité et l’évolution des êtres vivants.",
      "respiration, reproduction, ADN, chromosomes, évolution",
      s("5e", "respiration-et-milieux-de-vie") + s("4e", "reproduction-sexuee-et-asexuee") + s("3e", "genetique-adn-et-chromosomes", "evolution-et-selection-naturelle")),
    U("planete-terre-et-environnement", SVT, "Planète Terre et environnement", "Planète Terre",
      "Les plaques bougent : séismes et volcans.",
      "Paysages, érosion et roches, séismes, volcans et tectonique des plaques, météo, climat et changement climatique.",
      "Les élèves expliquent les phénomènes géologiques et météorologiques et l’influence de l’humain sur le climat.",
      "érosion, roches, séismes, volcans, climat",
      s("5e", "paysages-erosion-et-roches") + s("4e", "seismes-volcans-et-tectonique", "meteo-climat-et-changement-climatique")),
]

AN, AL, GE, PR = "Analyse", "Algèbre", "Géométrie", "Probabilités"

BAC_MATHS = [
    U("suites-et-recurrence", AL, "Suites et raisonnement par récurrence", "Suites",
      "Initialisation, hérédité, conclusion.",
      "Suites arithmétiques et géométriques, sommes, raisonnement par récurrence, limites de suites.",
      "Les élèves étudient des suites, démontrent par récurrence et déterminent des limites de suites.",
      "suites arithmétiques et géométriques, récurrence, limites",
      m("premiere", "suites-arithmetiques", "suites-geometriques", "sommes-et-limites-de-suites") + t("raisonnement-par-recurrence", "limites-de-suites")),
    U("limites-et-continuite", AN, "Limites et continuité", "Limites et continuité",
      "Croissance comparée : l’exponentielle l’emporte.",
      "Limites de fonctions, asymptotes, formes indéterminées, continuité et théorème des valeurs intermédiaires.",
      "Les élèves calculent des limites, interprètent les asymptotes et appliquent le théorème des valeurs intermédiaires.",
      "limites, asymptotes, continuité, valeurs intermédiaires",
      t("limites-de-fonctions", "continuite-et-valeurs-intermediaires")),
    U("derivation-et-convexite", AN, "Dérivation et convexité", "Dérivation",
      "f′ > 0 : f croissante ; f″ > 0 : f convexe.",
      "Nombre dérivé, tangente, dérivées usuelles et composées, variations, convexité et points d’inflexion.",
      "Les élèves calculent des dérivées, étudient les variations et la convexité d’une fonction et déterminent des tangentes.",
      "nombre dérivé, tangente, variations, convexité",
      m("premiere", "nombre-derive-et-tangente", "fonctions-derivees", "derivee-et-variations") + t("derivation-et-convexite")),
    U("exponentielle-et-logarithme", AN, "Exponentielle et logarithme", "Exp et ln",
      "ln(ab) = ln a + ln b ; e^(ln x) = x.",
      "Fonction exponentielle, croissance et décroissance exponentielles, logarithme népérien et ses propriétés.",
      "Les élèves utilisent les propriétés de l’exponentielle et du logarithme pour résoudre des équations et étudier des fonctions.",
      "exponentielle, logarithme népérien, équations",
      m("premiere", "fonction-exponentielle", "croissance-et-decroissance-exponentielles") + t("logarithme-neperien")),
    U("trigonometrie", AN, "Trigonométrie", "Trigonométrie",
      "cos² x + sin² x = 1.",
      "Cercle trigonométrique, radian, valeurs remarquables, fonctions cosinus et sinus, dérivées et équations.",
      "Les élèves utilisent le cercle trigonométrique et étudient les fonctions cosinus et sinus.",
      "radian, cercle trigonométrique, cosinus, sinus",
      m("premiere", "cercle-trigonometrique-et-radian", "fonctions-cosinus-et-sinus") + t("fonctions-trigonometriques")),
    U("primitives-integrales-et-equations-differentielles", AN, "Primitives, intégrales et équations différentielles", "Intégration",
      "Intégrale de a à b = F(b) − F(a).",
      "Primitives, équations différentielles y′ = ay + b, intégrale, aire et valeur moyenne.",
      "Les élèves déterminent des primitives, résolvent des équations différentielles et calculent des intégrales et des aires.",
      "primitives, équations différentielles, intégrales, aires",
      t("primitives-et-equations-differentielles", "calcul-integral")),
    U("geometrie-dans-l-espace", GE, "Vecteurs, droites et plans de l’espace", "Géométrie dans l’espace",
      "Deux vecteurs orthogonaux : produit scalaire nul.",
      "Produit scalaire, vecteurs de l’espace, représentations paramétriques, équations de plans, orthogonalité et distances.",
      "Les élèves utilisent le produit scalaire et les représentations de droites et de plans pour étudier positions relatives, orthogonalité et distances.",
      "produit scalaire, droites, plans, orthogonalité, distances",
      m("premiere", "produit-scalaire") + t("droites-et-plans-de-l-espace", "orthogonalite-et-distances-dans-l-espace")),
    U("denombrement-et-probabilites", PR, "Dénombrement et probabilités", "Dénombrement et probabilités",
      "P(A ∩ B) = P(A) × P_A(B).",
      "Dénombrement, combinaisons, probabilités conditionnelles, arbres, indépendance, loi binomiale.",
      "Les élèves dénombrent, calculent des probabilités conditionnelles et utilisent la loi binomiale.",
      "dénombrement, probabilités conditionnelles, loi binomiale",
      m("premiere", "probabilites-conditionnelles", "independance-et-probabilites-totales") + t("denombrement", "loi-binomiale")),
    U("variables-aleatoires-et-concentration", PR, "Variables aléatoires et concentration", "Variables aléatoires",
      "E(X + Y) = E(X) + E(Y).",
      "Espérance, variance et écart type, sommes de variables aléatoires, inégalités de Bienaymé-Tchebychev et loi des grands nombres.",
      "Les élèves calculent espérance, variance et écart type et utilisent les inégalités de concentration.",
      "espérance, variance, Bienaymé-Tchebychev, loi des grands nombres",
      m("premiere", "variables-aleatoires-et-esperance", "variance-et-ecart-type") + t("sommes-de-variables-aleatoires-et-concentration")),
]

AUTO = "Automatismes"

BAC_ANTICIPEE = [
    U("calcul-numerique-et-algebrique", AUTO, "Calcul numérique et algébrique", "Calcul",
      "Automatismes : calculer vite et juste, sans calculatrice.",
      "Fractions, puissances, racines carrées, intervalles, développer, factoriser et transformer une expression.",
      "Les élèves effectuent rapidement des calculs numériques et algébriques et transforment des expressions.",
      "fractions, puissances, racines, intervalles, calcul littéral",
      m("seconde", "puissances-et-racines-carrees", "calcul-litteral", "nombres-reels-et-intervalles") + m("3e", "fractions-irreductibles-et-diviseurs")),
    U("proportions-et-evolutions", AUTO, "Proportions, pourcentages et évolutions", "Pourcentages",
      "Baisse de 20 % puis hausse de 20 % : × 0,96.",
      "Proportions, pourcentages, coefficients multiplicateurs, évolutions successives et réciproques, ratios et échelles.",
      "Les élèves calculent des proportions et des évolutions en pourcentage et les enchaînent.",
      "pourcentages, coefficients multiplicateurs, évolutions",
      m("seconde", "pourcentages-et-evolutions") + m("3e", "pourcentages-ratios-et-echelles") + m("4e", "pourcentages-et-coefficients-multiplicateurs")),
    U("fonctions-et-representations", AUTO, "Fonctions et représentations graphiques", "Fonctions",
      "Lire une courbe : abscisse x, ordonnée f(x).",
      "Image et antécédent, lecture graphique, fonctions affines et de référence, variations et extremums.",
      "Les élèves lisent et interprètent des représentations graphiques et utilisent les fonctions affines et de référence.",
      "images, antécédents, courbes, fonctions affines, variations",
      m("seconde", "fonctions-generalites", "fonctions-affines", "fonctions-de-reference", "variations-et-extremums")),
    U("equations-inequations-et-droites", AUTO, "Équations, inéquations et droites", "Équations et droites",
      "Coefficient directeur : (yB − yA) ÷ (xB − xA).",
      "Équations et inéquations, tableaux de signes, équations de droites, systèmes linéaires.",
      "Les élèves résolvent des équations, des inéquations et des systèmes et déterminent des équations de droites.",
      "équations, inéquations, tableaux de signes, droites, systèmes",
      m("seconde", "equations-et-inequations", "tableaux-de-signes", "equations-de-droites", "systemes-lineaires")),
    U("statistiques-et-probabilites", AUTO, "Statistiques et probabilités", "Statistiques et probabilités",
      "Moyenne, médiane, fréquence : bien lire la question.",
      "Indicateurs statistiques, fréquences, probabilités, tableaux croisés et échantillonnage.",
      "Les élèves calculent des indicateurs statistiques et des probabilités et interprètent des fréquences.",
      "moyenne, médiane, fréquences, probabilités, échantillonnage",
      m("seconde", "statistiques", "probabilites", "echantillonnage")),
]

CH, PH = "Constitution et transformations de la matière", "Mouvement, énergie et ondes"

BAC_PC = [
    U("constitution-et-transformations-de-la-matiere", CH, "Constitution et transformations de la matière", "Matière",
      "n = m ÷ M ; c = n ÷ V.",
      "Quantité de matière, avancement, structure des molécules, acides et bases, pH et pKa, cinétique chimique.",
      "Les élèves déterminent la composition d’un système, suivent une transformation et étudient les réactions acide-base et leur vitesse.",
      "quantité de matière, avancement, pH, pKa, cinétique",
      s("premiere", "composition-d-un-systeme-chimique", "suivi-d-une-transformation-et-avancement", "structure-des-molecules-et-cohesion")
      + s("terminale", "acides-bases-ph-et-pka", "cinetique-chimique")),
    U("oxydoreduction-piles-et-synthese", CH, "Oxydoréduction, piles et synthèse organique", "Oxydoréduction et synthèse",
      "Oxydant + électrons → réducteur.",
      "Oxydoréduction et titrage, piles, évolution spontanée, chimie organique, combustions, synthèse et rendement.",
      "Les élèves écrivent des demi-équations, étudient les piles et les titrages et analysent une synthèse organique.",
      "oxydoréduction, titrage, piles, chimie organique, rendement",
      s("premiere", "oxydoreduction-et-titrage", "chimie-organique-et-combustions") + s("terminale", "evolution-spontanee-et-piles", "synthese-organique-et-rendement")),
    U("mouvement-et-interactions", PH, "Mouvement et interactions", "Mécanique",
      "ΣF = m × a (deuxième loi de Newton).",
      "Interactions et champs, forces, lois de Newton, chute libre, mouvement dans un champ, orbites et lois de Kepler.",
      "Les élèves appliquent les lois de Newton à des mouvements et étudient les mouvements des satellites et des planètes.",
      "forces, lois de Newton, champ, Kepler",
      s("premiere", "interactions-fondamentales-et-champs", "mouvement-et-forces-premiere") + s("terminale", "lois-de-newton-et-mouvements", "orbites-et-lois-de-kepler")),
    U("energie-conversions-et-transferts", PH, "Énergie : conversions et transferts", "Énergie",
      "Em = Ec + Ep ; ΔU = W + Q.",
      "Énergie mécanique et travail, énergie électrique et rendement, thermodynamique, condensateur et circuit RC, radioactivité.",
      "Les élèves réalisent des bilans d’énergie, étudient les transferts thermiques et électriques et la décroissance radioactive.",
      "énergie mécanique, travail, rendement, thermodynamique, RC, radioactivité",
      s("premiere", "energie-mecanique-et-travail", "energie-electrique-et-rendement")
      + s("terminale", "thermodynamique-et-transferts-thermiques", "condensateur-et-circuit-rc", "radioactivite-et-decroissance")),
    U("ondes-et-signaux", PH, "Ondes et signaux", "Ondes",
      "v = λ × f.",
      "Ondes mécaniques progressives, lumière, lentilles et photon, diffraction, interférences et effet Doppler.",
      "Les élèves caractérisent les ondes, étudient la formation des images et les phénomènes de diffraction, d’interférences et l’effet Doppler.",
      "ondes, lentilles, photon, diffraction, interférences, Doppler",
      s("premiere", "ondes-mecaniques-progressives", "lumiere-lentilles-et-photon") + s("terminale", "diffraction-interferences-et-doppler")),
]

BAC_SVT = [
    U("genetique-et-evolution", "La Terre, la vie et l’organisation du vivant", "Génétique et évolution", "Génétique et évolution",
      "ADN → ARNm → protéine.",
      "Réplication, mitose et mutations, expression génétique, méiose et brassages génétiques, évolution des espèces.",
      "Les élèves expliquent la transmission et l’expression de l’information génétique et les mécanismes de l’évolution.",
      "réplication, mutations, expression des gènes, méiose, évolution",
      s("premiere", "replication-mitose-et-mutations", "expression-du-patrimoine-genetique")
      + s("terminale", "brassages-genetiques-et-meiose", "evolution-et-histoire-des-especes")),
    U("corps-humain-et-sante", "Corps humain et santé", "Corps humain et santé", "Corps humain",
      "Immunité innée : rapide ; adaptative : spécifique.",
      "Enzymes et métabolisme, immunité innée et adaptative, cerveau, comportements et stress.",
      "Les élèves expliquent le rôle des enzymes, les réactions immunitaires et la réponse de l’organisme au stress.",
      "enzymes, métabolisme, immunité, cerveau, stress",
      s("premiere", "enzymes-et-metabolisme", "immunite-innee-et-adaptative") + s("terminale", "cerveau-comportements-et-stress")),
    U("geologie-et-histoire-de-la-terre", "La Terre, la vie et l’organisation du vivant", "Géologie et histoire de la Terre", "Géologie",
      "Datation absolue : radiochronologie.",
      "Structure et dynamique du globe, tectonique, datation relative et absolue, histoire de la Terre.",
      "Les élèves décrivent la structure et la dynamique du globe et datent des événements géologiques.",
      "structure du globe, tectonique, datation",
      s("premiere", "structure-et-dynamique-du-globe") + s("terminale", "datation-et-histoire-de-la-terre")),
    U("ecosystemes-plantes-et-climat", "Enjeux contemporains de la planète", "Écosystèmes, plantes et climat", "Écosystèmes et climat",
      "Le CO₂ atmosphérique influence la température.",
      "Écosystèmes et services écosystémiques, la plante et sa domestication, climats passés et futurs.",
      "Les élèves étudient le fonctionnement des écosystèmes et des plantes et les variations du climat.",
      "écosystèmes, plantes, domestication, climat",
      s("premiere", "ecosystemes-et-services-ecosystemiques") + s("terminale", "la-plante-et-la-domestication", "climats-passes-et-futurs")),
]

BAC_FRANCAIS = [
    U("grammaire-pour-l-epreuve-anticipee", G_, "Grammaire pour l’épreuve anticipée", "Grammaire",
      "Question de grammaire : identifier, puis justifier.",
      "Interrogation, négation, propositions subordonnées et analyse de la phrase complexe.",
      "Les élèves analysent l’interrogation, la négation et les propositions subordonnées, comme dans la question de grammaire de l’oral.",
      "interrogation, négation, subordonnées, phrase complexe",
      f("premiere", "l-interrogation", "la-negation", "les-propositions-subordonnees") + f("3e", "l-analyse-de-la-phrase-complexe")),
    U("objets-d-etude-et-mouvements-litteraires", C_, "Objets d’étude et mouvements littéraires", "Mouvements littéraires",
      "Situer une œuvre : siècle, genre, mouvement.",
      "Objets d’étude du bac, mouvements littéraires, registres, roman et théâtre du XVIIe au XXIe siècle.",
      "Les élèves situent les œuvres dans leur siècle, leur genre et leur mouvement et identifient les registres.",
      "objets d’étude, mouvements, registres, roman, théâtre",
      f("premiere", "les-objets-d-etude-du-bac", "les-registres-litteraires")
      + f("seconde", "les-mouvements-litteraires", "le-roman-et-le-recit-du-xviiie-au-xxie-siecle", "le-theatre-du-xviie-au-xxie-siecle")),
    U("poesie-versification-et-figures", L_, "Poésie, versification et figures de style", "Poésie et figures",
      "Alexandrin = 12 syllabes.",
      "Poésie du Moyen Âge au XVIIIe siècle, versification, analyse du poème et figures de style.",
      "Les élèves analysent la versification et les figures de style et les interprètent dans un poème.",
      "poésie, versification, figures de style",
      f("seconde", "la-poesie-du-moyen-age-au-xviiie-siecle", "la-versification-et-l-analyse-du-poeme", "les-figures-de-style")),
    U("commentaire-et-dissertation", E_, "Commentaire et dissertation", "Commentaire et dissertation",
      "Une idée, un procédé, une citation, une interprétation.",
      "Méthode du commentaire de texte et de la dissertation, littérature d’idées et presse.",
      "Les élèves construisent un commentaire et une dissertation et analysent des textes argumentatifs.",
      "commentaire, dissertation, littérature d’idées",
      f("premiere", "le-commentaire-de-texte", "la-dissertation") + f("seconde", "la-litterature-d-idees-et-la-presse")),
]

GR, LEX, CO = "Grammaire", "Lexique", "Compréhension et expression"

BAC_ANGLAIS = [
    U("temps-voix-et-modaux", GR, "Temps, voix passive et modaux", "Temps et modaux",
      "Choisir le temps selon le moment et le lien avec le présent.",
      "Révision des temps, futur antérieur et futur progressif, passif à tous les temps, modaux au passé.",
      "Les élèves choisissent les temps et les modaux adaptés et emploient le passif à tous les temps.",
      "temps, passif, modaux, futur antérieur",
      e("premiere", "les-temps-en-revision", "les-modaux-au-passe") + e("seconde", "le-passif-a-tous-les-temps")
      + e("terminale", "le-futur-anterieur-et-le-futur-progressif")),
    U("conditionnelles-et-souhaits", GR, "Conditionnelles, souhaits et regrets", "Conditionnelles",
      "If + past perfect → would have + participe passé.",
      "Conditionnelles de type 1, 2 et 3, conditionnelles mixtes, I wish, if only, it’s time, I’d rather, had better.",
      "Les élèves expriment hypothèses, souhaits et regrets avec les conditionnelles et les structures I wish et if only.",
      "conditionnelles, I wish, if only, it’s time, I’d rather",
      e("4e", "les-conditionnelles-de-type-1") + e("3e", "les-conditionnelles-de-type-2")
      + e("seconde", "les-conditionnelles-de-type-3") + e("premiere", "i-wish-et-if-only", "les-conditionnelles-en-revision")
      + e("terminale", "les-conditionnelles-mixtes", "it-s-time-i-d-rather-et-had-better")),
    U("structure-de-la-phrase-et-style", GR, "Structure de la phrase et style", "Phrase et style",
      "Never have I seen… : inversion après une négation.",
      "Inversion, mise en relief, passif des verbes de rapport, verbes introducteurs, discours indirect, participes et relatives.",
      "Les élèves maîtrisent les structures complexes de l’anglais soutenu et rapportent des propos.",
      "inversion, mise en relief, discours indirect, relatives",
      e("terminale", "l-inversion", "la-mise-en-relief", "le-passif-des-verbes-de-rapport", "les-verbes-introducteurs")
      + e("seconde", "questions-et-ordres-au-discours-indirect", "les-participes-et-les-relatives")),
    U("lexique-et-expressions", LEX, "Lexique, verbes à particule et faux amis", "Lexique",
      "Apprendre les mots en contexte, avec leurs collocations.",
      "Verbes à particule, formation des mots, collocations, faux amis et erreurs fréquentes, lexique des axes du programme.",
      "Les élèves enrichissent leur lexique et évitent les erreurs fréquentes des francophones.",
      "verbes à particule, formation des mots, collocations, faux amis",
      e("seconde", "les-verbes-a-particule", "la-formation-des-mots", "lexique-travail-et-societe")
      + e("premiere", "collocations-et-verbes-a-particule", "erreurs-frequentes-des-francophones", "lexique-sciences-technologie-et-societe")
      + e("terminale", "lexique-mondialisation-et-economie", "erreurs-a-eviter-au-baccalaureat")),
    U("comprehension-et-argumentation", CO, "Compréhension de l’écrit et argumentation", "Compréhension et argumentation",
      "Repérer l’idée principale, puis les arguments.",
      "Compréhension de textes informatifs et argumentatifs, mots de liaison et connecteurs, lettres et e-mails formels, médiation.",
      "Les élèves comprennent des textes authentiques et organisent leur expression écrite avec des connecteurs.",
      "compréhension, connecteurs, lettres formelles, médiation",
      e("terminale", "comprendre-des-textes-du-baccalaureat", "les-connecteurs-de-l-argumentation")
      + e("premiere", "comprendre-des-textes-argumentatifs", "mediation-et-langue-formelle")
      + e("seconde", "les-mots-de-liaison", "lettres-et-e-mails-formels", "comprendre-des-textes-informatifs")),
]

UNITS = {("brevet", "mathematiques"): BREVET_MATHS, ("brevet", "francais"): BREVET_FRANCAIS, ("brevet", "sciences"): BREVET_SCIENCES,
         ("bac", "mathematiques"): BAC_MATHS, ("bac", "epreuve-anticipee-de-mathematiques"): BAC_ANTICIPEE, ("bac", "physique-chimie"): BAC_PC,
         ("bac", "svt"): BAC_SVT, ("bac", "francais"): BAC_FRANCAIS, ("bac", "anglais"): BAC_ANGLAIS}


# exercices propres et moins d’associations pour les unités de sciences et de français
EXTRA = {'brevet|matiere-atomes-et-transformations': 'b_masse_vol b_atome b_ph', 'brevet|mouvement-forces-et-energie': 'b_vitesse b_poids b_energie', 'brevet|electricite-lumiere-et-signaux': 'b_elec b_ondes', 'brevet|corps-humain-et-sante': 'b_svt b_corps b_ventil b_corps2', 'brevet|vivant-genetique-et-evolution': 'b_genetique b_svt s_eco b_ventil b_vivant2 b_vivant3', 'brevet|planete-terre-et-environnement': 'b_svt b_terre b_seisme s_strati', 'bac|constitution-et-transformations-de-la-matiere': 'p_quantite p_acide', 'bac|oxydoreduction-piles-et-synthese': 'p_quantite p_acide', 'bac|mouvement-et-interactions': 'p_meca p_meca2', 'bac|energie-conversions-et-transferts': 'p_energie', 'bac|ondes-et-signaux': 'p_ondes p_ondes2 p_son p_ondes3 p_ondes4', 'bac|genetique-et-evolution': 's_adn s_genet', 'bac|corps-humain-et-sante': 's_notions s_immun s_enzyme', 'bac|geologie-et-histoire-de-la-terre': 's_genet s_notions s_geol s_strati', 'bac|ecosystemes-plantes-et-climat': 's_notions s_eco s_climat s_photo s_eco2 s_eco3', 'bac|grammaire-pour-l-epreuve-anticipee': 'f_langue f_gram f_fonctions f_transfo', 'bac|objets-d-etude-et-mouvements-litteraires': 'f_oeuvres f_notions', 'bac|poesie-versification-et-figures': 'f_figures f_notions', 'bac|commentaire-et-dissertation': 'f_oeuvres f_figures f_notions', 'brevet|grammaire-et-analyse-de-la-phrase': 'f_langue', 'brevet|litterature-et-genres': 'f_oeuvres f_notions', 'brevet|poesie-figures-et-argumentation': 'f_figures f_notions'}

# unités riches en connaissances : plus de poids pour les exercices propres
HEAVY = {"bac|ondes-et-signaux": 45, "bac|ecosystemes-plantes-et-climat": 45, "brevet|vivant-genetique-et-evolution": 45, "brevet|corps-humain-et-sante": 45}


def _extra():
    for (ex, area), us in UNITS.items():
        for u in us:
            names = EXTRA.get("%s|%s" % (ex, u["slug"]))
            if names and not any(k == "x" for k, _, _ in u["src"]):
                u["src"] = u["src"] + x(HEAVY.get("%s|%s" % (ex, u["slug"]), 30), *names.split())
                u["tab"] = (0.12, 0.14)


_extra()
