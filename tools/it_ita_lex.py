# -*- coding: utf-8 -*-
"""Italiano: coniugazione（verbi regolari e irregolari frequenti）, articoli, nomi e plurali."""
PERS = ["io", "tu", "lui", "noi", "voi", "loro"]
PNAME = ["prima persona singolare", "seconda persona singolare", "terza persona singolare",
         "prima persona plurale", "seconda persona plurale", "terza persona plurale"]
TNAME = {"pres": "presente indicativo", "imp": "imperfetto indicativo", "fut": "futuro semplice", "rem": "passato remoto",
         "pp": "passato prossimo", "tp": "trapassato prossimo", "cond": "condizionale presente", "cong": "congiuntivo presente",
         "congimp": "congiuntivo imperfetto", "condp": "condizionale passato", "congtp": "congiuntivo trapassato",
         "futant": "futuro anteriore", "congp": "congiuntivo passato"}

END = {
    "are": {"pres": "o i a iamo ate ano", "imp": "avo avi ava avamo avate avano", "fut": "erò erai erà eremo erete eranno",
            "cond": "erei eresti erebbe eremmo ereste erebbero", "cong": "i i i iamo iate ino",
            "congimp": "assi assi asse assimo aste assero", "rem": "ai asti ò ammo aste arono"},
    "ere": {"pres": "o i e iamo ete ono", "imp": "evo evi eva evamo evate evano", "fut": "erò erai erà eremo erete eranno",
            "cond": "erei eresti erebbe eremmo ereste erebbero", "cong": "a a a iamo iate ano",
            "congimp": "essi essi esse essimo este essero", "rem": "ei esti é emmo este erono"},
    "ire": {"pres": "o i e iamo ite ono", "imp": "ivo ivi iva ivamo ivate ivano", "fut": "irò irai irà iremo irete iranno",
            "cond": "irei iresti irebbe iremmo ireste irebbero", "cong": "a a a iamo iate ano",
            "congimp": "issi issi isse issimo iste issero", "rem": "ii isti ì immo iste irono"},
}
ISC = {"pres": "isco isci isce iamo ite iscono", "cong": "isca isca isca iamo iate iscano"}

# verbi regolari: infinito -> ausiliare（a = avere, e = essere）
REG = {"parlare": "a", "cantare": "a", "giocare": "a", "mangiare": "a", "guardare": "a", "ascoltare": "a", "lavorare": "a", "abitare": "a",
       "ballare": "a", "studiare": "a", "comprare": "a", "pagare": "a", "cercare": "a", "arrivare": "e", "tornare": "e", "entrare": "e",
       "cominciare": "a", "viaggiare": "a", "nuotare": "a", "disegnare": "a", "camminare": "a", "imparare": "a", "aspettare": "a",
       "preparare": "a", "lavare": "a", "telefonare": "a", "chiamare": "a", "portare": "a", "restare": "e", "cenare": "a", "trovare": "a", "risparmiare": "a", "alzare": "a",
       "credere": "a", "ripetere": "a", "vendere": "a", "ricevere": "a", "temere": "a",
       "dormire": "a", "partire": "e", "sentire": "a", "servire": "a", "seguire": "a",
       "finire": "a", "capire": "a", "pulire": "a", "preferire": "a", "spedire": "a", "costruire": "a", "colpire": "a"}
ISC_V = {"finire", "capire", "pulire", "preferire", "spedire", "costruire", "colpire"}

S = str.split
IRR = {
    "essere": dict(pres=S("sono sei è siamo siete sono"), imp=S("ero eri era eravamo eravate erano"), fut=S("sarò sarai sarà saremo sarete saranno"),
                   cond=S("sarei saresti sarebbe saremmo sareste sarebbero"), cong=S("sia sia sia siamo siate siano"),
                   congimp=S("fossi fossi fosse fossimo foste fossero"), rem=S("fui fosti fu fummo foste furono"), part="stato", aux="e", ger="essendo"),
    "avere": dict(pres=S("ho hai ha abbiamo avete hanno"), fut=S("avrò avrai avrà avremo avrete avranno"),
                  cond=S("avrei avresti avrebbe avremmo avreste avrebbero"), cong=S("abbia abbia abbia abbiamo abbiate abbiano"),
                  rem=S("ebbi avesti ebbe avemmo aveste ebbero"), part="avuto", aux="a"),
    "andare": dict(pres=S("vado vai va andiamo andate vanno"), fut=S("andrò andrai andrà andremo andrete andranno"),
                   cond=S("andrei andresti andrebbe andremmo andreste andrebbero"), cong=S("vada vada vada andiamo andiate vadano"), part="andato", aux="e"),
    "fare": dict(pres=S("faccio fai fa facciamo fate fanno"), imp=S("facevo facevi faceva facevamo facevate facevano"),
                 fut=S("farò farai farà faremo farete faranno"), cond=S("farei faresti farebbe faremmo fareste farebbero"),
                 cong=S("faccia faccia faccia facciamo facciate facciano"), congimp=S("facessi facessi facesse facessimo faceste facessero"),
                 rem=S("feci facesti fece facemmo faceste fecero"), part="fatto", aux="a", ger="facendo"),
    "dire": dict(pres=S("dico dici dice diciamo dite dicono"), imp=S("dicevo dicevi diceva dicevamo dicevate dicevano"),
                 fut=S("dirò dirai dirà diremo direte diranno"), cond=S("direi diresti direbbe diremmo direste direbbero"),
                 cong=S("dica dica dica diciamo diciate dicano"), congimp=S("dicessi dicessi dicesse dicessimo diceste dicessero"),
                 rem=S("dissi dicesti disse dicemmo diceste dissero"), part="detto", aux="a", ger="dicendo"),
    "venire": dict(pres=S("vengo vieni viene veniamo venite vengono"), fut=S("verrò verrai verrà verremo verrete verranno"),
                   cond=S("verrei verresti verrebbe verremmo verreste verrebbero"), cong=S("venga venga venga veniamo veniate vengano"),
                   rem=S("venni venisti venne venimmo veniste vennero"), part="venuto", aux="e"),
    "stare": dict(pres=S("sto stai sta stiamo state stanno"), fut=S("starò starai starà staremo starete staranno"),
                  cond=S("starei staresti starebbe staremmo stareste starebbero"), cong=S("stia stia stia stiamo stiate stiano"),
                  congimp=S("stessi stessi stesse stessimo steste stessero"), rem=S("stetti stesti stette stemmo steste stettero"), part="stato", aux="e"),
    "dare": dict(pres=S("do dai dà diamo date danno"), fut=S("darò darai darà daremo darete daranno"),
                 cond=S("darei daresti darebbe daremmo dareste darebbero"), cong=S("dia dia dia diamo diate diano"),
                 congimp=S("dessi dessi desse dessimo deste dessero"), rem=S("diedi desti diede demmo deste diedero"), part="dato", aux="a"),
    "potere": dict(pres=S("posso puoi può possiamo potete possono"), fut=S("potrò potrai potrà potremo potrete potranno"),
                   cond=S("potrei potresti potrebbe potremmo potreste potrebbero"), cong=S("possa possa possa possiamo possiate possano"), part="potuto", aux="a"),
    "volere": dict(pres=S("voglio vuoi vuole vogliamo volete vogliono"), fut=S("vorrò vorrai vorrà vorremo vorrete vorranno"),
                   cond=S("vorrei vorresti vorrebbe vorremmo vorreste vorrebbero"), cong=S("voglia voglia voglia vogliamo vogliate vogliano"),
                   rem=S("volli volesti volle volemmo voleste vollero"), part="voluto", aux="a"),
    "dovere": dict(pres=S("devo devi deve dobbiamo dovete devono"), fut=S("dovrò dovrai dovrà dovremo dovrete dovranno"),
                   cond=S("dovrei dovresti dovrebbe dovremmo dovreste dovrebbero"), cong=S("debba debba debba dobbiamo dobbiate debbano"), part="dovuto", aux="a"),
    "sapere": dict(pres=S("so sai sa sappiamo sapete sanno"), fut=S("saprò saprai saprà sapremo saprete sapranno"),
                   cond=S("saprei sapresti saprebbe sapremmo sapreste saprebbero"), cong=S("sappia sappia sappia sappiamo sappiate sappiano"),
                   rem=S("seppi sapesti seppe sapemmo sapeste seppero"), part="saputo", aux="a"),
    "uscire": dict(pres=S("esco esci esce usciamo uscite escono"), cong=S("esca esca esca usciamo usciate escano"), part="uscito", aux="e"),
    "bere": dict(pres=S("bevo bevi beve beviamo bevete bevono"), imp=S("bevevo bevevi beveva bevevamo bevevate bevevano"),
                 fut=S("berrò berrai berrà berremo berrete berranno"), cond=S("berrei berresti berrebbe berremmo berreste berrebbero"),
                 cong=S("beva beva beva beviamo beviate bevano"), congimp=S("bevessi bevessi bevesse bevessimo beveste bevessero"),
                 rem=S("bevvi bevesti bevve bevemmo beveste bevvero"), part="bevuto", aux="a", ger="bevendo"),
    "leggere": dict(rem=S("lessi leggesti lesse leggemmo leggeste lessero"), part="letto", aux="a"),
    "scrivere": dict(rem=S("scrissi scrivesti scrisse scrivemmo scriveste scrissero"), part="scritto", aux="a"),
    "prendere": dict(rem=S("presi prendesti prese prendemmo prendeste presero"), part="preso", aux="a"),
    "mettere": dict(rem=S("misi mettesti mise mettemmo metteste misero"), part="messo", aux="a"),
    "vedere": dict(fut=S("vedrò vedrai vedrà vedremo vedrete vedranno"), cond=S("vedrei vedresti vedrebbe vedremmo vedreste vedrebbero"),
                   rem=S("vidi vedesti vide vedemmo vedeste videro"), part="visto", aux="a"),
    "chiudere": dict(rem=S("chiusi chiudesti chiuse chiudemmo chiudeste chiusero"), part="chiuso", aux="a"),
    "correre": dict(rem=S("corsi corresti corse corremmo correste corsero"), part="corso", aux="a"),
    "vivere": dict(fut=S("vivrò vivrai vivrà vivremo vivrete vivranno"), cond=S("vivrei vivresti vivrebbe vivremmo vivreste vivrebbero"),
                   rem=S("vissi vivesti visse vivemmo viveste vissero"), part="vissuto", aux="a"),
    "rispondere": dict(rem=S("risposi rispondesti rispose rispondemmo rispondeste risposero"), part="risposto", aux="a"),
    "decidere": dict(rem=S("decisi decidesti decise decidemmo decideste decisero"), part="deciso", aux="a"),
    "aprire": dict(part="aperto", aux="a"),
    "vincere": dict(rem=S("vinsi vincesti vinse vincemmo vinceste vinsero"), part="vinto", aux="a"),
    "offrire": dict(part="offerto", aux="a"),
    "nascere": dict(rem=S("nacqui nascesti nacque nascemmo nasceste nacquero"), part="nato", aux="e"),
    "perdere": dict(part="perso", aux="a"),
    "scendere": dict(rem=S("scesi scendesti scese scendemmo scendeste scesero"), part="sceso", aux="e"),
}
VERBS = sorted(set(REG) | set(IRR))


def conj_of(v):
    return v[-3:]


def _stem(v, end):
    st = v[:-3]
    if v.endswith(("care", "gare")) and end[:1] in ("e", "i"):
        return st + "h"
    if v.endswith("iare") and end[:1] in ("e", "i"):
        if st[-2:-1] in ("c", "g") and not st.endswith("sci"):
            return st[:-1]
        if end[:1] == "i":
            return st[:-1]
    return st


def forms(v, t):
    """6 forme semplici（pres, imp, fut, cond, cong, congimp, rem）"""
    if v in IRR and t in IRR[v]:
        return list(IRR[v][t])
    c = conj_of(v)
    if v == "avere" and t in ("imp", "congimp"):
        c = "ere"
    if t in ISC and v in ISC_V:
        ends = S(ISC[t])
    else:
        ends = S(END[c][t])
    if c == "are" and t in ("fut", "cond"):
        return [_stem(v, e) + e for e in ends]
    return [_stem(v, e) + e for e in ends]


def part(v):
    if v in IRR and "part" in IRR[v]:
        return IRR[v]["part"]
    return v[:-3] + {"are": "ato", "ere": "uto", "ire": "ito"}[conj_of(v)]


def aux(v):
    return IRR[v]["aux"] if v in IRR else REG[v]


def ger(v):
    if v in IRR and "ger" in IRR[v]:
        return IRR[v]["ger"]
    return v[:-3] + ("ando" if conj_of(v) == "are" else "endo")


def agree(pp, g, n):
    """accordo del participio（g: m/f, n: s/p）"""
    b = pp[:-1]
    return b + {("m", "s"): "o", ("f", "s"): "a", ("m", "p"): "i", ("f", "p"): "e"}[(g, n)]


AUXT = {"pp": ("avere", "pres"), "tp": ("avere", "imp"), "condp": ("avere", "cond"), "congtp": ("avere", "congimp"),
        "futant": ("avere", "fut"), "congp": ("avere", "cong")}


def comp(v, t, p, g="m"):
    """tempo composto: persona p（0-5）, genere g"""
    a = "essere" if aux(v) == "e" else "avere"
    at = forms(a, AUXT[t][1])[p]
    pp = part(v)
    if a == "essere":
        pp = agree(pp, g, "s" if p < 3 else "p")
    return at + " " + pp


def form(v, t, p, g="m"):
    if t in AUXT:
        return comp(v, t, p, g)
    return forms(v, t)[p]


def imper_tu(v):
    sp = {"essere": "sii", "avere": "abbi", "andare": "va’", "fare": "fa’", "dire": "di’", "stare": "sta’", "dare": "da’", "sapere": "sappi",
          "venire": "vieni", "uscire": "esci", "bere": "bevi"}
    if v in sp:
        return sp[v]
    if conj_of(v) == "are":
        return _stem(v, "a") + "a"
    return forms(v, "pres")[1]


# ------------------------------------------------------------ articoli e nomi
VOC = "aeiouàèéìòù"


def _lo(w):
    w = w.lower()
    return (w[0] == "s" and w[1:2] not in VOC) or w[0] in "zxy" or w[:2] in ("gn", "ps", "pn")


def art_det(w, g, n="s"):
    if g == "m":
        if n == "s":
            return "l’" if w[0].lower() in VOC else "lo" if _lo(w) else "il"
        return "gli" if (w[0].lower() in VOC or _lo(w)) else "i"
    if n == "s":
        return "l’" if w[0].lower() in VOC else "la"
    return "le"


def art_ind(w, g):
    if g == "m":
        return "uno" if _lo(w) else "un"
    return "un’" if w[0].lower() in VOC else "una"


def with_art(a, w):
    return a + w if a.endswith("’") else a + " " + w


# (singolare, genere, plurale)
NOMI = [("libro", "m", "libri"), ("casa", "f", "case"), ("gatto", "m", "gatti"), ("zaino", "m", "zaini"), ("amico", "m", "amici"),
        ("amica", "f", "amiche"), ("albero", "m", "alberi"), ("isola", "f", "isole"), ("studente", "m", "studenti"), ("scoiattolo", "m", "scoiattoli"),
        ("specchio", "m", "specchi"), ("sedia", "f", "sedie"), ("zucchero", "m", "zuccheri"), ("gnomo", "m", "gnomi"), ("psicologo", "m", "psicologi"),
        ("orologio", "m", "orologi"), ("uccello", "m", "uccelli"), ("ape", "f", "api"), ("fiore", "m", "fiori"), ("chiave", "f", "chiavi"),
        ("cane", "m", "cani"), ("pane", "m", "pani"), ("ombrello", "m", "ombrelli"), ("aereo", "m", "aerei"), ("elefante", "m", "elefanti"),
        ("scuola", "f", "scuole"), ("strada", "f", "strade"), ("zebra", "f", "zebre"), ("stella", "f", "stelle"), ("erba", "f", "erbe"),
        ("orso", "m", "orsi"), ("sport", "m", "sport"), ("città", "f", "città"), ("foto", "f", "foto"), ("re", "m", "re"),
        ("uovo", "m", "uova"), ("uomo", "m", "uomini"), ("braccio", "m", "braccia"), ("dito", "m", "dita"), ("mano", "f", "mani"),
        ("problema", "m", "problemi"), ("poeta", "m", "poeti"), ("lago", "m", "laghi"), ("medico", "m", "medici"), ("parco", "m", "parchi"),
        ("tavolo", "m", "tavoli"), ("finestra", "f", "finestre"), ("orecchio", "m", "orecchie"), ("ginocchio", "m", "ginocchia"),
        ("bue", "m", "buoi"), ("crisi", "f", "crisi"), ("virtù", "f", "virtù"), ("caffè", "m", "caffè"),
        ("specie", "f", "specie"), ("auto", "f", "auto"), ("radio", "f", "radio"), ("cinema", "m", "cinema"), ("tram", "m", "tram"),
        ("pesca", "f", "pesche"), ("buca", "f", "buche"), ("farmacia", "f", "farmacie"), ("valigia", "f", "valigie"), ("arancia", "f", "arance"),
        ("camicia", "f", "camicie"), ("spiaggia", "f", "spiagge"), ("ciliegia", "f", "ciliegie"), ("figlio", "m", "figli"), ("zio", "m", "zii"),
        ("yogurt", "m", "yogurt"), ("pneumatico", "m", "pneumatici"), ("spazzolino", "m", "spazzolini"), ("sciatore", "m", "sciatori"),
        ("estate", "f", "estati"), ("inverno", "m", "inverni"), ("idea", "f", "idee"), ("ora", "f", "ore"), ("anima", "f", "anime"),
        ("ospedale", "m", "ospedali"), ("animale", "m", "animali"), ("insegnante", "m", "insegnanti"), ("arco", "m", "archi"),
        ("dialogo", "m", "dialoghi"), ("asparago", "m", "asparagi"), ("porco", "m", "porci"), ("greco", "m", "greci"), ("fuoco", "m", "fuochi")]
NOME = {s: (g, p) for s, g, p in NOMI}
INVAR = [s for s, g, p in NOMI if s == p]
IRREG_PL = ["uovo", "uomo", "braccio", "dito", "mano", "orecchio", "ginocchio", "bue"]

PL_F = {"uovo", "braccio", "dito", "orecchio", "ginocchio"}   # plurale femminile in -a / -e


def art_pl(s):
    g, p = NOME[s]
    return art_det(p, "f" if s in PL_F else g, "p")
