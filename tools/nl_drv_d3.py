# -*- coding: utf-8 -*-
"""CBR theorie-examen auto, deel 3: rijbewijs en beginnersregeling, alcohol, drugs, telefoon en vermoeidheid, gevaarherkenning,
verlichting, pech en ongevallen (drv.py nl bestuurder-en-veiligheid)."""
import drv
from nl_drv_d1 import ctx, pick3, GEN, WX
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("nl", *a, **k)


GEN2 = GEN + ["Je rijdt naar een verjaardag.", "Je rijdt terug van je sportclub.", "Je rijdt met je oma naar de markt.", "Je rijdt in de auto van je ouders.",
              "Je rijdt naar je bijbaan."]


def d(x):
    return str(x).replace(".", ",").replace(",0", "") if isinstance(x, float) else str(x)


# ================================================================ rijbewijs en beginnersregeling
R_QA = [
    ("Vanaf welke leeftijd mag je in Nederland zelfstandig auto rijden met rijbewijs B?", "18 jaar", ["17 jaar", "16 jaar", "21 jaar"],
     "Zelfstandig rijden mag vanaf 18 jaar. Met 2toDrive mag je vanaf 17 jaar rijden met een coach naast je."),
    ("Wat is 2toDrive?", "Begeleid rijden vanaf 17 jaar met een coach naast je", ["Rijden met twee auto’s tegelijk", "Een rijbewijs voor twee jaar", "Een examen in twee delen"],
     "Met 2toDrive haal je je rijbewijs op je 17e en rijd je tot je 18e alleen met een coach die op je begeleiderspas staat."),
    ("Aan welke eisen moet een 2toDrive-coach voldoen?", "Minstens 27 jaar oud en minstens 5 jaar een rijbewijs B hebben",
     ["Minstens 21 jaar oud en 1 jaar een rijbewijs hebben", "Rij-instructeur zijn", "Familie van de bestuurder zijn"],
     "Een coach is minstens 27 jaar, heeft minstens 5 jaar een rijbewijs B en staat op de begeleiderspas."),
    ("Hoe lang is een geslaagd theorie-examen geldig?", "1,5 jaar", ["Half jaar", "1 jaar", "5 jaar"],
     "Na het slagen voor het theorie-examen moet je binnen 1,5 jaar slagen voor het praktijkexamen."),
    ("Hoe lang duurt de beginnersperiode na het halen van je rijbewijs?", "5 jaar", ["1 jaar", "2 jaar", "10 jaar"],
     "De eerste 5 jaar na het halen van je rijbewijs ben je een beginnende bestuurder."),
    ("Wat gebeurt er als je als beginnende bestuurder binnen de beginnersperiode twee strafpunten krijgt?", "Je rijbewijs wordt ongeldig verklaard",
     ["Je krijgt een waarschuwingsbrief", "Je krijgt een hogere boete", "Je moet een jaar langer met een coach rijden"],
     "Beginners krijgen een strafpunt voor bepaalde zware overtredingen. Bij twee strafpunten binnen 5 jaar wordt het rijbewijs ongeldig verklaard."),
    ("Wat is de alcohollimiet voor een beginnende bestuurder?", "0,2 promille", ["0,5 promille", "0,0 promille", "0,8 promille"],
     "Beginnende bestuurders mogen hoogstens 0,2 promille alcohol in het bloed hebben (88 microgram per liter uitademingslucht)."),
    ("Welk document moet je altijd bij je hebben als je auto rijdt?", "Je rijbewijs", ["Je paspoort", "Je kentekencard", "Je APK-rapport"],
     "Je moet je rijbewijs bij je hebben en aan de politie kunnen laten zien."),
    ("Welke verzekering is verplicht voor een auto?", "Een WA-verzekering", ["Een allriskverzekering", "Een reisverzekering", "Een rechtsbijstandverzekering"],
     "Elk motorvoertuig moet minstens WA verzekerd zijn. Die betaalt de schade die je bij anderen veroorzaakt."),
    ("Wanneer moet een nieuwe benzineauto voor het eerst naar de APK?", "Als hij 4 jaar oud is", ["Als hij 1 jaar oud is", "Als hij 10 jaar oud is", "Nooit"],
     "Een benzineauto gaat na 4 jaar voor het eerst naar de APK, daarna na 2 jaar en vanaf 8 jaar elk jaar."),
    ("Hoe lang is een rijbewijs B meestal geldig?", "10 jaar", ["5 jaar", "Voor altijd", "3 jaar"],
     "Een rijbewijs B is meestal 10 jaar geldig. Voor oudere bestuurders gelden kortere termijnen."),
    ("Mag je met een coach naast je al rijden als je 16 jaar bent?", "Nee, 2toDrive kan pas vanaf 17 jaar", ["Ja, met een coach mag dat altijd", "Ja, maar alleen op de autosnelweg", "Ja, als je ouders meerijden"],
     "Je kunt vanaf 16,5 jaar theorie-examen doen, maar rijden met een coach kan pas als je 17 bent en je rijbewijs hebt gehaald."),
]
R_TF = [
    "zelfstandig auto rijden mag vanaf [18|17|16|21] jaar",
    "met 2toDrive mag je vanaf [17|16|15|18] jaar rijden met een coach",
    "een 2toDrive-coach is minstens [27|21|18|35] jaar oud",
    "een 2toDrive-coach heeft minstens [5|1|2|10] jaar een rijbewijs B",
    "een theorie-examen auto is [1,5|1|3|10] jaar geldig",
    "de beginnersperiode duurt [5|2|1|10] jaar",
    "bij [twee|vijf|tien|drie] strafpunten in de beginnersperiode wordt je rijbewijs ongeldig verklaard",
    "voor beginnende bestuurders is de alcohollimiet [0,2|0,5|0,8|1,0] promille",
    "een auto moet minstens [WA|allrisk|casco|reis] verzekerd zijn",
    "een nieuwe benzineauto gaat voor het eerst naar de APK na [4|1|2|10] jaar",
    "een rijbewijs B is meestal [10|5|3|20] jaar geldig",
    ("je moet je rijbewijs bij je hebben als je rijdt", "je hoeft je rijbewijs nooit bij je te hebben, het staat in de computer"),
]


def coach(R, lv):
    age = R.choice([21, 24, 26, 27, 30, 45, 60])
    yrs = R.choice([2, 4, 5, 6, 10, 25])
    on_pass = R.random() < 0.8
    ok = age >= 27 and yrs >= 5 and on_pass
    who = R.choice(["Je moeder", "Je oom", "Je buurvrouw", "Je oudere neef", "Je vader", "Je tante"])
    a = "Ja, die voldoet aan alle eisen" if ok else "Nee, die mag geen coach zijn"
    w = ["Ja, die voldoet aan alle eisen", "Nee, die mag geen coach zijn", "Ja, als er ook nog een tweede volwassene meerijdt", "Ja, maar alleen overdag"]
    w = [x for x in w if x != a]
    why = []
    if age < 27:
        why.append("de coach moet minstens 27 jaar zijn")
    if yrs < 5:
        why.append("de coach moet minstens 5 jaar een rijbewijs B hebben")
    if not on_pass:
        why.append("de coach moet op je begeleiderspas staan")
    return item("Je bent 17 en hebt je rijbewijs via 2toDrive. %s is %d jaar, heeft %d jaar een rijbewijs B en staat %s op je begeleiderspas. Mag %s als coach naast je zitten?"
                % (who, age, yrs, "wel" if on_pass else "niet", who.split()[1] if False else "deze persoon"), a, w,
                ("Een coach is minstens 27 jaar, heeft minstens 5 jaar een rijbewijs B en staat op de begeleiderspas. " +
                 ("Dat klopt hier allemaal." if ok else "Hier gaat het mis: " + "; ".join(why) + ".")))


def apk(R, lv):
    fuel = R.choice(["benzineauto", "benzineauto", "elektrische auto"])
    age = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12])
    if age < 4:
        a = "Nee, nog niet"
    elif age <= 8:
        a = "Ja, %s" % ("dit jaar, want na 4 jaar is de eerste keuring" if age == 4 else "eens in de 2 jaar")
    else:
        a = "Ja, elk jaar"
    w = ["Nee, nog niet", "Ja, dit jaar, want na 4 jaar is de eerste keuring", "Ja, eens in de 2 jaar", "Ja, elk jaar"]
    w = [x for x in w if x != a]
    return item("Je %s is %d jaar oud. Moet die APK-gekeurd worden?" % (fuel, age), a, w,
                "Een benzine- of elektrische auto gaat na 4 jaar voor het eerst naar de APK, daarna eens in de 2 jaar en als hij ouder is dan 8 jaar elk jaar.")


def beginner(R, lv):
    got = R.choice([2021, 2022, 2023, 2024, 2025])
    now = R.choice([2026, 2027, 2028, 2029, 2030, 2031])
    y = now - got
    if y < 0:
        return None
    beg = y < 5
    a = "Ja, nog %d jaar" % (5 - y) if beg else "Nee, de beginnersperiode van 5 jaar is voorbij"
    w = ["Ja, nog %d jaar" % x for x in (1, 2, 3, 4) if "Ja, nog %d jaar" % x != a][:2] + ["Nee, de beginnersperiode van 5 jaar is voorbij", "Ja, tot je 30e"]
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    if len(w) < 3:
        return None
    return item("Je haalde je rijbewijs B in %d. Het is nu %d. Ben je nog een beginnende bestuurder?" % (got, now), a, w,
                "De beginnersperiode duurt 5 jaar vanaf het halen van je rijbewijs. %d − %d = %d jaar." % (now, got, y))


MAAND = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"]


def theory_valid(R, lv):
    m = R.randrange(12)
    y = R.choice([2025, 2026, 2027])
    em, ey = (m + 6) % 12, y + 1 + (m + 6) // 12
    a = "Tot %s %d" % (MAAND[em], ey)
    w = ["Tot %s %d" % (MAAND[m], y + 1), "Tot %s %d" % (MAAND[m], y + 2), "Tot %s %d" % (MAAND[(m + 6) % 12], y + (m + 6) // 12), "Tot %s %d" % (MAAND[m], y + 5)]
    w = [x for x in dict.fromkeys(w) if x != a][:3]
    return item("Je slaagt in %s %d voor je theorie-examen auto. Tot wanneer moet je ongeveer slagen voor je praktijkexamen?" % (MAAND[m], y), a, w,
                "Een theorie-examen is 1,5 jaar (18 maanden) geldig. %s %d + 18 maanden = %s %d." % (cap(MAAND[m]), y, MAAND[em], ey))


def license_valid(R, lv):
    y = R.choice(range(2016, 2027))
    a = "Tot %d" % (y + 10)
    w = ["Tot %d" % x for x in (y + 5, y + 3, y + 15, y + 20)]
    R.shuffle(w)
    return item("Je rijbewijs B is afgegeven in %d. Je bent 25 jaar. Tot ongeveer wanneer is het geldig?" % y, a, w[:3],
                "Een rijbewijs B is voor de meeste bestuurders 10 jaar geldig: %d + 10 = %d." % (y, y + 10))


def age_when(R, lv):
    by = R.choice(range(2006, 2012))
    m = R.randrange(12)
    k = R.random() < 0.5
    if k:
        a = "In %s %d" % (MAAND[m], by + 17)
        w = ["In %s %d" % (MAAND[m], by + x) for x in (16, 18, 21)]
        return item("Je bent geboren in %s %d. Vanaf wanneer kun je ten vroegste met 2toDrive en een coach auto rijden?" % (MAAND[m], by), a, w,
                    "Met 2toDrive mag je vanaf 17 jaar rijden met een coach: %d + 17 = %d." % (by, by + 17))
    a = "In %s %d" % (MAAND[m], by + 18)
    w = ["In %s %d" % (MAAND[m], by + x) for x in (16, 17, 21)]
    return item("Je bent geboren in %s %d. Vanaf wanneer mag je ten vroegste zelfstandig auto rijden, zonder coach?" % (MAAND[m], by), a, w,
                "Zelfstandig rijden mag vanaf 18 jaar: %d + 18 = %d." % (by, by + 18))


# ================================================================ alcohol, drugs, telefoon en vermoeidheid
A_QA = [
    ("Wat is de alcohollimiet voor een ervaren bestuurder?", "0,5 promille", ["0,2 promille", "0,8 promille", "1,0 promille"],
     "Voor ervaren bestuurders is de grens 0,5 promille in het bloed (220 microgram per liter uitademingslucht). Voor beginners is dat 0,2 promille."),
    ("Hoe lang duurt het ongeveer voordat je lichaam de alcohol van één standaardglas heeft afgebroken?", "Ongeveer anderhalf uur", ["Ongeveer tien minuten", "Ongeveer een half uur", "Ongeveer een dag"],
     "Je lichaam breekt ongeveer één glas in anderhalf uur af. Koffie, eten of een koude douche helpen daar niet bij."),
    ("Wat helpt om sneller nuchter te worden?", "Niets, alleen tijd", ["Sterke koffie", "Een koude douche", "Veel water drinken"],
     "Alleen tijd helpt. Koffie of frisse lucht maken je misschien wakkerder, maar niet nuchterder."),
    ("Wat betekent een gele sticker op een medicijnverpakking?", "Dat het medicijn je rijvaardigheid kan beïnvloeden",
     ["Dat je het alleen ’s ochtends mag nemen", "Dat het medicijn gratis is", "Dat je het met alcohol moet innemen"],
     "Een gele waarschuwingssticker betekent: let op, dit middel kan je reactievermogen verminderen. Lees de bijsluiter en vraag de apotheek."),
    ("Mag je tijdens het rijden je telefoon in je hand houden?", "Nee, ook niet als je stilstaat voor een rood licht",
     ["Ja, als je niet belt", "Ja, als je langzaam rijdt", "Ja, als het verkeerslicht rood is"],
     "Een mobiel elektronisch apparaat vasthouden tijdens het rijden is verboden, ook bij stilstand voor een verkeerslicht of in de file."),
    ("Mag je handsfree bellen tijdens het rijden?", "Ja, dat is toegestaan, maar het leidt je wel af", ["Nee, nooit", "Alleen op de autosnelweg", "Alleen met een coach naast je"],
     "Handsfree bellen is niet verboden, maar ook een gesprek leidt je af. Houd het kort of stop op een veilige plek."),
    ("Hoe vaak neem je pauze op een lange rit?", "Ongeveer elke 2 uur een pauze van een kwartier", ["Elke 6 uur", "Alleen als je in slaap valt", "Nooit, dan ben je eerder thuis"],
     "Neem ongeveer elke 2 uur een pauze van minstens een kwartier om vermoeidheid te voorkomen."),
    ("Wat zijn tekenen van vermoeidheid achter het stuur?", "Veel gapen, zware ogen en slingeren", ["Honger hebben", "Hard willen rijden", "Goed kunnen concentreren"],
     "Gapen, zware ogen, slingeren en afritten missen zijn tekenen dat je moet stoppen en rusten."),
    ("Wat is het gevaar van alcohol en drugs samen?", "Ze versterken elkaar en maken je rijgedrag nog gevaarlijker",
     ["Ze heffen elkaar op", "Drugs maken alcohol minder schadelijk", "Er is geen extra gevaar"],
     "De combinatie van alcohol met drugs of medicijnen is extra gevaarlijk. Daarom gelden daarvoor strenge regels."),
    ("Mag je rijden na het gebruik van cannabis?", "Nee, rijden onder invloed van drugs is strafbaar", ["Ja, als het legaal gekocht is", "Ja, na een uur", "Ja, als je je goed voelt"],
     "Voor drugs zoals cannabis, cocaïne en amfetamine gelden wettelijke grenzen. Rijden onder invloed is strafbaar en gevaarlijk."),
]
A_TF = [
    "de alcohollimiet voor ervaren bestuurders is [0,5|0,2|0,8|1,0] promille",
    "de alcohollimiet voor beginnende bestuurders is [0,2|0,5|0,0|0,8] promille",
    "één standaardglas alcohol wordt in ongeveer [anderhalf uur|tien minuten|een half uur|een dag] afgebroken",
    "om sneller nuchter te worden helpt [niets, alleen tijd|sterke koffie|een koude douche|veel water]",
    "een gele sticker op een medicijn betekent dat het je [rijvaardigheid kan beïnvloeden|nooit beïnvloedt|alleen ’s nachts beïnvloedt|smaak beïnvloedt]",
    "je telefoon vasthouden is [verboden|toegestaan|alleen in de file toegestaan|alleen voor een rood licht toegestaan] tijdens het rijden",
    "op een lange rit neem je ongeveer elke [2 uur|6 uur|10 minuten|12 uur] pauze",
    ("handsfree bellen is toegestaan, maar leidt je wel af", "handsfree bellen leidt je helemaal niet af"),
    ("alcohol en drugs samen zijn extra gevaarlijk", "alcohol en drugs heffen elkaar op"),
]


def sober(R, lv):
    glasses = R.choice([1, 2, 3, 4, 5, 6])
    h = glasses * 1.5
    a = "Ongeveer %s uur" % d(h)
    w = ["Ongeveer %s uur" % d(x) for x in sorted({glasses * 0.5, glasses * 1.0, glasses * 3.0, glasses * 1.5 + 2, 1.0}) if x != h]
    R.shuffle(w)
    return item("Je hebt %d standaardglas%s alcohol gedronken. Hoe lang duurt het ongeveer voordat je lichaam alles heeft afgebroken?" % (glasses, "" if glasses == 1 else "en"),
                a, w[:3], "Je lichaam breekt ongeveer één glas per anderhalf uur af: %d × 1,5 = %s uur." % (glasses, d(h)))


def limit(R, lv):
    beg = R.random() < 0.5
    prom = R.choice([0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8])
    lim = 0.2 if beg else 0.5
    ok = prom <= lim
    a = "Ja, dat is niet boven de grens van %s promille" % d(lim) if ok else "Nee, dat is boven de grens van %s promille" % d(lim)
    w = ["Ja, dat is niet boven de grens van %s promille" % d(lim), "Nee, dat is boven de grens van %s promille" % d(lim),
         "Ja, de grens is voor iedereen 0,8 promille", "Nee, je mag nooit een druppel alcohol op hebben"]
    w = [x for x in w if x != a]
    return item("Je bent %s. Een blaastest wijst %s promille alcohol in je bloed uit. Mag je rijden?"
                % ("een beginnende bestuurder (rijbewijs korter dan 5 jaar)" if beg else "een ervaren bestuurder", d(prom)), a, w,
                "De grens is 0,5 promille voor ervaren bestuurders en 0,2 promille voor beginners. Toch is ook een beetje alcohol al gevaarlijk.")


def sober_time(R, lv):
    glasses = R.choice([2, 3, 4, 6])
    end = R.choice([19, 20, 21, 22, 23]) + R.choice([0, 0.5])
    h = glasses * 1.5
    t = end + h
    hh, mm = int(t) % 24, int(round((t - int(t)) * 60))
    a = "Ongeveer %d:%02d uur" % (hh, mm)
    alts = []
    for x in (glasses * 0.5, glasses * 1.0, glasses * 2.5, h + 2):
        tx = end + x
        alts.append("Ongeveer %d:%02d uur" % (int(tx) % 24, int(round((tx - int(tx)) * 60))))
    w = [x for x in dict.fromkeys(alts) if x != a][:3]
    if len(w) < 3:
        return None
    es = "%d:%02d" % (int(end), 30 if end % 1 else 0)
    return item("Op een feest drink je %d standaardglazen; het laatste glas om %s uur. Hoe laat is de alcohol ongeveer helemaal afgebroken? (Reken vanaf je laatste glas.)"
                % (glasses, es), a, w, "%d glazen × 1,5 uur = %s uur. %s + %s uur ≈ %d:%02d uur. Je bent dan pas weer nuchter." % (glasses, d(h), es, d(h), hh, mm))


def breath(R, lv):
    beg = R.random() < 0.5
    ug = R.choice([60, 80, 100, 150, 200, 240, 300])
    lim = 88 if beg else 220
    ok = ug <= lim
    a = "Ja, dat is niet boven de grens van %d µg/l" % lim if ok else "Nee, dat is boven de grens van %d µg/l" % lim
    w = ["Ja, dat is niet boven de grens van %d µg/l" % lim, "Nee, dat is boven de grens van %d µg/l" % lim, "Ja, de ademgrens is voor iedereen 435 µg/l",
         "Nee, bij elke meting boven 0 µg/l mag je nooit rijden"]
    w = [x for x in w if x != a]
    return item("Je bent %s. Bij een ademtest blaas je %d microgram alcohol per liter uitademingslucht (µg/l). Mag je doorrijden?"
                % ("een beginnende bestuurder" if beg else "een ervaren bestuurder", ug), a, w,
                "De ademgrens is 220 µg/l (0,5 promille) voor ervaren bestuurders en 88 µg/l (0,2 promille) voor beginners.")


def blind(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
    t = R.choice([1, 2, 3, 4])
    m = round(v / 3.6 * t)
    a = "Ongeveer %d meter" % m
    w = ["Ongeveer %d meter" % x for x in sorted({round(v / 3.6), m * 2, max(5, m // 2), m + 15, round(v * t / 10)}) if x != m]
    R.shuffle(w)
    return item("Je rijdt %d km/h en kijkt %d %s op je telefoon. Hoeveel meter rijd je dan zonder op de weg te letten?" % (v, t, "seconde" if t == 1 else "seconden"),
                a, w[:3], "%d km/h is %s meter per seconde (%d ÷ 3,6). Keer %d is ongeveer %d meter blind rijden." % (v, d(round(v / 3.6, 1)), v, t, m))


def pauses(R, lv):
    hrs = R.choice([3, 4, 5, 6, 7, 8, 9, 10])
    n = (hrs + 1) // 2 - 1 if hrs % 2 else hrs // 2 - 1
    n = max(1, -(-hrs // 2) - 1)
    a = "%d %s" % (n, "pauze" if n == 1 else "pauzes")
    w = ["%d %s" % (x, "pauze" if x == 1 else "pauzes") for x in sorted({0, n + 1, n + 2, hrs, max(1, n - 1)}) if x != n]
    R.shuffle(w)
    return item("Je rijdt %d uur naar je vakantieadres en neemt ongeveer elke 2 uur een pauze. Hoeveel pauzes neem je onderweg minstens?" % hrs, a, w[:3],
                "Elke 2 uur een pauze van een kwartier: bij %d uur rijden zijn dat er minstens %d." % (hrs, n))


PHONE = [("Je staat stil voor een rood verkeerslicht en wilt een bericht lezen.", "Niet doen, ook bij stilstand voor een rood licht mag je de telefoon niet vasthouden"),
         ("Je navigatie zit in een houder en je wilt de route bekijken.", "Even kijken mag, maar niet met de telefoon in je hand"),
         ("Je staat in de file op de autosnelweg en je telefoon gaat.", "Niet opnemen met de telefoon in je hand; handsfree of later terugbellen"),
         ("Je wilt een belangrijk bericht beantwoorden.", "Eerst op een veilige plek stoppen en de motor uitzetten"),
         ("Je passagier wil je laten zien wat er op zijn telefoon staat.", "Niet kijken en je op de weg blijven richten")]


def phone(R, lv):
    sit, a = R.choice(PHONE)
    w = pick3(R, [x[1] for x in PHONE] + ["Snel typen, dat mag als je langzaam rijdt", "De telefoon op je schoot leggen en tikken"], a)
    return item("%s Wat is juist?" % sit, a, w, "Een telefoon vasthouden tijdens het rijden is verboden, ook bij stilstand in het verkeer.")


TIRED = [("Je gaapt steeds en je ogen worden zwaar.", "Op een veilige plek stoppen en rusten"),
         ("Je hebt al drie uur gereden zonder pauze.", "Een pauze nemen van minstens een kwartier"),
         ("Je hebt net een geel-gestickerd slaapmiddel genomen.", "Niet rijden en de bijsluiter lezen"),
         ("Je hebt twee biertjes op en moet nog naar huis.", "De auto laten staan en ander vervoer nemen"),
         ("Je mist een afslag en weet niet meer hoe je hier kwam.", "Bij de eerste veilige plek stoppen, want je bent waarschijnlijk te moe")]


def tired(R, lv):
    sit, a = R.choice(TIRED)
    w = pick3(R, [x[1] for x in TIRED] + ["Het raam openzetten en doorrijden", "Harde muziek aanzetten en doorrijden", "Sterke koffie drinken en direct doorrijden"], a)
    return item("%s Wat doe je?" % sit, a, w, "Moe, onder invloed of afgeleid rijden is gevaarlijk. Stop, rust of laat de auto staan.")


# ================================================================ gevaarherkenning
ROADS = [("binnen de bebouwde kom", 50), ("in een 30-zone", 30), ("buiten de bebouwde kom", 80), ("op de autosnelweg", 100)]
HZ = {
    "remmen": [
        ("Een kind rent tussen geparkeerde auto’s door vlak voor je de weg op.", "kom"),
        ("De auto vlak voor je remt ineens hard.", "alle"),
        ("Een fietser slingert vlak voor je de weg op.", "kom"),
        ("Vlak voor je steekt een voetganger over zonder te kijken.", "kom"),
        ("Een auto uit een uitrit rijdt vlak voor je de weg op.", "kom"),
        ("Vlak voor je springt een ree de weg op.", "buiten"),
        ("Het verkeer voor je staat plotseling stil in een file.", "snelweg"),
        ("Een tegenligger komt half op jouw weghelft om een fietser in te halen.", "buiten"),
        ("Een bal rolt vlak voor je de weg op en er rent een kind achteraan.", "kom"),
        ("Een scooter vlak voor je valt op het natte wegdek.", "kom"),
        ("Een geparkeerde auto vlak voor je zwaait ineens zijn portier open.", "kom"),
        ("Een voetganger stapt vlak voor je tussen twee bestelbusjes de weg op.", "kom"),
        ("Een auto van rechts negeert de haaientanden en rijdt vlak voor je het kruispunt op.", "kom"),
        ("Een kind fietst vlak voor je zonder te kijken een uitrit uit.", "kom"),
        ("Een hond rent ineens vlak voor je de weg op.", "kom"),
        ("Een auto voor je slaat zonder richting aan te geven abrupt rechtsaf en remt hard.", "alle"),
        ("Vlak voor je verliest een vrachtauto een deel van zijn lading op de weg.", "buiten"),
        ("Een fietser van links rijdt vlak voor je het gelijkwaardige kruispunt op.", "kom"),
        ("Een tegenligger slaat vlak voor je linksaf je weg af.", "buiten"),
        ("De auto op de rechterstrook naast je gaat ineens vlak voor je naar links.", "snelweg"),
        ("Op korte afstand voor je ligt een omgevallen fiets op de rijbaan.", "kom"),
        ("Een auto voegt vlak voor je in en remt meteen.", "snelweg"),
        ("Vlak voor je rijdt een trekker vanaf het erf de weg op.", "buiten"),
    ],
    "gas loslaten": [
        ("Verderop spelen kinderen met een bal op de stoep.", "kom"),
        ("Een bus staat verderop bij de halte en mensen stappen uit.", "kom"),
        ("Je nadert een onoverzichtelijk kruispunt waar heggen het zicht wegnemen.", "kom"),
        ("Een fietser voor je kijkt achterom en lijkt linksaf te willen.", "kom"),
        ("Verderop staat een bord met overstekend wild en het wordt schemerig.", "buiten"),
        ("Ver voor je lichten remlichten op in de file.", "snelweg"),
        ("Een auto op de invoegstrook naast je lijkt te willen invoegen.", "snelweg"),
        ("Verderop staat een vrachtauto met knipperende richtingaanwijzer langs de weg.", "buiten"),
        ("Een oudere voetganger staat aarzelend aan de stoeprand.", "kom"),
        ("De weg voor je ligt vol bladeren en het heeft geregend.", "buiten"),
        ("Verderop rijdt een tractor die modder op de weg achterlaat.", "buiten"),
        ("Je ziet verderop een geparkeerde auto waarvan het portier open lijkt te gaan.", "kom"),
        ("Verderop fietsen twee kinderen naast elkaar en een van hen zwalkt.", "kom"),
        ("Je nadert een school en het is net uit.", "kom"),
        ("Verderop staat een vuilniswagen en er lopen mensen omheen.", "kom"),
        ("Een auto voor je rijdt erg langzaam en lijkt een parkeerplaats te zoeken.", "kom"),
        ("Verderop staat een ijscokar met kinderen ernaast.", "kom"),
        ("Je nadert een zebrapad waar een moeder met een kinderwagen staat.", "kom"),
        ("Verderop wordt de weg smaller door wegwerkzaamheden.", "buiten"),
        ("Een tegenligger rijdt verderop met grootlicht en je ziet de berm slecht.", "buiten"),
        ("Verderop loopt een groep wielrenners in de berm hun fietsen te repareren.", "buiten"),
        ("Je nadert een bocht waar je niet omheen kunt kijken.", "buiten"),
        ("Verderop staat een auto met alarmlichten op de vluchtstrook.", "snelweg"),
        ("Verderop wordt op een matrixbord een lagere snelheid aangegeven.", "snelweg"),
        ("Verderop ligt een plas water op de rijbaan na een flinke bui.", "snelweg"),
        ("Verderop rijdt een fietser zonder licht in de schemering.", "kom"),
        ("Verderop steken een paar eenden de weg over naar een sloot.", "buiten"),
        ("Een bal rolt verderop van een grasveld richting de straat.", "kom"),
    ],
    "niets": [
        ("De weg voor je is vrij en overzichtelijk.", "alle"),
        ("Een fietser rijdt op het vrijliggende fietspad naast de weg in dezelfde richting.", "kom"),
        ("Voor je rijdt een auto op ruime afstand met dezelfde snelheid.", "alle"),
        ("Een voetganger loopt op de stoep van de weg af.", "kom"),
        ("Een auto achter je houdt ruim afstand.", "alle"),
        ("Op de linkerstrook haalt een auto je rustig in.", "snelweg"),
        ("In de verte staat een geparkeerde auto ver van de weg op een parkeerplaats.", "buiten"),
        ("Een fietser wacht netjes stil achter de haaientanden van een zijweg.", "kom"),
        ("Op het trottoir wandelt een man met een hond aan een korte lijn.", "kom"),
        ("Een tegenligger rijdt rustig op zijn eigen weghelft.", "buiten"),
        ("Een auto uit een zijweg staat al stil voor de haaientanden en wacht.", "alle"),
        ("De vrachtauto voor je rijdt rechts en jij rijdt rustig op de middelste strook.", "snelweg"),
        ("De weg is droog, recht en er is verder geen verkeer.", "alle"),
        ("Een bus rijdt in de andere richting voorbij.", "kom"),
        ("Een tractor staat stil op een erf ver van de weg.", "buiten"),
    ],
}
FIT = {"kom": {"binnen de bebouwde kom", "in een 30-zone"}, "buiten": {"buiten de bebouwde kom"}, "snelweg": {"op de autosnelweg"},
       "alle": {r for r, _ in ROADS}}
WHY = {"remmen": "Het gevaar is direct en dichtbij. Je moet remmen om een ongeluk te voorkomen.",
       "gas loslaten": "Er is een mogelijk gevaar, maar nog niet direct. Door gas los te laten ben je klaar om te remmen.",
       "niets": "Er is geen gevaar en je rijdt niet te hard. Je hoeft niets te doen."}


HCTX = ["", "Het is droog weer.", "Het is midden op de dag.", "Je rijdt alleen in de auto.", "Je hebt een passagier naast je.", "Het is zaterdagochtend.",
        "Er is weinig verkeer.", "Het is druk op de weg.", "Het regent een beetje."]


def hazard(R, lv):
    want = R.choice(["remmen", "remmen", "gas loslaten", "gas loslaten", "niets"])
    road, lim = R.choice(ROADS)
    opts = [h for h, tag in HZ[want] if road in FIT[tag]]
    if not opts:
        return None
    sit = R.choice(opts)
    over = R.random() < 0.2
    v = lim + (R.choice([5, 10, 15, 20]) if over else R.choice([0, 0, -5, -10]) if lim > 30 else R.choice([0, -5]))
    sit = (R.choice(HCTX) + " " + sit).strip()
    a = want
    why = WHY[want]
    if over and want == "niets":
        a = "gas loslaten"
        why = "Er is geen direct gevaar, maar je rijdt %d km/h waar %d km/h mag. Je moet dus gas loslaten." % (v, lim)
    a = cap(a)
    w = [x for x in ["Remmen", "Gas loslaten", "Niets", "Gas geven"] if x != a]
    return item("Je rijdt %d km/h %s (maximaal %d km/h). %s Wat doe je?" % (v, road, lim, sit), a, w, why)


H_QA = [
    ("Welke drie antwoorden kun je kiezen bij gevaarherkenning in het CBR-examen?", "Remmen, gas loslaten of niets", ["Links, rechts of rechtdoor", "Ja, nee of misschien", "Toeteren, knipperen of remmen"],
     "Bij gevaarherkenning kies je tussen remmen, gas loslaten en niets. Je hebt maar een paar seconden de tijd."),
    ("Wanneer kies je bij gevaarherkenning voor remmen?", "Als er een direct gevaar is waarvoor je je snelheid meteen moet verlagen",
     ["Als je een bord ziet", "Altijd bij een kruispunt", "Als er een auto achter je rijdt"],
     "Remmen kies je als je direct je snelheid moet verlagen om een gevaarlijke situatie te voorkomen."),
    ("Wanneer kies je bij gevaarherkenning voor gas loslaten?", "Als er een mogelijk gevaar is, maar nog niet direct",
     ["Als de weg helemaal vrij is", "Als je al stilstaat", "Als je wilt inhalen"],
     "Gas loslaten kies je als je moet opletten voor een mogelijk gevaar of als je iets te hard rijdt."),
    ("Wanneer kies je bij gevaarherkenning voor niets?", "Als er geen gevaar is en je de juiste snelheid rijdt",
     ["Als je twijfelt", "Als er een kind op de weg rent", "Als de auto voor je remt"],
     "Niets kies je als je je snelheid kunt houden: er is geen gevaar en je rijdt niet te hard."),
    ("Wat kies je als je zonder gevaar 10 km/h te hard rijdt?", "Gas loslaten", ["Niets", "Remmen", "Gas geven"],
     "Rijd je te hard, dan kies je minstens gas loslaten, ook als er geen direct gevaar is."),
    ("Waarom is het belangrijk ver vooruit te kijken?", "Zo zie je gevaren op tijd en kun je rustig reageren",
     ["Zo kun je harder rijden", "Zo hoef je minder in je spiegels te kijken", "Dat is niet belangrijk"],
     "Wie ver vooruit kijkt, ziet gevaren eerder en hoeft minder plotseling te remmen."),
]
H_TF = [
    "bij gevaarherkenning kies je tussen remmen, gas loslaten en [niets|toeteren|uitwijken|gas geven]",
    "bij een direct gevaar vlak voor je kies je [remmen|gas loslaten|niets|gas geven]",
    "bij een mogelijk gevaar dat nog niet direct is, kies je [gas loslaten|remmen|niets|gas geven]",
    "als je te hard rijdt zonder gevaar, kies je [gas loslaten|niets|remmen|gas geven]",
    ("kinderen die met een bal op de stoep spelen zijn een mogelijk gevaar", "kinderen op de stoep zijn nooit een gevaar"),
    ("een bus die bij de halte staat, vraagt extra oplettendheid", "een bus bij de halte vraagt geen extra oplettendheid"),
]

# ================================================================ verlichting, weer, pech en ongevallen
L_QA = [
    ("Wanneer mag je je mistachterlicht aanzetten?", "Als het zicht door mist of sneeuwval minder is dan 50 meter", ["Altijd als het donker is", "Bij regen", "Als je een aanhanger hebt"],
     "Het mistachterlicht mag je alleen gebruiken als het zicht door mist of sneeuwval minder is dan 50 meter. Anders verblind je de bestuurder achter je."),
    ("Wanneer mag je geen grootlicht voeren?", "Als je een tegenligger of voorligger hebt die erdoor verblind kan worden",
     ["Buiten de bebouwde kom", "Op een donkere weg zonder ander verkeer", "Op een onverlichte weg"],
     "Grootlicht verblindt anderen. Schakel naar dimlicht bij tegenliggers, voorliggers en ander verkeer."),
    ("Welke verlichting gebruik je bij duisternis binnen de bebouwde kom?", "Dimlicht", ["Grootlicht", "Alleen stadslicht", "Mistachterlicht"],
     "Bij duisternis en slecht zicht rijd je met dimlicht."),
    ("Wat is de minimale profieldiepte van autobanden?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"],
     "De wettelijke minimale profieldiepte is 1,6 mm. Met meer profiel heb je betere grip op nat wegdek."),
    ("Wat doe je eerst als je pech hebt op een gewone weg?", "Alarmlichten aanzetten en de auto zo veilig mogelijk neerzetten",
     ["Direct onder de auto kijken", "Midden op de weg blijven staan", "Je grootlicht aanzetten"],
     "Zet je alarmlichten aan, zet de auto zo ver mogelijk aan de kant en trek een veiligheidshesje aan."),
    ("Waar ga je staan bij pech op de autosnelweg?", "Achter de vangrail, ver van het verkeer", ["Naast de auto op de vluchtstrook", "Voor de auto", "In de auto met de gordel af"],
     "Bij pech op de autosnelweg ga je achter de vangrail staan. Rijkswaterstaat raadt af een gevarendriehoek op de autosnelweg te plaatsen."),
    ("Welk nummer bel je bij een ongeluk met gewonden?", "112", ["0900-8844", "911", "1400"],
     "Bij spoed, zoals een ongeluk met gewonden, bel je 112."),
    ("Wat moet je doen als je betrokken bent bij een ongeluk?", "Stoppen, hulp verlenen en je gegevens uitwisselen",
     ["Doorrijden als de schade klein is", "Alleen je verzekering bellen", "De auto direct wegslepen"],
     "Doorrijden na een ongeluk is strafbaar. Stop, help waar nodig en wissel je gegevens uit, bijvoorbeeld met het Europees schadeformulier."),
    ("Hoe reanimeer je een volwassene?", "30 keer borstcompressie en 2 keer beademen", ["15 keer borstcompressie en 1 keer beademen", "5 keer beademen en dan stoppen", "Alleen de benen omhoog leggen"],
     "Bij reanimatie wissel je 30 borstcompressies af met 2 beademingen, tot hulp of een AED er is."),
    ("Je remt hard in een auto met ABS. Wat doe je?", "Hard op de rem blijven trappen en blijven sturen", ["Pompend remmen", "De rem loslaten zodra je het geratel voelt", "De handrem gebruiken"],
     "Met ABS blijf je hard remmen; de auto blijft bestuurbaar. Het geratel in het pedaal is normaal."),
    ("Je krijgt pech in een tunnel. Wat doe je?", "Alarmlichten aan, motor uit, met het hesje aan via de vluchtdeur de tunnel uit",
     ["In de auto blijven wachten met de motor aan", "Keren en terugrijden", "Op de rijstrook blijven staan en bellen"],
     "In een tunnel zet je de motor uit, laat je de sleutel zitten en ga je via de dichtstbijzijnde nooduitgang naar buiten."),
]
L_TF = [
    "het mistachterlicht mag je alleen gebruiken als het zicht minder is dan [50|200|500|1000] meter",
    "bij duisternis binnen de bebouwde kom rijd je met [dimlicht|grootlicht|mistachterlicht|alleen stadslicht]",
    "de minimale profieldiepte van autobanden is [1,6|0,5|3|5] mm",
    "bij pech op de autosnelweg ga je [achter de vangrail|naast de auto|voor de auto|in de auto zonder gordel] staan",
    "bij een ongeluk met gewonden bel je [112|911|1400|0900-8844]",
    "bij reanimatie geef je [30|15|10|50] borstcompressies en dan 2 beademingen",
    "met ABS blijf je bij een noodstop [hard remmen en sturen|pompend remmen|de rem loslaten|de handrem gebruiken]",
    ("doorrijden na een ongeluk is strafbaar", "doorrijden na een ongeluk mag als de schade klein is"),
    ("grootlicht doe je uit als je een tegenligger tegemoetkomt", "grootlicht mag je aanhouden als een tegenligger nog ver weg is en knippert"),
]


def light_scene(R, lv):
    vis = R.choice([30, 40, 80, 150, 300])
    dark = R.random() < 0.5
    fog = vis < 50
    a = "Dimlicht en mistachterlicht" if fog else "Dimlicht, zonder mistachterlicht"
    w = ["Dimlicht en mistachterlicht", "Dimlicht, zonder mistachterlicht", "Grootlicht en mistachterlicht", "Alleen stadslicht"]
    w = [x for x in w if x != a]
    return item("Het is %s en het zicht is door mist ongeveer %d meter. Welke verlichting gebruik je?" % ("donker" if dark else "overdag", vis), a, w,
                "Bij slecht zicht rijd je met dimlicht. Het mistachterlicht mag alleen bij een zicht van minder dan 50 meter.")


def tread(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 2.5, 3.0, 4.0])
    ok = mm >= 1.6
    a = "Ja, het profiel is niet minder dan 1,6 mm" if ok else "Nee, het profiel is minder dan 1,6 mm"
    w = ["Ja, het profiel is niet minder dan 1,6 mm", "Nee, het profiel is minder dan 1,6 mm", "Ja, profiel maakt niet uit", "Nee, het profiel moet minstens 5 mm zijn"]
    w = [x for x in w if x != a]
    return item("De profieldiepte van je band is %s mm. Mag je er nog mee rijden?" % d(mm), a, w,
                "De wettelijke grens is 1,6 mm. Met minder profiel is de grip op nat wegdek veel slechter.")


CRASH = [("Je ziet een ongeluk gebeuren; een bestuurder is gewond.", "Je eigen auto veilig neerzetten, alarmlichten aan en 112 bellen"),
         ("Je tikt bij het inparkeren een andere auto aan en de eigenaar is er niet.", "Je gegevens achterlaten of de politie inlichten"),
         ("Na een kleine aanrijding is niemand gewond en de auto’s kunnen rijden.", "De auto’s aan de kant zetten en een schadeformulier invullen"),
         ("Iemand ligt bewusteloos en ademt niet normaal.", "112 bellen en starten met reanimatie: 30 keer borstcompressie, 2 keer beademen"),
         ("Je auto valt stil op de autosnelweg.", "Naar de vluchtstrook, alarmlichten aan en achter de vangrail wachten op hulp")]


def crash(R, lv):
    sit, a = R.choice(CRASH)
    w = pick3(R, [x[1] for x in CRASH] + ["Doorrijden, want je bent niet schuldig", "Midden op de weg blijven staan en de schade bekijken"], a)
    return item("%s Wat doe je?" % sit, a, w, "Zorg eerst voor veiligheid, help waar nodig en bel bij gewonden 112. Doorrijden na een ongeluk is strafbaar.")


LAMP = [("Er komt een tegenligger aan op een onverlichte weg.", "Dimlicht"), ("Je rijdt ’s nachts 50 meter achter een andere auto.", "Dimlicht"),
        ("Je rijdt ’s nachts op een onverlichte weg zonder ander verkeer.", "Grootlicht mag"), ("Het is donker en je rijdt binnen de bebouwde kom.", "Dimlicht"),
        ("Je rijdt overdag een lange tunnel in.", "Dimlicht"), ("Het regent hard en het zicht is ongeveer 100 meter.", "Dimlicht"),
        ("Door zware sneeuwval zie je maar 30 meter ver.", "Dimlicht en mistachterlicht"), ("Je zet je auto ’s nachts stil langs een onverlichte weg buiten de kom.", "Parkeerlicht")]


def lamp(R, lv):
    sit, a = R.choice(LAMP)
    w = [x for x in ["Dimlicht", "Grootlicht mag", "Dimlicht en mistachterlicht", "Parkeerlicht", "Mistachterlicht zonder dimlicht"] if x != a]
    R.shuffle(w)
    return item("%s Welke verlichting voer je?" % sit, a, w[:3],
                "Dimlicht bij duisternis en slecht zicht. Grootlicht alleen als je niemand verblindt. Mistachterlicht alleen bij minder dan 50 meter zicht.")


def fogspeed(R, lv):
    vis = R.choice([20, 30, 40, 50, 60, 70, 80, 100, 120])
    best = None
    for v in (20, 30, 40, 50, 60, 70, 80):
        if v / 3.6 + (v / 10) ** 2 / 2 <= vis:
            best = v
    if not best:
        return None
    a = "%d km/h" % best
    w = ["%d km/h" % x for x in (20, 30, 40, 50, 60, 70, 80, 90) if x != best]
    w = near(R, w, a)
    st = best / 3.6 + (best / 10) ** 2 / 2
    return item("Door mist zie je maar %d meter ver. Wat is de hoogste snelheid waarbij je nog binnen die afstand kunt stoppen? "
                "Reken met stopafstand = snelheid ÷ 3,6 + (snelheid ÷ 10)² ÷ 2." % vis, a, w,
                "Bij %d km/h is de stopafstand ongeveer %d meter; dat past binnen %d meter. Bij %d km/h zou het te lang zijn." % (best, round(st), vis, best + 10))


def triangle(R, lv):
    m = R.choice([5, 10, 15, 20, 30, 40, 50, 60])
    ok = m >= 30
    a = "Ja, minstens 30 meter achter de auto is goed" if ok else "Nee, zet hem minstens 30 meter achter de auto"
    w = ["Ja, minstens 30 meter achter de auto is goed", "Nee, zet hem minstens 30 meter achter de auto", "Ja, hij hoort vlak achter de auto",
         "Nee, hij hoort voor de auto"]
    w = [x for x in w if x != a]
    return item("Je hebt pech op een gewone weg buiten de bebouwde kom en zet je gevarendriehoek %d meter achter je auto. Is dat goed?" % m, a, w,
                "Plaats een gevarendriehoek op minstens 30 meter achter je auto, zodat het verkeer op tijd gewaarschuwd wordt.")


UNITS = [
    U("rijbewijs-2todrive-en-beginnersregeling", 9, "Rijbewijs B, 2toDrive, beginnersregeling en APK", "Rijbewijs en beginnersregeling",
      "Theorie-examen auto oefenen: rijbewijs B vanaf 18, 2toDrive en de eisen aan een coach, de beginnersperiode en strafpunten, geldigheid van het theorie-examen, verzekering en APK. 1000 vragen.",
      "18 jaar, of 17 met een coach", "Wie coach mag zijn bij 2toDrive, hoe lang je beginner bent, wat twee strafpunten betekenen, en wanneer de APK nodig is.",
      "Regels voor het rijbewijs B: 2toDrive, beginnersregeling met strafpunten, verzekering en APK",
      ["Zelfstandig rijden mag vanaf <b>18 jaar</b>. Met <b>2toDrive</b> rijd je vanaf 17 met een coach van minstens 27 jaar die minstens 5 jaar een rijbewijs heeft.",
       "De <b>beginnersperiode</b> duurt 5 jaar. Twee <b>strafpunten</b> in die tijd maken je rijbewijs ongeldig. Je alcohollimiet is 0,2 promille.",
       "Je auto is minstens <b>WA</b> verzekerd en gaat na 4 jaar voor het eerst naar de <b>APK</b>."],
      [("Je oom is 30 jaar en heeft 3 jaar zijn rijbewijs. Mag hij je 2toDrive-coach zijn?", ["Een coach moet minstens 5 jaar een rijbewijs hebben"], "Nee")],
      ["Denken dat elke volwassene je coach mag zijn.", "Vergeten dat de beginnersperiode 5 jaar duurt.", "Na het theorie-examen te lang wachten met het praktijkexamen."],
      [("Hoe lang is mijn theorie-examen geldig?", "1,5 jaar. Binnen die tijd moet je slagen voor het praktijkexamen."),
       ("Wat is een strafpunt?", "Beginners krijgen een strafpunt voor bepaalde zware verkeersovertredingen. Bij twee strafpunten binnen 5 jaar wordt het rijbewijs ongeldig.")],
      dict(qa=R_QA, tf=R_TF, topic="het rijbewijs", w_roman=4, w_count=3),
      [(16, ctx(coach, [""])), (14, ctx(apk, GEN2)), (12, ctx(beginner, [""])), (14, theory_valid), (12, license_valid), (14, age_when)]),
    U("alcohol-drugs-telefoon-en-vermoeidheid", 10, "Alcohol, drugs, medicijnen, telefoon en vermoeidheid", "Alcohol, telefoon en vermoeidheid",
      "Theorie-examen auto oefenen: alcohollimieten 0,5 en 0,2 promille, hoe lang afbraak duurt, medicijnen met gele sticker, drugs, telefoon in de hand, handsfree bellen en pauzes. 1000 vragen.",
      "0,5 promille, beginners 0,2", "Wanneer je wel of niet mag rijden na alcohol, hoe lang afbraak duurt, waarom je telefoon weg moet en wanneer je pauze neemt.",
      "Alcohol, drugs en medicijnen in het verkeer, het verbod op het vasthouden van een telefoon en vermoeidheid",
      ["De alcohollimiet is <b>0,5 promille</b>, voor <b>beginners 0,2 promille</b>. Je lichaam breekt ongeveer één glas per <b>anderhalf uur</b> af.",
       "Een <b>telefoon vasthouden</b> is verboden tijdens het rijden, ook voor een rood licht of in de file.",
       "Neem op een lange rit ongeveer elke <b>2 uur</b> een pauze. Bij gapen en zware ogen stop je."],
      [("Je hebt 3 glazen bier op. Hoe lang duurt het ongeveer tot alles afgebroken is?", ["Eén glas per anderhalf uur", "3 × 1,5 = 4,5"], "Ongeveer 4,5 uur")],
      ["Denken dat koffie je sneller nuchter maakt.", "Een bericht lezen terwijl je voor een rood licht staat.", "Doorrijden terwijl je steeds gaapt."],
      [("Hoeveel mag ik drinken als beginner?", "Je mag hoogstens 0,2 promille hebben. Dat bereik je al snel, dus het beste is niet drinken als je rijdt."),
       ("Mag ik mijn telefoon als navigatie gebruiken?", "Ja, in een houder. Je mag hem tijdens het rijden niet vasthouden.")],
      dict(qa=A_QA, tf=A_TF, topic="alcohol, telefoon en vermoeidheid", w_roman=2, w_count=1),
      [(16, ctx(sober, GEN2)), (18, ctx(limit, GEN2)), (10, ctx(phone, GEN2)), (10, ctx(tired, GEN2)), (18, ctx(sober_time, [""])), (18, ctx(breath, GEN2)),
       (12, ctx(pauses, GEN2)), (18, ctx(blind, GEN2))]),
    U("gevaarherkenning", 11, "Gevaarherkenning: remmen, gas loslaten of niets", "Gevaarherkenning",
      "Theorie-examen auto oefenen: gevaarherkenning zoals in het CBR-examen – kies in elke situatie remmen, gas loslaten of niets, binnen en buiten de bebouwde kom en op de autosnelweg. 1000 vragen.",
      "Direct gevaar: remmen. Mogelijk gevaar: gas los", "Herken direct en mogelijk gevaar in situaties binnen de kom, buiten de kom en op de autosnelweg, en let op je eigen snelheid.",
      "Gevaarherkenning: het juiste gedrag kiezen tussen remmen, gas loslaten en niets",
      ["Kies <b>remmen</b> als er een direct gevaar is waarvoor je meteen langzamer moet.",
       "Kies <b>gas loslaten</b> bij een mogelijk gevaar, of als je te hard rijdt.",
       "Kies <b>niets</b> als er geen gevaar is en je de juiste snelheid rijdt."],
      [("Je rijdt 50 km/h binnen de bebouwde kom. Verderop spelen kinderen met een bal op de stoep. Wat doe je?", ["Er is een mogelijk gevaar, maar nog niet direct"], "Gas loslaten")],
      ["Bij elk mogelijk gevaar meteen remmen.", "Niets kiezen terwijl je te hard rijdt.", "Alleen naar de auto voor je kijken in plaats van ver vooruit."],
      [("Hoeveel tijd heb ik bij gevaarherkenning op het examen?", "Maar een paar seconden per vraag. Hoe sneller je het goede antwoord geeft, hoe beter."),
       ("Wat als ik twijfel tussen remmen en gas loslaten?", "Vraag je af of het gevaar al direct is. Moet je nu snelheid minderen om een botsing te voorkomen, dan is het remmen.")],
      dict(qa=H_QA, tf=H_TF, topic="gevaarherkenning", w_qa=8, w_true=3, w_false=4, w_roman=1, w_count=1, w_cloze=3, w_fix=3),
      [(120, hazard)]),
    U("verlichting-weer-pech-en-ongevallen", 12, "Verlichting, banden, pech, tunnels en ongevallen", "Verlichting, pech en ongevallen",
      "Theorie-examen auto oefenen: dimlicht, grootlicht en mistachterlicht, profieldiepte, ABS, pech op de weg en in een tunnel, wat je doet bij een ongeluk en reanimatie. 1000 vragen.",
      "Mistachterlicht pas onder 50 meter zicht", "Welke verlichting je wanneer gebruikt, hoeveel profiel je banden moeten hebben, wat je doet bij pech en hoe je helpt bij een ongeluk.",
      "Verlichting en banden, gedrag bij pech, in tunnels en bij ongevallen",
      ["Rijd bij duisternis en slecht zicht met <b>dimlicht</b>. Het <b>mistachterlicht</b> mag alleen bij minder dan 50 meter zicht.",
       "Je banden hebben minstens <b>1,6 mm</b> profiel. Met <b>ABS</b> blijf je bij een noodstop hard remmen en sturen.",
       "Bij <b>pech</b>: alarmlichten aan, veilig neerzetten en op de autosnelweg achter de vangrail. Bij een ongeluk met gewonden bel je <b>112</b>."],
      [("Het zicht is door mist 40 meter. Welke verlichting gebruik je?", ["Bij slecht zicht dimlicht", "Onder 50 meter mag ook het mistachterlicht"], "Dimlicht en mistachterlicht")],
      ["Het mistachterlicht aanzetten bij gewone regen.", "Bij pech op de autosnelweg naast de auto blijven staan.", "Doorrijden na een kleine aanrijding."],
      [("Moet ik een gevarendriehoek in de auto hebben?", "In Nederland is dat niet verplicht, maar wel verstandig. Op de autosnelweg raadt Rijkswaterstaat af hem te plaatsen."),
       ("Wat doe ik bij een aanrijding zonder gewonden?", "Zet de auto’s veilig neer, wissel je gegevens uit en vul samen het Europees schadeformulier in.")],
      dict(qa=L_QA, tf=L_TF, topic="verlichting, pech en ongevallen", w_roman=2, w_count=1),
      [(16, ctx(light_scene, GEN2)), (14, ctx(tread, GEN2)), (14, ctx(crash, GEN2)), (20, ctx(lamp, GEN2)), (16, ctx(triangle, GEN2)), (18, ctx(fogspeed, GEN2))]),
]
