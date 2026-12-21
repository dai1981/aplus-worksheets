# -*- coding: utf-8 -*-
"""Examen civique, partie 4 : histoire, géographie et culture (drv.py fr-civ histoire-geographie-et-culture)."""
import drv
import fr_cit_c as C
from sci_common import item
from us_dmv import near


def U(*a, **k):
    return drv.U("fr-civ", *a, **k)


# ================================================================ 8. De la monarchie à la République
EV1 = [
    (800, "le couronnement de Charlemagne comme empereur"),
    (987, "l’élection d’Hugues Capet comme roi des Francs"),
    (1429, "la libération d’Orléans par Jeanne d’Arc"),
    (1515, "la victoire de François Ier à Marignan"),
    (1539, "l’ordonnance de Villers-Cotterêts, qui impose le français dans les actes officiels"),
    (1572, "le massacre de la Saint-Barthélemy"),
    (1598, "l’édit de Nantes, qui accorde la liberté de culte aux protestants"),
    (1643, "le début du règne de Louis XIV"),
    (1682, "l’installation de la cour de Louis XIV à Versailles"),
    (1685, "la révocation de l’édit de Nantes"),
    (1789, "la prise de la Bastille et la Déclaration des droits de l’homme et du citoyen"),
    (1792, "la proclamation de la Première République"),
    (1793, "l’exécution de Louis XVI"),
    (1804, "le sacre de Napoléon Ier et la publication du Code civil"),
    (1815, "la défaite de Napoléon à Waterloo"),
    (1830, "la révolution de Juillet"),
    (1848, "l’abolition définitive de l’esclavage et le suffrage universel masculin"),
    (1852, "le début du Second Empire de Napoléon III"),
    (1870, "la proclamation de la Troisième République"),
    (1871, "la Commune de Paris"),
    (1882, "la loi Jules Ferry sur l’école gratuite, laïque et obligatoire"),
    (1889, "l’inauguration de la tour Eiffel pour l’Exposition universelle"),
    (1894, "le début de l’affaire Dreyfus"),
    (1905, "la loi de séparation des Églises et de l’État"),
]
PEOPLE1 = [
    ("Charlemagne", "l’empereur couronné à Rome en l’an 800", "r"),
    ("Jeanne d’Arc", "la jeune femme qui a libéré Orléans pendant la guerre de Cent Ans", "r"),
    ("François Ier", "le roi de la Renaissance qui a imposé le français dans les actes officiels", "r"),
    ("Henri IV", "le roi qui a signé l’édit de Nantes", "r"),
    ("Louis XIV", "le « Roi-Soleil », qui a fait construire le château de Versailles", "r"),
    ("Louis XVI", "le dernier roi de l’Ancien Régime, exécuté en 1793", "r"),
    ("Napoléon Bonaparte", "l’empereur qui a créé le Code civil et les lycées", "r"),
    ("Napoléon III", "l’empereur du Second Empire", "r"),
    ("Voltaire", "le philosophe des Lumières qui a combattu l’intolérance religieuse", "p"),
    ("Montesquieu", "le philosophe qui a défendu la séparation des pouvoirs", "p"),
    ("Jean-Jacques Rousseau", "le philosophe qui a écrit Du contrat social", "p"),
    ("Olympe de Gouges", "l’autrice de la Déclaration des droits de la femme et de la citoyenne", "p"),
    ("La Fayette", "le général qui a combattu pour l’indépendance américaine et soutenu la Révolution", "p"),
    ("Victor Schœlcher", "l’homme politique qui a fait abolir l’esclavage en 1848", "p"),
    ("Jules Ferry", "le ministre qui a rendu l’école primaire gratuite, laïque et obligatoire", "p"),
    ("Émile Zola", "l’écrivain qui a publié « J’accuse… ! » pendant l’affaire Dreyfus", "p"),
    ("Jean Jaurès", "le député socialiste assassiné en 1914, défenseur de la paix", "p"),
    ("Victor Hugo", "l’écrivain des Misérables, opposé à Napoléon III et à la peine de mort", "p"),
]
TERM1 = [
    ("l’Ancien Régime", "la société de la monarchie avant 1789, divisée en trois ordres"),
    ("les Lumières", "le mouvement d’idées du XVIIIe siècle qui défend la raison, la liberté et la tolérance"),
    ("la Révolution française", "la période qui commence en 1789 et met fin à la monarchie absolue"),
    ("le Code civil", "le recueil des lois civiles publié en 1804 sous Napoléon"),
    ("la monarchie absolue", "le régime où le roi détient tous les pouvoirs"),
    ("les trois ordres", "le clergé, la noblesse et le tiers état"),
    ("l’affaire Dreyfus", "l’erreur judiciaire contre un capitaine juif accusé à tort de trahison"),
    ("le suffrage universel masculin", "le droit de vote pour tous les hommes, établi en 1848"),
    ("la Renaissance", "le renouveau des arts et des idées en Europe aux XVe et XVIe siècles"),
    ("l’édit de Nantes", "le texte de 1598 qui accorde aux protestants la liberté de culte"),
]
G1 = {
    "un roi ou un empereur de France": ["Charlemagne", "François Ier", "Henri IV", "Louis XIV", "Louis XVI", "Napoléon Ier", "Napoléon III"],
    "un philosophe des Lumières": ["Voltaire", "Montesquieu", "Jean-Jacques Rousseau", "Diderot"],
    "un régime politique qu’a connu la France": ["la monarchie absolue", "la Première République", "le Premier Empire", "le Second Empire", "la Troisième République"],
}

# ================================================================ 9. La France du XXe siècle à nos jours
EV2 = [
    (1914, "le début de la Première Guerre mondiale"),
    (1916, "la bataille de Verdun"),
    (1918, "l’armistice du 11 novembre"),
    (1936, "le Front populaire et les premiers congés payés"),
    (1939, "le début de la Seconde Guerre mondiale"),
    (1940, "l’appel du 18 juin du général de Gaulle"),
    (1942, "la rafle du Vél’d’Hiv à Paris"),
    (1944, "le débarquement en Normandie et la libération de Paris"),
    (1945, "la fin de la Seconde Guerre mondiale en Europe et la création de la Sécurité sociale"),
    (1946, "le début de la Quatrième République"),
    (1951, "la création de la Communauté européenne du charbon et de l’acier"),
    (1957, "la signature du traité de Rome"),
    (1958, "le début de la Cinquième République"),
    (1962, "l’indépendance de l’Algérie et l’élection du président au suffrage universel direct"),
    (1968, "les événements de Mai 68"),
    (1974, "l’abaissement de la majorité à 18 ans"),
    (1975, "la loi Veil sur l’interruption volontaire de grossesse"),
    (1981, "l’abolition de la peine de mort"),
    (1992, "la signature du traité de Maastricht"),
    (1998, "la victoire de la France à la Coupe du monde de football à domicile"),
    (2002, "l’arrivée des pièces et billets en euros"),
    (2013, "l’ouverture du mariage aux couples de même sexe"),
    (2019, "l’incendie de Notre-Dame de Paris"),
    (2024, "les Jeux olympiques et paralympiques de Paris"),
]
PEOPLE2 = [
    ("Charles de Gaulle", "le chef de la France libre et premier président de la Ve République", "p"),
    ("Georges Clemenceau", "le président du Conseil surnommé « le Père la Victoire » en 1918", "p"),
    ("Philippe Pétain", "le maréchal qui a dirigé le régime de Vichy et collaboré avec l’Allemagne nazie", "p"),
    ("Jean Moulin", "le chef de la Résistance intérieure, mort sous la torture en 1943", "r"),
    ("Lucie Aubrac", "une résistante qui a fait évader son mari de la Gestapo", "r"),
    ("Joséphine Baker", "une artiste et résistante entrée au Panthéon en 2021", "r"),
    ("Simone Veil", "la ministre de la loi sur l’IVG, rescapée d’Auschwitz", "p"),
    ("Robert Badinter", "le ministre de la Justice qui a fait abolir la peine de mort", "p"),
    ("François Mitterrand", "le premier président socialiste de la Ve République, élu en 1981", "p"),
    ("Jean Monnet", "un « père de l’Europe » qui a inspiré la CECA", "e"),
    ("Robert Schuman", "le ministre qui a proposé en 1950 de mettre en commun le charbon et l’acier", "e"),
    ("Léon Blum", "le chef du gouvernement du Front populaire en 1936", "p"),
    ("Marie Curie", "la scientifique deux fois prix Nobel, pour la physique et la chimie", "s"),
    ("Aimé Césaire", "le poète martiniquais, défenseur de la négritude", "s"),
]
TERM2 = [
    ("la Résistance", "l’ensemble des personnes qui ont lutté contre l’occupation allemande et le régime de Vichy"),
    ("le régime de Vichy", "le gouvernement qui a collaboré avec l’Allemagne nazie de 1940 à 1944"),
    ("la France libre", "le mouvement du général de Gaulle installé à Londres en 1940"),
    ("l’armistice", "l’accord qui arrête les combats, signé le 11 novembre 1918"),
    ("la décolonisation", "l’accès à l’indépendance des anciennes colonies"),
    ("la Sécurité sociale", "le système de protection créé en 1945 contre la maladie et pour la retraite"),
    ("la construction européenne", "le rapprochement des pays d’Europe depuis les années 1950"),
    ("la Shoah", "le génocide des Juifs d’Europe par les nazis"),
    ("les Trente Glorieuses", "la période de forte croissance économique de 1945 à 1975 environ"),
    ("le Panthéon", "le monument où la Nation honore de grandes personnalités"),
]
G2 = {
    "une date commémorée en France": ["le 8 mai, victoire de 1945", "le 11 novembre, armistice de 1918", "le 14 juillet, fête nationale", "le 18 juin, appel du général de Gaulle"],
    "une personnalité entrée au Panthéon": ["Victor Hugo", "Jean Jaurès", "Jean Moulin", "Marie Curie", "Simone Veil", "Joséphine Baker", "Victor Schœlcher"],
}

# ================================================================ 10. Géographie de la France
REG = [
    ("Auvergne-Rhône-Alpes", "Lyon"), ("Bourgogne-Franche-Comté", "Dijon"), ("Bretagne", "Rennes"), ("Centre-Val de Loire", "Orléans"),
    ("Corse", "Ajaccio"), ("Grand Est", "Strasbourg"), ("Hauts-de-France", "Lille"), ("Île-de-France", "Paris"), ("Normandie", "Rouen"),
    ("Nouvelle-Aquitaine", "Bordeaux"), ("Occitanie", "Toulouse"), ("Pays de la Loire", "Nantes"), ("Provence-Alpes-Côte d’Azur", "Marseille"),
]
VILLE = [
    ("Montpellier", "Occitanie"), ("Nice", "Provence-Alpes-Côte d’Azur"), ("Grenoble", "Auvergne-Rhône-Alpes"), ("Clermont-Ferrand", "Auvergne-Rhône-Alpes"),
    ("Saint-Étienne", "Auvergne-Rhône-Alpes"), ("Brest", "Bretagne"), ("Le Havre", "Normandie"), ("Caen", "Normandie"), ("Reims", "Grand Est"),
    ("Metz", "Grand Est"), ("Nancy", "Grand Est"), ("Mulhouse", "Grand Est"), ("Amiens", "Hauts-de-France"), ("Limoges", "Nouvelle-Aquitaine"),
    ("Poitiers", "Nouvelle-Aquitaine"), ("La Rochelle", "Nouvelle-Aquitaine"), ("Tours", "Centre-Val de Loire"), ("Besançon", "Bourgogne-Franche-Comté"),
    ("Angers", "Pays de la Loire"), ("Le Mans", "Pays de la Loire"), ("Toulon", "Provence-Alpes-Côte d’Azur"), ("Avignon", "Provence-Alpes-Côte d’Azur"),
    ("Perpignan", "Occitanie"), ("Nîmes", "Occitanie"), ("Bastia", "Corse"), ("Lyon", "Auvergne-Rhône-Alpes"), ("Lille", "Hauts-de-France"),
    ("Bordeaux", "Nouvelle-Aquitaine"), ("Toulouse", "Occitanie"), ("Nantes", "Pays de la Loire"), ("Rennes", "Bretagne"), ("Strasbourg", "Grand Est"),
    ("Dijon", "Bourgogne-Franche-Comté"), ("Rouen", "Normandie"), ("Orléans", "Centre-Val de Loire"), ("Marseille", "Provence-Alpes-Côte d’Azur"),
    ("Ajaccio", "Corse"), ("Versailles", "Île-de-France"),
]
OM = [
    ("la Guadeloupe", "dans la mer des Caraïbes"), ("la Martinique", "dans la mer des Caraïbes"), ("la Guyane", "en Amérique du Sud"),
    ("La Réunion", "dans l’océan Indien"), ("Mayotte", "dans l’océan Indien"), ("la Polynésie française", "dans l’océan Pacifique"),
    ("la Nouvelle-Calédonie", "dans l’océan Pacifique"), ("Saint-Pierre-et-Miquelon", "dans l’océan Atlantique, près du Canada"),
    ("Wallis-et-Futuna", "dans l’océan Pacifique"), ("Saint-Martin", "dans la mer des Caraïbes"),
]
VOISIN = ["la Belgique", "le Luxembourg", "l’Allemagne", "la Suisse", "l’Italie", "l’Espagne", "Andorre", "Monaco"]
PASVOISIN = ["le Portugal", "les Pays-Bas", "l’Autriche", "le Royaume-Uni", "l’Irlande", "le Danemark", "la Pologne", "la Grèce", "la Suède", "la Tchéquie"]
FLEUVE = [
    ("la Seine", "Paris, Rouen et Le Havre"), ("la Loire", "Orléans, Tours et Nantes"), ("le Rhône", "Lyon et Avignon"),
    ("la Garonne", "Toulouse et Bordeaux"), ("le Rhin", "Strasbourg, à la frontière avec l’Allemagne"),
]
MONT = [
    ("les Alpes", "le massif où se trouve le mont Blanc, le plus haut sommet de France"),
    ("les Pyrénées", "le massif qui forme la frontière avec l’Espagne"),
    ("le Massif central", "le massif au centre de la France, avec les volcans d’Auvergne"),
    ("le Jura", "le massif à la frontière avec la Suisse, au nord des Alpes"),
    ("les Vosges", "le massif de l’est de la France, entre la Lorraine et l’Alsace"),
]
GEO_G = {
    "une mer ou un océan qui borde la France métropolitaine": ["la Manche", "la mer du Nord", "l’océan Atlantique", "la mer Méditerranée"],
    "un fleuve de France": ["la Seine", "la Loire", "le Rhône", "la Garonne"],
    "une chaîne de montagnes de France": ["les Alpes", "les Pyrénées", "le Jura", "les Vosges", "le Massif central"],
}
GE_QA = [
    ("Quelle est la capitale de la France ?", "Paris", ["Lyon", "Marseille", "Versailles"], "Paris est aussi la plus grande ville du pays."),
    ("Quel est le plus long fleuve de France ?", "La Loire", ["La Seine", "Le Rhône", "La Garonne"], "La Loire mesure environ 1 000 km."),
    ("Quel est le plus haut sommet de France ?", "Le mont Blanc", ["Le puy de Dôme", "Le Vignemale", "Le mont Ventoux"], "Il se trouve dans les Alpes, à environ 4 800 m."),
    ("Quelle chaîne de montagnes sépare la France de l’Espagne ?", "Les Pyrénées", ["Les Alpes", "Le Jura", "Les Vosges"], "Les Pyrénées vont de l’Atlantique à la Méditerranée."),
    ("Quel fleuve traverse Paris ?", "La Seine", ["La Loire", "Le Rhône", "La Garonne"], "La Seine se jette dans la Manche près du Havre."),
    ("Combien de régions compte la France métropolitaine ?", "13", ["18", "22", "27"], "Avec les 5 régions d’outre-mer, cela fait 18 régions."),
    ("Comment appelle-t-on souvent la France métropolitaine à cause de sa forme ?", "L’Hexagone", ["Le Triangle", "Le Carré", "Le Losange"],
     "Elle a à peu près la forme d’un hexagone, une figure à six côtés."),
    ("Avec quel pays la France a-t-elle la plus longue frontière terrestre ?", "Le Brésil, par la Guyane", ["L’Espagne", "La Belgique", "L’Allemagne"],
     "La frontière entre la Guyane et le Brésil mesure environ 730 km."),
    ("Quelle île de la Méditerranée est une région française ?", "La Corse", ["La Sardaigne", "La Sicile", "Malte"], "Sa capitale est Ajaccio."),
    ("Quel tunnel relie la France au Royaume-Uni ?", "Le tunnel sous la Manche", ["Le tunnel du Mont-Blanc", "Le tunnel du Fréjus", "Le tunnel du Saint-Gothard"],
     "Il a été inauguré en 1994."),
]
GE_TF = [
    "le plus long fleuve de France est [la Loire|la Seine|le Rhône|la Garonne]",
    "le plus haut sommet de France est [le mont Blanc|le puy de Dôme|le mont Ventoux|le Vignemale]",
    "Paris est traversé par [la Seine|la Loire|le Rhône|la Garonne]",
    "Lyon est traversé par [le Rhône|la Loire|la Garonne|la Seine]",
    "Bordeaux est traversé par [la Garonne|la Loire|le Rhône|la Seine]",
    "la France métropolitaine compte [13|18|22|27] régions",
    "la Guyane se trouve [en Amérique du Sud|en Afrique|dans l’océan Indien|en Europe]",
    "La Réunion se trouve [dans l’océan Indien|dans la mer des Caraïbes|dans l’océan Pacifique|en Méditerranée]",
    "la capitale de la Corse est [Ajaccio|Bastia|Nice|Marseille]",
    ("Les Pyrénées forment la frontière avec l’Espagne.", "Les Alpes forment la frontière avec l’Espagne."),
    ("La France métropolitaine est bordée par quatre mers et océans.", "La France métropolitaine n’a aucun accès à la mer."),
    ("La Martinique et la Guadeloupe sont dans la mer des Caraïbes.", "La Martinique se trouve dans l’océan Indien."),
    ("Le Rhin forme une partie de la frontière avec l’Allemagne.", "Le Rhin traverse Paris."),
]


DEP = [
    ("75", "Paris", "Île-de-France"), ("13", "Bouches-du-Rhône", "Provence-Alpes-Côte d’Azur"), ("69", "Rhône", "Auvergne-Rhône-Alpes"),
    ("33", "Gironde", "Nouvelle-Aquitaine"), ("31", "Haute-Garonne", "Occitanie"), ("59", "Nord", "Hauts-de-France"), ("67", "Bas-Rhin", "Grand Est"),
    ("06", "Alpes-Maritimes", "Provence-Alpes-Côte d’Azur"), ("44", "Loire-Atlantique", "Pays de la Loire"), ("35", "Ille-et-Vilaine", "Bretagne"),
    ("34", "Hérault", "Occitanie"), ("971", "Guadeloupe", "Guadeloupe"), ("972", "Martinique", "Martinique"), ("973", "Guyane", "Guyane"),
    ("974", "La Réunion", "La Réunion"), ("976", "Mayotte", "Mayotte"), ("2A", "Corse-du-Sud", "Corse"), ("2B", "Haute-Corse", "Corse"),
    ("92", "Hauts-de-Seine", "Île-de-France"), ("93", "Seine-Saint-Denis", "Île-de-France"), ("94", "Val-de-Marne", "Île-de-France"),
    ("78", "Yvelines", "Île-de-France"), ("91", "Essonne", "Île-de-France"), ("95", "Val-d’Oise", "Île-de-France"), ("77", "Seine-et-Marne", "Île-de-France"),
    ("38", "Isère", "Auvergne-Rhône-Alpes"), ("76", "Seine-Maritime", "Normandie"), ("29", "Finistère", "Bretagne"), ("57", "Moselle", "Grand Est"),
    ("63", "Puy-de-Dôme", "Auvergne-Rhône-Alpes"), ("21", "Côte-d’Or", "Bourgogne-Franche-Comté"), ("25", "Doubs", "Bourgogne-Franche-Comté"),
    ("45", "Loiret", "Centre-Val de Loire"), ("37", "Indre-et-Loire", "Centre-Val de Loire"), ("87", "Haute-Vienne", "Nouvelle-Aquitaine"),
    ("64", "Pyrénées-Atlantiques", "Nouvelle-Aquitaine"), ("66", "Pyrénées-Orientales", "Occitanie"), ("83", "Var", "Provence-Alpes-Côte d’Azur"),
    ("84", "Vaucluse", "Provence-Alpes-Côte d’Azur"), ("14", "Calvados", "Normandie"), ("62", "Pas-de-Calais", "Hauts-de-France"),
    ("80", "Somme", "Hauts-de-France"), ("51", "Marne", "Grand Est"), ("68", "Haut-Rhin", "Grand Est"), ("74", "Haute-Savoie", "Auvergne-Rhône-Alpes"),
]


def dep_maker(R, lv):
    n, d, r = R.choice(DEP)
    k = R.random()
    if k < 0.35:
        w = R.sample([x[1] for x in DEP if x[1] != d], 3)
        it = item("Quel département porte le numéro %s ?" % n, d, w, "Le département %s porte le numéro %s." % (d, n))
    elif k < 0.6:
        w = R.sample([x[0] for x in DEP if x[0] != n], 3)
        it = item("Quel est le numéro du département %s ?" % d, n, w, "Le département %s porte le numéro %s." % (d, n))
    else:
        if d == r:
            return None
        w = near(R, sorted({x[0] for x in REG if x[0] != r}), r)
        it = item("Dans quelle région se trouve le département %s (%s) ?" % (d, n), r, w, "Le département %s fait partie de la région %s." % (d, r))
    it["key"] = "/".join(sorted(w))
    return it


def region_maker(R, lv):
    if R.random() < 0.5:
        v, r = R.choice(VILLE)
        pool = sorted({x[0] for x in REG if x[0] != r})
        w = near(R, pool, r)
        return item("Dans quelle région se trouve la ville de %s ?" % v, r, w, "%s se trouve en région %s." % (v, r))
    r, c = R.choice(REG)
    if R.random() < 0.5:
        w = R.sample([x[1] for x in REG if x[1] != c], 3)
        return item("Quel est le chef-lieu de la région %s ?" % r, c, w, "Le chef-lieu de la région %s est %s." % (r, c))
    w = R.sample([x[0] for x in REG if x[0] != r], 3)
    return item("%s est le chef-lieu de quelle région ?" % c, r, w, "%s est le chef-lieu de la région %s." % (c, r))


def voisin_maker(R, lv):
    if R.random() < 0.5:
        a = R.choice(VOISIN)
        w = R.sample(PASVOISIN, 3)
        it = item("Lequel de ces pays a une frontière terrestre avec la France métropolitaine ?", C.cp(a), [C.cp(x) for x in w],
                  "La France métropolitaine a une frontière avec la Belgique, le Luxembourg, l’Allemagne, la Suisse, l’Italie, l’Espagne, Andorre et Monaco.")
    else:
        a = R.choice(PASVOISIN)
        w = R.sample(VOISIN, 3)
        it = item("Lequel de ces pays n’a PAS de frontière terrestre avec la France métropolitaine ?", C.cp(a), [C.cp(x) for x in w],
                  "%s n’a pas de frontière terrestre avec la France ; les trois autres en ont une." % C.cp(a))
    it["key"] = "/".join(sorted(w))
    return it


# ================================================================ 11. Patrimoine et culture
OEUVRE = [
    ("Molière", "Le Malade imaginaire", "l"), ("Victor Hugo", "Les Misérables", "l"), ("Alexandre Dumas", "Les Trois Mousquetaires", "l"),
    ("Jules Verne", "Le Tour du monde en quatre-vingts jours", "l"), ("Antoine de Saint-Exupéry", "Le Petit Prince", "l"), ("Albert Camus", "L’Étranger", "l"),
    ("Gustave Flaubert", "Madame Bovary", "l"), ("Émile Zola", "Germinal", "l"), ("Jean de La Fontaine", "Les Fables", "l"), ("Voltaire", "Candide", "l"),
    ("Simone de Beauvoir", "Le Deuxième Sexe", "l"), ("Honoré de Balzac", "Le Père Goriot", "l"), ("Marcel Proust", "À la recherche du temps perdu", "l"),
    ("Charles Perrault", "Le Petit Chaperon rouge", "l"), ("Claude Monet", "Impression, soleil levant", "a"), ("Auguste Rodin", "Le Penseur", "a"),
    ("Eugène Delacroix", "La Liberté guidant le peuple", "a"), ("Édith Piaf", "La Vie en rose", "a"), ("Charles Trenet", "La Mer", "a"),
]
MONUM = [
    ("la tour Eiffel", "Paris, construite pour l’Exposition universelle de 1889"),
    ("le château de Versailles", "le palais de Louis XIV, près de Paris"),
    ("le Mont-Saint-Michel", "une abbaye sur un îlot, entre la Normandie et la Bretagne"),
    ("l’Arc de triomphe", "le monument où repose le Soldat inconnu, à Paris"),
    ("le Panthéon", "le monument de Paris où reposent de grandes personnalités"),
    ("le pont du Gard", "un aqueduc romain près de Nîmes"),
    ("le château de Chambord", "un château de la Renaissance, dans la vallée de la Loire"),
    ("la cité de Carcassonne", "une ville fortifiée du Moyen Âge, en Occitanie"),
    ("le Louvre", "le grand musée de Paris où l’on voit La Joconde"),
    ("Notre-Dame de Paris", "la cathédrale gothique de l’île de la Cité, rouverte en 2024"),
    ("la grotte de Lascaux", "une grotte ornée de peintures préhistoriques en Dordogne"),
    ("les Invalides", "le monument de Paris où se trouve le tombeau de Napoléon"),
]
SCI = [
    ("Louis Pasteur", "le scientifique qui a mis au point le vaccin contre la rage"),
    ("Marie Curie", "la physicienne et chimiste qui a étudié la radioactivité"),
    ("les frères Lumière", "les inventeurs du cinématographe en 1895"),
    ("Blaise Pascal", "le savant qui a inventé une machine à calculer au XVIIe siècle"),
    ("René Descartes", "le philosophe du « Je pense, donc je suis »"),
    ("Antoine Lavoisier", "le chimiste du « Rien ne se perd, rien ne se crée, tout se transforme »"),
    ("Gustave Eiffel", "l’ingénieur de la tour qui porte son nom"),
    ("Coco Chanel", "la créatrice de mode célèbre pour sa petite robe noire"),
]
EVEN = [
    ("le Tour de France", "une course cycliste qui a lieu chaque année en juillet"),
    ("le Festival de Cannes", "un grand festival de cinéma au printemps"),
    ("Roland-Garros", "un grand tournoi de tennis à Paris"),
    ("la Fête de la musique", "la fête du 21 juin, avec des concerts gratuits partout"),
    ("les Journées européennes du patrimoine", "le week-end de septembre où l’on visite gratuitement des monuments"),
    ("le Festival d’Avignon", "un grand festival de théâtre en juillet"),
]
G_PERS = {
    "un écrivain français": ["Molière", "Victor Hugo", "Émile Zola", "Albert Camus", "Jules Verne", "Gustave Flaubert", "Marcel Proust", "Honoré de Balzac",
                             "Alexandre Dumas", "Jean de La Fontaine", "Simone de Beauvoir", "Annie Ernaux"],
    "un peintre ou un sculpteur français": ["Claude Monet", "Auguste Rodin", "Eugène Delacroix", "Paul Cézanne", "Henri Matisse", "Auguste Renoir",
                                            "Camille Claudel", "Edgar Degas"],
    "un scientifique ou un inventeur français": ["Louis Pasteur", "Marie Curie", "Blaise Pascal", "Antoine Lavoisier", "les frères Lumière", "Louis Braille",
                                                 "René Descartes", "les frères Montgolfier"],
    "un chanteur ou une chanteuse française": ["Édith Piaf", "Charles Aznavour", "Georges Brassens", "Johnny Hallyday", "Charles Trenet", "Barbara", "Serge Gainsbourg"],
}
G_MON = {
    "un monument situé à Paris": ["la tour Eiffel", "l’Arc de triomphe", "le Panthéon", "le Louvre", "Notre-Dame de Paris", "les Invalides",
                                  "le Sacré-Cœur de Montmartre", "le Centre Pompidou"],
    "un monument situé hors de Paris": ["le Mont-Saint-Michel", "le pont du Gard", "le château de Chambord", "la cité de Carcassonne", "la grotte de Lascaux",
                                        "le château de Versailles", "la cathédrale de Strasbourg", "le palais des Papes d’Avignon"],
}
G_CULT = {
    "un élément du patrimoine immatériel de l’UNESCO lié à la France": ["le repas gastronomique des Français", "le savoir-faire de la baguette de pain",
                                                                       "le savoir-faire des couvreurs-zingueurs de Paris", "le fest-noz breton", "l’équitation de tradition française"],
    "un musée situé à Paris": ["le Louvre", "le musée d’Orsay", "le Centre Pompidou", "le musée Rodin", "le musée du quai Branly"],
}
CU_QA = [
    ("Pour quel événement la tour Eiffel a-t-elle été construite ?", "L’Exposition universelle de 1889", ["Les Jeux olympiques de 1924",
     "Le couronnement de Napoléon", "La fin de la Première Guerre mondiale"], "Elle célébrait aussi le centenaire de la Révolution."),
    ("Dans quel musée peut-on voir La Joconde ?", "Au Louvre", ["Au musée d’Orsay", "Au Centre Pompidou", "Au château de Versailles"],
     "Le tableau a été peint par Léonard de Vinci."),
    ("Qui a écrit Les Misérables ?", "Victor Hugo", ["Émile Zola", "Molière", "Jules Verne"], "Le roman a été publié en 1862."),
    ("Qui a écrit Le Petit Prince ?", "Antoine de Saint-Exupéry", ["Albert Camus", "Jules Verne", "Charles Perrault"], "Le livre a été publié en 1943."),
    ("Quel peintre est associé à l’impressionnisme et aux Nymphéas ?", "Claude Monet", ["Eugène Delacroix", "Auguste Rodin", "Henri Matisse"],
     "Le mot « impressionnisme » vient de son tableau Impression, soleil levant."),
    ("Quelle scientifique a reçu deux prix Nobel ?", "Marie Curie", ["Simone Veil", "Olympe de Gouges", "Coco Chanel"], "En physique (1903) puis en chimie (1911)."),
    ("Qui a inventé le vaccin contre la rage ?", "Louis Pasteur", ["Marie Curie", "Antoine Lavoisier", "Blaise Pascal"], "C’était en 1885."),
    ("Quand a lieu la Fête de la musique ?", "Le 21 juin", ["Le 14 juillet", "Le 1er mai", "Le 25 décembre"], "Elle a été créée en 1982."),
    ("Quel repas est inscrit au patrimoine culturel immatériel de l’UNESCO depuis 2010 ?", "Le repas gastronomique des Français",
     ["Le petit-déjeuner anglais", "Le déjeuner au fast-food", "Le goûter des écoliers"], "En 2022, la baguette de pain l’a aussi été."),
    ("Quelle course cycliste fait le tour de la France chaque été ?", "Le Tour de France", ["Roland-Garros", "Les 24 Heures du Mans", "Le marathon de Paris"],
     "Elle a été créée en 1903 et se termine souvent à Paris."),
]
CU_TF = [
    "Les Misérables a été écrit par [Victor Hugo|Émile Zola|Molière|Albert Camus]",
    "La Joconde est exposée [au Louvre|au musée d’Orsay|au Panthéon|au château de Versailles]",
    "la tour Eiffel a été construite pour l’Exposition universelle de [1889|1789|1900|1937]",
    "le vaccin contre la rage a été mis au point par [Louis Pasteur|Marie Curie|Blaise Pascal|Gustave Eiffel]",
    "Le Penseur est une sculpture d’[Auguste Rodin|Claude Monet|Eugène Delacroix|Édith Piaf]",
    "la Fête de la musique a lieu le [21 juin|14 juillet|1er mai|11 novembre]",
    "le cinématographe a été inventé par [les frères Lumière|les frères Montgolfier|Louis Pasteur|Gustave Eiffel]",
    "le Festival de Cannes est consacré [au cinéma|au tennis|à la cuisine|à la musique classique]",
    ("Le Mont-Saint-Michel est une abbaye construite sur un îlot.", "Le Mont-Saint-Michel est un château de la Loire."),
    ("Le pont du Gard est un aqueduc romain.", "Le pont du Gard a été construit par Gustave Eiffel."),
    ("Notre-Dame de Paris a rouvert en 2024 après l’incendie de 2019.", "Notre-Dame de Paris a été entièrement détruite et jamais reconstruite."),
    ("Le Soldat inconnu repose sous l’Arc de triomphe.", "Le Soldat inconnu repose au sommet de la tour Eiffel."),
]


def oeuvre_maker(R, lv):
    a, o, g = R.choice(OEUVRE)
    same = [x for x in OEUVRE if x[2] == g and x[0] != a]
    if R.random() < 0.5:
        w = near(R, [x[0] for x in same], a)
        return item("Qui est l’auteur de l’œuvre « %s » ?" % o, a, w, "« %s » est une œuvre de %s." % (o, a))
    w = near(R, [x[1] for x in same], o)
    return item("Quelle œuvre est de %s ?" % a, "« %s »" % o, ["« %s »" % x for x in w], "« %s » est une œuvre de %s." % (o, a))


UNITS = [
    U("de-la-monarchie-a-la-republique", 8, "De la monarchie à la République : examen civique", "De la monarchie à la République",
      "Questions d’entraînement à l’examen civique sur l’histoire de France, de Charlemagne à la loi de 1905 : rois, Révolution, Empire et République.",
      "1789 : la Révolution française", "Grandes dates et personnages de l’histoire de France jusqu’en 1905 : rois, Lumières, Révolution, Napoléon, Jules Ferry.",
      "L’histoire de France du Moyen Âge à 1905",
      ["Au Moyen Âge et sous l’<b>Ancien Régime</b>, la France est une monarchie. <b>Louis XIV</b> s’installe à Versailles ; les philosophes des <b>Lumières</b> défendent la liberté.",
       "En <b>1789</b>, la <b>Révolution</b> commence (prise de la Bastille, Déclaration des droits). La <b>Ire République</b> est proclamée en 1792 ; <b>Napoléon</b> crée le Code civil.",
       "Au XIXe siècle : abolition de l’<b>esclavage</b> (1848), <b>IIIe République</b> (1870), école de <b>Jules Ferry</b> (1882) et loi de séparation de <b>1905</b>."],
      [("Range : Code civil, prise de la Bastille, édit de Nantes.", ["Édit de Nantes : 1598", "Prise de la Bastille : 1789 ; Code civil : 1804"],
        "Édit de Nantes, prise de la Bastille, Code civil")],
      ["Confondre la prise de la Bastille (1789) et la proclamation de la République (1792).", "Croire que Napoléon a été roi ; il était empereur.",
       "Confondre l’édit de Nantes (1598) et sa révocation (1685)."],
      [("Faut-il connaître toutes les dates ?", "Non, mais les grandes dates (1789, 1792, 1848, 1905…) et leur ordre sont souvent demandées."),
       ("Pourquoi 1905 est-elle importante ?", "La loi du 9 décembre 1905 sépare les Églises et l’État : c’est la base de la laïcité.")],
      dict(qa=[], tf=[], topic="l’histoire de France", w_roman=0, w_count=0),
      [(18, C.first_of(EV1)), (16, C.order3(EV1)), (14, C.when(EV1)), (14, C.between(EV1)),
       (16, C.people(PEOPLE1, "Qui est-ce : %s ?", "Qui était %s ?")), C.pr(TERM1, "Que signifie « %s » ?", "Comment appelle-t-on cela : %s ?", 14)]
      + C.grp(G1, 12, 8)),
    U("la-france-du-xxe-siecle-a-nos-jours", 9, "La France du XXe siècle à nos jours : examen civique", "Du XXe siècle à nos jours",
      "Questions d’entraînement à l’examen civique sur l’histoire de France depuis 1914 : guerres mondiales, Résistance, Ve République et construction européenne.",
      "1944 : la Libération", "Guerres mondiales, Résistance et Vichy, Ve République, décolonisation, Europe et grandes lois depuis 1914.",
      "L’histoire de France depuis 1914",
      ["La <b>Première Guerre mondiale</b> (1914-1918) se termine par l’<b>armistice du 11 novembre</b>. En 1936, le <b>Front populaire</b> crée les congés payés.",
       "Pendant la <b>Seconde Guerre mondiale</b>, le régime de <b>Vichy</b> collabore ; la <b>Résistance</b> et la France libre du <b>général de Gaulle</b> combattent. Paris est libéré en <b>1944</b>.",
       "Depuis 1958, la France vit sous la <b>Ve République</b>. Elle participe à la <b>construction européenne</b> (traité de Rome en 1957, euro en 2002)."],
      [("Lequel est le plus récent : Mai 68, traité de Rome, euro ?", ["Traité de Rome : 1957 ; Mai 68 : 1968", "Euro : 2002"], "L’euro")],
      ["Confondre l’armistice du 11 novembre 1918 et la victoire du 8 mai 1945.", "Croire que le régime de Vichy faisait partie de la Résistance.",
       "Confondre la Sécurité sociale (1945) et les congés payés (1936)."],
      [("Qu’est-ce que l’appel du 18 juin ?", "Le 18 juin 1940, depuis Londres, le général de Gaulle appelle les Français à continuer le combat."),
       ("Pourquoi le 8 mai est-il un jour férié ?", "Il commémore la victoire des Alliés et la fin de la Seconde Guerre mondiale en Europe en 1945.")],
      dict(qa=[], tf=[], topic="l’histoire du XXe siècle", w_roman=0, w_count=0),
      [(18, C.first_of(EV2)), (16, C.order3(EV2)), (14, C.when(EV2)), (14, C.between(EV2)),
       (14, C.people(PEOPLE2, "Qui est-ce : %s ?", "Qui était %s ?")), C.pr(TERM2, "Que signifie « %s » ?", "Comment appelle-t-on cela : %s ?", 14)]
      + C.grp(G2, 12, 8)),
    U("geographie-de-la-france", 10, "Géographie de la France : examen civique", "Géographie de la France",
      "Questions d’entraînement à l’examen civique sur la géographie : régions et villes, outre-mer, pays voisins, fleuves, montagnes et mers.",
      "13 régions en métropole, 5 outre-mer", "Régions et chefs-lieux, grandes villes, territoires d’outre-mer, pays frontaliers, fleuves et massifs montagneux.",
      "La géographie de la France métropolitaine et des outre-mer",
      ["La France métropolitaine (l’<b>Hexagone</b>) compte <b>13 régions</b>. Elle est bordée par la <b>Manche</b>, la <b>mer du Nord</b>, l’<b>océan Atlantique</b> et la <b>Méditerranée</b>.",
       "Grands fleuves : <b>Loire</b> (le plus long), <b>Seine</b> (Paris), <b>Rhône</b> (Lyon), <b>Garonne</b> (Bordeaux). Montagnes : <b>Alpes</b> (mont Blanc), <b>Pyrénées</b>, Massif central.",
       "Les <b>outre-mer</b> : Guadeloupe, Martinique, Guyane, La Réunion et Mayotte, ainsi que d’autres collectivités dans les océans Pacifique et Atlantique."],
      [("Dans quelle région se trouve Montpellier ?", ["Montpellier est dans le sud, au bord de la Méditerranée", "Son chef-lieu régional est Toulouse"], "En Occitanie")],
      ["Croire que la Seine est le plus long fleuve ; c’est la Loire.", "Croire que le Portugal ou les Pays-Bas ont une frontière avec la France.",
       "Placer La Réunion dans les Caraïbes ; elle est dans l’océan Indien."],
      [("Combien y a-t-il de régions ?", "18 : 13 en métropole (dont la Corse) et 5 en outre-mer."),
       ("Quels pays touchent la France métropolitaine ?", "La Belgique, le Luxembourg, l’Allemagne, la Suisse, l’Italie, l’Espagne, Andorre et Monaco.")],
      dict(qa=GE_QA, tf=GE_TF, topic="la géographie de la France", w_roman=3, w_count=1),
      [(30, region_maker), (26, dep_maker), (8, voisin_maker), C.pr(OM, "Où se trouve %s ?", "Quel territoire français se trouve %s ?", 14),
       C.pr(FLEUVE, "Quelles villes traverse %s ?", "Quel cours d’eau traverse %s ?", 10), C.pr(MONT, "Qu’est-ce que %s ?", "De quel massif s’agit-il : %s ?", 10)]
      + C.grp(GEO_G, 10, 6)),
    U("patrimoine-et-culture", 11, "Patrimoine et culture : examen civique", "Patrimoine et culture",
      "Questions d’entraînement à l’examen civique sur la culture française : monuments, écrivains, artistes, scientifiques, fêtes et grands événements.",
      "Du Louvre à la tour Eiffel", "Monuments et musées, grands écrivains et œuvres, artistes, scientifiques, festivals et traditions de la France.",
      "Le patrimoine et la culture de la France",
      ["Grands <b>monuments</b> : tour Eiffel (1889), château de Versailles, Mont-Saint-Michel, Arc de triomphe, Panthéon, Notre-Dame de Paris (rouverte en 2024).",
       "Grands <b>écrivains</b> : Molière, Victor Hugo, Voltaire, Zola, Saint-Exupéry, Camus. <b>Artistes</b> : Monet, Rodin, Delacroix, Édith Piaf.",
       "<b>Scientifiques</b> : Pasteur, Marie Curie, les frères Lumière. Événements : Tour de France, Festival de Cannes, Fête de la musique (21 juin)."],
      [("Qui a écrit Le Petit Prince ?", ["C’est un aviateur et écrivain", "Le livre date de 1943"], "Antoine de Saint-Exupéry")],
      ["Confondre Victor Hugo (Les Misérables) et Émile Zola (Germinal).", "Croire que La Joconde est au musée d’Orsay ; elle est au Louvre.",
       "Confondre le Panthéon (grandes personnalités) et les Invalides (tombeau de Napoléon)."],
      [("Les musées nationaux sont-ils gratuits ?", "Ils sont gratuits pour les moins de 26 ans résidant dans l’Union européenne et, souvent, le premier dimanche de certains mois."),
       ("Pourquoi la culture est-elle à l’examen ?", "Connaître le patrimoine aide à comprendre la société française et à participer à sa vie culturelle.")],
      dict(qa=CU_QA, tf=CU_TF, topic="la culture française", w_roman=3, w_count=1),
      [(26, oeuvre_maker), C.pr(MONUM, "Qu’est-ce que %s ?", "De quel monument s’agit-il : %s ?", 16), C.pr(SCI, "Qui était %s ?", "Qui est-ce : %s ?", 12),
       C.pr(EVEN, "Qu’est-ce que %s ?", "De quel événement s’agit-il : %s ?", 10)]
      + C.grp(G_CULT, 10, 6) + C.grp(G_PERS, 22, 14) + C.grp(G_MON, 16, 10)),
]
