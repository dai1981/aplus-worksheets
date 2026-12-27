# -*- coding: utf-8 -*-
"""Italia (Scienze: primaria, secondaria di primo grado, liceo scientifico): drawings that other countries use too, with Italian names,
own drawings (vegetation belts of the Alps, the geothermal plant of Larderello, Torricelli's barometer, Volta's pile, Galileo's inclined plane) and Italian curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib, re
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ dell’aria", "solar eclipse": "eclissi di Sole", "lunar eclipse": "eclissi di Luna", "right side": "lato destro", "left side": "lato sinistro"}
T = """it-corpo = body | Il tuo corpo
 head = testa ~ porta gli occhi, le orecchie, il naso e la bocca
 neck = collo ~ unisce la testa al tronco
 arm = braccio ~ va dalla spalla al gomito
 shoulder = spalla ~ fa girare il braccio in tutte le direzioni
 chest = petto ~ si alza e si abbassa quando respiri
 tummy = pancia ~ brontola quando hai fame
 elbow = gomito ~ piega il braccio
 hand = mano ~ afferra e tocca
 leg = gamba ~ ti sostiene quando cammini
 knee = ginocchio ~ piega la gamba
 foot = piede ~ appoggia per terra
it-pianta = plant | Una pianta con il fiore
 root = radici ~ tengono ferma la pianta e bevono dal terreno
 stem = fusto ~ sostiene le foglie e il fiore
 leaf = foglia ~ cattura la luce
 flower = fiore ~ darà i semi
it-albero = tree | Un albero
 ro = radici ~ ancorano l’albero e assorbono l’acqua
 tr = tronco ~ è un fusto grosso e legnoso
 br = rami ~ partono dal tronco e portano le foglie
 le = foglie ~ producono il nutrimento con la luce
it-stagno = de-teich | Lo stagno
 ufer = riva ~ è terra umida dove cresce un salice
 rohr = canneto ~ nasconde i nidi degli uccelli
 seero = ninfee ~ hanno le foglie che galleggiano
 tauch = piante sommerse ~ proteggono le uova di rana
 frei = acqua libera ~ è dove nuotano i pesci
 schl = melma ~ è il fango del fondo, con i vermi
it-bosco = de-wald | I piani del bosco
 bod = suolo ~ ospita lombrichi e radici
 moos = muschi ~ formano un tappeto basso e umido
 kraut = erbe e felci ~ arrivano all’altezza del ginocchio
 strauch = arbusti ~ sono il nocciolo e il sambuco
 baum = alberi ~ sono la quercia e l’abete, i più alti
it-uccello = bird | Un uccello
 tail = coda ~ aiuta a girare e a frenare
 leg = zampa ~ ha artigli per aggrapparsi
 bod = penne e piume ~ coprono il corpo e tengono caldo
 wing = ala ~ spinge l’aria per volare
 head = testa ~ porta gli occhi
 beak = becco ~ fa capire che cosa mangia
it-pesce = fish | Un pesce
 tail = pinna caudale ~ spinge il pesce in avanti
 dor = pinna dorsale ~ evita che si rovesci
 bod = squame ~ coprono tutto il corpo
 gill = branchie ~ prendono l’ossigeno sciolto nell’acqua
 eye = occhio ~ non ha palpebre
 mo = bocca ~ fa entrare l’acqua e il cibo
it-insetto = insect | Un insetto
 ant = antenne ~ servono per annusare e toccare
 leg = sei zampe ~ sono sempre tre paia
 abd = addome ~ contiene l’intestino
 tho = torace ~ porta le zampe e le ali
 head = capo ~ porta gli occhi e le antenne
 wing = ali ~ servono per volare
it-dente = tooth | Un dente visto dentro
 en = smalto ~ è lo strato bianco e durissimo
 den = dentina ~ sta sotto lo smalto ed è meno dura
 pulp = polpa ~ contiene i nervi: è lì che fa male
 gum = gengiva ~ circonda la radice del dente
it-seme = seed | Un fagiolo aperto a metà
 coat = tegumento ~ è la buccia che protegge il seme
 food = cotiledoni ~ sono la riserva di cibo della piantina
 shoot = piumetta ~ diventerà il fusto con le foglie
 root = radichetta ~ esce per prima e scende verso il basso
it-fiore = flower | Un fiore visto dentro
 sepal = sepalo ~ proteggeva il bocciolo
 petal = petalo ~ attira gli insetti
 fil = filamento ~ sostiene l’antera
 anther = antera ~ produce il polline
 ovary = ovario ~ diventa il frutto
 ovule = ovuli ~ diventano semi
 style = stilo ~ unisce lo stigma all’ovario
 stigma = stigma ~ riceve il polline
it-circuito = sg-circuit | Un circuito semplice
 wire = filo ~ conduce la corrente
 bulb = lampadina ~ si accende quando passa la corrente
 sw = interruttore ~ apre o chiude il circuito
 bat = pila ~ fornisce l’energia
it-simboli = symbols | I simboli dei circuiti
 cell = pila ~ ha un trattino lungo e uno corto
 batt = batteria ~ sono più pile in fila
 lamp = lampadina ~ è un cerchio con una croce
 so = interruttore aperto ~ interrompe il circuito
 motor = motore ~ trasforma energia elettrica in movimento
 buz = cicalino ~ fa rumore
it-simboli2 = symbols2 | Simboli e strumenti di misura
 res = resistore ~ limita la corrente
 am = amperometro ~ si collega in serie
 vm = voltmetro ~ si collega in parallelo
 vr = reostato ~ è una resistenza che si regola a mano
 ldr = fotoresistore ~ cambia resistenza con la luce
 di = diodo ~ fa passare la corrente in un solo verso
it-meteo = de-wetter | La stazione meteo della scuola
 fahne = banderuola ~ indica da dove viene il vento
 wsack = manica a vento ~ si tende quando soffia forte
 therm = termometro ~ misura la temperatura all’ombra
 regen = pluviometro ~ raccoglie la pioggia
it-scheletro = skeleton | Lo scheletro
 skull = cranio ~ protegge il cervello
 spine = colonna vertebrale ~ tiene dritto il corpo
 ribs = costole ~ proteggono il cuore e i polmoni
 arm = omero ~ è l’osso del braccio
 pel = bacino ~ collega la colonna alle gambe
 fem = femore ~ è l’osso più lungo
 shin = tibia ~ è nella parte davanti della gamba
it-digerente = digest | L’apparato digerente
 mouth = bocca ~ sminuzza il cibo e lo mescola con la saliva
 oes = esofago ~ spinge il bolo verso lo stomaco
 liver = fegato ~ produce la bile; il cibo non ci passa dentro
 stom = stomaco ~ mescola il cibo con i succhi acidi
 large = intestino crasso ~ recupera l’acqua
 small = intestino tenue ~ fa passare i nutrienti nel sangue
 rect = retto ~ trattiene le feci prima dell’espulsione
it-cuore = heart | Il cuore visto dentro
 vc = vena cava ~ riporta il sangue dal corpo
 ao = aorta ~ porta al corpo il sangue ricco di ossigeno
 pa = arteria polmonare ~ porta il sangue ai polmoni
 ra = atrio destro ~ riceve il sangue dal corpo
 la = atrio sinistro ~ riceve il sangue dai polmoni
 rv = ventricolo destro ~ spinge il sangue verso i polmoni
 lv = ventricolo sinistro ~ ha la parete più spessa e spinge il sangue in tutto il corpo
it-polmoni = lungs | L’apparato respiratorio
 nose = naso ~ filtra, scalda e inumidisce l’aria
 dia = diaframma ~ si abbassa quando inspiri
 lung = polmone ~ si riempie d’aria
 trach = trachea ~ porta l’aria dalla gola ai bronchi
 bron = bronchi ~ si ramificano dentro i polmoni
 alv = alveoli ~ fanno passare l’ossigeno nel sangue
it-urinario = sg-urin | L’apparato escretore
 ven = vena renale ~ porta via il sangue filtrato
 art = arteria renale ~ porta sangue con urea
 kid = rene ~ filtra il sangue e forma l’urina
 ure = uretere ~ porta l’urina alla vescica
 bla = vescica ~ raccoglie l’urina
 uret = uretra ~ fa uscire l’urina
it-nefrone = ca-nephron | Un nefrone del rene
 glo = glomerulo ~ è un gomitolo di capillari dove si filtra il sangue
 bow = capsula di Bowman ~ raccoglie il filtrato
 pct = tubulo prossimale ~ recupera glucosio, sali e gran parte dell’acqua
 loh = ansa di Henle ~ aiuta a concentrare l’urina
 dct = tubulo distale ~ regola i sali
 col = dotto collettore ~ porta l’urina alla pelvi renale
it-cellula-animale = animalcell-lo | Una cellula animale
 cyto = citoplasma ~ riempie la cellula
 mem = membrana ~ delimita la cellula e controlla ciò che passa
 nuc = nucleo ~ custodisce le informazioni ereditarie
it-cellula-vegetale = plantcell-lo | Una cellula vegetale
 wall = parete cellulare ~ dà una forma rigida
 cyto = citoplasma ~ sta attorno al vacuolo
 mem = membrana ~ è appoggiata all’interno della parete
 vac = vacuolo ~ è una grande sacca piena d’acqua
 nuc = nucleo ~ custodisce le informazioni ereditarie
 chl = cloroplasti ~ fanno la fotosintesi
it-cellula = animalcell | Una cellula animale al microscopio elettronico
 cyto = citosol ~ è il mezzo in cui stanno gli organuli
 mem = membrana plasmatica ~ controlla il passaggio delle sostanze
 nuc = nucleo ~ contiene il DNA
 mit = mitocondri ~ fanno la respirazione cellulare
 rib = ribosomi ~ costruiscono le proteine
it-microscopio = ca-scope | Il microscopio ottico
 arm = braccio ~ serve per tenere il microscopio
 eye = oculare ~ è la lente vicina all’occhio
 obj = obiettivi ~ sono le lenti vicine al campione
 foc = vite di messa a fuoco ~ rende nitida l’immagine
 sta = tavolino ~ sostiene il vetrino
 lig = lampada ~ illumina il campione da sotto
it-batterio = bacteria | Un batterio
 flag = flagello ~ lo fa muovere
 wall = parete ~ gli dà la forma
 mem = membrana ~ controlla il passaggio delle sostanze
 dna = DNA circolare ~ sta nel citoplasma, senza nucleo
 plas = plasmide ~ è un piccolo anello di DNA in più
 rib = ribosomi ~ costruiscono le proteine
it-occhio = eye | L’occhio visto dentro
 vit = umor vitreo ~ riempie l’occhio e ne mantiene la forma
 ret = retina ~ ha le cellule sensibili alla luce
 nerve = nervo ottico ~ porta il segnale al cervello
 cor = cornea ~ è lo strato trasparente davanti
 iris = iride ~ regola l’apertura della pupilla
 pup = pupilla ~ è il foro da cui entra la luce
 lens = cristallino ~ mette a fuoco l’immagine
it-orecchio = ear | L’orecchio
 outer = padiglione ~ raccoglie il suono
 canal = condotto uditivo ~ porta il suono all’interno
 drum = timpano ~ è una membrana che vibra
 bones = ossicini ~ trasmettono la vibrazione
 coch = chiocciola ~ trasforma la vibrazione in segnale nervoso
 nerve = nervo acustico ~ porta il segnale al cervello
it-neurone = neuron | Un neurone
 den = dendriti ~ ricevono messaggi da altri neuroni
 ax = assone ~ conduce l’impulso nervoso
 my = guaina mielinica ~ isola l’assone e rende più veloce l’impulso
 body = corpo cellulare ~ contiene il nucleo
 end = terminazioni ~ passano il messaggio alla cellula successiva
it-foglia = leaf | Una foglia in sezione
 cut = cuticola ~ è uno strato di cera che evita di perdere acqua
 up = epidermide superiore ~ lascia passare la luce
 pal = tessuto a palizzata ~ ha più cloroplasti di tutti gli altri strati
 sp = tessuto lacunoso ~ fa circolare i gas
 vein = nervatura ~ porta la linfa grezza e porta via quella elaborata
 gu = cellule di guardia ~ aprono e chiudono il poro
 st = stoma ~ fa entrare l’anidride carbonica
it-fusto = in-dicot | Sezione di un fusto giovane
 epi = epidermide ~ protegge il fusto
 cor = corteccia ~ riempie la zona esterna
 pith = midollo ~ occupa il centro
 phl = floema ~ conduce la linfa elaborata
 cam = cambio ~ si divide e fa ingrossare il fusto
 xyl = xilema ~ conduce la linfa grezza
it-vulcano = volcano | Un vulcano visto dentro
 ash = nube di cenere ~ sale insieme ai gas
 cone = edificio vulcanico ~ è fatto di strati di cenere e lava
 lava = colata ~ scende lungo il pendio
 vent = condotto ~ porta il magma in superficie
 cham = camera magmatica ~ è il serbatoio profondo di magma
 crat = cratere ~ è la bocca del vulcano
it-terra = earth | L’interno della Terra
 crust = crosta ~ è lo strato roccioso più sottile
 man = mantello ~ è lo strato più spesso
 out = nucleo esterno ~ è liquido e ricco di ferro
 in = nucleo interno ~ è solido ed è il più caldo
it-acqua = water | Il ciclo dell’acqua
 sea = mare ~ contiene quasi tutta l’acqua della Terra
 gw = falda ~ si riempie per infiltrazione
 run = scorrimento ~ riporta l’acqua al mare in superficie
 eva = evaporazione ~ porta in aria un vapore che non si vede
 con = condensazione ~ forma le goccioline della nuvola
 pre = precipitazioni ~ cadono come pioggia, neve o grandine
it-carbonio = carbon | Il ciclo del carbonio
 tree = fotosintesi ~ toglie anidride carbonica dall’aria
 cow = respirazione ~ restituisce anidride carbonica
 fac = combustione ~ libera in fretta il carbonio accumulato
 sea = oceano ~ assorbe e rilascia anidride carbonica
 dec = decompositori ~ trasformano la materia organica morta
 coal = combustibili fossili ~ conservano carbonio da milioni di anni
it-atomo = atom | Il modello dell’atomo
 shell = nube elettronica ~ è quasi tutto spazio vuoto
 nuc = nucleo ~ concentra quasi tutta la massa
 pro = protoni ~ hanno carica positiva
 neu = neutroni ~ non hanno carica
 ele = elettroni ~ hanno carica negativa
it-onda = wave | Un’onda
 cr = cresta ~ è il punto più alto
 tr = ventre ~ è il punto più basso
 am = ampiezza ~ è lo spostamento massimo dall’equilibrio
 wl = lunghezza d’onda ~ separa due creste successive
it-suolo = ca-soil | Il profilo del suolo
 lit = lettiera ~ sono foglie cadute da poco
 top = terra con humus ~ è lo strato più fertile
 worm = lombrico ~ rimescola il suolo e ci fa entrare l’aria
 sub = strato chiaro ~ è più compatto e povero di humus
 par = roccia alterata ~ si rompe in blocchi
 bed = roccia madre ~ non è ancora alterata
it-bici = ca-bike | Le macchine di una bicicletta
 whe = ruota ~ gira sul terreno
 bra = leva del freno ~ si stringe con la mano
 sea = sella ~ si regola alla tua altezza
 cha = catena ~ trasmette il moto alla ruota dietro
 rea = pignone ~ è l’ingranaggio della ruota posteriore
 fro = corona ~ è l’ingranaggio grande dei pedali
it-candela = de-kerze | Una candela accesa
 wachs = cera solida ~ non si è ancora sciolta
 fluess = cera liquida ~ sale lungo lo stoppino
 huell = bordo della fiamma ~ riceve più ossigeno ed è il più caldo
 leucht = zona gialla ~ brilla per le particelle di carbonio incandescenti
 dunk = zona scura ~ contiene cera allo stato gassoso
 docht = stoppino ~ assorbe la cera liquida
it-utero = sg-plac | Il feto nell’utero
 ute = utero ~ è un muscolo che diventa sempre più grande
 sac = sacco amniotico ~ avvolge il feto
 flu = liquido amniotico ~ attutisce gli urti
 pla = placenta ~ permette gli scambi tra la madre e il feto
 cord = cordone ombelicale ~ unisce il feto alla placenta
 bab = feto ~ cresce per circa nove mesi
it-femminile = sg-female | L’apparato riproduttore femminile, di fronte
 duct = tuba di Falloppio ~ è dove avviene la fecondazione
 ov = ovaia ~ di solito libera una cellula uovo a ogni ciclo
 ut = utero ~ accoglie l’embrione
 cer = collo dell’utero ~ è la parte stretta in basso
 vag = vagina ~ collega l’utero con l’esterno
it-vasi = sg-vessel | Il sangue vicino alle cellule
 art = arteria ~ porta il sangue dal cuore
 cap = capillari ~ hanno una parete sottilissima per gli scambi
 vein = vena ~ riporta il sangue al cuore
 cell = cellule dell’organo ~ consumano ossigeno
 dif = scambio ~ ossigeno verso la cellula, anidride carbonica verso il sangue
it-villo = sg-villus | Un villo dell’intestino tenue
 epi = parete sottile ~ ha un solo strato di cellule
 mic = microvilli ~ aumentano ancora la superficie
 cap = capillari ~ portano via glucosio e amminoacidi
 lac = vaso linfatico ~ porta via gran parte dei grassi
it-ombra = sg-torch | Come nasce un’ombra
 ray = luce ~ viaggia in linea retta
 scr = schermo ~ riceve l’ombra
 torch = torcia ~ è la sorgente di luce
 obj = oggetto opaco ~ non fa passare la luce
 sh = ombra ~ è la zona dello schermo senza luce
it-eclissi = in-eclipse | Due tipi di eclissi
 sun = Sole ~ è la sorgente di luce
 m1 = Luna nuova ~ passa tra il Sole e la Terra
 um = ombra della Luna ~ tocca solo una piccola parte della Terra
 e = Terra ~ fa un’ombra lunga nello spazio
 m2 = Luna piena ~ attraversa l’ombra della Terra
it-lente = sg-lens | L’immagine di una lente convergente
 ax = asse ottico ~ passa per il centro della lente
 obj = oggetto ~ è più lontano del fuoco
 lens = lente convergente ~ piega i raggi verso l’asse
 ray = raggio parallelo ~ arriva parallelo all’asse ed esce passando per F
 f = fuoco F ~ è dove si incrociano i raggi paralleli
 img = immagine ~ è reale e capovolta
it-eolica = ie-turbine | Una turbina eolica vista dentro
 blade = pale ~ raccolgono l’energia cinetica del vento
 hub = mozzo ~ unisce le pale
 gear = moltiplicatore di giri ~ trasforma una rotazione lenta in una veloce
 shaft = albero ~ trasmette la rotazione
 gen = generatore ~ trasforma energia meccanica in elettrica
 tow = torre ~ tiene il rotore in alto
 cab = cavo ~ porta l’energia elettrica alla rete
it-diga = nz-hydro | Una centrale idroelettrica
 lake = bacino ~ immagazzina energia potenziale
 dam = diga ~ trattiene l’acqua
 pen = condotta forzata ~ porta l’acqua alla turbina
 tur = turbina ~ gira spinta dall’acqua
 gen = generatore ~ trasforma energia meccanica in elettrica
 riv = fiume ~ raccoglie l’acqua a valle
it-distillazione = sg-distil | Distillare l’acqua salata
 flask = pallone ~ contiene la miscela che bolle
 ther = termometro ~ misura la temperatura del vapore
 cond = refrigerante ~ condensa il vapore
 rec = becher ~ raccoglie il distillato
 heat = becco Bunsen ~ scalda la miscela
it-cromato = sg-chroma | Cromatografia di tre inchiostri
 paper = carta ~ lascia salire il liquido
 solv = solvente ~ trascina i coloranti
 start = linea di partenza ~ si traccia a matita
 front = fronte del solvente ~ mostra fin dove è salito il liquido
 one = sostanza pura ~ dà una sola macchia
 mix = miscuglio ~ dà più macchie
it-petrolio = sg-frac | La torre di distillazione del petrolio
 gas = gas ~ escono in cima, come il butano
 pet = benzina ~ bolle a temperatura piuttosto bassa
 ker = cherosene ~ fa volare gli aerei
 die = gasolio ~ condensa a metà torre
 lub = oli lubrificanti ~ sono fatti di molecole lunghe
 bit = bitume ~ resta in fondo e serve per le strade
 cru = petrolio caldo ~ entra nella parte bassa della torre
it-motore = sg-motor | Un motore a corrente continua
 n = polo nord ~ è del magnete fisso, in rosso
 s = polo sud ~ è del magnete fisso, in blu
 coil = spira ~ ruota nel campo magnetico
 com = collettore ~ inverte la corrente ogni mezzo giro
 br = spazzole ~ portano la corrente al collettore
 bat = pila ~ fornisce la tensione
it-trasformatore = sg-trans | Il trasformatore di un caricatore
 core = nucleo di ferro ~ guida il campo magnetico
 pri = primario ~ è l’avvolgimento collegato alla rete, a 230 V
 sec = secondario ~ è l’avvolgimento che alimenta l’apparecchio
 in = ingresso ~ viene dalla presa
 load = apparecchio ~ ha bisogno di una tensione piccola
it-elettromagnete = in-emag | Un elettromagnete
 nail = chiodo di ferro ~ è il nucleo e rinforza il campo
 coil = bobina ~ è un filo isolato avvolto
 clip = graffette ~ restano attaccate finché passa la corrente
 bat = pila ~ fornisce l’energia
 sw = interruttore ~ accende e spegne la calamita
it-dinamometro = sg-spring | Un dinamometro
 spr = molla ~ si allunga con la forza
 ptr = indice ~ segna la misura
 sca = scala ~ è in newton
 hook = gancio ~ serve per appendere l’oggetto
 load = oggetto appeso ~ tira con il suo peso
it-daniell = ca-galv | Una pila Daniell
 zns = solfato di zinco ~ si arricchisce di ioni Zn²⁺
 cus = solfato di rame ~ perde ioni Cu²⁺
 an = elettrodo di zinco ~ è l’anodo: lo zinco si ossida
 cat = elettrodo di rame ~ è il catodo: gli ioni Cu²⁺ si riducono
 sb = ponte salino ~ chiude il circuito con gli ioni
 wir = filo ~ ci passano gli elettroni
it-elettrolisi = sg-cellz | Ramare un cucchiaio con l’elettrolisi
 sol = solfato di rame ~ è l’elettrolita
 an = anodo di rame ~ si consuma a poco a poco
 cat = cucchiaio, catodo ~ si copre di rame
 bat = generatore ~ costringe la reazione ad avvenire
 ion = ioni Cu²⁺ ~ vanno verso il polo negativo
it-rutherford = nz-foil | L’esperimento di Rutherford
 src = sorgente radioattiva ~ emette particelle alfa
 foil = lamina d’oro ~ è sottilissima
 st = traiettorie dritte ~ mostrano che l’atomo è quasi vuoto
 small = traiettorie un po’ deviate ~ passano vicino a un nucleo
 back = particelle che rimbalzano ~ arrivano quasi dritte contro un nucleo
 scr = schermo fluorescente ~ si illumina dove arriva una particella
it-serra = ca-green | L’effetto serra
 gas = gas serra ~ sono soprattutto vapore acqueo e anidride carbonica
 land = superficie terrestre ~ si scalda con il Sole
 ice = ghiaccio e neve ~ riflettono molta luce
 sun = luce del Sole ~ attraversa in gran parte l’aria
 ir = radiazione infrarossa ~ è emessa dal suolo caldo
 back = radiazione rimandata ~ scalda di nuovo il suolo
 out = radiazione verso lo spazio ~ porta via energia
it-mitosi = ca-mitosis | Quattro fasi della mitosi
 pro = profase ~ i cromosomi si condensano
 met = metafase ~ i cromosomi si allineano all’equatore
 ana = anafase ~ i cromatidi si separano verso i poli
 tel = telofase ~ si formano di nuovo due nuclei
it-mito-cloro = ca-energy | Mitocondrio e cloroplasto
 mout = membrana esterna ~ avvolge il mitocondrio
 min = membrana interna ~ forma le creste e porta la catena respiratoria
 mat = matrice ~ è dove avviene il ciclo di Krebs
 cout = involucro ~ circonda il cloroplasto
 str = stroma ~ è dove avviene il ciclo di Calvin
 gra = tilacoidi ~ catturano la luce con la clorofilla
it-anticorpo = in-antib | Un anticorpo
 hvy = catena pesante ~ è quella lunga; ce ne sono due uguali
 lgt = catena leggera ~ è quella corta
 bind = sito di legame ~ si adatta a un solo antigene
 ss = ponte disolfuro ~ tiene unite le catene
 ag = antigene ~ è portato dall’agente infettivo
it-operone = in-lacop | L’operone lac di E. coli
 i = gene regolatore ~ codifica il repressore
 p = promotore ~ è dove si lega la RNA polimerasi
 o = operatore ~ è dove si lega il repressore
 rep = repressore ~ blocca il passaggio se manca il lattosio
 z = gene lacZ ~ codifica la β-galattosidasi
 y = gene lacY ~ codifica la permeasi
 a = gene lacA ~ codifica la transacetilasi
it-young = in-ydse | L’esperimento di Young
 src = sorgente ~ illumina le due fenditure in modo coerente
 two = due fenditure ~ si comportano come due sorgenti
 wav = onde sovrapposte ~ si rinforzano o si annullano
 scr = schermo ~ mostra le frange
 br = frangia chiara ~ la differenza di cammino è k · λ
 dk = frangia scura ~ la differenza di cammino è (k + ½) · λ
it-subduzione = nz-slab | Una zona di subduzione
 sea = oceano ~ copre la fossa
 pac = placca che sprofonda ~ è fredda e densa
 aus = placca sovrastante ~ resta in alto
 melt = fusione parziale ~ è provocata dall’acqua liberata
 mag = magma ~ sale perché è meno denso
 vol = vulcano ~ in queste zone è spesso esplosivo
 lock = zona bloccata ~ accumula l’energia dei grandi terremoti
it-fiume = in-river | Dalla sorgente alla foce
 gla = ghiacciaio ~ leviga la roccia e trascina massi
 src = torrente ~ scava e porta via ciottoli
 tri = affluente ~ si getta nel fiume principale
 pla = fiume di pianura ~ va piano e deposita sabbia
 del = delta ~ si forma con i sedimenti, come quello del Po
 sea = mare ~ riceve i granelli più fini
it-sisma = ph-lindol | Un terremoto visto in sezione
 fault = faglia ~ è la frattura lungo cui si muovono i blocchi
 foc = ipocentro ~ è il punto in cui comincia la rottura
 epi = epicentro ~ è in superficie, proprio sopra
 wave = onde sismiche ~ portano l’energia in tutte le direzioni
 house = edificio ~ subisce la scossa
it-idraulica = ca-lift | Un sollevatore idraulico
 fl = liquido ~ trasmette la pressione in tutti i punti
 sp = pistone piccolo ~ si spinge con poca forza
 fo = forza piccola ~ la esercita una persona
 bp = pistone grande ~ riceve una forza maggiore
 car = automobile ~ sale lentamente
it-potabile = ca-treat | Dal lago al rubinetto
 int = presa ~ preleva l’acqua dal lago
 coa = coagulazione ~ riunisce lo sporco fine in fiocchi
 set = decantazione ~ fa cadere i fiocchi sul fondo
 fil = filtrazione ~ fa passare l’acqua nella sabbia
 dis = disinfezione ~ elimina i microrganismi
 tap = rubinetto ~ dà acqua potabile
it-compost = in-compost | Una compostiera vista dentro
 cov = copertura di foglie ~ trattiene l’umidità
 kit = scarti di cucina ~ sono umidi e ricchi di nutrienti
 dry = scarti secchi ~ lasciano passare l’aria
 wor = lombrichi ~ sminuzzano la materia
 com = compost ~ è il concime scuro già pronto
it-camera-oscura = in-pinhole | Una camera oscura
 can = oggetto ~ emette o riflette la luce
 ray = raggi ~ viaggiano in linea retta
 box = scatola ~ non fa entrare altra luce
 hole = foro ~ lascia passare un raggio da ogni punto
 img = immagine ~ è capovolta
it-termica = za-power | Dalla centrale termoelettrica alla presa
 coal = combustibile ~ contiene energia chimica
 boil = caldaia ~ trasforma l’acqua in vapore
 turb = turbina ~ gira con il vapore
 gen = generatore ~ trasforma energia meccanica in elettrica
 pyl = linea ad alta tensione ~ trasporta l’energia
 tow = torre di raffreddamento ~ raffredda l’acqua
it-ciclone = in-cyclone | Un ciclone tropicale visto dall’alto
 band = bande di pioggia ~ ruotano intorno al centro
 wall = parete dell’occhio ~ ha i venti più forti
 eye = occhio ~ è la zona centrale calma
 coast = costa ~ riceve vento, pioggia e onde
it-brezza = in-breeze | La brezza in spiaggia, di giorno
 land = sabbia ~ si scalda in fretta
 sea = mare ~ si scalda lentamente
 up = aria calda ~ sale perché è meno densa
 bre = brezza ~ soffia dal mare verso la terra
 top = aria di ritorno ~ si raffredda e scende sul mare
it-sensi = fr-sens | Gli organi di senso
 peau = pelle ~ sente il caldo, il freddo, il liscio e il ruvido
 yeux = occhi ~ servono per vedere
 nez = naso ~ serve per annusare
 langue = lingua ~ riconosce dolce, salato, acido e amaro
 oreilles = orecchie ~ servono per ascoltare
 chev = capelli ~ non sentono niente: si tagliano senza dolore
it-bilancia = fr-roberval | La bilancia a due piatti
 plat1 = piatto dell’oggetto ~ regge ciò che vogliamo misurare
 obj = mela ~ è l’oggetto di cui cerchiamo la massa
 plat2 = piatto dei pesi ~ regge i pesi campione
 mas = pesi campione ~ hanno una massa conosciuta
 fle = giogo ~ si inclina dalla parte più pesante
 aig = ago ~ sta al centro se le masse sono uguali
 soc = base ~ appoggia bene sul tavolo
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, BR, STEEL, GLASS = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd", "#e8f3f8"
_fir = lambda x, y, s: "<g transform='translate(%s %s) scale(%s)'>%s</g>" % (x, y, s, R(-3, 18, 6, 10, BR, 1.4) + P("M-14,18L0,-16L14,18Z", "#3f7a4a", 1.6))
PIC["it-alpi"] = ("Le fasce di vegetazione delle Alpi", R(0, 0, 360, 240, SKY, 0), [
 ("campi", "vigneti e frutteti", "occupano il fondovalle", P("M10,232L46,194H314L350,232Z", "#b9cf7a"), 180, 214),
 ("lati", "boschi di latifoglie", "perdono le foglie in inverno: castagni, querce, faggi", P("M46,194L84,152H276L314,194Z", "#7fae5a"), 180, 174),
 ("coni", "boschi di conifere", "sono abeti e larici, che reggono la neve", P("M84,152L120,110H240L276,152Z", "#3f7a4a") + "".join(_fir(x, 130, .8) for x in (108, 252)), 180, 132),
 ("prat", "praterie alpine", "hanno piante basse, come la stella alpina", P("M120,110L148,76H212L240,110Z", "#a9c46a"), 180, 94),
 ("nevi", "nevi perenni", "coprono la cima, dove non cresce quasi niente", P("M148,76L172,40L182,50L192,36L212,76Z", "#ffffff"), 250, 52)])
PIC["it-geotermia"] = ("La centrale geotermica di Larderello", R(0, 0, 360, 110, SKY, 0) + R(0, 110, 360, 130, "#c9a57a", 0) + R(0, 198, 360, 42, "#e0713a", 0), [
 ("cal", "rocce calde", "sono scaldate dal magma in profondità", P("M0,204H360V240H0Z", "#d9582e") + HIT(300, 222, 44, 14), 300, 222),
 ("ser", "serbatoio", "è roccia porosa piena di acqua e vapore", P("M50,172Q120,150 190,168T330,170V196H50Z", "#7fb8e6"), 250, 184),
 ("poz", "pozzo", "fa salire il vapore dal sottosuolo", R(84, 84, 14, 92, "#8d979e") + P("M91,168V96", "none", 3, "#fff"), 128, 140),
 ("tur", "turbina", "gira spinta dal vapore", P("M98,92H148", "none", 6, "#8d979e") + P("M148,72L196,60V110H148Z", "#a8b4bd"), 172, 48),
 ("gen", "generatore", "trasforma il movimento in energia elettrica", R(200, 72, 46, 38, "#f0b429", 2.4, 5), 212, 128),
 ("tor", "torre di raffreddamento", "condensa e raffredda il vapore usato", P("M284,110Q296,70 288,40H332Q324,70 336,110Z", "#dfe4e8") + "".join(E(x, y, 14, 9, "#fff", 1.4, "#9fb4c4") for x, y in ((302, 26), (320, 18), (336, 28))), 282, 146)])
PIC["it-torricelli"] = ("Il barometro di Torricelli (1643)", R(0, 0, 360, 240, "#f6f3ea", 0), [
 ("vas", "vaschetta", "contiene altro mercurio", P("M80,176V224H280V176", GLASS, 3) + P("M82,192H278V222H82Z", "#a8b4bd", 0), 120, 212),
 ("col", "colonna di mercurio", "è alta circa 76 cm al livello del mare", R(170, 66, 20, 138, "#8d979e", 0), 254, 128),
 ("vuo", "vuoto", "sta in cima al tubo: lì non c’è aria", P("M170,66V34Q170,20 180,20Q190,20 190,34V66Z", "#ffffff"), 224, 40),
 ("tub", "tubo di vetro", "è chiuso in alto e capovolto", P("M168,204V34Q168,17 180,17Q192,17 192,34V204", "none", 3, "#5aa0d6") + HIT(160, 92, 8, 24), 118, 92),
 ("pre", "aria", "spinge con la sua pressione sul mercurio e tiene su la colonna", "".join(P("M%d,146V184M%d,176l7,9l7,-9" % (x, x - 7), "none", 4, "#e2572f") for x in (104, 136, 224, 256)) + HIT(116, 160, 30, 20) + HIT(240, 160, 30, 20), 312, 160)])
_disk = lambda y, c: E(180, y, 46, 9, c, 2)
PIC["it-volta"] = ("La pila di Volta (1800)", R(0, 0, 360, 240, "#f6f3ea", 0) + P("M96,226H264", "none", 6, BR), [
 ("ram", "dischi di rame", "sono il polo positivo di ogni elemento", "".join(_disk(y, "#d98a4a") for y in (204, 156, 108)) + HIT(150, 204, 18, 8), 74, 204),
 ("pan", "panno salato", "è bagnato di acqua salata e fa passare gli ioni tra i due metalli", "".join(_disk(y, "#7fb8e6") for y in (188, 140, 92)) + HIT(180, 140, 40, 8), 282, 142),
 ("zin", "dischi di zinco", "si ossidano e cedono elettroni", "".join(_disk(y, "#c9ced2") for y in (172, 124, 76)) + HIT(150, 76, 18, 8), 76, 76),
 ("ast", "aste di legno", "tengono in piedi la colonna", P("M128,226V44M232,226V44", "none", 6, BR), 292, 48),
 ("fil", "fili", "collegano le due estremità: passa corrente", P("M226,76Q330,80 330,140T226,204", "none", 3.4, "#e2572f"), 336, 206)])
PIC["it-galileo"] = ("Il piano inclinato di Galileo", R(0, 0, 360, 240, "#f6f3ea", 0) + P("M0,222H360", "none", 3, BR), [
 ("pia", "piano inclinato", "rallenta la caduta, così si può misurare", P("M30,70L330,206V222H30Z", "#d9b98a"), 78, 170),
 ("sfe", "sfera", "accelera mentre scende", E(44, 63, 13, 13, "#8d979e"), 34, 38),
 ("cam", "campanelli", "suonano a intervalli di tempo uguali", "".join(P("M%d,%dV%dM%d,%dq0,-14 9,-14q9,0 9,14Z" % (x, y, y - 46, x - 9, y - 32), "#f0b429", 2.4) for x, y in ((74, 88), (118, 108), (192, 141), (296, 188))) + HIT(192, 104, 14, 18), 214, 66),
 ("dis", "distanze 1, 4, 9", "crescono come il quadrato del tempo", P("M44,196L74,196M44,190V202M74,190V202M118,190V202M192,190V202M44,196H192", "none", 2.6, "#e2572f") + HIT(130, 196, 60, 10), 226, 212),
 ("orl", "orologio ad acqua", "misura il tempo pesando l’acqua uscita", P("M306,60H346V104H306Z", GLASS) + P("M308,76H344V102H308Z", "#7fb8e6", 0) + P("M326,104V124", "none", 3, "#5aa0d6") + P("M314,126H338V146H314Z", GLASS), 306, 42)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("it-eclissi", e=(176, 224), m2=(304, 216))
_at("it-potabile", fil=(208, 62), dis=(296, 62))
_at("it-circuito", sw=(306, 100))
_at("it-cuore", lv=(296, 212))
_at("it-bilancia", plat1=(62, 122), plat2=(296, 122))
_at("it-suolo", top=(290, 86))
_at("it-foglia", up=(76, 42))
_at("it-daniell", an=(58, 62), cat=(300, 62))
_at("it-rutherford", scr=(286, 20))
_at("it-operone", i=(54, 178), o=(170, 178))
_at("it-onda", cr=(38, 28), wl=(136, 14))
WEB = {
 "it-prato": (["Erba@grass; Trifoglio", "Lepre@rabbit; Cavalletta; Arvicola@mouse", "Lucertola", "Volpe@fox; Poiana@bird"], "Erba>Lepre Erba>Cavalletta Trifoglio>Lepre Trifoglio>Arvicola Cavalletta>Lucertola Lepre>Volpe Arvicola>Volpe Arvicola>Poiana Lucertola>Poiana"),
 "it-appennino": (["Faggio@tree; Erba@grass", "Ghiro@mouse; Cinghiale; Capriolo", "Gufo@owl; Lupo"], "Faggio>Ghiro Faggio>Cinghiale Erba>Capriolo Ghiro>Gufo Cinghiale>Lupo Capriolo>Lupo"),
 "it-mare": (["Fitoplancton@plankton; Posidonia@kelp", "Zooplancton@shrimp; Riccio di mare", "Acciuga@fish; Sarago@fish", "Tonno@fish; Delfino@whale"], "Fitoplancton>Zooplancton Posidonia>Ricciodimare Zooplancton>Acciuga Ricciodimare>Sarago Acciuga>Tonno Acciuga>Delfino Sarago>Delfino"),
}
import pics_sci
C = """heating | tempo → | temperatura | Scaldiamo del ghiaccio senza smettere. Metti la pallina dove il ghiaccio <b>fonde</b>. ~ Mentre fonde, la temperatura resta a 0 °C: è il primo tratto piatto. | Scaldiamo del ghiaccio senza smettere. Metti la pallina dove l’acqua <b>bolle</b>. ~ Mentre bolle, la temperatura resta a 100 °C: è il secondo tratto piatto. | Scaldiamo del ghiaccio senza smettere. Metti la pallina dove c’è solo <b>acqua liquida</b>. ~ Tra i due tratti piatti tutto è liquido e la temperatura sale.
cooling | tempo → | temperatura | La cera liquida si raffredda. Metti la pallina dove <b>solidifica</b>. ~ Mentre solidifica la temperatura non cambia: il tratto è piatto. | La cera liquida si raffredda. Metti la pallina dove <b>tutto è solido</b>. ~ Dopo il tratto piatto la cera è solida e continua a raffreddarsi.
logistic | tempo → | numero di individui | Metti la pallina dove la popolazione <b>cresce più in fretta</b>. ~ Verso metà la curva è più ripida: molti si riproducono e c’è ancora cibo. | Metti la pallina dove la popolazione arriva alla <b>capacità portante</b>. ~ La curva si appiattisce: le morti sono quasi quante le nascite.
exo | avanzamento → | energia | Metti la pallina sui <b>reagenti</b>. ~ I reagenti sono a sinistra, all’inizio. | Metti la pallina nel punto più alto, dove si supera l’<b>energia di attivazione</b>. ~ La salita dai reagenti alla cima è l’energia di attivazione. | Metti la pallina sui <b>prodotti</b>. ~ I prodotti stanno più in basso dei reagenti: si libera energia, la reazione è esotermica.
endo | avanzamento → | energia | Metti la pallina sui <b>prodotti</b>. ~ I prodotti stanno più in alto dei reagenti: la reazione è endotermica. | Metti la pallina in <b>cima</b> alla barriera di energia. ~ La salita fino alla cima è l’energia di attivazione.
enzyme | temperatura (°C) | attività dell’enzima | Metti la pallina sulla <b>temperatura ottimale</b> di questo enzima umano. ~ L’enzima lavora meglio vicino alla temperatura del corpo. | Metti la pallina dove l’enzima è <b>denaturato</b>. ~ Con molto calore il sito attivo perde la sua forma e il substrato non si adatta più. | Metti la pallina dove l’enzima è lento per il <b>freddo</b>. ~ Con il freddo enzimi e substrati si urtano meno. L’enzima non è rovinato.
lightrate | intensità della luce → | fotosintesi | Metti la pallina dove la <b>luce</b> è il fattore limitante. ~ Qui più luce dà più fotosintesi. | Metti la pallina dove è <b>un altro fattore</b> a limitare la fotosintesi. ~ Più luce non cambia niente. Mancano CO₂ o temperatura.
predprey | tempo → | numero di individui | In blu le prede, in rosso i predatori. Sulla curva blu metti la pallina dove ci sono <b>più prede</b>. ~ Poco dopo anche la curva rossa arriva al massimo. | In blu le prede, in rosso i predatori. Sulla curva blu metti la pallina dove ci sono <b>meno prede</b>. ~ Poco dopo ai predatori manca il cibo.
equil | tempo → | concentrazione | In blu un reagente, in rosso un prodotto. Metti la pallina dove c’è già <b>equilibrio</b>. ~ Le due curve sono orizzontali: la reazione diretta e quella inversa hanno la stessa velocità. | In blu un reagente, in rosso un prodotto. Metti la pallina dove la reazione diretta è <b>più veloce</b>. ~ All’inizio c’è più reagente: la curva è più ripida.
rate | tempo → | volume di gas | Metti la pallina dove la reazione è <b>più veloce</b>. ~ All’inizio la curva è più ripida: c’è ancora molto reagente. | Metti la pallina dove la reazione è <b>finita</b>. ~ La curva è orizzontale: il reagente limitante è terminato.
terminal | tempo → | velocità | Una paracadutista si lancia. Metti la pallina dove cade per la prima volta a <b>velocità costante</b>. ~ La resistenza dell’aria fa equilibrio al peso. | Una paracadutista si lancia. Metti la pallina dove <b>si apre il paracadute</b>. ~ La velocità crolla perché aumenta molto la resistenza dell’aria.
action | tempo (ms) | potenziale (mV) | Metti la pallina sul <b>potenziale di riposo</b>. ~ La membrana è a circa −70 mV. | Metti la pallina dove <b>entrano</b> gli ioni sodio (depolarizzazione). ~ Si aprono i canali del sodio e il potenziale sale molto in fretta. | Metti la pallina dove <b>escono</b> gli ioni potassio (ripolarizzazione). ~ Si aprono i canali del potassio e il potenziale scende.
glucose | tempo → | glucosio nel sangue | Una persona mangia. Metti la pallina dove serve <b>più insulina</b>. ~ Dopo il pasto il glucosio è al massimo. L’insulina lo fa scendere. | Una persona mangia. Metti la pallina dove <b>torna il valore normale</b>. ~ La regolazione riporta il glucosio al valore di partenza.
keeling | anno | CO₂ nell’aria (ppm) | Metti la pallina dove la CO₂ arriva per la prima volta a circa <b>400 ppm</b>. ~ A Mauna Loa si sono misurate circa 400 ppm verso il 2014-2015. | Metti la pallina dove c’erano circa <b>350 ppm</b>. ~ Era la fine degli anni Ottanta. Nel 1960 erano circa 317.
bind | numero di nucleoni → | energia di legame per nucleone | Metti la pallina sui nuclei <b>più stabili</b>. ~ Il massimo è vicino al ferro. | Metti la pallina sui nuclei che liberano energia per <b>fusione</b>. ~ I nuclei leggerissimi salgono lungo il tratto ripido quando si uniscono. | Metti la pallina sui nuclei che liberano energia per <b>fissione</b>. ~ I nuclei molto pesanti danno nuclei medi, più stabili.
titr | volume di soda aggiunta → | pH | Si titola acido cloridrico con soda. Metti la pallina sul <b>punto equivalente</b>. ~ A metà del salto di pH acido e base sono nella proporzione giusta. Qui il pH è 7. | Si titola acido cloridrico con soda. Metti la pallina dove <b>c’è ancora molto acido</b>. ~ Prima del salto di pH l’acido è in eccesso."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["it-" + n] = c
