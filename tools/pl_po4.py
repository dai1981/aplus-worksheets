# -*- coding: utf-8 -*-
"""Język polski, klasy 4–6。UNITS(grade) → [I(...)]"""
from pl_pol import I, S5
import pl_pol_gen as G
from pl_sci import it

CASES = ["mianownik", "dopełniacz", "celownik", "biernik", "narzędnik", "miejscownik", "wołacz"]
CASE_Q = [("mianownik", "kto? co?"), ("dopełniacz", "kogo? czego?"), ("celownik", "komu? czemu?"), ("biernik", "kogo? co?"),
          ("narzędnik", "z kim? z czym?"), ("miejscownik", "o kim? o czym?"), ("wołacz", "o!")]
DECL = {"kot": ["kot", "kota", "kotu", "kota", "kotem", "kocie", "kocie"], "pies": ["pies", "psa", "psu", "psa", "psem", "psie", "psie"],
        "dom": ["dom", "domu", "domowi", "dom", "domem", "domu", "domu"], "mama": ["mama", "mamy", "mamie", "mamę", "mamą", "mamie", "mamo"],
        "szkoła": ["szkoła", "szkoły", "szkole", "szkołę", "szkołą", "szkole", "szkoło"], "okno": ["okno", "okna", "oknu", "okno", "oknem", "oknie", "okno"],
        "koń": ["koń", "konia", "koniowi", "konia", "koniem", "koniu", "koniu"], "ryba": ["ryba", "ryby", "rybie", "rybę", "rybą", "rybie", "rybo"],
        "las": ["las", "lasu", "lasowi", "las", "lasem", "lesie", "lesie"], "książka": ["książka", "książki", "książce", "książkę", "książką", "książce", "książko"],
        "brat": ["brat", "brata", "bratu", "brata", "bratem", "bracie", "bracie"], "morze": ["morze", "morza", "morzu", "morze", "morzem", "morzu", "morze"],
        "drzewo": ["drzewo", "drzewa", "drzewu", "drzewo", "drzewem", "drzewie", "drzewo"], "ołówek": ["ołówek", "ołówka", "ołówkowi", "ołówek", "ołówkiem", "ołówku", "ołówku"]}
CASE_GEN = {"mianownik": "mianownika", "dopełniacz": "dopełniacza", "celownik": "celownika", "biernik": "biernika", "narzędnik": "narzędnika",
            "miejscownik": "miejscownika", "wołacz": "wołacza"}


def decl_q(R):
    w = R.choice(sorted(DECL))
    i = R.randrange(1, 7)
    a = DECL[w][i]
    ws = sorted({x for x in DECL[w] if x != a})
    if len(ws) < 3:
        return None
    c = CASES[i]
    return it("Jaka jest forma %s wyrazu %s (pytanie: %s)?" % (CASE_GEN[c], G.b(w), dict(CASE_Q)[c]), a, R.sample(ws, 3), "%s: %s – %s." % (c.capitalize(), dict(CASE_Q)[c], a))


CASE_S = ["Ola pisze [list|bi] do [babci|do].", "[Tomek|mi] bawi się [piłką|na].", "Daję [mamie|ce] [kwiaty|bi].", "Rozmawiamy o [wakacjach|ms].",
          "[Kasiu|wo], chodź tutaj!", "Nie mam [ołówka|do].", "Pomagam [bratu|ce] w lekcjach.", "Jedziemy nad [morze|bi] z [rodzicami|na].",
          "W [lesie|ms] rośnie wiele [grzybów|do].", "[Babcia|mi] piecze ciasto dla [wnuczki|do].", "Kupiłem [chleb|bi] w [sklepie|ms].",
          "Dziękuję [koledze|ce] za [pomoc|bi].", "[Mamo|wo], gdzie są moje buty?", "Idę do szkoły z [przyjacielem|na].", "[Kot|mi] śpi na [kanapie|ms].",
          "Opowiadam [dziadkowi|ce] o [szkole|ms].", "Szukam [klucza|do] od [domu|do].", "[Tato|wo], pomóż mi!", "Piszę [ołówkiem|na] w [zeszycie|ms].",
          "Lubię czytać [książki|bi] o [zwierzętach|ms].", "Marzę o [wakacjach|ms] nad [jeziorem|na].", "Pożyczyłem [koleżance|ce] [linijkę|bi].", "[Pies|mi] boi się [burzy|do].", "[Zosiu|wo], podaj mi [sól|bi]!", "Wracam ze [szkoły|do] z [siostrą|na].", "Opowiem ci o [wycieczce|ms].", "[Dzieci|mi] karmią [kaczki|bi] chlebem.", "Przyglądam się [ptakom|ce] przez [lornetkę|bi].", "Kasia mieszka w [Gdańsku|ms] z [babcią|na].", "Napisałem [wiadomość|bi] do [przyjaciela|do]."]
CASE_LAB = {"mi": "mianownik", "do": "dopełniacz", "ce": "celownik", "bi": "biernik", "na": "narzędnik", "ms": "miejscownik", "wo": "wołacz"}

COMP = [("ładny", "ładniejszy", "najładniejszy"), ("szybki", "szybszy", "najszybszy"), ("wysoki", "wyższy", "najwyższy"), ("młody", "młodszy", "najmłodszy"),
        ("stary", "starszy", "najstarszy"), ("długi", "dłuższy", "najdłuższy"), ("ciepły", "cieplejszy", "najcieplejszy"), ("mądry", "mądrzejszy", "najmądrzejszy"),
        ("dobry", "lepszy", "najlepszy"), ("zły", "gorszy", "najgorszy"), ("duży", "większy", "największy"), ("mały", "mniejszy", "najmniejszy"),
        ("ciekawy", "ciekawszy", "najciekawszy"), ("łatwy", "łatwiejszy", "najłatwiejszy"), ("trudny", "trudniejszy", "najtrudniejszy"),
        ("słodki", "słodszy", "najsłodszy"), ("głęboki", "głębszy", "najgłębszy"), ("niski", "niższy", "najniższy")]
COMP_BAD = {"dobry": ["dobrzejszy", "najdobrzejszy"], "zły": ["złejszy", "najzłejszy"], "duży": ["dużejszy", "najdużejszy"], "mały": ["malszy", "najmalszy"],
            "wysoki": ["wysokszy", "najwysokszy"], "długi": ["długszy", "najdługszy"], "niski": ["niskszy", "najniskszy"], "głęboki": ["głębokszy", "najgłębokszy"]}
OPIS = [("kolorowy", "bardziej kolorowy", "najbardziej kolorowy"), ("zielony", "bardziej zielony", "najbardziej zielony"),
        ("zmęczony", "bardziej zmęczony", "najbardziej zmęczony"), ("odważny", "odważniejszy", "najodważniejszy")]


def comp_q(R):
    base, w, n = R.choice(COMP)
    top = R.random() < 0.5
    a = n if top else w
    bad = [x for x in COMP_BAD.get(base, [])] + [n if not top else w, base, "bardziej " + base, "naj" + base]
    ws = G.pick4(R, a, [x for x in bad if x != a])
    if not ws:
        return None
    st = "najwyższy" if top else "wyższy"
    return it("Jak brzmi stopień %s przymiotnika %s?" % (st, G.b(base)), a, ws, "%s – %s – %s." % (base, w, n))


def comp_which(R):
    base, w, n = R.choice(COMP + OPIS)
    k = R.randrange(3)
    f = [base, w, n][k]
    lab = ["stopień równy", "stopień wyższy", "stopień najwyższy"][k]
    return it("W jakim stopniu jest przymiotnik %s?" % G.b(f), lab, [x for x in ["stopień równy", "stopień wyższy", "stopień najwyższy", "to nie jest przymiotnik"] if x != lab],
              "%s – %s – %s." % (base, w, n))


VERBS = {"czytać": ["czytam", "czytasz", "czyta", "czytamy", "czytacie", "czytają"], "pisać": ["piszę", "piszesz", "pisze", "piszemy", "piszecie", "piszą"],
         "robić": ["robię", "robisz", "robi", "robimy", "robicie", "robią"], "iść": ["idę", "idziesz", "idzie", "idziemy", "idziecie", "idą"],
         "mieć": ["mam", "masz", "ma", "mamy", "macie", "mają"], "malować": ["maluję", "malujesz", "maluje", "malujemy", "malujecie", "malują"],
         "jeść": ["jem", "jesz", "je", "jemy", "jecie", "jedzą"], "biec": ["biegnę", "biegniesz", "biegnie", "biegniemy", "biegniecie", "biegną"],
         "śpiewać": ["śpiewam", "śpiewasz", "śpiewa", "śpiewamy", "śpiewacie", "śpiewają"], "chcieć": ["chcę", "chcesz", "chce", "chcemy", "chcecie", "chcą"]}
PERS = ["1. osoba liczby pojedynczej", "2. osoba liczby pojedynczej", "3. osoba liczby pojedynczej",
        "1. osoba liczby mnogiej", "2. osoba liczby mnogiej", "3. osoba liczby mnogiej"]
PRON = ["ja", "ty", "on, ona, ono", "my", "wy", "oni, one"]


def pers_q(R):
    v = R.choice(sorted(VERBS))
    i = R.randrange(6)
    f = VERBS[v][i]
    ws = R.sample([p for p in PERS if p != PERS[i]], 3)
    return it("W jakiej osobie i liczbie jest czasownik %s?" % G.b(f), PERS[i], ws, "„%s” – %s (%s)." % (f, PERS[i], PRON[i]))


def pers_form(R):
    v = R.choice(sorted(VERBS))
    i = R.randrange(6)
    a = VERBS[v][i]
    ws = R.sample([x for x in VERBS[v] if x != a], 3)
    return it("Uzupełnij: %s ___ (%s)." % (PRON[i].split(",")[0].capitalize(), v), a, ws, "%s %s – %s." % (PRON[i].split(",")[0].capitalize(), a, PERS[i]))


INF = [(VERBS[v][i], v) for v in sorted(VERBS) for i in (1, 4)]

FIG = {"epitet": ["złota jesień", "szumiący las", "srebrny księżyc", "zimny wiatr", "wesoły strumyk", "kolorowe kwiaty", "cicha noc", "błękitne niebo"],
       "porównanie": ["oczy jak gwiazdy", "szybki jak wiatr", "biały jak śnieg", "silny jak lew", "chytry jak lis", "zimny niczym lód", "słodki jak miód", "wolny jak ptak"],
       "uosobienie": ["wiatr śpiewa piosenkę", "słońce się uśmiecha", "drzewa szepczą", "deszcz płacze za oknem", "rzeka opowiada historię", "noc zasypia"],
       "wyraz dźwiękonaśladowczy": ["kap, kap", "hau, hau", "puk, puk", "bum", "szszsz", "kukuryku", "miau", "tik-tak"]}
FIG_DEF = [("epitet", "określenie rzeczownika, które mówi, jaki on jest"), ("porównanie", "zestawienie dwóch rzeczy za pomocą wyrazów jak, niczym, jakby"),
           ("uosobienie", "nadanie rzeczom lub zjawiskom cech i zachowań człowieka"), ("wyraz dźwiękonaśladowczy", "wyraz, który naśladuje dźwięk"),
           ("ożywienie", "nadanie rzeczom cech istot żywych, np. ruchu"), ("zdrobnienie", "wyraz mówiący o czymś małym lub miłym")]
FIG_S = ["[Złota|ep] jesień zagląda do okna.", "Wiatr [wył jak wilk|po].", "Mała Ola była [szybka jak strzała|po].", "Nad łąką świeci [ciepłe|ep] słońce.",
         "W lesie [drzewa szepczą|uo] do siebie.", "Przez [ciemny|ep] las płynie strumyk.", "Krople deszczu [kap, kap|dz] stukają w szybę.",
         "Księżyc [uśmiecha się|uo] do dzieci.", "Śnieg był [biały jak mleko|po].", "Z kuchni słychać [brzdęk|dz] talerzy.", "Na niebie lśnią [srebrne|ep] gwiazdy.",
         "[Słońce wstaje|uo] i budzi miasto.", "Kot zrobił [miau|dz] i uciekł.", "Jej głos był [słodki jak miód|po].", "Po [cichej|ep] wodzie płynie łódka.",
         "[Rzeka śpiewa|uo] swoją piosenkę.", "Pies szczekał: [hau, hau|dz].", "Brat jest [silny jak niedźwiedź|po].", "Na łące rosną [pachnące|ep] kwiaty.", "[Wiatr gwiżdże|uo] w kominie.", "Babcia była [mądra jak sowa|po].", "Zegar robił [tik-tak|dz] całą noc.", "[Zimowy|ep] wieczór był długi.", "[Las opowiada|uo] dawne baśnie.", "Woda w jeziorze była [gładka jak lustro|po].", "Za oknem [bzyczy|dz] mucha.", "[Kwiaty tańczą|uo] na wietrze.", "Ola miała [złote|ep] włosy."]
FIG_LAB = {"ep": "epitet", "po": "porównanie", "uo": "uosobienie", "dz": "wyraz dźwiękonaśladowczy"}

FR1 = [("mieć muchy w nosie", "być w złym humorze"), ("trzymać język za zębami", "zachować tajemnicę"), ("bujać w obłokach", "marzyć, nie skupiać się"),
       ("dmuchać na zimne", "być bardzo ostrożnym"), ("mieć głowę na karku", "być rozsądnym i zaradnym"), ("wziąć nogi za pas", "szybko uciec"),
       ("mieć złote ręce", "umieć wszystko zrobić i naprawić"), ("rzucać grochem o ścianę", "mówić na próżno"), ("gruszki na wierzbie", "rzeczy niemożliwe"),
       ("o włos", "niewiele brakowało"), ("spać jak suseł", "spać bardzo mocno"), ("wpaść jak śliwka w kompot", "znaleźć się w kłopocie"),
       ("pracować jak mrówka", "pracować bardzo pilnie")]
FR2 = [("kamień spadł z serca", "poczuć wielką ulgę"), ("bułka z masłem", "coś bardzo łatwego"), ("leje jak z cebra", "pada bardzo mocny deszcz"),
       ("mieć węża w kieszeni", "być skąpym"), ("owijać w bawełnę", "mówić nie wprost"), ("wyjść na prostą", "poradzić sobie z kłopotami"),
       ("palcem nie kiwnąć", "nic nie zrobić"), ("piąte koło u wozu", "ktoś niepotrzebny"), ("siedzieć jak na szpilkach", "bardzo się niecierpliwić"),
       ("złapać byka za rogi", "zdecydowanie zabrać się do sprawy"), ("zielone światło", "zgoda na działanie"), ("dać komuś kosza", "odmówić komuś"),
       ("mieć coś w małym palcu", "znać coś bardzo dobrze")]
FR_GAP = [("Gdy Kasia nic nie mówi i się złości, mówimy, że ma ___ w nosie.", "muchy", ["komary", "pszczoły", "osy"], "mieć muchy w nosie = być w złym humorze"),
          ("Bartek umie wszystko naprawić – ma ___ ręce.", "złote", ["srebrne", "żelazne", "zręczne"], "mieć złote ręce"),
          ("Zadanie było łatwe jak bułka z ___.", "masłem", ["dżemem", "serem", "miodem"], "bułka z masłem = coś bardzo łatwego"),
          ("Wujek nigdy nie płaci, bo ma ___ w kieszeni.", "węża", ["mysz", "kota", "jeża"], "mieć węża w kieszeni = być skąpym"),
          ("Po klasówce kamień spadł mi z ___.", "serca", ["głowy", "ręki", "pleców"], "kamień spadł z serca = ulga"),
          ("Cały dzień leje jak z ___.", "cebra", ["wiadra", "kubka", "dzbana"], "lać jak z cebra = mocno padać"),
          ("Zosia zamiast słuchać, buja w ___.", "obłokach", ["chmurach", "gwiazdach", "marzeniach"], "bujać w obłokach = marzyć"),
          ("Gdy zobaczył psa, wziął nogi za ___.", "pas", ["plecy", "pasek", "ręce"], "wziąć nogi za pas = uciec"),
          ("Mówisz do niego, ale to jak rzucać ___ o ścianę.", "grochem", ["piłką", "fasolą", "kamieniem"], "rzucać grochem o ścianę = mówić na próżno"),
          ("Obiecuje nam gruszki na ___.", "wierzbie", ["jabłoni", "sośnie", "brzozie"], "gruszki na wierzbie = rzeczy niemożliwe"),
          ("Uczyłam się tak długo, że w nocy spałam jak ___.", "suseł", ["kot", "niedźwiedź", "kamień"], "spać jak suseł"),
          ("Nie mów nikomu, trzymaj język za ___.", "zębami", ["ustami", "wargami", "policzkami"], "trzymać język za zębami = milczeć"),
          ("Tabliczkę mnożenia znam w małym ___.", "palcu", ["paznokciu", "kciuku", "łokciu"], "mieć coś w małym palcu = znać świetnie"),
          ("Przez cały mecz siedziałem jak na ___.", "szpilkach", ["igłach", "gwoździach", "kolcach"], "siedzieć jak na szpilkach"),
          ("Jest bardzo zaradny – ma głowę na ___.", "karku", ["szyi", "ramionach", "plecach"], "mieć głowę na karku = być zaradnym"),
          ("Lepiej dmuchać na ___ i zabrać parasol.", "zimne", ["gorące", "ciepłe", "mokre"], "dmuchać na zimne = być ostrożnym"),
          ("Nie owijaj w ___, powiedz prawdę.", "bawełnę", ["wełnę", "papier", "chustkę"], "owijać w bawełnę = mówić nie wprost"),
          ("Cały dzień leżał i palcem nie ___.", "kiwnął", ["ruszył", "machnął", "pokręcił"], "palcem nie kiwnąć = nic nie zrobić"),
          ("Czuję się tu jak piąte koło u ___.", "wozu", ["roweru", "auta", "wozów"], "piąte koło u wozu = ktoś niepotrzebny"),
          ("Postanowił złapać byka za ___ i od razu zacząć.", "rogi", ["ogon", "uszy", "kopyta"], "złapać byka za rogi = śmiało zacząć"),
          ("Dyrektor dał nam zielone ___ na wycieczkę.", "światło", ["światełko", "lampy", "okno"], "zielone światło = zgoda"),
          ("Pracuje od rana do nocy jak ___.", "mrówka", ["pszczoła", "koń", "wół"], "pracować jak mrówka"),
          ("Było blisko – wygraliśmy o ___.", "włos", ["palec", "krok", "nos"], "o włos = niewiele brakowało"),
          ("Po trudnym roku w końcu wyszliśmy na ___.", "prostą", ["drogę", "ulicę", "metę"], "wyjść na prostą = poradzić sobie"),
          ("Kiedy zgubił bilet, wpadł jak śliwka w ___.", "kompot", ["dżem", "sok", "ciasto"], "wpaść jak śliwka w kompot = mieć kłopot")]

ADV_G = {"przysłówki": ["szybko", "wesoło", "dobrze", "głośno", "wczoraj", "tutaj", "jutro", "daleko", "pięknie", "cicho", "zawsze", "wysoko"],
         "przymiotniki": ["szybki", "wesoły", "dobry", "głośny", "wczorajszy", "tutejszy", "jutrzejszy", "daleki", "piękny", "cichy", "wysoki", "zielony"]}
ADV_COMP = [("szybko", "szybciej", "najszybciej"), ("wesoło", "weselej", "najweselej"), ("dobrze", "lepiej", "najlepiej"), ("źle", "gorzej", "najgorzej"),
            ("głośno", "głośniej", "najgłośniej"), ("daleko", "dalej", "najdalej"), ("wysoko", "wyżej", "najwyżej"), ("cicho", "ciszej", "najciszej"),
            ("pięknie", "piękniej", "najpiękniej"), ("mało", "mniej", "najmniej"), ("dużo", "więcej", "najwięcej"), ("łatwo", "łatwiej", "najłatwiej"),
            ("blisko", "bliżej", "najbliżej"), ("ładnie", "ładniej", "najładniej")]
ADV_S = ["Kasia [szybko|ps] biegnie do szkoły.", "Ptaki śpiewają [wesoło|ps] w ogrodzie.", "Jutro [pojedziemy|cz] nad jezioro.", "Mój brat [głośno|ps] się śmieje.",
         "Zosia [pięknie|ps] rysuje konie.", "Babcia mieszka [daleko|ps] od miasta.", "Dzieci [cicho|ps] siedzą w klasie.", "[Wczoraj|ps] padał deszcz.",
         "Samolot leci [wysoko|ps] nad chmurami.", "Tomek [zawsze|ps] pomaga mamie.", "Pies [radośnie|ps] merda ogonem.", "Ola [dobrze|ps] pływa.",
         "Koncert zaczyna się [wieczorem|ps].", "Kot [powoli|ps] skrada się do myszy.", "Pociąg [nagle|ps] się zatrzymał.", "Tata [chętnie|ps] gotuje obiady.", "Na wycieczkę pojedziemy [jutro|ps] rano.", "Mój dziadek mieszka [tutaj|ps] od dawna.", "Ola [starannie|ps] pisze wypracowanie.", "Pies [długo|ps] czekał na swojego pana.", "W nocy w lesie jest [ciemno|ps] i cicho.", "Zosia [grzecznie|ps] podziękowała babci.", "Wiatr wieje [mocno|ps] od rana.", "Kasia [rzadko|ps] je słodycze.", "Konik [wesoło|ps] skacze po łące.", "Uczniowie [uważnie|ps] słuchają pani.", "Ptaki odleciały [daleko|ps] na południe.", "Bartek [pięknie|ps] gra na skrzypcach."]
ADV_ASK = {"ps": "przysłówek", "cz": "czasownik"}

NUM_G = {"liczebniki główne": ["jeden", "pięć", "dwanaście", "sto", "dwadzieścia", "tysiąc", "osiem", "czterdzieści"],
         "liczebniki porządkowe": ["pierwszy", "piąty", "dwunasty", "setny", "dwudziesty", "tysięczny", "ósmy", "czterdziesty"]}
NUM_P = [("1.", "pierwszy"), ("2.", "drugi"), ("3.", "trzeci"), ("4.", "czwarty"), ("5.", "piąty"), ("6.", "szósty"), ("7.", "siódmy"), ("8.", "ósmy"),
         ("9.", "dziewiąty"), ("10.", "dziesiąty"), ("11.", "jedenasty"), ("12.", "dwunasty"), ("15.", "piętnasty"), ("20.", "dwudziesty"), ("30.", "trzydziesty"),
         ("40.", "czterdziesty"), ("50.", "pięćdziesiąty"), ("90.", "dziewięćdziesiąty"), ("100.", "setny")]
NUM_W = [("11", "jedenaście"), ("12", "dwanaście"), ("13", "trzynaście"), ("14", "czternaście"), ("15", "piętnaście"), ("16", "szesnaście"),
         ("17", "siedemnaście"), ("19", "dziewiętnaście"), ("40", "czterdzieści"), ("50", "pięćdziesiąt"), ("60", "sześćdziesiąt"), ("70", "siedemdziesiąt"),
         ("90", "dziewięćdziesiąt"), ("200", "dwieście"), ("300", "trzysta"), ("500", "pięćset"), ("900", "dziewięćset")]
NUM_S = ["Mam [dwa|gl] koty i [trzy|gl] psy.", "Zosia zajęła [pierwsze|po] miejsce.", "W klasie jest [dwadzieścia|gl] uczniów.", "Mieszkam na [piątym|po] piętrze.",
         "Kupiłem [pięć|gl] bułek.", "To jest moja [druga|po] książka.", "Tomek ma [dziesięć|gl] lat.", "Lekcja zaczyna się o [ósmej|po] godzinie.",
         "Babcia ma [sto|gl] lat.", "Jutro jest [trzeci|po] maja.", "Na drzewie siedzi [siedem|gl] wróbli.", "To mój [setny|po] rysunek.",
         "Przeczytałam [cztery|gl] rozdziały.", "Biegł w [szóstym|po] rzędzie.", "Ola zjadła [dwa|gl] jabłka.", "Mój brat chodzi do [siódmej|po] klasy.", "W koszyku leży [osiem|gl] jajek.", "Zajęliśmy [drugie|po] miejsce w turnieju.", "Rok ma [dwanaście|gl] miesięcy.", "Mieszkam pod numerem [dziewiątym|po].", "W zoo widzieliśmy [sześć|gl] żyraf.", "To był jej [dziesiąty|po] występ.", "Kupiłam [trzy|gl] zeszyty i [pięć|gl] długopisów."]
NUM_LAB = {"gl": "liczebnik główny", "po": "liczebnik porządkowy"}

PRO_G = {"zaimki osobowe": ["ja", "ty", "on", "ona", "my", "wy", "oni"], "zaimki dzierżawcze": ["mój", "twój", "nasz", "wasz", "swój", "jej", "ich"],
         "zaimki pytające": ["kto", "co", "jaki", "który", "czyj", "gdzie", "ile"], "zaimki wskazujące": ["ten", "tamten", "taki", "tam", "tu", "tyle", "tak"]}
PRO_P = [("kto", "rzeczownik"), ("co", "rzeczownik"), ("on", "rzeczownik"), ("ja", "rzeczownik"), ("jaki", "przymiotnik"), ("czyj", "przymiotnik"),
         ("taki", "przymiotnik"), ("mój", "przymiotnik"), ("ile", "liczebnik"), ("tyle", "liczebnik"), ("kilka", "liczebnik"), ("gdzie", "przysłówek"),
         ("tam", "przysłówek"), ("kiedy", "przysłówek"), ("tak", "przysłówek"), ("jak", "przysłówek")]
PRO_S = ["[Ona|zo] lubi czytać książki.", "To jest [mój|zd] plecak.", "[Kto|zp] zjadł ciasto?", "[Ten|zw] rower jest nowy.", "[My|zo] idziemy do kina.",
         "Gdzie jest [twoja|zd] czapka?", "[Co|zp] robisz po szkole?", "Połóż to [tam|zw].", "[Oni|zo] grają w piłkę.", "[Nasz|zd] dom jest blisko.",
         "[Ile|zp] masz lat?", "Daj mi [tamtą|zw] książkę.", "[Wy|zo] jesteście w szóstej klasie.", "[Czyj|zp] to zeszyt?", "Ola zgubiła [swój|zd] ołówek.", "[Ja|zo] lubię rysować konie.", "Kasia pożyczyła [jej|zd] książkę.", "[Gdzie|zp] mieszka twoja babcia?", "[Taki|zw] rower chciałbym mieć.", "[Ty|zo] zawsze mi pomagasz.", "[Wasz|zd] pies jest bardzo miły.", "[Jaki|zp] kolor lubisz najbardziej?", "Postaw wazon [tu|zw], na stole.", "[On|zo] gra w szachy z dziadkiem.", "[Ich|zd] dom stoi nad rzeką."]
PRO_LAB = {"zo": "zaimek osobowy", "zd": "zaimek dzierżawczy", "zp": "zaimek pytający", "zw": "zaimek wskazujący"}

SUBJ_S = ["[Kasia|po] [czyta|or] ciekawą książkę o zwierzętach.", "W naszym ogrodzie [rosną|or] piękne czerwone [róże|po].", "[Brat|po] codziennie [gra|or] w piłkę na boisku.",
          "Wieczorem [pies|po] głośno [szczeka|or] na listonosza.", "Wczoraj przez cały dzień [padał|or] zimny [deszcz|po].", "Na podwórku wesoło [bawią się|or] małe [dzieci|po].",
          "W sobotę [babcia|po] [upiekła|or] pyszne ciasto z jabłkami.", "Nad spokojnym jeziorem [latają|or] białe [mewy|po].", "Od wielu lat mój [tata|po] [pracuje|or] w szpitalu.",
          "W klasie [uczniowie|po] w skupieniu [piszą|or] trudną klasówkę.", "Rano bardzo głośno [zadzwonił|or] stary [budzik|po].", "Na ciepłym parapecie [śpi|or] rudy [kot|po].",
          "Po błękitnym niebie powoli [płyną|or] białe [chmury|po].", "Po lekcjach [nauczycielka|po] uważnie [sprawdza|or] nasze zeszyty.", "Na zielonej łące spokojnie [pasą się|or] [krowy|po].",
          "Punktualnie o ósmej [pociąg|po] [odjechał|or] z dworca.", "Przed domem [rośnie|or] wysoka stara [lipa|po].", "W wakacje [Ola|po] [pojechała|or] z rodzicami nad morze.",
          "Do naszej klasy [przyszedł|or] nowy [uczeń|po] z Krakowa.", "Na gałęzi przed oknem [śpiewa|or] mały [ptaszek|po]."]
SUBJ_LAB = {"po": "podmiot", "or": "orzeczenie"}
PRED = {"orzeczenie czasownikowe": ["biegnie", "czytał", "napisze", "śpiewają", "budowali", "pływa", "zjadł", "będzie rysować"],
        "orzeczenie imienne": ["jest lekarzem", "była smutna", "będzie pilotem", "są wesołe", "został kapitanem", "jest wysoki", "były zmęczone", "będą sportowcami"]}

NODECL = {"przyimki": ["na", "w", "pod", "nad", "przed", "za", "obok", "między", "do", "z", "przy", "o"],
          "spójniki": ["i", "oraz", "a", "ale", "lecz", "albo", "lub", "więc", "bo", "że", "ponieważ", "czy"],
          "wykrzykniki": ["ach", "och", "hej", "ojej", "brawo", "ahoj", "halo", "fe", "ech", "hura", "oj", "ej"],
          "partykuły": ["nie", "niech", "by", "tylko", "nawet", "właśnie", "chyba", "przecież", "no", "też", "aż", "już"]}
NODECL_S = ["Książka leży [na|pr] stole.", "Ola [i|sp] Tomek idą do szkoły.", "[Ojej|wy], spóźnimy się!", "[Nie|pa] lubię szpinaku.", "Kot schował się [pod|pr] łóżkiem.",
            "Chciałem iść, [ale|sp] padało.", "[Hura|wy], wygraliśmy mecz!", "[Niech|pa] on przyjdzie jutro.", "Mieszkam [przy|pr] parku.", "Zjem jabłko [albo|sp] gruszkę.",
            "[Ach|wy], jaki piękny widok!", "[Nawet|pa] Kasia to wiedziała.", "Pojedziemy [nad|pr] morze.", "Zostałem w domu, [bo|sp] byłem chory.",
            "[Brawo|wy], świetna odpowiedź!", "[Tylko|pa] ty mi pomogłeś.", "Mój plecak wisi [za|pr] drzwiami.", "Wolę herbatę [lub|sp] kakao.", "[Ech|wy], znowu pada deszcz.", "[Chyba|pa] jutro będzie słońce.", "Ptaki latają [nad|pr] jeziorem.", "Wiem, [że|sp] masz rację.", "[Hej|wy], poczekaj na mnie!", "To [właśnie|pa] o tym myślałem."]
NODECL_LAB = {"pr": "przyimek", "sp": "spójnik", "wy": "wykrzyknik", "pa": "partykuła"}


def UNITS(grade):
    n = int(grade.split("-")[1])
    return {4: K4, 5: K5, 6: K6}[n]()


def K4():
    return [
        I("J", "przypadki-rzeczownika", "Odmiana rzeczownika przez przypadki", "Przypadki",
          "Rozpoznaje przypadki rzeczownika, zadaje pytania przypadków i odmienia rzeczowniki.",
          "nazwy i pytania przypadków, formy rzeczowników, przypadki w zdaniu",
          "Rzeczownik odmienia się przez 7 przypadków.", "Mianownik, dopełniacz, celownik, biernik, narzędnik, miejscownik, wołacz – każdy ma swoje pytania.",
          ["Odmiana rzeczownika przez przypadki to deklinacja. Przypadków jest siedem.",
           "Pytania: mianownik – kto? co?, dopełniacz – kogo? czego?, celownik – komu? czemu?, biernik – kogo? co?, narzędnik – z kim? z czym?, miejscownik – o kim? o czym?, wołacz – o!",
           "Aby rozpoznać przypadek w zdaniu, zadajemy pytanie od czasownika lub przyimka: Piszę (czym?) ołówkiem – narzędnik."],
          [("W jakim przypadku jest wyraz bratu: Pomagam bratu.", ["Pomagam (komu?) bratu.", "Komu? czemu? – celownik."], "celownik"),
           ("Podaj narzędnik wyrazu kot.", ["Z kim? z czym? – (z) kotem."], "kotem")],
          [("Myślę o kot.", "Myślę o kocie."), ("Nie mam ołówek.", "Nie mam ołówka.")],
          [("Ile jest przypadków w języku polskim?", "Siedem."), ("Czym różni się biernik od dopełniacza?", "Biernik: kogo? co?, dopełniacz: kogo? czego? Pomaga zaprzeczenie: widzę kota (biernik) – nie widzę kota (dopełniacz).")],
          lambda K: S5(K, [("Pytania przypadków", [(K.P(CASE_Q, "Na jakie pytania odpowiada {k}?", "Jaki przypadek odpowiada na pytania: {v}?", fe="{k} – {v}", match=False), 10), (K.F(decl_q), 10)]),
                           ("Formy rzeczownika", [(K.F(decl_q), 20)]),
                           ("Przypadek w zdaniu", [(K.F(G.mark_name, CASE_S, CASE_LAB, "W jakim przypadku jest podkreślony wyraz?<br>%s"), 20)])],
                       ["W języku polskim jest siedem przypadków.", "Dopełniacz odpowiada na pytania: kogo? czego?", "Narzędnik odpowiada na pytania: z kim? z czym?",
                        "Wołacza używamy, gdy się do kogoś zwracamy.", "Forma kotem to narzędnik.", "Mianownik odpowiada na pytania: kto? co?"],
                       [("W języku polskim jest sześć przypadków.", "Jest ich siedem."), ("Celownik odpowiada na pytania: o kim? o czym?", "Celownik: komu? czemu?"),
                        ("Forma mamie to wołacz.", "Wołacz to mamo."), ("Biernik odpowiada na pytania: z kim? z czym?", "Biernik: kogo? co?"),
                        ("Miejscownik zawsze występuje bez przyimka.", "Miejscownik zawsze ma przyimek: o, w, na, przy, po."), ("Forma psa to celownik.", "Psa to dopełniacz lub biernik.")],
                       "przypadkach", mix=[(K.F(decl_q), 10), (K.F(G.mark_name, CASE_S, CASE_LAB, "W jakim przypadku jest podkreślony wyraz?<br>%s"), 10)])),
        I("J", "stopniowanie-przymiotnika", "Stopniowanie przymiotnika", "Stopniowanie przymiotnika",
          "Stopniuje przymiotniki w sposób prosty, nieregularny i opisowy; rozpoznaje stopień przymiotnika.",
          "stopień równy, wyższy i najwyższy, stopniowanie nieregularne i opisowe",
          "Ładny – ładniejszy – najładniejszy.", "Niektóre przymiotniki stopniują się nieregularnie: dobry – lepszy – najlepszy.",
          ["Przymiotnik ma trzy stopnie: równy (ładny), wyższy (ładniejszy) i najwyższy (najładniejszy).",
           "Stopniowanie proste: dodajemy -szy lub -ejszy i naj-: szybki – szybszy – najszybszy.",
           "Stopniowanie nieregularne trzeba zapamiętać: dobry – lepszy – najlepszy, zły – gorszy – najgorszy, duży – większy – największy, mały – mniejszy – najmniejszy.",
           "Stopniowanie opisowe: bardziej, najbardziej: kolorowy – bardziej kolorowy – najbardziej kolorowy."],
          [("Jak brzmi stopień wyższy przymiotnika dobry?", ["To stopniowanie nieregularne."], "lepszy"),
           ("W jakim stopniu jest przymiotnik najmłodszy?", ["Ma przedrostek naj-."], "stopień najwyższy")],
          [("dobrzejszy", "lepszy"), ("najbardziej najładniejszy", "najładniejszy")],
          [("Kiedy stopniujemy opisowo?", "Gdy forma prosta byłaby trudna lub nie istnieje, np. przy przymiotnikach od imiesłowów: zmęczony – bardziej zmęczony."), ("Które przymiotniki się nie stopniują?", "Np. drewniany, polski, wczorajszy – nie da się być bardziej drewnianym.")],
          lambda K: S5(K, [("Stopień wyższy i najwyższy", [(K.F(comp_q), 20)]),
                           ("Który to stopień?", [(K.F(comp_which), 20)]),
                           ("Rodzaje stopniowania", {"stopniowanie proste": ["ładny", "szybki", "młody", "ciepły", "mądry", "łatwy", "trudny", "słodki"],
                                                     "stopniowanie nieregularne": ["dobry", "zły", "duży", "mały"],
                                                     "stopniowanie opisowe": ["kolorowy", "zielony", "zmęczony", "przerażony", "zachwycony"]},
                            "Który przymiotnik ma {g}?", "Który przymiotnik NIE należy do grupy: {g}?")],
                       ["Stopień wyższy przymiotnika dobry to lepszy.", "Najmłodszy to stopień najwyższy.", "Przymiotnik duży stopniuje się nieregularnie.",
                        "Bardziej kolorowy to stopniowanie opisowe.", "Stopień najwyższy tworzymy często z przedrostkiem naj-.", "Ładny jest w stopniu równym."],
                       [("Stopień wyższy przymiotnika dobry to dobrzejszy.", "Poprawnie: lepszy."), ("Najmłodszy to stopień wyższy.", "To stopień najwyższy."),
                        ("Przymiotnik szybki stopniuje się opisowo.", "Stopniuje się prosto: szybszy."), ("Stopień wyższy przymiotnika mały to malszy.", "Poprawnie: mniejszy."),
                        ("Wszystkie przymiotniki się stopniują.", "Np. drewniany się nie stopniuje."), ("Większy to stopień najwyższy.", "Większy to stopień wyższy.")],
                       "stopniowaniu przymiotnika")),
        I("J", "osoba-i-liczba-czasownika", "Osoba, liczba i bezokolicznik czasownika", "Osoba i liczba",
          "Określa osobę i liczbę czasownika, tworzy formy osobowe i bezokolicznik.",
          "osoba i liczba czasownika, formy osobowe, bezokolicznik",
          "Czasownik odmienia się przez osoby i liczby.", "1. osoba: ja, my; 2. osoba: ty, wy; 3. osoba: on, ona, ono, oni, one.",
          ["Czasownik odmienia się przez osoby: ja piszę, ty piszesz, on pisze, my piszemy, wy piszecie, oni piszą.",
           "Liczba pojedyncza mówi o jednej osobie, liczba mnoga – o wielu.",
           "Bezokolicznik to forma podstawowa, którą znajdziemy w słowniku: pisać, czytać, iść, biec."],
          [("W jakiej osobie i liczbie jest czasownik piszecie?", ["Pasuje zaimek wy.", "Wy – 2. osoba liczby mnogiej."], "2. osoba liczby mnogiej"),
           ("Podaj bezokolicznik czasownika idziemy.", ["Forma podstawowa."], "iść")],
          [("Oni czyta.", "Oni czytają."), ("My robicie.", "My robimy.")],
          [("Jak sprawdzić osobę czasownika?", "Dopasuj zaimek: ja, ty, on, my, wy, oni."), ("Co to jest bezokolicznik?", "Nieosobowa forma czasownika zakończona zwykle na -ć lub -c: czytać, biec.")],
          lambda K: S5(K, [("Osoba i liczba", [(K.F(pers_q), 20)]),
                           ("Uzupełnij formę", [(K.F(pers_form), 20)]),
                           ("Bezokolicznik", INF, "Jaki jest bezokolicznik czasownika „{k}”?", "Która forma pochodzi od bezokolicznika „{v}”?", dict(fe="„{k}” – bezokolicznik: „{v}”"))],
                       ["Piszemy to 1. osoba liczby mnogiej.", "Czytasz to 2. osoba liczby pojedynczej.", "Bezokolicznik czasownika idziemy to iść.",
                        "Zaimek wy pasuje do 2. osoby liczby mnogiej.", "Bezokolicznik to forma podstawowa czasownika.", "Mają to 3. osoba liczby mnogiej."],
                       [("Piszemy to 3. osoba liczby pojedynczej.", "To 1. osoba liczby mnogiej."), ("Bezokolicznik czasownika jemy to jemić.", "Poprawnie: jeść."),
                        ("Zaimek ty pasuje do 1. osoby.", "Ty to 2. osoba."), ("Czytacie to 2. osoba liczby pojedynczej.", "To 2. osoba liczby mnogiej."),
                        ("Bezokolicznik odmienia się przez osoby.", "Bezokolicznik się nie odmienia."), ("Idę to 3. osoba liczby pojedynczej.", "Idę to 1. osoba liczby pojedynczej.")],
                       "czasowniku")),
        I("L", "epitet-porownanie-i-uosobienie", "Epitet, porównanie, uosobienie", "Środki stylistyczne",
          "Rozpoznaje w utworach epitety, porównania, uosobienia, ożywienia i wyrazy dźwiękonaśladowcze; określa ich funkcję.",
          "epitet, porównanie, uosobienie, wyraz dźwiękonaśladowczy",
          "Złota jesień – epitet, szybki jak wiatr – porównanie.", "Uosobienie nadaje rzeczom cechy człowieka: wiatr śpiewa.",
          ["Epitet to określenie rzeczownika: złota jesień, cicha noc.",
           "Porównanie zestawia dwie rzeczy za pomocą wyrazów jak, niczym, jakby: biały jak śnieg.",
           "Uosobienie nadaje zwierzętom, rzeczom lub zjawiskom cechy człowieka: słońce się uśmiecha.",
           "Wyrazy dźwiękonaśladowcze naśladują dźwięki: kap, kap, hau, hau, tik-tak."],
          [("Jaki to środek: oczy jak gwiazdy?", ["Jest wyraz jak.", "Zestawienie oczu z gwiazdami."], "porównanie"),
           ("Jaki to środek: drzewa szepczą?", ["Szeptać może człowiek."], "uosobienie")],
          [("szybki jak wiatr – epitet", "szybki jak wiatr – porównanie"), ("kap, kap – uosobienie", "kap, kap – wyraz dźwiękonaśladowczy")],
          [("Po co poeci używają epitetów?", "Aby dokładniej pokazać, jaka jest rzecz, i wywołać obraz w wyobraźni."), ("Czym różni się uosobienie od ożywienia?", "Uosobienie nadaje cechy człowieka, a ożywienie – cechy istot żywych, np. ruch.")],
          lambda K: S5(K, [("Rozpoznaj środek", FIG, "Który przykład należy do grupy: {g}?", "Który przykład NIE należy do grupy: {g}?"),
                           ("Nazwy i definicje", FIG_DEF, "Co to jest {k}?", "Jak nazywamy: {v}?", dict(fe="{k} – {v}")),
                           ("Środki w zdaniu", [(K.F(G.mark_name, FIG_S, FIG_LAB, "Jaki środek stylistyczny podkreślono?<br>%s"), 20)])],
                       ["Złota jesień to epitet.", "Biały jak śnieg to porównanie.", "Słońce się uśmiecha to uosobienie.", "Hau, hau to wyraz dźwiękonaśladowczy.",
                        "Porównanie często ma wyraz jak.", "Epitet określa rzeczownik."],
                       [("Biały jak śnieg to epitet.", "To porównanie."), ("Wiatr śpiewa to porównanie.", "To uosobienie."),
                        ("Kap, kap to epitet.", "To wyraz dźwiękonaśladowczy."), ("Epitet zawsze zawiera wyraz jak.", "Wyraz jak ma porównanie."),
                        ("Uosobienie nadaje ludziom cechy rzeczy.", "Uosobienie nadaje rzeczom cechy człowieka."), ("Cicha noc to porównanie.", "To epitet.")],
                       "środkach stylistycznych")),
        I("J", "zwiazki-frazeologiczne", "Związki frazeologiczne", "Frazeologizmy",
          "Rozumie znaczenie popularnych związków frazeologicznych i stosuje je w wypowiedziach.",
          "znaczenie frazeologizmów, uzupełnianie związków",
          "Mieć muchy w nosie to być w złym humorze.", "Frazeologizm ma znaczenie przenośne – nie rozumiemy go dosłownie.",
          ["Związek frazeologiczny to stałe połączenie wyrazów, które ma znaczenie przenośne.",
           "Nie można w nim zmieniać wyrazów: mówimy mieć muchy w nosie, a nie mieć komary w nosie.",
           "Znaczenie frazeologizmów sprawdzamy w słowniku frazeologicznym."],
          [("Co znaczy bujać w obłokach?", ["Nie chodzi o chmury.", "Ktoś marzy i się nie skupia."], "marzyć, nie skupiać się"),
           ("Uzupełnij: Zadanie było łatwe jak bułka z …", ["Stały związek."], "masłem")],
          [("mieć komary w nosie", "mieć muchy w nosie"), ("bułka z dżemem (coś łatwego)", "bułka z masłem")],
          [("Czy frazeologizm rozumiemy dosłownie?", "Nie, ma znaczenie przenośne."), ("Gdzie sprawdzić znaczenie frazeologizmu?", "W słowniku frazeologicznym.")],
          lambda K: S5(K, [("Co to znaczy? (1)", FR1, "Co znaczy frazeologizm „{k}”?", "Który frazeologizm znaczy: {v}?", dict(fe="„{k}” – {v}")),
                           ("Co to znaczy? (2)", FR2, "Co znaczy frazeologizm „{k}”?", "Który frazeologizm znaczy: {v}?", dict(fe="„{k}” – {v}")),
                           ("Uzupełnij frazeologizm", [(K.F(G.gap, FR_GAP), 20)])],
                       ["Bułka z masłem oznacza coś bardzo łatwego.", "Mieć węża w kieszeni to być skąpym.", "Frazeologizmy mają znaczenie przenośne.",
                        "Wziąć nogi za pas to szybko uciec.", "Mieć złote ręce to umieć wszystko zrobić.", "W frazeologizmie nie zmieniamy wyrazów."],
                       [("Bujać w obłokach to latać samolotem.", "To znaczy marzyć."), ("Mieć muchy w nosie to być wesołym.", "To być w złym humorze."),
                        ("Frazeologizmy rozumiemy zawsze dosłownie.", "Mają znaczenie przenośne."), ("Leje jak z cebra znaczy, że świeci słońce.", "Znaczy, że mocno pada."),
                        ("Gruszki na wierzbie to smaczne owoce.", "To rzeczy niemożliwe."), ("Trzymać język za zębami to dużo mówić.", "To milczeć, zachować tajemnicę.")],
                       "frazeologizmach")),
    ]


def adv_comp(R):
    b_, w, n = R.choice(ADV_COMP)
    top = R.random() < 0.5
    a = n if top else w
    bad = [n if not top else w, b_, "bardziej " + b_, "naj" + b_, b_ + "j", w + "j"]
    ws = G.pick4(R, a, [x for x in bad if x != a])
    return it("Jak brzmi stopień %s przysłówka %s?" % ("najwyższy" if top else "wyższy", G.b(b_)), a, ws, "%s – %s – %s." % (b_, w, n)) if ws else None


NODECL_DEF = [("przyimek", "łączy się z rzeczownikiem i tworzy wyrażenie przyimkowe (na stole)"), ("spójnik", "łączy wyrazy lub zdania (i, ale, bo)"),
              ("wykrzyknik", "wyraża uczucia lub naśladuje okrzyk (ach, hura)"), ("partykuła", "dodaje wyrazom odcień znaczeniowy, np. przeczenie (nie, niech)"),
              ("przysłówek", "określa czasownik: jak? gdzie? kiedy? (szybko)")]


def K5():
    return [
        I("J", "przyslowek", "Przysłówek i jego stopniowanie", "Przysłówek",
          "Rozpoznaje przysłówki, odróżnia je od przymiotników i stopniuje.",
          "przysłówek w zdaniu, przysłówek a przymiotnik, stopniowanie przysłówka",
          "Przysłówek określa czasownik: jak? gdzie? kiedy?", "Szybko biegnie, wczoraj padało. Przysłówek się nie odmienia, ale można go stopniować.",
          ["Przysłówek to nieodmienna część mowy. Określa czasownik i odpowiada na pytania: jak? gdzie? kiedy?",
           "Przysłówki często powstają od przymiotników: szybki – szybko, wesoły – wesoło.",
           "Przysłówki stopniujemy jak przymiotniki: szybko – szybciej – najszybciej, dobrze – lepiej – najlepiej."],
          [("Wskaż przysłówek: Kasia szybko biegnie do szkoły.", ["Jak biegnie?", "Szybko."], "szybko"),
           ("Jak brzmi stopień wyższy przysłówka dobrze?", ["Stopniowanie nieregularne."], "lepiej")],
          [("dobrzej", "lepiej"), ("szybki biegnie", "szybko biegnie")],
          [("Czym różni się przysłówek od przymiotnika?", "Przymiotnik określa rzeczownik (szybki samochód), a przysłówek – czasownik (jedzie szybko)."), ("Czy przysłówek się odmienia?", "Nie, ale wiele przysłówków się stopniuje.")],
          lambda K: S5(K, [("Przysłówek czy przymiotnik?", ADV_G, "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?"),
                           ("Znajdź przysłówek", [(K.F(G.mark_find, ADV_S, {"ps": "przysłówek"}), 20)]),
                           ("Stopniowanie przysłówka", [(K.F(adv_comp), 20)])],
                       ["Przysłówek określa czasownik.", "Szybko to przysłówek.", "Stopień wyższy przysłówka dobrze to lepiej.", "Przysłówek odpowiada na pytania jak? gdzie? kiedy?",
                        "Przysłówek się nie odmienia.", "Najwyżej to stopień najwyższy przysłówka wysoko."],
                       [("Przysłówek określa rzeczownik.", "Przysłówek określa czasownik."), ("Szybki to przysłówek.", "Szybki to przymiotnik."),
                        ("Przysłówek odmienia się przez przypadki.", "Przysłówek się nie odmienia."), ("Stopień wyższy przysłówka dobrze to dobrzej.", "Poprawnie: lepiej."),
                        ("Wczorajszy to przysłówek.", "To przymiotnik, a przysłówek to wczoraj."), ("Przysłówki nigdy się nie stopniują.", "Wiele przysłówków się stopniuje.")],
                       "przysłówku")),
        I("J", "liczebnik", "Liczebniki główne i porządkowe", "Liczebnik",
          "Rozpoznaje liczebniki główne i porządkowe i zapisuje je słownie.",
          "liczebniki główne i porządkowe, zapis słowny",
          "Liczebnik główny: ile? Porządkowy: który?", "Pięć książek – liczebnik główny, piąte piętro – porządkowy.",
          ["Liczebnik to część mowy, która określa liczbę lub kolejność.",
           "Liczebnik główny odpowiada na pytanie ile?: dwa, pięć, sto.",
           "Liczebnik porządkowy odpowiada na pytanie który?: pierwszy, piąty, setny. Zapisany cyfrą ma kropkę: 5. – piąty."],
          [("Jaki to liczebnik: piąte (piętro)?", ["Które piętro?", "Piąte."], "liczebnik porządkowy"),
           ("Zapisz słownie: 40", ["Ile? Czterdzieści."], "czterdzieści")],
          [("czterdzieści – liczebnik porządkowy", "czterdzieści – liczebnik główny"), ("czterdzieści (zapis: czterdzieście)", "czterdzieści")],
          [("Jak odróżnić liczebnik główny od porządkowego?", "Główny – ile?, porządkowy – który?"), ("Dlaczego po liczebniku porządkowym zapisanym cyfrą jest kropka?", "Kropka pokazuje, że czytamy go jako porządkowy: 3. klasa – trzecia klasa.")],
          lambda K: S5(K, [("Główny czy porządkowy?", NUM_G, "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?"),
                           ("Zapis słowny", [(K.P(NUM_P, "Jak zapisać słownie liczebnik porządkowy {k}?", "Jaką liczbą porządkową zapiszesz wyraz „{v}”?", fe="{k} – {v}"), 10),
                                              (K.P(NUM_W, "Jak zapisać słownie liczbę {k}?", "Jaką liczbą zapiszesz wyraz „{v}”?", fe="{k} – {v}"), 10)]),
                           ("Liczebnik w zdaniu", [(K.F(G.mark_name, NUM_S, NUM_LAB, "Jaki liczebnik podkreślono?<br>%s", ("liczebnik zbiorowy", "to nie jest liczebnik")), 20)])],
                       ["Pięć to liczebnik główny.", "Piąty to liczebnik porządkowy.", "Liczebnik główny odpowiada na pytanie ile?", "Liczebnik porządkowy odpowiada na pytanie który?",
                        "40 zapisujemy słownie: czterdzieści.", "Po liczebniku porządkowym zapisanym cyfrą stawiamy kropkę."],
                       [("Pierwszy to liczebnik główny.", "To liczebnik porządkowy."), ("Liczebnik porządkowy odpowiada na pytanie ile?", "Odpowiada na pytanie który?"),
                        ("90 zapisujemy: dziewięćdziesiąty.", "Dziewięćdziesiąt to liczebnik główny, a dziewięćdziesiąty – porządkowy."), ("Sto to liczebnik porządkowy.", "To liczebnik główny."),
                        ("Liczebnik określa cechę rzeczy.", "Liczebnik określa liczbę lub kolejność."), ("15 zapisujemy: pięćnaście.", "Poprawnie: piętnaście.")],
                       "liczebnikach")),
        I("J", "zaimek", "Zaimki: osobowe, dzierżawcze, pytające, wskazujące", "Zaimek",
          "Rozpoznaje rodzaje zaimków i wskazuje, jaką część mowy zastępują.",
          "rodzaje zaimków, zaimek w zdaniu, co zastępuje zaimek",
          "Zaimek zastępuje inną część mowy.", "On zastępuje rzeczownik, jaki – przymiotnik, ile – liczebnik, gdzie – przysłówek.",
          ["Zaimek zastępuje rzeczownik, przymiotnik, liczebnik lub przysłówek.",
           "Zaimki osobowe: ja, ty, on, my. Dzierżawcze mówią, czyje coś jest: mój, twój, nasz. Pytające: kto, co, jaki, ile. Wskazujące: ten, tamten, tam, tyle.",
           "Zaimek pozwala nie powtarzać tego samego wyrazu: Ola ma psa. Ona go kocha."],
          [("Jaki to zaimek: nasz?", ["Mówi, czyje coś jest."], "zaimek dzierżawczy"),
           ("Jaką część mowy zastępuje zaimek ile?", ["Ile? – odpowiada liczebnik."], "liczebnik")],
          [("mój – zaimek osobowy", "mój – zaimek dzierżawczy"), ("gdzie zastępuje rzeczownik", "gdzie zastępuje przysłówek")],
          [("Po co nam zaimki?", "Aby nie powtarzać ciągle tych samych wyrazów."), ("Jak rozpoznać zaimek dzierżawczy?", "Odpowiada na pytanie czyj?: mój, twój, nasz, jej, ich.")],
          lambda K: S5(K, [("Rodzaje zaimków", PRO_G, "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?"),
                           ("Co zastępuje zaimek?", PRO_P, "Jaką część mowy zastępuje zaimek „{k}”?", None, dict(fe="Zaimek „{k}” zastępuje: {v}")),
                           ("Zaimek w zdaniu", [(K.F(G.mark_name, PRO_S, PRO_LAB, "Jaki zaimek podkreślono?<br>%s"), 20)])],
                       ["On to zaimek osobowy.", "Mój to zaimek dzierżawczy.", "Kto to zaimek pytający.", "Zaimek ile zastępuje liczebnik.", "Tamten to zaimek wskazujący.",
                        "Zaimki pomagają uniknąć powtórzeń."],
                       [("Mój to zaimek pytający.", "To zaimek dzierżawczy."), ("Zaimek gdzie zastępuje rzeczownik.", "Zastępuje przysłówek."),
                        ("Ten to zaimek osobowy.", "To zaimek wskazujący."), ("Zaimki zawsze zastępują czasowniki.", "Zastępują rzeczownik, przymiotnik, liczebnik lub przysłówek."),
                        ("Kto to zaimek dzierżawczy.", "To zaimek pytający."), ("Zaimek jaki zastępuje liczebnik.", "Zastępuje przymiotnik.")],
                       "zaimkach")),
        I("J", "podmiot-i-orzeczenie", "Podmiot i orzeczenie", "Podmiot i orzeczenie",
          "Wskazuje w zdaniu podmiot i orzeczenie; odróżnia orzeczenie czasownikowe od imiennego.",
          "podmiot i orzeczenie w zdaniu, orzeczenie czasownikowe i imienne",
          "Podmiot: kto? co? Orzeczenie: co robi? co się z nim dzieje?", "Podmiot i orzeczenie to główne części zdania.",
          ["Orzeczenie mówi, co robi podmiot albo co się z nim dzieje. Najczęściej jest czasownikiem: czyta, padał.",
           "Podmiot to wykonawca czynności. Pytamy: kto? co? – Kasia czyta. Kto czyta? Kasia.",
           "Orzeczenie imienne składa się z łącznika (być, zostać) i orzecznika: Tata jest lekarzem."],
          [("Wskaż podmiot: W ogrodzie rosną róże.", ["Orzeczenie: rosną.", "Co rośnie? Róże."], "róże"),
           ("Jakie to orzeczenie: jest lekarzem?", ["Łącznik jest + rzeczownik."], "orzeczenie imienne")],
          [("W ogrodzie – podmiot", "róże – podmiot"), ("jest lekarzem – orzeczenie czasownikowe", "jest lekarzem – orzeczenie imienne")],
          [("Od czego zacząć szukanie części zdania?", "Od orzeczenia, a potem pytamy o podmiot: kto? co?"), ("Czy podmiot zawsze stoi na początku zdania?", "Nie. W zdaniu W ogrodzie rosną róże podmiot jest na końcu.")],
          lambda K: S5(K, [("Znajdź podmiot i orzeczenie", [(K.F(G.mark_find, SUBJ_S, {"po": "podmiot", "or": "orzeczenie"}), 20)]),
                           ("Czym jest podkreślony fragment?", [(K.F(G.mark_name, SUBJ_S, SUBJ_LAB, "Czym jest podkreślony fragment zdania?<br>%s", ("przydawka", "dopełnienie", "okolicznik")), 20)]),
                           ("Rodzaje orzeczeń", PRED, "Który przykład należy do grupy: {g}?", "Który przykład NIE należy do grupy: {g}?")],
                       ["Podmiot odpowiada na pytania kto? co?", "Orzeczenie mówi, co robi podmiot.", "Jest lekarzem to orzeczenie imienne.", "Biegnie to orzeczenie czasownikowe.",
                        "Podmiot i orzeczenie to główne części zdania.", "Podmiot nie zawsze stoi na początku zdania."],
                       [("Podmiot odpowiada na pytanie co robi?", "Na to pytanie odpowiada orzeczenie."), ("Jest lekarzem to orzeczenie czasownikowe.", "To orzeczenie imienne."),
                        ("Podmiot zawsze stoi na początku zdania.", "Może stać na końcu: Rosną róże."), ("Orzeczenie to zawsze rzeczownik.", "Orzeczenie najczęściej jest czasownikiem."),
                        ("Śpiewają to orzeczenie imienne.", "To orzeczenie czasownikowe."), ("W zdaniu Kot śpi podmiotem jest śpi.", "Podmiot to kot.")],
                       "podmiocie i orzeczeniu")),
        I("J", "nieodmienne-czesci-mowy", "Przyimek, spójnik, wykrzyknik, partykuła", "Nieodmienne części mowy",
          "Rozpoznaje nieodmienne części mowy: przyimek, spójnik, wykrzyknik, partykułę i przysłówek.",
          "przyimki, spójniki, wykrzykniki i partykuły w zdaniu",
          "Przyimek: na, w, pod. Spójnik: i, ale, bo.", "Wykrzyknik wyraża uczucia (ach, hura), a partykuła dodaje odcień znaczenia (nie, niech).",
          ["Przyimek łączy się z rzeczownikiem: na stole, pod łóżkiem.",
           "Spójnik łączy wyrazy albo zdania: Ola i Tomek, chciałem iść, ale padało.",
           "Wykrzyknik wyraża uczucia: ojej, hura. Partykuła dodaje wyrazom odcień znaczeniowy: nie, niech, tylko, nawet."],
          [("Jaka to część mowy: pod (pod łóżkiem)?", ["Łączy się z rzeczownikiem."], "przyimek"),
           ("Jaka to część mowy: ale (Chciałem iść, ale padało)?", ["Łączy dwa zdania."], "spójnik")],
          [("i – przyimek", "i – spójnik"), ("nie – wykrzyknik", "nie – partykuła")],
          [("Czy przyimek może stać sam?", "Nie, zawsze łączy się z rzeczownikiem lub zaimkiem."), ("Jaka to część mowy: nie?", "Partykuła – wyraża przeczenie.")],
          lambda K: S5(K, [("Rodzaje wyrazów nieodmiennych", NODECL, "Który wyraz należy do grupy: {g}?", "Który wyraz NIE należy do grupy: {g}?"),
                           ("Część mowy w zdaniu", [(K.F(G.mark_name, NODECL_S, NODECL_LAB, "Jaką częścią mowy jest podkreślony wyraz?<br>%s"), 20)]),
                           ("Nazwy i zadania", NODECL_DEF, "Co robi {k}?", "Jaka część mowy: {v}?", dict(fe="{k} – {v}"))],
                       ["Na to przyimek.", "I to spójnik.", "Hura to wykrzyknik.", "Nie to partykuła.", "Przyimek łączy się z rzeczownikiem.", "Spójnik łączy wyrazy lub zdania."],
                       [("Na to spójnik.", "To przyimek."), ("Ale to przyimek.", "To spójnik."), ("Hura to partykuła.", "To wykrzyknik."),
                        ("Nie to wykrzyknik.", "To partykuła."), ("Przyimek odmienia się przez przypadki.", "Przyimek się nie odmienia."), ("Wykrzyknik łączy dwa zdania.", "Zdania łączy spójnik.")],
                       "nieodmiennych częściach mowy")),
    ]


PARTS_S = ["[Mały|pr] [kot|po] [pije|or] [mleko|do] [w kuchni|ok].", "[Mama|po] [kupiła|or] [czerwone|pr] [jabłka|do].", "[Wczoraj|ok] [Tomek|po] [czytał|or] [ciekawą|pr] [książkę|do].",
           "[Moja|pr] [siostra|po] [pięknie|ok] [śpiewa|or].", "[Dzieci|po] [budują|or] [zamek|do] [z piasku|pr].", "[Stary|pr] [dąb|po] [rośnie|or] [w parku|ok].",
           "[Babcia|po] [upiekła|or] [ciasto|do] [z jabłkami|pr].", "[Kasia|po] [szybko|ok] [napisała|or] [list|do].", "[Wesoły|pr] [pies|po] [goni|or] [piłkę|do].",
           "[Rano|ok] [nasz|pr] [tata|po] [myje|or] [samochód|do].", "[Uczniowie|po] [słuchają|or] [nauczycielki|do] [w skupieniu|ok].", "[Zielona|pr] [żaba|po] [skacze|or] [do stawu|ok].",
           "[Ola|po] [podlewa|or] [kwiaty|do] [codziennie|ok].", "[Brat|po] [zjadł|or] [całą|pr] [pizzę|do].", "[Z zimna|ok] [ptaki|po] [chowają się|or].",
           "[Kot|po] [mojej|pr] [babci|pr] [śpi|or] [na kanapie|ok].", "[Janek|po] [pojechał|or] [do sklepu|ok] [po chleb|ok].", "[Długi|pr] [pociąg|po] [wjechał|or] [na stację|ok]."]
PARTS_LAB = {"po": "podmiot", "or": "orzeczenie", "do": "dopełnienie", "pr": "przydawka", "ok": "okolicznik"}
OKOL = [("w lesie", "okolicznik miejsca"), ("na stole", "okolicznik miejsca"), ("do szkoły", "okolicznik miejsca"), ("tutaj", "okolicznik miejsca"),
        ("wczoraj", "okolicznik czasu"), ("rano", "okolicznik czasu"), ("w poniedziałek", "okolicznik czasu"), ("po obiedzie", "okolicznik czasu"),
        ("szybko", "okolicznik sposobu"), ("z uśmiechem", "okolicznik sposobu"), ("cicho", "okolicznik sposobu"), ("pieszo", "okolicznik sposobu"),
        ("z zimna", "okolicznik przyczyny"), ("ze strachu", "okolicznik przyczyny"), ("z powodu deszczu", "okolicznik przyczyny"), ("przez chorobę", "okolicznik przyczyny"),
        ("po chleb", "okolicznik celu"), ("na zakupy", "okolicznik celu"), ("w celu nauki", "okolicznik celu"), ("na spacer", "okolicznik celu")]
PART_DEF = [("podmiot", "kto? co?"), ("orzeczenie", "co robi? co się z nim dzieje?"), ("dopełnienie", "pytania przypadków zależnych: kogo? czego? komu? co? czym? o czym?"),
            ("przydawka", "jaki? który? czyj? ile?"), ("okolicznik", "gdzie? kiedy? jak? dlaczego? po co?")]

SIMPLE_C = {"zdania pojedyncze": ["Kot śpi na kanapie.", "Rano poszliśmy do szkoły.", "Mama piecze pyszne ciasto.", "W parku rosną stare dęby.",
                                  "Tomek czyta ciekawą książkę.", "Po lekcjach gramy w piłkę.", "Babcia mieszka nad jeziorem.", "Wczoraj padał deszcz."],
            "zdania złożone": ["Kot śpi, a pies szczeka.", "Mama piecze ciasto i śpiewa.", "Zostałem w domu, bo padał deszcz.", "Wiem, że jutro jest test.",
                               "Pójdę na spacer, jeśli przestanie padać.", "Kasia czyta, a Tomek rysuje.", "Lubię lato, ale wolę zimę.", "Jestem zmęczony, więc idę spać."]}
CONJ = [("i", "zdanie współrzędnie złożone łączne"), ("oraz", "zdanie współrzędnie złożone łączne"), ("a także", "zdanie współrzędnie złożone łączne"),
        ("ale", "zdanie współrzędnie złożone przeciwstawne"), ("lecz", "zdanie współrzędnie złożone przeciwstawne"), ("jednak", "zdanie współrzędnie złożone przeciwstawne"),
        ("lub", "zdanie współrzędnie złożone rozłączne"), ("albo", "zdanie współrzędnie złożone rozłączne"), ("czy", "zdanie współrzędnie złożone rozłączne"),
        ("więc", "zdanie współrzędnie złożone wynikowe"), ("dlatego", "zdanie współrzędnie złożone wynikowe"), ("zatem", "zdanie współrzędnie złożone wynikowe"),
        ("bo", "zdanie podrzędnie złożone"), ("że", "zdanie podrzędnie złożone"), ("ponieważ", "zdanie podrzędnie złożone"), ("jeśli", "zdanie podrzędnie złożone"), ("który", "zdanie podrzędnie złożone")]
COORD = {"współrzędnie złożone": ["Kasia czyta, a Tomek rysuje.", "Pada deszcz i wieje wiatr.", "Lubię lato, ale wolę zimę.", "Pójdziemy do kina albo zostaniemy w domu.",
                                  "Byłem głodny, więc zjadłem kanapkę.", "Słońce zaszło i zrobiło się zimno.", "Chciałem pomóc, lecz nie zdążyłem."],
         "podrzędnie złożone": ["Zostałem w domu, bo padał deszcz.", "Wiem, że jutro jest test.", "Pójdę na spacer, jeśli przestanie padać.", "To jest kot, który mieszka u babci.",
                                "Kiedy wrócisz, zjemy obiad.", "Nie wyszedłem, ponieważ byłem chory.", "Powiedz mi, gdzie mieszkasz."]}

ACT = [("Kot złapał mysz.", "Mysz została złapana przez kota."), ("Mama upiekła ciasto.", "Ciasto zostało upieczone przez mamę."),
       ("Tomek napisał list.", "List został napisany przez Tomka."), ("Uczniowie posprzątali klasę.", "Klasa została posprzątana przez uczniów."),
       ("Tata naprawił rower.", "Rower został naprawiony przez tatę."), ("Pies zjadł kiełbasę.", "Kiełbasa została zjedzona przez psa."),
       ("Babcia zrobiła sweter.", "Sweter został zrobiony przez babcię."), ("Ola namalowała obraz.", "Obraz został namalowany przez Olę."),
       ("Policjant zatrzymał złodzieja.", "Złodziej został zatrzymany przez policjanta."), ("Lekarz zbadał pacjenta.", "Pacjent został zbadany przez lekarza."),
       ("Dzieci zbudowały bałwana.", "Bałwan został zbudowany przez dzieci."), ("Nauczyciel sprawdził klasówki.", "Klasówki zostały sprawdzone przez nauczyciela."),
       ("Wiatr przewrócił drzewo.", "Drzewo zostało przewrócone przez wiatr."), ("Kasia przeczytała książkę.", "Książka została przeczytana przez Kasię.")]
VOICE = {"strona czynna": [a for a, _ in ACT], "strona bierna": [b for _, b in ACT]}

MOOD = {"tryb oznajmujący": ["czytam", "pisałeś", "zrobimy", "biegnie", "śpiewali", "będę grać", "rysuje", "spał"],
        "tryb przypuszczający": ["czytałbym", "pisałabyś", "zrobilibyśmy", "biegłby", "śpiewaliby", "grałabym", "rysowałby", "spałbyś"],
        "tryb rozkazujący": ["czytaj", "pisz", "zróbmy", "biegnij", "śpiewajcie", "niech gra", "rysuj", "śpij"]}
IMPER = [("czytać", "czytaj"), ("pisać", "pisz"), ("robić", "rób"), ("iść", "idź"), ("jeść", "jedz"), ("pomagać", "pomagaj"), ("spać", "śpij"),
         ("mówić", "mów"), ("biec", "biegnij"), ("wziąć", "weź"), ("pić", "pij"), ("myć", "myj"), ("siedzieć", "siedź"), ("patrzeć", "patrz"), ("być", "bądź")]
BY = [("Chciałbym pojechać nad morze.", ["Chciał bym pojechać nad morze."], "Cząstkę -by piszemy z czasownikiem razem."),
      ("Gdybym miał czas, pomógłbym ci.", ["Gdy bym miał czas, pomógł bym ci."], "Gdyby i -by przy czasowniku piszemy razem."),
      ("Zrobilibyśmy to jutro.", ["Zrobili byśmy to jutro."], "Końcówkę -byśmy piszemy z czasownikiem razem."),
      ("Przeczytałabyś tę książkę?", ["Przeczytała byś tę książkę?"], "Cząstkę -byś piszemy z czasownikiem razem."),
      ("Mama chce, żebym posprzątał.", ["Mama chce, że bym posprzątał."], "Spójnik żeby piszemy razem."),
      ("Poszedłbym na spacer.", ["Poszedł bym na spacer."], "Cząstkę -bym piszemy z czasownikiem razem."),
      ("Zjedlibyście obiad?", ["Zjedli byście obiad?"], "Cząstkę -byście piszemy z czasownikiem razem."),
      ("Byłoby miło, gdybyś przyszła.", ["Było by miło, gdy byś przyszła."], "Cząstkę -by piszemy z czasownikiem i spójnikiem razem."),
      ("Wolałabym zostać w domu.", ["Wolała bym zostać w domu."], "Cząstkę -bym piszemy z czasownikiem razem."),
      ("Kupiłbyś mi lody?", ["Kupił byś mi lody?"], "Cząstkę -byś piszemy z czasownikiem razem."),
      ("Pomógłbyś mi?", ["Pomógł byś mi?"], "Cząstkę -byś piszemy z czasownikiem razem."),
      ("Chcielibyśmy pojechać na wycieczkę.", ["Chcieli byśmy pojechać na wycieczkę."], "Końcówkę -byśmy piszemy z czasownikiem razem."),
      ("Nauczyłabym się grać na gitarze.", ["Nauczyła bym się grać na gitarze."], "Cząstkę -bym piszemy z czasownikiem razem."),
      ("Posprzątalibyście pokój?", ["Posprzątali byście pokój?"], "Cząstkę -byście piszemy z czasownikiem razem."),
      ("Przyszedłby jutro, gdyby mógł.", ["Przyszedł by jutro, gdy by mógł."], "Cząstkę -by piszemy z czasownikiem i spójnikiem razem."),
      ("Tata prosi, abyśmy byli cicho.", ["Tata prosi, a byśmy byli cicho."], "Spójnik abyśmy piszemy razem."),
      ("Zagrałbyś ze mną w szachy?", ["Zagrał byś ze mną w szachy?"], "Cząstkę -byś piszemy z czasownikiem razem.")]

NIE = [("nie lubię", "nielubię", "z czasownikami piszemy osobno"), ("nie wiem", "niewiem", "z czasownikami piszemy osobno"), ("nie biegnij", "niebiegnij", "z czasownikami piszemy osobno"),
       ("niewysoki", "nie wysoki", "z przymiotnikami piszemy razem"), ("niemiły", "nie miły", "z przymiotnikami piszemy razem"),
       ("nieciekawy", "nie ciekawy", "z przymiotnikami piszemy razem"), ("niewyższy", "nie wyższy", "z przymiotnikami także w stopniu wyższym piszemy razem (zasada od 2026 roku)"),
       ("nielepszy", "nie lepszy", "z przymiotnikami także w stopniu wyższym piszemy razem (zasada od 2026 roku)"), ("nienajgorszy", "nie najgorszy", "z przymiotnikami także w stopniu najwyższym piszemy razem (zasada od 2026 roku)"),
       ("nieprawda", "nie prawda", "z rzeczownikami piszemy razem"), ("nieszczęście", "nie szczęście", "z rzeczownikami piszemy razem"), ("nieporządek", "nie porządek", "z rzeczownikami piszemy razem"),
       ("niełatwo", "nie łatwo", "z przysłówkami od przymiotników piszemy razem"), ("nieuważnie", "nie uważnie", "z przysłówkami od przymiotników piszemy razem"),
       ("nielepiej", "nie lepiej", "z przysłówkami od przymiotników także w stopniu wyższym piszemy razem (zasada od 2026 roku)"), ("nie dwa", "niedwa", "z liczebnikami piszemy osobno"),
       ("nie ja", "nieja", "z zaimkami piszemy osobno"), ("nie tu", "nietu", "z przysłówkami niepochodzącymi od przymiotników piszemy osobno"),
       ("nie zawsze", "niezawsze", "z przysłówkami niepochodzącymi od przymiotników piszemy osobno"), ("nienawidzić", "nie nawidzić", "to wyjątek – piszemy razem"),
       ("niedowidzieć", "nie dowidzieć", "czasowniki z przedrostkiem niedo- piszemy razem"), ("nieczytany", "nie czytany", "z imiesłowami przymiotnikowymi piszemy razem"),
       ("nie czytając", "nieczytając", "z imiesłowami przysłówkowymi piszemy osobno"), ("nie tylko", "nietylko", "z partykułami piszemy osobno"),
       ("nie ma", "nie_ma", "z czasownikami piszemy osobno")]
NIE = NIE[:-1]


def nie_q(R):
    i = R.randrange(len(NIE))
    g, b_, why = NIE[i]
    others = [x[1] for j, x in enumerate(NIE) if j != i]
    return it("Który zapis jest poprawny?", g, [b_] + R.sample(others, 2), "Poprawnie: %s – %s." % (g, why))


def nie_wrong(R):
    i = R.randrange(len(NIE))
    g, b_, why = NIE[i]
    others = [x[0] for j, x in enumerate(NIE) if j != i]
    return it("Który zapis jest błędny?", b_, R.sample(others, 3), "Poprawnie: %s – %s." % (g, why))


NIE_RULE = {"piszemy razem": ["nie + miły", "nie + prawda", "nie + łatwo", "nie + szczęście", "nie + wysoki", "nie + uważnie", "nie + nawidzić", "nie + czytany", "nie + lepszy"],
            "piszemy osobno": ["nie + lubię", "nie + pięć", "nie + dwa", "nie + ja", "nie + zawsze", "nie + czytając", "nie + wiem", "nie + tylko"]}


def K6():
    return [
        I("J", "czesci-zdania", "Części zdania: dopełnienie, przydawka, okolicznik", "Części zdania",
          "Rozpoznaje w zdaniu podmiot, orzeczenie, dopełnienie, przydawkę i okolicznik; określa rodzaje okoliczników.",
          "części zdania, pytania do części zdania, rodzaje okoliczników",
          "Przydawka – jaki?, okolicznik – gdzie? kiedy? jak?", "Przydawka określa rzeczownik, a dopełnienie i okolicznik – czasownik.",
          ["Dopełnienie określa czasownik i odpowiada na pytania przypadków zależnych: kogo? czego? komu? co? czym? Pije (co?) mleko.",
           "Przydawka określa rzeczownik: jaki? który? czyj? ile? – (jaki?) mały kot.",
           "Okolicznik określa czasownik i mówi o okolicznościach: gdzie? kiedy? jak? dlaczego? po co? – pije (gdzie?) w kuchni."],
          [("Jaka to część zdania: czerwone (Mama kupiła czerwone jabłka)?", ["Jakie jabłka?", "Określa rzeczownik."], "przydawka"),
           ("Jaki to okolicznik: z zimna (Z zimna ptaki chowają się)?", ["Dlaczego się chowają?"], "okolicznik przyczyny")],
          [("w kuchni – dopełnienie", "w kuchni – okolicznik miejsca"), ("czerwone – okolicznik", "czerwone – przydawka")],
          [("Jak odróżnić dopełnienie od okolicznika?", "Do dopełnienia zadajemy pytania przypadków (co? czym?), a do okolicznika – gdzie? kiedy? jak?"), ("Co określa przydawka?", "Rzeczownik.")],
          lambda K: S5(K, [("Czym jest podkreślony fragment?", [(K.F(G.mark_name, PARTS_S, PARTS_LAB, "Czym jest podkreślony fragment zdania?<br>%s"), 20)]),
                           ("Rodzaje okoliczników", OKOL, "Jaki to okolicznik: „{k}”?", "Który wyraz to {v}?", dict(fe="„{k}” – {v}", match=False)),
                           ("Pytania do części zdania", PART_DEF, "Na jakie pytania odpowiada {k}?", "Która część zdania odpowiada na pytania: {v}?", dict(fe="{k} – {v}"))],
                       ["Przydawka określa rzeczownik.", "Dopełnienie określa czasownik.", "W kuchni to okolicznik miejsca.", "Wczoraj to okolicznik czasu.",
                        "Z zimna to okolicznik przyczyny.", "Okolicznik odpowiada na pytania gdzie? kiedy? jak?"],
                       [("Przydawka określa czasownik.", "Przydawka określa rzeczownik."), ("W lesie to okolicznik czasu.", "To okolicznik miejsca."),
                        ("Dopełnienie odpowiada na pytanie jaki?", "Na to pytanie odpowiada przydawka."), ("Szybko to przydawka.", "To okolicznik sposobu."),
                        ("Po chleb to okolicznik przyczyny.", "To okolicznik celu."), ("Okolicznik odpowiada na pytania kto? co?", "Na te pytania odpowiada podmiot.")],
                       "częściach zdania")),
        I("J", "zdanie-pojedyncze-i-zlozone", "Zdanie pojedyncze i złożone", "Zdanie złożone",
          "Odróżnia zdanie pojedyncze od złożonego; rozpoznaje zdania współrzędnie i podrzędnie złożone oraz rodzaje zdań współrzędnych.",
          "zdanie pojedyncze i złożone, współrzędnie i podrzędnie złożone, spójniki",
          "Ile orzeczeń, tyle zdań składowych.", "Zdanie złożone ma co najmniej dwa orzeczenia. Spójnik pomaga określić jego rodzaj.",
          ["Zdanie pojedyncze ma jedno orzeczenie: Kot śpi. Zdanie złożone ma co najmniej dwa: Kot śpi, a pies szczeka.",
           "W zdaniu współrzędnie złożonym zdania są równorzędne. Rodzaje: łączne (i, oraz), przeciwstawne (ale, lecz), rozłączne (lub, albo), wynikowe (więc, dlatego).",
           "W zdaniu podrzędnie złożonym jedno zdanie zależy od drugiego. Spójniki: bo, że, ponieważ, jeśli, który, kiedy."],
          [("Jakie to zdanie: Byłem głodny, więc zjadłem kanapkę.", ["Dwa orzeczenia: byłem głodny, zjadłem.", "Spójnik więc – wynik."], "współrzędnie złożone wynikowe"),
           ("Jakie to zdanie: Wiem, że jutro jest test.", ["Drugie zdanie odpowiada na pytanie: wiem (co?)."], "podrzędnie złożone")],
          [("Mama piecze ciasto i śpiewa – pojedyncze", "Mama piecze ciasto i śpiewa – złożone"), ("ale – zdanie łączne", "ale – zdanie przeciwstawne")],
          [("Jak policzyć zdania składowe?", "Policz orzeczenia – ile orzeczeń, tyle zdań składowych."), ("Czy przed spójnikiem i stawiamy przecinek?", "Zwykle nie, bo i łączy zdania równorzędne.")],
          lambda K: S5(K, [("Pojedyncze czy złożone?", SIMPLE_C, "Które zdanie należy do grupy: {g}?", "Które zdanie NIE należy do grupy: {g}?"),
                           ("Spójnik i rodzaj zdania", CONJ, "Jakie zdanie tworzy spójnik „{k}”?", None, dict(fe="„{k}” – {v}")),
                           ("Współrzędne czy podrzędne?", COORD, "Które zdanie jest {g}?", "Które zdanie NIE jest {g}?")],
                       ["Zdanie złożone ma co najmniej dwa orzeczenia.", "Spójnik ale tworzy zdanie przeciwstawne.", "Spójnik więc tworzy zdanie wynikowe.",
                        "Zdanie Wiem, że jutro jest test. jest podrzędnie złożone.", "Spójnik lub tworzy zdanie rozłączne.", "Zdanie pojedyncze ma jedno orzeczenie."],
                       [("Zdanie złożone ma jedno orzeczenie.", "Ma co najmniej dwa."), ("Spójnik i tworzy zdanie przeciwstawne.", "Tworzy zdanie łączne."),
                        ("Spójnik bo tworzy zdanie współrzędne.", "Bo tworzy zdanie podrzędnie złożone."), ("Kot śpi na kanapie. to zdanie złożone.", "To zdanie pojedyncze."),
                        ("Spójnik albo tworzy zdanie wynikowe.", "Albo tworzy zdanie rozłączne."), ("Zdania współrzędne zależą od siebie.", "Są równorzędne; zależność jest w zdaniu podrzędnym.")],
                       "zdaniach złożonych")),
        I("J", "strona-czynna-i-bierna", "Strona czynna i bierna czasownika", "Strona czynna i bierna",
          "Rozpoznaje stronę czynną i bierną czasownika i przekształca zdania.",
          "strona czynna i bierna, przekształcanie zdań",
          "Kot złapał mysz – strona czynna.", "Mysz została złapana przez kota – strona bierna.",
          ["W stronie czynnej podmiot wykonuje czynność: Kot złapał mysz.",
           "W stronie biernej podmiot doznaje czynności: Mysz została złapana przez kota.",
           "Stronę bierną tworzymy z czasownika być lub zostać i imiesłowu: został napisany, jest czytana."],
          [("Zamień na stronę bierną: Mama upiekła ciasto.", ["Co upiekła? Ciasto – to nowy podmiot.", "Ciasto zostało upieczone przez mamę."], "Ciasto zostało upieczone przez mamę."),
           ("Jaka to strona: List został napisany przez Tomka.", ["Podmiot (list) doznaje czynności."], "strona bierna")],
          [("Mysz złapała kota przez.", "Mysz została złapana przez kota."), ("Ciasto upiekło mamę.", "Ciasto zostało upieczone przez mamę.")],
          [("Kiedy używamy strony biernej?", "Gdy ważniejsze jest to, co się stało, niż kto to zrobił: Szkoła została zbudowana w 1990 roku."), ("Czy każdy czasownik ma stronę bierną?", "Nie, tylko czasowniki przechodnie, np. pisać list, budować dom.")],
          lambda K: S5(K, [("Z czynnej na bierną", ACT, "Jak brzmi to zdanie w stronie biernej: „{k}”?", "Jak brzmi to zdanie w stronie czynnej: „{v}”?", dict(fe="Strona czynna: „{k}” – strona bierna: „{v}”", match=False)),
                           ("Czynna czy bierna?", VOICE, "Które zdanie należy do grupy: {g}?", "Które zdanie NIE należy do grupy: {g}?"),
                           ("Pytania mieszane o stronie", [(K.P(ACT, "Jak brzmi to zdanie w stronie biernej: „{k}”?", None, fe="Strona bierna: „{v}”", match=True), 20)])],
                       ["Kot złapał mysz to zdanie w stronie czynnej.", "W stronie biernej podmiot doznaje czynności.", "Stronę bierną tworzymy z czasownikiem być lub zostać.",
                        "List został napisany to strona bierna.", "W stronie czynnej podmiot wykonuje czynność.", "Nie każdy czasownik ma stronę bierną."],
                       [("Kot złapał mysz to strona bierna.", "To strona czynna."), ("W stronie biernej podmiot wykonuje czynność.", "Podmiot doznaje czynności."),
                        ("Każdy czasownik ma stronę bierną.", "Tylko czasowniki przechodnie."), ("Mysz została złapana to strona czynna.", "To strona bierna."),
                        ("Stronę bierną tworzymy z czasownikiem mieć.", "Tworzymy ją z być lub zostać."), ("W stronie biernej nie ma imiesłowu.", "Strona bierna zawiera imiesłów: złapana.")],
                       "stronie czynnej i biernej")),
        I("J", "tryby-czasownika", "Tryb oznajmujący, przypuszczający i rozkazujący", "Tryby czasownika",
          "Rozpoznaje tryby czasownika, tworzy formy trybu rozkazującego i przypuszczającego; pisze poprawnie cząstkę -by.",
          "tryb oznajmujący, przypuszczający, rozkazujący, pisownia -by",
          "Czytam, czytałbym, czytaj – trzy tryby czasownika.", "Cząstkę -by piszemy z czasownikiem razem: zrobiłbym.",
          ["Tryb oznajmujący mówi o tym, co jest, było lub będzie: czytam, czytałem, będę czytać.",
           "Tryb przypuszczający mówi o tym, co mogłoby się zdarzyć: czytałbym. Cząstkę -by piszemy z czasownikiem razem.",
           "Tryb rozkazujący wyraża polecenie lub prośbę: czytaj, czytajmy, niech czyta."],
          [("W jakim trybie jest czasownik pisałabyś?", ["Ma cząstkę -by."], "tryb przypuszczający"),
           ("Jak brzmi tryb rozkazujący od czasownika iść?", ["Polecenie: idź!"], "idź")],
          [("Chciał bym", "Chciałbym"), ("Gdy bym", "Gdybym")],
          [("Jak piszemy -by w trybie przypuszczającym?", "Razem z czasownikiem: zrobiłbym, zrobilibyśmy."), ("Czy niech czyta to tryb rozkazujący?", "Tak, tak tworzymy tryb rozkazujący w 3. osobie.")],
          lambda K: S5(K, [("Jaki to tryb?", MOOD, "Który czasownik należy do grupy: {g}?", "Który czasownik NIE należy do grupy: {g}?"),
                           ("Tryb rozkazujący", IMPER, "Jak brzmi tryb rozkazujący (ty) od czasownika „{k}”?", "Od jakiego czasownika pochodzi polecenie „{v}”?", dict(fe="„{k}” – „{v}”!")),
                           ("Pisownia -by", [(K.F(G.sent_right, BY), 10), (K.F(G.sent_wrong, BY), 10)])],
                       ["Czytałbym to tryb przypuszczający.", "Czytaj to tryb rozkazujący.", "Czytam to tryb oznajmujący.", "Cząstkę -by piszemy z czasownikiem razem.",
                        "Tryb rozkazujący wyraża polecenie.", "Niech czyta to tryb rozkazujący."],
                       [("Czytaj to tryb oznajmujący.", "To tryb rozkazujący."), ("Cząstkę -by piszemy z czasownikiem osobno.", "Piszemy ją razem: czytałbym."),
                        ("Czytałbym to tryb rozkazujący.", "To tryb przypuszczający."), ("Tryb przypuszczający wyraża polecenie.", "Polecenie wyraża tryb rozkazujący."),
                        ("Tryb rozkazujący od iść to idzie.", "Poprawnie: idź."), ("Gdyby piszemy osobno: gdy by.", "Gdyby piszemy razem.")],
                       "trybach czasownika")),
        I("J", "pisownia-nie", "Pisownia nie z różnymi częściami mowy", "Pisownia nie",
          "Pisze poprawnie nie z czasownikami, rzeczownikami, przymiotnikami, przysłówkami, liczebnikami i zaimkami.",
          "nie razem i osobno, wyjątki, stopnie przymiotnika",
          "Nie z czasownikami – osobno, z przymiotnikami – razem.", "Od 2026 roku razem piszemy też stopień wyższy i najwyższy: nielepszy, nienajgorszy.",
          ["Nie z czasownikami piszemy osobno: nie lubię, nie wiem. Wyjątki: nienawidzić, niedowidzieć.",
           "Nie z rzeczownikami, przymiotnikami i przysłówkami od przymiotników piszemy razem: nieprawda, niemiły, niełatwo.",
           "Od 1 stycznia 2026 roku dotyczy to także stopnia wyższego i najwyższego: nielepszy, nienajgorszy, nielepiej. Wcześniej pisano je osobno.",
           "Nie z liczebnikami, zaimkami i imiesłowami przysłówkowymi piszemy osobno: nie dwa, nie ja, nie czytając."],
          [("Jak napisać: (nie)wysoki?", ["Przymiotnik."], "niewysoki"),
           ("Jak napisać: (nie)lepszy?", ["Przymiotnik w stopniu wyższym.", "Od 2026 roku piszemy razem."], "nielepszy")],
          [("nielubię", "nie lubię"), ("nie prawda", "nieprawda")],
          [("Jak piszemy nie z czasownikami?", "Osobno, poza wyjątkami: nienawidzić, niedowidzieć, niedosłyszeć."), ("Czy na egzaminie ósmoklasisty można jeszcze pisać po staremu?", "Tak. W latach 2026–2030 CKE uznaje obie pisownie, starą i nową. Od 2031 roku tylko nową."), ("Jak piszemy nie z przymiotnikiem w stopniu wyższym?", "Od 1 stycznia 2026 roku razem: nielepszy, niewyższy. W starszych książkach zobaczysz jeszcze pisownię osobną.")],
          lambda K: S5(K, [("Który zapis jest poprawny?", [(K.F(nie_q), 20)]),
                           ("Który zapis jest błędny?", [(K.F(nie_wrong), 20)]),
                           ("Razem czy osobno?", NIE_RULE, "Które połączenie {g}?", "Które połączenie NIE należy do grupy: {g}?")],
                       ["Nie z czasownikami piszemy osobno.", "Nieprawda piszemy razem.", "Nielepszy piszemy razem.", "Nienawidzić piszemy razem.",
                        "Nie z liczebnikami piszemy osobno.", "Niemiły piszemy razem."],
                       [("Nie z czasownikami piszemy razem.", "Piszemy osobno: nie lubię."), ("Nie prawda piszemy osobno.", "Piszemy razem: nieprawda."),
                        ("Nie z przymiotnikami w stopniu najwyższym piszemy osobno.", "Od 2026 roku piszemy razem: nienajgorszy."), ("Nie nawidzić piszemy osobno.", "To wyjątek: nienawidzić."),
                        ("Nie z zaimkami piszemy razem.", "Piszemy osobno: nie ja."), ("Nie miły piszemy osobno.", "Piszemy razem: niemiły.")],
                       "pisowni nie")),
    ]
