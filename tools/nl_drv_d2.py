# -*- coding: utf-8 -*-
"""CBR theorie-examen auto, deel 2: voorrang en kruispunten, snelheid en afstand, inhalen, invoegen en autosnelweg,
stilstaan en parkeren (drv.py nl verkeersregels)."""
import drv
import nl_drv_signs as S
import nl_drv_d1 as D1
from nl_drv_d1 import ctx, pick3, GEN, WX, stop_dist
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("nl", *a, **k)


VEH = ["een personenauto", "een bestelbus", "een fietser", "een bromfietser", "een motorrijder", "een vrachtauto", "een scooter", "een bus"]


# ================================================================ voorrang en kruispunten
V_QA = [
    ("Wie heeft voorrang op een gelijkwaardig kruispunt?", "Het verkeer van rechts", ["Het verkeer van links", "Het grootste voertuig", "Wie het eerst bij het kruispunt is"],
     "Op een gelijkwaardig kruispunt gaat het verkeer van rechts voor, ook fietsers en bromfietsers."),
    ("Moet je op een gelijkwaardig kruispunt voorrang verlenen aan een fietser van rechts?", "Ja", ["Nee, auto’s gaan voor fietsers", "Alleen binnen de bebouwde kom", "Alleen als de fietser zijn hand uitsteekt"],
     "Fietsers en bromfietsers van rechts hebben op een gelijkwaardig kruispunt voorrang, net als auto’s."),
    ("Wie gaat voor op een gelijkwaardig kruispunt: jij of een tram van links?", "De tram", ["Jij, want de tram komt van links", "Wie het hardst rijdt", "Wie het eerst toetert"],
     "Op een gelijkwaardig kruispunt hebben trams voorrang, ook als ze van links komen."),
    ("Je komt van een onverharde weg op een verharde weg. Wie heeft voorrang?", "Het verkeer op de verharde weg", ["Jij, als je van rechts komt", "Wie het eerst komt", "Alleen fietsers"],
     "Bestuurders op een onverharde weg moeten voorrang verlenen aan het verkeer op een verharde weg."),
    ("Je rijdt een uitrit uit de weg op. Wie heeft voorrang?", "Al het verkeer op de weg, ook voetgangers op de stoep",
     ["Jij, als je van rechts komt", "Alleen auto’s op de weg", "Niemand, je mag gewoon doorrijden"],
     "Wie een uitrit verlaat, moet voorrang verlenen aan al het verkeer, ook aan voetgangers en fietsers."),
    ("Je slaat rechtsaf. Naast je rijdt een fietser rechtdoor. Wie gaat voor?", "De fietser", ["Jij, want je geeft richting aan", "Wie het eerst is", "Jij, want je bent sneller"],
     "Rechtdoorgaand verkeer op dezelfde weg gaat voor afslaand verkeer. Kijk goed in je spiegel en over je schouder."),
    ("Je slaat linksaf op een kruispunt. Een tegenligger gaat rechtdoor. Wie gaat voor?", "De tegenligger", ["Jij, want je kwam eerst", "Jij, want je geeft richting aan", "Degene van rechts"],
     "Afslaand verkeer moet het rechtdoorgaande verkeer op dezelfde weg voor laten gaan."),
    ("Wanneer moet je voetgangers voor laten gaan op een zebrapad?", "Als ze oversteken of op het punt staan over te steken",
     ["Alleen als ze al midden op de weg lopen", "Alleen bij kinderen", "Nooit, auto’s hebben voorrang"],
     "Bij een zebrapad laat je voetgangers voorgaan die oversteken of duidelijk op het punt staan dat te doen."),
    ("Je slaat af en voetgangers steken de weg over waar je in rijdt. Wat doe je?", "Ze voor laten gaan", ["Toeteren zodat ze opschieten", "Tussen ze door rijden", "Doorrijden, want je hebt groen"],
     "Bij het afslaan moet je voetgangers voor laten gaan die de weg oversteken waar je in slaat."),
    ("Binnen de bebouwde kom wil een lijnbus wegrijden van een bushalte en geeft richting aan. Wat doe je?", "Je laat de bus voorgaan",
     ["Je rijdt snel door voordat hij vertrekt", "Je toetert", "Je haalt de bus in"],
     "Binnen de bebouwde kom moet je een lijnbus die van een halte wil wegrijden voor laten gaan."),
    ("Een ambulance met zwaailicht en sirene komt achter je aan. Wat doe je?", "Ruim baan maken, zonder anderen in gevaar te brengen",
     ["Gewoon doorrijden, want je hebt voorrang", "Direct midden op de weg stoppen", "Harder gaan rijden zodat hij je niet inhaalt"],
     "Voertuigen met blauw zwaailicht en sirene moet je vrije doorgang verlenen. Maak op een veilige manier ruimte."),
    ("Een blinde voetganger met een witte stok wil oversteken. Wat doe je?", "Hem voor laten gaan", ["Toeteren als waarschuwing", "Langzaam om hem heen rijden", "Doorrijden als er geen zebrapad is"],
     "Blinden en slechtzienden met een witte stok of een geleidehond moet je altijd voor laten gaan."),
    ("Mag je een begrafenisstoet doorsnijden?", "Nee", ["Ja, als er ruimte is", "Ja, binnen de bebouwde kom", "Ja, als je richting aangeeft"],
     "Een begrafenisstoet, een militaire colonne en een optocht mag je niet onderbreken."),
]
V_TF = [
    "op een gelijkwaardig kruispunt gaat het verkeer van [rechts|links|de grootste weg|het grootste voertuig] voor",
    "op een gelijkwaardig kruispunt hebben trams [voorrang|geen voorrang|alleen van rechts voorrang|alleen ’s nachts voorrang]",
    "wie een uitrit verlaat, moet [voorrang verlenen|voorrang nemen|toeteren|altijd stoppen]",
    "verkeer op een onverharde weg moet voorrang verlenen aan verkeer op een [verharde|onverharde|smallere|kortere] weg",
    "rechtdoorgaand verkeer op dezelfde weg gaat voor [afslaand verkeer|niemand|trams|bussen binnen de kom]",
    "voetgangers op een zebrapad die oversteken, moet je [voor laten gaan|waarschuwen met je claxon|ontwijken|negeren]",
    "binnen de bebouwde kom moet je een lijnbus die van de halte [wegrijdt|stopt|parkeert|tankt] voor laten gaan",
    "voor een voertuig met blauw zwaailicht en sirene moet je [ruim baan maken|harder rijden|direct stoppen op de rijbaan|toeteren]",
    "blinden met een witte stok moet je [altijd voor laten gaan|alleen op een zebrapad voor laten gaan|nooit voor laten gaan|waarschuwen met je claxon]",
    "een begrafenisstoet mag je [niet onderbreken|altijd onderbreken|alleen onderbreken met groen licht|alleen ’s nachts onderbreken]",
    ("fietsers van rechts hebben op een gelijkwaardig kruispunt voorrang", "fietsers van rechts moeten auto’s altijd voor laten gaan"),
    ("bij het verlaten van een uitrit verleen je ook voorrang aan voetgangers", "bij het verlaten van een uitrit hoef je voetgangers niet voor te laten gaan"),
]
SIDES = ["rechts", "links"]


def xing(R, lv):
    who = R.choice(VEH + ["een tram"])
    side = R.choice(SIDES)
    me_turn = R.choice(["rechtdoor", "rechtsaf", "linksaf"])
    if who == "een tram":
        a, why = "De tram", "Op een gelijkwaardig kruispunt hebben trams altijd voorrang."
    elif side == "rechts":
        a, why = "De " + who.split(" ", 1)[1], "Op een gelijkwaardig kruispunt gaat verkeer van rechts voor, ook fietsers en bromfietsers."
    else:
        a, why = "Jij", "%s komt van links. Op een gelijkwaardig kruispunt gaat verkeer van rechts voor, dus jij gaat voor." % cap(who)
    w = pick3(R, ["Jij", "De " + who.split(" ", 1)[1], "Wie het eerst bij het kruispunt is", "Het grootste voertuig", "Wie het hardst rijdt"], a)
    return item("Je nadert een gelijkwaardig kruispunt zonder borden, strepen of lichten en wilt %s. Van %s komt %s. Wie heeft voorrang?" % (me_turn, side, who),
                a, w, why)


EXIT = [("je rijdt een uitrit van een parkeerplaats uit", "Jij moet voorrang verlenen aan al het verkeer", "Wie een uitrit verlaat, verleent voorrang aan al het verkeer."),
        ("je komt van een zandweg op een asfaltweg", "Jij moet voorrang verlenen", "Verkeer op een onverharde weg verleent voorrang aan verkeer op een verharde weg."),
        ("je verlaat een erf", "Jij moet voorrang verlenen", "Wie een erf verlaat, verleent voorrang aan al het verkeer op de weg."),
        ("je rijdt van een benzinestation de weg op", "Jij moet voorrang verlenen aan al het verkeer", "Het terrein van een benzinestation verlaat je via een uitrit: je verleent voorrang."),
        ("je rijdt achteruit een parkeervak uit", "Jij moet al het verkeer voor laten gaan", "Wie achteruitrijdt of wegrijdt van een parkeerplaats, laat al het verkeer voorgaan.")]


def exits(R, lv):
    sit, a, why = R.choice(EXIT)
    who = R.choice(["een fietser van links", "een auto van links", "een voetganger op de stoep", "een bromfietser van links", "een auto van rechts"])
    w = pick3(R, ["Jij, want je komt van rechts", "Jij, want je was er het eerst", "Jij, want de ander rijdt langzamer", "Jij, als je richting aangeeft"], a)
    return item("%s. Er nadert %s. Wie heeft voorrang?" % (cap(sit), who), a, w, why)


TURN = [("Je slaat rechtsaf. Rechts naast je rijdt een fietser op het fietspad rechtdoor.", "De fietser gaat voor"),
        ("Je slaat linksaf. Een tegenligger gaat rechtdoor.", "De tegenligger gaat voor"),
        ("Je slaat linksaf. Een tegenligger slaat rechtsaf dezelfde weg in.", "De tegenligger gaat voor"),
        ("Je slaat rechtsaf. Op de weg waar je in rijdt, steekt een voetganger over.", "De voetganger gaat voor"),
        ("Je slaat linksaf. Een bromfietser achter je wil je links inhalen.", "Je kijkt goed in je spiegel en laat de bromfietser eerst passeren"),
        ("Je rijdt rechtdoor. Een tegenligger wil voor je langs linksaf.", "Jij gaat voor, want je rijdt rechtdoor")]


def turning(R, lv):
    sit, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Jij gaat voor, want je geeft richting aan", "Wie het eerst is, gaat voor"], a)
    return item(sit + " Wie gaat voor?", a, w,
                "Afslaand verkeer laat rechtdoorgaand verkeer op dezelfde weg voorgaan, en voetgangers die de weg oversteken waar je in slaat.")


DIRS = {"rechts": "van rechts", "links": "van links", "tegen": "van de andere kant (tegemoet)"}
SIGNSIT = [("", "gelijkwaardig kruispunt zonder borden of strepen"), ("vr", "kruispunt waar jij op de voorrangsweg rijdt"),
           ("b6", "kruispunt waar bij jouw weg haaientanden en een bord voorrang verlenen staan")]


def pair_xing(R, lv):
    sg, where = R.choice(SIGNSIT)
    pos = R.choice(["rechts", "links", "tegen"])
    me = R.choice(["rechtdoor", "rechtsaf", "linksaf"])
    other = R.choice(["rechtdoor", "rechtsaf", "linksaf"])
    who = R.choice(VEH)
    nm = who.split(" ", 1)[1]
    if pos == "tegen":
        if me == "linksaf" and other != "linksaf":
            a, why = "De " + nm, "Jullie rijden op dezelfde weg. Linksaf slaand verkeer laat het tegemoetkomende verkeer dat rechtdoor of rechtsaf gaat voorgaan."
        elif other == "linksaf" and me != "linksaf":
            a, why = "Jij", "Jullie rijden op dezelfde weg. De %s slaat linksaf en moet jou voor laten gaan, omdat jij %s gaat." % (nm, me)
        else:
            return None
    elif sg == "vr":
        a, why = "Jij", "Jij rijdt op de voorrangsweg, dus verkeer uit de zijwegen moet jou voor laten gaan."
    elif sg == "b6":
        a, why = "De " + nm, "Bij jouw weg staan haaientanden en een bord voorrang verlenen, dus je moet voorrang verlenen aan verkeer op de andere weg."
    elif pos == "rechts":
        a, why = "De " + nm, "Op een gelijkwaardig kruispunt gaat verkeer van rechts voor, ook fietsers en bromfietsers."
    else:
        a, why = "Jij", "De %s komt van links. Op een gelijkwaardig kruispunt gaat verkeer van rechts voor, dus jij." % nm
    w = pick3(R, ["Jij", "De " + nm, "Wie het eerst bij het kruispunt is", "Het grootste voertuig", "Wie richting aangeeft"], a)
    return item("Je nadert een %s en wilt %s. %s komt %s en wil %s. Wie mag als eerste?" % (where, me, cap(who), DIRS[pos], other), a, w, why)


# ================================================================ snelheid en afstand
SN_QA = [
    ("Hoeveel afstand houd je minstens tot je voorligger op een droge weg?", "Twee seconden", ["Eén seconde", "Vijf meter", "Een halve seconde"],
     "De twee-secondenregel: kies een vast punt en tel twee seconden nadat je voorligger erlangs is. Bij regen of mist houd je meer afstand."),
    ("Hoe verandert de remweg als je twee keer zo hard rijdt?", "De remweg wordt ongeveer vier keer zo lang", ["De remweg wordt twee keer zo lang", "De remweg blijft gelijk", "De remweg wordt de helft"],
     "De remweg groeit met het kwadraat van de snelheid. Twee keer zo hard betekent ongeveer vier keer zo lange remweg."),
    ("Wat is de reactieafstand?", "De afstand die je aflegt tussen het zien van gevaar en het begin van het remmen",
     ["De afstand van het remmen tot stilstand", "De afstand tot je voorligger", "De afstand die je nodig hebt om in te halen"],
     "Reactieafstand plus remweg is samen de stopafstand."),
    ("Wat vergroot de reactietijd?", "Vermoeidheid, alcohol, drugs en afleiding", ["Een volle tank", "Winterbanden", "Een lichte auto"],
     "Moe zijn, drinken, drugs, medicijnen en afleiding door je telefoon maken je reactietijd langer."),
    ("Hoe hard mag een personenauto met aanhangwagen op de autosnelweg?", "90 km/h", ["80 km/h", "100 km/h", "130 km/h"],
     "Een personenauto met aanhangwagen mag op de autosnelweg en de autoweg 90 km/h, en buiten de bebouwde kom op andere wegen 80 km/h."),
    ("Hoe hard mag een personenauto met aanhangwagen buiten de bebouwde kom op een gewone weg?", "80 km/h", ["90 km/h", "70 km/h", "60 km/h"],
     "Op gewone wegen buiten de bebouwde kom is de maximumsnelheid voor een auto met aanhanger 80 km/h."),
    ("Wanneer moet je langzamer rijden dan de maximumsnelheid?", "Als het zicht, het weer, de weg of het verkeer dat nodig maakt",
     ["Nooit, je moet de maximumsnelheid aanhouden", "Alleen als de politie dat zegt", "Alleen in de bebouwde kom"],
     "De maximumsnelheid is een bovengrens. Je moet zo rijden dat je altijd op tijd kunt stoppen voor wat je ziet."),
    ("Wat is aquaplaning?", "Je banden verliezen hun grip omdat er een laagje water onder komt",
     ["Je motor raakt oververhit", "Je remmen worden te heet", "Je ruiten beslaan"],
     "Bij aquaplaning rijden de banden op een laagje water. Gas loslaten, rechtdoor sturen en niet hard remmen."),
    ("Hoe kun je afstand houden in een tunnel goed controleren?", "Met de twee-secondenregel of de afstandsmarkering als die er is",
     ["Door je voorligger bij te houden met grootlicht", "Door je alarmlichten aan te zetten", "Dat hoeft niet in een tunnel"],
     "Ook in een tunnel houd je minstens twee seconden afstand. Soms helpen markeringen op de weg."),
    ("Waarom moet je bij regen meer afstand houden?", "Omdat je remweg op een nat wegdek langer is", ["Omdat je dan harder mag", "Omdat het minder druk is", "Dat hoeft niet"],
     "Op een nat wegdek is de grip minder en de remweg langer. Houd daarom meer dan twee seconden afstand."),
]
SN_TF = [
    "op een droge weg houd je minstens [twee|één|een halve|vijf] seconden afstand",
    "als je twee keer zo hard rijdt, wordt je remweg ongeveer [vier|twee|drie|acht] keer zo lang",
    "de stopafstand is de reactieafstand plus de [remweg|volgafstand|inhaalafstand|zichtafstand]",
    "een personenauto met aanhangwagen mag op de autosnelweg [90|80|100|130] km/h",
    "een personenauto met aanhangwagen mag op een gewone weg buiten de kom [80|90|60|100] km/h",
    "bij aquaplaning moet je [gas loslaten|hard remmen|gas geven|hard sturen]",
    "op een nat wegdek is je remweg [langer|korter|even lang|niet van belang]",
    "alcohol en vermoeidheid maken je reactietijd [langer|korter|gelijk|onbelangrijk]",
    ("de maximumsnelheid is een bovengrens en geen streefsnelheid", "je moet altijd precies de maximumsnelheid rijden"),
    ("je moet altijd binnen de afstand die je vrij ziet kunnen stoppen", "je mag harder rijden dan je kunt stoppen als de weg recht is"),
]


def stopcalc(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100])
    react, brake = stop_dist(v)
    k = R.randrange(3)
    if k == 0:
        s = round(react)
        a = "Ongeveer %d meter" % s
        w = ["Ongeveer %d meter" % x for x in sorted({round(brake), round(react + brake), s * 2, max(3, s - 6), s + 5}) if x != s]
        R.shuffle(w)
        return item("Je rijdt %d km/h en je reactietijd is 1 seconde. Hoeveel meter leg je af voordat je begint te remmen? (snelheid ÷ 3,6)" % v, a, w[:3],
                    "%d ÷ 3,6 ≈ %d meter per seconde, dus in 1 seconde ongeveer %d meter." % (v, round(react), s))
    if k == 1:
        s = round(brake)
        a = "Ongeveer %d meter" % s
        w = ["Ongeveer %d meter" % x for x in sorted({round(react), round(react + brake), s * 2, max(4, s // 2), s * 3}) if x != s]
        R.shuffle(w)
        return item("Je rijdt %d km/h op een droge weg. Hoe lang is ongeveer je remweg? Reken met (snelheid ÷ 10)² ÷ 2." % v, a, w[:3],
                    "(%d ÷ 10)² ÷ 2 = %d² ÷ 2 = %d meter." % (v, v // 10, s))
    s = round(react + brake)
    a = "Ongeveer %d meter" % s
    w = ["Ongeveer %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 15, max(5, s - 10)}) if x != s]
    R.shuffle(w)
    return item("Je rijdt %d km/h. Wat is ongeveer je stopafstand bij 1 seconde reactietijd (snelheid ÷ 3,6) en een remweg van (snelheid ÷ 10)² ÷ 2?" % v, a, w[:3],
                "Reactieafstand %d m + remweg %d m = ongeveer %d m." % (round(react), round(brake), s))


def gap(R, lv):
    v = R.choice([50, 60, 72, 80, 90, 100, 108, 120])
    sec = R.choice([2, 3])
    d = round(v / 3.6 * sec)
    a = "Ongeveer %d meter" % d
    w = ["Ongeveer %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (sec + 1)), max(5, d // 2)}) if x != d]
    R.shuffle(w)
    cond = "op een droge weg" if sec == 2 else "in de regen, dus je neemt drie seconden"
    return item("Je rijdt %d km/h %s. Hoeveel meter is %d seconden afstand ongeveer?" % (v, cond, sec), a, w[:3],
                "%d km/h is ongeveer %d meter per seconde (%d ÷ 3,6). Keer %d is ongeveer %d meter." % (v, round(v / 3.6), v, sec, d))


TRAIL = [("een personenauto zonder aanhanger", "de autoweg", "100 km/h"), ("een personenauto met aanhangwagen", "de autosnelweg", "90 km/h"),
         ("een personenauto met aanhangwagen", "de autoweg", "90 km/h"), ("een personenauto met aanhangwagen", "een gewone weg buiten de bebouwde kom", "80 km/h"),
         ("een personenauto zonder aanhanger", "een gewone weg buiten de bebouwde kom", "80 km/h"), ("een personenauto met aanhangwagen", "een weg binnen de bebouwde kom", "50 km/h"),
         ("een personenauto zonder aanhanger", "een weg binnen de bebouwde kom", "50 km/h")]


def trailer(R, lv):
    who, road, a = R.choice(TRAIL)
    w = near(R, [x for x in ["50 km/h", "60 km/h", "80 km/h", "90 km/h", "100 km/h", "130 km/h"] if x != a], a)
    return item("Je rijdt met %s op %s en er staan geen borden met een andere snelheid. Wat is de maximumsnelheid?" % (who, road), a, w,
                "Met %s geldt op %s: %s." % (who, road, a))


WEATHER = [("Het regent hard en de weg staat vol plassen.", "Langzamer rijden en meer afstand houden"),
           ("Je rijdt in dichte mist en ziet minder dan 50 meter.", "Langzamer rijden, dimlicht en mistachterlicht aan en meer afstand houden"),
           ("Je auto gaat op een plas water ineens drijven.", "Gas loslaten, het stuur recht houden en niet hard remmen"),
           ("Het heeft gevroren en op de brug kan het glad zijn.", "Voor de brug langzamer gaan rijden en niet plotseling remmen"),
           ("Je wordt verblind door een laagstaande zon.", "Langzamer rijden en je zonneklep gebruiken")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Gas geven om er snel doorheen te zijn", "Je grootlicht aanzetten", "Dichter achter je voorligger gaan rijden"], a)
    return item("%s Wat doe je?" % sit, a, w, "Pas je snelheid en je afstand altijd aan het weer en het zicht aan.")


def ratio(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([1.5, 2, 3])
    v2 = int(v1 * f)
    b1 = R.choice([8, 10, 12, 15, 18, 20])
    b2 = round(b1 * f * f)
    a = "Ongeveer %d meter" % b2
    w = ["Ongeveer %d meter" % x for x in sorted({round(b1 * f), b1 + (v2 - v1), round(b1 * f * f * f), b2 // 2 + 1, b1 * 2}) if x != b2]
    R.shuffle(w)
    return item("Bij %d km/h is je remweg %d meter. Hoe lang is je remweg ongeveer bij %d km/h op dezelfde weg?" % (v1, b1, v2), a, w[:3],
                "De remweg groeit met het kwadraat van de snelheid: %s keer zo hard geeft %s keer zo lange remweg. %d × %s ≈ %d meter."
                % (str(f).replace(".", ",").replace(",0", ""), str(f * f).replace(".", ",").replace(",0", ""), b1, str(f * f).replace(".", ",").replace(",0", ""), b2))


def slow_react(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1.5, 2, 2.5])
    why = {1: "Je bent uitgerust en let goed op", 1.5: "Je bent moe na een lange dag", 2: "Je kijkt even naar je telefoon", 2.5: "Je hebt alcohol gedronken"}[t]
    d = round(v / 3.6 * t)
    a = "Ongeveer %d meter" % d
    w = ["Ongeveer %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (t + 1)), max(4, d - 10), d + 7}) if x != d]
    R.shuffle(w)
    ts = str(t).replace(".", ",").replace(",0", "")
    return item("%s. Je reactietijd is %s %s. Je rijdt %d km/h. Hoeveel meter rijd je door voordat je begint te remmen?"
                % (why, ts, "seconde" if t == 1 else "seconden", v), a, w[:3],
                "%d ÷ 3,6 = %d meter per seconde. Keer %s seconde%s is ongeveer %d meter." % (v, round(v / 3.6), ts, "" if t == 1 else "n", d))


def follow_secs(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([0.5, 1, 1.5, 2, 3])
    d = round(v / 3.6 * t)
    ok = t >= 2
    ts = str(t).replace(".", ",").replace(",0", "")
    a = "%s seconde%s, dus %s" % (ts, "" if t == 1 or t == 0.5 else "n", "genoeg op een droge weg" if ok else "te weinig")
    w = ["%s seconde%s, dus %s" % (str(x).replace(".", ",").replace(",0", ""), "" if x in (1, 0.5) else "n", "genoeg op een droge weg" if x >= 2 else "te weinig")
         for x in (0.5, 1, 1.5, 2, 3) if x != t]
    R.shuffle(w)
    return item("Je rijdt %d km/h op een droge weg en houdt %d meter afstand tot je voorligger. Hoeveel seconden is dat?" % (v, d), a, w[:3],
                "%d km/h is %d meter per seconde. %d ÷ %d = %s seconde%s. Minstens 2 seconden is nodig." % (v, round(v / 3.6), d, round(v / 3.6), ts, "" if t in (1, 0.5) else "n"))


# ================================================================ inhalen, invoegen en autosnelweg
I_QA = [
    ("Aan welke kant haal je in?", "Links", ["Rechts", "Aan de kant waar het meeste ruimte is", "Aan beide kanten"],
     "Je haalt in principe links in. Rechts inhalen mag alleen in een paar gevallen, bijvoorbeeld als de ander linksaf gaat."),
    ("Wanneer mag je een voertuig rechts inhalen?", "Als het voertuig linksaf slaat en links is gaan rijden",
     ["Als het voertuig te langzaam rijdt", "Altijd op de autosnelweg", "Als je haast hebt"],
     "Rechts inhalen mag als de ander zich links heeft opgesteld om linksaf te slaan. Op een rijbaan met meerdere stroken mag je rechts voorbijgaan als het verkeer in files rijdt."),
    ("Waar mag je niet inhalen?", "Vlak voor en op een zebrapad en vlak voor en op een overweg",
     ["Op een rechte weg", "Op een autosnelweg", "Buiten de bebouwde kom"],
     "Inhalen is verboden vlak voor en op een voetgangersoversteekplaats en vlak voor en op een overweg."),
    ("Wat doe je als je wordt ingehaald?", "Rechts houden en niet harder gaan rijden", ["Harder gaan rijden", "Links gaan rijden", "Remmen tot stilstand"],
     "Wie wordt ingehaald, gaat niet harder rijden en houdt rechts, zodat de inhaler veilig terug kan."),
    ("Op welke rijstrook rijd je normaal op de autosnelweg?", "Zo veel mogelijk rechts", ["Zo veel mogelijk links", "In het midden", "Op de vluchtstrook"],
     "Op de autosnelweg houd je rechts. De andere rijstroken gebruik je om in te halen."),
    ("Wie heeft voorrang bij invoegen op de autosnelweg?", "Het verkeer op de doorgaande rijbaan", ["Jij, want je komt van rechts", "Wie het hardst rijdt", "Wie het eerst is"],
     "Invoegend verkeer moet voorrang verlenen aan het verkeer op de doorgaande rijbaan. Pas op de invoegstrook je snelheid aan."),
    ("Hoe rijd je bij het ritsen?", "Door tot het einde van de rijstrook en dan om en om invoegen",
     ["Zo vroeg mogelijk invoegen", "Op de doorlopende strook geen ruimte geven", "Stoppen en wachten tot de strook vrij is"],
     "Bij een rijstrookvermindering rits je: je rijdt door tot het einde en voegt om en om in."),
    ("Wanneer mag je op de vluchtstrook stoppen?", "Alleen bij pech of in een noodgeval", ["Om je navigatie in te stellen", "Om even uit te rusten", "Om te bellen"],
     "De vluchtstrook is alleen voor nood en pech. Ga bij pech zo mogelijk achter de vangrail staan en bel voor hulp."),
    ("Wat moet je doen als je op de autosnelweg een afslag mist?", "Doorrijden naar de volgende afrit", ["Achteruitrijden", "Keren in de middenberm", "Op de vluchtstrook stoppen"],
     "Op de autosnelweg mag je niet keren, niet achteruitrijden en niet stoppen. Neem de volgende afrit."),
    ("Wat moet je doen als de radio meldt dat er een spookrijder op jouw weg rijdt?", "Rechts houden, niet inhalen en extra opletten",
     ["Links gaan rijden", "Op de vluchtstrook stoppen", "Harder rijden om de spookrijder te ontwijken"],
     "Een spookrijder rijdt vaak op de linkerstrook. Houd rechts, haal niet in en blijf alert."),
    ("Waarom moet je oppassen naast een vrachtauto die rechtsaf gaat?", "Omdat de chauffeur je in de dode hoek misschien niet ziet",
     ["Omdat de vrachtauto altijd voorrang heeft", "Omdat vrachtauto’s niet mogen afslaan", "Omdat je daar mag parkeren"],
     "Rechts van een vrachtauto zit een grote dode hoek. Blijf erachter als hij rechtsaf gaat."),
]
I_TF = [
    "inhalen doe je in principe [links|rechts|aan beide kanten|op de vluchtstrook]",
    "rechts inhalen mag als de ander [linksaf slaat en links is gaan rijden|te langzaam rijdt|een vrachtauto is|in de berm rijdt]",
    "inhalen is verboden vlak voor en op een [zebrapad|rechte weg|autosnelweg|fietspad naast de weg]",
    "wie wordt ingehaald, mag niet [harder gaan rijden|rechts houden|zijn snelheid aanhouden|in de spiegel kijken]",
    "op de autosnelweg houd je zo veel mogelijk [rechts|links|het midden|de vluchtstrook] aan",
    "invoegend verkeer moet voorrang verlenen aan het verkeer op de [doorgaande rijbaan|invoegstrook|vluchtstrook|afrit]",
    "bij ritsen voeg je [om en om aan het einde|zo vroeg mogelijk|alleen na een stop|helemaal niet] in",
    "op de vluchtstrook mag je alleen stoppen bij [pech of nood|vermoeidheid|een telefoontje|een file]",
    "op de autosnelweg mag je [niet keren|wel keren als het rustig is|keren in de middenberm|achteruitrijden naar de afrit]",
    "rechts naast een vrachtauto die rechtsaf slaat, zit je vaak in de [dode hoek|spiegel|voorruit|achteruitkijkcamera]",
    ("bij een spookrijder houd je rechts en haal je niet in", "bij een spookrijder ga je links rijden"),
    ("bij pech op de autosnelweg ga je zo mogelijk achter de vangrail staan", "bij pech op de autosnelweg blijf je altijd in de auto zitten"),
]
OV = [("Voor je slaat een auto linksaf en staat links opgesteld.", "Rechts langs de auto rijden mag, als dat veilig kan"),
      ("Voor je rijdt een trekker vlak voor een zebrapad waar mensen staan.", "Niet inhalen, achter de trekker blijven"),
      ("Voor je rijdt een vrachtauto vlak voor een overweg.", "Niet inhalen, want vlak voor een overweg is inhalen verboden"),
      ("Je wilt een fietser inhalen op een smalle weg en er komt een tegenligger.", "Achter de fietser blijven tot je veilig kunt inhalen"),
      ("Je wordt ingehaald door een motorrijder.", "Rechts houden en niet harder gaan rijden"),
      ("Op de autosnelweg rijd je op de rechterstrook langzamer dan de linkerstrook, die in de file staat.", "Rechts voorbijgaan mag, omdat het verkeer in files rijdt")]


def overtake(R, lv):
    sit, a = R.choice(OV)
    w = pick3(R, [x[1] for x in OV] + ["Snel inhalen met je claxon", "Rechts inhalen over de berm"], a)
    return item("%s Wat is juist?" % sit, a, w, "Inhalen doe je links en alleen als het veilig kan. Bij een zebrapad en een overweg is inhalen verboden.")


MERGE = [("Je rijdt op de invoegstrook en de rechterstrook van de autosnelweg is druk.", "Je snelheid aanpassen en invoegen in een gat, voorrang verlenend aan het doorgaande verkeer"),
         ("Je rijdt op de rechterstrook van de autosnelweg en ziet iemand op de invoegstrook.", "Zo mogelijk ruimte maken door iets af te remmen of naar links te gaan als dat veilig kan"),
         ("Twee rijstroken worden één en het verkeer staat bijna stil.", "Doorrijden tot het einde van je strook en om en om ritsen"),
         ("Je wilt de autosnelweg verlaten.", "Op tijd naar de uitvoegstrook en pas daar snelheid minderen"),
         ("Je auto krijgt pech op de autosnelweg.", "Zo mogelijk naar de vluchtstrook, alarmlichten aan en achter de vangrail wachten")]


def merge(R, lv):
    sit, a = R.choice(MERGE)
    w = pick3(R, [x[1] for x in MERGE] + ["Op de invoegstrook stoppen en wachten", "Op de doorgaande rijbaan flink remmen"], a)
    return item("%s Wat doe je?" % sit, a, w, "Invoegers verlenen voorrang aan het doorgaande verkeer; bij ritsen voeg je om en om in aan het einde.")


def matrix_speed(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100])
    me = R.choice([v + 5, v + 10, v + 20, v - 10, v - 5, v])
    ok = me <= v
    a = "Nee, ik mag hier hoogstens %d km/h" % v if not ok else "Ja, ik rijd niet harder dan %d km/h" % v
    w = ["Nee, ik mag hier hoogstens %d km/h" % v, "Ja, ik rijd niet harder dan %d km/h" % v, "Ja, matrixborden zijn alleen een advies", "Nee, ik moet stoppen op de vluchtstrook"]
    w = [x for x in w if x != a]
    return item(S.matrix_svg(str(v)) + "Boven jouw rijstrook staat dit matrixbord. Je rijdt %d km/h. Is dat toegestaan?" % me, a, w,
                "Een snelheid in een rode ring boven je rijstrook is een maximumsnelheid, geen advies.")


def pass_time(R, lv):
    mine = R.choice([90, 100, 110])
    slow = R.choice([60, 70, 80])
    extra = R.choice([30, 40, 50, 60])
    rel = (mine - slow) / 3.6
    t = extra / rel
    if t < 3:
        return None
    a = "Ongeveer %d seconden" % round(t)
    w = ["Ongeveer %d seconden" % x for x in sorted({max(2, round(extra / (mine / 3.6))), round(t) * 2, max(2, round(t) - 3), round(t) + 4, round(t) + 2}) if x != round(t)]
    R.shuffle(w)
    return item("Je haalt met %d km/h een vrachtauto in die %d km/h rijdt. Je moet %d meter verder komen dan de vrachtauto. Hoe lang duurt het inhalen ongeveer?"
                % (mine, slow, extra), a, w[:3],
                "Je rijdt %d km/h sneller, dat is %d ÷ 3,6 ≈ %s meter per seconde. %d ÷ %s ≈ %d seconden. Inhalen duurt dus langer dan je denkt."
                % (mine - slow, mine - slow, str(round(rel, 1)).replace(".", ","), extra, str(round(rel, 1)).replace(".", ","), round(t)))


VMAX = [("een vrachtauto", "80 km/h"), ("een touringcar", "100 km/h"), ("een personenauto met aanhangwagen", "90 km/h"),
        ("een bestelauto zonder aanhanger, op een stuk met een bord 130", "130 km/h"), ("een personenauto, overdag om 14 uur", "100 km/h")]


def vmax(R, lv):
    who, a = R.choice(VMAX)
    w = near(R, [x for x in ["80 km/h", "90 km/h", "100 km/h", "120 km/h", "130 km/h"] if x != a], a)
    return item("Hoe hard mag %s hoogstens op de autosnelweg?" % who, a, w,
                "Op de autosnelweg: vrachtauto 80 km/h, bus 100 km/h, auto met aanhanger 90 km/h, personenauto overdag (6–19 uur) meestal 100 km/h en anders wat het bord aangeeft.")


# ================================================================ stilstaan en parkeren
P_QA = [
    ("Binnen welke afstand van een kruispunt mag je niet parkeren?", "5 meter", ["2 meter", "10 meter", "15 meter"],
     "Je mag niet parkeren binnen 5 meter van een kruispunt."),
    ("Mag je parkeren op de stoep?", "Nee", ["Ja, als je de rijbaan vrij houdt", "Ja, hoogstens een uur", "Ja, met je alarmlichten aan"],
     "Parkeren op het trottoir of voetpad is verboden. Voetgangers en mensen met een rolstoel of kinderwagen moeten erlangs kunnen."),
    ("Wat betekent een gele doorgetrokken streep langs de rand van de weg?", "Je mag daar niet stilstaan en niet parkeren", ["Je mag daar niet parkeren, wel stilstaan", "Je mag daar laden en lossen", "Je mag daar alleen ’s nachts parkeren"],
     "Een gele doorgetrokken streep betekent een stilstaanverbod. Een gele onderbroken streep betekent een parkeerverbod."),
    ("Wat betekent een gele onderbroken streep langs de rand van de weg?", "Je mag daar niet parkeren, maar wel even stilstaan", ["Je mag daar niet stilstaan", "Je mag daar onbeperkt parkeren", "Het is een fietsstrook"],
     "Een gele onderbroken streep betekent een parkeerverbod. Even stilstaan om in of uit te stappen mag wel."),
    ("Hoe zet je de parkeerschijf in een blauwe zone?", "Op het eerstvolgende hele of halve uur na aankomst", ["Precies op je aankomsttijd", "Op het tijdstip dat je weggaat", "Op het vorige hele uur"],
     "In een blauwe zone zet je de parkeerschijf op het eerstvolgende hele of halve uur na je aankomst."),
    ("Mag je parkeren voor een uitrit?", "Nee", ["Ja, als je in de auto blijft", "Ja, een kwartier", "Ja, met je alarmlichten aan"],
     "Voor een uitrit mag je niet parkeren, omdat je dan anderen de weg verspert."),
    ("Mag je stilstaan op een zebrapad?", "Nee", ["Ja, om iemand uit te laten stappen", "Ja, ’s nachts", "Ja, als er niemand oversteekt"],
     "Op een voetgangersoversteekplaats mag je niet stilstaan, ook niet even."),
    ("Mag je parkeren op een fietspad?", "Nee", ["Ja, als je in de auto blijft", "Ja, om te laden en te lossen", "Ja, met alarmlichten aan"],
     "Op een fietspad of fietsstrook mag je niet parkeren. Op een fietsstrook mag je ook niet stilstaan."),
    ("Mag je parkeren op een gehandicaptenparkeerplaats met een kenteken op het onderbord?", "Alleen het voertuig met dat kenteken", ["Iedereen met een gehandicaptenkaart", "Iedereen, als het kort is", "Niemand"],
     "Staat er een kenteken op het onderbord, dan is de plaats alleen voor dat voertuig."),
    ("Aan welke kant van een tweerichtingsweg parkeer je in principe?", "Aan de rechterkant", ["Aan de linkerkant", "In het midden", "Maakt niet uit"],
     "Je parkeert in principe aan de rechterkant van de weg. Binnen de bebouwde kom mag je op een eenrichtingsweg ook links parkeren."),
    ("Mag je parkeren op een overweg?", "Nee, je mag er niet eens stilstaan", ["Ja, als er geen trein komt", "Ja, kort", "Ja, met alarmlichten"],
     "Op een overweg mag je nooit stilstaan."),
]
P_TF = [
    "je mag niet parkeren binnen [5|2|10|15] meter van een kruispunt",
    "een gele doorgetrokken streep langs de rand betekent een [stilstaanverbod|parkeerverbod|fietsstrook|laad- en losplaats]",
    "een gele onderbroken streep langs de rand betekent een [parkeerverbod|stilstaanverbod|parkeerplaats|busstrook]",
    "de parkeerschijf zet je op het eerstvolgende [hele of halve uur|kwartier|hele uur|tiental minuten] na aankomst",
    "op een zebrapad mag je [niet stilstaan|kort stilstaan|’s nachts parkeren|parkeren met alarmlichten]",
    "op het trottoir mag je [niet parkeren|een uur parkeren|parkeren met alarmlichten|’s nachts parkeren]",
    "je parkeert in principe aan de [rechterkant|linkerkant|middenkant|stoepkant van de overkant] van de weg",
    "op een overweg mag je [nooit stilstaan|kort stilstaan|parkeren als er geen trein komt|laden en lossen]",
    "voor een uitrit mag je [niet parkeren|parkeren als je in de auto blijft|een kwartier parkeren|altijd parkeren]",
    ("op een eenrichtingsweg binnen de bebouwde kom mag je ook links parkeren", "op een eenrichtingsweg binnen de bebouwde kom mag je alleen rechts parkeren"),
    ("parkeren is je auto langer laten staan dan nodig is om in of uit te stappen of te laden", "parkeren is pas als je auto langer dan een uur stilstaat"),
]


def blue_zone(R, lv):
    h = R.choice([8, 9, 10, 11, 13, 14, 15, 16])
    m = R.choice([2, 10, 17, 25, 31, 40, 48, 55])
    dur = R.choice([1, 2, 3])
    if m == 0:
        sh, sm = h, 0
    elif m <= 30:
        sh, sm = h, 30
    else:
        sh, sm = h + 1, 0
    k = R.random() < 0.5
    if k:
        a = "%d:%02d uur" % (sh, sm)
        w = ["%d:%02d uur" % (h, m), "%d:00 uur" % h, "%d:%02d uur" % (h + dur, m)]
        if a in w:
            return None
        return item("Je komt om %d:%02d uur aan in een blauwe zone. Op welke tijd zet je je parkeerschijf?" % (h, m), a, w,
                    "Je zet de schijf op het eerstvolgende hele of halve uur na aankomst: %s." % a)
    eh = sh + dur
    a = "Tot %d:%02d uur" % (eh, sm)
    w = ["Tot %d:%02d uur" % (h + dur, m), "Tot %d:%02d uur" % (eh + 1, sm), "Tot %d:%02d uur" % (sh, sm)]
    if a in w:
        return None
    return item("Je komt om %d:%02d uur aan in een blauwe zone waar je %d %s mag parkeren. Tot hoe laat mag je blijven staan?" % (h, m, dur, "uur"), a, w,
                "Schijf op %d:%02d uur (eerstvolgende hele of halve uur), plus %d uur = %d:%02d uur." % (sh, sm, dur, eh, sm))


SPOT = [("binnen 3 meter van een kruispunt", "Nee"), ("op 8 meter van een kruispunt, waar geen borden staan", "Ja"),
        ("op het trottoir, zodat de straat vrij blijft", "Nee"), ("voor de uitrit van een garage", "Nee"),
        ("langs een gele doorgetrokken streep", "Nee"), ("langs een gele onderbroken streep, om een passagier uit te laten stappen", "Ja"),
        ("langs een gele onderbroken streep, om een uur te winkelen", "Nee"), ("op een fietspad", "Nee"),
        ("op een parkeerplaats met een bord E4", "Ja"), ("in een erf in een vak met een P", "Ja"), ("in een erf naast de P-vakken", "Nee"),
        ("op een zebrapad, om iemand uit te laten stappen", "Nee"), ("op een gehandicaptenparkeerplaats zonder gehandicaptenkaart", "Nee")]


def spot(R, lv):
    where, a = R.choice(SPOT)
    w = {"Ja": ["Nee", "Alleen met de alarmlichten aan", "Alleen als je in de auto blijft"],
         "Nee": ["Ja", "Alleen met de alarmlichten aan", "Alleen als je in de auto blijft"]}[a]
    return item("Je wilt je auto stilzetten %s. Mag dat?" % where, a, w,
                "Niet parkeren binnen 5 meter van een kruispunt, op het trottoir, voor een uitrit, op een fietspad of langs een gele streep. "
                "Langs een gele onderbroken streep mag je wel even stilstaan, langs een doorgetrokken niet.")


UNITS = [
    U("voorrang-en-kruispunten", 5, "Voorrang: rechts voor, uitritten, afslaan, zebrapad en hulpdiensten", "Voorrang en kruispunten",
      "Theorie-examen auto oefenen: voorrang op gelijkwaardige kruispunten, trams, uitritten en onverharde wegen, afslaan, voetgangers, bussen en voertuigen met zwaailicht. 1000 vragen.",
      "Rechts gaat voor, uitrit verleent voorrang", "Rechts voor en trams, uitritten en zandwegen, afslaand en rechtdoorgaand verkeer, het zebrapad, de bus en de ambulance.",
      "Voorrangsregels van het RVV 1990: gelijkwaardige kruispunten, uitritten, afslaan, voetgangers, lijnbussen en voorrangsvoertuigen",
      ["Op een <b>gelijkwaardig kruispunt</b> gaat verkeer van <b>rechts</b> voor, ook fietsers. <b>Trams</b> gaan altijd voor.",
       "Wie een <b>uitrit</b>, een <b>erf</b> of een <b>onverharde weg</b> verlaat, verleent voorrang aan al het verkeer.",
       "<b>Afslaand</b> verkeer laat <b>rechtdoorgaand</b> verkeer op dezelfde weg voorgaan, en voetgangers die de weg oversteken waar je in slaat."],
      [("Je slaat rechtsaf en rechts naast je rijdt een fietser rechtdoor. Wie gaat voor?", ["Rechtdoorgaand verkeer gaat voor afslaand verkeer op dezelfde weg"], "De fietser")],
      ["Denken dat auto’s voorgaan op fietsers van rechts.", "Een uitrit uitrijden alsof je op een kruispunt van rechts komt.", "Rechtsaf slaan zonder over je schouder te kijken."],
      [("Wie gaat voor: de tram of ik?", "Op een gelijkwaardig kruispunt gaat de tram altijd voor, ook als hij van links komt."),
       ("Wat doe ik als een ambulance met sirene achter me rijdt?", "Ruim baan maken op een veilige manier, bijvoorbeeld door rechts te gaan rijden. Stop niet abrupt.")],
      dict(qa=V_QA, tf=V_TF, topic="voorrang", w_roman=3, w_count=2),
      [(24, ctx(xing, GEN)), (16, ctx(exits, GEN)), (16, ctx(turning, GEN)), (36, ctx(pair_xing, GEN))]),
    U("snelheid-en-afstand", 6, "Snelheid en afstand: twee seconden, remweg, aanhanger en weer", "Snelheid en afstand",
      "Theorie-examen auto oefenen: de twee-secondenregel, reactieafstand en remweg, maximumsnelheid met aanhangwagen, aquaplaning, regen, mist en gladheid. 1000 vragen met antwoorden.",
      "Twee seconden afstand, bij regen meer", "Reactieafstand en remweg uitrekenen, waarom twee keer zo hard vier keer zo ver remmen is, en rijden met een aanhanger of slecht weer.",
      "Snelheid, volgafstand, stopafstand en maximumsnelheden van het RVV 1990",
      ["Houd minstens <b>twee seconden</b> afstand, bij regen of mist meer.",
       "Stopafstand = <b>reactieafstand</b> (snelheid ÷ 3,6 per seconde) + <b>remweg</b> (ongeveer (snelheid ÷ 10)² ÷ 2). Twee keer zo hard is vier keer zo lange remweg.",
       "Met een <b>aanhangwagen</b> mag je 90 km/h op de autosnelweg en de autoweg en 80 km/h op andere wegen buiten de kom."],
      [("Je rijdt 90 km/h. Hoeveel meter is twee seconden afstand?", ["90 ÷ 3,6 = 25 meter per seconde", "25 × 2 = 50"], "Ongeveer 50 meter")],
      ["Te dicht achter je voorligger rijden in de regen.", "Denken dat de remweg bij dubbele snelheid ook maar dubbel zo lang is.", "Hard remmen bij aquaplaning."],
      [("Wat is de twee-secondenregel?", "Kies een vast punt. Tel twee seconden nadat je voorligger erlangs is. Ben je er eerder, dan zit je te dicht op hem."),
       ("Hoe hard mag ik met een caravan?", "Op de autosnelweg en de autoweg 90 km/h, op andere wegen buiten de bebouwde kom 80 km/h.")],
      dict(qa=SN_QA, tf=SN_TF, topic="snelheid en afstand", w_roman=3, w_count=2),
      [(26, ctx(stopcalc, WX)), (18, ctx(gap, GEN)), (12, ctx(trailer, GEN)), (12, ctx(weather, GEN)), (18, ctx(ratio, GEN)), (16, ctx(slow_react, WX)),
       (16, ctx(follow_secs, WX))]),
    U("inhalen-invoegen-en-autosnelweg", 7, "Inhalen, invoegen, ritsen en rijden op de autosnelweg", "Inhalen en autosnelweg",
      "Theorie-examen auto oefenen: links inhalen, waar inhalen verboden is, ingehaald worden, invoegen en ritsen, matrixborden, de vluchtstrook, spookrijders en de dode hoek. 1000 vragen.",
      "Links inhalen, rechts houden", "Wanneer rechts inhalen mag, waar inhalen verboden is, voorrang bij invoegen, ritsen, matrixborden en wat je doet bij pech.",
      "Inhalen, invoegen, ritsen en de regels op de autosnelweg (RVV 1990)",
      ["Je haalt <b>links</b> in. Rechts mag als de ander linksaf gaat of als het verkeer in files rijdt.",
       "Niet inhalen vlak voor en op een <b>zebrapad</b> of <b>overweg</b>. Word je ingehaald, dan ga je niet harder rijden.",
       "<b>Invoegers</b> verlenen voorrang aan het doorgaande verkeer. Bij een versmalling <b>rits</b> je om en om aan het einde."],
      [("Boven je rijstrook staat 70 in een rode ring en je rijdt 80 km/h. Mag dat?", ["Een snelheid in een rode ring is een maximumsnelheid"], "Nee, ik mag hoogstens 70 km/h")],
      ["Te vroeg invoegen bij een versmalling in plaats van ritsen.", "Harder gaan rijden als je wordt ingehaald.", "Op de vluchtstrook stoppen om te bellen of uit te rusten."],
      [("Mag ik op de autosnelweg rechts inhalen?", "Nee, maar als het verkeer op meerdere rijstroken in files rijdt, mag je rechts voorbijgaan."),
       ("Wat doe ik bij pech op de autosnelweg?", "Ga zo mogelijk naar de vluchtstrook, zet je alarmlichten aan, ga achter de vangrail staan en bel voor hulp.")],
      dict(qa=I_QA, tf=I_TF, topic="inhalen en de autosnelweg", w_roman=3, w_count=2),
      [(20, ctx(overtake, GEN)), (18, ctx(merge, GEN)), (20, ctx(matrix_speed, GEN)), (22, ctx(pass_time, GEN)), (10, ctx(vmax, GEN)), (12, ctx(D1.Q.matrix, GEN))]),
    U("stilstaan-en-parkeren", 8, "Stilstaan en parkeren: kruispunt, gele strepen en blauwe zone", "Stilstaan en parkeren",
      "Theorie-examen auto oefenen: het verschil tussen stilstaan en parkeren, 5 meter van een kruispunt, gele strepen, de blauwe zone en parkeerschijf, stoep, fietspad en zebrapad. 1000 vragen.",
      "Gele lijn: niet stilstaan, gestippeld: niet parkeren", "Waar je niet mag parkeren of stilstaan, hoe je de parkeerschijf zet en hoe lang je in een blauwe zone mag staan.",
      "Regels voor stilstaan en parkeren (RVV 1990) en parkeren in een blauwe zone",
      ["<b>Stilstaan</b> is kort stoppen om direct in of uit te stappen of te laden. Langer is <b>parkeren</b>.",
       "Niet parkeren binnen <b>5 meter van een kruispunt</b>, op de stoep, op een fietspad of voor een uitrit. Op een zebrapad of overweg mag je niet eens stilstaan.",
       "<b>Gele doorgetrokken streep</b>: niet stilstaan. <b>Gele onderbroken streep</b>: niet parkeren. In een <b>blauwe zone</b> zet je de schijf op het volgende hele of halve uur."],
      [("Je komt om 10:17 uur aan in een blauwe zone van 2 uur. Tot hoe laat mag je staan?", ["Schijf op 10:30 uur", "10:30 + 2 uur = 12:30 uur"], "Tot 12:30 uur")],
      ["De parkeerschijf op de echte aankomsttijd zetten.", "Op de stoep parkeren om de straat vrij te houden.", "Bij een gele doorgetrokken streep toch even stoppen."],
      [("Hoe zet ik de parkeerschijf?", "Op het eerstvolgende hele of halve uur na je aankomst. Kom je om 9:10 uur aan, dan zet je hem op 9:30 uur."),
       ("Hoe dicht bij een kruispunt mag ik parkeren?", "Niet binnen 5 meter van het kruispunt.")],
      dict(qa=P_QA, tf=P_TF, topic="stilstaan en parkeren", w_roman=4, w_count=3),
      [(26, ctx(blue_zone, GEN)), (26, ctx(spot, GEN))]),
]
