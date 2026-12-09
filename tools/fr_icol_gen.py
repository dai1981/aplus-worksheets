# -*- coding: utf-8 -*-
"""France / Informatique au collège (6e–3e) : générateurs de questions en français.
Les scripts Scratch sont écrits en texte (blocs de Scratch 3 en français), les programmes Python sont exécutés (fr_inf_gen)."""
from fractions import Fraction
from fr_inf_gen import sq, code
from fr_sci import nq

FLAG = "quand le drapeau vert est cliqué"


def f(v):
    return str(v).replace("-", "−")


def p(v):
    return f(v) if v >= 0 else "(%s)" % f(v)


def blk(lines):
    return code(lines)


# ------------------------------------------------------------ algorithmes du quotidien
TACHES = [("se brosser les dents", ["mettre du dentifrice sur la brosse", "brosser les dents", "rincer la bouche", "ranger la brosse"]),
          ("préparer un chocolat chaud", ["faire chauffer le lait", "verser le lait dans le bol", "ajouter le chocolat en poudre", "mélanger"]),
          ("envoyer un courriel", ["écrire l’adresse du destinataire", "écrire l’objet", "rédiger le message", "cliquer sur Envoyer"]),
          ("enregistrer un fichier dans un nouveau dossier", ["créer le dossier", "nommer le dossier", "ouvrir le dossier", "y enregistrer le fichier"]),
          ("planter une graine", ["remplir le pot de terre", "faire un trou", "déposer la graine", "arroser"]),
          ("dessiner un carré dans Scratch", ["mettre le stylo en position d’écriture", "avancer de 100 pas", "tourner de 90 degrés", "recommencer encore 3 fois"]),
          ("imprimer un document", ["ouvrir le document", "choisir Fichier puis Imprimer", "vérifier le nombre de copies", "cliquer sur Imprimer"]),
          ("se connecter à l’ENT", ["ouvrir la page de connexion", "saisir l’identifiant", "saisir le mot de passe", "cliquer sur Se connecter"]),
          ("faire une crêpe", ["verser la pâte dans la poêle chaude", "étaler la pâte", "attendre que le dessous dore", "retourner la crêpe"]),
          ("traverser au passage piéton", ["s’arrêter au bord du trottoir", "attendre le feu vert pour les piétons", "regarder à gauche et à droite", "traverser"])]


def ordre(R):
    t, steps = R.choice(TACHES)
    k = R.randrange(4)
    pos = ["la première", "la deuxième", "la troisième", "la dernière"][k]
    return sq("Algorithme pour <b>%s</b>. Quelle est %s étape ?" % (t, pos), steps[k], [s for s in steps if s != steps[k]],
              "L’ordre est : %s." % " → ".join(steps))


# ------------------------------------------------------------ robot sur une grille
DIRS = ["le nord", "l’est", "le sud", "l’ouest"]
DX = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def robot(R):
    d = R.randrange(4)
    cmds = [R.choice(["A", "A", "A", "D", "G"]) for _ in range(R.randint(5, 8))]
    x = y = 0
    dd = d
    for c in cmds:
        if c == "A":
            x, y = x + DX[dd][0], y + DX[dd][1]
        elif c == "D":
            dd = (dd + 1) % 4
        else:
            dd = (dd - 1) % 4
    k = R.randrange(2)
    intro = ("Un robot regarde vers <b>%s</b>. A = avancer d’une case, D = tourner d’un quart de tour à droite, G = tourner d’un quart de tour à gauche. "
             "Il exécute : <b>%s</b>. " % (DIRS[d], " ".join(cmds)))
    if k == 0:
        return sq(intro + "Vers où regarde-t-il à la fin ?", DIRS[dd], [x2 for x2 in DIRS if x2 != DIRS[dd]],
                  "On suit seulement les rotations : %d à droite et %d à gauche ; il regarde vers %s." % (cmds.count("D"), cmds.count("G"), DIRS[dd]))
    n = cmds.count("A")
    return nq(intro + "Combien de cases parcourt-il ?", n, [len(cmds), n + 1, n - 1 if n > 1 else 3, abs(x) + abs(y) if abs(x) + abs(y) != n else n + 2], "",
              "Seules les commandes A font avancer : il y en a %d." % n)


# ------------------------------------------------------------ Scratch : boucles et déplacements
def s_x(R):
    a, n, d, e = R.choice([0, 10, -20, 50, 100, -50]), R.randint(2, 6), R.choice([5, 10, 15, 20, -10]), R.choice([0, 0, 10, -5])
    lines = [FLAG, "mettre x à %s" % f(a), "répéter %d fois" % n, "  ajouter %s à x" % f(d)]
    if e:
        lines.append("ajouter %s à x" % f(e))
    v = a + n * d + e
    return sq("Le lutin exécute ce script :" + blk(lines) + "Que vaut <b>x</b> à la fin ?", f(v),
              [f(a + d + e), f(n * d + e), f(a + n * d) if e else f(a + (n + 1) * d), f(a + n + d + e)],
              "Le bloc de la boucle est exécuté %d fois : %s + %d × %s%s = %s." % (n, f(a), n, p(d), (" + %d" % e) if e > 0 else ((" − %d" % -e) if e else ""), f(v)))


def s_coord(R):
    x, y = R.choice([0, 20, -40, 60, -100]), R.choice([0, 30, -60, 80, -20])
    a, b = R.choice([10, 20, 50, -30]), R.choice([10, 40, -20, -50])
    n = R.randint(2, 4)
    lines = [FLAG, "aller à x : %s y : %s" % (f(x), f(y)), "répéter %d fois" % n, "  ajouter %s à x" % f(a), "ajouter %s à y" % f(b)]
    fx, fy = x + n * a, y + b
    ans = "(%s ; %s)" % (f(fx), f(fy))
    return sq("Le lutin exécute ce script :" + blk(lines) + "Quelles sont ses coordonnées à la fin ?", ans,
              ["(%s ; %s)" % (f(x + a), f(fy)), "(%s ; %s)" % (f(fx), f(y + n * b)), "(%s ; %s)" % (f(fy), f(fx)), "(%s ; %s)" % (f(x + n * a + b), f(y))],
              "x change %d fois de %s : %s + %d × %s = %s. y change une seule fois (hors de la boucle) : %s + %s = %s." % (n, f(a), f(x), n, p(a), f(fx), f(y), p(b), f(fy)))


def s_nested(R):
    n, m = R.randint(2, 5), R.randint(2, 5)
    lines = [FLAG, "répéter %d fois" % n, "  répéter %d fois" % m, "    jouer le son Miaou", "  attendre 1 secondes"]
    k = R.choice(["son", "attendre"])
    v = n * m if k == "son" else n
    return sq("Voici un script :" + blk(lines) + ("Combien de fois le son <b>Miaou</b> est-il joué ?" if k == "son" else "Combien de fois le bloc <b>attendre 1 secondes</b> est-il exécuté ?"),
              str(v), [str(n + m), str(n), str(m), str(n * m + 1)] if k == "son" else [str(n * m), str(m), str(n + 1), "1"],
              "La boucle intérieure est exécutée en entier à chaque tour de la boucle extérieure. %s" % (
                  "%d × %d = %d." % (n, m, v) if k == "son" else "Le bloc attendre est seulement dans la boucle extérieure : %d fois." % n))


FIGS = [(3, 120, "un triangle équilatéral"), (4, 90, "un carré"), (5, 72, "un pentagone régulier"), (6, 60, "un hexagone régulier"), (8, 45, "un octogone régulier"), (10, 36, "un décagone régulier")]


def s_shape(R):
    n, a, fg = R.choice(FIGS)
    L = R.choice([50, 60, 80, 100])
    k = R.randrange(3)
    if k == 0:
        lines = [FLAG, "stylo en position d’écriture", "répéter %d fois" % n, "  avancer de %d pas" % L, "  tourner à droite de %d degrés" % a]
        return sq("Que dessine le lutin ?" + blk(lines), fg, [x for _, _, x in FIGS if x != fg] + ["un cercle"],
                  "Le lutin trace %d côtés et tourne de %d° à chaque fois : %d × %d = 360°. C’est %s." % (n, a, n, a, fg))
    if k == 1:
        return sq("Pour dessiner <b>%s</b>, on répète %d fois : avancer de %d pas, puis tourner à droite de … degrés. Quel angle faut-il ?" % (fg, n, L), str(a),
                  [str(180 - a) if 180 - a != a else "45", "360", str(a // 2) if a != 90 else "60", str(a * 2) if a * 2 <= 180 else "30"],
                  "Le lutin doit faire un tour complet : 360 ÷ %d = %d." % (n, a))
    return nq("Le lutin répète %d fois : avancer de %d pas, tourner à droite de %d degrés. Quelle est la longueur totale du tracé, en pas ?" % (n, L, a), n * L,
              [L, n + L, (n - 1) * L, n * L * 2], "", "%d côtés de %d pas : %d × %d = %d pas." % (n, L, n, L, n * L))


# ------------------------------------------------------------ variables et conditions
VARS = ["score", "compteur", "pièces", "vies"]


def s_var(R):
    a, n, d = R.choice([0, 0, 5, 10, 100]), R.randint(2, 8), R.choice([1, 2, 3, 5, 10, -1, -5])
    name = R.choice(VARS)
    lines = [FLAG, "mettre %s à %d" % (name, a), "répéter %d fois" % n, "  ajouter %s à %s" % (f(d), name)]
    v = a + n * d
    return sq("Voici un script :" + blk(lines) + "Que vaut la variable <b>%s</b> à la fin ?" % name, f(v),
              [f(a + d), f(n * d) if a else f(v + d), f(a + n + d), f(a * n * d if a else d)],
              "Au départ %s = %d. La boucle ajoute %s, %d fois : %d + %d × %s = %s." % (name, a, f(d), n, a, n, p(d), f(v)))


def s_if(R):
    v, k = R.randint(1, 30), R.randint(5, 25)
    op = R.choice([">", "<", "="])
    if op == "=" and R.random() < 0.6:
        v = k
    ok = {">": v > k, "<": v < k, "=": v == k}[op]
    yes, no = R.choice([("Bravo !", "Essaie encore"), ("Gagné !", "Perdu"), ("Grand nombre", "Petit nombre"), ("Oui", "Non")])
    lines = [FLAG, "mettre nombre à %d" % v, "si nombre %s %d alors" % (op, k), "  dire %s" % yes, "sinon", "  dire %s" % no]
    a = yes if ok else no
    return sq("Que dit le lutin ?" + blk(lines), a, [no if ok else yes, "rien", "les deux messages"],
              "nombre = %d ; la condition « %d %s %d » est %s, donc c’est la branche « %s » qui s’exécute." % (v, v, op, k, "vraie" if ok else "fausse", "si" if ok else "sinon"))


def s_logic(R):
    a, b = R.randint(0, 20), R.randint(0, 20)
    k1, k2 = R.randint(5, 15), R.randint(5, 15)
    op = R.choice(["et", "ou"])
    c1, c2 = a > k1, b < k2
    neg = R.random() < 0.3
    v = (c1 and c2) if op == "et" else (c1 or c2)
    cond = "(a > %d) %s (b < %d)" % (k1, op, k2)
    if neg:
        cond = "non (%s)" % cond
        v = not v
    lines = [FLAG, "mettre a à %d" % a, "mettre b à %d" % b, "si %s alors" % cond, "  dire Oui", "sinon", "  dire Non"]
    ans = "Oui" if v else "Non"
    e = "a > %d est %s, b < %d est %s. Avec « %s »%s, la condition est %s." % (
        k1, "vrai" if c1 else "faux", k2, "vrai" if c2 else "faux", op, " puis non" if neg else "", "vraie" if v else "fausse")
    return sq("Que dit le lutin ?" + blk(lines), ans, ["Non" if v else "Oui", "rien", "Oui puis Non"], e)


def s_until(R):
    a, d = R.choice([0, 1, 2, 5]), R.choice([2, 3, 5, 10])
    k = R.choice([10, 12, 15, 20, 25, 30])
    lines = [FLAG, "mettre n à %d" % a, "répéter jusqu’à n > %d" % k, "  ajouter %d à n" % d]
    n, t = a, 0
    while not n > k:
        n += d
        t += 1
    if R.random() < 0.5:
        return sq("Voici un script :" + blk(lines) + "Que vaut <b>n</b> à la fin ?", str(n), [str(k), str(n - d), str(n + d), str(k + 1) if k + 1 != n else str(k + 2)],
                  "La boucle s’arrête dès que n > %d : n vaut alors %d." % (k, n))
    return nq("Voici un script :" + blk(lines) + "Combien de fois le bloc « ajouter %d à n » est-il exécuté ?" % d, t, [t + 1, t - 1 if t > 1 else t + 2, k // d, (k - a) // d if (k - a) // d != t else t + 3], "",
              "n passe de %d à %d par pas de %d : %d tours." % (a, n, d, t))


def s_list(R):
    xs = R.sample([3, 5, 7, 8, 12, 15, 20, 4, 9], 4)
    k = R.randrange(4)
    lines = [FLAG, "supprimer tous les éléments de la liste notes"] + ["ajouter %d à notes" % x for x in xs]
    if k == 0:
        i = R.randint(1, 4)
        return sq("Voici un script :" + blk(lines) + "Que vaut <b>élément %d de notes</b> ?" % i, str(xs[i - 1]),
                  [str(x) for x in xs if x != xs[i - 1]], "Les éléments sont numérotés à partir de 1 dans Scratch : l’élément %d est %d." % (i, xs[i - 1]))
    if k == 1:
        lines.append("ajouter %d à notes" % 10)
        return nq("Voici un script :" + blk(lines) + "Que vaut <b>longueur de notes</b> ?", 5, [4, 6, 10, sum(xs)], "", "On a ajouté 5 éléments à une liste vide.")
    if k == 2:
        lines.append("supprimer l’élément 1 de notes")
        return sq("Voici un script :" + blk(lines) + "Que vaut <b>élément 1 de notes</b> à la fin ?", str(xs[1]), [str(xs[0]), str(xs[2]), str(xs[3])],
                  "Après la suppression du premier élément (%d), c’est %d qui passe en première position." % (xs[0], xs[1]))
    lines += ["mettre total à 0", "mettre i à 1", "répéter longueur de notes fois", "  ajouter élément i de notes à total", "  ajouter 1 à i"]
    s = sum(xs)
    return nq("Voici un script :" + blk(lines) + "Que vaut <b>total</b> à la fin ?", s, [s - xs[-1], max(xs), s + 1, len(xs)], "",
              "La boucle additionne les %d éléments : %s = %d." % (len(xs), " + ".join(map(str, xs)), s))


# ------------------------------------------------------------ programmes de calcul
OPS = [("multiplier par %d", lambda x, k: x * k), ("ajouter %d", lambda x, k: x + k), ("soustraire %d", lambda x, k: x - k)]


def calcul(R):
    x = R.randint(-4, 9)
    steps = []
    v = x
    for _ in range(3):
        i = R.randrange(3)
        k = R.randint(2, 9)
        steps.append((OPS[i][0] % k, i, k))
        v = OPS[i][1](v, k)
    if R.random() < 0.5:
        lines = [FLAG, "demander Choisis un nombre et attendre", "mettre n à réponse"] + \
                ["mettre n à n × %d" % k if i == 0 else ("mettre n à n + %d" % k if i == 1 else "mettre n à n − %d" % k) for _, i, k in steps] + ["dire n"]
        q = "On tape <b>%s</b>. Que dit le lutin ?" % f(x) + blk(lines)
    else:
        q = "Programme de calcul : choisir un nombre ; %s. On choisit <b>%s</b>. Quel résultat obtient-on ?" % (" ; ".join(s for s, _, _ in steps), f(x))
    w = []
    vv = x
    for j, (_, i, k) in enumerate(steps):
        if j == 1:
            w.append(vv)
        vv = OPS[i][1](vv, k)
    w += [v + 1, -v if v else 1, v + steps[-1][2]]
    return nq(q, v, w, "", "On applique les étapes dans l’ordre en partant de %s : le résultat est %s." % (f(x), f(v)), neg=True)


# ------------------------------------------------------------ hasard
def hasard(R):
    m = R.choice([6, 10, 4, 8, 12])
    k = R.randrange(3)
    if k == 0:
        t = R.randint(1, m - 1)
        p = Fraction(m - t, m)
        q = "Dans Scratch, le bloc <b>nombre aléatoire entre 1 et %d</b> donne un nombre entier. Quelle est la probabilité d’obtenir un nombre <b>supérieur à %d</b> ?" % (m, t)
        e = "Les nombres de %d à %d conviennent : %d issues sur %d, soit %s." % (t + 1, m, m - t, m, fr(p))
    elif k == 1:
        p = Fraction(m // 2, m)
        q = "Dans Scratch, le bloc <b>nombre aléatoire entre 1 et %d</b> donne un nombre entier. Quelle est la probabilité d’obtenir un nombre <b>pair</b> ?" % m
        e = "Il y a %d nombres pairs sur %d : %s." % (m // 2, m, fr(p))
    else:
        v = R.randint(1, m)
        p = Fraction(1, m)
        q = "Dans Scratch, le bloc <b>nombre aléatoire entre 1 et %d</b> donne un nombre entier. Quelle est la probabilité d’obtenir <b>%d</b> ?" % (m, v)
        e = "Chacun des %d nombres a la même chance : 1/%d." % (m, m)
    w = [fr(Fraction(1, 2)) if p != Fraction(1, 2) else "1/3", fr(1 - p) if 1 - p != p else "1/4", fr(Fraction(1, m + 1)), fr(min(Fraction(1), p * 2)) if p * 2 <= 1 and p * 2 != p else "2/3"]
    return sq(q, fr(p), w, e)


def fr(p):
    return "%d/%d" % (p.numerator, p.denominator) if p.denominator != 1 else str(p.numerator)


def simulation(R):
    n = R.choice([100, 200, 300, 500, 600, 1000, 1200, 2000])
    c = R.choice([2, 3, 4, 5, 6, 10])
    if n % c:
        return None
    lines = [FLAG, "mettre gagnés à 0", "répéter %d fois" % n, "  si nombre aléatoire entre 1 et %d = 1 alors" % c, "    ajouter 1 à gagnés"]
    v = n // c
    return nq("Ce script simule %d tirages :" % n + blk(lines) + "Environ quelle valeur prend <b>gagnés</b> à la fin ?", v, [n, n // 2 if c != 2 else n // 4, c, n - v], "",
              "La probabilité de tirer 1 est 1/%d, donc on attend environ %d ÷ %d = %d gains." % (c, n, c, v))


# ------------------------------------------------------------ blocs personnalisés
def s_bloc(R):
    n, a, fg = R.choice(FIGS)
    L = R.choice([40, 50, 80])
    lines = ["définir polygone (côtés) (longueur)", "répéter côtés fois", "  avancer de longueur pas", "  tourner à droite de (360 / côtés) degrés", FLAG,
             "stylo en position d’écriture", "polygone %d %d" % (n, L)]
    k = R.randrange(3)
    if k == 0:
        return sq("Voici un bloc personnalisé et son appel :" + blk(lines) + "Que dessine le lutin ?", fg, [x for _, _, x in FIGS if x != fg],
                  "Le bloc reçoit côtés = %d : il trace %d côtés et tourne de 360 ÷ %d = %d°." % (n, n, n, a))
    if k == 1:
        return nq("Voici un bloc personnalisé et son appel :" + blk(lines) + "De combien de degrés le lutin tourne-t-il à chaque côté ?", a, [360, n, 180 - a if 180 - a != a else 30, a * 2], "",
                  "360 ÷ %d = %d°." % (n, a))
    return nq("Voici un bloc personnalisé et son appel :" + blk(lines) + "Quelle est la longueur totale du tracé, en pas ?", n * L, [L, n + L, 360, n * L + L], "",
              "%d côtés de %d pas : %d pas." % (n, L, n * L))


# ------------------------------------------------------------ binaire
def binaire(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(5, 31)
        bn = format(n, "b")
        return sq("Comment s’écrit <b>%d</b> en binaire ?" % n, bn, [format(n + 1, "b"), format(n - 1, "b"), bn[::-1] if bn[::-1] != bn else format(n + 2, "b"), format(n * 2, "b")],
                  "%d = %s, donc %s." % (n, " + ".join(str(2 ** i) for i in range(len(bn) - 1, -1, -1) if bn[len(bn) - 1 - i] == "1"), bn))
    if k == 1:
        n = R.randint(5, 63)
        bn = format(n, "b")
        return nq("Quel nombre décimal s’écrit <b>%s</b> en binaire ?" % bn, n, [int(bn[::-1], 2), n + 1, len(bn), n - 1], "",
                  "On additionne les puissances de 2 des chiffres 1 : %d." % n)
    bits = R.choice([2, 3, 4, 5, 6, 8])
    return nq("Combien de valeurs différentes peut-on coder avec <b>%d bits</b> ?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2 if bits ** 2 != 2 ** bits else bits * 3, 2 ** (bits + 1)], "",
              "Chaque bit double le nombre de possibilités : 2 puissance %d = %d." % (bits, 2 ** bits))


def unites(R):
    k = R.randrange(3)
    if k == 0:
        o = R.choice([2, 3, 4, 5, 8, 10])
        return nq("Combien de bits y a-t-il dans <b>%d octets</b> ?" % o, o * 8, [o * 10, o * 4, o + 8, o * 2], "", "1 octet = 8 bits : %d × 8 = %d." % (o, o * 8))
    if k == 1:
        g, m = R.choice([2, 4, 8, 16, 32, 64]), R.choice([4, 8, 16, 32])
        n = g * 1000 // m
        return nq("Une clé USB de <b>%d Go</b> contient des vidéos de <b>%d Mo</b>. Combien de vidéos au maximum ? (1 Go = 1 000 Mo)" % (g, m), n, [g * m, n * 2, g * 100 // m, n // 10], "",
                  "%d Go = %d Mo ; %d ÷ %d = %d." % (g, g * 1000, g * 1000, m, n))
    w, h = R.choice([(10, 10), (20, 10), (100, 50), (40, 30)])
    return nq("Une image en noir et blanc mesure <b>%d × %d pixels</b>, avec 1 bit par pixel. Combien d’octets faut-il ?" % (w, h), w * h // 8, [w * h, w * h * 8, w + h, w * h // 4], "",
              "%d × %d = %d bits ; ÷ 8 = %d octets." % (w, h, w * h, w * h // 8))


# ------------------------------------------------------------ tableur
NOMS = ["Léa", "Hugo", "Jade", "Louis", "Emma", "Nathan", "Inès", "Tom", "Chloé", "Adam"]


def tableur(R):
    n = 4
    names = R.sample(NOMS, n)
    vals = [R.randint(6, 20) for _ in range(n)]
    rows = "".join("<tr><td>%d</td><td>%s</td><td>%d</td></tr>" % (i + 2, a, v) for i, (a, v) in enumerate(zip(names, vals)))
    tab = "<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr><tr><td>1</td><td>Élève</td><td>Note</td></tr>%s</table>" % rows
    k = R.randrange(5)
    if k == 0:
        s = sum(vals)
        return nq(tab + "Que donne la formule <b>=SOMME(B2:B5)</b> ?", s, [s - vals[-1], max(vals), s + vals[0], len(vals)], "", "SOMME additionne B2 à B5 : %s = %d." % (" + ".join(map(str, vals)), s))
    if k == 1:
        m = max(vals)
        return nq(tab + "Que donne la formule <b>=MAX(B2:B5)</b> ?", m, [min(vals), sum(vals), vals[0] if vals[0] != m else vals[1], m + 1], "", "MAX donne la plus grande valeur : %d." % m)
    if k == 2:
        m = min(vals)
        return nq(tab + "Que donne la formule <b>=MIN(B2:B5)</b> ?", m, [max(vals), sum(vals), vals[-1] if vals[-1] != m else vals[0], m - 1], "", "MIN donne la plus petite valeur : %d." % m)
    if k == 3:
        i = R.randint(2, 5)
        return sq(tab + "Quelle est la valeur de la cellule <b>B%d</b> ?" % i, str(vals[i - 2]), [str(v) for v in vals if v != vals[i - 2]] + [names[i - 2]],
                  "B%d est dans la colonne B, à la ligne %d : %d." % (i, i, vals[i - 2]))
    if sum(vals) % 4:
        return None
    m = sum(vals) // 4
    return nq(tab + "Que donne la formule <b>=MOYENNE(B2:B5)</b> ?", m, [sum(vals), m + 1, max(vals), m - 1], "", "MOYENNE : (%s) ÷ 4 = %d." % (" + ".join(map(str, vals)), m))


def recopie(R):
    c, r = R.choice("BCD"), R.randint(2, 5)
    d = R.randint(1, 4)
    ab = R.random() < 0.5
    src = "=%s%d*2" % (c, r) if not ab else "=$%s$%d*2" % (c, r)
    ans = "=%s%d*2" % (c, r + d) if not ab else src
    return sq("La cellule E%d contient <b>%s</b>. On la recopie vers le bas jusqu’à E%d. Quelle formule contient E%d ?" % (r, src, r + d, r + d), ans,
              [src if not ab else "=%s%d*2" % (c, r + d), "=%s%d*%d" % (c, r + d, 2 + d), "=%s%d*2" % (chr(ord(c) + d), r), "=$%s$%d*2" % (c, r + d)],
              "Une référence relative change quand on recopie ; avec des $, elle est absolue et ne change pas.")


# ------------------------------------------------------------ mots de passe
def mdp(R):
    weak = ["123456", "azerty", "motdepasse", "soleil", "julie2012", "football", "000000", "chat"]
    strong = ["Velo#Bleu7-Rivière", "pomme-Train-42-Nuage", "J3m@ng3DesCr3p3s", "4Chats-sur_le-Toit", "Lune*Verte_2031-Pin"]
    s = R.choice(strong)
    w = R.sample(weak, 3)
    return sq("Quel mot de passe est le plus solide ?", s, w, "Un bon mot de passe est long (12 caractères ou plus) et mélange lettres, chiffres et symboles, sans informations personnelles.")
