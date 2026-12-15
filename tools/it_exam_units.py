# -*- coding: utf-8 -*-
"""Unità delle prove INVALSI (terza media) e della maturità per it_exam.py: U(slug, dom, title, short, kb, ks, std, what, src[, tab]).
src: [(tipo, classe, slug)]  m = gen_it_matematica_<classe>, s = it_sci, i = it_ita, e = en_it_<classe>, x = it_exam_own (peso)."""


def U(slug, dom, title, short, kb, ks, std, what, src, tab=None):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src, tab=tab)


def m(k, *slugs):
    return [("m", k, s) for s in slugs]


def s(k, *slugs):
    return [("s", k, x) for x in slugs]


def i(k, *slugs):
    return [("i", k, x) for x in slugs]


def e(k, *slugs):
    return [("e", k, x) for x in slugs]


def x(w, *names):
    return [("x", w, n) for n in names]


NU, SF, RF, DP = "Numeri", "Spazio e figure", "Relazioni e funzioni", "Dati e previsioni"

INVALSI_MATEMATICA = [
    U("numeri-e-operazioni", NU, "Numeri e operazioni", "Numeri e operazioni",
      "Prima potenze e parentesi, poi moltiplicazioni, poi somme.",
      "Numeri naturali e relativi, potenze, espressioni con le parentesi, radice quadrata, ordine delle operazioni.",
      "Lo studente si muove con sicurezza nel calcolo con i numeri naturali e relativi, le potenze e le radici e ne padroneggia le diverse rappresentazioni.",
      "numeri naturali e relativi, potenze, espressioni, radice quadrata",
      m("m1", "numeri-naturali-e-operazioni", "potenze", "espressioni") + m("m2", "radice-quadrata")
      + m("m3", "numeri-relativi", "operazioni-con-i-numeri-relativi")),
    U("frazioni-decimali-e-percentuali", NU, "Frazioni, decimali e percentuali", "Frazioni e percentuali",
      "Il 20 % di un numero è il numero per 20/100.",
      "Frazioni equivalenti, operazioni con le frazioni, numeri decimali, frazioni generatrici, percentuali, sconti e aumenti.",
      "Lo studente confronta e calcola con frazioni, numeri decimali e percentuali e li usa per risolvere problemi della vita quotidiana.",
      "frazioni, numeri decimali, percentuali, sconti e aumenti",
      m("m1", "frazioni", "operazioni-con-le-frazioni") + m("m2", "numeri-decimali-e-frazioni", "percentuali")),
    U("divisibilita-mcd-e-mcm", NU, "Divisibilità, MCD e mcm", "Divisibilità",
      "MCD: fattori comuni, esponente minimo; mcm: tutti, massimo.",
      "Criteri di divisibilità, numeri primi, scomposizione in fattori primi, massimo comune divisore e minimo comune multiplo, insiemi.",
      "Lo studente riconosce multipli e divisori, scompone un numero in fattori primi e usa MCD e mcm nei problemi.",
      "criteri di divisibilità, numeri primi, MCD, mcm, insiemi",
      m("m1", "divisibilita-e-numeri-primi", "mcd-e-mcm", "insiemi")),
    U("calcolo-letterale-ed-equazioni", RF, "Calcolo letterale ed equazioni", "Calcolo letterale",
      "Nel trasporto da un membro all’altro si cambia il segno.",
      "Monomi e polinomi, prodotti notevoli, equazioni di primo grado, problemi risolti con le equazioni.",
      "Lo studente usa le lettere per generalizzare, calcola con monomi e polinomi e risolve problemi con equazioni di primo grado.",
      "monomi, polinomi, prodotti notevoli, equazioni, problemi",
      m("m3", "calcolo-letterale-monomi", "polinomi-e-prodotti-notevoli", "equazioni-di-primo-grado", "problemi-con-le-equazioni")),
    U("proporzionalita-funzioni-e-grafici", RF, "Proporzionalità, funzioni e grafici", "Proporzionalità e grafici",
      "Diretta: y/x costante. Inversa: x · y costante.",
      "Rapporti e proporzioni, proporzionalità diretta e inversa, piano cartesiano, grafici, retta y = mx + q.",
      "Lo studente riconosce relazioni di proporzionalità diretta e inversa, le rappresenta nel piano cartesiano e interpreta grafici.",
      "proporzioni, proporzionalità diretta e inversa, piano cartesiano, retta",
      m("m2", "rapporti-e-proporzioni", "proporzionalita-diretta-e-inversa", "piano-cartesiano-e-grafici") + m("m3", "piano-cartesiano-e-retta")),
    U("figure-piane-e-pitagora", SF, "Figure piane, aree e Pitagora", "Figure piane e Pitagora",
      "Nel triangolo rettangolo: c₁² + c₂² = i².",
      "Angoli, triangoli, poligoni e quadrilateri, perimetri e aree, teorema di Pitagora e sue applicazioni.",
      "Lo studente riconosce e classifica le figure piane, ne calcola perimetri e aree e applica il teorema di Pitagora.",
      "angoli, triangoli, quadrilateri, aree, teorema di Pitagora",
      m("m1", "angoli", "triangoli", "poligoni-e-quadrilateri") + m("m2", "area-dei-poligoni", "teorema-di-pitagora", "applicazioni-del-teorema-di-pitagora")),
    U("cerchio-trasformazioni-e-similitudine", SF, "Cerchio, trasformazioni e similitudine", "Cerchio e similitudine",
      "C = 2πr e A = πr²; figure simili hanno lati proporzionali.",
      "Circonferenza e cerchio, lunghezza e area, isometrie (simmetrie, traslazioni, rotazioni), similitudine e teorema di Talete.",
      "Lo studente calcola lunghezze e aree legate al cerchio, riconosce le trasformazioni del piano e usa la similitudine.",
      "circonferenza, cerchio, isometrie, similitudine, Talete",
      m("m3", "circonferenza-e-cerchio", "lunghezza-della-circonferenza-e-area-del-cerchio") + m("m2", "trasformazioni-isometriche", "similitudine-e-talete")),
    U("solidi", SF, "Solidi: superfici e volumi", "Solidi",
      "Volume del prisma: area di base per altezza.",
      "Poliedri, prismi e piramidi, cilindro e cono, area della superficie e volume dei solidi.",
      "Lo studente riconosce i solidi, ne calcola aree della superficie e volumi e risolve problemi con i solidi di rotazione.",
      "poliedri, prismi, piramidi, cilindro, cono, superfici, volumi",
      m("m3", "poliedri-prismi-e-piramidi", "solidi-di-rotazione")),
    U("dati-e-previsioni", DP, "Statistica e probabilità", "Dati e previsioni",
      "Probabilità = casi favorevoli / casi possibili.",
      "Frequenze, media, mediana e moda, grafici statistici, probabilità di eventi semplici e composti.",
      "Lo studente analizza dati, calcola indici statistici e valuta la probabilità di eventi semplici e composti.",
      "frequenze, media, mediana, moda, grafici, probabilità",
      m("m1", "statistica") + m("m2", "probabilita") + m("m3", "probabilita-di-eventi-composti", "statistica-e-indici-di-posizione")),
]

RL, CL = "Riflessione sulla lingua", "Comprensione della lettura"

INVALSI_ITALIANO = [
    U("ortografia-e-lessico", RL, "Ortografia e lessico", "Ortografia e lessico",
      "Un dubbio? Prova a cambiare la frase: c’è o ce, a o ha.",
      "Dubbi ortografici (accenti, apostrofo, h, cq), formazione delle parole (prefissi, suffissi, alterati, composti), aggettivi e pronomi.",
      "Lo studente scrive in modo ortograficamente corretto, riconosce i meccanismi di formazione delle parole e usa con precisione aggettivi e pronomi.",
      "ortografia, prefissi e suffissi, parole alterate e composte, aggettivi e pronomi",
      i("prima-media", "dubbi-ortografici", "formazione-delle-parole", "aggettivi-e-pronomi")),
    U("morfologia-e-verbo", RL, "Morfologia e verbo", "Morfologia e verbo",
      "Il modo dice come vedo l’azione, il tempo quando avviene.",
      "Analisi grammaticale, modi e tempi del verbo, tempi composti e passato remoto, pronomi relativi e particelle pronominali.",
      "Lo studente riconosce le parti del discorso e le forme del verbo e usa correttamente tempi, modi e pronomi.",
      "parti del discorso, modi e tempi, tempi composti, pronomi relativi",
      i("prima-media", "l-analisi-grammaticale", "il-verbo-modi-e-tempi") + i("seconda-media", "i-tempi-composti-e-il-passato-remoto", "pronomi-relativi-e-particelle")),
    U("analisi-logica-e-del-periodo", RL, "Analisi logica e del periodo", "Sintassi",
      "Prima il predicato, poi il soggetto, poi i complementi.",
      "Soggetto, predicato e complementi, proposizione principale, coordinate e subordinate, periodo ipotetico.",
      "Lo studente riconosce la struttura della frase semplice e del periodo e i principali tipi di proposizioni subordinate.",
      "soggetto, predicato, complementi, coordinate, subordinate, periodo ipotetico",
      i("seconda-media", "l-analisi-logica") + i("terza-media", "l-analisi-del-periodo", "le-proposizioni-subordinate", "il-periodo-ipotetico")),
    U("testi-e-coesione", CL, "Testi, connettivi e coesione", "Testi e coesione",
      "Il connettivo dice il legame: causa, effetto, contrasto.",
      "Testo espositivo e argomentativo, tesi e argomenti, connettivi e coesione, favola, fiaba, mito ed epica.",
      "Lo studente comprende testi di vario tipo, ne riconosce scopo e struttura e coglie i legami di coesione segnalati dai connettivi.",
      "testo espositivo e argomentativo, connettivi, favola, fiaba, mito, epica",
      i("seconda-media", "il-testo-espositivo") + i("terza-media", "il-testo-argomentativo", "connettivi-e-coesione")
      + i("prima-media", "la-favola-e-la-fiaba", "il-mito-e-l-epica")),
    U("poesia-e-figure-retoriche", CL, "Poesia e figure retoriche", "Poesia",
      "Similitudine con il come, metafora senza.",
      "Verso, strofa, rima e metrica, figure retoriche di suono, di significato e di ordine, poesia del Novecento.",
      "Lo studente legge testi poetici, ne riconosce le caratteristiche formali e il valore espressivo delle figure retoriche.",
      "metrica, rime, figure retoriche, poesia del Novecento",
      i("seconda-media", "il-testo-poetico-e-la-metrica", "le-figure-retoriche") + i("terza-media", "la-poesia-del-novecento")),
]

GR, LE, RE = "Use of English", "Lessico", "Reading"

INVALSI_INGLESE = [
    U("present-e-past", GR, "Present e past", "Present e past",
      "Abitudine: present simple. Adesso: present continuous.",
      "Present simple e continuous, past simple di be e dei verbi regolari e irregolari, domande e negazioni, past continuous.",
      "Lo studente usa i tempi presenti e passati per descrivere abitudini, azioni in corso ed eventi conclusi (livello A1–A2).",
      "present simple e continuous, past simple, verbi irregolari, past continuous",
      e("prima-media", "il-present-continuous", "present-simple-o-present-continuous", "il-past-simple-di-be", "il-past-simple-dei-verbi-regolari",
        "il-past-simple-dei-verbi-irregolari", "past-simple-domande-e-negazione") + e("seconda-media", "il-past-continuous")),
    U("present-perfect-e-futuro", GR, "Present perfect e futuro", "Present perfect e futuro",
      "Ieri: past simple. Mai, già, da quando: present perfect.",
      "Present perfect con since e for, present perfect o past simple, present perfect continuous, past perfect, will e going to.",
      "Lo studente sceglie il tempo giusto per esperienze, azioni recenti e previsioni (livello A2).",
      "present perfect, since e for, past perfect, will, going to",
      e("seconda-media", "il-present-perfect", "present-perfect-con-since-e-for", "present-perfect-o-past-simple") + e("prima-media", "il-futuro-will-e-going-to")
      + e("terza-media", "il-present-perfect-continuous", "il-past-perfect")),
    U("modali-periodo-ipotetico-e-passivo", GR, "Modali, periodo ipotetico e passivo", "Modali e passivo",
      "If + present, will; if + past, would.",
      "Verbi modali, periodo ipotetico di primo e secondo tipo, passivo, gerundio o infinito, discorso indiretto, question tags.",
      "Lo studente usa i modali, il periodo ipotetico, il passivo e il discorso indiretto in frasi semplici (livello A2).",
      "modali, periodo ipotetico, passivo, gerundio, discorso indiretto",
      e("seconda-media", "i-verbi-modali", "il-periodo-ipotetico-di-primo-tipo")
      + e("terza-media", "il-periodo-ipotetico-di-secondo-tipo", "il-passivo", "gerundio-o-infinito", "il-discorso-indiretto", "le-question-tags")),
    U("pronomi-quantificatori-e-confronti", GR, "Pronomi, quantità e confronti", "Pronomi e confronti",
      "Some nelle frasi affermative, any in domande e negazioni.",
      "Comparativi e superlativi, some, any, much e many, pronomi complemento, possessivi e riflessivi, frasi relative, avverbi di modo.",
      "Lo studente confronta persone e cose, esprime quantità e usa correttamente pronomi e frasi relative (livello A2).",
      "comparativi, superlativi, some e any, pronomi, frasi relative",
      e("prima-media", "comparativi-e-superlativi", "some-any-much-many", "pronomi-complemento-e-possessivi")
      + e("seconda-media", "pronomi-riflessivi-e-altri-pronomi", "le-frasi-relative", "gli-avverbi-di-modo")),
    U("lessico", LE, "Lessico", "Lessico",
      "Impara le parole per temi: cibo, città, viaggi, ambiente.",
      "Cibo, vestiti e acquisti, città e trasporti, media e mestieri, viaggi, salute ed emozioni, ambiente e natura, falsi amici.",
      "Lo studente conosce e usa il lessico dei temi della vita quotidiana e riconosce i falsi amici (livello A2).",
      "cibo, città, trasporti, mestieri, viaggi, salute, ambiente, falsi amici",
      e("prima-media", "lessico-cibo-vestiti-e-acquisti", "lessico-citta-e-trasporti") + e("seconda-media", "lessico-media-e-mestieri", "lessico-viaggi-salute-ed-emozioni")
      + e("terza-media", "lessico-ambiente-e-natura", "i-falsi-amici")),
    U("reading-e-dialoghi", RE, "Reading e dialoghi", "Reading e dialoghi",
      "Leggi prima la domanda, poi cerca la risposta nel testo.",
      "Comprensione di testi brevi, racconti e articoli, dialoghi in negozio, al bar, in viaggio, al telefono, mediazione.",
      "Lo studente comprende testi brevi e dialoghi su argomenti familiari e ne individua le informazioni principali (livello A2).",
      "testi brevi, racconti, articoli, dialoghi, mediazione",
      e("prima-media", "capire-un-testo", "dialoghi-negozio-bar-e-viaggi") + e("seconda-media", "capire-racconti-e-articoli", "dialoghi-strada-telefono-e-inviti")
      + e("terza-media", "capire-articoli-e-racconti", "mediazione-che-cosa-dici-in-inglese")),
]

LT, PT = "Letteratura italiana", "Analisi e produzione del testo"

MATURITA_ITALIANO = [
    U("dalle-origini-al-trecento", LT, "Dalle origini al Trecento", "Origini e Trecento",
      "Petrarca: Canzoniere; Boccaccio: Decameron.",
      "Le origini della letteratura italiana, la poesia del Duecento, Petrarca e il Canzoniere, Boccaccio e il Decameron, la storia della lingua.",
      "Lo studente conosce autori, opere e generi della letteratura italiana dalle origini al Trecento e sa collocarli nel loro contesto.",
      "origini, stilnovo, Petrarca, Boccaccio, storia della lingua",
      i("seconda-liceo", "le-origini-della-letteratura-italiana") + i("terza-liceo", "petrarca", "boccaccio-e-il-decameron", "la-storia-della-lingua-italiana")),
    U("la-divina-commedia", LT, "La Divina Commedia", "Divina Commedia",
      "Tre cantiche, cento canti, terzine di endecasillabi.",
      "Dante e la Commedia: struttura, Inferno, Purgatorio e Paradiso, personaggi, guide e contrappasso.",
      "Lo studente conosce la struttura della Commedia e i principali canti e personaggi delle tre cantiche.",
      "struttura della Commedia, Inferno, Purgatorio, Paradiso, personaggi",
      i("terza-liceo", "dante-e-l-inferno") + i("quarta-liceo", "il-purgatorio") + i("quinta-liceo", "il-paradiso")),
    U("dall-umanesimo-al-settecento", LT, "Dall’Umanesimo al Settecento", "Umanesimo-Settecento",
      "Machiavelli: Il Principe; Goldoni: la riforma del teatro.",
      "Umanesimo e Rinascimento, Machiavelli, Ariosto e Tasso, il Seicento barocco e Galileo, l’Illuminismo, Goldoni e Parini.",
      "Lo studente conosce autori, opere e movimenti dall’Umanesimo al Settecento e i loro legami con la storia delle idee.",
      "Umanesimo, Rinascimento, Machiavelli, Ariosto, Tasso, Barocco, Illuminismo",
      i("terza-liceo", "umanesimo-e-rinascimento", "machiavelli-ariosto-e-tasso") + i("quarta-liceo", "il-seicento-barocco-e-galileo", "l-illuminismo-goldoni-parini")),
    U("l-ottocento", LT, "L’Ottocento", "Ottocento",
      "Foscolo: Sepolcri; Leopardi: Canti; Manzoni: Promessi sposi.",
      "Neoclassicismo e Foscolo, Romanticismo e Manzoni, I promessi sposi, Leopardi, Verga e il Verismo.",
      "Lo studente conosce i grandi autori dell’Ottocento, le loro opere principali e i movimenti letterari del secolo.",
      "Foscolo, Manzoni, I promessi sposi, Leopardi, Verga, Verismo",
      i("quarta-liceo", "foscolo-e-il-neoclassicismo", "manzoni-e-il-romanticismo", "leopardi") + i("seconda-liceo", "i-promessi-sposi")
      + i("quinta-liceo", "verga-e-il-verismo")),
    U("il-novecento", LT, "Il Novecento", "Novecento",
      "Pirandello: le maschere; Svevo: l’inetto.",
      "Pascoli e D’Annunzio, Pirandello e Svevo, Ungaretti e Montale, il romanzo del Novecento.",
      "Lo studente conosce autori, opere e temi della letteratura del Novecento e sa riconoscerne i tratti nei testi.",
      "Pascoli, D’Annunzio, Pirandello, Svevo, Ungaretti, Montale, romanzo",
      i("quinta-liceo", "pascoli-e-d-annunzio", "pirandello-e-svevo", "ungaretti-montale-e-la-poesia-del-novecento", "il-romanzo-del-novecento")),
    U("analisi-del-testo-e-tipologie", PT, "Analisi del testo e tipologie", "Analisi del testo",
      "A: analisi del testo; B: argomentazione; C: attualità.",
      "Le tipologie della prima prova, il testo poetico e le figure retoriche, il testo argomentativo, l’analisi del periodo.",
      "Lo studente analizza testi letterari e non letterari, ne riconosce le scelte formali e produce testi argomentativi coerenti.",
      "tipologie A, B e C, analisi del testo, figure retoriche, argomentazione",
      i("quinta-liceo", "le-tipologie-della-prima-prova") + i("seconda-liceo", "il-testo-poetico", "le-figure-retoriche", "il-testo-argomentativo", "l-analisi-del-periodo")),
]

AN, GE, AL, PS = "Analisi", "Geometria", "Algebra e funzioni", "Probabilità e statistica"

MATURITA_MATEMATICA = [
    U("funzioni-e-loro-proprieta", AL, "Funzioni e loro proprietà", "Funzioni",
      "Dominio prima di tutto: denominatori, radici, logaritmi.",
      "Dominio e segno, funzioni iniettive, pari e dispari, composte e inverse, valore assoluto, equazioni irrazionali, trasformazioni.",
      "Lo studente studia le proprietà delle funzioni reali, ne determina dominio e segno e ne riconosce le trasformazioni del grafico.",
      "dominio, segno, simmetrie, funzioni composte e inverse, trasformazioni",
      m("l3", "funzioni-e-loro-proprieta", "equazioni-e-disequazioni-con-valore-assoluto-e-irrazionali", "trasformazioni-geometriche") + m("l5", "dominio-e-segno-di-una-funzione")),
    U("esponenziali-e-logaritmi", AL, "Esponenziali e logaritmi", "Esponenziali e logaritmi",
      "log_a b = c significa a^c = b.",
      "Funzione esponenziale, logaritmi e loro proprietà, equazioni e disequazioni esponenziali e logaritmiche.",
      "Lo studente usa le proprietà di potenze e logaritmi e risolve equazioni e disequazioni esponenziali e logaritmiche.",
      "funzione esponenziale, logaritmi, equazioni e disequazioni",
      m("l4", "funzione-esponenziale", "logaritmi", "equazioni-esponenziali-e-logaritmiche")),
    U("goniometria-e-trigonometria", AL, "Goniometria e trigonometria", "Goniometria",
      "sen²x + cos²x = 1, sempre.",
      "Funzioni goniometriche, archi associati, formule di addizione e duplicazione, equazioni goniometriche, teoremi sui triangoli.",
      "Lo studente usa le funzioni goniometriche e le loro formule e risolve equazioni goniometriche e triangoli.",
      "seno, coseno, tangente, formule, equazioni, teoremi dei seni e del coseno",
      m("l4", "goniometria", "formule-goniometriche", "equazioni-goniometriche", "trigonometria")),
    U("limiti-e-continuita", AN, "Limiti e continuità", "Limiti",
      "Forma 0/0? Scomponi, semplifica o usa i limiti notevoli.",
      "Limiti di funzioni, forme indeterminate, limiti notevoli, continuità, punti di discontinuità, asintoti.",
      "Lo studente calcola limiti, riconosce forme indeterminate, studia la continuità e determina gli asintoti di una funzione.",
      "limiti, forme indeterminate, limiti notevoli, continuità, asintoti",
      m("l5", "limiti", "forme-indeterminate-e-limiti-notevoli", "continuita-e-asintoti")),
    U("derivate", AN, "Derivate e teoremi del calcolo differenziale", "Derivate",
      "f′(x₀) è la pendenza della retta tangente.",
      "Derivate fondamentali, regole di derivazione, funzione composta, retta tangente, teoremi di Rolle, Lagrange e de l’Hôpital.",
      "Lo studente calcola derivate, scrive la retta tangente e applica i teoremi del calcolo differenziale.",
      "derivate, regole di derivazione, retta tangente, Rolle, Lagrange, de l’Hôpital",
      m("l5", "derivate", "teoremi-del-calcolo-differenziale")),
    U("studio-di-funzione-e-ottimizzazione", AN, "Studio di funzione e ottimizzazione", "Studio di funzione",
      "f′ = 0 e cambio di segno: massimo o minimo.",
      "Crescenza e decrescenza, massimi e minimi, concavità e flessi, studio completo di una funzione, problemi di ottimizzazione.",
      "Lo studente studia una funzione in modo completo e risolve problemi di massimo e minimo.",
      "crescenza, massimi, minimi, flessi, studio di funzione, ottimizzazione",
      m("l5", "massimi-minimi-e-flessi", "studio-di-funzione")),
    U("integrali-ed-equazioni-differenziali", AN, "Integrali ed equazioni differenziali", "Integrali",
      "∫ da a a b di f(x) dx = F(b) − F(a).",
      "Integrali indefiniti e metodi di integrazione, integrali definiti, aree e volumi, equazioni differenziali del primo ordine.",
      "Lo studente calcola integrali, li usa per aree e volumi e risolve semplici equazioni differenziali.",
      "primitive, integrali definiti, aree, volumi, equazioni differenziali",
      m("l5", "integrali-indefiniti", "integrali-definiti-e-aree", "equazioni-differenziali")),
    U("geometria-analitica", GE, "Geometria analitica", "Geometria analitica",
      "Due rette perpendicolari: m₁ · m₂ = −1.",
      "Retta e fasci di rette, parabola, circonferenza, ellisse e iperbole nel piano cartesiano, geometria analitica nello spazio.",
      "Lo studente usa il metodo delle coordinate per studiare rette, coniche, piani e rette nello spazio.",
      "retta, parabola, circonferenza, ellisse, iperbole, piani e rette nello spazio",
      m("l3", "retta-e-fasci-di-rette", "parabola", "circonferenza-nel-piano-cartesiano", "ellisse", "iperbole") + m("l5", "geometria-analitica-nello-spazio")),
    U("successioni-complessi-e-spazio", GE, "Successioni, numeri complessi e spazio", "Successioni e spazio",
      "Progressione aritmetica: aₙ = a₁ + (n − 1)d.",
      "Successioni e progressioni, numeri complessi in forma algebrica e trigonometrica, geometria euclidea dello spazio e solidi.",
      "Lo studente lavora con successioni e progressioni, con i numeri complessi e con le figure dello spazio.",
      "successioni, progressioni, numeri complessi, solidi, geometria nello spazio",
      m("l3", "successioni-e-progressioni") + m("l4", "numeri-complessi", "geometria-nello-spazio")),
    U("probabilita-e-statistica", PS, "Probabilità e statistica", "Probabilità",
      "P(A|B) = P(A ∩ B) / P(B).",
      "Calcolo combinatorio, probabilità condizionata e teorema di Bayes, distribuzioni di probabilità, statistica bivariata.",
      "Lo studente usa il calcolo combinatorio, calcola probabilità anche condizionate e usa distribuzioni di probabilità e indici statistici.",
      "calcolo combinatorio, probabilità condizionata, Bayes, binomiale, regressione",
      m("l4", "calcolo-combinatorio", "probabilita-condizionata-e-bayes") + m("l5", "distribuzioni-di-probabilita") + m("l3", "statistica-bivariata")),
]

ME, TE, OD, EL, FM = "Meccanica", "Termodinamica", "Onde e ottica", "Elettromagnetismo", "Fisica moderna"

MATURITA_FISICA = [
    U("cinematica-e-dinamica", ME, "Cinematica e dinamica", "Cinematica e dinamica",
      "F = m · a: la forza risultante cambia la velocità.",
      "Grandezze e misure, vettori e forze, equilibrio dei solidi, moto rettilineo e accelerato, principi della dinamica.",
      "Lo studente descrive il moto con le grandezze cinematiche e lo spiega con i principi della dinamica.",
      "misure, vettori, forze, equilibrio, moto, principi della dinamica",
      s("prima-liceo", "grandezze-e-misure", "vettori-e-forze", "equilibrio-dei-solidi") + s("seconda-liceo", "cinematica", "dinamica")),
    U("energia-urti-e-gravitazione", ME, "Energia, urti e gravitazione", "Energia e gravitazione",
      "Senza attriti l’energia meccanica si conserva.",
      "Lavoro, energia cinetica e potenziale, conservazione dell’energia, quantità di moto e urti, gravitazione universale e orbite.",
      "Lo studente usa i principi di conservazione dell’energia e della quantità di moto e la legge di gravitazione universale.",
      "lavoro, energia, quantità di moto, urti, gravitazione, orbite",
      s("terza-liceo", "lavoro-ed-energia", "quantita-di-moto-e-urti", "gravitazione-universale")),
    U("fluidi-e-termodinamica", TE, "Fluidi, calore e termodinamica", "Fluidi e termodinamica",
      "ΔU = Q − L: primo principio della termodinamica.",
      "Pressione e galleggiamento, temperatura e calore, gas perfetti e teoria cinetica, principi della termodinamica e macchine termiche.",
      "Lo studente descrive fluidi e gas e applica i principi della termodinamica a trasformazioni e macchine termiche.",
      "pressione, Archimede, calore, gas perfetti, primo e secondo principio, rendimento",
      s("prima-liceo", "equilibrio-dei-fluidi") + s("seconda-liceo", "temperatura-e-calore") + s("terza-liceo", "gas-perfetti-e-teoria-cinetica")
      + s("quarta-liceo", "termodinamica")),
    U("onde-e-ottica", OD, "Onde, suono e luce", "Onde e ottica",
      "v = λ · f per ogni onda.",
      "Onde meccaniche e suono, effetto Doppler, ottica geometrica (riflessione, rifrazione, lenti), interferenza e diffrazione della luce.",
      "Lo studente descrive i fenomeni ondulatori, il suono e la luce con il modello a raggi e con il modello ondulatorio.",
      "onde, suono, Doppler, riflessione, rifrazione, lenti, interferenza, diffrazione",
      s("seconda-liceo", "ottica-geometrica") + s("quarta-liceo", "onde-e-suono", "ottica-ondulatoria")),
    U("campo-elettrico-e-circuiti", EL, "Campo elettrico e circuiti", "Elettricità",
      "Legge di Ohm: V = R · I.",
      "Carica e legge di Coulomb, campo e potenziale elettrico, condensatori, corrente, leggi di Ohm, circuiti in serie e in parallelo.",
      "Lo studente descrive campi e potenziali elettrici e analizza circuiti in corrente continua.",
      "Coulomb, campo elettrico, potenziale, condensatori, Ohm, circuiti",
      s("quarta-liceo", "campo-elettrico", "corrente-elettrica")),
    U("magnetismo-e-induzione", EL, "Magnetismo e induzione", "Magnetismo e induzione",
      "Faraday: la variazione del flusso genera una f.e.m.",
      "Campo magnetico, forza di Lorentz, induzione elettromagnetica, leggi di Faraday-Neumann-Lenz, equazioni di Maxwell e onde elettromagnetiche.",
      "Lo studente descrive i fenomeni magnetici e l’induzione elettromagnetica e conosce la sintesi di Maxwell.",
      "campo magnetico, Lorentz, induzione, Faraday, Lenz, Maxwell, onde elettromagnetiche",
      s("quinta-liceo", "campo-magnetico", "induzione-elettromagnetica", "onde-elettromagnetiche")),
    U("relativita-e-fisica-quantistica", FM, "Relatività e fisica quantistica", "Fisica moderna",
      "E = h · f per il fotone; E = mc² per la massa.",
      "Relatività ristretta (dilatazione dei tempi, contrazione delle lunghezze, E = mc²), effetto fotoelettrico, modello di Bohr, fisica nucleare.",
      "Lo studente conosce i fondamenti della relatività ristretta e della fisica quantistica e nucleare e ne applica le leggi principali.",
      "relatività ristretta, fotoni, effetto fotoelettrico, Bohr, decadimenti, E = mc²",
      s("quinta-liceo", "relativita-ristretta", "fisica-quantistica-e-nucleare")),
]

UNITS = {("invalsi", "italiano"): INVALSI_ITALIANO, ("invalsi", "matematica"): INVALSI_MATEMATICA, ("invalsi", "inglese"): INVALSI_INGLESE,
         ("maturita", "italiano"): MATURITA_ITALIANO, ("maturita", "matematica"): MATURITA_MATEMATICA, ("maturita", "fisica"): MATURITA_FISICA}

# esercizi propri (it_exam_own) aggiunti dove le tabelle darebbero troppi abbinamenti
EXTRA = {"fisica|cinematica-e-dinamica": "p_cin p_din p_teoria", "fisica|energia-urti-e-gravitazione": "p_energia p_urti p_grav p_teoria",
         "fisica|fluidi-e-termodinamica": "p_fluidi p_calore p_gas p_termo", "fisica|onde-e-ottica": "p_onde p_teoria",
         "fisica|campo-elettrico-e-circuiti": "p_elet p_teoria", "fisica|magnetismo-e-induzione": "p_magn p_magn2 p_teoria", "fisica|relativita-e-fisica-quantistica": "p_mod p_mod2 p_mod3 p_teoria",
         "maturita-italiano|dalle-origini-al-trecento": "l_origini l_dante l_metrica l_lett2a", "maturita-italiano|la-divina-commedia": "l_dante l_origini l_metrica l_lett2a",
         "maturita-italiano|dall-umanesimo-al-settecento": "l_rinasc l_metrica l_lett2a l_lett2b", "maturita-italiano|l-ottocento": "l_ottocento l_metrica l_lett2b",
         "maturita-italiano|il-novecento": "l_novecento l_metrica l_lett2b", "maturita-italiano|analisi-del-testo-e-tipologie": "l_metrica g_rima g_periodo g_periodo2 l_tutti",
         "invalsi-italiano|ortografia-e-lessico": "g_plurale g_articolo g_sillabe g_pos g_pos2",
         "invalsi-italiano|analisi-logica-e-del-periodo": "g_logica g_logica2 g_periodo g_periodo2 g_spe g_ipotetico",
         "invalsi-italiano|testi-e-coesione": "g_periodo g_periodo2 g_logica2 g_ipotetico", "invalsi-italiano|poesia-e-figure-retoriche": "g_rima g_rima_con l_metrica"}
HEAVY = {k: 60 for k in ("fisica|onde-e-ottica", "fisica|magnetismo-e-induzione", "fisica|relativita-e-fisica-quantistica", "fisica|campo-elettrico-e-circuiti",
                         "maturita-italiano|dalle-origini-al-trecento", "maturita-italiano|la-divina-commedia", "maturita-italiano|dall-umanesimo-al-settecento",
                         "maturita-italiano|l-ottocento", "maturita-italiano|il-novecento", "invalsi-italiano|testi-e-coesione")}


def _extra():
    keys = {("maturita", "fisica"): "fisica", ("maturita", "italiano"): "maturita-italiano", ("invalsi", "italiano"): "invalsi-italiano"}
    for (ex, ar), us in UNITS.items():
        for u in us:
            k = "%s|%s" % (keys.get((ex, ar), ar), u["slug"])
            if k in EXTRA:
                u["src"] = u["src"] + x(HEAVY.get(k, 30), *EXTRA[k].split())
                u["tab"] = (0.12, 0.14)


_extra()
