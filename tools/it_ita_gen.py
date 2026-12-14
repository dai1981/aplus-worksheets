# -*- coding: utf-8 -*-
"""Italiano: generatori di domande（R = random.Random）。tutti restituiscono un item o None。"""
import re
from it_sci import it, gq
import it_ita_lex as L

AP = "’"


def g(s):
    return gq(s)


def cap(s):
    return s[0].upper() + s[1:]


def _w3(R, a, pool):
    w = sorted({x for x in pool if x and x.lower() != a.lower()})
    if len(w) < 3:
        return None
    return R.sample(w, 3)


# ------------------------------------------------------------ verbi
GIRLS = ["Giulia", "Sofia", "Anna", "Chiara", "Aurora", "Emma", "Sara", "Marta"]
BOYS = ["Marco", "Luca", "Matteo", "Leonardo", "Tommaso", "Davide", "Pietro", "Andrea"]
COMPL = {
    "parlare": "con la maestra", "cantare": "una canzone", "giocare": "a pallone in cortile", "mangiare": "una mela", "guardare": "un film",
    "ascoltare": "la musica", "lavorare": "in giardino", "abitare": "in una casa gialla", "ballare": "alla festa", "studiare": "la storia",
    "comprare": "il pane", "pagare": "il biglietto", "cercare": "le chiavi", "arrivare": "a scuola in orario", "tornare": "a casa",
    "entrare": "in classe", "cominciare": "un nuovo libro", "viaggiare": "in treno", "nuotare": "in piscina", "disegnare": "un castello",
    "camminare": "nel parco", "imparare": "una poesia", "aspettare": "l’autobus", "preparare": "la merenda", "lavare": "i piatti",
    "telefonare": "alla nonna", "chiamare": "il cane", "portare": "lo zaino", "restare": "a casa", "cenare": "presto",
    "credere": "alla storia del nonno", "ripetere": "la lezione", "vendere": "i biscotti", "ricevere": "una lettera", "temere": "il buio",
    "dormire": "nella tenda", "partire": "per il mare", "sentire": "un rumore", "servire": "il tè", "seguire": "la lezione",
    "finire": "i compiti", "capire": "la domanda", "pulire": "la stanza", "preferire": "il gelato alla fragola", "spedire": "una cartolina",
    "costruire": "una capanna", "colpire": "la palla", "essere": "in giardino", "avere": "un cane", "andare": "al cinema",
    "fare": "una torta", "dire": "la verità", "venire": "alla festa", "stare": "a casa", "dare": "un biscotto al cane",
    "potere": "uscire presto", "volere": "un gelato", "dovere": "studiare", "sapere": "la risposta", "uscire": "con gli amici",
    "bere": "un bicchiere d’acqua", "leggere": "un libro", "scrivere": "una lettera", "prendere": "il treno", "mettere": "il cappotto",
    "vedere": "un arcobaleno", "chiudere": "la porta", "correre": "nel prato", "vivere": "in città", "rispondere": "alla domanda",
    "decidere": "il nome del gatto", "aprire": "la finestra", "offrire": "la merenda", "perdere": "il treno", "scendere": "dal treno"}
EASY = ["parlare", "cantare", "giocare", "mangiare", "guardare", "ascoltare", "lavorare", "ballare", "studiare", "comprare", "cercare",
        "arrivare", "tornare", "entrare", "disegnare", "camminare", "imparare", "preparare", "lavare", "telefonare", "chiamare", "portare",
        "credere", "ripetere", "vendere", "ricevere", "leggere", "scrivere", "prendere", "mettere", "chiudere", "correre",
        "dormire", "partire", "sentire", "aprire", "finire", "capire", "pulire", "costruire", "essere", "avere"]
IRR_V = ["essere", "avere", "andare", "fare", "dire", "venire", "stare", "dare", "potere", "volere", "dovere", "sapere", "uscire", "bere"]
REM_OK = [v for v in COMPL if (v in L.IRR and "rem" in L.IRR[v]) or (v not in L.IRR and L.conj_of(v) in ("are", "ire"))
          or v in ("andare", "uscire", "aprire", "offrire", "potere", "dovere")]
REM_OK = [v for v in REM_OK if v not in ("potere", "dovere")]


PL5 = [("i bambini", "m"), ("le ragazze", "f"), ("Marco e Luca", "m"), ("Anna e Sara", "f"), ("i nonni", "m")]


def subject(R, p, key="", need_g=False):
    """(testo, genere) per la persona p。il nome dipende da key（niente domande uguali con un altro nome）"""
    h = sum(map(ord, key))
    if p == 2:
        f = (R.random() < 0.5) if need_g else (h % 2 == 0)
        return (GIRLS[h % len(GIRLS)], "f") if f else (BOYS[h % len(BOYS)], "m")
    if p == 5:
        if need_g:
            gg = R.choice("mf")
            opts = [x for x in PL5 if x[1] == gg]
            return opts[h % len(opts)]
        return PL5[h % len(PL5)]
    return L.PERS[p], "m"


def _typo(v, t, p):
    """errori di ortografia tipici"""
    out = []
    f = L.form(v, t, p)
    if v.endswith(("care", "gare")):
        out.append(f.replace("ch", "c", 1).replace("gh", "g", 1))
    if v.endswith(("ciare", "giare")) and t in ("fut", "cond"):
        out.append(f.replace("cer", "cier", 1).replace("ger", "gier", 1))
    if v.endswith("iare") and f.endswith("i") and not f.endswith("ii"):
        out.append(f + "i")
    return [x for x in out if x != f]


def coniuga(R, tenses, verbs=None):
    v = R.choice(verbs or EASY)
    if v not in COMPL:
        return None
    t = R.choice(tenses)
    p = R.randrange(6)
    if t in L.AUXT and L.aux(v) == "e" and p in (0, 1):
        return None
    if t == "rem" and v not in REM_OK:
        return None
    sj, gen = subject(R, p, v + t, t in L.AUXT and L.aux(v) == "e")
    a = L.form(v, t, p, gen)
    pool = [L.form(v, t, q, gen) for q in range(6) if q != p]
    pool += [L.form(v, tt, p, gen) for tt in ("pres", "imp", "fut", "cond", "cong", "congimp", "pp") if tt != t and not (tt == "rem" and v not in REM_OK)]
    pool = _typo(v, t, p) + pool
    if t in L.AUXT:
        aa = "avere" if L.aux(v) == "e" else "essere"
        pool.insert(0, L.forms(aa, L.AUXT[t][1])[p] + " " + (L.agree(L.part(v), gen, "s" if p < 3 else "p") if aa == "essere" else L.part(v)))
        if L.aux(v) == "e":
            pool.insert(0, a.split()[0] + " " + L.part(v) if gen == "f" or p >= 3 else a.split()[0] + " " + L.agree(L.part(v), "f", "s"))
    typo = [x for x in _typo(v, t, p) if x != a]
    w = typo[:1]
    rest = [x for x in pool if x not in w and x != a]
    R.shuffle(rest)
    for x in rest:
        if len(w) == 3:
            break
        if x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    if t == "cong":
        q = "Completa: La maestra pensa che %s ____ %s. (%s, %s)" % (sj, COMPL[v], v, L.TNAME[t])
    elif t == "congimp":
        q = "Completa: La maestra pensava che %s ____ %s. (%s, %s)" % (sj, COMPL[v], v, L.TNAME[t])
    else:
        q = "Completa: %s ____ %s. (%s, %s)" % (cap(sj), COMPL[v], v, L.TNAME[t])
    e = "%s, %s del verbo %s: %s." % (cap(L.TNAME[t]), L.PNAME[p], g(v), g(a))
    if t in L.AUXT and L.aux(v) == "e":
        e += " Con l’ausiliare essere il participio si accorda con il soggetto."
    elif t in L.AUXT:
        e += " %s vuole l’ausiliare avere." % cap(v)
    elif typo and t in ("fut", "cond") and v.endswith(("care", "gare")):
        e += " Nei verbi in -care e -gare si aggiunge la h per mantenere il suono duro."
    elif typo and t in ("fut", "cond"):
        e += " Nei verbi in -ciare e -giare la i cade davanti alla e."
    return it(q, a, w, e)


def all_forms(v, tenses):
    out = {}
    for t in tenses:
        for p in range(6):
            f = L.form(v, t, p)
            out.setdefault(f, set()).add((t, p))
    return out


def tempo_di(R, tenses, verbs=None):
    v = R.choice(verbs or EASY)
    if "rem" in tenses and v not in REM_OK:
        return None
    t = R.choice(tenses)
    p = R.randrange(6)
    if t in L.AUXT and L.aux(v) == "e":
        return None
    f = L.form(v, t, p)
    af = all_forms(v, tenses + [x for x in ("pres", "cong") if x not in tenses])
    if {tt for tt, _ in af[f]} != {t}:
        return None
    w = _w3(R, L.TNAME[t], [L.TNAME[x] for x in tenses if x != t])
    if not w:
        return None
    return it("In quale tempo è la forma verbale %s (verbo %s)?" % (g(f), g(v)), L.TNAME[t], w,
              "%s è %s, %s, del verbo %s." % (g(f), L.TNAME[t], L.PNAME[p], g(v)))


def persona_di(R, tenses, verbs=None):
    v = R.choice(verbs or EASY)
    t = R.choice(tenses)
    if t == "rem" and v not in REM_OK:
        return None
    p = R.randrange(6)
    f = L.forms(v, t)[p]
    if L.forms(v, t).count(f) != 1:
        return None
    w = R.sample([L.PNAME[q] for q in range(6) if q != p], 3)
    return it("A quale persona è la forma %s (%s)?" % (g(f), L.TNAME[t]), L.PNAME[p], w,
              "%s è la %s: %s %s." % (g(f), L.PNAME[p], L.PERS[p], f))


def infinito_di(R, tenses, verbs=None):
    vs = verbs or EASY + IRR_V
    v = R.choice(vs)
    t = R.choice(tenses)
    if t == "rem" and v not in REM_OK:
        return None
    p = R.randrange(6)
    f = L.forms(v, t)[p]
    if any(f in L.forms(o, t) for o in L.VERBS if o != v):
        return None
    same = [o for o in vs if o != v and L.conj_of(o) == L.conj_of(v)]
    other = [o for o in vs if o != v]
    w = R.sample(same, 2) + [R.choice([o for o in other if o not in same])] if len(same) >= 2 else R.sample(other, 3)
    if len(set(w)) < 3:
        return None
    return it("Qual è l’infinito della forma verbale %s?" % g(f), v, w, "%s è una forma del verbo %s (%s)." % (g(f), g(v), L.TNAME[t]))


def participio(R, verbs=None):
    v = R.choice(verbs or [x for x in L.IRR if "part" in L.IRR[x]] + ["parlare", "credere", "dormire", "finire", "ricevere", "partire"])
    a = L.part(v)
    st = v[:-3]
    pool = [st + "ato", st + "uto", st + "ito", st + "so", st + "to"]
    if v == "essere":
        pool = ["essuto", "sentito", "essito"]
    w = _w3(R, a, pool)
    if not w:
        return None
    return it("Qual è il participio passato di %s?" % g(v), a, w, "Il participio passato di %s è %s: %s %s." % (
        g(v), g(a), "è" if L.aux(v) == "e" else "ha", a))


def ausiliare(R, verbs=None):
    v = R.choice(verbs or [x for x in COMPL if x not in ("potere", "dovere", "volere")])
    p = R.randrange(6)
    if L.aux(v) == "e" and p in (0, 1):
        p = 2
    sj, gen = subject(R, p, v, L.aux(v) == "e")
    a = L.forms("essere" if L.aux(v) == "e" else "avere", "pres")[p]
    pp = L.part(v) if L.aux(v) == "a" else L.agree(L.part(v), gen, "s" if p < 3 else "p")
    pool = [L.forms("essere", "pres")[q] for q in range(6)] + [L.forms("avere", "pres")[q] for q in range(6)]
    pool = [x for x in pool if x != a]
    other = L.forms("avere" if L.aux(v) == "e" else "essere", "pres")[p]
    w = [other] + R.sample([x for x in pool if x != other], 2)
    if len(set(w)) < 3:
        return None
    return it("Completa con l’ausiliare (passato prossimo): %s ____ %s %s." % (cap(sj), pp, COMPL[v]), a, w,
              "%s vuole l’ausiliare %s: %s %s %s." % (cap(v), "essere" if L.aux(v) == "e" else "avere", cap(sj), a, pp))


# ------------------------------------------------------------ articoli e nomi
ART_SG = ["il", "lo", "la", "l’"]
ART_PL = ["i", "gli", "le", "lo"]
ART_IND = ["un", "uno", "una", "un’"]
REGOLA = {"lo": "«lo» va davanti a s + consonante, z, gn, ps, pn, x e y.", "il": "«il» va davanti alle altre consonanti.",
          "l’": "«l’» va davanti a vocale.", "la": "«la» va davanti ai nomi femminili che iniziano per consonante.",
          "gli": "«gli» è il plurale di «lo» e di «l’» maschile.", "i": "«i» è il plurale di «il».", "le": "«le» è il plurale di «la» e di «l’» femminile.",
          "uno": "«uno» va davanti a s + consonante, z, gn, ps e y.", "un": "«un» va davanti agli altri nomi maschili, anche se iniziano per vocale (senza apostrofo).",
          "un’": "«un’» va davanti ai nomi femminili che iniziano per vocale.", "una": "«una» va davanti ai nomi femminili che iniziano per consonante."}


def articolo(R, kind="det"):
    s, gen, p = R.choice(L.NOMI)
    if kind == "det":
        a, opts, w = L.art_det(s, gen), ART_SG, s
    elif kind == "pl":
        a, opts, w = L.art_pl(s), ART_PL, p
    else:
        a, opts, w = L.art_ind(s, gen), ART_IND, s
    wr = [x for x in opts if x != a]
    if len(wr) < 3:
        return None
    q = "Quale articolo va davanti a %s?" % g(w)
    if kind == "ind":
        q = "Quale articolo indeterminativo va davanti a %s?" % g(w)
    return it(q, a, wr[:3], "Si dice %s. %s" % (g(L.with_art(a, w)), REGOLA[a]))


def plurale(R, irr=False):
    s, gen, p = R.choice([x for x in L.NOMI if (x[0] in L.IRREG_PL) == irr and x[0] != x[2]])
    st = s[:-1]
    pool = [st + "i", st + "e", st + "a", st + "hi", s]
    if s.endswith(("co", "go")):
        pool += [st[:-1] + st[-1] + "hi", st + "i"]
    if s.endswith(("cia", "gia")):
        pool += [s[:-1] + "e", s[:-2] + "e"]
    if s.endswith(("ca", "ga")):
        pool += [st + "he", st + "e"]
    extra = {"uomo": ["uomi", "uomini", "uome", "uomeni"], "uovo": ["uovi", "uove", "uova"], "bue": ["bui", "bue", "buei"],
             "mano": ["mane", "mani", "mana"], "dito": ["diti", "dite", "dita"], "braccio": ["bracci", "braccie", "braccia"],
             "ginocchio": ["ginocchi", "ginocchie", "ginocchia"], "orecchio": ["orecchii", "orecchia", "orecchie"]}
    pool += extra.get(s, [])
    w = _w3(R, p, pool)
    if not w:
        return None
    note = ""
    if s in L.IRREG_PL:
        note = " È un plurale irregolare."
    elif s.endswith(("co", "go", "ca", "ga")):
        note = " Si aggiunge la h quando serve per conservare il suono duro." if "h" in p[-3:] else " Qui il suono diventa dolce."
    elif s.endswith(("cia", "gia")):
        note = " -cia e -gia: si mantiene la i se c o g sono precedute da vocale, la si toglie se sono precedute da consonante."
    return it("Qual è il plurale di %s?" % g(s), p, w, "Il plurale di %s è %s.%s" % (g(s), g(p), note))


def invariabile(R):
    inv = [s for s in L.INVAR]
    a = R.choice(inv)
    if R.random() < 0.5:
        gen, p = L.NOME[a]
        art = L.art_det(p, gen, "p")
        good = L.with_art(art, p)
        alt = [x for x in ("i", "gli", "le") if x != art]
        w2 = a + "s" if a[-1] not in L.VOC else a[:-1] + ("e" if a.endswith("a") else "i")
        if w2 == a:
            w2 = a + "e"
        bad = [L.with_art(x, p) for x in alt] + [L.with_art(art, w2)]
        return it("Come si dice al plurale %s?" % g(L.with_art(L.art_det(a, gen), a)), good, bad, "%s è invariabile: al plurale si dice %s." % (g(a), g(good)))
    w = R.sample([s for s, gg, p in L.NOMI if s != p and s not in L.IRREG_PL], 3)
    return it("Quale di questi nomi al plurale resta uguale?", a, w, "%s è invariabile: il plurale è sempre %s." % (g(a), g(a)))


# ------------------------------------------------------------ sillabe
SILL = ("ca-sa ma-re lu-na so-le me-la to-po gat-to pal-la mam-ma sas-so tet-to car-ro al-be-ro cam-po por-ta mol-to ban-co pa-sta "
        "fi-ne-stra li-bro ca-pra qua-der-no ma-ti-ta fio-re piu-ma buo-no cie-lo gial-lo chie-sa ba-gno fi-glio scuo-la pa-u-ra "
        "ma-e-stra po-e-ta le-o-ne pa-ne ta-vo-lo cioc-co-la-to zuc-che-ro for-mi-ca mon-ta-gna uo-vo a-pe i-so-la e-le-fan-te "
        "om-brel-lo a-qui-la ac-qua scar-pa stel-la ra-gno fa-mi-glia giar-di-no far-fal-la bi-ci-clet-ta te-le-vi-sio-ne pie-de "
        "ge-la-to uc-cel-lo spiag-gia ca-ne na-ve tre-no stra-da se-dia zai-no a-e-re-o co-ni-glio lam-pa-da pal-lo-ne fra-go-la "
        "pe-sce scim-mia piog-gia giu-gno fe-sta ma-ri-na-io gab-bia-no cuo-co pen-na quat-tro cor-ni-ce den-ti-sta ar-co-ba-le-no").split()
SILL = {w.replace("-", ""): w for w in SILL}


def _bad_splits(R, word, good):
    cut = [i for i, c in enumerate(good) if c == "-"]
    pos = []
    k = 0
    for i, c in enumerate(good):
        if c == "-":
            pos.append(k)
        else:
            k += 1
    out = set()
    for _ in range(40):
        pp = list(pos)
        if not pp:
            break
        j = R.randrange(len(pp))
        pp[j] += R.choice([-1, 1])
        if pp[j] <= 0 or pp[j] >= len(word) or len(set(pp)) < len(pp):
            continue
        pp = sorted(pp)
        s, last = [], 0
        for x in pp:
            s.append(word[last:x])
            last = x
        s.append(word[last:])
        cand = "-".join(s)
        if cand != good:
            out.add(cand)
    if len(word) >= 5 and len(pos) >= 1:
        out.add("-".join(word[i:i + 2] for i in range(0, len(word), 2)))
    out.discard(good)
    return sorted(out)


def sillabe(R, kind=None):
    w = R.choice(sorted(SILL))
    good = SILL[w]
    n = good.count("-") + 1
    kind = kind or R.choice(["div", "num", "first"])
    if kind == "div":
        bad = _bad_splits(R, w, good)
        if len(bad) < 3:
            return None
        return it("Come si divide in sillabe la parola %s?" % g(w), good, R.sample(bad, 3), "%s: %d sillabe." % (good, n))
    if kind == "num":
        ws = [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x >= 1 and x != n]
        return it("Quante sillabe ha la parola %s?" % g(w), str(n), ws[:3], "%s: %d sillabe." % (good, n))
    sy = good.split("-")
    if len(sy) < 2:
        return None
    a = sy[0]
    pool = [w[:len(a) - 1], w[:len(a) + 1], w[:len(a) + 2], sy[-1], w[:1]]
    ww = _w3(R, a, [x for x in pool if x])
    if not ww:
        return None
    return it("Qual è la prima sillaba della parola %s?" % g(w), a, ww, "%s: la prima sillaba è %s." % (good, g(a)))


# ------------------------------------------------------------ frasi con etichette
def parse(s):
    """«[testo|etichetta]» -> (frase piana, [(testo, etichetta)])"""
    spans = re.findall(r"\[([^|\]]+)\|([^\]]+)\]", s)
    plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", s)
    return plain, spans


def tagq(R, bank, cats, q="Nella frase %s, che cos’è %s?", defs=None, rev=None, lab=None, ask=None):
    s = R.choice(bank)
    plain, spans = parse(s)
    spans = [(t, c) for t, c in spans if c in (ask or cats)]
    if not spans:
        return None
    if rev and R.random() < 0.35:
        c = R.choice(sorted({c for _, c in spans}))
        good = [t for t, cc in spans if cc == c]
        if len(good) != 1:
            return None
        _, allsp = parse(s)
        w = [t for t, cc in allsp if cc != c]
        if len(set(w)) < 3:
            return None
        w = R.sample(sorted(set(w)), 3)
        lc = lab[c] if lab else c
        return it(rev % (g(plain), lc), good[0], w, "%s è %s.%s" % (g(good[0]), lc, (" " + defs[c]) if defs and c in defs else ""))
    t, c = R.choice(spans)
    if sum(1 for tt, _ in spans if tt == t) > 1:
        return None
    w = _w3(R, c, cats)
    if not w:
        return None
    return it(q % (g(plain), g(t)), c, w, "%s è %s.%s" % (g(t), lab[c] if lab else c, (" " + defs[c]) if defs and c in defs else ""))


# ------------------------------------------------------------ rime
RIME = [["cuore", "amore", "fiore", "dolore", "colore", "rumore"], ["mare", "andare", "stare", "pare", "cantare", "volare"],
        ["notte", "rotte", "grotte", "lotte"], ["luna", "una", "bruna", "fortuna", "duna", "cuna"], ["vento", "lento", "sento", "contento", "argento"],
        ["sole", "viole", "parole", "aiuole"], ["cielo", "velo", "stelo", "gelo"], ["sera", "primavera", "nera", "bandiera", "leggera"],
        ["canto", "pianto", "accanto", "incanto", "manto"], ["onda", "sponda", "bionda", "profonda", "tonda"], ["neve", "lieve", "breve", "beve"],
        ["fronde", "onde", "sponde", "bionde"], ["giorno", "intorno", "ritorno", "forno"], ["stella", "bella", "sorella", "padella", "cappella"]]
SCHEMI = {"AABB": "rima baciata", "ABAB": "rima alternata", "ABBA": "rima incrociata", "ABAB BCBC": None}


def rima(R, incat=False):
    if incat and R.random() < 0.3:
        fa, fb, fc = R.sample([r for r in RIME if len(r) >= 4], 3)
        a2, b3, c1 = R.sample(fa, 2), R.sample(fb, 3), R.choice(fc)
        seq = [a2[0], b3[0], a2[1], b3[1], c1, b3[2]]
        return it("Le parole finali di due terzine sono: %s. Che rima è?" % ", ".join(seq), "rima incatenata",
                  ["rima baciata", "rima alternata", "rima incrociata"], "Lo schema è ABA BCB: rima incatenata, quella delle terzine di Dante.")
    sch = R.choice(["AABB", "ABAB", "ABBA"])
    fa, fb = R.sample([r for r in RIME if len(r) >= 4], 2)
    a2, b2 = R.sample(fa, 2), R.sample(fb, 2)
    seq, ia, ib = [], 0, 0
    for c in sch:
        if c == "A":
            seq.append(a2[ia])
            ia += 1
        else:
            seq.append(b2[ib])
            ib += 1
    a = SCHEMI[sch]
    return it("Le parole finali di quattro versi sono: %s. Che rima è?" % ", ".join(seq), a,
              [x for x in ("rima baciata", "rima alternata", "rima incrociata", "rima incatenata") if x != a],
              "Lo schema è %s: %s." % (sch, a))


def rima_con(R):
    fam = R.choice(RIME)
    w, a = R.sample(fam, 2)
    other = [x for r in RIME if r is not fam for x in r]
    return it("Quale parola fa rima con %s?" % g(w), a, R.sample(other, 3), "%s e %s finiscono allo stesso modo dalla vocale accentata: fanno rima." % (g(w), g(a)))


import it_ita_bank as B


def pos(R, cats=None, rev=True, ask=None):
    c = cats or B.POS_CATS
    return tagq(R, B.POS, c, "Nella frase %s, che parte del discorso è %s?", B.POS_DEF, "Nella frase %s, quale parola è %s?" if rev else None, B.POS_LAB, ask)


def spe(R):
    s = R.choice(B.SPE)
    plain, sp = parse(s)
    d = {c: t for t, c in sp}
    c = R.choice(B.SPE_CATS)
    extra = {"soggetto": d["soggetto"] + " " + d["predicato"], "predicato": d["predicato"] + " " + d["espansione"],
             "espansione": d["soggetto"].split()[-1]}[c]
    w = [t for t, cc in sp if cc != c] + [extra]
    return it("Nella frase %s, qual è %s?" % (g(plain), B.SPE_LAB[c]), d[c], w, "%s è %s. %s" % (g(d[c]), B.SPE_LAB[c], B.SPE_DEF[c]))


def logica(R, cats=None, rev=True, ask=None):
    c = cats or B.LOG_BASE
    return tagq(R, B.LOG, c, "Nella frase %s, che funzione ha %s?", B.LOG_DEF, "Nella frase %s, qual è %s?" if rev else None, B.LOG_LAB, ask)


def periodo(R, cats=None, rev=True, ask=None):
    c = cats or B.PER_CATS
    return tagq(R, B.PER, c, "Nel periodo %s, che proposizione è %s?", B.PER_DEF, "Nel periodo %s, qual è %s?" if rev else None, B.PER_LAB, ask)


IPO = [("avere", "tempo", "venire", "alla festa"), ("studiare", "di più", "prendere", "un bel voto"), ("trovare", "le chiavi", "aprire", "la porta"),
       ("vincere", "la gara", "ricevere", "una medaglia"), ("partire", "presto", "arrivare", "in orario"), ("sapere", "la risposta", "alzare", "la mano"),
       ("risparmiare", "i soldi", "comprare", "una bici nuova"), ("leggere", "il libro", "capire", "la storia"), ("ascoltare", "la maestra", "fare", "meno errori"),
       ("correre", "più veloce", "vincere", "la corsa"), ("dormire", "di più", "essere", "meno stanco"), ("mangiare", "meno dolci", "stare", "meglio")]
TIPO_IPO = {"real": "della realtà", "poss": "della possibilità", "irr": "dell’irrealtà"}


def ipotetico(R, mode=None):
    v1, c1, v2, c2 = R.choice(IPO)
    p = R.choice([0, 1, 3, 4])
    kind = R.choice(["real", "poss", "irr"])
    t1, t2 = {"real": ("pres", "fut"), "poss": ("congimp", "cond"), "irr": ("congtp", "condp")}[kind]
    try:
        a1, a2 = L.form(v1, t1, p), L.form(v2, t2, p)
    except KeyError:
        return None
    if v2 == "essere":
        a2c = a2 + " " + ("meno stanchi" if p >= 3 else "meno stanco")
        c2x = ""
    else:
        a2c, c2x = a2, " " + c2
    sj = L.PERS[p]
    full = "Se %s %s %s, %s%s." % (sj, a1, c1, a2c, c2x)
    mode = mode or R.choice(["tipo", "prot", "apod"])
    if mode == "tipo":
        w = [TIPO_IPO[x] for x in ("real", "poss", "irr") if x != kind] + ["misto"]
        return it("Che tipo di periodo ipotetico è %s?" % g(full), TIPO_IPO[kind], w,
                  {"real": "Se + indicativo, indicativo: una condizione reale.", "poss": "Se + congiuntivo imperfetto, condizionale presente: una condizione possibile.",
                   "irr": "Se + congiuntivo trapassato, condizionale passato: una condizione che non si è realizzata."}[kind])
    if mode == "prot":
        if kind == "real":
            return None
        bad = [L.form(v1, t, p) for t in ({"poss": ("cond", "imp", "cong"), "irr": ("condp", "tp", "congimp")}[kind])]
        q = "Completa (periodo ipotetico %s): Se %s ____ %s, %s%s. (%s)" % (TIPO_IPO[kind], sj, c1, a2c, c2x, v1)
        return it(q, a1, bad, "Dopo «se» si usa il congiuntivo %s: %s, non il condizionale." % ("imperfetto" if kind == "poss" else "trapassato", g(a1)))
    if kind == "real":
        return None
    bad = [L.form(v2, t, p) for t in ({"poss": ("congimp", "fut", "condp"), "irr": ("congtp", "cond", "tp")}[kind])]
    if v2 == "essere":
        return None
    q = "Completa (periodo ipotetico %s): Se %s %s %s, ____%s. (%s)" % (TIPO_IPO[kind], sj, a1, c1, c2x, v2)
    return it(q, a2, bad, "Nella principale (apodosi) si usa il condizionale %s: %s." % ("presente" if kind == "poss" else "passato", g(a2)))
