# -*- coding: utf-8 -*-
"""Norge (LK20 naturfag, Biologi, Fysikk og Kjemi 1–2): drawings that other countries use too, with the words of Norwegian schoolbooks, and own drawings
(a sill fjord, from the valley to the bare mountain, a salmon pen, sorting and the deposit machine, a reindeer in winter, the aurora, a snow cave, aluminium electrolysis, an oil trap), food webs and curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ i lufta", "solar eclipse": "solformørkelse", "lunar eclipse": "måneformørkelse", "right side": "høyre side", "left side": "venstre side"}
T = """
no-sanser = fr-sens | Sansene våre
 peau = huden ~ merker varme, kulde og berøring
 yeux = øynene ~ tar imot lys
 nez = nesa ~ merker lukt
 langue = tunga ~ merker smak
 oreilles = ørene ~ tar imot lyd
 chev = håret ~ varmer hodet, men har ingen følelse selv
no-kropp = body | Kroppen min
 head = hodet ~ her sitter hjernen, øynene og ørene
 neck = halsen ~ gjør at du kan snu på hodet
 arm = armen ~ strekker seg og løfter
 shoulder = skulderen ~ fester armen til kroppen
 chest = brystkassa ~ beskytter hjertet og lungene
 tummy = magen ~ her ligger magesekken og tarmene
 elbow = albuen ~ bøyer armen
 hand = hånda ~ griper om ting
 leg = beinet ~ går, løper og hopper
 knee = kneet ~ bøyer beinet
 foot = foten ~ holder deg stødig på bakken
no-plante = plant | En blomsterplante
 root = rota ~ tar opp vann og holder planten fast
 stem = stengelen ~ frakter vann opp til bladene
 leaf = bladet ~ fanger lys og lager sukker
 flower = blomsten ~ her blir det frø
no-tre = tree | Et løvtre
 ro = røttene ~ suger opp vann fra jorda
 tr = stammen ~ bærer hele kronen
 br = greinene ~ løfter bladene mot lyset
 le = bladene ~ blir gule og faller av om høsten
no-insekt = insect | Et insekt
 ant = antennene ~ merker lukt og berøring
 leg = seks bein ~ tre på hver side
 abd = bakkroppen ~ den bakerste delen
 tho = mellomkroppen (brystet) ~ her er bein og vinger festet
 head = hodet ~ har øyne og munndeler
 wing = vingen ~ brukes til å fly
no-fugl = bird | En fugl
 tail = stjerten ~ hjelper fuglen å styre og bremse
 leg = beinet ~ griper rundt greina
 bod = fjærene ~ holder kroppen varm og tørr
 wing = vingen ~ skyver lufta nedover
 head = hodet ~ har et øye på hver side
 beak = nebbet ~ formen røper hva fuglen spiser
no-fisk = fish | En fisk
 tail = halefinnen ~ driver fisken framover
 dor = ryggfinnen ~ hjelper fisken å holde balansen
 bod = skjellene ~ beskytter kroppen
 gill = gjellene ~ tar opp oksygen fra vannet
 eye = øyet ~ har ikke øyelokk
 mo = munnen ~ her kommer vann og mat inn
no-ku = ie-cow | Ei ku på utmarksbeite
 tail = halen ~ jager bort fluer
 body = buken ~ rommer en mage med fire deler
 leg = beina ~ bærer et tungt dyr
 hoof = klauvene ~ to harde tær på hver fot
 udd = juret ~ her lages melka
 head = mulen ~ beiter gress
 ear = øret ~ kan vris mot lyden
no-skog = de-wald | Lagene i skogen
 bod = jorda ~ her lever meitemark, sopp og bakterier
 moos = bunnsjiktet ~ mose og lav
 kraut = feltsjiktet ~ blåbærlyng, gress og urter
 strauch = busksjiktet ~ einer og unge trær
 baum = tresjiktet ~ kronene til de høye trærne
no-tjern = de-teich | Fra bredden og ut i tjernet
 ufer = bredden ~ fuktig jord med starr og or
 rohr = takrøret ~ skjuler fuglereir
 seero = nøkkerosa ~ har blader som flyter
 tauch = undervannsplantene ~ vokser helt under vann
 frei = de frie vannmassene ~ her svever plankton
 schl = mudderet på bunnen ~ her jobber nedbryterne
no-fro = seed | En bønne inni
 coat = frøskallet ~ beskytter frøet
 food = frøbladet ~ matpakken til den nye planten
 shoot = skuddanlegget ~ blir til stengel og blader
 root = rotanlegget ~ vokser ut aller først
no-blomst = flower | Delene i en blomst
 sepal = begerbladet ~ beskytter knoppen
 petal = kronbladet ~ lokker insekter med farge
 fil = pollentråden ~ holder pollenknappen oppe
 anther = pollenknappen ~ her lages pollen
 ovary = fruktknuten ~ blir til frukten
 ovule = frøemnet ~ blir til et frø
 style = griffelen ~ forbinder arret med fruktknuten
 stigma = arret ~ er klissete og fanger pollen
no-blad = leaf | Et tverrsnitt av et blad
 cut = kutikulaen ~ et vokslag mot uttørking
 up = øvre epidermis ~ gjennomsiktig overhud
 pal = palisadecellene ~ her skjer mest fotosyntese
 sp = svampvevet ~ har luftrom der gassene sprer seg
 vein = ledningsstrengen ~ frakter vann inn og sukker ut
 gu = lukkecellene ~ åpner og lukker spalteåpningen
 st = spalteåpningen ~ slipper inn karbondioksid og ut vanndamp
no-vaer = de-wetter | Værstasjonen på skolen
 fahne = værhanen ~ peker mot der vinden kommer fra
 wsack = vindpølsa ~ viser også hvor hardt det blåser
 therm = termometeret ~ måler temperaturen i skyggen
 regen = regnmåleren ~ samler nedbøren
no-vann = water | Vannets kretsløp
 sea = havet ~ herfra fordamper det mest vann
 gw = grunnvannet ~ beveger seg langsomt under bakken
 run = elva ~ fører vannet tilbake til havet
 eva = fordampingen ~ flytende vann blir vanndamp
 con = kondenseringen ~ vanndamp blir små dråper i skyer
 pre = nedbøren ~ faller som regn, snø, sludd eller hagl
no-lys = de-kerze | Et stearinlys som brenner
 wachs = stearinen i fast form ~ er brenselet som ligger klart
 fluess = den smeltede stearinen ~ suges opp i veken
 huell = ytterkanten av flammen ~ er varmest, for her er det mest oksygen
 leucht = den gule delen av flammen ~ glødende sotpartikler lyser
 dunk = den mørke delen ved veken ~ gass som ikke har begynt å brenne
 docht = veken ~ frakter brensel opp til flammen
no-krets = sg-circuit | En enkel strømkrets
 wire = ledningen ~ leder strømmen rundt
 bulb = lyspæra ~ gjør elektrisk energi om til lys og varme
 sw = bryteren ~ åpner og lukker kretsen
 bat = batteriet ~ driver strømmen
no-symboler = symbols | Symboler i koblingsskjemaer
 cell = batteriet ~ gir spenning til kretsen
 batt = flere batterier etter hverandre ~ gir høyere spenning
 lamp = lyspæra ~ tegnes som et kryss i en ring
 so = åpen bryter ~ bryter kretsen
 motor = motoren ~ tegnes som en M i en ring
 buz = summeren ~ gjør elektrisk energi om til lyd
no-symboler2 = symbols2 | Motstander og måleinstrumenter
 res = motstanden ~ begrenser strømmen
 am = amperemeteret ~ kobles i serie
 vm = voltmeteret ~ kobles i parallell
 vr = den variable motstanden ~ kan stilles inn
 ldr = lyssensoren (LDR) ~ får mindre resistans i sterkt lys
 di = dioden ~ slipper strømmen gjennom bare én vei
no-skjelett = skeleton | Skjelettet
 skull = hodeskallen ~ beskytter hjernen
 spine = ryggraden ~ bærer kroppen og beskytter ryggmargen
 ribs = ribbeina ~ beskytter hjertet og lungene
 arm = overarmsbeinet ~ går fra skulderen til albuen
 pel = bekkenet ~ forbinder ryggraden med beina
 fem = lårbeinet ~ det lengste beinet i kroppen
 shin = skinnebeinet ~ foran i leggen
no-tann = tooth | Et tverrsnitt av en tann
 en = emaljen ~ det hardeste stoffet i kroppen
 den = tannbeinet ~ mykere enn emaljen
 pulp = pulpa (nerven) ~ har nerver og blodårer
 gum = tannkjøttet ~ slutter tett rundt tanna
no-dyrecelle = animalcell-lo | En dyrecelle
 cyto = cytoplasmaet ~ det som fyller cella
 mem = cellemembranen ~ styrer hva som går inn og ut
 nuc = cellekjernen ~ inneholder arvestoffet
no-plantecelle = plantcell-lo | En plantecelle
 wall = celleveggen ~ gjør cella stiv
 cyto = cytoplasmaet ~ her skjer mange reaksjoner
 mem = cellemembranen ~ ligger innenfor celleveggen
 vac = vakuolen ~ en stor blære med cellesaft
 nuc = cellekjernen ~ inneholder DNA
 chl = kloroplasten ~ her skjer fotosyntesen
no-celle = animalcell | En dyrecelle sett i elektronmikroskop
 cyto = cytosolen ~ væsken mellom organellene
 mem = cellemembranen ~ et dobbelt lag av fosfolipider
 nuc = cellekjernen ~ her lages mRNA
 mit = mitokondriet ~ lager det meste av ATP-en i cella
 rib = ribosomet ~ bygger proteiner etter mRNA
no-bakterie = bacteria | En bakterie
 flag = flagellen ~ driver bakterien framover
 wall = celleveggen ~ målet for penicillin
 mem = cellemembranen ~ regulerer transporten inn og ut
 dna = det ringformede kromosomet ~ ligger fritt, uten kjerne
 plas = plasmidet ~ kan bære gener for antibiotikaresistens
 rib = ribosomet ~ lager proteiner
no-mikroskop = ca-scope | Lysmikroskopet
 arm = stativet ~ her holder du når du bærer mikroskopet
 eye = okularet ~ linsa nærmest øyet
 obj = objektivet ~ linsa nærmest preparatet
 foc = fokusskruen ~ gjør bildet skarpt
 sta = objektbordet ~ her ligger preparatet
 lig = lampa ~ lyser gjennom preparatet
no-formorkelse = in-eclipse | To formørkelser
 sun = sola ~ lyser opp både jorda og månen
 m1 = månen ved nymåne ~ kan gi solformørkelse
 um = skyggen fra månen ~ treffer bare en liten del av jorda
 e = jorda ~ kaster skygge bort fra sola
 m2 = fullmånen ~ kan gå inn i skyggen fra jorda
no-hjerne = id-otak | Delene av hjernen
 bes = storhjernen ~ tanker, minner og viljestyrte bevegelser
 kec = lillehjernen ~ samordner bevegelser og balanse
 bat = hjernestammen ~ styrer pust og hjerterytme
 sum = ryggmargen ~ fører signaler mellom hjernen og kroppen
no-nervecelle = neuron | En nervecelle
 den = dendrittene ~ tar imot signaler fra andre celler
 ax = aksonet ~ fører nerveimpulsen over lange avstander
 my = myelinet ~ isolerer og gjør impulsen raskere
 body = cellekroppen ~ inneholder cellekjernen
 end = endeknoppene ~ slipper ut signalstoffer
no-oye = eye | Et tverrsnitt av øyet
 vit = glasslegemet ~ gjennomsiktig gelé som fyller øyet
 ret = netthinna ~ har staver og tapper som fanger lyset
 nerve = synsnerven ~ fører signaler til hjernen
 cor = hornhinna ~ bryter lyset mest
 iris = regnbuehinna ~ endrer størrelsen på pupillen
 pup = pupillen ~ åpningen lyset går gjennom
 lens = linsa ~ stiller inn skarpheten
no-ore = ear | Et tverrsnitt av øret
 outer = ytre øre ~ fanger opp lyden
 canal = øregangen ~ fører lyden innover
 drum = trommehinna ~ begynner å vibrere av lyden
 bones = øreknoklene ~ hammeren, ambolten og stigbøylen forsterker
 coch = sneglehuset ~ har hårceller som gjør vibrasjoner om til signaler
 nerve = hørselsnerven ~ fører signalene til hjernen
no-mat = digest | Veien maten tar gjennom kroppen
 mouth = munnen ~ tygger og blander maten med spytt
 oes = spiserøret ~ skyver maten ned med muskler
 liver = leveren ~ lager galle
 stom = magesekken ~ har saltsyre og enzymet pepsin
 large = tykktarmen ~ tar opp vann
 small = tynntarmen ~ sender næringen over i blodet
 rect = endetarmen ~ her samles avføringen
no-hjerte = heart | Et tverrsnitt av hjertet
 vc = hulvenen ~ fører oksygenfattig blod fra kroppen
 ao = aorta (hovedpulsåra) ~ fører oksygenrikt blod ut i kroppen
 pa = lungearterien ~ fører oksygenfattig blod til lungene
 ra = høyre forkammer ~ tar imot blod fra kroppen
 la = venstre forkammer ~ tar imot blod fra lungene
 rv = høyre hjertekammer ~ pumper blod til lungene
 lv = venstre hjertekammer ~ har tykkest vegg og pumper ut i kroppen
no-lunger = lungs | Pusteorganene
 nose = nesehulen ~ varmer og renser lufta
 dia = mellomgulvet ~ trekker seg sammen når vi puster inn
 lung = lunga ~ er full av små luftblærer
 trach = luftrøret ~ holdes åpent av bruskringer
 bron = bronkien ~ forgreiner seg inne i lunga
 alv = alveolen ~ her byttes oksygen og karbondioksid med blodet
no-blodaare = sg-vessel | Blodet ved cellene
 art = arterien ~ fører blod fra hjertet
 cap = kapillæret ~ har vegg som er bare ett cellelag tykk
 vein = venen ~ fører blod tilbake til hjertet
 cell = kroppscella ~ bruker oksygen og sukker
 dif = utvekslingen ~ skjer ved diffusjon
no-tarmtott = sg-villus | En tarmtott i tynntarmen
 epi = epitelet ~ bare ett cellelag tykt
 mic = mikrovilli ~ gjør overflaten enda større
 cap = blodkarene ~ tar opp sukker og aminosyrer
 lac = lymfekaret ~ tar opp fettet
no-foster = sg-plac | Fosteret i livmora
 ute = livmora ~ har sterke muskler
 sac = fosterhinna ~ holder på vannet
 flu = fostervannet ~ demper støt
 pla = morkaka ~ her byttes oksygen og næring mellom mor og foster
 cord = navlestrengen ~ forbinder fosteret med morkaka
 bab = fosteret ~ vokser i omtrent ni måneder
no-livmor = sg-female | Indre kjønnsorganer med eggstokker, sett forfra
 duct = egglederen ~ her skjer befruktningen som oftest
 ov = eggstokken ~ her modnes eggene
 ut = livmora ~ her fester det befruktede egget seg
 cer = livmorhalsen ~ den nedre åpningen i livmora
 vag = skjeden ~ går fra livmora og ut av kroppen
no-atom = atom | Delene i et atom
 shell = elektronskallet ~ her beveger elektronene seg
 nuc = kjernen ~ har nesten all massen
 pro = protonet ~ er positivt ladd
 neu = nøytronet ~ har ingen ladning
 ele = elektronet ~ er negativt ladd og svært lett
no-destillasjon = sg-distil | Destillasjon
 flask = kolben ~ her koker blandingen
 ther = termometeret ~ viser temperaturen i dampen
 cond = kjøleren ~ kjøler dampen til væske
 rec = forlaget ~ samler destillatet
 heat = varmekilden ~ får væsken til å koke
no-kromatografi = sg-chroma | Kromatografi av tusjfarger
 paper = filterpapiret ~ er den stasjonære fasen
 solv = løsemiddelet ~ er den mobile fasen
 start = startlinja ~ tegnes med blyant
 front = væskefronten ~ så langt væsken har kommet
 one = det rene fargestoffet ~ gir bare én flekk
 mix = blandingen ~ deler seg i flere flekker
no-linse = sg-lens | Bildet i ei samlelinse
 ax = den optiske aksen ~ går rett gjennom midten av linsa
 obj = gjenstanden ~ står utenfor brennpunktet
 lens = samlelinsa ~ er tykkest på midten
 ray = den parallelle strålen ~ brytes gjennom brennpunktet
 f = brennpunktet F ~ her samles parallelt lys
 img = bildet ~ står opp ned og kan fanges på en skjerm
no-skygge = sg-torch | Slik blir det skygge
 ray = strålen ~ går rett fram
 scr = skjermen ~ her ser vi skyggen
 torch = lommelykta ~ er lyskilden
 obj = gjenstanden ~ stopper lyset
 sh = skyggen ~ stedet lyset ikke når
no-karbon = carbon | Karbonkretsløpet
 tree = fotosyntesen ~ tar karbondioksid fra lufta
 cow = celleåndingen ~ sender karbondioksid tilbake til lufta
 fac = forbrenningen ~ slipper ut karbon som har ligget lenge i berggrunnen
 sea = havet ~ løser og slipper ut karbondioksid
 dec = nedbryterne ~ bryter ned døde planter og dyr
 coal = det fossile brenselet ~ ble dannet gjennom millioner av år
no-drivhus = ca-green | Drivhuseffekten
 gas = drivhusgassene ~ tar opp og sender ut varmestråling
 land = bakken ~ tar opp sollys og blir varm
 ice = snø og is ~ reflekterer det meste av lyset
 sun = sollyset ~ mye går rett gjennom atmosfæren
 ir = varmestrålingen fra bakken ~ er infrarød
 back = strålingen tilbake ~ varmer bakken en gang til
 out = strålingen ut i verdensrommet ~ kjøler jorda
no-sykkel = ca-bike | Teknikken i en sykkel
 whe = hjulet ~ ruller i stedet for å skli
 bra = bremsehendelen ~ er en vektstang
 sea = setet ~ bærer syklisten
 cha = kjedet ~ overfører krafta til bakhjulet
 rea = det bakre tannhjulet ~ driver bakhjulet
 fro = det fremre tannhjulet ~ drives av pedalene
no-vindkraft = ie-turbine | Inni ei vindturbin
 blade = rotorbladet ~ fanger bevegelsesenergien i vinden
 hub = navet ~ holder bladene sammen
 gear = giret ~ øker farten på akselen
 shaft = akselen ~ overfører rotasjonen
 gen = generatoren ~ gjør bevegelse om til elektrisk energi
 tow = tårnet ~ løfter rotoren opp der det blåser mer
 cab = kabelen ~ fører strømmen til strømnettet
no-vannkraft = nz-hydro | Et norsk vannkraftverk
 lake = magasinet ~ lagrer potensiell energi høyt til fjells
 dam = demningen ~ holder vannet tilbake
 pen = rørgata ~ fører vannet ned med høyt trykk
 tur = turbinen ~ snurrer når vannet treffer skovlene
 gen = generatoren ~ gjør bevegelsesenergi om til elektrisk energi
 riv = utløpet ~ fører vannet videre til elva eller fjorden
no-kraftmaler = sg-spring | En kraftmåler
 spr = fjæra ~ blir lengre når krafta øker
 ptr = viseren ~ peker på krafta
 sca = skalaen ~ er delt inn i newton
 hook = kroken ~ her henger du gjenstanden
 load = loddet ~ trekkes ned av tyngdekrafta
no-mitose = ca-mitosis | Fire trinn i mitosen
 pro = profase ~ kromosomene blir korte og tykke
 met = metafase ~ kromosomene ligger på rekke i midten
 ana = anafase ~ kromatidene trekkes fra hverandre
 tel = telofase ~ to nye cellekjerner dannes
no-organeller = ca-energy | Mitokondrium og kloroplast
 mout = den ytre membranen i mitokondriet ~ omgir organellen
 min = den foldede indre membranen ~ her sitter elektrontransportkjeden
 mat = matriksen ~ her skjer sitronsyresyklusen
 cout = membranen rundt kloroplasten ~ omgir organellen
 str = stroma ~ her skjer Calvin-syklusen
 gra = tylakoidene ~ her fanges lyset, og oksygen frigjøres
no-elektromagnet = in-emag | En elektromagnet
 nail = jernspikeren ~ forsterker magnetfeltet
 coil = spolen ~ blir magnetisk når det går strøm i den
 clip = bindersene ~ er av stål og trekkes mot magneten
 bat = batteriet ~ driver strømmen
 sw = bryteren ~ slår magneten av og på
no-elmotor = sg-motor | En likestrømsmotor
 n = nordpolen ~ hører til den faste magneten
 s = sørpolen ~ den motsatte polen
 coil = strømsløyfa ~ får en kraft på hver side
 com = kommutatoren ~ snur strømmen hver halve runde
 br = børstene ~ leder strømmen til den delen som snurrer
 bat = batteriet ~ driver strømmen
no-trafo = sg-trans | En transformator som senker spenningen
 core = jernkjernen ~ leder magnetfeltet til den andre spolen
 pri = primærspolen ~ har mange viklinger
 sec = sekundærspolen ~ har få viklinger
 in = spenningen inn ~ er vekselspenning fra stikkontakten
 load = apparatet ~ får lavere spenning
no-gullfolie = nz-foil | Gullfolieforsøket til Rutherford
 src = strålekilden ~ sender ut alfapartikler
 foil = gullfolien ~ er bare noen hundre atomer tykk
 st = rett gjennom ~ slik går nesten alle partiklene
 small = liten avbøyning ~ partikler som passerer nær en kjerne
 back = sprett bakover ~ viser at kjernen er liten og tung
 scr = skjermen ~ blinker der partiklene treffer
no-raffineri = sg-frac | Råolje deles opp i et raffineri
 gas = gassene ~ har lavest kokepunkt
 pet = bensinen ~ har korte karbonkjeder
 ker = parafinen ~ brukes som flydrivstoff
 die = dieselen ~ brukes i lastebiler
 lub = smøreoljen ~ er tyktflytende
 bit = bitumenet ~ brukes i asfalt
 cru = råoljen ~ varmes opp før den går inn i tårnet
no-bolge = wave | En transversal bølge
 cr = bølgetoppen ~ det høyeste punktet
 tr = bølgedalen ~ det laveste punktet
 am = amplituden ~ måles fra likevektslinja til toppen
 wl = bølgelengden ~ avstanden mellom to topper
no-gryte = id-dapur | Varme i ei gryte
 api = varmekilden ~ gir varme nedenfra
 pan = bunnen av gryta ~ leder varme gjennom metallet
 air = vannet som sirkulerer ~ frakter varme med strømning
 gag = håndtaket ~ er av et materiale som leder varme dårlig
 rad = varmestrålingen ~ merkes på hånda uten at du rører gryta
no-solgangsbris = in-breeze | Solgangsbris en sommerdag
 land = stranda ~ varmes raskt av sola
 sea = sjøen ~ varmes langsomt
 up = den varme lufta ~ stiger over land
 bre = solgangsbrisen ~ kjølig luft inn fra sjøen
 top = returstrømmen ~ går ut mot sjøen høyt oppe
no-jordskjelv = ph-lindol | Et jordskjelv
 fault = forkastningen ~ sprekken der berget glir
 foc = hyposenteret ~ her starter skjelvet
 epi = episenteret ~ på overflaten rett over
 wave = de seismiske bølgene ~ sprer seg i alle retninger
 house = huset ~ rister mer jo nærmere det ligger
no-antistoff = in-antib | Et antistoff og et antigen
 hvy = de tunge kjedene ~ danner en Y
 lgt = de lette kjedene ~ sitter ytterst på armene
 bind = bindingsstedet ~ passer bare til ett bestemt antigen
 ss = disulfidbroen ~ holder kjedene sammen
 ag = antigenet ~ sitter på overflaten av smittestoffet
no-podsol = ca-soil | Jordlagene i barskogen
 lit = strøet ~ barnåler og blader som nettopp har falt
 top = humusen ~ mørk og full av nedbrytere
 worm = meitemarken ~ blander og lufter jorda
 sub = utfellingslaget ~ er rustrødt av jern som vannet har fraktet ned
 par = morenen ~ stein og grus som isbreen la igjen
 bed = berggrunnen ~ ligger nederst
no-vannverk = ca-treat | Fra drikkevannskilden til krana
 int = inntaket ~ henter vann fra innsjøen
 coa = fellingen ~ klumper sammen smuss
 set = sedimenteringen ~ klumpene synker til bunns
 fil = sandfilteret ~ fanger de siste partiklene
 dis = desinfiseringen ~ gjør bakterier og virus ufarlige
 tap = krana ~ gir drikkevann hjemme
no-nyre = ca-nephron | Et nefron i nyra
 glo = glomerulus ~ her presses væske ut av blodet
 bow = Bowmans kapsel ~ samler filtratet
 pct = den proksimale tubulus ~ tar tilbake glukose og det meste av vannet
 loh = Henles sløyfe ~ gjør vevet rundt salt
 dct = den distale tubulus ~ finjusterer saltene
 col = samlerøret ~ tar opp mer vann når det er mye ADH
no-galvanisk = ca-galv | En galvanisk celle: sink og kobber
 zns = sinksulfatløsningen ~ får flere sinkioner
 cus = kobbersulfatløsningen ~ blir blekere
 an = sinkelektroden ~ er anode og løses opp
 cat = kobberelektroden ~ er katode og blir tykkere
 sb = saltbrua ~ lar ioner vandre, så ladningen jevnes ut
 wir = ledningen ~ fører elektroner fra sink til kobber
no-forkobring = sg-cellz | Ei skje får kobberbelegg ved elektrolyse
 sol = kobbersulfatløsningen ~ inneholder kobberioner
 an = kobberstaven ~ er anode og løses opp
 cat = skjea ~ er katode og får et lag med kobber
 bat = spenningskilden ~ driver reaksjonen
 ion = kobberionet ~ vandrer mot skjea
no-dobbeltspalte = in-ydse | Youngs dobbeltspalte
 src = den første spalten ~ gir lys i takt
 two = de to spaltene ~ sender ut bølger i takt
 wav = bølgene ~ legges oppå hverandre bak spaltene
 scr = skjermen ~ viser stripemønsteret
 br = den lyse stripa ~ veiforskjellen er et helt antall bølgelengder
 dk = den mørke stripa ~ bølgene slokker hverandre
no-hydraulikk = ca-lift | En hydraulisk billøfter
 fl = væsken ~ fører trykket videre i alle retninger
 sp = det lille stempelet ~ trenger liten kraft
 fo = krafta ~ trykker på det lille stempelet
 bp = det store stempelet ~ gir stor kraft
 car = bilen ~ løftes bare et lite stykke
no-fag = id-fag | En bakteriofag på en bakterie
 kap = kapsidet ~ et skall av proteiner
 dna = arvestoffet ~ sprøytes inn i bakterien
 leh = halsen ~ forbinder hodet med halen
 eko = halen ~ trekker seg sammen ved infeksjonen
 ser = halefibrene ~ kjenner igjen overflaten på bakterien
 bak = bakterien ~ er vertscella
no-operon = in-lacop | Lac-operonet hos E. coli
 i = genet i ~ koder for repressoren
 p = promotoren ~ her binder RNA-polymerase seg
 o = operatoren ~ her binder repressoren seg
 rep = repressoren ~ blokkerer når det ikke er laktose
 z = lacZ ~ gir enzymet som spalter laktose
 y = lacY ~ gir proteinet som slipper laktose inn
 a = lacA ~ det tredje genet i operonet
no-stengel = in-dicot | Et tverrsnitt av en ung stengel
 epi = epidermis ~ det ytterste vernet
 cor = barken innenfor epidermis ~ lagrer næring
 pith = margen ~ ligger i midten
 phl = silvevet (floem) ~ frakter sukker
 cam = kambiet ~ lager nye ledningsceller
 xyl = vedvevet (xylem) ~ frakter vann oppover
no-kompost = in-compost | Inni en kompostbinge
 cov = lokket ~ holder på varmen
 kit = matrestene ~ gir nitrogen
 dry = de tørre bladene ~ gir karbon og slipper inn luft
 wor = markene ~ spiser og blander
 com = den ferdige jorda ~ er mørk og lukter skog
no-varmekraft = za-power | Et kullkraftverk, slik det finnes i mange land
 coal = kullet ~ er det fossile brenselet
 boil = kjelen ~ gjør vann om til damp
 turb = turbinen ~ snurrer av dampen
 gen = generatoren ~ gjør bevegelse om til strøm
 pyl = kraftlinja ~ frakter strøm med høy spenning
 tow = kjøletårnet ~ sender spillvarmen ut i lufta
no-jorda = earth | Jordas indre
 crust = jordskorpa ~ det tynneste laget
 man = mantelen ~ det tykkeste laget
 out = den ytre kjernen ~ flytende jern og nikkel
 in = den indre kjernen ~ fast og varmest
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
RD, BL, GN, SAND = "#d1495b", "#2f7fc0", "#2f8f57", "#ecd9a6"
# ---- terskelfjord
PIC["no-fjord"] = ("En fjord med terskel, sett i snitt", R(0, 0, 360, 240, "#e3f0f8", 0) + P("M250,60L300,8L360,44V240H250Z", "#c3cdc4", 0) + P("M150,190L262,124L268,240H150Z", "#a98b66", 0), [
 ("bre", "breen", "gravde ut fjorden i istida", P("M296,12L324,24L312,44L286,40Z", "#f4fbff", 2.4), 334, 20), ("elv", "elva", "fører ferskvann ut i fjorden", P("M300,42Q296,60 270,70", "none", 7, "#8cc4e6"), 330, 70),
 ("bra", "brakkvannet på toppen", "er lettere enn sjøvann og flyter øverst", P("M0,74H276L268,92H0Z", "#b9e0f2", 2), 150, 83), ("sjo", "sjøvannet", "er salt og fullt av plankton og fisk", P("M0,92H268L262,124H92Q76,108 62,118Q40,146 0,150Z", "#7fb8dc", 2), 210, 108),
 ("bas", "bassengvannet", "blir sjelden skiftet ut, så oksygenet kan ta slutt", P("M92,124H262Q250,206 186,212Q120,212 92,124Z", "#3f7fb0", 2), 180, 164), ("ter", "terskelen", "er en grunn rygg som breen la igjen", P("M0,150Q40,146 62,118Q76,108 92,124Q120,212 186,212V240H0Z", "#a98b66", 2.4), 60, 190)])
# ---- fra skog til snaufjell
PIC["no-fjell"] = ("Fra dalen til snaufjellet", R(0, 0, 360, 240, "#e3f0f8", 0), [
 ("top", "toppen", "her vokser det nesten bare lav, og snøen blir liggende lenge", P("M214,14L262,72L240,66L216,78L190,64L168,72Z", "#f4fbff"), 296, 34), ("sna", "snaufjellet", "ligger over tregrensa; her vokser lyng, mose og dvergbjørk", P("M168,72L190,64L216,78L240,66L262,72L292,112H130Z", "#c3cf8f"), 96, 90),
 ("rei", "reinen", "har brede klauver som bærer på snø", P("M192,96Q208,88 224,96L228,110H222L218,102H200L196,110H190Z", "#8a6b4f", 2) + P("M224,96L232,87M232,87q-7,-9 2,-14M232,87q7,-7 7,-12", "none", 2.6, "#6b4b32"), 262, 98), ("bjo", "fjellbjørkeskogen", "danner tregrensa i Norge", P("M130,112H292L320,158H98Z", "#a8cc6c") + "".join(P("M%d,152V136" % x, "none", 3, "#f4f1ea") + E(x, 130, 9, 10, "#7fb04c", 1.6) for x in (124, 150, 176, 246, 272, 298)), 60, 138),
 ("bar", "barskogen", "er mest gran og furu", P("M98,158H320L356,220H60Z", "#5f9a63") + "".join(P("M%d,212l9,-34l9,34Z" % x, "#2f6b45", 1.6) for x in range(84, 330, 28)), 34, 180), ("dal", "dalbunnen", "her er det varmest, og her dyrkes jorda", R(0, 220, 360, 20, "#d8c27a", 2), 180, 230)])
# ---- lakseoppdrett
PIC["no-merd"] = ("En merd med oppdrettslaks", R(0, 0, 360, 66, "#e3f0f8", 0) + R(0, 66, 360, 174, "#8cc4e6", 0) + P("M0,214Q90,204 180,214T360,210V240H0Z", "#a98b66", 2), [
 ("rin", "flyteringen", "holder nota oppe", P("M82,62H278", "none", 11, "#3b4a54") + HIT(180, 62, 98, 9), 180, 40), ("not", "nota", "er et nett som hindrer at laksen rømmer", P("M92,68Q96,176 180,184Q264,176 268,68", "none", 4, "#3b4a54") + "".join(P("M%d,70V%d" % (x, y), "none", 1.2, "#3b4a54") for x, y in ((120, 152), (150, 176), (210, 176), (240, 152))), 302, 140),
 ("lak", "laksen", "spiser pellets og vokser til slakt", "".join(P("M%d,%dq16,-14 36,0l10,-7v14l-10,-7q-20,14 -36,0Z" % (x, y), "#c7d0d6", 1.8) for x, y in ((112, 100), (176, 92), (150, 128), (204, 126))), 180, 156), ("for", "fôret", "kommer fra flåten gjennom en slange", P("M330,54Q250,18 196,58", "none", 4, "#ea7a1f") + E(196, 74, 3, 3, "#8a5a32", 0) + E(188, 82, 3, 3, "#8a5a32", 0) + E(204, 82, 3, 3, "#8a5a32", 0) + R(306, 50, 48, 20, "#d1495b", 2), 288, 24),
 ("avf", "avfallet på bunnen", "fôrrester og avføring tærer på oksygenet", "".join(E(x, 206, 7, 4, "#5b4636", 1) for x in range(140, 230, 14)), 184, 226), ("vil", "villaksen", "kan få lakselus fra merden", P("M20,120q20,-16 44,0l12,-9v18l-12,-9q-24,16 -44,0Z", "#8fa3ae", 2) + E(30, 118, 2, 2, "#1b1b1b", 0), 46, 146)])
# ---- pant og kildesortering
_bin = lambda x, c, m: P("M%d,92H%dL%d,196H%dZ" % (x, x + 52, x + 47, x + 5), c) + R(x - 3, 80, 58, 13, c) + m
PIC["no-sortering"] = ("Kildesortering og pant", R(0, 0, 360, 240, "#eef4e6", 0) + P("M0,196H360V240H0Z", "#c9d3b9", 0), [
 ("mat", "matavfall", "blir biogass og gjødsel", _bin(8, "#2f8f57", E(34, 134, 12, 12, "#e25b4c", 2) + P("M34,122q2,-8 8,-9", "none", 2.6, "#4f7a34")), 34, 218), ("pap", "papp og papir", "blir ny papp", _bin(80, "#6aa9d8", P("M94,112H118V152H94Z", "#e6d3ae", 2)), 106, 66), ("pla", "plastemballasje", "smeltes til korn og blir nye ting", _bin(152, "#b58ad6", P("M172,116H184V124Q190,130 190,140V158H166V140Q166,130 172,124Z", "#e8f4fa", 2)), 178, 218),
 ("gla", "glass og metall", "smeltes om igjen og igjen", _bin(224, "#f0a24a", P("M234,112H246V120Q252,126 252,136V158H228V136Q228,126 234,120Z", "#d6efdc", 2) + R(256, 126, 14, 30, "#a9b2b8", 2)), 250, 66), ("pan", "panteautomaten", "gir penger igjen for flasker og bokser", R(296, 60, 56, 136, "#4b5a66") + E(324, 104, 15, 15, "#1f2930", 2) + R(306, 70, 36, 12, "#9bdca8", 1.6) + R(308, 134, 32, 40, "#dfe5e8", 1.6), 310, 218)])
# ---- rein
PIC["no-rein"] = ("Reinen er bygd for vinteren", R(0, 0, 360, 240, "#dfeaf3", 0) + P("M0,196H360V240H0Z", "#fbfdff", 0), [
 ("pel", "pelsen", "hule hår med luft inni isolerer", P("M118,92Q170,72 262,86Q288,100 280,140Q230,158 170,152Q126,146 118,120Z", "#a08d7c"), 206, 118), ("gev", "geviret", "også simlene (hunnene) har gevir", P("M104,64Q84,48 92,18M88,40Q74,36 66,24M104,64Q118,44 142,34M124,44Q124,28 134,18", "none", 5, "#8a6b4a"), 158, 18),
 ("mul", "mulen", "varmer lufta før den når lungene", P("M118,96Q112,66 98,62Q78,64 58,92Q50,104 60,110Q82,112 98,118Q108,128 120,124Z", "#8a7767") + E(88, 80, 3, 3, "#1b1b1b", 0), 40, 128), ("bei", "beina", "holder lavere temperatur enn kroppen og sparer varme", P("M140,148H152L150,196H140ZM166,152H178L176,196H166ZM238,150H250L250,196H240ZM262,144H274L276,196H266Z", "#7a6657"), 208, 178),
 ("kla", "klauvene", "spriker, så reinen ikke synker så lett ned i snøen", P("M134,196H156V208H134ZM162,196H182V208H162ZM234,196H256V208H234ZM262,196H284V208H262Z", "#3b332d", 1.6), 208, 222), ("lav", "reinlaven", "er vintermaten under snøen", "".join(P("M%d,224q-4,-10 -8,-10M%d,224q0,-12 2,-14M%d,224q4,-8 10,-8" % (x, x, x), "none", 3, "#b9c78a") for x in (44, 66, 88)), 66, 206)])
# ---- nordlys
PIC["no-nordlys"] = ("Slik oppstår nordlys", R(0, 0, 360, 240, "#1f2a4d", 0), [
 ("sol", "sola", "sender ut ladde partikler", P("M0,40A84,84 0 0,1 0,200Z", "#f6c33d"), 34, 214), ("vin", "solvinden", "når jorda etter et par døgn", P("M96,90H176M90,120H184M96,150H176", "none", 5, "#f3d98a") + P("M168,82L180,90L168,98M176,112L188,120L176,128M168,142L180,150L168,158", "none", 4, "#f3d98a") + HIT(136, 120, 48, 40), 136, 66),
 ("mag", "magnetfeltet", "feltet rundt jorda leder partiklene mot polene", P("M268,78Q214,20 206,120Q214,220 268,162M268,78Q328,10 348,120Q328,230 268,162", "none", 3.4, "#8fb7e6"), 296, 222), ("jor", "jorda", "er beskyttet av magnetfeltet", E(268, 120, 42, 42, "#5aa0d8") + P("M246,100q16,-14 30,-6q8,14 -8,22q-18,2 -22,-16Z", "#7fbf6b", 0), 268, 124),
 ("nor", "nordlyset", "oksygen høyt oppe lyser grønt når partiklene treffer", P("M242,84q4,-24 10,-6q4,-20 10,-4q4,-20 10,-2q6,-18 10,2q6,-14 12,8", "none", 6, "#5fe39a"), 212, 32)])
# ---- snøhule
PIC["no-snohule"] = ("En snøhule holder på varmen", R(0, 0, 360, 240, "#c6d6e6", 0) + P("M0,208H360V240H0Z", "#8b98a5", 0), [
 ("tak", "snøtaket", "lufta i snøen isolerer", P("M20,208Q40,60 190,48Q320,50 344,208H300Q292,96 200,92Q120,92 108,150H76V208Z", "#fbfdff"), 190, 70), ("pus", "pustehullet", "slipper inn frisk luft", P("M236,50L246,100", "none", 9, "#9cb8d2"), 276, 36), ("var", "den varme lufta", "stiger og blir liggende høyt i hula", E(206, 118, 66, 20, "#f7c7a0", 1.6), 206, 118),
 ("ben", "soveplassen", "ligger høyere enn inngangen", P("M150,166H298V208H150Z", "#eaf2f9", 2.4) + E(222, 160, 48, 9, "#2f7fc0", 2), 222, 190), ("kul", "kuldegropa", "den kalde, tunge lufta synker ned hit", P("M76,150H150V208H76Z", "#8cb4d8", 2), 112, 182), ("inn", "inngangen", "dekkes med en sekk mot vinden", P("M22,206H76V176H34Z", "#6b7f92", 2), 40, 226)])
# ---- aluminiumsverk
PIC["no-aluminium"] = ("Elektrolyse av aluminium", R(0, 0, 360, 240, "#f2f0ea", 0) + P("M50,92V206H310V92H288V184H72V92Z", "#8d8f94"), [
 ("str", "strømmen inn", "aluminiumsverk trenger svært mye elektrisk energi", P("M60,30H300", "none", 10, "#ea7a1f") + HIT(180, 30, 120, 10), 180, 14), ("ano", "karbonanodene", "karbonet reagerer med oksygen og blir CO₂", "".join(R(x, 50, 44, 78, "#3b3f44", 2.4) + P("M%d,50V34" % (x + 22), "none", 5) for x in (92, 158, 224)), 180, 90), ("oks", "aluminiumoksidet", "er løst i smeltet kryolitt", R(72, 110, 216, 46, "#f6d38a", 2) + "".join(R(x, 110, 44, 18, "#3b3f44", 0) for x in (92, 158, 224)), 180, 142),
 ("met", "det flytende aluminiumet", "samler seg på bunnen", R(72, 156, 216, 28, "#cfd9e2", 2.4), 180, 170), ("kat", "katoden", "her får aluminiumionene elektroner", R(72, 184, 216, 14, "#55585e", 2.4), 180, 218), ("gas", "avgassen", "blir samlet opp og renset", P("M300,86Q320,70 312,52Q330,44 324,24", "none", 6, "#9fb3bd"), 330, 104)])
# ---- petroleumsfelle i Nordsjøen
PIC["no-olje"] = ("En oljefelle under Nordsjøen", R(0, 0, 360, 50, "#e3f0f8", 0) + R(0, 50, 360, 34, "#7fb8dc", 0), [
 ("bor", "brønnen", "leder oljen og gassen opp", R(160, 22, 60, 16, "#d1495b", 2.4) + P("M170,38V84M210,38V84", "none", 5, "#55585e") + P("M190,38V148", "none", 5, "#1b1b1b"), 262, 30), ("tak", "takbergarten", "er tett skifer som stopper oljen", P("M0,84H360V166Q280,152 190,112Q100,152 0,166Z", "#8f969c", 2), 66, 114), ("gas", "gassen", "er lettest og ligger øverst", P("M190,112Q222,126 246,136H134Q158,126 190,112Z", "#f7e08a", 2), 226, 104),
 ("olj", "oljen", "flyter oppå vannet i porene", P("M134,136H246Q274,147 292,152H88Q110,146 134,136Z", "#4a4038", 2), 116, 144), ("van", "saltvannet", "fyller porene under oljen", P("M88,152H292Q326,162 360,166V196H0V166Q48,162 88,152Z", "#8cc4e6", 2), 180, 176), ("kil", "kildebergarten", "her ble rester av plankton til olje gjennom millioner av år", R(0, 196, 360, 44, "#5b4636", 2), 180, 218)])
_sp = lambda x, y, k=1: P("M%d,%dV%d" % (x, y + 26 * k, y + 36 * k), "none", 5, "#7a5230") + P("M%d,%dl%d,%dh%dz" % (x, y - 30 * k, 18 * k, 58 * k, -36 * k), "#3f7d4a", 2)
def _swap(pic, part, d): PIC[pic] = PIC[pic][:2] + ([q[:3] + (d,) + tuple(q[4:]) if q[0] == part else q for q in PIC[pic][2]],) + tuple(PIC[pic][3:])
_swap("no-solgangsbris", "land", P("M0 176Q90 156 190 190V240H0Z", "#c9c2ae", 2.4) + _sp(26, 134) + _sp(60, 128))
WEB = {
 "no-hav": (["Planteplankton@plankton; Tare@kelp", "Raudåte@shrimp; Kråkebolle", "Lodde@fish; Steinbit@fish", "Torsk@fish; Sel@seal"], "Planteplankton>Raudåte Tare>Kråkebolle Raudåte>Lodde Kråkebolle>Steinbit Lodde>Torsk Lodde>Sel Steinbit>Sel Torsk>Sel"),
 "no-skog": (["Blåbærlyng@leaf; Furu@tree", "Larve@caterpillar; Klatremus@mouse; Elg@deer", "Kjøttmeis@bird; Rødrev@fox", "Hønsehauk@hawk; Ulv"], "Blåbærlyng>Larve Blåbærlyng>Klatremus Blåbærlyng>Elg Furu>Elg Larve>Kjøttmeis Klatremus>Rødrev Kjøttmeis>Hønsehauk Elg>Ulv"),
 "no-fjell": (["Reinlav@fungus; Fjellbjørk@leaf", "Villrein@deer; Lemen@mouse; Fjellrype@bird", "Fjellrev@fox; Jerv", "Kongeørn@hawk"], "Reinlav>Villrein Fjellbjørk>Villrein Fjellbjørk>Lemen Fjellbjørk>Fjellrype Lemen>Fjellrev Villrein>Jerv Fjellrype>Fjellrev Fjellrype>Kongeørn Fjellrev>Kongeørn"),
 "no-tjern": (["Alger@plankton; Nøkkerose@leaf", "Vannloppe@shrimp; Damsnegl@snail", "Ørret@fish; Øyenstikkerlarve", "Oter@otter; Gjedde@fish"], "Alger>Vannloppe Nøkkerose>Damsnegl Alger>Damsnegl Vannloppe>Øyenstikkerlarve Vannloppe>Ørret Damsnegl>Ørret Øyenstikkerlarve>Ørret Ørret>Oter Ørret>Gjedde"),
}
import pics_sci
C = """heating | tid → | temperatur | Is varmes jevnt. Dra prikken dit isen <b>smelter</b>. ~ Mens isen smelter, er det 0 °C hele tida. Det er det første vannrette stykket. | Is varmes jevnt. Dra prikken dit vannet <b>koker</b>. ~ Mens vannet koker, er det 100 °C hele tida. Det er det andre vannrette stykket. | Is varmes jevnt. Dra prikken dit alt er <b>flytende vann</b>. ~ Mellom de to vannrette stykkene er alt flytende, og temperaturen stiger.
cooling | tid → | temperatur | Smeltet stearin kjøles ned. Dra prikken dit stearinen <b>størkner</b>. ~ Mens den størkner, står temperaturen nesten stille, og linja er vannrett. | Smeltet stearin kjøles ned. Dra prikken dit all stearinen er <b>fast</b>. ~ Etter det vannrette stykket er alt fast, og temperaturen synker videre.
logistic | tid → | antall individer | Dra prikken dit bestanden <b>vokser raskest</b>. ~ Midt på er kurven brattest: mange foreldre og fortsatt nok mat. | Dra prikken dit bestanden når <b>bæreevnen</b>. ~ Kurven flater ut: omtrent like mange fødes som dør.
exo | reaksjonsforløp → | energi | Dra prikken til <b>reaktantene</b>. ~ Reaktantene er til venstre. | Dra prikken til toppen av <b>aktiveringsenergien</b>. ~ Høyden fra reaktantene til toppen er aktiveringsenergien. | Dra prikken til <b>produktene</b>. ~ Produktene ligger lavere enn reaktantene, så reaksjonen er eksoterm.
enzyme | temperatur (°C) | enzymaktivitet | Dra prikken til <b>optimum</b> for et enzym hos mennesket. ~ Det virker best nær kroppstemperaturen. | Dra prikken dit enzymet <b>denatureres</b>. ~ Varmen endrer formen på det aktive setet, og substratet passer ikke lenger. | Dra prikken dit enzymet er <b>tregt fordi det er kaldt</b>. ~ Ved lav temperatur kolliderer molekylene sjelden.
lightrate | lysstyrke → | fotosyntesehastighet | Dra prikken dit <b>lyset</b> er den begrensende faktoren. ~ Der kurven stiger, gir mer lys raskere fotosyntese. | Dra prikken dit <b>noe annet enn lyset</b> begrenser. ~ Der kurven er flat, mangler det for eksempel karbondioksid eller varme.
rate | tid → | dannet gass | Dra prikken dit reaksjonen går <b>raskest</b>. ~ I starten er konsentrasjonen av reaktanter størst og kurven brattest. | Dra prikken dit reaksjonen er <b>ferdig</b>. ~ Kurven er vannrett: Det dannes ikke mer gass.
titr | tilsatt NaOH-løsning → | pH | En sterk syre titreres med en sterk base. Dra prikken til <b>ekvivalenspunktet</b>. ~ Midt i det bratte spranget er all syra nøytralisert. For sterk syre og sterk base er pH da 7. | En sterk syre titreres med en sterk base. Dra prikken dit det fortsatt er <b>mye syre igjen</b>. ~ Før spranget er det overskudd av syre, så pH er lav.
keeling | år | karbondioksid i lufta (ppm) | Dra prikken dit innholdet først når omtrent <b>400 ppm</b>. ~ Målestasjonen på Mauna Loa viste omtrent 400 ppm rundt 2014–2015. | Dra prikken dit innholdet var omtrent <b>350 ppm</b>. ~ Det var på slutten av 1980-tallet. I 1960 var det omtrent 317 ppm.
glucose | tid → | blodsukker | Noen spiser et måltid. Dra prikken dit det trengs <b>mest insulin</b>. ~ Blodsukkeret er høyest etter måltidet. Insulin får cellene til å ta opp glukose, og nivået synker. | Noen spiser et måltid. Dra prikken dit nivået er <b>normalt igjen</b>. ~ Negativ tilbakekobling fører nivået tilbake dit det startet.
action | tid (ms) | membranpotensial (mV) | Dra prikken til <b>hvilepotensialet</b>. ~ Innsida av cella er omtrent −70 mV sammenliknet med utsida. | Dra prikken dit natriumioner <b>strømmer inn</b> (depolarisering). ~ Natriumkanalene er åpne, og potensialet stiger raskt. | Dra prikken dit kaliumioner <b>strømmer ut</b> (repolarisering). ~ Kaliumkanalene åpnes, og potensialet synker igjen.
terminal | tid → | fart | En fallskjermhopper hopper. Dra prikken dit hun først faller med <b>konstant terminalfart</b>. ~ Luftmotstanden er blitt like stor som tyngden. | En fallskjermhopper hopper. Dra prikken dit <b>skjermen åpnes</b>. ~ Farten minker brått fordi luftmotstanden blir mye større.
predprey | tid → | antall dyr | Blå linje: harer. Rød linje: gauper. Dra prikken langs den blå linja dit <b>harene er flest</b>. ~ Det er toppen på den blå linja. Litt seinere når også gaupene en topp, for da har de rikelig med mat. | Blå linje: harer. Rød linje: gauper. Dra prikken langs den blå linja dit <b>harene er færrest</b>. ~ Gaupene har spist mange harer. Snart får de selv lite mat og blir færre.
equil | tid → | konsentrasjon | Blå: reaktant. Rød: produkt. Dra prikken dit reaksjonen har nådd <b>likevekt</b>. ~ Begge linjene er vannrette: Reaksjonene går like fort begge veier. | Blå: reaktant. Rød: produkt. Dra prikken dit <b>reaksjonen mot høyre går raskest</b>. ~ I starten er det mest reaktant, og linja er brattest.
bind | antall nukleoner → | bindingsenergi per nukleon | Dra prikken til de <b>mest stabile</b> kjernene. ~ Kurven har toppen sin nær jern. | Dra prikken til kjerner som kan gi energi ved <b>fusjon</b>. ~ Svært lette kjerner flytter seg opp den bratte delen når de slås sammen. | Dra prikken til kjerner som kan gi energi ved <b>fisjon</b>. ~ Svært tunge kjerner flytter seg opp kurven når de spaltes.
endo | reaksjonsforløp → | energi | Dra prikken til <b>produktene</b>. ~ Produktene ligger høyere enn reaktantene: Energi er tatt opp, og reaksjonen er endoterm. | Dra prikken til <b>toppen av energibarrieren</b>. ~ Høyden fra reaktantene til toppen er aktiveringsenergien."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv %s %d %d" % (n, len(q), len(c["c"])))
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["no-" + n] = c
from pics_sci_de import cv
CV["no-tromso"] = cv("Måned", "Dagslengde (timer)", [[0, 0], [4, 0], [10, 25], [25, 58], [36, 92], [39, 100], [55, 100], [58, 92], [72, 50], [86, 20], [90, 0], [100, 0]], [["Tromsø gjennom ett år. Dra prikken dit sola <b>ikke går ned i det hele tatt</b>.", 38, 56, "Omtrent fra slutten av mai til slutten av juli er det midnattssol i Tromsø."], ["Tromsø gjennom ett år. Dra prikken til høstjevndøgn, da <b>dag og natt er omtrent like lange</b> på høsten.", 69, 76, "I slutten av september er dagen omtrent tolv timer overalt på jorda."]], sm=1, xt=[[0, "jan"], [25, "apr"], [50, "jul"], [75, "okt"], [100, "jan"]])
WEB = {k + "-nett": v for k, v in WEB.items()}
