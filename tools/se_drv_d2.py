# -*- coding: utf-8 -*-
"""Körkortsteori B, del 2: väjningsregler och korsningar, hastighet och avstånd, omkörning och motorväg,
stanna och parkera (drv.py se trafikregler)."""
import drv
import se_drv_signs as S
from se_drv_d1 import ctx, pick3, GEN, WX, stop_dist, num
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("se", *a, **k)


VEH = [("en personbil", "personbilen"), ("en skåpbil", "skåpbilen"), ("en cyklist", "cyklisten"), ("en mopedförare", "mopedföraren"),
       ("en motorcyklist", "motorcyklisten"), ("en lastbil", "lastbilen"), ("en taxi", "taxin"), ("en buss", "bussen")]


def dec(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "")


# ================================================================ väjningsregler och korsningar
V_QA = [
    ("Vem har företräde i en korsning utan vägmärken, linjer eller signaler?", "Trafiken från höger", ["Trafiken från vänster", "Det största fordonet", "Den som kommer först"],
     "I en korsning utan märken gäller högerregeln: du har väjningsplikt mot fordon som kommer från höger, även cyklister och mopeder."),
    ("Har en cyklist från höger företräde enligt högerregeln?", "Ja", ["Nej, bilar går före cyklister", "Bara inom tättbebyggt område", "Bara om cyklisten räcker upp handen"],
     "Högerregeln gäller alla fordon, även cyklar och mopeder."),
    ("Du kör ut från en parkeringsplats på vägen. Vem har företräde?", "All trafik på vägen; du har väjningsplikt",
     ["Du, om du kommer från höger", "Bara bilar på vägen", "Ingen, du får köra direkt"],
     "Enligt utfartsregeln har den som kör ut från en parkeringsplats, en gård, en bensinstation eller en gång- och cykelbana väjningsplikt."),
    ("Du svänger vänster i en korsning. En mötande bil kör rakt fram. Vem kör först?", "Den mötande bilen", ["Du, eftersom du blinkar", "Du, eftersom du kom först", "Den som kommer från höger"],
     "Den som svänger vänster har väjningsplikt mot mötande trafik som kör rakt fram eller svänger höger."),
    ("När har du väjningsplikt mot gående vid ett obevakat övergångsställe?", "När de är ute på eller på väg ut på övergångsstället",
     ["Bara när de redan är mitt på vägen", "Bara när det är barn", "Aldrig, bilar har företräde"],
     "Vid ett obevakat övergångsställe har du väjningsplikt mot gående som är ute på eller på väg ut på det."),
    ("Vad gäller vid en obevakad cykelöverfart?", "Du har väjningsplikt mot cyklister och mopedförare som är ute på eller på väg ut på överfarten",
     ["Cyklisterna har alltid väjningsplikt mot dig", "Den gäller bara på natten", "Du ska tuta för att varna"],
     "Vid en obevakad cykelöverfart har du väjningsplikt mot cyklister och förare av moped klass II som är på väg ut på den."),
    ("En buss blinkar för att köra ut från en hållplats på en väg med 50 km/h. Vad gör du?", "Sänker farten och stannar om det behövs så att bussen kan köra ut",
     ["Kör förbi snabbt innan bussen kör", "Tutar", "Kör om bussen"],
     "På vägar med högst 50 km/h ska du sänka farten och vid behov stanna, så att bussen kan köra ut från hållplatsen."),
    ("Ett utryckningsfordon med blåljus och siren kommer bakifrån. Vad gör du?", "Lämnar fri väg utan att utsätta andra för fara",
     ["Kör vidare eftersom du har företräde", "Tvärstannar mitt i körfältet", "Ökar farten så att det inte kör om"],
     "Ett utryckningsfordon med blåljus och siren ska du lämna fri väg. Gör det lugnt och säkert."),
    ("En person med vit käpp vill gå över vägen. Vad gör du?", "Lämnar företräde åt personen", ["Tutar som varning", "Kör sakta runt personen", "Kör vidare om det inte finns något övergångsställe"],
     "En gående med vit käpp eller ledarhund ska du alltid lämna företräde."),
    ("Har en spårvagn företräde när du korsar spåret?", "Ja, som regel ska du lämna spårvagnen företräde", ["Nej, aldrig", "Bara om spårvagnen kommer från höger", "Bara på natten"],
     "Fordon som korsar en spårväg ska som regel lämna spårvagnen företräde. Undantag är om spårvagnen själv har väjnings- eller stopplikt."),
    ("Du svänger höger och en cyklist till höger om dig kör rakt fram på cykelbanan. Vem kör först?", "Cyklisten", ["Du, eftersom du blinkar", "Den som kom först", "Du, eftersom bilen är snabbare"],
     "När du svänger ska du lämna företräde åt cyklister och gående som korsar vägen du svänger in på. Titta i spegeln och över axeln."),
    ("Du kör ut från en gång- och cykelbana med moped. Vem har företräde?", "Trafiken på vägen; du har väjningsplikt", ["Du, eftersom du kommer från höger", "Den som är störst", "Ingen"],
     "Den som kör ut från en gång- och cykelbana har väjningsplikt mot trafiken på vägen."),
]
V_TF = [
    "i en korsning utan märken gäller [högerregeln|vänsterregeln|huvudledsregeln|stopplikt]",
    "högerregeln gäller även [cyklister och mopeder|bara bilar|bara lastbilar|bara på natten]",
    "den som kör ut från en parkeringsplats har [väjningsplikt|företräde|stopplikt|alltid grönt]",
    "den som svänger vänster har väjningsplikt mot mötande som [kör rakt fram|står still|parkerar|svänger vänster]",
    "vid ett obevakat övergångsställe har du väjningsplikt mot gående som är [på väg ut på det|på andra sidan vägen|på trottoaren långt bort|i en bil]",
    "vid en obevakad cykelöverfart har du väjningsplikt mot [cyklister på väg ut på den|alla bilar|bussar|gående på trottoaren]",
    "på vägar med högst [50|70|30|90] km/h ska du låta en buss köra ut från hållplatsen",
    "ett utryckningsfordon med blåljus och siren ska du [lämna fri väg|köra ifrån|stanna framför|tuta åt]",
    "en gående med vit käpp ska du [alltid lämna företräde|bara släppa fram vid övergångsställe|aldrig släppa fram|tuta åt]",
    "fordon som korsar en spårväg ska som regel lämna [spårvagnen|cyklisten|bussen|lastbilen] företräde",
    ("cyklister från höger har företräde enligt högerregeln", "cyklister från höger ska alltid lämna bilar företräde"),
    ("utfartsregeln gäller också när du kör ut från en bensinstation", "utfartsregeln gäller bara parkeringshus"),
]
SIDES = ["höger", "vänster"]


def xing(R, lv):
    who, the = R.choice(VEH + [("en spårvagn", "spårvagnen")])
    side = R.choice(SIDES)
    me = R.choice(["köra rakt fram", "svänga höger", "svänga vänster"])
    if who == "en spårvagn":
        a, why = "Spårvagnen", "Den som korsar en spårväg ska som regel lämna spårvagnen företräde."
    elif side == "höger":
        a, why = cap(the), "I en korsning utan märken gäller högerregeln, även för cyklister och mopeder."
    else:
        a, why = "Du", "%s kommer från vänster. Med högerregeln är det %s som ska lämna dig företräde." % (cap(who), the)
    w = pick3(R, ["Du", cap(the), "Den som kom först till korsningen", "Det största fordonet", "Den som kör fortast"], a)
    return item("Du närmar dig en korsning utan märken, linjer eller signaler och ska %s. Från %s kommer %s. Vem har företräde?" % (me, side, who), a, w, why)


EXIT = [("du kör ut från en parkeringsplats", "Du har väjningsplikt mot all trafik", "Utfartsregeln: den som kör ut från en parkeringsplats har väjningsplikt."),
        ("du kör ut från en gård", "Du har väjningsplikt mot all trafik", "Utfartsregeln gäller också när du kör ut från en gård."),
        ("du kör ut från ett gångfartsområde", "Du har väjningsplikt mot all trafik", "Den som kör ut från ett gångfartsområde har väjningsplikt."),
        ("du kör ut från en bensinstation", "Du har väjningsplikt mot all trafik", "Utfartsregeln gäller vid utfart från bensinstationer."),
        ("du kör ut från en skogsväg utan beläggning", "Du har väjningsplikt mot all trafik", "Den som kör ut från en terrängväg eller en väg utan beläggning har väjningsplikt."),
        ("du backar ut från en parkeringsruta", "Du ska släppa förbi all trafik", "Den som backar eller kör ut från en parkering ska släppa förbi all trafik.")]


def exits(R, lv):
    sit, a, why = R.choice(EXIT)
    who = R.choice(["en cyklist från vänster", "en bil från vänster", "en gående på trottoaren", "en moped från vänster", "en bil från höger", "en buss från höger"])
    w = pick3(R, ["Du, eftersom du kommer från höger", "Du, eftersom du var där först", "Du, eftersom den andra kör långsamt", "Du, om du blinkar"], a)
    return item("%s. Det kommer %s. Vem har företräde?" % (cap(sit), who), a, w, why)


TURN = [("Du svänger höger. Till höger om dig kör en cyklist rakt fram på cykelbanan.", "Cyklisten kör först"),
        ("Du svänger vänster. En mötande bil kör rakt fram.", "Den mötande bilen kör först"),
        ("Du svänger vänster. En mötande bil svänger höger in på samma väg.", "Den mötande bilen kör först"),
        ("Du svänger höger. På vägen du svänger in på går en fotgängare över.", "Fotgängaren går först"),
        ("Du kör rakt fram. En mötande bil vill svänga vänster framför dig.", "Du kör först, eftersom du kör rakt fram"),
        ("Du svänger vänster. Bakom dig vill en motorcykel köra om till vänster.", "Du tittar i backspegeln och låter motorcykeln passera först")]


def turning(R, lv):
    sit, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Du kör först, eftersom du blinkar", "Den som kom först kör först"], a)
    return item(sit + " Vem kör först?", a, w,
                "Den som svänger lämnar företräde åt mötande trafik som kör rakt fram eller svänger höger, och åt gående och cyklister som korsar vägen.")


SIGNSIT = [("", "en korsning utan märken eller linjer"), ("hl", "en korsning där du kör på huvudled"),
           ("vp", "en korsning där det står väjningsplikt och finns en väjningslinje vid din väg")]
DIRS = {"höger": "från höger", "vänster": "från vänster", "mot": "från andra hållet (mötande)"}


def pair_xing(R, lv):
    sg, where = R.choice(SIGNSIT)
    pos = R.choice(["höger", "vänster", "mot"])
    me = R.choice(["rakt fram", "höger", "vänster"])
    other = R.choice(["rakt fram", "höger", "vänster"])
    who, the = R.choice(VEH)
    if pos == "mot":
        if me == "vänster" and other != "vänster":
            a, why = cap(the), "Ni kör på samma väg. Den som svänger vänster lämnar företräde åt mötande som kör rakt fram eller svänger höger."
        elif other == "vänster" and me != "vänster":
            a, why = "Du", "Ni kör på samma väg. %s svänger vänster och ska lämna dig företräde." % cap(the)
        else:
            return None
    elif sg == "hl":
        a, why = "Du", "Du kör på huvudled, så trafiken från de anslutande vägarna har väjningsplikt mot dig."
    elif sg == "vp":
        a, why = cap(the), "Vid din väg står väjningsplikt, så du lämnar företräde åt trafiken på den andra vägen."
    elif pos == "höger":
        a, why = cap(the), "Högerregeln gäller: trafik från höger har företräde, även cyklister och mopeder."
    else:
        a, why = "Du", "%s kommer från vänster. Med högerregeln är det du som har företräde." % cap(the)
    mv = {"rakt fram": "köra rakt fram", "höger": "svänga höger", "vänster": "svänga vänster"}
    w = pick3(R, ["Du", cap(the), "Den som kom först", "Det största fordonet", "Den som blinkar"], a)
    return item("Du närmar dig %s och ska %s. %s kommer %s och ska %s. Vem kör först?" % (where, mv[me], cap(who), DIRS[pos], mv[other]), a, w, why)


PED = [("En gående står vid kanten av ett obevakat övergångsställe och tittar ut på vägen.", "Stannar och låter den gående gå över"),
       ("Ett barn springer ut på ett obevakat övergångsställe precis framför dig.", "Bromsar och stannar"),
       ("En bil i körfältet bredvid har stannat före ett övergångsställe.", "Stannar också, eftersom någon kan gå ut framför bilen"),
       ("En cyklist är på väg ut på en obevakad cykelöverfart från höger.", "Lämnar företräde åt cyklisten"),
       ("En gående står på trottoaren långt från övergångsstället och pratar i telefon.", "Kör vidare försiktigt"),
       ("Vid ett bevakat övergångsställe visar din signal grönt, och en gående går mot rött.", "Är beredd att stanna och låter bli att tuta i onödan")]


def peds(R, lv):
    sit, a = R.choice(PED)
    w = pick3(R, [x[1] for x in PED] + ["Tutar så att den gående väntar", "Kör förbi på vänster sida"], a)
    return item("%s Vad gör du?" % sit, a, w,
                "Vid ett obevakat övergångsställe har du väjningsplikt mot gående som är ute på eller på väg ut på det. Kör aldrig om ett fordon som stannat före ett övergångsställe.")


# ================================================================ hastighet och avstånd
H_QA = [
    ("Hur långt avstånd ska du minst hålla till bilen framför på torr väg?", "Ungefär tre sekunder", ["En sekund", "Fem meter", "En halv sekund"],
     "En tumregel är tresekundersregeln: räkna minst tre sekunder från att bilen framför passerat en fast punkt tills du själv passerar den. Mer vid regn och halka."),
    ("Hur förändras bromssträckan om du kör dubbelt så fort?", "Den blir ungefär fyra gånger så lång", ["Den blir dubbelt så lång", "Den blir lika lång", "Den blir hälften så lång"],
     "Bromssträckan ökar med hastigheten i kvadrat. Dubbel fart ger ungefär fyra gånger så lång bromssträcka."),
    ("Vad är reaktionssträckan?", "Sträckan du kör från att du ser faran tills du börjar bromsa",
     ["Sträckan från att du bromsar tills du står still", "Avståndet till bilen framför", "Sträckan du behöver för att köra om"],
     "Reaktionssträckan plus bromssträckan blir tillsammans stoppsträckan."),
    ("Vad gör reaktionstiden längre?", "Trötthet, alkohol, droger och att du är distraherad", ["En full tank", "Vinterdäck", "En lätt bil"],
     "Trötthet, alkohol, droger, vissa läkemedel och mobiltelefonen gör att du reagerar långsammare."),
    ("Hur fort får du som högst köra med en personbil med släpvagn?", "80 km/h", ["70 km/h", "90 km/h", "100 km/h"],
     "Med släpvagn får du köra högst 80 km/h, även om vägen har en högre gräns."),
    ("När ska du köra långsammare än hastighetsgränsen?", "När sikten, vädret, vägen eller trafiken kräver det",
     ["Aldrig, du ska köra i gränsen", "Bara när polisen säger det", "Bara i tättbebyggt område"],
     "Hastighetsgränsen är en högsta tillåten fart. Du ska alltid kunna stanna på den sträcka du ser är fri."),
    ("Vad är vattenplaning?", "Däcken tappar greppet för att ett lager vatten kommer under dem",
     ["Motorn blir överhettad", "Bromsarna blir för varma", "Rutorna immar igen"],
     "Vid vattenplaning glider däcken på vatten. Släpp gasen, håll ratten rakt och bromsa inte hårt."),
    ("Varför ska du hålla längre avstånd när det regnar?", "Eftersom bromssträckan är längre på våt väg", ["Eftersom du får köra fortare", "Eftersom det är mindre trafik", "Det behövs inte"],
     "På våt väg är greppet sämre och bromssträckan längre. Håll därför mer än tre sekunders avstånd."),
    ("Hur mycket längre kan bromssträckan bli på is jämfört med torr asfalt?", "Flera gånger längre, ofta upp till tio gånger", ["Lika lång", "Hälften så lång", "Bara någon meter längre"],
     "På is kan bromssträckan bli mycket längre än på torr väg. Sänk farten och håll stort avstånd."),
    ("Varför är det farligt att köra för nära ett tungt fordon?", "Du ser inte vägen framför och föraren ser dig inte i speglarna",
     ["Lastbilar bromsar alltid sämre än bilar", "Det är förbjudet att köra bakom lastbilar", "Det är bara farligt på natten"],
     "Kör du nära en lastbil skymmer den sikten och du hamnar i dess döda vinkel. Håll avstånd."),
]
H_TF = [
    "på torr väg bör du hålla minst [tre|en|en halv|fem] sekunders avstånd",
    "kör du dubbelt så fort blir bromssträckan ungefär [fyra|två|tre|åtta] gånger så lång",
    "stoppsträckan är reaktionssträckan plus [bromssträckan|följeavståndet|omkörningssträckan|siktsträckan]",
    "med släpvagn får du köra högst [80|70|90|100] km/h",
    "vid vattenplaning ska du [släppa gasen|bromsa hårt|gasa|styra kraftigt]",
    "på våt väg är bromssträckan [längre|kortare|lika lång|oviktig]",
    "alkohol och trötthet gör reaktionstiden [längre|kortare|oförändrad|oviktig]",
    "på is kan bromssträckan bli [flera gånger längre|kortare|lika lång|bara en meter längre]",
    ("hastighetsgränsen är den högsta tillåtna farten och inget mål", "du ska alltid köra precis i hastighetsgränsen"),
    ("du ska kunna stanna på den sträcka som du ser är fri", "på en rak väg får du köra fortare än du hinner stanna"),
]


def stopcalc(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110])
    react, brake = stop_dist(v)
    k = R.randrange(3)
    if k == 0:
        s = round(react)
        a = "Ungefär %d meter" % s
        w = ["Ungefär %d meter" % x for x in sorted({round(brake), round(react + brake), s * 2, max(3, s - 6), s + 5}) if x != s]
        R.shuffle(w)
        return item("Du kör %d km/h och din reaktionstid är 1 sekund. Hur många meter kör du innan du börjar bromsa? (hastigheten ÷ 3,6)" % v, a, w[:3],
                    "%d ÷ 3,6 ≈ %d meter per sekund, alltså ungefär %d meter på 1 sekund." % (v, round(react), s))
    if k == 1:
        s = round(brake)
        a = "Ungefär %d meter" % s
        w = ["Ungefär %d meter" % x for x in sorted({round(react), round(react + brake), s * 2, max(4, s // 2), s * 3}) if x != s]
        R.shuffle(w)
        return item("Du kör %d km/h på torr väg. Hur lång är ungefär bromssträckan? Räkna med (hastigheten ÷ 10)² ÷ 2." % v, a, w[:3],
                    "(%d ÷ 10)² ÷ 2 = %d² ÷ 2 ≈ %d meter." % (v, v // 10, s))
    s = round(react + brake)
    a = "Ungefär %d meter" % s
    w = ["Ungefär %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 15, max(5, s - 10)}) if x != s]
    R.shuffle(w)
    return item("Du kör %d km/h. Hur lång är ungefär stoppsträckan med 1 sekunds reaktionstid (hastigheten ÷ 3,6) och bromssträckan (hastigheten ÷ 10)² ÷ 2?" % v, a, w[:3],
                "Reaktionssträcka %d m + bromssträcka %d m = ungefär %d m." % (round(react), round(brake), s))


def gap(R, lv):
    v = R.choice([50, 60, 72, 80, 90, 100, 108, 120])
    sec = R.choice([3, 4, 6])
    d = round(v / 3.6 * sec)
    a = "Ungefär %d meter" % d
    w = ["Ungefär %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (sec + 1)), max(5, d // 2)}) if x != d]
    R.shuffle(w)
    cond = {3: "på torr väg och håller tre sekunder", 4: "i regn och håller fyra sekunder", 6: "på snöig väg och håller sex sekunder"}[sec]
    return item("Du kör %d km/h %s. Hur många meter är det ungefär?" % (v, cond), a, w[:3],
                "%d km/h är ungefär %d meter per sekund (%d ÷ 3,6). Gånger %d blir det ungefär %d meter." % (v, round(v / 3.6), v, sec, d))


TRAIL = [("en personbil utan släp", "en motorväg med märket 120", "120 km/h"), ("en personbil med släpvagn", "en motorväg med märket 120", "80 km/h"),
         ("en personbil med släpvagn", "en motortrafikled med märket 100", "80 km/h"), ("en personbil med släpvagn", "en väg utanför tättbebyggt område utan märken", "70 km/h"),
         ("en personbil utan släp", "en väg utanför tättbebyggt område utan märken", "70 km/h"), ("en personbil med släpvagn", "en gata i tättbebyggt område utan märken", "50 km/h"),
         ("en personbil utan släp", "en väg med märket 90", "90 km/h"), ("en personbil med släpvagn", "en väg med märket 90", "80 km/h")]


def trailer(R, lv):
    who, road, a = R.choice(TRAIL)
    w = near(R, [x for x in ["50 km/h", "70 km/h", "80 km/h", "90 km/h", "100 km/h", "120 km/h"] if x != a], a)
    return item("Du kör %s på %s. Vilken är den högsta tillåtna hastigheten?" % (who, road), a, w,
                "Med släpvagn gäller högst 80 km/h, men aldrig mer än vägens gräns. %s gäller här: %s." % (cap(who), a))


WEATHER = [("Det regnar kraftigt och vägen har stora vattensamlingar.", "Sänka farten och hålla längre avstånd"),
           ("Du kör i tät dimma och ser mindre än 100 meter.", "Sänka farten, använda halvljus och eventuellt dimbakljus och hålla längre avstånd"),
           ("Bilen börjar plötsligt glida på en vattensamling.", "Släppa gasen, hålla ratten rakt och inte bromsa hårt"),
           ("Det har varit minusgrader och på bron kan det vara halt.", "Sänka farten före bron och undvika plötsliga inbromsningar"),
           ("Du bländas av en lågt stående sol.", "Sänka farten och fälla ner solskyddet"),
           ("Det blåser kraftig sidvind på en bro.", "Sänka farten och hålla stadigt i ratten")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Gasa för att snabbt komma förbi", "Slå på helljuset", "Köra närmare bilen framför"], a)
    return item("%s Vad gör du?" % sit, a, w, "Anpassa alltid farten och avståndet efter väder, väglag och sikt.")


def ratio(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([1.5, 2, 3])
    v2 = int(v1 * f)
    b1 = R.choice([8, 10, 12, 15, 18, 20])
    b2 = round(b1 * f * f)
    a = "Ungefär %d meter" % b2
    w = ["Ungefär %d meter" % x for x in sorted({round(b1 * f), b1 + (v2 - v1), round(b1 * f * f * f), b2 // 2 + 1, b1 * 2}) if x != b2]
    R.shuffle(w)
    return item("I %d km/h är din bromssträcka %d meter. Hur lång är den ungefär i %d km/h på samma väg?" % (v1, b1, v2), a, w[:3],
                "Bromssträckan ökar med hastigheten i kvadrat: %s gånger så fort ger %s gånger så lång bromssträcka. %d × %s ≈ %d meter."
                % (dec(f), dec(f * f), b1, dec(f * f), b2))


def slow_react(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1.5, 2, 2.5])
    why = {1: "Du är utvilad och uppmärksam", 1.5: "Du är trött efter en lång dag", 2: "Du tittar snabbt på mobilen", 2.5: "Du har druckit alkohol"}[t]
    d = round(v / 3.6 * t)
    a = "Ungefär %d meter" % d
    w = ["Ungefär %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (t + 1)), max(4, d - 10), d + 7}) if x != d]
    R.shuffle(w)
    return item("%s. Din reaktionstid är %s sekund%s. Du kör %d km/h. Hur långt kör du innan du börjar bromsa?" % (why, dec(t), "" if t == 1 else "er", v), a, w[:3],
                "%d ÷ 3,6 = %d meter per sekund. Gånger %s blir det ungefär %d meter." % (v, round(v / 3.6), dec(t), d))


def follow_secs(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 2, 3, 4])
    d = round(v / 3.6 * t)
    ok = t >= 3
    a = "%d sekund%s, alltså %s" % (t, "" if t == 1 else "er", "tillräckligt på torr väg" if ok else "för lite")
    w = ["%d sekund%s, alltså %s" % (x, "" if x == 1 else "er", "tillräckligt på torr väg" if x >= 3 else "för lite") for x in (1, 2, 3, 4) if x != t]
    R.shuffle(w)
    return item("Du kör %d km/h på torr väg och håller %d meters avstånd till bilen framför. Hur många sekunder är det?" % (v, d), a, w[:3],
                "%d km/h är %d meter per sekund. %d ÷ %d = %d sekund%s. Minst ungefär tre sekunder behövs." % (v, round(v / 3.6), d, round(v / 3.6), t, "" if t == 1 else "er"))


# ================================================================ omkörning och motorväg
O_QA = [
    ("På vilken sida kör du om?", "Vänster", ["Höger", "Där det finns mest plats", "På båda sidor"],
     "Du kör som regel om på vänster sida. Till höger får du köra om bara i vissa fall."),
    ("När får du köra om till höger?", "När fordonet framför svänger vänster och har placerat sig till vänster",
     ["När fordonet framför kör för sakta", "Alltid på motorväg", "När du har bråttom"],
     "Till höger får du köra om ett fordon som svänger vänster. På en väg med flera körfält i samma riktning får du också passera till höger när trafiken går i köer."),
    ("Var är det förbjudet att köra om?", "Strax före och på ett obevakat övergångsställe och strax före och i en järnvägskorsning",
     ["På en rak väg", "På motorväg", "Utanför tättbebyggt område"],
     "Omkörning är förbjuden strax före och på obevakade övergångsställen, strax före och i järnvägskorsningar och där sikten är skymd, till exempel före ett backkrön."),
    ("Vad gör du när någon kör om dig?", "Håller till höger och ökar inte farten", ["Ökar farten", "Kör ut åt vänster", "Tvärbromsar"],
     "Den som blir omkörd ska inte öka farten och ska hålla till höger så att den som kör om kan komma tillbaka säkert."),
    ("Vilket körfält använder du normalt på motorvägen?", "Det högra", ["Det vänstra", "Det mittersta", "Vägrenen"],
     "Kör i det högra körfältet. De andra körfälten används för omkörning."),
    ("Vem har företräde när du kör ut på motorvägen från påfarten?", "Trafiken på motorvägen", ["Du, eftersom du kommer från höger", "Den som kör fortast", "Den som kommer först"],
     "Från påfarten anpassar du farten i accelerationsfältet och kör in i en lucka. Trafiken på motorvägen ska du inte tvinga att bromsa."),
    ("Hur kör du när två körfält blir ett och trafiken går långsamt?", "Kör fram till slutet av körfältet och kuggar in varannan bil",
     ["Byter körfält så tidigt som möjligt", "Släpper inte in någon", "Stannar och väntar tills körfältet är tomt"],
     "När ett körfält tar slut och trafiken går långsamt använder alla båda körfälten fram till sammanslagningen och kuggar sedan in varannan."),
    ("När får du stanna på vägrenen på motorvägen?", "Bara vid motorstopp eller i en nödsituation", ["För att ställa in navigatorn", "För att vila en stund", "För att ringa ett samtal"],
     "På motorväg får du bara stanna vid nödsituationer. Vid motorstopp ska du om möjligt gå bakom vägräcket och ringa efter hjälp."),
    ("Vad gör du om du missar avfarten på motorvägen?", "Kör vidare till nästa avfart", ["Backar tillbaka", "Vänder i mittremsan", "Stannar på vägrenen"],
     "På motorväg får du inte vända, backa eller stanna. Ta nästa avfart."),
    ("Var sänker du farten när du ska lämna motorvägen?", "I retardationsfältet", ["Redan i vänstra körfältet", "Mitt på motorvägen före avfarten", "Efter avfarten i korsningen"],
     "Byt till retardationsfältet i god tid och sänk farten där, inte på själva motorvägen."),
    ("Varför ska du vara försiktig bredvid en lastbil som svänger höger?", "Föraren kanske inte ser dig i den döda vinkeln",
     ["Lastbilen har alltid företräde", "Lastbilar får inte svänga", "Där får du parkera"],
     "Till höger om en lastbil finns en stor död vinkel. Stanna bakom lastbilen när den ska svänga höger."),
]
O_TF = [
    "du kör som regel om på [vänster|höger|båda|den sida där det finns mest plats] sida",
    "till höger får du köra om ett fordon som [svänger vänster|kör för sakta|är en lastbil|kör på vägrenen]",
    "omkörning är förbjuden strax före och på ett obevakat [övergångsställe|rakt vägavsnitt|motorvägsavsnitt|parkeringsområde]",
    "den som blir omkörd får inte [öka farten|hålla till höger|hålla sin fart|titta i spegeln]",
    "på motorvägen kör du normalt i det [högra|vänstra|mittersta|yttersta vänstra] körfältet",
    "från påfarten anpassar du farten i [accelerationsfältet|retardationsfältet|vägrenen|mittremsan]",
    "när ett körfält tar slut i långsam trafik kuggar ni in [varannan bil vid slutet|så tidigt som möjligt|bara efter att ha stannat|aldrig]",
    "på motorvägens vägren får du bara stanna vid [nödsituationer|trötthet|telefonsamtal|kö]",
    "på motorväg får du [inte vända|vända om det är lugnt|vända i mittremsan|backa till avfarten]",
    "du sänker farten för att lämna motorvägen i [retardationsfältet|vänstra körfältet|accelerationsfältet|mittremsan]",
    ("vid motorstopp på motorvägen ska du om möjligt gå bakom vägräcket", "vid motorstopp på motorvägen ska du alltid sitta kvar i bilen"),
    ("före ett backkrön där du inte ser mötande trafik är omkörning förbjuden", "före ett backkrön får du köra om om du kör tillräckligt fort"),
]
OV = [("Framför dig svänger en bil vänster och har placerat sig till vänster.", "Du får passera bilen till höger om det kan ske säkert"),
      ("Framför dig kör en traktor strax före ett övergångsställe där folk står.", "Inte köra om, utan stanna kvar bakom traktorn"),
      ("Framför dig kör en lastbil strax före en järnvägskorsning.", "Inte köra om, eftersom omkörning är förbjuden strax före en järnvägskorsning"),
      ("Du vill köra om en cyklist på en smal väg och det kommer mötande trafik.", "Stanna kvar bakom cyklisten tills du kan köra om säkert"),
      ("En motorcyklist kör om dig.", "Hålla till höger och inte öka farten"),
      ("Du närmar dig ett backkrön bakom en långsam bil.", "Vänta med omkörningen tills du ser att vägen är fri"),
      ("På motorvägen står det vänstra körfältet i kö medan ditt högra körfält rör sig.", "Du får passera till höger eftersom trafiken går i köer")]


def overtake(R, lv):
    sit, a = R.choice(OV)
    w = pick3(R, [x[1] for x in OV] + ["Köra om snabbt och tuta", "Köra om till höger på vägrenen"], a)
    return item("%s Vad är rätt?" % sit, a, w, "Du kör om på vänster sida och bara när det kan ske säkert. Strax före övergångsställen, järnvägskorsningar och backkrön är omkörning förbjuden.")


MERGE = [("Du kör i accelerationsfältet och det högra körfältet på motorvägen är tätt.", "Anpassa farten och köra in i en lucka utan att tvinga andra att bromsa"),
         ("Du kör i högra körfältet på motorvägen och ser en bil i accelerationsfältet.", "Om möjligt göra plats genom att släppa på gasen eller byta körfält om det är säkert"),
         ("Två körfält blir ett och trafiken står nästan still.", "Köra fram till slutet av ditt körfält och kugga in varannan"),
         ("Du ska lämna motorvägen.", "Byta till retardationsfältet i god tid och sänka farten där"),
         ("Bilen får motorstopp på motorvägen.", "Om möjligt köra ut på vägrenen, slå på varningsblinkers och vänta bakom vägräcket")]


def merge(R, lv):
    sit, a = R.choice(MERGE)
    w = pick3(R, [x[1] for x in MERGE] + ["Stanna i accelerationsfältet och vänta", "Bromsa kraftigt på motorvägen"], a)
    return item("%s Vad gör du?" % sit, a, w, "Den som kör in på motorvägen anpassar sig efter trafiken där. Vid sammanslagning i kö kuggar alla in vid slutet.")


PLACES = [("strax före ett obevakat övergångsställe", False), ("i en järnvägskorsning", False), ("före ett backkrön där du inte ser mötande trafik", False),
          ("i en skarp kurva med dålig sikt", False), ("där det finns en spärrlinje på din sida", False), ("vid märket förbud mot omkörning, när du vill köra om en personbil", False),
          ("på en rak väg med god sikt och streckad mittlinje", True), ("på en motorväg i vänstra körfältet", True), ("vid märket förbud mot omkörning, när du vill köra om en cyklist", True),
          ("på en lång raksträcka där mötande trafik saknas", True)]


def where_pass(R, lv):
    where, ok = R.choice(PLACES)
    who = R.choice(["en långsam traktor", "en personbil som kör 50 km/h", "en lastbil", "en cyklist", "en skåpbil"])
    if "cyklist" in where:
        who = "en cyklist"
    if "personbil" in where:
        who = "en personbil"
    a = "Ja, om det kan ske säkert" if ok else "Nej, där är omkörning förbjuden"
    w = [x for x in ["Ja, om det kan ske säkert", "Nej, där är omkörning förbjuden", "Bara om du tutar först", "Ja, om du kör tillräckligt fort"] if x != a]
    return item("Framför dig kör %s. Får du köra om %s?" % (who, where), a, w,
                "Omkörning är förbjuden strax före och på obevakade övergångsställen, i järnvägskorsningar, där sikten är skymd och över en spärrlinje. "
                "Omkörningsförbudet gäller inte cyklister.")


def pass_time(R, lv):
    mine = R.choice([90, 100, 110])
    slow = R.choice([60, 70, 80])
    extra = R.choice([30, 40, 50, 60])
    rel = (mine - slow) / 3.6
    t = extra / rel
    if t < 3:
        return None
    a = "Ungefär %d sekunder" % round(t)
    w = ["Ungefär %d sekunder" % x for x in sorted({max(2, round(extra / (mine / 3.6))), round(t) * 2, max(2, round(t) - 3), round(t) + 4, round(t) + 2}) if x != round(t)]
    R.shuffle(w)
    return item("Du kör om en lastbil som kör %d km/h. Du kör %d km/h och måste komma %d meter längre än lastbilen. Hur lång tid tar omkörningen ungefär?"
                % (slow, mine, extra), a, w[:3],
                "Du kör %d km/h fortare, vilket är %d ÷ 3,6 ≈ %s meter per sekund. %d ÷ %s ≈ %d sekunder. En omkörning tar längre tid än man tror."
                % (mine - slow, mine - slow, dec(round(rel, 1)), extra, dec(round(rel, 1)), round(t)))


def pass_dist(R, lv):
    mine = R.choice([80, 90, 100])
    t = R.choice([8, 10, 12, 15])
    onc = R.choice([70, 80, 90])
    d = round((mine + onc) / 3.6 * t)
    f = lambda x: "Ungefär %s meter" % num(x)
    a = f(d)
    w = [f(x) for x in sorted({round(mine / 3.6 * t), round(onc / 3.6 * t), d * 2, round(d / 2), d + 150}) if x != d]
    R.shuffle(w)
    return item("En omkörning tar %d sekunder. Du kör %d km/h och en mötande bil kör %d km/h. Hur långt bort måste den mötande bilen minst vara när du börjar köra om?"
                % (t, mine, onc), a, w[:3],
                "Ni närmar er varandra med %d + %d = %d km/h, alltså ungefär %d meter per sekund. På %d sekunder blir det ungefär %s meter."
                % (mine, onc, mine + onc, round((mine + onc) / 3.6), t, num(d)))


# ================================================================ stanna och parkera
P_QA = [
    ("Hur nära en korsning får du som närmast stanna eller parkera?", "10 meter från den korsande körbanans ytterkant", ["2 meter", "5 meter", "20 meter"],
     "Du får inte stanna eller parkera i en korsning eller inom 10 meter från den korsande körbanans ytterkant."),
    ("Hur nära före ett övergångsställe får du som närmast stanna eller parkera?", "10 meter", ["5 meter", "3 meter", "20 meter"],
     "Du får inte stanna eller parkera på ett övergångsställe eller inom 10 meter före det."),
    ("Får du parkera på trottoaren?", "Nej", ["Ja, om körbanan är fri", "Ja, högst en timme", "Ja, med varningsblinkers på"],
     "Du får inte stanna eller parkera på en gångbana eller trottoar."),
    ("Vad betyder en gul streckad linje vid vägkanten?", "Förbud att parkera, men du får stanna", ["Förbud att stanna", "Parkering tillåten hela dygnet", "Ett cykelfält"],
     "Gul streckad linje vid kanten betyder förbud att parkera. Gul heldragen linje betyder förbud att stanna och parkera."),
    ("Vad betyder en gul heldragen linje vid vägkanten?", "Förbud att stanna och parkera", ["Förbud att parkera, men du får stanna", "Plats för lastning", "Parkering bara på natten"],
     "Gul heldragen linje vid kanten betyder att du varken får stanna eller parkera."),
    ("På vilken sida av en dubbelriktad väg ska du parkera?", "På höger sida i färdriktningen", ["På vänster sida", "Mitt på vägen", "Spelar ingen roll"],
     "Du ska stanna och parkera på höger sida i färdriktningen. På en enkelriktad väg får du även använda vänster sida."),
    ("Får du parkera framför en infart till en fastighet?", "Nej", ["Ja, om du sitter kvar i bilen", "Ja, en kvart", "Ja, med varningsblinkers på"],
     "Framför en in- eller utfart får du inte parkera, eftersom du stänger in andra."),
    ("Får du stanna på ett övergångsställe för att släppa av någon?", "Nej", ["Ja, om det går fort", "Ja, på natten", "Ja, om ingen går över"],
     "På ett övergångsställe får du inte stanna, inte ens en kort stund."),
    ("Får du parkera i ett cykelfält?", "Nej", ["Ja, om du sitter kvar i bilen", "Ja, för att lasta", "Ja, med varningsblinkers på"],
     "I ett cykelfält och på en cykelbana får du inte stanna eller parkera."),
    ("Vad betyder svarta siffror inom parentes på en tilläggstavla, till exempel (8–15)?", "Tiden gäller dagar före sön- och helgdagar, oftast lördagar",
     ["Tiden gäller sön- och helgdagar", "Tiden gäller vardagar", "Tiden gäller bara på sommaren"],
     "Svarta siffror utan parentes gäller vardagar, svarta siffror inom parentes dagar före sön- och helgdagar och röda siffror sön- och helgdagar."),
    ("Vad betyder röda siffror på en tilläggstavla?", "Tiden gäller sön- och helgdagar", ["Tiden gäller vardagar", "Tiden gäller lördagar", "Förbudet gäller alltid"],
     "Röda siffror på tilläggstavlan gäller sön- och helgdagar."),
    ("Hur länge får du som regel parkera på samma plats på en gata i tättbebyggt område en vardag, om inget annat anges?", "Högst 24 timmar i följd",
     ["Högst 2 timmar", "Hur länge som helst", "Högst 7 dagar"],
     "Om inget annat anges får du parkera högst 24 timmar i följd på samma plats en vardag, utom vardag före sön- och helgdag."),
]
P_TF = [
    "du får inte stanna eller parkera inom [10|2|5|20] meter från en korsande körbanas ytterkant",
    "du får inte stanna eller parkera inom 10 meter före ett [övergångsställe|parkeringsområde|vägmärke|träd]",
    "gul streckad linje vid kanten betyder förbud att [parkera|stanna|köra|svänga]",
    "gul heldragen linje vid kanten betyder förbud att [stanna och parkera|bara parkera|köra om|backa]",
    "på en dubbelriktad väg parkerar du på [höger|vänster|valfri|mittersta] sida i färdriktningen",
    "på ett övergångsställe får du [inte stanna|stanna kort|parkera på natten|parkera med varningsblinkers]",
    "på trottoaren får du [inte parkera|parkera en timme|parkera med varningsblinkers|parkera på natten]",
    "röda siffror på en tilläggstavla gäller [sön- och helgdagar|vardagar|lördagar|hela året]",
    "svarta siffror utan parentes på en tilläggstavla gäller [vardagar|sön- och helgdagar|lördagar|bara sommaren]",
    "framför en infart till en fastighet får du [inte parkera|parkera en kvart|parkera om du sitter kvar|alltid parkera]",
    ("i ett cykelfält får du inte stanna", "i ett cykelfält får du parkera om du sitter kvar i bilen"),
    ("på en enkelriktad väg får du parkera på vänster sida", "på en enkelriktad väg får du aldrig parkera på vänster sida"),
]
DAYS = [("en tisdag", "vardag"), ("en torsdag", "vardag"), ("en måndag", "vardag"), ("en fredag", "vardag"),
        ("en lördag", "lördag"), ("en söndag", "helgdag"), ("juldagen", "helgdag"), ("nyårsdagen", "helgdag")]


def plate(R, lv):
    d, kind = R.choice(DAYS)
    a1, a2 = R.choice([(8, 18), (9, 17), (7, 19), (8, 16)])
    b1, b2 = R.choice([(9, 13), (8, 14), (10, 15)])
    c1, c2 = R.choice([(10, 14), (11, 15), (12, 16)])
    h = R.randrange(6, 22)
    rule = {"vardag": (a1, a2), "lördag": (b1, b2), "helgdag": (c1, c2)}[kind]
    inside = rule[0] <= h < rule[1]
    a = "Ja, förbudet gäller just nu" if inside else "Nej, förbudet gäller inte just nu"
    w = ["Ja, förbudet gäller just nu", "Nej, förbudet gäller inte just nu", "Det beror på om du har varningsblinkers på", "Bara om du parkerar längre än en timme"]
    w = [x for x in w if x != a]
    txt = "svart <b>%d–%d</b>, svart inom parentes <b>(%d–%d)</b> och rött <b>%d–%d</b>" % (a1, a2, b1, b2, c1, c2)
    return item(S.one("parkering-forbud") + "Under märket ”förbud att parkera” står tiderna %s. Det är %s klockan %d.00. Gäller förbudet?" % (txt, d, h), a, w,
                "Svarta siffror gäller vardagar, svarta inom parentes dagar före sön- och helgdagar och röda sön- och helgdagar. "
                "%s gäller tiden %d–%d, och klockan %d är %s den tiden." % (cap(d), rule[0], rule[1], h, "inom" if inside else "utanför"))


def ptime(R, lv):
    hrs = R.choice([1, 2, 3, 4])
    h = R.randrange(7, 17)
    m = R.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    end_h, end_m = h + hrs, m
    a = "Klockan %d.%02d" % (end_h, end_m)
    w = ["Klockan %d.%02d" % x for x in {(end_h - 1, end_m), (end_h + 1, end_m), (end_h, (m + 30) % 60), (h + 2 * hrs if hrs < 4 else h + 1, m)} if x != (end_h, end_m)]
    w = sorted(w)
    R.shuffle(w)
    return item(S.one("parkering") + "Under parkeringsmärket står ”%d tim”. Du parkerar klockan %d.%02d. När måste du senast flytta bilen?" % (hrs, h, m), a, w[:3],
                "Med ”%d tim” får du stå högst %d timm%s: %d.%02d + %d tim = %d.%02d." % (hrs, hrs, "e" if hrs == 1 else "ar", h, m, hrs, end_h, end_m))


SPOT = [("2 meter före ett övergångsställe", "Nej, inom 10 meter före ett övergångsställe får du inte stanna"),
        ("6 meter från en korsande körbana", "Nej, inom 10 meter från en korsande körbana får du inte stanna"),
        ("15 meter före ett övergångsställe", "Ja, om inga märken eller linjer förbjuder det"),
        ("på en gul streckad kantlinje för att släppa av en passagerare", "Ja, det är att stanna och det är tillåtet"),
        ("på en gul heldragen kantlinje för att släppa av en passagerare", "Nej, där får du inte stanna"),
        ("på trottoaren med två hjul", "Nej, du får inte stanna eller parkera på trottoaren"),
        ("på vänster sida av en dubbelriktad gata", "Nej, du ska stanna och parkera på höger sida"),
        ("på vänster sida av en enkelriktad gata", "Ja, om inga märken förbjuder det"),
        ("framför en garageinfart", "Nej, framför en in- eller utfart får du inte parkera"),
        ("25 meter från en korsande körbana", "Ja, om inga märken eller linjer förbjuder det")]


def spot(R, lv):
    where, a = R.choice(SPOT)
    w = pick3(R, [x[1] for x in SPOT if x[1].split(",")[0] != a.split(",")[0]] + ["Ja, med varningsblinkers på", "Ja, om det går snabbt"], a)
    return item("Du vill stanna bilen %s. Får du det?" % where, a, w,
                "Du får inte stanna eller parkera på eller inom 10 meter före ett övergångsställe, inom 10 meter från en korsande körbana, på trottoarer, "
                "och i cykelfält. Parkera på höger sida, utom på enkelriktade gator.")


UNITS = [
    U("vajningsregler-och-korsningar", 5, "Väjningsregler: högerregeln, utfartsregeln, sväng och övergångsställe", "Väjningsregler och korsningar",
      "Körkortsteori B: högerregeln, utfartsregeln, att svänga vänster, övergångsställen, cykelöverfarter, bussar, spårvagnar och utryckningsfordon. 1000 frågor med svar.",
      "Utan märken: trafik från höger kör först", "Högerregeln och utfartsregeln, vem som kör först när du svänger, gående och cyklister och utryckningsfordon.",
      "Väjningsregler i korsningar, vid utfarter, vid övergångsställen och cykelöverfarter",
      ["I en korsning utan märken gäller <b>högerregeln</b>: lämna företräde åt alla fordon från höger, även cyklister.",
       "Enligt <b>utfartsregeln</b> har den som kör ut från en parkering, en gård, en bensinstation eller en gång- och cykelbana väjningsplikt.",
       "Den som <b>svänger</b> lämnar företräde åt mötande som kör rakt fram och åt gående och cyklister som korsar vägen."],
      [("Du ska svänga vänster. En mötande cyklist kör rakt fram. Vem kör först?", ["Den som svänger vänster har väjningsplikt mot mötande som kör rakt fram"], "Cyklisten")],
      ["Glömma att cyklister från höger också har företräde.", "Tro att du har företräde när du kör ut från en parkeringsplats.", "Köra om en bil som stannat före ett övergångsställe."],
      [("Gäller högerregeln också på parkeringsplatser?", "Nej. När du kör ut från en parkeringsplats gäller utfartsregeln och du har väjningsplikt mot trafiken på vägen."),
       ("Vad gör jag när ett utryckningsfordon kommer?", "Lämna fri väg på ett säkert sätt, till exempel genom att köra åt sidan och sänka farten.")],
      dict(qa=V_QA, tf=V_TF, topic="väjningsregler"),
      [(18, ctx(xing, GEN)), (12, ctx(exits, GEN)), (14, ctx(turning, GEN)), (22, ctx(pair_xing, GEN)), (14, ctx(peds, WX))]),
    U("hastighet-och-avstand", 6, "Hastighet och avstånd: tre sekunder, stoppsträcka, släp och väder", "Hastighet och avstånd",
      "Körkortsteori B: tresekundersregeln, reaktionssträcka, bromssträcka och stoppsträcka, hastighet med släpvagn, vattenplaning och väglag. 1000 frågor med svar.",
      "Dubbel fart ger fyra gånger bromssträckan", "Räkna ut stoppsträcka och avstånd, hur fort du får köra med släp och hur väder och trötthet påverkar.",
      "Hastighetsanpassning, avstånd och stoppsträcka",
      ["Håll minst <b>tre sekunders</b> avstånd på torr väg, mer i regn och på snö och is.",
       "<b>Stoppsträckan</b> är reaktionssträckan plus bromssträckan. Bromssträckan ökar med farten i kvadrat.",
       "Med <b>släpvagn</b> får du köra högst 80 km/h. Anpassa alltid farten efter väglag och sikt."],
      [("Hur lång är stoppsträckan i 80 km/h?", ["Reaktionssträcka: 80 ÷ 3,6 ≈ 22 m", "Bromssträcka: (80 ÷ 10)² ÷ 2 = 32 m"], "Ungefär 54 meter")],
      ["Tro att bromssträckan bara blir dubbelt så lång vid dubbel fart.", "Hålla samma avstånd i regn som på torr väg.", "Köra 100 km/h med släp för att vägen har den gränsen."],
      [("Varför tre sekunder?", "Det ger tid att upptäcka faran, reagera och bromsa. På våt eller hal väg behöver du ännu mer."),
       ("Hur fort får jag köra med släp?", "Högst 80 km/h, men aldrig fortare än vägens gräns.")],
      dict(qa=H_QA, tf=H_TF, topic="hastighet och avstånd"),
      [(22, ctx(stopcalc, GEN)), (14, ctx(gap, GEN)), (12, ctx(trailer, GEN)), (10, ctx(weather, GEN)), (12, ctx(ratio, GEN)), (12, ctx(slow_react, GEN)),
       (12, ctx(follow_secs, GEN))]),
    U("omkorning-och-motorvag", 7, "Omkörning, kugga in och att köra på motorväg", "Omkörning och motorväg",
      "Körkortsteori B: omkörning till vänster och höger, var omkörning är förbjuden, påfart och avfart, kugga in, vägrenen och motorstopp på motorväg. 1000 frågor.",
      "Kör om till vänster, kör i högra körfältet", "När du får köra om till höger, var det är förbjudet, hur du kör in på motorvägen och hur kuggning fungerar.",
      "Omkörning, körfältsbyte, sammanslagning och körning på motorväg",
      ["Du kör om på <b>vänster</b> sida. Till höger får du passera ett fordon som svänger vänster.",
       "Omkörning är förbjuden strax före <b>övergångsställen</b>, <b>järnvägskorsningar</b> och där sikten är skymd.",
       "På <b>motorvägen</b> kör du i högra körfältet. Från påfarten anpassar du farten, och när ett körfält tar slut i kö <b>kuggar</b> ni in varannan."],
      [("Du kör om en lastbil i 70 km/h med 90 km/h och behöver komma 40 meter längre. Hur lång tid tar det?", ["Skillnad 20 km/h ≈ 5,6 m/s", "40 ÷ 5,6 ≈ 7 sekunder"], "Ungefär 7 sekunder")],
      ["Öka farten när någon kör om dig.", "Byta körfält långt före sammanslagningen och inte släppa in andra.", "Vända eller backa på motorvägen efter en missad avfart."],
      [("Får jag köra om till höger på motorvägen?", "Bara när trafiken går i köer i flera körfält. Annars kör du om till vänster."),
       ("Vad gör jag vid motorstopp på motorvägen?", "Kör om möjligt ut på vägrenen, slå på varningsblinkers, ställ ut varningstriangeln och vänta bakom vägräcket.")],
      dict(qa=O_QA, tf=O_TF, topic="omkörning och motorväg"),
      [(20, ctx(overtake, GEN)), (16, ctx(merge, GEN)), (14, ctx(pass_time, GEN)), (12, ctx(pass_dist, GEN)), (14, ctx(where_pass, WX))]),
    U("stanna-och-parkera", 8, "Stanna och parkera: 10-metersregler, gula linjer och tider", "Stanna och parkera",
      "Körkortsteori B: var du får stanna och parkera, 10-metersreglerna, gula kantlinjer, parkering på höger sida, tilläggstavlornas tider och 24-timmarsregeln. 1000 frågor.",
      "10 meter från korsning och övergångsställe", "Skillnaden mellan att stanna och parkera, gula kantlinjer och hur du läser svarta, röda och tider inom parentes.",
      "Bestämmelser om att stanna och parkera fordon",
      ["Du får inte stanna eller parkera inom <b>10 meter</b> från en korsande körbana eller inom 10 meter före ett <b>övergångsställe</b>.",
       "<b>Gul streckad</b> kantlinje: förbud att parkera. <b>Gul heldragen</b> kantlinje: förbud att stanna och parkera.",
       "På tilläggstavlor gäller <b>svarta</b> siffror vardagar, svarta <b>inom parentes</b> dagar före sön- och helgdagar och <b>röda</b> sön- och helgdagar."],
      [("Tilläggstavlan visar 8–18, (9–13) och röda 11–15. Det är lördag klockan 14. Gäller förbudet?", ["Lördag: siffrorna inom parentes, 9–13", "14 är efter 13"], "Nej")],
      ["Stanna några meter före ett övergångsställe för att släppa av någon.", "Blanda ihop gul streckad och gul heldragen kantlinje.", "Läsa de röda siffrorna som om de gällde lördagar."],
      [("Får jag stanna för att släppa av någon där det är förbud att parkera?", "Ja. Att stanna kort för att släppa av eller på passagerare eller lasta är tillåtet. Vid förbud att stanna och parkera får du inte stanna alls."),
       ("Hur länge får jag parkera om det inte finns några märken?", "I tättbebyggt område högst 24 timmar i följd på samma plats en vardag.")],
      dict(qa=P_QA, tf=P_TF, topic="att stanna och parkera"),
      [(22, ctx(plate, GEN)), (18, ctx(ptime, GEN)), (24, ctx(spot, GEN))]),
]
