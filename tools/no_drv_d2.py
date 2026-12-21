# -*- coding: utf-8 -*-
"""Teoriprøven klasse B, del 2: vikeplikt og kryss, fart og avstand, forbikjøring og motorvei,
stans og parkering (drv.py no trafikkregler)."""
import drv
import no_drv_signs as S
from no_drv_d1 import ctx, pick3, GEN, WX, stop_dist
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("no", *a, **k)


def num(x):
    return "{:,}".format(int(x)).replace(",", "\u00a0")


VEH = [("en personbil", "personbilen"), ("en varebil", "varebilen"), ("en syklist", "syklisten"), ("en mopedfører", "mopedføreren"),
       ("en motorsyklist", "motorsyklisten"), ("en lastebil", "lastebilen"), ("en drosje", "drosjen"), ("en buss", "bussen")]


def dec(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "")


# ================================================================ vikeplikt og kryss
V_QA = [
    ("Hvem har forkjørsrett i et kryss uten skilt, oppmerking eller lys?", "Trafikken fra høyre", ["Trafikken fra venstre", "Det største kjøretøyet", "Den som kommer først"],
     "I et kryss uten skilt gjelder høyreregelen: du har vikeplikt for kjøretøy som kommer fra høyre, også syklister og mopeder."),
    ("Har en syklist fra høyre forkjørsrett etter høyreregelen?", "Ja", ["Nei, biler går foran syklister", "Bare i tettbygd strøk", "Bare hvis syklisten rekker opp hånden"],
     "Høyreregelen gjelder alle kjøretøy, også sykler og mopeder."),
    ("Du kjører ut fra en parkeringsplass og inn på vegen. Hvem har forkjørsrett?", "All trafikk på vegen; du har vikeplikt",
     ["Du, hvis du kommer fra høyre", "Bare biler på vegen", "Ingen, du kan kjøre med en gang"],
     "Den som kjører ut fra en parkeringsplass, en gårdsplass, en bensinstasjon, et gatetun eller en gang- og sykkelveg, har vikeplikt for all trafikk på vegen."),
    ("Du svinger til venstre i et kryss. En møtende bil kjører rett fram. Hvem kjører først?", "Den møtende bilen", ["Du, fordi du blinker", "Du, fordi du kom først", "Den som kommer fra høyre"],
     "Den som svinger til venstre, har vikeplikt for møtende trafikk som kjører rett fram eller svinger til høyre."),
    ("Når har du vikeplikt for gående ved et gangfelt uten lys?", "Når de er ute i eller på vei ut i gangfeltet",
     ["Bare når de allerede er midt i vegen", "Bare når det er barn", "Aldri, biler har forkjørsrett"],
     "Ved et gangfelt uten lys har du vikeplikt for gående som er ute i eller på vei ut i gangfeltet."),
    ("Hva gjelder ved en sykkelkryssing uten lys?", "Du har vikeplikt for syklister som er ute i eller på vei ut i sykkelkryssingen",
     ["Syklistene har alltid vikeplikt for deg", "Den gjelder bare om natta", "Du skal bruke lydhornet som varsel"],
     "Ved en sykkelkryssing uten lys har du vikeplikt for syklister som er på vei ut i den."),
    ("En buss i rute blinker for å kjøre ut fra en holdeplass på en veg med fartsgrense 50 km/t. Hva gjør du?", "Senker farten og stanser om nødvendig, slik at bussen kan kjøre ut",
     ["Kjører fort forbi før bussen kjører", "Bruker lydhornet", "Kjører forbi bussen"],
     "På veger med fartsgrense 60 km/t eller lavere skal du gi bussen mulighet til å kjøre ut fra holdeplassen."),
    ("Et utrykningskjøretøy med blålys og sirene kommer bakfra. Hva gjør du?", "Gir fri veg uten å sette andre i fare",
     ["Kjører videre fordi du har forkjørsrett", "Bråbremser midt i kjørefeltet", "Øker farten så det ikke kjører forbi"],
     "Et utrykningskjøretøy med blålys og sirene skal du gi fri veg. Gjør det rolig og trygt."),
    ("En person med hvit stokk vil gå over vegen. Hva gjør du?", "Stanser og lar personen gå over", ["Bruker lydhornet som varsel", "Kjører sakte rundt personen", "Kjører videre hvis det ikke er gangfelt"],
     "En gående med hvit stokk eller førerhund skal du alltid stanse for."),
    ("Har en trikk forkjørsrett når du krysser sporet?", "Ja, du skal gi trikken fri bane, også når den kommer fra venstre", ["Nei, aldri", "Bare hvis trikken kommer fra høyre", "Bare om natta"],
     "Kjørende skal gi sporvogn fri bane, også om den kommer fra venstre. Unntak er når trikken selv har vikepliktskilt."),
    ("Du svinger til høyre, og en syklist til høyre for deg kjører rett fram i sykkelfeltet. Hvem kjører først?", "Syklisten", ["Du, fordi du blinker", "Den som kom først", "Du, fordi bilen er raskere"],
     "Når du svinger, skal du vike for syklister og gående som krysser vegen du svinger inn på. Se i speilet og over skulderen."),
    ("Du kjører moped ut fra en gang- og sykkelveg. Hvem har forkjørsrett?", "Trafikken på vegen; du har vikeplikt", ["Du, fordi du kommer fra høyre", "Den som er størst", "Ingen"],
     "Den som kjører ut fra en gang- og sykkelveg, har vikeplikt for trafikken på vegen."),
]
V_TF = [
    "i et kryss uten skilt gjelder [høyreregelen|venstreregelen|forkjørsregelen|stopplikt]",
    "høyreregelen gjelder også [syklister og mopeder|bare biler|bare lastebiler|bare om natta]",
    "den som kjører ut fra en parkeringsplass, har [vikeplikt|forkjørsrett|stopplikt|alltid grønt lys]",
    "den som svinger til venstre, har vikeplikt for møtende som [kjører rett fram|står stille|parkerer|svinger til venstre]",
    "ved et gangfelt uten lys har du vikeplikt for gående som er [på vei ut i det|på andre siden av vegen|på fortauet langt unna|i en bil]",
    "ved en sykkelkryssing uten lys har du vikeplikt for [syklister på vei ut i den|alle biler|busser|gående på fortauet]",
    "på veger med fartsgrense [60|80|30|90] km/t eller lavere skal du la en buss i rute kjøre ut fra holdeplassen",
    "et utrykningskjøretøy med blålys og sirene skal du [gi fri veg|kjøre fra|stanse foran|bruke lydhornet mot]",
    "en gående med hvit stokk skal du [alltid stanse for|bare slippe fram ved gangfelt|aldri slippe fram|bruke lydhornet mot]",
    "du skal gi [trikken|syklisten|bussen|lastebilen] fri bane, også når den kommer fra venstre",
    ("syklister fra høyre har forkjørsrett etter høyreregelen", "syklister fra høyre skal alltid vike for biler"),
    ("vikeplikten når du kjører ut, gjelder også fra en bensinstasjon", "vikeplikten når du kjører ut, gjelder bare fra parkeringshus"),
]
SIDES = ["høyre", "venstre"]


def xing(R, lv):
    who, the = R.choice(VEH + [("en trikk", "trikken")])
    side = R.choice(SIDES)
    me = R.choice(["kjøre rett fram", "svinge til høyre", "svinge til venstre"])
    if who == "en trikk":
        a, why = "Trikken", "Du skal gi trikken fri bane, også når den kommer fra venstre."
    elif side == "høyre":
        a, why = cap(the), "I et kryss uten skilt gjelder høyreregelen, også for syklister og mopeder."
    else:
        a, why = "Du", "%s kommer fra venstre. Med høyreregelen er det %s som skal vike for deg." % (cap(who), the)
    w = pick3(R, ["Du", cap(the), "Den som kom først til krysset", "Det største kjøretøyet", "Den som kjører fortest"], a)
    return item("Du nærmer deg et kryss uten skilt, oppmerking eller lys og skal %s. Fra %s kommer %s. Hvem har forkjørsrett?" % (me, side, who), a, w, why)


EXIT = [("du kjører ut fra en parkeringsplass", "Du har vikeplikt for all trafikk", "Den som kjører ut fra en parkeringsplass, har vikeplikt."),
        ("du kjører ut fra en gårdsplass", "Du har vikeplikt for all trafikk", "Vikeplikten gjelder også når du kjører ut fra en gårdsplass."),
        ("du kjører ut fra et gatetun", "Du har vikeplikt for all trafikk", "Den som kjører ut fra et gatetun, har vikeplikt."),
        ("du kjører ut fra en bensinstasjon", "Du har vikeplikt for all trafikk", "Vikeplikten gjelder ved utkjøring fra bensinstasjoner."),
        ("du kjører ut fra en skogsbilveg", "Du har vikeplikt for all trafikk", "Den som kjører ut fra en avkjørsel eller en privat veg, har vikeplikt."),
        ("du rygger ut fra en parkeringsplass", "Du skal slippe forbi all trafikk", "Den som rygger eller kjører ut fra en parkering, skal slippe forbi all trafikk.")]


def exits(R, lv):
    sit, a, why = R.choice(EXIT)
    who = R.choice(["en syklist fra venstre", "en bil fra venstre", "en gående på fortauet", "en moped fra venstre", "en bil fra høyre", "en buss fra høyre"])
    w = pick3(R, ["Du, fordi du kommer fra høyre", "Du, fordi du var der først", "Du, fordi den andre kjører sakte", "Du, hvis du blinker"], a)
    return item("%s. Det kommer %s. Hvem har forkjørsrett?" % (cap(sit), who), a, w, why)


TURN = [("Du svinger til høyre. Til høyre for deg kjører en syklist rett fram i sykkelfeltet.", "Syklisten kjører først"),
        ("Du svinger til venstre. En møtende bil kjører rett fram.", "Den møtende bilen kjører først"),
        ("Du svinger til venstre. En møtende bil svinger til høyre inn på samme veg.", "Den møtende bilen kjører først"),
        ("Du svinger til høyre. På vegen du svinger inn på, går en fotgjenger over.", "Fotgjengeren går først"),
        ("Du kjører rett fram. En møtende bil vil svinge til venstre foran deg.", "Du kjører først, fordi du kjører rett fram"),
        ("Du svinger til venstre. Bak deg vil en motorsykkel kjøre forbi på venstre side.", "Du ser i speilet og lar motorsykkelen passere først")]


def turning(R, lv):
    sit, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Du kjører først, fordi du blinker", "Den som kom først, kjører først"], a)
    return item(sit + " Hvem kjører først?", a, w,
                "Den som svinger, viker for møtende trafikk som kjører rett fram eller svinger til høyre, og for gående og syklister som krysser vegen.")


SIGNSIT = [("", "et kryss uten skilt eller oppmerking"), ("fv", "et kryss der du kjører på forkjørsvei"),
           ("vp", "et kryss der det står vikepliktskilt og er vikelinje ved vegen din")]
DIRS = {"høyre": "fra høyre", "venstre": "fra venstre", "mot": "fra motsatt side (møtende)"}


def pair_xing(R, lv):
    sg, where = R.choice(SIGNSIT)
    pos = R.choice(["høyre", "venstre", "mot"])
    me = R.choice(["rett fram", "høyre", "venstre"])
    other = R.choice(["rett fram", "høyre", "venstre"])
    who, the = R.choice(VEH)
    if pos == "mot":
        if me == "venstre" and other != "venstre":
            a, why = cap(the), "Dere kjører på samme veg. Den som svinger til venstre, viker for møtende som kjører rett fram eller svinger til høyre."
        elif other == "venstre" and me != "venstre":
            a, why = "Du", "Dere kjører på samme veg. %s svinger til venstre og skal vike for deg." % cap(the)
        else:
            return None
    elif sg == "fv":
        a, why = "Du", "Du kjører på forkjørsvei, så trafikken fra sidevegene har vikeplikt for deg."
    elif sg == "vp":
        a, why = cap(the), "Ved vegen din er det vikeplikt, så du viker for trafikken på den andre vegen."
    elif pos == "høyre":
        a, why = cap(the), "Høyreregelen gjelder: trafikk fra høyre har forkjørsrett, også syklister og mopeder."
    else:
        a, why = "Du", "%s kommer fra venstre. Med høyreregelen er det du som har forkjørsrett." % cap(the)
    mv = {"rett fram": "kjøre rett fram", "høyre": "svinge til høyre", "venstre": "svinge til venstre"}
    w = pick3(R, ["Du", cap(the), "Den som kom først", "Det største kjøretøyet", "Den som blinker"], a)
    return item("Du nærmer deg %s og skal %s. %s kommer %s og skal %s. Hvem kjører først?" % (where, mv[me], cap(who), DIRS[pos], mv[other]), a, w, why)


PED = [("En gående står ved kanten av et gangfelt uten lys og ser ut i vegen.", "Stanser og lar den gående gå over"),
       ("Et barn springer ut i et gangfelt rett foran deg.", "Bremser og stanser"),
       ("En bil i feltet ved siden av har stanset foran et gangfelt.", "Stanser også, fordi noen kan gå ut foran bilen"),
       ("En syklist er på vei ut i en sykkelkryssing fra høyre.", "Viker for syklisten"),
       ("En gående står på fortauet langt fra gangfeltet og snakker i telefonen.", "Kjører forsiktig videre"),
       ("Ved et gangfelt med lys viser ditt lys grønt, og en gående går mot rødt.", "Er klar til å stanse og lar være å bruke lydhornet unødig")]


def peds(R, lv):
    sit, a = R.choice(PED)
    w = pick3(R, [x[1] for x in PED] + ["Bruker lydhornet så den gående venter", "Kjører forbi på venstre side"], a)
    return item("%s Hva gjør du?" % sit, a, w,
                "Ved et gangfelt uten lys har du vikeplikt for gående som er ute i eller på vei ut i det. Kjør aldri forbi et kjøretøy som har stanset foran et gangfelt.")


# ================================================================ fart og avstand
H_QA = [
    ("Hvor stor avstand bør du minst holde til bilen foran på tørr veg?", "Omtrent tre sekunder", ["Ett sekund", "Fem meter", "Et halvt sekund"],
     "En tommelfingerregel er tresekundersregelen: tell minst tre sekunder fra bilen foran passerer et fast punkt til du selv passerer det. Mer i regn og på glatt veg."),
    ("Hvordan endrer bremselengden seg hvis du kjører dobbelt så fort?", "Den blir omtrent fire ganger så lang", ["Den blir dobbelt så lang", "Den blir like lang", "Den blir halvparten så lang"],
     "Bremselengden øker med kvadratet av farten. Dobbel fart gir omtrent fire ganger så lang bremselengde."),
    ("Hva er reaksjonslengden?", "Strekningen du kjører fra du ser faren til du begynner å bremse",
     ["Strekningen fra du bremser til du står stille", "Avstanden til bilen foran", "Strekningen du trenger for å kjøre forbi"],
     "Reaksjonslengden pluss bremselengden er til sammen stopplengden."),
    ("Hva gjør reaksjonstiden lengre?", "Tretthet, alkohol, rusmidler og at du er uoppmerksom", ["En full tank", "Vinterdekk", "En lett bil"],
     "Tretthet, alkohol, rusmidler, noen legemidler og mobiltelefonen gjør at du reagerer seinere."),
    ("Hvor fort får du høyst kjøre med personbil og tilhenger med brems?", "80 km/t", ["70 km/t", "90 km/t", "100 km/t"],
     "Med tilhenger med brems får du kjøre høyst 80 km/t, også der vegen har en høyere grense. Uten brems er grensen 60 km/t."),
    ("Når skal du kjøre saktere enn fartsgrensen?", "Når sikt, vær, føre eller trafikk krever det",
     ["Aldri, du skal kjøre i fartsgrensen", "Bare når politiet sier det", "Bare i tettbygd strøk"],
     "Fartsgrensen er den høyeste tillatte farten. Du skal alltid kunne stanse på den strekningen du ser er fri."),
    ("Hva er vannplaning?", "Dekkene mister grepet fordi et lag med vann kommer under dem",
     ["Motoren blir overopphetet", "Bremsene blir for varme", "Rutene dugger"],
     "Ved vannplaning glir dekkene på vann. Slipp gassen, hold rattet rett og ikke bråbrems."),
    ("Hvorfor skal du holde lengre avstand når det regner?", "Fordi bremselengden er lengre på våt veg", ["Fordi du får kjøre fortere", "Fordi det er mindre trafikk", "Det trengs ikke"],
     "På våt veg er grepet dårligere og bremselengden lengre. Hold derfor mer enn tre sekunders avstand."),
    ("Hvor mye lengre kan bremselengden bli på is enn på tørr asfalt?", "Mange ganger lengre, ofte opptil ti ganger", ["Like lang", "Halvparten så lang", "Bare noen meter lengre"],
     "På is kan bremselengden bli mye lengre enn på tørr veg. Senk farten og hold stor avstand."),
    ("Hvorfor er det farlig å kjøre for nær et tungt kjøretøy?", "Du ser ikke vegen foran, og sjåføren ser deg ikke i speilene",
     ["Lastebiler bremser alltid dårligere enn biler", "Det er forbudt å kjøre bak lastebiler", "Det er bare farlig om natta"],
     "Kjører du nær en lastebil, skjuler den utsikten, og du havner i blindsonen. Hold avstand."),
]
H_TF = [
    "på tørr veg bør du holde minst [tre|ett|et halvt|fem] sekunders avstand",
    "kjører du dobbelt så fort, blir bremselengden omtrent [fire|to|tre|åtte] ganger så lang",
    "stopplengden er reaksjonslengden pluss [bremselengden|følgeavstanden|forbikjøringslengden|siktlengden]",
    "med tilhenger med brems får du kjøre høyst [80|70|90|100] km/t",
    "med tilhenger uten brems får du kjøre høyst [60|50|80|70] km/t",
    "ved vannplaning skal du [slippe gassen|bremse hardt|gi gass|styre kraftig]",
    "på våt veg er bremselengden [lengre|kortere|like lang|uviktig]",
    "alkohol og tretthet gjør reaksjonstiden [lengre|kortere|uendret|uviktig]",
    "på is kan bremselengden bli [mange ganger lengre|kortere|like lang|bare en meter lengre]",
    ("fartsgrensen er den høyeste tillatte farten og ikke et mål", "du skal alltid kjøre akkurat i fartsgrensen"),
    ("du skal kunne stanse på den strekningen du ser er fri", "på en rett veg får du kjøre fortere enn du rekker å stanse"),
]


def stopcalc(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110])
    react, brake = stop_dist(v)
    k = R.randrange(3)
    if k == 0:
        s = round(react)
        a = "Omtrent %d meter" % s
        w = ["Omtrent %d meter" % x for x in sorted({round(brake), round(react + brake), s * 2, max(3, s - 6), s + 5}) if x != s]
        R.shuffle(w)
        return item("Du kjører i %d km/t, og reaksjonstiden din er 1 sekund. Hvor mange meter kjører du før du begynner å bremse? (farten ÷ 3,6)" % v, a, w[:3],
                    "%d ÷ 3,6 ≈ %d meter per sekund, altså omtrent %d meter på 1 sekund." % (v, round(react), s))
    if k == 1:
        s = round(brake)
        a = "Omtrent %d meter" % s
        w = ["Omtrent %d meter" % x for x in sorted({round(react), round(react + brake), s * 2, max(4, s // 2), s * 3}) if x != s]
        R.shuffle(w)
        return item("Du kjører i %d km/t på tørr veg. Hvor lang er bremselengden omtrent? Regn med (farten ÷ 10)² ÷ 2." % v, a, w[:3],
                    "(%d ÷ 10)² ÷ 2 = %d² ÷ 2 ≈ %d meter." % (v, v // 10, s))
    s = round(react + brake)
    a = "Omtrent %d meter" % s
    w = ["Omtrent %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 15, max(5, s - 10)}) if x != s]
    R.shuffle(w)
    return item("Du kjører i %d km/t. Hvor lang er stopplengden omtrent med 1 sekunds reaksjonstid (farten ÷ 3,6) og bremselengden (farten ÷ 10)² ÷ 2?" % v, a, w[:3],
                "Reaksjonslengde %d m + bremselengde %d m = omtrent %d m." % (round(react), round(brake), s))


def gap(R, lv):
    v = R.choice([50, 60, 72, 80, 90, 100, 108])
    sec = R.choice([3, 4, 6])
    d = round(v / 3.6 * sec)
    a = "Omtrent %d meter" % d
    w = ["Omtrent %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (sec + 1)), max(5, d // 2)}) if x != d]
    R.shuffle(w)
    cond = {3: "på tørr veg og holder tre sekunder", 4: "i regn og holder fire sekunder", 6: "på snødekt veg og holder seks sekunder"}[sec]
    return item("Du kjører i %d km/t %s. Hvor mange meter er det omtrent?" % (v, cond), a, w[:3],
                "%d km/t er omtrent %d meter per sekund (%d ÷ 3,6). Ganger %d blir det omtrent %d meter." % (v, round(v / 3.6), v, sec, d))


TRAIL = [("en personbil uten tilhenger", "en motorvei skiltet 110", "110 km/t"), ("en personbil med tilhenger med brems", "en motorvei skiltet 110", "80 km/t"),
         ("en personbil med tilhenger uten brems", "en motorvei skiltet 110", "60 km/t"), ("en personbil med tilhenger med brems", "en veg utenfor tettbygd strøk uten skilt", "80 km/t"),
         ("en personbil uten tilhenger", "en veg utenfor tettbygd strøk uten skilt", "80 km/t"), ("en personbil med tilhenger med brems", "en gate i tettbygd strøk uten skilt", "50 km/t"),
         ("en personbil uten tilhenger", "en veg skiltet 90", "90 km/t"), ("en personbil med tilhenger uten brems", "en veg skiltet 90", "60 km/t"),
         ("en personbil med tilhenger med brems", "en veg skiltet 100", "80 km/t")]


def trailer(R, lv):
    who, road, a = R.choice(TRAIL)
    w = near(R, [x for x in ["50 km/t", "60 km/t", "80 km/t", "90 km/t", "100 km/t", "110 km/t"] if x != a], a)
    return item("Du kjører %s på %s. Hva er den høyeste tillatte farten?" % (who, road), a, w,
                "Med tilhenger med brems gjelder høyst 80 km/t og uten brems høyst 60 km/t, men aldri mer enn vegens grense. Her gjelder %s." % a)


WEATHER = [("Det regner kraftig, og vegen har store vanndammer.", "Senke farten og holde lengre avstand"),
           ("Du kjører i tett tåke og ser mindre enn 100 meter.", "Senke farten, bruke nærlys og eventuelt tåkebaklys og holde lengre avstand"),
           ("Bilen begynner plutselig å gli på en vanndam.", "Slippe gassen, holde rattet rett og ikke bråbremse"),
           ("Det har vært kuldegrader, og på brua kan det være glatt.", "Senke farten før brua og unngå brå bremsing"),
           ("Du blendes av lav sol.", "Senke farten og slå ned solskjermen"),
           ("Det blåser kraftig sidevind på en bru.", "Senke farten og holde godt i rattet")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Gi gass for å komme fort forbi", "Slå på fjernlyset", "Kjøre nærmere bilen foran"], a)
    return item("%s Hva gjør du?" % sit, a, w, "Tilpass alltid farten og avstanden til vær, føre og sikt.")


def ratio(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([1.5, 2, 3])
    v2 = int(v1 * f)
    b1 = R.choice([8, 10, 12, 15, 18, 20])
    b2 = round(b1 * f * f)
    a = "Omtrent %d meter" % b2
    w = ["Omtrent %d meter" % x for x in sorted({round(b1 * f), b1 + (v2 - v1), round(b1 * f * f * f), b2 // 2 + 1, b1 * 2}) if x != b2]
    R.shuffle(w)
    return item("I %d km/t er bremselengden din %d meter. Hvor lang er den omtrent i %d km/t på samme veg?" % (v1, b1, v2), a, w[:3],
                "Bremselengden øker med kvadratet av farten: %s ganger så fort gir %s ganger så lang bremselengde. %d × %s ≈ %d meter."
                % (dec(f), dec(f * f), b1, dec(f * f), b2))


def slow_react(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1.5, 2, 2.5])
    why = {1: "Du er uthvilt og oppmerksom", 1.5: "Du er trøtt etter en lang dag", 2: "Du kikker raskt på mobilen", 2.5: "Du har drukket alkohol"}[t]
    d = round(v / 3.6 * t)
    a = "Omtrent %d meter" % d
    w = ["Omtrent %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (t + 1)), max(4, d - 10), d + 7}) if x != d]
    R.shuffle(w)
    return item("%s. Reaksjonstiden din er %s sekund%s. Du kjører i %d km/t. Hvor langt kjører du før du begynner å bremse?" % (why, dec(t), "" if t == 1 else "er", v), a, w[:3],
                "%d ÷ 3,6 = %d meter per sekund. Ganger %s blir det omtrent %d meter." % (v, round(v / 3.6), dec(t), d))


def follow_secs(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 2, 3, 4])
    d = round(v / 3.6 * t)
    lab = lambda x: "%d sekund%s, altså %s" % (x, "" if x == 1 else "er", "nok på tørr veg" if x >= 3 else "for lite")
    a = lab(t)
    w = [lab(x) for x in (1, 2, 3, 4) if x != t]
    R.shuffle(w)
    return item("Du kjører i %d km/t på tørr veg og holder %d meters avstand til bilen foran. Hvor mange sekunder er det?" % (v, d), a, w[:3],
                "%d km/t er %d meter per sekund. %d ÷ %d = %d sekund%s. Du trenger minst omtrent tre sekunder." % (v, round(v / 3.6), d, round(v / 3.6), t, "" if t == 1 else "er"))


# ================================================================ forbikjøring og motorvei
O_QA = [
    ("På hvilken side kjører du forbi?", "Venstre", ["Høyre", "Der det er mest plass", "På begge sider"],
     "Du kjører som regel forbi på venstre side. På høyre side får du kjøre forbi bare i noen tilfeller."),
    ("Når får du kjøre forbi på høyre side?", "Når kjøretøyet foran svinger til venstre og har plassert seg til venstre",
     ["Når kjøretøyet foran kjører for sakte", "Alltid på motorvei", "Når du har det travelt"],
     "Til høyre får du kjøre forbi et kjøretøy som svinger til venstre. På en veg med flere felt i samme retning får du også passere til høyre når trafikken går i kø."),
    ("Hvor er det forbudt å kjøre forbi?", "Rett før og i et gangfelt uten lys og rett før og på en planovergang",
     ["På en rett veg", "På motorvei", "Utenfor tettbygd strøk"],
     "Forbikjøring er forbudt rett før og i gangfelt uten lys, rett før og på planoverganger og der sikten er dårlig, for eksempel før en bakketopp."),
    ("Hva gjør du når noen kjører forbi deg?", "Holder til høyre og øker ikke farten", ["Øker farten", "Kjører ut til venstre", "Bråbremser"],
     "Den som blir kjørt forbi, skal ikke øke farten og skal holde til høyre, slik at den som kjører forbi kan komme trygt tilbake."),
    ("Hvilket kjørefelt bruker du vanligvis på motorveien?", "Det høyre", ["Det venstre", "Det midterste", "Vegskulderen"],
     "Kjør i det høyre feltet. De andre feltene brukes til forbikjøring."),
    ("Hvem har forkjørsrett når du kjører inn på motorveien fra påkjøringsrampen?", "Trafikken på motorveien", ["Du, fordi du kommer fra høyre", "Den som kjører fortest", "Den som kommer først"],
     "Fra påkjøringsrampen tilpasser du farten i akselerasjonsfeltet og kjører inn i en luke. Trafikken på motorveien skal du ikke tvinge til å bremse."),
    ("Hvordan kjører du når to felt blir til ett og trafikken går sakte?", "Kjører fram til slutten av feltet og fletter inn annenhver bil",
     ["Skifter felt så tidlig som mulig", "Slipper ikke inn noen", "Stanser og venter til feltet er tomt"],
     "Når et felt tar slutt og trafikken går sakte, bruker alle begge feltene fram til sammenslåingen og fletter så inn annenhver, etter glidelåsprinsippet."),
    ("Når får du stanse på vegskulderen på motorveien?", "Bare ved motorstopp eller i en nødsituasjon", ["For å stille inn navigasjonen", "For å hvile en stund", "For å ta en telefon"],
     "På motorvei får du bare stanse i nødsituasjoner. Ved motorstopp skal du om mulig gå bak autovernet og ringe etter hjelp."),
    ("Hva gjør du hvis du kjører forbi avkjøringen på motorveien?", "Kjører videre til neste avkjøring", ["Rygger tilbake", "Snur i midtdeleren", "Stanser på vegskulderen"],
     "På motorvei får du ikke snu, rygge eller stanse. Ta neste avkjøring."),
    ("Hvor senker du farten når du skal kjøre av motorveien?", "I retardasjonsfeltet", ["Allerede i venstre felt", "Midt på motorveien før avkjøringen", "Etter avkjøringen i krysset"],
     "Skift til retardasjonsfeltet i god tid og senk farten der, ikke på selve motorveien."),
    ("Hvorfor skal du være forsiktig ved siden av en lastebil som svinger til høyre?", "Sjåføren ser deg kanskje ikke i blindsonen",
     ["Lastebilen har alltid forkjørsrett", "Lastebiler får ikke svinge", "Der får du parkere"],
     "Til høyre for en lastebil er det en stor blindsone. Bli stående bak lastebilen når den skal svinge til høyre."),
]
O_TF = [
    "du kjører som regel forbi på [venstre|høyre|begge|den] side",
    "på høyre side får du kjøre forbi et kjøretøy som [svinger til venstre|kjører for sakte|er en lastebil|kjører på vegskulderen]",
    "forbikjøring er forbudt rett før og i et [gangfelt uten lys|rett vegstykke|motorveistykke|parkeringsområde]",
    "den som blir kjørt forbi, får ikke [øke farten|holde til høyre|holde farten|se i speilet]",
    "på motorveien kjører du vanligvis i det [høyre|venstre|midterste|ytterste venstre] feltet",
    "fra påkjøringsrampen tilpasser du farten i [akselerasjonsfeltet|retardasjonsfeltet|vegskulderen|midtdeleren]",
    "når et felt tar slutt i sakte trafikk, fletter dere inn [annenhver bil ved slutten|så tidlig som mulig|bare etter å ha stanset|aldri]",
    "på motorveiens vegskulder får du bare stanse i [nødsituasjoner|tretthet|telefonsamtaler|kø]",
    "på motorvei får du [ikke snu|snu hvis det er rolig|snu i midtdeleren|rygge til avkjøringen]",
    "du senker farten for å kjøre av motorveien i [retardasjonsfeltet|venstre felt|akselerasjonsfeltet|midtdeleren]",
    ("ved motorstopp på motorveien skal du om mulig gå bak autovernet", "ved motorstopp på motorveien skal du alltid bli sittende i bilen"),
    ("før en bakketopp der du ikke ser møtende trafikk, er forbikjøring forbudt", "før en bakketopp får du kjøre forbi hvis du kjører fort nok"),
]
OV = [("Foran deg svinger en bil til venstre og har plassert seg til venstre.", "Du får passere bilen på høyre side hvis det kan skje trygt"),
      ("Foran deg kjører en traktor rett før et gangfelt der folk står.", "Ikke kjøre forbi, men bli liggende bak traktoren"),
      ("Foran deg kjører en lastebil rett før en planovergang.", "Ikke kjøre forbi, fordi forbikjøring er forbudt rett før en planovergang"),
      ("Du vil kjøre forbi en syklist på en smal veg, og det kommer møtende trafikk.", "Bli liggende bak syklisten til du kan kjøre forbi trygt"),
      ("En motorsyklist kjører forbi deg.", "Holde til høyre og ikke øke farten"),
      ("Du nærmer deg en bakketopp bak en bil som kjører sakte.", "Vente med forbikjøringen til du ser at vegen er fri"),
      ("På motorveien står venstre felt i kø, mens høyre felt der du kjører, beveger seg.", "Du får passere på høyre side fordi trafikken går i kø")]


def overtake(R, lv):
    sit, a = R.choice(OV)
    w = pick3(R, [x[1] for x in OV] + ["Kjøre fort forbi og bruke lydhornet", "Kjøre forbi på vegskulderen til høyre"], a)
    return item("%s Hva er riktig?" % sit, a, w, "Du kjører forbi på venstre side og bare når det kan skje trygt. Rett før gangfelt, planoverganger og bakketopper er forbikjøring forbudt.")


MERGE = [("Du kjører i akselerasjonsfeltet, og det høyre feltet på motorveien er tett.", "Tilpasse farten og kjøre inn i en luke uten å tvinge andre til å bremse"),
         ("Du kjører i høyre felt på motorveien og ser en bil i akselerasjonsfeltet.", "Om mulig gi plass ved å slippe gassen eller skifte felt hvis det er trygt"),
         ("To felt blir til ett, og trafikken står nesten stille.", "Kjøre fram til slutten av feltet ditt og flette inn annenhver"),
         ("Du skal kjøre av motorveien.", "Skifte til retardasjonsfeltet i god tid og senke farten der"),
         ("Bilen får motorstopp på motorveien.", "Om mulig kjøre ut på vegskulderen, slå på nødblinklyset og vente bak autovernet")]


def merge(R, lv):
    sit, a = R.choice(MERGE)
    w = pick3(R, [x[1] for x in MERGE] + ["Stanse i akselerasjonsfeltet og vente", "Bremse kraftig på motorveien"], a)
    return item("%s Hva gjør du?" % sit, a, w, "Den som kjører inn på motorveien, tilpasser seg trafikken der. Ved sammenslåing i kø fletter alle inn ved slutten.")


PLACES = [("rett før et gangfelt uten lys", False), ("på en planovergang", False), ("før en bakketopp der du ikke ser møtende trafikk", False),
          ("i en krapp sving med dårlig sikt", False), ("der det er sperrelinje på din side", False), ("ved skiltet forbikjøring forbudt, når du vil kjøre forbi en personbil", False),
          ("på en rett veg med god sikt og vanlig midtlinje", True), ("på en motorvei i venstre felt", True), ("ved skiltet forbikjøring forbudt, når du vil kjøre forbi en syklist", True),
          ("på en lang rettstrekning uten møtende trafikk", True)]


def where_pass(R, lv):
    where, ok = R.choice(PLACES)
    who = R.choice(["en traktor som kjører sakte", "en personbil som kjører 50 km/t", "en lastebil", "en syklist", "en varebil"])
    if "syklist" in where:
        who = "en syklist"
    if "personbil" in where:
        who = "en personbil"
    a = "Ja, hvis det kan skje trygt" if ok else "Nei, der er forbikjøring forbudt"
    w = [x for x in ["Ja, hvis det kan skje trygt", "Nei, der er forbikjøring forbudt", "Bare hvis du bruker lydhornet først", "Ja, hvis du kjører fort nok"] if x != a]
    return item("Foran deg kjører %s. Får du kjøre forbi %s?" % (who, where), a, w,
                "Forbikjøring er forbudt rett før og i gangfelt uten lys, på planoverganger, der sikten er dårlig og over en sperrelinje. "
                "Forbikjøringsforbudet etter skilt gjelder ikke syklister.")


def pass_time(R, lv):
    mine = R.choice([80, 90, 100])
    slow = R.choice([50, 60, 70])
    extra = R.choice([30, 40, 50, 60])
    rel = (mine - slow) / 3.6
    t = extra / rel
    if t < 3:
        return None
    a = "Omtrent %d sekunder" % round(t)
    w = ["Omtrent %d sekunder" % x for x in sorted({max(2, round(extra / (mine / 3.6))), round(t) * 2, max(2, round(t) - 3), round(t) + 4, round(t) + 2}) if x != round(t)]
    R.shuffle(w)
    return item("Du kjører forbi en lastebil som kjører %d km/t. Du kjører i %d km/t og må komme %d meter lenger enn lastebilen. Hvor lang tid tar forbikjøringen omtrent?"
                % (slow, mine, extra), a, w[:3],
                "Du kjører %d km/t fortere, altså %d ÷ 3,6 ≈ %s meter per sekund. %d ÷ %s ≈ %d sekunder. En forbikjøring tar lengre tid enn mange tror."
                % (mine - slow, mine - slow, dec(round(rel, 1)), extra, dec(round(rel, 1)), round(t)))


def pass_dist(R, lv):
    mine = R.choice([80, 90, 100])
    t = R.choice([8, 10, 12, 15])
    onc = R.choice([70, 80, 90])
    d = round((mine + onc) / 3.6 * t)
    f = lambda x: "Omtrent %s meter" % num(x)
    a = f(d)
    w = [f(x) for x in sorted({round(mine / 3.6 * t), round(onc / 3.6 * t), d * 2, round(d / 2), d + 150}) if x != d]
    R.shuffle(w)
    return item("En forbikjøring tar %d sekunder. Du kjører i %d km/t, og en møtende bil kjører i %d km/t. Hvor langt unna må den møtende bilen minst være når du begynner forbikjøringen?"
                % (t, mine, onc), a, w[:3],
                "Dere nærmer dere hverandre med %d + %d = %d km/t, altså omtrent %d meter per sekund. På %d sekunder blir det omtrent %s meter."
                % (mine, onc, mine + onc, round((mine + onc) / 3.6), t, num(d)))


# ================================================================ stans og parkering
P_QA = [
    ("Hvor nær et vegkryss får du stanse eller parkere?", "Ikke nærmere enn 5 meter fra nærmeste kant av den kryssende kjørebanen", ["2 meter", "10 meter", "20 meter"],
     "Du får ikke stanse eller parkere i et vegkryss eller nærmere enn 5 meter fra nærmeste kant av den kryssende kjørebanen."),
    ("Hvor nær før et gangfelt får du stanse eller parkere?", "Ikke nærmere enn 5 meter", ["2 meter", "10 meter", "20 meter"],
     "Du får ikke stanse eller parkere i et gangfelt eller nærmere enn 5 meter foran det."),
    ("Får du parkere på fortauet?", "Nei, ikke hvis skilt ikke tillater det", ["Ja, hvis kjørebanen er fri", "Ja, høyst en time", "Ja, med nødblinklyset på"],
     "Du får ikke stanse eller parkere på fortau, gangveg eller sykkelveg, med mindre skilt viser at det er tillatt."),
    ("På hvilken side av en veg med toveis trafikk skal du parkere?", "På høyre side i kjøreretningen", ["På venstre side", "Midt i vegen", "Det spiller ingen rolle"],
     "Du skal stanse og parkere på høyre side i kjøreretningen. I enveiskjørt gate får du også bruke venstre side."),
    ("Får du parkere foran en innkjørsel til en eiendom?", "Nei", ["Ja, hvis du blir sittende i bilen", "Ja, et kvarter", "Ja, med nødblinklyset på"],
     "Foran en inn- eller utkjørsel får du ikke parkere, fordi du stenger andre inne."),
    ("Får du stanse i et gangfelt for å slippe av noen?", "Nei", ["Ja, hvis det går fort", "Ja, om natta", "Ja, hvis ingen går over"],
     "I et gangfelt får du ikke stanse, ikke engang en kort stund."),
    ("Får du parkere i et sykkelfelt?", "Nei", ["Ja, hvis du blir sittende i bilen", "Ja, for å laste", "Ja, med nødblinklyset på"],
     "I et sykkelfelt og på en sykkelveg får du ikke stanse eller parkere."),
    ("Under skiltet står tallene (8–14). Når gjelder tiden i parentes?", "På lørdager",
     ["På søn- og helligdager", "På hverdager", "Bare om sommeren"],
     "Tall uten parentes gjelder hverdager unntatt lørdager, tall i parentes gjelder lørdager og røde tall gjelder søn- og helligdager."),
    ("Hva betyr røde tall på et underskilt?", "Tiden gjelder søn- og helligdager", ["Tiden gjelder hverdager", "Tiden gjelder lørdager", "Forbudet gjelder alltid"],
     "Røde tall på underskiltet gjelder søn- og helligdager."),
    ("Får du parkere i en tunnel?", "Nei, i tunneler får du ikke stanse eller parkere", ["Ja, med nødblinklyset på", "Ja, om natta", "Ja, i høyst ti minutter"],
     "I tunneler får du ikke stanse eller parkere unntatt i nødsfall. Bruk de oppmerkede nødlommene."),
    ("Hva skal du gjøre når du parkerer i en bratt nedoverbakke?", "Sette på parkeringsbremsen og vri hjulene mot fortauskanten",
     ["Bare la bilen stå i fri", "Vri hjulene ut mot vegen", "La motoren gå"],
     "I en bakke setter du på parkeringsbremsen, lar bilen stå i gir eller P og vrir hjulene slik at bilen ikke kan trille ut i vegen."),
    ("Hvordan bruker du en parkeringsskive?", "Du stiller den på nærmeste påfølgende halvtime eller hele time etter at du parkerte",
     ["Du stiller den på klokkeslettet da du må kjøre", "Du stiller den på tidspunktet du kom hjemmefra", "Du trenger den ikke i en tidsbegrenset sone"],
     "Der parkeringsskive kreves, stiller du den på nærmeste påfølgende halvtime eller hele time etter at du parkerte."),
]
P_TF = [
    "du får ikke stanse eller parkere nærmere enn [5|2|10|20] meter fra nærmeste kant av en kryssende kjørebane",
    "du får ikke stanse eller parkere nærmere enn 5 meter foran et [gangfelt|parkeringsområde|vegskilt|tre]",
    "på en veg med toveis trafikk parkerer du på [høyre|venstre|valgfri|midterste] side i kjøreretningen",
    "i et gangfelt får du [ikke stanse|stanse kort|parkere om natta|parkere med nødblinklyset på]",
    "på fortauet får du [ikke parkere hvis skilt ikke tillater det|parkere en time|parkere med nødblinklyset på|parkere om natta]",
    "røde tall på et underskilt gjelder [søn- og helligdager|hverdager|lørdager|hele året]",
    "tall i parentes på et underskilt gjelder [lørdager|søn- og helligdager|hverdager|bare sommeren]",
    "foran en innkjørsel til en eiendom får du [ikke parkere|parkere et kvarter|parkere hvis du blir sittende|alltid parkere]",
    "i en tunnel får du [ikke parkere|parkere med nødblinklyset på|parkere om natta|parkere i ti minutter]",
    ("i et sykkelfelt får du ikke stanse", "i et sykkelfelt får du parkere hvis du blir sittende i bilen"),
    ("i en enveiskjørt gate får du parkere på venstre side", "i en enveiskjørt gate får du aldri parkere på venstre side"),
]
DAYS = [("en tirsdag", "hverdag"), ("en torsdag", "hverdag"), ("en mandag", "hverdag"), ("en fredag", "hverdag"),
        ("en lørdag", "lørdag"), ("en søndag", "helligdag"), ("første juledag", "helligdag"), ("17. mai", "helligdag")]


def plate(R, lv):
    d, kind = R.choice(DAYS)
    a1, a2 = R.choice([(8, 18), (9, 17), (7, 19), (8, 16)])
    b1, b2 = R.choice([(9, 13), (8, 14), (10, 15)])
    c1, c2 = R.choice([(10, 14), (11, 15), (12, 16)])
    h = R.randrange(6, 22)
    rule = {"hverdag": (a1, a2), "lørdag": (b1, b2), "helligdag": (c1, c2)}[kind]
    if h in rule:
        return None
    inside = rule[0] <= h < rule[1]
    a = "Ja, forbudet gjelder nå" if inside else "Nei, forbudet gjelder ikke nå"
    w = ["Ja, forbudet gjelder nå", "Nei, forbudet gjelder ikke nå", "Det kommer an på om du har nødblinklyset på", "Bare hvis du parkerer lenger enn en time"]
    w = [x for x in w if x != a]
    txt = "svart <b>%d–%d</b>, svart i parentes <b>(%d–%d)</b> og rødt <b>%d–%d</b>" % (a1, a2, b1, b2, c1, c2)
    return item(S.one("parkering-forbudt") + "Under skiltet «parkering forbudt» står tidene %s. Det er %s klokka %d.00. Gjelder forbudet?" % (txt, d, h), a, w,
                "Svarte tall gjelder hverdager, svarte tall i parentes lørdager og røde tall søn- og helligdager. "
                "%s gjelder tiden %d–%d, og klokka %d er %s den tiden." % (cap(d), rule[0], rule[1], h, "innenfor" if inside else "utenfor"))


def ptime(R, lv):
    hrs = R.choice([1, 2, 3, 4])
    h = R.randrange(7, 17)
    m = R.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    end_h, end_m = h + hrs, m
    a = "Klokka %d.%02d" % (end_h, end_m)
    w = ["Klokka %d.%02d" % x for x in {(end_h - 1, end_m), (end_h + 1, end_m), (end_h, (m + 30) % 60), (h + 2 * hrs if hrs < 4 else h + 1, m)} if x != (end_h, end_m)]
    w = sorted(w)
    R.shuffle(w)
    return item(S.one("parkering") + "Under parkeringsskiltet står «%d t». Du parkerer klokka %d.%02d. Når må du seinest flytte bilen?" % (hrs, h, m), a, w[:3],
                "Med «%d t» får du stå i høyst %d time%s: %d.%02d + %d t = %d.%02d." % (hrs, hrs, "" if hrs == 1 else "r", h, m, hrs, end_h, end_m))


SPOT = [("2 meter foran et gangfelt", "Nei, nærmere enn 5 meter foran et gangfelt får du ikke stanse"),
        ("3 meter fra en kryssende kjørebane", "Nei, nærmere enn 5 meter fra en kryssende kjørebane får du ikke stanse"),
        ("15 meter foran et gangfelt", "Ja, hvis ingen skilt forbyr det"),
        ("der det er parkering forbudt, for å slippe av en passasjer", "Ja, det er å stanse, og det er tillatt"),
        ("der det er stans forbudt, for å slippe av en passasjer", "Nei, der får du ikke stanse"),
        ("på fortauet med to hjul", "Nei, du får ikke parkere på fortauet hvis skilt ikke tillater det"),
        ("på venstre side av en gate med toveis trafikk", "Nei, du skal stanse og parkere på høyre side"),
        ("på venstre side av en enveiskjørt gate", "Ja, hvis ingen skilt forbyr det"),
        ("foran en garasjeinnkjørsel", "Nei, foran en inn- eller utkjørsel får du ikke parkere"),
        ("25 meter fra en kryssende kjørebane", "Ja, hvis ingen skilt forbyr det"),
        ("inne i en tunnel for å ta et bilde", "Nei, i en tunnel får du ikke stanse")]


def spot(R, lv):
    where, a = R.choice(SPOT)
    w = pick3(R, [x[1] for x in SPOT if x[1].split(",")[0] != a.split(",")[0]] + ["Ja, med nødblinklyset på", "Ja, hvis det går fort"], a)
    return item("Du vil stanse bilen %s. Får du det?" % where, a, w,
                "Du får ikke stanse eller parkere i eller nærmere enn 5 meter foran et gangfelt, nærmere enn 5 meter fra en kryssende kjørebane, på fortau, "
                "i sykkelfelt og i tunneler. Parker på høyre side, unntatt i enveiskjørte gater.")


UNITS = [
    U("vikeplikt-og-kryss", 5, "Vikeplikt: høyreregelen, utkjøring, sving og gangfelt", "Vikeplikt og kryss",
      "Teoriprøven klasse B: høyreregelen, vikeplikt ved utkjøring, venstresving, gangfelt, sykkelkryssing, buss, trikk og utrykningskjøretøy. 1000 spørsmål med svar.",
      "Uten skilt: trafikk fra høyre kjører først", "Høyreregelen og vikeplikt ved utkjøring, hvem som kjører først når du svinger, gående og syklister og utrykningskjøretøy.",
      "Vikeplikt i kryss, ved utkjøring, ved gangfelt og sykkelkryssing",
      ["I et kryss uten skilt gjelder <b>høyreregelen</b>: vik for alle kjøretøy fra høyre, også syklister.",
       "Den som kjører ut fra en parkeringsplass, en gårdsplass, en bensinstasjon eller en gang- og sykkelveg, har <b>vikeplikt</b>.",
       "Den som <b>svinger</b>, viker for møtende som kjører rett fram og for gående og syklister som krysser vegen."],
      [("Du skal svinge til venstre. En møtende syklist kjører rett fram. Hvem kjører først?", ["Den som svinger til venstre, viker for møtende som kjører rett fram"], "Syklisten")],
      ["Glemme at syklister fra høyre også har forkjørsrett.", "Tro at du har forkjørsrett når du kjører ut fra en parkeringsplass.", "Kjøre forbi en bil som har stanset foran et gangfelt."],
      [("Gjelder høyreregelen også på parkeringsplasser?", "Nei. Når du kjører ut fra en parkeringsplass, har du vikeplikt for trafikken på vegen."),
       ("Hva gjør jeg når et utrykningskjøretøy kommer?", "Gi fri veg på en trygg måte, for eksempel ved å kjøre til siden og senke farten.")],
      dict(qa=V_QA, tf=V_TF, topic="vikeplikt"),
      [(18, ctx(xing, GEN)), (12, ctx(exits, GEN)), (14, ctx(turning, GEN)), (22, ctx(pair_xing, GEN)), (14, ctx(peds, WX))]),
    U("fart-og-avstand", 6, "Fart og avstand: tre sekunder, stopplengde, tilhenger og vær", "Fart og avstand",
      "Teoriprøven klasse B: tresekundersregelen, reaksjonslengde, bremselengde og stopplengde, fart med tilhenger, vannplaning og føre. 1000 spørsmål med svar.",
      "Dobbel fart gir fire ganger bremselengden", "Regn ut stopplengde og avstand, hvor fort du får kjøre med tilhenger, og hvordan vær og tretthet virker inn.",
      "Fartstilpasning, avstand og stopplengde",
      ["Hold minst <b>tre sekunders</b> avstand på tørr veg, mer i regn og på snø og is.",
       "<b>Stopplengden</b> er reaksjonslengden pluss bremselengden. Bremselengden øker med kvadratet av farten.",
       "Med <b>tilhenger</b> med brems får du kjøre høyst 80 km/t, uten brems 60 km/t. Tilpass alltid farten til føre og sikt."],
      [("Hvor lang er stopplengden i 80 km/t?", ["Reaksjonslengde: 80 ÷ 3,6 ≈ 22 m", "Bremselengde: (80 ÷ 10)² ÷ 2 = 32 m"], "Omtrent 54 meter")],
      ["Tro at bremselengden bare blir dobbelt så lang ved dobbel fart.", "Holde samme avstand i regn som på tørr veg.", "Kjøre 100 km/t med tilhenger fordi vegen har den grensen."],
      [("Hvorfor tre sekunder?", "Det gir tid til å oppdage faren, reagere og bremse. På våt eller glatt veg trenger du enda mer."),
       ("Hvor fort får jeg kjøre med tilhenger?", "Høyst 80 km/t med tilhenger med brems og 60 km/t uten brems, men aldri fortere enn vegens grense.")],
      dict(qa=H_QA, tf=H_TF, topic="fart og avstand"),
      [(22, ctx(stopcalc, GEN)), (14, ctx(gap, GEN)), (12, ctx(trailer, GEN)), (10, ctx(weather, GEN)), (12, ctx(ratio, GEN)), (12, ctx(slow_react, GEN)),
       (12, ctx(follow_secs, GEN))]),
    U("forbikjoring-og-motorvei", 7, "Forbikjøring, fletting og kjøring på motorvei", "Forbikjøring og motorvei",
      "Teoriprøven klasse B: forbikjøring på venstre og høyre side, hvor forbikjøring er forbudt, påkjøring og avkjøring, fletting, vegskulderen og motorstopp på motorvei. 1000 spørsmål.",
      "Kjør forbi til venstre, kjør i høyre felt", "Når du får kjøre forbi på høyre side, hvor det er forbudt, hvordan du kjører inn på motorveien og hvordan fletting virker.",
      "Forbikjøring, feltskifte, fletting og kjøring på motorvei",
      ["Du kjører forbi på <b>venstre</b> side. På høyre side får du passere et kjøretøy som svinger til venstre.",
       "Forbikjøring er forbudt rett før <b>gangfelt</b>, <b>planoverganger</b> og der sikten er dårlig.",
       "På <b>motorveien</b> kjører du i høyre felt. Fra påkjøringsrampen tilpasser du farten, og når et felt tar slutt i kø, <b>fletter</b> dere inn annenhver."],
      [("Du kjører forbi en lastebil i 60 km/t med 80 km/t og må komme 40 meter lenger. Hvor lang tid tar det?", ["Forskjell 20 km/t ≈ 5,6 m/s", "40 ÷ 5,6 ≈ 7 sekunder"], "Omtrent 7 sekunder")],
      ["Øke farten når noen kjører forbi deg.", "Skifte felt lenge før sammenslåingen og ikke slippe inn andre.", "Snu eller rygge på motorveien etter en avkjøring du kjørte forbi."],
      [("Får jeg kjøre forbi på høyre side på motorveien?", "Bare når trafikken går i kø i flere felt. Ellers kjører du forbi på venstre side."),
       ("Hva gjør jeg ved motorstopp på motorveien?", "Kjør om mulig ut på vegskulderen, slå på nødblinklyset, ta på refleksvesten, sett ut varseltrekanten og vent bak autovernet.")],
      dict(qa=O_QA, tf=O_TF, topic="forbikjøring og motorvei"),
      [(20, ctx(overtake, GEN)), (16, ctx(merge, GEN)), (14, ctx(pass_time, GEN)), (12, ctx(pass_dist, GEN)), (14, ctx(where_pass, WX))]),
    U("stans-og-parkering", 8, "Stans og parkering: 5-metersregler, tunneler og tider på underskilt", "Stans og parkering",
      "Teoriprøven klasse B: hvor du får stanse og parkere, 5-metersreglene ved kryss og gangfelt, parkering på høyre side, tunneler og tidene på underskilt. 1000 spørsmål.",
      "5 meter fra kryss og gangfelt", "Forskjellen på å stanse og å parkere, parkering i bakke og hvordan du leser svarte, røde og tider i parentes.",
      "Regler om stans og parkering av kjøretøy",
      ["Du får ikke stanse eller parkere nærmere enn <b>5 meter</b> fra en kryssende kjørebane eller nærmere enn 5 meter foran et <b>gangfelt</b>.",
       "Du parkerer på <b>høyre</b> side i kjøreretningen, ikke på fortauet og ikke i tunneler.",
       "På underskilt gjelder <b>svarte</b> tall hverdager, tall i <b>parentes</b> lørdager og <b>røde</b> tall søn- og helligdager."],
      [("Underskiltet viser 8–18, (9–13) og røde 11–15. Det er lørdag klokka 14. Gjelder forbudet?", ["Lørdag: tallene i parentes, 9–13", "14 er etter 13"], "Nei")],
      ["Stanse noen meter foran et gangfelt for å slippe av noen.", "Parkere med to hjul på fortauet.", "Lese de røde tallene som om de gjaldt lørdager."],
      [("Får jeg stanse for å slippe av noen der det er parkering forbudt?", "Ja. Å stanse kort for å slippe av eller på passasjerer eller laste er tillatt. Ved stans forbudt får du ikke stanse i det hele tatt."),
       ("Hva skal jeg gjøre når jeg parkerer i en bakke?", "Sett på parkeringsbremsen, la bilen stå i gir eller P og vri hjulene slik at bilen ikke kan trille ut i vegen.")],
      dict(qa=P_QA, tf=P_TF, topic="stans og parkering"),
      [(22, ctx(plate, GEN)), (18, ctx(ptime, GEN)), (24, ctx(spot, GEN))]),
]
