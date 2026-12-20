# -*- coding: utf-8 -*-
"""CBR theorie-examen auto, deel 1: waarschuwingsborden, verbods- en gebodsborden, voorrangsborden en zones, verkeerslichten,
verkeersregelaar, strepen en matrixborden (drv.py nl verkeersborden)."""
import drv
import nl_drv_signs as S
import nl_drv_q as Q
from sci_common import item
from us_dmv import near, cap

J_, B_, C_, D_, H_ = S.keys("J"), S.keys("B"), S.keys("C"), S.keys("D"), S.keys("H")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("nl", *a, **k)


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


GEN = ["", "Je rijdt in een personenauto.", "Je rijdt met twee vrienden naar het strand.", "Je rijdt met je rij-instructeur.",
       "Je rijdt ’s ochtends naar je werk.", "Je brengt je zusje naar school.", "Je rijdt in een geleende auto.", "Je rijdt met een volle kofferbak."]
WX = ["", "Het is donker.", "Het regent.", "Het is mistig.", "Het is vroeg in de ochtend.", "De zon schijnt laag in je gezicht."]


def stop_dist(v):
    react = v / 3.6
    brake = (v / 10) ** 2 / 2
    return react, brake


# ================================================================ waarschuwingsborden
J_QA = [
    ("Welke vorm en kleur hebben waarschuwingsborden in Nederland?", "Een witte driehoek met een rode rand en de punt naar boven",
     ["Een witte ronde schijf met een rode rand", "Een blauw vierkant met een wit teken", "Een witte driehoek met een rode rand en de punt naar beneden"],
     "Waarschuwingsborden zijn witte driehoeken met een rode rand en de punt naar boven. De driehoek met de punt naar beneden is het bord voorrang verlenen."),
    ("Wat vraagt een waarschuwingsbord van je?", "Extra opletten en je snelheid aanpassen aan het gevaar",
     ["Altijd stoppen bij het bord", "Je claxon gebruiken", "Je alarmlichten aanzetten"],
     "Een waarschuwingsbord verbiedt niets, maar zegt dat er een gevaar komt. Je moet dus extra opletten en zo nodig langzamer rijden."),
    ("Onder een waarschuwingsbord hangt een onderbord met „200 m”. Wat betekent dat?", "Het gevaar begint over ongeveer 200 meter",
     ["Het gevaar duurt 200 meter lang", "Je mag daarna nog 200 meter rijden", "Je moet 200 meter afstand houden tot je voorligger"],
     "Een onderbord met alleen een afstand zegt hoe ver het gevaar nog van het bord af is."),
    ("Wat betekent het bord met een zwart kruis in een witte driehoek?", "Er komt een gelijkwaardig kruispunt waar verkeer van rechts voorgaat",
     ["Er komt een kruispunt waar jij voorrang hebt", "Er komt een overweg", "Je mag niet linksaf"],
     "Op een gelijkwaardig kruispunt geldt: verkeer van rechts gaat voor."),
    ("Wanneer steekt wild vaak over?", "Vooral bij schemering, ’s ochtends vroeg en ’s avonds",
     ["Alleen midden op de dag", "Alleen in de winter", "Alleen op zondag"],
     "Herten en reeën steken vooral bij schemering over. Rij dan langzamer en kijk goed naar de bermen."),
    ("Er springt plotseling een ree op de weg. Wat is meestal het verstandigst?", "Krachtig remmen, het stuur recht houden en claxonneren",
     ["Hard naar de zijkant uitwijken", "Gas geven om er snel langs te zijn", "Je ogen dichtdoen"],
     "Hard uitwijken eindigt vaak tegen een boom of een tegenligger. Beter is remmen en rechtdoor blijven sturen."),
    ("Wat staat er vlak voor een overweg zonder slagbomen?", "Een andreaskruis",
     ["Een stopbord", "Een bord voorrang verlenen", "Een bord parkeerverbod"],
     "Het andreaskruis staat bij een overweg zonder slagbomen. De trein heeft daar altijd voorrang."),
    ("Wat moet je doen bij het bord „slipgevaar”?", "Langzamer rijden en niet plotseling remmen, gas geven of sturen",
     ["Juist harder rijden om sneller weg te zijn", "Op de rem blijven staan", "Je mistachterlicht aanzetten"],
     "Op een glad wegdek kunnen je banden snel grip verliezen. Rustig rijden en geen plotselinge bewegingen helpen."),
    ("Wat moet je doen voor een steile helling naar beneden?", "Op tijd terugschakelen en op de motor afremmen",
     ["In de vrijloop naar beneden rijden", "Alleen met de voetrem afremmen", "Je handrem gebruiken"],
     "Bij een lange afdaling raken je remmen oververhit als je alleen de voetrem gebruikt. Een lagere versnelling remt mee."),
    ("Waarvoor waarschuwt het bord met een uitroepteken?", "Voor een gevaar waarvoor geen apart bord bestaat",
     ["Voor een politiecontrole", "Voor het einde van alle verboden", "Voor een parkeerplaats"],
     "Het bord „gevaar” met een uitroepteken waarschuwt voor een ander gevaar. Vaak staat op een onderbord wat het is."),
    ("Wat is het verschil tussen de borden met een hek en met een locomotief?", "Het hek staat voor een overweg met slagbomen, de locomotief voor een overweg zonder slagbomen",
     ["Het hek staat voor een tram, de locomotief voor een trein", "Het hek staat na de overweg, de locomotief ervoor", "Er is geen verschil"],
     "Het bord met het hek waarschuwt voor een overweg met slagbomen, het bord met de locomotief voor een overweg zonder slagbomen."),
    ("Wat doe je bij een bord „rijbaanversmalling”?", "Snelheid minderen en letten op tegemoetkomend verkeer",
     ["Altijd voorrang nemen", "Op de stoep uitwijken", "Je alarmlichten aanzetten"],
     "Bij een versmalling is er minder ruimte. Wie het eerst kan passeren hangt af van de borden en van de situatie; rij rustig."),
]
J_TF = [
    "waarschuwingsborden zijn driehoeken met de punt naar [boven|beneden|links|rechts]",
    "waarschuwingsborden hebben in Nederland een [witte|gele|blauwe|groene] achtergrond",
    "een onderbord met alleen een afstand geeft aan [hoe ver het gevaar nog is|hoe hard je mag|waar je mag parkeren|hoe lang de bebouwde kom is]",
    "het bord met een zwart kruis waarschuwt voor een [gelijkwaardig kruispunt|voorrangskruispunt|overweg|rotonde]",
    "wild steekt vooral over [bij schemering|midden op de dag|alleen in de zomer|alleen op zondag]",
    "op een glad wegdek moet je plotseling [remmen en sturen vermijden|remmen|sturen|gas geven]",
    "voor een steile afdaling moet je op tijd [terugschakelen|opschakelen|in de vrijloop zetten|je handrem aantrekken]",
    "het andreaskruis staat bij een overweg [zonder slagbomen|met slagbomen|voor trams|na de overweg]",
    "het bord met een locomotief waarschuwt voor een overweg [zonder slagbomen|met slagbomen|met een verkeerslicht|voor fietsers]",
    "het bord met een uitroepteken waarschuwt voor [een ander gevaar|een politiecontrole|een parkeerplaats|het einde van een verbod]",
    "het bord met kinderen staat vaak bij [een school of speelplaats|een autosnelweg|een tankstation|een overweg]",
    ("een waarschuwingsbord vraagt extra oplettendheid", "een waarschuwingsbord betekent altijd dat je moet stoppen"),
    ("bij een rijbaanversmalling moet je letten op tegemoetkomend verkeer", "bij een rijbaanversmalling heb je altijd voorrang"),
]
HAZ = [("gevaar", "Een gevaar waarvoor geen apart bord bestaat"), ("kinderen", "Kinderen bij een school of speelplaats"), ("wild", "Overstekend wild"),
       ("slipgevaar", "Een glad wegdek"), ("ijzel", "Een bevroren wegdek"), ("werk", "Werk aan de weg"), ("voetgangers", "Overstekende voetgangers"),
       ("fietsers", "Overstekende fietsers en bromfietsers"), ("spoor-zonder", "Een overweg zonder slagbomen"), ("spoor-bomen", "Een overweg met slagbomen"),
       ("helling-af", "Een steile afdaling"), ("versmalling", "Een weg die aan beide kanten smaller wordt"), ("drempel", "Een oneffen wegdek of drempel"),
       ("verkeerslichten-j", "Verkeerslichten"), ("bocht-rechts", "Een gevaarlijke bocht naar rechts"), ("dubbele-bocht", "Twee bochten, de eerste naar links"),
       ("kruispunt", "Een gelijkwaardig kruispunt"), ("tram", "Een tram die de weg kruist"), ("rotonde-j", "Een rotonde")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Waarvoor waarschuwt dit bord?", a, w, "Dit is het bord „%s”: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def j_dist(R, lv):
    k = R.choice(J_[:19])
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500, 800])
    if R.random() < 0.6:
        opts = ["over ongeveer %d meter" % x for x in (50, 100, 150, 200, 250, 300, 400, 500, 800) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Onder dit bord hangt een onderbord met „%d m”. Waar begint het gevaar?" % z, "Over ongeveer %d meter" % z,
                    [cap(o) for o in opts[:3]], "Een onderbord met een afstand geeft aan hoe ver het gevaar nog van het bord af is: ongeveer %d meter." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "Over een lengte van ongeveer %d km" % km
    w = ["Over ongeveer %d km" % km, "Alleen de eerste %d meter" % (km * 100), "Over een lengte van ongeveer %d km" % (km + 2)]
    return item(S.one(k) + "Onder dit bord hangt een onderbord met „%d km” en pijlen naar boven en beneden. Wat betekent dat?" % km, a, w,
                "Pijlen op het onderbord betekenen dat het gevaar over die lengte duurt: hier ongeveer %d km." % km)


def deer(R, lv):
    v = R.choice([50, 60, 70, 80])
    react, brake = stop_dist(v)
    s = round(react + brake)
    a = "Ongeveer %d meter" % s
    w = ["Ongeveer %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    return item(S.one("wild") + "Je rijdt %d km/h langs dit bord. Hoeveel meter heb je ongeveer nodig om te stoppen? Reken met een reactietijd van 1 seconde "
                "(snelheid ÷ 3,6) en een remweg van (snelheid ÷ 10)² ÷ 2." % v, a, w[:3],
                "Reactieafstand: %d ÷ 3,6 ≈ %d m. Remweg: (%d ÷ 10)² ÷ 2 = %d m. Samen ongeveer %d m." % (v, round(react), v, round(brake), s))


RAIL = [("Bij de overweg knipperen de rode lichten en klinkt een bel.", "Stoppen voor de overweg en wachten tot de lichten uit zijn"),
        ("Bij de overweg gaan de slagbomen omlaag.", "Niet meer de overweg op rijden en ervoor stoppen"),
        ("Bij een overweg met een andreaskruis zie je in de verte een trein aankomen.", "Stoppen en de trein laten passeren"),
        ("Achter de overweg staat een file en er is na het spoor geen plek voor je auto.", "Voor de overweg wachten tot er na het spoor plaats is"),
        ("Je auto valt stil op de overweg terwijl de bel begint te klinken.", "Direct uitstappen, iedereen van het spoor af halen en het noodnummer op de overweg bellen")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Snel overrijden voordat de trein komt", "Om de slagbomen heen slingeren"], a)
    return item("%s Wat doe je?" % sit, a, w,
                "Rode knipperlichten en dalende slagbomen betekenen: niet meer de overweg op. Op het spoor mag je nooit stilstaan, "
                "dus rijd je alleen door als er na het spoor plaats is.")


# ================================================================ verbods- en gebodsborden
C_QA = [
    ("Wat betekenen ronde borden met een rode rand?", "Een verbod, bijvoorbeeld een inrijverbod of een maximumsnelheid",
     ["Een waarschuwing voor gevaar", "Een richting naar een plaats", "Een gebod om een bepaalde kant op te rijden"],
     "Ronde borden met een rode rand zijn verbodsborden. Ronde blauwe borden zijn gebodsborden."),
    ("Wat betekenen ronde blauwe borden?", "Een gebod, bijvoorbeeld een verplichte rijrichting of een verplicht fietspad",
     ["Een verbod", "Een waarschuwing", "Een parkeerplaats"],
     "Ronde blauwe borden zeggen wat je moet doen. Het zijn gebodsborden."),
    ("Wat is het verschil tussen stilstaan en parkeren?", "Stilstaan is kort stoppen om in of uit te stappen of te laden; parkeren is langer laten staan",
     ["Stilstaan duurt hoogstens 5 minuten, parkeren langer", "Bij stilstaan staat de motor altijd aan", "Er is geen verschil"],
     "Je parkeert als je je auto langer laat staan dan nodig is om direct in of uit te stappen of om direct goederen te laden of te lossen."),
    ("Mag je bij een parkeerverbod (E1) even stoppen om een passagier uit te laten stappen?", "Ja, dat is stilstaan en dat mag",
     ["Nee, je mag er helemaal niet stoppen", "Ja, maar alleen een kwartier", "Ja, als je de alarmlichten een half uur aanzet"],
     "Een parkeerverbod verbiedt parkeren. Even stilstaan om iemand in of uit te laten stappen mag wel."),
    ("Mag je bij een stopverbod (E2) een passagier uit laten stappen?", "Nee, je mag hier helemaal niet stilstaan",
     ["Ja, als het snel gaat", "Ja, als je de alarmlichten aanzet", "Ja, als je in de auto blijft zitten"],
     "Bij een verbod stil te staan mag je niet stoppen, ook niet even."),
    ("Mag je bij een inhaalverbod (F1) een fietser inhalen?", "Ja, het inhaalverbod geldt alleen voor het inhalen van motorvoertuigen",
     ["Nee, je mag niemand inhalen", "Alleen als de fietser je wenkt", "Alleen binnen de bebouwde kom"],
     "Het inhaalverbod verbiedt motorvoertuigen elkaar in te halen. Fietsers en voertuigen die niet harder dan 25 km/h kunnen, mag je wel inhalen als dat veilig kan."),
    ("Wat betekent het bord C2 „inrijden verboden”?", "Je mag de weg vanaf deze kant niet inrijden",
     ["Je mag hier niet parkeren", "De weg is gesloten voor voetgangers", "Je moet hier stoppen"],
     "Het rode bord met een witte balk betekent dat je de weg vanaf jouw kant niet in mag, meestal omdat het een eenrichtingsweg is."),
    ("Wat betekent het bord C1, een witte schijf met een rode rand?", "De weg is in beide richtingen gesloten voor alle voertuigen",
     ["Je mag hier niet harder dan 50 km/h", "Je mag hier niet parkeren", "De weg is alleen voor auto’s"],
     "Bord C1 sluit de weg in beide richtingen voor alle voertuigen. Een fiets aan de hand meenemen mag wel."),
    ("Hoe geef je richting aan op een rotonde?", "Bij het oprijden hoeft het niet; bij het verlaten geef je rechts richting aan",
     ["Bij het oprijden geef je links aan tot je de rotonde verlaat", "Op een rotonde geef je nooit richting aan", "Bij het verlaten geef je links aan"],
     "Op een rotonde hoef je bij het oprijden geen richting aan te geven. Bij het verlaten geef je rechts aan."),
    ("Wie heeft meestal voorrang op een rotonde in Nederland?", "Het verkeer op de rotonde, omdat er bij de ingang haaientanden en een bord voorrang verlenen staan",
     ["Het verkeer dat de rotonde op wil rijden", "Altijd het grootste voertuig", "Altijd het verkeer van rechts, ook met haaientanden"],
     "Bijna alle rotondes hebben bij de ingang haaientanden en een bord B6. Je verleent dan voorrang aan het verkeer op de rotonde."),
    ("Hoe lang geldt een bord met een maximumsnelheid (A1) meestal?", "Tot een bord dat een andere snelheid aangeeft of het einde ervan aangeeft",
     ["Altijd maar 500 meter", "Tot het volgende kruispunt, ook zonder bord", "Tot het einde van de dag"],
     "Een maximumsnelheid geldt tot er een ander snelheidsbord staat, een bord A2 „einde maximumsnelheid” of een bord dat een zone afsluit."),
    ("Mag je keren bij een bord „verbod om te keren”?", "Nee, je mag op die plek niet keren",
     ["Ja, als er niemand aankomt", "Ja, maar alleen ’s nachts", "Ja, als je de alarmlichten aanzet"],
     "Het bord verbiedt keren op die plek. Zoek een andere plek waar het wel mag en veilig kan."),
    ("Wat betekent een blauw bord met een witte pijl schuin naar beneden rechts?", "Je moet rechts van het bord langs rijden",
     ["Je moet rechtsaf slaan", "De weg loopt naar beneden", "Je mag niet rechts inhalen"],
     "Dit is het bord „verplicht rechts aanhouden”: je rijdt rechts langs het bord of het obstakel."),
]
C_TF = [
    "ronde borden met een rode rand zijn [verbodsborden|gebodsborden|waarschuwingsborden|informatieborden]",
    "ronde blauwe borden zijn [gebodsborden|verbodsborden|waarschuwingsborden|voorrangsborden]",
    "bij een parkeerverbod mag je [even stilstaan om iemand uit te laten stappen|een uur parkeren|de hele nacht parkeren|nergens stoppen]",
    "bij een verbod stil te staan mag je [niet stoppen|kort parkeren|laden en lossen|iemand uit laten stappen]",
    "het inhaalverbod geldt voor het inhalen van [motorvoertuigen|fietsers|voetgangers|alle voertuigen]",
    "het bord C2 betekent [inrijden verboden|parkeerverbod|stopverbod|einde verbod]",
    "het bord C1 sluit de weg voor [alle voertuigen in beide richtingen|alleen vrachtauto’s|alleen fietsers|alleen in één richting]",
    "bij het verlaten van een rotonde geef je [rechts|links|geen|eerst links en dan rechts] richting aan",
    "op een rotonde met haaientanden bij de ingang heeft het verkeer [op de rotonde|dat de rotonde op komt|van rechts op de toerit|uit de grootste weg] voorrang",
    "op een rotonde rijd je [tegen de klok in|met de klok mee|in beide richtingen|altijd over de buitenste strook]",
    "een maximumsnelheid op bord A1 geldt tot [een ander snelheidsbord of het einde ervan|het volgende kruispunt zonder bord|500 meter na het bord|het einde van de dag]",
    "op een verplicht fietspad mag je [niet|alleen ’s nachts|altijd|alleen met alarmlichten] met de auto rijden",
    ("bij een parkeerverbod mag je wel laden en lossen", "bij een parkeerverbod mag je niet laden en lossen"),
    ("een fiets aan de hand meenemen mag bij bord C1", "bij bord C1 mag je ook niet lopen met een fiets aan de hand"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 50, 60, 80])
    over = R.choice([4, 7, 9, 12, 14, 17, 21, 24, 28, 33, 38, 44, 53, 58, 64])
    v = lim + over
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h" % over
        w = ["%d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("max-%d" % lim) + "Je rijdt %d km/h langs dit bord. Hoeveel km/h rijd je te hard?" % v, a, w[:3], "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        if v > 100 or over < 7:
            return None
        net = over - 3
        a = "%d km/h" % net
        w = ["%d km/h" % x for x in sorted({over, over + 3, net - 3, net - 1, net + 6}) if x != net]
        R.shuffle(w)
        return item("Een flitspaal meet %d km/h waar %d km/h is toegestaan. Er gaat eerst een meetcorrectie van 3 km/h af. "
                    "Voor hoeveel km/h te hard krijg je een boete?" % (v, lim), a, w[:3],
                    "Tot 100 km/h gaat er 3 km/h meetcorrectie af: %d − 3 = %d km/h gecorrigeerd, dat is %d km/h te hard." % (v, v - 3, net))
    lost = over - 3 > 50
    a = "Ja, bij meer dan 50 km/h te hard neemt de politie je rijbewijs in" if lost else "Nee, je krijgt een boete maar houdt je rijbewijs"
    w = ["Ja, bij meer dan 50 km/h te hard neemt de politie je rijbewijs in", "Nee, je krijgt een boete maar houdt je rijbewijs",
         "Ja, je rijbewijs is dan altijd 10 jaar ongeldig", "Nee, je krijgt alleen een waarschuwing"]
    w = [x for x in w if x != a]
    return item(S.one("max-%d" % lim) + "Je rijdt %d km/h langs dit bord (na meetcorrectie %d km/h te hard). Neemt de politie je rijbewijs in?" % (v, over - 3), a, w,
                "Bij een snelheidsovertreding van meer dan 50 km/h neemt de politie het rijbewijs in. Hier is het %d km/h te hard." % (over - 3))


WANT = [("iemand uit laten stappen", True), ("even een doos uit de kofferbak geven aan je passagier", True), ("een uur gaan winkelen", False),
        ("tien minuten wachten op een vriend die nog moet aankleden", False), ("de auto ’s nachts laten staan", False),
        ("je oma laten instappen", True), ("snel een pakket afleveren dat je direct uitlaadt", True), ("een broodje gaan halen bij de bakker", False)]


def halt_scene(R, lv):
    key = R.choice(["parkeerverbod", "stopverbod"])
    want, quick = R.choice(WANT)
    if key == "stopverbod":
        a, why = "Nee", "Bij een verbod stil te staan mag je helemaal niet stoppen, ook niet even."
    elif quick:
        a, why = "Ja", "Dat is stilstaan: direct in- of uitstappen of laden en lossen. Bij een parkeerverbod mag dat."
    else:
        a, why = "Nee", "Dan laat je de auto langer staan dan nodig is om direct in of uit te stappen of te laden. Dat is parkeren, en dat is hier verboden."
    w = {"Ja": ["Nee", "Alleen met de alarmlichten aan", "Alleen met een parkeerschijf"],
         "Nee": ["Ja", "Alleen met de alarmlichten aan", "Alleen met een parkeerschijf"]}[a]
    return item(S.one(key) + "Hier staat dit bord. Je wilt %s. Mag dat?" % want, a, w, why)


ROUND = [("je rijdt de rotonde op", "Je hoeft geen richting aan te geven"),
         ("je neemt de eerste afslag", "Je geeft rechts richting aan voordat je de rotonde verlaat"),
         ("je neemt de derde afslag", "Op de rotonde geef je geen richting aan; voor je afslag geef je rechts aan"),
         ("je rijdt de rotonde helemaal rond om te keren", "Je rijdt tegen de klok in rond en geeft rechts aan voor je afslag")]
ROUND_W = ["Je geeft links richting aan tot je de rotonde verlaat", "Je zet je alarmlichten aan", "Je geeft links richting aan voor je afslag"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("rotonde") + "Voor je staat dit bord en %s. Hoe geef je richting aan?" % sit, a, w,
                    "Bij het oprijden van een rotonde hoef je geen richting aan te geven. Voordat je de rotonde verlaat, geef je rechts aan.")
    teeth = R.random() < 0.65
    who = R.choice(["een bestelbus", "een bus", "een motor", "een personenauto"])
    a = "Jij, want bij de ingang staan haaientanden" if teeth else "%s, want zonder haaientanden geldt rechts voor" % cap(who)
    w = ["Jij, want bij de ingang staan haaientanden", "%s, want zonder haaientanden geldt rechts voor" % cap(who),
         "Wie het hardst rijdt", "%s, want die is groter" % cap(who)]
    w = [x for x in w if x != a]
    return item(S.one("rotonde") + "Je rijdt op de rotonde. Van rechts wil %s de rotonde op. Bij die ingang %s. Wie heeft voorrang?"
                % (who, "liggen haaientanden en staat een bord voorrang verlenen" if teeth else "liggen geen haaientanden en staan geen voorrangsborden"), a, w,
                "Met haaientanden bij de ingang heeft het verkeer op de rotonde voorrang. Zonder haaientanden geldt de gewone regel: verkeer van rechts gaat voor.")


OVERTAKE = [("een fietser", "Ja, als het veilig kan", "Het inhaalverbod geldt niet voor fietsers."),
            ("een trekker die niet harder dan 25 km/h kan", "Ja, als het veilig kan", "Voertuigen die niet harder dan 25 km/h kunnen, mag je bij een inhaalverbod inhalen."),
            ("een personenauto die 60 km/h rijdt", "Nee", "Het inhaalverbod verbiedt motorvoertuigen elkaar in te halen."),
            ("een vrachtauto", "Nee", "Een vrachtauto is een motorvoertuig, dus inhalen mag niet."),
            ("een bromfiets die 45 km/h rijdt", "Nee", "Een bromfiets is een motorvoertuig, dus bij een inhaalverbod mag je hem niet inhalen."),
            ("een paard en wagen", "Ja, als het veilig kan", "Een paard en wagen is geen motorvoertuig.")]


def overtake(R, lv):
    who, a, why = R.choice(OVERTAKE)
    w = ["Ja, als het veilig kan", "Nee", "Alleen als je de claxon gebruikt", "Alleen buiten de bebouwde kom"]
    w = [x for x in w if x != a]
    return item(S.one("inhaalverbod") + "Hier staat dit bord. Voor je rijdt %s. Mag je die inhalen?" % who, a, w, why)


# ================================================================ voorrangsborden, zones en snelheden
B_QA = [
    ("Wat is de maximumsnelheid binnen de bebouwde kom, als er geen bord staat?", "50 km/h", ["30 km/h", "60 km/h", "80 km/h"],
     "Binnen de bebouwde kom is de maximumsnelheid 50 km/h, tenzij borden iets anders aangeven. Veel woonwijken zijn een zone 30."),
    ("Wat is de maximumsnelheid voor een personenauto buiten de bebouwde kom op een gewone weg?", "80 km/h", ["60 km/h", "90 km/h", "100 km/h"],
     "Buiten de bebouwde kom mag je met een personenauto 80 km/h, tenzij borden iets anders aangeven. Veel wegen buiten de kom zijn 60 km/h."),
    ("Wat is de maximumsnelheid op een autoweg?", "100 km/h", ["80 km/h", "90 km/h", "120 km/h"],
     "Op een autoweg is de maximumsnelheid 100 km/h, tenzij borden iets anders aangeven."),
    ("Hoe hard mag je op de meeste autosnelwegen overdag tussen 6 en 19 uur?", "100 km/h", ["120 km/h", "130 km/h", "80 km/h"],
     "Sinds 2020 is de maximumsnelheid op autosnelwegen overdag van 6 tot 19 uur 100 km/h. ’s Avonds en ’s nachts mag op veel trajecten 120 of 130 km/h."),
    ("Hoe hard mag je in een erf (woonerf)?", "Stapvoets", ["30 km/h", "20 km/h", "50 km/h"],
     "In een erf rijd je stapvoets, ongeveer 15 km/h. Voetgangers mogen de hele breedte van de weg gebruiken."),
    ("Waar mag je parkeren in een erf?", "Alleen in de vakken die met een P zijn aangegeven", ["Overal, behalve op de stoep", "Overal, maar hoogstens een uur", "Nergens"],
     "In een erf mag je alleen parkeren op de plaatsen die daarvoor zijn aangegeven."),
    ("Je verlaat een erf. Wie heeft voorrang?", "Het verkeer op de weg waar je op komt; jij moet voorrang verlenen",
     ["Jij, want je komt van rechts", "Wie het eerst bij het kruispunt is", "Alleen voetgangers"],
     "Wie een erf verlaat, moet voorrang verlenen aan al het verkeer op de weg waar hij op komt."),
    ("Welke voertuigen mogen op de autosnelweg?", "Motorvoertuigen die harder dan 60 km/h kunnen en mogen rijden",
     ["Alle voertuigen, ook fietsen", "Alleen personenauto’s", "Motorvoertuigen die harder dan 100 km/h kunnen"],
     "Op een autosnelweg mogen alleen motorvoertuigen die harder dan 60 km/h kunnen en mogen rijden."),
    ("Welke voertuigen mogen op een autoweg?", "Motorvoertuigen die harder dan 50 km/h kunnen en mogen rijden",
     ["Alle voertuigen", "Alleen vrachtauto’s", "Motorvoertuigen die harder dan 80 km/h kunnen"],
     "Op een autoweg mogen alleen motorvoertuigen die harder dan 50 km/h kunnen en mogen rijden."),
    ("Wat betekent de oranjegele ruit (B1)?", "Je rijdt op een voorrangsweg en hebt voorrang op kruispunten",
     ["Er komt een gelijkwaardig kruispunt", "Je moet voorrang verlenen", "De bebouwde kom begint"],
     "Op een voorrangsweg heb je voorrang op het verkeer uit zijwegen, ook op het verkeer van rechts."),
    ("Wat betekent bord B6, de driehoek met de punt naar beneden?", "Je moet voorrang verlenen aan het verkeer op de weg waar je op komt",
     ["Je hebt voorrang", "Je moet altijd stoppen", "Er komt een gevaar"],
     "Bij bord B6 en haaientanden verleen je voorrang. Stoppen hoeft alleen als dat nodig is."),
    ("Wat moet je doen bij bord B7 „stop”?", "Altijd stoppen bij de stopstreep en dan voorrang verlenen",
     ["Alleen stoppen als er verkeer aankomt", "Langzaam doorrijden als de weg vrij lijkt", "Toeteren en voorzichtig doorrijden"],
     "Bij een stopbord moet je altijd helemaal stoppen, ook als de weg vrij is."),
    ("Wat betekent het blauwe bord met de naam van een plaats?", "Hier begint de bebouwde kom", ["Hier begint de autosnelweg", "Hier mag je parkeren", "Hier begint een erf"],
     "Een blauw plaatsnaambord (H1) geeft het begin van de bebouwde kom aan. Dan geldt 50 km/h, tenzij iets anders is aangegeven."),
    ("Hoe gedraag je je in een fietsstraat?", "Rustig rijden, want de auto is er te gast, en fietsers niet opjagen",
     ["Fietsers moeten aan de kant voor jou", "Je mag er niet in met een auto", "Je moet er stapvoets rijden en mag nergens inhalen"],
     "In een fietsstraat is de fiets de belangrijkste gebruiker. De maximumsnelheid is meestal 30 km/h en je haalt fietsers niet gevaarlijk in."),
]
B_TF = [
    "binnen de bebouwde kom is de maximumsnelheid [50|30|60|70] km/h, als er geen bord staat",
    "buiten de bebouwde kom mag een personenauto [80|90|100|70] km/h, als er geen bord staat",
    "op een autoweg is de maximumsnelheid [100|90|80|120] km/h",
    "op de meeste autosnelwegen mag je overdag van 6 tot 19 uur [100|120|130|90] km/h",
    "in een erf rijd je [stapvoets|30 km/h|50 km/h|zo hard als je wilt]",
    "op de autosnelweg mogen alleen motorvoertuigen die harder kunnen en mogen rijden dan [60|40|80|100] km/h",
    "op een autoweg mogen alleen motorvoertuigen die harder kunnen en mogen rijden dan [50|30|70|90] km/h",
    "de oranjegele ruit betekent [voorrangsweg|einde voorrangsweg|voorrang verlenen|parkeren]",
    "het blauwe bord met een plaatsnaam geeft het begin van de [bebouwde kom|autosnelweg|woonerf|fietsstraat] aan",
    "bij een stopbord moet je [altijd|alleen bij verkeer|alleen ’s nachts|nooit] stoppen",
    "wie een erf verlaat, moet [voorrang verlenen|voorrang nemen|toeteren|altijd stoppen]",
    "in een fietsstraat is de auto [te gast|de baas|verboden|alleen ’s nachts toegestaan]",
    ("in een erf mogen voetgangers de hele breedte van de weg gebruiken", "in een erf moeten voetgangers altijd op de stoep lopen"),
    ("bij bord B6 hoef je alleen te stoppen als dat nodig is", "bij bord B6 moet je altijd drie seconden stoppen"),
]
LIMIT = [("bebouwde-kom", "50 km/h", "Binnen de bebouwde kom is de maximumsnelheid 50 km/h."),
         ("einde-kom", "80 km/h", "Buiten de bebouwde kom mag een personenauto 80 km/h, als er niets anders staat."),
         ("woonerf", "Stapvoets", "In een erf rijd je stapvoets."), ("autoweg", "100 km/h", "Op een autoweg is de maximumsnelheid 100 km/h."),
         ("zone-30", "30 km/h", "In een zone 30 mag je in het hele gebied niet harder dan 30 km/h."),
         ("fietsstraat", "30 km/h", "In een fietsstraat geldt meestal 30 km/h en de auto is te gast.")]


def zone_speed(R, lv):
    k, a, why = R.choice(LIMIT)
    w = near(R, [x for x in ["Stapvoets", "30 km/h", "50 km/h", "60 km/h", "80 km/h", "100 km/h", "130 km/h"] if x != a], a)
    return item(S.one(k) + "Je rijdt met een personenauto langs dit bord. Hoe hard mag je daarna hoogstens, als er geen andere borden staan?", a, w, why)


def motorway_speed(R, lv):
    h = R.choice([5, 6, 7, 9, 12, 15, 18, 19, 20, 22, 23])
    day = 6 <= h < 19
    signed = R.choice([120, 130])
    a = "100 km/h" if day else "%d km/h" % signed
    w = [x for x in ["100 km/h", "120 km/h", "130 km/h", "80 km/h", "90 km/h"] if x != a]
    R.shuffle(w)
    return item(S.one("autosnelweg") + "Het is %d:00 uur. Je rijdt op een autosnelweg. Op het bord staat: „6–19 h 100, daarbuiten %d”. Hoe hard mag je?" % (h, signed),
                a, w[:3], "Overdag van 6 tot 19 uur geldt 100 km/h, daarbuiten wat het bord aangeeft (hier %d km/h)." % signed)


PRIO = [("voorrangsweg", "rechts", "Jij, want je rijdt op een voorrangsweg"),
        ("voorrangsweg", "links", "Jij, want je rijdt op een voorrangsweg"),
        ("voorrang-verlenen", "rechts", "De auto van rechts, want bij jou staat een bord voorrang verlenen"),
        ("voorrang-verlenen", "links", "De auto van links, want bij jou staat een bord voorrang verlenen"),
        ("stop", "links", "De auto van links; jij moet eerst stoppen en voorrang verlenen"),
        ("kruispunt", "rechts", "De auto van rechts, want op een gelijkwaardig kruispunt gaat verkeer van rechts voor"),
        ("kruispunt", "links", "Jij, want op een gelijkwaardig kruispunt gaat verkeer van rechts voor en jij komt van rechts"),
        ("voorrangskruispunt", "rechts", "Jij, want het bord zegt dat je op dit kruispunt voorrang hebt")]


def priority(R, lv):
    k, side, a = R.choice(PRIO)
    w = pick3(R, [x[2] for x in PRIO] + ["Wie het eerst bij het kruispunt is"], a)
    return item(S.one(k) + "Je nadert een kruispunt. Bij jouw weg staat dit bord. Van %s komt een personenauto. Wie heeft voorrang?" % side, a, w,
                "Dit is %s: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


# ================================================================ verkeerslichten, verkeersregelaar, strepen
L_QA = [
    ("In welke volgorde springen de lampen van een gewoon verkeerslicht om?", "Groen, geel, rood en dan weer groen",
     ["Groen, rood, geel en dan weer groen", "Rood, rood en geel, groen", "Groen, knipperend geel, rood"],
     "In Nederland gaat het licht van groen naar geel naar rood en dan direct naar groen. Rood en geel samen bestaat niet."),
    ("Wat betekent geel licht?", "Stoppen, tenzij je niet meer veilig kunt stoppen",
     ["Gas geven voordat het rood wordt", "Doorrijden zonder beperkingen", "Klaar staan, het wordt zo groen"],
     "Bij geel moet je stoppen als dat nog veilig kan. Kan dat niet meer, dan rijd je door."),
    ("Wat betekent knipperend geel licht?", "Voorzichtig rijden; de borden en de gewone voorrangsregels gelden",
     ["Het licht is kapot en je moet stoppen", "Je mag alleen rechtdoor", "Het wordt zo rood"],
     "Knipperend geel waarschuwt alleen. De voorrang volgt dan uit de borden, de haaientanden of de gewone regels."),
    ("Wie moet je volgen als een verkeersregelaar iets anders aangeeft dan het verkeerslicht?", "De verkeersregelaar",
     ["Het verkeerslicht", "Het verkeersbord", "De bestuurder voor je"],
     "Aanwijzingen van verkeersregelaars gaan voor verkeerslichten, verkeerslichten gaan voor borden en borden gaan voor de gewone regels."),
    ("Wat is de juiste volgorde van belangrijkheid?", "Verkeersregelaar, verkeerslichten, verkeersborden, verkeersregels",
     ["Verkeersborden, verkeerslichten, verkeersregelaar, verkeersregels", "Verkeersregels, borden, lichten, verkeersregelaar",
      "Verkeerslichten, verkeersregelaar, verkeersregels, borden"],
     "De volgorde is: aanwijzingen van een verkeersregelaar, dan verkeerslichten, dan borden en als laatste de verkeersregels."),
    ("Een verkeersregelaar steekt een arm recht omhoog. Wat betekent dat?", "Stop voor al het verkeer dat nadert",
     ["Rijd door", "Alleen rechtsaf mag", "Stop alleen voor fietsers"],
     "Een arm omhoog betekent: stop voor al het naderende verkeer, behalve voor wie al op het kruispunt is."),
    ("Een verkeersregelaar houdt een arm zijwaarts gestrekt. Wat betekent dat voor jou als je recht op hem afrijdt?", "Je moet stoppen",
     ["Je mag doorrijden", "Je moet rechtsaf", "Je moet links houden"],
     "Een zijwaarts gestrekte arm betekent stop voor het verkeer dat de regelaar van voren of van achteren nadert."),
    ("Mag je over een doorgetrokken streep rijden?", "Nee", ["Ja, om in te halen", "Ja, als er geen tegenligger is", "Ja, ’s nachts"],
     "Een doorgetrokken streep mag je niet overschrijden en je mag er niet op rijden."),
    ("Wat betekenen haaientanden op het wegdek?", "Dat je voorrang moet verlenen", ["Dat je voorrang hebt", "Dat er een drempel komt", "Dat je mag parkeren"],
     "Haaientanden zijn witte driehoeken met de punt naar jou toe. Ze betekenen hetzelfde als bord B6: voorrang verlenen."),
    ("Wat betekent een rood kruis boven een rijstrook?", "Die rijstrook is dicht; je mag er niet op rijden",
     ["Er is een ongeval verderop, maar je mag gewoon doorrijden", "Je moet hier stoppen", "Je mag hier niet inhalen"],
     "Een rood kruis betekent dat de rijstrook gesloten is. Rijd er niet op en ga op tijd naar een open strook."),
    ("Wat betekent een groene pijl boven een spitsstrook?", "De spitsstrook is open en je mag hem gebruiken",
     ["De spitsstrook is dicht", "Je moet hier afslaan", "Alleen bussen mogen erop"],
     "Een spitsstrook is alleen open als er een groene pijl of een snelheid boven staat."),
    ("Wat betekent een blokmarkering (witte blokjes) op de weg?", "Het begin of einde van een in- of uitvoegstrook of een afslagstrook",
     ["Een plek waar je mag keren", "Een voetgangersoversteekplaats", "Een parkeerplaats"],
     "Blokmarkering scheidt bijvoorbeeld een invoegstrook of uitvoegstrook van de doorgaande rijbaan. Je mag er overheen rijden."),
]
L_TF = [
    "na rood licht komt [groen|geel|rood en geel|knipperend geel]",
    "na groen licht komt [geel|rood|knipperend geel|rood en geel]",
    "bij geel licht moet je stoppen, [tenzij je niet meer veilig kunt stoppen|ook als je al te dichtbij bent|alleen ’s nachts|nooit]",
    "aanwijzingen van een verkeersregelaar gaan voor [verkeerslichten|niets|alleen voor de gewone regels|alleen voor strepen]",
    "verkeerslichten gaan voor [verkeersborden|aanwijzingen van een verkeersregelaar|niets|aanwijzingen van de politie]",
    "een arm recht omhoog van de verkeersregelaar betekent [stop voor al het naderende verkeer|doorrijden|alleen rechtsaf|alleen linksaf]",
    "een [doorgetrokken|onderbroken|blok|haaientanden] streep mag je niet overschrijden",
    "haaientanden betekenen [voorrang verlenen|voorrang hebben|drempel|parkeren]",
    "een rood kruis boven de rijstrook betekent dat de rijstrook [dicht|open|alleen voor bussen|een spitsstrook] is",
    "een spitsstrook mag je gebruiken als er [een groene pijl of een snelheid|een rood kruis|niets|een witte pijl schuin] boven staat",
    ("in Nederland is er geen rood en geel licht tegelijk", "in Nederland komt na rood eerst rood en geel tegelijk"),
    ("bij knipperend geel licht gelden de borden en de gewone voorrangsregels", "bij knipperend geel licht moet je altijd stoppen"),
]
POLICE = [("steekt een arm recht omhoog", "Stoppen", "Een arm omhoog betekent stop voor al het naderende verkeer."),
          ("houdt een arm zijwaarts gestrekt en kijkt naar jou", "Stoppen", "Een zijwaarts gestrekte arm betekent stop voor verkeer van voren of van achteren."),
          ("houdt een arm zijwaarts gestrekt en staat met zijn zij naar jou", "Doorrijden als de weg vrij is", "Verkeer dat van opzij komt, mag doorrijden."),
          ("zwaait met een lamp op en neer voor je auto", "Stoppen", "Een op en neer bewogen lichtsignaal betekent stop."),
          ("geeft met een stopbord in de hand een stopteken", "Stoppen", "Een stopteken van een verkeersregelaar moet je altijd volgen.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Het verkeerslicht is groen.", " Het verkeerslicht is rood.", " Bij jouw weg staat een stopbord.", " Je rijdt op een voorrangsweg."])
    w = pick3(R, ["Stoppen", "Doorrijden als de weg vrij is", "Het verkeerslicht volgen", "Alleen rechtsaf slaan", "Toeteren en doorrijden"], a)
    return item("Op een kruispunt regelt een verkeersregelaar het verkeer. Hij %s.%s Wat doe je?" % (pose, lamp), a, w,
                "Aanwijzingen van een verkeersregelaar gaan voor verkeerslichten en borden. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60, 70])
    react, brake = stop_dist(v)
    stop = react + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Stoppen, want dat kan nog veilig" if can else "Doorrijden, want ik kan niet meer veilig stoppen"
    w = ["Stoppen, want dat kan nog veilig", "Doorrijden, want ik kan niet meer veilig stoppen", "Flink gas geven om het nog te halen", "Midden op het kruispunt stoppen"]
    w = [x for x in w if x != a]
    return item("Je rijdt %d km/h. Het licht springt op geel als je nog %d meter van de stopstreep bent. Je stopafstand is ongeveer %d meter. Wat doe je?"
                % (v, d, round(stop)), a, w,
                ("Je stopafstand (%d m) is korter dan de afstand tot de streep (%d m). Als je veilig kunt stoppen, moet je bij geel stoppen." if can else
                 "Je stopafstand (%d m) is langer dan de afstand tot de streep (%d m). Je kunt niet meer veilig stoppen, dus je rijdt door.") % (round(stop), d))


FLASH = [("bord B6 voorrang verlenen", "rechts", "Voorrang verlenen, want bij jouw weg staat een bord voorrang verlenen"),
         ("bord B6 voorrang verlenen", "links", "Voorrang verlenen, want bij jouw weg staat een bord voorrang verlenen"),
         ("voorrangsbord B3", "rechts", "Voorzichtig doorrijden, want ik heb op dit kruispunt voorrang"),
         ("voorrangsbord B3", "links", "Voorzichtig doorrijden, want ik heb op dit kruispunt voorrang"),
         ("stopbord", "links", "Stoppen en voorrang verlenen, want er staat een stopbord"),
         ("geen bord", "rechts", "Voorrang verlenen aan de auto van rechts, want verkeer van rechts gaat voor"),
         ("geen bord", "links", "Voorzichtig doorrijden, want de auto van links moet mij voorrang geven")]


def yellow_flash(R, lv):
    sg, side, a = R.choice(FLASH)
    w = pick3(R, [x[2] for x in FLASH] + ["Wachten tot het licht groen wordt"], a)
    return item(S.light_svg([None, "flash", None]) + "Het verkeerslicht knippert geel. Bij jouw weg staat %s. Van %s komt een auto. Wat doe je?"
                % (sg if sg == "geen bord" else "een " + sg, side), a, w,
                "Bij knipperend geel volgt de voorrang uit de borden. Staat er geen bord, dan gaat verkeer van rechts voor.")


TEETH = [("Op de weg waar je op komt, rijdt een fietser van links.", "Voorrang verlenen aan de fietser"),
         ("Op de weg waar je op komt, nadert van rechts een auto.", "Voorrang verlenen aan de auto"),
         ("De weg waar je op komt, is helemaal vrij.", "Doorrijden zonder te stoppen, want stoppen hoeft alleen als het nodig is"),
         ("Op de weg waar je op komt, nadert van rechts een bromfietser.", "Voorrang verlenen aan de bromfietser")]


def teeth(R, lv):
    sit, a = R.choice(TEETH)
    w = pick3(R, [x[1] for x in TEETH] + ["Doorrijden, want haaientanden geven jou voorrang", "Altijd drie seconden stoppen"], a)
    return item(S.teeth_svg() + "Je rijdt in de blauwe auto naar de haaientanden toe. %s Wat doe je?" % sit, a, w,
                "Haaientanden betekenen voorrang verlenen aan al het verkeer op de weg waar je op komt. Stoppen hoeft alleen als dat nodig is.")


ORDER = [("Een verkeersregelaar wenkt je door terwijl het verkeerslicht rood is", "Doorrijden, want de verkeersregelaar gaat voor"),
         ("Het licht is groen, maar bij jouw weg staat een bord voorrang verlenen", "Het verkeerslicht volgen, want lichten gaan voor borden"),
         ("Het licht knippert geel en bij jouw weg staat een stopbord", "Stoppen, want bij knipperend geel gelden de borden"),
         ("Bij wegwerkzaamheden liggen gele strepen over de oude witte strepen", "De gele strepen volgen"),
         ("Er staan geen borden en geen lichten, en van rechts komt een auto", "Voorrang verlenen, want verkeer van rechts gaat voor")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Doorrijden, want ik rijd op de bredere weg", "Altijd wachten op de politie"], a)
    return item("%s. Wat doe je?" % sit, a, w,
                "De volgorde is: verkeersregelaar, verkeerslichten, verkeersborden en dan de verkeersregels. Gele tijdelijke strepen gaan voor witte.")


UNITS = [
    U("waarschuwingsborden", 1, "Waarschuwingsborden: bochten, kruispunten, overwegen en wild", "Waarschuwingsborden",
      "Theorie-examen auto oefenen: waarschuwingsborden – bochten, kruispunten, slipgevaar, kinderen, wild, werk in uitvoering en overwegen. 1000 vragen met antwoorden.",
      "Rode driehoek: opletten en langzamer", "Wat de onderborden zeggen, hoe je reageert op wild en gladheid, en wat je doet bij een overweg.",
      "Waarschuwingsborden (J-borden), onderborden en het juiste gedrag bij gevaar",
      ["<b>Waarschuwingsborden</b> zijn witte driehoeken met een rode rand en de punt naar boven. Ze verbieden niets, maar vragen <b>extra oplettendheid</b>.",
       "Een <b>onderbord</b> met een afstand zegt hoe ver het gevaar nog is. Een onderbord met pijlen zegt hoe lang het gevaar duurt.",
       "Bij een <b>overweg</b> stop je als de rode lichten knipperen of de bomen dalen. Op het spoor mag je nooit stilstaan."],
      [("Je rijdt 60 km/h langs het bord „overstekend wild”. Wat is ongeveer je stopafstand?",
        ["Reactieafstand: 60 ÷ 3,6 ≈ 17 m", "Remweg: (60 ÷ 10)² ÷ 2 = 18 m"], "Ongeveer 35 meter")],
      ["Het bord negeren omdat je het gevaar nog niet ziet.", "Hard uitwijken voor een dier in plaats van remmen.", "Doorrijden over een overweg terwijl er na het spoor geen plaats is."],
      [("Moet ik bij een waarschuwingsbord stoppen?", "Nee. Een waarschuwingsbord vraagt extra oplettendheid en, als het nodig is, een lagere snelheid."),
       ("Wat doe ik na een aanrijding met wild?", "Zet je alarmlichten aan, zorg dat het verkeer gewaarschuwd wordt, bel 112 en neem het dier niet mee.")],
      dict(qa=J_QA, tf=J_TF, topic="waarschuwingsborden"),
      [(14, ctx(Q.meaning(J_), GEN)), (10, ctx(Q.action(J_), GEN)), (8, ctx(Q.name(J_), GEN)), (12, Q.pick(J_, ALL)), (8, Q.odd_kind(J_, ALL)),
       (6, Q.pair(J_)), (8, ctx(hazard, WX)), (12, ctx(j_dist, GEN)), (8, ctx(deer, WX)), (12, ctx(rail, GEN))]),
    U("verbods-en-gebodsborden", 2, "Verbods- en gebodsborden: inrijverbod, parkeren, inhalen en rotonde", "Verbods- en gebodsborden",
      "Theorie-examen auto oefenen: verbods- en gebodsborden – maximumsnelheid, inrijverbod, parkeerverbod en stopverbod, inhaalverbod, rotonde en verplichte rijrichting. 1000 vragen.",
      "Rode rand verbiedt, blauwe schijf gebiedt", "Stilstaan of parkeren, wie je mag inhalen bij een inhaalverbod, richting aangeven op de rotonde en te hard rijden.",
      "Verbodsborden (A1, C, E, F) en gebodsborden (D, G), stilstaan en parkeren, en snelheidsovertredingen",
      ["<b>Ronde borden met een rode rand</b> verbieden iets, <b>ronde blauwe borden</b> gebieden iets.",
       "<b>Stilstaan</b> is kort stoppen om direct in of uit te stappen of te laden. <b>Parkeren</b> is langer. Bij E1 mag stilstaan, bij E2 niet.",
       "Op een <b>rotonde</b> geef je bij het oprijden geen richting aan, bij het verlaten rechts. Met haaientanden heeft het verkeer op de rotonde voorrang."],
      [("Een flitspaal meet 67 km/h waar 50 km/h is toegestaan. Hoeveel te hard krijg je op de bon?", ["Tot 100 km/h gaat er 3 km/h meetcorrectie af", "67 − 3 = 64, dus 14 km/h te hard"],
        "14 km/h te hard")],
      ["Bij een stopverbod toch even stoppen om iemand uit te laten stappen.", "Denken dat je bij een inhaalverbod ook geen fietser mag inhalen.",
       "Links richting aangeven bij het oprijden van een rotonde."],
      [("Wie heeft voorrang op een rotonde?", "Bijna altijd het verkeer op de rotonde, omdat bij de ingang haaientanden en bord B6 staan. Zonder haaientanden geldt rechts voor."),
       ("Hoe lang geldt een snelheidsbord?", "Tot een ander snelheidsbord, het bord einde maximumsnelheid of het einde van een zone.")],
      dict(qa=C_QA, tf=C_TF, topic="verbods- en gebodsborden"),
      [(12, ctx(Q.meaning(C_ + D_), GEN)), (10, ctx(Q.action(C_ + D_), GEN)), (6, Q.name(C_ + D_)), (10, Q.pick(C_ + D_, ALL)), (5, Q.odd_kind(C_ + D_, ALL)),
       (5, Q.pair(C_ + D_)), (4, Q.group_of(ALL)), (4, Q.shape), (20, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN)),
       (10, ctx(overtake, GEN))]),
    U("voorrangsborden-en-zones", 3, "Voorrangsborden en zones: bebouwde kom, erf, autoweg en autosnelweg", "Voorrangsborden en zones",
      "Theorie-examen auto oefenen: voorrangsweg, voorrang verlenen en stop, bebouwde kom, erf, fietsstraat, autoweg, autosnelweg en de maximumsnelheden. 1000 vragen met antwoorden.",
      "Ruit geeft voorrang, plaatsnaambord: 50 km/h", "Voorrangsborden op kruispunten, de maximumsnelheden binnen en buiten de kom, het erf en wie er op de autosnelweg mag.",
      "Voorrangsborden (B), zoneborden (G, H) en maximumsnelheden",
      ["De <b>oranjegele ruit</b> is een voorrangsweg. Bij <b>B6</b> verleen je voorrang, bij <b>B7</b> stop je altijd.",
       "Binnen de <b>bebouwde kom</b> 50 km/h, buiten de kom 80 km/h, op een <b>autoweg</b> 100 km/h en op de meeste <b>autosnelwegen</b> overdag 100 km/h.",
       "In een <b>erf</b> rijd je stapvoets en parkeer je alleen in de P-vakken. Wie een erf verlaat, verleent voorrang."],
      [("Het is 21:00 uur op een autosnelweg met het bord „6–19 h 100, daarbuiten 130”. Hoe hard mag je?", ["21 uur valt buiten 6–19 uur"], "130 km/h")],
      ["Pas bij de eerste huizen naar 50 km/h gaan in plaats van bij het plaatsnaambord.", "In een erf sneller rijden dan stapvoets.",
       "Bij een stopbord niet helemaal stoppen omdat de weg vrij lijkt."],
      [("Hoe hard mag ik binnen de bebouwde kom ’s nachts?", "Ook dan 50 km/h, tenzij borden iets anders aangeven."),
       ("Mag ik met een brommobiel op de autosnelweg?", "Nee. Op de autosnelweg mogen alleen motorvoertuigen die harder dan 60 km/h kunnen en mogen rijden.")],
      dict(qa=B_QA, tf=B_TF, topic="voorrangsborden en zones"),
      [(10, ctx(Q.meaning(B_ + H_), GEN)), (8, ctx(Q.action(B_ + H_), GEN)), (6, Q.name(B_ + H_)), (10, Q.pick(B_ + H_, ALL)), (5, Q.odd_kind(B_ + H_, ALL)),
       (5, Q.pair(B_ + H_)), (5, Q.shape), (20, ctx(zone_speed, GEN)), (14, ctx(motorway_speed, GEN)), (18, ctx(priority, GEN))]),
    U("verkeerslichten-verkeersregelaar-en-strepen", 4, "Verkeerslichten, verkeersregelaar, strepen en matrixborden", "Lichten en strepen",
      "Theorie-examen auto oefenen: volgorde van de verkeerslichten, geel en knipperend geel, de verkeersregelaar, haaientanden, strepen op de weg en matrixborden boven de rijstrook. 1000 vragen.",
      "Groen, geel, rood – geen rood en geel", "Geel licht en knipperend geel, tekens van de verkeersregelaar, de volgorde van belangrijkheid, haaientanden en het rode kruis.",
      "Verkeerslichten, aanwijzingen van verkeersregelaars, wegmarkering en matrixsignalering",
      ["Het licht gaat van <b>groen naar geel naar rood</b> en dan weer naar groen. Bij geel stop je als dat nog veilig kan.",
       "De <b>volgorde</b>: verkeersregelaar, verkeerslichten, verkeersborden en dan de verkeersregels.",
       "Een <b>doorgetrokken streep</b> overschrijd je niet. <b>Haaientanden</b> betekenen voorrang verlenen. Een <b>rood kruis</b> sluit de rijstrook."],
      [("Het licht is groen, maar de verkeersregelaar steekt zijn arm recht omhoog. Wat doe je?", ["De verkeersregelaar gaat voor het verkeerslicht", "Arm omhoog betekent stop"],
        "Stoppen")],
      ["Bij geel extra gas geven terwijl stoppen nog veilig kan.", "Op een rijstrook met een rood kruis blijven rijden.", "Denken dat je bij haaientanden altijd moet stoppen."],
      [("Mag ik door geel rijden?", "Alleen als je niet meer veilig voor de stopstreep kunt stoppen."),
       ("Wat gaat voor: de verkeersregelaar of het verkeerslicht?", "De verkeersregelaar gaat voor verkeerslichten en borden.")],
      dict(qa=L_QA, tf=L_TF, topic="verkeerslichten en strepen", w_roman=3, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(yellow_flash, GEN)), (12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (14, ctx(Q.centre, GEN)),
       (16, ctx(police, GEN)), (14, ctx(yellow_scene, GEN)), (10, ctx(teeth, GEN)), (10, ctx(order, GEN)), (14, ctx(Q.matrix, GEN))]),
]
