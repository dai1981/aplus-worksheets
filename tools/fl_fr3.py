# -*- coding: utf-8 -*-
"""French for English speakers: makers (part 3) — reflexive verbs, past tenses, future, conditional, si clauses,
imperative, subjunctive, object pronouns, y / en, comparisons, savoir / connaître, relative pronouns, false friends,
translation and reading."""
import re
from fl_core import item, near, bank_maker
import fl_fr as S
from fl_fr import V, b, cap, el, vow, subj, low, form, PNAME, TNAME, etre, agree
from fl_fr2 import num_words


# ------------------------------------------------------------------ reflexive verbs
REFL = [("lever", "à sept heures", "get up"), ("réveiller", "tôt", "wake up"), ("coucher", "à dix heures", "go to bed"), ("habiller", "vite", "get dressed"),
        ("doucher", "le matin", "take a shower"), ("brosser", "les dents", "brush (your) teeth"), ("dépêcher", "pour partir", "hurry"),
        ("promener", "dans le parc", "go for a walk"), ("amuser", "à la fête", "have fun"), ("reposer", "le dimanche", "rest"), ("laver", "les mains", "wash (your) hands")]
RP = ["me", "te", "se", "nous", "vous", "se"]
HAS_OBJ = {"brosser", "laver"}


def rp(p, f):
    return el(RP[p], f)


def refl_maker(tenses=("pres",)):
    def mk(R):
        v, c, en = R.choice(REFL)
        t = R.choice(tenses)
        if t == "pc" and v in HAS_OBJ:
            return None
        p, s, _, g = subj(R, known=(t == "pc"))
        gg = g if g != "?" else "m"
        if t == "pc":
            pp = agree(V[v]["pp"], gg, p in (3, 4, 5))
            ans = rp(p, V["être"]["pres"][p] + " " + pp)
            wr = [V["avoir"]["pres"][p] + " " + pp, rp(p, V["avoir"]["pres"][p] + " " + V[v]["pp"]), V["être"]["pres"][p] + " " + pp,
                  rp(p, V["être"]["pres"][p] + " " + V[v]["pp"]) if pp != V[v]["pp"] else rp(p, V["être"]["pres"][p] + " " + V[v]["pp"] + "e")]
            mark = "Hier, "
        else:
            f = form(v, t, p)
            ans = rp(p, f)
            other = (p + 2) % 6
            wr = [f, rp(other, f), rp(p, form(v, t, 2 if p != 2 else 0)), el("se", f) if p not in (2, 5) else rp(0, f), rp(p, "se " + v if False else v)]
            mark = {"pres": "", "imp": "Autrefois, ", "fut": "Demain, "}[t]
        sent = "%s%s ____ %s." % (mark, low(s) if mark else s, c)
        tn = " (%s)" % TNAME[t] if t != "pres" else ""
        why = "%s is reflexive: the pronoun %s goes before the verb" % (b("se " + v if not vow(v) else "s’" + v), b(RP[p]))
        if t == "pc":
            why += "; reflexive verbs take %s and the participle agrees with the subject" % b("être")
        return item("Complete with %s%s: %s" % (b("se " + v if not vow(v) else "s’" + v), tn, b(cap(sent))), ans, near(ans, wr, R),
                    "%s: %s." % (why, b(cap(sent.replace("____", ans)))))
    return mk


ROUTINE = [("Je me réveille à sept heures.", "I wake up at seven."), ("Je me lève tout de suite.", "I get up straight away."), ("Je me douche le matin.", "I shower in the morning."),
           ("Je m’habille dans ma chambre.", "I get dressed in my bedroom."), ("Je prends le petit-déjeuner à sept heures et demie.", "I have breakfast at half past seven."),
           ("Je me brosse les dents.", "I brush my teeth."), ("Je quitte la maison à huit heures.", "I leave home at eight."), ("Je rentre à cinq heures.", "I get home at five."),
           ("Je fais mes devoirs.", "I do my homework."), ("Je dîne avec ma famille.", "I have dinner with my family."), ("Je me couche à dix heures.", "I go to bed at ten."),
           ("Je me détends devant la télé.", "I relax in front of the TV."), ("Je me peigne avant de sortir.", "I comb my hair before going out."),
           ("Je mets mon uniforme.", "I put on my uniform."), ("Je me dépêche pour ne pas rater le bus.", "I hurry so as not to miss the bus.")]


# ------------------------------------------------------------------ past participles, passé composé
def pp_maker(irregular_only=False):
    verbs = [v for v in S.FR if v in V]
    irr = [v for v in verbs if not (v.endswith("er") and V[v]["pp"] == v[:-2] + "é") and not (v.endswith("ir") and V[v]["pp"] == v[:-2] + "i")
           and not (v.endswith("re") and V[v]["pp"] == v[:-2] + "u")]
    def mk(R):
        v = R.choice(irr if irregular_only or R.random() < 0.6 else verbs)
        pp = V[v]["pp"]
        reg = v[:-2] + ("é" if v.endswith("er") else "i" if v.endswith("ir") else "u")
        w = [S.wrong_pp(v), reg if reg != pp else v[:-2] + ("u" if not v.endswith("re") else "i"), v, V[v]["pres"][2]]
        w = [x for x in w if x != pp]
        how = ("-er → -é, -ir → -i, -re → -u" if pp == reg else "it is irregular")
        return item("What is the past participle of %s?" % b(v), pp, near(pp, w, R), "%s → %s (%s)." % (b(v), b(pp), how))
    return mk


AUX_EN = {"aller": "go", "venir": "come", "arriver": "arrive", "partir": "leave", "entrer": "go in", "sortir": "go out", "monter": "go up",
          "descendre": "go down", "naître": "be born", "mourir": "die", "rester": "stay", "tomber": "fall", "rentrer": "come home", "revenir": "come back",
          "retourner": "go back", "devenir": "become"}


def aux_maker():
    verbs = [v for v in S.FR if v in V and v not in ("descendre", "monter")]
    def mk(R):
        v = R.choice(S.ETRE_V if R.random() < 0.5 else verbs)
        e = etre(v)
        ans = "être" if e else "avoir"
        why = ("%s is one of the verbs of movement / change of state that use %s (Dr & Mrs Vandertramp)." % (b(v), b("être")) if e else
               "Most verbs, including %s, use %s." % (b(v), b("avoir")))
        return item("Which auxiliary does %s use in the passé composé?" % b(v), ans, ["avoir" if e else "être", "aller", "faire"], why, en=False)
    return mk


def pc_agree_maker():
    def mk(R):
        v = R.choice([x for x in S.ETRE_V if x not in ("descendre", "monter")])
        p, s, _, g = subj(R, known=True)
        pl = p in (3, 4, 5)
        pp = agree(V[v]["pp"], g, pl)
        aux = V["être"]["pres"][p]
        ans = aux + " " + pp
        forms = {agree(V[v]["pp"], gg, pp_) for gg in "mf" for pp_ in (False, True)}
        w = [aux + " " + x for x in sorted(forms) if x != pp] + [V["avoir"]["pres"][p] + " " + V[v]["pp"]]
        sent = "%s ____ %s %s." % (s, S.comp(v), R.choice(["hier", "samedi dernier", "la semaine dernière"]))
        return item("Complete with the passé composé of %s: %s" % (b(v), b(sent)), ans, near(ans, w, R),
                    "%s takes %s, so the participle agrees with %s (%s %s): %s." % (b(v), b("être"), b(s), "feminine" if g == "f" else "masculine",
                                                                                 "plural" if pl else "singular", b(ans)))
    return mk


# ------------------------------------------------------------------ passé composé vs imparfait
PI = [  # sentence with ____ (verb), verb, person, tense, reason, gender
    ("Hier, j’____ (manger) au restaurant.", "manger", 0, "pc", "a single finished action (hier)", "m"),
    ("Quand j’étais petit, je ____ (jouer) au parc tous les jours.", "jouer", 0, "imp", "a habit in the past", "m"),
    ("Samedi dernier, mes amis ____ (aller) à la plage.", "aller", 5, "pc", "a finished event at a specific time", "m"),
    ("Quand elle était jeune, ma grand-mère ____ (habiter) à la campagne.", "habiter", 2, "imp", "background in the past", "f"),
    ("Il ____ (faire) beau et les oiseaux chantaient.", "faire", 2, "imp", "a description of the weather in the past", "m"),
    ("Je ____ (lire) quand le téléphone a sonné.", "lire", 0, "imp", "an action in progress that was interrupted", "m"),
    ("Je lisais quand le téléphone ____ (sonner).", "sonner", 2, "pc", "the action that interrupted", "m"),
    ("En 2015, nous ____ (voyager) au Canada.", "voyager", 3, "pc", "a finished event with a date", "m"),
    ("Tous les étés, nous ____ (aller) à la mer.", "aller", 3, "imp", "a repeated action in the past", "m"),
    ("Hier soir, j’____ (voir) un film.", "voir", 0, "pc", "a single finished action (hier soir)", "m"),
    ("Ma maison ____ (être) grande et il y avait un jardin.", "être", 2, "imp", "a description in the past", "f"),
    ("Soudain, le chien ____ (partir) en courant.", "partir", 2, "pc", "a sudden action (soudain)", "m"),
    ("À dix ans, je ____ (faire) du judo.", "faire", 0, "imp", "a habit at that age", "m"),
    ("La semaine dernière, tu ____ (écrire) à la directrice.", "écrire", 1, "pc", "a finished action last week", "m"),
    ("Avant, mes parents ____ (travailler) dans une banque.", "travailler", 5, "imp", "how things used to be", "m"),
    ("L’année dernière, j’____ (apprendre) à nager.", "apprendre", 0, "pc", "a completed achievement", "m"),
    ("Mon grand-père ____ (avoir) les cheveux noirs quand il était jeune.", "avoir", 2, "imp", "a description in the past", "m"),
    ("Hier, j’____ (avoir) un examen.", "avoir", 0, "pc", "a single event yesterday", "m"),
    ("Quand je suis arrivé, mes frères ____ (dormir).", "dormir", 5, "imp", "what was going on at that moment", "m"),
    ("Quand le réveil a sonné, je me ____ (lever).", "lever", 0, "pc", "an action that followed another", "m"),
    ("À cette époque, nous ____ (prendre) d’habitude des céréales.", "prendre", 3, "imp", "a habit in the past (d’habitude)", "m"),
    ("Ce matin, nous ____ (prendre) des croissants.", "prendre", 3, "pc", "a finished action this morning", "m"),
    ("Le concert ____ (commencer) à neuf heures et a fini à onze heures.", "commencer", 2, "pc", "an event at a specific moment", "m"),
    ("Les enfants ____ (être) fatigués parce qu’il était tard.", "être", 5, "imp", "a state in the past", "m"),
    ("Mes parents se sont mariés en 2001. Ils ____ (partir) en Italie.", "partir", 5, "pc", "a one-off event", "m"),
    ("Quand j’habitais à Brest, il ____ (pleuvoir) souvent en novembre.", "pleuvoir", 2, "imp", "a repeated situation in the past", "m"),
    ("Hier, il ____ (pleuvoir) toute la journée.", "pleuvoir", 2, "pc", "a finished period of time (toute la journée)", "m"),
    ("Quand il était petit, mon chien ____ (être) très joueur.", "être", 2, "imp", "a description of character in the past", "m"),
    ("Hier soir, elles ____ (arriver) en retard à la fête.", "arriver", 5, "pc", "a single finished action", "f"),
    ("Quand j’étais petit, je ____ (vouloir) être astronaute.", "vouloir", 0, "imp", "a state of mind in the past", "m"),
    ("Trois fois, nous ____ (rater) le bus.", "rater", 3, "pc", "a counted number of times", "m"),
    ("Pendant que je cuisinais, mon père ____ (chanter).", "chanter", 2, "imp", "two actions in progress at the same time", "m"),
    ("Neil Armstrong ____ (marcher) sur la Lune en 1969.", "marcher", 2, "pc", "a historical event with a date", "m"),
    ("Quand il était petit, il n’____ (aimer) pas les légumes.", "aimer", 2, "imp", "a past like or dislike", "m"),
    ("Pendant deux heures, j’____ (étudier) pour l’examen.", "étudier", 0, "pc", "a closed period of time (pendant deux heures)", "m"),
    ("Quand elle était petite, elle ____ (aller) chaque jour à l’école à pied.", "aller", 2, "imp", "a daily habit in the past", "f"),
    ("Un jour, elle ____ (trouver) un chat dans la rue.", "trouver", 2, "pc", "a single event (un jour)", "f"),
    ("Il ____ (être) huit heures quand le film a commencé.", "être", 2, "imp", "the time in the past", "m"),
]
EXTRA = {"sonner": {"pc": "a sonné", "imp": "sonnait", "pres": "sonne", "fut": "sonnera"},
         "pleuvoir": {"pc": "a plu", "imp": "pleuvait", "pres": "pleut", "fut": "pleuvra"},
         "rater": {"pc": "avons raté", "imp": "rations", "pres": "ratons", "fut": "raterons"}}


def _f(v, t, p, g):
    if v in EXTRA:
        return EXTRA[v][t]
    if v == "lever":
        return {"pc": "suis levé", "imp": "levais", "pres": "lève", "fut": "lèverai"}[t]
    return form(v, t, p, g)


def pc_imp_maker(reason=False):
    def mk(R):
        s, v, p, t, why, g = R.choice(PI)
        ans = _f(v, t, p, g)
        other = "imp" if t == "pc" else "pc"
        if reason:
            full = re.sub(r"____ \([^)]*\)", ans, s)
            full = full.replace("j’" + ans, "j’" + ans)
            reasons = [r[4] for r in PI if r[3] == other]
            w = near(why, reasons, R)
            return item("Why is the %s used in %s?" % (TNAME[t], b(_join(full))), "it shows " + why, ["it shows " + x for x in w],
                        "%s: %s." % (cap(TNAME[t]), why), en=True)
        wr = [_f(v, other, p, g), _f(v, "pres", p, g), _f(v, "fut", p, g)]
        if v not in EXTRA and v != "lever":
            wr.append(form(v, t, (p + 1) % 6, g))
        q = "Passé composé or imperfect? %s" % b(s)
        return item(q, ans, near(ans, [w for w in wr if w and w != ans], R), "%s: %s → %s." % (cap(TNAME[t]), why, b(ans)))
    return mk


def _join(s):
    """fix elision in a filled sentence (j’ + consonant)"""
    s = re.sub(r"\bj’([^aeiouyhéèêàâîôû])", r"je \1", s)
    s = re.sub(r"\bn’([^aeiouyhéèêàâîôû])", r"ne \1", s)
    return s


# ------------------------------------------------------------------ pluperfect
PQP = [("Quand je suis arrivé, le film ____ (commencer).", "commencer", 2, "m"), ("Elle était fatiguée parce qu’elle ____ (travailler) toute la nuit.", "travailler", 2, "f"),
       ("Nous avons mangé le gâteau que tu ____ (préparer).", "préparer", 1, "m"), ("Ils étaient contents parce qu’ils ____ (gagner) le match.", "gagner", 5, "m"),
       ("Je n’ai pas pu entrer parce que j’____ (oublier) mes clés.", "oublier", 0, "m"), ("Quand nous sommes arrivés, le train ____ (partir).", "partir", 2, "m"),
       ("Il m’a dit qu’il ____ (finir) ses devoirs.", "finir", 2, "m"), ("Elles ____ déjà (sortir) quand j’ai appelé.", "sortir", 5, "f"),
       ("J’ai retrouvé le livre que j’____ (perdre).", "perdre", 0, "m"), ("Tu avais faim parce que tu ____ (ne pas manger).", "manger", 1, "m"),
       ("Le professeur a vu que nous ____ (comprendre) la leçon.", "comprendre", 3, "m"), ("Quand ma mère est rentrée, mon frère ____ (ranger) sa chambre.", "ranger", 2, "m"),
       ("Avant de venir en France, il ____ (apprendre) le français.", "apprendre", 2, "m"), ("Je savais qu’elle ____ (aller) en Italie.", "aller", 2, "f"),
       ("Ils ont dit qu’ils ____ (voir) ce film.", "voir", 5, "m"), ("Vous étiez fatigués parce que vous ____ (courir).", "courir", 4, "m")]


def pqp_maker():
    def mk(R):
        s, v, p, g = R.choice(PQP)
        neg = "(ne pas" in s
        ans = form(v, "pqp", p, g)
        if neg:
            aux, pp = ans.split(" ", 1)
            ans = "n’" + aux + " pas " + pp if vow(aux) else "ne " + aux + " pas " + pp
        if "déjà" in s:
            aux, pp = ans.split(" ", 1)
            s = s.replace("____ déjà (sortir)", "____ (sortir)")
        wr = [form(v, "pc", p, g), form(v, "imp", p, g), form(v, "pqp", (p + 1) % 6, g), V["avoir" if etre(v) else "être"]["imp"][p] + " " + V[v]["pp"]]
        if neg:
            wr = ["n’a pas mangé" if p == 2 else "n’as pas mangé", "ne mangeais pas", "n’avais mangé pas", "ne avais pas mangé"]
        return item("Complete with the pluperfect: %s" % b(s), ans, near(ans, wr, R),
                    "The pluperfect (had + past participle) shows an action that happened before another past action: imperfect of %s + participle → %s." %
                    (b("être" if etre(v) else "avoir"), b(ans)))
    return mk


# ------------------------------------------------------------------ future, conditional, si clauses
SI = [("avoir", "le temps", "aller", "au cinéma"), ("faire", "beau", "jouer", "au foot"), ("gagner", "au loto", "acheter", "une grande maison"),
      ("étudier", "plus", "avoir", "de meilleures notes"), ("avoir", "de l’argent", "voyager", "dans le monde entier"), ("partir", "maintenant", "arriver", "à l’heure"),
      ("manger", "mieux", "être", "en meilleure forme"), ("voir", "Paul", "dire", "la vérité"), ("finir", "tôt", "sortir", "avec des amis"),
      ("venir", "à la fête", "danser", "toute la nuit"), ("parler", "français", "travailler", "à Paris"), ("prendre", "le train", "arriver", "plus vite"),
      ("être", "riche", "aider", "les autres"), ("avoir", "un chien", "promener", "le chien tous les jours")]
SI_SUBJ = [(0, "je"), (1, "tu"), (2, "il"), (2, "elle"), (2, "on"), (3, "nous"), (4, "vous"), (5, "ils")]


def _subj_clause(pr, f):
    return el(pr, f) if pr == "je" else pr + " " + f


def si_maker(kind="1"):
    def mk(R):
        cv, cc, rv, rc = R.choice(SI)
        p, pr = R.choice(SI_SUBJ)
        if rv == "promener" and p != 0:
            return None
        if kind == "1":
            cf, rf = V[cv]["pres"][p], V[rv]["fut"][p]
        else:
            cf, rf = V[cv]["imp"][p], V[rv]["cond"][p]
        gap = R.choice(["c", "r"])
        si = "S’" if pr in ("il", "ils") else "Si"
        if cv == "faire":          # il fait beau: only the impersonal il
            cf, si = V[cv]["pres" if kind == "1" else "imp"][2], "S’"
        cp, cpr = (2, "il") if cv == "faire" else (p, pr)
        if gap == "c":
            sent = "%s %s ____ %s, %s %s." % (si, cpr, cc, _subj_clause(pr, rf), rc)
            ans = cf
            wr = [V[cv]["fut"][cp], V[cv]["cond"][cp], V[cv]["subj"][cp]] + ([V[cv]["imp"][cp]] if kind == "1" else [V[cv]["pres"][cp]])
        else:
            sent = "%s %s %s, %s ____ %s." % (si, _subj_clause(cpr, cf), cc, pr, rc)
            ans = rf
            # “si + présent, présent” and “si + imparfait, imparfait” are possible sentences, so these tenses are not offered
            wr = [V[rv]["fut" if kind == "2" else "cond"][p], V[rv]["subj"][p], V[rv]["fut" if kind == "1" else "cond"][(p + 1) % 6], rv]
            wr = [w for w in wr if w not in (V[rv]["pres"][p], V[rv]["imp"][p])]
        sent = re.sub(r"\s+", " ", sent).replace("S’ ", "S’")
        if "je ____" in sent:
            vs = {bool(vow(x)) for x in [ans] + wr}
            if len(vs) > 1:
                return None
            if vow(ans):
                sent = sent.replace("je ____", "j’____")
        rule = "si + present, future" if kind == "1" else "si + imperfect, conditional"
        filled = sent.replace("____", ans)
        return item("Complete the %s condition: %s" % ("real (likely)" if kind == "1" else "unreal (unlikely)", b(sent)), ans, near(ans, wr, R),
                    "Pattern: %s → %s." % (b(rule), b(filled)))
    return mk


COND_USE = [("Je ____ (vouloir) un café, s’il vous plaît.", "voudrais", ["veux", "voudrai", "voulais"], "polite request"),
            ("Tu ____ (pouvoir) m’aider ?", "pourrais", ["peux", "pourras", "pouvais"], "polite request"),
            ("À ta place, je ____ (partir) tout de suite.", "partirais", ["partirai", "pars", "partais"], "advice (à ta place)"),
            ("Vous ____ (devoir) vous reposer.", "devriez", ["devez", "devrez", "deviez"], "advice"),
            ("J’____ (aimer) visiter Rome.", "aimerais", ["aimerai", "aime", "aimais"], "a wish"),
            ("Il a dit qu’il ____ (venir) demain.", "viendrait", ["viendra", "vient", "venait"], "the future seen from the past"),
            ("Nous ____ (aimer) habiter à la mer.", "aimerions", ["aimerons", "aimons", "aimions"], "a wish"),
            ("On ____ (pouvoir) aller au cinéma ce soir.", "pourrait", ["pourra", "peut", "pouvait"], "a suggestion"),
            ("Elle a promis qu’elle ____ (téléphoner).", "téléphonerait", ["téléphonera", "téléphone", "téléphonait"], "the future seen from the past"),
            ("Il ____ (falloir) recycler plus.", "faudrait", ["faudra", "faut", "fallait"], "a suggestion (il faudrait)"),
            ("Je ____ (préférer) rester ici.", "préférerais", ["préférerai", "préfère", "préférais"], "a polite preference"),
            ("Vous ____ (avoir) l’heure, s’il vous plaît ?", "auriez", ["aurez", "avez", "aviez"], "polite request")]


# ------------------------------------------------------------------ imperative
IMPV = ["parler", "écouter", "regarder", "fermer", "ouvrir", "écrire", "lire", "manger", "boire", "venir", "dire", "faire", "mettre", "prendre", "sortir",
        "aller", "attendre", "finir", "choisir", "répondre", "ranger", "préparer", "aider", "être", "avoir", "téléphoner", "chercher", "descendre", "utiliser", "suivre"]
IMPV_C = {"être": "sage", "avoir": "de la patience", "aller": "au lit", "venir": "ici", "sortir": "tout de suite", "descendre": "vite", "ouvrir": "le livre",
          "fermer": "la porte", "parler": "plus fort", "écouter": "bien", "regarder": "le tableau", "écrire": "ton nom", "lire": "le texte", "manger": "des légumes",
          "boire": "de l’eau", "dire": "la vérité", "faire": "attention", "mettre": "ton manteau", "prendre": "le bus", "attendre": "ici", "finir": "ton assiette",
          "choisir": "un livre", "répondre": "à la question", "ranger": "ta chambre", "préparer": "ton sac", "aider": "ta sœur", "téléphoner": "à ta mère",
          "chercher": "le mot", "utiliser": "un crayon", "suivre": "le guide"}


def imper_maker(kinds=("tu", "nous", "vous"), neg=False):
    def mk(R):
        v = R.choice(IMPV)
        k = R.choice(kinds)
        i = {"tu": 0, "nous": 1, "vous": 2}[k]
        p = {"tu": 1, "nous": 3, "vous": 4}[k]
        f = V[v]["imper"][i]
        c = IMPV_C[v]
        if k != "tu":
            c = c.replace("ton ", "votre " if k == "vous" else "notre ").replace("ta ", "votre " if k == "vous" else "notre ").replace(" tes ", " vos ")
            if v == "être":
                c = "sages"
        if neg:          # after a negative, du / de la / des / un become de
            c = {"de la patience": "de patience", "des légumes": "de légumes", "de l’eau": "d’eau", "un livre": "de livre", "un crayon": "de crayon"}.get(c, c)
        ans = ("Ne " + f + " pas" if not vow(f) else "N’" + f + " pas") if neg else cap(f)
        pres = V[v]["pres"][p]
        if neg:
            wr = ["Ne pas " + f, ("Ne " if not vow(pres) else "N’") + pres + " pas" if pres != f else "Pas " + f, "Ne " + v + " pas", cap(f) + " pas"]
        else:
            wr = [cap(pres) if pres != f else ("Tu " + pres if k == "tu" else cap(V[v]["fut"][p])), cap(v), cap(V[v]["imper"][(i + 1) % 3]),
                  "Tu " + pres if k == "tu" and pres != f else cap(V[v]["fut"][p])]
        who = {"tu": "a friend", "nous": "your group (let’s …)", "vous": "a teacher or a group"}[k]
        sent = "____ %s !" % c
        why = {"tu": "The tu command is the tu form of the present without tu%s" % (" (and -er verbs drop the -s)" if v.endswith("er") or v == "aller" else ""),
               "nous": "The nous command is the nous form without nous", "vous": "The vous command is the vous form without vous"}[k]
        if v in ("être", "avoir"):
            why = "%s has an irregular imperative" % b(v)
        if neg:
            why += "; for a negative command put %s around the verb" % b("ne … pas")
        return item("%s command to %s with %s: %s" % ("Negative" if neg else "Give a", who, b(v), b(sent)), ans, near(ans, [w for w in wr if w != ans], R),
                    "%s: %s." % (why, b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ subjunctive
SUBJ_T = [("Il faut que", "it is necessary", "necessity"), ("Je veux que", "I want", "a wish"), ("Mes parents veulent que", "my parents want", "a wish"),
          ("Je suis content que", "I am happy", "an emotion"), ("Bien que", "although", "bien que"), ("Pour que", "so that", "pour que"),
          ("Avant que", "before", "avant que"), ("Il est important que", "it is important", "an impersonal expression"),
          ("Je doute que", "I doubt", "doubt"), ("Je ne pense pas que", "I don’t think", "doubt"), ("Le professeur exige que", "the teacher demands", "a demand"),
          ("Il est possible que", "it is possible", "possibility"), ("J’ai peur que", "I am afraid", "fear"), ("Je préfère que", "I prefer", "a preference"),
          ("Il vaut mieux que", "it is better", "an impersonal expression")]
IND_T = [("Je pense que", "I think", "belief"), ("Je sais que", "I know", "certainty"), ("Il est certain que", "it is certain", "certainty"),
         ("J’espère que", "I hope", "hope (espérer takes the indicative)"), ("Je crois que", "I believe", "belief"),
         ("Il est évident que", "it is obvious", "certainty"), ("Il est sûr que", "it is sure", "certainty")]
SUBJ_V = ["venir", "étudier", "manger", "écrire", "faire", "avoir", "être", "aller", "sortir", "dire", "partir", "finir", "prendre", "lire", "boire",
          "savoir", "pouvoir", "vouloir", "attendre", "comprendre", "mettre", "choisir", "répondre", "travailler", "ranger", "rentrer"]
SUBJ_P = [(0, "je"), (1, "tu"), (2, "il"), (2, "elle"), (3, "nous"), (4, "vous"), (5, "ils"), (5, "elles")]
SUBJ_C = {"venir": "à la fête", "étudier": "pour l’examen", "manger": "des légumes", "écrire": "une lettre", "faire": "ses devoirs", "avoir": "de la chance",
          "être": "à l’heure", "aller": "chez le médecin", "sortir": "ce soir", "dire": "la vérité", "partir": "en vacances", "finir": "le projet",
          "prendre": "le bus", "lire": "ce livre", "boire": "de l’eau", "savoir": "la réponse", "pouvoir": "venir", "vouloir": "venir", "attendre": "un peu",
          "comprendre": "la leçon", "mettre": "un manteau", "choisir": "un cadeau", "répondre": "vite", "travailler": "plus", "ranger": "la chambre", "rentrer": "tôt"}


def _que(trig, pr):
    if pr in ("il", "elle", "ils", "elles", "on"):
        return trig[:-3] + "qu’" + pr
    return trig + " " + pr


def subj_maker(with_ind=True):
    def mk(R):
        use_ind = with_ind and R.random() < 0.3
        tr, en, why = R.choice(IND_T if use_ind else SUBJ_T)
        v = R.choice(SUBJ_V)
        p, pr = R.choice(SUBJ_P)
        if tr.startswith(("Je ", "J’")) and p == 0:
            return None
        if tr.startswith("Mes parents") and p == 5:
            return None
        if v in ("pouvoir", "vouloir", "savoir") and tr in ("Pour que", "Avant que", "Je veux que", "Mes parents veulent que", "Le professeur exige que", "Je préfère que", "Il faut que"):
            return None
        c = SUBJ_C[v].replace("ses devoirs", {0: "mes devoirs", 1: "tes devoirs", 3: "nos devoirs", 4: "vos devoirs"}.get(p, "ses devoirs"))
        tail = "."
        lead = ""
        if tr == "Pour que":
            lead, tr_ = "Le professeur explique tout ", "pour que"
        elif tr == "Avant que":
            lead, tr_ = "Il faut tout préparer ", "avant que"
        else:
            tr_ = tr
        if tr == "Bien que":
            tail = ", c’est difficile."
        ans = V[v]["pres" if use_ind else "subj"][p]
        head = lead + _que(tr_, pr)
        sent = "%s ____ %s%s" % (head, c, tail)
        if pr == "je" and S.vow(ans):
            sent = sent.replace("je ____", "j’____")
        wr = [V[v]["subj" if use_ind else "pres"][p], v, V[v]["subj" if not use_ind else "pres"][(p + 1) % 6]]
        # after an indicative trigger the future and the imperfect are correct too, so they are never wrong options there
        wr += [V[v]["subj"][(p + 1) % 6]] if use_ind else [V[v]["fut"][p], V[v]["imp"][p]]
        wr = [w for w in wr if w != ans]
        if pr == "je" and any(S.vow(w) != S.vow(ans) for w in wr):
            return None
        if use_ind:
            ex = "%s expresses %s, so it takes the indicative: %s." % (b(tr), why, b(sent.replace("____", ans)))
        else:
            ex = "%s (%s) triggers the subjunctive: %s." % (b(tr), why, b(sent.replace("____", ans)))
        q = ("Indicative or subjunctive? Complete with %s: %s" if with_ind else "Complete with the present subjunctive of %s: %s") % (b(v), b(sent))
        return item(q, ans, near(ans, wr, R), ex)
    return mk


def subj_form_maker():
    def mk(R):
        v = R.choice(SUBJ_V + ["parler", "vendre", "dormir", "boire", "recevoir", "venir", "prendre"])
        p = R.choice(S.PERS)
        ans = V[v]["subj"][p]
        ils = V[v]["pres"][5]
        wr = [V[v]["pres"][p], V[v]["imp"][p], V[v]["subj"][(p + 1) % 6], V[v]["fut"][p]]
        reg = ils[:-3] + "e es e ions iez ent".split()[p] if ils.endswith("ent") else None
        if reg == ans:
            how = "take the ils form %s, drop -ent and add -e, -es, -e, -ions, -iez, -ent" % b(ils)
        else:
            how = "this verb has an irregular subjunctive stem"
        wr = [w for w in wr if w != ans]
        return item("What is the present subjunctive of %s for %s?" % (b(v), b(("qu’" if S.PRON[p][0] in "ieo" else "que ") + S.PRON[p])), ans, near(ans, wr, R),
                    "To form it, %s: %s." % (how, b(ans)))
    return mk


# ------------------------------------------------------------------ object pronouns, y, en
COD = [("la télé", "regarder", "f"), ("le journal", "lire", "m"), ("les devoirs", "faire", "pl"), ("la radio", "écouter", "f"), ("le bus", "prendre", "m"),
       ("les fleurs", "acheter", "pl"), ("ta sœur", "aider", "f"), ("ton frère", "attendre", "m"), ("tes cousins", "inviter", "pl"), ("la porte", "fermer", "f"),
       ("le gâteau", "manger", "m"), ("les clés", "chercher", "pl"), ("la musique", "aimer", "f"), ("le film", "voir", "m"), ("les photos", "montrer", "pl"),
       ("ce livre", "connaître", "m"), ("la vaisselle", "faire", "f"), ("le français", "parler", "m"), ("les chaussures", "mettre", "pl"), ("la leçon", "comprendre", "f")]
COI = [("à ta mère", "parler", "sg"), ("à tes parents", "téléphoner", "pl"), ("au professeur", "répondre", "sg"), ("à tes amis", "écrire", "pl"),
       ("à ton grand-père", "rendre visite", "sg"), ("à tes voisins", "dire bonjour", "pl"), ("à Léa", "envoyer un message", "sg"), ("à tes cousins", "montrer les photos", "pl"),
       ("à ton frère", "donner le livre", "sg"), ("à tes grands-parents", "offrir des fleurs", "pl")]
Y = [("à la piscine", "aller"), ("au cinéma", "aller"), ("à Paris", "habiter"), ("en France", "aller"), ("au parc", "jouer"), ("à la plage", "aller"),
     ("au Canada", "habiter"), ("à l’école", "aller"), ("à ton examen", "penser"), ("au collège", "aller")]
EN = [("du pain", "acheter", ""), ("de l’eau", "boire", ""), ("des frères", "avoir", "deux"), ("des légumes", "manger", ""), ("du sport", "faire", ""),
      ("des livres", "lire", "beaucoup"), ("de la musique", "écouter", ""), ("des chats", "avoir", "trois"), ("des pommes", "acheter", "six"),
      ("du café", "boire", ""), ("des amis", "avoir", "beaucoup"), ("de la confiture", "manger", "")]
YOUR = {"ta ": "ma ", "ton ": "mon ", "tes ": "mes ", "à ta ": "à ma ", "à ton ": "à mon ", "à tes ": "à mes "}


def _mine(s):
    for a, b_ in YOUR.items():
        if s.startswith(a):
            return b_ + s[len(a):]
    return s


def _je(chunk):
    return el("je", chunk)


QA = [(1, 0, "Tu", "je"), (4, 3, "Vous", "nous"), (2, 2, "Il", "il"), (5, 5, "Elles", "elles")]


def _ans(sub, chunk, neg, tail=""):
    """subject + (ne) pronoun-verb (pas) + tail, with elision"""
    if neg:
        core = el("ne", chunk) + " pas"
    else:
        core = chunk
    s_ = el(sub, core) if sub == "je" else sub + " " + core
    return s_ + tail


def pronoun_maker(kinds=("cod",)):
    def mk(R):
        k = R.choice(kinds)
        qp, ap, qs, asub = R.choice(QA)
        neg = R.random() < 0.3
        yes = "Non, " if neg else "Oui, "
        if k == "cod":
            o, v, g = R.choice(COD)
            if qp in (2, 5) and o.startswith(("ta ", "ton ", "tes ")):
                o = o.replace("ta ", "sa ").replace("ton ", "son ").replace("tes ", "ses ") if qp == 2 else o.replace("ta ", "leur ").replace("ton ", "leur ").replace("tes ", "leurs ")
            if qp == 4 and o.startswith(("ta ", "ton ", "tes ")):
                o = o.replace("ta ", "votre ").replace("ton ", "votre ").replace("tes ", "vos ")
            f = V[v]["pres"][ap]
            pr = {"m": "le", "f": "la", "pl": "les"}[g]
            q_fr = "%s %s %s ?" % (qs, V[v]["pres"][qp], o)
            ans = yes + _ans(asub, el(pr, f), neg) + "."
            other = {"m": "la", "f": "le", "pl": "le"}[g]
            wr = [yes + _ans(asub, f, neg, " " + pr) + "." if not neg else yes + asub + " ne " + f + " pas " + pr + ".",
                  yes + _ans(asub, el(other, f) if other != "les" else "les " + f, neg) + ".",
                  yes + _ans(asub, "lui " + f, neg) + ".", yes + _ans(asub, pr + " " + f, neg) + "." if vow(f) and pr != "les" else yes + _ans(asub, "leur " + f, neg) + "."]
            why = "%s is a direct object (%s), so it becomes %s and goes before the verb" % (b(o), {"m": "masculine", "f": "feminine", "pl": "plural"}[g],
                                                                                              b("l’" if vow(f) and pr != "les" else pr))
        elif k == "coi":
            o, v, n = R.choice(COI)
            head, rest = (v.split(" ", 1) + [""])[:2]
            if qp == 2:
                o = o.replace("à ta ", "à sa ").replace("à ton ", "à son ").replace("à tes ", "à ses ")
            elif qp == 5:
                o = o.replace("à ta ", "à leur ").replace("à ton ", "à leur ").replace("à tes ", "à leurs ")
            elif qp == 4:
                o = o.replace("à ta ", "à votre ").replace("à ton ", "à votre ").replace("à tes ", "à vos ")
            o = o.replace("à le ", "au ")
            f = V[head]["pres"][ap]
            pr = "lui" if n == "sg" else "leur"
            q_fr = "%s %s %s %s ?" % (qs, V[head]["pres"][qp], rest, o) if rest else "%s %s %s ?" % (qs, V[head]["pres"][qp], o)
            q_fr = re.sub(r"\s+", " ", q_fr)
            tail = (" " + rest) if rest else ""
            if neg and rest:
                return None
            ans = yes + _ans(asub, pr + " " + f, neg, tail) + "."
            wr = [yes + _ans(asub, ("leur" if pr == "lui" else "lui") + " " + f, neg, tail) + ".",
                  yes + _ans(asub, ("la" if pr == "lui" else "les") + " " + f if not vow(f) else "l’" + f, neg, tail) + ".",
                  yes + _ans(asub, f, neg, " " + pr + tail) + ".", yes + _ans(asub, ("leurs" if pr == "leur" else "le") + " " + f if not vow(f) else "le " + f, neg, tail) + "."]
            why = "%s is an indirect object (à + person), so it becomes %s (%s) before the verb" % (b(o), b(pr), "singular" if n == "sg" else "plural")
        elif k == "y":
            o, v = R.choice(Y)
            f = V[v]["pres"][ap]
            q_fr = "%s %s %s ?" % (qs, V[v]["pres"][qp], o)
            ans = yes + _ans(asub, "y " + f, neg) + "."
            wr = [yes + asub + (" ne " if neg else " ") + "y " + f + (" pas" if neg else "") + ".", yes + _ans(asub, "en " + f, neg) + ".",
                  yes + _ans(asub, f, neg, " y") + ".", yes + _ans(asub, el("le", f), neg) + "."]
            why = "%s is a place or à + thing, so it becomes %s, before the verb" % (b(o), b("y"))
        else:
            o, v, qty = R.choice(EN)
            if neg and qty:
                qty = ""
            f = V[v]["pres"][ap]
            q_fr = "%s %s %s ?" % (qs, V[v]["pres"][qp], o)
            t_ = (" " + qty) if qty else ""
            ans = yes + _ans(asub, "en " + f, neg, t_) + "."
            wr = [yes + asub + (" ne " if neg else " ") + "en " + f + (" pas" if neg else "") + t_ + ".", yes + _ans(asub, "y " + f, neg, t_) + ".",
                  yes + _ans(asub, f, neg, " en" + t_) + ".", yes + _ans(asub, "les " + f, neg, t_) + "."]
            why = "%s (du / de la / des + noun, or a quantity) becomes %s, before the verb" % (b(o), b("en"))
        if neg:
            why += "; in a negative, ne goes before the pronoun"
        wr = [re.sub(r"\s+", " ", w) for w in wr]
        return item("Answer with a pronoun: %s" % b(q_fr), ans, near(ans, [w for w in wr if w != ans], R), "%s: %s" % (why, b(ans)))
    return mk


PC_SUBJ = [(0, "Je", "J’", "je"), (2, "Il", "Il", "il"), (2, "Elle", "Elle", "elle"), (3, "Nous", "Nous", "nous"), (5, "Ils", "Ils", "ils"), (1, "Tu", "Tu", "tu")]


def pron_pc_maker():
    """object pronoun position in the passé composé and with an infinitive"""
    def mk(R):
        o, v, g = R.choice([c for c in COD if c[1] not in ("aimer", "connaître")])
        p, S_, Sel, sl = R.choice(PC_SUBJ)
        pr = {"m": "le", "f": "la", "pl": "les"}[g]
        o2 = _mine(o) if p == 0 else o.replace("ta ", "sa ").replace("ton ", "son ").replace("tes ", "ses ") if p == 2 else \
            o.replace("ta ", "notre ").replace("ton ", "notre ").replace("tes ", "nos ") if p == 3 else \
            o.replace("ta ", "leur ").replace("ton ", "leur ").replace("tes ", "leurs ") if p == 5 else o
        aux = V["avoir"]["pres"][p]
        if R.random() < 0.55:
            pp = V[v]["pp"]
            ppa = agree(pp, "f" if g == "f" or o in ("les fleurs", "les clés", "les photos", "les chaussures") else "m", g == "pl")
            head = "%s %s %s" % (S_, "les" if pr == "les" else "l’" + aux, "")
            head = ("%s les %s" % (S_, aux)) if pr == "les" else ("%s l’%s" % (S_, aux))
            ans = "%s %s." % (head, ppa)
            sv0 = el(S_, aux) if p == 0 else S_ + " " + aux
            wr = ["%s %s %s." % (sv0, pr, ppa), "%s %s %s %s." % (S_, pr, aux, ppa), "%s %s %s." % (sv0, ppa, pr)]
            if ppa != pp:
                wr.append("%s %s." % (head, pp))
            q = "Replace %s with a pronoun: %s" % (b(o2), b("%s %s %s." % (sv0, pp, o2)))
            why = "In the passé composé the pronoun goes before the auxiliary (le / la → l’ before a vowel)"
            if ppa != pp:
                why += ", and the participle agrees with a direct object placed before it (%s)" % b(ppa)
        else:
            al = V["aller"]["pres"][p]
            sva = (S_ + " " + al)
            ans = "%s %s." % (sva, el(pr, v))
            wr = ["%s %s %s." % (S_, el(pr, al) if pr != "les" else "les " + al, v), "%s %s %s." % (sva, v, pr),
                  "%s %s." % (sva, ("les " + v) if pr != "les" else el("le", v))]
            q = "Replace %s with a pronoun: %s" % (b(o2), b("%s %s %s." % (sva, v, o2)))
            why = "With aller + infinitive, the pronoun goes before the infinitive"
        return item(q, ans, near(ans, [w for w in wr if w != ans], R), "%s: %s" % (why, b(ans)))
    return mk


# ------------------------------------------------------------------ comparisons
PEOPLE = [("Léa", "f"), ("Hugo", "m"), ("Chloé", "f"), ("Lucas", "m"), ("Emma", "f"), ("Nathan", "m"), ("ma sœur", "f"), ("mon cousin", "m")]
CMP = [("grand", "grande", "taller", "tall"), ("petit", "petite", "smaller", "small"), ("sympa", "sympa", "nicer", "nice"), ("drôle", "drôle", "funnier", "funny"),
       ("paresseux", "paresseuse", "lazier", "lazy"), ("timide", "timide", "shyer", "shy"), ("intelligent", "intelligente", "more intelligent", "intelligent"),
       ("travailleur", "travailleuse", "more hard-working", "hard-working"), ("bavard", "bavarde", "more talkative", "talkative"), ("sportif", "sportive", "sportier", "sporty")]


def compar_maker():
    def mk(R):
        (a, ga), (c, gc) = R.sample(PEOPLE, 2)
        adj = R.choice(CMP)
        f = adj[0] if ga == "m" else adj[1]
        kind = R.choice(["more", "less", "as"])
        ans = {"more": "plus … que", "less": "moins … que", "as": "aussi … que"}[kind]
        en = {"more": "%s than" % adj[2], "less": "less %s than" % adj[3], "as": "as %s as" % adj[3]}[kind]
        sent = "%s est ____ %s ____ %s." % (cap(a), f, c)
        wr = [x for x in ("plus … que", "moins … que", "aussi … que", "plus … de", "aussi … comme", "plus … comme") if x != ans]
        two = ans.split(" … ")
        filled = sent.replace("____", two[0], 1).replace("____", two[1], 1)
        filled = re.sub(r"\bque ([aeiouéèhAEIOU])", r"qu’\1", filled)
        return item("Complete (“%s”): %s" % (en, b(sent)), ans, near(ans, wr, R), "“%s” = %s: %s." % (en, b(ans), b(filled)))
    return mk


IRR_CMP = [("Ce livre est ____ que le film.", "meilleur", ["plus bon", "mieux", "bon"], "better (adjective: bon → meilleur)"),
           ("Le temps aujourd’hui est ____ qu’hier.", "pire", ["plus mauvais que", "pis", "mauvais"], "worse (pire or plus mauvais)"),
           ("Ma sœur chante ____ que moi.", "mieux", ["meilleur", "plus bien", "bien"], "better (adverb: bien → mieux)"),
           ("Cette pizza est ____ que l’autre.", "meilleure", ["meilleur", "mieux", "plus bonne"], "better (meilleur agrees: meilleure)"),
           ("Il joue au tennis ____ que son frère.", "mieux", ["meilleur", "plus bien", "bon"], "better (adverb: bien → mieux)"),
           ("C’est le ____ restaurant de la ville.", "meilleur", ["plus bon", "mieux", "bon"], "the best (adjective)"),
           ("C’est elle qui danse le ____.", "mieux", ["meilleur", "plus bien", "meilleure"], "the best (adverb)"),
           ("Mes notes sont ____ que l’année dernière.", "meilleures", ["meilleurs", "mieux", "plus bonnes"], "better (feminine plural: meilleures)"),
           ("Ce gâteau est ____ que celui de ma mère.", "meilleur", ["mieux", "plus bon", "bon"], "better (adjective)"),
           ("Tu parles français ____ que moi.", "mieux", ["meilleur", "plus bien", "bien"], "better (adverb)"),
           ("Les fraises sont ____ en été.", "meilleures", ["meilleurs", "mieux", "plus bonnes"], "better (feminine plural)"),
           ("C’est la ____ idée de l’année.", "meilleure", ["meilleur", "mieux", "plus bonne"], "the best (feminine)")]


def superl_maker():
    places = [("la classe", "the class"), ("la famille", "the family"), ("l’équipe", "the team"), ("le collège", "the school"), ("le groupe", "the group")]
    def mk(R):
        a, g = R.choice(PEOPLE)
        adj = R.choice(CMP)
        f = adj[0] if g == "m" else adj[1]
        pl, pen = R.choice(places)
        art = "la" if g == "f" else "le"
        ans = "%s plus %s de" % (art, f)
        de = "de " + pl if not pl.startswith("le ") else "du " + pl[3:]
        sent = "%s est ____ %s." % (cap(a), pl if not pl.startswith("le ") else pl)
        sent = "%s est ____ %s." % (cap(a), pl)
        good = "%s est %s plus %s %s." % (cap(a), art, f, de)
        sup_en = {"taller": "tallest", "smaller": "smallest", "nicer": "nicest", "funnier": "funniest", "lazier": "laziest", "shyer": "shyest",
                  "sportier": "sportiest"}.get(adj[2], adj[2].replace("more", "most"))
        bad = ["%s est %s plus %s dans %s." % (cap(a), art, f, pl), "%s est plus %s %s." % (cap(a), f, de), "%s est %s %s plus %s." % (cap(a), art, f, de),
               "%s est %s plus %s que %s." % (cap(a), "le" if g == "f" else "la", f, pl)]
        return item("Which sentence means “%s is the %s in %s”?" % ({"ma sœur": "My sister", "mon cousin": "My cousin"}.get(a, a), sup_en, pen), good, bad,
                    "Superlative = le / la / les + plus + adjective + %s (not “dans”): %s" % (b("de"), b(good)))
    return mk


# ------------------------------------------------------------------ savoir / connaître
SAVOIR = [("nager", "how to swim"), ("cuisiner", "how to cook"), ("que tu as raison", "that you are right"), ("où est le musée", "where the museum is"),
          ("parler anglais", "how to speak English"), ("faire du ski", "how to ski"), ("combien ça coûte", "how much it costs"), ("quelle heure il est", "what time it is"),
          ("jouer de la guitare", "how to play the guitar"), ("quand commence le film", "when the film starts"), ("pourquoi elle pleure", "why she is crying"), ("conduire", "how to drive")]
CONNAITRE = [("mon professeur", "my teacher"), ("Paris", "Paris"), ("la nouvelle élève", "the new pupil"), ("ce restaurant", "this restaurant"),
             ("un bon médecin", "a good doctor"), ("la ville", "the town"), ("tes parents", "your parents"), ("la musique de Stromae", "Stromae’s music"),
             ("beaucoup de gens", "lots of people"), ("le Canada", "Canada"), ("ce roman", "this novel"), ("le quartier", "the neighborhood")]


def savoir_connaitre_maker():
    def mk(R):
        sv = R.random() < 0.5
        o, en = R.choice(SAVOIR if sv else CONNAITRE)
        v = "savoir" if sv else "connaître"
        p, s, _, _ = subj(R)
        ans = V[v]["pres"][p]
        other = "connaître" if sv else "savoir"
        wr = [V[other]["pres"][p], V[v]["pres"][(p + 2) % 6], V[other]["pres"][(p + 2) % 6]]
        if s == "Je":
            sent = "Je ____ %s." % o
        else:
            sent = "%s ____ %s." % (s, o)
        why = "facts or how to do something" if sv else "people, places or things you are familiar with"
        return item("Choose %s or %s: %s" % (b("savoir"), b("connaître"), b(sent)), ans, wr, "%s is for %s: %s." % (b(v), why, b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ relative pronouns
REL = [("C’est le garçon ____ habite à côté.", "qui", "subject of the next verb (habite)"), ("C’est le livre ____ je lis.", "que", "direct object (je lis …)"),
       ("Voici la ville ____ je suis né.", "où", "a place"), ("C’est l’ami ____ je t’ai parlé.", "dont", "parler de → dont"),
       ("La fille ____ chante est ma sœur.", "qui", "subject of chante"), ("Le film ____ nous avons vu était super.", "que", "direct object (nous avons vu …)"),
       ("Je me souviens du jour ____ je suis arrivé.", "où", "a time (le jour où)"), ("C’est le stylo ____ j’ai besoin.", "dont", "avoir besoin de → dont"),
       ("Le prof ____ enseigne les maths est strict.", "qui", "subject of enseigne"), ("La maison ____ mes parents ont achetée est grande.", "que", "direct object"),
       ("Le restaurant ____ nous mangeons est italien.", "où", "a place"), ("C’est le cadeau ____ je rêve.", "dont", "rêver de → dont"),
       ("J’ai un chien ____ s’appelle Max.", "qui", "subject of s’appelle"), ("La chanson ____ tu écoutes est géniale.", "que", "direct object"),
       ("C’est l’année ____ il a commencé l’école.", "où", "a time (l’année où)"), ("Voici le livre ____ tout le monde parle.", "dont", "parler de → dont"),
       ("Les élèves ____ travaillent réussissent.", "qui", "subject of travaillent"), ("Les fraises ____ j’ai achetées sont bonnes.", "que", "direct object"),
       ("Le parc ____ je cours est grand.", "où", "a place"), ("C’est un acteur ____ je suis fan.", "dont", "être fan de → dont"),
       ("La dame ____ parle avec ma mère est médecin.", "qui", "subject of parle"), ("Le gâteau ____ elle prépare sent bon.", "qu’", "direct object (que → qu’ before a vowel)"),
       ("C’est la plage ____ nous allons chaque été.", "où", "a place"), ("Le voyage ____ je me souviens le mieux, c’est Rome.", "dont", "se souvenir de → dont"),
       ("Voici le collège ____ j’étudie.", "où", "a place"), ("C’est le pays ____ ma mère est née.", "où", "a place"), ("Le jour ____ il a neigé, l’école était fermée.", "où", "a time (le jour où)"),
       ("C’est le moment ____ le film commence.", "où", "a time (le moment où)"), ("La salle ____ on fait du sport est au sous-sol.", "où", "a place"),
       ("Je connais un café ____ on mange bien.", "où", "a place"), ("L’été ____ nous sommes allés en Grèce, il faisait très chaud.", "où", "a time (l’été où)"),
       ("C’est la rue ____ j’habite.", "où", "a place"), ("Le magasin ____ j’ai acheté ce pull est fermé.", "où", "a place"), ("Le soir ____ tu as appelé, j’étais sorti.", "où", "a time (le soir où)"),
       ("La bibliothèque ____ je travaille est calme.", "où", "a place"), ("C’est l’hôpital ____ mon père travaille.", "où", "a place"),
       ("Le matin ____ je suis parti, il pleuvait.", "où", "a time (le matin où)"), ("Voici la chambre ____ tu vas dormir.", "où", "a place"),
       ("C’est le musée ____ on a vu la Joconde.", "où", "a place"), ("L’année ____ je suis né, il y a eu un orage.", "où", "a time (l’année où)"),
       ("C’est le prof ____ j’ai peur.", "dont", "avoir peur de → dont"), ("Voici les photos ____ je suis fier.", "dont", "être fier de → dont"),
       ("C’est un sujet ____ on discute souvent.", "dont", "discuter de → dont"), ("Le vélo ____ j’ai envie coûte cher.", "dont", "avoir envie de → dont"),
       ("La fille ____ le père est pilote habite ici.", "dont", "le père de la fille → dont"), ("C’est une ville ____ je garde de bons souvenirs.", "dont", "garder un souvenir de → dont"),
       ("Le garçon ____ je suis amoureuse s’appelle Tom.", "dont", "être amoureux de → dont"), ("C’est le livre ____ l’auteur est belge.", "dont", "l’auteur du livre → dont"),
       ("La voiture ____ il rêve est rouge.", "dont", "rêver de → dont"), ("Le chien ____ on s’occupe est vieux.", "dont", "s’occuper de → dont"),
       ("Les élèves ____ je parle sont en troisième.", "dont", "parler de → dont"), ("C’est un outil ____ on se sert tous les jours.", "dont", "se servir de → dont"),
       ("Le bus ____ arrive est le 12.", "qui", "subject of arrive"), ("Le musicien ____ joue ce soir est célèbre.", "qui", "subject of joue"),
       ("C’est mon voisin ____ m’aide souvent.", "qui", "subject of aide"), ("Les fleurs ____ poussent ici sont rares.", "qui", "subject of poussent"),
       ("C’est la série ____ je regarde.", "que", "direct object (je regarde …)"), ("Le pull ____ tu portes est joli.", "que", "direct object (tu portes …)"),
       ("Les amis ____ j’invite arrivent à huit heures.", "que", "direct object (j’invite …)"), ("Le jeu ____ il préfère est les échecs.", "qu’", "direct object (que → qu’ before a vowel)"),
       ("La lettre ____ elle écrit est longue.", "qu’", "direct object (que → qu’ before a vowel)"), ("Le plat ____ on commande est végétarien.", "qu’", "direct object (que → qu’ before a vowel)")]


def relative_maker(only=None):
    rows = [r for r in REL if not only or r[1] in only]
    def mk(R):
        s, a, why = R.choice(rows)
        w = [x for x in ("qui", "que", "où", "dont", "qu’") if x != a and not (a == "qu’" and x == "que") and not (a == "que" and x == "qu’")]
        return item("Choose the relative pronoun: %s" % b(s), a, R.sample(w, 3), "%s: %s → %s." % (b(a), why, b(s.replace("____ ", a if a == "qu’" else a + " ").replace("qu’ ", "qu’"))))
    return mk


REL_WHY = {"qui": "it is the subject of the next verb", "que": "it is the direct object of the next verb", "qu’": "it is the direct object, before a vowel",
           "où": "it refers to a place or a time", "dont": "it replaces de + noun"}


def relative_why_maker(only=None):
    rows = [r for r in REL if not only or r[1] in only]
    def mk(R):
        s, a, why = R.choice(rows)
        full = s.replace("____ ", a if a == "qu’" else a + " ")
        if a in ("que", "qu’"):
            a_ = "que"
            ans = "que, because %s" % REL_WHY["que"]
        else:
            a_ = a
            ans = "%s, because %s" % (a, REL_WHY[a])
        wr = ["%s, because %s" % (x, REL_WHY[x]) for x in ("qui", "que", "où", "dont") if x != a_]
        return item("Why is the pronoun %s correct in %s?" % (b(a), b(full)), ans, wr, "%s (%s)." % (b(full), why), en=True)
    return mk


# ------------------------------------------------------------------ false friends
FALSE_FR = [
    ("la librairie", "bookstore", "library", "la bibliothèque"), ("actuellement", "currently", "actually", "en fait"), ("attendre", "to wait for", "to attend", "assister à"),
    ("blesser", "to injure", "to bless", "bénir"), ("le car", "the coach (bus)", "the car", "la voiture"), ("le collège", "middle school", "college", "l’université"),
    ("le coin", "the corner", "the coin", "la pièce"), ("la déception", "disappointment", "deception", "la tromperie"), ("éventuellement", "possibly", "eventually", "finalement"),
    ("la journée", "the day", "the journey", "le voyage"), ("la lecture", "reading", "lecture", "la conférence"), ("la location", "rental", "location", "l’emplacement"),
    ("la monnaie", "change (coins)", "money", "l’argent"), ("le raisin", "grape", "raisin", "le raisin sec"), ("rester", "to stay", "to rest", "se reposer"),
    ("sensible", "sensitive", "sensible", "raisonnable"), ("sympathique", "nice, friendly", "sympathetic", "compatissant"), ("assister à", "to attend", "to assist", "aider"),
    ("la chair", "flesh", "chair", "la chaise"), ("la cave", "the cellar", "the cave", "la grotte"), ("la course", "the race", "the course (lessons)", "le cours"),
    ("la figure", "the face", "figure (number)", "le chiffre"), ("large", "wide", "large", "grand"), ("le pain", "bread", "pain", "la douleur"),
    ("la phrase", "the sentence", "phrase", "l’expression"), ("la place", "the square (in a town)", "place", "l’endroit"), ("la prune", "plum", "prune", "le pruneau"),
    ("quitter", "to leave (a place)", "to quit", "arrêter"), ("la réunion", "meeting", "reunion", "les retrouvailles"), ("la robe", "dress", "robe", "le peignoir"),
    ("sale", "dirty", "sale", "les soldes"), ("le stage", "internship", "stage", "la scène"), ("supporter", "to put up with", "to support", "soutenir"),
    ("le tissu", "fabric", "tissue", "le mouchoir"), ("l’avertissement", "warning", "advertisement", "la publicité"), ("le caractère", "temperament", "character (in a story)", "le personnage"),
    ("la chance", "luck", "chance (opportunity)", "l’occasion"), ("demander", "to ask", "to demand", "exiger"), ("ignorer", "to not know", "to ignore", "ne pas tenir compte de"),
    ("l’injure", "insult", "injury", "la blessure"), ("passer un examen", "to take an exam", "to pass an exam", "réussir un examen"), ("le préservatif", "condom", "preservative", "le conservateur"),
    ("rentable", "profitable", "rentable", "louable"), ("le slip", "underpants", "slip (mistake)", "l’erreur"), ("le smoking", "tuxedo", "smoking", "le tabagisme"),
    ("la veste", "jacket", "vest", "le gilet"), ("le magasin", "store", "magazine", "le magazine"), ("le mot", "word", "mot (saying)", "le bon mot"),
    ("le hasard", "chance, luck", "hazard", "le danger"), ("le parent", "relative, parent", "parent only", "le père ou la mère"), ("la patente", "trading license", "patent", "le brevet"),
    ("le délai", "deadline, time allowed", "delay", "le retard"), ("la recette", "recipe", "receipt", "le reçu"), ("joli", "pretty", "jolly", "joyeux"),
    ("le photographe", "photographer", "photograph", "la photo"), ("l’agenda", "diary, planner", "agenda (of a meeting)", "l’ordre du jour"),
    ("la bonne", "maid", "bonnet", "le bonnet"), ("la cité", "housing estate", "city", "la ville"), ("le crayon", "pencil", "crayon", "le crayon de cire"),
    ("la fabrique", "factory", "fabric", "le tissu"), ("la librairie-papeterie", "book and stationery store", "library", "la bibliothèque"), ("le médecin", "doctor", "medicine", "le médicament"),
    ("prévenir", "to warn", "to prevent", "empêcher"), ("rude", "harsh, tough", "rude", "impoli"), ("user", "to wear out", "to use", "utiliser"),
    ("le zèbre", "zebra", "weirdo only", "le zèbre"), ("la chips", "potato chip", "fries", "les frites"), ("le pétrole", "crude oil", "gasoline", "l’essence"),
    ("la pièce", "room, coin, play", "piece only", "le morceau"), ("le professeur", "teacher", "professor only", "le professeur d’université"), ("assumer", "to take on, accept", "to assume", "supposer"),
    ("décevoir", "to disappoint", "to deceive", "tromper"), ("la journaliste", "journalist", "journal (diary)", "le journal intime"), ("la marche", "walk, step", "march (month)", "mars"),
    ("le mécanicien", "mechanic", "mechanical", "mécanique"), ("le formulaire", "form (to fill in)", "formula", "la formule"), ("le bras", "arm", "bra", "le soutien-gorge"),
    ("la cargaison", "cargo", "car garage", "le garage"), ("la commande", "order", "command", "l’ordre"), ("le comédien", "actor", "comedian only", "l’humoriste"),
    ("l’envie", "wish, desire", "envy only", "la jalousie"), ("le grand magasin", "department store", "big magazine", "le grand magazine"),
]
FF_DROP = {"la bonne", "le crayon", "la librairie-papeterie", "le zèbre", "la chips", "le professeur", "la journaliste", "la marche", "le mécanicien", "le bras", "la cargaison", "l’envie", "le grand magasin", "le préservatif", "le slip", "le smoking", "la patente", "le mot", "le parent", "rentable"}


def false_friend_maker():
    rows = [r for r in {r[0]: r for r in FALSE_FR}.values() if r[0] not in FF_DROP]
    def mk(R):
        fr, real, looks, fr_for = R.choice(rows)
        if R.random() < 0.6:
            w = near(real, [r[1] for r in rows if r[1] != real], R, 2)
            return item("What does %s really mean?" % b(fr), real, [looks] + w, "%s means “%s”, not “%s” (that is %s)." % (b(fr), real, looks, b(fr_for)), en=True)
        w = near(fr_for, [r[3] for r in rows if r[3] != fr_for], R, 2)
        return item("How do you say “%s” in French? (careful: false friend)" % looks, fr_for, [fr] + w, "“%s” is %s. %s means “%s”." % (looks, b(fr_for), b(fr), real))
    return mk


# ------------------------------------------------------------------ translation
EN_SUBJ = [(2, "Léa", "Léa", "f"), (2, "Hugo", "Hugo", "m"), (2, "Mon frère", "my brother", "m"), (2, "Ma sœur", "my sister", "f"),
           (2, "Il", "he", "m"), (2, "Elle", "she", "f"), (5, "Mes parents", "my parents", "m"), (5, "Ils", "they", "m"), (3, "Nous", "we", "m"),
           (0, "Je", "I", "m"), (1, "Tu", "you", "m")]
NO_TR = {"être", "avoir", "savoir", "connaître", "vouloir", "croire", "préférer", "habiter", "vivre", "penser", "chercher", "attendre", "écouter", "regarder",
         "demander", "essayer", "descendre", "monter", "rentrer", "entrer", "grandir", "aider", "téléphoner", "commencer", "payer"}


def en3(v):
    if v == "have":
        return "has"
    if v in ("go", "do"):
        return v + "es"
    if v.endswith(("sh", "ch", "s", "x")):
        return v + "es"
    if v.endswith("y") and v[-2] not in "aeiou":
        return v[:-1] + "ies"
    return v + "s"


def translate_maker(tenses=("pres",)):
    verbs = [v for v in S.FR if v not in NO_TR and v in V]
    def mk(R):
        v = R.choice(verbs)
        t = R.choice(tenses)
        p, s, s_en, g = R.choice(EN_SUBJ)
        if t == "pc" and etre(v) and p in (0, 1, 3):
            return None
        c_fr, base, past, c_en = S.FR[v]
        if t == "pres":
            vb = en3(base) if p == 2 else base
            m_en, m_fr = "", ""
        elif t == "pc":
            vb, m_en, m_fr = past, " yesterday", " hier"
        elif t == "fut":
            vb, m_en, m_fr = "will " + base, " tomorrow", " demain"
        elif t == "imp":
            vb, m_en, m_fr = "used to " + base, "", " autrefois"
        else:
            vb = ("am" if p == 0 else "is" if p == 2 else "are") + " going to " + base
            m_en, m_fr = " tomorrow", " demain"
        en = "%s %s %s%s." % (cap(s_en), vb, c_en, m_en)
        def fr_s(pp, tt):
            f = form(v, tt, pp, g)
            return "%s %s%s." % (S.sv(s, f) if pp == p else S.sv(s, f), c_fr, m_fr)
        ans = fr_s(p, t)
        others = [x for x in S.PERS if x != p and form(v, t, x, g) != form(v, t, p, g)]
        alt = {"pres": "pc", "pc": "imp", "fut": "cond", "imp": "pc", "near": "pc"}[t]
        wr = [fr_s(R.choice(others), t), fr_s(p, alt), fr_s(p, {"pres": "fut", "near": "cond", "fut": "pc"}.get(t, "pres"))]
        if t == "near":
            wr.append("%s %s%s." % (S.sv(s, V["aller"]["pres"][p] + " " + V[v]["pres"][p]), c_fr, m_fr))
        else:
            wr.append(fr_s(p, "imp" if t not in ("imp",) else "fut"))
        wr = [w for w in wr if w != ans]
        return item("Which sentence means “%s”?" % en, ans, near(ans, wr, R), "“%s” = %s (%s, %s)." % (en, b(ans), TNAME[t], PNAME[p].split(" (")[0]))
    return mk


def translate_back(tenses=("pres",)):
    """What does the sentence mean? (into English)"""
    verbs = [v for v in S.FR if v not in NO_TR and v in V]
    subs = EN_SUBJ
    MK = {"pres": "", "pc": " hier", "fut": " demain", "near": " demain", "imp": " autrefois"}

    def en(v, t, p, s):
        c, base, past, ce = S.FR[v]
        vb = {"pres": en3(base) if p == 2 else base, "pc": past, "fut": "will " + base, "imp": "used to " + base,
              "near": ("am" if p == 0 else "is" if p == 2 else "are") + " going to " + base}[t]
        return "%s %s %s%s." % (cap(s), vb, ce, {"pres": "", "imp": "", "pc": " yesterday"}.get(t, " tomorrow"))

    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p, s, s_en, g = R.choice(subs)
        if t == "pc" and etre(v) and p in (0, 1, 3):
            return None
        f = form(v, t, p, g)
        sent = "%s %s%s." % (S.sv(s, f), S.FR[v][0], MK[t])
        a = en(v, t, p, s_en)
        t2 = "fut" if t in ("pc", "imp") else "pc"
        o = R.choice([x for x in subs if x[2] != s_en])
        v2 = R.choice([x for x in verbs if x != v and S.FR[x][1] != S.FR[v][1] and S.FR[x][3] != S.FR[v][3]])
        return item("What does %s mean?" % b(sent.rstrip(".")), a, [en(v, t2, p, s_en), en(v, t, o[0], o[2]), en(v2, t, p, s_en)],
                    "%s = %s; the verb is the %s of %s." % (b(s), "“%s”" % s_en, TNAME.get(t, "near future (ir a)"), b(v)), en=True)
    return mk


# ------------------------------------------------------------------ reading
NAMES_F = ["Chloé", "Inès", "Manon", "Camille", "Léa", "Jade", "Zoé", "Louise"]
NAMES_M = ["Lucas", "Hugo", "Nathan", "Théo", "Louis", "Gabriel", "Arthur", "Tom"]
CITIES = [("Lyon", "France"), ("Marseille", "France"), ("Bordeaux", "France"), ("Lille", "France"), ("Québec", "Canada"), ("Montréal", "Canada"),
          ("Bruxelles", "Belgique"), ("Genève", "Suisse"), ("Dakar", "Sénégal"), ("Nice", "France")]
HOBBY = [("jouer au foot", "playing soccer"), ("lire des romans", "reading novels"), ("jouer de la guitare", "playing the guitar"), ("nager", "swimming"),
         ("cuisiner", "cooking"), ("danser", "dancing"), ("dessiner", "drawing"), ("faire du vélo", "cycling")]
HATE = [("les maths", "math"), ("me lever tôt", "getting up early"), ("l’hiver", "winter"), ("les films d’horreur", "horror movies"),
        ("faire mes devoirs", "doing homework"), ("le poisson", "fish")]
PETS = [("un chien", "a dog"), ("un chat", "a cat"), ("deux poissons", "two fish"), ("un lapin", "a rabbit"), ("un perroquet", "a parrot"), ("non", "no pets")]
SUBJS = [("l’histoire", "history"), ("l’anglais", "English"), ("les sciences", "science"), ("le dessin", "art"), ("la musique", "music"), ("la géographie", "geography")]
JOBS = [("médecin", "médecin", "a doctor"), ("professeur", "professeure", "a teacher"), ("ingénieur", "ingénieure", "an engineer"),
        ("journaliste", "journaliste", "a journalist"), ("vétérinaire", "vétérinaire", "a vet"), ("cuisinier", "cuisinière", "a chef")]
TRIPS = [("à la plage", "to the beach"), ("à la montagne", "to the mountains"), ("à Paris", "to Paris"), ("en Espagne", "to Spain"), ("à la campagne", "to the countryside")]
SIBS = ["zéro", "un", "deux", "trois"]


def passage(R):
    fem = R.random() < 0.5
    n = R.choice(NAMES_F if fem else NAMES_M)
    age = R.randint(12, 17)
    city, country = R.choice(CITIES)
    sib = R.randint(0, 3)
    hob, hob_en = R.choice(HOBBY)
    hate, hate_en = R.choice(HATE)
    pet, pet_en = R.choice(PETS)
    sub, sub_en = R.choice(SUBJS)
    job = R.choice(JOBS)
    trip, trip_en = R.choice(TRIPS)
    t_up = R.choice([6, 7])
    if sib == 0:
        fam = "Je suis %s." % ("fille unique" if fem else "fils unique")
        fam_key = "fille unique" if fem else "fils unique"
    elif sib == 1:
        fam = "J’ai un frère."
        fam_key = "J’ai un frère"
    else:
        fam = "J’ai %s frères." % num_words(sib)
        fam_key = "J’ai %s frères" % num_words(sib)
    pet_s = "Je n’ai pas d’animal." if pet == "non" else "J’ai %s." % pet
    pays = {"France": "en France", "Canada": "au Canada", "Belgique": "en Belgique", "Suisse": "en Suisse", "Sénégal": "au Sénégal"}[country]
    text = ("Salut ! Je m’appelle %s et j’ai %s ans. J’habite à %s, %s. %s %s Je me lève à %s heures. Ma matière préférée, c’est %s. "
            "Pendant mon temps libre, j’adore %s, mais je déteste %s. L’été dernier, je suis %s %s avec ma famille. Plus tard, je voudrais être %s.") % (
        n, num_words(age), city, pays, fam, pet_s, num_words(t_up), sub, hob, hate, "allée" if fem else "allé", trip, job[1] if fem else job[0])
    qs = [("How old is %s?" % n, "%d" % age, ["%d" % x for x in (age - 2, age + 1, age + 3)], "j’ai %s ans" % num_words(age)),
          ("Where does %s live?" % n, "in %s" % city, ["in %s" % c[0] for c in CITIES if c[0] != city][:6], "J’habite à %s" % city),
          ("What does %s love doing?" % n, hob_en, [h[1] for h in HOBBY if h[1] != hob_en], "j’adore %s" % hob),
          ("What does %s hate?" % n, hate_en, [h[1] for h in HATE if h[1] != hate_en], "je déteste %s" % hate),
          ("What is %s’s favorite subject?" % n, sub_en, [s[1] for s in SUBJS if s[1] != sub_en], "Ma matière préférée, c’est %s" % sub),
          ("What time does %s get up?" % n, "at %d" % t_up, ["at %d" % x for x in (5, 8, 9, 10) if x != t_up], "Je me lève à %s heures" % num_words(t_up)),
          ("Where did %s go last summer?" % n, trip_en, [t[1] for t in TRIPS if t[1] != trip_en], "je suis %s %s" % ("allée" if fem else "allé", trip)),
          ("What would %s like to be?" % n, job[2], [j[2] for j in JOBS if j[2] != job[2]], "je voudrais être %s" % (job[1] if fem else job[0])),
          ("How many brothers does %s have?" % n, str(sib), [str(x) for x in range(0, 5) if x != sib], fam_key),
          ("What pets does %s have?" % n, pet_en, [p[1] for p in PETS if p[1] != pet_en], "Je n’ai pas d’animal" if pet == "non" else "J’ai %s" % pet)]
    return text, qs


def reading_maker():
    def mk(R):
        text, qs = passage(R)
        q, a, w, key = R.choice(qs)
        return item("<span class='pas'><span lang='fr'>%s</span></span>%s" % (text, q), a, near(a, w, R), "The text says %s." % b(key), en=True)
    return mk


# ------------------------------------------------------------------ modal verbs, stems, faire, years
MODAL_C = [("venir à la fête", "come to the party"), ("sortir ce soir", "go out tonight"), ("finir les devoirs", "finish the homework"), ("aller au cinéma", "go to the movies"),
           ("parler plus fort", "speak louder"), ("ranger la chambre", "tidy the bedroom"), ("acheter du pain", "buy bread"), ("manger des légumes", "eat vegetables"),
           ("partir à huit heures", "leave at eight"), ("jouer au tennis", "play tennis"), ("faire attention", "be careful"), ("prendre le bus", "take the bus")]
MODAL_EN = {"pouvoir": "can", "vouloir": "want to", "devoir": "must / have to"}


def modal_maker(tenses=("pres",)):
    def mk(R):
        v = R.choice(["pouvoir", "vouloir", "devoir"])
        t = R.choice(tenses)
        c, en = R.choice(MODAL_C)
        p, s, _, _ = subj(R)
        ans = V[v][t][p]
        wr = [V[v][t][x] for x in S.PERS if V[v][t][x] != ans] + [V[w][t][p] for w in ("pouvoir", "vouloir", "devoir") if w != v]
        if t == "pres":
            wr.append(S.reg_pres(v, p) or ans)
        sent = "%s ____ %s." % (s, c)
        return item("Complete with %s (%s): %s" % (b(v), MODAL_EN[v] if t == "pres" else TNAME[t], b(sent)), ans, near(ans, [w for w in wr if w != ans], R),
                    "%s + infinitive. %s → %s: %s." % (b(v), b(PNAME[p].split(" (")[0]), b(ans), b(sent.replace("____", ans))))
    return mk


FUT_STEM = {"être": "ser", "avoir": "aur", "aller": "ir", "faire": "fer", "venir": "viendr", "pouvoir": "pourr", "vouloir": "voudr", "devoir": "devr",
            "savoir": "saur", "voir": "verr", "envoyer": "enverr", "recevoir": "recevr", "courir": "courr", "tenir": "tiendr", "devenir": "deviendr", "revenir": "reviendr"}


def fut_stem_maker(cond=False):
    def mk(R):
        if R.random() < 0.6:
            v = R.choice(sorted(FUT_STEM))
        else:
            v = R.choice([x for x in S.FR if x in V and x not in FUT_STEM])
        p = R.choice(S.PERS)
        t = "cond" if cond else "fut"
        ans = V[v][t][p]
        stem = FUT_STEM.get(v)
        reg = (v[:-1] if v.endswith("re") else v)
        wr = [reg + ans[len(V[v][t][p]) - len(_end(t, p)):] if False else reg + _end(t, p), V[v]["pres"][p], V[v]["imp"][p],
              V[v]["fut" if cond else "cond"][p]]
        if stem:
            how = "the stem is irregular: %s" % b(stem + "-")
        else:
            how = "the stem is the infinitive%s" % (" without the final -e" if v.endswith("re") else "")
        return item("What is the %s of %s for %s?" % (TNAME[t], b(v), b(S.PRON[p] if p != 2 else "il / elle")), ans, near(ans, [w for w in wr if w != ans], R),
                    "%s: %s + the %s endings → %s." % (cap(TNAME[t]), how, "imperfect" if cond else "future", b(ans)))
    return mk


def _end(t, p):
    return ("ai as a ons ez ont" if t == "fut" else "ais ais ait ions iez aient").split()[p]


def imp_stem_maker():
    verbs = [v for v in S.FR if v in V and v != "être"]
    def mk(R):
        v = R.choice(verbs)
        p = R.choice(S.PERS)
        nous = V[v]["pres"][3]
        ans = V[v]["imp"][p]
        wr = [V[v]["pres"][p], v[:-2] + _end("cond", p) if v[:-2] + _end("cond", p) != ans else v[:-1] + _end("cond", p), V[v]["cond"][p], V[v]["imp"][(p + 1) % 6]]
        return item("%s → what is the imperfect for %s?" % (b("nous " + nous), b(S.PRON[p] if p != 2 else "il / elle")), ans, near(ans, [w for w in wr if w != ans], R),
                    "Imperfect = nous form without -ons (%s) + -ais, -ais, -ait, -ions, -iez, -aient → %s." % (b(nous[:-3] + "-"), b(ans)))
    return mk


FAIRE_EXP = [("faire du sport", "to do sport"), ("faire la cuisine", "to cook"), ("faire les courses", "to go grocery shopping"), ("faire la vaisselle", "to do the dishes"),
             ("faire ses devoirs", "to do your homework"), ("faire du vélo", "to go cycling"), ("faire une promenade", "to go for a walk"), ("faire attention", "to pay attention"),
             ("faire la queue", "to wait in line"), ("faire du ski", "to go skiing"), ("faire la fête", "to party"), ("faire du shopping", "to go shopping"),
             ("faire ses valises", "to pack your bags"), ("il fait beau", "the weather is nice"), ("faire la grasse matinée", "to sleep in"), ("faire peur", "to scare"),
             ("faire de la natation", "to go swimming"), ("faire le ménage", "to do the housework"), ("faire un gâteau", "to make a cake"), ("faire connaissance", "to get to know someone")]


def year_maker():
    def mk(R):
        y = R.choice(list(range(1789, 1800)) + list(range(1914, 1920)) + list(range(1939, 1946)) + list(range(1960, 2031)))
        ans = num_words(y)
        w = [num_words(x) for x in (y + 1, y - 10, y + 100, y - 1, y + 10) if x != y]
        alt = ans.replace("mille", "mil") if y < 2000 else None
        return item("How do you say the year %d in French?" % y, ans, near(ans, w, R), "%d = %s." % (y, b(ans)))
    return mk


def _fill_paren(s, a):
    return re.sub(r"____ \([^)]*\)", a, s).replace("____", a)


COND_USE_B = [("Complete with the conditional: %s" % b(s), a, w, "The conditional is used for %s: %s." % (why, b(_fill_paren(s, a)))) for s, a, w, why in COND_USE]
IRR_CMP_B = [("Complete: %s" % b(s), a, w, "%s = %s: %s." % (cap(why.split(" (")[0]), b(a), b(s.replace("____", a)))) for s, a, w, why in IRR_CMP]
