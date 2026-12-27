"""Dessins pour l'informatique (France : technologie et mathématiques au collège, SNT, NSI). Dessins propres (chaîne capteur-programme-actionneur, arborescence, ENT,
Scratch, script, trilatération, image RVB, requête HTTP, encapsulation, états d'un processus, k plus proches voisins, classe, clés d'une base, arbre, liste chaînée, demi-additionneur,
modèle de von Neumann, échange HTTPS, tri fusion) et dessins communs de pics_cs.py / pics_cs_gb.py avec des mots français."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, G3, BLU, PIC as BASE, cv, CV as CB
import pics_cs_gb
GB = pics_cs_gb.PIC
PIC, CV = {}, {}
def again(new, src, title, words, sub=()):
    t, b, p = (BASE.get(src) or GB[src]); assert {x[0] for x in p} == set(words), (src, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[new] = (title, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("poste_fr", "pc", "Un poste informatique", {"mon": ("écran", "affiche les images et les textes"), "tow": ("unité centrale", "contient le processeur et la mémoire"), "key": ("clavier", "sert à saisir du texte"), "mou": ("souris", "transmet les mouvements et les clics"), "spk": ("haut-parleurs", "restituent le son")})
again("interieur_fr", "inside", "À l’intérieur de l’ordinateur", {"mbo": ("carte mère", "relie tous les composants entre eux"), "cpu": ("processeur", "exécute les instructions des programmes"), "ram": ("mémoire vive (RAM)", "garde les programmes en cours et s’efface à l’arrêt"), "gpu": ("carte graphique", "calcule les images à afficher"), "ssd": ("disque SSD", "conserve les fichiers même sans courant"), "psu": ("alimentation", "transforme le courant de la prise pour les composants")}, [("1 TB", "1 To")])
again("box_fr", "homenet", "Le réseau de la maison", {"cloud": ("Internet", "relie des réseaux du monde entier"), "rou": ("box", "relie le réseau de la maison à Internet"), "wifi": ("Wi-Fi", "transporte les données par ondes radio"), "pho": ("téléphone", "est connecté ici sans fil"), "cab": ("câble Ethernet", "offre une liaison rapide et stable"), "pc": ("ordinateur", "est relié ici par câble"), "pri": ("imprimante", "est partagée par tous les appareils")})
again("navigateur_fr", "browser", "La fenêtre d’un navigateur", {"tab": ("onglet", "garde une page ouverte"), "back": ("bouton Retour", "ramène à la page précédente"), "url": ("barre d’adresse", "affiche l’URL de la page"), "lock": ("cadenas", "indique que l’échange est chiffré, pas que le site est honnête"), "link": ("lien hypertexte", "mène à une autre page d’un clic"), "img": ("image", "est un fichier chargé à part"), "scr": ("barre de défilement", "fait monter ou descendre la page")}, [("www.zoo.org", "www.zoo.example"), ("Our tigers", "Nos tigres"), ("M44,138H121", "M46,138H119")])
again("url_fr", "url", "Les parties d’une URL", {"pro": ("protocole", "indique les règles de l’échange (ici, chiffré)"), "dom": ("nom de domaine", "désigne le serveur"), "pat": ("chemin", "mène à une ressource sur le serveur")}, [("https://www.nasa.gov/mission/apollo.html", "https://www.art.test/salle/lune.html"), ("nasa.gov", "art.test"), ("/mission/apollo.html", "/salle/lune.html")])
again("page_fr", "webpage", "Une page Web et ses balises", {"h1": ("&lt;h1&gt;", "marque le titre principal"), "p": ("&lt;p&gt;", "entoure un paragraphe"), "img": ("&lt;img&gt;", "insère une image"), "ul": ("&lt;ul&gt;", "contient une liste à puces"), "a": ("&lt;a&gt;", "crée un lien")}, [("Penguins", "Manchots"), ("More about seabirds", "Les oiseaux de mer")])
again("hameconnage_fr", "phish", "Un courriel d’hameçonnage", {"sen": ("adresse suspecte", "ne correspond pas à celle de la vraie banque"), "hey": ("formule vague", "convient à des milliers de destinataires"), "urg": ("fausse urgence", "cherche à t’empêcher de réfléchir"), "lin": ("lien piégé", "mène à une copie du site"), "ask": ("demande de secret", "ne vient jamais d’une vraie banque"), "att": ("pièce jointe", "est en réalité un programme")}, [("From: MyBank &lt;help@mybnk-333.biz&gt;", "De : TaBanque &lt;aide@tabnq-33.biz&gt;"), ("Dear customer,", "Cher client,"), ("Act NOW or lose your account!", "URGENT : compte bloqué ce soir !"), ("Click here to log in", "Cliquez ici"), ("Send us your password", "Votre mot de passe ?"), ("bill.pdf.exe", "facture.pdf.exe")])
again("tableur_fr", "sheet", "Une feuille de calcul", {"bar": ("barre de formule", "montre la formule cachée derrière le nombre"), "col": ("lettre de colonne", "donne la première partie de la référence"), "row": ("numéro de ligne", "donne la seconde partie de la référence"), "act": ("cellule active", "affiche le résultat de la formule"), "lab": ("cellule de texte", "explique ce que contient la colonne")}, [("Item", "Objet"), ("Price", "Prix"), ("pens", "stylos"), ("glue", "colle"), ("total", "total")])
again("editeur_fr", "ide", "Un environnement de développement", {"run": ("bouton Exécuter", "lance le programme"), "num": ("numéros de ligne", "aident à retrouver une erreur"), "ed": ("éditeur", "reçoit le code source"), "err": ("marque d’erreur", "signale ici une faute de frappe"), "out": ("console", "affiche ce que print écrit")}, [("Hello!", "Salut !"), ("Bye", "À bientôt"), ("name == ", "nom == "), ("name = ", "nom = ")])
again("fonction_fr", "func", "Une fonction en Python", {"nam": ("nom de la fonction", "dit ce qu’elle calcule"), "par": ("paramètres", "attendent les valeurs données à l’appel"), "bod": ("corps", "ne s’exécute qu’au moment de l’appel"), "ret": ("return", "renvoie le résultat à l’appelant"), "cal": ("appel", "lance la fonction"), "arg": ("arguments", "sont les valeurs réellement transmises")}, [("area(", "aire("), (">area<", ">aire<"), ("(width, height)", "(long, larg)"), ("result = width * height", "a = long * larg"), ("return result", "return a")])
again("couches_fr", "layers", "Les quatre couches de TCP/IP", {"app": ("couche application", "parle le langage du service : HTTP, DNS, SMTP"), "tra": ("couche transport", "numérote et redemande les morceaux perdus : TCP"), "int": ("couche Internet", "achemine d’adresse en adresse : IP"), "lnk": ("couche accès réseau", "fait passer les bits sur un câble ou par radio : Ethernet, Wi-Fi")}, [(">Link<", ">Accès réseau<"), (">send<", ">envoi<"), (">get<", ">arrivée<")])
again("paquet_fr", "packet", "Un paquet de données", {"src": ("adresse source", "permet de répondre à l’expéditeur"), "dst": ("adresse de destination", "est lue par chaque routeur"), "num": ("numéro du paquet", "permet de remettre les morceaux en ordre"), "dat": ("données utiles", "sont un morceau du message"), "chk": ("somme de contrôle", "révèle une erreur de transmission")}, [("from", "de"), (">to<", ">à<"), ("see you", "à demain")])
again("robot_fr", "sensors", "Un robot et ses composants", {"cam": ("caméra", "est un capteur de lumière"), "lamp": ("lampe", "est un actionneur qui éclaire"), "proc": ("microcontrôleur", "lit les capteurs et décide selon le programme"), "whe": ("moteurs des roues", "sont des actionneurs qui déplacent le robot"), "bum": ("capteur de contact", "signale un choc"), "spk": ("haut-parleur", "est un actionneur qui émet un son")})
again("stockage_fr", "storage", "Où garder ses fichiers", {"ssd": ("SSD", "enregistre sans pièce mobile"), "hdd": ("disque dur", "enregistre sur un disque aimanté qui tourne"), "usb": ("clé USB", "se transporte dans la poche, et se perd facilement"), "dvd": ("DVD", "est lu par un laser"), "clo": ("nuage", "est fait de serveurs lointains, joignables par Internet")})
again("organigramme_fr", "flow", "Un organigramme", {"ter": ("début ou fin", "marque les bornes de l’algorithme"), "io": ("entrée ou sortie", "échange avec l’utilisateur"), "pro": ("traitement", "fait un calcul ou une action"), "dec": ("test", "pose une question à réponse oui ou non"), "sub": ("flèche", "montre l’étape suivante")}, [("INPUT age", "lire âge"), ("years = 18 − age", "n = 18 − âge"), ("years &gt; 0?", "n &gt; 0 ?"), (">Yes<", ">Oui<"), (">No<", ">Non<"), (">Start<", ">Début<")])
again("collegenet_fr", "schoolnet", "Le réseau d’un établissement", {"wan": ("accès Internet", "relie l’établissement à l’extérieur"), "rou": ("routeur", "relie le réseau local à Internet"), "srv": ("serveur", "fournit fichiers et services à tous les postes"), "sw": ("commutateur (switch)", "envoie les données au bon appareil du réseau local"), "wap": ("borne Wi-Fi", "connecte les tablettes par radio"), "nic": ("carte réseau", "possède une adresse MAC"), "pc": ("poste client", "demande des services au serveur")})
again("microbit_fr", "microbit", "Une carte programmable", {"led": ("matrice de DEL", "affiche des symboles"), "a": ("bouton A", "est une entrée à gauche"), "b": ("bouton B", "est une entrée à droite"), "usb": ("prise USB", "reçoit le programme"), "pin": ("broche", "relie un capteur ou un moteur extérieur"), "bat": ("prise de la pile", "rend la carte autonome")})
# ---- dessins propres
def box(x, y, w, h, f, t="", z=15, s=2.2, r=6): return R(x, y, w, h, f, s, r) + (T(x + w / 2, y + h / 2 + 1, t, z) if t else "")
def ar(x1, y1, x2, y2, c="#6b7a84", w=3.5):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: "%.1f,%.1f" % (x2 - 11 * math.cos(a + d), y2 - 11 * math.sin(a + d))
    return P("M%s,%sL%s,%sM%sL%s,%sL%s" % (x1, y1, x2, y2, q(.5), x2, y2, q(-.5)), "none", w, c)
def dot(x, y, t, f="#d9e8f7", r=20, z=15): return E(x, y, r, r, f, 2.4) + T(x, y + 1, t, z)
def tb(x, y, w, h, f, t): return R(x, y, w, h, f, 1.8, 0) + T(x + w / 2, y + h / 2 + 1, t, 14)
PIC["scratch_fr"] = ("Un script Scratch", "", [
 ("ev", "bloc événement", "lance le script", P("M60,30q30,-20 60,0h170v30H60Z", "#ffd34d", 2.2) + T(175, 46, "quand le drapeau est cliqué", 14), 318, 42),
 ("va", "initialisation", "donne sa première valeur à la variable", box(60, 60, 230, 30, "#ff9a3d", "mettre score à 0", 14, 2.2, 3), 318, 75),
 ("bo", "boucle", "entoure les blocs à répéter", P("M60,90H290V120H78V188H290V206H60Z", "#ffb84d", 2.2) + T(150, 106, "répéter 5 fois", 14), 34, 150),
 ("co", "corps de la boucle", "est exécuté à chaque tour", box(78, 120, 212, 34, "#6aa9ee", "avancer de 40 pas", 14, 2.2, 3) + box(78, 154, 212, 34, "#ff9a3d", "ajouter 2 à score", 14, 2.2, 3), 320, 154),
 ("fi", "bloc après la boucle", "n’est exécuté qu’une fois", box(60, 206, 230, 28, "#b58ae6", "dire score", 14, 2.2, 3), 318, 220)])
def fo(x, y, t, c="#ffd98a", w=74): return P("M%s,%sh24l6,7h%dv34h-%dZ" % (x, y, w - 30, w), c, 2) + T(x + w / 2, y + 25, t, 13)
def fi(x, y, t): return P("M%s,%sh62l12,11v26h-74Z" % (x, y), "#fff", 2) + T(x + 37, y + 23, t, 11)
PIC["dossiers_fr"] = ("Une arborescence de fichiers", P("M64,52V190M64,84H92M64,136H92M64,190H92M166,84H200M166,136H200M166,136H184V190H200", "none", 3, "#6b7a84"), [
 ("ra", "dossier racine", "contient tous les autres", fo(20, 12, "5e B"), 130, 30),
 ("so", "sous-dossiers", "rangent les fichiers par matière", fo(92, 60, "SVT") + fo(92, 112, "Maths") + fo(92, 166, "Musique"), 200, 40),
 ("fi", "fichiers", "contiennent les données", fi(200, 64, "volcan.odp") + fi(200, 116, "devoir.pdf") + fi(200, 170, "graphe.ods"), 316, 84),
 ("ex", "extension", "indique le type de fichier", HIT(256, 86, 14, 10), 316, 108)])
PIC["chaine_fr"] = ("De la mesure à l’action", ar(112, 90, 132, 90) + ar(230, 90, 250, 90) + P("M302,134V196H58V138", "none", 3.5, "#6b7a84") + ar(58, 150, 58, 134) + T(180, 212, "la situation change, on mesure de nouveau", 13), [
 ("ca", "capteur", "acquiert une information : température, lumière, distance", box(8, 50, 104, 82, "#ffd89a") + T(60, 82, "sonde", 15) + T(60, 104, "17 °C", 16), 60, 34),
 ("tr", "programme", "traite l’information et décide", box(134, 50, 96, 82, "#bfe6cb") + T(182, 82, "si t &lt; 19", 15) + T(182, 104, "alors…", 15), 182, 34),
 ("ac", "actionneur", "agit sur le monde réel", box(252, 50, 100, 82, "#e58a6f") + T(302, 82, "radiateur", 15) + T(302, 104, "allumé", 15), 302, 34)])
PIC["gps_fr"] = ("Trois cercles pour une position", R(6, 6, 348, 228, "#eef4e6", 0, 6) + P("M6,150Q90,130 160,170T354,150V234H6Z", "#cfe3f2", 0), [
 ("s1", "satellite 1", "donne un premier cercle : on est quelque part dessus", E(110, 92, 74, 74, "none", 3, "#3a7fc4") + dot(110, 92, "1", "#a9cdf0", 13, 14), 60, 30),
 ("s2", "satellite 2", "laisse deux points possibles", E(232, 96, 75.9, 75.9, "none", 3, "#d9822b") + dot(232, 96, "2", "#ffd89a", 13, 14), 306, 24),
 ("s3", "satellite 3", "élimine l’un des deux points", E(196, 176, 47.3, 47.3, "none", 3, "#4f9a6d") + dot(196, 176, "3", "#bfe6cb", 13, 14), 292, 206),
 ("po", "position", "est à l’intersection des trois cercles", E(168.5, 137.5, 8, 8, "#c0392b", 2), 122, 192)])
PIC["pixel_fr"] = ("Du pixel au code RVB", P("M112,96L196,40M112,120L196,206", "none", 1.6, "#6b7a84"), [
 ("im", "image", "est une grille de pixels", "".join(R(16 + 24 * i, 48 + 24 * j, 24, 24, c, 1, 0) for j, r in enumerate(("bbbybb", "bbyyyb", "bbbybb", "gggggg", "gggggg", "gggggg")) for i, c in enumerate({"b": "#8ec6ee", "y": "#ffd34d", "g": "#7fc27a"}[c] for c in r)), 88, 30),
 ("px", "pixel", "est le plus petit élément de l’image", R(88, 96, 24, 24, "#ffd34d", 3.4, 0), 88, 212),
 ("r", "composante rouge", "est à fond : 255", box(200, 40, 146, 44, "#f0776a", "R = 255", 17, 2.2, 0), 273, 26),
 ("v", "composante verte", "est forte, mais pas maximale", box(200, 101, 146, 44, "#8fd08a", "V = 211", 17, 2.2, 0), 340, 158),
 ("b", "composante bleue", "est faible : le mélange paraît jaune", box(200, 162, 146, 44, "#8cb4ee", "B = 77", 17, 2.2, 0), 273, 222)])
PIC["http_fr"] = ("Un échange client-serveur", "", [
 ("cl", "client", "est le navigateur : il pose la question", box(8, 60, 78, 100, "#d9e8f7") + T(47, 102, "navi-", 14) + T(47, 120, "gateur", 14), 47, 44),
 ("se", "serveur", "attend les demandes et y répond", box(274, 60, 78, 100, "#ffd89a", "serveur", 14), 313, 44),
 ("rq", "requête", "demande une ressource, avec une méthode (GET ou POST)", ar(92, 84, 266, 84, "#3a7fc4", 4) + T(180, 66, "GET /recettes.html", 14) + HIT(180, 76, 84, 18), 180, 40),
 ("rp", "réponse", "contient un code et, si tout va bien, la page", ar(268, 136, 94, 136, "#4f9a6d", 4) + T(180, 156, "200 OK  +  HTML", 14) + HIT(180, 146, 84, 18), 180, 184)])
PIC["poupees_fr"] = ("L’encapsulation", "", [
 ("tr", "trame Ethernet", "ne vaut que pour un tronçon du trajet", R(8, 40, 344, 160, "#d9d3e8", 2.4, 6) + T(54, 62, "adresses MAC", 12), 60, 216),
 ("ip", "paquet IP", "porte les adresses des deux machines", R(50, 78, 290, 106, "#d9e8f7", 2.4, 6) + T(98, 98, "adresses IP", 12), 330, 216),
 ("tc", "segment TCP", "porte le numéro d’ordre", R(94, 112, 234, 62, "#bfe6cb", 2.4, 6) + T(140, 144, "n° de port", 12), 200, 216),
 ("da", "données HTTP", "sont le contenu utile", box(186, 122, 132, 42, "#ffd89a", "page demandée", 14), 252, 26)])
PIC["etats_fr"] = ("La vie d’un processus", "", [
 ("pr", "prêt", "attend son tour : il ne lui manque que le processeur", dot(70, 80, "prêt", "#d9e8f7", 38, 17), 70, 26),
 ("el", "élu", "est en cours d’exécution", dot(286, 80, "élu", "#bfe6cb", 38, 17), 286, 26),
 ("bl", "bloqué", "attend une ressource ou une entrée", dot(178, 192, "bloqué", "#e58a6f", 38, 16), 268, 212),
 ("or", "élection", "est la décision de l’ordonnanceur", ar(110, 66, 244, 66, "#4f9a6d", 4) + HIT(178, 66, 50, 9), 178, 46),
 ("qu", "fin du quantum", "rend la main sans être bloqué", ar(246, 96, 112, 96, "#d9822b", 4) + HIT(178, 96, 50, 9), 178, 116),
 ("de", "demande de ressource", "fait quitter le processeur", ar(262, 112, 212, 164, "#c0392b", 4) + HIT(238, 138, 14, 16), 306, 150),
 ("li", "ressource obtenue", "remet dans la file d’attente", ar(146, 164, 96, 112, "#3a7fc4", 4) + HIT(120, 138, 14, 16), 58, 150)])
PIC["knn_fr"] = ("Les 3 plus proches voisins", P("M30,16V214H346", "none", 3) + T(330, 226, "poids", 13) + T(60, 14, "taille", 13), [
 ("no", "point à classer", "n’a pas encore de classe", P("M190,104l5,12 13,1 -10,9 3,13 -11,-7 -11,7 3,-13 -10,-9 13,-1Z", "#ffd34d", 2.4), 190, 154),
 ("ce", "voisinage", "contient les k points les plus proches (ici k = 3)", E(190, 122, 52, 52, "none", 3, "#6b7a84"), 190, 186),
 ("bl", "classe bleue", "gagne le vote : 2 voix sur 3", "".join(E(x, y, 9, 9, "#6aa9ee", 2.2) for x, y in ((160, 98), (212, 90), (120, 60), (180, 44), (250, 40))), 296, 40),
 ("or", "classe orange", "n’a qu’une voix ici", "".join(R(x - 8, y - 8, 16, 16, "#f29b38", 2.2, 0) for x, y in ((226, 142), (280, 150), (300, 186), (246, 196), (326, 140))), 300, 116)])
PIC["classe_fr"] = ("Une classe en Python", R(14, 10, 332, 160, "#f7f9fa", 1.6, 6), [
 ("cl", "nom de la classe", "commence par une majuscule", R(24, 18, 160, 26, "#ffd89a", 1.4, 4) + M(32, 32, "class Compte:", 15), 252, 31),
 ("co", "constructeur", "est appelé à la création de l’objet", R(48, 48, 254, 26, "#bfe6cb", 1.4, 4) + M(56, 62, "def __init__(self, s):", 15), 324, 61),
 ("at", "attribut", "garde l’état de l’objet", R(80, 78, 150, 26, "#d9e8f7", 1.4, 4) + M(88, 92, "self.solde = s", 15), 282, 91),
 ("me", "méthode", "agit sur l’objet", R(48, 108, 254, 26, "#d9b8ec", 1.4, 4) + M(56, 122, "def depot(self, x):", 15) + M(88, 150, "self.solde += x", 15), 324, 122),
 ("in", "instance", "est un objet fabriqué à partir de la classe", R(24, 186, 160, 28, "#ffe07a", 1.6, 4) + M(32, 201, "c = Compte(50)", 15), 240, 200)])
PIC["relations_fr"] = ("Deux relations liées", ar(214, 76, 232, 76, "#c0392b", 0) + P("M196,132H214V76H232", "none", 3.6, "#c0392b"), [
 ("li", "nom de la relation", "désigne la table", T(100, 22, "Livre", 17) + T(290, 22, "Auteur", 17) + HIT(100, 22, 30, 11) + HIT(290, 22, 32, 11), 196, 22),
 ("pk", "clé primaire", "identifie une seule ligne", tb(8, 62, 40, 28, "#ffe07a", "1") + tb(8, 90, 40, 28, "#ffe07a", "2") + tb(8, 118, 40, 28, "#ffe07a", "3") + tb(234, 62, 34, 28, "#ffe07a", "7") + tb(234, 90, 34, 28, "#ffe07a", "9"), 46, 164),
 ("fk", "clé étrangère", "reprend une clé primaire d’une autre table", tb(146, 62, 52, 28, "#f4b8a4", "9") + tb(146, 90, 52, 28, "#f4b8a4", "7") + tb(146, 118, 52, 28, "#f4b8a4", "7"), 172, 164),
 ("at", "attributs", "nomment les colonnes", "".join(tb(x, 34, w, 28, "#a9cdf0", t) for x, w, t in ((8, 40, "id"), (48, 98, "titre"), (146, 52, "id_aut"), (234, 34, "id"), (268, 84, "nom"))), 314, 134),
 ("va", "valeurs", "remplissent les lignes", "".join(tb(x, y, w, 28, "#fff", t) for x, y, w, t in ((48, 62, 98, "L’Orage"), (48, 90, 98, "Cap Nord"), (48, 118, 98, "Le Phare"), (268, 62, 84, "Morel"), (268, 90, 84, "Diallo"))), 104, 188)])
PIC["arbre_fr"] = ("Un arbre binaire de recherche", P("M170,38L92,98M170,38L250,98M92,98L50,164M92,98L136,164M250,98L294,164", "none", 3, "#6b7a84"), [
 ("ra", "racine", "est le seul nœud sans père", dot(170, 38, "24", "#ffd89a", 21, 16), 216, 26),
 ("no", "nœuds internes", "ont au moins un fils", dot(92, 98, "11", "#bfe6cb", 21, 16) + dot(250, 98, "35", "#bfe6cb", 21, 16), 172, 98),
 ("fe", "feuilles", "n’ont aucun fils", dot(50, 166, "6", "#d9e8f7", 21, 16) + dot(136, 166, "19", "#d9e8f7", 21, 16) + dot(294, 166, "42", "#d9e8f7", 21, 16), 94, 206),
 ("sa", "sous-arbre droit", "ne contient que des valeurs plus grandes que la racine", R(222, 70, 104, 124, "none", 3, 10).replace("/>", ' stroke-dasharray="7 6"/>') + HIT(328, 132, 8, 60), 274, 212)])
PIC["chainee_fr"] = ("Une liste chaînée", "", [
 ("te", "tête", "est le point d’entrée de la liste", box(8, 22, 60, 30, "#ffe07a", "tête", 15) + ar(38, 52, 38, 92), 104, 36),
 ("va", "valeur", "est la donnée rangée dans le maillon", "".join(box(x, 94, 46, 44, "#bfe6cb", t, 17, 2.2, 0) for x, t in ((12, "12"), (128, "7"), (244, "31"))), 151, 80),
 ("su", "suivant", "mène au maillon d’après", "".join(R(x, 94, 26, 44, "#d9e8f7", 2.2, 0) + ar(x + 13, 116, x + 68, 116) for x in (58, 174)), 100, 156),
 ("fi", "None", "marque la fin de la liste", box(290, 94, 52, 44, "#e58a6f", "None", 14, 2.2, 0), 316, 156)])
PIC["demi_fr"] = ("Un demi-additionneur", P("M40,60H150M40,120H88V84H150M70,60V166H150M88,120V190H150M230,72H300M230,178H300", "none", 3, "#6b7a84") + E(70, 60, 4, 4, K, 0) + E(88, 120, 4, 4, K, 0), [
 ("a", "entrée a", "est le premier bit", box(10, 44, 34, 32, "#ffd89a", "a", 17), 27, 30),
 ("b", "entrée b", "est le second bit", box(10, 104, 34, 32, "#ffd89a", "b", 17), 27, 150),
 ("x", "porte XOR", "calcule le bit de somme", box(150, 44, 80, 56, "#bfe6cb", "XOR", 17), 190, 30),
 ("u", "porte ET", "détecte la retenue", box(150, 150, 80, 56, "#d9e8f7", "ET", 17), 190, 222),
 ("s", "somme s", "vaut 1 si les bits sont différents", box(300, 56, 34, 32, "#ffe07a", "s", 17), 317, 42),
 ("c", "retenue r", "vaut 1 seulement pour 1 + 1", box(300, 162, 34, 32, "#e58a6f", "r", 17), 317, 148)])
PIC["neumann_fr"] = ("Le modèle de von Neumann", P("M150,88H196M150,120H196M173,170V196M250,150V196", "none", 0), [
 ("uc", "unité de contrôle", "lit et décode les instructions", box(24, 52, 122, 38, "#ffd89a", "contrôle", 15), 84, 36),
 ("ua", "unité arithmétique et logique", "calcule et compare", box(24, 100, 122, 38, "#e58a6f", "UAL", 16), 100, 158),
 ("me", "mémoire", "contient à la fois le programme et les données", R(216, 34, 130, 110, "#d9b8ec", 2.4, 4) + "".join(M(281, y, t, 13, K, "middle") for y, t in ((52, "LOAD 8"), (76, "ADD 9"), (100, "8 : 24"), (124, "9 : 18"))), 281, 20),
 ("bu", "bus", "transporte adresses, données et commandes", ar(150, 78, 212, 78, "#d9822b", 5) + ar(212, 112, 150, 112, "#d9822b", 5) + HIT(181, 95, 28, 28), 181, 60),
 ("es", "entrées et sorties", "relient la machine à l’extérieur", box(110, 178, 160, 38, "#d9e8f7", "clavier, écran", 15) + ar(181, 122, 181, 174, "#d9822b", 5), 312, 196)])
PIC["https_fr"] = ("Ouvrir une connexion HTTPS", box(8, 14, 90, 34, "#d9e8f7", "client", 15) + box(262, 14, 90, 34, "#ffd89a", "serveur", 15) + P("M53,48V226M307,48V226", "none", 2.4, "#6b7a84"), [
 ("ce", "certificat", "prouve l’identité du serveur et contient sa clé publique", ar(301, 82, 60, 82, "#d9822b", 4) + HIT(180, 82, 100, 10), 180, 66),
 ("cl", "clé de session chiffrée", "ne peut être lue qu’avec la clé privée du serveur", ar(59, 134, 300, 134, "#c0392b", 4) + HIT(180, 134, 100, 10), 180, 118),
 ("da", "échanges chiffrés", "utilisent la clé commune, bien plus rapide", ar(59, 180, 300, 180, "#4f9a6d", 4) + ar(301, 202, 60, 202, "#4f9a6d", 4) + HIT(180, 191, 100, 18), 180, 164)])
PIC["fusion_fr"] = ("Le tri fusion", "", [
 ("de", "découpe", "coupe la liste en deux jusqu’à des morceaux d’un élément", "".join(tb(108 + 36 * i, 10, 36, 28, "#ffd89a", t) for i, t in enumerate("6 2 8 3".split())) + "".join(tb(x, 56, 36, 28, "#ffd89a", t) for x, t in ((62, "6"), (98, "2"), (226, "8"), (262, "3"))) + ar(140, 40, 104, 54) + ar(220, 40, 256, 54), 312, 24),
 ("un", "listes d’un élément", "sont déjà triées", "".join(tb(x, 102, 36, 28, "#d9e8f7", t) for x, t in ((40, "6"), (120, "2"), (204, "8"), (284, "3"))) + ar(82, 86, 62, 100) + ar(114, 86, 134, 100) + ar(246, 86, 226, 100) + ar(278, 86, 298, 100), 182, 116),
 ("fu", "fusion", "compare les têtes de deux listes triées", "".join(tb(x, 150, 36, 28, "#bfe6cb", t) for x, t in ((62, "2"), (98, "6"), (226, "3"), (262, "8"))) + ar(62, 132, 82, 148) + ar(134, 132, 114, 148) + ar(226, 132, 246, 148) + ar(298, 132, 278, 148), 180, 164),
 ("re", "résultat", "est la liste triée", "".join(tb(108 + 36 * i, 200, 36, 28, "#ffe07a", t) for i, t in enumerate("2 3 6 8".split())) + ar(104, 180, 140, 198) + ar(256, 180, 220, 198), 316, 214)])
def recv(n, x, y, words):
    d = {k: v for k, v in CB[n].items()}; d["x"], d["y"] = x, y; c = [list(q) for q in d["c"]]; assert len(c) == len(words), (n, len(c))
    for q, w in zip(c, words): q[0], q[3] = w
    d["c"] = c; return d
CV["cherche_fr"] = recv("searchgrow", "nombre d’éléments", "comparaisons (pire cas)", [("Bleu : recherche séquentielle. Rouge : dichotomie. Place la boule là où les deux coûtent <b>presque pareil</b>.", "Sur une liste très courte, trier d’abord n’apporte rien."), ("Bleu : recherche séquentielle. Rouge : dichotomie. Place la boule là où la dichotomie <b>fait gagner le plus</b>.", "Doubler la liste double le travail de la recherche séquentielle. Pour la dichotomie, c’est une seule comparaison de plus.")])
CV["cherche_fr"]["h"] = "Compare la hauteur des deux courbes."
CV["tris_fr"] = recv("sortgrow", "nombre d’éléments", "opérations", [("Bleu : tri par sélection. Rouge : tri fusion. Place la boule là où le tri fusion <b>est bien plus rapide</b>.", "Le tri par sélection a un coût quadratique : deux fois plus d’éléments, quatre fois plus de travail."), ("Bleu : tri par sélection. Rouge : tri fusion. Place la boule là où <b>les deux se valent</b>.", "Pour une petite liste, un tri simple suffit.")])
CV["tris_fr"]["h"] = "Où les courbes se touchent-elles presque ? Où s’écartent-elles ?"
CV["passe_fr"] = dict(cv("longueur du mot de passe", "temps pour tout essayer", [[0, 2], [30, 3], [50, 6], [65, 14], [78, 32], [90, 66], [100, 98]], [["Place la boule là où un caractère de plus ne change <b>presque rien</b>.", 0, 45, "Quatre ou cinq caractères : un ordinateur les essaie tous en un instant."], ["Place la boule là où un caractère de plus <b>allonge énormément</b> l’attaque.", 72, 100, "Chaque caractère multiplie le nombre de possibilités : la courbe s’envole."]]), sm=1, h="Où la courbe est-elle plate ? Où est-elle raide ?")
CV["freq_fr"] = dict(cv("nombre de lancers", "écart à la probabilité", [[0, 96], [8, 62], [18, 40], [35, 24], [60, 14], [100, 8]], [["Place la boule là où la fréquence est <b>la plus proche</b> de la probabilité.", 72, 100, "Avec beaucoup de lancers, le hasard se compense : la fréquence se stabilise."], ["Place la boule là où le résultat est <b>le moins fiable</b>.", 0, 16, "Avec dix lancers, on peut très bien n’obtenir aucun 6."]]), sm=1, h="Lis l’axe vertical : un petit écart est une bonne nouvelle.")
CV["vie_fr"] = dict(cv("années d’utilisation", "impact par année d’usage", [[0, 98], [20, 60], [40, 40], [60, 30], [80, 24], [100, 20]], [["Place la boule là où <b>une année de plus</b> fait baisser le plus l’impact annuel.", 0, 26, "La fabrication est payée une seule fois. Au début, chaque année de plus la partage beaucoup mieux."], ["Place la boule là où l’impact annuel est <b>le plus faible</b>.", 78, 100, "Un appareil gardé longtemps répartit sa fabrication sur de nombreuses années."]]), sm=1, h="La pente montre ce que l’on gagne avec une année de plus.")
