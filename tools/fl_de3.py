# -*- coding: utf-8 -*-
"""German for English speakers: makers (part 3) — separable verbs, modals, reflexive verbs, imperative, perfect, simple past,
pluperfect, future, Konjunktiv II, relative clauses, passive, zu-infinitives, wenn / als / wann, verbs with prepositions,
genitive, adjective endings, false friends, reading, translation."""
import re
from fl_core import item, near, bank_maker, pairs_maker
import fl_de as S
from fl_de import b, cap, V, TAB, PNAME, TSHORT, NOUN, ART, GW, DEF, INDEF, noun_case, adj_end, form, joined
import fl_de2 as T

# ------------------------------------------------------------------ separable verbs
def sep_maker(kind="pres"):
    verbs = S.SEPV

    def mk(R):
        v = R.choice(verbs)
        p, s, _, _ = S.subj(R)
        f, r = form(v, kind, p)
        c = V[v]["comp"]
        mode = R.random()
        if mode < 0.35 and kind == "pres":
            sent = "%s %s %s ____." % (s, f, c)
            w = [x for x in ("auf", "an", "ein", "aus", "mit", "zu", "ab", "zurück", "fern", "vor") if x != r]
            return item("Complete with the prefix of %s: %s" % (b(v), b(sent)), r, near(r, w, R),
                        "%s is separable: the prefix %s goes to the end. %s" % (b(v), b(r), b(sent.replace("____", r))))
        good = "%s %s %s %s." % (s, f, c, r) if kind in ("pres", "prat") else "%s %s %s %s." % (s, f, c, r)
        if kind in ("pres", "prat"):
            if re.match(r"(in|ins|im|am|um|zum|zur|an|auf|nach|bei)\b", c):
                bad = ["%s %s%s %s." % (s, r, f, c), "%s %s %s %s." % (s, r, f, c), "%s %s %s %s%s." % (s, c, f, r, "")]
            else:
                bad = ["%s %s%s %s." % (s, r, f, c), "%s %s %s %s." % (s, f, r, c), "%s %s %s %s." % (s, r, f, c)]
            e = "In a main clause the verb splits: %s comes second, the prefix %s goes to the end." % (b(f), b(r))
        else:
            pp = V[v]["pp"]
            core = pp[len(V[v]["sep"]):]
            bad = ["%s %s %s %s." % (s, f, c, "ge" + V[v]["sep"] + core[2:]), "%s %s %s %s." % (s, f, c, S.wrong_pp(v)),
                   "%s %s %s %s." % (s, TAB["haben" if V[v]["aux"] == "sein" else "sein"]["pres"].split()[p], c, pp)]
            e = "The participle puts %s between the prefix and the verb: %s, and %s takes %s." % (b("-ge-"), b(pp), b(v), b(V[v]["aux"]))
        return item("Which sentence is correct? (%s, %s)" % (b(v), TSHORT[kind]), good, [x for x in bad if x != good], e + " " + b(good))
    return mk


INSEP = [("verstehen", "verstanden", "verstehe"), ("besuchen", "besucht", "besuche"), ("bekommen", "bekommen", "bekomme"), ("erzählen", "erzählt", "erzähle"),
         ("vergessen", "vergessen", "vergesse"), ("bezahlen", "bezahlt", "bezahle"), ("beginnen", "begonnen", "beginne"), ("verlieren", "verloren", "verliere"),
         ("gewinnen", "gewonnen", "gewinne"), ("benutzen", "benutzt", "benutze")]


def sep_or_not_maker():
    def mk(R):
        if R.random() < 0.5:
            v = R.choice(S.SEPV)
            return item("Is %s separable?" % b(v), "yes, the prefix %s splits off" % V[v]["sep"],
                        ["no, be-, ge-, er-, ver-, zer- never split", "only in the past tense", "only in questions"],
                        "%s: %s. The stressed prefix %s goes to the end." % (b(v), b("ich " + joined(v, "pres", 0)), b(V[v]["sep"])), en=True)
        v, pp, f = R.choice(INSEP)
        pre = re.match(r"(be|ver|er|ge|zer|emp|ent)", v).group(1)
        return item("Is %s separable?" % b(v), "no, %s- never splits off" % pre,
                    ["yes, the prefix splits off", "only in the past tense", "only in questions"],
                    "%s is an inseparable prefix: %s, %s (no ge-)." % (b(pre + "-"), b("ich " + f), b(pp)), en=True)
    return mk


# ------------------------------------------------------------------ modals
MODAL_C = [("ins Kino gehen", "go to the movies"), ("heute Abend ausgehen", "go out tonight"), ("die Hausaufgaben machen", "do the homework"),
           ("lauter sprechen", "speak louder"), ("das Zimmer aufräumen", "tidy the room"), ("Brot kaufen", "buy bread"), ("mehr Gemüse essen", "eat more vegetables"),
           ("um acht Uhr abfahren", "leave at eight"), ("Tennis spielen", "play tennis"), ("gut schwimmen", "swim well"), ("den Bus nehmen", "take the bus"),
           ("hier parken", "park here"), ("früh aufstehen", "get up early"), ("Gitarre spielen", "play the guitar"), ("im Garten helfen", "help in the garden"),
           ("im Unterricht essen", "eat in class"), ("nach Berlin fahren", "go to Berlin"), ("ein Eis essen", "eat an ice cream")]
MODAL_EN = {"können": "can / be able to", "müssen": "must / have to", "dürfen": "may / be allowed to", "sollen": "should / be supposed to",
            "wollen": "want to", "mögen": "like", "möchten": "would like to"}


def modal_maker(tenses=("pres",), verbs=("können", "müssen", "dürfen", "sollen", "wollen", "möchten")):
    def mk(R):
        v = R.choice(verbs)
        t = R.choice(tenses)
        c, en = R.choice(MODAL_C)
        p, s, _, _ = S.subj(R)
        key = "mögen" if v == "möchten" else v
        tab = TAB[key]["k2" if v == "möchten" else t].split()
        ans = tab[p]
        wr = [tab[x] for x in S.PERS if tab[x] != ans]
        wr += [TAB[w]["pres" if t == "pres" else "prat"].split()[p] for w in ("können", "müssen", "wollen") if w != key]
        if t == "pres" and v != "möchten":
            inf = key
            wr += [inf[:-2] + "e" if p == 0 else inf[:-2] + "t"]
            wr += [TAB[key]["prat"].split()[p]]
        if t == "prat":
            wr += [TAB[key]["pres"].split()[p], TAB[key]["k2"].split()[p]]
        sent = "%s ____ %s." % (s, c)
        return item("Complete with %s (%s%s): %s" % (b(v), MODAL_EN[v], ", simple past" if t == "prat" else ", present" if v != "möchten" else "", b(sent)), ans, near(ans, [w for w in dict.fromkeys(wr) if w != ans], R),
                    "%s → %s; the infinitive goes to the end: %s." % (b(PNAME[p].split(" (")[0]), b(ans), b(sent.replace("____", ans))) +
                    (" The ich and er forms of modals have no ending: ich kann, er kann." if t == "pres" and p in (0, 2) and v != "möchten" else "") +
                    (" Modals lose the umlaut in the simple past: %s." % b(TAB[key]["prat"].split()[0]) if t == "prat" and key in ("können", "müssen", "dürfen", "mögen") else ""))
    return mk


MODAL_MEAN = [("Du ____ hier nicht rauchen. (not allowed)", "darfst", ["musst", "magst", "willst"]), ("Ich ____ morgen früh aufstehen. (have to)", "muss", ["darf", "will", "kann"]),
              ("____ du schwimmen? (able to)", "Kannst", ["Musst", "Darfst", "Sollst"]), ("Wir ____ nach Italien fahren. (want to)", "wollen", ["müssen", "dürfen", "sollen"]),
              ("Der Arzt sagt, ich ____ mehr schlafen. (supposed to)", "soll", ["will", "darf", "kann"]), ("Ich ____ einen Tee, bitte. (would like)", "möchte", ["mag", "will", "muss"]),
              ("Du ____ keine Hausaufgaben machen, es sind Ferien. (don’t have to)", "musst", ["darfst", "sollst", "kannst"]),
              ("Ihr ____ jetzt nach Hause gehen. (are allowed to)", "dürft", ["müsst", "wollt", "sollt"]), ("Er ____ sehr gut Gitarre spielen. (can)", "kann", ["muss", "darf", "will"]),
              ("____ ich bitte das Fenster öffnen? (may I)", "Darf", ["Muss", "Will", "Soll"]), ("Ich ____ keine Tomaten. (like)", "mag", ["möchte", "will", "kann"]),
              ("Was ____ ich tun? (should)", "soll", ["darf", "mag", "will"])]


def modal_meaning_maker():
    return bank_maker([("Choose the modal verb: %s" % b(s.split(" (")[0]) + " (" + s.split(" (")[1], a, w,
                        "%s = %s: %s." % (b(a.lower() if a not in ("Kannst", "Darf") else a), MODAL_EN.get({"darfst": "dürfen", "muss": "müssen", "Kannst": "können", "wollen": "wollen",
                                                                                                            "soll": "sollen", "möchte": "möchten", "musst": "müssen", "dürft": "dürfen",
                                                                                                            "kann": "können", "Darf": "dürfen", "mag": "mögen"}[a], ""),
                        b(s.split(" (")[0].replace("____", a)))) for s, a, w in MODAL_MEAN]
                      + [("What does %s mean?" % b("Du musst das nicht machen."), "You don’t have to do that.", ["You must not do that.", "You can’t do that.", "You don’t want to do that."],
                          "%s = don’t have to. “Must not” is %s." % (b("nicht müssen"), b("nicht dürfen")))], )


# ------------------------------------------------------------------ reflexive
REFL = [("waschen", "acc", "mich", "wash", "sich"), ("anziehen", "acc", "", "get dressed", "sich"), ("freuen", "acc", "auf die Ferien", "look forward to", "sich"),
        ("beeilen", "acc", "", "hurry", "sich"), ("ausruhen", "acc", "", "rest", "sich"), ("interessieren", "acc", "für Musik", "be interested in", "sich"),
        ("setzen", "acc", "auf das Sofa", "sit down", "sich"), ("erinnern", "acc", "an den Urlaub", "remember", "sich"), ("treffen", "acc", "mit Freunden", "meet up", "sich"),
        ("langweilen", "acc", "", "be bored", "sich"), ("fühlen", "acc", "gut", "feel", "sich")]
RP_ACC = ["mich", "dich", "sich", "uns", "euch", "sich"]
RP_DAT = ["mir", "dir", "sich", "uns", "euch", "sich"]
REFL_V = {"waschen": ("waschen", "", "wäschst/wäscht"), "anziehen": ("ziehen", "an", ""), "freuen": ("freuen", "", ""), "beeilen": ("beeilen", "", ""),
          "ausruhen": ("ruhen", "aus", ""), "interessieren": ("interessieren", "", ""), "setzen": ("setzen", "", ""), "erinnern": ("erinnern", "", ""),
          "treffen": ("treffen", "", "triffst/trifft"), "langweilen": ("langweilen", "", ""), "fühlen": ("fühlen", "", "")}


def refl_maker():
    def mk(R):
        v, c, comp, en, _ = R.choice(REFL)
        bv, sep, chg = REFL_V[v]
        p, s, _, _ = S.subj(R)
        f = S.pres_forms(bv, chg)[p]
        ans = RP_ACC[p]
        comp2 = "" if comp == "mich" else comp
        tail = (" " + comp2 if comp2 else "") + (" " + sep if sep else "")
        sent = "%s %s ____%s." % (s, f, tail)
        w = [RP_DAT[p], RP_ACC[(p + 1) % 6], "sich" if ans != "sich" else "ihn", "selbst"]
        w = [x for x in dict.fromkeys(w) if x != ans]
        return item("Complete with the reflexive pronoun (sich %s%s = %s): %s" % (v if not sep else sep + bv, "", en, b(sent)), ans, near(ans, w, R),
                    "%s → %s. %s" % (b(PNAME[p].split(" (")[0]), b(ans), b(sent.replace("____", ans))))
    return mk


REFL_DAT = [("Ich putze ____ die Zähne.", 0), ("Du wäschst ____ die Hände.", 1), ("Er kämmt ____ die Haare.", 2), ("Wir putzen ____ die Zähne.", 3),
            ("Ihr wascht ____ die Haare.", 4), ("Ich ziehe ____ eine Jacke an.", 0), ("Du kaufst ____ ein Eis.", 1), ("Ich mache ____ ein Brot.", 0),
            ("Kannst du ____ das vorstellen?", 1), ("Ich wünsche ____ ein Fahrrad.", 0), ("Wir sehen ____ einen Film an.", 3), ("Ich breche ____ das Bein.", 0)]


def refl_dat_maker():
    def mk(R):
        s, p = R.choice(REFL_DAT)
        ans = RP_DAT[p]
        w = [RP_ACC[p], RP_DAT[(p + 2) % 6], "sich" if ans != "sich" else "ihm", "mich", "dich", "ihm"]
        w = [x for x in dict.fromkeys(w) if x != ans][:3]
        return item("Complete with the reflexive pronoun: %s" % b(s), ans, w,
                    "When there is another object (%s), the reflexive pronoun is dative: %s." % (b(s.split("____ ")[1].rstrip(".?").split(" an")[0]), b(s.replace("____", ans))))
    return mk


ROUTINE = [("Ich wache um sieben Uhr auf.", "I wake up at seven."), ("Ich stehe sofort auf.", "I get up straight away."), ("Ich dusche mich.", "I take a shower."),
           ("Ich putze mir die Zähne.", "I brush my teeth."), ("Ich ziehe mich an.", "I get dressed."), ("Ich frühstücke um halb acht.", "I have breakfast at half past seven."),
           ("Ich gehe um acht Uhr aus dem Haus.", "I leave the house at eight."), ("Die Schule ist um eins aus.", "School finishes at one."),
           ("Ich mache meine Hausaufgaben.", "I do my homework."), ("Ich ruhe mich aus.", "I relax."), ("Ich esse mit meiner Familie zu Abend.", "I have dinner with my family."),
           ("Ich gehe um zehn Uhr ins Bett.", "I go to bed at ten."), ("Ich schlafe sofort ein.", "I fall asleep straight away."), ("Ich beeile mich.", "I hurry.")]


def routine_maker():
    return pairs_maker(ROUTINE, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")


# ------------------------------------------------------------------ imperative
IMP_V = [("kommen", "komm", "kommt", "her"), ("gehen", "geh", "geht", "nach Hause"), ("machen", "mach", "macht", "die Tür zu"), ("hören", "hör", "hört", "zu"),
         ("lesen", "lies", "lest", "den Text"), ("sprechen", "sprich", "sprecht", "lauter"), ("nehmen", "nimm", "nehmt", "den Bus"), ("geben", "gib", "gebt", "mir das Buch"),
         ("essen", "iss", "esst", "dein Gemüse"), ("helfen", "hilf", "helft", "mir"), ("sehen", "sieh", "seht", "mal"), ("fahren", "fahr", "fahrt", "langsam"),
         ("schlafen", "schlaf", "schlaft", "gut"), ("warten", "warte", "wartet", "hier"), ("arbeiten", "arbeite", "arbeitet", "leise"), ("öffnen", "öffne", "öffnet", "das Fenster"),
         ("sein", "sei", "seid", "leise"), ("haben", "hab", "habt", "keine Angst"), ("aufstehen", "steh", "steht", "auf"), ("aufräumen", "räum", "räumt", "dein Zimmer auf"),
         ("anrufen", "ruf", "ruft", "mich an"), ("vergessen", "vergiss", "vergesst", "das nicht"), ("trinken", "trink", "trinkt", "Wasser"), ("schreiben", "schreib", "schreibt", "die Wörter")]
SIE_IMP = {"sein": "Seien", "haben": "Haben"}


def imper_maker(kinds=("du", "ihr", "Sie")):
    def mk(R):
        v, du, ihr, c = R.choice(IMP_V)
        k = R.choice(kinds)
        sep = V[v]["sep"] if v in V else ""
        base_inf = v[len(sep):] if sep else v
        c2 = c
        if k == "du":
            ans = "%s %s!" % (cap(du), c)
            w = ["%s %s!" % (cap(base_inf), c), "%s %s!" % (cap(S.pres_forms(base_inf, V[v]["chg"] if v in V else "")[1]), c), "%s %s!" % (cap(ihr), c)]
            if v in V and V[v]["chg"] and not V[v]["chg"].split("/")[0].startswith(("ä", "fä", "lä", "sch", "tr", "w", "f")):
                pass
            e = "The du-command is the stem without -st and without du: %s." % b(ans)
            if du in ("lies", "sprich", "nimm", "gib", "iss", "hilf", "sieh", "vergiss"):
                e += " e → i / ie verbs keep the change: %s." % b(du)
            elif v == "fahren" or v == "schlafen":
                e += " a → ä verbs do not keep the umlaut: %s." % b(du)
        elif k == "ihr":
            ans = "%s %s!" % (cap(ihr), c)
            w = ["%s %s!" % (cap(base_inf), c), "%s %s!" % (cap(du), c), "%s Sie %s!" % ("Seien" if v == "sein" else cap(base_inf), c)]
            e = "The ihr-command is the ihr-form without ihr: %s." % b(ans)
        else:
            inf = SIE_IMP.get(v, cap(base_inf))
            ans = "%s Sie %s!" % (inf, c)
            w = ["%s %s!" % (inf, c), "Sie %s %s!" % (base_inf, c), "%s %s!" % (cap(ihr), c)]
            if v == "sein":
                w[1] = "Sind Sie %s!" % c
            e = "The Sie-command is the infinitive + Sie: %s." % b(ans)
        tgt = {"du": "one friend", "ihr": "several friends", "Sie": "an adult (formal)"}[k]
        return item("Tell %s to do this (%s): which command is correct?" % (tgt, b(v)), ans, [x for x in w if x != ans], e)
    return mk


# ------------------------------------------------------------------ perfect
def pp_maker(kinds=("weak", "strong", "mixed", "nonge", "sep")):
    def pick(R):
        k = R.choice(kinds)
        pool = {"weak": [v for v in S.WEAK if V[v]["pp"].startswith("ge") and V[v]["pp"].endswith("t")],
                "strong": [v for v in S.STRONG if V[v]["pp"].startswith("ge")], "mixed": ["bringen", "denken", "kennen", "rennen"],
                "nonge": [v for v in S.PLAIN if not V[v]["pp"].startswith("ge") and v not in TAB], "sep": S.SEPV}[k]
        return R.choice(pool)

    def mk(R):
        v = pick(R)
        ans = V[v]["pp"]
        cands = [S.wrong_pp(v)]
        if ans.endswith("t"):
            cands.append(ans[:-1] + "en")
        else:
            cands.append(ans[:-2] + "t")
        if ans.startswith("ge") and not V[v]["sep"]:
            cands.append(ans[2:])
        elif not ans.startswith("ge") and not V[v]["sep"]:
            cands.append("ge" + ans)
        if V[v]["prat"] and not V[v]["prat"].endswith("te"):
            cands.append("ge" + V[v]["prat"] + ("en" if not V[v]["prat"].endswith("e") else "n"))
        if V[v]["sep"]:
            core = ans[len(V[v]["sep"]):]
            cands.append("ge" + V[v]["sep"] + core[2:])
        return item("What is the past participle of %s (%s)?" % (b(v), V[v]["en"]), ans, near(ans, [c for c in dict.fromkeys(cands) if c != ans], R),
                    "%s → %s: %s." % (b(v), b(ans), S.pp_kind(v)))
    return mk


def aux_maker():
    def mk(R):
        v = R.choice(S.SEIN_V if R.random() < 0.5 else S.HABEN_V)
        if v in S.BOTH_AUX:
            return None
        a = V[v]["aux"]
        p, s, _, _ = S.subj(R)
        f = TAB[a]["pres"].split()[p]
        sent = "%s ____ %s %s." % (s, V[v]["comp"], V[v]["pp"])
        o = TAB["haben" if a == "sein" else "sein"]["pres"].split()[p]
        w = [o, TAB[a]["pres"].split()[(p + 1) % 6], TAB["werden"]["pres"].split()[p]]
        why = "a verb of movement or change of state" if a == "sein" else "most verbs, especially verbs with an object"
        if v in ("bleiben",):
            why = "bleiben always takes sein"
        return item("Complete with %s or %s: %s" % (b("haben"), b("sein"), b(sent)), f, [x for x in dict.fromkeys(w) if x != f],
                    "%s takes %s (%s): %s." % (b(v), b(a), why, b(sent.replace("____", f))))
    return mk


# ------------------------------------------------------------------ simple past of sein, haben, modals
PRAT_BANK = [("Gestern ____ ich krank.", "sein", 0), ("Wo ____ du am Wochenende?", "sein", 1), ("Das Wetter ____ schön.", "sein", 2), ("Wir ____ im Kino.", "sein", 3),
             ("____ ihr schon in Berlin?", "sein", 4), ("Die Kinder ____ müde.", "sein", 5), ("Ich ____ keine Zeit.", "haben", 0), ("____ du Hunger?", "haben", 1),
             ("Er ____ Fieber.", "haben", 2), ("Wir ____ viel Glück.", "haben", 3), ("Ihr ____ Ferien.", "haben", 4), ("Meine Eltern ____ ein altes Auto.", "haben", 5),
             ("Ich ____ nicht kommen.", "können", 0), ("Du ____ früh aufstehen.", "müssen", 1), ("Er ____ nicht ausgehen.", "dürfen", 2), ("Wir ____ nach Spanien fahren.", "wollen", 3),
             ("Ihr ____ zu Hause bleiben.", "sollen", 4), ("Sie ____ das Spiel nicht gewinnen.", "können", 5), ("Früher ____ ich keine Tomaten.", "mögen", 0),
             ("Als Kind ____ ich jeden Tag Klavier üben.", "müssen", 0), ("Es ____ sehr kalt.", "sein", 2), ("Früher ____ wir einen Hund.", "haben", 3),
             ("Letztes Jahr ____ ich zwölf.", "sein", 0), ("Am Montag ____ wir einen Test.", "haben", 3), ("Mit fünf ____ er schon lesen.", "können", 2),
             ("Gestern ____ du nicht fernsehen.", "dürfen", 1)]


def prat_basic_maker():
    def mk(R):
        s, v, p = R.choice(PRAT_BANK)
        tab = TAB[v]["prat"].split()
        ans = tab[p]
        if s.startswith("____"):
            ans = cap(ans)
        w = [TAB[v]["pres"].split()[p], tab[(p + 1) % 6], TAB[v]["k2"].split()[p]]
        if v == "sein":
            w.append("wurde" if p in (0, 2) else "wurden")
        if v == "haben":
            w.append("habte")
        if s.startswith("____"):
            w = [cap(x) for x in w]
        w = [x for x in dict.fromkeys(w) if x != ans]
        return item("Complete with the simple past of %s: %s" % (b(v), b(s)), ans, near(ans, w, R),
                    "Simple past of %s: %s → %s: %s." % (b(v), b(PNAME[p].split(" (")[0]), b(ans.lower() if not s.startswith("____") else ans), b(s.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ pluperfect
PQP = [("Als ich ankam, ____ der Film schon ____.", "anfangen", 2), ("Ich war müde, weil ich die ganze Nacht ____ ____.", "arbeiten", 0),
       ("Nachdem wir ____ ____, gingen wir ins Bett.", "essen", 3), ("Sie war froh, weil sie das Spiel ____ ____.", "gewinnen", 2),
       ("Er konnte nicht ins Haus, weil er den Schlüssel ____ ____.", "vergessen", 2), ("Nachdem ich ____ ____, rief ich dich an.", "ankommen", 0),
       ("Wir wussten es nicht, weil niemand es uns ____ ____.", "sagen", 2), ("Als wir zum Bahnhof kamen, ____ der Zug schon ____.", "abfahren", 2),
       ("Ich hatte Hunger, weil ich nichts ____ ____.", "essen", 0), ("Nachdem sie das Buch ____ ____, sah sie den Film.", "lesen", 2),
       ("Ihr wart nass, weil ihr im See ____ ____.", "schwimmen", 4), ("Du kanntest Berlin, weil du schon dort ____ ____.", "wohnen", 1),
       ("Nachdem die Kinder ____ ____, war es still.", "gehen", 5), ("Er war traurig, weil sein Hund ____ ____.", "weglaufen", 2)]
V.setdefault("weglaufen", dict(inf="weglaufen", chg="läufst/läuft", prat="lief", pp="weggelaufen", aux="sein", sep="weg", comp="", en="run away", enp="ran away", enc=""))


def pqp_maker():
    def mk(R):
        s, v, p = R.choice(PQP)
        aux = TAB[V[v]["aux"]]["prat"].split()[p]
        pp = V[v]["pp"]
        verb_final = "____ ____" in s
        if verb_final:
            ans = "%s %s" % (pp, aux)
            sent = s.replace("____ ____", "____")
        else:
            ans = "%s … %s" % (aux, pp)
            sent = s
        o = TAB["haben" if V[v]["aux"] == "sein" else "sein"]["prat"].split()[p]
        pres_aux = TAB[V[v]["aux"]]["pres"].split()[p]
        if verb_final:
            w = ["%s %s" % (pp, o), "%s %s" % (pp, pres_aux), "%s %s" % (aux, pp)]
        else:
            w = ["%s … %s" % (o, pp), "%s … %s" % (pres_aux, pp), "%s … %s" % (aux, S.wrong_pp(v))]
        return item("Complete with the pluperfect of %s: %s" % (b(v), b(sent)), ans, w,
                    "Pluperfect = %s or %s + participle, for something that happened earlier than another past event: %s." %
                    (b("hatte"), b("war"), b(sent.replace("____", ans) if verb_final else s.replace("____", aux, 1).replace("____", pp, 1))))
    return mk


# ------------------------------------------------------------------ future
def fut_maker():
    verbs = [v for v in S.PLAIN if v not in S.STATIVE] + S.SEPV

    def mk(R):
        v = R.choice(verbs)
        p, s, _, _ = S.subj(R)
        w_ = TAB["werden"]["pres"].split()
        c = V[v]["comp"]
        mark = R.choice(["morgen", "nächste Woche", "bald", "im Sommer"])
        if re.search(r"\b(Uhr|am)\b", c):
            mark = "morgen"
        ans = "%s %s %s %s %s." % (s, w_[p], mark, c, v)
        bad = ["%s %s %s %s %s." % (s, w_[p], mark, v, c), "%s %s %s %s %s." % (s, w_[(p + 1) % 6] if w_[(p + 1) % 6] != w_[p] else w_[(p + 2) % 6], mark, c, v),
               "%s %s %s %s %s." % (s, TAB["wollen"]["pres"].split()[p] if R.random() < 0.5 else form(v, "pres", p)[0], mark, c, v if R.random() < 0.5 else S.form(v, "pres", p)[0])]
        return item("Which sentence is in the future tense and correct? (%s)" % b(v), ans, [x for x in dict.fromkeys(bad) if x != ans],
                    "Future = %s + infinitive at the end: %s. Note: %s means “want to”, not “will”." % (b("werden"), b(ans), b("wollen")))
    return mk


# ------------------------------------------------------------------ Konjunktiv II
K2_BANK = [("Wenn ich Zeit ____, ____ ich dich besuchen.", ["hätte", "würde"]), ("Wenn ich reich ____, ____ ich ein großes Haus kaufen.", ["wäre", "würde"]),
           ("Wenn es nicht regnen ____, ____ wir schwimmen gehen.", ["würde", "könnten"]), ("Wenn du mehr lernen ____, ____ du bessere Noten.", ["würdest", "hättest"]),
           ("Wenn wir ein Auto ____, ____ wir nach Italien fahren.", ["hätten", "würden"]), ("Wenn ich du ____, ____ ich zum Arzt gehen.", ["wäre", "würde"]),
           ("Wenn er Geld ____, ____ er ein neues Handy kaufen.", ["hätte", "würde"]), ("Wenn ihr Lust ____, ____ ihr mitkommen.", ["hättet", "könntet"]),
           ("Wenn das Wetter schön ____, ____ wir picknicken.", ["wäre", "würden"]), ("Wenn ich fliegen ____, ____ ich um die Welt reisen.", ["könnte", "würde"])]


def k2_if_maker():
    def mk(R):
        s, (a1, a2) = R.choice(K2_BANK)
        ans = "%s … %s" % (a1, a2)
        pres = {"hätte": "habe", "wäre": "bin", "würde": "werde", "hätten": "haben", "würdest": "wirst", "hättest": "hast", "hättet": "habt", "könntet": "könnt",
                "könnte": "kann", "würden": "werden", "könnten": "können"}
        prat = {"hätte": "hatte", "wäre": "war", "würde": "wurde", "hätten": "hatten", "würdest": "wurdest", "hättest": "hattest", "hättet": "hattet",
                "könntet": "konntet", "könnte": "konnte", "würden": "wurden", "könnten": "konnten"}
        w = ["%s … %s" % (pres[a1], pres[a2]), "%s … %s" % (prat[a1], prat[a2]), "%s … %s" % (a1, pres[a2])]
        return item("Complete the unreal condition: %s" % b(s), ans, w,
                    "Unreal (imagined) conditions use Konjunktiv II in both parts: %s." % b(s.replace("____", a1, 1).replace("____", a2, 1)))
    return mk


K2_USE = [("____ du mir bitte helfen?", "Könntest", ["Kannst", "Konntest", "Wirst"], "a polite request"),
          ("Ich ____ gern einen Kaffee.", "hätte", ["habe", "hatte", "würde"], "a polite order (ich hätte gern = I would like)"),
          ("An deiner Stelle ____ ich das nicht machen.", "würde", ["werde", "wurde", "will"], "advice"),
          ("Du ____ mehr schlafen.", "solltest", ["sollst", "musst", "willst"], "advice (should)"),
          ("Ich ____ so gern Klavier spielen können!", "würde", ["werde", "wurde", "will"], "a wish"),
          ("Es ____ schön, wenn du kommst.", "wäre", ["ist", "war", "würde"], "a polite or imagined statement"),
          ("____ Sie mir sagen, wo der Bahnhof ist?", "Könnten", ["Können", "Konnten", "Werden"], "a polite question"),
          ("Wenn ich doch mehr Zeit ____!", "hätte", ["habe", "hatte", "hat"], "a wish (if only)"),
          ("Ich ____ jetzt lieber am Strand.", "wäre", ["bin", "war", "würde"], "a wish"),
          ("Das ____ ich nicht gedacht.", "hätte", ["habe", "hatte", "würde"], "a past unreal statement (hätte … gedacht = would have thought)")]


def k2_use_maker():
    return bank_maker([("Complete with Konjunktiv II: %s" % b(s), a, w, "Konjunktiv II for %s: %s." % (why, b(s.replace("____", a)))) for s, a, w, why in K2_USE])


def k2_form_maker():
    verbs = ["sein", "haben", "werden", "können", "müssen", "dürfen", "sollen", "wollen", "mögen", "wissen"]

    def mk(R):
        v = R.choice(verbs)
        p = R.choice(S.PERS)
        ans = TAB[v]["k2"].split()[p]
        w = [TAB[v]["prat"].split()[p], TAB[v]["pres"].split()[p], TAB[v]["k2"].split()[(p + 1) % 6]]
        return item("What is the Konjunktiv II of %s for %s?" % (b(v), b(S.PRON[p] if p != 2 else "er / sie / es")), ans, [x for x in dict.fromkeys(w) if x != ans],
                    "Konjunktiv II is built from the simple past, usually with an umlaut: %s → %s." % (b(TAB[v]["prat"].split()[p]), b(ans)))
    return mk


# ------------------------------------------------------------------ relative clauses
REL = [("Das ist der Mann, ____ in Hamburg wohnt.", "der", "m", "nom"), ("Das ist die Frau, ____ in Hamburg wohnt.", "die", "f", "nom"),
       ("Das ist das Kind, ____ Klavier spielt.", "das", "n", "nom"), ("Das sind die Leute, ____ nebenan wohnen.", "die", "pl", "nom"),
       ("Der Film, ____ ich gesehen habe, war toll.", "den", "m", "acc"), ("Die Jacke, ____ ich gekauft habe, ist blau.", "die", "f", "acc"),
       ("Das Buch, ____ du liest, ist spannend.", "das", "n", "acc"), ("Die Schuhe, ____ ich trage, sind neu.", "die", "pl", "acc"),
       ("Der Freund, ____ ich helfe, heißt Tom.", "dem", "m", "dat"), ("Die Lehrerin, ____ ich das Heft gebe, ist nett.", "der", "f", "dat"),
       ("Das Kind, ____ ich das Eis kaufe, lacht.", "dem", "n", "dat"), ("Die Kinder, ____ wir helfen, sind klein.", "denen", "pl", "dat"),
       ("Der Junge, ____ Vater Arzt ist, heißt Ben.", "dessen", "m", "gen"), ("Die Frau, ____ Auto rot ist, wohnt hier.", "deren", "f", "gen"),
       ("Der Lehrer, ____ wir gesehen haben, ist neu.", "den", "m", "acc"), ("Die Stadt, in ____ ich wohne, ist klein.", "der", "f", "dat"),
       ("Der Park, in ____ wir spielen, ist groß.", "dem", "m", "dat"), ("Das Hotel, in ____ wir wohnen, ist alt.", "dem", "n", "dat"),
       ("Der Hund, ____ im Garten bellt, ist laut.", "der", "m", "nom"), ("Die Freunde, mit ____ ich spiele, sind lustig.", "denen", "pl", "dat"),
       ("Der Kuchen, ____ du gebacken hast, schmeckt super.", "den", "m", "acc"), ("Die Frau, mit ____ ich spreche, ist meine Tante.", "der", "f", "dat"),
       ("Das Mädchen, ____ dort steht, ist meine Schwester.", "das", "n", "nom"), ("Der Mann, ____ ich gefragt habe, wusste es nicht.", "den", "m", "acc"),
       ("Das ist der Bus, ____ zum Bahnhof fährt.", "der", "m", "nom"), ("Die Leute, ____ Haus wir gekauft haben, sind umgezogen.", "deren", "pl", "gen"),
       ("Der Zug, mit ____ wir fahren, hat Verspätung.", "dem", "m", "dat"), ("Das Spiel, ____ wir gewonnen haben, war schwer.", "das", "n", "acc")]
REL_WHY = {"nom": "it is the subject of the relative clause", "acc": "it is the direct object in the relative clause",
           "dat": "the relative clause needs the dative (a dative verb or preposition)", "gen": "it shows possession (whose)"}
REL_G = {"m": "masculine", "f": "feminine", "n": "neuter", "pl": "plural"}


def relative_maker(only=None):
    rows = [r for r in REL if only is None or r[3] in only]

    def mk(R):
        s, a, g, c = R.choice(rows)
        w = [x for x in ("der", "die", "das", "den", "dem", "denen", "dessen", "deren") if x != a]
        return item("Choose the relative pronoun: %s" % b(s), a, near(a, w, R),
                    "The noun is %s (gender / number) and %s (%s): %s." % (REL_G[g], REL_WHY[c], {"nom": "nominative", "acc": "accusative", "dat": "dative", "gen": "genitive"}[c],
                                                                       b(s.replace("____", a))))
    return mk


def relative_order_maker():
    rows = [("Das ist der Mann. Er wohnt in Hamburg.", "Das ist der Mann, der in Hamburg wohnt.", ["Das ist der Mann, der wohnt in Hamburg.", "Das ist der Mann der in Hamburg wohnt.", "Das ist der Mann, wer in Hamburg wohnt."]),
            ("Ich habe ein Buch. Ich lese es gern.", "Ich habe ein Buch, das ich gern lese.", ["Ich habe ein Buch, das ich lese gern.", "Ich habe ein Buch, was ich gern lese.", "Ich habe ein Buch, dass ich gern lese."]),
            ("Wo ist die Jacke? Ich habe sie gestern gekauft.", "Wo ist die Jacke, die ich gestern gekauft habe?", ["Wo ist die Jacke, die ich habe gestern gekauft?", "Wo ist die Jacke, welche habe ich gestern gekauft?", "Wo ist die Jacke, die ich gestern habe gekauft?"]),
            ("Das ist mein Freund. Ich helfe ihm.", "Das ist mein Freund, dem ich helfe.", ["Das ist mein Freund, den ich helfe.", "Das ist mein Freund, dem helfe ich.", "Das ist mein Freund, der ich helfe."]),
            ("Kennst du die Frau? Ihr Hund bellt so laut.", "Kennst du die Frau, deren Hund so laut bellt?", ["Kennst du die Frau, ihr Hund so laut bellt?", "Kennst du die Frau, deren Hund bellt so laut?", "Kennst du die Frau, dessen Hund so laut bellt?"]),
            ("Das ist das Kino. Wir gehen oft dorthin.", "Das ist das Kino, in das wir oft gehen.", ["Das ist das Kino, in dem wir oft gehen.", "Das ist das Kino, das wir oft gehen.", "Das ist das Kino, in das gehen wir oft."]),
            ("Die Kinder spielen draußen. Sie sind laut.", "Die Kinder, die draußen spielen, sind laut.", ["Die Kinder, die spielen draußen, sind laut.", "Die Kinder die draußen spielen sind laut.", "Die Kinder, denen draußen spielen, sind laut."]),
            ("Das ist die Lehrerin. Ich mag sie sehr.", "Das ist die Lehrerin, die ich sehr mag.", ["Das ist die Lehrerin, die ich mag sehr.", "Das ist die Lehrerin, der ich sehr mag.", "Das ist die Lehrerin, was ich sehr mag."]),
            ("Hier ist der Schlüssel. Ich habe ihn gesucht.", "Hier ist der Schlüssel, den ich gesucht habe.", ["Hier ist der Schlüssel, den ich habe gesucht.", "Hier ist der Schlüssel, der ich gesucht habe.", "Hier ist der Schlüssel, dass ich gesucht habe."]),
            ("Wo ist das Mädchen? Ich soll ihm das Buch geben.", "Wo ist das Mädchen, dem ich das Buch geben soll?", ["Wo ist das Mädchen, das ich das Buch geben soll?", "Wo ist das Mädchen, dem ich soll das Buch geben?", "Wo ist das Mädchen, dem ich das Buch soll geben?"]),
            ("Das ist der Junge. Sein Vater ist Pilot.", "Das ist der Junge, dessen Vater Pilot ist.", ["Das ist der Junge, sein Vater Pilot ist.", "Das ist der Junge, deren Vater Pilot ist.", "Das ist der Junge, dessen Vater ist Pilot."]),
            ("Ich kenne die Leute. Sie wohnen nebenan.", "Ich kenne die Leute, die nebenan wohnen.", ["Ich kenne die Leute, die wohnen nebenan.", "Ich kenne die Leute, denen nebenan wohnen.", "Ich kenne die Leute die nebenan wohnen."]),
            ("Der Film war langweilig. Wir haben ihn gestern gesehen.", "Der Film, den wir gestern gesehen haben, war langweilig.", ["Der Film, den wir haben gestern gesehen, war langweilig.", "Der Film, der wir gestern gesehen haben, war langweilig.", "Der Film, den wir gestern gesehen haben war langweilig."]),
            ("Das ist meine Freundin. Ich gehe oft mit ihr ins Kino.", "Das ist meine Freundin, mit der ich oft ins Kino gehe.", ["Das ist meine Freundin, mit die ich oft ins Kino gehe.", "Das ist meine Freundin, mit der ich gehe oft ins Kino.", "Das ist meine Freundin, der ich oft mit ins Kino gehe."]),
            ("Wie heißt der Arzt? Du warst bei ihm.", "Wie heißt der Arzt, bei dem du warst?", ["Wie heißt der Arzt, bei den du warst?", "Wie heißt der Arzt, bei dem warst du?", "Wie heißt der Arzt, dem du bei warst?"]),
            ("Die Kinder sind nett. Ich helfe ihnen bei den Hausaufgaben.", "Die Kinder, denen ich bei den Hausaufgaben helfe, sind nett.", ["Die Kinder, die ich bei den Hausaufgaben helfe, sind nett.", "Die Kinder, denen ich helfe bei den Hausaufgaben, sind nett.", "Die Kinder, denen helfe ich bei den Hausaufgaben, sind nett."]),
            ("Das ist das Haus. Wir haben früher darin gewohnt.", "Das ist das Haus, in dem wir früher gewohnt haben.", ["Das ist das Haus, in das wir früher gewohnt haben.", "Das ist das Haus, in dem wir haben früher gewohnt.", "Das ist das Haus, wo in wir früher gewohnt haben."]),
            ("Die Frau ist meine Nachbarin. Ihre Katze ist weggelaufen.", "Die Frau, deren Katze weggelaufen ist, ist meine Nachbarin.", ["Die Frau, dessen Katze weggelaufen ist, ist meine Nachbarin.", "Die Frau, ihre Katze weggelaufen ist, ist meine Nachbarin.", "Die Frau, deren Katze ist weggelaufen, ist meine Nachbarin."]),
            ("Das ist das Spiel. Es macht mir am meisten Spaß.", "Das ist das Spiel, das mir am meisten Spaß macht.", ["Das ist das Spiel, das macht mir am meisten Spaß.", "Das ist das Spiel, dem mir am meisten Spaß macht.", "Das ist das Spiel, dass mir am meisten Spaß macht."])]
    return bank_maker([("Join the sentences with a relative clause: %s" % b(s), a, w, "The relative pronoun agrees with the noun, takes the case it needs in its own clause, and the verb goes to the end: %s." % b(a)) for s, a, w in rows])


# ------------------------------------------------------------------ passive
PASS = [("Das Haus", "bauen", "gebaut", "the house", "build", "built"), ("Die Briefe", "schreiben", "geschrieben", "the letters", "write", "written"),
        ("Das Auto", "reparieren", "repariert", "the car", "repair", "repaired"), ("Der Kuchen", "backen", "gebacken", "the cake", "bake", "baked"),
        ("Die Fenster", "putzen", "geputzt", "the windows", "clean", "cleaned"), ("Das Essen", "kochen", "gekocht", "the food", "cook", "cooked"),
        ("Die Tür", "öffnen", "geöffnet", "the door", "open", "opened"), ("Der Müll", "trennen", "getrennt", "the trash", "sort", "sorted"),
        ("Das Fest", "feiern", "gefeiert", "the party", "celebrate", "celebrated"), ("Der Brief", "schicken", "geschickt", "the letter", "send", "sent"),
        ("Deutsch", "sprechen", "gesprochen", "German", "speak", "spoken"), ("Die Rechnung", "bezahlen", "bezahlt", "the bill", "pay", "paid"),
        ("Das Fahrrad", "stehlen", "gestohlen", "the bike", "steal", "stolen"), ("Die Hausaufgaben", "korrigieren", "korrigiert", "the homework", "correct", "corrected")]
PL_SUBJ = {"Die Briefe", "Die Fenster", "Die Hausaufgaben"}


def passive_maker(tenses=("pres", "prat")):
    def mk(R):
        s, v, pp, en_s, en_v, en_pp = R.choice(PASS)
        t = R.choice(tenses)
        pl = s in PL_SUBJ
        p = 5 if pl else 2
        if t == "pres":
            aux = TAB["werden"]["pres"].split()[p]
            ans = "%s %s %s." % (s, aux, pp)
            en = "%s %s being %s." % (cap(en_s), "are" if pl else "is", en_pp)
            w = ["%s %s %s." % (s, "sind" if pl else "ist", pp), "%s %s %s." % (s, aux, v), "%s %s %s." % (s, TAB["werden"]["pres"].split()[2 if pl else 5], pp)]
            e = "Present passive = %s + past participle: %s. (%s + participle describes a state, not an action.)" % (b("werden"), b(ans), b("sein"))
        elif t == "prat":
            aux = TAB["werden"]["prat"].split()[p]
            ans = "%s %s %s." % (s, aux, pp)
            en = "%s %s %s." % (cap(en_s), "were" if pl else "was", en_pp)
            w = ["%s %s %s." % (s, "waren" if pl else "war", pp), "%s %s %s." % (s, "werden" if pl else "wird", pp), "%s %s %s." % (s, "hatten" if pl else "hatte", pp)]
            e = "Simple past passive = %s + past participle: %s." % (b("wurde"), b(ans))
        else:
            aux = "sind" if pl else "ist"
            ans = "%s %s %s worden." % (s, aux, pp)
            en = "%s %s been %s." % (cap(en_s), "have" if pl else "has", en_pp)
            w = ["%s %s %s geworden." % (s, aux, pp), "%s %s %s worden." % (s, "haben" if pl else "hat", pp), "%s %s %s." % (s, "wurden" if pl else "wurde", pp)]
            e = "Perfect passive = %s + participle + %s (not geworden): %s." % (b("sein"), b("worden"), b(ans))
        return item("Which sentence means “%s” (something is done to it: %s passive)?" % (en, {"pres": "present", "prat": "simple past"}.get(t, "perfect")), ans, w, e)
    return mk


def active_passive_maker():
    rows = [("Der Mechaniker repariert das Auto.", "Das Auto wird vom Mechaniker repariert."), ("Die Kinder backen einen Kuchen.", "Ein Kuchen wird von den Kindern gebacken."),
            ("Viele Leute sprechen Deutsch.", "Deutsch wird von vielen Leuten gesprochen."), ("Der Lehrer korrigiert die Tests.", "Die Tests werden vom Lehrer korrigiert."),
            ("Meine Mutter kocht das Essen.", "Das Essen wird von meiner Mutter gekocht."), ("Ein Dieb stahl das Fahrrad.", "Das Fahrrad wurde von einem Dieb gestohlen."),
            ("Die Firma baute das Haus.", "Das Haus wurde von der Firma gebaut."), ("Goethe schrieb den Faust.", "Der Faust wurde von Goethe geschrieben."),
            ("Der Postbote bringt die Briefe.", "Die Briefe werden vom Postboten gebracht."), ("Die Schüler schreiben einen Test.", "Ein Test wird von den Schülern geschrieben."),
            ("Mein Bruder wäscht das Auto.", "Das Auto wird von meinem Bruder gewaschen."), ("Die Polizei fand das Fahrrad.", "Das Fahrrad wurde von der Polizei gefunden."),
            ("Der Arzt untersucht den Patienten.", "Der Patient wird vom Arzt untersucht."), ("Die Nachbarn feiern ein Fest.", "Ein Fest wird von den Nachbarn gefeiert."),
            ("Mozart komponierte die Oper.", "Die Oper wurde von Mozart komponiert."), ("Der Koch bereitet das Essen vor.", "Das Essen wird vom Koch vorbereitet."),
            ("Die Stadt baut eine neue Schule.", "Eine neue Schule wird von der Stadt gebaut."), ("Meine Oma strickt den Pullover.", "Der Pullover wird von meiner Oma gestrickt."),
            ("Die Kinder malten die Bilder.", "Die Bilder wurden von den Kindern gemalt."), ("Der Wind zerstörte das Dach.", "Das Dach wurde vom Wind zerstört."),
            ("Die Lehrerin erklärt die Aufgabe.", "Die Aufgabe wird von der Lehrerin erklärt."), ("Ein Hund biss den Briefträger.", "Der Briefträger wurde von einem Hund gebissen.")]

    def mk(R):
        a, p = R.choice(rows)
        parts = p.split(" von ") if " von " in p else p.split(" vom ")
        doer = a.split(" ")[:1] if a.split(" ")[0] in ("Goethe", "Mozart") else a.split(" ")[:2]
        wrong_by = ("mit " + doer[0]) if len(doer) == 1 else "von " + S.low(" ".join(doer))
        w = [re.sub(r" (wird|werden|wurden|wurde) ", lambda m: {"wird": " ist ", "werden": " sind ", "wurden": " waren ", "wurde": " war "}[m.group(1)], p),
             re.sub(r" (?:vom|von) .* (\S+\.)$", lambda m: " %s %s" % (wrong_by, m.group(1)), p),
             re.sub(r" (wird|werden|wurden|wurde) ", lambda m: " haben " if m.group(1) in ("werden", "wurden") else " hat ", p)]
        return item("Change to the passive, using a form of %s in the same tense: %s" % (b("werden"), b(a)), p, [x for x in dict.fromkeys(w) if x != p],
                    "The object becomes the subject, the verb becomes %s + participle, and the doer goes after %s: %s." % (b("werden"), b("von + dative"), b(p)))
    return mk


# ------------------------------------------------------------------ zu + infinitive, um … zu
ZU = [("Ich habe keine Lust, ____ (schwimmen).", "zu schwimmen", ["schwimmen", "zu schwimmt", "um schwimmen"]),
      ("Es ist schwer, Deutsch ____ (lernen).", "zu lernen", ["lernen", "zu gelernt", "zu lerne"]),
      ("Ich versuche, früh ____ (aufstehen).", "aufzustehen", ["zu aufstehen", "aufstehen zu", "aufstehen"]),
      ("Vergiss nicht, mich ____ (anrufen).", "anzurufen", ["zu anrufen", "anrufen", "an zu rufen"]),
      ("Er hat angefangen, Gitarre ____ (spielen).", "zu spielen", ["spielen", "zu spielt", "gespielt"]),
      ("Hast du Zeit, mir ____ (helfen)?", "zu helfen", ["helfen", "zu hilfst", "um helfen"]),
      ("Ich hoffe, dich bald ____ (sehen).", "zu sehen", ["sehen", "zu siehst", "gesehen"]),
      ("Wir haben vor, nach Italien ____ (fahren).", "zu fahren", ["fahren", "zu fährt", "fahren zu"]),
      ("Ich kann ____ (schwimmen).", "schwimmen", ["zu schwimmen", "geschwommen", "schwimme"]),
      ("Ich muss morgen früh ____ (aufstehen).", "aufstehen", ["aufzustehen", "zu aufstehen", "aufgestanden"]),
      ("Es macht Spaß, im Meer ____ (schwimmen).", "zu schwimmen", ["schwimmen", "geschwommen", "zu schwimmt"]),
      ("Ich möchte ein Eis ____ (essen).", "essen", ["zu essen", "gegessen", "esse"]),
      ("Es ist wichtig, genug Wasser ____ (trinken).", "zu trinken", ["trinken", "getrunken", "zu trinkt"]),
      ("Sie hat vergessen, das Fenster ____ (zumachen).", "zuzumachen", ["zu zumachen", "zumachen", "zugemacht"])]
UMZU = [("Ich spare Geld, ____ ein Fahrrad zu kaufen.", "um", ["damit", "für", "weil"]), ("Ich lerne Deutsch, ____ in Berlin zu studieren.", "um", ["damit", "für", "dass"]),
        ("Er steht früh auf, ____ den Bus nicht zu verpassen.", "um", ["damit", "für", "weil"]), ("Ich gehe zum Bäcker, ____ Brot zu kaufen.", "um", ["für", "damit", "zu"]),
        ("Ich erkläre es dir, ____ du es verstehst.", "damit", ["um", "für", "zu"]), ("Wir fahren langsam, ____ die Kinder sicher sind.", "damit", ["um", "weil", "für"]),
        ("Sie trainiert jeden Tag, ____ fit zu bleiben.", "um", ["damit", "für", "dass"]), ("Ich schreibe es auf, ____ ich es nicht vergesse.", "damit", ["um", "zu", "für"]),
        ("Ich gehe ins Fitnessstudio, ____ stärker zu werden.", "um", ["damit", "weil", "für"]), ("Mein Vater arbeitet viel, ____ wir in Urlaub fahren können.", "damit", ["um", "weil", "zu"])]


def zu_maker():
    return bank_maker([("Complete: %s" % b(s.split(" (")[0]) + " (" + s.split(" (")[1], a, w,
                        ("After modal verbs there is no %s: %s." % (b("zu"), b(s.split(" (")[0].replace("____", a))) if not a.startswith("zu") and "zu" not in a[1:4] and a not in ("aufzustehen", "anzurufen", "zuzumachen")
                         else "After expressions like Lust haben, versuchen, vergessen, es ist schwer use %s + infinitive%s: %s." % (b("zu"), " (with separable verbs, zu goes between prefix and verb)" if a in ("aufzustehen", "anzurufen", "zuzumachen") else "", b(s.split(" (")[0].replace("____", a)))))
                       for s, a, w in ZU])


def umzu_maker():
    return bank_maker([("Complete (in order to): %s" % b(s), a, w if a == "um" else ["ohne" if x == "weil" else x for x in w],
                        ("%s + %s + infinitive when the subject is the same in both parts: %s." % (b("um"), b("zu"), b(s.replace("____", a))) if a == "um"
                         else "%s + subordinate clause when the subjects are different (or no zu-infinitive): %s." % (b("damit"), b(s.replace("____", a))))) for s, a, w in UMZU])


# ------------------------------------------------------------------ wenn / als / wann
WAW = [("____ ich klein war, wohnte ich in Köln.", "Als", "one time / period in the past"), ("____ ich Zeit habe, lese ich.", "Wenn", "every time / in the present"),
       ("Ich weiß nicht, ____ der Zug kommt.", "wann", "a question about time (when?)"), ("____ wir in Rom waren, regnete es.", "Als", "one occasion in the past"),
       ("Immer ____ es regnete, blieben wir zu Hause.", "wenn", "repeated events in the past (whenever)"), ("____ beginnt die Schule?", "Wann", "a direct question"),
       ("____ du kommst, essen wir.", "Wenn", "the future / a condition"), ("____ er den Brief las, lachte er.", "Als", "one occasion in the past"),
       ("Kannst du mir sagen, ____ der Film beginnt?", "wann", "an indirect question"), ("Jedes Mal, ____ ich ihn sehe, lacht er.", "wenn", "every time"),
       ("____ ich zehn Jahre alt war, bekam ich einen Hund.", "Als", "one time in the past"), ("Ich bin froh, ____ die Ferien beginnen.", "wenn", "a future event"),
       ("____ hast du Geburtstag?", "Wann", "a direct question"), ("____ meine Oma uns besuchte, backte sie immer Kuchen.", "Wenn", "repeated events in the past (whenever)"),
       ("Weißt du, ____ die Party anfängt?", "wann", "an indirect question"), ("____ wir ankamen, war es schon dunkel.", "Als", "one occasion in the past")]


def wenn_als_maker():
    def mk(R):
        s, a, why = R.choice(WAW)
        w = [x for x in ("wenn", "als", "wann", "ob") if x != a.lower()]
        if a[0].isupper():
            w = [cap(x) for x in w]
        return item("Choose %s, %s or %s: %s" % (b("wenn"), b("als"), b("wann"), b(s)), a, w,
                    "%s is used for %s: %s." % (b(a), why, b(s.replace("____", a))))
    return mk


# ------------------------------------------------------------------ verbs with prepositions, da- / wo-compounds
VP = [("warten", "auf", "acc", "wait for", "Ich warte ____ den Bus."), ("denken", "an", "acc", "think of", "Ich denke oft ____ dich."),
      ("sich freuen", "auf", "acc", "look forward to", "Ich freue mich ____ die Ferien."), ("sich freuen", "über", "acc", "be happy about", "Ich freue mich ____ das Geschenk."),
      ("sich interessieren", "für", "acc", "be interested in", "Er interessiert sich ____ Fußball."), ("Angst haben", "vor", "dat", "be afraid of", "Sie hat Angst ____ Spinnen."),
      ("sprechen", "über", "acc", "talk about", "Wir sprechen ____ den Film."), ("sich erinnern", "an", "acc", "remember", "Erinnerst du dich ____ den Urlaub?"),
      ("teilnehmen", "an", "dat", "take part in", "Ich nehme ____ der Diskussion teil."), ("träumen", "von", "dat", "dream of", "Ich träume ____ einem Hund."),
      ("sich kümmern", "um", "acc", "take care of", "Er kümmert sich ____ seine Schwester."), ("bitten", "um", "acc", "ask for", "Ich bitte dich ____ Hilfe."),
      ("sich ärgern", "über", "acc", "be annoyed about", "Ich ärgere mich ____ den Lärm."), ("fragen", "nach", "dat", "ask about", "Er fragt ____ dem Weg."),
      ("sich beschweren", "über", "acc", "complain about", "Sie beschwert sich ____ das Essen."), ("glauben", "an", "acc", "believe in", "Glaubst du ____ Geister?"),
      ("sich verlieben", "in", "acc", "fall in love with", "Er hat sich ____ sie verliebt."), ("Lust haben", "auf", "acc", "feel like", "Ich habe Lust ____ Pizza."),
      ("sich bedanken", "für", "acc", "say thank you for", "Ich bedanke mich ____ die Einladung."), ("abhängen", "von", "dat", "depend on", "Das hängt ____ der Zeit ab."),
      ("sich gewöhnen", "an", "acc", "get used to", "Ich gewöhne mich ____ die neue Schule."), ("sich vorbereiten", "auf", "acc", "prepare for", "Wir bereiten uns ____ den Test vor.")]
PREPS = ["auf", "an", "für", "über", "vor", "von", "um", "nach", "mit", "in"]


VP_ALSO = {"sich streiten": ("um",), "sich bewerben": ("auf", "für"), "sich vorbereiten": ("für",), "sprechen": ("von",), "erzählen": ("über",), "träumen": ("über",)}
VP_NEAR = [{"talk about", "discuss", "tell about"}, {"think of", "think of (opinion)", "remember"}, {"meet up with", "make a date with"}, {"take care of", "look after", "deal with"}]


def verb_prep_maker():
    def mk(R):
        v, p, c, en, s = R.choice(VP)
        w = [x for x in PREPS if x != p and x not in VP_ALSO.get(v, ())]
        return item("Complete (%s): %s" % (en, b(s)), p, near(p, w, R),
                    "%s + %s: %s." % (b(v), b(p + " + " + ("accusative" if c == "acc" else "dative")), b(s.replace("____", p))))
    return mk


PERSON_OBJ = ("dich", "verliebt", "seine Schwester")


def da_wo_maker():
    rows = [r for r in VP if not any(x in r[4] for x in PERSON_OBJ)]

    def mk(R):
        v, p, c, en, s = R.choice(rows)
        r = "r" if p[0] in "aeiouü" else ""
        da = "da" + r + p
        wo = "wo" + r + p
        if R.random() < 0.5:
            ans = cap(wo)
            w = [cap(p) + " was", "Was " + p, cap("wo" + p if r else "wor" + p)]
            q = "Which one question word asks about the thing in %s?" % b(s.replace("____", p))
            return item(q, ans, w, "For things, %s + preposition becomes %s (add -r- before a vowel): %s." % (b("was"), b(wo), b(ans)))
        ans = da
        w = [p + " es", p + " das", "da" + p if r else "dar" + p]
        return item("In %s, which one word can replace %s + the thing after it?" % (b(s.replace("____", p)), b(p)), ans, w,
                    "For things, %s + preposition becomes %s: %s. (For people, keep the pronoun: %s.)" % (b("es / das"), b(da), b(da), b(p + " ihm / ihr")))
    return mk


# ------------------------------------------------------------------ genitive
GEN_N = ["Vater", "Mutter", "Lehrer", "Lehrerin", "Bruder", "Schwester", "Freund", "Freundin", "Kind", "Mädchen", "Mann", "Frau", "Arzt", "Junge"]
GEN_OBJ = ["Auto", "Haus", "Fahrrad", "Handy", "Hund", "Katze", "Tasche", "Zimmer", "Computer", "Jacke"]
GEN_P = [("wegen", "because of", ["Regen", "Wetter", "Stau", "Krankheit"]), ("trotz", "despite", ["Regen", "Wetter", "Kälte", "Stau"]),
         ("während", "during", ["Ferien", "Unterricht", "Film", "Reise"]), ("statt", "instead of", ["Kaffee", "Auto", "Buch", "Jacke"])]
GEN_MAIN = {"wegen": ["kommen wir zu spät.", "bleiben wir zu Hause.", "fällt das Spiel aus."], "trotz": ["gehen wir spazieren.", "sind alle pünktlich.", "hatten wir Spaß."],
            "während": ["darf man nicht telefonieren.", "ist mein Bruder eingeschlafen.", "habe ich viel gelesen."], "statt": ["möchte ich etwas anderes.", "habe ich ein Fahrrad bekommen."]}
for _n, _g, _pl, _en in [("Regen", "m", "Regen", "rain"), ("Wetter", "n", "Wetter", "weather"), ("Stau", "m", "Staus", "traffic jam"), ("Krankheit", "f", "Krankheiten", "illness"),
                         ("Kälte", "f", "Kälte", "cold"), ("Unterricht", "m", "Unterricht", "class"), ("Reise", "f", "Reisen", "trip"), ("Kaffee", "m", "Kaffees", "coffee"),
                         ("Ferien", "pl", "Ferien", "vacation")]:
    NOUN.setdefault(_n, (_n, _g, _pl, _en))


def gen_prep_maker():
    return gen_maker(0)


def gen_maker(share=0.55):
    def mk(R):
        if R.random() < share:
            o = R.choice(GEN_OBJ)
            og = NOUN[o][1]
            n = R.choice(GEN_N)
            g = NOUN[n][1]
            ans = "des" if g in "mn" else "der"
            nn = noun_case(n, g, "gen")
            sent = "%s %s ____ %s ist neu." % (cap(ART[og]), o, nn)
            w = [x for x in ("des", "der", "dem", "den") if x != ans]
            return item("Complete with the genitive (whose?): %s" % b(sent), ans, w,
                        "Genitive: %s for masculine and neuter (+ -s / -es on the noun), %s for feminine and plural: %s." % (b("des"), b("der"), b(sent.replace("____", ans))))
        p, en, ns = R.choice(GEN_P)
        n = R.choice(ns)
        g = NOUN[n][1]
        ans = DEF["gen"]["pl" if g == "pl" else g]
        nn = n if g in ("f", "pl") else noun_case(n, g, "gen")
        if n in ("Wetter", "Regen", "Stau", "Unterricht", "Kaffee", "Film") or g == "m" or g == "n":
            nn = noun_case(n, g, "gen") if n != "Film" else "Films"
        m = R.choice(GEN_MAIN[p])
        sent = "%s ____ %s %s" % (cap(p), nn, m)
        w = [DEF["dat"]["pl" if g == "pl" else g], DEF["acc"]["pl" if g == "pl" else g], "dem" if ans != "dem" else "den"]
        return item("Complete with the article (%s = %s): %s" % (b(p), en, b(sent)), ans, [x for x in dict.fromkeys(w) if x != ans],
                    "%s takes the genitive: %s." % (b(p), b(sent.replace("____", ans))))
    NOUN.setdefault("Film", ("Film", "m", "Filme", "movie"))
    return mk


def gen_s_maker():
    rows = [("Annas Bruder", "Anna’s brother", ["Anna’s Bruder", "Bruder Anna", "der Bruder Annas’"]), ("Pauls Fahrrad", "Paul’s bike", ["Paul’s Fahrrad", "das Fahrrad von Pauls", "Fahrrad Paul"]),
            ("Lenas Mutter", "Lena’s mother", ["Lena’s Mutter", "die Mutter Lena", "Lena Mutter"]), ("Max’ Hund", "Max’s dog", ["Maxs Hund", "Max’s Hund", "der Hund Max’s"]),
            ("das Auto meines Vaters", "my father’s car", ["das Auto meinen Vaters", "das Auto meines Vater", "meines Vaters’ Auto"]),
            ("die Tasche meiner Schwester", "my sister’s bag", ["die Tasche meines Schwester", "die Tasche meiner Schwesters", "die Tasche mein Schwester"]),
            ("das Zimmer der Kinder", "the children’s room", ["das Zimmer den Kindern", "das Zimmer des Kinder", "das Kinders Zimmer"]),
            ("die Farbe des Hauses", "the color of the house", ["die Farbe des Haus", "die Farbe dem Haus", "die Farbe der Hauses"])]
    return bank_maker([("How do you say “%s”?" % en, a, w, "Correct: %s. Names add -s without an apostrophe (only names ending in -s, -x, -z take ’)." % b(a) if "’" not in a and a[0].isupper() or a.startswith("Max")
                        else "Correct: %s. The genitive article and the -(e)s ending show possession." % b(a)) for a, en, w in rows])


# ------------------------------------------------------------------ adjective endings
ADJ = [("groß", "big"), ("klein", "small"), ("neu", "new"), ("alt", "old"), ("rot", "red"), ("blau", "blue"), ("schön", "beautiful"), ("billig", "cheap"),
       ("teuer", "expensive"), ("schwarz", "black"), ("gut", "good"), ("lustig", "funny"), ("nett", "nice"), ("interessant", "interesting"), ("modern", "modern"),
       ("grün", "green"), ("weiß", "white"), ("klug", "clever"), ("jung", "young"), ("dunkel", "dark")]
ADJ_STEM = {"teuer": "teur", "dunkel": "dunkl"}
ADJ_N = ["Hund", "Tisch", "Ball", "Garten", "Film", "Computer", "Rucksack", "Stift", "Mann", "Lehrer", "Freund", "Katze", "Blume", "Tasche", "Lampe", "Jacke",
         "Wohnung", "Frau", "Lehrerin", "Freundin", "Haus", "Buch", "Auto", "Bett", "Fahrrad", "Handy", "Kind", "Kleid", "Hemd", "Bild"]
ADJ_PEOPLE = {"Mann", "Lehrer", "Freund", "Frau", "Lehrerin", "Freundin", "Kind"}
ADJ_OK_P = {"klein", "alt", "jung", "nett", "lustig", "klug", "neu", "interessant"}
ADJ_OK_T = {"groß", "klein", "neu", "alt", "rot", "blau", "schön", "billig", "teuer", "schwarz", "gut", "modern", "grün", "weiß", "dunkel", "interessant"}
FRAMES = {"nom": ["Das ist {art} {adj} {n}.", "{Art} {adj} {n} ist hier."], "acc": ["Ich habe {art} {adj} {n}.", "Ich sehe {art} {adj} {n}."],
          "dat": ["Ich träume von {art} {adj} {n}.", "Wir sprechen von {art} {adj} {n}."]}


def adj_form(a, e):
    st = ADJ_STEM.get(a, a)
    return st + e


def adj_end_maker(arts=("def", "indef"), cases=("nom", "acc", "dat")):
    def mk(R):
        a, en = R.choice(ADJ)
        n = R.choice([x for x in ADJ_N if (x in ADJ_PEOPLE and a in ADJ_OK_P) or (x not in ADJ_PEOPLE and a in ADJ_OK_T)])
        g = NOUN[n][1]
        art = R.choice(arts)
        c = R.choice(cases)
        if art == "none":
            c = R.choice([x for x in cases if x != "nom"] or ["acc"])
        pl = art != "none" and R.random() < 0.15 and c != "nom"
        gg = "pl" if pl else g
        if art == "def":
            article = DEF[c][gg]
        elif art == "indef":
            if pl:
                article = {"nom": "meine", "acc": "meine", "dat": "meinen"}[c]
            else:
                article = INDEF[c][g]
        else:
            article = ""
        e = adj_end("indef" if (art == "indef" and not pl) else ("def" if art != "none" else "none"), c, gg)
        if art == "indef" and pl:
            e = "en"
        nn = NOUN[n][2] if pl else n
        if c == "dat":
            nn = noun_case(n, g, "dat", pl=pl)
        elif c != "nom" and not pl:
            nn = noun_case(n, g, c)
        frame = R.choice(FRAMES[c])
        if art == "none":
            frame = R.choice(["Ich sehe {adj} {n}.", "Ich mag {adj} {n}."]) if c == "acc" else "Ich träume von {adj} {n}."
            nn = NOUN[n][2] if c == "acc" else noun_case(n, g, "dat", pl=True)
            gg = "pl"
            e = adj_end("none", c, "pl")
        sent = frame.format(art=article, Art=cap(article), adj="____", n=nn).replace("  ", " ")
        if frame.startswith("{Art}") and pl:
            sent = sent.replace(" ist ", " sind ")
        ans = adj_form(a, e)
        cands = [adj_form(a, x) for x in ("e", "en", "er", "es", "em") if x != e] + [a]
        expl = {"def": "After %s the ending is -e or -en (weak ending)." % b(article), "indef": "After %s the adjective shows the gender%s." % (b(article), "" if pl else ""),
                "none": "With no article, the adjective takes the article’s ending (strong ending)."}[art]
        if art == "indef" and gg != "pl" and c in ("nom", "acc") and g in "mn" and article in ("ein",):
            expl = "%s does not show the gender, so the adjective does: -%s (%s, %s)." % (b(article), e, GW[g], {"nom": "nominative", "acc": "accusative"}[c])
        return item("Complete with %s (%s): %s" % (b(a), en, b(sent)), ans, near(ans, cands, R),
                    "%s%s is %s %s. %s %s" % (b(n), " (plural)" if gg == "pl" else "", GW.get(g, "plural") if gg != "pl" else "plural",
                                               {"nom": "nominative", "acc": "accusative", "dat": "dative"}[c], expl, b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ false friends
FALSE_DE = [
 ("bekommen", "to get, to receive", "to become (werden)"), ("das Gift", "poison", "a gift (das Geschenk)"), ("der Chef", "the boss", "a cook (der Koch)"),
 ("das Handy", "the cell phone", "handy, useful (praktisch)"), ("also", "so, therefore", "also, too (auch)"), ("fast", "almost", "fast (schnell)"),
 ("sensibel", "sensitive", "sensible (vernünftig)"), ("aktuell", "current, up to date", "actual (tatsächlich)"), ("eventuell", "possibly", "eventually (schließlich)"),
 ("das Rezept", "the recipe or prescription", "a receipt (die Quittung)"), ("der Rock", "the skirt", "a rock (der Felsen)"), ("die Hose", "the pants", "a hose (der Schlauch)"),
 ("die Art", "the kind, type", "art (die Kunst)"), ("die Mappe", "the folder", "a map (die Karte)"), ("bald", "soon", "bald (kahl)"), ("brav", "well-behaved", "brave (mutig)"),
 ("der Rat", "the advice", "a rat (die Ratte)"), ("spenden", "to donate", "to spend (ausgeben)"), ("wer", "who", "where (wo)"), ("will", "want(s)", "will (wird)"),
 ("der Mist", "the manure, rubbish", "mist (der Nebel)"), ("die Kaution", "the deposit", "caution (die Vorsicht)"),
 ("das Kind", "the child", "kind, nice (nett)"), ("der Fabrik", "", ""), ("die Fabrik", "the factory", "fabric (der Stoff)"), ("blank", "shiny, polished", "blank, empty (leer)"),
 ("die Lust", "desire, wanting to do something", "lust only in a sexual sense (Lust haben = feel like)"), ("der Dom", "the cathedral", "a dome (die Kuppel)"),
 ("der Herd", "the stove", "a herd (die Herde)"), ("die Wand", "the wall", "a wand (der Zauberstab)"), ("der See", "the lake", "the sea (das Meer)"),
 ("die Note", "the grade, mark", "a note (die Notiz)"), ("der Kraut", "", ""), ("das Kraut", "the herb, cabbage", "a crowd (die Menge)"), ("sympathisch", "likeable, friendly", "sympathetic (mitfühlend)"),
 ("bilden", "to form, to educate", "to build (bauen)"), ("die Puppe", "the doll", "a puppy (der Welpe)"), ("der Smoking", "the tuxedo", "smoking (das Rauchen)"),
 ("die Konfession", "the religious denomination", "a confession (das Geständnis)"), ("das Lokal", "the restaurant, pub", "a local person (der Einheimische)"),
]
FALSE_DE = [r for r in FALSE_DE if r[1]]


def false_friend_maker():
    def mk(R):
        de, en, trap = R.choice(FALSE_DE)
        if R.random() < 0.55:
            w = [trap.split(" (")[0]] + near(en, [x[1] for x in FALSE_DE if x[0] != de], R, 2)
            return item("What does %s really mean?" % b(de), en, w, "%s means “%s”. It does not mean “%s”%s." % (b(de), en, trap.split(" (")[0],
                        (": that is " + b(trap.split("(")[1].rstrip(")"))) if "(" in trap else ""), en=True)
        if "(" not in trap:
            return None
        target = trap.split(" (")[0]
        good = trap.split("(")[1].rstrip(")")
        w = [de] + [x[0] for x in R.sample(FALSE_DE, 6) if x[0] != de][:2]
        return item("How do you say “%s” in German? (careful!)" % target, good, w,
                    "“%s” is %s. %s looks similar but means “%s”." % (target, b(good), b(de), en))
    return mk


# ------------------------------------------------------------------ translation
EN_SUBJ = [(0, "Ich", "I"), (1, "Du", "you"), (2, "Er", "he"), (2, "Lena", "Lena"), (3, "Wir", "we"), (5, "Meine Eltern", "my parents")]
NO_TR = {"glauben", "kennen", "wohnen", "liegen", "sitzen", "stehen", "verstehen", "denken"}


def en_v(v, t, p, s_en):
    d = V[v]
    third = p == 2
    base_ = d["en"]
    first, rest = (base_.split(" ", 1) + [""])[:2]
    rest = (" " + rest) if rest else ""

    def s3(w):
        if w.endswith(("s", "sh", "ch", "x", "o")):
            return w + "es"
        if w.endswith("y") and w[-2] not in "aeiou":
            return w[:-1] + "ies"
        return w + "s"
    pp_en = {"go": "gone", "eat": "eaten", "see": "seen", "write": "written", "speak": "spoken", "take": "taken", "give": "given", "fly": "flown", "swim": "swum",
             "drink": "drunk", "sing": "sung", "fall": "fallen", "forget": "forgotten", "get": "got", "win": "won", "lose": "lost", "throw": "thrown", "wear": "worn",
             "run": "run", "come": "come", "begin": "begun", "know": "known", "do": "done", "be": "been", "read": "read", "lie": "lain", "catch": "caught",
             "find": "found", "start": "started", "buy": "bought", "meet": "met", "sleep": "slept", "understand": "understood", "bring": "brought", "think": "thought",
             "stand": "stood", "sit": "sat", "tell": "told", "pay": "paid", "send": "sent", "have": "had", "jump": "jumped"}
    pp = pp_en.get(first, d["enp"].split(" ")[0])
    if t == "pres":
        if base_ == "be":
            vb = {0: "am"}.get(p, "is" if third else "are")
        elif base_ == "have":
            vb = "has" if third else "have"
        else:
            vb = (s3(first) if third else first) + rest
    elif t in ("prat", "perf"):
        vb = d["enp"] if base_ != "be" else ("was" if p in (0, 2) else "were")
    elif t == "fut":
        vb = "will " + base_
    else:
        vb = ("has " if third else "have ") + pp + rest
    return vb


def translate_maker(tenses=("pres",)):
    verbs = [v for v in V if not V[v]["sep"] or V[v]["en"]]
    verbs = [v for v in verbs if v not in NO_TR and V[v]["enc"] is not None and V[v]["comp"]]

    def mk(R):
        v = R.choice(verbs)
        t = R.choice(tenses)
        if t == "perf" and v in TAB:
            return None
        p, s, s_en = R.choice(EN_SUBJ)
        mark_de, mark_en = {"pres": ("", ""), "perf": ("gestern", " yesterday"), "prat": ("gestern", " yesterday"), "fut": ("morgen", " tomorrow")}[t]
        en = "%s %s %s%s." % (cap(s_en), en_v(v, t, p, s_en), V[v]["enc"], mark_en)
        en = re.sub(r"\s+", " ", en).replace(" .", ".")
        f, r = form(v, t, p)
        c = V[v]["comp"]
        mid = ((mark_de + " ") if mark_de else "") + c
        if re.search(r"\b(Uhr|am)\b", c) and mark_de:
            mid = mark_de + " " + c
        good = re.sub(r"\s+", " ", "%s %s %s %s." % (s, f, mid, r)).replace(" .", ".")
        bads = []
        q2 = (p + 2) % 6 if p != 2 else 3
        f2, r2 = form(v, t, q2 if q2 != p else (p + 1) % 6)
        bads.append(re.sub(r"\s+", " ", "%s %s %s %s." % (s, f2, mid, r2)).replace(" .", "."))
        t2 = {"pres": "perf", "perf": "pres", "prat": "fut", "fut": "pres"}[t]
        f3, r3 = form(v, t2, p)
        mid3 = ((({"pres": "", "perf": "gestern", "prat": "gestern", "fut": "morgen"}[t2] + " ") if t2 != "pres" else "") + c)
        bads.append(re.sub(r"\s+", " ", "%s %s %s %s." % (s, f3, mid3, r3)).replace(" .", "."))
        if r:
            bads.append(re.sub(r"\s+", " ", "%s %s %s %s." % (s, f, r, mid)).replace(" .", "."))
        else:
            other_v = R.choice([x for x in verbs if x != v and V[x]["comp"] == c] or [None])
            if other_v:
                f4, r4 = form(other_v, t, p)
                bads.append(re.sub(r"\s+", " ", "%s %s %s %s." % (s, f4, mid, r4)).replace(" .", "."))
            else:
                bads.append(re.sub(r"\s+", " ", "%s %s %s." % (s, mid, (f + " " + r).strip())).replace(" .", "."))
        bads = [x for x in dict.fromkeys(bads) if x != good]
        if len(bads) < 3:
            bads.append(re.sub(r"\.$", "", good) + " nicht.")
        return item("Which sentence means “%s”?" % en, good, bads[:3],
                    "%s (%s) + %s of %s: %s." % (b(s), PNAME[p].split(" (")[0], TSHORT[t], b(v), b(good)))
    return mk


# ------------------------------------------------------------------ reading
NAMES_F = ["Lena", "Mia", "Hannah", "Emma", "Sophie", "Lea", "Marie", "Clara"]
NAMES_M = ["Jonas", "Leon", "Paul", "Felix", "Lukas", "Max", "Tim", "Ben"]
CITIES = [("Hamburg", "Deutschland"), ("München", "Deutschland"), ("Köln", "Deutschland"), ("Dresden", "Deutschland"), ("Leipzig", "Deutschland"),
          ("Wien", "Österreich"), ("Graz", "Österreich"), ("Zürich", "der Schweiz"), ("Bern", "der Schweiz"), ("Bremen", "Deutschland")]
HOBBY = [("Fußball spielen", "playing soccer"), ("Romane lesen", "reading novels"), ("Gitarre spielen", "playing the guitar"), ("schwimmen", "swimming"),
         ("kochen", "cooking"), ("tanzen", "dancing"), ("zeichnen", "drawing"), ("Rad fahren", "cycling")]
HATE = [("Mathe", "math"), ("frühes Aufstehen", "getting up early"), ("den Winter", "winter"), ("Horrorfilme", "horror movies"),
        ("Hausaufgaben", "homework"), ("Fisch", "fish")]
PETS = [("einen Hund", "a dog"), ("eine Katze", "a cat"), ("zwei Fische", "two fish"), ("ein Kaninchen", "a rabbit"), ("einen Wellensittich", "a budgie"), ("", "no pets")]
SUBJS = [("Geschichte", "history"), ("Englisch", "English"), ("Biologie", "biology"), ("Kunst", "art"), ("Musik", "music"), ("Erdkunde", "geography")]
JOBS = [("Arzt", "Ärztin", "a doctor"), ("Lehrer", "Lehrerin", "a teacher"), ("Ingenieur", "Ingenieurin", "an engineer"), ("Journalist", "Journalistin", "a journalist"),
        ("Tierarzt", "Tierärztin", "a vet"), ("Koch", "Köchin", "a cook")]
TRIPS = [("an den Strand", "am Strand", "to the beach"), ("in die Berge", "in den Bergen", "to the mountains"), ("nach Berlin", "in Berlin", "to Berlin"),
         ("nach Spanien", "in Spanien", "to Spain"), ("aufs Land", "auf dem Land", "to the countryside")]
NUMW = ["null", "einen", "zwei", "drei"]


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
    trip_to, trip_in, trip_en = R.choice(TRIPS)
    t_up = R.choice([6, 7])
    if sib == 0:
        fam = "Ich bin Einzelkind."
        fam_key = "Ich bin Einzelkind"
    elif sib == 1:
        fam = "Ich habe einen Bruder."
        fam_key = "Ich habe einen Bruder"
    else:
        fam = "Ich habe %s Brüder." % NUMW[sib]
        fam_key = "Ich habe %s Brüder" % NUMW[sib]
    pet_s = "Ich habe kein Haustier." if not pet else "Ich habe %s." % pet
    text = ("Hallo! Ich heiße %s und bin %s Jahre alt. Ich wohne in %s in %s. %s %s Ich stehe um %s Uhr auf. Mein Lieblingsfach ist %s. "
            "In meiner Freizeit %s ich am liebsten, aber ich mag %s nicht. Letzten Sommer bin ich mit meiner Familie %s gefahren. Später möchte ich %s werden.") % (
        n, T.num_words(age), city, country, fam, pet_s, T.num_words(t_up), sub, hob.split()[-1] if " " in hob else hob, hate, trip_to, job[1] if fem else job[0])
    if " " in hob:
        obj, verb = hob.rsplit(" ", 1)
        conj = {"spielen": "spiele", "lesen": "lese", "fahren": "fahre"}[verb]
        text = text.replace("In meiner Freizeit %s ich am liebsten," % verb, "In meiner Freizeit %s ich am liebsten %s," % (conj, obj))
    else:
        conj = {"schwimmen": "schwimme", "kochen": "koche", "tanzen": "tanze", "zeichnen": "zeichne"}[hob]
        text = text.replace("In meiner Freizeit %s ich am liebsten," % hob, "In meiner Freizeit %s ich am liebsten," % conj)
    nm = n
    lieb = [x for x in re.split(r"(?<=[.!]) ", text) if "am liebsten" in x][0].split(", aber")[0]
    qs = [("How old is %s?" % nm, "%d" % age, ["%d" % x for x in (age - 2, age + 1, age + 3)], "ich bin %s Jahre alt" % T.num_words(age)),
          ("Where does %s live?" % nm, "in %s" % city, ["in %s" % c[0] for c in CITIES if c[0] != city][:6], "Ich wohne in %s" % city),
          ("What does %s like doing most?" % nm, hob_en, [h[1] for h in HOBBY if h[1] != hob_en], lieb),
          ("What doesn’t %s like?" % nm, hate_en, [h[1] for h in HATE if h[1] != hate_en], "ich mag %s nicht" % hate),
          ("What is %s’s favorite subject?" % nm, sub_en, [s[1] for s in SUBJS if s[1] != sub_en], "Mein Lieblingsfach ist %s" % sub),
          ("What time does %s get up?" % nm, "at %d" % t_up, ["at %d" % x for x in (5, 8, 9, 10) if x != t_up], "Ich stehe um %s Uhr auf" % T.num_words(t_up)),
          ("Where did %s go last summer?" % nm, trip_en, [t[2] for t in TRIPS if t[2] != trip_en], "bin ich %s gefahren" % trip_to),
          ("What would %s like to be?" % nm, job[2], [j[2] for j in JOBS if j[2] != job[2]], "möchte ich %s werden" % (job[1] if fem else job[0])),
          ("How many brothers does %s have?" % nm, str(sib), [str(x) for x in range(0, 5) if x != sib], fam_key),
          ("What pets does %s have?" % nm, pet_en, [p[1] for p in PETS if p[1] != pet_en], "Ich habe kein Haustier" if not pet else "Ich habe %s" % pet)]
    return text, qs


def reading_maker():
    def mk(R):
        text, qs = passage(R)
        q, a, w, key = R.choice(qs)
        return item("<span class='pas'><span lang='de'>%s</span></span>%s" % (text, q), a, near(a, w, R), "The text says %s." % b(key), en=True)
    return mk


# ------------------------------------------------------------------ word formation (compounds)
COMP = [("das Haus", "die Tür", "die Haustür", "the front door"), ("der Apfel", "der Saft", "der Apfelsaft", "the apple juice"),
        ("die Schule", "die Tasche", "die Schultasche", "the school bag"), ("der Geburtstag", "der Kuchen", "der Geburtstagskuchen", "the birthday cake"),
        ("das Kind", "der Garten", "der Kindergarten", "the kindergarten"), ("die Hand", "der Schuh", "der Handschuh", "the glove"),
        ("das Fahrrad", "der Helm", "der Fahrradhelm", "the bike helmet"), ("der Fuß", "der Ball", "der Fußball", "the soccer ball"),
        ("das Zimmer", "die Pflanze", "die Zimmerpflanze", "the houseplant"), ("die Stadt", "der Plan", "der Stadtplan", "the city map"),
        ("das Wort", "das Buch", "das Wörterbuch", "the dictionary"), ("der Tisch", "die Lampe", "die Tischlampe", "the desk lamp"),
        ("das Auto", "die Bahn", "die Autobahn", "the freeway"), ("die Kartoffel", "der Salat", "der Kartoffelsalat", "the potato salad")]


def compound_maker():
    def mk(R):
        a, c, w_, en = R.choice(COMP)
        art = w_.split()[0]
        wr = [x for x in ("der", "die", "das") if x != art] + ["den"]
        return item("What is the article of the compound %s (%s + %s = %s)?" % (b(w_.split()[1]), b(a), b(c), en), art, wr[:3],
                    "A compound noun takes the gender of its last part: %s → %s." % (b(c), b(w_)))
    return mk


# ------------------------------------------------------------------ more data (pool sizes)
REL += [("Der Arzt, ____ mir geholfen hat, war sehr nett.", "der", "m", "nom"), ("Die Katze, ____ auf dem Sofa schläft, heißt Mimi.", "die", "f", "nom"),
        ("Das Fahrrad, ____ vor der Tür steht, gehört mir.", "das", "n", "nom"), ("Die Schüler, ____ in der ersten Reihe sitzen, sind laut.", "die", "pl", "nom"),
        ("Die Lehrerin, ____ Mathe unterrichtet, ist neu.", "die", "f", "nom"), ("Der Zug, ____ um acht abfährt, ist voll.", "der", "m", "nom"),
        ("Das Restaurant, ____ neben dem Kino ist, ist teuer.", "das", "n", "nom"), ("Die Bücher, ____ auf dem Tisch liegen, sind alt.", "die", "pl", "nom"),
        ("Der Pullover, ____ du trägst, ist schön.", "den", "m", "acc"), ("Die Stadt, ____ wir besucht haben, war toll.", "die", "f", "acc"),
        ("Das Lied, ____ wir gehört haben, war laut.", "das", "n", "acc"), ("Die Fotos, ____ du gemacht hast, sind super.", "die", "pl", "acc"),
        ("Der Brief, ____ ich bekommen habe, ist von Oma.", "den", "m", "acc"), ("Die Suppe, ____ mein Vater kocht, ist lecker.", "die", "f", "acc"),
        ("Das Handy, ____ ich verloren habe, war neu.", "das", "n", "acc"), ("Die Freunde, ____ ich eingeladen habe, kommen um sieben.", "die", "pl", "acc"),
        ("Der Junge, ____ ich im Park getroffen habe, heißt Max.", "den", "m", "acc"), ("Der Kaffee, ____ du gemacht hast, ist zu stark.", "den", "m", "acc"),
        ("Die Oma, ____ ich Blumen schenke, wird achtzig.", "der", "f", "dat"), ("Der Nachbar, ____ der Hund gehört, ist nicht da.", "dem", "m", "dat"),
        ("Die Leute, ____ ich geholfen habe, waren dankbar.", "denen", "pl", "dat"), ("Das Mädchen, ____ ich den Weg erklärt habe, war aus Spanien.", "dem", "n", "dat"),
        ("Der Stuhl, auf ____ du sitzt, ist kaputt.", "dem", "m", "dat"), ("Die Schule, auf ____ ich gehe, ist groß.", "die", "f", "acc"),
        ("Das Mädchen, ____ Bruder in meiner Klasse ist, heißt Lea.", "dessen", "n", "gen"), ("Der Mann, ____ Auto kaputt ist, wartet auf den Bus.", "dessen", "m", "gen"),
        ("Die Kinder, ____ Eltern arbeiten, essen in der Schule.", "deren", "pl", "gen"), ("Die Lehrerin, ____ Unterricht ich mag, ist krank.", "deren", "f", "gen")]
PASS += [("Der Rasen", "mähen", "gemäht", "the lawn", "mow", "mowed"), ("Das Zimmer", "aufräumen", "aufgeräumt", "the room", "tidy", "tidied"),
         ("Die Kartoffeln", "schälen", "geschält", "the potatoes", "peel", "peeled"), ("Das Paket", "liefern", "geliefert", "the package", "deliver", "delivered"),
         ("Die Brücke", "renovieren", "renoviert", "the bridge", "renovate", "renovated"), ("Der Film", "zeigen", "gezeigt", "the movie", "show", "shown"),
         ("Die Gäste", "einladen", "eingeladen", "the guests", "invite", "invited"), ("Das Spiel", "gewinnen", "gewonnen", "the game", "win", "won")]
PL_SUBJ |= {"Die Kartoffeln", "Die Gäste"}
ZU += [("Ich habe keine Zeit, ins Kino ____ (gehen).", "zu gehen", ["gehen", "zu geht", "gegangen"]),
       ("Es ist verboten, hier ____ (parken).", "zu parken", ["parken", "zu parkt", "geparkt"]),
       ("Wir haben beschlossen, ein Haus ____ (kaufen).", "zu kaufen", ["kaufen", "zu kauft", "gekauft"]),
       ("Er hat versprochen, pünktlich ____ (kommen).", "zu kommen", ["kommen", "zu kommt", "gekommen"]),
       ("Ich freue mich, dich ____ (kennenlernen).", "kennenzulernen", ["zu kennenlernen", "kennenlernen", "kennengelernt"]),
       ("Es ist nicht leicht, früh ____ (einschlafen).", "einzuschlafen", ["zu einschlafen", "einschlafen", "eingeschlafen"]),
       ("Wir dürfen hier nicht ____ (rauchen).", "rauchen", ["zu rauchen", "geraucht", "raucht"]),
       ("Du sollst mehr Obst ____ (essen).", "essen", ["zu essen", "gegessen", "isst"]),
       ("Hör auf, so laut ____ (singen)!", "zu singen", ["singen", "gesungen", "zu singst"]),
       ("Es ist gesund, viel ____ (laufen).", "zu laufen", ["laufen", "zu läuft", "gelaufen"]),
       ("Ich habe vergessen, die Tür ____ (abschließen).", "abzuschließen", ["zu abschließen", "abschließen", "abgeschlossen"]),
       ("Er will Pilot ____ (werden).", "werden", ["zu werden", "geworden", "wird"]),
       ("Sie hat keine Angst, allein ____ (reisen).", "zu reisen", ["reisen", "zu reist", "gereist"]),
       ("Wir können morgen ____ (mitkommen).", "mitkommen", ["mitzukommen", "zu mitkommen", "mitgekommen"])]
UMZU += [("Ich gehe in die Bibliothek, ____ zu lernen.", "um", ["damit", "für", "weil"]), ("Er ruft an, ____ einen Termin zu machen.", "um", ["damit", "für", "dass"]),
         ("Ich spreche langsam, ____ alle mich verstehen.", "damit", ["um", "für", "zu"]), ("Wir stehen früh auf, ____ den Sonnenaufgang zu sehen.", "um", ["damit", "weil", "für"]),
         ("Sie gibt mir ihre Nummer, ____ ich sie anrufen kann.", "damit", ["um", "zu", "weil"]), ("Er fährt nach Spanien, ____ Spanisch zu lernen.", "um", ["damit", "für", "dass"]),
         ("Ich mache das Fenster auf, ____ frische Luft hereinkommt.", "damit", ["um", "für", "zu"]), ("Wir sparen, ____ uns ein Auto zu kaufen.", "um", ["damit", "weil", "für"]),
         ("Die Lehrerin schreibt an die Tafel, ____ wir die Wörter sehen.", "damit", ["um", "zu", "für"]), ("Ich trinke Kaffee, ____ wach zu bleiben.", "um", ["damit", "für", "weil"]),
         ("Er nimmt einen Regenschirm mit, ____ er nicht nass wird.", "damit", ["um", "zu", "für"]), ("Ich trage eine Mütze, ____ nicht zu frieren.", "um", ["damit", "weil", "für"])]
VP += [("sich entschuldigen", "für", "acc", "apologize for", "Ich entschuldige mich ____ die Verspätung."), ("lachen", "über", "acc", "laugh about", "Wir lachen ____ den Witz."),
       ("suchen", "nach", "dat", "look for", "Ich suche ____ meinem Schlüssel."), ("sich streiten", "über", "acc", "argue about", "Die Kinder streiten sich ____ das Spielzeug."),
       ("sich treffen", "mit", "dat", "meet up with", "Ich treffe mich heute ____ meiner Freundin."), ("erzählen", "von", "dat", "tell about", "Er erzählt ____ seiner Reise."),
       ("schreiben", "an", "acc", "write to", "Ich schreibe ____ meine Oma."), ("sich bewerben", "um", "acc", "apply for", "Sie bewirbt sich ____ eine Stelle."),
       ("diskutieren", "über", "acc", "discuss", "Wir diskutieren ____ das Problem."), ("halten", "von", "dat", "think of (opinion)", "Was hältst du ____ dem Plan?"),
       ("sich konzentrieren", "auf", "acc", "concentrate on", "Ich konzentriere mich ____ die Prüfung."), ("riechen", "nach", "dat", "smell of", "Es riecht ____ Kuchen."),
       ("sich beschäftigen", "mit", "dat", "deal with", "Ich beschäftige mich ____ dem Thema."), ("aufpassen", "auf", "acc", "look after", "Kannst du ____ meinen Hund aufpassen?"),
       ("sich verabreden", "mit", "dat", "make a date with", "Ich verabrede mich ____ Tom."), ("bestehen", "aus", "dat", "consist of", "Der Kuchen besteht ____ Mehl, Eiern und Zucker.")]
PREPS += ["aus"]
FALSE_DE += [r for r in [
 ("die Chance", "the chance, opportunity", "chance meaning luck (der Zufall)"), ("der Kittel", "the smock, lab coat", "a kettle (der Wasserkocher)"),
 ("die Pension", "the guesthouse or retirement pension", "a pension fund only (die Rentenkasse)"), ("die Stange", "the pole, rod", "strange (seltsam)"),
 ("arm", "poor", "an arm (der Arm)"), ("das Gymnasium", "the academic high school", "a gym (die Turnhalle)"), ("der Mörder", "the murderer", "a murder (der Mord)"),
 ("die Marmelade", "the jam", "marmalade only (die Orangenmarmelade)"), ("dick", "fat, thick", "a rude word in English (no German meaning)"),
 ("der Flipper", "the pinball machine", "a flipper (die Flosse)"), ("der Oldtimer", "the vintage car", "an old-timer (ein alter Hase)"),
 ("der Beamer", "the projector", "a BMW car (der BMW)"), ("der Billion", "", ""), ("die Billion", "a million million (10¹²)", "a billion (die Milliarde)"),
 ("ordinär", "vulgar, common", "ordinary (gewöhnlich)"), ("genial", "brilliant", "genial (freundlich)"),
 ("die Hochschule", "the university, college", "a high school (die Oberschule)"), ("der Zylinder", "the top hat or cylinder", "a cylinder only (der Zylinder)"),
 ("die Promotion", "the doctorate (PhD)", "a promotion at work (die Beförderung)"), ("der Igel", "the hedgehog", "an eagle (der Adler)"),
 ("die Kost", "the food, diet", "the cost (die Kosten)"), ("die Hut", "", ""), ("der Hut", "the hat", "a hut (die Hütte)"),
 ("der Schellfisch", "the haddock", "shellfish (die Meeresfrüchte)"), ("winken", "to wave", "to wink (zwinkern)"), ("die Wange", "the cheek", "a wing (der Flügel)"),
] if r[1]]
FALSE_DE = [r for r in FALSE_DE if r[0] not in ("dick", "der Zylinder", "die Marmelade", "die Pension")]
IMP_V += [("bleiben", "bleib", "bleibt", "hier"), ("zeigen", "zeig", "zeigt", "mir das Foto"), ("laufen", "lauf", "lauft", "schneller"), ("tragen", "trag", "tragt", "die Tasche"),
          ("waschen", "wasch", "wascht", "dir die Hände"), ("bringen", "bring", "bringt", "mir ein Glas Wasser"), ("einkaufen", "kauf", "kauft", "Milch ein"),
          ("mitkommen", "komm", "kommt", "mit"), ("zumachen", "mach", "macht", "das Fenster zu"), ("einsteigen", "steig", "steigt", "schnell ein"),
          ("werfen", "wirf", "werft", "den Ball"), ("treffen", "triff", "trefft", "das Ziel"), ("abholen", "hol", "holt", "mich um acht ab"), ("singen", "sing", "singt", "lauter")]


CASE_EN = {"nom": "nominative", "acc": "accusative", "dat": "dative", "gen": "genitive"}


def rel_case_maker():
    def mk(R):
        s, a, g, c = R.choice(REL)
        full = s.replace("____", "<u>%s</u>" % a)
        return item("Which case is the relative pronoun %s in %s?" % (b(a), b(full)), CASE_EN[c], [x for x in CASE_EN.values() if x != CASE_EN[c]],
                    "The noun is %s, and %s. So the pronoun is %s: %s." % (REL_G[g], REL_WHY[c], CASE_EN[c], b(s.replace("____", a))), en=True)
    return mk


def vp_case_maker():
    def mk(R):
        v, p, c, en, s = R.choice(VP)
        ans = CASE_EN[c]
        return item("%s + %s (%s): which case follows %s?" % (b(v), b(p), en, b(p)), ans, ["dative" if c == "acc" else "accusative", "nominative", "genitive"],
                    "%s takes %s + %s: %s." % (b(v), b(p), ans, b(s.replace("____", p))), en=True)
    return mk


def vp_meaning_maker():
    def mk(R):
        v, p, c, en, s = R.choice(VP)
        others = [x[3] for x in VP if x[3] != en and x[0] != v and not any({en, x[3]} <= g for g in VP_NEAR)]
        return item("What does %s mean?" % b("%s %s" % (v, p)), en, near(en, others, R), "%s = “%s”: %s." % (b(v + " " + p), en, b(s.replace("____", p))), en=True)
    return mk


UMZU_JOIN = [("Ich lerne viel. Ich will die Prüfung bestehen.", "Ich lerne viel, um die Prüfung zu bestehen.", ["Ich lerne viel, um die Prüfung bestehen.", "Ich lerne viel, für die Prüfung zu bestehen.", "Ich lerne viel, damit die Prüfung zu bestehen."]),
             ("Er spart Geld. Er will ein Auto kaufen.", "Er spart Geld, um ein Auto zu kaufen.", ["Er spart Geld, um zu ein Auto kaufen.", "Er spart Geld, für ein Auto zu kaufen.", "Er spart Geld, um ein Auto kaufen."]),
             ("Wir fahren nach Berlin. Wir wollen unsere Oma besuchen.", "Wir fahren nach Berlin, um unsere Oma zu besuchen.", ["Wir fahren nach Berlin, um zu unsere Oma besuchen.", "Wir fahren nach Berlin, damit unsere Oma zu besuchen.", "Wir fahren nach Berlin, um unsere Oma besuchen."]),
             ("Ich stehe früh auf. Ich will den Bus nicht verpassen.", "Ich stehe früh auf, um den Bus nicht zu verpassen.", ["Ich stehe früh auf, um nicht den Bus verpassen.", "Ich stehe früh auf, um den Bus zu nicht verpassen.", "Ich stehe früh auf, für den Bus nicht zu verpassen."]),
             ("Sie geht in den Supermarkt. Sie will Milch kaufen.", "Sie geht in den Supermarkt, um Milch zu kaufen.", ["Sie geht in den Supermarkt, um Milch kaufen.", "Sie geht in den Supermarkt, für Milch zu kaufen.", "Sie geht in den Supermarkt, um zu Milch kaufen."]),
             ("Ich rufe dich an. Du sollst es wissen.", "Ich rufe dich an, damit du es weißt.", ["Ich rufe dich an, um du es weißt.", "Ich rufe dich an, damit du weißt es.", "Ich rufe dich an, um es zu wissen du."]),
             ("Er trainiert jeden Tag. Er will fit bleiben.", "Er trainiert jeden Tag, um fit zu bleiben.", ["Er trainiert jeden Tag, um fit bleiben.", "Er trainiert jeden Tag, damit fit zu bleiben.", "Er trainiert jeden Tag, für fit zu bleiben."]),
             ("Ich mache das Licht an. Die Kinder sollen lesen können.", "Ich mache das Licht an, damit die Kinder lesen können.", ["Ich mache das Licht an, um die Kinder lesen können.", "Ich mache das Licht an, damit die Kinder können lesen.", "Ich mache das Licht an, um die Kinder zu lesen."]),
             ("Wir kaufen ein. Wir wollen heute Abend kochen.", "Wir kaufen ein, um heute Abend zu kochen.", ["Wir kaufen ein, um heute Abend kochen.", "Wir kaufen ein, für heute Abend zu kochen.", "Wir kaufen ein, damit heute Abend zu kochen."]),
             ("Sie lernt Japanisch. Sie will in Tokio arbeiten.", "Sie lernt Japanisch, um in Tokio zu arbeiten.", ["Sie lernt Japanisch, um in Tokio arbeiten.", "Sie lernt Japanisch, für in Tokio zu arbeiten.", "Sie lernt Japanisch, damit in Tokio zu arbeiten."]),
             ("Ich gebe dir meine Adresse. Du sollst mir schreiben.", "Ich gebe dir meine Adresse, damit du mir schreibst.", ["Ich gebe dir meine Adresse, um du mir schreibst.", "Ich gebe dir meine Adresse, damit du schreibst mir.", "Ich gebe dir meine Adresse, um mir zu schreiben du."]),
             ("Er nimmt den Zug. Er will pünktlich ankommen.", "Er nimmt den Zug, um pünktlich anzukommen.", ["Er nimmt den Zug, um pünktlich zu ankommen.", "Er nimmt den Zug, um pünktlich ankommen.", "Er nimmt den Zug, für pünktlich anzukommen."])]


def umzu_join_maker():
    return bank_maker([("Join the sentences (in order to / so that): %s" % b(s), a, w,
                        ("Same subject → %s … %s + infinitive at the end: %s." % (b("um"), b("zu"), b(a))) if " um " in a else
                        ("Different subjects → %s + subordinate clause, verb at the end: %s." % (b("damit"), b(a)))) for s, a, w in UMZU_JOIN])


def passive_id_maker():
    def mk(R):
        s, v, pp, en_s, en_v, en_pp = R.choice(PASS)
        pl = s in PL_SUBJ
        t = R.choice(("pres", "prat"))
        aux = {"pres": ("werden" if pl else "wird"), "prat": ("wurden" if pl else "wurde")}[t]
        ans = "%s %s %s." % (s, aux, pp)
        st = {"pres": ("sind" if pl else "ist"), "prat": ("waren" if pl else "war")}[t]
        fut = "%s %s %s." % (s, "werden" if pl else "wird", "schön" if not pl else "schön")
        w = ["%s %s %s." % (s, st, pp), "%s %s %s." % (s, "haben" if pl else "hat", pp), "%s %s bald %s." % (s, "werden" if pl else "wird", "fertig")]
        return item("Which sentence is in the passive voice (an action is being done)?", ans, w,
                    "%s + participle is the passive (an action). %s + participle describes a state, and %s + participle is the active perfect." % (b("werden / wurde"), b("sein"), b("haben")))
    return mk
