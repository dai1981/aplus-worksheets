# -*- coding: utf-8 -*-
"""Italiano classe prima e classe seconda（scuola primaria）。"""
from it_ita import I, std5
from it_sci import it, gq
import it_ita_gen as G
import it_ita_lex as L
from ela_common import item_cs

g = gq
ABC = "abcdefghilmnopqrstuvz"
STRANIERE = "jkwxy"
PAROLE1 = ["ape", "albero", "banana", "barca", "cane", "casa", "dado", "dente", "elefante", "erba", "fata", "fiore", "gatto", "gelato",
           "isola", "imbuto", "lupo", "luna", "mela", "mare", "nave", "nido", "oca", "orso", "pane", "pera", "quadro", "rana", "rosa",
           "sole", "sedia", "topo", "treno", "uva", "uovo", "vaso", "volpe", "zebra", "zaino", "tavolo", "matita", "pesce", "fragola"]


def lettera(R):
    i = R.randrange(1, len(ABC) - 1)
    c = ABC[i]
    if R.random() < 0.5:
        a = ABC[i + 1]
        pool = [ABC[i - 1], ABC[(i + 2) % 21], ABC[(i + 3) % 21], ABC[(i + 4) % 21]]
        q = "Nell’alfabeto, quale lettera viene subito dopo %s?" % g(c)
    else:
        a = ABC[i - 1]
        pool = [ABC[i + 1], ABC[i - 2] if i > 1 else "z", ABC[(i + 2) % 21], ABC[(i + 3) % 21]]
        q = "Nell’alfabeto, quale lettera viene subito prima di %s?" % g(c)
    w = sorted(set(pool) - {a})
    return it(q, a, R.sample(w, 3), "Nell’alfabeto italiano: … %s, %s, %s …" % (ABC[i - 1], c, ABC[i + 1]))


def vocali(R):
    w = R.choice(PAROLE1)
    n = sum(1 for c in w if c in "aeiou")
    k = R.random()
    if k < 0.5:
        return it("Quante vocali ci sono nella parola %s?" % g(w), str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x >= 1 and x != n][:3],
                  "%s: le vocali sono %s." % (g(w), ", ".join(c for c in w if c in "aeiou")))
    n2 = len(w) - n
    return it("Quante consonanti ci sono nella parola %s?" % g(w), str(n2), [str(x) for x in (n2 - 1, n2 + 1, n2 + 2, n2 - 2) if x >= 1 and x != n2][:3],
              "%s: le consonanti sono %s." % (g(w), ", ".join(c for c in w if c not in "aeiou")))


def iniziale(R):
    w = R.choice(PAROLE1)
    a = w[0]
    pool = [c for c in ABC if c != a]
    return it("Con quale lettera inizia la parola %s?" % g(w), a, R.sample(pool, 3), "%s inizia con la lettera %s." % (g(w), g(a)))


def ordine(R):
    for _ in range(40):
        ws = R.sample(PAROLE1, 4)
        if len({x[0] for x in ws}) == 4:
            break
    else:
        return None
    a = min(ws)
    return it("Quale parola viene prima in ordine alfabetico: %s?" % ", ".join(ws), a, [x for x in ws if x != a],
              "Si guarda la prima lettera: %s viene prima." % g(a))


def scritta(rows):
    """rows: [(corretta, [errori…], spiegazione)]"""
    def mk(R):
        a, bad, e = R.choice(rows)
        if len(bad) < 3:
            return None
        if R.random() < 0.5:
            return it("Quale parola è scritta correttamente?", a, R.sample(bad, 3), e)
        b = R.choice(bad)
        ok = [x[0] for x in rows if x[0] != a]
        return it("Quale parola è scritta in modo sbagliato?", b, R.sample(ok, 3), "%s è sbagliata: si scrive %s. %s" % (g(b), g(a), e))
    return mk


CG = [("cane", ["chane", "kane", "ccane", "cene"], "Davanti ad a, o, u la c ha già il suono duro: cane."),
      ("chiave", ["ciave", "kiave", "chave", "chiavve"], "Per il suono duro davanti a i serve la h: chiave."),
      ("cena", ["chena", "ciena", "kena", "cenna"], "Davanti a e la c ha il suono dolce: cena."),
      ("ciliegia", ["chiliegia", "cilegia", "ciliegga", "ciliecia"], "Ci-lie-gia: suono dolce."),
      ("gelato", ["ghelato", "giellato", "gelatto", "jelato"], "Davanti a e la g ha il suono dolce: gelato."),
      ("ghiro", ["ghirro", "gihro", "gjro", "ghiiro"], "Il ghiro è un animale: per il suono duro davanti a i serve la h."),
      ("gatto", ["ghatto", "giatto", "gato", "gattho"], "Davanti ad a la g ha già il suono duro: gatto."),
      ("cuoco", ["quoco", "cuocco", "cuoko", "chuoco"], "Cuoco si scrive con cu."),
      ("chiesa", ["ciesa", "chesa", "kiesa", "chiessa"], "Suono duro davanti a ie: chi."),
      ("cioccolato", ["ciocolato", "chioccolato", "coccolato", "cioccolatto"], "Cioc-co-la-to: suono dolce con ci e doppia c."),
      ("giostra", ["gostra", "ghiostra", "gioststra", "giosttra"], "Gio-stra: suono dolce con gi davanti a o."),
      ("formiche", ["formice", "formicche", "formichie", "formike"], "Formica al plurale fa formiche: la h mantiene il suono duro."),
      ("funghi", ["fungi", "funghie", "fungghi", "funhi"], "Fungo al plurale fa funghi: la h mantiene il suono duro."),
      ("giacca", ["gacca", "giaca", "ghiacca", "jacca"], "Giac-ca: la i fa il suono dolce, poi doppia c."),
      ("ghepardo", ["gepardo", "ghepparto", "ghepiardo", "gheppardo"], "Ghe-par-do: suono duro davanti a e."),
      ("cuscino", ["cuschino", "cusino", "quscino", "cussino"], "Cu-sci-no."),
      ("arancia", ["arancha", "aranca", "aranchia", "arrancia"], "A-ran-cia: suono dolce."),
      ("bruchi", ["bruci", "brucchi", "bruchie", "bruki"], "Bruco al plurale fa bruchi."),
      ("lunghe", ["lunge", "lunghie", "lungue", "lungge"], "Lunga al plurale fa lunghe: la h mantiene il suono duro."),
      ("giraffa", ["ghiraffa", "girafa", "giraffaa", "jiraffa"], "Gi-raf-fa: suono dolce e doppia f."),
      ("panchina", ["pancina", "pankina", "panchinna", "panchjna"], "Pan-chi-na: suono duro davanti a i."),
      ("maglioni", ["magioni", "maglionni", "maglionie", "magloni"], "Ma-glio-ni.")]
GN = [("bagno", ["bannio", "bagnio", "banio", "bangno"], "Il suono gn si scrive con g e n, senza i: bagno."),
      ("montagna", ["montagnia", "montania", "montannia", "montanga"], "Mon-ta-gna: gn senza i."),
      ("ragno", ["ragnio", "rannio", "ranio", "rango"], "Ra-gno: gn."),
      ("lavagna", ["lavagnia", "lavania", "lavannia", "lavanga"], "La-va-gna: gn senza i."),
      ("sogno", ["sognio", "sonio", "sonnio", "songo"], "So-gno: gn."),
      ("compagni", ["compagnii", "compani", "compannii", "compangi"], "Com-pa-gni."),
      ("sogniamo", ["sognamo", "soniamo", "sognniamo", "sogniammo"], "Nella desinenza -iamo la i resta: sogniamo."),
      ("famiglia", ["familia", "famigla", "famiglja", "famillia"], "Fa-mi-glia: il suono gl si scrive gli."),
      ("foglia", ["folia", "fogla", "folglia", "foglja"], "Fo-glia: gli davanti ad a."),
      ("coniglio", ["conilio", "conigllio", "conigio", "coniglo"], "Co-ni-glio."),
      ("biglietto", ["bilietto", "bigletto", "bigliettto", "biljetto"], "Bi-gliet-to."),
      ("aglio", ["alio", "aglo", "allio", "aglioo"], "A-glio."),
      ("gli", ["li", "glie", "ghli", "lgi"], "L’articolo si scrive gli."),
      ("scimmia", ["simmia", "sciimmia", "scmmia", "schimmia"], "Scim-mia: sci."),
      ("pesce", ["pescie", "pese", "pessce", "pesse"], "Pe-sce: sce senza i."),
      ("sciarpa", ["sarpa", "siarpa", "scharpa", "sciarrpa"], "Sciar-pa: per il suono sc davanti ad a serve la i."),
      ("scienza", ["scenza", "sienza", "shienza", "scienzza"], "Scienza conserva la i: è un’eccezione da ricordare."),
      ("ascensore", ["asciensore", "assensore", "acensore", "aschensore"], "A-scen-so-re: sce senza i."),
      ("sciopero", ["scopero", "siopero", "shiopero", "scioppero"], "Scio-pe-ro: sci davanti a o."),
      ("conoscere", ["conosciere", "conosere", "conoschere", "connoscere"], "Co-no-sce-re: sce senza i."),
      ("disegno", ["disegnio", "disenio", "dissegno", "disengo"], "Di-se-gno."),
      ("ingegnere", ["ingegniere", "ingenere", "inginiere", "ingengere"], "In-ge-gne-re: gne senza i."),
      ("sciame", ["sciamme", "same", "schiame", "siame"], "Scia-me: per il suono sc davanti ad a serve la i."),
      ("lasciare", ["lasare", "lasciarre", "lasshiare", "lassiare"], "La-scia-re: sci davanti ad a."),
      ("uscita", ["usita", "usshita", "uscitta", "ussita"], "U-sci-ta: sci."),
      ("scena", ["sciena", "sena", "shena", "scenna"], "Sce-na: sce senza i."),
      ("sciatore", ["satore", "shiatore", "sciattore", "siatore"], "Scia-to-re: sci davanti ad a.")]
DOPPIE_W = [("gatto", ["gato", "gattto", "ggatto", "gatoo"]), ("palla", ["pallla", "ppalla", "palal", "pallaa"]), ("mamma", ["mama", "mammma", "mamna", "mmama"]),
            ("nonno", ["nonnno", "nnono", "nonoo", "nonnoo"]), ("tetto", ["teto", "tettto", "ttetto", "tetoo"]), ("sasso", ["saso", "sassso", "ssaso", "sasoo"]),
            ("bottiglia", ["botiglia", "bottilia", "botttiglia", "bottigla"]), ("cappello", ["capelo", "cappelo", "cappeello", "capppello"]),
            ("pizza", ["piza", "pizzza", "ppiza", "pitza"]), ("mattina", ["matina", "mattinna", "mmatina", "matttina"]),
            ("ombrello", ["ombrelo", "ombbrello", "omrello", "onbrello"]), ("farfalla", ["farfala", "farffalla", "faralla", "farfallla"]),
            ("uccello", ["ucello", "uccelo", "uucello", "ucelo"]), ("cavallo", ["cavalo", "cavvallo", "cavalllo", "cavalloo"]),
            ("carrozza", ["carozza", "carroza", "carozzza", "caroza"]), ("tazza", ["taza", "tazzza", "ttaza", "tazzaa"]),
            ("mucca", ["muca", "mucco", "muuca", "mucchca"]), ("zucchero", ["zuchero", "zuccero", "zucchhero", "zuccchero"]),
            ("bicicletta", ["biciletta", "bicicleta", "biccicletta", "biciclettta"]), ("gallina", ["galina", "gallinna", "ggalina", "galllina"]),
            ("cammello", ["camello", "cammelo", "camelo", "cammmello"]), ("chitarra", ["chitara", "chittarra", "chitarrra", "chitarrha"])]
DOPPIE_P = [("pala", "attrezzo per scavare la terra"), ("palla", "gioco rotondo che rimbalza"), ("nono", "chi arriva dopo l’ottavo"), ("nonno", "il papà del papà o della mamma"),
            ("caro", "che costa tanto"), ("carro", "veicolo tirato dai cavalli"), ("sete", "voglia di bere"), ("sette", "il numero 7"),
            ("pena", "dispiacere, sofferenza"), ("penna", "si usa per scrivere"), ("papa", "il capo della Chiesa cattolica"), ("pappa", "cibo morbido per bambini"),
            ("rosa", "un fiore con le spine"), ("rossa", "del colore del fuoco"), ("note", "suoni scritti sul pentagramma"), ("notte", "quando è buio e si dorme"),
            ("capello", "pelo che cresce sulla testa"), ("cappello", "si mette in testa per ripararsi"), ("eco", "suono che ritorna"), ("ecco", "si dice per mostrare qualcosa"),
            ("tuta", "vestito per fare sport"), ("tutta", "intera, completa"), ("casa", "dove si abita"), ("cassa", "dove si paga al supermercato")]
NOMI_P = ["milano", "roma", "luca", "giulia", "italia", "sardegna", "venezia", "napoli", "fido", "marco", "sofia", "francia", "torino",
          "sicilia", "anna", "firenze", "matteo", "palermo", "bari", "genova", "chiara", "toscana", "spagna", "emma"]
NOMI_C = ["cane", "città", "fiume", "bambina", "scuola", "mare", "gatto", "libro", "nonna", "casa", "albero", "strada", "paese", "montagna",
          "maestra", "fiore", "sedia", "pane"]
PROPRIO = {"milano": "una città", "roma": "una città", "luca": "un bambino", "giulia": "una bambina", "italia": "uno Stato", "sardegna": "una regione",
           "venezia": "una città", "napoli": "una città", "fido": "un cane", "marco": "un bambino", "sofia": "una bambina", "francia": "uno Stato",
           "torino": "una città", "sicilia": "una regione", "anna": "una bambina", "firenze": "una città", "matteo": "un bambino", "palermo": "una città",
           "bari": "una città", "genova": "una città", "chiara": "una bambina", "toscana": "una regione", "spagna": "uno Stato", "emma": "una bambina"}


def minuscola(R):
    a = R.choice(NOMI_C)
    return it("Quale di queste parole si scrive con la lettera minuscola?", a, [x.capitalize() for x in R.sample(NOMI_P, 3)],
              "%s è un nome comune: si scrive con la minuscola (se non è all’inizio della frase)." % g(a))


def maiuscola(R):
    a = R.choice(NOMI_P)
    return it("Quale di queste parole si scrive con la lettera maiuscola?", a, R.sample(NOMI_C, 3),
              "Si scrive %s con la maiuscola: è il nome proprio di %s." % (g(a.capitalize()), PROPRIO[a]))


FRASI_PUNTO = {
    "?": ["Come ti chiami", "Dove abiti", "Quanti anni hai", "Vieni al parco con me", "Che ore sono", "Hai fatto i compiti", "Chi ha preso la mia gomma",
          "Ti piace il gelato", "Quando parte il treno", "Perché piangi", "Dove hai messo lo zaino", "Chi viene alla festa", "Posso giocare con te",
          "Che cosa mangiamo stasera", "Quanto costa questo libro"],
    ".": ["Oggi piove", "Il gatto dorme sul divano", "Domani andiamo al mare", "La maestra legge una storia", "Mio fratello ha sei anni",
          "Il sole tramonta", "Il cane abbaia", "Sara gioca in giardino", "Il pane è caldo", "La nonna prepara la torta", "Luca disegna un drago",
          "La scuola inizia alle otto", "In autunno cadono le foglie", "Il treno è in ritardo", "Mi piace leggere"],
    "!": ["Che bella sorpresa", "Attento alla macchina", "Evviva, abbiamo vinto", "Che paura", "Aiuto", "Che buono questo gelato",
          "Bravissimo", "Che caldo oggi", "Che bel disegno", "Guarda, nevica", "Evviva, è arrivata la neve", "Che fame", "Fermati subito",
          "Che bella giornata", "Buon compleanno"]}
NOME_P = {"?": "il punto interrogativo, perché è una domanda", ".": "il punto fermo, perché la frase racconta un fatto", "!": "il punto esclamativo, perché esprime un’emozione forte"}


VERBO_P = {"?": ["chiede", "domanda"], ".": ["racconta", "spiega"], "!": ["esclama", "grida"]}


def punto(R):
    k = R.choice(sorted(FRASI_PUNTO))
    s = R.choice(FRASI_PUNTO[k])
    h = sum(map(ord, s))
    chi = (G.GIRLS + G.BOYS)[h % 16]
    return it("%s %s: %s. Quale segno va al posto dei trattini?" % (chi, VERBO_P[k][h % 2], g(s + " ___")), k, [x for x in ("?", ".", "!", ",") if x != k],
              "Alla fine si mette %s." % NOME_P[k])


FRASI_OK = ["Luca abita a Roma.", "Oggi Anna va al mare.", "Il cane di Marco si chiama Fido.", "Sofia è nata a Napoli.", "Domani andiamo a Venezia.",
            "Giulia e Matteo giocano in cortile.", "La nonna di Sara vive a Palermo.", "Il fiume Po è molto lungo.", "Ieri Marco ha visto il mare.",
            "In Sicilia fa caldo.", "Il gatto di Anna è nero.", "La maestra Rita legge una favola.", "Chiara va in vacanza in Toscana.",
            "Il fiume Arno passa per Firenze.", "Domenica Emma va a Genova.", "Lo zio di Luca vive in Spagna.", "Matteo ha un cane di nome Rex.",
            "Il papà di Giulia lavora a Bari.", "Ogni estate Sara va in Sardegna.", "Il nonno di Marco è nato a Torino."]


def frase_ok(R):
    s = R.choice(FRASI_OK)
    words = s[:-1].split()
    bad = set()
    bad.add(s[0].lower() + s[1:])
    caps = [i for i, w in enumerate(words) if i > 0 and w[0].isupper()]
    if not caps:
        return None
    for i in caps:
        ww = list(words)
        ww[i] = ww[i].lower()
        bad.add(" ".join(ww) + ".")
    bad.add(s[:-1])
    low = [i for i, w in enumerate(words) if i > 0 and w[0].islower() and len(w) > 3]
    if low:
        ww = list(words)
        j = R.choice(low)
        ww[j] = ww[j].capitalize()
        bad.add(" ".join(ww) + ".")
    bad.discard(s)
    if len(bad) < 3:
        return None
    return item_cs("Quale frase è scritta correttamente?", s, R.sample(sorted(bad), 3),
              "La frase inizia con la maiuscola, i nomi propri hanno la maiuscola e alla fine c’è il punto.")


# ------------------------------------------------------------ classe seconda
H_FRASI = {
    "ho": ["Io ____ un gatto bianco.", "Io ____ fame.", "Oggi ____ letto un libro.", "Io ____ sei anni.", "Ieri ____ giocato a calcio.", "Io non ____ capito la domanda.",
           "Io ____ un fratello più grande.", "Io ____ freddo alle mani."],
    "o": ["Vuoi il gelato ____ la torta?", "Andiamo al mare ____ in montagna?", "Preferisci il rosso ____ il blu?", "Arriva oggi ____ domani?",
          "Leggi un libro ____ guardi un film?", "Prendi la penna ____ la matita?", "Giochiamo a carte ____ a dama?"],
    "ha": ["Marco ____ un cane nero.", "La nonna ____ fatto una torta.", "Sara ____ sette anni.", "Il gatto ____ fame.", "Chi ____ preso la mia gomma?",
           "La maestra ____ letto una storia.", "Luca ____ perso il cappello.", "Il papà ____ una macchina rossa."],
    "a": ["Vado ____ scuola.", "Domani andiamo ____ Roma.", "Regalo un fiore ____ Giulia.", "Giochiamo ____ nascondino.", "Torno ____ casa presto.",
          "Scrivo una lettera ____ Marco.", "La torta è ____ forma di cuore.", "Telefono ____ papà."],
    "hai": ["Tu ____ un fratello?", "Quanti anni ____?", "Tu ____ fatto i compiti?", "Tu ____ visto il mio zaino?", "Tu ____ fame?", "Tu ____ un gatto?",
            "Tu ____ vinto la gara!"],
    "ai": ["Do il pane ____ piccioni.", "Porto i fiori ____ nonni.", "Penso ____ compagni.", "Vado ____ giardini.", "Parlo ____ bambini.", "Diamo l’acqua ____ cavalli.",
           "Mancano dieci minuti ____ giochi."],
    "hanno": ["I bambini ____ fame.", "Le mie amiche ____ un cane.", "I nonni ____ una casa al mare.", "Loro ____ vinto la partita.", "Gli uccelli ____ le ali.",
              "Marco e Luca ____ dieci anni.", "I gatti ____ dormito tutto il giorno."],
    "anno": ["Un ____ ha dodici mesi.", "Il prossimo ____ andrò in terza.", "Ogni ____ festeggio il compleanno.", "Buon ____ a tutti!", "Quest’____ fa molto freddo.",
             "Il primo giorno dell’____ è il primo gennaio.", "Mio fratello ha un ____ più di me."]}
H_OPZ = {"ho": ["o", "ha", "a"], "o": ["ho", "ha", "a"], "ha": ["a", "ho", "o"], "a": ["ha", "ho", "o"], "hai": ["ai", "ha", "a"], "ai": ["hai", "ha", "a"],
         "hanno": ["anno", "ha", "a"], "anno": ["hanno", "ha", "a"]}
H_SPIEGA = {"ho": "«ho» è il verbo avere: io ho.", "o": "«o» senza h significa «oppure».", "ha": "«ha» è il verbo avere: lui/lei ha.",
            "a": "«a» senza h è una preposizione: a scuola, a Roma.", "hai": "«hai» è il verbo avere: tu hai.", "ai": "«ai» senza h è una preposizione articolata (a + i).",
            "hanno": "«hanno» è il verbo avere: loro hanno.", "anno": "«anno» senza h è il periodo di dodici mesi."}


def h_avere(R, keys=None):
    k = R.choice(keys or sorted(H_FRASI))
    s = R.choice(H_FRASI[k])
    return it("Completa: %s" % s, k, H_OPZ[k], H_SPIEGA[k] + " Prova a dire «avere»: se funziona, ci vuole la h.")


E_FRASI = {
    "è": ["Il cielo ____ azzurro.", "La mela ____ rossa.", "Oggi ____ domenica.", "Il cane ____ in giardino.", "Il libro ____ sul tavolo.", "Marco ____ molto alto.",
          "La minestra ____ calda.", "Mia sorella ____ a scuola.", "Il gelato ____ buonissimo.", "Il nonno ____ in cucina.", "La porta ____ chiusa.", "Il film ____ finito."],
    "e": ["Ho un cane ____ un gatto.", "Compro il pane ____ il latte.", "Anna ____ Sara sono amiche.", "Mangio una mela ____ una pera.", "Il mare è grande ____ blu.",
          "Corro ____ salto.", "Mamma ____ papà lavorano.", "Leggo ____ scrivo.", "Prendo la penna ____ il quaderno.", "Luca ____ Marta ridono.", "Il gatto è bianco ____ nero.", "Canto ____ ballo."],
    "c’è": ["Nel cielo ____ una nuvola.", "Sul tavolo ____ un libro.", "In giardino ____ un albero.", "Nel frigo ____ il latte.", "Nella classe ____ una lavagna.",
            "Sotto il letto ____ una scarpa.", "Oggi ____ il sole.", "Nel parco ____ una fontana.", "In cucina ____ una torta.", "Nel bicchiere ____ l’acqua."],
    "ci sono": ["Nel cielo ____ tante stelle.", "Sul prato ____ due conigli.", "In classe ____ venti bambini.", "Nel cesto ____ tre mele.", "Nel bosco ____ molti alberi.",
                "Sul ramo ____ due uccellini.", "Nello zaino ____ i quaderni."]}
E_OPZ = {"è": ["e", "é", "ha"], "e": ["è", "é", "ha"], "c’è": ["ci sono", "c’e", "ce"], "ci sono": ["c’è", "ce ne", "c’e"]}
E_SPIEGA = {"è": "«è» con l’accento è il verbo essere: lui è.", "e": "«e» senza accento unisce due parole o due frasi.",
            "c’è": "«c’è» (ci è) si usa con una sola cosa.", "ci sono": "«ci sono» si usa con più cose."}


def h_frase(R, keys=None):
    k = R.choice(keys or sorted(H_FRASI))
    s = R.choice(H_FRASI[k])
    good = s.replace("____", k)
    bad = [s.replace("____", x) for x in H_OPZ[k]]
    return it("Quale frase è scritta correttamente?", good, bad, H_SPIEGA[k])


def e_frase(R, keys=None):
    k = R.choice(keys or sorted(E_FRASI))
    s = R.choice(E_FRASI[k])
    good = s.replace("____", k)
    bad = [s.replace("____", x) for x in E_OPZ[k]]
    return it("Quale frase è scritta correttamente?", good, bad, E_SPIEGA[k])


def e_essere(R, keys=None):
    k = R.choice(keys or sorted(E_FRASI))
    s = R.choice(E_FRASI[k])
    return it("Completa: %s" % s, k, E_OPZ[k], E_SPIEGA[k])


APOS = [("un’amica", ["un amica", "una amica", "un’ amica"], "«amica» è femminile e inizia per vocale: un’amica."),
        ("un amico", ["un’amico", "uno amico", "un’ amico"], "«amico» è maschile: «un» non vuole mai l’apostrofo."),
        ("l’albero", ["lo albero", "il albero", "l albero"], "Davanti a vocale «lo» diventa «l’»: l’albero."),
        ("lo zaino", ["l’zaino", "il zaino", "la zaino"], "Davanti a z si usa «lo»: lo zaino."),
        ("un’ape", ["un ape", "una ape", "uno ape"], "«ape» è femminile: un’ape."),
        ("un orso", ["un’orso", "uno orso", "una orso"], "«orso» è maschile: un orso, senza apostrofo."),
        ("l’isola", ["la isola", "lo isola", "l isola"], "Davanti a vocale: l’isola."),
        ("un’oca", ["un oca", "una’oca", "uno oca"], "«oca» è femminile: un’oca."),
        ("un uccello", ["un’uccello", "uno uccello", "una uccello"], "«uccello» è maschile: un uccello."),
        ("l’erba", ["la erba", "le erba", "l erba"], "Davanti a vocale: l’erba."),
        ("un po’", ["un pò", "un po", "un pó"], "«po’» si scrive con l’apostrofo: è la parola «poco» accorciata."),
        ("qual è", ["qual’è", "quale’è", "qualè"], "«qual è» si scrive senza apostrofo."),
        ("un’isola", ["un isola", "uno isola", "una’isola"], "«isola» è femminile: un’isola."),
        ("un elefante", ["un’elefante", "uno elefante", "una elefante"], "«elefante» è maschile: un elefante."),
        ("l’uovo", ["lo uovo", "il uovo", "l uovo"], "Davanti a vocale: l’uovo."),
        ("un’auto", ["un auto", "uno auto", "una’auto"], "«auto» è femminile: un’auto."),
        ("un ombrello", ["un’ombrello", "uno ombrello", "una ombrello"], "«ombrello» è maschile: un ombrello."),
        ("l’amico", ["lo amico", "il amico", "l amico"], "Davanti a vocale: l’amico."),
        ("un’estate", ["un estate", "uno estate", "una’estate"], "«estate» è femminile: un’estate."),
        ("dov’è", ["dove’è", "dovè", "dov è"], "«dove è» diventa «dov’è» con l’apostrofo."),
        ("com’è", ["come’è", "comè", "com è"], "«come è» diventa «com’è» con l’apostrofo."),
        ("un anno", ["un’anno", "uno anno", "una anno"], "«anno» è maschile: un anno."),
        ("l’anima", ["la anima", "lo anima", "l anima"], "Davanti a vocale: l’anima."),
        ("un’onda", ["un onda", "uno onda", "una’onda"], "«onda» è femminile: un’onda.")]


def apostrofo(R):
    a, bad, e = R.choice(APOS)
    return it("Quale forma è scritta correttamente?", a, bad, e)


QU = [("cuore", ["quore", "cquore", "kuore", "cuuore"], "Cuore si scrive con cu."), ("quadro", ["cuadro", "cquadro", "kuadro", "qadro"], "Quadro si scrive con qu."),
      ("acqua", ["aqua", "accua", "acua", "acqqua"], "Acqua si scrive con cqu."), ("scuola", ["squola", "scuolla", "sqola", "scquola"], "Scuola si scrive con cu."),
      ("quaderno", ["cuaderno", "cquaderno", "quadderno", "qaderno"], "Quaderno si scrive con qu."), ("cuoco", ["quoco", "cquoco", "kuoco", "cuocco"], "Cuoco si scrive con cu."),
      ("aquila", ["acquila", "acuila", "aqquila", "aquilla"], "Aquila si scrive con qu (senza c)."), ("quattro", ["cuattro", "quatro", "cquattro", "qattro"], "Quattro: qu."),
      ("cuscino", ["quscino", "cquscino", "cusino", "kuscino"], "Cuscino: cu."), ("acquario", ["aquario", "accuario", "acuario", "acquarrio"], "Acquario: cqu, come acqua."),
      ("questo", ["cuesto", "cquesto", "qesto", "questto"], "Questo: qu."), ("cucina", ["qucina", "cuccina", "kucina", "cquina"], "Cucina: cu."),
      ("squadra", ["scuadra", "sqadra", "scquadra", "squaddra"], "Squadra: qu."), ("percuotere", ["perquotere", "percquotere", "percuottere", "perkuotere"], "Percuotere: cu."),
      ("quando", ["cuando", "cquando", "qando", "quanndo"], "Quando: qu."), ("soqquadro", ["socquadro", "soquadro", "socuadro", "sockuadro"], "Soqquadro è l’unica parola con qq."),
      ("acquisto", ["aquisto", "accuisto", "acuisto", "acquissto"], "Acquisto: cqu."), ("cuore", ["quore", "kuore", "cquore", "cuorre"], "Cuore: cu."),
      ("qui", ["quì", "qqui", "kui", "cqui"], "«qui» non vuole l’accento."), ("quiete", ["cuiete", "quiette", "cquiete", "qiete"], "Quiete: qu."),
      ("evacuare", ["evaquare", "evacquare", "evacuarre", "evakuare"], "Evacuare: cu."), ("taccuino", ["tacquino", "tacuino", "taquino", "tacuinno"], "Taccuino: ccu.")]
QU = list({a: (a, b, e) for a, b, e in QU}.values())
GENERE = [("il maestro", "la maestra"), ("il gatto", "la gatta"), ("il nonno", "la nonna"), ("il bambino", "la bambina"), ("il cuoco", "la cuoca"),
          ("il re", "la regina"), ("l’attore", "l’attrice"), ("il gallo", "la gallina"), ("il padre", "la madre"), ("il fratello", "la sorella"),
          ("lo zio", "la zia"), ("il dottore", "la dottoressa"), ("il principe", "la principessa"), ("il poeta", "la poetessa"), ("il leone", "la leonessa"),
          ("il marito", "la moglie"), ("il maschio", "la femmina"), ("il cantante", "la cantante"), ("il cavallo", "la cavalla"), ("lo scrittore", "la scrittrice"),
          ("l’uomo", "la donna"), ("il toro", "la mucca"), ("il pittore", "la pittrice"), ("il signore", "la signora")]
MASC = ["libro", "quaderno", "zaino", "fiore", "treno", "sole", "mare", "albero", "pane", "latte", "dente", "problema", "pigiama"]
FEMM = ["casa", "sedia", "luna", "mela", "scuola", "penna", "chiave", "neve", "isola", "mano", "nave", "notte", "radio"]


def UNITS(grade):
    if grade == "classe-prima":
        return prima()
    return seconda()


def prima():
    return [
        I("G", "alfabeto-vocali-e-consonanti", "L’alfabeto, vocali e consonanti", "L’alfabeto",
          "Conoscere l’ordine alfabetico, distinguere vocali e consonanti e riconoscere la lettera iniziale delle parole.",
          "ordine delle lettere, vocali e consonanti, lettera iniziale e ordine alfabetico",
          "L’alfabeto italiano ha 21 lettere.", "Le vocali sono 5: a, e, i, o, u. Tutte le altre lettere sono consonanti.",
          ["L’alfabeto italiano ha 21 lettere, dalla a alla z. Ci sono anche 5 lettere straniere: j, k, w, x, y.",
           "Le vocali sono a, e, i, o, u. Si possono cantare a lungo. Le altre lettere sono consonanti.",
           "Per mettere le parole in ordine alfabetico si guarda la prima lettera."],
          [("Quale lettera viene dopo la m?", ["Recito: … l, m, n …"], "n"), ("Quante vocali ha «mela»?", ["m-e-l-a: e, a."], "2")],
          [("Pensare che h sia una vocale.", "La h è una consonante e da sola non ha suono."), ("Dimenticare che dopo la i viene la l.", "Nell’alfabeto italiano: h, i, l, m.")],
          [("Quante lettere ha l’alfabeto italiano?", "21 lettere. Con le lettere straniere j, k, w, x, y si arriva a 26."),
           ("Quali sono le vocali?", "A, e, i, o, u.")],
          lambda K: std5(K, [("Prima e dopo", [(K.F(lettera), 20)]), ("Vocali e consonanti", [(K.F(vocali), 20)]),
                             ("Lettera iniziale e ordine", [(K.F(iniziale), 10), (K.F(ordine), 10)])],
                         ["Le vocali sono cinque.", "La lettera a è una vocale.", "La lettera m è una consonante.", "L’alfabeto italiano ha 21 lettere.",
                          "La parola «sole» inizia con la s.", "La z è l’ultima lettera dell’alfabeto.", "La h è una consonante."],
                         [("Le vocali sono dieci.", "Le vocali sono cinque."), ("La lettera b è una vocale.", "È una consonante."),
                          ("La lettera c viene prima della b.", "Si dice a, b, c."), ("La parola «luna» inizia con la n.", "Inizia con la l."),
                          ("La a è l’ultima lettera dell’alfabeto.", "È la prima."), ("La h è una vocale.", "È una consonante.")],
                         "le lettere", mix=[(K.F(lettera), 7), (K.F(vocali), 7), (K.F(ordine), 6)])),
        I("G", "le-sillabe", "Le sillabe", "Le sillabe",
          "Dividere le parole in sillabe e contarle; riconoscere la prima sillaba di una parola.",
          "dividere le parole in sillabe, contare le sillabe e trovare la prima sillaba",
          "Una sillaba è un solo colpo di voce.", "Batti le mani a ogni sillaba: ga-to? No: gat-to.",
          ["Pronuncia la parola piano e batti le mani a ogni sillaba.", "Ogni sillaba ha almeno una vocale.",
           "Le doppie si dividono: gat-to, pal-la. Le coppie come gn, gl, sc restano insieme: ba-gno."],
          [("Dividi «casa».", ["Ca – sa."], "ca-sa"), ("Quante sillabe ha «matita»?", ["Ma – ti – ta."], "3")],
          [("Lasciare insieme le doppie: ga-tto.", "Le doppie si dividono: gat-to."), ("Staccare la s dalla consonante che segue: pas-ta.", "La s resta con la consonante dopo: pa-sta.")],
          [("Che cos’è una sillaba?", "È un pezzo di parola che si pronuncia con una sola emissione di voce."),
           ("Come si dividono le doppie?", "Una lettera va nella sillaba prima e una nella sillaba dopo: pal-la.")],
          lambda K: std5(K, [("Dividi in sillabe", [(K.F(G.sillabe, "div"), 20)]), ("Conta le sillabe", [(K.F(G.sillabe, "num"), 20)]),
                             ("La prima sillaba", [(K.F(G.sillabe, "first"), 20)])],
                         ["Ogni sillaba contiene almeno una vocale.", "La parola «gatto» si divide gat-to.", "La parola «pasta» si divide pa-sta.",
                          "La parola «bagno» si divide ba-gno.", "La parola «sole» ha due sillabe.", "La parola «matita» ha tre sillabe.",
                          "Le doppie si dividono tra due sillabe."],
                         [("La parola «palla» si divide pa-lla.", "Si divide pal-la."), ("La parola «mare» ha una sillaba.", "Ha due sillabe: ma-re."),
                          ("La parola «bagno» si divide bag-no.", "Si divide ba-gno."), ("Una sillaba può non avere vocali.", "Ogni sillaba ha almeno una vocale."),
                          ("La parola «pasta» si divide pas-ta.", "Si divide pa-sta."), ("La parola «albero» ha due sillabe.", "Ha tre sillabe: al-be-ro.")],
                         "le sillabe")),
        I("G", "c-e-g-dolci-e-duri", "C e G: suoni dolci e duri", "C e G dolci e duri",
          "Riconoscere e scrivere i suoni dolci e duri di c e g (ca, che, chi, ce, ci, ga, ghe, ghi, ge, gi).",
          "suoni dolci e duri di c e g, con le h di che, chi, ghe, ghi",
          "Ce e ci sono dolci, che e chi duri.", "Per il suono duro davanti a e o i si aggiunge la h: chiave, ghiro.",
          ["C e g hanno due suoni: duro come in casa e gatto, dolce come in cena e gelato.",
           "Davanti ad a, o, u il suono è duro: ca, co, cu, ga, go, gu. Per il suono dolce si aggiunge la i: cia, cio, giu.",
           "Davanti a e, i il suono è dolce: ce, ci, ge, gi. Per il suono duro si aggiunge la h: che, chi, ghe, ghi."],
          [("Come si scrive: chiave o ciave?", ["Il suono è duro davanti a i: serve la h."], "chiave"),
           ("Come si scrive: gelato o ghelato?", ["Il suono è dolce davanti a e: niente h."], "gelato")],
          [("Scrivere «ciave» invece di «chiave».", "Il suono duro davanti a i vuole la h."), ("Scrivere «ghelato».", "Gelato ha il suono dolce: niente h.")],
          [("Quando si mette la h dopo c e g?", "Davanti a e e i, quando il suono è duro: che, chi, ghe, ghi."),
           ("Come si scrive il suono dolce davanti ad a, o, u?", "Con la i: cia, cio, ciu, gia, gio, giu.")],
          lambda K: std5(K, [("Scritta giusta", [(K.F(scritta(CG)), 20)]),
                             ("Suono duro o dolce", {"le parole con il suono duro (come «casa» e «chiave»)": ["cane", "chiave", "gatto", "ghiro", "scuola", "lago", "funghi", "panchina"],
                                                     "le parole con il suono dolce (come «cena» e «gelato»)": ["cena", "gelato", "ciliegia", "giostra", "arancia", "cioccolato", "giacca", "pagina"]},
                              "Quale parola è tra {g}?", "Quale parola non è tra {g}?"),
                             ("Completa la parola", [(K.B([("Completa: la ____ave (si apre la porta).", "chi", ["ci", "che", "ce"], "Chiave: suono duro davanti a a con la h perché c’è la i."),
                                                            ("Completa: il ____lato (fa freddo in bocca).", "ge", ["ghe", "gie", "ga"], "Gelato: suono dolce."),
                                                            ("Completa: i fun____ (nel bosco).", "ghi", ["gi", "ghe", "ge"], "Funghi: suono duro davanti a i."),
                                                            ("Completa: la ____esa (la vecchia ____esa del paese).", "chi", ["ci", "che", "ce"], "Chiesa: suono duro."),
                                                            ("Completa: il ____occolato.", "ci", ["chi", "ce", "co"], "Cioccolato: suono dolce davanti a o."),
                                                            ("Completa: la ____ostra del luna park.", "gi", ["ghi", "ge", "go"], "Giostra: suono dolce davanti a o."),
                                                            ("Completa: le formi____ (insetti).", "che", ["ce", "chi", "ci"], "Formiche: suono duro davanti a e."),
                                                            ("Completa: la ____ena (si mangia la sera).", "ce", ["che", "chi", "ci"], "Cena: suono dolce."),
                                                            ("Completa: il ____ro dorme in inverno.", "ghi", ["gi", "ghe", "ge"], "Ghiro: suono duro."),
                                                            ("Completa: l’aran____a (un frutto).", "ci", ["chi", "ce", "che"], "Arancia: suono dolce."),
                                                            ("Completa: le ____ande (biscotti per i cani).", "ghi", ["gi", "ge", "ghe"], "Ghiande: suono duro."),
                                                            ("Completa: la pan____na del parco.", "chi", ["ci", "che", "ce"], "Panchina: suono duro."),
                                                            ("Completa: il ____ardino fiorito.", "gi", ["ghi", "ge", "ghe"], "Giardino: suono dolce."),
                                                            ("Completa: le bar____ nel porto.", "che", ["ce", "chi", "ci"], "Barche: suono duro."),
                                                            ("Completa: il ____ielo è azzurro.", "c", ["ch", "g", "gh"], "Cielo si scrive con ci."),
                                                            ("Completa: le ____tarre suonano.", "chi", ["ci", "che", "ce"], "Chitarre: suono duro."),
                                                            ("Completa: le ____rafe allo zoo.", "gi", ["ghi", "ge", "ghe"], "Giraffe: suono dolce."),
                                                            ("Completa: le ama____ (amiche care).", "che", ["ce", "chi", "ci"], "Il plurale di «amica» è amiche."),
                                                            ("Completa: la ____ma della montagna.", "ci", ["chi", "ce", "che"], "Cima: suono dolce."),
                                                            ("Completa: il la____ è pieno di pesci.", "go", ["gho", "gio", "ge"], "Lago: suono duro davanti a o."),
                                                            ("Completa: la ____ccia è nell’armadio.", "gia", ["ga", "ghia", "ge"], "Giacca: suono dolce davanti ad a."),
                                                            ("Completa: il ____ne abbaia.", "ca", ["cia", "cha", "che"], "Cane: suono duro davanti ad a."),
                                                            ]), 20)])],
                         ["Davanti ad a, o, u la c ha il suono duro.", "Nella parola «chiave» c’è il suono duro.", "Nella parola «cena» c’è il suono dolce.",
                          "Per il suono duro davanti a e o i serve la h.", "La parola «gelato» non ha la h.", "Il plurale di «fungo» è «funghi».",
                          "Nella parola «cioccolato» la i fa il suono dolce."],
                         [("La parola «chiave» si scrive «ciave».", "Si scrive chiave."), ("Nella parola «gelato» c’è il suono duro.", "C’è il suono dolce."),
                          ("Il plurale di «fungo» è «fungi».", "È funghi."), ("Davanti a e la c ha sempre il suono duro.", "Davanti a e il suono è dolce, se non c’è la h."),
                          ("La parola «ghiro» si scrive «giro».", "L’animale si scrive ghiro."), ("Nella parola «cane» c’è il suono dolce.", "C’è il suono duro.")],
                         "i suoni di c e g", mix=[(K.F(scritta(CG)), 10), (K.F(G.sillabe, "first"), 10)])),
        I("G", "gn-gl-e-sc", "GN, GL e SC", "GN, GL e SC",
          "Scrivere correttamente i digrammi e i trigrammi gn, gli e sc (sci, sce).",
          "scrivere bene gn, gli, sci e sce",
          "Il suono gn si scrive gn: bagno, ragno.", "Il suono gl si scrive gli: famiglia. Il suono sc si scrive sce, sci: pesce, scimmia.",
          ["gn si scrive solo con g e n: ba-gno, mon-ta-gna, senza la i.", "Il suono di «famiglia» si scrive gli: fo-glia, co-ni-glio.",
           "Davanti a e, i il suono sc si scrive sce e sci: pesce, scimmia. Davanti ad a, o, u si aggiunge la i: sciarpa, sciopero."],
          [("Come si scrive: bagno o bannio?", ["Il suono gn si scrive gn."], "bagno"), ("Come si scrive: pesce o pescie?", ["Davanti a e niente i."], "pesce")],
          [("Scrivere «familia».", "Si scrive famiglia, con gli."), ("Scrivere «pescie».", "Si scrive pesce: davanti a e non serve la i.")],
          [("Gn vuole la i?", "No: si scrive bagno, montagna. La i resta solo nella desinenza -iamo: sogniamo."),
           ("Perché «scienza» ha la i?", "È un’eccezione, come «coscienza»: va ricordata.")],
          lambda K: std5(K, [("GN e GLI", [(K.F(scritta(GN[:13])), 20)]), ("SCI e SCE", [(K.F(scritta(GN[13:])), 20)]),
                             ("Dividi in sillabe", [(K.F(G.sillabe, "div"), 20)])],
                         ["La parola «bagno» si scrive con gn.", "La parola «famiglia» si scrive con gli.", "La parola «pesce» non ha la i.",
                          "La parola «sciarpa» si scrive con sci.", "La parola «scienza» conserva la i.", "La parola «montagna» si divide mon-ta-gna.",
                          "Il suono gn non vuole la i, tranne in -iamo."],
                         [("La parola «bagno» si scrive «bannio».", "Si scrive bagno."), ("La parola «foglia» si scrive «folia».", "Si scrive foglia."),
                          ("La parola «pesce» si scrive «pescie».", "Si scrive pesce."), ("La parola «sciarpa» si scrive «sarpa».", "Si scrive sciarpa."),
                          ("Il gruppo gn si divide tra due sillabe.", "Resta insieme: ba-gno."), ("La parola «coniglio» si scrive «conilio».", "Si scrive coniglio.")],
                         "gn, gl e sc")),
        I("G", "le-doppie", "Le doppie", "Le doppie",
          "Riconoscere e scrivere le consonanti doppie; capire che una doppia può cambiare il significato.",
          "scrivere bene le doppie e distinguere parole come pala e palla",
          "Nelle doppie la consonante dura di più.", "Una doppia può cambiare il significato: pala e palla, nono e nonno.",
          ["Pronuncia piano la parola: nelle doppie la consonante dura di più (gat-to).", "Quando dividi in sillabe, le doppie si separano: pal-la.",
           "Attenzione: pala e palla, caro e carro hanno significati diversi."],
          [("Come si scrive: gato o gatto?", ["Gat-to: si sente la doppia t."], "gatto"), ("Il papà del papà è il nono o il nonno?", ["Nono è un numero."], "nonno")],
          [("Scrivere «gato».", "Si sente la t lunga: gatto."), ("Confondere «capello» e «cappello».", "Il capello cresce in testa, il cappello si mette in testa.")],
          [("Come capisco se c’è la doppia?", "Pronuncia la parola lentamente e dividila in sillabe: se senti due volte la consonante, c’è la doppia."),
           ("La doppia cambia il significato?", "Sì: sete (voglia di bere) e sette (il numero) sono parole diverse.")],
          lambda K: std5(K, [("Scritta giusta", [(K.F(scritta([(a, b, "Si scrive %s, con la doppia." % g(a)) for a, b in DOPPIE_W])), 20)]),
                             ("Che cosa significa?", DOPPIE_P, "Che cosa significa la parola {k}?", "Quale parola significa: {v}?"),
                             ("Dividi in sillabe", [(K.F(G.sillabe, "div"), 20)])],
                         ["La parola «gatto» ha una doppia.", "La parola «palla» si divide pal-la.", "«Pala» e «palla» hanno significati diversi.",
                          "Il nonno è il papà del papà o della mamma.", "Nelle doppie la consonante si pronuncia più lunga.", "«Sette» è un numero.",
                          "Il cappello si mette in testa."],
                         [("La parola «gatto» si scrive con una sola t.", "Si scrive con due t."), ("Le doppie non si dividono mai.", "Le doppie si dividono: gat-to."),
                          ("«Sete» e «sette» significano la stessa cosa.", "Sete è la voglia di bere, sette è un numero."),
                          ("La parola «mamma» ha una sola m.", "Ha due m in mezzo: mam-ma."), ("La parola «carro» si divide ca-rro.", "Si divide car-ro."),
                          ("Il capello si mette in testa per ripararsi.", "Quello è il cappello.")],
                         "le doppie")),
        I("S", "maiuscole-e-punto", "Maiuscole e punto", "Maiuscole e punto",
          "Usare la lettera maiuscola a inizio frase e nei nomi propri; usare il punto, il punto interrogativo e il punto esclamativo.",
          "maiuscola a inizio frase e nei nomi propri, punto, punto interrogativo ed esclamativo",
          "Maiuscola all’inizio, punto alla fine.", "I nomi propri (Luca, Roma) vogliono sempre la maiuscola.",
          ["La prima parola della frase si scrive con la lettera maiuscola.", "I nomi propri di persone, animali, città e Stati vogliono la maiuscola: Anna, Fido, Roma.",
           "Alla fine si mette il punto. Se è una domanda ci vuole il punto interrogativo, se esprime un’emozione forte il punto esclamativo."],
          [("Quale segno va dopo «Come ti chiami»?", ["È una domanda."], "il punto interrogativo (?)"), ("«roma» o «Roma»?", ["È il nome di una città."], "Roma")],
          [("Scrivere i nomi di città con la minuscola.", "Roma, Milano: sono nomi propri, vogliono la maiuscola."),
           ("Dimenticare il punto interrogativo nelle domande.", "Se è una domanda, alla fine c’è il punto interrogativo.")],
          [("Quando si usa la maiuscola?", "All’inizio della frase e nei nomi propri."),
           ("Quando si usa il punto esclamativo?", "Quando la frase esprime un’emozione forte, come stupore, gioia o paura.")],
          lambda K: std5(K, [("Nomi propri e nomi comuni", [(K.F(maiuscola), 12), (K.F(minuscola), 8)]), ("Quale punto?", [(K.F(punto), 20)]),
                             ("La frase corretta", [(K.F(frase_ok), 20)])],
                         ["La frase inizia con la lettera maiuscola.", "I nomi di città vogliono la maiuscola.", "Alla fine di una domanda c’è il punto interrogativo.",
                          "Il nome del cane Fido si scrive con la maiuscola.", "Il punto esclamativo esprime un’emozione forte.", "«Roma» è un nome proprio.",
                          "Alla fine di una frase che racconta un fatto si mette il punto fermo."],
                         [("I nomi di persona si scrivono con la minuscola.", "Vogliono la maiuscola."), ("La domanda finisce con il punto fermo.", "Finisce con il punto interrogativo."),
                          ("La parola «cane» vuole sempre la maiuscola.", "È un nome comune: si scrive con la minuscola."),
                          ("La frase può iniziare con la minuscola.", "Inizia sempre con la maiuscola."), ("«Milano» si scrive «milano».", "È un nome proprio: Milano."),
                          ("Il punto esclamativo si usa nelle domande.", "Nelle domande si usa il punto interrogativo.")],
                         "la punteggiatura", mix=[(K.F(maiuscola), 7), (K.F(minuscola), 6), (K.F(punto), 7)])),
    ]


def seconda():
    return [
        I("G", "l-articolo", "L’articolo", "L’articolo",
          "Usare correttamente gli articoli determinativi e indeterminativi (il, lo, la, l’, i, gli, le, un, uno, una, un’).",
          "scegliere l’articolo giusto: il, lo, la, l’, i, gli, le, un, uno, una, un’",
          "Davanti a z e s + consonante: lo.", "Davanti a vocale si usa l’ (l’albero). Il plurale di «lo» e di «l’» maschile è «gli».",
          ["Gli articoli determinativi sono il, lo, la, l’, i, gli, le. Gli indeterminativi sono un, uno, una, un’.",
           "«lo» e «uno» vanno davanti a s + consonante, z, gn, ps: lo zaino, uno scoiattolo.",
           "Davanti a vocale: l’albero, l’isola. «un» maschile non vuole mai l’apostrofo: un amico; «un’» solo con il femminile: un’amica."],
          [("Quale articolo va davanti a «zaino»?", ["Z → lo."], "lo zaino"), ("Plurale di «l’albero»?", ["Maschile davanti a vocale → gli."], "gli alberi")],
          [("Dire «il zaino».", "Davanti a z si usa lo: lo zaino."), ("Scrivere «un’amico».", "Al maschile niente apostrofo: un amico.")],
          [("Quando si usa «gli»?", "Al plurale maschile davanti a vocale, s + consonante, z, gn, ps: gli amici, gli zaini."),
           ("«Un» vuole l’apostrofo?", "Solo davanti ai nomi femminili che iniziano per vocale: un’ape. Al maschile no: un orso.")],
          lambda K: std5(K, [("Articoli determinativi", [(K.F(G.articolo, "det"), 20)]), ("Articoli al plurale", [(K.F(G.articolo, "pl"), 20)]),
                             ("Articoli indeterminativi", [(K.F(G.articolo, "ind"), 20)])],
                         ["Si dice «lo zaino».", "Si dice «l’albero».", "Si dice «gli amici».", "Si dice «un amico» senza apostrofo.", "Si dice «un’ape».",
                          "Il plurale di «lo studente» è «gli studenti».", "Si dice «uno scoiattolo»."],
                         [("Si dice «il zaino».", "Si dice lo zaino."), ("Si dice «i amici».", "Si dice gli amici."), ("Si dice «un’amico».", "Si dice un amico."),
                          ("Si dice «una ape».", "Si dice un’ape."), ("Il plurale di «lo specchio» è «i specchi».", "È gli specchi."), ("Si dice «un scoiattolo».", "Si dice uno scoiattolo.")],
                         "gli articoli")),
        I("G", "maschile-e-femminile", "Nomi maschili e femminili", "Maschile e femminile",
          "Riconoscere il genere dei nomi e formare il femminile dei nomi di persona e di animale.",
          "riconoscere i nomi maschili e femminili e formare il femminile",
          "Il nome può essere maschile o femminile.", "Molti nomi cambiano la finale (maestro – maestra), altri cambiano parola (padre – madre).",
          ["Per capire il genere metti davanti l’articolo: il libro (maschile), la casa (femminile).",
           "Molti nomi formano il femminile cambiando la finale: bambino – bambina, dottore – dottoressa, attore – attrice.",
           "Alcuni nomi cambiano parola: padre – madre, uomo – donna. Altri restano uguali: il cantante – la cantante."],
          [("Femminile di «il re»?", ["Cambia del tutto."], "la regina"), ("«il fiore» è maschile o femminile?", ["Articolo il → maschile."], "maschile")],
          [("Dire «la dottora».", "Si dice la dottoressa."), ("Pensare che tutti i nomi in -e siano femminili.", "Il fiore, il pane sono maschili.")],
          [("Come capisco se un nome è maschile?", "Metti davanti un articolo: se va bene «il» o «lo», è maschile."),
           ("Tutti i nomi hanno il femminile?", "No: le cose hanno un solo genere (il tavolo, la sedia). Cambiano soprattutto i nomi di persone e animali.")],
          lambda K: std5(K, [("Il femminile", GENERE, "Qual è il femminile di {k}?", "Qual è il maschile di {v}?"),
                             ("Maschile o femminile?", {"i nomi maschili": MASC, "i nomi femminili": FEMM}, "Quale nome è tra {g}?", "Quale nome non è tra {g}?"),
                             ("L’articolo giusto", [(K.F(G.articolo, "det"), 20)])],
                         ["«Il libro» è maschile.", "«La casa» è femminile.", "Il femminile di «attore» è «attrice».", "Il femminile di «padre» è «madre».",
                          "«Il cantante» al femminile è «la cantante».", "Il femminile di «re» è «regina».", "Il femminile di «gallo» è «gallina»."],
                         [("Il femminile di «dottore» è «dottora».", "È dottoressa."), ("«Il fiore» è femminile.", "È maschile."), ("Il femminile di «uomo» è «uoma».", "È donna."),
                          ("«La mano» è maschile.", "È femminile."), ("Il femminile di «poeta» è «poeta».", "È poetessa."), ("Il femminile di «leone» è «leona».", "È leonessa.")],
                         "il genere dei nomi")),
        I("G", "singolare-e-plurale", "Singolare e plurale", "Singolare e plurale",
          "Formare il plurale dei nomi, anche con le parole in -co, -go, -ca, -ga e con i nomi che non cambiano.",
          "formare il plurale dei nomi e riconoscere i nomi che non cambiano",
          "Singolare: una cosa. Plurale: più cose.", "Di solito -o diventa -i, -a diventa -e, -e diventa -i: libro – libri, casa – case, fiore – fiori.",
          ["Il plurale indica più di una cosa: un libro, due libri.", "Le regole di base: -o → -i, -a → -e, -e → -i.",
           "Alcuni nomi non cambiano: la città, le città; il re, i re; lo sport, gli sport."],
          [("Plurale di «casa»?", ["-a → -e."], "case"), ("Plurale di «città»?", ["Finisce con l’accento: non cambia."], "città")],
          [("Scrivere «le cittè».", "Le parole accentate non cambiano: le città."), ("Scrivere «laghi» senza h: «lagi».", "Il lago, i laghi: la h conserva il suono duro.")],
          [("Quali nomi non cambiano al plurale?", "Quelli che finiscono con una vocale accentata (città), le parole di una sillaba (re) e molte parole straniere (sport)."),
           ("Come si fa il plurale di «amica»?", "Amiche: si aggiunge la h per conservare il suono duro.")],
          lambda K: std5(K, [("Il plurale", [(K.F(G.plurale), 20)]), ("Nomi che non cambiano", [(K.F(G.invariabile), 20)]),
                             ("Articolo al plurale", [(K.F(G.articolo, "pl"), 20)])],
                         ["Il plurale di «libro» è «libri».", "Il plurale di «casa» è «case».", "«Città» al plurale resta «città».", "Il plurale di «fiore» è «fiori».",
                          "Il plurale di «amica» è «amiche».", "«Lo sport» al plurale è «gli sport».", "Il plurale di «lago» è «laghi»."],
                         [("Il plurale di «città» è «cittè».", "Resta città."), ("Il plurale di «casa» è «casi».", "È case."), ("Il plurale di «amica» è «amice».", "È amiche."),
                          ("Il plurale di «fiore» è «fiore».", "È fiori."), ("Il plurale di «re» è «rei».", "Resta re."), ("Il plurale di «lago» è «lagi».", "È laghi.")],
                         "il plurale", mix=[(K.F(G.plurale), 10), (K.F(G.articolo, "ind"), 10)])),
        I("G", "l-h-del-verbo-avere", "L’h del verbo avere", "L’h di avere",
          "Usare correttamente ho, hai, ha, hanno e distinguerli da o, ai, a, anno.",
          "distinguere ho, hai, ha, hanno da o, ai, a, anno",
          "Il verbo avere vuole la h: ho, ha.", "O, ai, a, anno senza h non sono il verbo avere.",
          ["Ho, hai, ha, hanno sono il verbo avere: si scrivono con la h.", "O significa «oppure». A e ai sono preposizioni (a scuola, ai nonni). Anno è il periodo di dodici mesi.",
           "Trucco: prova a sostituire con un’altra persona del verbo avere (abbiamo, avete). Se la frase funziona, ci vuole la h."],
          [("Io ____ fame.", ["Verbo avere: io ho."], "ho"), ("Vado ____ scuola.", ["Non è il verbo avere."], "a")],
          [("Scrivere «o fame».", "È il verbo avere: ho fame."), ("Scrivere «hanno» per il periodo di dodici mesi.", "Un anno, senza h.")],
          [("Perché ho ha la h?", "Per distinguerlo da o (oppure): la h non si pronuncia, ma cambia il significato."),
           ("Come distinguo a e ha?", "Se puoi dire «aveva» al suo posto, è ha con la h.")],
          lambda K: std5(K, [("Ho oppure o?", [(K.F(h_avere, ["ho", "o"]), 15), (K.F(h_frase, ["ho", "o"]), 5)]), ("Ha e hai oppure a e ai?", [(K.F(h_avere, ["ha", "a", "hai", "ai"]), 20)]),
                             ("Hanno oppure anno?", [(K.F(h_avere, ["hanno", "anno"]), 14), (K.F(h_frase, ["hanno", "anno"]), 6)])],
                         ["Ho, hai, ha e hanno sono il verbo avere.", "La h di «ho» non si pronuncia.", "«O» senza h significa «oppure».", "Si scrive «Vado a scuola».",
                          "Si scrive «Io ho un cane».", "«Anno» senza h indica dodici mesi.", "Si scrive «Loro hanno fame»."],
                         [("Si scrive «Io o un cane».", "Si scrive Io ho un cane."), ("«Ha» senza h è il verbo avere.", "Il verbo avere vuole la h: ha."),
                          ("Si scrive «Vado ha scuola».", "Si scrive Vado a scuola."), ("Si scrive «Il prossimo hanno».", "Si scrive il prossimo anno."),
                          ("Si scrive «Tu ai un fratello?».", "Si scrive Tu hai un fratello?"), ("La h di «ho» si pronuncia forte.", "La h non si pronuncia.")],
                         "l’uso della h", mix=[(K.F(h_frase), 20)])),
        I("G", "e-o-e-c-e-o-ci-sono", "È o e, c’è o ci sono", "È/e e c’è/ci sono",
          "Distinguere è (verbo essere) da e (congiunzione); usare c’è e ci sono, c’era e c’erano.",
          "distinguere è ed e, c’è e ci sono",
          "È con l’accento è il verbo essere.", "C’è si usa con una cosa, ci sono con più cose.",
          ["«è» con l’accento è il verbo essere: Il cielo è blu.", "«e» senza accento unisce: un cane e un gatto.",
           "«c’è» si usa con una sola cosa (C’è un gatto), «ci sono» con più cose (Ci sono due gatti)."],
          [("Il cielo ____ azzurro.", ["Verbo essere."], "è"), ("Nel cesto ____ tre mele.", ["Più cose."], "ci sono")],
          [("Scrivere «Il mare e blu».", "È il verbo essere: Il mare è blu."), ("Scrivere «c’è tre mele».", "Con più cose: ci sono tre mele.")],
          [("Come scrivo la È maiuscola?", "Con l’accento: È, non E’."),
           ("C’è vuole l’apostrofo?", "Sì: c’è viene da «ci è».")],
          lambda K: std5(K, [("È oppure e?", [(K.F(e_essere, ["è", "e"]), 20)]), ("C’è oppure ci sono?", [(K.F(e_essere, ["c’è", "ci sono"]), 14), (K.F(e_frase, ["c’è", "ci sono"]), 6)]),
                             ("Scritta giusta", [(K.F(apostrofo), 20)])],
                         ["«È» con l’accento è il verbo essere.", "«E» senza accento unisce due parole.", "Si scrive «C’è un gatto».", "Si scrive «Ci sono due gatti».",
                          "«C’è» viene da «ci è».", "La E maiuscola del verbo essere si scrive È.", "Si scrive «Il pane è caldo»."],
                         [("Si scrive «Il mare e blu».", "Si scrive Il mare è blu."), ("Si scrive «C’è tre mele».", "Si scrive Ci sono tre mele."),
                          ("«E» senza accento è il verbo essere.", "Il verbo essere è «è», con l’accento."), ("Si scrive «ce un gatto».", "Si scrive c’è un gatto."),
                          ("Si scrive «Ci sono un libro».", "Si scrive C’è un libro."), ("Si scrive «un cane è un gatto» per dire «insieme».", "Si scrive un cane e un gatto.")],
                         "è, e, c’è e ci sono", mix=[(K.F(e_frase), 20)])),
        I("G", "l-apostrofo", "L’apostrofo", "L’apostrofo",
          "Usare l’apostrofo con gli articoli (l’, un’) e in forme come dov’è, com’è, un po’; sapere che qual è non vuole l’apostrofo.",
          "usare l’apostrofo con l’ e un’, dov’è, com’è, un po’ e qual è",
          "L’apostrofo sostituisce una vocale.", "Un’ solo al femminile: un’amica, un amico. Qual è senza apostrofo.",
          ["L’apostrofo sostituisce una vocale che cade davanti a un’altra vocale: lo albero → l’albero.",
           "«un» maschile non vuole l’apostrofo: un amico. «una» davanti a vocale diventa «un’»: un’amica.",
           "Si scrive dov’è, com’è, un po’. Ma «qual è» si scrive senza apostrofo."],
          [("un amica o un’amica?", ["Amica è femminile."], "un’amica"), ("qual è o qual’è?", ["Qual è senza apostrofo."], "qual è")],
          [("Scrivere «qual’è».", "Si scrive qual è."), ("Scrivere «un pò».", "Si scrive un po’, con l’apostrofo.")],
          [("Perché «qual è» non ha l’apostrofo?", "Perché «qual» esiste anche da solo (per esempio in «qual buon vento»): è un troncamento, non un’elisione."),
           ("Come capisco se scrivere un’?", "Se il nome è femminile e inizia per vocale, ci vuole un’: un’isola.")],
          lambda K: std5(K, [("Scritta giusta", [(K.F(apostrofo), 20)]), ("Articoli con l’apostrofo", [(K.F(G.articolo, "ind"), 20)]),
                             ("L’articolo giusto", [(K.F(G.articolo, "det"), 20)])],
                         ["Si scrive «un’amica».", "Si scrive «un amico».", "Si scrive «qual è» senza apostrofo.", "Si scrive «un po’» con l’apostrofo.",
                          "Si scrive «l’albero».", "Si scrive «dov’è».", "L’apostrofo sostituisce una vocale."],
                         [("Si scrive «qual’è».", "Si scrive qual è."), ("Si scrive «un’amico».", "Si scrive un amico."), ("Si scrive «un pò».", "Si scrive un po’."),
                          ("Si scrive «lo albero».", "Si scrive l’albero."), ("Si scrive «un ape».", "Si scrive un’ape."), ("Si scrive «dovè».", "Si scrive dov’è.")],
                         "l’apostrofo")),
        I("G", "cu-qu-e-cqu", "CU, QU e CQU", "CU, QU e CQU",
          "Scrivere correttamente le parole con cu, qu, cqu e qq.",
          "scrivere bene le parole con cu, qu e cqu",
          "Cuore, quadro, acqua: tre modi.", "Le parole con cu, qu e cqu si imparano a memoria. Soqquadro è l’unica con qq.",
          ["Il suono è lo stesso, ma si scrive in modi diversi: cuore, quadro, acqua.",
           "La maggior parte delle parole si scrive con qu: quadro, quaderno, quando, questo.",
           "Con cqu si scrivono acqua e le parole della sua famiglia (acquario, acquazzone), e acquisto, acquistare."],
          [("Come si scrive: aqua o acqua?", ["Acqua vuole cqu."], "acqua"), ("Come si scrive: quore o cuore?", ["Cuore vuole cu."], "cuore")],
          [("Scrivere «aqua».", "Si scrive acqua."), ("Scrivere «squola».", "Si scrive scuola.")],
          [("Come ricordo cu e qu?", "Impara le parole più comuni con cu: cuore, cuoco, scuola, cuoio. Le altre di solito vogliono qu."),
           ("Quali parole hanno cqu?", "Acqua, acquario, acquazzone, acquisto, nacque, piacque.")],
          lambda K: std5(K, [("Scritta giusta", [(K.F(scritta(QU)), 20)]),
                             ("Cu, qu o cqu?", {"le parole con cu": ["cuore", "cuoco", "scuola", "cuscino", "cuoio", "taccuino"],
                                                "le parole con qu": ["quadro", "quaderno", "quando", "questo", "aquila", "squadra"],
                                                "le parole con cqu": ["acqua", "acquario", "acquisto", "acquazzone", "nacque", "piacque"]},
                              "Quale parola è tra {g}?", "Quale parola non è tra {g}?"),
                             ("Dividi in sillabe", [(K.F(G.sillabe, "div"), 20)])],
                         ["La parola «cuore» si scrive con cu.", "La parola «quadro» si scrive con qu.", "La parola «acqua» si scrive con cqu.",
                          "«Soqquadro» si scrive con due q.", "La parola «scuola» si scrive con cu.", "La parola «aquila» si scrive senza c.",
                          "La parola «acquario» si scrive come acqua."],
                         [("La parola «acqua» si scrive «aqua».", "Si scrive acqua."), ("La parola «cuore» si scrive con qu.", "Si scrive con cu."),
                          ("La parola «scuola» si scrive «squola».", "Si scrive scuola."), ("La parola «aquila» si scrive «acquila».", "Si scrive aquila."),
                          ("La parola «quaderno» si scrive con cu.", "Si scrive con qu."), ("La parola «cuoco» si scrive «quoco».", "Si scrive cuoco.")],
                         "cu, qu e cqu")),
    ]
