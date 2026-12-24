# -*- coding: utf-8 -*-
"""
French for English speakers: core data and question makers (verbs, nouns, articles, adjectives, vocabulary).
French is the same on the US and UK pages (France French); setup() exists for symmetry with fl_es.
"""
import json, os, re
from fl_core import COMMON_GENDER, word_class, item, near, bank_maker, pairs_maker
import fl_fr_vocab as VOC

HERE = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(HERE, "fl_data", "fr_verbs.json"), encoding="utf-8"))
PERS = [0, 1, 2, 3, 4, 5]
REG = "fr"


def setup(region):
    global REG
    REG = region


def b(s):
    return "<b>%s</b>" % s


def cap(s):
    return s[0].upper() + s[1:] if s else s


VOW = "aeiouyàâäéèêëîïôöûüœæh"
H_ASP = {"haricot", "haricots", "hockey", "héros", "honte", "hibou", "hall", "hamburger", "hors", "haut", "hauteur", "hasard"}


def vow(w):
    w = w.strip()
    if not w:
        return False
    first = re.split(r"[\s’'-]", w.lower())[0]
    return first[0] in VOW and first not in H_ASP


def el(a, w):
    """je + aime → j’aime; keeps the case of a"""
    if a.lower() in ("je", "me", "te", "se", "le", "la", "ne", "de", "que", "ce") and vow(w):
        return a[:-1] + "’" + w
    return a + " " + w


TNAME = {"pres": "present", "imp": "imperfect", "fut": "future", "cond": "conditional", "subj": "present subjunctive",
         "pc": "passé composé", "pqp": "pluperfect", "near": "near future (aller + infinitive)"}
PNAME = ["je (I)", "tu (you, informal)", "il / elle / on", "nous (we)", "vous (you, formal or plural)", "ils / elles (they)"]
PRON = ["je", "tu", "il", "nous", "vous", "ils"]

# subjects: (person, French, English, gender m / f / ?)
SUBJ = [(0, "Je", "I", "?"), (1, "Tu", "you", "?"), (2, "Léa", "Léa", "f"), (2, "Hugo", "Hugo", "m"), (2, "Mon frère", "my brother", "m"),
        (2, "Ma sœur", "my sister", "f"), (2, "Il", "he", "m"), (2, "Elle", "she", "f"), (2, "On", "we (on)", "?"), (3, "Nous", "we", "?"),
        (4, "Vous", "you", "?"), (5, "Mes parents", "my parents", "m"), (5, "Ils", "they", "m"), (5, "Elles", "they (female)", "f"),
        (5, "Mes amies", "my (female) friends", "f"), (5, "Mes cousins", "my cousins", "m")]


def subj(R, p=None, known=False):
    c = [s for s in SUBJ if (p is None or s[0] == p) and (not known or s[3] != "?")]
    return R.choice(c)


def low(s):
    return s if s in ("Léa", "Hugo") else s[0].lower() + s[1:]


def etre(v):
    return V[v]["aux"] == "être"


def agree(pp, g, pl):
    if g != "f" and not pl:
        return pp
    if g == "f":
        pp = pp + "e"
    if pl and not pp.endswith("s"):
        pp = pp + "s"
    return pp


def form(v, t, p, g="m", refl=False):
    pl = p in (3, 4, 5)
    if t in ("pc", "pqp"):
        aux = V["être" if (etre(v) or refl) else "avoir"]["pres" if t == "pc" else "imp"][p]
        pp = agree(V[v]["pp"], g, pl) if (etre(v) or refl) else V[v]["pp"]
        return aux + " " + pp
    if t == "near":
        return V["aller"]["pres"][p] + " " + v
    return V[v][t][p]


def sv(s, f):
    """subject + verb form with elision (Je + aime → J’aime)"""
    return el(s, f) if s == "Je" else s + " " + f


WRONG_PP = {"prendre": "prendu", "apprendre": "apprendu", "comprendre": "comprendu", "mettre": "mettu", "faire": "faisé", "dire": "disé",
            "écrire": "écrivé", "lire": "lisé", "voir": "voyé", "boire": "buvé", "ouvrir": "ouvri", "offrir": "offri", "découvrir": "découvri",
            "venir": "viendu", "devenir": "deviendu", "revenir": "reviendu", "recevoir": "recevé", "croire": "croyé", "vivre": "vivé",
            "suivre": "suivé", "courir": "couri", "conduire": "conduisé", "construire": "construisé", "savoir": "savé", "pouvoir": "pouvé",
            "vouloir": "voulé", "devoir": "devé", "connaître": "connaissé", "avoir": "avé", "être": "êté", "naître": "naîtu", "mourir": "mouri",
            "sortir": "sortu", "partir": "partu", "dormir": "dormu", "servir": "servu", "sentir": "sentu", "tenir": "tiendu", "rire": "riu",
            "sourire": "souriu", "plaire": "plaisé"}


def wrong_pp(v):
    if v in WRONG_PP:
        return WRONG_PP[v]
    pp = V[v]["pp"]
    if v.endswith("er"):
        return v[:-2] + "i"
    if v.endswith("ir"):
        return v[:-2] + "u"
    if v.endswith("re"):
        return v[:-2] + "é"
    return pp + "é"


def reg_pres(v, p):
    """what a learner writes by applying a regular pattern"""
    if v.endswith("er"):
        return v[:-2] + "e es e ons ez ent".split()[p]
    if v.endswith("ir"):
        return v[:-2] + "is is it issons issez issent".split()[p]
    if v.endswith("re"):
        return v[:-2] + "s s - ons ez ent".split()[p].replace("-", "")
    return None


# verb + complement working in every tense: (French complement, English verb, English past, English complement)
FR = {
 "parler": ("français", "speak", "spoke", "French"), "habiter": ("à Paris", "live", "lived", "in Paris"),
 "travailler": ("dans un magasin", "work", "worked", "in a store"), "écouter": ("de la musique", "listen", "listened", "to music"),
 "regarder": ("la télé", "watch", "watched", "TV"), "jouer": ("au foot", "play", "played", "soccer"), "manger": ("une pomme", "eat", "ate", "an apple"),
 "nager": ("dans la mer", "swim", "swam", "in the sea"), "voyager": ("en Italie", "travel", "traveled", "to Italy"),
 "chanter": ("dans une chorale", "sing", "sang", "in a choir"), "danser": ("à la fête", "dance", "danced", "at the party"),
 "acheter": ("du pain", "buy", "bought", "bread"), "préférer": ("le thé", "prefer", "preferred", "tea"), "commencer": ("le travail", "start", "started", "work"),
 "appeler": ("le médecin", "call", "called", "the doctor"), "payer": ("l’addition", "pay", "paid", "the check"),
 "envoyer": ("un message", "send", "sent", "a message"), "arriver": ("en retard", "arrive", "arrived", "late"),
 "rester": ("à la maison", "stay", "stayed", "at home"), "entrer": ("dans la classe", "go", "went", "into the classroom"),
 "rentrer": ("tard", "come", "came", "home late"), "tomber": ("dans la rue", "fall", "fell", "in the street"),
 "visiter": ("le musée", "visit", "visited", "the museum"), "donner": ("un cadeau à Paul", "give", "gave", "Paul a present"),
 "trouver": ("une pièce", "find", "found", "a coin"), "porter": ("une veste", "wear", "wore", "a jacket"),
 "oublier": ("le parapluie", "forget", "forgot", "the umbrella"), "étudier": ("les maths", "study", "studied", "math"),
 "penser": ("à l’examen", "think", "thought", "about the exam"), "chercher": ("les clés", "look", "looked", "for the keys"),
 "finir": ("le projet", "finish", "finished", "the project"), "choisir": ("un livre", "choose", "chose", "a book"),
 "réussir": ("l’examen", "pass", "passed", "the exam"), "grandir": ("vite", "grow", "grew", "up fast"), "remplir": ("le verre", "fill", "filled", "the glass"),
 "vendre": ("des fruits", "sell", "sold", "fruit"), "attendre": ("le bus", "wait", "waited", "for the bus"),
 "répondre": ("à la question", "answer", "answered", "the question"), "entendre": ("un bruit", "hear", "heard", "a noise"),
 "perdre": ("le match", "lose", "lost", "the match"), "descendre": ("du bus", "get", "got", "off the bus"), "être": ("en retard", "be", "was", "late"),
 "avoir": ("un examen", "have", "had", "an exam"), "aller": ("au cinéma", "go", "went", "to the movies"), "faire": ("du sport", "do", "did", "sport"),
 "venir": ("à la fête", "come", "came", "to the party"), "revenir": ("de vacances", "come", "came", "back from vacation"),
 "vouloir": ("une glace", "want", "wanted", "an ice cream"), "savoir": ("la réponse", "know", "knew", "the answer"),
 "connaître": ("Marie", "know", "knew", "Marie"), "prendre": ("le bus", "take", "took", "the bus"), "apprendre": ("l’anglais", "learn", "learned", "English"),
 "comprendre": ("la leçon", "understand", "understood", "the lesson"), "mettre": ("la table", "set", "set", "the table"),
 "dire": ("la vérité", "tell", "told", "the truth"), "lire": ("un livre", "read", "read", "a book"), "écrire": ("une lettre", "write", "wrote", "a letter"),
 "voir": ("un film", "see", "saw", "a movie"), "boire": ("de l’eau", "drink", "drank", "water"), "sortir": ("avec des amis", "go", "went", "out with friends"),
 "partir": ("en vacances", "go", "went", "on vacation"), "dormir": ("huit heures", "sleep", "slept", "for eight hours"),
 "courir": ("dans le parc", "run", "ran", "in the park"), "ouvrir": ("la fenêtre", "open", "opened", "the window"),
 "offrir": ("des fleurs", "give", "gave", "flowers"), "recevoir": ("un cadeau", "get", "got", "a present"), "croire": ("l’histoire", "believe", "believed", "the story"),
 "vivre": ("à Lyon", "live", "lived", "in Lyon"), "suivre": ("les instructions", "follow", "followed", "the instructions"),
 "monter": ("dans le train", "get", "got", "on the train"), "conduire": ("prudemment", "drive", "drove", "carefully"),
 "recycler": ("le plastique", "recycle", "recycled", "plastic"), "protéger": ("la nature", "protect", "protected", "nature"),
 "économiser": ("de l’argent", "save", "saved", "money"), "fermer": ("la porte", "close", "closed", "the door"),
 "préparer": ("le dîner", "make", "made", "dinner"), "ranger": ("la chambre", "tidy", "tidied", "the bedroom"),
 "nettoyer": ("la cuisine", "clean", "cleaned", "the kitchen"), "inviter": ("des amis", "invite", "invited", "friends"),
 "aider": ("à la maison", "help", "helped", "at home"), "gagner": ("le match", "win", "won", "the match"), "marcher": ("dans le parc", "walk", "walked", "in the park"),
 "dessiner": ("un chat", "draw", "drew", "a cat"), "rencontrer": ("des amis", "meet", "met", "friends"),
 "utiliser": ("un dictionnaire", "use", "used", "a dictionary"), "téléphoner": ("à Paul", "phone", "phoned", "Paul"),
 "quitter": ("la maison", "leave", "left", "home"), "montrer": ("les photos", "show", "showed", "the photos"),
 "expliquer": ("la règle", "explain", "explained", "the rule"), "demander": ("le chemin", "ask", "asked", "the way"),
 "raconter": ("une histoire", "tell", "told", "a story"), "rendre": ("les livres", "return", "returned", "the books"),
 "construire": ("une cabane", "build", "built", "a hut"), "découvrir": ("une plage", "discover", "discovered", "a beach"),
 "servir": ("la soupe", "serve", "served", "the soup"), "essayer": ("la robe", "try", "tried", "on the dress"),
}
ER = ["parler", "habiter", "travailler", "écouter", "regarder", "jouer", "chanter", "danser", "arriver", "rester", "entrer", "rentrer", "tomber",
      "visiter", "donner", "trouver", "porter", "oublier", "étudier", "penser", "chercher", "fermer", "préparer", "inviter", "aider", "gagner",
      "marcher", "dessiner", "rencontrer", "utiliser", "téléphoner", "quitter", "montrer", "expliquer", "demander", "raconter", "recycler", "économiser"]
ER_SPELL = ["manger", "nager", "voyager", "ranger", "commencer", "acheter", "préférer", "appeler", "payer", "envoyer", "nettoyer", "essayer", "protéger"]
IR = ["finir", "choisir", "réussir", "grandir", "remplir"]
RE = ["vendre", "attendre", "répondre", "entendre", "perdre", "descendre", "rendre"]
IRR = ["être", "avoir", "aller", "faire", "venir", "vouloir", "savoir", "connaître", "prendre", "apprendre", "comprendre", "mettre", "dire", "lire",
       "écrire", "voir", "boire", "sortir", "partir", "dormir", "courir", "ouvrir", "offrir", "recevoir", "croire", "vivre", "suivre", "conduire",
       "construire", "découvrir", "servir", "revenir"]
ETRE_V = [v for v in FR if v in V and V[v]["aux"] == "être"]
ALL = list(FR)
STATIVE = {"être", "avoir", "savoir", "connaître", "vouloir", "préférer", "croire", "comprendre", "vivre", "habiter"}

MARK = {"pres": ["tous les jours", "le samedi", "d’habitude"], "pc": ["hier", "la semaine dernière", "samedi dernier", "hier soir"],
        "imp": ["autrefois", "chaque été", "à l’époque"], "fut": ["demain", "l’année prochaine", "la semaine prochaine"],
        "cond": ["avec plus de temps", "sans problème", "dans ce cas"], "pqp": ["avant le cours", "avant la fête"],
        "near": ["demain", "ce soir", "ce week-end"], "subj": [""]}


def comp(v, t="pres"):
    return FR[v][0]


def _fill(R, v, t, s, g, p, ans_form):
    """sentence with ____ ; returns (sentence, answer, wrap) where wrap(form) gives the option text"""
    mk_ = R.choice(MARK.get(t, [""])) if not (t == "pres" and v in STATIVE) else ""
    c = comp(v, t)
    tail = c + ((" " + mk_) if mk_ else "")
    if s == "Je":
        sent = "____ %s." % tail
        wrap = lambda f: el("Je", f)
    else:
        sent = "%s ____ %s." % (s, tail)
        wrap = lambda f: f
    return sent, wrap(ans_form), wrap


def conj_maker(verbs, tenses, mode="fill", show_tense=True, note=None):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if v not in V:
            return None
        p, s, s_en, g = subj(R)
        if t in ("pc", "pqp") and etre(v) and g == "?":
            gg = "m"
        else:
            gg = g if g != "?" else "m"
        ans = form(v, t, p, gg)
        wr = [form(v, t, x, gg) for x in PERS if form(v, t, x, gg) != ans]
        for t2 in ("pres", "imp", "fut", "cond", "pc"):
            if t2 != t:
                wr.append(form(v, t2, p, gg))
        if t == "pres":
            r = reg_pres(v, p)
            if r and r != ans:
                wr += [r, r]
        if t in ("pc", "pqp"):
            aux_w = V["avoir" if etre(v) else "être"]["pres" if t == "pc" else "imp"][p]
            pp = V[v]["pp"]
            wr += [aux_w + " " + (agree(pp, gg, p in (3, 4, 5)) if not etre(v) else pp),
                   ans.split(" ")[0] + " " + wrong_pp(v), V["avoir" if not etre(v) else "être"]["pres" if t == "pqp" else "imp"][p] + " " + ans.split(" ", 1)[1]]
            if etre(v) and g != "?" and agree(pp, gg, p in (3, 4, 5)) != pp:
                wr.append(ans.split(" ")[0] + " " + pp)
        if t == "near":
            wr += [V["aller"]["pres"][p] + " " + V[v]["pres"][p], V["aller"]["pres"][(p + 1) % 6] + " " + v, "va " + v if p != 2 else "vont " + v]
        if mode == "fill":
            sent, A, wrap = _fill(R, v, t, s, g, p, ans)
            q = "Choose the correct %sform of %s: %s" % ((TNAME[t] + " ") if show_tense else "", b(v), b(sent))
            opts = [wrap(w) for w in wr]
        else:
            A = ans
            q = "What is the %s of %s for %s?" % (TNAME[t], b(v), b(s.lower() if s in ("Je", "Tu", "Il", "Elle", "On", "Nous", "Vous", "Ils", "Elles") else s))
            opts = wr
        w = near(A, opts, R)
        pn = PNAME[p].split(" (")[0]
        if s in ("Je", "Tu", "Il", "Elle", "On", "Nous", "Vous", "Ils", "Elles"):
            e = "The %s of %s for %s is %s." % (TNAME[t], b(v), b(s.lower()), b(ans))
        else:
            e = "%s = %s, so the %s of %s is %s." % (s, pn, TNAME[t], b(v), b(ans))
        if t in ("pc", "pqp"):
            e += " %s takes %s%s." % (b(v), b("être") if etre(v) else b("avoir"),
                                       (", so the participle agrees with the subject" if etre(v) and g != "?" else
                                        " (add -e for a female speaker, -s for plural)" if etre(v) else ""))
        if note and v in note:
            e += " " + note[v]
        return item(q, A, w, e)
    return mk


def tense_id_maker(verbs, tenses):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if v not in V:
            return None
        p = R.choice(PERS)
        f = form(v, t, p)
        for t2 in ("pres", "imp", "fut", "cond", "subj", "pc", "pqp"):
            if t2 != t and any(form(v, t2, x) == f for x in PERS):
                return None
        names = [TNAME[x] for x in ("pres", "imp", "fut", "cond", "subj", "pc", "pqp") if x != t]
        w = near(TNAME[t], names, R)
        return item("Which tense is %s (from %s)?" % (b(f), b(v)), TNAME[t], w, "%s is the %s of %s (%s)." % (b(f), TNAME[t], b(v), PNAME[p]), en=True)
    return mk


def person_id_maker(verbs, tenses):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        if v not in V:
            return None
        p = R.choice(PERS)
        f = form(v, t, p)
        ps = [x for x in PERS if form(v, t, x) == f]
        good = [s for s in SUBJ if s[0] in ps]
        bad = [s for s in SUBJ if s[0] not in ps]
        if not good or len({s[0] for s in bad}) < 3:
            return None
        a = R.choice(good)
        seen, w = set(), []
        for s in R.sample(bad, len(bad)):
            if s[0] not in seen:
                seen.add(s[0]); w.append(s[1])
        return item("Which subject goes with %s (%s of %s)?" % (b(f), TNAME[t], b(v)), a[1], w,
                    "%s is the %s form, so it goes with %s." % (b(f), PNAME[a[0]].split(" (")[0], b(a[1])))
    return mk


# ------------------------------------------------------------------ nouns, articles
def gender_of(art, n):
    if art == "le":
        return "m"
    if art == "la":
        return "f"
    return "f" if n in VOC.FEM_L else "m"


def nouns():
    out = []
    for key, (_, words, _) in VOC.THEMES.items():
        for fr, en in words:
            m = re.match(r"^(le|la) ([\wéèêàâîôûçœ-]+)$", fr)
            if m:
                out.append((m.group(1), m.group(2), en, gender_of(m.group(1), m.group(2))))
                continue
            m = re.match(r"^l’([\wéèêàâîôûçœ-]+)$", fr)
            if m and en.startswith("the "):
                out.append(("l’", m.group(1), en, gender_of("l’", m.group(1))))
    return list(dict.fromkeys(out))


def article_maker(kind="def"):
    NS = nouns()
    def mk(R):
        art, n, en, g = R.choice(NS)
        if n in COMMON_GENDER and art != "l’":
            return None
        if n in COMMON_GENDER and kind != "def":
            return None
        en0 = en.replace("the ", "")
        if kind == "def":
            q = "Choose the correct article: %s (%s)" % (b("____ " + n), en)
            ans = art
            opts = ["le", "la", "l’", "les"]
            if art == "l’":
                e = "%s starts with a vowel sound, so %s becomes %s: %s." % (b(n), b("le / la"), b("l’"), b("l’" + n))
            else:
                e = "%s is %s, so it takes %s." % (b(n), "masculine" if g == "m" else "feminine", b(art))
            return item(q, ans, [o for o in opts if o != ans], e)
        if not en.startswith("the ") or n in UNCOUNT:
            return None
        q = "Choose the correct article: %s (%s)" % (b("____ " + n), a_an(en0))
        ans = "un" if g == "m" else "une"
        return item(q, ans, [o for o in ("un", "une", "des", "de") if o != ans],
                    "%s is %s: %s." % (b(n), "masculine" if g == "m" else "feminine", b(ans + " " + n)))
    return mk


UNCOUNT = {"riz", "pain", "lait", "eau", "fromage", "viande", "jambon", "café", "thé", "chocolat", "pollution", "énergie", "électricité",
           "sommeil", "recyclage", "gaspillage", "plastique", "papier", "verre", "air", "neige", "pluie", "vent", "soleil", "brouillard",
           "foot", "basket", "tennis", "rugby", "ski", "natation", "danse", "musique", "lecture", "équitation", "santé", "régime", "harcèlement",
           "sécurité", "circulation", "déforestation", "sécheresse", "réchauffement", "changement", "climat", "salaire", "avenir",
           "nord", "sud", "est", "ouest", "météo", "température", "printemps", "français", "géographie", "environnement", "fièvre", "toux", "grippe", "gorge",
           "dessin", "anglais", "histoire", "informatique", "récré", "argent", "ciel", "mer", "campagne"}


def a_an(en):
    return ("an " if en[:1].lower() in "aeiou" else "a ") + en


def gender_maker():
    NS = [x for x in nouns() if x[1] not in COMMON_GENDER]
    def mk(R):
        art, n, en, g = R.choice(NS)
        gw = "masculine" if g == "m" else "feminine"
        hint = ""
        if n.endswith(("tion", "sion", "té", "ette", "ence", "ance")) and g == "f":
            hint = " Nouns ending in -tion, -sion, -té and -ette are usually feminine."
        elif n.endswith(("age", "ment", "eau", "isme")) and g == "m":
            hint = " Nouns ending in -age, -ment, -eau and -isme are usually masculine."
        elif n.endswith("e") and g == "m":
            hint = " Not every noun ending in -e is feminine."
        q = "Is %s (%s) masculine or feminine?" % (b(n), en)
        w = ["feminine" if g == "m" else "masculine", "both, it can change", "neither, it is neuter"]
        how = ("We say %s, so it is %s." % (b(("un " if g == "m" else "une ") + n), gw))
        return item(q, gw, w, how + hint, en=True)
    return mk


def plural(n):
    irr = {"œil": "yeux", "travail": "travaux", "bijou": "bijoux", "genou": "genoux", "chou": "choux", "jeu": "jeux", "pneu": "pneus", "bleu": "bleus"}
    if n in irr:
        return irr[n]
    if n.endswith(("s", "x", "z")):
        return n
    if n.endswith(("eau", "au", "eu")):
        return n + "x"
    if n.endswith("al") and n not in ("festival", "carnaval", "bal"):
        return n[:-2] + "aux"
    return n + "s"


def plural_maker():
    NS = [x for x in nouns() if "-" not in x[1] and x[1] not in UNCOUNT]
    def mk(R):
        art, n, en, g = R.choice(NS)
        pl = "les " + plural(n)
        sg_art = art + n if art == "l’" else art + " "
        w = ["les " + n, (art + plural(n)) if art == "l’" else art + " " + plural(n), "des " + n]
        if plural(n) != n + "s":
            w.append("les " + n + "s")
        elif not n.endswith("e"):
            w.append("les " + n + "es")
        else:
            w.append("le " + plural(n) if art != "le" else "la " + plural(n))
        rule = ("-eau / -eu adds -x" if n.endswith(("eau", "eu", "au")) else "-al becomes -aux" if plural(n).endswith("aux") and n.endswith("al") else
                "nouns ending in -s, -x or -z don’t change" if n.endswith(("s", "x", "z")) else "add -s (it is not pronounced)")
        joined = "%s → %s" % (b(art + n if art == "l’" else art + " " + n), b(pl))
        return item("What is the plural of %s (%s)?" % (b(art + n if art == "l’" else art + " " + n), en), pl, near(pl, [x for x in w if x != pl], R),
                    "Plural: %s, and the article becomes %s: %s." % (rule, b("les"), joined))
    return mk


# ------------------------------------------------------------------ adjectives
# (m sg, f sg, m pl, f pl, English, goes before the noun)
ADJ = [("grand", "grande", "grands", "grandes", "tall, big", True), ("petit", "petite", "petits", "petites", "small", True),
       ("intelligent", "intelligente", "intelligents", "intelligentes", "intelligent", False), ("content", "contente", "contents", "contentes", "happy", False),
       ("timide", "timide", "timides", "timides", "shy", False), ("sympa", "sympa", "sympas", "sympas", "nice", False),
       ("sportif", "sportive", "sportifs", "sportives", "sporty", False), ("actif", "active", "actifs", "actives", "active", False),
       ("paresseux", "paresseuse", "paresseux", "paresseuses", "lazy", False), ("heureux", "heureuse", "heureux", "heureuses", "happy", False),
       ("sérieux", "sérieuse", "sérieux", "sérieuses", "serious", False), ("ennuyeux", "ennuyeuse", "ennuyeux", "ennuyeuses", "boring", False),
       ("travailleur", "travailleuse", "travailleurs", "travailleuses", "hard-working", False), ("bavard", "bavarde", "bavards", "bavardes", "talkative", False),
       ("gentil", "gentille", "gentils", "gentilles", "kind", True), ("cruel", "cruelle", "cruels", "cruelles", "cruel", False),
       ("canadien", "canadienne", "canadiens", "canadiennes", "Canadian", False), ("italien", "italienne", "italiens", "italiennes", "Italian", False),
       ("beau", "belle", "beaux", "belles", "beautiful", True), ("nouveau", "nouvelle", "nouveaux", "nouvelles", "new", True),
       ("vieux", "vieille", "vieux", "vieilles", "old", True), ("blanc", "blanche", "blancs", "blanches", "white", False),
       ("long", "longue", "longs", "longues", "long", True), ("noir", "noire", "noirs", "noires", "black", False), ("vert", "verte", "verts", "vertes", "green", False),
       ("bleu", "bleue", "bleus", "bleues", "blue", False), ("rouge", "rouge", "rouges", "rouges", "red", False), ("jaune", "jaune", "jaunes", "jaunes", "yellow", False),
       ("cher", "chère", "chers", "chères", "expensive", False), ("délicieux", "délicieuse", "délicieux", "délicieuses", "delicious", False),
       ("français", "française", "français", "françaises", "French", False), ("anglais", "anglaise", "anglais", "anglaises", "English", False),
       ("drôle", "drôle", "drôles", "drôles", "funny", False), ("moderne", "moderne", "modernes", "modernes", "modern", False),
       ("joli", "jolie", "jolis", "jolies", "pretty", True), ("fatigué", "fatiguée", "fatigués", "fatiguées", "tired", False)]
PEOPLE_N = {"garçon": "m", "fille": "f", "professeur": "m", "voisine": "f", "frère": "m", "sœur": "f", "cousin": "m", "cousine": "f", "homme": "m", "femme": "f"}
THING_N = {"livre": "m", "maison": "f", "voiture": "f", "film": "m", "chemise": "f", "robe": "f", "jardin": "m", "ville": "f", "pull": "m", "jupe": "f",
           "gâteau": "m", "tarte": "f", "vélo": "m", "rue": "f", "chapeau": "m", "chaise": "f", "exercice": "m", "leçon": "f"}
ADJ_FOR = {"grand": "PT", "petit": "PT", "intelligent": "P", "content": "P", "timide": "P", "sympa": "P", "sportif": "P", "actif": "P", "paresseux": "P",
           "heureux": "P", "sérieux": "P", "ennuyeux": "PT", "travailleur": "P", "bavard": "P", "gentil": "P", "cruel": "P", "canadien": "PT", "italien": "PT",
           "beau": "PT", "nouveau": "T", "vieux": "PT", "blanc": "T", "long": "T", "noir": "T", "vert": "T", "bleu": "T", "rouge": "T", "jaune": "T",
           "cher": "T", "délicieux": "F", "français": "PT", "anglais": "PT", "drôle": "PT", "moderne": "T", "joli": "PT", "fatigué": "P"}
FOOD_N = {"gâteau": "m", "tarte": "f"}


def adj_agree_maker():
    def mk(R):
        a = R.choice(ADJ)
        kinds = ADJ_FOR[a[0]]
        pool = {}
        if "P" in kinds:
            pool.update(PEOPLE_N)
        if "T" in kinds:
            pool.update({k: v for k, v in THING_N.items() if k not in FOOD_N})
        if "F" in kinds:
            pool.update(FOOD_N)
        n = R.choice(sorted(pool))
        g = pool[n]
        pl = R.random() < 0.5
        art = "Les" if pl else ("Le" if g == "m" else "La")
        nn = plural(n) if pl else n
        if not pl and vow(n):
            art = "L’"
        ans = a[(0 if g == "m" else 1) + (2 if pl else 0)]
        opts = [a[0], a[1], a[2], a[3], a[1] + "s"]
        if a[1] != a[0] + "e" and not a[0].endswith(("x", "au")):
            opts.append(a[0] + "e" + ("s" if pl else ""))
        sent = "%s %s %s ____." % (art, nn, "sont" if pl else "est")
        sent = sent.replace("L’ ", "L’")
        q = "Choose the adjective that agrees (%s): %s" % (a[4], b(sent))
        why = "%s %s" % ("masculine" if g == "m" else "feminine", "plural" if pl else "singular")
        tail = ""
        if a[0] == a[1]:
            tail = " Adjectives already ending in -e don’t add another -e."
        elif a[1] not in (a[0] + "e",):
            tail = " This adjective has an irregular feminine: %s → %s." % (b(a[0]), b(a[1]))
        return item(q, ans, near(ans, opts, R), "%s is %s, so the adjective is %s.%s" % (b(nn), why, b(ans), tail))
    return mk


def adj_position_maker():
    def mk(R):
        a = R.choice([x for x in ADJ if ("T" in ADJ_FOR[x[0]] or "P" in ADJ_FOR[x[0]]) and x[0] not in ("long", "nouveau")])   # both positions exist for these two
        kinds = ADJ_FOR[a[0]]
        pool = dict(THING_N) if "T" in kinds else dict(PEOPLE_N)
        n = R.choice(sorted(pool))
        g = pool[n]
        f = a[0] if g == "m" else a[1]
        if a[0] in ("beau", "nouveau", "vieux") and g == "m" and vow(n):
            f = {"beau": "bel", "nouveau": "nouvel", "vieux": "vieil"}[a[0]]
        un = "un" if g == "m" else "une"
        good = "%s %s %s" % (un, f, n) if a[5] else "%s %s %s" % (un, n, f)
        bad = "%s %s %s" % (un, n, f) if a[5] else "%s %s %s" % (un, f, n)
        other = a[1] if g == "m" else a[0]
        w = [bad, "%s %s %s" % (un, n, other) if not a[5] else "%s %s %s" % (un, other, n), "%s %s %s" % ("une" if g == "m" else "un", n if not a[5] else f, f if not a[5] else n)]
        rule = ("%s is one of the short, common adjectives that go before the noun (beauty, age, goodness, size)." % b(a[0])) if a[5] else \
               "Most adjectives, including colors and nationalities, go after the noun."
        return item("Which is correct? (%s + %s)" % (b(a[0]), b(n)), good, w, "%s: %s" % (b(good), rule))
    return mk


# ------------------------------------------------------------------ vocabulary
def vocab_makers(theme):
    title, words, phrases = VOC.THEMES[theme]
    W = list(words)
    P = list(phrases)
    m1 = pairs_maker(W, "What does <b>{t}</b> mean?", "How do you say “{g}” in French?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    m2 = pairs_maker(P, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    others = [(fr, en, k) for k, (_, ws, _) in VOC.THEMES.items() if k != theme for fr, en in ws]
    own = {x[0] for x in W}

    NW = [x for x in W if word_class(x[0]) == "n"]   # nouns only: an adjective or a verb can fit many topics

    def odd(R):
        a = R.choice(NW)
        cand = R.sample([x for x in others if x[0] not in own and word_class(x[0]) == "n"], 30)
        tags, out = [], []
        for x in cand:
            if x[2] not in tags:
                tags.append(x[2]); out.append(x[0])
            if len(out) == 3:
                break
        return item("Which word belongs to the topic “%s”?" % title, a[0], out, "%s (%s) belongs to %s." % (b(a[0]), a[1], title))
    return m1, m2, odd


# nouns with l’ that you do not count: no “un / une” question for them
NO_UN = {"eau", "électricité", "environnement", "énergie", "air", "informatique", "EPS", "équitation", "anglais", "histoire", "avenir", "est", "ouest", "été",
         "automne", "hiver"}


def gender_theme_maker(theme):
    title, words, _ = VOC.THEMES[theme]
    NS = []
    for fr, en in words:
        m = re.match(r"^(le|la) ([\wéèêàâîôûçœ-]+)$", fr)
        if m:
            NS.append((m.group(1), m.group(2), en))
        m = re.match(r"^l’([\wéèêàâîôûçœ-]+)$", fr)
        if m and en.startswith("the "):
            NS.append(("l’", m.group(1), en))
    NS = [x for x in NS if not (x[0] == "l’" and x[1] in NO_UN) and x[1] not in COMMON_GENDER]

    def mk(R):
        art, n, en = R.choice(NS)
        g = gender_of(art, n)
        if art == "l’":
            ans = ("un " if g == "m" else "une ") + n
            w = [("une " if g == "m" else "un ") + n, "des " + n, ("le " if g == "f" else "la ") + n]
            e0 = en.replace("the ", "")
            en = ("an " if e0[0] in "aeio" else "a ") + e0
        else:
            ans = art + " " + n
            w = [("le " if art == "la" else "la ") + n, "l’" + n, ("un " if art == "la" else "une ") + n]
        return item("Which is correct for “%s”?" % en, ans, w, "%s is %s: %s." % (b(n), "masculine" if g == "m" else "feminine", b(ans)))
    return mk
