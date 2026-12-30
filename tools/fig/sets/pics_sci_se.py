# -*- coding: utf-8 -*-
"""Sverige (Lgr22 NO, biologi, fysik, kemi and Gy25): drawings that other countries use too, with the words of Swedish schoolbooks, and own drawings
(a lake under ice, the belts of the Swedish mountains, the layers of the Baltic, sorting waste, a moose, the three-point seat belt, a warm house, the aurora, a blast furnace), food webs and curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ i luften", "solar eclipse": "solförmörkelse", "lunar eclipse": "månförmörkelse", "right side": "höger sida", "left side": "vänster sida"}
T = """
se-sinnen = fr-sens | Våra sinnen
 peau = huden ~ känner värme, kyla och beröring
 yeux = ögonen ~ tar emot ljus
 nez = näsan ~ känner lukter
 langue = tungan ~ känner smaker
 oreilles = öronen ~ tar emot ljud
 chev = håret ~ värmer huvudet men känner inget själv
se-kropp = body | Min kropp
 head = huvudet ~ skyddar hjärnan
 neck = halsen ~ gör att du kan vrida huvudet
 arm = armen ~ sträcker sig och lyfter
 shoulder = axeln ~ fäster armen vid kroppen
 chest = bröstkorgen ~ skyddar hjärtat och lungorna
 tummy = magen ~ här finns magsäcken och tarmarna
 elbow = armbågen ~ böjer armen
 hand = handen ~ griper om saker
 leg = benet ~ går, springer och hoppar
 knee = knäet ~ böjer benet
 foot = foten ~ håller dig stadigt på marken
se-vaxt = plant | En blomväxt
 root = roten ~ tar upp vatten och håller växten fast
 stem = stjälken ~ leder vatten upp till bladen
 leaf = bladet ~ fångar ljus och gör socker
 flower = blomman ~ här bildas fröna
se-trad = tree | Ett lövträd
 ro = rötterna ~ suger upp vatten ur jorden
 tr = stammen ~ bär hela kronan
 br = grenarna ~ håller upp bladen mot ljuset
 le = löven ~ blir gula och faller av på hösten
se-insekt = insect | En insekt
 ant = antennerna ~ känner dofter och beröring
 leg = sex ben ~ sitter tre på varje sida
 abd = bakkroppen ~ är den bakersta delen
 tho = mellankroppen ~ här sitter ben och vingar fast
 head = huvudet ~ har ögon och mundelar
 wing = vingen ~ används för att flyga
se-fagel = bird | En fågel
 tail = stjärten ~ hjälper fågeln att styra och bromsa
 leg = benet ~ griper om grenen
 bod = fjädrarna ~ håller kroppen varm och torr
 wing = vingen ~ trycker undan luften
 head = huvudet ~ har ett öga på varje sida
 beak = näbben ~ visar med sin form vad fågeln äter
se-fisk = fish | En fisk
 tail = stjärtfenan ~ driver fisken framåt
 dor = ryggfenan ~ hjälper fisken att hålla balansen
 bod = fjällen ~ skyddar kroppen
 gill = gälarna ~ tar upp syre ur vattnet
 eye = ögat ~ saknar ögonlock
 mo = munnen ~ här kommer vatten och mat in
se-ko = ie-cow | En ko på sommarbete
 tail = svansen ~ viftar bort flugor
 body = buken ~ rymmer en mage med fyra delar
 leg = benen ~ bär ett mycket tungt djur
 hoof = klövarna ~ är två hårda tår på varje fot
 udd = juvret ~ här bildas mjölken
 head = mulen ~ betar gräs
 ear = örat ~ kan vridas mot ljudet
se-skog = de-wald | Skogens skikt
 bod = marken ~ här lever maskar, svampar och bakterier
 moos = bottenskiktet ~ är mossor och lavar
 kraut = fältskiktet ~ är blåbärsris, gräs och örter
 strauch = buskskiktet ~ är buskar och unga träd
 baum = trädskiktet ~ är de höga trädens kronor
se-sjo = de-teich | Från stranden ut i sjön
 ufer = stranden ~ är fuktig jord med starr och al
 rohr = vassen ~ gömmer fåglarnas bon
 seero = näckrosen ~ har blad som flyter på ytan
 tauch = vattenpesten ~ växer helt under vattnet
 frei = det öppna vattnet ~ här svävar plankton
 schl = bottenslammet ~ här arbetar nedbrytarna
se-fro = seed | En böna inuti
 coat = fröskalet ~ skyddar fröet
 food = hjärtbladet ~ är fullt av näring till starten
 shoot = skottanlaget ~ blir stjälk och blad
 root = rotanlaget ~ växer ut först av allt
se-blomma = flower | Blommans delar
 sepal = foderbladet ~ skyddar knoppen
 petal = kronbladet ~ lockar insekter med färg
 fil = ståndarsträngen ~ håller upp ståndarknappen
 anther = ståndarknappen ~ här bildas pollenet
 ovary = fruktämnet ~ blir till frukten
 ovule = fröämnet ~ blir till ett frö
 style = stiftet ~ förbinder märket med fruktämnet
 stigma = märket ~ är klibbigt och fångar pollen
se-blad = leaf | Ett blad i genomskärning
 cut = kutikulan ~ är ett vaxlager mot uttorkning
 up = övre epidermis ~ är genomskinlig och skyddar
 pal = palissadvävnaden ~ här sker mest fotosyntes
 sp = svampvävnaden ~ har luftrum där gaser sprids
 vein = ledningssträngen ~ leder vatten in och socker ut
 gu = slutcellerna ~ öppnar och stänger klyvöppningen
 st = klyvöppningen ~ släpper in koldioxid och ut vattenånga
se-vader = de-wetter | Skolans väderstation
 fahne = vindflöjeln ~ visar varifrån det blåser
 wsack = vindstruten ~ visar också hur hårt det blåser
 therm = termometern ~ mäter temperaturen i skuggan
 regen = regnmätaren ~ samlar upp nederbörden
se-vatten = water | Vattnets kretslopp
 sea = havet ~ härifrån avdunstar mest vatten
 gw = grundvattnet ~ rör sig långsamt under marken
 run = älven ~ för vattnet tillbaka till havet
 eva = avdunstningen ~ flytande vatten blir vattenånga
 con = kondensationen ~ vattenånga blir små droppar i moln
 pre = nederbörden ~ faller som regn, snö eller hagel
se-ljus = de-kerze | Ett brinnande stearinljus
 wachs = stearinet i fast form ~ är bränslet i lagret
 fluess = det smälta stearinet ~ sugs upp i veken
 huell = lågans yttersta del ~ är hetast, där finns mest syre
 leucht = lågans gula del ~ lyser av glödande sotkorn
 dunk = den mörka delen vid veken ~ är gas som inte har börjat brinna
 docht = veken ~ för upp bränslet till lågan
se-krets = sg-circuit | En enkel krets
 wire = ledningen ~ leder strömmen runt
 bulb = lampan ~ omvandlar elenergi till ljus och värme
 sw = strömbrytaren ~ öppnar och sluter kretsen
 bat = batteriet ~ driver strömmen
se-symboler = symbols | Symboler i kopplingsscheman
 cell = batteriet ~ ger spänning till kretsen
 batt = flera batterier i rad ~ ger högre spänning
 lamp = lampan ~ ritas som ett kryss i en ring
 so = öppen brytare ~ bryter kretsen
 motor = motorn ~ ritas som ett M i en ring
 buz = summern ~ omvandlar elenergi till ljud
se-symboler2 = symbols2 | Resistorer och mätinstrument
 res = resistorn ~ begränsar strömmen
 am = amperemetern ~ kopplas i serie
 vm = voltmetern ~ kopplas parallellt
 vr = den variabla resistorn ~ kan ställas in för hand
 ldr = fotoresistorn ~ ändrar resistans med ljuset
 di = dioden ~ släpper bara fram ström åt ett håll
se-skelett = skeleton | Människans skelett
 skull = skallen ~ skyddar hjärnan
 spine = ryggraden ~ bär upp kroppen och skyddar ryggmärgen
 ribs = revbenen ~ skyddar hjärtat och lungorna
 arm = överarmsbenet ~ går från axeln till armbågen
 pel = bäckenet ~ förbinder ryggraden med benen
 fem = lårbenet ~ är kroppens längsta ben
 shin = skenbenet ~ sitter fram på underbenet
se-tand = tooth | En tand i genomskärning
 en = emaljen ~ är kroppens hårdaste ämne
 den = tandbenet ~ är mjukare än emaljen
 pulp = pulpan ~ har nerver och blodkärl
 gum = tandköttet ~ sluter tätt runt tanden
se-djurcell = animalcell-lo | En djurcell
 cyto = cytoplasman ~ är vätskan som fyller cellen
 mem = cellmembranet ~ styr vad som går in och ut
 nuc = cellkärnan ~ innehåller arvsmassan
se-vaxtcell = plantcell-lo | En växtcell
 wall = cellväggen ~ ger cellen stadga
 cyto = cytoplasman ~ här sker många reaktioner
 mem = cellmembranet ~ ligger innanför cellväggen
 vac = vakuolen ~ är en stor blåsa med cellsaft
 nuc = cellkärnan ~ innehåller DNA
 chl = kloroplasten ~ här sker fotosyntesen
se-cell = animalcell | En djurcell i elektronmikroskop
 cyto = cytosolen ~ är vätskan mellan organellerna
 mem = cellmembranet ~ är ett dubbelt lager av fosfolipider
 nuc = cellkärnan ~ här bildas mRNA
 mit = mitokondrien ~ bildar det mesta av cellens ATP
 rib = ribosomen ~ bygger proteiner efter mRNA
se-bakterie = bacteria | En bakterie
 flag = flagellen ~ driver bakterien framåt
 wall = cellväggen ~ är målet för penicillin
 mem = cellmembranet ~ reglerar transporten in och ut
 dna = den ringformade kromosomen ~ ligger fritt utan kärna
 plas = plasmiden ~ kan bära gener för antibiotikaresistens
 rib = ribosomen ~ tillverkar proteiner
se-mikroskop = ca-scope | Ljusmikroskopet
 arm = stativet ~ här håller du när du bär mikroskopet
 eye = okularet ~ är linsen närmast ögat
 obj = objektivet ~ är linsen närmast preparatet
 foc = skärpeskruven ~ ställer in en skarp bild
 sta = objektbordet ~ här ligger preparatet
 lig = lampan ~ lyser genom preparatet
se-formorkelse = in-eclipse | Två förmörkelser
 sun = solen ~ lyser upp både jorden och månen
 m1 = månen vid nymåne ~ kan ge solförmörkelse
 um = månens skugga ~ faller bara på en liten del av jorden
 e = jorden ~ kastar en skugga bort från solen
 m2 = fullmånen ~ kan gå in i jordens skugga
se-hjarna = id-otak | Hjärnans delar
 bes = storhjärnan ~ sköter tankar, minne och viljestyrda rörelser
 kec = lillhjärnan ~ samordnar rörelser och balans
 bat = hjärnstammen ~ styr andning och hjärtrytm
 sum = ryggmärgen ~ leder signaler mellan hjärnan och kroppen
se-nervcell = neuron | En nervcell
 den = dendriterna ~ tar emot signaler från andra celler
 ax = axonet ~ leder impulsen långa sträckor
 my = myelinet ~ isolerar och gör impulsen snabbare
 body = cellkroppen ~ innehåller cellkärnan
 end = axonterminalerna ~ släpper ut signalsubstans
se-oga = eye | Ögat i genomskärning
 vit = glaskroppen ~ fyller ögat med genomskinlig gelé
 ret = näthinnan ~ har tappar och stavar
 nerve = synnerven ~ leder signalerna till hjärnan
 cor = hornhinnan ~ bryter ljuset mest
 iris = regnbågshinnan ~ ändrar pupillens storlek
 pup = pupillen ~ är öppningen som ljuset går genom
 lens = linsen ~ ställer in skärpan
se-ora = ear | Örat i genomskärning
 outer = ytterörat ~ fångar upp ljudet
 canal = hörselgången ~ leder ljudet inåt
 drum = trumhinnan ~ börjar vibrera av ljudet
 bones = hörselbenen ~ hammaren, städet och stigbygeln förstärker
 coch = snäckan ~ har hårceller som gör vibrationer till signaler
 nerve = hörselnerven ~ leder signalerna till hjärnan
se-mat = digest | Matens väg genom kroppen
 mouth = munnen ~ tuggar och blandar maten med saliv
 oes = matstrupen ~ knuffar ner maten med muskler
 liver = levern ~ bildar galla
 stom = magsäcken ~ har saltsyra och enzymet pepsin
 large = tjocktarmen ~ tar upp vatten
 small = tunntarmen ~ tar upp näringen till blodet
 rect = ändtarmen ~ här samlas avföringen
se-hjarta = heart | Hjärtat i genomskärning
 vc = hålvenen ~ för syrefattigt blod från kroppen
 ao = aortan ~ för syrerikt blod ut i kroppen
 pa = lungartären ~ för syrefattigt blod till lungorna
 ra = höger förmak ~ tar emot blod från kroppen
 la = vänster förmak ~ tar emot blod från lungorna
 rv = höger kammare ~ pumpar blod till lungorna
 lv = vänster kammare ~ har tjockast vägg och pumpar ut i kroppen
se-lungor = lungs | Andningsorganen
 nose = näshålan ~ värmer och renar luften
 dia = diafragman ~ drar ihop sig när vi andas in
 lung = lungan ~ är full av små luftblåsor
 trach = luftstrupen ~ hålls öppen av broskringar
 bron = luftröret ~ grenar sig inne i lungan
 alv = alveolen ~ här byts syre och koldioxid med blodet
se-karl = sg-vessel | Blodet vid cellerna
 art = artären ~ för blod från hjärtat
 cap = kapillären ~ är bara ett cellager tunn
 vein = venen ~ för blod tillbaka till hjärtat
 cell = kroppscellen ~ använder syre och socker
 dif = utbytet ~ sker genom diffusion
se-tarmludd = sg-villus | Ett tarmludd i tunntarmen
 epi = epitelet ~ är bara ett cellager tjockt
 mic = mikrovilli ~ gör ytan ännu större
 cap = blodkärlen ~ tar upp socker och aminosyror
 lac = lymfkärlet ~ tar upp fettet
se-foster = sg-plac | Fostret i livmodern
 ute = livmodern ~ har starka muskler
 sac = fosterhinnan ~ håller kvar vätskan
 flu = fostervattnet ~ dämpar stötar
 pla = moderkakan ~ här byts syre och näring mellan mor och foster
 cord = navelsträngen ~ förbinder fostret med moderkakan
 bab = fostret ~ växer i ungefär nio månader
se-livmoder = sg-female | Inre könsorgan med äggstockar, sett framifrån
 duct = äggledaren ~ här sker oftast befruktningen
 ov = äggstocken ~ här mognar äggen
 ut = livmodern ~ här fäster det befruktade ägget
 cer = livmodertappen ~ är livmoderns nedre öppning
 vag = slidan ~ leder från livmodern ut ur kroppen
se-atom = atom | Atomens delar
 shell = elektronskalet ~ här rör sig elektronerna
 nuc = kärnan ~ har nästan all massa
 pro = protonen ~ är positivt laddad
 neu = neutronen ~ har ingen laddning
 ele = elektronen ~ är negativt laddad och mycket lätt
se-destillation = sg-distil | Destillation
 flask = kolven ~ här kokar blandningen
 ther = termometern ~ visar ångans temperatur
 cond = kylaren ~ kyler ångan till vätska
 rec = förlaget ~ samlar upp destillatet
 heat = värmekällan ~ får vätskan att koka
se-kromatografi = sg-chroma | Kromatografi av tuschpennor
 paper = filterpappret ~ är den stationära fasen
 solv = lösningsmedlet ~ är den mobila fasen
 start = startlinjen ~ ritas med blyerts
 front = vätskefronten ~ är så långt vätskan har nått
 one = det rena färgämnet ~ ger en enda fläck
 mix = blandningen ~ delas upp i flera fläckar
se-lins = sg-lens | Bilden i en samlingslins
 ax = optiska axeln ~ går rakt genom linsens mitt
 obj = föremålet ~ står utanför brännpunkten
 lens = samlingslinsen ~ är tjockast på mitten
 ray = den parallella strålen ~ bryts genom brännpunkten
 f = brännpunkten F ~ här samlas parallellt ljus
 img = bilden ~ är upp och ner och kan fångas på en skärm
se-skugga = sg-torch | Så bildas en skugga
 ray = strålen ~ går rakt fram
 scr = skärmen ~ här syns skuggan
 torch = ficklampan ~ är ljuskällan
 obj = föremålet ~ stoppar ljuset
 sh = skuggan ~ är platsen dit ljuset inte når
se-kol = carbon | Kolets kretslopp
 tree = fotosyntesen ~ tar koldioxid ur luften
 cow = cellandningen ~ ger tillbaka koldioxid till luften
 fac = förbränningen ~ släpper ut kol som legat länge i marken
 sea = havet ~ löser och släpper ut koldioxid
 dec = nedbrytarna ~ bryter ner döda växter och djur
 coal = de fossila bränslena ~ bildades under miljontals år
se-vaxthus = ca-green | Växthuseffekten
 gas = växthusgaserna ~ tar upp och sänder ut värmestrålning
 land = marken ~ tar upp solljus och blir varm
 ice = snö och is ~ reflekterar det mesta av ljuset
 sun = solljuset ~ går till stor del genom atmosfären
 ir = värmestrålningen från marken ~ är infraröd
 back = strålningen tillbaka ~ värmer marken en gång till
 out = strålningen ut i rymden ~ kyler jorden
se-cykel = ca-bike | Tekniken i en cykel
 whe = hjulet ~ minskar friktionen mot marken
 bra = bromshandtaget ~ är en hävstång
 sea = sadeln ~ bär upp cyklisten
 cha = kedjan ~ för över kraften till bakhjulet
 rea = det bakre kugghjulet ~ driver bakhjulet
 fro = det främre kugghjulet ~ drivs av pedalerna
se-vindkraft = ie-turbine | Inuti ett vindkraftverk
 blade = rotorbladet ~ fångar vindens rörelseenergi
 hub = navet ~ håller ihop bladen
 gear = växellådan ~ ökar varvtalet
 shaft = axeln ~ överför rotationen
 gen = generatorn ~ omvandlar rörelse till elenergi
 tow = tornet ~ lyfter rotorn dit det blåser mer
 cab = kabeln ~ leder strömmen till elnätet
se-vattenkraft = nz-hydro | Ett vattenkraftverk
 lake = magasinet ~ lagrar vattnets lägesenergi
 dam = dammen ~ håller vattnet på hög höjd
 pen = tilloppstunneln ~ leder ner vattnet med hög fart
 tur = turbinen ~ snurrar när vattnet strömmar förbi
 gen = generatorn ~ gör rörelseenergi till elenergi
 riv = utloppet ~ leder vattnet vidare ut i älven
se-dynamometer = sg-spring | En dynamometer
 spr = fjädern ~ blir längre när kraften ökar
 ptr = visaren ~ pekar på kraften
 sca = skalan ~ är graderad i newton
 hook = kroken ~ här hänger du föremålet
 load = vikten ~ dras nedåt av tyngdkraften
se-mitos = ca-mitosis | Fyra steg i mitosen
 pro = profas ~ kromosomerna blir korta och tjocka
 met = metafas ~ kromosomerna ligger på rad i mitten
 ana = anafas ~ kromatiderna dras isär
 tel = telofas ~ två nya cellkärnor bildas
se-organeller = ca-energy | Mitokondrie och kloroplast
 mout = mitokondriens yttre membran ~ omger organellen
 min = det veckade inre membranet ~ här sitter elektrontransportkedjan
 mat = matrix ~ här sker citronsyracykeln
 cout = kloroplastens membran ~ omger organellen
 str = stroma ~ här sker Calvincykeln
 gra = tylakoiderna ~ här fångas ljuset och syre frigörs
se-elektromagnet = in-emag | En elektromagnet
 nail = järnspiken ~ förstärker magnetfältet
 coil = spolen ~ blir magnetisk när ström går genom den
 clip = gemen ~ är av stål och dras till magneten
 bat = batteriet ~ driver strömmen
 sw = strömbrytaren ~ slår av och på magneten
se-elmotor = sg-motor | En likströmsmotor
 n = nordpolen ~ hör till den fasta magneten
 s = sydpolen ~ ger magnetfältet åt andra hållet
 coil = den vridbara slingan ~ påverkas av en kraft på varje sida
 com = kommutatorn ~ byter strömriktning varje halvt varv
 br = kolborstarna ~ leder strömmen till den snurrande delen
 bat = batteriet ~ driver strömmen
se-trafo = sg-trans | En transformator som sänker spänningen
 core = järnkärnan ~ leder magnetflödet till den andra spolen
 pri = primärspolen ~ har många varv
 sec = sekundärspolen ~ har få varv
 in = inspänningen ~ är växelspänning från vägguttaget
 load = apparaten ~ får lägre spänning
se-guldfolie = nz-foil | Rutherfords försök
 src = strålkällan ~ skickar ut alfapartiklar
 foil = guldfolien ~ är bara några hundra atomer tjock
 st = rakt igenom ~ går nästan alla partiklar
 small = liten avböjning ~ får partiklar som passerar nära en kärna
 back = studs bakåt ~ visar att kärnan är liten och tung
 scr = skärmen ~ blinkar där partiklarna träffar
se-raffinaderi = sg-frac | Råolja delas upp i ett raffinaderi
 gas = gaserna ~ har lägst kokpunkt
 pet = bensinen ~ har korta kolkedjor
 ker = fotogenet ~ används i flygplan
 die = dieseloljan ~ används i lastbilar
 lub = smörjoljan ~ är trögflytande
 bit = bitumen ~ blir asfalt
 cru = råoljan ~ värms innan den går in i tornet
se-vag = wave | En transversell våg
 cr = vågtoppen ~ är vågens högsta punkt
 tr = vågdalen ~ är vågens lägsta punkt
 am = amplituden ~ mäts från jämviktsläget till toppen
 wl = våglängden ~ är avståndet mellan två toppar
se-kastrull = id-dapur | Värme i en kastrull
 api = värmekällan ~ ger värme underifrån
 pan = kastrullens botten ~ leder värme genom metallen
 air = vattnet som cirkulerar ~ transporterar värme med strömning
 gag = handtaget ~ är av ett material som leder värme dåligt
 rad = värmestrålningen ~ känns på handen utan att du rör grytan
se-sjobris = in-breeze | Sjöbris en sommardag
 land = stranden ~ värms fort av solen
 sea = havet ~ värms långsamt
 up = den varma luften ~ stiger över land
 bre = sjöbrisen ~ är sval luft från havet
 top = returströmmen ~ går ut mot havet högt upp
se-jordskalv = ph-lindol | Ett jordskalv
 fault = förkastningen ~ är sprickan där berget glider
 foc = hypocentrum ~ här börjar skalvet
 epi = epicentrum ~ ligger på ytan rakt ovanför
 wave = de seismiska vågorna ~ sprids åt alla håll
 house = huset ~ skakar mer ju närmare det ligger
se-antikropp = in-antib | En antikropp och ett antigen
 hvy = de tunga kedjorna ~ bildar ett Y
 lgt = de lätta kedjorna ~ sitter ytterst på armarna
 bind = bindningsstället ~ passar bara ett visst antigen
 ss = disulfidbryggan ~ håller ihop kedjorna
 ag = antigenet ~ sitter på smittämnets yta
se-jordlager = ca-soil | Marken i skogen
 lit = förnan ~ är barr och löv som nyss har fallit
 top = humusen ~ är mörk och full av nedbrytare
 worm = daggmasken ~ blandar och luftar jorden
 sub = det djupare lagret ~ får färg av järn som följt med vattnet ner
 par = moränen ~ är sten och grus som inlandsisen lämnade
 bed = berggrunden ~ ligger längst ner
se-vattenverk = ca-treat | Från sjön till kranen
 int = intaget ~ hämtar vatten ur sjön
 coa = fällningen ~ klumpar ihop smutspartiklar
 set = sedimenteringen ~ låter klumparna sjunka till botten
 fil = sandfiltret ~ fångar de sista partiklarna
 dis = desinfektionen ~ gör bakterier och virus ofarliga
 tap = kranen ~ ger dricksvatten hemma
se-njure = ca-nephron | Ett nefron i njuren
 glo = glomerulus ~ här pressas vätska ut ur blodet
 bow = Bowmans kapsel ~ samlar upp filtratet
 pct = första slingrande delen ~ tar tillbaka glukos och det mesta av vattnet
 loh = Henles slynga ~ gör vävnaden runt om salt
 dct = andra slingrande delen ~ finjusterar salterna
 col = samlingsröret ~ tar upp vatten när ADH finns
se-galvanisk = ca-galv | En galvanisk cell: zink och koppar
 zns = zinksulfatlösningen ~ får fler zinkjoner
 cus = kopparsulfatlösningen ~ blir blekare
 an = zinkelektroden ~ är anod och löses upp
 cat = kopparelektroden ~ är katod och blir tjockare
 sb = saltbryggan ~ låter joner vandra så att laddningen jämnas ut
 wir = ledningen ~ leder elektroner från zink till koppar
se-forkoppring = sg-cellz | En sked förkopparas med elektrolys
 sol = kopparsulfatlösningen ~ innehåller kopparjoner
 an = kopparstaven ~ är anod och löses upp
 cat = skeden ~ är katod och får ett lager koppar
 bat = spänningskällan ~ driver reaktionen
 ion = kopparjonen ~ vandrar mot skeden
se-dubbelspalt = in-ydse | Youngs dubbelspalt
 src = ljuskällan ~ har en enda våglängd
 two = de två spalterna ~ skickar ut vågor i takt
 wav = vågorna ~ överlagras bakom spalterna
 scr = skärmen ~ visar randmönstret
 br = den ljusa randen ~ vägskillnaden är ett helt antal våglängder
 dk = den mörka randen ~ vågorna släcker ut varandra
se-hydraulik = ca-lift | En hydraulisk billyft
 fl = vätskan ~ för trycket vidare åt alla håll
 sp = den lilla kolven ~ kräver liten kraft
 fo = kraften ~ trycker på den lilla kolven
 bp = den stora kolven ~ ger stor kraft
 car = bilen ~ lyfts bara en liten bit
se-fag = id-fag | En bakteriofag på en bakterie
 kap = kapsiden ~ är ett skal av proteiner
 dna = arvsmassan ~ sprutas in i bakterien
 leh = halsen ~ förbinder huvudet med svansen
 eko = svansen ~ drar ihop sig vid infektionen
 ser = svansfibrerna ~ känner igen bakteriens yta
 bak = bakterien ~ är värdcellen
se-operon = in-lacop | Lac-operonet hos E. coli
 i = genen i ~ kodar för repressorn
 p = promotorn ~ här binder RNA-polymeraset
 o = operatorn ~ här binder repressorn
 rep = repressorn ~ blockerar när laktos saknas
 z = lacZ ~ ger enzymet som klyver laktos
 y = lacY ~ ger proteinet som släpper in laktos
 a = lacA ~ är operonets tredje gen
se-stam = in-dicot | En ung stam i genomskärning
 epi = epidermis ~ är det yttersta skyddet
 cor = barken innanför epidermis ~ lagrar näring
 pith = märgen ~ finns i mitten
 phl = floemet (silvävnaden) ~ leder socker
 cam = kambiet ~ bildar nya ledningsceller
 xyl = xylemet (vedvävnaden) ~ leder vatten uppåt
se-kompost = in-compost | Inuti en kompost
 cov = locket ~ håller kvar värmen
 kit = matresterna ~ ger kväve
 dry = de torra löven ~ ger kol och släpper in luft
 wor = maskarna ~ äter och blandar
 com = den färdiga jorden ~ är mörk och luktar skog
se-varmekraft = za-power | Från kraftvärmeverket till uttaget
 coal = bränslet ~ är ofta flis eller avfall i Sverige
 boil = pannan ~ gör vatten till ånga
 turb = turbinen ~ snurrar av ångan
 gen = generatorn ~ gör rörelse till el
 pyl = kraftledningen ~ transporterar el med hög spänning
 tow = kyltornet ~ kyler vattnet när värmen inte används
se-jorden = earth | Jordens inre
 crust = jordskorpan ~ är det tunnaste lagret
 man = manteln ~ är det tjockaste lagret
 out = den yttre kärnan ~ är flytande järn och nickel
 in = den inre kärnan ~ är fast och hetast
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
SKY, SEA, BR, STEEL, GLASS, NIGHT = "#eaf4fb", "#8fc4e8", "#8b6a45", "#a8b4bd", "#e8f3f8", "#26324d"
RD, BL, GN, SAND = "#d1495b", "#2f7fc0", "#2f8f57", "#ecd9a6"
# ---- NO 1-6: winter lake
PIC["se-vintersjo"] = ("En svensk sjö i februari", R(0, 0, 360, 240, "#dcecf7", 0), [
 ("sno", "snön", "är full av luft och isolerar", P("M0,58Q90,46 180,54T360,50V74H0Z", "#ffffff", 2.4), 60, 34),
 ("is", "isen", "flyter eftersom is har lägre densitet än vatten", R(0, 74, 360, 30, "#b9e0f2", 2.4), 300, 90),
 ("yta", "vattnet precis under isen", "är nära 0 °C", R(0, 104, 360, 44, "#8cc4e6", 0), 110, 128),
 ("bot", "vattnet vid botten", "är ungefär 4 °C och har störst densitet", R(0, 148, 360, 62, "#4f93c4", 0), 80, 178),
 ("gad", "gäddan", "simmar långsamt och sparar energi", P("M196,170Q240,146 300,166L326,152V190L300,178Q240,196 196,170Z", "#8fae5a", 2.4) + E(212, 167, 3, 3, "#1b1b1b", 0), 254, 204),
 ("dy", "bottenslammet", "här övervintrar grodor", P("M0,210Q120,200 240,212T360,208V240H0Z", "#7a5b3c"), 180, 228)])
# ---- 4-9: the mountains (fjällen)
PIC["se-fjall"] = ("Från skogen upp på kalfjället", R(0, 0, 360, 240, "#dcecf7", 0), [
 ("hog", "högalpint bälte", "här växer mest lavar på sten och snön kan ligga kvar hela sommaren", P("M180,10L228,66L206,60L180,72L154,60L132,66Z", "#f4fbff"), 282, 34),
 ("kal", "kalfjället", "ligger ovanför trädgränsen, här växer ris, gräs och dvärgbjörk", P("M132,66L154,60L180,72L206,60L228,66L262,120H98Z", "#c3cf8f"), 68, 86),
 ("ren", "renen", "har breda klövar som bär på snö och myr", P("M160,96Q178,86 196,96L200,112H194L190,102H168L164,112H158Z", "#8a6b4f", 2) + P("M196,96L204,86M204,86q-8,-10 2,-16M204,86q8,-8 8,-14", "none", 2.6, "#6b4b32"), 180, 134),
 ("bjo", "fjällbjörkskogen", "är den översta skogen i svenska fjäll", P("M98,120H262L292,166H68Z", "#a8cc6c") + "".join(P("M%d,160V144" % x, "none", 3, "#f4f1ea") + E(x, 138, 9, 10, "#7fb04c", 1.6) for x in (92, 118, 144, 218, 244, 268)), 312, 146),
 ("bar", "fjällnära barrskog", "är gran och tall", P("M68,166H292L336,232H24Z", "#5f9a63") + "".join(P("M%d,222l9,-32l9,32Z" % x, "#2f6b45", 1.6) for x in range(52, 300, 26)), 34, 184)])
# ---- 7-9, biology: the Baltic
PIC["se-ostersjon"] = ("Östersjön i genomskärning", R(0, 0, 360, 240, "#dcecf7", 0) + P("M0,40H70L120,120L190,206L360,220V240H0Z", "#a98b66", 0), [
 ("alv", "älven", "för ut sötvatten och näring från åkrar och städer", P("M0,22Q40,30 74,46L88,62Q46,48 0,42Z", "#8cc4e6"), 46, 72),
 ("ytv", "ytvattnet", "är bräckt, bara lite salt", P("M76,52H360V116H118Z", "#9fd0ea", 2), 300, 72),
 ("alg", "algblomningen", "gynnas av mycket fosfor och kväve", "".join(E(x, 58 + (x % 3) * 3, 11, 4, "#7fae3c", 0) for x in range(150, 270, 17)), 210, 40),
 ("tan", "blåstången", "växer på klippor nära ytan och skyddar småfisk", P("M104,96q-8,-14 2,-24M108,100q4,-16 -2,-30M114,106q10,-12 4,-28", "none", 5, "#7a6a2f"), 134, 84),
 ("sal", "salthaltens språngskikt", "hindrar vattnet från att blandas", P("M118,116H360V130H126Z", "#6aa6cf", 2), 246, 110),
 ("dju", "djupvattnet", "är saltare och därför tyngre", P("M126,130H360V196L188,186Z", "#3f7fb0", 2), 280, 160),
 ("bot", "den syrefria bottnen", "här dör djuren när nedbrytningen har tagit syret", P("M188,190L360,196V222L192,208Z", "#4a4038", 2), 270, 212)])
# ---- 3, 6: sorting
_bin = lambda x, c, m: P("M%d,92H%dL%d,196H%dZ" % (x, x + 52, x + 47, x + 5), c) + R(x - 3, 80, 58, 13, c) + m
PIC["se-atervinning"] = ("Vid återvinningen", R(0, 0, 360, 240, "#eef4e6", 0) + P("M0,196H360V240H0Z", "#c9d3b9", 0), [
 ("pap", "papper och kartong", "blir ny kartong", _bin(8, "#6aa9d8", P("M22,112H46V152H22Z", "#e6d3ae", 2)), 34, 218),
 ("pla", "plast", "smälts till korn och blir nya plastsaker", _bin(80, "#f0a24a", P("M100,116H112V124Q118,130 118,140V158H94V140Q94,130 100,124Z", "#e8f4fa", 2)), 106, 66),
 ("met", "metall", "smälts om, det sparar mycket energi", _bin(152, "#a9b2b8", R(166, 116, 24, 34, "#e0656a", 2) + E(178, 116, 12, 4, "#dfe5e8", 2)), 178, 218),
 ("gla", "glas", "kan smältas om många gånger", _bin(224, "#7fbf8b", P("M245,108H255V122Q262,128 262,138V160H238V138Q238,128 245,122Z", "#d6efdc", 2)), 250, 66),
 ("mat", "matavfall", "blir biogas och gödsel", _bin(296, "#8f6a45", E(322, 130, 12, 12, "#e25b4c", 2) + P("M322,118q2,-8 8,-9", "none", 2.6, "#4f7a34")), 322, 218)])
# ---- 5: a moose
PIC["se-alg"] = ("Älgen, skogens största växtätare", R(0, 0, 360, 240, "#e6f0dc", 0) + P("M0,208H360V240H0Z", "#a9cf86", 0), [
 ("kro", "kroppen", "en tjur kan väga ett halvt ton", P("M128,88Q160,68 196,84Q250,82 284,98Q300,124 284,150Q230,162 176,154Q138,150 128,120Z", "#6b4b34"), 226, 122),
 ("puc", "bogpuckeln", "är starka muskler över frambenen", P("M128,92Q150,62 190,80Q160,80 128,92Z", "#553a27"), 168, 58),
 ("ben", "de långa benen", "kliver lätt genom djup snö", P("M150,146H164L162,208H152ZM176,150H190L186,208H176ZM250,152H264L262,208H252ZM270,146H284L282,208H272Z", "#b9a68c"), 218, 190),
 ("hor", "hornen", "bärs bara av tjurar, fälls varje vinter och växer ut igen", P("M98,72Q70,64 62,34Q74,44 80,30Q88,46 98,28Q104,48 118,40Q116,62 108,74Z", "#e3cfa6"), 40, 24),
 ("mul", "mulen", "är stor och mjuk och river av blad och kvistar", P("M112,70Q132,76 134,98Q110,112 92,120Q80,146 58,142Q44,132 56,118Q72,96 82,78Z", "#5d4130") + E(100, 86, 3.5, 3.5, "#1b1b1b", 0) + E(58, 130, 4, 3, "#1b1b1b", 0), 28, 152),
 ("ska", "hakskägget", "är en hudflik under hakan", P("M98,120Q106,146 98,162Q90,146 88,126Z", "#4a3223"), 104, 180)])
# ---- 8, physics: the three-point seat belt
PIC["se-balte"] = ("Trepunktsbältet", R(0, 0, 360, 240, "#eef2f6", 0) + P("M214,40Q236,40 238,64L250,196H212Z", "#8d979e", 2.4) + P("M96,196H250V216H96Z", "#8d979e", 2.4) + E(176, 48, 24, 26, "#f2c9a4") + P("M142,84Q176,70 210,84L216,196H138Z", "#6aa9d8"), [
 ("rul", "rullen", "låser bandet när bilen bromsar hårt", R(258, 60, 24, 34, "#5b666e"), 314, 78),
 ("axe", "axelbandet", "sprider kraften över bröstkorgen", P("M210,78L222,92L152,180L140,168Z", "#2f3b45", 2) + P("M212,82L258,74", "none", 7, "#2f3b45"), 86, 112),
 ("hof", "höftbandet", "ska ligga lågt över höfterna", P("M140,170H216V186H140Z", "#2f3b45", 2), 286, 178),
 ("las", "låset", "håller ihop de tre fästpunkterna", R(126, 162, 22, 30, "#d9463c"), 84, 180),
 ("nac", "nackskyddet", "hindrar huvudet från att kastas bakåt", R(204, 30, 26, 44, "#b9c2c9"), 262, 34)])
# ---- 4, 6: a warm house
PIC["se-hus"] = ("Ett hus som håller värmen", R(0, 0, 360, 240, "#dbe6ef", 0) + P("M0,204H360V240H0Z", "#f4fbff", 0) + R(86, 100, 188, 104, "#fff6e2"), [
 ("tak", "vindsisoleringen", "är tjock, för varm luft stiger", P("M66,102L180,32L294,102Z", "#a5483a") + P("M106,96L180,50L254,96Z", "#f3e6a4", 2), 180, 22),
 ("vag", "mineralullen i väggen", "stoppar värmeledning med hjälp av stillastående luft", R(86, 100, 16, 104, "#f0d27a", 2.4) + R(258, 100, 16, 104, "#f0d27a", 2.4), 40, 134),
 ("fon", "treglasfönstret", "har gas mellan glasen", R(120, 122, 40, 40, "#cfe9f6") + P("M133,122V162M147,122V162", "none", 2), 142, 180),
 ("dor", "tätningslisten", "stoppar drag, alltså strömning", R(200, 136, 32, 68, "#b98a5a") + P("M200,204V136H232V204", "none", 5, "#4f8a57"), 244, 122),
 ("ror", "fjärrvärmeröret", "för in varmt vatten under marken", P("M0,222H176V204", "none", 11, "#d9463c") + HIT(80, 222, 80, 9), 236, 226)])
# ---- 9, physics: the aurora
PIC["se-norrsken"] = ("Så uppstår norrsken", R(0, 0, 360, 240, "#1f2a4d", 0), [
 ("sol", "solen", "skickar ut laddade partiklar", P("M0,40A84,84 0 0,1 0,200Z", "#f6c33d"), 34, 214),
 ("vin", "solvinden", "når jorden efter ett par dygn", P("M96,90H176M90,120H184M96,150H176", "none", 5, "#f3d98a") + P("M168,82L180,90L168,98M176,112L188,120L176,128M168,142L180,150L168,158", "none", 4, "#f3d98a") + HIT(136, 120, 48, 40), 136, 66),
 ("mag", "jordens magnetfält", "styr partiklarna mot polerna", P("M268,78Q214,20 206,120Q214,220 268,162M268,78Q328,10 348,120Q328,230 268,162", "none", 3.4, "#8fb7e6"), 312, 26),
 ("jor", "jorden", "skyddas av sitt magnetfält", E(268, 120, 42, 42, "#5aa0d8") + P("M246,100q16,-14 30,-6q8,14 -8,22q-18,2 -22,-16Z", "#7fbf6b", 0), 268, 124),
 ("nor", "norrskenet", "syns när partiklar får luftens syre att lysa grönt", P("M242,84q4,-24 10,-6q4,-20 10,-4q4,-20 10,-2q6,-18 10,2q6,-14 12,8", "none", 6, "#5fe39a"), 214, 44)])
# ---- 8: from ore to iron
PIC["se-masugn"] = ("Från järnmalm till råjärn i en masugn", R(0, 0, 360, 240, "#f2eee6", 0), [
 ("mal", "järnmalmen", "består mest av järnoxider, i Kiruna av magnetit", P("M96,20h22l6,16h-34Z", "#6b4b43") + P("M112,38L160,54", "none", 4), 58, 40),
 ("kok", "koksen", "ger värme och kolmonoxid", P("M236,20h24l6,16h-36Z", "#3b3f44") + P("M244,38L200,54", "none", 4), 300, 40),
 ("ugn", "ugnen", "här tar kolmonoxiden syret från malmen", P("M150,50H210L236,166H222V206H138V166H124Z", "#c98a5a"), 180, 104),
 ("luf", "den heta luften", "blåses in långt ner", P("M60,160H124M112,150L126,160L112,170", "none", 6, "#4f93c4"), 60, 142),
 ("sla", "slaggen", "flyter ovanpå järnet", R(138, 172, 84, 12, "#d8cdb0", 2) + P("M222,178H278", "none", 6, "#b9a985"), 304, 172),
 ("jar", "råjärnet", "är flytande och innehåller några procent kol", R(138, 184, 84, 22, "#f3772c", 2) + P("M138,196H88", "none", 7, "#f3772c"), 62, 204)])

def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
WEB = {
 "se-skog": (["Blåbärsris@plant; Gran@tree", "Fjärilslarv@caterpillar; Sork; Älg@deer", "Talgoxe@bird; Räv@fox", "Duvhök@hawk; Varg"], "Blåbärsris>Fjärilslarv Blåbärsris>Sork Blåbärsris>Älg Gran>Älg Fjärilslarv>Talgoxe Sork>Räv Talgoxe>Duvhök Älg>Varg"),
 "se-sjo": (["Växtplankton@plankton; Vattenpest@kelp", "Hinnkräfta@shrimp; Dammsnäcka@snail", "Mört@fish; Trollsländelarv", "Gädda@fish; Fiskgjuse@hawk"], "Växtplankton>Hinnkräfta Vattenpest>Dammsnäcka Hinnkräfta>Mört Hinnkräfta>Trollsländelarv Dammsnäcka>Mört Trollsländelarv>Mört Mört>Gädda Mört>Fiskgjuse"),
 "se-ostersjon": (["Växtplankton@plankton; Blåstång@kelp", "Djurplankton@shrimp; Tånggråsugga", "Strömming@fish; Abborre@fish", "Torsk@fish; Gråsäl@seal"], "Växtplankton>Djurplankton Blåstång>Tånggråsugga Djurplankton>Strömming Tånggråsugga>Abborre Strömming>Torsk Strömming>Gråsäl Abborre>Gråsäl Torsk>Gråsäl"),
 "se-fjall": (["Lavar@fungus; Dvärgbjörk@leaf", "Ren@deer; Fjällämmel; Ripa@bird", "Fjällräv@fox; Järv", "Kungsörn@hawk"], "Lavar>Ren Dvärgbjörk>Ren Dvärgbjörk>Fjällämmel Dvärgbjörk>Ripa Fjällämmel>Fjällräv Ren>Järv Ripa>Fjällräv Ripa>Kungsörn Fjällräv>Kungsörn"),
}
import pics_sci
C = """heating | tid → | temperatur | Is värms jämnt. Dra cirkeln dit där isen <b>smälter</b>. ~ Medan isen smälter är det hela tiden 0 °C: det är den första vågräta biten. | Is värms jämnt. Dra cirkeln dit där vattnet <b>kokar</b>. ~ Medan vattnet kokar är det hela tiden 100 °C: det är den andra vågräta biten. | Is värms jämnt. Dra cirkeln dit där allt är <b>flytande vatten</b>. ~ Mellan de två vågräta bitarna är allt flytande och temperaturen stiger.
cooling | tid → | temperatur | Smält stearin svalnar. Dra cirkeln dit där stearinet <b>stelnar</b>. ~ Medan det stelnar ändras temperaturen nästan inte: linjen är vågrät. | Smält stearin svalnar. Dra cirkeln dit där allt stearin är <b>fast</b>. ~ Efter den vågräta biten är allt fast och svalnar vidare.
logistic | tid → | antal individer | Dra cirkeln dit där populationen <b>växer snabbast</b>. ~ På mitten är kurvan brantast: många föräldrar och ännu gott om mat. | Dra cirkeln dit där populationen når miljöns <b>bärkraft</b>. ~ Kurvan planar ut: det föds ungefär lika många som det dör.
exo | reaktionens gång → | energi | Dra cirkeln till <b>reaktanterna</b>. ~ Reaktanterna finns till vänster. | Dra cirkeln till toppen av <b>aktiveringsenergin</b>. ~ Höjden från reaktanterna till toppen är aktiveringsenergin. | Dra cirkeln till <b>produkterna</b>. ~ Produkterna ligger lägre än reaktanterna: reaktionen är exoterm.
enzyme | temperatur (°C) | enzymets aktivitet | Dra cirkeln till <b>optimum</b> för ett enzym hos människan. ~ Det arbetar bäst nära kroppstemperaturen. | Dra cirkeln dit där enzymet <b>denatureras</b>. ~ Värmen ändrar formen på den aktiva ytan och substratet passar inte längre. | Dra cirkeln dit där enzymet är <b>långsamt för att det är kallt</b>. ~ Vid låg temperatur kolliderar molekylerna sällan.
lightrate | ljusstyrka → | fotosyntesens hastighet | Dra cirkeln dit där <b>ljuset</b> är den begränsande faktorn. ~ Där kurvan stiger ger mer ljus snabbare fotosyntes. | Dra cirkeln dit där <b>något annat än ljuset</b> begränsar. ~ Där kurvan är platt saknas till exempel koldioxid eller värme.
rate | tid → | bildad gas | Dra cirkeln dit där reaktionen går <b>snabbast</b>. ~ I början är koncentrationen av reaktanter störst och kurvan brantast. | Dra cirkeln dit där reaktionen är <b>slut</b>. ~ Kurvan är vågrät: ingen ny gas bildas.
titr | tillsatt NaOH-lösning → | pH | En stark syra titreras med en stark bas. Dra cirkeln till <b>ekvivalenspunkten</b>. ~ Mitt i det branta steget är all syra neutraliserad. För stark syra och stark bas är pH då 7. | En stark syra titreras med en stark bas. Dra cirkeln dit där det ännu finns <b>mycket syra kvar</b>. ~ Före det branta steget finns överskott av syra, så pH är lågt.
keeling | år | koldioxid i luften (ppm) | Dra cirkeln dit där halten först når ungefär <b>400 ppm</b>. ~ Mätstationen på Mauna Loa visade ungefär 400 ppm runt 2014–2015. | Dra cirkeln dit där halten var ungefär <b>350 ppm</b>. ~ Det var i slutet av 1980-talet. År 1960 var den ungefär 317 ppm.
glucose | tid → | blodsocker | Någon äter en måltid. Dra cirkeln dit där det behövs <b>mest insulin</b>. ~ Blodsockret är högst efter måltiden. Insulin får cellerna att ta upp glukos och nivån sjunker. | Någon äter en måltid. Dra cirkeln dit där nivån är <b>normal igen</b>. ~ Negativ återkoppling för tillbaka nivån dit den började.
action | tid (ms) | membranpotential (mV) | Dra cirkeln till <b>vilopotentialen</b>. ~ Cellens insida är ungefär −70 mV jämfört med utsidan. | Dra cirkeln dit där natriumjoner <b>strömmar in</b> (depolarisering). ~ Natriumkanalerna är öppna och potentialen stiger snabbt. | Dra cirkeln dit där kaliumjoner <b>strömmar ut</b> (repolarisering). ~ Kaliumkanalerna öppnas och potentialen sjunker igen.
terminal | tid → | fart | En fallskärmshoppare hoppar. Dra cirkeln dit där hon först faller med <b>konstant gränsfart</b>. ~ Luftmotståndet har blivit lika stort som tyngdkraften. | En fallskärmshoppare hoppar. Dra cirkeln dit där <b>fallskärmen öppnas</b>. ~ Farten minskar tvärt eftersom luftmotståndet blir mycket större.
predprey | tid → | antal djur | Blå linje: harar. Röd linje: lodjur. Dra cirkeln längs den blå linjen dit där <b>hararna är flest</b>. ~ Det är den blå linjens topp. Lite senare når också lodjuren sin topp, för de har gott om mat. | Blå linje: harar. Röd linje: lodjur. Dra cirkeln längs den blå linjen dit där <b>hararna är färst</b>. ~ Lodjuren har ätit många harar. Snart får de själva ont om mat och blir färre.
equil | tid → | koncentration | Blå: reaktant. Röd: produkt. Dra cirkeln dit där reaktionen har nått <b>jämvikt</b>. ~ Båda linjerna är vågräta: reaktionerna går lika fort åt båda håll. | Blå: reaktant. Röd: produkt. Dra cirkeln dit där <b>reaktionen åt höger är snabbast</b>. ~ I början finns mest reaktant och linjen är brantast.
bind | antal nukleoner → | bindningsenergi per nukleon | Dra cirkeln till de <b>stabilaste</b> kärnorna. ~ Kurvan har sin topp nära järn. | Dra cirkeln till kärnor som kan avge energi genom <b>fusion</b>. ~ Mycket lätta kärnor rör sig uppåt längs den branta delen när de slås ihop. | Dra cirkeln till kärnor som kan avge energi genom <b>fission</b>. ~ Mycket tunga kärnor rör sig uppåt längs kurvan när de klyvs.
endo | reaktionens gång → | energi | Dra cirkeln till <b>produkterna</b>. ~ Produkterna ligger högre än reaktanterna: energi har tagits upp och reaktionen är endoterm. | Dra cirkeln till <b>energibarriärens topp</b>. ~ Höjden från reaktanterna till toppen är aktiveringsenergin."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv %s %d %d" % (n, len(q), len(c["c"])))
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["se-" + n] = c

from pics_sci_de import cv
CV["se-kiruna"] = cv("Månad", "Dagens längd (timmar)", [[0, 0], [8, 22], [25, 50], [42, 92], [46, 100], [54, 100], [58, 92], [75, 50], [92, 14], [100, 0]], [["Kiruna under ett år. Dra cirkeln dit där solen <b>inte går ner alls</b>.", 45, 55, "Runt midsommar lutar norra halvklotet mot solen. Norr om polcirkeln är solen uppe dygnet runt: midnattssol."], ["Kiruna under ett år. Dra cirkeln till höstdagjämningen, då <b>dag och natt är ungefär lika långa</b> på hösten.", 70, 79, "I slutet av september är dagen ungefär tolv timmar överallt på jorden."]], sm=1, xt=[[0, "jan"], [25, "apr"], [50, "jul"], [75, "okt"], [100, "jan"]])
WEB = {k + "-nat": v for k, v in WEB.items()}
_sp = lambda x, y, k=1: P("M%d,%dV%d" % (x, y + 26 * k, y + 36 * k), "none", 5, "#7a5230") + P("M%d,%dl%d,%dh%dz" % (x, y - 30 * k, 18 * k, 58 * k, -36 * k), "#3f7d4a", 2)   # a spruce: no palms on a Swedish shore
PIC["se-sjobris"] = PIC["se-sjobris"][:2] + ([q[:3] + (P("M0 176Q90 156 190 190V240H0Z", "#e0c184", 2.4) + _sp(26, 134) + _sp(60, 128),) + tuple(q[4:]) if q[0] == "land" else q for q in PIC["se-sjobris"][2]],) + tuple(PIC["se-sjobris"][3:])
