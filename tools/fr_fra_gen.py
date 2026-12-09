# -*- coding: utf-8 -*-
"""Français : générateurs de questions（R = random.Random）。tous renvoient un item ou None。"""
import re
from fr_sci import it, gq
from ela_common import item_cs
import fr_fra_lex as L

AP = "’"
NB = " "


def g(s):
    return gq(s)


def _pick4(R, a, pool):
    w = sorted({x for x in pool if x != a})
    if len(w) < 3:
        return None
    return R.sample(w, 3)


# ------------------------------------------------------------ alphabet
ABC = "abcdefghijklmnopqrstuvwxyz"
MOTS_CP = ["ami", "arbre", "balle", "bateau", "camion", "chat", "chien", "dent", "école", "fleur", "fusée", "gâteau", "girafe", "hibou",
           "île", "jardin", "journal", "kiwi", "lapin", "lune", "maison", "moto", "nuage", "orange", "ours", "pomme", "poule", "quille",
           "radis", "robot", "sapin", "souris", "table", "tortue", "usine", "vélo", "vache", "wagon", "yaourt", "zèbre", "mouton", "loup",
           "papa", "pirate", "banane", "citron", "lion", "livre", "règle", "tigre", "biche", "bonbon", "canard", "cerise"]


def abc_next(R):
    i = R.randrange(1, 25)
    c = ABC[i]
    if R.random() < 0.5:
        return it("Quelle lettre vient juste après %s dans l’alphabet ?" % g(c), ABC[i + 1], _pick4(R, ABC[i + 1], [ABC[i - 1], ABC[(i + 2) % 26], ABC[(i + 3) % 26], ABC[(i + 5) % 26]]),
                  "Dans l’alphabet, on dit : … %s, %s, %s …" % (ABC[i - 1], c, ABC[i + 1]))
    return it("Quelle lettre vient juste avant %s dans l’alphabet ?" % g(c), ABC[i - 1], _pick4(R, ABC[i - 1], [ABC[i + 1], ABC[i - 2] if i > 1 else "z", ABC[(i + 2) % 26], ABC[(i + 4) % 26]]),
              "Dans l’alphabet, on dit : … %s, %s, %s …" % (ABC[i - 1], c, ABC[i + 1]))


def _key(w):
    t = w.translate(str.maketrans("àâäéèêëîïôöùûüç", "aaaeeeeiioouuuc"))
    return t


def abc_first(R, second=False):
    for _ in range(40):
        ws = R.sample(MOTS_CP, 4)
        if second:
            a = R.choice(ws)[0]
            same = [w for w in MOTS_CP if _key(w)[0] == _key(a)[0]]
            if len(same) < 4:
                continue
            ws = R.sample(same, 4)
        if len({_key(w) for w in ws}) < 4 or (not second and len({_key(w)[0] for w in ws}) < 4):
            continue
        first = min(ws, key=_key)
        st = "Les quatre mots commencent par la même lettre : on regarde la deuxième lettre (et la suivante si besoin)." if second else "On regarde la première lettre de chaque mot."
        return it("Quel mot vient en premier dans l’ordre alphabétique : %s ?" % ", ".join(ws), first, [w for w in ws if w != first], st + " %s vient en premier." % g(first))
    return None


# ------------------------------------------------------------ syllabes, voyelles
SYL = {"vélo": "vé-lo", "lapin": "la-pin", "ballon": "bal-lon", "maison": "mai-son", "chocolat": "cho-co-lat", "éléphant": "é-lé-phant",
       "papillon": "pa-pil-lon", "télévision": "té-lé-vi-sion", "ordinateur": "or-di-na-teur", "chat": "chat", "loup": "loup", "pain": "pain",
       "domino": "do-mi-no", "kangourou": "kan-gou-rou", "crocodile": None, "tapis": "ta-pis", "radis": "ra-dis", "bonbon": "bon-bon",
       "dinosaure": None, "hippopotame": None, "pantalon": "pan-ta-lon", "parapluie": None, "cinéma": "ci-né-ma", "piano": "pi-a-no",
       "robot": "ro-bot", "canard": "ca-nard", "soleil": "so-leil", "lavabo": "la-va-bo", "mouton": "mou-ton", "sapin": "sa-pin",
       "chapeau": "cha-peau", "bateau": "ba-teau", "gâteau": "gâ-teau", "anniversaire": None, "escargot": "es-car-got", "tortue": None,
       "nid": "nid", "riz": "riz", "train": "train", "lit": "lit", "zoo": "zoo", "café": "ca-fé", "bébé": "bé-bé", "abricot": "a-bri-cot",
       "pyjama": "py-ja-ma", "kiwi": "ki-wi", "judo": "ju-do", "camion": "ca-mion", "avion": "a-vion", "cahier": "ca-hier",
       "salami": "sa-la-mi", "tomate": None, "ananas": "a-na-nas", "cacao": "ca-ca-o", "matelas": "ma-te-las", "photo": "pho-to",
       "hélicoptère": None, "trampoline": None, "hamburger": "ham-bur-ger", "panda": "pan-da", "lion": "li-on", "tambour": "tam-bour",
       "oreiller": "o-reil-ler", "épinard": "é-pi-nard", "ours": "ours", "bus": "bus", "four": "four", "fromage": None, "kayak": "ka-yak",
       "pirate": None, "tulipe": None, "carotte": None, "parachute": None, "sac": "sac", "cocorico": "co-co-ri-co", "élastique": None,
       "magicien": "ma-gi-cien", "pingouin": "pin-gouin", "violon": "vi-o-lon", "chameau": "cha-meau", "hibou": "hi-bou", "renard": "re-nard"}
SYL = {k: v for k, v in SYL.items() if v}


def syl_count(R):
    w = R.choice(sorted(SYL))
    n = SYL[w].count("-") + 1
    return it("Combien de syllabes entends-tu dans le mot %s ?" % g(w), str(n), [str(x) for x in range(1, 6) if x != n][:3] if n > 1 else ["2", "3", "4"],
              "On frappe dans les mains à chaque syllabe : %s. Cela fait %d." % (SYL[w], n))


def syl_split(R):
    w = R.choice([k for k, v in SYL.items() if "-" in v])
    s = SYL[w]
    parts = s.split("-")
    bad = set()
    flat = w
    for i in range(1, len(flat)):
        cut = flat[:i] + "-" + flat[i:]
        if cut != s:
            bad.add(cut)
    bad = sorted(bad, key=lambda c: abs(c.index("-") - s.index("-")))[:6]
    if len(bad) < 3:
        return None
    return it("Comment découpe-t-on le mot %s en syllabes ?" % g(w), s, R.sample(bad, 3), "On dit le mot lentement : %s." % " – ".join(parts))


VOYELLES = set("aeiouyàâéèêëîïôùûü")


def voy_count(R):
    w = R.choice(MOTS_CP + sorted(SYL))
    n = sum(1 for c in w if c in VOYELLES)
    v = [c for c in w if c in VOYELLES]
    return it("Combien de voyelles écrites y a-t-il dans le mot %s ?" % g(w), str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0 and x != n][:3],
              "Les voyelles sont a, e, i, o, u, y. Dans %s, on trouve : %s." % (g(w), ", ".join(v)))


def first_letter(R):
    w = R.choice(MOTS_CP)
    a = w[0].translate(str.maketrans("éèêî", "eeei"))
    near = [c for c in ABC if c != a]
    return it("Par quelle lettre commence le mot %s ?" % g(w), a, R.sample(near, 3), "On entend et on écrit d’abord la lettre %s." % a)


# ------------------------------------------------------------ rimes
RIMES = {
    "-on": ["ballon", "bonbon", "mouton", "maison", "avion", "crayon", "savon", "poisson", "camion", "violon", "melon", "cochon"],
    "-o": ["vélo", "piano", "gâteau", "bateau", "château", "chapeau", "oiseau", "seau", "lavabo", "moto", "domino", "robot"],
    "-i": ["souris", "tapis", "lit", "riz", "nid", "fourmi", "ami", "radis", "kiwi", "colibri", "parapluie", "macaroni"],
    "-an": ["enfant", "éléphant", "dent", "serpent", "vent", "gant", "maman", "banc", "volcan", "ruban", "pélican", "toboggan"],
    "-ou": ["loup", "chou", "hibou", "bijou", "genou", "cou", "caillou", "kangourou", "bisou", "trou", "clou", "sou"],
    "-eur": ["fleur", "cœur", "sœur", "docteur", "chanteur", "moteur", "facteur", "peur", "aspirateur", "tracteur", "ordinateur", "couleur"],
    "-in": ["lapin", "sapin", "pain", "main", "train", "bain", "matin", "jardin", "raisin", "requin", "dauphin", "pingouin"],
    "-a": ["chat", "rat", "chocolat", "sofa", "pyjama", "panda", "cinéma", "soldat", "repas", "drap", "lilas", "ananas"],
    "-é": ["bébé", "café", "été", "épée", "clé", "nez", "pied", "fée", "musée", "poupée", "dé", "thé"],
}


def _rime_of(w):
    for k, v in RIMES.items():
        if w in v:
            return k


def rime(R):
    k = R.choice(sorted(RIMES))
    a, b = R.sample(RIMES[k], 2)
    others = [w for kk, v in RIMES.items() if kk != k for w in v]
    w = R.sample(others, 3)
    return it("Quel mot rime avec %s ?" % g(a), b, w, "%s et %s se terminent par le même son (%s)." % (g(a), g(b), k[1:]))


def rime_odd(R):
    k = R.choice(sorted(RIMES))
    ws = R.sample(RIMES[k], 3)
    kk = R.choice([x for x in sorted(RIMES) if x != k])
    a = R.choice(RIMES[kk])
    return it("Quel mot ne rime pas avec les autres : %s ?" % ", ".join(sorted(ws + [a])), a, ws, "%s se terminent par le son %s, mais pas %s." % (", ".join(g(x) for x in ws), k[1:], g(a)))


# ------------------------------------------------------------ noms : genre, nombre
NOMS_M = ["chat", "chien", "ballon", "livre", "jardin", "chapeau", "manteau", "vélo", "gâteau", "arbre", "pull", "cahier", "crayon", "bateau",
          "camion", "oiseau", "lapin", "stylo", "train", "fauteuil", "tableau", "mouton", "piano", "sac"]
NOMS_F = ["robe", "maison", "fleur", "voiture", "table", "chaise", "jupe", "porte", "pomme", "route", "fenêtre", "girafe", "poule",
          "tortue", "trousse", "école", "lampe", "souris", "étoile", "fourchette", "cerise", "chemise", "tasse", "valise"]
PLUR = {"chapeau": "chapeaux", "manteau": "manteaux", "gâteau": "gâteaux", "bateau": "bateaux", "oiseau": "oiseaux", "tableau": "tableaux",
        "souris": "souris", "sac": "sacs"}


def plur(n):
    return PLUR.get(n, n + "s")


def det_un_une(R):
    f = R.random() < 0.5
    n = R.choice(NOMS_F if f else NOMS_M)
    a = "une" if f else "un"
    return it("Quel mot complète le groupe : ___ %s ?" % n, a, ["un" if f else "une", "des", "les"],
              "On dit %s %s : le nom %s est %s et au singulier." % (a, n, g(n), "féminin" if f else "masculin"))


def det_le_la(R):
    f = R.random() < 0.5
    n = R.choice([x for x in (NOMS_F if f else NOMS_M) if x[0] not in "aeiouyéèêh"])
    a = "la" if f else "le"
    return it("Quel mot complète le groupe : ___ %s ?" % n, a, ["la" if not f else "le", "les", "des"],
              "On dit %s %s : le nom %s est %s." % (a, n, g(n), "féminin" if f else "masculin"))


def sing_plur(R):
    f = R.random() < 0.5
    n = R.choice(NOMS_F if f else NOMS_M)
    p = plur(n)
    if p == n:
        return None
    d1 = "une" if f else "un"
    if R.random() < 0.5:
        a = "des " + p
        w = ["des " + n, d1 + " " + p, "les " + n]
        return it("Quel groupe de mots est au pluriel ?", a, [d1 + " " + n, "le " + n if not f else "la " + n, "mon " + n if not f else "ma " + n],
                  "%s : il y en a plusieurs. On met un %s au nom." % (a, "x" if p.endswith("x") else "s"))
    return it("Comment écrit-on au pluriel : %s %s ?" % (d1, n), "des " + p, ["des " + n, d1 + " " + p, "des " + n + ("s" if p.endswith("x") else "x")],
              "Au pluriel : des %s (on ajoute %s)." % (p, "x" if p.endswith("x") else "s"))


FEM = [("un chien", "une chienne"), ("un lion", "une lionne"), ("un acteur", "une actrice"), ("un boulanger", "une boulangère"),
       ("un ami", "une amie"), ("un chanteur", "une chanteuse"), ("un roi", "une reine"), ("un oncle", "une tante"),
       ("un coq", "une poule"), ("un garçon", "une fille"), ("un prince", "une princesse"), ("un directeur", "une directrice"),
       ("un voisin", "une voisine"), ("un cousin", "une cousine"), ("un marchand", "une marchande"), ("un danseur", "une danseuse"),
       ("un vendeur", "une vendeuse"), ("un loup", "une louve"), ("un berger", "une bergère"), ("un fermier", "une fermière"),
       ("un champion", "une championne"), ("un musicien", "une musicienne"), ("un héros", "une héroïne"), ("un sportif", "une sportive"),
       ("un instituteur", "une institutrice"), ("un écolier", "une écolière"), ("un père", "une mère"), ("un frère", "une sœur"),
       ("un neveu", "une nièce"), ("un parrain", "une marraine"), ("un taureau", "une vache"), ("un cerf", "une biche"),
       ("un tigre", "une tigresse"), ("un âne", "une ânesse"), ("un coiffeur", "une coiffeuse"), ("un lecteur", "une lectrice"),
       ("un cuisinier", "une cuisinière"), ("un comte", "une comtesse"), ("un chat", "une chatte"), ("un gardien", "une gardienne")]


def _fem_bad(m):
    b = m[3:]
    st = re.sub(r"(eur|er|ien|on|e)$", "", b)
    c = {b + "e", b + "esse", st + "euse", st + "rice", st + "ienne", b + "ne", st + "ère", b + "te"}
    return sorted("une " + x for x in c)


def fem(R):
    m, f = R.choice(FEM)
    bad = [x for x in _fem_bad(m) if x != f]
    if len(bad) < 3:
        return None
    if R.random() < 0.3:
        return it("Quel est le masculin de %s ?" % g(f), m, R.sample(sorted({"un " + f[4:], "un " + f[4:-1], "un " + f[4:].replace("euse", "eur") + "e", m + "e", "un " + f[4:] + "r"} - {m}), 3),
                  "Le masculin de %s est %s." % (g(f), g(m)))
    return it("Quel est le féminin de %s ?" % g(m), f, R.sample(bad, 3), "Le féminin de %s est %s." % (g(m), g(f)))


PL_NOMS = [("un cheval", "des chevaux", "al"), ("un journal", "des journaux", "al"), ("un animal", "des animaux", "al"), ("un hôpital", "des hôpitaux", "al"),
           ("un canal", "des canaux", "al"), ("un bal", "des bals", "bal"), ("un carnaval", "des carnavals", "bal"), ("un festival", "des festivals", "bal"),
           ("un chacal", "des chacals", "bal"), ("un bateau", "des bateaux", "eau"), ("un gâteau", "des gâteaux", "eau"), ("un oiseau", "des oiseaux", "eau"),
           ("un tuyau", "des tuyaux", "eau"), ("un jeu", "des jeux", "eu"), ("un cheveu", "des cheveux", "eu"), ("un feu", "des feux", "eu"),
           ("un pneu", "des pneus", "pneu"), ("un bleu", "des bleus", "pneu"), ("un bijou", "des bijoux", "ou"), ("un caillou", "des cailloux", "ou"),
           ("un chou", "des choux", "ou"), ("un genou", "des genoux", "ou"), ("un hibou", "des hiboux", "ou"), ("un joujou", "des joujoux", "ou"),
           ("un pou", "des poux", "ou"), ("un clou", "des clous", "ous"), ("un trou", "des trous", "ous"), ("un fou", "des fous", "ous"),
           ("un kangourou", "des kangourous", "ous"), ("un sou", "des sous", "ous"), ("une souris", "des souris", "inv"), ("un nez", "des nez", "inv"),
           ("un prix", "des prix", "inv"), ("une voix", "des voix", "inv"), ("un bras", "des bras", "inv"), ("un pays", "des pays", "inv"),
           ("un travail", "des travaux", "ail"), ("un vitrail", "des vitraux", "ail"), ("un corail", "des coraux", "ail"), ("un rail", "des rails", "ails"),
           ("un éventail", "des éventails", "ails"), ("un détail", "des détails", "ails"), ("un épouvantail", "des épouvantails", "ails")]
PL_RULE = {"al": "Les noms en -al font leur pluriel en -aux.", "bal": "Quelques noms en -al prennent un s : bal, carnaval, festival, chacal, récital, régal.",
           "eau": "Les noms en -eau et -au prennent un x.", "eu": "Les noms en -eu prennent un x.", "pneu": "Exceptions : pneu, bleu, émeu prennent un s.",
           "ou": "Sept noms en -ou prennent un x : bijou, caillou, chou, genou, hibou, joujou, pou.", "ous": "Les noms en -ou prennent un s, sauf les sept noms en -oux.",
           "inv": "Un nom terminé par -s, -x ou -z ne change pas au pluriel.", "ail": "Quelques noms en -ail font -aux : travail, vitrail, corail, émail, bail, soupirail.",
           "ails": "La plupart des noms en -ail prennent un s."}


def pl_nom(R):
    s, p, k = R.choice(PL_NOMS)
    b = s.split()[1]
    cands = {b + "s", b + "x"}
    if b.endswith("al"):
        cands |= {b[:-2] + "aux", b + "es"}
    elif b.endswith("ail"):
        cands |= {b[:-3] + "aux", b + "es"}
    elif b.endswith(("s", "x", "z")):
        cands |= {b + "es", b[:-1] + "x" if not b.endswith("x") else b[:-1] + "s", b + "s"}
    else:
        cands |= {b + "es", b + "xs"}
    w = sorted({"des " + c for c in cands} - {p})
    if len(w) < 3:
        return None
    return it("Quel est le pluriel de %s ?" % g(s), p, R.sample(w, 3), PL_RULE[k] + " " + g(p) + ".")


# ------------------------------------------------------------ accord de l’adjectif
ADJ = {"petit": "petit petite petits petites", "grand": "grand grande grands grandes", "vert": "vert verte verts vertes",
       "noir": "noir noire noirs noires", "joli": "joli jolie jolis jolies", "blanc": "blanc blanche blancs blanches",
       "beau": "beau belle beaux belles", "nouveau": "nouveau nouvelle nouveaux nouvelles", "long": "long longue longs longues",
       "bleu": "bleu bleue bleus bleues", "rond": "rond ronde ronds rondes", "neuf": "neuf neuve neufs neuves",
       "ancien": "ancien ancienne anciens anciennes", "léger": "léger légère légers légères", "gentil": "gentil gentille gentils gentilles",
       "sportif": "sportif sportive sportifs sportives", "fier": "fier fière fiers fières", "cruel": "cruel cruelle cruels cruelles",
       "brun": "brun brune bruns brunes", "chaud": "chaud chaude chauds chaudes", "violet": "violet violette violets violettes",
       "rouge": "rouge rouge rouges rouges", "lourd": "lourd lourde lourds lourdes"}
PRE = {"petit", "grand", "joli", "beau", "nouveau", "long"}
OBJ_M = ["ballon", "livre", "chapeau", "manteau", "vélo", "gâteau", "pull", "cahier", "crayon", "bateau", "camion", "sac", "fauteuil"]
OBJ_F = ["robe", "maison", "voiture", "table", "chaise", "jupe", "porte", "pomme", "lampe", "trousse", "chemise", "tasse", "valise"]
ANI_M = ["chat", "chien", "garçon", "voisin", "lapin", "frère", "élève"]
ANI_F = ["fille", "voisine", "sœur", "tante", "cousine", "girafe", "amie"]
ADJ_OBJ = ["petit", "grand", "vert", "noir", "joli", "blanc", "beau", "nouveau", "long", "bleu", "rond", "neuf", "ancien", "léger", "brun", "chaud", "violet", "lourd"]
ADJ_ANI = ["petit", "grand", "noir", "joli", "beau", "gentil", "sportif", "fier", "cruel", "brun", "blanc"]
PL_ANI = {"élève": "élèves"}


def adj_accord(R):
    ani = R.random() < 0.35
    f = R.random() < 0.5
    pl = R.random() < 0.55
    n = R.choice((ANI_F if f else ANI_M) if ani else (OBJ_F if f else OBJ_M))
    a = R.choice(ADJ_ANI if ani else ADJ_OBJ)
    if ani and a in ("vert", "violet") or (a == "long" and ani) or (a in ("chaud", "lourd", "léger") and n in ("tasse", "lampe")):
        return None
    if n in ("élève", "amie") and a in PRE and not pl:
        return None
    forms = ADJ[a].split()
    k = (1 if f else 0) + (2 if pl else 0)
    ans = forms[k]
    if not pl and not f and a in PRE and n[0] in "aeiouéèh":
        return None
    nn = plur(n) if pl else n
    if n == "fille" and pl:
        nn = "filles"
    det = ("des" if pl and a not in PRE else ("de" if pl else ("une" if f else "un")))
    if pl and a in PRE:
        det = "de"
    if a in PRE:
        q = "%s ___ %s" % (det, nn)
    else:
        q = "%s %s ___" % (det, nn)
    wrong = sorted(set(forms) - {ans})
    if len(wrong) < 3:
        wrong = sorted(set(wrong) | {forms[0] + "es", forms[0] + "s"} - {ans})
    if len(wrong) < 3:
        return None
    gn = ("féminin" if f else "masculin") + " " + ("pluriel" if pl else "singulier")
    return it("Accorde l’adjectif %s : %s" % (g(a), q), ans, R.sample(wrong, 3),
              "Le nom %s est au %s : l’adjectif s’accorde et s’écrit %s." % (g(nn), gn, g(ans)))


# ------------------------------------------------------------ conjugaison
LBL = {"présent": "au présent", "imparfait": "à l’imparfait", "futur": "au futur", "passé simple": "au passé simple",
       "conditionnel présent": "au conditionnel présent", "subjonctif présent": "au subjonctif présent", "passé composé": "au passé composé",
       "plus-que-parfait": "au plus-que-parfait", "futur antérieur": "au futur antérieur", "passé antérieur": "au passé antérieur",
       "conditionnel passé": "au conditionnel passé"}
MODE = {"présent": "l’indicatif", "imparfait": "l’indicatif", "futur": "l’indicatif", "passé simple": "l’indicatif", "passé composé": "l’indicatif",
        "plus-que-parfait": "l’indicatif", "futur antérieur": "l’indicatif", "passé antérieur": "l’indicatif",
        "conditionnel présent": "le conditionnel", "conditionnel passé": "le conditionnel", "subjonctif présent": "le subjonctif"}


def conj(R, verbs, tenses, persons=range(6), spread=True):
    v = R.choice(verbs)
    t = R.choice(tenses)
    p = R.choice(list(persons))
    gd = R.choice("mf")
    right = L.full(v, t, p, gd)
    pr = L.pron(p, gd)
    cands = set()
    for pp in range(6):
        if pp != p:
            f = L.form(v, t, pp, gd)
            cands.add(L.with_pron(pr, f) if t != "subjonctif présent" else None)
    for tt in L.TENSES:
        if tt != t:
            f = L.form(v, tt, p, gd)
            cands.add(L.with_pron(pr, f))
    cands.discard(None)
    cands = sorted(c for c in cands if c != right)
    if t == "subjonctif présent":
        cands = [("qu" + AP + c) if c[0] in "ie" else "que " + c for c in cands]
        cands = [c for c in cands if c != right]
    near = [c for c in cands if c.split()[0] == right.split()[0] or c.split(AP)[0] == right.split(AP)[0]]
    pool = near if len(near) >= 3 else cands
    w = R.sample(pool, 3)
    q = "Conjugue %s %s avec %s :" % (g(v), LBL[t], g(pr))
    return it(q, right, w, "%s %s : %s." % (v[0].upper() + v[1:], LBL[t], right))


def tense_id(R, verbs, tenses):
    v = R.choice(verbs)
    t = R.choice(tenses)
    p = R.choice(range(6))
    s = L.full(v, t, p, R.choice("mf"))
    w = [x for x in tenses if x != t]
    if len(w) < 3:
        w = w + [x for x in ["présent", "imparfait", "futur", "passé composé", "passé simple"] if x not in tenses and x != t]
    return it("À quel temps est conjugué le verbe dans %s ?" % g(s), t, R.sample(w, 3), "%s : verbe %s %s." % (s[0].upper() + s[1:], v, LBL[t]))


def infinitif(R, verbs, tenses):
    v = R.choice(verbs)
    t = R.choice(tenses)
    p = R.choice(range(6))
    s = L.full(v, t, p, R.choice("mf"))
    w = [x for x in verbs if x != v]
    if len(w) < 3:
        return None
    return it("Quel est l’infinitif du verbe dans %s ?" % g(s), v, R.sample(w, 3), "%s : c’est le verbe %s." % (s[0].upper() + s[1:], g(v)))


def groupe(R):
    k = R.choice([1, 2, 3])
    pool = {1: [v for v in L.ER if v != "aller"], 2: L.IR, 3: L.IRREG + ["aller"]}
    a = R.choice(pool[k])
    w = R.sample([v for kk in (1, 2, 3) if kk != k for v in pool[kk]], 3)
    nm = {1: "du 1er groupe", 2: "du 2e groupe", 3: "du 3e groupe"}[k]
    why = {1: "Il se termine par -er (sauf aller).", 2: "Il se termine par -ir et fait -issons avec nous.", 3: "Les verbes du 3e groupe sont tous les autres (et aller)."}[k]
    return it("Quel verbe est %s ?" % nm, a, w, "%s est %s. %s" % (g(a), nm, why))


def imperatif(R, verbs):
    v = R.choice(verbs)
    k = R.choice([0, 1, 2])
    a = L.imperatif(v, k)
    cands = {L.present(v, [1, 3, 4][k]), L.imperatif(v, (k + 1) % 3), L.imperatif(v, (k + 2) % 3), L.futur(v, [1, 3, 4][k]), L.present(v, 1)}
    if L.group(v) == 1:
        cands.add(L.present(v, 1))
    w = sorted(cands - {a})
    if len(w) < 3:
        return None
    who = ["2e personne du singulier (tu)", "1re personne du pluriel (nous)", "2e personne du pluriel (vous)"][k]
    return it("Conjugue %s à l’impératif présent, %s :" % (g(v), who), a, R.sample(w, 3),
              "Impératif, %s : %s !%s" % (who.split(" (")[0], a, " Au 1er groupe, pas de s à la 2e personne du singulier." if L.group(v) == 1 and k == 0 else ""))


# ------------------------------------------------------------ homophones grammaticaux
HOMO = {}


def _homo(key, rows):
    HOMO[key] = rows


OPTS = {"cest": ["c’est", "s’est", "ces", "ses"], "ou": ["ou", "où", "houx", "hou"], "la": ["la", "là", "l’a", "l’as"],
        "ce": ["ce", "se", "ceux", "c’est"], "peu": ["peu", "peut", "peux", "peuvent"], "quand": ["quand", "quant", "qu’en", "camp"],
        "leur": ["leur", "leurs", "l’heure", "leurre"]}


def homo(R, key, opts=None):
    """rows: (phrase avec ___, réponse, explication)。opts: les 4 choix"""
    opts = opts or OPTS[key]
    p, a, e = R.choice(HOMO[key])
    return it("Quel mot complète la phrase : %s" % p, a, [o for o in opts if o != a][:3], e)


def _names(R):
    return R.choice(["Léa", "Hugo", "Inès", "Tom", "Jade", "Malo", "Zoé", "Adam", "Nour", "Louis", "Rose", "Sacha"])


def homo_gen(R, kind):
    """phrases construites（beaucoup de combinaisons）"""
    n = _names(R)
    if kind == "a":
        objs = ["un vélo rouge", "une sœur", "un chat noir", "un nouveau cartable", "une idée", "mal au ventre", "peur du noir", "faim", "un rendez-vous"]
        lieux = ["la piscine", "l’école", "la plage", "Paris", "la boulangerie", "la bibliothèque", "la mer", "la campagne", "Lyon"]
        if R.random() < 0.5:
            o = R.choice(objs)
            return it("Quel mot complète la phrase : %s ___ %s." % (n, o), "a", ["à", "as", "ah"],
                      "On peut dire %s avait %s : c’est le verbe avoir, donc a sans accent." % (n, o))
        l = R.choice(lieux)
        v = R.choice(["va", "court", "part", "pense", "arrive"])
        if v == "pense":
            return None
        return it("Quel mot complète la phrase : %s %s ___ %s." % (n, v, l), "à", ["a", "as", "ah"],
                  "On ne peut pas dire avait : à est une préposition, avec un accent.")
    if kind == "et":
        adj = [("aimable", "drôle"), ("calme", "sage"), ("rapide", "agile"), ("timide", "modeste"), ("honnête", "sympathique"), ("habile", "solide"), ("drôle", "sympathique"), ("sage", "calme")]
        if R.random() < 0.5:
            a, b = R.choice(adj)
            return it("Quel mot complète la phrase : %s est %s ___ %s." % (n, a, b), "et", ["est", "es", "ai"],
                      "On peut dire et puis : et relie deux mots.")
        a, _ = R.choice(adj)
        return it("Quel mot complète la phrase : %s ___ très %s." % (n, a), "est", ["et", "es", "ai"],
                  "On peut dire %s était très %s : c’est le verbe être, donc est." % (n, a))
    if kind == "on":
        acts = ["joue au ballon", "part en vacances", "regarde un film", "mange une glace", "fait du vélo", "lit une histoire", "chante une chanson"]
        acts2 = ["joué au ballon", "fini leurs devoirs", "mangé des crêpes", "gagné le match", "vu un spectacle", "lu un livre", "rangé la classe"]
        if R.random() < 0.5:
            a = R.choice(acts)
            return it("Quel mot complète la phrase : Le mercredi, ___ %s." % a, "on", ["ont", "onts", "om"],
                      "On peut remplacer par il : il %s. C’est le pronom on." % a)
        a = R.choice(acts2)
        s = R.choice(["Les enfants", "Mes cousins", "Les élèves", "Mes amies", "Les joueurs"])
        return it("Quel mot complète la phrase : %s ___ %s." % (s, a), "ont", ["on", "onts", "om"],
                  "On peut dire %s avaient %s : c’est le verbe avoir, donc ont." % (s.lower(), a))
    if kind == "son":
        objs = ["cartable", "vélo", "chien", "frère", "manteau", "livre", "goûter", "ballon", "stylo"]
        if R.random() < 0.5:
            o = R.choice(objs)
            return it("Quel mot complète la phrase : %s range ___ %s." % (n, o), "son", ["sont", "sons", "sonts"],
                      "On peut dire le sien, son %s à lui ou à elle : c’est le déterminant son." % o)
        s = R.choice(["Les fleurs", "Mes chaussures", "Les nuages", "Ses parents", "Les enfants", "Les gâteaux"])
        adj = R.choice(["très belles", "déjà là", "en retard", "dans le jardin", "prêts", "contents"])
        if adj in ("prêts", "contents") and s in ("Les fleurs", "Mes chaussures", "Les nuages"):
            return None
        return it("Quel mot complète la phrase : %s ___ %s." % (s, adj), "sont", ["son", "sons", "sonts"],
                  "On peut dire étaient : c’est le verbe être, donc sont.")
    if kind == "ces":
        if R.random() < 0.5:
            o = R.choice(["jouets", "crayons", "lunettes", "chaussures", "devoirs", "livres", "clés"])
            return it("Quel mot complète la phrase : %s cherche ___ %s : ce sont les siens." % (n, o), "ses", ["ces", "c’est", "s’est"],
                      "Les %s sont à %s (les siens) : ses." % (o, n))
        o = R.choice(["nuages", "oiseaux", "maisons", "arbres", "bateaux", "montagnes"])
        return it("Quel mot complète la phrase : Regarde ___ %s là-bas !" % o, "ces", ["ses", "c’est", "s’est"],
                  "On les montre du doigt : ces %s-là. C’est un déterminant démonstratif." % o)
    return None


def init_homo():
    _homo("cest", [
        ("___ mon meilleur ami.", "c’est", "On peut dire cela est : c’est."),
        ("Il ___ coupé avec un couteau.", "s’est", "Verbe se couper au passé composé : il s’est coupé."),
        ("___ une belle journée.", "c’est", "Cela est une belle journée : c’est."),
        ("Elle ___ levée très tôt.", "s’est", "Verbe se lever : elle s’est levée."),
        ("Le chat ___ caché sous le lit.", "s’est", "Verbe se cacher : il s’est caché."),
        ("___ l’heure de partir.", "c’est", "Cela est l’heure : c’est."),
        ("Mon frère ___ endormi devant la télévision.", "s’est", "Verbe s’endormir : il s’est endormi."),
        ("___ difficile, mais j’y arrive.", "c’est", "Cela est difficile : c’est."),
        ("La voiture ___ arrêtée au feu rouge.", "s’est", "Verbe s’arrêter : elle s’est arrêtée."),
        ("___ ici que nous habitons.", "c’est", "Cela est ici : c’est."),
        ("Il ___ trompé de chemin.", "s’est", "Verbe se tromper : il s’est trompé."),
        ("___ mon tour de jouer.", "c’est", "Cela est mon tour : c’est."),
    ])
    _homo("ou", [
        ("___ habites-tu ?", "où", "Question sur le lieu : où, avec un accent."),
        ("Veux-tu du jus ___ de l’eau ?", "ou", "On peut dire ou bien : ou, sans accent."),
        ("Je ne sais pas ___ j’ai rangé mes clés.", "où", "Il s’agit d’un lieu : où."),
        ("Tu viens lundi ___ mardi ?", "ou", "Ou bien : ou, sans accent."),
        ("La maison ___ je suis né est en Bretagne.", "où", "Où indique un lieu : la maison dans laquelle je suis né."),
        ("Le jour ___ il a neigé, l’école était fermée.", "où", "Où peut aussi indiquer un moment : le jour où."),
        ("Rouge ___ bleu, je ne sais pas choisir.", "ou", "Ou bien : ou, sans accent."),
        ("Par ___ passe-t-on pour aller au stade ?", "où", "Question sur le lieu : où."),
        ("On partira à pied ___ à vélo.", "ou", "Ou bien : ou, sans accent."),
        ("D’___ viens-tu ?", "où", "Question sur le lieu : où."),
    ])
    _homo("la", [
        ("Pose ton sac ___, près de la porte.", "là", "On peut dire ici : là, avec un accent."),
        ("Il a perdu ___ clé de la maison.", "la", "La clé : c’est un déterminant, on peut dire une clé."),
        ("Ta lettre ? Il ___ lue hier.", "l’a", "On peut dire il l’avait lue : l’a (pronom + verbe avoir)."),
        ("Je suis ___ !", "là", "Ici : là, avec un accent."),
        ("Cette chanson, elle ___ apprise par cœur.", "l’a", "Elle l’avait apprise : l’a."),
        ("Ouvre ___ fenêtre, s’il te plaît.", "la", "La fenêtre, une fenêtre : déterminant."),
        ("Cette maison-___ est très ancienne.", "là", "Cette maison-là : là, avec un accent."),
        ("La porte ? Le vent ___ fermée.", "l’a", "Le vent l’avait fermée : l’a."),
        ("___ voiture de mon père est bleue.", "la", "Une voiture : déterminant la."),
        ("Ma sœur ? Je ___ vois demain.", "la", "Je vois ma sœur : la est un pronom devant le verbe vois."),
    ])
    _homo("ce", [
        ("Il ___ lave les mains avant de manger.", "se", "Verbe se laver : se est un pronom devant le verbe."),
        ("___ livre est passionnant.", "ce", "Ce livre-là : déterminant démonstratif."),
        ("Elle ___ promène dans le parc.", "se", "Verbe se promener : se."),
        ("Je n’aime pas ___ film.", "ce", "Ce film-là : ce."),
        ("Les enfants ___ cachent derrière l’arbre.", "se", "Verbe se cacher : se."),
        ("___ matin, il pleut.", "ce", "Ce matin-là : ce."),
        ("Mon chat ___ couche toujours sur le canapé.", "se", "Verbe se coucher : se."),
        ("Regarde ___ gros nuage !", "ce", "Ce nuage-là : ce."),
        ("Il ___ souvient de ses vacances.", "se", "Verbe se souvenir : se."),
        ("___ que tu dis est vrai.", "ce", "Ce que : ce est un pronom démonstratif (cela)."),
    ])
    _homo("peu", [
        ("Il ___ venir demain.", "peut", "On peut dire il pouvait : verbe pouvoir, il peut."),
        ("Je ___ t’aider si tu veux.", "peux", "Verbe pouvoir avec je : je peux."),
        ("Il reste un ___ de gâteau.", "peu", "Un peu = une petite quantité : peu."),
        ("Tu ___ ouvrir la fenêtre ?", "peux", "Verbe pouvoir avec tu : tu peux."),
        ("Elle mange très ___.", "peu", "Peu = pas beaucoup."),
        ("On ___ entrer maintenant.", "peut", "Verbe pouvoir avec on : on peut."),
        ("Attends un ___ !", "peu", "Un peu = un moment."),
        ("Je ne ___ pas dormir.", "peux", "Je pouvais : je peux."),
        ("Ce chien ___ courir très vite.", "peut", "Il pouvait : il peut."),
        ("Il y a ___ d’élèves aujourd’hui.", "peu", "Peu = pas beaucoup."),
    ])
    _homo("quand", [
        ("___ partez-vous en vacances ?", "quand", "Question sur le moment : quand (à quel moment)."),
        ("___ à moi, je reste ici.", "quant", "Quant à = en ce qui concerne."),
        ("Je lis ___ il pleut.", "quand", "Quand = lorsque."),
        ("Je ne sais pas ___ penser.", "qu’en", "Qu’en = que … de cela : je ne sais pas que penser de cela."),
        ("Et toi, ___ dis-tu ?", "qu’en", "Qu’en dis-tu ? = que dis-tu de cela ?"),
        ("___ aux autres, ils arriveront plus tard.", "quant", "Quant aux autres = en ce qui concerne les autres."),
        ("___ il fait beau, nous allons au parc.", "quand", "Quand = lorsque."),
        ("Il ne voyage ___ train.", "qu’en", "Ne … qu’en train = seulement en train."),
        ("Dis-moi ___ tu arrives.", "quand", "À quel moment : quand."),
        ("___ à ton idée, elle me plaît.", "quant", "Quant à = en ce qui concerne."),
    ])
    _homo("leur", [
        ("Je ___ ai donné un bonbon.", "leur", "Leur devant un verbe est un pronom : il ne prend jamais de s."),
        ("Les enfants rangent ___ jouets.", "leurs", "Plusieurs jouets : leurs, avec un s."),
        ("Les oiseaux construisent ___ nid.", "leur", "Un seul nid : leur."),
        ("Nous ___ parlons souvent.", "leur", "Pronom devant le verbe : leur, sans s."),
        ("Mes voisins promènent ___ chiens.", "leurs", "Plusieurs chiens : leurs."),
        ("Les élèves ouvrent ___ cahiers.", "leurs", "Plusieurs cahiers : leurs."),
        ("Le maître ___ explique la leçon.", "leur", "Pronom devant le verbe : leur."),
        ("Les joueurs saluent ___ entraîneur.", "leur", "Un seul entraîneur : leur."),
        ("Mes amis m’ont montré ___ photos.", "leurs", "Plusieurs photos : leurs."),
        ("Tu ___ téléphoneras ce soir.", "leur", "Pronom devant le verbe : leur."),
    ])


init_homo()


# ------------------------------------------------------------ analyse : nature et fonction（corpus annoté）
NAT = {"N": "nom commun", "NP": "nom propre", "V": "verbe", "A": "adjectif", "D": "déterminant", "P": "pronom", "Adv": "adverbe",
       "Pr": "préposition", "CC": "conjonction de coordination", "CS": "conjonction de subordination"}
CORPUS_NAT = [
    "Le/D petit/A chat/N dort/V sur/Pr le/D canapé/N",
    "Léa/NP mange/V une/D pomme/N rouge/A",
    "Mon/D frère/N court/V très/Adv vite/Adv",
    "Nous/P partons/V demain/Adv pour/Pr Marseille/NP",
    "Ce/D chien/N aboie/V mais/CC il/P ne/Adv mord/V pas/Adv",
    "Les/D enfants/N jouent/V dans/Pr la/D cour/N",
    "Elle/P chante/V une/D jolie/A chanson/N",
    "Hugo/NP lit/V un/D livre/N passionnant/A",
    "La/D maîtresse/N explique/V la/D leçon/N calmement/Adv",
    "Il/P pleut/V depuis/Pr ce/D matin/N",
    "Tu/P prends/V ton/D vélo/N ou/CC le/D bus/N",
    "Mes/D parents/N habitent/V à/Pr Lyon/NP",
    "Le/D vent/N souffle/V fort/Adv cette/D nuit/N",
    "Quand/CS il/P fait/V beau/A nous/P sortons/V",
    "Ma/D grand-mère/N prépare/V des/D crêpes/N délicieuses/A",
    "Le/D facteur/N apporte/V une/D lettre/N",
    "Je/P range/V mes/D affaires/N avant/Pr le/D dîner/N",
    "Les/D oiseaux/N volent/V au-dessus/Adv du/D lac/N",
    "Inès/NP et/CC Jade/NP dessinent/V ensemble/Adv",
    "Ce/D gâteau/N est/V vraiment/Adv bon/A",
    "Nous/P irons/V à/Pr la/D mer/N si/CS il/P fait/V chaud/A",
    "Le/D chat/N noir/A attrape/V une/D souris/N grise/A",
    "Vous/P parlez/V trop/Adv fort/Adv",
    "Le/D train/N part/V à/Pr midi/N",
    "Adam/NP regarde/V les/D étoiles/N brillantes/A",
    "Il/P a/V faim/N car/CC il/P n’a/V rien/P mangé/V",
    "Notre/D voisin/N cultive/V des/D tomates/N",
    "La/D neige/N tombe/V doucement/Adv sur/Pr la/D ville/N",
    "Je/P pense/V que/CS tu/P as/V raison/N",
    "Le/D professeur/N corrige/V les/D copies/N",
    "Zoé/NP apprend/V sa/D poésie/N par/Pr cœur/N",
    "Le/D bébé/N sourit/V souvent/Adv",
    "Ils/P marchent/V lentement/Adv vers/Pr la/D forêt/N",
    "Cette/D robe/N bleue/A te/P va/V bien/Adv",
    "Le/D lion/N rugit/V dans/Pr la/D savane/N",
    "Lorsque/CS la/D cloche/N sonne/V les/D élèves/N rentrent/V",
]
FONCT = {"S": "sujet", "COD": "complément d’objet direct", "COI": "complément d’objet indirect", "CC": "complément circonstanciel",
         "AS": "attribut du sujet", "EP": "épithète", "CDN": "complément du nom"}
CORPUS_F = [
    "[Léa|S] mange [une pomme|COD] [dans la cuisine|CC:lieu].",
    "[Le chat|S] dort [sur le canapé|CC:lieu].",
    "[Mon frère|S] parle [à sa voisine|COI].",
    "[Les enfants|S] jouent [au ballon|COI] [dans la cour|CC:lieu].",
    "[Hier|CC:temps], [nous|S] avons vu [un film|COD].",
    "[Ce gâteau|S] est [délicieux|AS].",
    "[Hugo|S] semble [fatigué|AS] [ce matin|CC:temps].",
    "[La maîtresse|S] lit [une histoire|COD] [aux élèves|COS].",
    "[Elle|S] pense [à ses vacances|COI].",
    "[Le vent|S] souffle [fort|CC:manière].",
    "[Mes parents|S] deviennent [impatients|AS].",
    "[Le facteur|S] distribue [le courrier|COD] [chaque matin|CC:temps].",
    "[Les oiseaux|S] chantent [joyeusement|CC:manière].",
    "[Inès|S] ressemble [à sa mère|COI].",
    "[Tu|S] ranges [ta chambre|COD] [avec soin|CC:manière].",
    "[Ce chien|S] obéit [à son maître|COI].",
    "[Le ciel|S] reste [gris|AS] [toute la journée|CC:temps].",
    "[Nous|S] partirons [en Italie|CC:lieu] [cet été|CC:temps].",
    "[Malo|S] répare [son vélo|COD] [dans le garage|CC:lieu].",
    "[Le bébé|S] pleure [à cause du bruit|CC:cause].",
    "[Ma sœur|S] est [infirmière|AS].",
    "[Zoé|S] parle [de son voyage|COI].",
    "[Le boulanger|S] prépare [le pain|COD] [à l’aube|CC:temps].",
    "[Les élèves|S] écoutent [la musique|COD] [en silence|CC:manière].",
    "[Ils|S] sont restés [à la maison|CC:lieu] [à cause de la pluie|CC:cause].",
    "[Adam|S] envoie [une lettre|COD] [à sa grand-mère|COS].",
    "[La tortue|S] avance [lentement|CC:manière].",
    "[Cette histoire|S] paraît [incroyable|AS].",
    "[Je|S] me souviens [de ce voyage|COI].",
    "[Le jardinier|S] arrose [les fleurs|COD] [le soir|CC:temps].",
    "[Les touristes|S] visitent [le château|COD].",
    "[Mon cousin|S] travaille [pour gagner de l’argent|CC:but].",
    "[Rose|S] a peint [un tableau|COD] [avec ses doigts|CC:moyen].",
    "[Les feuilles|S] tombent [en automne|CC:temps].",
    "[Ce garçon|S] deviendra [un grand musicien|AS].",
    "[Ma grand-mère|S] tricote [une écharpe|COD] [pour l’hiver|CC:but].",
    "[Le pêcheur|S] attrape [un poisson|COD] [dans la rivière|CC:lieu].",
    "[Les spectateurs|S] applaudissent [les acteurs|COD] [longuement|CC:manière].",
    "[Ton idée|S] semble [excellente|AS].",
    "[Nous|S] dînons [sur la terrasse|CC:lieu] [en été|CC:temps].",
    "[Louis|S] téléphone [à son oncle|COI] [chaque dimanche|CC:temps].",
    "[Le musée|S] ferme [à dix-huit heures|CC:temps].",
    "[Les fourmis|S] transportent [des graines|COD] [vers leur nid|CC:lieu].",
    "[Mon chien|S] a peur [de l’orage|COI].",
    "[La route|S] devient [glissante|AS] [à cause du verglas|CC:cause].",
    "[Les randonneurs|S] montent [au sommet|CC:lieu] [avec courage|CC:manière].",
    "[Sacha|S] offre [des fleurs|COD] [à sa mère|COS].",
    "[Cet exercice|S] paraît [facile|AS].",
    "[Le capitaine|S] dirige [le navire|COD] [pendant la tempête|CC:temps].",
    "[Les abeilles|S] fabriquent [du miel|COD].",
    "[Mes cousins|S] arrivent [de Bretagne|CC:lieu] [ce soir|CC:temps].",
    "[Le cuisinier|S] goûte [la sauce|COD] [avec une cuillère|CC:moyen].",
    "[Nour|S] rêve [d’un grand voyage|COI].",
    "[Le lac|S] reste [gelé|AS] [tout l’hiver|CC:temps].",
    "[Les élèves|S] se lèvent [en silence|CC:manière].",
    "[Le maire|S] inaugure [la nouvelle école|COD].",
    "[Ma tante|S] habite [près de la gare|CC:lieu].",
    "[Ce film|S] est [trop long|AS].",
    "[Les hirondelles|S] partent [vers l’Afrique|CC:lieu] [à l’automne|CC:temps].",
    "[Le gardien|S] surveille [le parc|COD] [la nuit|CC:temps].",
]
CC_LBL = {"lieu": "le lieu", "temps": "le temps", "manière": "la manière", "cause": "la cause", "but": "le but", "moyen": "le moyen"}


def _toks(s):
    return [t.rsplit("/", 1) for t in s.split()]


def _sent(ws):
    s = " ".join(ws)
    s = s.replace(" ,", ",")
    return s[0].upper() + s[1:] + "."


def nature(R, keep=None):
    s = R.choice(CORPUS_NAT)
    tk = _toks(s)
    ws = [w for w, _ in tk]
    cand = [(w, t) for w, t in tk if ws.count(w) == 1 and (keep is None or t in keep)]
    if not cand:
        return None
    w, t = R.choice(cand)
    a = NAT[t]
    conf = {"N": ["adjectif", "verbe", "nom propre"], "NP": ["nom commun", "pronom", "adjectif"], "V": ["nom commun", "adjectif", "adverbe"],
            "A": ["adverbe", "nom commun", "verbe"], "D": ["pronom", "préposition", "adjectif"], "P": ["déterminant", "nom commun", "adverbe"],
            "Adv": ["adjectif", "préposition", "verbe"], "Pr": ["adverbe", "conjonction de coordination", "déterminant"],
            "CC": ["préposition", "conjonction de subordination", "adverbe"], "CS": ["conjonction de coordination", "préposition", "pronom"]}[t]
    phrase = _sent(ws)
    return it("Dans la phrase %s, quelle est la nature (classe) du mot %s ?" % (g(phrase), g(w)), a, conf, "Classe du mot %s : %s." % (g(w), a))


def verbe_conj(R):
    if R.random() < 0.6:
        s = R.choice(CORPUS_F)
        grp = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
        rest = re.sub(r"\[[^\]]+\]", "|", s).strip(" .")
        vs = [x.strip(" ,.") for x in rest.split("|") if x.strip(" ,.")]
        if len(vs) != 1:
            return None
        phrase = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
        phrase = phrase[0].upper() + phrase[1:]
        others = [a for a, t in grp]
        words = [w for w in re.findall(r"[A-Za-zÀ-ÿ’-]+", phrase) if w not in vs[0].split() and len(w) > 3]
        w = list(dict.fromkeys(others + words))
        if len(w) < 3:
            return None
        return it("Quel est le verbe conjugué dans la phrase %s ?" % g(phrase), vs[0], R.sample(w, 3),
                  "%s change si on change le temps de la phrase : c’est le verbe." % g(vs[0]))
    for _ in range(20):
        s = R.choice(CORPUS_NAT)
        tk = _toks(s)
        vs = [w for w, t in tk if t == "V"]
        if len(vs) != 1:
            continue
        others = [w for w, t in tk if t in ("N", "A", "Adv", "NP")]
        if len(others) < 3:
            continue
        return it("Quel est le verbe conjugué dans la phrase %s ?" % g(_sent([w for w, _ in tk])), vs[0], R.sample(others, 3),
                  "%s change si on change le temps de la phrase : c’est le verbe." % g(vs[0]))
    return None


def sujet(R):
    s = R.choice(CORPUS_F)
    grp = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
    subj = [a for a, t in grp if t == "S"]
    others = [a for a, t in grp if t != "S"]
    if len(others) < 1:
        return None
    phrase = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    phrase = phrase[0].upper() + phrase[1:]
    words = [w for w in re.findall(r"[A-Za-zÀ-ÿ’-]+", phrase) if w.lower() not in subj[0].lower().split()]
    w = others + R.sample(words, max(0, 3 - len(others)))
    w = list(dict.fromkeys(w))[:3]
    if len(w) < 3:
        return None
    return it("Quel est le sujet du verbe dans la phrase %s ?" % g(phrase), subj[0], w,
              "On pose la question : qui est-ce qui … ? La réponse est %s." % g(subj[0]))


def fonction(R, keep=("S", "COD", "COI", "CC", "AS")):
    s = R.choice(CORPUS_F)
    grp = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
    phrase = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    phrase = phrase[0].upper() + phrase[1:]
    cand = [(a, t.split(":")[0]) for a, t in grp if t.split(":")[0] in keep or (t == "COS" and "COI" in keep)]
    if not cand:
        return None
    a, t = R.choice(cand)
    if t == "COS":
        ans = "complément d’objet second"
        pool = ["complément d’objet direct", "complément circonstanciel", "sujet"]
    else:
        ans = FONCT[t]
        pool = [FONCT[k] for k in keep if k != t]
        if len(pool) < 3:
            pool += [x for x in ("complément circonstanciel", "attribut du sujet", "complément d’objet indirect", "sujet") if x != ans and x not in pool]
    exp = {"S": "Il répond à la question qui est-ce qui ?", "COD": "Il répond à la question quoi ? ou qui ? posée après le verbe, sans préposition.",
           "COI": "Il est relié au verbe par une préposition (à, de).", "CC": "On peut le déplacer ou le supprimer.",
           "AS": "Il est relié au sujet par un verbe d’état (être, sembler, paraître, devenir, rester).",
           "COS": "C’est le second complément d’objet, introduit par à, quand le verbe a déjà un COD."}[t]
    return it("Dans la phrase %s, quelle est la fonction du groupe %s ?" % (g(phrase), g(a)), ans, R.sample(pool, 3), "%s est %s. %s" % (g(a), ans, exp))


def cc_type(R):
    rows = [(a, t.split(":")[1], s) for s in CORPUS_F for a, t in re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s) if t.startswith("CC:")]
    a, k, s = R.choice(rows)
    phrase = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    phrase = phrase[0].upper() + phrase[1:]
    ans = CC_LBL[k]
    return it("Dans la phrase %s, quelle information donne le complément circonstanciel %s ?" % (g(phrase), g(a)), ans,
              R.sample([v for kk, v in CC_LBL.items() if kk != k], 3), "%s indique %s." % (g(a), ans))


# ------------------------------------------------------------ voix passive
SUJ = [("le chat", "m"), ("le vent", "m"), ("la maîtresse", "f"), ("le facteur", "m"), ("les enfants", "mp"), ("le jardinier", "m"),
       ("la tempête", "f"), ("les pompiers", "mp"), ("le chien", "m"), ("ma sœur", "f"), ("le public", "m"), ("les élèves", "mp")]
VB = [("attrape", "attrapé", "attrapait"), ("ouvre", "ouvert", "ouvrait"), ("lit", "lu", "lisait"), ("écrit", "écrit", "écrivait"),
      ("répare", "réparé", "réparait"), ("prépare", "préparé", "préparait"), ("détruit", "détruit", "détruisait"), ("range", "rangé", "rangeait"),
      ("admire", "admiré", "admirait"), ("protège", "protégé", "protégeait"), ("arrose", "arrosé", "arrosait"), ("applaudit", "applaudi", "applaudissait")]
OBJ = {"attrape": [("la souris", "f"), ("le ballon", "m")], "ouvre": [("la porte", "f"), ("les fenêtres", "fp")],
       "lit": [("la lettre", "f"), ("les livres", "mp")], "écrit": [("la lettre", "f"), ("le message", "m")],
       "répare": [("le vélo", "m"), ("la voiture", "f")], "prépare": [("le repas", "m"), ("la fête", "f")],
       "détruit": [("la cabane", "f"), ("les arbres", "mp")], "range": [("les jouets", "mp"), ("la classe", "f")],
       "admire": [("le paysage", "m"), ("les étoiles", "fp")], "protège": [("les enfants", "mp"), ("la maison", "f")],
       "arrose": [("les fleurs", "fp"), ("le potager", "m")], "applaudit": [("les acteurs", "mp"), ("la chanteuse", "f")]}
OK_S = {"attrape": ["le chat", "le chien"], "ouvre": ["le vent", "la maîtresse", "le facteur", "ma sœur"], "lit": ["la maîtresse", "ma sœur", "les élèves", "le facteur"],
        "écrit": ["la maîtresse", "ma sœur", "les élèves"], "répare": ["le jardinier", "ma sœur", "les pompiers"], "prépare": ["la maîtresse", "ma sœur", "les enfants"],
        "détruit": ["la tempête", "le vent"], "range": ["les enfants", "les élèves", "ma sœur"], "admire": ["le public", "les enfants", "les élèves"],
        "protège": ["les pompiers", "le chien"], "arrose": ["le jardinier", "ma sœur"], "applaudit": ["le public", "les élèves", "les enfants"]}


def _agr(pp, gg):
    s = pp
    if gg.startswith("f"):
        s += "e"
    if gg.endswith("p") and not s.endswith("s"):
        s += "s"
    return s


def _cap(s):
    return s[0].upper() + s[1:]


def passive(R):
    v, part, imp = R.choice(VB)
    s = R.choice(OK_S[v])
    sg = dict(SUJ)[s]
    o, og = R.choice(OBJ[v])
    pl = og.endswith("p")
    verb = v if not dict(SUJ)[s].endswith("p") else {"attrape": "attrapent", "ouvre": "ouvrent", "lit": "lisent", "écrit": "écrivent", "répare": "réparent",
                                                     "prépare": "préparent", "détruit": "détruisent", "range": "rangent", "admire": "admirent",
                                                     "protège": "protègent", "arrose": "arrosent", "applaudit": "applaudissent"}[v]
    act = "%s %s %s." % (_cap(s), verb, o)
    etre = "sont" if pl else "est"
    par = "par " + s
    right = "%s %s %s %s." % (_cap(o), etre, _agr(part, og), par)
    w = ["%s %s %s %s." % (_cap(o), etre, part if _agr(part, og) != part else part + "s", par),
         "%s %s %s %s." % (_cap(o), "était" if not pl else "étaient", _agr(part, og), par),
         "%s %s %s %s." % (_cap(s), "est" if not sg.endswith("p") else "sont", _agr(part, sg), "par " + o)]
    w = [x for x in w if x != right]
    if len(set(w)) < 3:
        return None
    return it("Quelle phrase est la transformation passive de %s ?" % g(act), right, w,
              "Le COD %s devient sujet, le verbe se met à la voix passive (être au présent + participe accordé) et %s devient complément d’agent." % (g(o), g(s)))


def voix_id(R):
    v, part, imp = R.choice(VB)
    s = R.choice(OK_S[v])
    o, og = R.choice(OBJ[v])
    pl = og.endswith("p")
    if R.random() < 0.5:
        ph = "%s %s %s %s." % (_cap(o), "sont" if pl else "est", _agr(part, og), "par " + s)
        a = "voix passive"
        e = "Le sujet %s subit l’action ; le complément d’agent %s la fait." % (g(o), g("par " + s))
    else:
        ph = "%s %s %s." % (_cap(s), imp if not dict(SUJ)[s].endswith("p") else imp[:-1] + "ent", o)
        a = "voix active"
        e = "Le sujet %s fait l’action." % g(s)
    return it("À quelle voix est la phrase %s ?" % g(ph), a, ["voix passive" if a == "voix active" else "voix active", "voix pronominale", "voix impersonnelle"], e)


# ------------------------------------------------------------ participe passé
PP_ROWS = [("manger", "mangé"), ("écrire", "écrit"), ("prendre", "pris"), ("faire", "fait"), ("cueillir", "cueilli"), ("acheter", "acheté"),
           ("perdre", "perdu"), ("choisir", "choisi"), ("ouvrir", "ouvert"), ("peindre", "peint"), ("lire", "lu"), ("trouver", "trouvé")]
PP_OBJ = {"manger": [("les pommes", "fp"), ("la tarte", "f"), ("les gâteaux", "mp")], "écrire": [("la lettre", "f"), ("les poèmes", "mp"), ("les cartes", "fp")],
          "prendre": [("la photo", "f"), ("les clés", "fp"), ("le train", "m")], "faire": [("la tarte", "f"), ("les exercices", "mp"), ("les crêpes", "fp")],
          "cueillir": [("les fleurs", "fp"), ("les cerises", "fp"), ("le muguet", "m")], "acheter": [("la robe", "f"), ("les livres", "mp"), ("les chaussures", "fp")],
          "perdre": [("la clé", "f"), ("les gants", "mp"), ("les lunettes", "fp")], "choisir": [("la couleur", "f"), ("les jeux", "mp"), ("les places", "fp")],
          "ouvrir": [("la boîte", "f"), ("les fenêtres", "fp"), ("les cadeaux", "mp")], "peindre": [("la porte", "f"), ("les murs", "mp"), ("les volets", "mp")],
          "lire": [("la lettre", "f"), ("les livres", "mp"), ("les histoires", "fp")], "trouver": [("la solution", "f"), ("les champignons", "mp"), ("les réponses", "fp")]}


def pp_avoir(R):
    v, part = R.choice(PP_ROWS)
    o, og = R.choice(PP_OBJ[v])
    n = _names(R)
    forms = sorted({part, _agr(part, "f"), _agr(part, "mp"), _agr(part, "fp")})
    r = R.random()
    if r < 0.45:
        q = "%s que %s a ___ (%s)" % (_cap(o), n, v)
        a = _agr(part, og)
        e = "Avec avoir, le participe s’accorde avec le COD placé avant : que reprend %s (%s). On écrit %s." % (g(o), {"f": "féminin singulier", "fp": "féminin pluriel", "mp": "masculin pluriel", "m": "masculin singulier"}[og], g(a))
    elif r < 0.8:
        q = "%s a ___ (%s) %s." % (n, v, o)
        a = part
        e = "Avec avoir, le COD %s est placé après le verbe : pas d’accord. On écrit %s." % (g(o), g(a))
    else:
        pr = "les a" if og.endswith("p") else "l’a"
        q = "%s ? %s %s ___ (%s)." % (_cap(o), n, pr, v)
        a = _agr(part, og)
        e = "Le pronom COD %s, qui reprend %s, est placé avant le verbe : le participe s’accorde. On écrit %s." % (g("les" if og.endswith("p") else "l’"), g(o), g(a))
    w = [f for f in forms if f != a]
    if len(w) < 3:
        return None
    return it("Complète avec le participe passé : %s" % q, a, w[:3], e)


ETRE_V = [("partir", "parti"), ("arriver", "arrivé"), ("tomber", "tombé"), ("rentrer", "rentré"), ("venir", "venu"), ("sortir", "sorti"),
          ("aller", "allé"), ("rester", "resté"), ("naître", "né"), ("monter", "monté")]
ETRE_S = [("Léa", "f", "est"), ("Hugo", "m", "est"), ("Mes cousines", "fp", "sont"), ("Les garçons", "mp", "sont"), ("Ma tante", "f", "est"),
          ("Nos voisins", "mp", "sont"), ("Les filles", "fp", "sont"), ("Mon oncle", "m", "est"), ("Jade et Rose", "fp", "sont"), ("Tom et Inès", "mp", "sont")]


def pp_etre(R):
    v, part = R.choice(ETRE_V)
    s, sg, aux = R.choice(ETRE_S)
    a = _agr(part, sg)
    forms = sorted({part, _agr(part, "f"), _agr(part, "mp"), _agr(part, "fp")} - {a})
    if len(forms) < 3:
        return None
    return it("Complète avec le participe passé : %s %s ___ (%s)." % (s, aux, v), a, forms,
              "Avec être, le participe s’accorde avec le sujet %s (%s). On écrit %s." % (g(s), {"f": "féminin singulier", "fp": "féminin pluriel", "mp": "masculin pluriel", "m": "masculin singulier"}[sg], g(a)))


# ------------------------------------------------------------ versification : disposition des rimes
RIME_GR = {"our": ["amour", "jour", "toujours", "tour", "retour", "velours", "secours", "détour"],
           "ière": ["lumière", "rivière", "prière", "première", "clairière", "poussière", "chaumière", "paupière"],
           "eur": ["cœur", "douleur", "fleur", "bonheur", "rumeur", "pâleur", "chaleur", "lueur"],
           "ent": ["vent", "souvent", "levant", "enfant", "couchant", "tremblant", "chantant", "printemps"],
           "ée": ["pensée", "rosée", "allée", "fumée", "année", "aimée", "épée", "journée"],
           "ort": ["mort", "port", "sort", "nord", "effort", "remords", "accord", "dort"],
           "ire": ["sourire", "lire", "délire", "navire", "empire", "soupire", "écrire", "rire"],
           "eil": ["soleil", "sommeil", "pareil", "réveil", "vermeil", "éveil", "conseil", "orteil"]}
DISPO = {"ABAB": "rimes croisées", "AABB": "rimes plates (suivies)", "ABBA": "rimes embrassées"}


def dispo_rimes(R):
    pat = R.choice(sorted(DISPO))
    k1, k2 = R.sample(sorted(RIME_GR), 2)
    a = R.sample(RIME_GR[k1], 2)
    b = R.sample(RIME_GR[k2], 2)
    ws = []
    ia = ib = 0
    for c in pat:
        if c == "A":
            ws.append(a[ia]); ia += 1
        else:
            ws.append(b[ib]); ib += 1
    ans = DISPO[pat]
    return it("Un quatrain se termine par les mots %s. Comment sont disposées les rimes ?" % " / ".join(ws), ans,
              [x for x in DISPO.values() if x != ans] + ["pas de rimes"],
              "Le schéma est %s : %s." % (pat, ans))


def syllabe_vers(R):
    rows = [("Le vent qui roule un mot dans la vallée", 10), ("La lune brille au-dessus du clocher", 10),
            ("Le soir tombe doucement sur la plaine", 10), ("Je marche seul le long du chemin gris", 10),
            ("Sous le ciel bleu", 4), ("La mer qui chante", 4),
            ("Le petit bateau dort", 6), ("Dans la nuit sans étoile", 6), ("Un oiseau sur la branche", 6),
            ("Le chat dort près du feu", 6), ("J’entends le vent du soir", 6),
            ("Le jour se lève sur la ville", 8), ("Un rayon passe sur le mur", 8), ("Le vieux moulin tourne sans fin", 8),
            ("Les feuilles tombent dans le parc", 8), ("Il pleut sur les toits de la ville", 8),
            ("Le ciel est par-dessus le toit", 8), ("Mignonne, allons voir si la rose", 8), ("Demain, dès l’aube, à l’heure où blanchit la campagne", 12),
            ("Je fais souvent ce rêve étrange et pénétrant", 12), ("Heureux qui, comme Ulysse, a fait un beau voyage", 12), ("Il pleure dans mon cœur", 6),
            ("Les sanglots longs", 4), ("Ô temps, suspends ton vol", 6), ("Sous le pont Mirabeau coule la Seine", 10), ("La mer, la mer, toujours recommencée", 10),
            ("Un soir, t’en souvient-il ? nous voguions en silence", 12)]
    s, n = R.choice(rows)
    nm = {4: "tétrasyllabe", 6: "hexasyllabe", 8: "octosyllabe", 10: "décasyllabe", 12: "alexandrin"}
    return it("Combien de syllabes compte ce vers : %s ?" % g(s), str(n), [str(x) for x in (n - 2, n + 2, n + 1, n - 1) if x > 0][:3],
              "On compte les syllabes prononcées (le e muet devant une consonne se prononce, il s’élide devant une voyelle ou en fin de vers). Ce vers compte %d syllabes : c’est un %s." % (n, nm[n]))


# ------------------------------------------------------------ CP・CE1 : syllabes, sons, phrases
def syl_first(R):
    w = R.choice([k for k, v in SYL.items() if "-" in v])
    s = SYL[w].split("-")
    a = s[0]
    others = sorted({SYL[k].split("-")[0] for k in SYL if "-" in SYL[k]} - {a})
    if R.random() < 0.5:
        return it("Par quelle syllabe commence le mot %s ?" % g(w), a, R.sample(others, 3), "On entend d’abord %s : %s." % (g(a), " – ".join(s)))
    b = s[-1]
    others = sorted({SYL[k].split("-")[-1] for k in SYL if "-" in SYL[k]} - {b})
    return it("Par quelle syllabe finit le mot %s ?" % g(w), b, R.sample(others, 3), "On entend à la fin %s : %s." % (g(b), " – ".join(s)))


def rime_son(R):
    k = R.choice(sorted(RIMES))
    a = R.choice(RIMES[k])
    others = [w for kk, v in RIMES.items() if kk != k for w in v]
    return it("Quel mot se termine par le son %s ?" % g(k[1:]), a, R.sample(others, 3), "On entend %s à la fin de %s." % (g(k[1:]), g(a)))


def genre_id(R):
    f = R.random() < 0.5
    pool = NOMS_F if f else NOMS_M
    other = NOMS_M if f else NOMS_F
    a = R.choice(pool)
    w = R.sample(other, 3)
    gn = "féminin" if f else "masculin"
    return it("Quel nom est %s ?" % gn, a, w, "On dit %s %s : le nom est %s." % ("une" if f else "un", a, gn))


PHRASES = ["le chat dort sur le lit", "papa prépare le dîner", "il pleut dans le jardin", "Léa joue avec son ballon", "le chien court très vite",
           "nous allons à la piscine", "maman lit une histoire", "les oiseaux chantent le matin", "Tom mange une pomme verte", "la maîtresse ouvre la porte",
           "mon frère fait du vélo", "les enfants rient fort", "le soleil brille ce matin", "Inès dessine une maison", "le bébé dort dans son lit",
           "nous avons un petit lapin", "le train arrive en gare", "Zoé range ses jouets", "la vache mange de l’herbe", "Hugo porte un pull rouge",
           "le loup se cache dans le bois", "les poules picorent le grain", "mon chat aime le lait", "la neige tombe sur la ville", "Malo boit un verre d’eau",
           "le boulanger fait du bon pain", "ma sœur saute à la corde", "le poisson nage dans le bocal", "les feuilles tombent en automne",
           "Rose cueille des fleurs", "le pompier monte à l’échelle", "nous mangeons des crêpes", "le lapin croque une carotte",
           "Adam fait ses devoirs", "la fusée part vers la lune"]
QUEST = ["où est mon cartable", "veux-tu jouer avec moi", "quelle heure est-il", "as-tu faim", "qui a mangé le gâteau", "comment t’appelles-tu",
         "aimes-tu les crêpes", "quand partons-nous", "où habites-tu", "est-ce que tu viens", "pourquoi pleures-tu", "as-tu vu mon chien"]
EXCL = ["quel beau dessin", "attention au chien", "comme il fait chaud", "bravo pour ta course", "quelle belle journée", "au secours",
        "que ce gâteau est bon", "vive les vacances", "quelle surprise", "comme tu as grandi"]


def ponct(R):
    r = R.random()
    if r < 0.45:
        s, a, e = R.choice(PHRASES), ".", "La phrase raconte quelque chose : on met un point."
    elif r < 0.8:
        s, a, e = R.choice(QUEST), "?", "La phrase pose une question : on met un point d’interrogation."
    else:
        s, a, e = R.choice(EXCL), "!", "La phrase exprime un sentiment fort : on met un point d’exclamation."
    return it("Quel signe faut-il à la fin de la phrase : %s ___" % (s[0].upper() + s[1:]), a, [x for x in [".", "?", "!", ","] if x != a], e)


def majuscule(R):
    s = R.choice(PHRASES)
    ok = s[0].upper() + s[1:] + "."
    bad = [s + ".", s[0].upper() + s[1:], s]
    if s.split()[0] in ("Léa", "Tom", "Inès", "Zoé", "Hugo", "Malo"):
        bad = [s.split()[0].lower() + s[len(s.split()[0]):] + ".", s, s + "!"]
    if len({x.strip() for x in [ok] + bad}) < 4:
        return None
    return item_cs("Quelle phrase est bien écrite ?", ok, bad, "Une phrase commence par une majuscule et se termine par un point : %s" % ok)


def ordre_mots(R):
    s = R.choice(PHRASES)
    ws = s.split()
    if len(ws) < 4:
        return None
    ok = s[0].upper() + s[1:] + "."
    bad = set()
    for _ in range(30):
        x = ws[:]
        R.shuffle(x)
        t = " ".join(x)
        if t != s:
            bad.add(t[0].upper() + t[1:] + ".")
        if len(bad) >= 3:
            break
    if len(bad) < 3:
        return None
    mel = " / ".join(sorted(ws, key=lambda w: _key(w.lower())))
    return it("Remets les mots dans l’ordre pour faire une phrase : %s" % mel, ok, sorted(bad)[:3], "La phrase qui a du sens est : %s" % ok)


S_Z = [("poi__on", "ss", "poisson"), ("un gar__on", "ç", "garçon"), ("une __erise", "c", "cerise"), ("la ma__on", "is", "maison"),
       ("une ta__e", "ss", "tasse"), ("une le__on", "ç", "leçon"), ("un __itron", "c", "citron"), ("la po__e", "s", "pose"),
       ("une __ouris", "s", "souris"), ("le pou__e", "c", "pouce"), ("un gla__on", "ç", "glaçon"), ("une ro__e", "s", "rose"),
       ("la cha__e", "ss", "chasse"), ("un cou__in", "s", "cousin"), ("la gla__e", "c", "glace"), ("une fu__ée", "s", "fusée"),
       ("une bro__e", "ss", "brosse"), ("un ma__on", "ç", "maçon"), ("le ra__in", "s", "raisin"), ("la tro__e", "ss", "trousse"),
       ("le __iel", "c", "ciel"), ("une ca__erole", "ss", "casserole"), ("un oi__eau", "s", "oiseau"), ("une __ité", "c", "cité"),
       ("la pi__ine", "sc", "piscine"), ("une chemi__e", "s", "chemise"), ("un hameçon", None, None), ("le __oleil", "s", "soleil"),
       ("le pa__age", "ss", "passage"), ("une for__e", "c", "force"), ("j’ai re__u", "ç", "reçu"), ("une ca__e", "s", "case"),
       ("la vi__ite", "s", "visite"), ("une __ucette", "s", "sucette"), ("le cour__ier", None, None), ("la fa__ade", "ç", "façade"),
       ("un vi__age", "s", "visage"), ("la fran__aise", None, None), ("la cui__ine", "s", "cuisine"), ("un pa__ant", "ss", "passant"),
       ("le de__ert", "ss", "dessert"), ("le dé__ert", "s", "désert"), ("une vali__e", "s", "valise"), ("la mu__ique", "s", "musique"),
       ("un va__e", "s", "vase"), ("une lai__e", None, None), ("la cla__e", "ss", "classe"), ("une cai__e", "ss", "caisse"), ("un bi__ou", "s", "bisou"),
       ("la mou__e", "ss", "mousse"), ("une sai__on", "s", "saison"), ("un ru__é", "s", "rusé"), ("le pa__é", "ss", "passé"), ("une ba__ine", "ss", "bassine")]
S_Z = [r for r in S_Z if r[1]]


def son_s_z(R):
    w, a, full = R.choice(S_Z)
    if a == "is":
        return None
    opts = ["s", "ss", "c", "ç"]
    if a == "sc":
        opts = ["sc", "ss", "s", "c"]
    why = {"s": "Entre deux voyelles, un seul s fait le son [z] ; au début du mot, s fait [s].",
           "ss": "Entre deux voyelles, il faut ss pour entendre [s].", "c": "Devant e, i, y, la lettre c fait le son [s].",
           "ç": "Devant a, o, u, il faut une cédille : ç fait le son [s].", "sc": "Ce mot s’écrit avec sc."}[a]
    if a == "s" and full in ("souris", "soleil", "sucette"):
        why = "Au début du mot, s fait le son [s]."
    return it("Quelle lettre (ou quelles lettres) manque-t-il : %s ?" % w.replace("__", "___"), a, [o for o in opts if o != a][:3], "On écrit %s. %s" % (g(full), why))


NEG = [("Léa aime les épinards.", "Léa n’aime pas les épinards."), ("Le chat dort.", "Le chat ne dort pas."), ("Nous partons demain.", "Nous ne partons pas demain."),
       ("Il fait froid.", "Il ne fait pas froid."), ("Tu as faim.", "Tu n’as pas faim."), ("Je vois la mer.", "Je ne vois pas la mer."),
       ("Le bus arrive.", "Le bus n’arrive pas."), ("Elle chante bien.", "Elle ne chante pas bien."), ("Vous êtes en retard.", "Vous n’êtes pas en retard."),
       ("Les oiseaux volent.", "Les oiseaux ne volent pas."), ("Hugo joue au foot.", "Hugo ne joue pas au foot."), ("Il pleut.", "Il ne pleut pas."),
       ("Mon frère lit.", "Mon frère ne lit pas."), ("J’entends le bruit.", "Je n’entends pas le bruit."), ("On va au cinéma.", "On ne va pas au cinéma."),
       ("Le magasin ouvre.", "Le magasin n’ouvre pas."), ("Zoé écrit une lettre.", "Zoé n’écrit pas de lettre."), ("Il a un chien.", "Il n’a pas de chien.")]


def negation(R):
    a, n = R.choice(NEG)
    if R.random() < 0.5:
        bad = [n.replace("ne ", "").replace("n’", ""), n.replace(" pas", ""), a.replace(".", " pas.")]
        bad = [b for b in bad if b != n]
        if len(set(bad)) < 3:
            return None
        return it("Quelle est la forme négative de %s ?" % g(a), n, bad, "À la forme négative, on encadre le verbe avec ne … pas (n’ devant une voyelle) : %s" % n)
    pool = [x for x, _ in NEG if x != a]
    return it("Quelle phrase est à la forme négative ?", n, R.sample(pool, 3), "%s contient ne … pas : elle est à la forme négative." % g(n))


# ------------------------------------------------------------ comprendre（petites histoires construites）
LIEUX = [("au parc", "au parc"), ("à la piscine", "à la piscine"), ("à la bibliothèque", "à la bibliothèque"), ("au marché", "au marché"),
         ("à la plage", "à la plage"), ("au cinéma", "au cinéma"), ("chez sa grand-mère", "chez sa grand-mère"), ("au zoo", "au zoo")]
QUAND = ["mercredi", "samedi matin", "dimanche", "ce soir", "après l’école", "lundi"]
AVEC = ["son père", "sa mère", "son chien", "son cousin", "sa sœur", "ses amis"]
POURQUOI = {"au parc": "pour jouer au ballon", "à la piscine": "pour nager", "à la bibliothèque": "pour emprunter un livre",
            "au marché": "pour acheter des fruits", "à la plage": "pour faire un château de sable", "au cinéma": "pour voir un dessin animé",
            "chez sa grand-mère": "pour manger une crêpe", "au zoo": "pour voir les girafes"}


def comprendre(R):
    n = _names(R)
    l, _ = R.choice(LIEUX)
    t = R.choice(QUAND)
    av = R.choice(AVEC)
    why = POURQUOI[l]
    txt = "%s, %s va %s avec %s %s." % (t[0].upper() + t[1:], n, l, av, why)
    vt = "va-t-elle" if n in ("Léa", "Inès", "Jade", "Zoé", "Nour", "Rose") else "va-t-il"
    k = R.choice(["qui", "où", "quand", "avec", "pourquoi"])
    if k == "qui":
        others = [x for x in ["Léa", "Hugo", "Inès", "Tom", "Jade", "Malo", "Zoé", "Adam", "Nour", "Louis", "Rose", "Sacha"] if x != n]
        return it("Lis : %s Qui va %s ?" % (txt, l), n, R.sample(others, 3), "Le texte dit : %s va %s." % (n, l))
    if k == "où":
        return it("Lis : %s Où va %s ?" % (txt, n), l, R.sample([x for x, _ in LIEUX if x != l], 3), "Le texte dit : %s va %s." % (n, l))
    if k == "quand":
        return it("Lis : %s Quand %s %s %s ?" % (txt, n, vt, l), t, R.sample([x for x in QUAND if x != t], 3), "Le texte commence par : %s." % t)
    if k == "avec":
        return it("Lis : %s Avec qui %s %s %s ?" % (txt, n, vt, l), "avec " + av, ["avec " + x for x in R.sample([x for x in AVEC if x != av], 3)], "Le texte dit : avec %s." % av)
    return it("Lis : %s Pourquoi %s %s %s ?" % (txt, n, vt, l), why, R.sample([v for kk, v in POURQUOI.items() if kk != l], 3), "Le texte dit : %s." % why)


def s_bien_ecrit(R):
    w, a, full = R.choice(S_Z)
    if a in ("is", "sc"):
        return None
    pre = w.split("__")[0].split()[-1] if " " in w.split("__")[0] else w.split("__")[0]
    stem = w.split()[-1]
    bad = sorted({stem.replace("__", x) for x in ("s", "ss", "c", "ç") if x != a})
    det = w[: len(w) - len(stem)]
    bad = [det + b for b in bad if b != full]
    ok = det + full
    if len(bad) < 3:
        return None
    return it("Quel mot est bien écrit ?", ok, bad, "On écrit %s." % g(ok))


def s_ou_z(R):
    w, a, full = R.choice(S_Z)
    if a not in ("s", "ss"):
        return None
    lt = "les lettres ss" if a == "ss" else "la lettre s"
    S_, Z_ = "comme le s de « serpent »", "comme le z de « zèbre »"
    ans = S_ if (a == "ss" or full[0] == "s") else Z_
    return it("Dans le mot %s, comment se prononce %s ?" % (g(full), lt), ans, [Z_ if ans == S_ else S_, "comme le ch de « chat »", "comme le j de « jardin »"],
              "Dans %s, %s se prononce %s." % (g(full), lt, ans) + (" Un seul s entre deux voyelles se lit z." if ans == Z_ else ""))


# ------------------------------------------------------------ conjugaison en contexte
SUJETS = [("je", 0, "m"), ("tu", 1, "m"), ("il", 2, "m"), ("elle", 2, "f"), ("nous", 3, "m"), ("vous", 4, "m"), ("ils", 5, "m"), ("elles", 5, "f"),
          ("Léa", 2, "f"), ("Mon frère", 2, "m"), ("Les enfants", 5, "m"), ("Mes sœurs", 5, "f"), ("Tom et moi", 3, "m"),
          ("Ta sœur et toi", 4, "f"), ("La maîtresse", 2, "f"), ("Mes parents", 5, "m"), ("On", 2, "m")]
COMPL = {"être": ["en retard", "à la maison", "dans le jardin", "au cinéma", "en vacances", "à l’école"],
         "avoir": ["un chien", "faim", "froid", "une idée", "de la chance", "un nouveau vélo"],
         "aller": ["à la piscine", "au marché", "à l’école", "chez le dentiste", "à la plage"],
         "faire": ["du vélo", "un gâteau", "les courses", "du bruit", "une promenade"],
         "prendre": ["le bus", "un parapluie", "le train", "une photo"], "venir": ["à la fête", "avec nous", "de Lyon", "à la maison"],
         "dire": ["bonjour", "la vérité", "merci", "au revoir"], "pouvoir": ["venir", "jouer dehors", "partir", "nager"],
         "vouloir": ["un gâteau", "jouer", "partir", "une glace"], "voir": ["la mer", "un arc-en-ciel", "le film", "la tour Eiffel"],
         "chanter": ["une chanson", "très fort"], "jouer": ["au ballon", "aux cartes", "du piano"], "regarder": ["la télévision", "les étoiles"],
         "marcher": ["dans la forêt", "vite"], "danser": ["la valse", "dans la cour"], "aimer": ["les crêpes", "la musique"],
         "écouter": ["de la musique", "la maîtresse"], "donner": ["un livre", "du pain aux canards"], "porter": ["un sac", "un pull"],
         "trouver": ["une pièce", "la réponse"], "fermer": ["la porte", "les volets"], "habiter": ["à Paris", "près de la mer"],
         "dessiner": ["un chat", "une maison"], "travailler": ["beaucoup", "dans le jardin"], "raconter": ["une histoire", "une blague"],
         "demander": ["l’heure", "de l’aide"], "cacher": ["le trésor", "les clés"], "parler": ["fort", "anglais"],
         "finir": ["le travail", "le repas"], "choisir": ["un livre", "une couleur"], "grandir": ["vite", "à la campagne"],
         "réussir": ["l’exercice", "le gâteau"], "remplir": ["le verre", "la bouteille"], "obéir": ["au maître", "aux règles"],
         "partir": ["en voyage", "tôt"], "lire": ["un roman", "le journal"], "écrire": ["une lettre", "un poème"], "mettre": ["la table", "un manteau"],
         "savoir": ["la leçon", "nager"], "courir": ["dans le parc", "vite"], "dormir": ["dans une tente", "longtemps"], "boire": ["un jus d’orange", "de l’eau"],
         "devoir": ["partir", "ranger la chambre"], "sortir": ["le chien", "avec des amis"]}
TEMPS_MOT = {"présent": ["Aujourd’hui", "En ce moment", "Maintenant"], "futur": ["Demain", "La semaine prochaine", "Plus tard"],
             "imparfait": ["Autrefois", "Chaque été", "Quand j’étais petit"], "passé composé": ["Hier", "Ce matin", "La semaine dernière"],
             "passé simple": ["Ce jour-là", "Soudain", "Un matin"], "plus-que-parfait": ["La veille", "Avant leur arrivée"],
             "conditionnel présent": ["Avec plus de temps", "Si c’était possible"], "subjonctif présent": ["Il faut que", "Je souhaite que"]}


def conj_phrase(R, verbs, tenses):
    v = R.choice(verbs)
    t = R.choice(tenses)
    s, p, gd = R.choice(SUJETS)
    if v in ("pouvoir", "devoir", "savoir", "vouloir") and t == "passé simple":
        return None
    f = L.form(v, t, p, gd)
    if s == "je" and f[0] in L.VOY:
        return None
    c = R.choice(COMPL[v])
    if v == "sortir" and t in ("passé composé", "plus-que-parfait") and c == "le chien":
        return None
    w = set()
    for pp in range(6):
        if pp != p:
            w.add(L.form(v, t, pp, gd))
    for tt in L.TENSES:
        if tt != t:
            w.add(L.form(v, tt, p, gd))
    w.discard(f)
    near = sorted(x for x in w if x.split()[0][:3] == f.split()[0][:3]) or sorted(w)
    if len(near) < 3:
        near = sorted(w)
    tm = R.choice(TEMPS_MOT[t])
    sub = s if s in ("Léa", "Tom et moi") else s[0].lower() + s[1:]
    if t == "subjonctif présent":
        phrase = "%s %s ___ %s." % (tm, sub, c)
    else:
        phrase = "%s, %s ___ %s." % (tm, sub, c)
    return it("Complète avec le verbe %s %s : %s" % (g(v), LBL[t], phrase), f, R.sample(near, 3),
              "%s, avec le sujet %s : %s %s." % (LBL[t][0].upper() + LBL[t][1:], g(sub), sub, f))


HOMO["cest"] += [
    ("Mon cousin ___ blessé au genou.", "s’est", "Verbe se blesser : il s’est blessé."), ("___ un secret entre nous.", "c’est", "Cela est un secret : c’est."),
    ("Le soleil ___ couché très tard.", "s’est", "Verbe se coucher : il s’est couché."), ("Je crois que ___ la bonne réponse.", "c’est", "Cela est la bonne réponse : c’est."),
    ("Le chien ___ roulé dans la boue.", "s’est", "Verbe se rouler : il s’est roulé."), ("___ grâce à toi que nous avons gagné.", "c’est", "Cela est grâce à toi : c’est."),
    ("Elle ___ habillée en pirate.", "s’est", "Verbe s’habiller : elle s’est habillée."), ("Regarde, ___ ta maman !", "c’est", "Cela est ta maman : c’est."),
    ("Le vase ___ brisé en mille morceaux.", "s’est", "Verbe se briser : il s’est brisé."), ("___ le plus beau jour de ma vie.", "c’est", "Cela est le plus beau jour : c’est."),
    ("Hugo ___ souvenu de son code.", "s’est", "Verbe se souvenir : il s’est souvenu."), ("Je sais que ___ vrai.", "c’est", "Cela est vrai : c’est."),
    ("Le bateau ___ éloigné du port.", "s’est", "Verbe s’éloigner : il s’est éloigné."), ("___ à toi de jouer !", "c’est", "Cela est à toi : c’est."),
    ("La fête ___ terminée à minuit.", "s’est", "Verbe se terminer : elle s’est terminée.")]
HOMO["ou"] += [
    ("Préfères-tu la mer ___ la montagne ?", "ou", "Ou bien : ou, sans accent."), ("Le pays ___ il vit est très froid.", "où", "Le pays dans lequel il vit : où."),
    ("Tu peux venir à pied ___ en bus.", "ou", "Ou bien : ou."), ("Je cherche l’endroit ___ j’ai garé mon vélo.", "où", "Un lieu : où."),
    ("___ se trouve la gare ?", "où", "Question sur le lieu : où."), ("Une pomme ___ une poire ?", "ou", "Ou bien : ou."),
    ("La ville ___ nous allons est au bord de la mer.", "où", "Un lieu : où."), ("Il pleut ___ il neige ?", "ou", "Ou bien : ou."),
    ("Le moment ___ la cloche a sonné, tout le monde est sorti.", "où", "Un moment : le moment où."), ("Tu ranges ta chambre ___ tu restes ici.", "ou", "Ou bien : ou."),
    ("Je ne sais pas ___ aller.", "où", "Un lieu : où aller."), ("Avec du sucre ___ sans sucre ?", "ou", "Ou bien : ou."),
    ("C’est la rue ___ habite mon cousin.", "où", "Un lieu : où."), ("Lundi ___ jeudi, c’est pareil pour moi.", "ou", "Ou bien : ou."),
    ("___ as-tu caché le cadeau ?", "où", "Question sur le lieu : où.")]
HOMO["la"] += [
    ("Range ___ vaisselle, s’il te plaît.", "la", "Une vaisselle : déterminant la."), ("Ta copine ? Je ___ vois à la piscine.", "la", "Je vois ta copine : la est un pronom."),
    ("Viens ___, à côté de moi.", "là", "Ici : là."), ("Cette histoire, il ___ racontée cent fois.", "l’a", "Il l’avait racontée : l’a."),
    ("Ce jour-___, il faisait beau.", "là", "Ce jour-là : là."), ("La porte ? Mon frère ___ ouverte.", "l’a", "Il l’avait ouverte : l’a."),
    ("Prends ___ main de ta sœur.", "la", "Une main : déterminant la."), ("Le chat est ___, sous la table.", "là", "Ici : là."),
    ("Sa robe ? Elle ___ cousue elle-même.", "l’a", "Elle l’avait cousue : l’a."), ("Écoute ___ musique !", "la", "Une musique : déterminant la."),
    ("La tarte ? Papa ___ mangée.", "l’a", "Il l’avait mangée : l’a."), ("Qui est ___ ?", "là", "Ici : là."),
    ("___ lune est pleine ce soir.", "la", "Une lune : déterminant la."), ("Ta photo, ma mère ___ encadrée.", "l’a", "Elle l’avait encadrée : l’a."),
    ("Par ici ou par ___ ?", "là", "Par là : là.")]
HOMO["ce"] += [
    ("Le chat ___ lèche les pattes.", "se", "Verbe se lécher : se."), ("___ cahier est à moi.", "ce", "Ce cahier-là : ce."),
    ("Elles ___ disputent souvent.", "se", "Verbe se disputer : se."), ("Que fais-tu ___ soir ?", "ce", "Ce soir-là : ce."),
    ("Il ___ brosse les dents.", "se", "Verbe se brosser : se."), ("Tout ___ qui brille n’est pas or.", "ce", "Ce qui = cela qui : ce."),
    ("Les oiseaux ___ posent sur le toit.", "se", "Verbe se poser : se."), ("J’aime beaucoup ___ jeu.", "ce", "Ce jeu-là : ce."),
    ("Mon père ___ rase le matin.", "se", "Verbe se raser : se."), ("___ village est très calme.", "ce", "Ce village-là : ce."),
    ("Le soleil ___ lève à l’est.", "se", "Verbe se lever : se."), ("Prends ___ que tu veux.", "ce", "Ce que = cela que : ce."),
    ("Le bébé ___ réveille la nuit.", "se", "Verbe se réveiller : se."), ("___ chemin mène au lac.", "ce", "Ce chemin-là : ce."),
    ("Elle ___ trompe souvent de bus.", "se", "Verbe se tromper : se.")]
HOMO["peu"] += [
    ("Tu ___ prendre mon crayon.", "peux", "Tu pouvais : tu peux."), ("Il a ___ dormi cette nuit.", "peu", "Pas beaucoup : peu."),
    ("Elle ___ courir plus vite.", "peut", "Elle pouvait : elle peut."), ("Mets un ___ de sel.", "peu", "Un peu = une petite quantité."),
    ("Je ___ venir ce soir.", "peux", "Je pouvais : je peux."), ("Ce chat mange ___.", "peu", "Pas beaucoup : peu."),
    ("Mon frère ___ porter ce carton.", "peut", "Il pouvait : il peut."), ("Encore un ___ de patience !", "peu", "Un peu de patience."),
    ("Est-ce que je ___ sortir ?", "peux", "Je pouvais : je peux."), ("Il ___ pleuvoir demain.", "peut", "Il pouvait : il peut."),
    ("Ce film est ___ connu.", "peu", "Pas très : peu."), ("Tu ne ___ pas entrer.", "peux", "Tu pouvais : tu peux."),
    ("Léa ___ nager sans bouée.", "peut", "Elle pouvait : elle peut."), ("Peu à ___, la neige fondait.", "peu", "Peu à peu = petit à petit."),
    ("Je ne ___ plus attendre.", "peux", "Je pouvais : je peux.")]
HOMO["quand"] += [
    ("___ le chat dort, les souris dansent.", "quand", "Quand = lorsque."), ("___ à lui, il préfère la montagne.", "quant", "Quant à = en ce qui concerne."),
    ("Ce livre ? Je ne sais pas ___ faire.", "qu’en", "Qu’en faire = que faire de cela."), ("___ reviens-tu ?", "quand", "À quel moment : quand."),
    ("___ aux résultats, ils sont excellents.", "quant", "Quant aux = en ce qui concerne."), ("Il ne mange ___ hiver de la soupe.", "qu’en", "Ne … qu’en hiver = seulement en hiver."),
    ("Je souris ___ je pense à toi.", "quand", "Quand = lorsque."), ("___ à ma sœur, elle viendra demain.", "quant", "Quant à = en ce qui concerne."),
    ("Ce problème ? ___ pensez-vous ?", "qu’en", "Qu’en pensez-vous = que pensez-vous de cela."), ("Appelle-moi ___ tu arrives.", "quand", "Quand = lorsque."),
    ("___ au dessert, il est délicieux.", "quant", "Quant au dessert = en ce qui concerne le dessert."), ("Il ne sort ___ été.", "qu’en", "Ne … qu’en été = seulement en été."),
    ("___ sonne la cloche, on rentre.", "quand", "Quand = lorsque."), ("Et le résultat ? ___ dit ton professeur ?", "qu’en", "Qu’en dit-il = que dit-il de cela."),
    ("___ à moi, je n’ai rien vu.", "quant", "Quant à moi = en ce qui me concerne.")]
HOMO["leur"] += [
    ("Les chats mangent ___ croquettes.", "leurs", "Plusieurs croquettes : leurs."), ("Je ___ souhaite bonne chance.", "leur", "Pronom devant le verbe : leur."),
    ("Mes voisins lavent ___ voiture.", "leur", "Une seule voiture : leur."), ("Les enfants rangent ___ chaussures.", "leurs", "Plusieurs chaussures : leurs."),
    ("La maîtresse ___ donne des devoirs.", "leur", "Pronom devant le verbe : leur."), ("Les oiseaux nourrissent ___ petits.", "leurs", "Plusieurs petits : leurs."),
    ("Mes parents fêtent ___ anniversaire de mariage.", "leur", "Un seul anniversaire : leur."), ("Dis-___ de venir.", "leur", "Pronom : dis-leur."),
    ("Les joueurs mettent ___ maillots.", "leurs", "Plusieurs maillots : leurs."), ("On ___ a raconté une histoire.", "leur", "Pronom devant le verbe : leur."),
    ("Les touristes cherchent ___ hôtel.", "leur", "Un seul hôtel : leur."), ("Les élèves rendent ___ copies.", "leurs", "Plusieurs copies : leurs."),
    ("Je ___ prête mon ballon.", "leur", "Pronom devant le verbe : leur."), ("Mes cousins promènent ___ chien.", "leur", "Un seul chien : leur."),
    ("Les musiciens accordent ___ instruments.", "leurs", "Plusieurs instruments : leurs.")]


# ------------------------------------------------------------ CM : attribut, pronoms, modes, sens figuré
ATTR_S = [("Léa", "f", "est"), ("Mon frère", "m", "est"), ("Mes sœurs", "fp", "sont"), ("Les garçons", "mp", "sont"), ("La maîtresse", "f", "semble"),
          ("Ces enfants", "mp", "paraissent"), ("Ma tante", "f", "devient"), ("Les filles", "fp", "restent"), ("Le chien", "m", "semble"), ("Nos voisines", "fp", "sont")]
ADJ.update({"fatigué": "fatigué fatiguée fatigués fatiguées", "content": "content contente contents contentes", "calme": "calme calme calmes calmes",
            "prudent": "prudent prudente prudents prudentes", "étonné": "étonné étonnée étonnés étonnées", "inquiet": "inquiet inquiète inquiets inquiètes",
            "surpris": "surpris surprise surpris surprises", "attentif": "attentif attentive attentifs attentives"})
ATTR_A = ["content", "fier", "gentil", "sportif", "fatigué", "prudent", "étonné", "inquiet", "attentif", "petit", "grand"]


def attr_accord(R):
    s, sg, v = R.choice(ATTR_S)
    a = R.choice(ATTR_A)
    forms = ADJ[a].split()
    k = (1 if sg.startswith("f") else 0) + (2 if sg.endswith("p") else 0)
    ans = forms[k]
    w = sorted(set(forms) - {ans})
    if len(w) < 3:
        return None
    nm = {"f": "féminin singulier", "fp": "féminin pluriel", "mp": "masculin pluriel", "m": "masculin singulier"}[sg]
    return it("Accorde l’attribut du sujet : %s %s ___ (%s)." % (s, v, a), ans, w,
              "L’attribut s’accorde avec le sujet %s (%s) : %s." % (g(s), nm, g(ans)))


PRON_V = [("lave", "lave"), ("range", "range"), ("regarde", "regarde"), ("mange", "mange"), ("prend", "prend"), ("porte", "porte"),
          ("cherche", "cherche"), ("ouvre", "ouvre"), ("écoute", "écoute"), ("aime", "aime"), ("répare", "répare"), ("attend", "attend")]
PRON_O = {"lave": [("la voiture", "f"), ("le chien", "m"), ("les assiettes", "p")], "range": [("la chambre", "f"), ("les jouets", "p"), ("le salon", "m")],
          "regarde": [("la télévision", "f"), ("les nuages", "p"), ("le match", "m")], "mange": [("la pomme", "f"), ("le gâteau", "m"), ("les cerises", "p")],
          "prend": [("le bus", "m"), ("la photo", "f"), ("les clés", "p")], "porte": [("le sac", "m"), ("la valise", "f"), ("les cartons", "p")],
          "cherche": [("le chat", "m"), ("la clé", "f"), ("les lunettes", "p")], "ouvre": [("la fenêtre", "f"), ("le cadeau", "m"), ("les volets", "p")],
          "écoute": [("la radio", "f"), ("le professeur", "m"), ("les oiseaux", "p")], "aime": [("la musique", "f"), ("le chocolat", "m"), ("les crêpes", "p")],
          "répare": [("le vélo", "m"), ("la lampe", "f"), ("les jouets", "p")], "attend": [("le train", "m"), ("la réponse", "f"), ("les invités", "p")]}
PRON_COI = [("parle", "à sa sœur", "lui"), ("téléphone", "à ses amis", "leur"), ("écrit", "à son oncle", "lui"), ("répond", "aux élèves", "leur"),
            ("sourit", "à la boulangère", "lui"), ("obéit", "à ses parents", "leur"), ("ressemble", "à son père", "lui"), ("offre un livre", "à ses cousins", "leur"),
            ("prête un crayon", "à sa voisine", "lui"), ("raconte une histoire", "aux enfants", "leur")]


def pronom_remplace(R):
    n = _names(R)
    if R.random() < 0.65:
        v, _ = R.choice(PRON_V)
        o, k = R.choice(PRON_O[v])
        p = {"f": "la", "m": "le", "p": "les"}[k]
        el = v[0] in "aeiouéè" and p != "les"
        ok = n + " " + ("l’" + v if el else p + " " + v) + "."
        alt = {"la": ["le", "les", "lui"], "le": ["la", "les", "lui"], "les": ["la", "le", "leur"]}[p]
        bad = [n + " " + (("l’" + v) if v[0] in "aeiouéè" and a in ("la", "le") else a + " " + v) + "." for a in alt]
        bad = [b for b in bad if b != ok]
        bad.append("%s %s %s." % (n, v, p))
        bad = sorted(set(bad))
        if len(bad) < 3:
            return None
        return it("Remplace le complément par un pronom : %s %s %s." % (n, v, o), ok, R.sample(bad, 3),
                  "%s est un COD %s : on le remplace par %s, placé devant le verbe." % (g(o), {"la": "féminin singulier", "le": "masculin singulier", "les": "pluriel"}[p], g(p)))
    v, o, p = R.choice(PRON_COI)
    vv = v.split()
    ok = "%s %s %s." % (n, p, v)
    other = "leur" if p == "lui" else "lui"
    bad = ["%s %s %s." % (n, other, v), "%s %s %s." % (n, "le" if p == "lui" else "les", v), "%s %s %s." % (n, v, p)]
    return it("Remplace le complément par un pronom : %s %s %s." % (n, v, o), ok, bad,
              "%s est un complément introduit par à : on le remplace par %s (%s), devant le verbe." % (g(o), g(p), "une personne" if p == "lui" else "plusieurs personnes"))


MODES = {"indicatif": [("présent", 0), ("imparfait", 0), ("futur", 0), ("passé composé", 0), ("passé simple", 0)],
         "conditionnel": [("conditionnel présent", 0), ("conditionnel passé", 0)], "subjonctif": [("subjonctif présent", 0)]}


def mode_id(R, verbs):
    m = R.choice(["indicatif", "indicatif", "conditionnel", "subjonctif", "impératif"])
    v = R.choice(verbs)
    if m == "impératif":
        k = R.randrange(3)
        s = L.imperatif(v, k) + " !"
        s = s[0].upper() + s[1:]
    else:
        t = R.choice([x for x, _ in MODES[m]])
        s = L.full(v, t, R.randrange(6), R.choice("mf"))
    why = {"indicatif": "L’indicatif présente l’action comme réelle.", "conditionnel": "Le conditionnel exprime une action soumise à une condition ou un souhait poli.",
           "subjonctif": "Le subjonctif suit souvent que et exprime un souhait, une obligation, un doute.", "impératif": "L’impératif donne un ordre, sans sujet exprimé."}[m]
    return it("À quel mode est le verbe dans %s ?" % g(s), m, [x for x in ["indicatif", "conditionnel", "subjonctif", "impératif"] if x != m], why)


FIGURE = [("pierre", "Ce mur est fait de grosses pierres.", "Il a un cœur de pierre."), ("glace", "Il y a de la glace sur le lac.", "Elle est restée de glace devant la nouvelle."),
          ("feu", "Le feu brûle dans la cheminée.", "Il a joué avec le feu en mentant."), ("lumière", "Allume la lumière.", "Cette élève est une lumière."),
          ("tempête", "La tempête a arraché les arbres.", "Une tempête d’applaudissements a éclaté."), ("bouillir", "L’eau bout dans la casserole.", "Je bous d’impatience."),
          ("fleur", "Cette fleur sent bon.", "Elle est dans la fleur de l’âge."), ("mur", "Le mur du jardin est haut.", "Il s’est heurté à un mur d’incompréhension."),
          ("éclairer", "La lampe éclaire la pièce.", "Ton explication m’éclaire."), ("noyer", "Il a failli se noyer dans le lac.", "Il se noie dans un verre d’eau."),
          ("dévorer", "Le lion dévore sa proie.", "Elle dévore les romans."), ("brûler", "Le bois brûle.", "Il brûle d’envie de partir."),
          ("cœur", "Le cœur pompe le sang.", "Il habite au cœur de la ville."), ("pluie", "La pluie tombe depuis ce matin.", "Il a reçu une pluie de compliments."),
          ("froid", "Il fait froid ce matin.", "Cette nouvelle m’a jeté un froid."), ("éteindre", "Éteins la bougie.", "Sa colère s’est éteinte."),
          ("vague", "Une grosse vague a renversé le bateau.", "Une vague de chaleur arrive."), ("racine", "Cet arbre a de longues racines.", "Il veut retrouver ses racines."),
          ("lourd", "Ce sac est lourd.", "Il a un secret lourd à porter."), ("nuage", "Un nuage cache le soleil.", "Il est toujours dans les nuages.")]
EXPR = [("avoir un cœur de pierre", "être insensible"), ("tomber des nues", "être très surpris"), ("avoir le cafard", "être triste"),
        ("donner sa langue au chat", "renoncer à trouver la réponse"), ("avoir la tête dans les nuages", "être distrait"), ("poser un lapin", "ne pas venir à un rendez-vous"),
        ("coûter les yeux de la tête", "coûter très cher"), ("avoir un poil dans la main", "être paresseux"), ("mettre les pieds dans le plat", "aborder maladroitement un sujet gênant"),
        ("casser les pieds", "ennuyer quelqu’un"), ("prendre ses jambes à son cou", "s’enfuir en courant"), ("avoir le cœur sur la main", "être généreux"),
        ("tourner autour du pot", "ne pas dire franchement les choses"), ("être dans la lune", "rêver, ne pas faire attention"), ("se creuser la tête", "réfléchir beaucoup"),
        ("mettre la main à la pâte", "aider à faire le travail"), ("avoir la chair de poule", "avoir froid ou peur"), ("tirer les vers du nez", "faire parler quelqu’un"),
        ("être doux comme un agneau", "être très gentil"), ("avoir les yeux plus gros que le ventre", "se servir plus qu’on ne peut manger")]


def propre_figure(R):
    if R.random() < 0.5:
        w, p, f = R.choice(FIGURE)
        others = [x[1] for x in R.sample([x for x in FIGURE if x[0] != w], 3)]
        return it("Dans quelle phrase un mot est-il employé au sens figuré ?", f, others, "Dans %s, le mot %s n’a pas son sens premier, concret : il est employé au sens figuré." % (g(f), g(w)))
    w, p, f = R.choice(FIGURE)
    others = [x[2] for x in R.sample([x for x in FIGURE if x[0] != w], 3)]
    return it("Dans quelle phrase le mot important est-il employé au sens propre (concret) ?", p, others, "Dans %s, %s garde son sens propre, concret." % (g(p), g(w)))


def propre_ou_figure(R):
    w, p, f = R.choice(FIGURE)
    if R.random() < 0.5:
        return it("Dans la phrase %s, le mot %s est employé :" % (g(p), g(w)), "au sens propre", ["au sens figuré", "comme un synonyme", "comme un contraire"],
                  "Le mot a son sens premier, concret : sens propre.")
    return it("Dans la phrase %s, le mot %s est employé :" % (g(f), g(w)), "au sens figuré", ["au sens propre", "comme un synonyme", "comme un contraire"],
              "Le mot ne désigne pas la chose concrète : sens figuré.")


# ------------------------------------------------------------ collège : relatives, discours rapporté, hypothèse, GN
REL = [("Le chat ___ dort sur le canapé est à moi.", "qui", "qui est sujet de dort."), ("Le livre ___ je lis est passionnant.", "que", "que est COD de lis."),
       ("La ville ___ j’habite est au bord de la mer.", "où", "où indique le lieu."), ("Le film ___ je te parle est sorti hier.", "dont", "dont remplace de + le film (parler de)."),
       ("La fille ___ chante est ma cousine.", "qui", "qui est sujet de chante."), ("Le gâteau ___ tu as fait est délicieux.", "que", "que est COD de as fait."),
       ("Le jour ___ il est né, il neigeait.", "où", "où indique le moment."), ("L’ami ___ je suis fier a gagné.", "dont", "dont remplace de + l’ami (être fier de)."),
       ("Les élèves ___ arrivent en retard attendent dehors.", "qui", "qui est sujet de arrivent."), ("La chanson ___ elle préfère passe à la radio.", "que", "que est COD de préfère."),
       ("Le pays ___ nous partons est très chaud.", "où", "où indique le lieu."), ("Le stylo ___ j’ai besoin est rouge.", "dont", "dont remplace de + le stylo (avoir besoin de)."),
       ("Le chien ___ aboie appartient au voisin.", "qui", "qui est sujet de aboie."), ("Les fleurs ___ tu cueilles sentent bon.", "que", "que est COD de cueilles."),
       ("La maison ___ j’ai grandi a été vendue.", "où", "où indique le lieu."), ("L’accident ___ on parle a eu lieu ici.", "dont", "dont remplace de + l’accident (parler de)."),
       ("Le garçon ___ joue du piano s’appelle Hugo.", "qui", "qui est sujet de joue."), ("La lettre ___ il a reçue venait d’Italie.", "que", "que est COD de a reçue."),
       ("L’époque ___ les dinosaures vivaient est lointaine.", "où", "où indique le moment."), ("La boîte ___ le couvercle est cassé est vide.", "dont", "dont est complément du nom couvercle."),
       ("Le bus ___ part à huit heures est plein.", "qui", "qui est sujet de part."), ("Le plat ___ nous avons commandé arrive.", "que", "que est COD de avons commandé."),
       ("Le café ___ nous nous retrouvons est fermé.", "où", "où indique le lieu."), ("Le roman ___ l’auteur est célèbre se vend bien.", "dont", "dont est complément du nom auteur."),
       ("La voisine ___ m’arrose les plantes est partie.", "qui", "qui est sujet de arrose."), ("Le cadeau ___ tu m’offres me plaît.", "que", "que est COD de offres."),
       ("Le moment ___ tu es arrivé, la fête commençait.", "où", "où indique le moment."), ("Le chanteur ___ tout le monde parle sera là.", "dont", "dont remplace de + le chanteur (parler de)."),
       ("Les oiseaux ___ migrent partent en automne.", "qui", "qui est sujet de migrent."), ("La robe ___ elle porte est bleue.", "que", "que est COD de porte.")]


def rel_pronom(R):
    p, a, e = R.choice(REL)
    return it("Quel pronom relatif complète la phrase : %s" % p, a, [x for x in ["qui", "que", "où", "dont"] if x != a], e)


def rel_antecedent(R):
    p, a, e = R.choice(REL)
    full = p.replace("___", a)
    ant = p.split(" ___")[0]
    others = [x.split(" ___")[0] for x, _, _ in REL if x.split(" ___")[0] != ant]
    return it("Dans la phrase %s, quel est l’antécédent du pronom relatif ?" % g(full), ant, R.sample(others, 3),
              "Le pronom relatif reprend %s : c’est son antécédent." % g(ant))


DIR = [("Léa", "f", "Je suis fatiguée.", "Léa dit qu’elle est fatiguée."), ("Tom", "m", "J’aime le football.", "Tom dit qu’il aime le football."),
       ("Inès", "f", "Je viendrai demain.", "Inès dit qu’elle viendra demain."), ("Hugo", "m", "Mon chien est malade.", "Hugo dit que son chien est malade."),
       ("Jade", "f", "Je ne comprends pas.", "Jade dit qu’elle ne comprend pas."), ("Adam", "m", "J’ai perdu mes clés.", "Adam dit qu’il a perdu ses clés."),
       ("Rose", "f", "Viens-tu avec moi ?", "Rose demande si je viens avec elle."), ("Malo", "m", "Où est ma veste ?", "Malo demande où est sa veste."),
       ("Zoé", "f", "Ferme la porte.", "Zoé me demande de fermer la porte."), ("Louis", "m", "Quelle heure est-il ?", "Louis demande quelle heure il est."),
       ("Nour", "f", "J’ai gagné le concours.", "Nour dit qu’elle a gagné le concours."), ("Sacha", "m", "Je pars en vacances.", "Sacha dit qu’il part en vacances."),
       ("Lina", "f", "As-tu fini tes devoirs ?", "Lina demande si j’ai fini mes devoirs."), ("Jules", "m", "Range ta chambre.", "Jules me demande de ranger ma chambre."),
       ("Camille", "f", "Mon frère est en retard.", "Camille dit que son frère est en retard."), ("Arthur", "m", "Que fais-tu ce soir ?", "Arthur demande ce que je fais ce soir."),
       ("Emma", "f", "Je suis contente de mon dessin.", "Emma dit qu’elle est contente de son dessin."), ("Gabriel", "m", "J’habite à Lille.", "Gabriel dit qu’il habite à Lille."),
       ("Manon", "f", "Ma chatte a eu des chatons.", "Manon dit que sa chatte a eu des chatons."), ("Nathan", "m", "Je ne trouve pas mon cahier.", "Nathan dit qu’il ne trouve pas son cahier."),
       ("Alice", "f", "Est-ce que tu aimes la danse ?", "Alice demande si j’aime la danse."), ("Léo", "m", "Pourquoi pleures-tu ?", "Léo demande pourquoi je pleure."),
       ("Chloé", "f", "Je prendrai le train.", "Chloé dit qu’elle prendra le train."), ("Raphaël", "m", "Mes parents sont absents.", "Raphaël dit que ses parents sont absents.")]
DIR_P = [("Léa", "f", "Je suis fatiguée.", "Léa a dit qu’elle était fatiguée."), ("Tom", "m", "J’aime le football.", "Tom a dit qu’il aimait le football."),
         ("Inès", "f", "Je viendrai demain.", "Inès a dit qu’elle viendrait le lendemain."), ("Hugo", "m", "Mon chien est malade.", "Hugo a dit que son chien était malade."),
         ("Adam", "m", "J’ai perdu mes clés.", "Adam a dit qu’il avait perdu ses clés."), ("Rose", "f", "Viens-tu avec moi ?", "Rose a demandé si je venais avec elle."),
         ("Nour", "f", "J’ai gagné le concours.", "Nour a dit qu’elle avait gagné le concours."), ("Sacha", "m", "Je pars en vacances.", "Sacha a dit qu’il partait en vacances."),
         ("Malo", "m", "Je suis prêt.", "Malo a dit qu’il était prêt."), ("Jade", "f", "Je partirai ce soir.", "Jade a dit qu’elle partirait le soir même."),
         ("Emma", "f", "J’habite à Lille.", "Emma a dit qu’elle habitait à Lille."), ("Nathan", "m", "Je ne trouve pas mon cahier.", "Nathan a dit qu’il ne trouvait pas son cahier."),
         ("Manon", "f", "Ma chatte a eu des chatons.", "Manon a dit que sa chatte avait eu des chatons."), ("Léo", "m", "Je prendrai le bus.", "Léo a dit qu’il prendrait le bus."),
         ("Chloé", "f", "Mes parents sont absents.", "Chloé a dit que ses parents étaient absents."), ("Gabriel", "m", "J’aime la musique.", "Gabriel a dit qu’il aimait la musique."),
         ("Alice", "f", "Je viendrai demain.", "Alice a dit qu’elle viendrait le lendemain."), ("Jules", "m", "Mon vélo est cassé.", "Jules a dit que son vélo était cassé.")]


def _mangle(s):
    out = set()
    out.add(s.replace("qu’elle", "que je").replace("qu’il", "que je") if "qu’" in s else s.replace(" si ", " que "))
    out.add(s.replace(" dit ", " dit : ").replace(" demande ", " demande : "))
    out.add(s.replace("son ", "mon ").replace("sa ", "ma ").replace("ses ", "mes ") if any(x in s for x in ("son ", "sa ", "ses ")) else s.replace("qu’elle", "qu’il") if "qu’elle" in s else s.replace("qu’il", "qu’elle"))
    out.add(s.replace("est", "était") if "était" not in s else s.replace("était", "est"))
    out.discard(s)
    return sorted(out)


def discours_ind(R, past=False):
    n, gd, d, ind = R.choice(DIR_P if past else DIR)
    bad = _mangle(ind)
    if len(bad) < 3:
        return None
    vb = "a dit" if past else "dit"
    return it("Quelle phrase rapporte au discours indirect les paroles de %s : %s ?" % (n, g(d)), ind, R.sample(bad, 3),
              "Au discours indirect, on supprime les guillemets, on emploie que ou si, et on change les pronoms%s : %s" % (" et les temps (concordance)" if past else "", ind))


SI = [("venir", "être", "content"), ("travailler", "réussir", "l’examen"), ("partir", "arriver", "à l’heure"), ("gagner", "acheter", "un vélo"),
      ("lire", "comprendre", "la leçon"), ("pleuvoir", "rester", "à la maison"), ("avoir", "aller", "à la mer"), ("pouvoir", "voyager", "en Italie")]
SI_T = [("je", 0), ("tu", 1), ("il", 2), ("nous", 3), ("vous", 4), ("ils", 5)]


def si_hyp(R):
    kind = R.choice(["pot", "irr", "pass"])
    v1, v2, c = R.choice(SI)
    p = R.randrange(6)
    pr = L.PERS[p]
    if v1 == "pleuvoir":
        prot = "il pleut" if kind == "pot" else "il pleuvait" if kind == "irr" else "il avait plu"
    elif v1 == "avoir":
        prot = L.with_pron(pr, {"pot": L.present, "irr": L.imparfait}.get(kind, None)(v1, p) if kind != "pass" else L.form(v1, "plus-que-parfait", p)) + " le temps"
    else:
        f = L.present(v1, p) if kind == "pot" else L.imparfait(v1, p) if kind == "irr" else L.form(v1, "plus-que-parfait", p)
        prot = L.with_pron(pr, f)
    t2 = {"pot": "futur", "irr": "conditionnel présent", "pass": "conditionnel passé"}[kind]
    ans = L.form(v2, t2, p)
    if v2 == "être":
        c2 = c
    else:
        c2 = c
    w = [L.form(v2, t, p) for t in ("futur", "conditionnel présent", "conditionnel passé", "imparfait", "présent") if L.form(v2, t, p) != ans]
    sujet = L.pron(p)
    q = "Si %s, %s ___ %s. (%s)" % (prot, "j’" if sujet == "je" and ans[0] in L.VOY else sujet, c2, v2)
    q = q.replace("j’ ___", "j’___")
    rule = {"pot": "Si + présent → futur (hypothèse possible).", "irr": "Si + imparfait → conditionnel présent (hypothèse peu probable ou imaginaire).",
            "pass": "Si + plus-que-parfait → conditionnel passé (hypothèse dans le passé, non réalisée)."}[kind]
    if sujet == "je" and ans[0] in L.VOY:
        return None
    return it("Complète la phrase : %s" % q.replace("Si il", "S’il").replace("Si ils", "S’ils"), ans, R.sample(w, 3), rule)


def agent_q(R):
    v, part, imp = R.choice(VB)
    s = R.choice(OK_S[v])
    o, og = R.choice(OBJ[v])
    pl = og.endswith("p")
    ph = "%s %s %s par %s." % (_cap(o), "sont" if pl else "est", _agr(part, og), s)
    return it("Quel est le complément d’agent dans la phrase %s ?" % g(ph), "par " + s, [o, _agr(part, og), "sont" if pl else "est"],
              "Le complément d’agent, introduit par par, désigne celui qui fait l’action : %s." % g("par " + s))


GN = [("le petit chat gris de ma voisine", "chat"), ("une grande maison en pierre blanche", "maison"), ("les nouveaux élèves de la classe voisine", "élèves"),
      ("un vieux livre aux pages jaunies", "livre"), ("la longue robe rouge de ma sœur", "robe"), ("ce joli bateau à voiles blanches", "bateau"),
      ("les petits oiseaux qui chantent le matin", "oiseaux"), ("une grande tasse de thé brûlant", "tasse"), ("le dernier film de ce célèbre réalisateur", "film"),
      ("un énorme gâteau au chocolat noir", "gâteau"), ("la vieille porte du jardin abandonné", "porte"), ("des chaussures de sport toutes neuves", "chaussures"),
      ("le chien noir que tu as adopté", "chien"), ("une histoire drôle et vraiment touchante", "histoire"), ("les clés perdues de la voiture rouge", "clés"),
      ("un magnifique coucher de soleil rose", "coucher"), ("la gentille maîtresse de mon petit frère", "maîtresse"), ("un grand bol de soupe chaude", "bol"),
      ("le château fort du vieux roi", "château"), ("les feuilles mortes de l’automne dernier", "feuilles"), ("une longue lettre que Léa a reçue hier", "lettre"),
      ("le bruit assourdissant des moteurs puissants", "bruit"), ("un pull en laine bleu marine", "pull"), ("la plus haute tour de la ville ancienne", "tour"),
      ("ce chemin étroit qui mène au lac", "chemin"), ("une jolie boîte en bois sculpté", "boîte"), ("le marchand de glaces du port", "marchand"),
      ("les montagnes enneigées des Alpes françaises", "montagnes")]


def gn_noyau(R):
    gn, n = R.choice(GN)
    words = [w for w in re.findall(r"[A-Za-zÀ-ÿ]+", gn) if w != n and len(w) > 3 and w not in ("plus", "toutes", "vraiment", "Léa")]
    if len(words) < 3:
        return None
    return it("Quel est le nom noyau du groupe nominal %s ?" % g(gn), n, R.sample(words, 3),
              "Le noyau est le nom principal, celui que les autres mots complètent : %s." % g(n))
