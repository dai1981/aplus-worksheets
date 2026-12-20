# -*- coding: utf-8 -*-
"""Körkortsteori B, del 1: varningsmärken, förbuds- och påbudsmärken, väjningsplikt, huvudled och områden,
trafiksignaler, polisens tecken och vägmarkeringar (drv.py se vagmarken-och-signaler)."""
import drv
import se_drv_signs as S
import se_drv_q as Q
from sci_common import item
from us_dmv import near, cap

A_, B_, C_, D_, E_ = S.keys("A"), S.keys("B"), S.keys("C"), S.keys("D"), S.keys("E")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("se", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


def num(x):
    s = "%d" % x
    return s if len(s) < 4 else "{:,}".format(x).replace(",", "\u00a0")


GEN = ["", "Du kör personbil.", "Du kör med två kompisar till badet.", "Du övningskör med din handledare.",
       "Du kör till jobbet en tidig morgon.", "Du skjutsar din lillasyster till skolan.", "Du kör en lånad bil.", "Du kör med fullt bagageutrymme."]
WX = ["", "Det är mörkt.", "Det regnar.", "Det är dimmigt.", "Det är tidigt på morgonen.", "Solen står lågt rakt framför dig.", "Det är skymning."]


def stop_dist(v):
    return v / 3.6, (v / 10) ** 2 / 2


# ================================================================ varningsmärken
A_QA = [
    ("Vilken form och färg har varningsmärken i Sverige?", "En triangel med gul botten, röd kant och spetsen uppåt",
     ["En rund skylt med gul botten och röd kant", "En blå fyrkant med vit symbol", "En triangel med gul botten och spetsen nedåt"],
     "Varningsmärken är trianglar med gul botten, röd kant och spetsen uppåt. Triangeln med spetsen nedåt betyder väjningsplikt."),
    ("Vad kräver ett varningsmärke av dig?", "Att du är extra uppmärksam och anpassar farten efter faran",
     ["Att du alltid stannar vid märket", "Att du tutar", "Att du slår på varningsblinkers"],
     "Ett varningsmärke förbjuder inget, men talar om att en fara kommer. Du ska vara extra uppmärksam och sänka farten om det behövs."),
    ("Under ett varningsmärke sitter en tilläggstavla med ”200 m”. Vad betyder det?", "Faran börjar om ungefär 200 meter",
     ["Faran är 200 meter lång", "Du får köra 200 meter till", "Du ska hålla 200 meters avstånd till bilen framför"],
     "En tilläggstavla med bara ett avstånd talar om hur långt det är till faran."),
    ("När är risken för viltolyckor störst?", "I gryning och skymning, särskilt på hösten",
     ["Mitt på dagen", "Bara på vintern", "Bara på helger"],
     "Älg, rådjur och vildsvin rör sig mest i gryning och skymning. Risken är störst under hösten."),
    ("Ett rådjur dyker plötsligt upp på vägen. Vad är oftast klokast?", "Bromsa kraftigt och hålla ratten rakt",
     ["Väja häftigt åt sidan", "Gasa för att hinna förbi", "Blunda och släppa ratten"],
     "En häftig undanmanöver slutar ofta i diket eller mot mötande trafik. Det är bättre att bromsa och styra rakt fram."),
    ("Du ser ett rådjur korsa vägen framför dig. Vad bör du tänka på?", "Det kommer ofta fler djur efter det första",
     ["Djuret springer alltid tillbaka", "Det finns aldrig fler än ett djur", "Du ska tuta och gasa förbi"],
     "Rådjur och älgar går ofta i grupp. Sänk farten och var beredd på fler djur."),
    ("Vad står precis framför en järnvägskorsning utan bommar?", "Ett kryssmärke",
     ["En stopplikt", "En väjningsplikt", "Ett förbud att parkera"],
     "Kryssmärket står vid en järnvägskorsning. Tåget har alltid företräde."),
    ("Vad ska du göra vid märket ”varning för slirig vägbana”?", "Köra lugnare och undvika hastiga inbromsningar, gaspådrag och styrrörelser",
     ["Köra fortare för att snabbt komma förbi", "Hålla bromsen nedtryckt", "Tända dimbakljuset"],
     "På en hal väg kan däcken snabbt tappa greppet. Lugn körning utan plötsliga rörelser hjälper."),
    ("Vad gör du inför en lång och brant nedförsbacke?", "Växlar ner i tid och motorbromsar",
     ["Rullar med frikopplat", "Bromsar bara med fotbromsen hela vägen", "Drar åt parkeringsbromsen"],
     "I en lång nedförsbacke kan bromsarna bli överhettade om du bara använder fotbromsen. En lägre växel hjälper till att bromsa."),
    ("Vad varnar märket med ett utropstecken för?", "En fara som inte har ett eget märke",
     ["En poliskontroll", "Slutet på alla förbud", "En parkeringsplats"],
     "Märket ”varning för annan fara” varnar för en fara som saknar eget märke. Ofta står det på en tilläggstavla vad det är."),
    ("Vad betyder kryssmärket med en tilläggstavla som visar flera spår?", "Järnvägskorsningen har mer än ett spår",
     ["Det kommer flera tåg i rad", "Korsningen har bommar", "Du får köra över utan att titta"],
     "Vid flera spår kan ett tåg dölja ett annat. Vänta tills du ser att alla spår är fria."),
    ("Vad gör du vid märket ”varning för avsmalnande väg”?", "Sänker farten och ser upp för mötande trafik",
     ["Tar alltid företräde", "Kör upp på trottoaren", "Slår på varningsblinkers"],
     "När vägen blir smalare finns det mindre plats. Kör lugnt och anpassa dig efter mötande trafik."),
]
A_TF = [
    "varningsmärken är trianglar med spetsen [uppåt|nedåt|åt vänster|åt höger]",
    "varningsmärken har i Sverige [gul|vit|blå|grön] botten",
    "en tilläggstavla med bara ett avstånd talar om [hur långt det är till faran|hur fort du får köra|var du får parkera|hur långt området är]",
    "märket med ett svart kryss varnar för en korsning där [högerregeln|huvudledsregeln|vänsterregeln|stopplikten] gäller",
    "vilt rör sig mest [i gryning och skymning|mitt på dagen|bara på sommaren|bara på söndagar]",
    "på en hal väg ska du undvika plötsliga [inbromsningar och styrrörelser|vägmärken|signaler|sträckor]",
    "inför en brant nedförsbacke ska du i tid [växla ner|växla upp|koppla ur|dra åt parkeringsbromsen]",
    "kryssmärket står vid en järnvägskorsning [utan bommar|med bommar|för spårvagn|efter korsningen]",
    "märket med ett utropstecken varnar för [en annan fara|en poliskontroll|en parkeringsplats|slutet på ett förbud]",
    "märket med barn står ofta vid [en skola eller lekplats|en motorväg|en bensinstation|en järnvägskorsning]",
    "när ett rådjur har korsat vägen ska du vara beredd på [fler djur|att djuret aldrig kommer tillbaka|grönt ljus|en motorväg]",
    ("ett varningsmärke kräver extra uppmärksamhet", "ett varningsmärke betyder alltid att du ska stanna"),
    ("vid avsmalnande väg ska du se upp för mötande trafik", "vid avsmalnande väg har du alltid företräde"),
]
HAZ = [("fara", "En fara som inte har ett eget märke"), ("barn", "Barn vid en skola eller lekplats"), ("alg", "Älg som kan komma ut på vägen"),
       ("radjur", "Rådjur som kan korsa vägen"), ("slirig", "En hal vägbana"), ("is", "Frusen eller snöig vägbana"), ("vagarbete", "Arbete på vägen"),
       ("overgangsstalle-a", "Ett övergångsställe"), ("cyklister", "Cyklister och mopedförare"), ("utan-bommar", "En järnvägskorsning utan bommar"),
       ("bommar", "En järnvägskorsning med bommar"), ("nedforsbacke", "En brant nedförsbacke"), ("avsmalnande", "En väg som blir smalare från båda sidor"),
       ("ojamn", "En ojämn väg eller ett farthinder"), ("signaler-a", "En trafiksignal"), ("kurva", "En farlig kurva"),
       ("kurvor", "Flera kurvor, den första åt vänster"), ("korsning", "En korsning där högerregeln gäller"), ("sparvag", "En spårväg som korsar vägen"),
       ("cirk-a", "En cirkulationsplats")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Vad varnar det här märket för?", a, w, "Det här är märket ”%s”: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def a_dist(R, lv):
    k = R.choice([x for x in A_ if not x.startswith("kryss")])
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800])
    if R.random() < 0.6:
        opts = ["Om ungefär %d meter" % x for x in (50, 100, 150, 200, 250, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Under det här märket sitter en tilläggstavla med ”%d m”. Var börjar faran?" % z, "Om ungefär %d meter" % z,
                    opts[:3], "En tilläggstavla med ett avstånd talar om hur långt det är till faran: ungefär %d meter." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "På en sträcka av ungefär %d km" % km
    w = ["Om ungefär %d km" % km, "Bara de första %d metrarna" % (km * 100), "På en sträcka av ungefär %d km" % (km + 2)]
    return item(S.one(k) + "Under det här märket sitter en tilläggstavla med ”%d km” och pilar uppåt och nedåt. Vad betyder det?" % km, a, w,
                "Pilar på tilläggstavlan betyder att faran gäller på hela den sträckan: här ungefär %d km." % km)


def moose(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100])
    react, brake = stop_dist(v)
    s = round(react + brake)
    a = "Ungefär %d meter" % s
    w = ["Ungefär %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    animal = R.choice(["en älg", "ett rådjur", "ett vildsvin", "en hjort"])
    return item(S.one("alg" if animal == "en älg" else "radjur") + "Du kör %d km/h förbi det här märket och ser plötsligt %s på vägen. Hur lång är ungefär din stoppsträcka? "
                "Räkna med reaktionstiden 1 sekund (hastigheten ÷ 3,6) och bromssträckan (hastigheten ÷ 10)² ÷ 2." % (v, animal), a, w[:3],
                "Reaktionssträcka: %d ÷ 3,6 ≈ %d m. Bromssträcka: (%d ÷ 10)² ÷ 2 = %d m. Tillsammans ungefär %d m." % (v, round(react), v, round(brake), s))


RAIL = [("Vid järnvägskorsningen blinkar de röda ljusen och en klocka ringer.", "Stanna före korsningen och vänta tills ljusen slocknat"),
        ("Vid järnvägskorsningen börjar bommarna gå ner.", "Inte köra ut på korsningen och stanna före den"),
        ("Vid en korsning med kryssmärke ser du ett tåg på avstånd.", "Stanna och låta tåget passera"),
        ("Efter järnvägskorsningen står en kö och det finns ingen plats för din bil efter spåren.", "Vänta före korsningen tills det finns plats efter spåren"),
        ("Bilen stannar mitt på spåren och klockan börjar ringa.", "Genast gå ut, få bort alla från spåren och ringa 112"),
        ("Ett tåg har just passerat en korsning med flera spår, men de röda ljusen blinkar fortfarande.", "Vänta, eftersom ett tåg till kan komma på ett annat spår")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Snabbt köra över innan tåget kommer", "Sicksacka runt bommarna"], a)
    return item("%s Vad gör du?" % sit, a, w,
                "Röda blinkande ljus och bommar som går ner betyder att du inte får köra ut på korsningen. På spåren får du aldrig stanna, "
                "så du kör bara över om det finns plats efter spåren.")


# ================================================================ förbuds- och påbudsmärken
C_QA = [
    ("Vad betyder runda märken med gul botten och röd kant?", "Ett förbud, till exempel förbud mot infart eller en hastighetsbegränsning",
     ["En varning för fara", "En vägvisning till en ort", "Ett påbud att köra åt ett visst håll"],
     "Runda märken med gul botten och röd kant är förbudsmärken. Runda blå märken är påbudsmärken."),
    ("Vad betyder runda blå märken?", "Ett påbud, till exempel en påbjuden körriktning eller en påbjuden cykelbana",
     ["Ett förbud", "En varning", "En parkeringsplats"],
     "Runda blå märken talar om vad du ska göra. De är påbudsmärken."),
    ("Vad är skillnaden mellan att stanna och att parkera?", "Att stanna är att stå still kort för att släppa av eller på passagerare eller lasta; parkera är att lämna fordonet längre",
     ["Att stanna får vara högst fem minuter, parkera längre", "När du stannar går motorn alltid", "Det finns ingen skillnad"],
     "Du parkerar när du lämnar fordonet stillastående längre än vad som behövs för att släppa av eller på passagerare eller lasta."),
    ("Får du stanna för att släppa av en passagerare där det är förbud att parkera?", "Ja, det är att stanna och det är tillåtet",
     ["Nej, du får inte stanna alls", "Ja, men högst en kvart", "Ja, om du har varningsblinkers på i en halvtimme"],
     "Förbud att parkera förbjuder parkering. Att stanna för att släppa av eller på någon är tillåtet."),
    ("Får du släppa av en passagerare där det är förbud att stanna och parkera?", "Nej, här får du inte stanna alls",
     ["Ja, om det går fort", "Ja, om du slår på varningsblinkers", "Ja, om du sitter kvar i bilen"],
     "Vid förbud att stanna och parkera får du inte stanna, inte ens en kort stund."),
    ("Får du köra om en cyklist där det är förbud mot omkörning?", "Ja, förbudet gäller omkörning av motordrivna fordon med fler än två hjul",
     ["Nej, du får inte köra om någon", "Bara om cyklisten vinkar", "Bara inom tättbebyggt område"],
     "Omkörningsförbudet gäller motordrivna fordon med fler än två hjul. Cyklister, mopeder och motorcyklar får du köra om om det kan ske säkert."),
    ("Vad betyder märket ”förbud mot infart med fordon”?", "Du får inte köra in på vägen från det här hållet",
     ["Du får inte parkera här", "Vägen är stängd för gående", "Du måste stanna här"],
     "Det röda märket med en vit balk betyder att du inte får köra in från ditt håll, oftast för att vägen är enkelriktad."),
    ("Hur visar du körriktning i en cirkulationsplats?", "Du blinkar höger innan du kör ut",
     ["Du blinkar vänster hela tiden i cirkulationsplatsen", "Du blinkar aldrig i en cirkulationsplats", "Du blinkar vänster när du kör ut"],
     "När du lämnar cirkulationsplatsen ska du blinka höger, så att andra förstår vad du tänker göra."),
    ("Vem har oftast företräde i en cirkulationsplats?", "Trafiken i cirkulationsplatsen, eftersom det står väjningsplikt vid infarterna",
     ["Trafiken som vill köra in", "Alltid det största fordonet", "Alltid trafiken från höger, även med väjningsplikt"],
     "Nästan alla cirkulationsplatser har väjningsplikt vid infarterna. Då har du väjningsplikt mot trafiken i cirkulationsplatsen."),
    ("Hur länge gäller ett märke med hastighetsbegränsning?", "Tills ett annat hastighetsmärke kommer eller begränsningen upphör",
     ["Alltid bara 500 meter", "Till nästa korsning, även utan märke", "Till slutet av dagen"],
     "En hastighetsbegränsning gäller tills det kommer ett nytt hastighetsmärke eller ett märke som visar att begränsningen upphör."),
    ("Får du göra en U-sväng vid märket ”förbud mot U-sväng”?", "Nej, du får inte vända på den platsen",
     ["Ja, om ingen kommer", "Ja, men bara på natten", "Ja, om du har varningsblinkers på"],
     "Märket förbjuder U-sväng på platsen. Leta efter ett annat ställe där det är tillåtet och säkert."),
    ("Vad betyder ett blått runt märke med en vit pil snett nedåt höger?", "Du måste passera på höger sida om märket",
     ["Du måste svänga höger", "Vägen lutar nedåt", "Du får inte köra om till höger"],
     "Det är märket ”påbjuden passage höger om”: du kör till höger om märket eller hindret."),
]
C_TF = [
    "runda märken med gul botten och röd kant är [förbudsmärken|påbudsmärken|varningsmärken|anvisningsmärken]",
    "runda blå märken är [påbudsmärken|förbudsmärken|varningsmärken|väjningspliktsmärken]",
    "där det är förbud att parkera får du [stanna för att släppa av någon|parkera en timme|parkera hela natten|inte stanna alls]",
    "där det är förbud att stanna och parkera får du [inte stanna|parkera kort|lasta i en timme|släppa av någon]",
    "omkörningsförbudet gäller omkörning av motordrivna fordon med [fler än två hjul|två hjul|bara fyra hjul|alla sorters hjul]",
    "märket förbud mot infart betyder att du inte får köra in [från ditt håll|i båda riktningarna med cykel|på natten|om du har släp]",
    "när du kör ut ur en cirkulationsplats blinkar du [höger|vänster|inte alls|först vänster och sedan höger]",
    "i en cirkulationsplats kör du [moturs|medurs|åt vilket håll du vill|alltid i det yttre körfältet]",
    "en hastighetsbegränsning gäller tills [ett nytt hastighetsmärke kommer eller den upphör|nästa korsning utan märke|500 meter efter märket|slutet av dagen]",
    "på en påbjuden cykelbana får du [inte|bara på natten|alltid|bara med varningsblinkers] köra bil",
    "märket med siffran 30 i en zontavla gäller i [hela området|bara 100 meter|bara på natten|bara för lastbilar]",
    ("där det är förbud att parkera får du lasta och lossa", "där det är förbud att parkera får du inte lasta och lossa"),
    ("att leda en cykel går bra vid förbud mot trafik med fordon", "vid förbud mot trafik med fordon får du inte heller leda en cykel"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 40, 50, 60, 70, 80])
    over = R.choice([4, 7, 9, 12, 14, 17, 21, 24, 28, 33, 38, 44, 53, 58])
    v = lim + over
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % over
        w = ["%d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("max-%d" % lim) + "Du kör %d km/h förbi det här märket. Hur många km/h för fort kör du?" % v, a, w[:3], "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        d = R.choice([5, 10, 15, 20, 30])
        t0, t1 = d / lim * 60, d / v * 60
        gain = round(t0 - t1, 1)
        if gain < 0.5:
            return None
        f = lambda x: ("%.1f" % x).replace(".", ",").replace(",0", "") + " minuter"
        a = f(gain)
        w = list(dict.fromkeys(f(x) for x in (gain * 2, gain + 3, max(0.5, round(gain / 2, 1)), round(t1, 1)) if abs(x - gain) > 0.2))
        if len(w) < 3:
            return None
        return item(S.one("max-%d" % lim) + "Du ska köra %d km. Hur mycket tid sparar du om du kör %d km/h i stället för %d km/h?" % (d, v, lim),
                    a, w[:3], "I %d km/h tar det %s, i %d km/h tar det %s. Du sparar bara %s, men stoppsträckan blir mycket längre."
                    % (lim, f(round(t0, 1)), v, f(round(t1, 1)), a))
    react0, brake0 = stop_dist(lim)
    react1, brake1 = stop_dist(v)
    a = "Ungefär %d meter" % round(react1 + brake1)
    w = ["Ungefär %d meter" % x for x in sorted({round(react0 + brake0), round(brake1), round(react1 + brake1) + 25, round(react1)}) if x != round(react1 + brake1)]
    R.shuffle(w)
    return item(S.one("max-%d" % lim) + "Du kör %d km/h förbi det här märket. Hur lång är din stoppsträcka? Räkna reaktionssträckan som hastigheten ÷ 3,6 "
                "och bromssträckan som (hastigheten ÷ 10)² ÷ 2." % v, a, w[:3],
                "Reaktionssträcka %d ÷ 3,6 ≈ %d m och bromssträcka (%d ÷ 10)² ÷ 2 = %d m, alltså ungefär %d m. I %d km/h hade den varit ungefär %d m."
                % (v, round(react1), v, round(brake1), round(react1 + brake1), lim, round(react0 + brake0)))


WANT = [("släppa av en passagerare", True), ("lämna en kartong ur bagageutrymmet till din passagerare", True), ("handla i en timme", False),
        ("vänta tio minuter på en kompis som inte är klar", False), ("låta bilen stå över natten", False),
        ("låta din mormor kliva in", True), ("snabbt lasta ur ett paket som du lämnar direkt", True), ("gå och köpa en kaffe på kaféet", False)]


def halt_scene(R, lv):
    key = R.choice(["parkering-forbud", "stanna-forbud"])
    want, quick = R.choice(WANT)
    if key == "stanna-forbud":
        a, why = "Nej", "Vid förbud att stanna och parkera får du inte stanna alls, inte ens kort."
    elif quick:
        a, why = "Ja", "Det är att stanna: släppa av eller på passagerare eller lasta. Det är tillåtet där det bara är förbud att parkera."
    else:
        a, why = "Nej", "Då lämnar du bilen längre än vad som behövs för att släppa av eller lasta. Det är parkering och det är förbjudet här."
    w = {"Ja": ["Nej", "Bara med varningsblinkers på", "Bara med en parkeringsskiva"],
         "Nej": ["Ja", "Bara med varningsblinkers på", "Bara med en parkeringsskiva"]}[a]
    return item(S.one(key) + "Här står det här märket. Du vill %s. Får du det?" % want, a, w, why)


ROUND = [("du kör in i cirkulationsplatsen", "Du behöver inte blinka när du kör in"),
         ("du tar den första avfarten", "Du blinkar höger innan du kör ut ur cirkulationsplatsen"),
         ("du tar den tredje avfarten", "Du blinkar höger innan du kör ut vid den tredje avfarten"),
         ("du kör hela varvet runt för att vända", "Du kör moturs runt och blinkar höger innan du kör ut")]
ROUND_W = ["Du blinkar vänster tills du lämnar cirkulationsplatsen", "Du slår på varningsblinkers", "Du blinkar vänster innan du kör ut"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("cirkulation") + "Framför dig står det här märket och %s. Hur använder du körriktningsvisaren?" % sit, a, w,
                    "Det viktigaste är att du blinkar höger innan du kör ut ur cirkulationsplatsen, så att de som väntar vid infarterna förstår vad du gör.")
    teeth = R.random() < 0.65
    who = R.choice(["en skåpbil", "en buss", "en motorcykel", "en personbil"])
    a = "Du, eftersom det är väjningsplikt vid infarten" if teeth else "%s, eftersom högerregeln gäller när det inte finns väjningsplikt" % cap(who)
    w = ["Du, eftersom det är väjningsplikt vid infarten", "%s, eftersom högerregeln gäller när det inte finns väjningsplikt" % cap(who),
         "Den som kör fortast", "%s, eftersom den är störst" % cap(who)]
    w = [x for x in w if x != a]
    return item(S.one("cirkulation") + "Du kör i cirkulationsplatsen. Från höger vill %s köra in. Vid den infarten %s. Vem har företräde?"
                % (who, "finns väjningslinje och märket väjningsplikt" if teeth else "finns varken väjningslinje eller väjningspliktsmärke"), a, w,
                "Med väjningsplikt vid infarten har trafiken i cirkulationsplatsen företräde. Utan väjningsplikt gäller högerregeln.")


OVERTAKE = [("en cyklist", "Ja, om det kan ske säkert", "Omkörningsförbudet gäller inte cyklister."),
            ("en moped klass I som kör 45 km/h", "Ja, om det kan ske säkert", "En moped har två hjul, så den omfattas inte av förbudet."),
            ("en motorcykel utan sidvagn", "Ja, om det kan ske säkert", "Tvåhjuliga motorcyklar utan sidvagn omfattas inte av förbudet."),
            ("en personbil som kör 60 km/h", "Nej", "En personbil är ett motordrivet fordon med fler än två hjul."),
            ("en lastbil", "Nej", "En lastbil är ett motordrivet fordon med fler än två hjul."),
            ("en traktor", "Nej", "En traktor är ett motordrivet fordon med fler än två hjul."),
            ("en ryttare till häst", "Ja, om det kan ske säkert", "En häst är inget motordrivet fordon.")]


def overtake(R, lv):
    who, a, why = R.choice(OVERTAKE)
    w = ["Ja, om det kan ske säkert", "Nej", "Bara om du tutar först", "Bara utanför tättbebyggt område"]
    w = [x for x in w if x != a]
    return item(S.one("omkorning") + "Här står det här märket. Framför dig kör %s. Får du köra om?" % who, a, w, why)


# ================================================================ väjningsplikt, huvudled och områden
B_QA = [
    ("Vilken hastighet gäller i tättbebyggt område om inga märken visar något annat?", "50 km/h", ["30 km/h", "40 km/h", "70 km/h"],
     "Bashastigheten i tättbebyggt område är 50 km/h. Många kommuner har satt lägre gränser, till exempel 40 eller 30 km/h, som då visas med märken."),
    ("Vilken hastighet gäller utanför tättbebyggt område om inga märken visar något annat?", "70 km/h", ["50 km/h", "80 km/h", "90 km/h"],
     "Bashastigheten utanför tättbebyggt område är 70 km/h. På många vägar visar märken en annan gräns."),
    ("Vilken är den högsta hastighetsgränsen på svenska motorvägar?", "120 km/h", ["110 km/h", "130 km/h", "100 km/h"],
     "Den högsta hastighetsgränsen i Sverige är 120 km/h och finns på vissa motorvägar. Många motorvägar har 110 km/h."),
    ("Hur fort får du köra i ett gångfartsområde?", "I gångfart", ["30 km/h", "20 km/h", "50 km/h"],
     "I ett gångfartsområde får du inte köra fortare än gångfart. Gående har företräde."),
    ("Var får du parkera i ett gångfartsområde?", "Bara på platser som är markerade för parkering", ["Överallt utom på trottoaren", "Överallt men högst en timme", "Ingenstans"],
     "I ett gångfartsområde får du bara parkera på särskilt markerade platser."),
    ("Du kör ut från ett gångfartsområde. Vem har företräde?", "Trafiken på vägen du kör ut på; du har väjningsplikt",
     ["Du, om du kommer från höger", "Den som kommer först", "Bara gående"],
     "Den som kör ut från ett gångfartsområde har väjningsplikt mot all trafik på vägen."),
    ("Vilka fordon får köra på motorväg?", "Fordon som kan och får köra i minst 40 km/h",
     ["Alla fordon, även cyklar", "Bara personbilar", "Fordon som kan köra minst 100 km/h"],
     "På motorväg och motortrafikled får bara fordon som kan och får köra i minst 40 km/h köra."),
    ("Vad betyder den gula romben med vit kant?", "Du kör på en huvudled och trafik från anslutande vägar har väjningsplikt",
     ["Det kommer en korsning med högerregeln", "Du har väjningsplikt", "Tättbebyggt område börjar"],
     "På en huvudled har trafik från anslutande vägar väjningsplikt mot dig, även trafik från höger."),
    ("Vad betyder den röda triangeln med spetsen nedåt?", "Du har väjningsplikt mot trafiken på vägen du kör in på",
     ["Du har alltid företräde", "Det kommer en farlig kurva", "Du måste alltid stanna helt"],
     "Väjningsplikt betyder att du ska lämna företräde. Stanna behöver du bara om det behövs."),
    ("Vad är skillnaden mellan väjningsplikt och stopplikt?", "Vid stopplikt måste du alltid stanna, vid väjningsplikt bara om det behövs",
     ["Det finns ingen skillnad", "Vid väjningsplikt måste du alltid stanna", "Vid stopplikt behöver du bara sänka farten"],
     "Vid stopplikt ska du alltid stanna helt vid stopplinjen, även om vägen är fri."),
    ("Var ska du stanna vid stopplikt om det inte finns någon stopplinje?", "Där du har god sikt in på vägen du ska köra in på",
     ["Mitt i korsningen", "Precis vid märket, även om du inte ser något", "Du behöver inte stanna utan stopplinje"],
     "Utan stopplinje stannar du där du har god sikt över den korsande vägen."),
    ("Vad gäller när huvudleden upphör?", "Andra regler, ofta högerregeln, gäller i korsningarna efter märket",
     ["Du har fortsatt företräde överallt", "Du måste stanna vid varje korsning", "Hastigheten blir automatiskt 30 km/h"],
     "Efter märket ”huvudled upphör” har du inte längre företräde. Titta efter märken, annars gäller högerregeln."),
]
B_TF = [
    "bashastigheten i tättbebyggt område är [50|30|40|70] km/h",
    "bashastigheten utanför tättbebyggt område är [70|50|80|90] km/h",
    "den högsta hastighetsgränsen i Sverige är [120|110|130|100] km/h",
    "i ett gångfartsområde får du köra i högst [gångfart|30 km/h|20 km/h|40 km/h]",
    "i ett gångfartsområde får du parkera [bara på markerade platser|överallt|högst en timme var som helst|på trottoaren]",
    "den som kör ut från ett gångfartsområde har [väjningsplikt|företräde|stopplikt|alltid grönt]",
    "på motorväg får bara fordon köra som kan och får köra i minst [40|30|50|60] km/h",
    "den gula romben med vit kant betyder [huvudled|väjningsplikt|tättbebyggt område|motorväg]",
    "vid stopplikt måste du [alltid stanna|bara sänka farten|tuta|blinka höger]",
    "vid väjningsplikt behöver du bara stanna [om det behövs|vid varje korsning|på natten|vid rött ljus]",
    "efter märket huvudled upphör gäller ofta [högerregeln|huvudledsregeln|stopplikt|vänsterregeln]",
    ("på motorväg får du inte vända", "på motorväg får du vända om det är tomt"),
    ("i ett gångfartsområde har gående företräde", "i ett gångfartsområde har bilar företräde framför gående"),
]


def zone_speed(R, lv):
    k = R.choice(["tattbebyggt", "tattbebyggt-slut", "gangfart", "motorvag", "motortrafikled", "zon-30"])
    s = {"tattbebyggt": "50 km/h", "tattbebyggt-slut": "70 km/h", "gangfart": "Gångfart", "motorvag": "Det som märkena visar, oftast 110 eller 120 km/h",
         "motortrafikled": "Det som märkena visar, ofta 80, 90 eller 100 km/h", "zon-30": "30 km/h"}[k]
    w = [x for x in ["50 km/h", "70 km/h", "Gångfart", "30 km/h", "90 km/h", "Det som märkena visar, oftast 110 eller 120 km/h"] if x != s]
    R.shuffle(w)
    extra = R.choice(["", " Inga andra hastighetsmärken syns.", " Det är natt och vägen är tom.", " Det är fint väder."])
    return item(S.one(k) + "Du har just passerat det här märket.%s Vilken hastighet gäller?" % extra, s, w[:3],
                "Vid %s gäller: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def motorway_rules(R, lv):
    rows = [("vända", "Nej"), ("backa", "Nej"), ("stanna för att ta en paus i vägrenen", "Nej"), ("köra med en moped klass II", "Nej"),
            ("cykla", "Nej"), ("stanna på vägrenen när bilen har fått motorstopp", "Ja, om du inte kan köra av vägen"),
            ("köra med en bil med släp i 80 km/h", "Ja"), ("köra om på höger sida när trafiken går i köer", "Ja, om trafiken i alla körfält går i kö"),
            ("stanna för att plocka upp en liftare", "Nej"), ("köra ut på motorvägen via påfarten", "Ja")]
    act, a = R.choice(rows)
    w = [x for x in ["Ja", "Nej", "Ja, om du inte kan köra av vägen", "Ja, om trafiken i alla körfält går i kö", "Bara på natten", "Bara med varningsblinkers på"] if x != a]
    R.shuffle(w)
    k = R.choice(["motorvag", "motortrafikled"])
    return item(S.one(k) + "Du kör på en %s. Får du %s?" % ("motorväg" if k == "motorvag" else "motortrafikled", act), a, w[:3],
                "På motorväg och motortrafikled får du inte vända, backa eller stanna annat än i nödfall, och bara fordon som kan köra minst 40 km/h får köra där.")


PRIO = [("huvudled", "Från en anslutande väg till höger kommer en bil.", "Köra vidare försiktigt, eftersom bilen från höger har väjningsplikt"),
        ("huvudled", "Från vänster kommer en lastbil från en anslutande väg.", "Köra vidare försiktigt, eftersom lastbilen har väjningsplikt"),
        ("huvudled-slut", "Vid nästa korsning finns inga märken och från höger kommer en bil.", "Lämna företräde åt bilen från höger"),
        ("vajningsplikt", "Från vänster kommer en cyklist på vägen du kör ut på.", "Lämna företräde åt cyklisten"),
        ("vajningsplikt", "Vägen du kör ut på är helt fri.", "Köra vidare utan att stanna"),
        ("stopplikt", "Vägen du kör ut på är helt fri.", "Stanna vid stopplinjen och sedan köra vidare"),
        ("stopplikt", "Från höger kommer en bil på den korsande vägen.", "Stanna vid stopplinjen och lämna företräde"),
        ("korsning", "Det finns inga andra märken. Från höger kommer en moped.", "Lämna företräde åt mopeden från höger"),
        ("korsning", "Det finns inga andra märken. Från vänster kommer en skåpbil.", "Köra vidare försiktigt, eftersom skåpbilen från vänster ska lämna dig företräde")]


def priority(R, lv):
    k, sit, a = R.choice(PRIO)
    w = pick3(R, [x[2] for x in PRIO] + ["Tuta och köra", "Alltid vänta tills korsningen är helt tom i båda riktningar"], a)
    return item(S.one(k) + "Du kommer fram till en korsning och har passerat det här märket. %s Vad gör du?" % sit, a, w,
                "Vid %s gäller: %s. %s" % (Q.nm(k), S.SIGNS[k]["meaning"], a + "."))


# ================================================================ trafiksignaler, polisen och vägmarkeringar
L_QA = [
    ("Vad betyder rött och gult ljus samtidigt?", "Att det snart blir grönt; du ska förbereda dig men vänta tills det blir grönt",
     ["Att du får köra direkt", "Att signalen är trasig", "Att du ska stanna även när det blir grönt"],
     "I Sverige visar signalen rött och gult samtidigt strax innan det blir grönt. Du får inte köra förrän det är grönt."),
    ("Vad betyder gult ljus?", "Att du ska stanna, om det inte går att stanna säkert",
     ["Att du ska gasa för att hinna", "Att du får köra om vägen är fri", "Att signalen snart blir grön"],
     "Gult ljus betyder stopp, om du inte är så nära att du inte kan stanna säkert."),
    ("Vad betyder blinkande gult ljus?", "Att du ska vara försiktig; märken och väjningsregler gäller",
     ["Att du alltid har företräde", "Att du måste stanna", "Att signalen strax blir grön"],
     "Vid blinkande gult ljus gäller vägmärkena och de vanliga väjningsreglerna. Kör försiktigt."),
    ("Du svänger höger vid grönt ljus. En cyklist kör rakt fram till höger om dig. Vad gör du?", "Lämnar företräde åt cyklisten",
     ["Kör före eftersom du har grönt", "Tutar", "Svänger snabbt framför cyklisten"],
     "När du svänger ska du lämna företräde åt cyklister och gående som korsar vägen du svänger in på."),
    ("En polis står i en korsning och sträcker upp en arm. Vad betyder det?", "Stopp för all trafik som närmar sig",
     ["Kör om vägen är fri", "Sväng höger", "Öka farten"],
     "En uppsträckt arm betyder stopp för alla som närmar sig korsningen."),
    ("Vad gäller först: polisens tecken eller trafiksignalen?", "Polisens tecken",
     ["Trafiksignalen", "Vägmärkena", "Högerregeln"],
     "Ordningen är: polisens tecken, trafiksignaler, vägmärken och sist trafikreglerna."),
    ("Vad är en spärrlinje?", "En heldragen linje som du inte får korsa eller köra på",
     ["En streckad linje som du får korsa", "En linje vid en parkeringsplats", "En linje som bara gäller lastbilar"],
     "En spärrlinje är heldragen. Du får inte korsa den eller köra på den."),
    ("Vad betyder en varningslinje?", "Att du ska vara extra försiktig om du korsar den, eftersom sikten eller trafiken gör det farligt",
     ["Att du aldrig får korsa den", "Att det kommer en järnväg", "Att du har huvudled"],
     "En varningslinje har långa streck och korta mellanrum. Du får korsa den, men det kräver extra försiktighet."),
    ("Vad betyder en rad vita trianglar tvärs över körfältet?", "En väjningslinje: du har väjningsplikt",
     ["Ett farthinder", "Du har företräde", "Ett övergångsställe"],
     "Den streckade linjen med trianglar är en väjningslinje. Den visar var du ska stanna om du behöver lämna företräde."),
    ("Vad gäller vid en stopplinje när det inte finns någon trafiksignal?", "Där finns stopplikt och du ska stanna vid linjen",
     ["Du får köra om vägen är fri", "Du ska bara blinka", "Den gäller bara på natten"],
     "En heldragen tvärgående linje utan signal visar var du ska stanna vid stopplikt."),
    ("Vad betyder ett rött kryss ovanför ditt körfält på en motorväg?", "Körfältet är stängt och du ska byta körfält",
     ["Du får köra fortare", "Det är förbud att parkera", "Det är slut på motorvägen"],
     "Ett rött kryss ovanför körfältet betyder att körfältet är stängt längre fram. Byt i god tid och på ett säkert sätt."),
    ("Vad gäller för gula linjer vid ett vägarbete?", "De gäller före de vita linjerna",
     ["De gäller bara för lastbilar", "De vita linjerna gäller först", "De betyder att du får köra fortare"],
     "Tillfälliga gula linjer vid vägarbeten gäller före de vanliga vita linjerna."),
]
L_TF = [
    "efter rött ljus visar signalen [rött och gult samtidigt|gult|blinkande gult|grönt och gult]",
    "rött och gult samtidigt betyder att du ska [vänta tills det blir grönt|köra direkt|stanna även vid grönt|backa]",
    "vid gult ljus ska du stanna [om det kan ske säkert|alltid mitt i korsningen|aldrig|bara på natten]",
    "vid blinkande gult ljus gäller [vägmärkena och väjningsreglerna|alltid stopplikt|alltid företräde för dig|bara högerregeln för cyklister]",
    "polisens tecken gäller före [trafiksignaler och vägmärken|ingenting|bara vägmärken|bara högerregeln]",
    "en uppsträckt arm hos polisen betyder [stopp|kör|sväng höger|öka farten]",
    "en spärrlinje får du [inte korsa|korsa om det är säkert|korsa på natten|korsa med släp]",
    "en varningslinje har [långa streck och korta mellanrum|korta streck och långa mellanrum|en heldragen linje|inga mellanrum]",
    "en rad vita trianglar tvärs över körfältet är en [väjningslinje|stopplinje|spärrlinje|kantlinje]",
    "tillfälliga [gula|röda|blå|gröna] linjer vid vägarbete gäller före de vita",
    "ett rött kryss ovanför körfältet betyder att körfältet är [stängt|öppet|för bussar|för motorcyklar]",
    ("när två linjer ligger bredvid varandra gäller linjen på din sida", "när två linjer ligger bredvid varandra gäller alltid den streckade"),
    ("en väjningslinje visar var du ska stanna om du behöver lämna företräde", "en väjningslinje betyder att du alltid ska stanna"),
]
POLICE = [("sträcker upp en arm", "Stanna", "En uppsträckt arm betyder stopp för all trafik som närmar sig."),
          ("håller en arm rakt ut åt sidan och har ansiktet mot dig", "Stanna", "Trafik framifrån och bakifrån ska stanna när polisen har armen utsträckt åt sidan."),
          ("håller en arm rakt ut åt sidan och har sidan mot dig", "Köra om vägen är fri", "Trafik från sidan får köra."),
          ("svänger en lampa upp och ner framför bilen", "Stanna", "En ljussignal som rörs upp och ner betyder stopp."),
          ("visar en stoppskylt med handen", "Stanna", "En polis eller vägarbetare med stoppskylt ska du alltid följa.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Trafiksignalen visar grönt.", " Trafiksignalen visar rött.", " Vid din väg står ett stoppliktsmärke.", " Du kör på en huvudled."])
    w = pick3(R, ["Stanna", "Köra om vägen är fri", "Följa trafiksignalen", "Bara svänga höger", "Tuta och köra"], a)
    return item("I en korsning dirigerar en polis trafiken. Polisen %s.%s Vad gör du?" % (pose, lamp), a, w,
                "Polisens tecken gäller före trafiksignaler och vägmärken. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 70])
    react, brake = stop_dist(v)
    stop = react + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Stanna, eftersom det går att stanna säkert" if can else "Köra vidare, eftersom jag inte kan stanna säkert"
    w = ["Stanna, eftersom det går att stanna säkert", "Köra vidare, eftersom jag inte kan stanna säkert", "Gasa kraftigt för att hinna", "Stanna mitt i korsningen"]
    w = [x for x in w if x != a]
    return item("Du kör %d km/h. Signalen slår om till gult när du är %d meter från stopplinjen. Din stoppsträcka är ungefär %d meter. Vad gör du?"
                % (v, d, round(stop)), a, w,
                ("Din stoppsträcka (%d m) är kortare än avståndet till linjen (%d m). Kan du stanna säkert, ska du stanna vid gult." if can else
                 "Din stoppsträcka (%d m) är längre än avståndet till linjen (%d m). Du kan inte stanna säkert, så du kör vidare.") % (round(stop), d))


FLASH = [("väjningsplikt", "höger", "Lämna företräde, eftersom det är väjningsplikt för din väg"),
         ("väjningsplikt", "vänster", "Lämna företräde, eftersom det är väjningsplikt för din väg"),
         ("huvudled", "höger", "Köra vidare försiktigt, eftersom jag kör på huvudled"),
         ("huvudled", "vänster", "Köra vidare försiktigt, eftersom jag kör på huvudled"),
         ("stopplikt", "vänster", "Stanna och lämna företräde, eftersom det är stopplikt"),
         ("inget märke", "höger", "Lämna företräde åt bilen från höger, eftersom högerregeln gäller"),
         ("inget märke", "vänster", "Köra vidare försiktigt, eftersom bilen från vänster ska lämna mig företräde")]


def yellow_flash(R, lv):
    sg, side, a = R.choice(FLASH)
    w = pick3(R, [x[2] for x in FLASH] + ["Vänta tills signalen blir grön"], a)
    txt = "Det finns inget vägmärke vid din väg" if sg == "inget märke" else "Vid din väg står märket %s" % sg
    return item(S.light_svg([None, "flash", None]) + "Signalen blinkar gult. %s. Från %s kommer en bil. Vad gör du?" % (txt, side), a, w,
                "Vid blinkande gult ljus avgör vägmärkena vem som har företräde. Finns inget märke gäller högerregeln.")


TEETH = [("På vägen du kör ut på kommer en cyklist från vänster.", "Lämna företräde åt cyklisten"),
         ("På vägen du kör ut på närmar sig en bil från höger.", "Lämna företräde åt bilen"),
         ("Vägen du kör ut på är helt fri.", "Köra vidare utan att stanna, eftersom du bara behöver stanna om det behövs"),
         ("På vägen du kör ut på närmar sig en moped från höger.", "Lämna företräde åt mopeden"),
         ("På vägen du kör ut på kommer en buss från vänster.", "Lämna företräde åt bussen")]


def teeth(R, lv):
    sit, a = R.choice(TEETH)
    w = pick3(R, [x[1] for x in TEETH] + ["Köra vidare, eftersom trianglarna ger dig företräde", "Alltid stanna i tre sekunder"], a)
    return item(S.teeth_svg() + "Du kör den blå bilen mot väjningslinjen. %s Vad gör du?" % sit, a, w,
                "Väjningslinjen betyder väjningsplikt mot all trafik på vägen du kör ut på. Stanna behöver du bara om det behövs.")


ORDER = [("En polis vinkar fram dig fast trafiksignalen visar rött", "Köra, eftersom polisens tecken gäller före signalen"),
         ("Signalen visar grönt, men vid din väg står ett väjningspliktsmärke", "Följa signalen, eftersom signaler gäller före vägmärken"),
         ("Signalen blinkar gult och vid din väg står stoppliktsmärket", "Stanna, eftersom märkena gäller vid blinkande gult"),
         ("Vid ett vägarbete ligger gula linjer över de gamla vita", "Följa de gula linjerna"),
         ("Det finns varken märken eller signaler och från höger kommer en bil", "Lämna företräde, eftersom högerregeln gäller")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Köra, eftersom jag kör på den bredare vägen", "Alltid vänta på polisen"], a)
    return item("%s. Vad gör du?" % sit, a, w,
                "Ordningen är: polisens tecken, trafiksignaler, vägmärken och sist trafikreglerna. Tillfälliga gula linjer gäller före vita.")


UNITS = [
    U("varningsmarken", 1, "Varningsmärken: kurvor, korsningar, järnväg, älg och rådjur", "Varningsmärken",
      "Körkortsteori B: varningsmärken – kurvor, korsningar, halka, barn, älg och rådjur, vägarbete och järnvägskorsningar. 1000 frågor med svar.",
      "Gul triangel: var uppmärksam och sänk farten", "Vad tilläggstavlorna säger, hur du gör när vilt dyker upp och hur du kör vid en järnvägskorsning.",
      "Varningsmärken (A), tilläggstavlor och rätt beteende vid fara",
      ["<b>Varningsmärken</b> är trianglar med gul botten, röd kant och spetsen uppåt. De förbjuder inget, men kräver att du är <b>extra uppmärksam</b>.",
       "En <b>tilläggstavla</b> med ett avstånd talar om hur långt det är till faran. Pilar på tavlan visar hur lång sträckan med fara är.",
       "Vid en <b>järnvägskorsning</b> stannar du när ljusen blinkar eller bommarna går ner. På spåren får du aldrig stanna."],
      [("Du kör 70 km/h förbi märket ”varning för älg”. Hur lång är ungefär din stoppsträcka?",
        ["Reaktionssträcka: 70 ÷ 3,6 ≈ 19 m", "Bromssträcka: (70 ÷ 10)² ÷ 2 ≈ 25 m"], "Ungefär 44 meter")],
      ["Strunta i märket för att du inte ser faran ännu.", "Väja häftigt för ett djur i stället för att bromsa.", "Köra ut på en järnvägskorsning när det inte finns plats efter spåren."],
      [("Måste jag stanna vid ett varningsmärke?", "Nej. Ett varningsmärke kräver extra uppmärksamhet och, om det behövs, lägre fart."),
       ("Vad gör jag efter en olycka med vilt?", "Sätt ut varningstriangeln, märk platsen om du kan och ring 112. Kollision med till exempel älg, rådjur och vildsvin måste anmälas till polisen.")],
      dict(qa=A_QA, tf=A_TF, topic="varningsmärken"),
      [(14, ctx(Q.meaning(A_), GEN)), (10, ctx(Q.action(A_), GEN)), (8, ctx(Q.name(A_), GEN)), (12, Q.pick(A_, ALL)), (8, Q.odd_kind(A_, ALL)),
       (6, Q.pair(A_)), (8, ctx(hazard, WX)), (12, ctx(a_dist, GEN)), (10, ctx(moose, WX)), (12, ctx(rail, GEN))]),
    U("forbudsmarken-och-pabudsmarken", 2, "Förbuds- och påbudsmärken: infart, parkering, omkörning och rondell", "Förbuds- och påbudsmärken",
      "Körkortsteori B: förbuds- och påbudsmärken – hastighetsbegränsning, förbud mot infart, förbud att parkera och att stanna, omkörningsförbud och cirkulationsplats. 1000 frågor.",
      "Röd kant förbjuder, blå rund skylt påbjuder", "Stanna eller parkera, vem du får köra om vid omkörningsförbud, att blinka i cirkulationsplats och för hög fart.",
      "Förbudsmärken (C) och påbudsmärken (D), att stanna och parkera samt hastighetsöverträdelser",
      ["<b>Runda märken med gul botten och röd kant</b> förbjuder något, <b>runda blå märken</b> påbjuder något.",
       "Att <b>stanna</b> är att stå still kort för att släppa av eller på passagerare eller lasta. Att <b>parkera</b> är att lämna bilen längre. Vid förbud att parkera får du stanna, vid förbud att stanna och parkera inte.",
       "I en <b>cirkulationsplats</b> blinkar du höger innan du kör ut. Med väjningsplikt vid infarten har trafiken i cirkulationsplatsen företräde."],
      [("Du kör 58 km/h där gränsen är 40 km/h. Hur lång är stoppsträckan?", ["58 ÷ 3,6 ≈ 16 m", "(58 ÷ 10)² ÷ 2 ≈ 17 m"], "Ungefär 33 meter, mot ungefär 19 meter i 40 km/h")],
      ["Stanna för att släppa av någon där det är förbud att stanna och parkera.", "Tro att du inte får köra om en cyklist vid omkörningsförbud.",
       "Blinka vänster när du kör in i en cirkulationsplats."],
      [("Vem har företräde i en cirkulationsplats?", "Nästan alltid trafiken i cirkulationsplatsen, eftersom det är väjningsplikt vid infarterna. Utan väjningsplikt gäller högerregeln."),
       ("Hur länge gäller ett hastighetsmärke?", "Tills ett nytt hastighetsmärke kommer eller begränsningen upphör.")],
      dict(qa=C_QA, tf=C_TF, topic="förbuds- och påbudsmärken"),
      [(12, ctx(Q.meaning(C_ + D_), GEN)), (10, ctx(Q.action(C_ + D_), GEN)), (6, Q.name(C_ + D_)), (10, Q.pick(C_ + D_, ALL)), (5, Q.odd_kind(C_ + D_, ALL)),
       (5, Q.pair(C_ + D_)), (4, Q.group_of(ALL)), (4, Q.shape), (20, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN)),
       (10, ctx(overtake, GEN))]),
    U("vajningsplikt-huvudled-och-omraden", 3, "Väjningsplikt, stopplikt, huvudled, tättbebyggt område och motorväg", "Väjningsplikt och områden",
      "Körkortsteori B: väjningsplikt och stopplikt, huvudled, tättbebyggt område, gångfartsområde, motortrafikled, motorväg och hastighetsgränserna. 1000 frågor med svar.",
      "Gul romb ger företräde, husskylt: 50 km/h", "Väjningspliktsmärken i korsningar, bashastigheterna, gångfartsområdet och vilka fordon som får köra på motorväg.",
      "Väjningspliktsmärken (B), anvisningsmärken (E) och hastighetsgränser",
      ["Den <b>gula romben</b> är huvudled. Vid <b>väjningsplikt</b> lämnar du företräde, vid <b>stopplikt</b> stannar du alltid.",
       "I <b>tättbebyggt område</b> gäller 50 km/h, utanför 70 km/h om inget annat anges. Högsta gränsen är 120 km/h på vissa <b>motorvägar</b>.",
       "I ett <b>gångfartsområde</b> kör du i gångfart och parkerar bara på markerade platser. Den som kör ut har väjningsplikt."],
      [("Du passerar märket ”tättbebyggt område upphör”. Inga andra märken syns. Vilken hastighet gäller?", ["Utanför tättbebyggt område är bashastigheten 70 km/h"], "70 km/h")],
      ["Sänka farten först vid de första husen i stället för vid märket.", "Köra fortare än gångfart i ett gångfartsområde.",
       "Inte stanna helt vid stopplikt för att vägen ser fri ut."],
      [("Gäller 50 km/h i tättbebyggt område även på natten?", "Ja, om inte märken visar något annat."),
       ("Får jag köra moped klass II på motorvägen?", "Nej. På motorväg får bara fordon som kan och får köra i minst 40 km/h köra.")],
      dict(qa=B_QA, tf=B_TF, topic="väjningsplikt och områden"),
      [(10, ctx(Q.meaning(B_ + E_), GEN)), (8, ctx(Q.action(B_ + E_), GEN)), (6, Q.name(B_ + E_)), (10, Q.pick(B_ + E_, ALL)), (5, Q.odd_kind(B_ + E_, ALL)),
       (5, Q.pair(B_ + E_)), (5, Q.shape), (20, ctx(zone_speed, GEN)), (14, ctx(motorway_rules, GEN)), (18, ctx(priority, GEN))]),
    U("trafiksignaler-polisen-och-vagmarkeringar", 4, "Trafiksignaler, polisens tecken och vägmarkeringar", "Signaler och linjer",
      "Körkortsteori B: trafiksignalernas ordning, rött och gult samtidigt, blinkande gult, polisens tecken, väjningslinje, spärrlinje, varningslinje och rött kryss. 1000 frågor.",
      "Rött och gult: snart grönt, men vänta", "Gult och blinkande gult ljus, polisens tecken, ordningen mellan regler, väjningslinjen och spärrlinjen.",
      "Trafiksignaler, polisens anvisningar, vägmarkeringar och körfältssignaler",
      ["Signalen går från <b>grönt till gult till rött</b>, sedan <b>rött och gult</b> och till sist grönt. Vid gult stannar du om det kan ske säkert.",
       "<b>Ordningen</b>: polisens tecken, trafiksignaler, vägmärken och sist trafikreglerna.",
       "En <b>spärrlinje</b> får du inte korsa. En <b>väjningslinje</b> betyder väjningsplikt. Ett <b>rött kryss</b> stänger körfältet."],
      [("Signalen visar grönt, men polisen sträcker upp en arm. Vad gör du?", ["Polisens tecken gäller före signalen", "En uppsträckt arm betyder stopp"], "Stannar")],
      ["Köra redan vid rött och gult ljus.", "Gasa vid gult fast du kan stanna säkert.", "Korsa en spärrlinje för att köra om."],
      [("Får jag köra mot gult?", "Bara om du inte kan stanna säkert före stopplinjen."),
       ("Vad gäller först: polisen eller trafiksignalen?", "Polisens tecken gäller före trafiksignaler och vägmärken.")],
      dict(qa=L_QA, tf=L_TF, topic="signaler och linjer", w_roman=3, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(yellow_flash, GEN)), (12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (14, ctx(Q.centre, GEN)),
       (16, ctx(police, GEN)), (14, ctx(yellow_scene, GEN)), (10, ctx(teeth, GEN)), (10, ctx(order, GEN))]),
]
