# -*- coding: utf-8 -*-
"""Teoriprøven kategori B, del 1: advarselstavler, forbuds- og påbudstavler, vigepligt, hovedvej og oplysningstavler,
lyskurve, politiets tegn og afmærkning (drv.py dk faerdselstavler-og-afmaerkning)."""
import drv
import dk_drv_signs as S
import dk_drv_q as Q
from sci_common import item
from us_dmv import near, cap

A_, B_, C_, D_, E_ = S.keys("A"), S.keys("B"), S.keys("C"), S.keys("D"), S.keys("E")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("dk", *a, **k)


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


GEN = ["", "Du kører i personbil.", "Du kører med to venner til stranden.", "Du øvelseskører med din kørelærer.",
       "Du kører på arbejde en tidlig morgen.", "Du kører din lillesøster i skole.", "Du kører i en lånt bil.", "Du kører med fyldt bagagerum.",
       "Du kører gennem en landsby i Jylland.", "Du kører hjem fra sommerhuset en søndag."]
WX = ["", "Det er mørkt.", "Det regner.", "Det er tåget.", "Det er tidligt om morgenen.", "Solen står lavt lige foran dig.", "Det er tusmørke."]


def stop_dist(v):
    return v / 3.6, (v / 10) ** 2 / 2


# ================================================================ advarselstavler
A_QA = [
    ("Hvilken form og farve har advarselstavler i Danmark?", "En trekant med hvid bund, rød kant og spidsen opad",
     ["En rund tavle med hvid bund og rød kant", "Et blåt rektangel med hvidt symbol", "En trekant med hvid bund og spidsen nedad"],
     "Advarselstavler er trekanter med hvid bund, rød kant og spidsen opad. En trekant med spidsen nedad betyder ubetinget vigepligt."),
    ("Hvad kræver en advarselstavle af dig?", "At du er ekstra opmærksom og tilpasser farten til faren",
     ["At du altid standser ved tavlen", "At du bruger hornet", "At du tænder havariblinket"],
     "En advarselstavle forbyder ingenting, men fortæller, at der kommer en fare. Du skal være ekstra opmærksom og sænke farten, hvis det er nødvendigt."),
    ("Under en advarselstavle står en undertavle med »200 m«. Hvad betyder det?", "Faren begynder om cirka 200 meter",
     ["Faren er 200 meter lang", "Du må køre 200 meter endnu", "Du skal holde 200 meters afstand til bilen foran"],
     "En undertavle med kun en afstand fortæller, hvor langt der er til faren."),
    ("Hvor langt før faren står en advarselstavle normalt uden for byzone?", "Mellem 150 og 250 meter før",
     ["Lige ved faren", "1 kilometer før", "10 meter før"],
     "Uden for byzone står advarselstavler normalt 150–250 m før farestedet. Står de et andet sted, viser en undertavle afstanden."),
    ("Hvornår er risikoen for at påkøre vildt størst?", "I tusmørket og ved daggry, især om efteråret og vinteren",
     ["Midt på dagen", "Kun om sommeren", "Kun i weekenderne"],
     "Rådyr og hjorte er mest i bevægelse ved daggry og i tusmørket, og risikoen er størst i den mørke tid af året."),
    ("Et rådyr dukker pludselig op på vejen. Hvad er som regel klogest?", "At bremse kraftigt og holde rattet lige",
     ["At svinge kraftigt til siden", "At give gas for at nå forbi", "At slippe rattet"],
     "En kraftig undvigemanøvre ender ofte i grøften eller mod modkørende. Det er bedre at bremse og styre ligeud."),
    ("Du ser et rådyr krydse vejen foran dig. Hvad bør du tænke på?", "Der kommer ofte flere dyr efter det første",
     ["Dyret springer altid tilbage", "Der er aldrig mere end ét dyr", "Du skal bruge hornet og give gas forbi"],
     "Rådyr går ofte flere sammen. Sænk farten, og vær klar til flere dyr."),
    ("Hvad står lige foran en jernbaneoverkørsel uden bomme?", "Et krydsmærke",
     ["En stoptavle", "En tavle for ubetinget vigepligt", "En tavle for parkering forbudt"],
     "Krydsmærket står ved overkørslen. Toget har altid forret."),
    ("Hvad gør du ved tavlen »glat kørebane«?", "Kører roligt og undgår bratte opbremsninger, accelerationer og rattbevægelser",
     ["Kører hurtigere for at komme hurtigt forbi", "Holder bremsepedalen inde", "Tænder tågebaglygten"],
     "På en glat vej mister dækkene hurtigt grebet. Rolig kørsel uden bratte bevægelser hjælper."),
    ("Hvad gør du før en lang og stejl nedkørsel?", "Skifter til et lavere gear i tide og bruger motorbremsen",
     ["Kører i frigear", "Bremser kun med fodbremsen hele vejen", "Trækker håndbremsen"],
     "På en lang nedkørsel kan bremserne blive overophedede, hvis du kun bruger fodbremsen. Et lavere gear hjælper dig med at bremse."),
    ("Hvad advarer tavlen med et udråbstegn om?", "En fare, som ikke har sin egen tavle",
     ["En politikontrol", "Ophør af alle forbud", "En parkeringsplads"],
     "Tavlen »anden fare« advarer om en fare, som ikke har sin egen tavle. Ofte står det på en undertavle, hvad det er."),
    ("Hvad betyder krydsmærket med en undertavle, der viser flere spor?", "Overkørslen har mere end ét spor",
     ["Der kommer flere tog efter hinanden", "Overkørslen har bomme", "Du kan køre over uden at se dig for"],
     "Ved flere spor kan ét tog skjule et andet. Vent, til du kan se, at alle spor er frie."),
    ("Hvad gør du ved tavlen »indsnævret vej«?", "Sænker farten og ser efter modkørende",
     ["Tager altid forkørselsretten", "Kører op på fortovet", "Tænder havariblinket"],
     "Når vejen bliver smallere, bliver der mindre plads. Kør roligt, og tilpas dig de modkørende."),
]
A_TF = [
    "advarselstavler er trekanter med spidsen [opad|nedad|til venstre|til højre]",
    "advarselstavler har i Danmark [hvid|gul|blå|grøn] bund",
    "en undertavle med kun en afstand fortæller [hvor langt der er til faren|hvor hurtigt du må køre|hvor du må parkere|hvor lang strækningen er]",
    "uden for byzone står advarselstavler normalt [150–250 m|10–20 m|500–800 m|1–2 km] før faren",
    "tavlen med et kryds advarer om et vejkryds, hvor [højre vigepligt|hovedvejsreglen|venstre vigepligt|stoppligt] gælder",
    "rådyr er mest i bevægelse [i tusmørket og ved daggry|midt på dagen|kun om sommeren|kun om søndagen]",
    "på en glat vej skal du undgå [bratte opbremsninger og rattbevægelser|at holde jævn fart|lav fart|stor afstand til bilen foran]",
    "før en stejl nedkørsel skal du i tide [skifte til et lavere gear|skifte til et højere gear|køre i frigear|trække håndbremsen]",
    "krydsmærket står ved en jernbaneoverkørsel [uden bomme|med bomme|for letbanen|efter krydset]",
    "tavlen med et udråbstegn advarer om [en anden fare|en politikontrol|en parkeringsplads|ophør af et forbud]",
    "tavlen med børn står ofte ved [en skole eller legeplads|en motorvej|en tankstation|en jernbaneoverkørsel]",
    "når et rådyr har krydset vejen, skal du være klar til [flere dyr|at der ikke kommer flere|at sætte farten op med det samme|at vejen er fri resten af turen]",
    ("en advarselstavle kræver ekstra opmærksomhed", "en advarselstavle betyder altid, at du skal standse"),
    ("ved indsnævret vej skal du se efter modkørende", "ved indsnævret vej har du altid forkørselsret"),
]
HAZ = [("fare", "En fare, som ikke har sin egen tavle"), ("born", "Børn ved en skole eller legeplads"), ("vildt", "Rådyr og andet vildt, som kan krydse vejen"),
       ("kvaeg", "Kreaturer på vejen"), ("glat", "Glat kørebane"), ("sne", "Isglat eller sneklædt kørebane"), ("vejarbejde", "Arbejde på vejen"),
       ("fodgaengere-a", "Et fodgængerfelt"), ("cyklister", "Cyklister og knallertførere"), ("uden-bomme", "En jernbaneoverkørsel uden bomme"),
       ("bomme", "En jernbaneoverkørsel med bomme"), ("bakke", "En stejl nedkørsel"), ("indsnaevring", "En vej, der bliver smallere fra begge sider"),
       ("ujaevn", "En ujævn vej eller et bump"), ("lys-a", "Et lyskryds"), ("kurve", "Et farligt sving"),
       ("kurver", "Flere farlige sving, det første til venstre"), ("kryds", "Et vejkryds, hvor højre vigepligt gælder"), ("letbane", "En letbane, der krydser vejen"),
       ("rundkorsel-a", "En rundkørsel")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Hvad advarer denne tavle om?", a, w, "Det er tavlen »%s«: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def a_dist(R, lv):
    k = R.choice([x for x in A_ if not x.startswith("krydsmaerke")])
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800])
    if R.random() < 0.6:
        opts = ["Om cirka %d meter" % x for x in (50, 100, 150, 200, 250, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Under denne tavle står en undertavle med »%d m«. Hvor begynder faren?" % z, "Om cirka %d meter" % z,
                    opts[:3], "En undertavle med en afstand fortæller, hvor langt der er til faren: cirka %d meter." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "På en strækning på cirka %d km" % km
    w = ["Om cirka %d km" % km, "Kun de første %d meter" % (km * 100), "På en strækning på cirka %d km" % (km + 2)]
    return item(S.one(k) + "Under denne tavle står en undertavle med »%d km« og pile op og ned. Hvad betyder det?" % km, a, w,
                "Pile på undertavlen betyder, at faren gælder på hele strækningen: her cirka %d km." % km)


def deer(R, lv):
    v = R.choice([50, 60, 70, 80, 90])
    react, brake = stop_dist(v)
    s = round(react + brake)
    a = "Cirka %d meter" % s
    w = ["Cirka %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    animal = R.choice(["et rådyr", "en kronhjort", "en dåhjort", "et vildsvin"])
    return item(S.one("vildt") + "Du kører %d km/t forbi denne tavle og ser pludselig %s på vejen. Hvor lang er din stoplængde cirka? "
                "Regn med en reaktionstid på 1 sekund (farten ÷ 3,6) og bremselængden (farten ÷ 10)² ÷ 2." % (v, animal), a, w[:3],
                "Reaktionslængde: %d ÷ 3,6 ≈ %d m. Bremselængde: (%d ÷ 10)² ÷ 2 = %d m. I alt cirka %d m." % (v, round(react), v, round(brake), s))


RAIL = [("Ved jernbaneoverkørslen blinker de røde lys, og en klokke ringer.", "Standse før overkørslen og vente, til lysene slukker"),
        ("Ved jernbaneoverkørslen begynder bommene at gå ned.", "Ikke køre ud på overkørslen, men standse før den"),
        ("Ved en overkørsel med krydsmærke ser du et tog et stykke væk.", "Standse og lade toget passere"),
        ("Efter overkørslen holder der kø, og der er ikke plads til din bil efter sporene.", "Vente før overkørslen, til der er plads efter sporene"),
        ("Bilen går i stå midt på sporene, og klokken begynder at ringe.", "Straks stige ud, få alle væk fra sporene og ringe 112"),
        ("Et tog har netop passeret en overkørsel med flere spor, men de røde lys blinker stadig.", "Vente, fordi der kan komme et tog mere på et andet spor")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Køre hurtigt over, før toget kommer", "Køre i slalom uden om bommene"], a)
    return item("%s Hvad gør du?" % sit, a, w,
                "Røde blinkende lys og bomme, der går ned, betyder, at du ikke må køre ud på overkørslen. På sporene må du aldrig standse, "
                "så du kører kun over, hvis der er plads efter sporene.")


# ================================================================ forbuds- og påbudstavler
C_QA = [
    ("Hvad betyder runde tavler med hvid bund og rød kant?", "Et forbud, for eksempel indkørsel forbudt eller en hastighedsbegrænsning",
     ["En advarsel om fare", "Vejvisning til en by", "Et påbud om at køre ad en bestemt vej"],
     "Runde tavler med hvid bund og rød kant er forbudstavler. Runde blå tavler er påbudstavler."),
    ("Hvad betyder runde blå tavler?", "Et påbud, for eksempel påbudt kørselsretning eller cykelsti",
     ["Et forbud", "En advarsel", "En parkeringsplads"],
     "Runde blå tavler fortæller, hvad du skal gøre. De er påbudstavler."),
    ("Hvornår er det standsning og ikke parkering?", "Når du holder under 3 minutter eller for af- og påstigning eller af- og pålæsning",
     ["Når du holder under 15 minutter", "Når motoren kører", "Når du har havariblinket tændt"],
     "Standsning kortere end 3 minutter og standsning for af- og påstigning eller af- og pålæsning er ikke parkering."),
    ("Må du standse for at sætte en passager af, hvor der er parkering forbudt?", "Ja, det er standsning, og det er tilladt",
     ["Nej, du må slet ikke standse", "Ja, men højst et kvarter", "Ja, hvis du har havariblinket tændt i en halv time"],
     "Tavlen »parkering forbudt« forbyder parkering. At standse for af- og påstigning er tilladt."),
    ("Må du sætte en passager af, hvor der er standsning forbudt?", "Nej, her må du slet ikke standse",
     ["Ja, hvis det går hurtigt", "Ja, hvis du tænder havariblinket", "Ja, hvis du bliver siddende i bilen"],
     "Ved »standsning forbudt« må du ikke standse, heller ikke et øjeblik."),
    ("Må du overhale en cyklist, hvor der er overhalingsforbud?", "Ja, forbuddet gælder motorkøretøjer med mere end to hjul",
     ["Nej, du må ikke overhale nogen", "Kun hvis cyklisten vinker", "Kun i byzone"],
     "Overhalingsforbuddet gælder motorkøretøjer med mere end to hjul. Cyklister, knallerter og motorcykler må du overhale, når det kan ske sikkert."),
    ("Hvad betyder tavlen »indkørsel forbudt«?", "Du må ikke køre ind på vejen fra denne retning",
     ["Du må ikke parkere her", "Vejen er lukket for gående", "Du skal standse her"],
     "Den røde tavle med en hvid streg betyder, at du ikke må køre ind fra din side, ofte fordi vejen er ensrettet."),
    ("Hvordan bruger du blinklyset i en rundkørsel?", "Du blinker til højre, før du kører ud",
     ["Du blinker til venstre hele tiden i rundkørslen", "Du blinker aldrig i en rundkørsel", "Du blinker til venstre, når du kører ud"],
     "Når du kører ud af rundkørslen, blinker du til højre, så andre kan se, hvad du vil."),
    ("Hvem har som regel forkørselsret i en rundkørsel?", "Trafikken i rundkørslen, fordi der er hajtænder og vigepligtstavler ved indkørslerne",
     ["Trafikken, der skal køre ind", "Altid det største køretøj", "Altid trafikken fra højre, også ved hajtænder"],
     "Næsten alle rundkørsler har ubetinget vigepligt ved indkørslerne. Så skal du holde tilbage for trafikken i rundkørslen."),
    ("Hvor længe gælder en tavle med hastighedsbegrænsning?", "Til der kommer en ny hastighedsbegrænsning, eller begrænsningen ophæves",
     ["Altid kun 500 meter", "Til næste kryds, også uden tavle", "Til slutningen af dagen"],
     "En hastighedsbegrænsning gælder, til der kommer en ny tavle, eller en tavle viser, at begrænsningen ophører."),
    ("Må du vende ved tavlen »U-vending forbudt«?", "Nej, du må ikke vende på det sted",
     ["Ja, hvis der ikke kommer nogen", "Ja, men kun om natten", "Ja, hvis du har havariblinket tændt"],
     "Tavlen forbyder U-vending på stedet. Find et andet sted, hvor det er tilladt og sikkert."),
    ("Hvad betyder en blå rund tavle med en hvid pil skråt ned mod højre?", "Du skal passere til højre for tavlen",
     ["Du skal svinge til højre", "Vejen skråner nedad", "Du må ikke overhale til højre"],
     "Det er tavlen »påbudt passage til højre«: du kører til højre for tavlen eller forhindringen."),
]
C_TF = [
    "runde tavler med hvid bund og rød kant er [forbudstavler|påbudstavler|advarselstavler|oplysningstavler]",
    "runde blå tavler er [påbudstavler|forbudstavler|advarselstavler|vigepligtstavler]",
    "hvor der er parkering forbudt, må du [standse for at sætte nogen af|parkere en time|parkere hele natten|slet ikke standse]",
    "hvor der er standsning forbudt, må du [ikke standse|parkere kort|læsse i en time|sætte nogen af]",
    "standsning kortere end [3|15|30|10] minutter er ikke parkering",
    "overhalingsforbuddet gælder motorkøretøjer med [mere end to hjul|to hjul|kun fire hjul|alle slags hjul]",
    "tavlen »indkørsel forbudt« betyder, at du ikke må køre ind [fra din side|i begge retninger på cykel|om natten|med anhænger]",
    "når du kører ud af en rundkørsel, blinker du til [højre|venstre|ingen side|først venstre og så højre]",
    "i en rundkørsel kører du [mod uret|med uret|i den retning, du vil|altid i den yderste vognbane]",
    "en hastighedsbegrænsning gælder, til [der kommer en ny tavle, eller den ophører|næste kryds uden tavle|500 meter efter tavlen|slutningen af dagen]",
    "på en cykelsti må du [ikke|kun om natten|altid|kun med havariblink] køre bil",
    "tavlen med ordet ZONE og tallet 40 gælder i [hele området|kun 100 meter|kun om natten|kun for lastbiler]",
    ("hvor der er parkering forbudt, må du læsse af og på", "hvor der er parkering forbudt, må du ikke læsse af og på"),
    ("ved al kørsel forbudt må du trække en cykel", "ved al kørsel forbudt må du heller ikke trække en cykel"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 40, 50, 60, 70, 80])
    over = R.choice([4, 7, 9, 12, 14, 17, 21, 24, 28, 33, 38, 44, 53, 58])
    v = lim + over
    k = R.randrange(4)
    if k == 0:
        a = "%d km/t" % over
        w = ["%d km/t" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("fart-%d" % lim) + "Du kører %d km/t forbi denne tavle. Hvor mange km/t for hurtigt kører du?" % v, a, w[:3], "%d − %d = %d km/t." % (v, lim, over))
    if k == 1:
        pct = over / lim * 100
        if abs(pct - 30) < 3 or abs(pct - 60) < 3:
            return None
        if pct > 60:
            a = "En bøde, et klip og betinget frakendelse af kørekortet"
        elif pct > 30:
            a = "En bøde og et klip i kørekortet"
        else:
            a = "En bøde"
        w = [x for x in ["En bøde", "En bøde og et klip i kørekortet", "En bøde, et klip og betinget frakendelse af kørekortet", "Ingenting, det er under 20 km/t"] if x != a]
        return item(S.one("fart-%d" % lim) + "Du bliver målt til %d km/t ved denne tavle. Hvad er den almindelige følge?" % v, a, w,
                    "Du kører %d km/t for hurtigt, altså cirka %d %%. Over 30 %% giver et klip, over 60 %% giver betinget frakendelse." % (over, round(pct)))
    if k == 2:
        d = R.choice([5, 10, 15, 20, 30])
        t0, t1 = d / lim * 60, d / v * 60
        gain = round(t0 - t1, 1)
        if gain < 0.5:
            return None
        f = lambda x: ("%.1f" % x).replace(".", ",").replace(",0", "") + " minutter"
        a = f(gain)
        w = list(dict.fromkeys(f(x) for x in (gain * 2, gain + 3, max(0.5, round(gain / 2, 1)), round(t1, 1)) if abs(x - gain) > 0.2))
        if len(w) < 3:
            return None
        return item(S.one("fart-%d" % lim) + "Du skal køre %d km. Hvor meget tid sparer du, hvis du kører %d km/t i stedet for %d km/t?" % (d, v, lim),
                    a, w[:3], "Med %d km/t tager det %s, med %d km/t tager det %s. Du sparer kun %s, men stoplængden bliver meget længere."
                    % (lim, f(round(t0, 1)), v, f(round(t1, 1)), a))
    react0, brake0 = stop_dist(lim)
    react1, brake1 = stop_dist(v)
    a = "Cirka %d meter" % round(react1 + brake1)
    w = ["Cirka %d meter" % x for x in sorted({round(react0 + brake0), round(brake1), round(react1 + brake1) + 25, round(react1)}) if x != round(react1 + brake1)]
    R.shuffle(w)
    return item(S.one("fart-%d" % lim) + "Du kører %d km/t forbi denne tavle. Hvor lang er din stoplængde? Regn reaktionslængden som farten ÷ 3,6 "
                "og bremselængden som (farten ÷ 10)² ÷ 2." % v, a, w[:3],
                "Reaktionslængde %d ÷ 3,6 ≈ %d m og bremselængde (%d ÷ 10)² ÷ 2 = %d m, altså cirka %d m. Med %d km/t havde den været cirka %d m."
                % (v, round(react1), v, round(brake1), round(react1 + brake1), lim, round(react0 + brake0)))


WANT = [("sætte en passager af", True), ("give din passager en kasse fra bagagerummet", True), ("handle i en time", False),
        ("vente ti minutter på en ven, som ikke er klar", False), ("lade bilen stå natten over", False),
        ("lade din bedstemor stige ind", True), ("hurtigt læsse en pakke af, som du afleverer med det samme", True), ("gå ind og købe en kop kaffe på caféen", False)]


def halt_scene(R, lv):
    key = R.choice(["parkering-forbudt", "standsning-forbudt"])
    want, quick = R.choice(WANT)
    if key == "standsning-forbudt":
        a, why = "Nej", "Ved standsning forbudt må du slet ikke standse, heller ikke kort."
    elif quick:
        a, why = "Ja", "Det er standsning: af- og påstigning eller af- og pålæsning. Det er tilladt, hvor der kun er parkering forbudt."
    else:
        a, why = "Nej", "Så lader du bilen holde længere end 3 minutter og ikke kun for af- og påstigning eller læsning. Det er parkering, og det er forbudt her."
    w = {"Ja": ["Nej", "Kun med havariblinket tændt", "Kun med en P-skive"],
         "Nej": ["Ja", "Kun med havariblinket tændt", "Kun med en P-skive"]}[a]
    return item(S.one(key) + "Her står denne tavle. Du vil %s. Må du det?" % want, a, w, why)


ROUND = [("du kører ind og skal tage første udkørsel", "Du blinker til højre allerede, når du kører ind"),
         ("du skal tage tredje udkørsel", "Du blinker til højre, før du kører ud ved tredje udkørsel"),
         ("du skal køre hele vejen rundt for at vende", "Du kører mod uret rundt og blinker til højre, før du kører ud"),
         ("du har passeret udkørslen før den, du skal tage", "Du blinker til højre for at vise, at du skal ud ved næste udkørsel")]
ROUND_W = ["Du blinker til venstre, til du har forladt rundkørslen", "Du tænder havariblinket", "Du blinker til venstre, før du kører ud"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("rundkorsel") + "Foran dig står denne tavle, og %s. Hvordan bruger du blinklyset?" % sit, a, w,
                    "Det vigtigste er, at du blinker til højre, før du kører ud af rundkørslen, så dem, der venter ved indkørslerne, kan se, hvad du gør.")
    teeth = R.random() < 0.65
    who = R.choice(["en varevogn", "en bus", "en motorcykel", "en personbil"])
    a = "Du, fordi der er ubetinget vigepligt ved indkørslen" if teeth else "%s, fordi højre vigepligt gælder, når der ikke er hajtænder" % cap(who)
    w = ["Du, fordi der er ubetinget vigepligt ved indkørslen", "%s, fordi højre vigepligt gælder, når der ikke er hajtænder" % cap(who),
         "Den, der kører hurtigst", "%s, fordi den er størst" % cap(who)]
    w = [x for x in w if x != a]
    return item(S.one("rundkorsel") + "Du kører i rundkørslen. Fra højre vil %s køre ind. Ved den indkørsel %s. Hvem har forkørselsret?"
                % (who, "er der hajtænder og en vigepligtstavle" if teeth else "er der hverken hajtænder eller vigepligtstavle"), a, w,
                "Med ubetinget vigepligt ved indkørslen har trafikken i rundkørslen forkørselsret. Uden den gælder højre vigepligt.")


OVERTAKE = [("en cyklist", "Ja, hvis det kan ske sikkert", "Overhalingsforbuddet gælder ikke cyklister."),
            ("en knallert, der kører 30 km/t", "Ja, hvis det kan ske sikkert", "En knallert har to hjul, så den er ikke omfattet af forbuddet."),
            ("en motorcykel uden sidevogn", "Ja, hvis det kan ske sikkert", "Tohjulede motorcykler er ikke omfattet af forbuddet."),
            ("en personbil, der kører 60 km/t", "Nej", "En personbil er et motorkøretøj med mere end to hjul."),
            ("en lastbil", "Nej", "En lastbil er et motorkøretøj med mere end to hjul."),
            ("en traktor", "Nej", "En traktor er et motorkøretøj med mere end to hjul."),
            ("en rytter til hest", "Ja, hvis det kan ske sikkert", "En hest er ikke et motorkøretøj.")]


def overtake(R, lv):
    who, a, why = R.choice(OVERTAKE)
    w = ["Ja, hvis det kan ske sikkert", "Nej", "Kun hvis du bruger hornet først", "Kun uden for byzone"]
    w = [x for x in w if x != a]
    return item(S.one("overhaling") + "Her står denne tavle. Foran dig kører %s. Må du overhale?" % who, a, w, why)


# ================================================================ vigepligt, hovedvej og oplysningstavler
B_QA = [
    ("Hvilken hastighedsgrænse gælder i byzone, når ingen tavler viser andet?", "50 km/t", ["30 km/t", "40 km/t", "60 km/t"],
     "Den generelle hastighedsgrænse i byzone (tættere bebygget område) er 50 km/t. Mange steder er der skiltet lavere grænser, for eksempel 40 eller 30 km/t."),
    ("Hvilken hastighedsgrænse gælder uden for byzone, når ingen tavler viser andet?", "80 km/t", ["70 km/t", "90 km/t", "60 km/t"],
     "Den generelle hastighedsgrænse uden for byzone er 80 km/t. På mange veje viser tavler en anden grænse."),
    ("Hvad er den generelle hastighedsgrænse på motorvej?", "130 km/t", ["110 km/t", "120 km/t", "100 km/t"],
     "På motorvej er grænsen 130 km/t, men mange steder er der skiltet en lavere grænse, for eksempel 110 km/t."),
    ("Hvad er den generelle hastighedsgrænse på motortrafikvej?", "80 km/t", ["100 km/t", "110 km/t", "60 km/t"],
     "På motortrafikvej er den generelle grænse 80 km/t. Nogle steder er der skiltet højere, højst 100 km/t."),
    ("Hvor hurtigt må du køre i et opholds- og legeområde?", "Højst 15 km/t", ["30 km/t", "20 km/t", "50 km/t"],
     "I et opholds- og legeområde må du højst køre 15 km/t, og de gående har forret."),
    ("Hvor må du parkere i et opholds- og legeområde?", "Kun på pladser, der er afmærket til parkering", ["Overalt undtagen på fortovet", "Overalt, men højst en time", "Ingen steder"],
     "I et opholds- og legeområde må du kun parkere på afmærkede pladser."),
    ("Du kører ud fra et opholds- og legeområde. Hvem har forkørselsret?", "Trafikken på vejen, du kører ud på; du har ubetinget vigepligt",
     ["Dig, hvis du kommer fra højre", "Den, der kommer først", "Kun de gående"],
     "Den, der kører ud fra et opholds- og legeområde, har ubetinget vigepligt for al trafik på vejen."),
    ("Hvilke køretøjer må køre på motorvej?", "Køretøjer, som må og kan køre mindst 40 km/t",
     ["Alle køretøjer, også cykler", "Kun personbiler", "Køretøjer, som kan køre mindst 100 km/t"],
     "På motorvej og motortrafikvej må kun køretøjer, som må og kan køre mindst 40 km/t, køre."),
    ("Hvad betyder den gule rombeformede tavle med hvid kant?", "Du kører på en hovedvej, og trafikken fra sidevejene har ubetinget vigepligt",
     ["Der kommer et kryds med højre vigepligt", "Du har ubetinget vigepligt", "Byzonen begynder"],
     "På en hovedvej har trafikken fra sidevejene ubetinget vigepligt over for dig, også trafikken fra højre."),
    ("Hvad betyder den røde trekant med spidsen nedad?", "Du har ubetinget vigepligt for trafikken på den vej, du kører ind på",
     ["Du har altid forkørselsret", "Der kommer et farligt sving", "Du skal altid standse helt"],
     "Ubetinget vigepligt betyder, at du skal lade de andre køre først. Standse skal du kun, hvis det er nødvendigt."),
    ("Hvad er forskellen på ubetinget vigepligt og stoppligt?", "Ved stop skal du altid standse, ved ubetinget vigepligt kun når det er nødvendigt",
     ["Der er ingen forskel", "Ved ubetinget vigepligt skal du altid standse", "Ved stop behøver du kun at sænke farten"],
     "Ved stoptavlen skal du altid standse helt ved stoplinjen, selv om vejen er fri."),
    ("Hvor skal du standse ved en stoptavle, hvis der ikke er nogen stoplinje?", "Der, hvor du har godt udsyn over den vej, du skal køre ind på",
     ["Midt i krydset", "Lige ved tavlen, selv om du ikke kan se noget", "Du behøver ikke at standse uden stoplinje"],
     "Uden stoplinje standser du der, hvor du har godt udsyn over den skærende vej."),
    ("Hvad gælder, når hovedvejen ophører?", "Andre regler, ofte højre vigepligt, gælder i krydsene efter tavlen",
     ["Du har stadig forkørselsret overalt", "Du skal standse i hvert kryds", "Hastighedsgrænsen bliver automatisk 30 km/t"],
     "Efter tavlen »hovedvej ophører« har du ikke længere forkørselsret. Se efter tavler, ellers gælder højre vigepligt."),
]
B_TF = [
    "den generelle hastighedsgrænse i byzone er [50|30|40|60] km/t",
    "den generelle hastighedsgrænse uden for byzone er [80|70|90|60] km/t",
    "den generelle hastighedsgrænse på motorvej er [130|110|120|100] km/t",
    "den generelle hastighedsgrænse på motortrafikvej er [80|100|110|60] km/t",
    "i et opholds- og legeområde må du højst køre [15|30|20|40] km/t",
    "i et opholds- og legeområde må du parkere [kun på afmærkede pladser|overalt|højst en time hvor som helst|på fortovet]",
    "den, der kører ud fra et opholds- og legeområde, har [ubetinget vigepligt|forkørselsret|altid stoppligt|altid grønt lys]",
    "på motorvej må kun køretøjer, som må og kan køre mindst [40|30|50|60] km/t, køre",
    "den gule rombeformede tavle betyder [hovedvej|ubetinget vigepligt|byzone|motorvej]",
    "ved en stoptavle skal du [altid standse|kun sænke farten|bruge hornet|blinke til højre]",
    "ved ubetinget vigepligt behøver du kun at standse [når det er nødvendigt|i hvert kryds|om natten|ved rødt lys]",
    "efter tavlen »hovedvej ophører« gælder ofte [højre vigepligt|hovedvejsreglen|stoppligt|venstre vigepligt]",
    ("på motorvej må du ikke vende", "på motorvej må du vende, hvis den er tom"),
    ("i et opholds- og legeområde har de gående forret", "i et opholds- og legeområde har bilerne forret frem for de gående"),
]


def zone_speed(R, lv):
    k = R.choice(["opholdsomrade", "motorvej", "motortrafikvej", "zone-40", "fart-60", "fart-90", "byzone", "byzone-slut"])
    s = {"opholdsomrade": "Højst 15 km/t", "motorvej": "Det, tavlerne viser, højst 130 km/t",
         "motortrafikvej": "80 km/t, hvis ikke andet er skiltet", "zone-40": "40 km/t", "fart-60": "60 km/t", "fart-90": "90 km/t",
         "byzone": "50 km/t, hvis ikke andet er skiltet", "byzone-slut": "80 km/t, hvis ikke andet er skiltet"}[k]
    w = [x for x in ["50 km/t, hvis ikke andet er skiltet", "80 km/t, hvis ikke andet er skiltet", "Højst 15 km/t", "40 km/t", "60 km/t", "90 km/t",
                     "Det, tavlerne viser, højst 130 km/t"] if x != s]
    R.shuffle(w)
    extra = R.choice(["", " Du ser ingen andre tavler med hastighedsbegrænsning.", " Det er nat, og vejen er tom.", " Det er godt vejr."])
    return item(S.one(k) + "Du har lige passeret denne tavle.%s Hvilken hastighedsgrænse gælder?" % extra, s, w[:3],
                "Ved %s gælder: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def area_speed(R, lv):
    place, a, why = R.choice([
        ("i et boligkvarter i byzone", "50 km/t", "I byzone er den generelle hastighedsgrænse 50 km/t."),
        ("på en landevej mellem to landsbyer", "80 km/t", "Uden for byzone er den generelle hastighedsgrænse 80 km/t."),
        ("gennem et bycentrum med gadelys og huse tæt sammen", "50 km/t", "I byzone er den generelle hastighedsgrænse 50 km/t."),
        ("på en grusvej gennem en skov uden for byen", "80 km/t", "Den generelle grænse uden for byzone er 80 km/t, men du skal tilpasse farten til vejen."),
        ("langs kysten uden bebyggelse", "80 km/t", "Uden for byzone gælder 80 km/t, hvis ikke tavler viser andet.")])
    w = [x for x in ["50 km/t", "80 km/t", "60 km/t", "70 km/t", "90 km/t"] if x != a]
    R.shuffle(w)
    return item("Du kører %s. Du har ikke set nogen tavle med hastighedsbegrænsning. Hvilken hastighedsgrænse gælder?" % place, a, w[:3],
                why + " Du skal altid tilpasse farten til forholdene.")


def motorway_rules(R, lv):
    rows = [("vende", "Nej"), ("bakke", "Nej"), ("standse i nødsporet for at holde pause", "Nej"), ("køre på en lille knallert", "Nej"),
            ("cykle", "Nej"), ("standse i nødsporet, når motoren er gået i stå", "Ja, hvis du ikke kan køre af vejen"),
            ("køre med en almindelig trailer i 80 km/t", "Ja"), ("køre forbi i højre side, når trafikken holder i kø", "Ja, hvis trafikken i alle vognbaner holder i kø"),
            ("standse for at samle en blaffer op", "Nej"), ("køre ind på motorvejen fra tilkørselsrampen", "Ja")]
    act, a = R.choice(rows)
    w = [x for x in ["Ja", "Nej", "Ja, hvis du ikke kan køre af vejen", "Ja, hvis trafikken i alle vognbaner holder i kø", "Kun om natten", "Kun med havariblinket tændt"] if x != a]
    R.shuffle(w)
    k = R.choice(["motorvej", "motortrafikvej"])
    return item(S.one(k) + "Du kører på en %s. Må du %s?" % (k, act), a, w[:3],
                "På motorvej og motortrafikvej må du ikke vende, bakke eller standse undtagen i nødstilfælde, og kun køretøjer, som må og kan køre mindst 40 km/t, må køre der.")


PRIO = [("hovedvej", "Fra en sidevej til højre kommer en bil.", "Køre forsigtigt videre, fordi bilen fra højre har ubetinget vigepligt"),
        ("hovedvej", "Fra venstre kommer en lastbil fra en sidevej.", "Køre forsigtigt videre, fordi lastbilen har ubetinget vigepligt"),
        ("hovedvej-slut", "I næste kryds er der ingen tavler, og fra højre kommer en bil.", "Holde tilbage for bilen fra højre"),
        ("vigepligt", "Fra venstre kommer en cyklist på den vej, du skal ud på.", "Holde tilbage for cyklisten"),
        ("vigepligt", "Den vej, du skal ud på, er helt fri.", "Køre videre uden at standse"),
        ("stop", "Den vej, du skal ud på, er helt fri.", "Standse ved stoplinjen og så køre videre"),
        ("stop", "Fra højre kommer en bil på den skærende vej.", "Standse ved stoplinjen og holde tilbage"),
        ("kryds", "Der er ingen andre tavler. Fra højre kommer en knallert.", "Holde tilbage for knallerten fra højre"),
        ("kryds", "Der er ingen andre tavler. Fra venstre kommer en varevogn.", "Køre forsigtigt videre, fordi varevognen fra venstre skal holde tilbage for dig")]


def priority(R, lv):
    k, sit, a = R.choice(PRIO)
    w = pick3(R, [x[2] for x in PRIO] + ["Bruge hornet og køre", "Altid vente, til krydset er helt tomt i begge retninger"], a)
    return item(S.one(k) + "Du kommer frem til et kryds og har passeret denne tavle. %s Hvad gør du?" % sit, a, w,
                "Ved %s gælder: %s. %s" % (Q.nm(k), S.SIGNS[k]["meaning"], a + "."))


# ================================================================ lyskurve, politiet og afmærkning
L_QA = [
    ("Hvad betyder rødt og gult lys samtidig?", "At der snart bliver grønt; du skal gøre dig klar, men vente til der bliver grønt",
     ["At du må køre med det samme", "At lyskurven er i stykker", "At du skal holde stille, selv når der bliver grønt"],
     "I Danmark viser lyset rødt og gult samtidig lige før grønt. Du må ikke køre, før der er grønt."),
    ("Hvad betyder gult lys?", "At du skal standse, med mindre du ikke kan standse sikkert",
     ["At du skal give gas for at nå over", "At du må køre, hvis vejen er fri", "At der snart bliver grønt"],
     "Gult lys betyder stop, med mindre du er så tæt på, at du ikke kan standse sikkert."),
    ("Hvad betyder blinkende gult lys?", "At du skal være forsigtig; tavlerne og vigepligtsreglerne gælder",
     ["At du altid har forkørselsret", "At du skal standse", "At der straks bliver grønt"],
     "Ved blinkende gult lys gælder tavlerne og de almindelige vigepligtsregler. Kør forsigtigt."),
    ("Du svinger til højre for grønt lys. En cyklist kører ligeud til højre for dig. Hvad gør du?", "Holder tilbage for cyklisten",
     ["Kører først, fordi du har grønt", "Bruger hornet", "Svinger hurtigt foran cyklisten"],
     "Når du svinger, skal du holde tilbage for cyklister og gående, som krydser den vej, du svinger ind på."),
    ("En politibetjent står i et kryds og strækker en arm lodret op. Hvad betyder det?", "Stop for al trafik, der nærmer sig",
     ["Kør, hvis vejen er fri", "Sving til højre", "Sæt farten op"],
     "En arm strakt lodret op betyder stop for alle, der nærmer sig krysset."),
    ("Hvad gælder først: politiets tegn eller lyskurven?", "Politiets tegn",
     ["Lyskurven", "Tavlerne", "Højre vigepligt"],
     "Rækkefølgen er: politiets tegn, lyskurver, tavler og til sidst færdselsreglerne."),
    ("Hvad er en spærrelinje?", "En fuldt optrukket linje, som du ikke må overskride eller køre på",
     ["En punkteret linje, som du må overskride", "En linje ved en parkeringsplads", "En linje, der kun gælder for lastbiler"],
     "En spærrelinje er fuldt optrukket. Du må ikke overskride den eller køre på den."),
    ("Hvad betyder en varsellinje?", "At du skal være ekstra forsigtig, hvis du overskrider den, fordi udsyn eller trafik gør det farligt",
     ["At du aldrig må overskride den", "At der kommer en jernbane", "At du kører på en hovedvej"],
     "En varsellinje har lange streger og korte mellemrum. Du må overskride den, men det kræver ekstra forsigtighed."),
    ("Hvad betyder en række hvide trekanter på tværs af vognbanen?", "Hajtænder: du har ubetinget vigepligt",
     ["Et bump", "Du har forkørselsret", "En jernbaneoverkørsel"],
     "Hajtænder viser, at du har ubetinget vigepligt, og hvor du skal standse, hvis du skal holde tilbage."),
    ("Hvad viser en fuldt optrukket hvid linje på tværs af vognbanen ved en stoptavle?", "Hvor du skal standse",
     ["At du må køre, hvis vejen er fri", "At du kun skal blinke", "At den kun gælder om natten"],
     "Stoplinjen viser, hvor du skal standse ved stoppligt eller rødt lys."),
    ("Hvad betyder et rødt kryds over din vognbane i en tunnel?", "Vognbanen er spærret, og du skal skifte vognbane",
     ["Du må køre hurtigere", "Der er parkering forbudt", "Tunnelen slutter"],
     "Et rødt kryds over vognbanen betyder, at vognbanen er spærret længere fremme. Skift vognbane i god tid og på en sikker måde."),
    ("Hvilken farve har midterlinjerne på danske veje?", "Hvid",
     ["Gul", "Blå", "Orange"],
     "I Danmark er linjerne på vejen normalt hvide. Gule linjer bruges blandt andet midlertidigt ved vejarbejde."),
]
L_TF = [
    "efter rødt lys viser lyskurven [rødt og gult samtidig|gult|blinkende gult|grønt og gult]",
    "rødt og gult samtidig betyder, at du skal [vente, til der bliver grønt|køre med det samme|holde stille ved grønt|bakke]",
    "ved gult lys skal du standse, [hvis det kan ske sikkert|altid midt i krydset|aldrig|kun om natten]",
    "ved blinkende gult lys gælder [tavlerne og vigepligtsreglerne|altid stoppligt|altid forkørselsret for dig|kun højre vigepligt for cyklister]",
    "politiets tegn gælder før [lyskurver og tavler|ingenting|kun tavler|kun højre vigepligt]",
    "en arm strakt lodret op hos politiet betyder [stop|kør|sving til højre|sæt farten op]",
    "en spærrelinje må du [ikke overskride|overskride, hvis det er sikkert|overskride om natten|overskride med anhænger]",
    "en varsellinje har [lange streger og korte mellemrum|korte streger og lange mellemrum|ingen mellemrum|kun prikker]",
    "en række hvide trekanter på tværs af vognbanen er [hajtænder|en stoplinje|en spærrelinje|en kantlinje]",
    "linjerne midt på vejen er i Danmark normalt [hvide|gule|blå|grønne]",
    "et rødt kryds over vognbanen betyder, at vognbanen er [spærret|åben|for busser|for motorcykler]",
    ("når to linjer ligger ved siden af hinanden, gælder linjen i din side", "når to linjer ligger ved siden af hinanden, gælder altid den punkterede"),
    ("hajtænder viser, hvor du skal standse, hvis du skal holde tilbage", "hajtænder betyder, at du altid skal standse"),
]
POLICE = [("strækker en arm lodret op", "Standse", "En arm strakt lodret op betyder stop for al trafik, der nærmer sig."),
          ("holder en arm vandret ud til siden og har ansigtet mod dig", "Standse", "Trafik forfra og bagfra skal standse, når politiet holder armen ud til siden."),
          ("holder en arm vandret ud til siden og har siden mod dig", "Køre, hvis vejen er fri", "Trafik fra siden må køre."),
          ("svinger en lygte op og ned foran bilen", "Standse", "Et lys, der svinges op og ned, betyder stop."),
          ("viser en stoptavle med hånden", "Standse", "En politibetjent eller vejarbejder med en stoptavle skal du altid adlyde.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Lyskurven viser grønt.", " Lyskurven viser rødt.", " Ved din vej står en stoptavle.", " Du kører på en hovedvej."])
    w = pick3(R, ["Standse", "Køre, hvis vejen er fri", "Følge lyskurven", "Kun svinge til højre", "Bruge hornet og køre"], a)
    return item("I et kryds dirigerer en politibetjent trafikken. Betjenten %s.%s Hvad gør du?" % (pose, lamp), a, w,
                "Politiets tegn gælder før lyskurver og tavler. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 70])
    react, brake = stop_dist(v)
    stop = react + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Standse, fordi jeg kan standse sikkert" if can else "Køre videre, fordi jeg ikke kan standse sikkert"
    w = ["Standse, fordi jeg kan standse sikkert", "Køre videre, fordi jeg ikke kan standse sikkert", "Give fuld gas for at nå over", "Standse midt i krydset"]
    w = [x for x in w if x != a]
    return item("Du kører %d km/t. Lyset skifter til gult, da du er %d meter fra stoplinjen. Din stoplængde er cirka %d meter. Hvad gør du?"
                % (v, d, round(stop)), a, w,
                ("Din stoplængde (%d m) er kortere end afstanden til linjen (%d m). Kan du standse sikkert, skal du standse for gult." if can else
                 "Din stoplængde (%d m) er længere end afstanden til linjen (%d m). Du kan ikke standse sikkert, så du kører forsigtigt videre.") % (round(stop), d))


FLASH = [("»ubetinget vigepligt«", "højre", "Holde tilbage for bilen"), ("»ubetinget vigepligt«", "venstre", "Holde tilbage for bilen"),
         ("»hovedvej«", "højre", "Køre forsigtigt videre, fordi bilen har ubetinget vigepligt"),
         ("»stop«", "venstre", "Standse helt og holde tilbage for bilen"),
         ("ingen tavle", "højre", "Holde tilbage for bilen, fordi højre vigepligt gælder"),
         ("ingen tavle", "venstre", "Køre forsigtigt videre, fordi bilen fra venstre skal holde tilbage")]


def yellow_flash(R, lv):
    sg, side, a = R.choice(FLASH)
    w = pick3(R, [x[2] for x in FLASH] + ["Vente, til lyset bliver grønt"], a)
    txt = "Der står ingen tavle ved din vej" if sg == "ingen tavle" else "Ved din vej står tavlen %s" % sg
    return item(S.light_svg([None, "flash", None]) + "Lyset blinker gult. %s. Fra %s kommer en bil. Hvad gør du?" % (txt, side), a, w,
                "Ved blinkende gult lys afgør tavlerne, hvem der har forkørselsret. Er der ingen tavle, gælder højre vigepligt.")


TEETH = [("På den vej, du skal ud på, kommer en cyklist fra venstre.", "Holde tilbage for cyklisten"),
         ("På den vej, du skal ud på, nærmer en bil sig fra højre.", "Holde tilbage for bilen"),
         ("Den vej, du skal ud på, er helt fri.", "Køre videre uden at standse, fordi du kun skal standse, når det er nødvendigt"),
         ("På den vej, du skal ud på, nærmer en knallert sig fra højre.", "Holde tilbage for knallerten"),
         ("På den vej, du skal ud på, kommer en bus fra venstre.", "Holde tilbage for bussen")]


def teeth(R, lv):
    sit, a = R.choice(TEETH)
    w = pick3(R, [x[1] for x in TEETH] + ["Køre videre, fordi trekanterne giver dig forkørselsret", "Altid standse i tre sekunder"], a)
    return item(S.teeth_svg() + "Du kører den blå bil hen mod hajtænderne. %s Hvad gør du?" % sit, a, w,
                "Hajtænder betyder ubetinget vigepligt for al trafik på den vej, du kører ud på. Du skal kun standse, når det er nødvendigt.")


ORDER = [("En politibetjent vinker dig frem, selv om lyset viser rødt", "Køre, fordi politiets tegn gælder før lyskurven"),
         ("Lyset viser grønt, men ved din vej står en tavle for ubetinget vigepligt", "Følge lyset, fordi lyskurver gælder før tavler"),
         ("Lyset blinker gult, og ved din vej står en stoptavle", "Standse, fordi tavlerne gælder ved blinkende gult"),
         ("Der er hverken tavler eller lys, og fra højre kommer en bil", "Holde tilbage, fordi højre vigepligt gælder"),
         ("En vejarbejder viser dig en stoptavle, mens lyset er grønt", "Standse, fordi tegnet fra vejarbejderen gælder før lyset")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Køre, fordi jeg kører på den bredeste vej", "Altid vente på politiet"], a)
    return item("%s. Hvad gør du?" % sit, a, w,
                "Rækkefølgen er: tegn fra politiet eller vejarbejdere, lyskurver, tavler og til sidst færdselsreglerne.")


UNITS = [
    U("advarselstavler", 1, "Advarselstavler: sving, kryds, jernbaneoverkørsel og vildt", "Advarselstavler",
      "Teoriprøve kategori B: advarselstavler – sving, kryds, glat kørebane, børn, vildt, vejarbejde og jernbaneoverkørsler. 1000 spørgsmål med svar.",
      "Rød trekant: vær ekstra opmærksom", "Hvad undertavlerne siger, hvad du gør, når der dukker vildt op, og hvordan du kører ved en jernbaneoverkørsel.",
      "Advarselstavler (A-tavler), undertavler og den rette adfærd ved fare",
      ["<b>Advarselstavler</b> er trekanter med hvid bund, rød kant og spidsen opad. De forbyder ingenting, men kræver, at du er <b>ekstra opmærksom</b>.",
       "En <b>undertavle</b> med en afstand fortæller, hvor langt der er til faren. Pile på undertavlen viser, hvor lang strækningen er.",
       "Ved en <b>jernbaneoverkørsel</b> standser du, når lysene blinker eller bommene går ned. På sporene må du aldrig standse."],
      [("Du kører 80 km/t forbi tavlen »vildt«. Hvor lang er din stoplængde cirka?",
        ["Reaktionslængde: 80 ÷ 3,6 ≈ 22 m", "Bremselængde: (80 ÷ 10)² ÷ 2 = 32 m"], "Cirka 54 meter")],
      ["At overse tavlen, fordi du ikke kan se faren endnu.", "At svinge kraftigt uden om et dyr i stedet for at bremse.", "At køre ud på en jernbaneoverkørsel, når der ikke er plads efter sporene."],
      [("Skal jeg standse ved en advarselstavle?", "Nej. En advarselstavle kræver ekstra opmærksomhed og, om nødvendigt, lavere fart."),
       ("Hvorfor står tavlen »vildt« netop der?", "Fordi rådyr og andet vildt ofte krydser vejen på stedet. Vær særligt opmærksom ved daggry og i tusmørket.")],
      dict(qa=A_QA, tf=A_TF, topic="advarselstavler"),
      [(14, ctx(Q.meaning(A_), GEN)), (10, ctx(Q.action(A_), GEN)), (8, ctx(Q.name(A_), GEN)), (12, Q.pick(A_, ALL)), (8, Q.odd_kind(A_, ALL)),
       (6, Q.pair(A_)), (8, ctx(hazard, WX)), (12, ctx(a_dist, GEN)), (10, ctx(deer, WX)), (12, ctx(rail, GEN))]),
    U("forbuds-og-paabudstavler", 2, "Forbuds- og påbudstavler: parkering, overhaling og rundkørsel", "Forbuds- og påbudstavler",
      "Teoriprøve kategori B: forbuds- og påbudstavler – hastighed, indkørsel forbudt, parkering og standsning forbudt, overhalingsforbud, klip for at køre for hurtigt og rundkørsel. 1000 spørgsmål.",
      "Rød kant forbyder, blå rund tavle påbyder", "Standse eller parkere, hvem du må overhale ved overhalingsforbud, blinklys i rundkørslen og følgerne af at køre for hurtigt.",
      "Forbudstavler (C-tavler) og påbudstavler (D-tavler), standsning og parkering og hastighedsoverskridelser",
      ["<b>Runde tavler med hvid bund og rød kant</b> forbyder noget, <b>runde blå tavler</b> påbyder noget.",
       "<b>Standsning</b> er under 3 minutter eller af- og påstigning og af- og pålæsning. Ved parkering forbudt må du standse, ved standsning forbudt ikke.",
       "I en <b>rundkørsel</b> blinker du til højre, før du kører ud. Over <b>30 %</b> for hurtigt giver et klip, over <b>60 %</b> betinget frakendelse."],
      [("Du kører 58 km/t, hvor grænsen er 40 km/t. Hvor lang er stoplængden?", ["58 ÷ 3,6 ≈ 16 m", "(58 ÷ 10)² ÷ 2 ≈ 17 m"], "Cirka 33 meter mod cirka 19 meter ved 40 km/t")],
      ["At standse for at sætte nogen af, hvor der er standsning forbudt.", "At tro, at du ikke må overhale en cyklist ved overhalingsforbud.",
       "At blinke til venstre, når du kører ind i en rundkørsel."],
      [("Hvem har forkørselsret i en rundkørsel?", "Næsten altid trafikken i rundkørslen, fordi der er ubetinget vigepligt ved indkørslerne. Uden den gælder højre vigepligt."),
       ("Hvornår får jeg et klip for at køre for hurtigt?", "Når du kører mere end 30 % for hurtigt. Over 60 % eller 160 km/t frakendes kørekortet betinget.")],
      dict(qa=C_QA, tf=C_TF, topic="forbuds- og påbudstavler"),
      [(12, ctx(Q.meaning(C_ + D_), GEN)), (10, ctx(Q.action(C_ + D_), GEN)), (6, Q.name(C_ + D_)), (10, Q.pick(C_ + D_, ALL)), (5, Q.odd_kind(C_ + D_, ALL)),
       (5, Q.pair(C_ + D_)), (4, Q.group_of(ALL)), (4, Q.shape), (20, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN)),
       (10, ctx(overtake, GEN))]),
    U("vigepligt-hovedvej-og-oplysningstavler", 3, "Vigepligt, stop, hovedvej, byzone, motorvej og hastighed", "Vigepligt og hastighed",
      "Teoriprøve kategori B: ubetinget vigepligt og stoppligt, hovedvej, byzone, opholds- og legeområde, motortrafikvej, motorvej og de generelle hastighedsgrænser. 1000 spørgsmål.",
      "Gul rombe giver forkørselsret, 50 og 80 km/t", "Vigepligtstavler i kryds, de generelle hastighedsgrænser, opholds- og legeområder og hvem der må køre på motorvej.",
      "Vigepligtstavler (B-tavler), oplysningstavler (E-tavler) og hastighedsgrænser",
      ["Den <b>gule rombeformede tavle</b> er hovedvej. Ved <b>ubetinget vigepligt</b> lader du andre køre først, ved <b>stop</b> standser du altid.",
       "I <b>byzone</b> gælder 50 km/t, uden for 80 km/t, på <b>motortrafikvej</b> 80 km/t og på <b>motorvej</b> 130 km/t, hvis tavler ikke viser andet.",
       "I et <b>opholds- og legeområde</b> kører du højst 15 km/t og parkerer kun på afmærkede pladser. Den, der kører ud, har ubetinget vigepligt."],
      [("Du kører på en landevej uden for byzone. Du har ikke set nogen tavle med hastighedsbegrænsning. Hvilken hastighed gælder?", ["Uden for byzone er den generelle grænse 80 km/t"], "80 km/t")],
      ["At tro, at den generelle grænse uden for byzone er 70 eller 90 km/t.", "At køre hurtigere end 15 km/t i et opholds- og legeområde.",
       "Ikke at standse helt ved en stoptavle, fordi vejen ser fri ud."],
      [("Gælder 50 km/t i byzone også om natten?", "Ja, hvis ikke tavler viser andet."),
       ("Må jeg køre på knallert på motorvejen?", "Nej. På motorvej må kun køretøjer, som må og kan køre mindst 40 km/t, køre.")],
      dict(qa=B_QA, tf=B_TF, topic="vigepligt og hastighedsgrænser"),
      [(10, ctx(Q.meaning(B_ + E_), GEN)), (8, ctx(Q.action(B_ + E_), GEN)), (6, Q.name(B_ + E_)), (10, Q.pick(B_ + E_, ALL)), (5, Q.odd_kind(B_ + E_, ALL)),
       (5, Q.pair(B_ + E_)), (5, Q.shape), (14, ctx(zone_speed, GEN)), (10, ctx(area_speed, GEN)), (14, ctx(motorway_rules, GEN)), (18, ctx(priority, GEN))]),
    U("lyskurve-politi-og-afmaerkning", 4, "Lyskurve, politiets tegn og afmærkning på vejen", "Lys og linjer",
      "Teoriprøve kategori B: rækkefølgen i lyskurven, rødt og gult samtidig, blinkende gult, politiets tegn, hajtænder, spærrelinje, varsellinje og rødt kryds. 1000 spørgsmål.",
      "Rødt og gult: snart grønt, men vent", "Gult og blinkende gult lys, politiets tegn, rækkefølgen mellem reglerne, hajtænder og spærrelinjer.",
      "Lyskurver, tegn fra politiet, afmærkning på vejen og vognbanesignaler",
      ["Lyset skifter fra <b>grønt til gult til rødt</b>, så <b>rødt og gult</b> og til sidst grønt. Ved gult standser du, hvis det kan ske sikkert.",
       "<b>Rækkefølgen</b>: politiets tegn, lyskurver, tavler og til sidst færdselsreglerne.",
       "Linjerne er <b>hvide</b>. En <b>spærrelinje</b> må du ikke overskride. <b>Hajtænder</b> betyder ubetinget vigepligt. Et <b>rødt kryds</b> spærrer vognbanen."],
      [("Lyset viser grønt, men politiet strækker en arm lodret op. Hvad gør du?", ["Politiets tegn gælder før lyskurven", "En arm lodret op betyder stop"], "Du standser")],
      ["At køre allerede ved rødt og gult lys.", "At give gas ved gult, selv om du kan standse sikkert.", "At overskride en spærrelinje for at overhale."],
      [("Må jeg køre over for gult?", "Kun hvis du ikke kan standse sikkert før stoplinjen."),
       ("Hvad gælder først: politiet eller lyskurven?", "Politiets tegn gælder før lyskurver og tavler.")],
      dict(qa=L_QA, tf=L_TF, topic="lys og linjer", w_roman=3, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(yellow_flash, GEN)), (12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (14, ctx(Q.centre, GEN)),
       (16, ctx(police, GEN)), (14, ctx(yellow_scene, GEN)), (10, ctx(teeth, GEN)), (10, ctx(order, GEN))]),
]
