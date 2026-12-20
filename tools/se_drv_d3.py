# -*- coding: utf-8 -*-
"""Körkortsteori B, del 3: körkort och prövotid, alkohol, droger, mobil och trötthet, vinter, mörker och vilt,
bilen, barn och olyckor (drv.py se foraren-och-sakerhet)."""
import drv
from se_drv_d1 import ctx, pick3, GEN, WX, stop_dist, num
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("se", *a, **k)


GEN2 = [g for g in GEN if "övningskör" not in g] + ["Du kör till en födelsedagsfest.", "Du kör hem från träningen.", "Du kör din mormor till affären.", "Du kör dina föräldrars bil.",
              "Du kör till ditt extrajobb."]


def d(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "") if isinstance(x, float) else str(x)


# ================================================================ körkort och prövotid
K_QA = [
    ("Från vilken ålder får du övningsköra personbil privat?", "16 år", ["15 år", "17 år", "18 år"],
     "Du får övningsköra från 16 års ålder. Då behöver du ett körkortstillstånd och en godkänd handledare."),
    ("Från vilken ålder kan du ta körkort B?", "18 år", ["17 år", "16 år", "20 år"],
     "Körkort B får du tidigast när du har fyllt 18 år."),
    ("Hur gammal måste en handledare vid privat övningskörning minst vara?", "24 år", ["18 år", "21 år", "30 år"],
     "En handledare ska vara minst 24 år och ha haft körkort för behörigheten i minst fem av de senaste tio åren."),
    ("Hur länge måste en handledare ha haft körkort B?", "Minst fem av de senaste tio åren", ["Minst ett år", "Minst tre år i följd", "Minst tio år"],
     "Handledaren ska ha haft körkort B i minst fem år under de senaste tio åren."),
    ("Vad måste både eleven och handledaren gå innan privat övningskörning?", "En introduktionsutbildning", ["En kurs i första hjälpen", "En halkbana", "Ett kunskapsprov"],
     "Både den som ska övningsköra och handledaren ska ha gått en introduktionsutbildning hos en trafikskola eller utbildare."),
    ("Vad handlar riskutbildningens första del om?", "Alkohol, droger, trötthet och riskfyllda beteenden", ["Halka och väglag", "Motorns delar", "Parkering"],
     "Del 1 handlar om alkohol, droger, trötthet och andra risker. Del 2 sker på en halkbana och handlar om körning i halt väglag."),
    ("Hur många frågor räknas på kunskapsprovet för körkort B?", "65 av 70", ["70 av 70", "50 av 70", "60 av 65"],
     "Kunskapsprovet har 70 frågor. 65 räknas och 5 är provfrågor som Trafikverket testar."),
    ("Hur många rätt behöver du för att klara kunskapsprovet?", "Minst 52", ["Minst 45", "Minst 60", "Minst 65"],
     "Du behöver minst 52 rätt av de 65 frågor som räknas."),
    ("Hur länge varar prövotiden efter att du tagit körkort?", "Två år", ["Ett år", "Fem år", "Sex månader"],
     "De första två åren med körkort är prövotid."),
    ("Vad händer om körkortet återkallas under prövotiden?", "Du måste ansöka om nytt körkortstillstånd och göra om både kunskapsprov och körprov",
     ["Du får en varning", "Du får bara högre böter", "Du måste övningsköra ett år extra"],
     "Återkallas körkortet under prövotiden måste du ta ett nytt körkortstillstånd och göra om både kunskapsprovet och körprovet."),
    ("Hur lång tid får det gå mellan godkänt kunskapsprov och godkänt körprov?", "Högst två månader", ["Högst två veckor", "Högst ett år", "Hur lång tid som helst"],
     "Båda proven måste vara godkända inom två månader. Annars måste du göra om det prov du klarade först."),
    ("Vilken försäkring måste en bil i trafik ha?", "Trafikförsäkring", ["Helförsäkring", "Reseförsäkring", "Hemförsäkring"],
     "Alla bilar i trafik måste ha trafikförsäkring. Den betalar skador på människor och på andras egendom."),
    ("Hur länge gäller ett körkortstillstånd?", "Fem år", ["Ett år", "Två år", "Tio år"],
     "Körkortstillståndet gäller i fem år. Det behövs både för övningskörning och för att göra proven."),
]
K_TF = [
    "privat övningskörning med bil får du göra från [16|15|17|18] års ålder",
    "körkort B kan du ta från [18|17|16|20] års ålder",
    "en handledare ska vara minst [24|18|21|30] år",
    "en handledare ska ha haft körkort B i minst [fem|ett|två|tio] av de senaste tio åren",
    "riskutbildningens del 2 sker på en [halkbana|motorväg|parkering|skolgård]",
    "på kunskapsprovet räknas [65|70|50|60] av de 70 frågorna",
    "för att klara kunskapsprovet behöver du minst [52|45|60|65] rätt",
    "prövotiden efter körkortet är [två|ett|fem|tio] år",
    "kunskapsprovet och körprovet måste klaras inom [två månader|två veckor|ett år|fem år]",
    "en bil i trafik måste ha [trafikförsäkring|helförsäkring|reseförsäkring|hemförsäkring]",
    "ett körkortstillstånd gäller i [fem|ett|två|tio] år",
    ("både eleven och handledaren ska ha gått en introduktionsutbildning", "bara eleven behöver gå introduktionsutbildningen"),
    ("du ska ha med dig körkortet när du kör", "körkortet behöver du aldrig ha med dig"),
]


def supervisor(R, lv):
    age = R.choice([20, 22, 23, 24, 25, 30, 45, 62])
    yrs = R.choice([2, 3, 4, 5, 6, 8, 20])
    yrs = min(yrs, age - 18)
    intro = R.random() < 0.8
    ok = age >= 24 and yrs >= 5 and intro
    why = []
    if age < 24:
        why.append("handledaren är under 24 år")
    if yrs < 5:
        why.append("handledaren har haft körkort kortare tid än fem år")
    if not intro:
        why.append("handledaren inte har gått introduktionsutbildningen")
    a = "Ja, alla krav är uppfyllda" if ok else "Nej, eftersom " + why[0]
    w = ["Ja, alla krav är uppfyllda", "Nej, eftersom handledaren är under 24 år", "Nej, eftersom handledaren har haft körkort kortare tid än fem år",
         "Nej, eftersom handledaren inte har gått introduktionsutbildningen", "Nej, eftersom handledaren måste vara trafiklärare"]
    w = pick3(R, w, a)
    who = R.choice(["Din moster", "Din pappa", "Din granne", "Din storebror", "Din mamma", "Din farmor"])
    return item("%s är %d år, har haft körkort B i %d år och har %sgått introduktionsutbildningen. Kan hon eller han vara din handledare?"
                % (who, age, yrs, "" if intro else "inte "), a, w,
                "En handledare ska vara minst 24 år, ha haft körkort B i minst fem av de senaste tio åren, ha gått introduktionsutbildningen och vara godkänd av Transportstyrelsen.")


def score(R, lv):
    right = R.choice(list(range(44, 66)))
    ok = right >= 52
    a = "Ja, minst 52 rätt behövs" if ok else "Nej, minst 52 rätt behövs"
    w = ["Ja, minst 52 rätt behövs", "Nej, minst 52 rätt behövs", "Ja, minst 45 rätt behövs", "Nej, alla 65 måste vara rätt"]
    w = [x for x in w if x != a]
    return item("På kunskapsprovet har du %d rätt av de 65 frågor som räknas. Har du klarat provet?" % right, a, w,
                "Gränsen är 52 rätt av 65. Med %d rätt har du %s." % (right, "klarat provet" if ok else "inte klarat det ännu"))


MONTHS = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober", "november", "december"]


def window(R, lv):
    m = R.randrange(12)
    day = R.choice([3, 10, 14, 20, 25])
    gap = R.choice([1, 2, 3, 4])
    ok = gap <= 2
    m2 = (m + gap) % 12
    day2 = day - 1 if gap == 2 else day
    a = "Ja, det är inom två månader" if ok else "Nej, det har gått mer än två månader"
    w = ["Ja, det är inom två månader", "Nej, det har gått mer än två månader", "Ja, proven gäller i fem år", "Nej, körprovet måste göras samma dag"]
    w = [x for x in w if x != a]
    return item("Du klarar kunskapsprovet den %d %s. Du har körprov den %d %s. Gäller ditt godkända kunskapsprov fortfarande?"
                % (day, MONTHS[m], day2, MONTHS[m2]), a, w,
                "Båda proven måste vara godkända inom två månader. %s" % ("Här ryms körprovet inom den tiden." if ok else "Här har det gått för lång tid, så du måste göra om kunskapsprovet."))


def probation(R, lv):
    got = R.choice([2019, 2020, 2021, 2022, 2023, 2024, 2025])
    gm = R.randrange(12)
    now = got + R.choice([0, 1, 2, 3, 4])
    nm = R.randrange(12)
    months = (now - got) * 12 + (nm - gm)
    if months < 0 or abs(months - 24) < 1:
        return None
    within = months < 24
    a = "Ja, prövotiden varar i två år" if within else "Nej, prövotiden är slut efter två år"
    w = ["Ja, prövotiden varar i två år", "Nej, prövotiden är slut efter två år", "Ja, prövotiden varar i fem år", "Nej, det finns ingen prövotid för bil"]
    w = [x for x in w if x != a]
    return item("Du tog körkort B i %s %d. Nu är det %s %d. Har du fortfarande prövotid?" % (MONTHS[gm], got, MONTHS[nm], now), a, w,
                "Prövotiden är två år från att du fick körkortet. Det har gått ungefär %d månader." % months)


INSP = [(1, "Nej, första kontrollbesiktningen ska göras senast 36 månader efter att bilen togs i trafik"),
        (2, "Nej, första kontrollbesiktningen ska göras senast 36 månader efter att bilen togs i trafik"),
        (3, "Ja, första kontrollbesiktningen ska göras senast 36 månader efter att bilen togs i trafik")]


def inspection(R, lv):
    yrs, a = R.choice(INSP)
    if R.random() < 0.5:
        w = [x for x in ["Ja, första kontrollbesiktningen ska göras senast 36 månader efter att bilen togs i trafik",
                         "Nej, första kontrollbesiktningen ska göras senast 36 månader efter att bilen togs i trafik",
                         "Ja, en ny bil ska besiktas varje år", "Nej, en ny bil ska aldrig besiktas"] if x != a]
        return item("Din bil togs i trafik för %d år sedan och har aldrig kontrollbesiktats. Är det dags för den första besiktningen nu?" % yrs, a, w,
                    "En ny personbil kontrollbesiktas första gången senast 36 månader efter att den togs i trafik, sedan efter 24 månader och därefter var 14:e månad.")
    k = R.randrange(3)
    q = ["När ska en ny personbil kontrollbesiktas första gången?", "Hur lång tid får gå mellan första och andra kontrollbesiktningen?",
         "Hur ofta ska en personbil kontrollbesiktas efter de två första besiktningarna?"][k]
    a = ["Senast 36 månader efter att den togs i trafik", "Högst 24 månader", "Senast var 14:e månad"][k]
    w = [x for x in ["Senast 36 månader efter att den togs i trafik", "Högst 24 månader", "Senast var 14:e månad", "Var femte år", "Bara när den ska säljas"] if x != a]
    R.shuffle(w)
    return item(q, a, w[:3], "En ny personbil besiktas första gången inom 36 månader, andra gången inom 24 månader och sedan var 14:e månad.")


# ================================================================ alkohol, droger, mobil och trötthet
A_QA = [
    ("Vilken alkoholgräns gäller för rattfylleri i Sverige?", "0,2 promille i blodet", ["0,5 promille", "0,8 promille", "1,0 promille"],
     "Gränsen för rattfylleri är 0,2 promille i blodet eller 0,10 milligram per liter utandningsluft."),
    ("Från vilken nivå räknas det som grovt rattfylleri?", "1,0 promille i blodet", ["0,5 promille", "0,2 promille", "2,0 promille"],
     "Grovt rattfylleri är minst 1,0 promille i blodet, eller om föraren tydligt kör på ett sätt som visar att han eller hon är påverkad."),
    ("Vilken gräns gäller för narkotika när du kör?", "Nollgräns: du får inte ha narkotika i blodet", ["0,2 promille", "Samma gräns som för alkohol", "Det finns ingen gräns"],
     "För narkotika gäller nollgräns. Undantag finns bara för läkemedel som du har fått utskrivet och tar enligt ordination."),
    ("Hur märks läkemedel som kan påverka din förmåga att köra?", "Med en röd varningstriangel på förpackningen", ["Med en grön cirkel", "Med ett blått kryss", "De märks inte alls"],
     "Läkemedel som kan påverka körförmågan har en röd varningstriangel på förpackningen. Läs bipacksedeln."),
    ("Hur mycket alkohol förbränner kroppen ungefär per timme?", "Ungefär 0,1 gram per kilo kroppsvikt", ["Ungefär 1 gram per kilo kroppsvikt", "Ett helt glas vin på 10 minuter", "Ingenting, alkoholen stannar kvar"],
     "En tumregel är att kroppen förbränner ungefär 0,1 gram alkohol per kilo kroppsvikt och timme. Kaffe, kall dusch eller mat gör det inte snabbare."),
    ("Får du hålla mobilen i handen medan du kör?", "Nej, det är förbjudet", ["Ja, om du kör långsamt", "Ja, när du står i kö", "Ja, om samtalet är kort"],
     "Det är förbjudet att hålla en mobiltelefon i handen när du kör. Böterna är 1 500 kronor."),
    ("Är det säkert att prata i mobil med handsfree?", "Det är tillåtet, men det distraherar ändå", ["Ja, det distraherar inte alls", "Nej, det är alltid förbjudet", "Ja, men bara på motorväg"],
     "Handsfree är tillåtet, men samtalet tar ändå uppmärksamhet. Undvik krävande samtal i svåra trafiksituationer."),
    ("Vad är det bästa sättet att bli av med trötthet bakom ratten?", "Att stanna på en säker plats och sova en stund", ["Att öppna fönstret", "Att höja volymen på radion", "Att dricka kaffe och köra vidare direkt"],
     "Det enda som hjälper mot trötthet är sömn. Öppna fönster och hög musik hjälper bara en kort stund."),
    ("Hur ofta bör du ta paus på en lång bilresa?", "Ungefär varannan timme", ["Var sjätte timme", "Var tionde minut", "Bara när du tankar"],
     "Ta en paus ungefär varannan timme, så att du håller dig pigg."),
    ("Vad händer med reaktionsförmågan när du har druckit alkohol?", "Den blir sämre, och du tar större risker", ["Den blir bättre", "Den påverkas inte", "Den blir bättre men synen sämre"],
     "Alkohol gör att du reagerar långsammare, ser sämre och tar större risker, redan vid låga halter."),
    ("Vad gäller dagen efter en fest där du druckit mycket?", "Du kan fortfarande ha alkohol i blodet och vara rattfull", ["Du är alltid nykter efter en natts sömn", "En dusch gör dig nykter", "Kaffe gör att du får köra"],
     "Alkohol förbränns långsamt. Efter mycket alkohol kan du fortfarande vara påverkad nästa morgon."),
]
A_TF = [
    "gränsen för rattfylleri är [0,2|0,5|0,8|1,0] promille i blodet",
    "grovt rattfylleri börjar vid [1,0|0,5|0,2|2,0] promille",
    "för narkotika gäller [nollgräns|0,2 promille|samma gräns som för alkohol|ingen gräns]",
    "läkemedel som kan påverka körförmågan har en [röd varningstriangel|grön cirkel|blå fyrkant|gul stjärna] på förpackningen",
    "kroppen förbränner ungefär [0,1|1|0,01|2] gram alkohol per kilo kroppsvikt och timme",
    "att hålla mobilen i handen när du kör är [förbjudet|tillåtet|tillåtet i kö|tillåtet vid rött ljus]",
    "böterna för att hålla mobilen i handen när du kör är [1 500|500|5 000|150] kronor",
    "på en lång resa bör du ta paus ungefär [varannan timme|var sjätte timme|var tionde minut|var tolfte timme]",
    "mot trötthet hjälper bara [sömn|kaffe|öppet fönster|hög musik]",
    ("alkohol och droger tillsammans är extra farligt", "alkohol och droger tar ut varandra"),
    ("du kan vara rattfull morgonen efter en fest", "efter en natts sömn är du alltid nykter"),
]


def burn(R, lv):
    kg = R.choice([50, 60, 70, 80, 90, 100])
    glasses = R.choice([1, 2, 3, 4, 5, 6])
    g = glasses * 12
    h = g / (0.1 * kg)
    hr = round(h * 2) / 2
    a = "Ungefär %s timmar" % d(float(hr))
    alts = {round(h) + 3, max(0.5, round(hr / 2 * 2) / 2 / 2), glasses * 1.0, hr * 2}
    w = ["Ungefär %s timmar" % d(float(x)) for x in sorted(alts) if abs(x - hr) > 0.4]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("Du väger %d kg och har druckit %d standardglas, alltså ungefär %d gram alkohol. Hur lång tid tar det ungefär innan kroppen har förbränt allt? "
                "Räkna med 0,1 gram per kilo kroppsvikt och timme." % (kg, glasses, g), a, w[:3],
                "Kroppen förbränner 0,1 × %d = %s gram i timmen. %d ÷ %s ≈ %s timmar." % (kg, d(float(0.1 * kg)), g, d(float(0.1 * kg)), d(float(hr))))


def limit(R, lv):
    prom = R.choice([0.05, 0.1, 0.15, 0.25, 0.3, 0.4, 0.5, 0.8, 1.0, 1.2])
    if prom < 0.2:
        a = "Det är under gränsen 0,2 promille, men alkoholen påverkar dig ändå"
    elif prom < 1.0:
        a = "Nej, det är rattfylleri"
    else:
        a = "Nej, det är grovt rattfylleri"
    w = [x for x in ["Det är under gränsen 0,2 promille, men alkoholen påverkar dig ändå",
                     "Nej, det är rattfylleri", "Nej, det är grovt rattfylleri", "Ja, gränsen är 0,5 promille"] if x != a]
    R.shuffle(w)
    p = ("%.2f" % prom).rstrip("0").rstrip(".").replace(".", ",")
    return item("Ett blodprov visar %s promille alkohol. Får du köra?" % p, a, w[:3],
                "Rattfylleri är minst 0,2 promille i blodet och grovt rattfylleri minst 1,0 promille. Även under gränsen påverkar alkoholen hur du kör.")


def breath(R, lv):
    mg = R.choice([0.05, 0.08, 0.10, 0.12, 0.2, 0.3, 0.45, 0.5, 0.6])
    if mg < 0.10:
        a = "Under gränsen för rattfylleri, men du kan ändå vara påverkad"
    elif mg < 0.50:
        a = "Rattfylleri"
    else:
        a = "Grovt rattfylleri"
    w = [x for x in ["Under gränsen för rattfylleri, men du kan ändå vara påverkad", "Rattfylleri", "Grovt rattfylleri", "Helt normalt, gränsen är 1 mg"] if x != a]
    p = ("%.2f" % mg).replace(".", ",")
    return item("Ett utandningsprov visar %s milligram alkohol per liter utandningsluft. Vad gäller?" % p, a, w,
                "Gränsen för rattfylleri är 0,10 mg/l utandningsluft (0,2 promille i blodet). Grovt rattfylleri är 0,50 mg/l eller mer (1,0 promille).")


def blind(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
    t = R.choice([1, 2, 3, 4])
    m = round(v / 3.6 * t)
    a = "Ungefär %d meter" % m
    w = ["Ungefär %d meter" % x for x in sorted({round(v / 3.6), m * 2, max(5, m // 2), m + 15, round(v * t / 10)}) if x != m]
    R.shuffle(w)
    return item("Du kör %d km/h och tittar på mobilen i %d sekund%s. Hur långt kör du utan att titta på vägen?" % (v, t, "" if t == 1 else "er"),
                a, w[:3], "%d km/h är ungefär %s meter per sekund (%d ÷ 3,6). Gånger %d blir det ungefär %d meter i blindo." % (v, d(round(v / 3.6, 1)), v, t, m))


def pauses(R, lv):
    hrs = R.choice([3, 4, 5, 6, 7, 8, 9, 10])
    n = max(1, -(-hrs // 2) - 1)
    a = "%d %s" % (n, "paus" if n == 1 else "pauser")
    w = ["%d %s" % (x, "paus" if x == 1 else "pauser") for x in sorted({0, n + 1, n + 2, hrs, max(1, n - 1)}) if x != n]
    R.shuffle(w)
    return item("Du kör %d timmar till sommarstugan och tar paus ungefär varannan timme. Hur många pauser tar du minst på vägen?" % hrs, a, w[:3],
                "En paus ungefär varannan timme: på %d timmars körning blir det minst %d." % (hrs, n))


PHONE = [("Du står still vid rött ljus och vill läsa ett meddelande.", "Låta bli, eftersom du inte får hålla mobilen i handen när du kör"),
         ("Navigatorn sitter i en hållare och du vill kolla vägen.", "Snabbt titta är tillåtet, men inte med mobilen i handen"),
         ("Du står i kö på motorvägen och mobilen ringer.", "Inte svara med mobilen i handen; använda handsfree eller ringa upp senare"),
         ("Du vill svara på ett viktigt meddelande.", "Först stanna på en säker plats"),
         ("Din passagerare vill visa något på sin mobil.", "Inte titta, utan hålla blicken på vägen")]


def phone(R, lv):
    sit, a = R.choice(PHONE)
    w = pick3(R, [x[1] for x in PHONE] + ["Skriva snabbt, det är tillåtet när du kör sakta", "Lägga mobilen i knät och skriva"], a)
    return item("%s Vad är rätt?" % sit, a, w, "Det är förbjudet att hålla mobilen i handen när du kör, även när du står still i trafiken.")


TIRED = [("Du gäspar hela tiden och ögonlocken känns tunga.", "Stanna på en säker plats och vila eller sova en stund"),
         ("Du har kört i tre timmar utan paus.", "Ta en paus"),
         ("Du har tagit ett läkemedel med röd varningstriangel.", "Inte köra och läsa bipacksedeln"),
         ("Du har druckit två öl och ska hem.", "Låta bilen stå och ta dig hem på ett annat sätt"),
         ("Du kommer inte ihåg de senaste kilometrarna.", "Stanna vid första säkra plats, eftersom du troligen är för trött")]


def tired(R, lv):
    sit, a = R.choice(TIRED)
    w = pick3(R, [x[1] for x in TIRED] + ["Öppna fönstret och köra vidare", "Höja volymen och köra vidare", "Dricka starkt kaffe och direkt köra vidare"], a)
    return item("%s Vad gör du?" % sit, a, w, "Att köra trött, påverkad eller distraherad är farligt. Stanna, vila eller låt bilen stå.")


def widmark(R, lv):
    kg = R.choice([55, 60, 70, 80, 90])
    glasses = R.choice([2, 3, 4, 5])
    g = glasses * 12
    prom = g / (kg * 0.7)
    p = round(prom, 1)
    if p == 0.2 or p < 0.1:
        return None
    a = "Ungefär %s promille" % d(float(p))
    w = ["Ungefär %s promille" % d(float(x)) for x in sorted({round(p / 2, 1), round(p * 2, 1), round(p + 0.3, 1), round(g / kg, 1)}) if abs(x - p) > 0.05 and x > 0]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("En person som väger %d kg dricker %d standardglas (12 gram alkohol vardera) på kort tid. Ungefär hur hög blir promillehalten? "
                "Använd tumregeln gram alkohol ÷ (kroppsvikt × 0,7)." % (kg, glasses), a, w[:3],
                "%d × 12 = %d gram. %d ÷ (%d × 0,7) ≈ %s promille, alltså %s gränsen 0,2 promille." % (glasses, g, g, kg, d(float(p)), "över" if p > 0.2 else "under"))


# ================================================================ vinter, mörker och vilt
W_QA = [
    ("När måste du ha vinterdäck på en personbil?", "Från 1 december till 31 mars när det är vinterväglag", ["Hela året", "Från 1 oktober till 30 april oavsett väglag", "Bara i Norrland"],
     "Under perioden 1 december–31 mars måste du ha vinterdäck när det är vinterväglag."),
    ("Vilket minsta mönsterdjup gäller för vinterdäck under vinterperioden?", "3 mm", ["1,6 mm", "5 mm", "1 mm"],
     "Vinterdäck ska ha minst 3 mm mönsterdjup. Sommardäck ska ha minst 1,6 mm."),
    ("Vilket minsta mönsterdjup gäller för sommardäck?", "1,6 mm", ["3 mm", "0,5 mm", "4 mm"],
     "Sommardäck ska ha minst 1,6 mm mönsterdjup, men mer djup ger bättre grepp på våt väg."),
    ("Under vilken period får du som regel använda dubbdäck?", "1 oktober–15 april", ["1 december–31 mars", "Hela året", "1 november–1 maj bara i städer"],
     "Dubbdäck får användas från 1 oktober till 15 april, och utanför den tiden om det är eller kan bli vinterväglag. Vissa gator har förbud mot dubbdäck."),
    ("Vilket ljus ska du använda när du kör i mörker?", "Halvljus, eller helljus om du inte bländar någon", ["Bara parkeringsljus", "Bara dimbakljus", "Inget ljus i tättbebyggt område"],
     "I mörker använder du halvljus. Helljus får du använda när du inte bländar andra."),
    ("När ska du blända av från helljus?", "När du möter eller kör nära bakom ett annat fordon", ["Bara i tättbebyggt område", "Aldrig, helljus är alltid bäst", "Bara när det regnar"],
     "Helljus bländar andra. Blända av när du möter trafik, kör nära bakom någon eller när gående och cyklister kan bländas."),
    ("När får du använda dimbakljus?", "Bara när sikten är kraftigt nedsatt av dimma eller snöfall", ["Alltid när det är mörkt", "När det regnar lite", "När du har släp"],
     "Dimbakljuset är mycket starkt och bländar den som kör bakom dig. Använd det bara när sikten är kraftigt nedsatt."),
    ("Var kan det vara halt även när resten av vägen är torr?", "På broar och i skuggiga partier", ["På raka sträckor i solen", "I tunnlar på sommaren", "På nyasfalterad väg i värme"],
     "Broar kyls ner snabbare än marken och skuggiga partier tinar senare. Där kan det vara halt även om resten av vägen är torr."),
    ("Vilka djur måste du anmäla till polisen om du har kört på dem?", "Till exempel älg, rådjur, vildsvin, hjort, björn, varg och lodjur", ["Bara älg", "Alla djur, även möss", "Inga djur, det räcker att köra vidare"],
     "Kollisioner med bland annat älg, rådjur, kronhjort, dovhjort, vildsvin, björn, varg, järv och lodjur ska anmälas till polisen. Ring 112."),
    ("Vad gör du efter en kollision med en älg?", "Sätter ut varningstriangeln, markerar platsen och ringer 112", ["Kör vidare om bilen fungerar", "Tar med djuret hem", "Försöker själv jaga djuret"],
     "Varna trafiken, märk platsen och ring 112 så att polisen kan skicka en eftersöksjägare. Gå inte fram till ett skadat djur."),
    ("Hur fungerar en bil med ABS vid en kraftig inbromsning?", "Du kan bromsa hårt och ändå styra", ["Bromssträckan blir alltid kortare på is", "Du ska pumpa med bromsen", "Den fungerar bara på torr väg"],
     "Med ABS låser inte hjulen och du kan styra medan du bromsar hårt. Bromssträckan på is blir ändå lång."),
    ("Varför ska du sänka farten i skymningen på landsväg?", "Sikten är sämre och vilt rör sig mycket då", ["För att det är förbjudet att köra fort", "För att motorn går sämre", "För att det är mer trafik"],
     "I skymning ser du sämre och djur rör sig mycket. Med lägre fart hinner du stanna."),
]
W_TF = [
    "vinterdäck krävs från 1 december till [31 mars|30 april|28 februari|15 april] vid vinterväglag",
    "vinterdäck ska ha minst [3|1,6|5|1] mm mönsterdjup",
    "sommardäck ska ha minst [1,6|3|0,5|4] mm mönsterdjup",
    "dubbdäck får som regel användas från 1 oktober till [15 april|31 mars|1 maj|1 december]",
    "i mörker använder du [halvljus|bara parkeringsljus|bara dimbakljus|inget ljus]",
    "du bländar av när du [möter ett fordon|kör på en tom väg|står parkerad|kör i dagsljus]",
    "dimbakljus får du bara använda när sikten är [kraftigt nedsatt|lite sämre|god|mörk men klar]",
    "det blir ofta halt först på [broar|raka sträckor i solen|bensinstationer|parkeringar]",
    "efter en kollision med en älg ringer du [112|11 414|1177|90 000]",
    "vilt rör sig mest [i gryning och skymning|mitt på dagen|bara på vintern|bara på helgerna]",
    ("med ABS kan du styra medan du bromsar hårt", "med ABS blir bromssträckan alltid kort även på is"),
    ("en kollision med ett rådjur måste anmälas till polisen", "en kollision med ett rådjur behöver du inte anmäla"),
]
TREAD = [(1.2, "sommar"), (1.6, "sommar"), (2.0, "sommar"), (2.5, "vinter"), (3.0, "vinter"), (3.5, "vinter"), (1.4, "sommar"), (2.8, "vinter"), (4.0, "vinter")]


def tread(R, lv):
    mm, kind = R.choice(TREAD)
    lim = 1.6 if kind == "sommar" else 3.0
    ok = mm >= lim
    a = ("Ja, minst %s mm krävs" if ok else "Nej, minst %s mm krävs") % d(lim)
    w = [x for x in ["Ja, minst %s mm krävs" % d(lim), "Nej, minst %s mm krävs" % d(lim), "Ja, mönsterdjupet spelar ingen roll", "Nej, minst 5 mm krävs"] if x != a]
    when = "i juli" if kind == "sommar" else "i januari när det är vinterväglag"
    return item("Ditt %sdäck har %s mm mönsterdjup. Får du köra med det %s?" % (kind, d(mm), when), a, w,
                "Sommardäck ska ha minst 1,6 mm och vinterdäck minst 3 mm under vinterperioden.")


DATES = [("15 november", "torr asfalt", False, "Nej, kravet på vinterdäck gäller 1 december–31 mars"),
         ("10 december", "snö och is", True, "Ja, 1 december–31 mars krävs vinterdäck vid vinterväglag"),
         ("20 januari", "snömodd", True, "Ja, 1 december–31 mars krävs vinterdäck vid vinterväglag"),
         ("5 april", "is på morgonen", False, "Nej, kravet på vinterdäck gäller 1 december–31 mars"),
         ("28 februari", "torr och barmark", False, "Nej, kravet gäller bara när det är vinterväglag"),
         ("1 mars", "frost och is", True, "Ja, 1 december–31 mars krävs vinterdäck vid vinterväglag"),
         ("20 oktober", "snö", False, "Nej, kravet på vinterdäck gäller 1 december–31 mars")]


def winter(R, lv):
    date, road, need, a = R.choice(DATES)
    w = pick3(R, [x[3] for x in DATES] + ["Ja, vinterdäck krävs hela året", "Nej, vinterdäck krävs aldrig i Sverige"], a)
    return item("Det är den %s och vägen har %s. Är du skyldig att ha vinterdäck på bilen?" % (date, road), a, w,
                "Under perioden 1 december–31 mars ska bilen ha vinterdäck när det är vinterväglag. Det kan ändå vara klokt att ha vinterdäck även utanför den perioden.")


ANIMALS = [("en älg", True), ("ett rådjur", True), ("ett vildsvin", True), ("en kronhjort", True), ("en dovhjort", True), ("ett lodjur", True),
           ("en björn", True), ("en varg", True), ("en hare", False), ("en räv", False), ("en grävling", False), ("en fasan", False)]


def wildlife(R, lv):
    an, must = R.choice(ANIMALS)
    a = "Ja, du måste anmäla det till polisen" if must else "Nej, det behöver inte anmälas, men du får gärna hjälpa till om djuret lider"
    w = [x for x in ["Ja, du måste anmäla det till polisen", "Nej, det behöver inte anmälas, men du får gärna hjälpa till om djuret lider",
                     "Ja, men bara till försäkringsbolaget", "Nej, inga viltolyckor behöver anmälas"] if x != a]
    return item("Du kör på %s på en landsväg. Måste du anmäla olyckan till polisen?" % an, a, w,
                "Kollisioner med bland annat älg, rådjur, hjort, vildsvin, björn, varg, järv och lodjur ska anmälas till polisen via 112, även om djuret springer iväg. "
                "Märk då platsen så att en eftersöksjägare kan hitta den.")


LAMP = [("En bil kommer emot dig på en obelyst landsväg.", "Halvljus"), ("Du kör i mörker 50 meter bakom en annan bil.", "Halvljus"),
        ("Du kör på en obelyst väg utan annan trafik.", "Helljus går bra"), ("Det är mörkt och du kör i tättbebyggt område med gatubelysning.", "Halvljus"),
        ("Det är tät dimma och du ser bara 30 meter.", "Halvljus och dimbakljus"), ("Det regnar kraftigt i dagsljus.", "Halvljus"),
        ("En cyklist närmar sig på en mörk väg.", "Halvljus")]


def lamp(R, lv):
    sit, a = R.choice(LAMP)
    w = [x for x in ["Halvljus", "Helljus går bra", "Halvljus och dimbakljus", "Bara parkeringsljus", "Dimbakljus utan halvljus"] if x != a]
    R.shuffle(w)
    return item("%s Vilket ljus använder du?" % sit, a, w[:3],
                "Halvljus i mörker och vid dålig sikt. Helljus bara när du inte bländar någon. Dimbakljus bara när sikten är kraftigt nedsatt.")


def fogspeed(R, lv):
    vis = R.choice([20, 30, 40, 50, 60, 70, 80, 100, 120])
    best = None
    for v in (20, 30, 40, 50, 60, 70, 80):
        if sum(stop_dist(v)) <= vis:
            best = v
    if not best:
        return None
    a = "%d km/h" % best
    w = near(R, ["%d km/h" % x for x in (20, 30, 40, 50, 60, 70, 80, 90) if x != best], a)
    st = sum(stop_dist(best))
    return item("I dimma ser du bara %d meter. Vilken är den högsta hastigheten där du hinner stanna inom den sträckan? "
                "Räkna stoppsträckan som hastigheten ÷ 3,6 + (hastigheten ÷ 10)² ÷ 2." % vis, a, w,
                "I %d km/h är stoppsträckan ungefär %d meter, vilket ryms inom %d meter. I %d km/h skulle den bli för lång." % (best, round(st), vis, best + 10))


def ice(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80])
    f = R.choice([2, 3, 4, 5])
    b = (v / 10) ** 2 / 2
    s = round(b * f)
    a = "Ungefär %d meter" % s
    w = ["Ungefär %d meter" % x for x in sorted({round(b), s * 2, round(b * (f + 2)), max(5, s - 15)}) if x != s]
    R.shuffle(w)
    road = {2: "våt", 3: "snöig", 4: "isig", 5: "blankis på"}[f]
    return item("Du kör %d km/h. På torr asfalt är bromssträckan ungefär %d meter. Anta att den blir %d gånger så lång på %s väg. Hur lång blir den?"
                % (v, round(b), f, road), a, w[:3], "%d × %d ≈ %d meter. Sänk farten och öka avståndet när väglaget är dåligt." % (round(b), f, s))


# ================================================================ bilen, barn och olyckor
B_QA = [
    ("Vem ansvarar för att barn under 15 år använder bälte eller bilbarnstol?", "Föraren", ["Barnet självt", "Föräldern som inte kör", "Ingen"],
     "Föraren ansvarar för att barn under 15 år använder bilbälte eller annan skyddsanordning."),
    ("Vilket skydd ska ett barn som är kortare än 135 cm använda i bilen?", "Bilbarnstol eller bälteskudde", ["Bara vanligt bilbälte", "Inget skydd om resan är kort", "Att sitta i en vuxens knä"],
     "Barn som är kortare än 135 cm ska använda en bilbarnstol, ett bälteskudde eller annan skyddsanordning anpassad för barnet."),
    ("Får ett barn som är kortare än 140 cm sitta framför en aktiverad airbag?", "Nej", ["Ja, om barnet har bälte", "Ja, på korta resor", "Ja, om föraren kör långsamt"],
     "Barn som är kortare än 140 cm får inte sitta på en plats framför en aktiverad airbag."),
    ("Hur länge rekommenderas barn att åka bakåtvända?", "Så länge som möjligt, gärna till minst fyra års ålder", ["Bara första månaden", "Till ett års ålder och sedan aldrig", "Det spelar ingen roll"],
     "Bakåtvänd bilbarnstol skyddar huvud och nacke bäst vid en krock. Barn rekommenderas åka bakåtvänt så länge som möjligt, gärna till minst fyra år."),
    ("Vad står L-ABC för i första hjälpen?", "Livsfarligt läge, Andning, Blödning, Cirkulation", ["Lugn, Armar, Ben, Cykel", "Ljus, Alarm, Bälte, Chock", "Larma, Avvakta, Bromsa, Ringa"],
     "Kontrollera först om platsen är livsfarlig, sedan andningen, stoppa stora blödningar och förebygg chock."),
    ("Hur gör du hjärt-lungräddning på en vuxen?", "30 bröstkompressioner och 2 inblåsningar", ["15 kompressioner och 1 inblåsning", "5 inblåsningar och sedan sluta", "Bara höja benen"],
     "Vid HLR växlar du 30 bröstkompressioner med 2 inblåsningar tills hjälp kommer eller en hjärtstartare finns."),
    ("Vilket nummer ringer du vid en olycka med skadade?", "112", ["114 14", "1177", "911"],
     "Vid akuta nödlägen, som en trafikolycka med skadade, ringer du 112."),
    ("Vad är du skyldig att göra om du är inblandad i en trafikolycka?", "Stanna, hjälpa skadade och lämna dina uppgifter", ["Köra vidare om skadan är liten", "Bara ringa försäkringsbolaget", "Flytta bilen innan någon ser"],
     "Den som är inblandad i en trafikolycka måste stanna, hjälpa till efter förmåga och lämna namn och adress. Att smita är brottsligt."),
    ("Var ställer du ut varningstriangeln vid ett stopp på en landsväg?", "En bra bit bakom bilen, så att trafiken hinner sakta in", ["Precis bakom bilen", "Framför bilen", "Inne i bilen"],
     "Ställ ut varningstriangeln en bra bit bakom bilen, på landsväg gärna 50–100 meter, så att andra får tid att reagera. Tänk på din egen säkerhet."),
    ("När kontrollerar du däcktrycket bäst?", "När däcken är kalla", ["Direkt efter en lång resa", "Bara på vintern", "Det behövs aldrig"],
     "Däcktrycket ska kontrolleras när däcken är kalla. Rätt tryck står i instruktionsboken eller på en dekal i bilen."),
    ("Vad gäller för bilbälte i Sverige?", "Alla i bilen ska använda bälte där det finns", ["Bara föraren", "Bara i framsätet", "Bara utanför tättbebyggt område"],
     "Alla som åker bil ska använda bilbälte där det finns. Den som inte gör det kan få 1 500 kronor i böter."),
    ("Hur kör du för att spara bränsle?", "Med jämn fart, tidig uppväxling och att rulla mot rött ljus", ["Med snabba accelerationer", "Med hög motorvarvtal", "Med bilen på tomgång när du väntar"],
     "Sparsam körning: växla upp tidigt, håll jämn fart, rulla mot hinder och undvik tomgång."),
]
B_TF = [
    "för att barn under 15 år använder bälte ansvarar [föraren|barnet|passagerarna|ingen]",
    "barn kortare än [135|110|160|100] cm ska använda bilbarnstol eller bälteskudde",
    "barn kortare än [140|100|160|120] cm får inte sitta framför en aktiverad airbag",
    "i L-ABC står A för [andning|armar|alarm|avvakta]",
    "vid hjärt-lungräddning på en vuxen gör du [30|15|10|50] bröstkompressioner och 2 inblåsningar",
    "vid en trafikolycka med skadade ringer du [112|114 14|1177|911]",
    "den som är inblandad i en trafikolycka måste [stanna och hjälpa till|köra vidare|bara ringa sitt försäkringsbolag|flytta bilen först]",
    "däcktrycket kontrollerar du bäst när däcken är [kalla|varma|nya|slitna]",
    "den som inte använder bilbälte kan få [1 500|150|15 000|500] kronor i böter",
    "bakåtvänd bilbarnstol rekommenderas gärna till minst [fyra|ett|två|tio] års ålder",
    ("att smita från en trafikolycka är brottsligt", "du får köra vidare från en olycka om skadan är liten"),
    ("sparsam körning betyder att växla upp tidigt", "sparsam körning betyder att köra på höga varv"),
]


def child(R, lv):
    cm = R.choice([90, 105, 120, 130, 134, 136, 138, 141, 150, 160])
    seat = R.choice(["front", "bak"])
    if seat == "front":
        ok = cm >= 140
        a = "Ja, barnet är minst 140 cm" if ok else "Nej, barn som är kortare än 140 cm får inte sitta framför en aktiverad airbag"
        w = [x for x in ["Ja, barnet är minst 140 cm", "Nej, barn som är kortare än 140 cm får inte sitta framför en aktiverad airbag",
                         "Ja, om barnet har bälte på sig", "Nej, barn får aldrig sitta fram"] if x != a]
        return item("Ett barn som är %d cm långt vill sitta i framsätet, och passagerarairbagen är aktiverad. Får barnet sitta där?" % cm, a, w,
                    "Barn som är kortare än 140 cm får inte sitta framför en aktiverad airbag.")
    need = cm < 135
    a = "Bilbarnstol eller bälteskudde" if need else "Vanligt bilbälte räcker, om det sitter rätt"
    w = [x for x in ["Bilbarnstol eller bälteskudde", "Vanligt bilbälte räcker, om det sitter rätt", "Inget skydd behövs på korta resor", "Att sitta i en vuxens knä"] if x != a]
    return item("Ett barn som är %d cm långt ska åka i baksätet. Vad behöver barnet?" % cm, a, w,
                "Barn som är kortare än 135 cm ska använda bilbarnstol, bälteskudde eller annat skydd anpassat för barnet.")


CRASH = [("Du ser en olycka; en förare är skadad.", "Ställa din bil säkert, slå på varningsblinkers och ringa 112"),
         ("Du backar in i en parkerad bil och ägaren är inte där.", "Lämna dina uppgifter på bilen eller kontakta polisen"),
         ("Efter en mindre krock är ingen skadad och bilarna går att köra.", "Flytta bilarna åt sidan och fylla i en skadeanmälan"),
         ("En person ligger medvetslös och andas inte normalt.", "Ringa 112 och börja med hjärt-lungräddning"),
         ("En skadad person blöder kraftigt från armen.", "Trycka direkt på såret för att stoppa blödningen"),
         ("Bilen stannar på motorvägen.", "Köra ut på vägrenen, slå på varningsblinkers och vänta bakom vägräcket")]


def crash(R, lv):
    sit, a = R.choice(CRASH)
    w = pick3(R, [x[1] for x in CRASH] + ["Köra vidare eftersom det inte var ditt fel", "Stå kvar mitt på vägen och titta på skadan"], a)
    return item("%s Vad gör du?" % sit, a, w, "Se först till att platsen är säker, hjälp efter förmåga och ring 112 vid skadade. Att smita från en olycka är brottsligt.")


LABC = [("Det brinner i bilen och en person sitter fastspänd.", "L – livsfarligt läge"), ("Personen ligger på rygg och snarkar och rosslar.", "A – andning"),
        ("Personen blöder kraftigt från benet.", "B – blödning"), ("Personen är blek, kallsvettig och har snabb puls.", "C – cirkulation"),
        ("Bilen står mitt i en skymd kurva med trafik som kommer.", "L – livsfarligt läge"), ("Personen andas inte och läpparna är blå.", "A – andning")]


def labc(R, lv):
    sit, a = R.choice(LABC)
    w = [x for x in ["L – livsfarligt läge", "A – andning", "B – blödning", "C – cirkulation"] if x != a]
    return item("Vid en olycka ser du detta: %s Vilken del av L-ABC handlar det om?" % sit, a, w,
                "L-ABC: livsfarligt läge, andning (fria luftvägar), blödning och cirkulation (chock). Ta det i den ordningen.")


def fuel(R, lv):
    km = R.choice([120, 250, 300, 450, 600, 800])
    l = R.choice([4, 5, 6, 7, 8])
    price = R.choice([17, 18, 19, 20, 21])
    liters = km * l / 100
    cost = round(liters * price)
    a = "Ungefär %s kronor" % num(cost)
    w = ["Ungefär %s kronor" % num(x) for x in sorted({round(km * price / 100), cost * 2, round(cost / 2), cost + 100}) if x != cost]
    R.shuffle(w)
    return item("Bilen drar %d liter per 100 km. Bensinen kostar %d kronor litern. Vad kostar bränslet för en resa på %d km?" % (l, price, km), a, w[:3],
                "%d km × %d liter ÷ 100 = %s liter. %s × %d ≈ %s kronor. Med sparsam körning kan förbrukningen bli lägre."
                % (km, l, d(float(liters)), d(float(liters)), price, num(cost)))


UNITS = [
    U("korkort-handledare-och-provotid", 9, "Körkort B, handledare, kunskapsprov och prövotid", "Körkort och prövotid",
      "Körkortsteori B: övningskörning från 16 år, handledare, introduktionsutbildning, riskutbildning, kunskapsprovet, prövotiden och kontrollbesiktning. 1000 frågor.",
      "Övningskör från 16, körkort vid 18", "Vem som får vara handledare, hur kunskapsprovet går till, vad prövotiden betyder och när bilen ska besiktas.",
      "Körkortstillstånd, övningskörning, prov, prövotid, försäkring och kontrollbesiktning",
      ["Du får <b>övningsköra</b> från 16 år med körkortstillstånd. En <b>handledare</b> ska vara minst 24 år och ha haft körkort B i minst fem av de senaste tio åren.",
       "<b>Kunskapsprovet</b> har 70 frågor, 65 räknas och du behöver 52 rätt. Kunskapsprov och körprov ska klaras inom två månader.",
       "Under <b>prövotiden</b> på två år leder ett återkallat körkort till att du måste göra om båda proven."],
      [("Din kusin är 23 år och har haft körkort i 5 år. Kan han vara handledare?", ["En handledare måste vara minst 24 år"], "Nej, han är för ung")],
      ["Tro att det räcker att handledaren har körkort.", "Tro att prövotiden bara är ett år.", "Vänta för länge mellan kunskapsprov och körprov."],
      [("Vad händer om jag klarar kunskapsprovet men inte körprovet inom två månader?", "Då måste du göra om kunskapsprovet."),
       ("Måste jag ha körkortet med mig?", "Ja, du ska ha med körkortet när du kör och kunna visa det för polisen.")],
      dict(qa=K_QA, tf=K_TF, topic="körkort och prövotid"),
      [(18, ctx(supervisor, GEN2)), (12, ctx(score, GEN2)), (14, ctx(window, GEN2)), (14, ctx(probation, GEN2)), (12, ctx(inspection, GEN2))]),
    U("alkohol-droger-mobil-och-trotthet", 10, "Alkohol, droger, läkemedel, mobil och trötthet", "Alkohol, mobil och trötthet",
      "Körkortsteori B: 0,2 promille och grovt rattfylleri, utandningsprov, förbränning av alkohol, narkotika, läkemedel, mobil i handen och trötthet. 1000 frågor.",
      "0,2 promille är gränsen, mobilen ur handen", "Räkna på promille och förbränning, vad som gäller för droger och läkemedel, mobilen och hur du märker att du är för trött.",
      "Rattfylleri, drograttfylleri, distraktion och trötthet",
      ["Gränsen för <b>rattfylleri</b> är 0,2 promille i blodet (0,10 mg/l utandningsluft). <b>Grovt rattfylleri</b> börjar vid 1,0 promille.",
       "För <b>narkotika</b> gäller nollgräns. Läkemedel med <b>röd varningstriangel</b> kan påverka körförmågan.",
       "Du får inte hålla <b>mobilen</b> i handen när du kör. Mot <b>trötthet</b> hjälper bara vila och sömn."],
      [("Du väger 60 kg och har druckit 3 glas (36 gram alkohol). Hur länge tar det att förbränna?", ["0,1 × 60 = 6 gram i timmen", "36 ÷ 6 = 6 timmar"], "Ungefär 6 timmar")],
      ["Tro att kaffe eller en kall dusch gör dig nykter.", "Läsa ett meddelande med mobilen i handen vid rött ljus.", "Köra vidare trött med öppet fönster."],
      [("Är det tillåtet att ringa med handsfree?", "Ja, men samtalet distraherar ändå. Undvik krävande samtal."),
       ("Kan jag vara rattfull morgonen efter?", "Ja. Har du druckit mycket kan det finnas alkohol kvar i blodet nästa dag.")],
      dict(qa=A_QA, tf=A_TF, topic="alkohol, mobil och trötthet"),
      [(16, ctx(burn, GEN2)), (12, ctx(limit, GEN2)), (10, ctx(breath, GEN2)), (12, ctx(blind, GEN2)), (8, ctx(pauses, GEN2)), (8, ctx(phone, GEN2)),
       (8, ctx(tired, GEN2)), (12, ctx(widmark, GEN2))]),
    U("vinter-morker-och-vilt", 11, "Vinter, mörker och vilt: däck, halka, ljus och viltolyckor", "Vinter, mörker och vilt",
      "Körkortsteori B: vinterdäck och dubbdäck, mönsterdjup, halka och bromssträcka, halvljus, helljus och dimbakljus, samt vad du gör vid en viltolycka. 1000 frågor.",
      "Vinterdäck 1 december–31 mars vid vinterväglag", "Mönsterdjup för sommar- och vinterdäck, när du bländar av, hur fort du kan köra i dimma och vilka viltolyckor du ska anmäla.",
      "Däck, väglag, belysning och viltolyckor",
      ["Från <b>1 december till 31 mars</b> krävs vinterdäck vid vinterväglag. Vinterdäck ska ha minst <b>3 mm</b> mönster, sommardäck minst <b>1,6 mm</b>.",
       "I mörker kör du med <b>halvljus</b>, och <b>helljus</b> när du inte bländar någon. Dimbakljus bara när sikten är kraftigt nedsatt.",
       "Vid en <b>viltolycka</b> med till exempel älg eller rådjur sätter du ut varningstriangeln, märker platsen och ringer 112."],
      [("Du ser 40 meter i dimma. Hur fort kan du köra?", ["I 50 km/h: 14 + 13 ≈ 27 m", "I 60 km/h: 17 + 18 ≈ 35 m", "I 70 km/h: 19 + 25 ≈ 44 m, för långt"], "60 km/h")],
      ["Behålla helljuset när du möter en bil.", "Köra med sommardäck med 2 mm mönster i januari på is.", "Köra vidare efter att ha kört på ett rådjur."],
      [("Måste jag ha vinterdäck i november?", "Kravet gäller 1 december–31 mars vid vinterväglag, men det är klokt att byta när det blir kallt."),
       ("Vad gör jag om jag kört på ett djur som sprang iväg?", "Märk platsen och ring 112. Polisen skickar en eftersöksjägare.")],
      dict(qa=W_QA, tf=W_TF, topic="vinter, mörker och vilt"),
      [(12, ctx(tread, GEN2)), (12, ctx(winter, GEN2)), (14, ctx(wildlife, WX)), (10, ctx(lamp, GEN2)), (14, ctx(fogspeed, GEN2)), (14, ctx(ice, GEN2))]),
    U("bilen-barn-och-olyckor", 12, "Bilbälte, barn i bilen, första hjälpen och trafikolyckor", "Bilen, barn och olyckor",
      "Körkortsteori B: bilbälte, bilbarnstol och airbag, L-ABC och hjärt-lungräddning, varningstriangel, vad du gör vid en olycka och sparsam körning. 1000 frågor.",
      "Barn under 135 cm: bilbarnstol eller bälteskudde", "Vem som ansvarar för barnens skydd, airbagregeln, L-ABC, HLR och vad du är skyldig att göra vid en olycka.",
      "Säkerhetsutrustning, barn i bil, första hjälpen och skyldigheter vid trafikolycka",
      ["<b>Föraren</b> ansvarar för att barn under 15 år har bälte eller bilbarnstol. Barn under <b>135 cm</b> ska ha bilbarnstol eller bälteskudde.",
       "Barn kortare än <b>140 cm</b> får inte sitta framför en aktiverad airbag.",
       "Vid en olycka följer du <b>L-ABC</b>: livsfarligt läge, andning, blödning och cirkulation. Ring <b>112</b> och gör HLR med 30 kompressioner och 2 inblåsningar."],
      [("Ett barn som är 130 cm ska åka i baksätet. Vad behövs?", ["Barnet är kortare än 135 cm"], "Bilbarnstol eller bälteskudde")],
      ["Låta ett litet barn sitta fram framför en aktiverad airbag.", "Köra vidare efter en olycka för att skadan verkar liten.", "Ställa varningstriangeln precis bakom bilen."],
      [("Vem får böter om ett barn inte har bälte?", "Föraren ansvarar för barn under 15 år."),
       ("Vad betyder L i L-ABC?", "Livsfarligt läge: se först till att du och den skadade inte är i fara, till exempel från trafik eller brand.")],
      dict(qa=B_QA, tf=B_TF, topic="bilen, barn och olyckor"),
      [(18, ctx(child, GEN2)), (14, ctx(crash, GEN2)), (14, ctx(labc, GEN2)), (14, ctx(fuel, GEN2))]),
]
