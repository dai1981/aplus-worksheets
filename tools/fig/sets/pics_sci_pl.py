# -*- coding: utf-8 -*-
"""Polska (podstawa programowa: edukacja przyrodnicza, przyroda, biologia, chemia, fizyka, geografia): drawings that other countries use too, with the words of Polish schoolbooks,
own drawings (map of Poland with its belts of relief, rivers, parks and raw materials, recycling bins, a young glacial landscape, the vegetation belts of the Tatra mountains, a bison, the Wieliczka salt mine,
Łukasiewicz's kerosene lamp, alpha/beta/gamma rays for Maria Skłodowska-Curie, contour lines, a compass rose, the layers of the atmosphere, the solar system of Copernicus) and Polish curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ w powietrzu", "solar eclipse": "zaćmienie Słońca", "lunar eclipse": "zaćmienie Księżyca", "right side": "strona prawa", "left side": "strona lewa"}
T = """pl-zmysly = fr-sens | Narządy zmysłów
 peau = skóra ~ czuje ciepło, zimno, dotyk i ból
 yeux = oczy ~ odbierają światło
 nez = nos ~ rozpoznaje zapachy
 langue = język ~ rozpoznaje smaki
 oreilles = uszy ~ odbierają dźwięki
 chev = włosy ~ same niczego nie czują
pl-cialo = body | Moje ciało
 head = głowa ~ chroni mózg
 neck = szyja ~ pozwala obracać głową
 arm = ręka ~ sięga i podnosi
 shoulder = bark ~ łączy rękę z tułowiem
 chest = klatka piersiowa ~ chroni serce i płuca
 tummy = brzuch ~ tu jest żołądek i jelita
 elbow = łokieć ~ zgina rękę
 hand = dłoń ~ chwyta przedmioty
 leg = noga ~ chodzi i skacze
 knee = kolano ~ zgina nogę
 foot = stopa ~ utrzymuje cię na ziemi
pl-roslina = plant | Roślina kwiatowa
 root = korzeń ~ pobiera wodę i trzyma roślinę w ziemi
 stem = łodyga ~ prowadzi wodę do liści
 leaf = liść ~ chwyta światło i wytwarza pokarm
 flower = kwiat ~ z niego powstają nasiona
pl-owad = insect | Owad
 ant = czułki ~ służą do węchu i dotyku
 leg = sześć odnóży ~ po trzy z każdej strony
 abd = odwłok ~ to tylna część ciała
 tho = tułów ~ do niego przyczepione są odnóża i skrzydła
 head = głowa ~ ma oczy i narządy gębowe
 wing = skrzydło ~ pozwala latać
pl-ptak = bird | Ptak
 tail = ogon ~ pomaga sterować i hamować
 leg = noga ~ chwyta gałąź
 bod = pióra ~ chronią przed zimnem i wodą
 wing = skrzydło ~ odpycha powietrze
 head = głowa ~ ma oczy po bokach
 beak = dziób ~ jego kształt zdradza, co ptak je
pl-ryba = fish | Ryba
 tail = płetwa ogonowa ~ napędza rybę
 dor = płetwa grzbietowa ~ pomaga utrzymać równowagę
 bod = łuski ~ okrywają ciało
 gill = skrzela ~ pobierają tlen z wody
 eye = oko ~ nie ma powiek
 mo = otwór gębowy ~ tędy wchodzi woda i pokarm
pl-krowa = ie-cow | Krowa na pastwisku
 tail = ogon ~ odgania muchy
 body = brzuch ~ mieści czterokomorowy żołądek
 leg = nogi ~ dźwigają ciężkie zwierzę
 hoof = racice ~ to dwa twarde palce
 udd = wymię ~ daje mleko
 head = pysk ~ skubie trawę
 ear = ucho ~ nosi kolczyk z numerem
pl-las = de-wald | Warstwy lasu
 bod = gleba ~ żyją tu dżdżownice i grzybnia
 moos = ściółka i mech ~ trzymają wilgoć
 kraut = runo ~ paprocie, zawilce, jagody
 strauch = podszyt ~ leszczyna i młode drzewa
 baum = korony drzew ~ mają najwięcej światła
pl-staw = de-teich | Jezioro od brzegu w głąb
 ufer = brzeg ~ rosną tu wierzby i olchy
 rohr = trzcina ~ kryje gniazda ptaków
 seero = grążel i grzybień ~ mają liście na wodzie
 tauch = moczarka ~ rośnie pod wodą i daje tlen
 frei = otwarta woda ~ pływają tu płoć i szczupak
 schl = muł ~ żyją w nim larwy i bakterie
pl-ziarno = seed | Nasiono fasoli w środku
 coat = łupina ~ chroni zarodek
 food = liścień ~ to zapas pokarmu
 shoot = zawiązek pędu ~ rośnie ku światłu
 root = zawiązek korzenia ~ wychodzi pierwszy
pl-kwiat = flower | Budowa kwiatu
 sepal = działka kielicha ~ chroni pąk
 petal = płatek korony ~ wabi owady
 fil = nitka pręcika ~ podtrzymuje główkę
 anther = główka pręcika ~ wytwarza pyłek
 ovary = zalążnia ~ zmienia się w owoc
 ovule = zalążek ~ zmienia się w nasiono
 style = szyjka słupka ~ łączy znamię z zalążnią
 stigma = znamię słupka ~ łapie pyłek
pl-lisc = leaf | Przekrój liścia
 cut = kutykula ~ chroni przed utratą wody
 up = skórka górna ~ przepuszcza światło
 pal = miękisz palisadowy ~ ma najwięcej chloroplastów
 sp = miękisz gąbczasty ~ ma przestrzenie na gazy
 vein = wiązka przewodząca ~ dostarcza wodę i odbiera cukry
 gu = komórki szparkowe ~ otwierają i zamykają szparkę
 st = aparat szparkowy ~ tędy wchodzi dwutlenek węgla
pl-pogoda = de-wetter | Szkolna stacja pogody
 fahne = wiatrowskaz ~ pokazuje, skąd wieje wiatr
 wsack = rękaw ~ przy silnym wietrze staje poziomo
 therm = termometr ~ wisi w cieniu
 regen = deszczomierz ~ zbiera opad, odczyt w milimetrach
pl-woda = water | Obieg wody
 sea = morze ~ ma najwięcej wody na Ziemi
 gw = wody podziemne ~ to deszcz, który wsiąkł
 run = rzeka ~ zwraca wodę morzu
 eva = parowanie ~ zmienia wodę w niewidoczną parę
 con = skraplanie ~ tworzy kropelki, czyli chmurę
 pre = opad ~ spada jako deszcz, śnieg lub grad
pl-swieca = de-kerze | Płonąca świeca
 wachs = stała parafina ~ czeka na stopienie
 fluess = ciekła parafina ~ wsiąka w knot
 huell = zewnętrzna część płomienia ~ jest najgorętsza
 leucht = żółta część ~ świecą w niej drobiny sadzy
 dunk = ciemna część przy knocie ~ to para parafiny
 docht = knot ~ prowadzi paliwo do płomienia
pl-obwod = sg-circuit | Prosty obwód elektryczny
 wire = przewód ~ prowadzi prąd
 bulb = żarówka ~ świeci, gdy płynie prąd
 sw = wyłącznik ~ zamyka i otwiera obwód
 bat = bateria ~ jest źródłem energii
pl-symbole = symbols | Symbole w schematach
 cell = ogniwo ~ długa i krótka kreska
 batt = bateria ogniw ~ ogniwa połączone szeregowo
 lamp = żarówka ~ kółko z krzyżykiem
 so = otwarty wyłącznik ~ przerywa obwód
 motor = silnik ~ zamienia energię elektryczną w ruch
 buz = brzęczyk ~ wydaje dźwięk
pl-symbole2 = symbols2 | Oporniki i mierniki
 res = opornik ~ ogranicza prąd
 am = amperomierz ~ włączasz go szeregowo
 vm = woltomierz ~ włączasz go równolegle
 vr = opornica suwakowa ~ jej opór ustawiasz ręcznie
 ldr = fotorezystor ~ w świetle ma mniejszy opór
 di = dioda ~ przepuszcza prąd w jedną stronę
pl-szkielet = skeleton | Szkielet człowieka
 skull = czaszka ~ chroni mózg
 spine = kręgosłup ~ podtrzymuje ciało i osłania rdzeń kręgowy
 ribs = żebra ~ chronią serce i płuca
 arm = kość ramienna ~ leży między barkiem a łokciem
 pel = miednica ~ łączy tułów z nogami
 fem = kość udowa ~ jest najdłuższa
 shin = piszczel ~ leży z przodu podudzia
pl-zab = tooth | Przekrój zęba
 en = szkliwo ~ to najtwardsza, biała warstwa
 den = zębina ~ leży pod szkliwem
 pulp = miazga ~ ma nerwy i naczynia
 gum = dziąsło ~ otacza korzeń zęba
pl-zwierzeca = animalcell-lo | Komórka zwierzęca
 cyto = cytoplazma ~ wypełnia komórkę
 mem = błona komórkowa ~ decyduje, co wchodzi i wychodzi
 nuc = jądro komórkowe ~ zawiera DNA
pl-roslinna = plantcell-lo | Komórka roślinna
 wall = ściana komórkowa ~ nadaje sztywność
 cyto = cytoplazma ~ są w niej organelle
 mem = błona komórkowa ~ leży tuż pod ścianą
 vac = wakuola ~ to duży zbiornik soku
 nuc = jądro komórkowe ~ zawiera DNA
 chl = chloroplast ~ tu zachodzi fotosynteza
pl-komorka = animalcell | Komórka zwierzęca w dużym powiększeniu
 cyto = cytozol ~ zachodzi tu wiele reakcji
 mem = błona komórkowa ~ jest półprzepuszczalna
 nuc = jądro ~ tu powstaje mRNA
 mit = mitochondrium ~ wytwarza ATP z udziałem tlenu
 rib = rybosom ~ tu powstają białka
pl-bakteria = bacteria | Komórka bakterii
 flag = rzęska ~ porusza komórkę
 wall = ściana komórkowa ~ chroni i nadaje kształt
 mem = błona komórkowa ~ kontroluje transport
 dna = kolisty DNA ~ leży w cytoplazmie, nie ma jądra
 plas = plazmid ~ to mały dodatkowy krążek DNA
 rib = rybosom ~ wytwarza białka
pl-mikroskop = ca-scope | Mikroskop optyczny
 arm = statyw ~ za niego nosisz mikroskop
 eye = okular ~ do niego przykładasz oko
 obj = obiektyw ~ jest tuż nad preparatem
 foc = śruba ~ ustawia ostrość
 sta = stolik ~ leży na nim preparat
 lig = źródło światła ~ świeci od dołu
pl-zacmienia = in-eclipse | Dwa zaćmienia
 sun = Słońce ~ jest źródłem światła
 m1 = Księżyc w nowiu ~ stoi między Słońcem a Ziemią
 um = cień Księżyca ~ pada na mały obszar Ziemi
 e = Ziemia ~ rzuca za siebie długi cień
 m2 = Księżyc w pełni ~ przechodzi przez cień Ziemi
pl-mozg = id-otak | Części mózgowia
 bes = półkule mózgu ~ tu myślisz i zapamiętujesz
 kec = móżdżek ~ dba o równowagę i precyzję ruchów
 bat = pień mózgu ~ kieruje oddechem i pracą serca
 sum = rdzeń kręgowy ~ przewodzi impulsy i obsługuje odruchy
pl-neuron = neuron | Neuron
 den = dendryt ~ odbiera sygnały
 ax = akson ~ przewodzi impuls od ciała komórki
 my = osłonka mielinowa ~ przyspiesza przewodzenie
 body = ciało komórki ~ zawiera jądro
 end = zakończenie aksonu ~ przekazuje sygnał dalej
pl-oko = eye | Przekrój oka
 vit = ciało szkliste ~ utrzymuje kształt gałki
 ret = siatkówka ~ ma pręciki i czopki
 nerve = nerw wzrokowy ~ prowadzi impulsy do mózgu
 cor = rogówka ~ pierwsza załamuje światło
 iris = tęczówka ~ reguluje wielkość źrenicy
 pup = źrenica ~ to otwór, którym wpada światło
 lens = soczewka ~ ustawia ostry obraz
pl-ucho = ear | Przekrój ucha
 outer = małżowina ~ zbiera dźwięk
 canal = przewód słuchowy ~ prowadzi dźwięk do środka
 drum = błona bębenkowa ~ drga od dźwięku
 bones = kosteczki słuchowe ~ wzmacniają drgania
 coch = ślimak ~ zamienia drgania w impulsy
 nerve = nerw słuchowy ~ prowadzi impulsy do mózgu
pl-trawienie = digest | Układ pokarmowy
 mouth = jama ustna ~ tu ślina zaczyna trawić skrobię
 oes = przełyk ~ przesuwa pokarm do żołądka
 liver = wątroba ~ wytwarza żółć
 stom = żołądek ~ zaczyna trawić białka
 large = jelito grube ~ odzyskuje wodę
 small = jelito cienkie ~ tu składniki przechodzą do krwi
 rect = odbytnica ~ gromadzi resztki
pl-serce = heart | Budowa serca
 vc = żyła główna ~ przynosi krew z ciała
 ao = aorta ~ wyprowadza krew bogatą w tlen
 pa = tętnica płucna ~ prowadzi krew odtlenowaną do płuc
 ra = prawy przedsionek ~ przyjmuje krew z ciała
 la = lewy przedsionek ~ przyjmuje krew z płuc
 rv = prawa komora ~ tłoczy krew do płuc
 lv = lewa komora ~ ma najgrubszą ścianę
pl-pluca = lungs | Układ oddechowy
 nose = jama nosowa ~ ogrzewa i oczyszcza powietrze
 dia = przepona ~ obniża się przy wdechu
 lung = płuco ~ wypełnia się powietrzem
 trach = tchawica ~ ma pierścienie z chrząstki
 bron = oskrzele ~ rozgałęzia się w płucu
 alv = pęcherzyk płucny ~ tu tlen przechodzi do krwi
pl-naczynia = sg-vessel | Krew przy komórkach
 art = tętnica ~ prowadzi krew od serca
 cap = naczynie włosowate ~ ma ścianę z jednej warstwy komórek
 vein = żyła ~ prowadzi krew do serca
 cell = komórka ciała ~ zużywa tlen
 dif = wymiana ~ tlen do komórek, dwutlenek węgla do krwi
pl-kosmek = sg-villus | Kosmek jelitowy
 epi = nabłonek ~ ma grubość jednej komórki
 mic = mikrokosmki ~ jeszcze powiększają powierzchnię
 cap = naczynia krwionośne ~ wchłaniają cukry i aminokwasy
 lac = naczynie limfatyczne ~ zabiera tłuszcze
pl-atom = atom | Budowa atomu
 shell = chmura elektronowa ~ zajmuje prawie całą objętość
 nuc = jądro ~ skupia prawie całą masę
 pro = proton ~ ma ładunek dodatni
 neu = neutron ~ nie ma ładunku
 ele = elektron ~ ma ładunek ujemny
pl-destylacja = sg-distil | Destylacja
 flask = kolba ~ jest w niej wrząca mieszanina
 ther = termometr ~ mierzy temperaturę pary
 cond = chłodnica ~ skrapla parę
 rec = odbieralnik ~ zbiera destylat
 heat = palnik ~ ogrzewa mieszaninę
pl-chroma = sg-chroma | Chromatografia tuszu
 paper = bibuła ~ rozpuszczalnik wspina się po niej
 solv = rozpuszczalnik ~ zabiera ze sobą barwniki
 start = linia startu ~ rysujesz ją ołówkiem
 front = czoło rozpuszczalnika ~ to najwyższy zwilżony punkt
 one = czysty barwnik ~ daje jedną plamę
 mix = mieszanina ~ daje kilka plam
pl-soczewka = sg-lens | Obraz w soczewce skupiającej
 ax = główna oś optyczna ~ biegnie przez środek soczewki
 obj = przedmiot ~ stoi dalej niż ognisko
 lens = soczewka skupiająca ~ zbliża promienie do siebie
 ray = promień równoległy ~ za soczewką przechodzi przez ognisko
 f = ognisko F ~ spotykają się tu promienie równoległe
 img = obraz ~ jest odwrócony
pl-cien = sg-torch | Jak powstaje cień
 ray = promień światła ~ biegnie po linii prostej
 scr = ekran ~ widać na nim cień
 torch = latarka ~ jest źródłem światła
 obj = przeszkoda ~ nie przepuszcza światła
 sh = cień ~ nie dociera tu światło
pl-wegiel = carbon | Obieg węgla w przyrodzie
 tree = fotosynteza ~ pobiera CO₂ z powietrza
 cow = oddychanie ~ oddaje CO₂ do powietrza
 fac = spalanie ~ szybko uwalnia dużo CO₂
 sea = ocean ~ pochłania i oddaje CO₂
 dec = destruenci ~ rozkładają martwe szczątki
 coal = paliwa kopalne ~ przechowują węgiel od milionów lat
pl-cieplarnia = ca-green | Efekt cieplarniany
 gas = gazy cieplarniane ~ para wodna, CO₂, metan
 land = powierzchnia Ziemi ~ ogrzewa się od światła
 ice = śnieg i lód ~ odbijają dużo światła
 sun = światło słoneczne ~ w większości przechodzi przez powietrze
 ir = promieniowanie cieplne ~ biegnie od ciepłej Ziemi
 back = promieniowanie zwrotne ~ jeszcze raz ogrzewa Ziemię
 out = promieniowanie w kosmos ~ zabiera energię
pl-rower = ca-bike | Maszyny proste w rowerze
 whe = koło ~ obraca się na osi
 bra = klamka hamulca ~ to dźwignia
 sea = siodełko ~ ustawiasz je do swojego wzrostu
 cha = łańcuch ~ przenosi ruch na tylne koło
 rea = zębatka tylna ~ jest mała
 fro = zębatka przednia ~ obracają ją pedały
pl-elektrownia = za-power | Od elektrowni do gniazdka
 coal = paliwo ~ ma energię chemiczną
 boil = kocioł ~ zamienia wodę w parę
 turb = turbina ~ napędza ją para
 gen = generator ~ zamienia ruch w prąd
 pyl = słup wysokiego napięcia ~ niesie prąd na duże odległości
 tow = chłodnia kominowa ~ schładza wodę
pl-wiatrak = ie-turbine | Wnętrze turbiny wiatrowej
 blade = łopata ~ przejmuje energię kinetyczną wiatru
 hub = piasta ~ łączy łopaty
 gear = przekładnia ~ zwiększa liczbę obrotów
 shaft = wał ~ przenosi ruch obrotowy
 gen = generator ~ zamienia ruch w prąd
 tow = wieża ~ wynosi łopaty tam, gdzie wieje mocniej
 cab = kabel ~ prowadzi prąd do sieci
pl-silomierz = sg-spring | Siłomierz
 spr = sprężyna ~ wydłuża się tym bardziej, im większa siła
 ptr = wskaźnik ~ pokazuje wartość
 sca = skala ~ jest w niutonach
 hook = haczyk ~ zawieszasz na nim przedmiot
 load = ciężarek ~ rozciąga sprężynę
pl-mitoza = ca-mitosis | Etapy mitozy
 pro = profaza ~ chromosomy grubieją
 met = metafaza ~ chromosomy stoją w środku
 ana = anafaza ~ chromatydy się rozchodzą
 tel = telofaza ~ powstają dwa jądra
pl-organelle = ca-energy | Mitochondrium i chloroplast
 mout = błona zewnętrzna mitochondrium ~ jest gładka
 min = błona wewnętrzna ~ ma grzebienie, powstaje tu ATP
 mat = macierz ~ zachodzi tu cykl Krebsa
 cout = błony chloroplastu ~ są podwójne
 str = stroma ~ tu wiązany jest CO₂
 gra = tylakoidy (granum) ~ tu działa światło
pl-elektromagnes = in-emag | Elektromagnes
 nail = gwóźdź ~ jest rdzeniem i wzmacnia pole
 coil = zwojnica ~ to izolowany drut
 clip = spinacze ~ trzymają się, dopóki płynie prąd
 bat = bateria ~ dostarcza prąd
 sw = wyłącznik ~ włącza i wyłącza magnes
pl-silnik = sg-motor | Silnik prądu stałego
 n = biegun północny ~ jest oznaczony literą N
 s = biegun południowy ~ jest oznaczony literą S
 coil = ramka z drutu ~ obraca się w polu magnetycznym
 com = komutator ~ co pół obrotu zmienia kierunek prądu
 br = szczotki ~ doprowadzają prąd do komutatora
 bat = bateria ~ jest źródłem napięcia
pl-rutherford = nz-foil | Doświadczenie Rutherforda
 src = źródło ~ wysyła cząstki alfa
 foil = złota folia ~ jest bardzo cienka
 st = tor prosty ~ atom to głównie pusta przestrzeń
 small = lekkie odchylenie ~ cząstka minęła jądro
 back = odbicie ~ cząstka trafiła prawie w jądro
 scr = ekran ~ błyska w miejscu trafienia
pl-ropa = sg-frac | Destylacja frakcjonowana ropy naftowej
 gas = gazy ~ wychodzą na samej górze
 pet = benzyna ~ ma krótkie łańcuchy
 ker = nafta ~ nią świeciła lampa Łukasiewicza
 die = olej napędowy ~ zasila ciężarówki
 lub = oleje smarowe ~ mają długie łańcuchy
 bit = asfalt ~ zostaje na dole
 cru = ropa naftowa ~ wpływa gorąca od dołu
pl-fala = wave | Fala poprzeczna
 cr = grzbiet ~ to najwyższy punkt
 tr = dolina ~ to najniższy punkt
 am = amplituda ~ to największe wychylenie
 wl = długość fali ~ odległość między grzbietami
pl-garnek = id-dapur | Ciepło w garnku z wodą
 api = płomień ~ jest źródłem ciepła
 pan = dno garnka ~ przewodzi ciepło
 air = krążąca woda ~ unosi ciepło do góry
 gag = uchwyt ~ jest z izolatora
 rad = promieniowanie ~ czujesz je bez dotykania
pl-bryza = in-breeze | Bryza dzienna nad Bałtykiem
 land = plaża ~ szybko się nagrzewa
 sea = morze ~ nagrzewa się powoli
 up = ciepłe powietrze ~ unosi się
 bre = bryza ~ wieje od morza ku lądowi
 top = prąd powrotny ~ płynie górą nad morze
pl-ziemia = earth | Wnętrze Ziemi
 crust = skorupa ~ jest najcieńsza
 man = płaszcz ~ jest najgrubszy
 out = jądro zewnętrzne ~ jest płynne, głównie z żelaza
 in = jądro wewnętrzne ~ jest stałe i najgorętsze
pl-wulkan = volcano | Przekrój wulkanu
 ash = chmura popiołu ~ unosi się nad kraterem
 cone = stożek ~ zbudowany z warstw lawy i popiołu
 lava = lawa ~ to magma na powierzchni
 vent = komin ~ tędy płynie magma
 cham = ognisko magmy ~ leży głęboko
 crat = krater ~ to otwór na szczycie
pl-trzesienie = ph-lindol | Trzęsienie ziemi
 fault = uskok ~ tu przesuwają się skały
 foc = hipocentrum ~ tu wstrząs się zaczyna
 epi = epicentrum ~ leży dokładnie nad hipocentrum
 wave = fale sejsmiczne ~ roznoszą energię
 house = dom ~ drga najmocniej blisko epicentrum
pl-szczytowo = ie-hydro | Elektrownia szczytowo-pompowa
 up = zbiornik górny ~ przechowuje energię potencjalną wody
 tun = rurociąg ~ łączy zbiorniki
 tur = turbina z pompą ~ działa w obie strony
 gen = generator ~ zamienia ruch w prąd
 low = zbiornik dolny ~ zbiera wodę
 line = linia energetyczna ~ łączy z siecią
pl-przeciwcialo = in-antib | Przeciwciało i antygen
 hvy = łańcuch ciężki ~ jest dłuższy
 lgt = łańcuch lekki ~ jest krótszy
 bind = miejsce wiązania ~ pasuje do jednego antygenu
 ss = mostek dwusiarczkowy ~ spina łańcuchy
 ag = antygen ~ leży na powierzchni drobnoustroju
pl-gleba = ca-soil | Przekrój gleby w lesie
 lit = ściółka ~ to opadłe liście i igły
 top = próchnica ~ jest ciemna i żyzna
 worm = dżdżownica ~ spulchnia glebę
 sub = głębsza warstwa ~ jest jaśniejsza i zbita
 par = zwietrzała skała ~ rozpada się na kawałki
 bed = lita skała ~ jeszcze nie zwietrzała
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
_tx = lambda x, y, s, z=14, c=K, a="middle": "<text x='%d' y='%d' text-anchor='%s' font-size='%d' font-weight='700' fill='%s'>%s</text>" % (x, y, a, z, c, s)
# ---- Poland: outlines cut from the world map (lon 14..24, lat 49..55)
M = {"pob": "M191,29L177,33L169,30L164,18L172,22L171,20L161,14L149,15L119,25L110,35L75,45L94,44L125,33L156,29L167,44L189,42L206,40L214,30Z",
 "poj": "M286,61L284,43L281,38L268,31L266,33L252,32L214,30L206,40L189,42L167,44L156,29L125,33L94,44L75,45L63,49L63,51L71,53L72,60L64,56L68,76L61,89L73,102L71,108L76,119L82,118L118,114L165,103L184,94L213,78L244,67L263,63L287,62Z",
 "niz": "M287,129L288,120L276,111L282,102L294,95L294,87L291,74L287,62L263,63L244,67L213,78L184,94L165,103L118,114L82,118L76,119L72,128L76,136L75,140L80,143L82,150L80,156L96,156L120,170L139,181L148,179L158,160L177,147L208,141L239,143L272,147L288,149L285,133Z",
 "wyz": "M146,186L147,189L146,190L160,194L191,193L217,185L239,173L256,177L279,190L283,191L289,184L295,182L298,178L296,168L298,165L288,149L272,147L239,143L208,141L177,147L158,160L148,179L139,181L144,187Z",
 "kot": "M144,193L150,199L154,196L167,203L189,200L215,200L239,202L263,208L270,208L283,191L279,190L256,177L239,173L217,185L191,193L160,194L146,190Z",
 "gor": "M167,207L172,213L173,217L176,217L176,221L181,221L187,213L192,220L195,222L195,228L202,229L205,224L209,222L216,221L222,224L227,220L240,220L246,223L249,228L268,235L269,233L265,230L266,225L264,215L270,208L263,208L239,202L215,200L189,200L167,203ZM77,165L81,164L82,160L88,162L90,167L99,170L106,175L114,174L116,176L111,182L121,194L129,189L127,182L139,188L142,188L139,181L120,170L96,156L80,156Z",
 "all": "M288,148L285,133L287,129L288,120L276,111L282,102L294,95L294,87L291,74L286,61L284,43L281,38L268,31L266,33L252,32L191,29L177,33L169,30L164,18L172,22L171,20L161,14L149,15L119,25L110,35L63,49L63,51L71,53L72,60L64,56L68,76L61,89L73,102L71,108L76,119L72,128L76,136L75,140L80,143L82,150L77,165L81,164L82,160L88,162L90,167L99,170L106,175L114,174L116,176L111,182L121,194L129,189L127,182L139,188L146,186L147,189L143,192L144,193L150,199L154,196L167,203L167,207L172,213L173,217L176,217L176,221L181,221L187,213L192,220L195,222L195,228L202,229L205,224L209,222L216,221L222,224L227,220L240,220L246,223L249,228L268,235L269,233L265,230L266,225L264,215L289,184L295,182L298,178L296,168L298,165Z",
 "wis": "M176,213L171,200L182,197L199,196L217,190L235,177L245,171L242,156L246,144L236,132L228,118L225,112L217,106L206,107L193,101L179,97L167,84L157,78L167,69L173,56L172,42L176,33",
 "odr": "M153,197L158,194L152,185L151,173L141,165L130,156L120,149L108,135L98,124L94,120L79,119L75,118L72,103L62,90L68,76L71,68L72,59",
 "war": "M188,181L179,168L177,154L172,137L167,120L156,116L139,120L127,111L127,106L118,95L103,98L87,94L73,100", "bug": "M296,170L288,149L286,122L277,112L260,103L244,95L227,103"}
_bg = R(0, 0, 360, 240, "#f4f1ea", 0) + P("M0,0H360V30L268,31L252,32L191,29L177,33L172,22L161,14L149,15L119,25L110,35L63,49L40,62H0Z", SEA, 0)
_dot = lambda x, y, c=RD, r=7: E(x, y, r, r, c, 2)
_riv = P(M["wis"], "none", 2.6, "#5b9fd4") + P(M["odr"], "none", 2.6, "#5b9fd4")
PIC["pl-pasy"] = ("Pasy rzeźby terenu Polski (uproszczenie)", _bg, [
 ("pob", "pobrzeża", "to płaski pas nad Bałtykiem", P(M["pob"], "#c9e6b0", 2), 128, 12),
 ("poj", "pojezierza", "mają jeziora i wzgórza po lądolodzie", P(M["poj"], "#a9d48a", 2), 126, 74),
 ("niz", "niziny", "zajmują największą część kraju", P(M["niz"], "#7fbf6b", 2), 190, 126),
 ("wyz", "wyżyny", "zwykle mają od 200 do 500 metrów wysokości", P(M["wyz"], "#f2d272", 2), 214, 166),
 ("kot", "kotliny", "leżą niżej, między wyżynami a Karpatami", P(M["kot"], "#d9e89a", 2), 316, 196),
 ("gor", "góry", "to Sudety na zachodzie i Karpaty na wschodzie", P(M["gor"], "#c98a4f", 2), 140, 224)])
PIC["pl-mapa"] = ("Mapa Polski", _bg + P(M["all"], "#d7e8c0", 2.4), [
 ("mor", "Morze Bałtyckie", "leży na północy", HIT(70, 18, 60, 22), 74, 20),
 ("wis", "Wisła", "jest najdłuższą rzeką Polski", P(M["wis"], "none", 6, "#3d86c6"), 200, 86),
 ("odr", "Odra", "płynie na zachodzie", P(M["odr"], "none", 6, "#3d86c6"), 40, 122),
 ("tat", "Tatry", "są najwyższe, stoją na południu", P("M184,232L196,208L203,220L210,206L222,232Z", "#a9713f", 2.4), 250, 222),
 ("war", "Warszawa", "jest stolicą i leży nad Wisłą", _dot(225, 113), 266, 104),
 ("kra", "Kraków", "był dawną stolicą, ma Wawel", _dot(199, 194), 160, 184),
 ("gda", "Gdańsk", "to port nad Bałtykiem", _dot(171, 36), 212, 46)])
PIC["pl-miasta"] = ("Największe miasta Polski", _bg + P(M["all"], "#e6ecd6", 2.4) + _riv, [
 ("war", "Warszawa", "stolica, ponad 1,8 mln mieszkańców", _dot(225, 113, RD, 11), 272, 112),
 ("kra", "Kraków", "miasto w Małopolsce, około 800 tysięcy", _dot(199, 194, RD, 9), 240, 200),
 ("wro", "Wrocław", "leży nad Odrą", _dot(130, 156, RD, 8), 92, 150),
 ("lod", "Łódź", "wyrosła na fabrykach włókienniczych", _dot(188, 131, RD, 8), 186, 154),
 ("poz", "Poznań", "leży nad Wartą", _dot(128, 106, RD, 8), 104, 90),
 ("gda", "Gdańsk", "z Gdynią i Sopotem tworzy Trójmiasto", _dot(171, 36, RD, 8), 220, 46)])
PIC["pl-parki"] = ("Kilka parków narodowych", _bg + P(M["all"], "#cfe6b8", 2.4) + _riv, [
 ("slo", "Słowiński", "ma ruchome wydmy", _dot(138, 22, "#e9c46a", 8), 100, 18),
 ("bia", "Białowieski", "chroni pradawną puszczę i żubry", _dot(289, 95, GN, 8), 316, 116),
 ("bie", "Biebrzański", "to wielkie bagna i łosie", _dot(264, 65, "#6aa9d8", 8), 318, 56),
 ("kam", "Kampinoski", "leży tuż obok Warszawy, w godle ma łosia", _dot(214, 109, GN, 8), 176, 112),
 ("tat", "Tatrzański", "chroni najwyższe góry Polski", _dot(200, 224, "#a9713f", 8), 148, 226),
 ("kar", "Karkonoski", "leży w Sudetach, wokół Śnieżki", _dot(99, 168, "#a9713f", 8), 60, 184),
 ("bies", "Bieszczadzki", "ma połoniny i wilki", _dot(263, 226, "#a9713f", 8), 316, 220)])
PIC["pl-surowce"] = ("Gdzie leżą surowce", _bg + P(M["all"], "#efe6d2", 2.4) + _riv, [
 ("kam", "węgiel kamienny", "wydobywa się go na Górnym Śląsku", _dot(177, 188, "#33383d", 9), 128, 210),
 ("bru", "węgiel brunatny", "zasila elektrownię w Bełchatowie", _dot(185, 150, "#7a5230", 9), 176, 168),
 ("cu", "rudy miedzi", "leżą koło Lubina i Głogowa", _dot(110, 145, "#d17a3a", 9), 62, 142),
 ("sol", "sól kamienna", "Wieliczka i Bochnia to jej dawne kopalnie", _dot(204, 199, "#ffffff", 9), 252, 212),
 ("bog", "węgiel lubelski", "to złoże pod Łęczną", _dot(270, 148, "#33383d", 9), 296, 126),
 ("wia", "morskie farmy wiatrowe", "powstają na Bałtyku", P("M126,18V4M126,4l-9,-3M126,4l9,-3M126,4l1,9M150,12V0", "none", 3) + HIT(136, 8, 22, 10), 218, 14)])
# ---- klasa 3: recycling bins
_bin = lambda x, c: P("M%d,92H%dL%d,204H%dZ" % (x, x + 58, x + 52, x + 6), c) + R(x - 3, 80, 64, 14, c, 3, 4)
PIC["pl-pojemniki"] = ("Kolory pojemników na odpady", R(0, 0, 360, 240, "#f1f5ee", 0) + P("M0,204H360V240H0Z", "#cfd8c6", 0), [
 ("pap", "papier", "zeszyty, gazety, kartony", _bin(12, "#3b82c4") + P("M28,112H52V142H28ZM32,120H48M32,128H48", "#fff", 2), 41, 60),
 ("szk", "szkło", "słoiki i butelki bez zakrętek", _bin(82, "#3f9e5b") + P("M104,110H116V120Q122,126 122,134V150H98V134Q98,126 104,120Z", "#e8f6ee", 2), 111, 60),
 ("met", "metale i tworzywa", "puszki, plastikowe butelki, kartony po mleku", _bin(152, "#f2c438") + R(170, 114, 24, 34, "#e4e9ec", 2, 5), 181, 34),
 ("bio", "bioodpady", "obierki, ogryzki, skoszona trawa", _bin(222, "#8a5a33") + P("M240,146Q236,116 268,112Q270,146 240,146ZM244,142L260,122", "#8ecb6a", 2), 251, 60),
 ("zmi", "zmieszane", "to, czego nie da się przetworzyć", _bin(292, "#3a3f44") + P("M310,116H334V146H310ZM316,116V110H328V116", "#9aa3aa", 2), 321, 34)])
# ---- klasa 5/7: the landscape an ice sheet leaves
PIC["pl-morena"] = ("Krajobraz po lądolodzie", R(0, 0, 360, 240, SKY, 0) + P("M0,160H360V240H0Z", "#c4a673", 0), [
 ("lad", "lądolód", "przyszedł ze Skandynawii i niósł skały", P("M0,46Q60,40 96,96L112,152H0Z", "#f4fbff"), 44, 88),
 ("mor", "morena czołowa", "to wał piasku, gliny i głazów usypany przed lądolodem", P("M104,160Q132,92 158,104Q180,112 194,160Z", "#b08a55") + E(140, 134, 7, 5, "#8d979e", 1.5) + E(160, 126, 6, 5, "#8d979e", 1.5) + E(168, 146, 8, 5, "#8d979e", 1.5), 152, 84),
 ("jez", "jezioro rynnowe", "jest wąskie, długie i głębokie", P("M24,166H88Q82,210 56,214Q30,210 24,166Z", SEA, 2.4), 64, 230),
 ("glaz", "głaz narzutowy", "przywędrował z lodem z daleka", E(214, 148, 17, 13, "#a86f6a"), 226, 122),
 ("san", "sandr", "to piaski naniesione przez wodę z topniejącego lodu", P("M196,160H300V176Q250,182 196,174Z", "#f1dfa6", 2.4), 246, 200),
 ("pra", "pradolina", "to szeroka dolina dawnej wielkiej rzeki", P("M300,160H308Q320,186 344,186H360V204H300Z", "#a9d48a", 2.4), 322, 226)])
# ---- klasa 4-6: vegetation belts in the Tatras
PIC["pl-tatry"] = ("Piętra roślinności w Tatrach", R(0, 0, 360, 240, "#dcecf7", 0), [
 ("tur", "turnie", "to skały powyżej 2300 metrów, prawie bez roślin", P("M180,12L214,62L196,58L180,70L162,58L146,64Z", "#b9c2c9"), 262, 34),
 ("hal", "hale", "to murawy w piętrze alpejskim, żyją tu kozice i świstaki", P("M146,64L162,58L180,70L196,58L214,62L238,102H122Z", "#c7d98a"), 70, 76),
 ("kos", "kosodrzewina", "to niska, płożąca się sosna", P("M122,102H238L258,134H102Z", "#7fae58") + "".join(P("M%d,130q8,-12 16,0Z" % x, "#4f8a43", 1.6) for x in (120, 144, 168, 192, 216)), 300, 118),
 ("gor", "regiel górny", "to bór świerkowy", P("M102,134H258L284,176H76Z", "#4f8a57") + "".join(P("M%d,172l7,-24l7,24Z" % x, "#2f6b45", 1.6) for x in range(94, 262, 20)), 42, 156),
 ("dol", "regiel dolny", "to buki, jodły i świerki", P("M76,176H284L318,226H42Z", "#86b85c") + "".join(E(x, 202, 9, 11, "#5d9a45", 1.6) for x in range(76, 296, 27)), 312, 164)])
# ---- klasa 4/8: a bison
PIC["pl-zubr"] = ("Żubr z Puszczy Białowieskiej", R(0, 0, 360, 240, "#e6f0dc", 0) + P("M0,206H360V240H0Z", "#a9cf86", 0), [
 ("tul", "tułów", "waży u byka nawet 900 kilogramów", P("M116,86Q160,52 206,66Q276,82 292,108Q304,150 280,162H150Q112,150 104,116Z", "#8a5a34"), 246, 130),
 ("garb", "kłąb (garb)", "to długie wyrostki kręgów i silne mięśnie", P("M112,92Q132,44 176,58Q200,66 204,78Q150,74 112,92Z", "#6f4526"), 162, 38),
 ("gri", "grzywa i broda", "to długa sierść na piersi i pod pyskiem", P("M74,140Q80,176 98,186Q110,180 122,168Q140,166 150,150Q134,112 108,110Z", "#4f301b"), 62, 194),
 ("rog", "rogi", "są krótkie, mają je byki i krowy", P("M96,90Q104,66 90,62Q86,76 84,92ZM64,98Q52,80 62,72Q70,84 74,96Z", "#f0e4cb", 2.4), 46, 56),
 ("pys", "pysk", "skubie trawę, a zimą ogryza korę", P("M62,98Q92,80 112,102Q116,132 94,148Q72,154 56,140Q48,120 62,98Z", "#7a4d2b") + E(78, 112, 4, 4, "#1b1b1b", 0) + E(60, 136, 5, 4, "#2b1a10", 0), 28, 124),
 ("nog", "nogi z racicami", "są krótkie i mocne", P("M126,160H150V206H130ZM168,162H188V206H170ZM246,162H266V206H250ZM272,158H288V206H274Z", "#5f3c21"), 214, 192),
 ("ogo", "ogon", "ma na końcu kitę do odganiania owadów", P("M290,104Q312,116 308,146", "none", 6, "#6f4526") + P("M302,142L316,144L310,172Z", "#4f301b", 2), 334, 130)])
# ---- klasa 7/8, liceum: the salt mine
PIC["pl-wieliczka"] = ("Kopalnia soli w Wieliczce", R(0, 0, 360, 240, SKY, 0) + P("M0,56H360V240H0Z", "#a98b66", 0), [
 ("nad", "nadszybie", "stoi na powierzchni, tu zaczyna się droga na dół", R(76, 24, 52, 32, "#d98a6a") + P("M70,26L102,6L134,26Z", "#8f3f2d"), 168, 28),
 ("szy", "szyb", "to pionowa droga dla windy i powietrza", R(92, 56, 18, 150, "#e9edf0"), 66, 100),
 ("cho", "chodnik", "to poziome przejście wykute przez górników", R(110, 104, 108, 14, "#e9edf0") + R(110, 192, 60, 14, "#e9edf0"), 164, 92),
 ("kap", "komora z kaplicą", "ma ołtarz i żyrandole z soli", P("M218,84Q262,58 306,84V136H218Z", "#fff4d8") + P("M262,72V92M246,92H278M250,92v6M262,92v8M274,92v6", "none", 2.6, "#b98a3a") + R(248, 118, 28, 18, "#d9e4ea", 2), 262, 152),
 ("jez", "słone jezioro", "ma tyle soli, że ciało się na nim unosi", P("M170,176H300V206H170Z", "#fff4d8", 2) + P("M170,190H300V206H170Z", "#6fb6c9", 2.4), 236, 224),
 ("sol", "bryła soli", "powstała, gdy wyschło dawne morze", P("M20,120L58,112L70,146L48,170L14,158Z", "#cfd9df") + P("M316,92L350,100V150L322,146Z", "#cfd9df"), 46, 192)])
# ---- klasa 8, liceum: Łukasiewicz's lamp
PIC["pl-lampa"] = ("Lampa naftowa Ignacego Łukasiewicza", R(0, 0, 360, 240, "#f3ece0", 0), [
 ("klo", "szklany klosz", "osłania płomień i poprawia ciąg powietrza", P("M160,22H200V66Q222,88 204,130H156Q138,88 160,66Z", "#dceef6"), 262, 56),
 ("plo", "płomień", "spala parę nafty", P("M180,78Q196,102 180,120Q164,102 180,78Z", "#f3b33c", 2), 112, 92),
 ("kno", "knot", "wciąga naftę do góry", P("M180,116V178", "none", 7, "#f3ead6") + P("M176,116V178M184,116V178", "none", 1.4), 116, 142),
 ("pok", "pokrętło", "podnosi i opuszcza knot", R(154, 130, 52, 14, "#c9a04a") + P("M206,137H226", "none", 5, "#8f6d28") + E(232, 137, 8, 8, "#c9a04a"), 286, 136),
 ("zbi", "zbiornik na naftę", "nafta to jedna z frakcji ropy", P("M142,144H218Q244,170 226,196H134Q116,170 142,144Z", "#e6d29a", 3) + P("M127,172Q180,180 233,172Q236,186 226,196H134Q124,186 127,172Z", "#e0b04a", 1.6), 282, 184),
 ("pod", "podstawa", "nie pozwala się lampie przewrócić", P("M150,196H210L226,220H134Z", "#a87f30"), 90, 216)])
# ---- klasa 8 / liceum: what stops the rays
PIC["pl-promienie"] = ("Co zatrzymuje promieniowanie", R(0, 0, 360, 240, "#f6f2ea", 0), [
 ("zrd", "źródło", "np. rad, który odkryli Maria Skłodowska-Curie i Piotr Curie", R(12, 60, 40, 130, "#8d979e") + E(32, 125, 9, 9, "#f3d23c"), 34, 44),
 ("alf", "alfa", "to jądra helu, zatrzymuje je kartka", P("M52,86H122", "none", 8, RD) + P("M112,76L126,86L112,96", "none", 5, RD), 92, 68),
 ("bet", "beta", "to szybkie elektrony, zatrzymuje je blacha", P("M52,126H212", "none", 6, BL) + P("M202,117L216,126L202,135", "none", 5, BL), 172, 110),
 ("gam", "gamma", "to fala, osłabia ją gruby ołów", P("M52,166q10,-12 20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0t20,0", "none", 4, GN) + HIT(170, 166, 118, 12), 176, 188),
 ("kar", "kartka papieru", "wystarcza na cząstki alfa", R(126, 62, 7, 130, "#ffffff", 2.4), 130, 212),
 ("bla", "blacha aluminiowa", "wystarcza na cząstki beta, ma kilka milimetrów", R(216, 62, 14, 130, "#c9ced2", 2.6), 224, 228),
 ("olo", "ołów", "ma kilka centymetrów", R(290, 62, 42, 130, "#5b666e"), 312, 44)])
# ---- klasa 4/5: contour lines
PIC["pl-poziomice"] = ("Pagórek na poziomicach", R(0, 0, 360, 240, "#d3e8b5", 0), [
 ("p1", "poziomica 100 m", "biegnie najniżej", P("M30,124Q40,40 150,34Q300,30 332,110Q344,200 230,214Q50,222 30,124Z", "#e4eebb", 3, "#a9713f") + _tx(110, 206, "100", 14, "#8a5327"), 78, 226),
 ("lag", "łagodny stok", "linie leżą daleko od siebie", P("M44,122Q56,60 130,50V196Q58,190 44,122Z", "#eef3cf", 0), 84, 122),
 ("p2", "poziomica 150 m", "łączy punkty na tej samej wysokości", P("M140,124Q146,62 220,60Q300,64 304,122Q300,184 224,188Q144,184 140,124Z", "#f3e3a4", 3, "#a9713f") + _tx(176, 172, "150", 14, "#8a5327"), 230, 208),
 ("str", "stromy stok", "linie leżą blisko siebie", P("M296,96Q306,122 296,150L324,160Q336,122 322,86Z", "#e9a45c", 2.4), 300, 72),
 ("p3", "poziomica 200 m", "otacza wierzchołek", P("M196,122Q202,86 246,86Q286,92 288,122Q284,156 244,160Q200,156 196,122Z", "#e9c27a", 3, "#a9713f") + _tx(222, 150, "200", 14, "#8a5327"), 176, 98),
 ("szc", "szczyt", "ma wysokość 218 metrów", P("M250,104L262,126H238Z", "#7a4d2b"), 258, 142)])
# ---- klasa 4: compass rose
_ar = lambda a, l, c, w=10: "<g transform='rotate(%d 180 120)'>%s</g>" % (a, P("M180,%dL%d,120H%dZ" % (120 - l, 180 + w, 180 - w), c, 2.4))
PIC["pl-roza"] = ("Róża kierunków", R(0, 0, 360, 240, "#f6f2ea", 0) + E(180, 120, 72, 72, "#ffffff", 2.4), [
 ("n", "północ (N)", "wskazuje ją igła kompasu", _ar(0, 92, RD, 13), 180, 16),
 ("ne", "północny wschód (NE)", "leży między północą a wschodem", _ar(45, 66, "#e9c46a"), 268, 52),
 ("e", "wschód (E)", "tam rano pojawia się Słońce", _ar(90, 92, "#6aa9d8", 13), 304, 124),
 ("se", "południowy wschód (SE)", "leży między południem a wschodem", _ar(135, 66, "#e9c46a"), 268, 192),
 ("s", "południe (S)", "tam stoi Słońce w środku dnia", _ar(180, 92, "#6aa9d8", 13), 180, 230),
 ("sw", "południowy zachód (SW)", "leży między południem a zachodem", _ar(225, 66, "#e9c46a"), 92, 192),
 ("w", "zachód (W)", "tam wieczorem znika Słońce", _ar(270, 92, "#6aa9d8", 13), 56, 124),
 ("nw", "północny zachód (NW)", "leży między północą a zachodem", _ar(315, 66, "#e9c46a"), 92, 52)])
# ---- liceum: layers of the atmosphere
PIC["pl-atmosfera"] = ("Warstwy atmosfery", "", [
 ("ter", "termosfera", "krąży w niej stacja kosmiczna i świecą zorze", R(0, 0, 360, 58, "#1f2a4d", 1.6) + P("M40,40q14,-26 28,0t28,0t28,0", "none", 5, "#5fd39a") + P("M286,22h30M296,14v16M306,14v16", "none", 4, "#cfd8dc"), 200, 30),
 ("mez", "mezosfera", "spala się w niej większość meteorów", R(0, 58, 360, 46, "#3c5589", 1.6) + P("M66,66L36,92", "none", 5, "#f3b33c"), 190, 84),
 ("str", "stratosfera", "leży nad troposferą", R(0, 104, 360, 62, "#7fa9d6", 1.6), 250, 120),
 ("ozo", "warstwa ozonowa", "zatrzymuje szkodliwy ultrafiolet", R(0, 134, 360, 14, "#c7a7e0", 1.6), 90, 142),
 ("tro", "troposfera", "powstają w niej chmury i pogoda", R(0, 166, 360, 52, "#d3e9f8", 1.6) + P("M60,200q-14,0 -12,-12q4,-12 18,-8q8,-12 22,-4q16,-2 14,12q0,12 -14,12Z", "#ffffff", 2.2), 210, 194),
 ("zie", "powierzchnia Ziemi", "od niej ogrzewa się powietrze", P("M0,218Q80,206 160,218T360,216V240H0Z", "#8fc06a", 2), 286, 230)])
# ---- klasa 5: the solar system of Copernicus
PIC["pl-uklad"] = ("Słońce i cztery planety skaliste (nie w skali)", R(0, 0, 360, 240, "#26324d", 0) + "".join(P("M24,%dA%d,%d 0 0,1 24,%d" % (120 - r * .62, r, r * .62, 120 + r * .62), "none", 1.6, "#8fa3c9") for r in (80, 140, 204, 290)), [
 ("slo", "Słońce", "jest gwiazdą, krążą wokół niego planety", E(24, 120, 42, 42, "#f6c33d"), 40, 186),
 ("mer", "Merkury", "krąży najbliżej Słońca", E(98, 144, 7, 7, "#b8a99a"), 100, 168),
 ("wen", "Wenus", "jest najgorętszą planetą", E(156, 90, 12, 12, "#e7c58b"), 158, 66),
 ("zie", "Ziemia", "okrąża Słońce w ciągu roku", E(216, 162, 13, 13, "#5aa0d8") + P("M208,158q8,-8 14,0q-4,10 -12,6Z", "#7fbf6b", 0), 200, 194),
 ("ksi", "Księżyc", "okrąża Ziemię w około 27 dni", E(238, 148, 5, 5, "#e4e4e4"), 268, 144),
 ("mar", "Mars", "ma czerwony, rdzawy pył", E(302, 82, 10, 10, "#d3663c"), 316, 58)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("pl-zacmienia", e=(176, 224), m2=(304, 216))
_at("pl-obwod", sw=(306, 100))
_at("pl-serce", lv=(296, 212))
_at("pl-rutherford", scr=(286, 20))
_at("pl-ropa", cru=(56, 160))
_at("pl-fala", cr=(38, 28), wl=(136, 14))
WEB = {
 "pl-las": (["Dąb@tree; Borówka@plant", "Gąsienica@caterpillar; Nornica; Sarna@deer", "Sikora@bird; Puszczyk@owl", "Krogulec@hawk; Wilk"], "Dąb>Gąsienica Dąb>Nornica Borówka>Nornica Borówka>Sarna Gąsienica>Sikora Nornica>Puszczyk Sikora>Krogulec Sarna>Wilk"),
 "pl-laka": (["Trawa@grass; Koniczyna@flower", "Polnik; Zając@rabbit; Konik polny@bug", "Bocian; Lis@fox", "Orzeł bielik@hawk"], "Trawa>Polnik Trawa>Konikpolny Koniczyna>Zając Trawa>Zając Polnik>Bocian Konikpolny>Bocian Polnik>Lis Zając>Lis Zając>Orzełbielik"),
 "pl-jezioro": (["Glony@plankton; Moczarka@kelp", "Rozwielitka@shrimp; Błotniarka@snail", "Płoć@fish; Larwa ważki", "Szczupak@fish; Czapla@bird"], "Glony>Rozwielitka Moczarka>Błotniarka Glony>Błotniarka Rozwielitka>Płoć Rozwielitka>Larwaważki Błotniarka>Płoć Larwaważki>Płoć Płoć>Szczupak Płoć>Czapla"),
 "pl-baltyk": (["Fitoplankton@plankton; Trawa morska@grass", "Zooplankton@shrimp; Omułek", "Śledź@fish; Flądra@fish", "Dorsz@fish; Foka szara@seal"], "Fitoplankton>Zooplankton Fitoplankton>Omułek Trawamorska>Zooplankton Zooplankton>Śledź Omułek>Flądra Śledź>Dorsz Śledź>Fokaszara Flądra>Fokaszara Dorsz>Fokaszara"),
}
import pics_sci
from pics_sci_de import cv
C = """heating | czas → | temperatura | Lód ogrzewamy równomiernie. Przesuń kółko tam, gdzie lód się <b>topi</b>. ~ Podczas topnienia jest cały czas 0 °C: to pierwszy poziomy odcinek. | Lód ogrzewamy równomiernie. Przesuń kółko tam, gdzie woda <b>wrze</b>. ~ Podczas wrzenia jest cały czas 100 °C: to drugi poziomy odcinek. | Lód ogrzewamy równomiernie. Przesuń kółko tam, gdzie jest tylko <b>ciekła woda</b>. ~ Między poziomymi odcinkami wszystko jest ciekłe, a temperatura rośnie.
cooling | czas → | temperatura | Stopiony wosk stygnie. Przesuń kółko tam, gdzie wosk <b>krzepnie</b>. ~ Podczas krzepnięcia temperatura prawie się nie zmienia: to poziomy odcinek. | Stopiony wosk stygnie. Przesuń kółko tam, gdzie wosk jest już <b>cały stały</b>. ~ Za poziomym odcinkiem cały wosk zakrzepł i stygnie dalej.
logistic | czas → | liczebność populacji | Przesuń kółko tam, gdzie populacja <b>rośnie najszybciej</b>. ~ W środku linia jest najbardziej stroma: dużo rodziców i jeszcze dość pokarmu. | Przesuń kółko tam, gdzie populacja osiąga <b>pojemność środowiska</b>. ~ Linia się wypłaszcza: urodzeń jest mniej więcej tyle co śmierci.
exo | przebieg reakcji → | energia | Przesuń kółko na <b>substraty</b>. ~ Substraty są po lewej. | Przesuń kółko na szczyt <b>energii aktywacji</b>. ~ Odcinek od substratów do szczytu to energia aktywacji. | Przesuń kółko na <b>produkty</b>. ~ Produkty leżą niżej niż substraty: reakcja jest egzotermiczna.
enzyme | temperatura (°C) | aktywność enzymu | Przesuń kółko na <b>optimum</b> tego enzymu człowieka. ~ Najlepiej działa w temperaturze bliskiej temperaturze ciała. | Przesuń kółko tam, gdzie enzym ulega <b>denaturacji</b>. ~ Gorąco zmienia kształt centrum aktywnego i substrat przestaje pasować. | Przesuń kółko tam, gdzie enzym działa <b>wolno, bo jest za zimno</b>. ~ W niskiej temperaturze cząsteczki rzadko się zderzają. Enzym nie jest zniszczony, po ogrzaniu znów przyspieszy.
lightrate | natężenie światła → | tempo fotosyntezy | Przesuń kółko tam, gdzie tempo ogranicza <b>światło</b>. ~ Tutaj więcej światła daje więcej fotosyntezy. | Przesuń kółko tam, gdzie ogranicza <b>inny czynnik</b>. ~ Dodatkowe światło już nie pomaga. Brakuje CO₂ albo jest za zimno.
predprey | czas → | liczba zwierząt | Niebieska linia to ofiary, czerwona to drapieżniki. Znajdź na niebieskiej linii chwilę, gdy <b>ofiar jest najwięcej</b>. ~ Nieco później szczyt osiągają też drapieżniki. | Niebieska linia to ofiary, czerwona to drapieżniki. Znajdź na niebieskiej linii chwilę, gdy <b>ofiar jest najmniej</b>. ~ Drapieżnikom zaczyna brakować pokarmu i też ich ubywa.
rate | czas → | objętość gazu | Przesuń kółko tam, gdzie reakcja biegnie <b>najszybciej</b>. ~ Na początku linia jest najbardziej stroma, bo substratów jest dużo. | Przesuń kółko tam, gdzie reakcja jest <b>zakończona</b>. ~ Linia jest pozioma: jeden z substratów się skończył.
terminal | czas → | prędkość | Skacze spadochroniarz. Przesuń do chwili, gdy po raz pierwszy ma <b>stałą prędkość</b>. ~ Opór powietrza jest teraz równy sile ciężkości. | Skacze spadochroniarz. Przesuń do chwili, gdy <b>otwiera się spadochron</b>. ~ Opór powietrza nagle rośnie i prędkość gwałtownie maleje.
glucose | czas → | glukoza we krwi | Ktoś zjadł obiad. Przesuń do chwili, gdy <b>insulina jest najbardziej potrzebna</b>. ~ Po posiłku stężenie glukozy jest najwyższe. Insulina je obniża. | Ktoś zjadł obiad. Przesuń do chwili, gdy glukoza <b>wróciła do normy</b>. ~ Dzięki sprzężeniu zwrotnemu ujemnemu stężenie wraca do normy.
keeling | rok | CO₂ w powietrzu (ppm) | Przesuń na rok, w którym CO₂ po raz pierwszy zbliżyło się do <b>400 ppm</b>. ~ Było to około 2014–2015 roku, pomiar z Mauna Loa na Hawajach. | Przesuń na czas, gdy CO₂ miało około <b>350 ppm</b>. ~ Był to koniec lat osiemdziesiątych. W 1960 roku było około 317 ppm.
titr | dodany roztwór NaOH → | pH | Do kwasu solnego dodajemy roztwór NaOH. Przesuń na punkt <b>zobojętnienia</b>. ~ To środek skoku pH: jonów OH⁻ dodano tyle, ile było H⁺, więc pH wynosi 7. | Do kwasu solnego dodajemy roztwór NaOH. Przesuń tam, gdzie <b>kwas jest jeszcze w nadmiarze</b>. ~ Przed skokiem jonów H⁺ jest więcej niż dodanych OH⁻."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv %s %d %d" % (n, len(q), len(c["c"])))
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["pl-" + n] = c
CV["pl-listopad"] = cv("Godzina", "Temperatura", [[0, 30], [27, 18], [40, 34], [54, 74], [60, 76], [72, 54], [100, 34]], [["Pogodny dzień w październiku. Przesuń do chwili, gdy jest <b>najzimniej</b>.", 21, 33, "Najzimniej jest tuż po wschodzie Słońca. Ziemia oddawała ciepło przez całą noc."], ["Pogodny dzień w październiku. Przesuń do chwili, gdy jest <b>najcieplej</b>.", 50, 66, "Najcieplej jest po południu, a nie dokładnie o 12. Ziemia i powietrze potrzebują czasu, żeby się nagrzać."]], sm=1, xt=[[0, "0"], [25, "6"], [50, "12"], [75, "18"], [100, "24"]])
