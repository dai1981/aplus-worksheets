# -*- coding: utf-8 -*-
"""Pictures for maths in France (units without a number figure): the school yard, a stained-glass window, groceries as solids, the three words face/arête/sommet,
lines and circles, right-angled triangles, a curve, tables of signs and variations, the globe, a cube in space, a Bernoulli tree."""
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def kid(x, y, c): return E(x, y, 9, 9, "#e9bd95", 2) + P("M%d %dh16l4 24h-24Z" % (x - 8, y + 9), c, 2) + L(x - 4, y + 33, x - 4, y + 44, K, 3) + L(x + 4, y + 33, x + 4, y + 44, K, 3)
PIC["fr_cour"] = ("Dans la cour de l’école", R(0, 0, 360, 158, "#d9ecf7", 0) + R(0, 158, 360, 82, "#d8cfc0", 0) + R(16, 82, 116, 9, "#8a5a32", 2) + P("M8 82L74 52L140 82Z", RD, 2.4) + R(22, 91, 8, 84, "#8a5a32", 1.6) + R(118, 91, 8, 84, "#8a5a32", 1.6) + R(226, 112, 13, 66, "#8a5a32", 2) + E(232, 82, 40, 38, GR, 2.4) + R(300, 134, 44, 44, "#6b7f8f", 2.4), [
    ("sous", "l’enfant sous le préau", "il est à l’abri, le toit est au-dessus de lui", kid(74, 128, YE), 74, 196),
    ("sur", "le chat sur le toit", "il touche le toit, il est tout en haut à gauche", E(74, 42, 13, 8, "#8d867a", 2) + E(88, 34, 7, 7, "#8d867a", 2) + P("M83 29l1-7l4 5ZM89 27l5-5l1 7Z", "#8d867a", 1.4), 112, 36),
    ("entre", "le ballon entre le préau et l’arbre", "à sa gauche il y a le préau, à sa droite il y a l’arbre", E(178, 172, 13, 13, "#fff", 2.4) + P("M166 170Q178 162 190 170", "none", 2.2), 178, 200),
    ("devant", "le cartable devant l’arbre", "il cache le bas du tronc", R(218, 160, 30, 28, BLU, 2.4, 5) + R(225, 171, 16, 9, "#a9cdec", 1.6), 232, 204),
    ("dans", "les papiers dans la poubelle", "on voit seulement le haut, qui dépasse", P("M308 134l6-16l12 6l8-8l6 18Z", "#fff", 2.2), 322, 102)])
PIC["fr_vitrail"] = ("Un vitrail", R(0, 0, 360, 240, "#4a4f57", 0) + R(16, 12, 328, 216, "#eef3f6", 2), [
    ("disque", "le disque", "il est tout rond, sans côté et sans sommet", E(84, 74, 42, 42, "#f4c95d", 4), 84, 74),
    ("carre", "le carré posé sur sa pointe", "4 côtés de même longueur et 4 angles droits, même s’il est tourné", P("M180 26L228 74L180 122L132 74Z", "#7fb7e6", 4), 180, 74),
    ("triangle", "le triangle", "3 côtés et 3 sommets", P("M238 122L330 122L284 26Z", "#e58a76", 4), 284, 92),
    ("rectangle", "le rectangle", "4 angles droits, 2 longs côtés et 2 petits côtés", R(34, 144, 128, 66, "#8fce9f", 4), 98, 177),
    ("hexagone", "l’hexagone", "6 côtés et 6 sommets, comme une alvéole d’abeille", P("M212 177L234 139H282L304 177L282 215H234Z", "#c9b1ea", 4), 258, 177)])
PIC["fr_epicerie"] = ("Sur l’étagère de l’épicerie", R(8, 108, 344, 10, "#8a5a32", 2) + R(8, 214, 344, 10, "#8a5a32", 2), [
    ("cube", "le cube de savon", "6 faces carrées toutes pareilles", P("M34 62L50 46H96V92L80 108H34Z", "#cfe9d6", 2.4) + P("M34 62H80V108M80 62L96 46", "none", 2.2), 60, 32),
    ("boule", "l’orange : une boule", "elle roule dans tous les sens, aucune face plate", E(180, 78, 30, 30, OR, 2.4) + P("M176 48q4-8 12-6", "none", 2.4), 180, 32),
    ("cylindre", "la boîte de conserve : un cylindre", "2 disques et une partie courbe", P("M266 52V98Q296 114 326 98V52Z", RD, 2.4) + E(296, 52, 30, 10, "#e8ecee", 2.4), 296, 30),
    ("pave", "le paquet de pâtes : un pavé", "6 faces rectangulaires, celles d’en face sont pareilles", P("M18 150L30 138H86V202L74 214H18Z", "#7fb7e6", 2.4) + P("M18 150H74V214M74 150L86 138", "none", 2.2), 52, 128),
    ("cone", "le cornet : un cône", "1 disque et 1 pointe", P("M150 206L180 136L210 206Q180 222 150 206Z", "#e0b070", 2.4), 180, 126),
    ("pyramide", "la boîte de chocolats : une pyramide", "1 base carrée et 4 triangles qui montent jusqu’à une pointe", P("M262 206L296 136L334 196L304 214Z", "#c9b1ea", 2.4) + L(296, 136, 304, 214, K, 2.2), 296, 126)])
PIC["fr_pave"] = ("Un pavé droit à la loupe", P("M70 92L120 52H300V152L250 200H70Z", "#eef5fb", 3) + P("M70 92H250V200M250 92L300 52", "none", 3) + P("M120 52V152H300M120 152L70 200", "none", 2, K, "stroke-dasharray='7 6'"), [
    ("face", "une face", "c’est une partie plate du solide, on peut le poser dessus", P("M70 92H250V200H70Z", "#f4c95d", 3), 160, 146),
    ("arete", "une arête", "c’est le segment où deux faces se rencontrent", L(120, 52, 300, 52, BLU, 7), 210, 36),
    ("sommet", "un sommet", "c’est un point où se rejoignent trois arêtes", E(250, 92, 9, 9, RD, 2), 268, 108),
    ("cachee", "une arête cachée", "elle est en pointillés : on ne la voit pas de face", L(120, 60, 120, 146, GR, 5, "8 7"), 104, 126)])
_dots = "".join(E(x, y, 1.6, 1.6, "#b9c6d0", 0) for x in range(20, 360, 20) for y in range(20, 240, 20))
PIC["fr_droites"] = ("Sur une feuille pointée", W0 + _dots, [
    ("segment", "le segment [AB]", "il a deux extrémités, on peut le mesurer", L(40, 40, 140, 40, BLU, 5) + E(40, 40, 5, 5, BLU, 0) + E(140, 40, 5, 5, BLU, 0) + T(40, 24, "A", 16) + T(140, 24, "B", 16), 90, 56),
    ("demi", "la demi-droite [Ox)", "elle commence en O et ne s’arrête jamais", L(200, 40, 358, 40, OR, 5) + E(200, 40, 5, 5, OR, 0) + T(200, 24, "O", 16) + T(346, 24, "x", 16), 280, 56),
    ("droite", "la droite (d)", "elle est illimitée des deux côtés", L(0, 100, 360, 100, K, 4) + T(24, 84, "(d)", 16), 80, 86),
    ("para", "la parallèle à (d)", "l’écart avec (d) est le même partout", L(0, 180, 360, 180, GR, 5), 80, 196),
    ("perp", "la perpendiculaire à (d)", "elle forme un angle droit avec (d)", L(240, 66, 240, 240, RD, 5) + R(240, 84, 16, 16, "none", 2.4), 264, 140)])
PIC["fr_cercle"] = ("Le vocabulaire du cercle", W0 + E(180, 120, 98, 98, "#eef5fb", 0), [
    ("cercle", "le cercle", "la ligne : tous ses points sont à la même distance du centre", E(180, 120, 98, 98, "none", 5), 180, 12),
    ("centre", "le centre O", "le compas se pique ici", E(180, 120, 7, 7, RD, 0) + T(168, 136, "O", 16), 196, 136),
    ("rayon", "un rayon", "il va du centre au cercle", L(180, 120, 249, 51, BLU, 5), 224, 94),
    ("diam", "un diamètre", "il traverse le cercle en passant par le centre, il vaut 2 rayons", L(82, 120, 278, 120, OR, 5), 122, 106),
    ("corde", "une corde", "elle joint deux points du cercle sans passer par le centre", L(110, 189, 250, 189, GR, 5), 180, 204)])
PIC["fr_trig"] = ("Triangle ABC rectangle en A, vu de l’angle B", W0 + P("M50 200H310V50Z", "#eef5fb", 0) + T(38, 212, "B", 18) + T(324, 212, "A", 18) + T(322, 40, "C", 18), [
    ("hyp", "l’hypoténuse", "le plus long côté, en face de l’angle droit", L(50, 200, 310, 50, RD, 6), 160, 116),
    ("adj", "le côté adjacent à l’angle B", "il touche l’angle B, sans être l’hypoténuse", L(50, 200, 310, 200, BLU, 6), 180, 220),
    ("opp", "le côté opposé à l’angle B", "il est en face de l’angle B, il ne le touche pas", L(310, 200, 310, 50, GR, 6), 332, 126),
    ("droit", "l’angle droit", "il mesure 90°", R(286, 176, 24, 24, YE, 2.6), 270, 168),
    ("angle", "l’angle B", "c’est lui que l’on écrit dans cos, sin et tan", P("M50 200L104 200A54 54 0 0 0 97 173Z", YE, 2.4), 128, 184)])
PIC["fr_circonscrit"] = ("Un triangle rectangle et son cercle", W0 + E(180, 122, 104, 104, "#eef5fb", 2.6) + P("M76 122H284L236 34Z", "#fff", 2.4) + T(62, 122, "B", 18) + T(298, 122, "C", 18) + T(244, 18, "A", 18), [
    ("hyp", "l’hypoténuse [BC]", "c’est aussi un diamètre du cercle", L(76, 122, 284, 122, RD, 6), 124, 140),
    ("centre", "le centre O du cercle", "c’est le milieu de l’hypoténuse", E(180, 122, 8, 8, BLU, 0) + T(180, 142, "O", 17), 196, 148),
    ("mediane", "la médiane [AO]", "elle mesure la moitié de l’hypoténuse, comme tout rayon", L(236, 34, 180, 122, GR, 5), 194, 82),
    ("droit", "l’angle droit en A", "le sommet A est sur le cercle de diamètre [BC]", P("M222 41.7L229.6 55.7L243.7 48", "none", 3), 228, 72)])
PIC["fr_courbe"] = ("Lire sur une courbe", W0 + "".join(L(x, 20, x, 220, "#dfe8ef", 1) for x in range(60, 350, 40)) + "".join(L(30, y, 340, y, "#dfe8ef", 1) for y in range(40, 220, 40)) + T(342, 184, "x", 16) + T(46, 18, "y", 16), [
    ("absc", "l’axe des abscisses", "on y lit les antécédents", L(30, 200, 346, 200, K, 4) + P("M346 200l-10-6v12Z", K, 0), 316, 214),
    ("ordo", "l’axe des ordonnées", "on y lit les images", L(60, 226, 60, 16, K, 4) + P("M60 16l-6 10h12Z", K, 0), 44, 44),
    ("courbe", "la courbe de f", "l’ensemble des points de coordonnées (x ; f(x))", P("M40 178C110 176 140 150 180 120S260 40 330 36", "none", 5, BLU), 296, 58),
    ("point", "le point M(3 ; 2)", "il est sur la courbe parce que f(3) = 2", E(180, 120, 8, 8, RD, 2), 200, 132),
    ("ante", "l’antécédent de 2", "on part de la hauteur 2, on rejoint la courbe, puis on descend sur l’axe horizontal", L(180, 128, 180, 196, OR, 3.5, "7 5") + E(180, 200, 8, 8, OR, 2) + T(180, 220, "3", 17), 202, 184),
    ("image", "l’image de 3", "on part de 3, on monte jusqu’à la courbe, puis on va à l’axe vertical", L(172, 120, 66, 120, GR, 3.5, "7 5") + E(60, 120, 8, 8, GR, 2) + T(42, 120, "2", 17), 110, 106)])
def _tab(rows): return W0 + R(14, 30, 332, 180, "#fff", 2.6) + L(84, 30, 84, 210, K, 2.4) + "".join(L(14, y, 346, y, K, 2.4) for y in rows)
PIC["fr_signes"] = ("Tableau de signes de (x + 3)/(x − 1)", _tab((72, 112, 152)) + T(49, 51, "x", 18) + T(49, 92, "x + 3", 16) + T(49, 132, "x − 1", 16) + T(49, 181, "quotient", 14) + T(108, 51, "−∞", 16) + T(326, 51, "+∞", 16) + T(175, 51, "−3", 17) + T(262, 51, "1", 17) + L(175, 72, 175, 210, "#9fb0bd", 1.6) + L(262, 72, 262, 152, "#9fb0bd", 1.6), [
    ("zero", "la valeur qui annule le quotient", "le numérateur vaut 0 pour x = −3", E(175, 181, 12, 14, "#ffe1b8", 2.2) + T(175, 181, "0", 18), 175, 226),
    ("barre", "la double barre", "le dénominateur vaut 0 : la valeur 1 est interdite", L(259, 153, 259, 209, RD, 3) + L(265, 153, 265, 209, RD, 3), 262, 226),
    ("neg", "l’intervalle où le quotient est négatif", "un facteur est positif, l’autre est négatif", R(188, 160, 60, 42, "#d9e8f7", 2, 8) + T(218, 181, "−", 24), 218, 214),
    ("ligne", "la ligne du facteur x − 1", "ce facteur est négatif avant 1 et positif après", R(92, 116, 246, 32, "#dff3e4", 1.6, 6) + T(134, 132, "−", 20) + T(218, 132, "−", 20) + E(262, 132, 9, 11, "#fff", 1.6) + T(262, 132, "0", 15) + T(302, 132, "+", 20), 106, 132)])
PIC["fr_variations"] = ("Tableau de variations de x³ − 3x", _tab((72, 112)) + T(49, 51, "x", 18) + T(49, 92, "f ′(x)", 16) + T(49, 160, "f(x)", 16) + T(106, 51, "−∞", 16) + T(328, 51, "+∞", 16) + T(172, 51, "−1", 17) + T(256, 51, "1", 17) + T(134, 92, "+", 20) + T(300, 92, "+", 20), [
    ("zero", "les zéros de la dérivée", "ici, la tangente à la courbe est horizontale", "".join(E(x, 92, 11, 13, "#ffe1b8", 2.2) + T(x, 92, "0", 17) for x in (172, 256)), 256, 72),
    ("neg", "la dérivée négative", "entre −1 et 1, la fonction descend", R(192, 78, 44, 28, "#d9e8f7", 2, 7) + T(214, 92, "−", 22), 214, 92),
    ("max", "le maximum local", "la flèche monte avant lui et descend après", T(172, 130, "2", 20) + E(172, 130, 13, 13, "none", 2.4), 172, 152),
    ("min", "le minimum local", "la flèche descend avant lui et monte après", T(256, 192, "−2", 20) + E(256, 192, 17, 13, "none", 2.4), 256, 172),
    ("monte", "une flèche croissante", "au-dessus, la dérivée est positive", L(104, 196, 150, 138, GR, 5) + P("M154 132l-3 14l-9-7Z", GR, 0), 112, 156)])
PIC["fr_sphere"] = ("La Terre vue comme une sphère", W0 + E(180, 122, 104, 104, "#d9ecf7", 2.6) + E(180, 122, 104, 28, "none", 0), [
    ("equateur", "l’équateur", "un grand cercle, latitude 0°", P("M76 122A104 26 0 0 0 284 122", "none", 5, RD), 128, 160),
    ("parallele", "un parallèle", "un cercle plus petit : tous ses points ont la même latitude", P("M97 60A83 18 0 0 0 263 60", "none", 5, GR), 128, 88),
    ("greenwich", "le méridien de Greenwich", "un demi-cercle d’un pôle à l’autre, longitude 0°", P("M180 18A56 104 0 0 1 180 226", "none", 5, BLU), 248, 186),
    ("pole", "le pôle Nord", "latitude 90° nord", E(180, 18, 8, 8, OR, 2), 210, 12),
    ("rayon", "un rayon de la sphère", "il va du centre à la surface", L(180, 122, 130, 210, PU, 4, "7 5") + E(180, 122, 5, 5, PU, 0), 170, 186)])
PIC["fr_espace"] = ("Le cube ABCDEFGH", W0 + P("M90 96L150 50H290V170L230 216H90Z", "#f4f8fb", 0) + P("M90 96H230V216H90ZM90 96L150 50H290L230 96M290 50V170L230 216", "none", 2.6) + P("M150 50V170H290M150 170L90 216", "none", 2, K, "stroke-dasharray='7 6'") + "".join(T(x, y, s, 17) for x, y, s in ((76, 224, "A"), (242, 228, "B"), (304, 176, "C"), (138, 160, "D"), (76, 92, "E"), (222, 112, "F"), (304, 44, "G"), (142, 36, "H"))), [
    ("ref", "la droite (AB)", "elle porte l’arête du bas, devant", L(90, 216, 230, 216, RD, 6), 160, 230),
    ("para", "la droite (HG), parallèle à (AB)", "elle a le même vecteur directeur que (AB)", L(150, 50, 290, 50, GR, 6), 220, 36),
    ("nonco", "la droite (CG), non coplanaire avec (AB)", "ni parallèle ni sécante : aucun plan ne contient les deux", L(290, 50, 290, 170, OR, 6), 308, 110),
    ("secante", "la droite (AE), sécante avec (AB)", "elles se coupent au point A", L(90, 96, 90, 216, BLU, 6), 74, 156)])
PIC["fr_arbre"] = ("Deux épreuves de Bernoulli", W0 + "".join(L(*c, "#9fb0bd", 3) for c in ((50, 120, 160, 64), (50, 120, 160, 176), (184, 64, 286, 34), (184, 64, 286, 94), (184, 176, 286, 146), (184, 176, 286, 206))) + E(172, 64, 14, 14, "#fff", 2.2) + T(172, 64, "S", 17) + E(172, 176, 14, 14, "#fff", 2.2) + "".join(E(300, y, 14, 14, "#fff", 2.2) + T(300, y, s, 17) for y, s in ((34, "S"), (94, "E"), (146, "S"), (206, "E"))), [
    ("p", "la probabilité p", "elle s’écrit sur la branche qui mène au succès", R(82, 66, 30, 26, "#ffe1b8", 2, 6) + T(97, 79, "p", 18), 97, 50),
    ("q", "la probabilité 1 − p", "elle s’écrit sur la branche qui mène à l’échec", R(70, 152, 50, 26, "#d9e8f7", 2, 6) + T(95, 165, "1 − p", 16), 95, 192),
    ("echec", "l’issue « échec »", "le contraire du succès", E(172, 176, 15, 15, "#f6cfc6", 2.4) + T(172, 176, "E", 17), 172, 202),
    ("chemin", "le chemin de deux succès", "on multiplie le long des branches : p × p", L(50, 120, 160, 64, GR, 6) + L(186, 62, 286, 34, GR, 6), 238, 36)])
PIC["fr_projete"] = ("Du point M à la droite (d)", W0 + E(130, 46, 5, 5, K, 0) + T(114, 38, "M", 18) + T(130, 212, "H", 18) + T(278, 212, "P", 18), [
    ("d", "la droite (d)", "on cherche sa distance au point M", L(10, 190, 350, 190, K, 5) + T(30, 172, "(d)", 16), 60, 206),
    ("mh", "la distance MH", "c’est le plus court chemin de M à (d)", L(130, 46, 130, 190, RD, 6), 110, 110),
    ("mp", "le segment oblique [MP]", "c’est l’hypoténuse du triangle MHP, il est plus long que MH", L(130, 46, 278, 190, OR, 5), 222, 110),
    ("droit", "l’angle droit en H", "sans lui, H ne serait pas le projeté orthogonal", R(130, 172, 18, 18, YE, 2.4), 162, 176)])
# short labels for the pictures in the guides (!pic)
SHORT = {"fr_cour": {"sous": "sous", "sur": "sur", "entre": "entre", "devant": "devant", "dans": "dans"},
         "fr_vitrail": {"carre": "le carré"},
         "fr_epicerie": {"cube": "cube", "boule": "boule", "cylindre": "cylindre", "pave": "pavé", "cone": "cône", "pyramide": "pyramide"},
         "fr_droites": {"segment": "segment [AB]", "demi": "demi-droite [Ox)", "droite": "droite (d)", "para": "parallèle", "perp": "perpend."},
         "fr_trig": {"hyp": "hypoténuse", "adj": "côté adjacent à B", "opp": "opposé", "droit": "", "angle": ""},
         "fr_circonscrit": {"hyp": "hypoténuse", "centre": "", "mediane": "médiane", "droit": ""},
         "fr_courbe": {"absc": "abscisses", "ordo": "ordonnées", "courbe": "courbe de f", "point": "M(3 ; 2)", "ante": "antécédent", "image": "image"},
         "fr_signes": {"zero": "", "barre": "valeur interdite", "neg": "", "ligne": ""},
         "fr_variations": {"zero": "", "neg": "", "max": "maximum", "min": "minimum", "monte": ""},
         "fr_sphere": {"greenwich": "Greenwich"},
         "fr_espace": {"ref": "(AB)", "para": "(HG)", "nonco": "(CG)", "secante": "(AE)"},
         "fr_arbre": {"p": "", "q": "", "echec": "échec", "chemin": "p × p"},
         "fr_projete": {"d": "", "mh": "distance", "mp": "oblique", "droit": ""}}
