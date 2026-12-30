# -*- coding: utf-8 -*-
"""Danmark (fagplaner for natur/teknologi, biologi, fysik/kemi; stx Biologi, Fysik, Kemi): drawings that other countries use too, with the words of Danish schoolbooks, and own drawings
(the Wadden Sea at low tide, the ice-age landscape, groundwater and a waterworks, district heating, a fjord without oxygen, sorting waste, a chalk cliff, a village pond with a frog's life), food webs and curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ i luften", "solar eclipse": "solformørkelse", "lunar eclipse": "måneformørkelse", "right side": "højre side", "left side": "venstre side"}
T = """
sanser = fr-sens | Dine sanser
 peau = huden ~ føler varme, kulde og tryk
 yeux = øjnene ~ ser lys, farver og former
 nez = næsen ~ dufter til maden
 langue = tungen ~ smager sødt, surt, salt, bittert og umami
 oreilles = ørerne ~ hører lyde
 chev = håret ~ holder på varmen, men kan ikke føle noget
krop = body | Min krop
 head = hovedet ~ her sidder hjernen godt beskyttet
 neck = halsen ~ drejer hovedet
 arm = armen ~ rækker ud efter ting
 shoulder = skulderen ~ her sidder armen fast på kroppen
 chest = brystet ~ løfter sig, når du trækker vejret
 tummy = maven ~ her ligger mavesækken og tarmene
 elbow = albuen ~ bøjer armen
 hand = hånden ~ griber og holder fast
 leg = benet ~ går, løber og hopper
 knee = knæet ~ bøjer benet
 foot = foden ~ holder dig i balance
plante = plant | En blomsterplante
 root = roden ~ suger vand op og holder planten fast
 stem = stænglen ~ fører vand op til bladene
 leaf = bladet ~ fanger lys og laver sukker
 flower = blomsten ~ her dannes frøene
trae = tree | Et løvtræ
 ro = rødderne ~ henter vand i jorden
 tr = stammen ~ bærer hele kronen
 br = grenene ~ breder sig ud mod lyset
 le = bladene ~ springer ud om foråret og falder af om efteråret
insekt = insect | Et insekt
 ant = antennerne ~ dufter og føler
 leg = de seks ben ~ sidder alle på forkroppen
 abd = bagkroppen ~ her ligger det meste af tarmen
 tho = forkroppen (brystet) ~ bærer ben og vinger
 head = hovedet ~ har øjne, antenner og munddele
 wing = vingen ~ flyver
fugl = bird | En fugl
 tail = halen ~ styrer under flugten
 leg = benet ~ griber om grenen
 bod = fjerene ~ holder fuglen varm og tør
 wing = vingen ~ løfter fuglen
 head = hovedet ~ har store øjne
 beak = næbbet ~ passer til den mad, fuglen spiser
fisk = fish | En fisk
 tail = halefinnen ~ driver fisken fremad
 dor = rygfinnen ~ holder fisken på ret køl
 bod = skællene ~ beskytter huden
 gill = gællerne ~ optager ilt fra vandet
 eye = øjet ~ har intet øjenlåg
 mo = munden ~ tager vand ind til gællerne
skov = de-wald | Skovens lag
 bod = skovbunden ~ her nedbryder svampe og regnorme de visne blade
 moos = moslaget ~ holder på vandet
 kraut = urtelaget ~ anemoner blomstrer, før bøgen springer ud
 strauch = busklaget ~ hassel og hyld giver skjul til fugle
 baum = trælaget ~ kronerne fanger det meste af lyset
so = de-teich | Fra søbredden og ud i søen
 ufer = bredden ~ her vokser pil og siv
 rohr = tagrørene ~ rørsangeren bygger rede her
 seero = åkanden ~ har blade, der flyder
 tauch = undervandsplanterne ~ giver ilt og skjul
 frei = det åbne vand ~ her svæver planktonet
 schl = mudderet på bunden ~ her arbejder nedbryderne
fro = seed | Inde i en bønne
 coat = frøskallen ~ beskytter frøet
 food = kimbladet ~ er madpakken til den lille plante
 shoot = kimskuddet ~ bliver til stængel og blade
 root = kimroden ~ kommer ud først
blomst = flower | Blomstens dele
 sepal = bægerbladet ~ beskytter knoppen
 petal = kronbladet ~ lokker insekter til
 fil = støvtråden ~ bærer støvknappen
 anther = støvknappen ~ danner pollen
 ovary = frugtknuden ~ bliver til frugten
 ovule = frøanlægget ~ bliver til et frø
 style = griflen ~ forbinder støvfanget med frugtknuden
 stigma = støvfanget ~ fanger pollen
blad = leaf | Et blad i tværsnit
 cut = kutikulaen ~ vokslaget, der hindrer udtørring
 up = overhuden ~ er gennemsigtig og lader lyset slippe ind
 pal = palisadecellerne ~ har flest grønkorn
 sp = svampevævet ~ har luftrum, hvor gasserne bevæger sig
 vein = ledningsstrengen ~ fører vand ind og sukker ud
 gu = læbecellerne ~ åbner og lukker spalteåbningen
 st = spalteåbningen ~ lader CO₂ komme ind
vejr = de-wetter | Skolens vejrstation
 fahne = vejrhanen ~ peger mod det sted, vinden kommer fra
 wsack = vindposen ~ står vandret, når det blæser meget
 therm = termometeret ~ måler luftens temperatur i skyggen
 regen = regnmåleren ~ viser nedbøren i millimeter
vand = water | Vandets kredsløb
 sea = havet ~ herfra fordamper mest vand
 gw = grundvandet ~ er kilden til vores drikkevand
 run = åen ~ fører vandet tilbage til havet
 eva = fordampningen ~ solen gør vand til vanddamp
 con = fortætningen ~ dampen bliver til skyer
 pre = nedbøren ~ regn, sne og hagl
lys = de-kerze | Et tændt stearinlys
 wachs = det faste stearin ~ er lysets lager af brændstof
 fluess = det smeltede stearin ~ suges op i vægen
 huell = flammens yderkant ~ her er flammen varmest, for der er mest ilt
 leucht = den gule del af flammen ~ glødende sodpartikler lyser
 dunk = den mørke del ved vægen ~ her er stearinen blevet til gas
 docht = vægen ~ trækker brændstoffet op
kreds = sg-circuit | Et simpelt kredsløb
 wire = ledningen ~ leder strømmen rundt
 bulb = pæren ~ lyser, når der går strøm
 sw = kontakten ~ åbner og lukker kredsløbet
 bat = batteriet ~ leverer spændingen
symboler = symbols | Diagramsymboler
 cell = batteriet ~ den lange streg er pluspolen
 batt = flere batterier i serie ~ spændingerne lægges sammen
 lamp = pæren ~ en cirkel med et kryds
 so = en åben kontakt ~ ingen strøm
 motor = motoren ~ en cirkel med et M
 buz = summeren ~ giver lyd
symboler2 = symbols2 | Resistor og måleinstrumenter
 res = resistoren ~ begrænser strømmen
 am = amperemeteret ~ sættes i serie
 vm = voltmeteret ~ sættes parallelt over komponenten
 vr = den variable resistor ~ kan skrues op og ned
 ldr = lyssensoren (LDR) ~ resistansen falder, når der kommer lys
 di = dioden ~ lader kun strømmen gå den ene vej
skelet = skeleton | Skelettet
 skull = kraniet ~ beskytter hjernen
 spine = rygsøjlen ~ holder kroppen oprejst
 ribs = ribbenene ~ beskytter hjerte og lunger
 arm = overarmsknoglen ~ går fra skulder til albue
 pel = bækkenet ~ bærer overkroppen
 fem = lårbenet ~ er kroppens længste knogle
 shin = skinnebenet ~ kan mærkes lige under huden
tand = tooth | En tand i tværsnit
 en = emaljen ~ er det hårdeste i kroppen
 den = tandbenet ~ ligger under emaljen
 pulp = pulpa ~ indeholder nerver og blodkar
 gum = tandkødet ~ slutter tæt om tanden
dyrecelle = animalcell-lo | En dyrecelle
 cyto = cytoplasmaet ~ her foregår mange reaktioner
 mem = cellemembranen ~ styrer, hvad der kommer ind og ud
 nuc = cellekernen ~ rummer DNA'et
plantecelle = plantcell-lo | En plantecelle
 wall = cellevæggen ~ gør cellen stiv
 cyto = cytoplasmaet ~ den tyktflydende masse i cellen
 mem = cellemembranen ~ ligger lige inden for cellevæggen
 vac = vakuolen ~ er fyldt med cellesaft
 nuc = cellekernen ~ styrer cellen
 chl = grønkornet ~ her foregår fotosyntesen
celle = animalcell | En dyrecelle i elektronmikroskop
 cyto = cytosolen ~ væsken mellem organellerne
 mem = cellemembranen ~ et dobbeltlag af fosfolipider
 nuc = cellekernen ~ her dannes mRNA
 mit = mitokondriet ~ her dannes det meste ATP
 rib = ribosomet ~ bygger proteiner
bakterie = bacteria | En bakterie
 flag = flagellen ~ får bakterien til at svømme
 wall = cellevæggen ~ nogle antibiotika angriber den
 mem = cellemembranen ~ afgrænser cellen
 dna = kromosomet ~ et ringformet DNA-molekyle uden kerne om
 plas = plasmidet ~ en lille ekstra DNA-ring
 rib = ribosomet ~ bygger proteiner
mikroskop = ca-scope | Lysmikroskopet
 arm = stativet ~ bær mikroskopet her
 eye = okularet ~ linsen, du kigger i
 obj = objektivet ~ linsen tættest på præparatet
 foc = fokusskruen ~ gør billedet skarpt
 sta = objektbordet ~ her ligger præparatet
 lig = lampen ~ sender lys op gennem præparatet
formorkelse = in-eclipse | To formørkelser
 sun = Solen ~ lyser hele tiden
 m1 = Månen ved nymåne ~ står mellem Solen og Jorden
 um = Månens skygge ~ her ser man solformørkelsen
 e = Jorden ~ skygger for Solen ved måneformørkelse
 m2 = fuldmånen ~ går gennem Jordens skygge og bliver rødlig
hjerne = id-otak | Hjernens dele
 bat = hjernestammen ~ styrer vejrtrækning og hjerteslag
 bes = storhjernen ~ tænker, husker og taler
 kec = lillehjernen ~ styrer balance og bevægelser
 sum = rygmarven ~ sender signaler til og fra kroppen
nervecelle = neuron | En nervecelle
 den = dendritterne ~ modtager signaler
 ax = aksonet ~ leder impulsen væk fra cellelegemet
 my = myelinskeden ~ får impulsen til at springe hurtigt frem
 body = cellelegemet ~ rummer kernen
 end = synapseenderne ~ frigiver neurotransmittere
oje = eye | Øjet i tværsnit
 vit = glaslegemet ~ den klare gelé inde i øjet
 ret = nethinden ~ har sanseceller for lys og farver
 nerve = synsnerven ~ sender signalet til hjernen
 cor = hornhinden ~ bryder lyset mest
 iris = regnbuehinden ~ gør pupillen stor eller lille
 pup = pupillen ~ hullet, hvor lyset kommer ind
 lens = linsen ~ stiller skarpt
ore = ear | Øret i tværsnit
 outer = det ydre øre ~ samler lyden
 canal = øregangen ~ leder lyden ind
 drum = trommehinden ~ vibrerer i takt med lyden
 bones = øreknoglerne ~ hammer, ambolt og stigbøjle
 coch = sneglen ~ laver vibrationer om til nervesignaler
 nerve = hørenerven ~ sender signalet til hjernen
mad = digest | Madens vej gennem kroppen
 mouth = munden ~ tygger og blander med spyt
 oes = spiserøret ~ presser maden ned
 liver = leveren ~ danner galde
 stom = mavesækken ~ ælter maden med saltsyre
 large = tyktarmen ~ suger vand op
 small = tyndtarmen ~ optager næringsstofferne
 rect = endetarmen ~ samler afføringen
hjerte = heart | Hjertet i tværsnit
 vc = hulvenen ~ fører blod tilbage fra kroppen
 ao = aorta ~ fører iltrigt blod ud i kroppen
 pa = lungearterien ~ fører iltfattigt blod til lungerne
 ra = højre forkammer ~ får blod fra kroppen
 la = venstre forkammer ~ får iltrigt blod fra lungerne
 rv = højre hjertekammer ~ pumper til lungerne
 lv = venstre hjertekammer ~ har den tykkeste muskel
lunger = lungs | Åndedrætssystemet
 nose = næsehulen ~ varmer og renser luften
 dia = mellemgulvet ~ trækker sig sammen, når du ånder ind
 lung = lungen ~ er blød og fuld af luft
 trach = luftrøret ~ holdes åbent af brusk
 bron = bronkien ~ fordeler luften
 alv = alveolen ~ her går ilt over i blodet
blodkar = sg-vessel | Blodet ude ved cellerne
 art = arterien ~ har en tyk væg og højt tryk
 cap = kapillæret ~ er så tyndt, at stoffer kan slippe igennem
 vein = venen ~ har klapper, der hindrer tilbageløb
 cell = cellen ~ bruger ilt og glukose
 dif = udvekslingen ~ ilt ud, kuldioxid ind
tarmtot = sg-villus | En tarmtot i tyndtarmen
 epi = epitelet ~ er kun ét cellelag tykt
 mic = mikrovilli ~ gør overfladen enorm
 cap = kapillærerne ~ optager glukose og aminosyrer
 lac = lymfekarret ~ optager fedt
foster = sg-plac | Fosteret i livmoderen
 ute = livmoderen ~ er en stærk muskel
 sac = fosterhinden ~ holder på fostervandet
 flu = fostervandet ~ beskytter mod stød
 pla = moderkagen ~ bytter næring og ilt med affald
 cord = navlestrengen ~ forbinder fosteret med moderkagen
 bab = fosteret ~ er fuldbårent efter cirka 40 uger
livmoder = sg-female | Livmoder og æggestokke set forfra
 duct = æggelederen ~ her sker befrugtningen
 ov = æggestokken ~ modner ægceller og danner hormoner
 ut = livmoderen ~ her kan et foster vokse
 cer = livmoderhalsen ~ er åbningen ned mod skeden
 vag = skeden ~ fører fra livmoderen ud af kroppen
atom = atom | Atomets dele
 shell = elektronskallen ~ her bevæger elektronerne sig
 nuc = kernen ~ rummer næsten al massen
 pro = protonen ~ er positivt ladet
 neu = neutronen ~ har ingen ladning
 ele = elektronen ~ er negativt ladet og meget let
destillation = sg-distil | Destillation
 flask = kolben ~ her koger blandingen
 ther = termometeret ~ viser dampens temperatur
 cond = svaleren ~ gør dampen flydende igen
 rec = forlaget ~ opsamler destillatet
 heat = varmekilden ~ holder væsken i kog
kromatografi = sg-chroma | Kromatografi af tuschfarver
 paper = filterpapiret ~ suger væsken op
 solv = løsningsmidlet ~ tager farverne med sig
 start = startlinjen ~ tegnes med blyant
 front = væskefronten ~ så langt er væsken nået
 one = det rene farvestof ~ giver kun én plet
 mix = blandingen ~ deler sig i flere pletter
linse = sg-lens | Billedet i en samlelinse
 ax = den optiske akse ~ går gennem linsens midte
 obj = genstanden ~ sender lys mod linsen
 lens = samlelinsen ~ er tykkest på midten
 ray = den parallelle stråle ~ brydes gennem brændpunktet
 f = brændpunktet F ~ her samles parallelle stråler
 img = billedet ~ står på hovedet
skygge = sg-torch | Sådan opstår en skygge
 ray = strålen ~ går lige ud
 scr = væggen ~ her ses skyggen
 torch = lommelygten ~ er lyskilden
 obj = genstanden ~ stopper lyset
 sh = skyggen ~ hertil når lyset ikke
kulstof = carbon | Kulstofkredsløbet
 tree = fotosyntesen ~ henter CO₂ ud af luften
 cow = respirationen ~ sender CO₂ tilbage
 fac = forbrændingen ~ frigiver gammelt kulstof
 sea = havet ~ optager en del af vores CO₂
 dec = nedbryderne ~ nedbryder døde rester
 coal = det fossile brændsel ~ var planter og plankton for millioner af år siden
drivhus = ca-green | Drivhuseffekten
 gas = drivhusgasserne ~ vanddamp, CO₂ og metan
 land = jordoverfladen ~ bliver varmet op og sender varmestråling ud
 ice = sne og is ~ kaster meget sollys tilbage
 sun = sollyset ~ går let gennem atmosfæren
 ir = varmestrålingen fra jorden ~ optages af drivhusgasserne
 back = strålingen tilbage ~ varmer jordoverfladen ekstra
 out = strålingen ud i rummet ~ afkøler kloden
cykel = ca-bike | Teknikken i en cykel
 whe = hjulet ~ ruller med lille gnidning
 bra = bremsegrebet ~ er en vægtstang
 sea = sadlen ~ skal stilles i den rigtige højde
 cha = kæden ~ overfører kraften til baghjulet
 rea = det bageste tandhjul ~ et mindre hjul giver et tungere gear
 fro = det forreste tandhjul ~ drejes af pedalerne
vindmolle = ie-turbine | Inde i en vindmølle
 blade = vingen ~ fanger vindens energi
 hub = navet ~ samler de tre vinger
 gear = gearkassen ~ sætter omdrejningerne op
 shaft = akslen ~ overfører rotationen
 gen = generatoren ~ laver bevægelse om til strøm
 tow = tårnet ~ løfter møllen op, hvor det blæser mere
 cab = kablet ~ fører strømmen ned og ud i elnettet
kraftmaaler = sg-spring | En kraftmåler
 spr = fjederen ~ strækkes af kraften
 ptr = viseren ~ peger på kraften
 sca = skalaen ~ er inddelt i newton (N)
 hook = krogen ~ her hænger du genstanden
 load = loddet ~ trækker nedad med sin tyngdekraft
mitose = ca-mitosis | Fire trin i mitosen
 pro = profase ~ kromosomerne bliver synlige
 met = metafase ~ kromosomerne ligger på række i midten
 ana = anafase ~ søsterkromatiderne trækkes fra hinanden
 tel = telofase ~ to nye kerner dannes
organeller = ca-energy | Mitokondrie og grønkorn
 mout = mitokondriets ydre membran ~ er glat
 min = den foldede indre membran ~ her ligger elektrontransportkæden
 mat = matrix ~ her kører citronsyrecyklus
 cout = grønkornets membran ~ omgiver grønkornet
 str = stroma ~ her bygges sukker i Calvincyklussen
 gra = thylakoiderne ~ her fanges lyset
elektromagnet = in-emag | En elektromagnet
 nail = jernsømmet ~ gør magnetfeltet meget stærkere
 coil = spolen ~ danner et magnetfelt, når der går strøm
 clip = papirclipsene ~ falder af, når strømmen brydes
 bat = batteriet ~ driver strømmen
 sw = kontakten ~ tænder og slukker magneten
elmotor = sg-motor | En jævnstrømsmotor
 n = nordpolen ~ feltet går herfra
 s = sydpolen ~ feltet går hertil
 coil = strømsløjfen ~ drejes af magnetiske kræfter
 com = kommutatoren ~ vender strømmen hver halve omgang
 br = kullene (børsterne) ~ giver kontakt til den drejende del
 bat = batteriet ~ leverer strømmen
trafo = sg-trans | En transformer, der sænker spændingen
 core = jernkernen ~ leder magnetfeltet
 pri = primærspolen ~ har mange vindinger
 sec = sekundærspolen ~ har færre vindinger
 in = spændingen ind ~ skal være vekselspænding
 load = apparatet ~ får den lave spænding
guldfolie = nz-foil | Rutherfords guldfolieforsøg
 src = strålekilden ~ udsender alfapartikler
 foil = guldfoliet ~ er kun få hundrede atomer tykt
 st = lige igennem ~ næsten alle partikler: atomet er mest tomrum
 small = en lille afbøjning ~ partiklen kom tæt på en kerne
 back = kastet tilbage ~ meget få ramte en lille, tung kerne
 scr = skærmen ~ blinker, når den bliver ramt
raffinaderi = sg-frac | Råolie skilles på et raffinaderi
 gas = gasserne ~ har de korteste molekyler
 pet = benzinen ~ bruges i biler
 ker = petroleummet ~ bliver til flybrændstof
 die = dieselolien ~ bruges i lastbiler
 lub = smøreolien ~ koger først ved høj temperatur
 bit = bitumenet ~ bliver til asfalt
 cru = råolien ~ varmes op, før den ledes ind
bolge = wave | En tværbølge
 cr = bølgetoppen ~ det højeste punkt
 tr = bølgedalen ~ det laveste punkt
 am = amplituden ~ største udsving fra midterlinjen
 wl = bølgelængden ~ fra top til top
gryde = id-dapur | Varme i en gryde
 api = varmekilden ~ leverer energien
 pan = grydens bund ~ leder varmen til vandet
 air = vandet, der cirkulerer ~ varmt vand stiger, koldt synker
 gag = håndtaget ~ er lavet af en dårlig varmeleder
 rad = varmestrålingen ~ kan mærkes på afstand
soebrise = in-breeze | Søbrise ved stranden
 land = stranden ~ bliver hurtigt varm
 sea = havet ~ varmes langsomt op
 up = den varme luft ~ stiger til vejrs over land
 bre = søbrisen ~ kølig luft blæser ind fra havet
 top = returstrømmen ~ går ud over havet højt oppe
jordskaelv = ph-lindol | Et jordskælv
 fault = forkastningen ~ her glider klippen
 foc = hypocentret ~ her begynder skælvet
 epi = epicentret ~ ligger lige over på overfladen
 wave = de seismiske bølger ~ breder sig i alle retninger
 house = huset ~ ryster mest tæt på epicentret
antistof = in-antib | Et antistof og et antigen
 hvy = de tunge kæder ~ danner et Y
 lgt = de lette kæder ~ sidder yderst på armene
 bind = bindingsstedet ~ passer til ét bestemt antigen
 ss = disulfidbroen ~ holder kæderne sammen
 ag = antigenet ~ sidder på overfladen af det fremmede
jord = ca-soil | Jordlagene på en mark
 lit = førnen ~ visne blade og strå
 top = muldlaget ~ er mørkt og fuldt af liv
 worm = regnormen ~ lufter og blander jorden
 sub = underjorden ~ får stoffer, der siver ned
 par = moræneleret ~ blev lagt af gletsjerne i istiden
 bed = kalken ~ ligger under en stor del af landet
nefron = ca-nephron | Et nefron i nyren
 glo = glomerulus ~ her presses væske ud af blodet
 bow = Bowmans kapsel ~ opsamler filtratet
 pct = den proksimale tubulus ~ henter glukose og det meste af vandet tilbage
 loh = Henles slynge ~ gør vævet omkring saltholdigt
 dct = den distale tubulus ~ finjusterer salte og pH
 col = samlerøret ~ optager mere vand, når der er ADH
galvanisk = ca-galv | Et galvanisk element: zink og kobber
 zns = zinksulfatopløsningen ~ får flere zinkioner
 cus = kobbersulfatopløsningen ~ bliver mindre blå
 an = zinkelektroden ~ er anode og opløses
 cat = kobberelektroden ~ er katode og bliver tykkere
 sb = saltbroen ~ udligner ladningen med ioner
 wir = ledningen ~ fører elektroner fra zink til kobber
forkobring = sg-cellz | En ske får kobber på ved elektrolyse
 sol = kobbersulfatopløsningen ~ indeholder kobberioner
 an = kobberstangen ~ er anode og opløses
 cat = skeen ~ er katode og får et lag kobber
 bat = strømforsyningen ~ tvinger reaktionen i gang
 ion = kobberionen ~ vandrer mod skeen
dobbeltspalte = in-ydse | Youngs dobbeltspalte
 src = den første spalte ~ gør lyset ensartet
 two = de to spalter ~ udsender bølger i takt
 wav = bølgerne ~ lægges oven i hinanden
 scr = skærmen ~ viser et stribemønster
 br = den lyse stribe ~ vejforskellen er et helt antal bølgelængder
 dk = den mørke stribe ~ bølgerne slukker hinanden
hydraulik = ca-lift | En hydraulisk billift
 fl = olien ~ fører trykket videre til alle sider
 sp = det lille stempel ~ kræver en lille kraft
 fo = kraften ~ trykker det lille stempel ned
 bp = det store stempel ~ giver en stor kraft
 car = bilen ~ løftes kun et lille stykke
fag = id-fag | En bakteriofag på en bakterie
 kap = kapsidet ~ en skal af proteiner
 dna = arvematerialet ~ sprøjtes ind i bakterien
 leh = halsen ~ forbinder hoved og hale
 eko = halen ~ trækker sig sammen ved infektionen
 ser = halefibrene ~ genkender bakteriens overflade
 bak = bakterien ~ er værtscelle
operon = in-lacop | Lac-operonet i E. coli
 i = genet i ~ koder for repressoren
 p = promotoren ~ her binder RNA-polymerase sig
 o = operatoren ~ her binder repressoren sig
 rep = repressoren ~ blokerer, når der ikke er laktose
 z = lacZ ~ koder for enzymet, der spalter laktose
 y = lacY ~ koder for proteinet, der lukker laktose ind
 a = lacA ~ det tredje gen i operonet
kompost = in-compost | Inde i en kompostbeholder
 cov = låget ~ holder på varmen
 kit = de grønne rester ~ giver kvælstof
 dry = de visne blade ~ giver kulstof og luft
 wor = ormene ~ æder og blander
 com = den færdige kompost ~ er mørk og dufter af skov
kernen = earth | Jordens indre
 crust = jordskorpen ~ det tyndeste lag
 man = kappen ~ det tykkeste lag
 out = den ydre kerne ~ flydende jern og nikkel
 in = den indre kerne ~ fast og varmest
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC["dk-" + new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
RD, BL, GN, SAND = "#d1495b", "#2f7fc0", "#2f8f57", "#ecd9a6"
# ---- Vadehavet ved lavvande
PIC["dk-vadehav"] = ("Vadehavet ved lavvande", R(0, 0, 360, 96, "#e3f0f8", 0) + P("M0,96H360V240H0Z", "#cdb98f", 0), [
 ("dig", "diget", "beskytter marsken mod stormflod", P("M0,96L34,56H56L104,96Z", "#8dbb6a"), 46, 38), ("pri", "prielen", "en rende, hvor vandet løber ind og ud med tidevandet", P("M118,96Q150,116 128,142Q110,166 150,182Q180,196 172,240H214Q220,190 184,172Q152,160 170,138Q192,116 162,96Z", "#7fb8dc", 2), 196, 218),
 ("san", "sandormen", "bor i et U-formet rør og laver små sandpølser", P("M42,150V196Q42,212 58,212Q74,212 74,196V150", "none", 8, "#b0614c") + P("M34,148q6,-10 12,-2q6,-10 12,2Z", "#b39c6d", 1.8), 58, 230), ("fug", "vadefuglen", "stikker det lange næb ned efter føde", E(272, 92, 22, 13, "#a58d70", 2.2) + E(296, 78, 8, 8, "#a58d70", 2.2) + P("M303,80L328,96", "none", 3.4, "#d1762b") + P("M266,104V126M278,104V126", "none", 2.8), 286, 52),
 ("mus", "blåmuslingerne", "filtrerer vandet for plankton", "".join(P("M%d,%dq10,-14 20,0q-10,8 -20,0Z" % a, "#3d4d73", 1.6) for a in ((250, 172), (268, 180), (286, 170), (262, 192), (282, 190))), 280, 214), ("sae", "sælen", "hviler på sandbanken", P("M296,140Q312,126 338,132Q350,126 354,132Q350,142 340,144Q316,152 290,148Z", "#7b8791", 2), 322, 118)])
# ---- istidslandskabet
PIC["dk-istid"] = ("Sådan formede isen Jylland", R(0, 0, 360, 240, "#e6f1f8", 0), [
 ("gle", "gletsjeren", "skubbede ler, sand og sten foran sig", P("M200,30Q290,18 360,14V120H176Q178,64 200,30Z", "#d6ecf8"), 288, 66), ("ran", "randmorænen", "en bakkekam langs isens kant, fx ved Dollerup", P("M128,122Q152,72 178,84Q190,96 196,122Z", "#a98b66"), 150, 60), ("sme", "smeltevandssletten", "sandet blev skyllet ud, så vestjysk jord er sandet", P("M0,122H130L128,146H0Z", "#ecd9a6"), 62, 106),
 ("bak", "bakkeøen", "gammelt landskab, som isen ikke dækkede sidst", P("M8,122Q36,98 76,122Z", "#c0b07a"), 44, 84), ("bun", "bundmorænen", "fed, leret jord under isen – god til hvede", P("M196,120H360V160H190Z", "#8f6f4c"), 280, 142), ("vst", "vandrestenen", "blev båret hertil fra Norge eller Sverige", E(228, 148, 13, 9, "#8d959c", 2.4), 218, 182), ("kal", "kalken", "er meget ældre end istiden", P("M0,146H128L190,160H360V240H0Z", "#f3f1e6", 2), 90, 212)])
# ---- grundvand og vandværk
PIC["dk-vandvaerk"] = ("Fra regn til vandhane", R(0, 0, 360, 92, "#e3f0f8", 0), [
 ("reg", "regnen", "siver langsomt ned gennem jorden", "".join(P("M%d,%dl-5,16" % (x, y), "none", 3.4, BL) for x, y in ((30, 26), (50, 40), (72, 24), (92, 42), (40, 58), (80, 60))) + HIT(62, 46, 44, 30), 62, 12), ("jor", "jordlagene", "ler og sand filtrerer vandet", P("M0,92H360V160H0Z", "#b99467", 2), 62, 128), ("gru", "grundvandet", "ligger i sand eller kalk og er ofte årtier gammelt", P("M0,160H360V212H0Z", "#8cc4e6", 2) + "".join(E(x, y, 3, 3, "#ecd9a6", .8) for x in range(12, 360, 22) for y in (172, 188, 202)), 70, 186),
 ("bor", "boringen", "pumper grundvandet op", R(150, 70, 14, 130, "#9aa5ad", 2.4) + R(140, 58, 34, 18, "#d1495b", 2.4), 186, 118), ("ilt", "iltningen", "luft i vandet fjerner jern, mangan og lugt", R(186, 44, 56, 48, "#dfe9ef", 2.6) + P("M192,54q8,-6 15,0t15,0t15,0M192,66q8,-6 15,0t15,0t15,0", "none", 3, BL), 214, 28), ("fil", "sandfilteret", "fanger de rustfarvede flager", R(248, 52, 50, 40, "#ecd9a6", 2.6) + P("M248,64H298", "none", 3, "#b5703a"), 274, 112), ("han", "vandhanen", "drikkevandet er som regel ikke tilsat klor", P("M314,92V52H340V64", "none", 8, "#7f8b94") + P("M340,70v12", "none", 4, BL), 326, 36)])
# ---- fjernvarme
PIC["dk-fjernvarme"] = ("Kraftvarme og fjernvarme", R(0, 0, 360, 176, "#e9f2f7", 0) + R(0, 176, 360, 64, "#b99467", 0), [
 ("bra", "brændslet", "affald, halm eller træflis", P("M6,176V146L28,132L50,146V176Z", "#d9b25c"), 28, 118), ("ked", "kedlen", "varmer vandet til damp", R(58, 86, 46, 90, "#d9674f") + P("M70,164Q60,142 80,124Q80,140 92,138Q102,160 86,166Z", "#f6c33d", 2), 82, 68), ("tur", "turbinen og generatoren", "dampen giver først strøm", E(136, 126, 22, 22, "#9fb3bd") + P("M136,106V146M116,126H156M122,112L150,140M150,112L122,140", "none", 2.6), 140, 88),
 ("vek", "varmeveksleren", "restvarmen går over i fjernvarmevandet", R(172, 104, 34, 72, "#f0a24a") + P("M178,114h22l-22,14h22l-22,14h22l-22,14h22", "none", 2.6), 204, 78), ("fre", "det varme fremløb", "isolerede rør fører varmt vand ud til byen", P("M206,192H318V160", "none", 9, RD), 232, 204), ("ret", "returløbet", "det afkølede vand løber tilbage", P("M190,222H338V160", "none", 9, BL), 100, 222), ("rad", "radiatoren", "varmer stuen", P("M282,112L320,78L358,112V176H282Z", "#f7ead6") + "".join(R(x, 134, 8, 28, "#fff", 2) for x in (302, 312, 322, 332)), 320, 60)])
# ---- iltsvind
PIC["dk-iltsvind"] = ("Iltsvind i en fjord", R(0, 0, 360, 60, "#e3f0f8", 0) + P("M0,84H132L196,196H360V240H0Z", "#b99467", 0), [
 ("mar", "marken", "overskud af gødning siver ud som nitrat", P("M0,40H104L132,84H0Z", "#c8d66e") + "".join(P("M%d,40v-12" % x, "none", 3, "#d9b25c") for x in range(10, 104, 12)), 52, 68), ("alg", "algerne", "vokser eksplosivt og gør vandet grønt", P("M118,62H360V96H138Z", "#8dbb4f", 2) + "".join(E(x, 80, 5, 4, "#4f8a2c", 0) for x in range(152, 356, 18)), 250, 44), ("spr", "springlaget", "varmt vand ligger som et låg over koldt, salt vand", P("M138,96H360V116H150Z", "#8cc4e6", 2) + P("M146,106H360", "none", 2.4, "#fff"), 300, 106),
 ("bun", "bundvandet", "får ingen ny ilt, når det er stille vejr", P("M150,116H360V196H196Z", "#3f6f95", 2), 288, 146), ("bak", "bakterierne", "bruger ilten, når de nedbryder døde alger", "".join(E(x, y, 6, 3.4, "#d8b4e6", 1) for x, y in ((212, 184), (232, 188), (252, 184), (272, 189), (292, 185), (312, 188))), 262, 212), ("fis", "den døde fladfisk", "dyrene ved bunden kan ikke flygte hurtigt nok", E(214, 158, 20, 9, "#a08d6c", 2) + P("M233,158l13,-8v16Z", "#a08d6c", 2) + P("M202,153l6,6m0,-6l-6,6", "none", 2), 176, 186)])
# ---- affaldssortering
_bin = lambda x, c, m: P("M%d,92H%dL%d,196H%dZ" % (x, x + 52, x + 47, x + 5), c) + R(x - 3, 80, 58, 13, c) + m
PIC["dk-sortering"] = ("Affaldssortering og pant", R(0, 0, 360, 240, "#eef3f8", 0) + P("M0,196H360V240H0Z", "#c5ccd4", 0), [
 ("mad", "madaffald", "bliver til biogas og gødning", _bin(8, "#3f9a4f", P("M22,146q12,-26 24,0q-12,10 -24,0Z", "#f1d2b0", 2) + P("M34,130v-10", "none", 2.6, "#4f7a34")), 34, 218), ("pap", "papir og pap", "bliver til nye æsker", _bin(80, "#3f7fc4", P("M94,112H118V152H94Z", "#e6d3ae", 2)), 106, 66), ("pla", "plast og drikkekartoner", "sorteres og smeltes om", _bin(152, "#7d57a8", P("M168,122L178,110L190,122V160H168Z", "#f4f8fa", 2)), 178, 218),
 ("gla", "glas", "kan smeltes om igen og igen", _bin(224, "#5fae8f", P("M243,112H257V120Q264,128 264,138V158H236V138Q236,128 243,120Z", "#e2f3ea", 2)), 250, 66), ("pan", "pantautomaten", "flasker mærket A, B eller C giver pengene tilbage", R(296, 60, 56, 136, "#4b5a66") + E(324, 104, 15, 15, "#1f2930", 2) + R(306, 70, 36, 12, "#9bdca8", 1.6) + TX(324, 150, "A B C", 12, "#fff"), 310, 218)])
# ---- klint
PIC["dk-klint"] = ("Stevns Klint fortæller om dinosaurernes tid", R(0, 0, 360, 240, "#dcecf6", 0) + P("M190,226Q250,214 360,226V240H190Z", "#7fb8dc", 0), [
 ("mor", "moræneleret", "kom med isen – det yngste lag", P("M0,26Q100,18 206,30L212,58H0Z", "#a98b66"), 96, 42), ("bry", "bryozokalken", "bygget af små havdyr efter katastrofen", P("M0,58H212L236,64L232,108H0Z", "#efe6c4"), 100, 84), ("fis", "fiskeleret", "et tyndt, mørkt lag med iridium fra en meteorit", P("M0,108H232L226,120H0Z", "#4a443c"), 288, 112), ("skr", "skrivekridtet", "blødt og hvidt, dannet af mikroskopiske alger", P("M0,120H214L202,226H0Z", "#fbfbf6"), 70, 150),
 ("fli", "flinten", "sorte knolde på rad i kridtet", "".join(E(x, y, 9, 5, "#2c2f33", 0) for x, y in ((24, 182), (56, 186), (90, 181), (124, 187), (158, 182), (40, 212), (76, 210), (112, 214), (148, 210))), 238, 182)])
# ---- frøens liv i vandhullet
PIC["dk-vandhul"] = ("Frøens liv i vandhullet", R(0, 0, 360, 240, "#dff0f6", 0) + P("M0,70H360V240H0Z", "#9fd0e4", 0), [
 ("aeg", "æggene", "ligger i en klump gelé i marts og april", "".join(E(x, y, 13, 13, "#e8f6fb", 1.4) + E(x, y, 4, 4, "#22282c", 0) for x, y in ((40, 114), (60, 106), (80, 116), (50, 132), (72, 134))), 60, 164), ("hal", "haletudsen", "ånder med gæller og spiser alger", E(166, 118, 15, 11, "#4b5a50", 2) + P("M180,118q18,-14 34,2q-18,8 -34,-2Z", "#6d7f72", 2), 186, 150), ("ben", "haletudsen med ben", "bagbenene kommer først", E(264, 130, 15, 11, "#5f7a4c", 2) + P("M278,130q16,-10 26,2q-14,6 -26,-2Z", "#7d9a68", 2) + P("M272,140q8,12 18,8M262,142q-2,12 8,14", "none", 3, "#3f5a30"), 286, 170),
 ("voj", "den voksne frø", "ånder med lunger og gennem huden", E(300, 58, 28, 16, "#6fa04a", 2.4) + E(278, 42, 8, 8, "#6fa04a", 2.2) + E(278, 42, 3, 3, "#111", 0) + P("M316,68q18,4 14,-14M290,72q-4,8 -14,8", "none", 4, "#4f7a34"), 226, 44)])
_sp = lambda x, y, k=1: P("M%d,%dV%d" % (x, y + 26 * k, y + 36 * k), "none", 5, "#7a5230") + P("M%d,%dl%d,%dh%dz" % (x, y - 30 * k, 18 * k, 58 * k, -36 * k), "#3f7d4a", 2)
def _swap(pic, part, d): PIC[pic] = PIC[pic][:2] + ([q[:3] + (d,) + tuple(q[4:]) if q[0] == part else q for q in PIC[pic][2]],) + tuple(PIC[pic][3:])
_swap("dk-soebrise", "land", P("M0 176Q90 150 190 190V240H0Z", "#ecd9a6", 2.4) + "".join(P("M%d,%dq-3,-14 -8,-18M%d,%dq0,-14 2,-20M%d,%dq4,-10 9,-14" % (x, y, x, y, x, y), "none", 2.6, "#6f9a4c") for x, y in ((24, 170), (52, 164), (84, 162))))
WEB = {
 "dk-hav-net": (["Planteplankton@plankton; Ålegræs@grass", "Vandlopper@shrimp; Strandsnegle@snail", "Sild@fish; Strandkrabbe@crab", "Torsk@fish; Marsvin@whale"], "Planteplankton>Vandlopper Ålegræs>Strandsnegle Vandlopper>Sild Strandsnegle>Strandkrabbe Sild>Torsk Sild>Marsvin Strandkrabbe>Torsk"),
 "dk-skov-net": (["Bøg@leaf; Anemone@flower", "Larve@caterpillar; Skovmus@mouse; Rådyr@deer", "Musvit@bird; Ræv@fox", "Spurvehøg@hawk; Ulv"], "Bøg>Larve Bøg>Skovmus Anemone>Rådyr Bøg>Rådyr Larve>Musvit Skovmus>Ræv Musvit>Spurvehøg Rådyr>Ulv"),
 "dk-so-net": (["Alger@plankton; Vandpest@leaf", "Dafnie@shrimp; Damsnegl@snail", "Skalle@fish; Guldsmedelarve", "Gedde@fish; Odder@otter"], "Alger>Dafnie Vandpest>Damsnegl Alger>Damsnegl Dafnie>Guldsmedelarve Dafnie>Skalle Damsnegl>Skalle Guldsmedelarve>Skalle Skalle>Gedde Skalle>Odder"),
 "dk-vade-net": (["Kiselalger@plankton; Planterester@leaf", "Blåmusling; Sandorm@worm; Dyndsnegl@snail", "Edderfugl@duck; Strandskade@bird; Kutling@fish", "Havørn@hawk; Sæl@seal"], "Kiselalger>Blåmusling Kiselalger>Dyndsnegl Planterester>Sandorm Blåmusling>Edderfugl Sandorm>Strandskade Dyndsnegl>Kutling Edderfugl>Havørn Kutling>Sæl"),
}
import pics_sci
C = """heating | tid → | temperatur | Is varmes jævnt op. Træk prikken hen, hvor isen <b>smelter</b>. ~ Mens isen smelter, er der 0 °C hele tiden. Det er det første vandrette stykke. | Is varmes jævnt op. Træk prikken hen, hvor vandet <b>koger</b>. ~ Mens vandet koger, er der 100 °C hele tiden. Det er det andet vandrette stykke. | Is varmes jævnt op. Træk prikken hen, hvor alt er <b>flydende vand</b>. ~ Mellem de to vandrette stykker er alt flydende, og temperaturen stiger.
cooling | tid → | temperatur | Smeltet stearin køler af. Træk prikken hen, hvor stearinen <b>størkner</b>. ~ Mens den størkner, står temperaturen næsten stille, og linjen er vandret. | Smeltet stearin køler af. Træk prikken hen, hvor al stearinen er <b>fast</b>. ~ Efter det vandrette stykke er alt fast, og temperaturen falder igen.
logistic | tid → | antal individer | Træk prikken hen, hvor populationen <b>vokser hurtigst</b>. ~ Midt på er kurven stejlest: mange forældre og stadig nok føde. | Træk prikken hen, hvor populationen når <b>bæreevnen</b>. ~ Kurven flader ud: Der fødes omtrent lige så mange, som der dør.
exo | reaktionsforløb → | energi | Træk prikken til <b>reaktanterne</b>. ~ Reaktanterne står til venstre. | Træk prikken til toppen af <b>aktiveringsenergien</b>. ~ Højden fra reaktanterne til toppen er aktiveringsenergien. | Træk prikken til <b>produkterne</b>. ~ Produkterne ligger lavere end reaktanterne, så reaktionen er exoterm.
enzyme | temperatur (°C) | enzymaktivitet | Træk prikken til <b>optimum</b> for et enzym fra mennesket. ~ Det virker bedst tæt på kropstemperaturen. | Træk prikken hen, hvor enzymet <b>denaturerer</b>. ~ Varmen ændrer formen på det aktive sted, så substratet ikke passer længere. | Træk prikken hen, hvor enzymet er <b>langsomt, fordi det er koldt</b>. ~ Ved lav temperatur støder molekylerne sjældent sammen.
lightrate | lysstyrke → | fotosyntesens hastighed | Træk prikken hen, hvor <b>lyset</b> er den begrænsende faktor. ~ Hvor kurven stiger, giver mere lys hurtigere fotosyntese. | Træk prikken hen, hvor <b>noget andet end lyset</b> begrænser. ~ Hvor kurven er flad, mangler der for eksempel CO₂ eller varme.
rate | tid → | dannet gas | Træk prikken hen, hvor reaktionen er <b>hurtigst</b>. ~ I starten er koncentrationen af reaktanter størst og kurven stejlest. | Træk prikken hen, hvor reaktionen er <b>slut</b>. ~ Kurven er vandret: Der dannes ikke mere gas.
titr | tilsat NaOH-opløsning → | pH | En stærk syre titreres med en stærk base. Træk prikken til <b>ækvivalenspunktet</b>. ~ Midt i det stejle spring er al syren neutraliseret. For stærk syre og stærk base er pH da 7. | En stærk syre titreres med en stærk base. Træk prikken hen, hvor der stadig er <b>meget syre tilbage</b>. ~ Før springet er der overskud af syre, så pH er lav.
keeling | år | CO₂ i luften (ppm) | Træk prikken hen, hvor indholdet første gang når cirka <b>400 ppm</b>. ~ Målestationen på Mauna Loa viste cirka 400 ppm omkring 2014–2015. | Træk prikken hen, hvor indholdet var cirka <b>350 ppm</b>. ~ Det var i slutningen af 1980'erne. I 1960 var det cirka 317 ppm.
glucose | tid → | blodsukker | Du spiser et måltid. Træk prikken hen, hvor der er brug for <b>mest insulin</b>. ~ Blodsukkeret er højest efter måltidet. Insulin får cellerne til at optage glukose, så niveauet falder. | Du spiser et måltid. Træk prikken hen, hvor niveauet er <b>normalt igen</b>. ~ Negativ feedback bringer niveauet tilbage, hvor det startede.
action | tid (ms) | membranpotentiale (mV) | Træk prikken til <b>hvilepotentialet</b>. ~ Indersiden af cellen er cirka −70 mV i forhold til ydersiden. | Træk prikken hen, hvor natriumioner <b>strømmer ind</b> (depolarisering). ~ Natriumkanalerne er åbne, og potentialet stiger brat. | Træk prikken hen, hvor kaliumioner <b>strømmer ud</b> (repolarisering). ~ Kaliumkanalerne åbner, og potentialet falder igen.
terminal | tid → | fart | En faldskærmsudspringer springer ud. Træk prikken hen, hvor hun første gang falder med <b>konstant fart</b>. ~ Luftmodstanden er blevet lige så stor som tyngdekraften. | En faldskærmsudspringer springer ud. Træk prikken hen, hvor <b>skærmen åbner sig</b>. ~ Farten falder brat, fordi luftmodstanden bliver meget større.
predprey | tid → | antal dyr | Blå kurve: byttedyr. Rød kurve: rovdyr. Træk prikken på den blå kurve hen, hvor der er <b>flest byttedyr</b>. ~ Det er toppen af den blå kurve. Lidt senere topper rovdyrene også, for da har de rigeligt med føde. | Blå kurve: byttedyr. Rød kurve: rovdyr. Træk prikken på den blå kurve hen, hvor der er <b>færrest byttedyr</b>. ~ Rovdyrene har taget mange. Snart mangler de selv føde og bliver færre.
equil | tid → | koncentration | Blå: reaktant. Rød: produkt. Træk prikken hen, hvor reaktionen har nået <b>ligevægt</b>. ~ Begge kurver er vandrette: Reaktionerne går lige hurtigt i begge retninger. | Blå: reaktant. Rød: produkt. Træk prikken hen, hvor <b>reaktionen mod højre er hurtigst</b>. ~ I starten er der mest reaktant, og kurven er stejlest.
bind | antal nukleoner → | bindingsenergi pr. nukleon | Træk prikken til de <b>mest stabile</b> kerner. ~ Kurven topper tæt ved jern. | Træk prikken til kerner, der kan give energi ved <b>fusion</b>. ~ Meget lette kerner rykker op ad den stejle del, når de smelter sammen. | Træk prikken til kerner, der kan give energi ved <b>fission</b>. ~ Meget tunge kerner rykker op ad kurven, når de spaltes.
endo | reaktionsforløb → | energi | Træk prikken til <b>produkterne</b>. ~ Produkterne ligger højere end reaktanterne: Der er optaget energi, og reaktionen er endoterm. | Træk prikken til <b>toppen af energibarrieren</b>. ~ Højden fra reaktanterne til toppen er aktiveringsenergien."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv %s %d %d" % (n, len(q), len(c["c"])))
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["dk-" + n] = c
from pics_sci_de import cv
CV["dk-daglaengde"] = cv("Måned", "Daglængde (timer)", [[0, 12], [12, 24], [25, 52], [38, 86], [47, 96], [56, 86], [72, 50], [86, 20], [97, 8], [100, 12]], [["Danmark gennem et år. Træk prikken hen, hvor dagen er <b>længst</b>.", 43, 51, "Sommersolhverv er omkring den 21. juni. Så er dagen godt 17 timer lang i Danmark."], ["Danmark gennem et år. Træk prikken til efterårsjævndøgn, hvor <b>dag og nat er omtrent lige lange</b>.", 68, 77, "Omkring den 22.–23. september er dagen cirka 12 timer overalt på Jorden."], ["Danmark gennem et år. Træk prikken hen, hvor dagen er <b>kortest</b>.", 93, 99, "Vintersolhverv er omkring den 21.–22. december. Så er dagen kun cirka 7 timer lang."]], sm=1, xt=[[0, "jan"], [25, "apr"], [50, "jul"], [75, "okt"], [100, "jan"]])
