# -*- coding: utf-8 -*-
"""Nederland (kerndoelen mens en natuur, natuur en techniek; examenprogramma's biologie, natuurkunde, scheikunde): drawings that other countries use too, with the words of Dutch schoolbooks,
own drawings (a polder with its pumping station, the dunes with their fresh water, the Wadden flats at low tide, a drainage mill, a tulip bulb, a greenhouse in the Westland, Van Leeuwenhoek's microscope,
Huygens' pendulum clock, a marl quarry in Limburg, an insulated house with a heat pump, the Maeslant barrier, a starling's nest box) and Dutch curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ in de lucht", "solar eclipse": "zonsverduistering", "lunar eclipse": "maansverduistering", "right side": "rechterkant", "left side": "linkerkant"}
T = """nl-zintuig = fr-sens | Onze zintuigen
 peau = huid ~ voelt warm, koud, druk en pijn
 yeux = ogen ~ vangen licht op
 nez = neus ~ ruikt geuren
 langue = tong ~ proeft zoet, zuur, zout en bitter
 oreilles = oren ~ vangen geluid op
 chev = haar ~ voelt zelf niets, knippen doet geen pijn
nl-plant = plant | Een bloeiende plant
 root = wortels ~ halen water uit de grond en houden de plant vast
 stem = stengel ~ brengt het water omhoog
 leaf = blad ~ vangt licht en maakt voedsel
 flower = bloem ~ hieruit komen de zaden
nl-insect = insect | Een insect
 ant = voelspriet ~ ruikt en tast
 leg = zes poten ~ drie aan elke kant
 abd = achterlijf ~ is het achterste deel
 tho = borststuk ~ hieraan zitten poten en vleugels
 head = kop ~ draagt ogen en monddelen
 wing = vleugel ~ om te vliegen
nl-vogel = bird | Een vogel
 tail = staart ~ helpt sturen en remmen
 leg = poot ~ grijpt de tak vast
 bod = veren ~ houden het lijf warm en droog
 wing = vleugel ~ duwt de lucht weg
 head = kop ~ draagt de ogen
 beak = snavel ~ de vorm past bij wat de vogel eet
nl-vis = fish | Een vis
 tail = staartvin ~ duwt de vis vooruit
 dor = rugvin ~ voorkomt omrollen
 bod = schubben ~ bedekken het lijf
 gill = kieuwen ~ halen zuurstof uit het water
 eye = oog ~ heeft geen ooglid
 mo = bek ~ hier gaan water en voedsel naar binnen
nl-tand = tooth | Doorsnede van een kies
 en = glazuur ~ is de harde witte buitenlaag
 den = tandbeen ~ zit onder het glazuur en is zachter
 pulp = tandholte ~ hier lopen zenuwen en bloedvaten
 gum = tandvlees ~ sluit om de wortel heen
nl-boon = seed | Een opengemaakte bruine boon
 coat = zaadhuid ~ beschermt de binnenkant
 food = zaadlob ~ is de voedselvoorraad voor de kiem
 shoot = pluimpje ~ groeit naar het licht
 root = worteltje ~ komt bij het kiemen als eerste naar buiten
nl-bodem = ca-soil | Een doorsnede van de bosbodem
 lit = strooisel ~ gevallen blad dat nog niet verteerd is
 top = humuslaag ~ is donker en vruchtbaar
 worm = regenworm ~ mengt de grond en laat er lucht in
 sub = ondergrond ~ is lichter van kleur en vaster
 par = verweerd gesteente ~ valt in brokken uiteen
 bed = vast gesteente ~ is nog niet verbrokkeld
nl-aarde = earth | De lagen van de aarde
 crust = aardkorst ~ is de dunste laag, hier wonen wij op
 man = mantel ~ is de dikste laag
 out = buitenkern ~ is vloeibaar en bestaat vooral uit ijzer
 in = binnenkern ~ is vast en het heetst
nl-kring = sg-circuit | Een eenvoudige stroomkring
 wire = draad ~ geleidt de stroom
 bulb = lampje ~ geeft licht als er stroom loopt
 sw = schakelaar ~ opent en sluit de kring
 bat = batterij ~ levert de energie
nl-symbool = symbols | Symbolen in een schakelschema
 cell = batterij ~ een lange en een korte streep
 batt = meer batterijen ~ achter elkaar geplaatst
 lamp = lampje ~ een rondje met een kruis
 so = open schakelaar ~ onderbreekt de kring
 motor = motor ~ zet elektrische energie om in beweging
 buz = zoemer ~ maakt geluid
nl-symbool2 = symbols2 | Symbolen van onderdelen en meters
 res = weerstand ~ beperkt de stroom
 am = ampèremeter ~ staat in serie
 vm = voltmeter ~ staat parallel
 vr = regelbare weerstand ~ stel je met de hand in
 ldr = LDR ~ weerstand daalt als er meer licht op valt
 di = diode ~ laat stroom in één richting door
nl-skelet = skeleton | Het skelet
 skull = schedel ~ beschermt de hersenen
 spine = wervelkolom ~ houdt je rechtop en beschermt het ruggenmerg
 ribs = ribben ~ beschermen hart en longen
 arm = opperarmbeen ~ zit tussen schouder en elleboog
 pel = bekken ~ verbindt romp en benen
 fem = dijbeen ~ is het langste bot
 shin = scheenbeen ~ zit voor in het onderbeen
nl-diercel = animalcell-lo | Een dierlijke cel
 cyto = cytoplasma ~ vult de cel
 mem = celmembraan ~ regelt wat erin en eruit gaat
 nuc = celkern ~ bevat het DNA
nl-plantcel = plantcell-lo | Een plantencel
 wall = celwand ~ geeft stevigheid
 cyto = cytoplasma ~ hierin liggen de celonderdelen
 mem = celmembraan ~ ligt tegen de binnenkant van de wand
 vac = vacuole ~ is een grote blaas met vocht
 nuc = celkern ~ bevat het DNA
 chl = bladgroenkorrel ~ hier vindt fotosynthese plaats
nl-cel = animalcell | Een dierlijke cel onder de elektronenmicroscoop
 cyto = grondplasma ~ hier verlopen veel reacties
 mem = celmembraan ~ is selectief doorlaatbaar
 nuc = celkern ~ hier vindt transcriptie plaats
 mit = mitochondrium ~ levert ATP met zuurstof
 rib = ribosoom ~ hier vindt translatie plaats
nl-bacterie = bacteria | Een bacterie
 flag = zweephaar ~ om te bewegen
 wall = celwand ~ geeft vorm en bescherming
 mem = celmembraan ~ regelt transport
 dna = kringvormig DNA ~ ligt los, er is geen celkern
 plas = plasmide ~ is een extra klein DNA-ringetje
 rib = ribosoom ~ maakt eiwitten
nl-microscoop = ca-scope | Een lichtmicroscoop
 arm = statief ~ pak je vast bij het dragen
 eye = oculair ~ is de lens bij je oog
 obj = objectief ~ is de lens bij het preparaat
 foc = scherpstelknop ~ maakt het beeld scherp
 sta = tafel ~ hierop ligt het preparaat
 lig = lampje ~ schijnt van onder door het preparaat
nl-verduistering = in-eclipse | Twee verduisteringen
 sun = zon ~ is de lichtbron
 m1 = nieuwe maan ~ staat tussen zon en aarde
 um = schaduw van de maan ~ valt op een klein stuk aarde
 e = aarde ~ heeft een lange schaduw achter zich
 m2 = volle maan ~ gaat door de schaduw van de aarde
nl-bloem = flower | De onderdelen van een bloem
 sepal = kelkblad ~ beschermt de knop
 petal = kroonblad ~ lokt insecten
 fil = helmdraad ~ draagt de helmknop
 anther = helmknop ~ maakt stuifmeel
 ovary = vruchtbeginsel ~ groeit uit tot vrucht
 ovule = zaadbeginsel ~ wordt na bevruchting een zaad
 style = stijl ~ verbindt stempel en vruchtbeginsel
 stigma = stempel ~ vangt stuifmeel op
nl-vrouw = sg-female | De voortplantingsorganen van de vrouw
 duct = eileider ~ hier vindt de bevruchting plaats
 ov = eierstok ~ laat eicellen rijpen
 ut = baarmoeder ~ hier groeit de baby
 cer = baarmoederhals ~ is het smalle onderste deel
 vag = vagina ~ verbindt de baarmoeder met buiten
nl-baby = sg-plac | Een baby in de baarmoeder
 ute = baarmoeder ~ is een spier die meegroeit
 sac = vruchtvliezen ~ vormen een zak om de baby
 flu = vruchtwater ~ vangt stoten op
 pla = placenta ~ hier gaan zuurstof en voedsel over
 cord = navelstreng ~ verbindt baby en placenta
 bab = foetus ~ groeit ongeveer negen maanden
nl-hersenen = id-otak | Delen van de hersenen
 bes = grote hersenen ~ hier denk je en neem je bewust waar
 kec = kleine hersenen ~ regelen evenwicht en coördinatie
 bat = hersenstam ~ regelt ademhaling en hartslag
 sum = ruggenmerg ~ geleidt impulsen en schakelt reflexen
nl-neuron = neuron | Een zenuwcel
 den = dendriet ~ vangt signalen op
 ax = axon ~ geleidt de impuls van het cellichaam af
 my = myelineschede ~ maakt de impulsgeleiding sneller
 body = cellichaam ~ bevat de celkern
 end = axoneinde ~ geeft neurotransmitter af
nl-oog = eye | Doorsnede van het oog
 vit = glasachtig lichaam ~ houdt het oog bol
 ret = netvlies ~ bevat staafjes en kegeltjes
 nerve = oogzenuw ~ geleidt impulsen naar de hersenen
 cor = hoornvlies ~ breekt het licht als eerste
 iris = iris ~ regelt hoe groot de pupil is
 pup = pupil ~ is de opening voor het licht
 lens = ooglens ~ stelt scherp op het netvlies
nl-oor = ear | Doorsnede van het oor
 outer = oorschelp ~ vangt geluid op
 canal = gehoorgang ~ leidt geluid naar binnen
 drum = trommelvlies ~ gaat trillen door geluid
 bones = gehoorbeentjes ~ geven de trilling versterkt door
 coch = slakkenhuis ~ zet trillingen om in impulsen
 nerve = gehoorzenuw ~ geleidt impulsen naar de hersenen
nl-vertering = digest | Het verteringsstelsel
 mouth = mond ~ kauwt en mengt met speeksel
 oes = slokdarm ~ duwt het voedsel naar de maag
 liver = lever ~ maakt gal, er gaat geen voedsel door
 stom = maag ~ kneedt en maakt het zuur
 large = dikke darm ~ haalt water terug
 small = dunne darm ~ hier gaan voedingsstoffen het bloed in
 rect = endeldarm ~ bewaart de ontlasting
nl-hart = heart | Doorsnede van het hart
 vc = bovenste holle ader ~ brengt bloed uit het lichaam
 ao = aorta ~ brengt zuurstofrijk bloed naar het lichaam
 pa = longslagader ~ brengt zuurstofarm bloed naar de longen
 ra = rechterboezem ~ ontvangt bloed uit het lichaam
 la = linkerboezem ~ ontvangt bloed uit de longen
 rv = rechterkamer ~ pompt bloed naar de longen
 lv = linkerkamer ~ heeft de dikste wand
nl-longen = lungs | Het ademhalingsstelsel
 nose = neusholte ~ verwarmt en zuivert de lucht
 dia = middenrif ~ wordt vlak bij het inademen
 lung = long ~ vult zich met lucht
 trach = luchtpijp ~ blijft open door kraakbeenringen
 bron = bronchie ~ vertakt zich in de long
 alv = longblaasje ~ hier gaat zuurstof het bloed in
nl-nieren = sg-urin | Nieren en blaas
 ven = nierader ~ voert gezuiverd bloed af
 art = nierslagader ~ voert bloed met ureum aan
 kid = nier ~ filtert het bloed
 ure = urineleider ~ brengt urine naar de blaas
 bla = blaas ~ bewaart de urine
 uret = urinebuis ~ voert de urine naar buiten
nl-nefron = ca-nephron | Een nefron in de nier
 glo = glomerulus ~ is een kluwen haarvaten, hier wordt gefilterd
 bow = kapsel van Bowman ~ vangt de voorurine op
 pct = eerste gekronkeld buisje ~ neemt alle glucose terug
 loh = lis van Henle ~ maakt het niermerg zout
 dct = tweede gekronkeld buisje ~ regelt zouten en pH
 col = verzamelbuisje ~ ADH laat hier meer water terug
nl-haarvat = sg-vessel | Bloedvaten bij de cellen
 art = slagader ~ voert bloed van het hart af
 cap = haarvat ~ heeft een wand van één cellaag
 vein = ader ~ voert bloed naar het hart terug
 cell = lichaamscel ~ verbruikt zuurstof
 dif = uitwisseling ~ zuurstof eruit, koolstofdioxide erin
nl-darmvlok = sg-villus | Een darmvlok in de dunne darm
 epi = dunne wand ~ is één cellaag dik
 mic = microvilli ~ maken het oppervlak nog groter
 cap = haarvaten ~ nemen glucose en aminozuren op
 lac = lymfevat ~ neemt vetten op
nl-atoom = atom | Een atoom
 shell = elektronenwolk ~ vult bijna de hele ruimte
 nuc = kern ~ bevat bijna alle massa
 pro = proton ~ is positief geladen
 neu = neutron ~ heeft geen lading
 ele = elektron ~ is negatief geladen
nl-destillatie = sg-distil | Destilleren van zout water
 flask = kolf ~ bevat het kokende mengsel
 ther = thermometer ~ meet de temperatuur van de damp
 cond = koeler ~ laat de damp condenseren
 rec = opvangglas ~ hierin komt het destillaat
 heat = warmtebron ~ brengt het mengsel aan de kook
nl-chroma = sg-chroma | Papierchromatografie van inkt
 paper = papier ~ de vloeistof kruipt hierin omhoog
 solv = loopvloeistof ~ neemt kleurstoffen mee
 start = startlijn ~ teken je met potlood
 front = vloeistoffront ~ is het hoogste punt van de vloeistof
 one = één kleurstof ~ geeft één vlek
 mix = mengsel ~ geeft meer vlekken
nl-lens = sg-lens | Beeldvorming bij een bolle lens
 ax = hoofdas ~ loopt door het midden van de lens
 obj = voorwerp ~ staat verder weg dan het brandpunt
 lens = bolle lens ~ buigt lichtstralen naar elkaar toe
 ray = evenwijdige straal ~ gaat na de lens door het brandpunt
 f = brandpunt F ~ hier komen evenwijdige stralen samen
 img = beeld ~ staat op zijn kop
nl-schaduw = sg-torch | Zo ontstaat een schaduw
 ray = lichtstraal ~ gaat rechtdoor
 scr = scherm ~ hierop zie je de schaduw
 torch = zaklamp ~ is de lichtbron
 obj = voorwerp ~ laat geen licht door
 sh = schaduw ~ hier komt geen licht
nl-water = water | De waterkringloop
 sea = zee ~ bevat het meeste water op aarde, het is zout
 gw = grondwater ~ is regen die de bodem in zakt
 run = rivier ~ brengt water terug naar zee
 eva = verdamping ~ maakt van water onzichtbare damp
 con = condensatie ~ maakt druppeltjes, dat is een wolk
 pre = neerslag ~ valt als regen, sneeuw of hagel
nl-koolstof = carbon | De koolstofkringloop
 tree = fotosynthese ~ haalt koolstofdioxide uit de lucht
 cow = dissimilatie ~ geeft koolstofdioxide af
 fac = verbranding ~ brengt snel veel koolstofdioxide in de lucht
 sea = oceaan ~ neemt op en geeft af
 dec = reducenten ~ breken dode resten af
 coal = fossiele brandstof ~ bewaarde koolstof miljoenen jaren
nl-broeikas = ca-green | Het broeikaseffect
 gas = broeikasgassen ~ zoals waterdamp, CO₂ en methaan
 land = aardoppervlak ~ warmt op door zonlicht
 ice = sneeuw en ijs ~ kaatsen veel licht terug
 sun = zonlicht ~ gaat grotendeels door de lucht heen
 ir = warmtestraling ~ gaat van de warme aarde omhoog
 back = teruggestuurde straling ~ verwarmt de aarde nog eens
 out = straling naar de ruimte ~ voert energie af
nl-fiets = ca-bike | Techniek op je fiets
 whe = wiel ~ draait om een as
 bra = remhendel ~ is een hefboom
 sea = zadel ~ stel je op jouw lengte in
 cha = ketting ~ geeft de draaiing door naar achter
 rea = achtertandwiel ~ is het kleine tandwiel
 fro = kettingblad ~ is het grote tandwiel bij de trappers
nl-centrale = za-power | Van centrale naar stopcontact
 coal = brandstof ~ bevat chemische energie
 boil = ketel ~ maakt van water stoom
 turb = turbine ~ wordt rondgeduwd door stoom
 gen = generator ~ zet beweging om in elektriciteit
 pyl = hoogspanningsmast ~ vervoert stroom over grote afstand
 tow = koeltoren ~ koelt het water af
nl-windturbine = ie-turbine | Binnen in een windturbine
 blade = rotorblad ~ vangt de bewegingsenergie van de wind
 hub = naaf ~ houdt de bladen bij elkaar
 gear = tandwielkast ~ maakt van langzaam draaien snel draaien
 shaft = as ~ geeft de draaiing door
 gen = generator ~ zet beweging om in elektriciteit
 tow = mast ~ houdt de bladen hoog in de wind
 cab = kabel ~ brengt stroom naar het net
nl-veerunster = sg-spring | Een veerunster
 spr = veer ~ rekt verder uit bij een grotere kracht
 ptr = wijzer ~ wijst de waarde aan
 sca = schaal ~ staat in newton
 hook = haakje ~ hieraan hangt het voorwerp
 load = voorwerp ~ trekt de veer uit
nl-compost = in-compost | In de compostbak
 cov = deksel ~ houdt vocht vast
 kit = groente- en fruitresten ~ zijn vochtig
 dry = droge bladeren ~ laten lucht door
 wor = wormen ~ maken de resten klein
 com = compost ~ is donkere, vruchtbare aarde
nl-drinkwater = ca-treat | Van bron naar kraan
 int = innamepunt ~ pompt water op
 coa = vlokvorming ~ laat klein vuil samenklonteren
 set = bezinken ~ de vlokken zakken naar de bodem
 fil = zandfilter ~ houdt vuil tegen
 dis = desinfectie ~ maakt ziekteverwekkers onschadelijk
 tap = kraan ~ hier komt drinkwater uit
nl-beving = ph-lindol | Een aardbeving in doorsnede
 fault = breuk ~ hier verschuiven de gesteenten
 foc = haard (hypocentrum) ~ hier begint de beving
 epi = epicentrum ~ ligt recht boven de haard
 wave = seismische golven ~ verspreiden de energie
 house = huis ~ gaat schudden
nl-blad = leaf | Doorsnede van een blad
 cut = cuticula ~ is een waslaagje tegen uitdrogen
 up = opperhuid ~ laat licht door
 pal = palissadeweefsel ~ bevat de meeste bladgroenkorrels
 sp = sponsweefsel ~ heeft ruimte voor gassen
 vein = nerf ~ voert water aan en suikers af
 gu = sluitcellen ~ openen en sluiten het huidmondje
 st = huidmondje ~ hier gaat koolstofdioxide naar binnen
nl-mitose = ca-mitosis | De fasen van de mitose
 pro = profase ~ chromosomen worden kort en dik
 met = metafase ~ chromosomen liggen in het midden
 ana = anafase ~ chromatiden gaan uit elkaar
 tel = telofase ~ er ontstaan twee kernen
nl-organel = ca-energy | Mitochondrium en chloroplast
 mout = buitenmembraan ~ van het mitochondrium, is glad
 min = binnenmembraan ~ is geplooid, hier wordt veel ATP gemaakt
 mat = matrix ~ hier verloopt de citroenzuurcyclus
 cout = membranen van de chloroplast ~ zijn dubbel
 str = stroma ~ hier wordt CO₂ vastgelegd
 gra = thylakoïden (granum) ~ hier verlopen de lichtreacties
nl-antistof = in-antib | Een antistof en een antigeen
 hvy = zware keten ~ is de lange keten
 lgt = lichte keten ~ is de korte keten
 bind = bindingsplaats ~ past op één antigeen
 ss = zwavelbrug ~ houdt de ketens bij elkaar
 ag = antigeen ~ zit op de ziekteverwekker
nl-motor = sg-motor | Een gelijkstroommotor
 n = noordpool ~ is de rode kant
 s = zuidpool ~ is de blauwe kant
 coil = spoel ~ draait in het magneetveld
 com = commutator ~ keert de stroom elke halve slag om
 br = koolborstels ~ geven stroom door aan de commutator
 bat = batterij ~ levert de spanning
nl-elektromagneet = in-emag | Een elektromagneet
 nail = spijker ~ is de kern en versterkt het veld
 coil = spoel ~ is geïsoleerde draad met windingen
 clip = paperclips ~ blijven hangen zolang er stroom loopt
 bat = batterij ~ levert stroom
 sw = schakelaar ~ zet het magnetisme aan en uit
nl-cel-daniell = ca-galv | Een cel met zink en koper
 zns = ZnSO₄-oplossing ~ hier komen Zn²⁺-ionen bij
 cus = CuSO₄-oplossing ~ hier verdwijnen Cu²⁺-ionen
 an = zinkelektrode ~ is de minpool, zink is de reductor
 cat = koperelektrode ~ is de pluspool, hier slaat koper neer
 sb = zoutbrug ~ laat ionen door
 wir = draad ~ elektronen gaan van min naar plus
nl-elektrolyse = sg-cellz | Een lepel verkoperen
 sol = koper(II)sulfaatoplossing ~ bevat vrije ionen
 an = koperen elektrode ~ is verbonden met de pluspool en lost op
 cat = lepel ~ is verbonden met de minpool en krijgt een koperlaag
 bat = spanningsbron ~ dwingt de reactie af
 ion = Cu²⁺-ionen ~ gaan naar de lepel
nl-rutherford = nz-foil | De proef van Rutherford
 src = bron ~ zendt alfadeeltjes uit
 foil = goudfolie ~ is heel dun
 st = rechtdoor ~ een atoom is vooral lege ruimte
 small = licht afgebogen ~ kwam dicht langs een kern
 back = teruggekaatst ~ botste bijna recht op een kern
 scr = scherm ~ licht op waar een deeltje landt
nl-aardolie = sg-frac | Aardolie scheiden in een raffinaderij
 gas = gas ~ gaat er bovenin uit
 pet = benzine ~ heeft korte moleculen en een laag kookpunt
 ker = kerosine ~ is brandstof voor vliegtuigen
 die = diesel ~ condenseert halverwege
 lub = smeerolie ~ heeft lange moleculen
 bit = bitumen ~ blijft onderin over, voor asfalt
 cru = hete ruwe olie ~ komt onderin binnen
nl-golf = wave | Een transversale golf
 cr = golftop ~ is het hoogste punt
 tr = golfdal ~ is het laagste punt
 am = amplitude ~ is de grootste uitwijking
 wl = golflengte ~ is de afstand van top tot top
nl-bos = de-wald | De lagen van een loofbos
 bod = bodem ~ hier leven wormen en schimmels
 moos = moslaag ~ houdt vocht vast
 kraut = kruidlaag ~ met varens en bosanemonen
 strauch = struiklaag ~ met hazelaar en braam
 baum = boomlaag ~ met eik en beuk
nl-weer = de-wetter | Een weerstation op het schoolplein
 fahne = windvaan ~ laat zien waar de wind vandaan komt
 wsack = windzak ~ staat strak bij harde wind
 therm = thermometer ~ hangt in de schaduw
 regen = regenmeter ~ vangt neerslag op, in millimeters
nl-pan = id-dapur | Warmte in een pan water
 api = vlam ~ is de warmtebron
 pan = bodem van de pan ~ geleidt de warmte naar binnen
 air = stromend water ~ neemt warmte mee omhoog
 gag = handvat ~ is een slechte geleider
 rad = straling ~ voel je zonder iets aan te raken
nl-zeewind = in-breeze | Zeewind op een zomermiddag
 land = strand ~ warmt snel op
 sea = zee ~ warmt langzaam op
 up = warme lucht ~ stijgt op
 bre = zeewind ~ waait van zee naar land
 top = terugstroom ~ gaat hoog in de lucht naar zee
nl-biogas = in-biogas | Biogas bij een melkveebedrijf
 mix = mengput ~ mest en water worden gemengd
 tank = vergister ~ bacteriën werken zonder zuurstof
 dome = gasopslag ~ hier verzamelt zich methaan
 gas = gasleiding ~ brengt het gas naar de ketel
 out = afvoer ~ de rest kan als mest op het land
nl-sloot = de-teich | Van slootkant naar open water
 ufer = oever ~ is natte grond met wilgen
 rohr = riet ~ verbergt nesten van de karekiet
 seero = waterlelie en gele plomp ~ hebben drijvende bladeren
 tauch = waterpest ~ groeit onder water en geeft zuurstof
 frei = open water ~ hier zwemmen voorn en snoek
 schl = modder ~ hier leven muggenlarven en bacteriën
nl-steen = nz-slab | Een oceanische plaat duikt onder
"""
T = T.rsplit("nl-steen", 1)[0]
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
SKY, SEA, BR, STEEL, GLASS, NIGHT = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd", "#e8f3f8", "#26324d"
RD, BL, GN, SAND = "#d1495b", "#2f7fc0", "#2f8f57", "#ecd9a6"
_tx = lambda x, y, s, z=14, c=K, a="middle": "<text x='%d' y='%d' text-anchor='%s' font-size='%d' font-weight='700' fill='%s'>%s</text>" % (x, y, a, z, c, s)
# ---- groep 7: polder in cross section
PIC["nl-polder"] = ("Een polder in doorsnede", R(0, 0, 360, 240, SKY, 0) + P("M0,70H360", "none", 1.8, "#7b8894") + _tx(330, 64, "NAP", 13, "#55626d"), [
 ("zee", "zee", "staat bij vloed hoger dan het land", P("M0,62H74L96,150V240H0Z", SEA, 2.4), 36, 104),
 ("dijk", "dijk", "houdt het zeewater tegen", P("M66,150L92,34H112L146,150Z", "#8fc06a") , 102, 24),
 ("ring", "ringvaart (boezem)", "ligt hoog en voert het water af naar zee", P("M132,150L142,82H154L160,122H186L192,82H202L214,150Z", "#8fc06a") + P("M156,92H190L186,122H160Z", "#a5d3ee", 2.4), 172, 72),
 ("gem", "gemaal", "pompt het water omhoog", R(206, 108, 34, 42, "#d98a6a") + P("M202,110L223,92L244,110Z", "#8f3f2d") + P("M222,168V136H196", "none", 6, "#4f5b64"), 262, 106),
 ("slo", "sloot", "verzamelt het regenwater", P("M212,162H238L232,184H218ZM300,162H326L320,184H306Z", "#a5d3ee", 2.4), 314, 202),
 ("pol", "polder", "ligt lager dan de zee", P("M96,150H212L218,184H232L238,150H300L306,184H320L326,150H360V240H96Z", "#b6d88b", 2.4), 182, 214)])
PIC["nl-polder"][2].insert(2, PIC["nl-polder"][2].pop(5))
# ---- groep 5 / klas 1: dunes and their fresh water
PIC["nl-duin"] = ("De duinen in doorsnede", R(0, 0, 360, 240, SKY, 0), [
 ("zee", "zee", "beukt bij storm tegen het duin", P("M0,142H64L92,166V240H0Z", SEA, 2.4), 34, 130),
 ("zand", "duin", "is zand dat door de wind is opgehoopt", P("M58,146Q96,140 116,96Q134,56 156,60Q180,66 198,118Q222,134 244,110Q270,74 296,86Q330,104 360,150V240H92Z", SAND), 300, 126),
 ("helm", "helmgras", "houdt het zand vast met lange wortels", P("M134,68q-10,-20 -18,-24M140,64q-4,-22 -8,-30M147,61q0,-22 2,-32M154,61q6,-20 12,-26M138,70l-6,26M148,66v32", "none", 3.6, "#5f9a45"), 176, 34),
 ("val", "duinvallei", "is vochtig, hier groeien orchideeën", P("M198,120Q222,136 244,112", "none", 9, "#7dbb62") + E(214, 116, 5, 5, "#c65fa0", 1.4) + E(230, 114, 5, 5, "#c65fa0", 1.4), 236, 88),
 ("zoet", "zoet grondwater", "is regenwater, waterbedrijven maken er drinkwater van", P("M92,164Q220,142 360,158V186Q230,222 104,196Z", "#a5d3ee", 2.4), 226, 180),
 ("zout", "zout grondwater", "ligt eronder, want het is zwaarder", P("M92,168L104,196Q230,222 360,186V240H0V222Z", "#5f95c2", 2.4), 224, 228)])
# ---- groep 6 / klas 1: Wadden flats at low tide
PIC["nl-wad"] = ("Eb op de Waddenzee", R(0, 0, 360, 130, SKY, 0) + P("M0,128H360V240H0Z", "#c9b48a", 0), [
 ("geul", "geul", "hierin blijft ook bij eb water staan", P("M262,128Q276,170 250,240H360V128Z", SEA, 2.4), 318, 160),
 ("sch", "scholekster", "prikt met zijn rode snavel naar schelpdieren", P("M58,70Q78,44 112,60Q132,74 110,92Q78,100 58,70Z", "#2b2b2b") + P("M66,84Q90,100 110,90Q92,104 74,98Z", "#fff") + E(56, 62, 13, 12, "#2b2b2b") + P("M44,64L14,88", "none", 6, "#e2592f") + E(53, 60, 3, 3, "#f0c040", 1) + P("M84,96V128M98,94V128", "none", 5, "#e79a9a"), 146, 58),
 ("hoop", "zandhoopje", "is het poepje van een wadpier", P("M142,128q-4,-12 8,-12q-6,-10 8,-10q12,0 6,10q12,0 8,12Z", "#a58a5b") + P("M148,122q10,-8 18,0", "none", 2), 184, 104),
 ("pier", "wadpier", "eet zand en leeft in een gang in de vorm van een U", P("M156,130V178Q156,200 180,200Q204,200 204,178V130", "none", 11, "#8d6e4a") + P("M160,176Q162,195 180,195Q196,195 199,178", "none", 7, "#b5493f"), 180, 222),
 ("kok", "kokkel", "graaft zich ondiep in", P("M44,160Q66,136 90,160Q88,182 67,182Q46,182 44,160Z", "#f4ead6") + P("M67,144V182M56,148L60,180M78,148L74,180", "none", 1.8) + P("M60,146V130M74,146V130", "none", 4, "#d9b48a"), 66, 202),
 ("alg", "kiezelalgen", "vormen een bruin laagje, voedsel voor velen", P("M0,130H40M108,130H138M212,130H256", "none", 6, "#7c6a2f") + HIT(234, 134, 22, 8), 232, 156)])
# ---- groep 5 / 8: a drainage mill
PIC["nl-molen"] = ("Een poldermolen", R(0, 0, 360, 240, SKY, 0) + P("M0,186H214V240H0Z", "#9fca74", 0) + P("M300,140H360V240H300Z", "#9fca74", 0), [
 ("kap", "kap", "draait zo dat de wieken naar de wind staan", P("M110,74Q136,40 168,74Z", "#7f4722"), 200, 58),
 ("romp", "romp", "is van hout, riet of baksteen", P("M116,76H162L180,190H98Z", "#c9a26a"), 92, 206),
 ("wiek", "wieken", "vangen de wind en gaan draaien", P("M136,70L64,14M136,70L212,20M136,70L70,134M136,70L206,128", "none", 6, "#5a4632") + P("M64,14L78,2L122,40L110,50ZM212,20L222,34L170,60L160,52ZM70,134L58,120L104,84L116,92ZM206,128L194,138L156,98L168,90Z", "#f3efe4", 2), 40, 60),
 ("as", "as", "geeft de draaiing door naar beneden", P("M138,84V178", "none", 5, "#4f5b64"), 153, 146),
 ("rad", "scheprad", "schept het water omhoog", E(234, 178, 34, 34, "#d9b48a") + P("M234,144V212M200,178H268M210,154L258,202M258,154L210,202", "none", 4, "#6b4a2f"), 246, 130),
 ("laag", "laag water", "komt uit de polder", P("M176,204H232Q240,214 252,208V240H176Z", "#a5d3ee", 2.4), 206, 228),
 ("hoog", "hoog water", "stroomt weg naar de rivier", P("M264,160H360V188H270Z", SEA, 2.4), 324, 178)])
# ---- groep 3: tulip bulb in half
PIC["nl-bol"] = ("Een doorgesneden tulpenbol", R(0, 0, 360, 240, "#f6f0e4", 0), [
 ("huid", "bruine huid", "beschermt de bol tegen uitdrogen", P("M180,26Q210,62 246,96Q282,150 226,196H134Q78,150 114,96Q150,62 180,26Z", "#9a5b2c"), 288, 78),
 ("rok", "rokken", "zijn dikke witte bladeren vol voedsel", P("M180,42Q208,76 234,104Q262,150 220,188H140Q98,150 126,104Q152,76 180,42Z", "#fdf7e6") + P("M160,186Q118,144 158,84M200,186Q242,144 202,84M146,186Q104,146 142,98M214,186Q256,146 218,98", "none", 2, "#c9b98f"), 292, 142),
 ("blad", "jonge blaadjes", "komen in het voorjaar boven de grond", P("M180,60Q154,120 164,180H196Q206,120 180,60Z", "#9ccc6a"), 76, 74),
 ("knop", "bloemknop", "zit er al in de herfst in", P("M180,104Q166,126 172,148Q180,156 188,148Q194,126 180,104Z", "#e2596b"), 76, 132),
 ("schijf", "bolschijf", "is de korte stengel onderaan", P("M136,186H224Q220,204 180,206Q140,204 136,186Z", "#d9b48a"), 268, 204),
 ("wort", "wortels", "nemen water op", P("M148,204q-6,16 -14,28M164,206q-2,16 -6,30M180,206v32M196,206q2,16 6,30M212,204q6,16 14,28", "none", 4, "#e9d9b4"), 90, 220)])
# ---- klas 1 / biologie: a greenhouse
PIC["nl-kas"] = ("Tomaten in een kas", R(0, 0, 360, 240, SKY, 0) + P("M0,206H360V240H0Z", "#a5805a", 0), [
 ("glas", "glazen dek", "laat licht door en houdt warmte binnen", P("M24,206V88L100,40L180,88L260,40L336,88V206Z", "#e3f2fb", 4, "#6f9dbb") + P("M180,88V206", "none", 3, "#6f9dbb"), 40, 58),
 ("raam", "luchtraam", "gaat open als het te warm of te vochtig wordt", P("M104,36L152,28L158,38L112,48Z", "#ffffff", 3, "#6f9dbb"), 164, 20),
 ("lamp", "groeilampen", "verlengen de dag in de winter", R(70, 90, 60, 10, "#f0b429") + R(228, 90, 60, 10, "#f0b429") + P("M78,102l-6,12M100,102v14M122,102l6,12M236,102l-6,12M258,102v14M280,102l6,12", "none", 3, "#f0b429"), 256, 78),
 ("co", "CO₂-slang", "geeft extra koolstofdioxide voor de fotosynthese", P("M40,196H320", "none", 7, "#8d979e") + E(60, 188, 3, 3, "#5b666e", 1) + E(170, 188, 3, 3, "#5b666e", 1) + E(300, 188, 3, 3, "#5b666e", 1), 180, 222),
 ("plant", "tomatenplanten", "maken suikers met licht, water en CO₂", "".join(P("M%d,190V126M%d,168q-16,-4 -20,-16M%d,156q16,-4 20,-16M%d,140q-12,-2 -16,-12" % (x, x, x, x), "none", 5, GN) + E(x - 12, 176, 6, 6, RD, 1.6) + E(x + 11, 166, 6, 6, RD, 1.6) for x in (66, 116, 244, 294)), 206, 150),
 ("sen", "sensor", "meet temperatuur en vocht voor de computer", R(170, 116, 20, 30, "#ffffff", 2.4, 4) + E(180, 126, 4, 4, RD, 1) + P("M180,88V116", "none", 3), 206, 124)])
# ---- groep 8 / klas 1: Van Leeuwenhoek
PIC["nl-leeuwenhoek"] = ("Het microscoopje van Antoni van Leeuwenhoek", R(0, 0, 360, 240, "#f3ece0", 0), [
 ("plaat", "metalen plaatje", "is maar een paar centimeter groot", P("M112,24Q132,8 152,24V128Q132,144 112,128Z", "#c9a04a"), 74, 122),
 ("lens", "lensje", "is een heel klein glazen bolletje dat sterk vergroot", E(132, 52, 9, 9, "#dff1fb"), 74, 46),
 ("pen", "speld", "hierop prikte hij wat hij wilde bekijken", P("M196,52H150", "none", 5, "#8d979e") + P("M196,52V84", "none", 6, "#8d979e"), 226, 40),
 ("blok", "blokje", "schuift dichterbij of verder weg", R(182, 82, 30, 24, "#a87f30"), 246, 98),
 ("schroef", "lange schroef", "zet het voorwerp hoger of lager", P("M196,106V212", "none", 7, "#8d979e") + P("M190,120l12,6M190,132l12,6M190,144l12,6M190,156l12,6M190,168l12,6M190,180l12,6", "none", 2) + E(196, 218, 14, 7, "#a87f30"), 262, 178),
 ("oog", "oog", "hield hij heel dicht bij het lensje", P("M20,52Q46,24 72,52Q46,80 20,52Z", "#ffffff") + E(48, 52, 11, 11, "#5a8fb8") + E(48, 52, 4, 4, "#1f1a17", 0), 46, 20)])
# ---- groep 8 / natuurkunde: pendulum clock
PIC["nl-slinger"] = ("Het slingeruurwerk van Christiaan Huygens", R(0, 0, 360, 240, "#efe6d4", 0) + R(112, 8, 136, 224, "#b98a58", 3, 6) + R(124, 100, 112, 122, "#f6efe0", 2.4), [
 ("wijz", "wijzerplaat", "hierop lees je de tijd af", E(180, 52, 38, 38, "#fdfaf2") + P("M180,52V26M180,52L200,60M180,18v6M180,80v6M146,52h6M208,52h6", "none", 3.6), 284, 40),
 ("anker", "anker", "laat bij elke slinger één tand door", P("M158,112Q180,98 202,112", "none", 6, "#4f5b64"), 284, 100),
 ("tand", "tandrad", "draait een klein stukje per tik", E(180, 128, 16, 16, "#d9b04a") + P("M180,110v-5M198,128h5M162,128h-5M193,115l4,-4M167,115l-4,-4M193,141l4,4M167,141l-4,4M180,146v5", "none", 4, "#a87f30"), 74, 128),
 ("stang", "slingerstang", "hoe langer, hoe langzamer de slinger", P("M180,146L160,196", "none", 5, "#5a4632"), 78, 172),
 ("bol", "slingergewicht", "gaat steeds even snel heen en weer", E(156, 204, 14, 14, "#c9ced2"), 74, 212),
 ("gew", "gewicht", "zakt langzaam en levert de energie", P("M216,116V166", "none", 2.6) + R(206, 166, 20, 34, "#8d979e"), 286, 184)])
# ---- groep 8 / klas 3: marl quarry
PIC["nl-mergel"] = ("Een mergelgroeve in Limburg", R(0, 0, 360, 240, SKY, 0), [
 ("loss", "löss", "is door de wind aangevoerd in de ijstijd: de jongste laag", P("M0,52Q120,40 360,50V84H0Z", "#dcc08a"), 180, 70),
 ("grind", "grind en zand", "zijn neergelegd door een oude Maas", P("M0,84H360V114H0Z", "#b9a07a") + "".join(E(x, y, 6, 4, "#efe6d4", 1.4) for x, y in ((20, 98), (52, 104), (84, 94), (276, 98), (308, 104), (340, 94))), 180, 104),
 ("merg", "mergel", "is kalk van schelpen en skeletjes uit een warme zee", P("M0,114H360V240H0Z", "#f5ecd0"), 60, 142),
 ("vuur", "vuursteen", "zijn harde donkere knollen, vroeger gebruikt als mes", P("M20,176q14,-10 28,0q10,8 -4,14q-24,4 -24,-14ZM86,184q14,-10 30,0q8,10 -8,13q-22,2 -22,-13ZM300,186q14,-10 30,0q8,10 -8,13q-22,2 -22,-13Z", "#5b666e"), 68, 216),
 ("egel", "fossiele zee-egel", "leefde op de zeebodem", E(172, 172, 20, 17, "#d9c08f") + P("M172,156V188M158,162L186,182M186,162L158,182", "none", 2), 172, 206),
 ("mosa", "kaak van een mosasaurus", "was van een groot zeereptiel", P("M214,164Q262,142 326,150L324,162Q262,160 222,178Z", "#c9a978") + P("M240,166l4,12l7,-14M260,162l4,12l7,-13M280,160l4,11l7,-12M300,159l4,10l6,-11", "#fffaf0", 1.8), 262, 134)])
# ---- groep 7 / natuurkunde: insulated house
PIC["nl-huis"] = ("Een energiezuinig huis", R(0, 0, 360, 240, SKY, 0) + P("M0,212H360V240H0Z", "#9fca74", 0), [
 ("dak", "dakisolatie", "houdt warme lucht binnen, die stijgt naar boven", P("M64,104L180,26L296,104Z", "#f0a04a") + P("M88,100L180,40L272,100Z", "#fbe3bd", 2), 180, 88),
 ("zon", "zonnepanelen", "maken elektriciteit van licht", P("M194,28L282,88L272,100L184,42Z", "#26324d") + P("M216,43L206,56M240,59L230,72M262,74L252,87", "none", 2, "#8fc4e4"), 300, 52),
 ("muur", "spouwmuur met isolatie", "stilstaande lucht geleidt warmte slecht", R(74, 104, 212, 108, "#d98a6a") + R(90, 104, 180, 108, "#fdf3e0", 2) + P("M82,106V210M278,106V210", "none", 6, "#f3d23c"), 96, 116),
 ("raam", "dubbel glas", "heeft een laagje gas tussen twee ruiten", R(104, 122, 56, 44, "#cfe8f6") + P("M132,122V166M104,144H160", "none", 2.4), 132, 184),
 ("vloer", "vloerverwarming", "verwarmt met lauw water", P("M100,204H262", "none", 7, RD), 180, 228),
 ("pomp", "warmtepomp", "haalt warmte uit de buitenlucht met stroom", R(300, 160, 48, 50, "#e4e9ec") + E(324, 185, 17, 17, "#c9ced2") + P("M324,185l12,-9M324,185l-12,-9M324,185v14", "none", 3) + P("M300,196H262", "none", 5, RD), 318, 150)])
# ---- groep 7 / 8: storm surge barrier seen from above
PIC["nl-kering"] = ("Een stormvloedkering van boven (schets)", R(0, 0, 360, 240, "#b6d88b", 0), [
 ("zee", "zeewater", "wordt door de storm opgestuwd", P("M0,60H168V180H0Z", "#4f8fc4", 0), 56, 126),
 ("riv", "rivier", "stroomt normaal naar zee", P("M182,60H360V180H182Z", "#a5d3ee", 0), 304, 126),
 ("deur", "gebogen deuren", "drijven naar het midden en zakken dan", P("M176,60Q160,90 158,120", "none", 13, "#c9ced2") + P("M176,180Q160,150 158,120", "none", 13, "#c9ced2") , 128, 90),
 ("arm", "stalen armen", "brengen de kracht van het water over", P("M170,76L262,44M162,112L262,44M170,164L262,196M162,128L262,196", "none", 5, "#5b666e"), 226, 92),
 ("bol", "bolscharnier", "hierom draait de deur", E(266, 44, 12, 12, RD) + E(266, 196, 12, 12, RD), 298, 42),
 ("dok", "dok", "hierin ligt de deur als het rustig weer is", P("M176,14H248V34H176ZM176,206H248V226H176Z", "#8fc4e4"), 142, 28)])
# ---- groep 3 / 5: a nest box
PIC["nl-nestkast"] = ("Een nestkast met een koolmees", R(0, 0, 360, 240, SKY, 0) + R(20, 0, 44, 240, "#9a7650", 2), [
 ("dak", "dakje", "houdt de regen buiten", P("M70,44L210,30L214,46L74,62Z", "#6b4a2f"), 160, 22),
 ("gat", "invlieggat", "is 32 millimeter, precies goed voor een koolmees", R(78, 60, 116, 164, "#d9b07a") + E(136, 104, 19, 19, "#2b2320"), 172, 142),
 ("nest", "nest", "is van mos, haren en veertjes", P("M84,214Q86,176 136,176Q186,176 188,214Z", "#8a9a4a") + P("M96,204q20,-14 40,0t40,0M100,194q18,-10 36,0t36,0", "none", 2, "#5f6b2f") , 136, 226),
 ("ei", "eieren", "worden ongeveer twee weken uitgebroed", E(122, 184, 9, 7, "#fdf6ea") + E(140, 182, 9, 7, "#fdf6ea") + E(156, 186, 9, 7, "#fdf6ea"), 138, 164),
 ("mees", "koolmees", "heeft een gele buik met een zwarte streep", P("M250,96Q286,72 316,104Q326,140 282,146Q246,140 250,96Z", "#f3d23c") + P("M268,104Q276,130 284,144", "none", 7, "#26323a") + E(258, 86, 17, 16, "#26323a") + E(256, 90, 8, 7, "#ffffff", 1) + P("M316,110L346,134", "none", 9, "#4f7fa8"), 294, 62),
 ("rups", "rups", "is voer voor de jongen", P("M242,90L222,96M224,92q-6,14 -2,22", "none", 6, "#6fae3a"), 214, 126)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("nl-verduistering", e=(176, 224), m2=(304, 216))
_at("nl-drinkwater", fil=(208, 62), dis=(292, 34))
_at("nl-kring", sw=(306, 100))
_at("nl-hart", lv=(296, 212))
_at("nl-rutherford", scr=(286, 20))
_at("nl-golf", cr=(38, 28), wl=(136, 14))
WEB = {
 "nl-wad": (["Kiezelalgen@plankton; Zeegras@grass", "Wadpier@worm; Kokkel; Garnaal@shrimp", "Schol@fish; Scholekster@bird", "Zeehond@seal; Zilvermeeuw@bird"], "Kiezelalgen>Wadpier Kiezelalgen>Kokkel Kiezelalgen>Garnaal Zeegras>Garnaal Wadpier>Schol Wadpier>Scholekster Kokkel>Scholekster Kokkel>Zilvermeeuw Garnaal>Schol Schol>Zeehond"),
 "nl-sloot": (["Algen@plankton; Waterpest@kelp", "Watervlo@shrimp; Kikkervisje; Poelslak@snail", "Stekelbaarsje@fish; Libellenlarve", "Blauwe reiger@bird; Snoek@fish"], "Algen>Watervlo Algen>Kikkervisje Waterpest>Poelslak Algen>Poelslak Watervlo>Stekelbaarsje Watervlo>Libellenlarve Kikkervisje>Libellenlarve Kikkervisje>Blauwereiger Stekelbaarsje>Blauwereiger Stekelbaarsje>Snoek Libellenlarve>Snoek"),
 "nl-weide": (["Gras@grass; Paardenbloem@flower", "Veldmuis@mouse; Haas@rabbit; Regenworm@worm", "Grutto@bird; Wezel", "Buizerd@hawk; Vos@fox"], "Gras>Veldmuis Gras>Haas Paardenbloem>Haas Gras>Regenworm Regenworm>Grutto Veldmuis>Wezel Veldmuis>Buizerd Grutto>Vos Haas>Vos Wezel>Buizerd"),
 "nl-bos": (["Eik@tree; Bosbes@plant", "Rups@caterpillar; Bosmuis@mouse; Ree@deer", "Koolmees@bird; Bosuil@owl", "Sperwer@hawk; Wolf"], "Eik>Rups Eik>Bosmuis Bosbes>Bosmuis Bosbes>Ree Rups>Koolmees Bosmuis>Bosuil Koolmees>Sperwer Ree>Wolf"),
}
import pics_sci
from pics_sci_de import cv
C = """heating | tijd → | temperatuur | IJs wordt gelijkmatig verwarmd. Schuif het bolletje naar de plek waar het ijs <b>smelt</b>. ~ Tijdens het smelten blijft het 0 °C: het eerste vlakke stuk. | IJs wordt gelijkmatig verwarmd. Schuif het bolletje naar de plek waar het water <b>kookt</b>. ~ Tijdens het koken blijft het 100 °C: het tweede vlakke stuk. | IJs wordt gelijkmatig verwarmd. Schuif het bolletje naar de plek waar er alleen <b>vloeibaar water</b> is. ~ Tussen de twee vlakke stukken is alles vloeibaar en stijgt de temperatuur.
cooling | tijd → | temperatuur | Gesmolten kaarsvet koelt af. Schuif het bolletje naar de plek waar het <b>stolt</b>. ~ Tijdens het stollen verandert de temperatuur bijna niet: het vlakke stuk. | Gesmolten kaarsvet koelt af. Schuif het bolletje naar de plek waar het <b>helemaal vast</b> is. ~ Na het vlakke stuk is al het kaarsvet vast en koelt het verder af.
logistic | tijd → | aantal dieren | Schuif het bolletje naar de plek waar de populatie <b>het snelst groeit</b>. ~ In het midden is de lijn het steilst: veel ouders en nog genoeg voedsel. | Schuif het bolletje naar de plek waar de <b>draagkracht</b> is bereikt. ~ De lijn wordt vlak: er komen ongeveer evenveel dieren bij als er doodgaan.
exo | verloop van de reactie → | energie | Schuif het bolletje naar de <b>beginstoffen</b>. ~ Beginstoffen staan links. | Schuif het bolletje naar de top van de <b>activeringsenergie</b>. ~ Het stuk van de beginstoffen tot de top is de activeringsenergie. | Schuif het bolletje naar de <b>reactieproducten</b>. ~ De producten liggen lager dan de beginstoffen: er komt energie vrij, dus exotherm.
endo | verloop van de reactie → | energie | Schuif het bolletje naar de <b>reactieproducten</b>. ~ De producten liggen hoger dan de beginstoffen: de reactie is endotherm. | Schuif het bolletje naar de <b>top</b> van de energieberg. ~ Het stuk tot de top is de activeringsenergie.
enzyme | temperatuur (°C) | enzymactiviteit | Schuif het bolletje naar de <b>optimumtemperatuur</b> van dit enzym van de mens. ~ Het enzym werkt het best rond de lichaamstemperatuur. | Schuif het bolletje naar de plek waar het enzym <b>denatureert</b>. ~ Door de hitte verandert de vorm van het actieve centrum. Het substraat past niet meer. | Schuif het bolletje naar de plek waar het enzym traag is <b>door de kou</b>. ~ Bij kou zijn er minder botsingen, maar het enzym gaat niet kapot.
lightrate | lichtintensiteit → | snelheid fotosynthese | Schuif het bolletje naar de plek waar <b>licht</b> de beperkende factor is. ~ Hier levert meer licht ook meer fotosynthese op. | Schuif het bolletje naar de plek waar een <b>andere factor</b> beperkt. ~ Meer licht helpt niet meer. Er is te weinig CO₂ of het is te koud.
predprey | tijd → | aantal dieren | Blauw is de prooi, rood de roofdieren. Schuif over de blauwe lijn naar het moment met <b>de meeste prooien</b>. ~ Iets later is er ook een piek bij de roofdieren. | Blauw is de prooi, rood de roofdieren. Schuif over de blauwe lijn naar het moment met <b>de minste prooien</b>. ~ Er is weinig te eten, dus het aantal roofdieren daalt.
equil | tijd → | concentratie | Blauw is de beginstof, rood het product. Schuif naar een moment waarop er <b>evenwicht</b> is. ~ Beide lijnen lopen vlak: de heen- en terugreactie gaan even snel. | Blauw is de beginstof, rood het product. Schuif naar het moment waarop de heenreactie <b>het snelst</b> gaat. ~ In het begin is er de meeste beginstof. De lijn is daar het steilst.
rate | tijd → | volume gas | Schuif het bolletje naar de plek waar de reactie <b>het snelst</b> gaat. ~ In het begin is de lijn het steilst: er is nog veel beginstof. | Schuif het bolletje naar de plek waar de reactie <b>klaar</b> is. ~ De lijn is vlak: een van de beginstoffen is op.
terminal | tijd → | snelheid | Een parachutist springt. Schuif naar het moment waarop hij voor het eerst een <b>constante snelheid</b> bereikt. ~ De luchtwrijving is nu even groot als de zwaartekracht. | Een parachutist springt. Schuif naar het moment waarop de <b>parachute opengaat</b>. ~ De luchtwrijving wordt opeens veel groter en de snelheid daalt snel.
action | tijd (ms) | membraanpotentiaal (mV) | Schuif het bolletje naar de <b>rustpotentiaal</b>. ~ In rust is de membraanpotentiaal ongeveer −70 mV. | Schuif naar de plek waar natriumionen <b>naar binnen</b> stromen (depolarisatie). ~ De natriumpoorten gaan open en de potentiaal stijgt snel. | Schuif naar de plek waar kaliumionen <b>naar buiten</b> stromen (repolarisatie). ~ De kaliumpoorten gaan open en de potentiaal daalt.
glucose | tijd → | glucose in het bloed | Iemand heeft gegeten. Schuif naar het moment waarop <b>insuline het hardst nodig</b> is. ~ Na het eten piekt de glucose. Insuline brengt die omlaag. | Iemand heeft gegeten. Schuif naar het moment waarop de glucose <b>weer normaal</b> is. ~ Door negatieve terugkoppeling komt de waarde terug op de norm.
keeling | jaar | CO₂ in de lucht (ppm) | Schuif naar het jaar waarin CO₂ voor het eerst rond <b>400 ppm</b> kwam. ~ Dat was rond 2014–2015, gemeten op Mauna Loa (Hawaï). | Schuif naar de tijd waarin CO₂ rond <b>350 ppm</b> was. ~ Dat was eind jaren tachtig. In 1960 was het ongeveer 317 ppm.
bind | massagetal → | bindingsenergie per nucleon | Schuif naar de <b>stabielste</b> kernen. ~ De top ligt bij ijzer. | Schuif naar de kernen die energie leveren door <b>kernfusie</b>. ~ Heel lichte kernen klimmen het steile stuk op als ze samensmelten. | Schuif naar de kernen die energie leveren door <b>kernsplijting</b>. ~ Heel zware kernen splijten in stabielere, middelgrote kernen.
titr | toegevoegd natronloog → | pH | Zoutzuur wordt getitreerd met natronloog. Schuif naar het <b>equivalentiepunt</b>. ~ Het midden van de pH-sprong: er is evenveel mol OH⁻ toegevoegd als er H₃O⁺ was. Bij een sterk zuur en een sterke base is de pH 7. | Zoutzuur wordt getitreerd met natronloog. Schuif naar een plek waar er <b>nog zuur over</b> is. ~ Vóór de sprong is er meer H₃O⁺ dan OH⁻ toegevoegd is."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["nl-" + n] = c
CV["nl-getij"] = cv("Tijd (uur)", "Waterstand", [[0, 50], [13, 88], [25, 50], [39, 12], [52, 50], [65, 88], [77, 50], [90, 12], [100, 44]],
 [["De waterstand op het wad op één dag (schets). Schuif naar het <b>tweede hoogwater</b>.", 61, 69, "Tussen twee keer hoogwater zit ruim twaalf uur. Daarna begint de eb."], ["De waterstand op het wad op één dag (schets). Een gids wil gaan wadlopen. Schuif naar het <b>eerste laagwater</b>.", 35, 43, "Rond laagwater vallen de platen droog. Ga nooit zonder gids, want de vloed komt snel terug."]], sm=1, xt=[[0, "0"], [25, "6"], [50, "12"], [75, "18"], [100, "24"]])
CV["nl-meidag"] = cv("Tijd", "Temperatuur", [[0, 32], [22, 20], [40, 44], [60, 80], [68, 83], [82, 58], [100, 38]], [["Een zonnige dag in mei. Schuif naar het moment waarop het <b>het koudst</b> is.", 17, 28, "Net na zonsopkomst is het het koudst. De grond heeft de hele nacht warmte afgegeven."], ["Een zonnige dag in mei. Schuif naar het moment waarop het <b>het warmst</b> is.", 58, 74, "In de middag is het het warmst, niet precies om 12 uur. Het duurt even voordat grond en lucht zijn opgewarmd."]], sm=1, xt=[[0, "0"], [25, "6"], [50, "12"], [75, "18"], [100, "24"]])
