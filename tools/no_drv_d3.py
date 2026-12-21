# -*- coding: utf-8 -*-
"""Teoriprøven klasse B, del 3: førerkort og prøvetid, alkohol, rus, mobil og tretthet, vinter, mørke og vilt,
bilen, barn og ulykker (drv.py no foreren-og-sikkerhet)."""
import drv
from no_drv_d1 import ctx, pick3, GEN, WX, stop_dist
from no_drv_d2 import num
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("no", *a, **k)


GEN2 = [g for g in GEN if "øvelseskjør" not in g] + ["Du kjører til en bursdagsfest.", "Du kjører hjem fra trening.", "Du kjører bestemoren din til butikken.",
                                                   "Du kjører foreldrenes bil.", "Du kjører til deltidsjobben din."]


def d(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "") if isinstance(x, float) else str(x)


# ================================================================ førerkort og prøvetid
K_QA = [
    ("Fra hvilken alder får du øvelseskjøre med personbil?", "16 år", ["15 år", "17 år", "18 år"],
     "Du får øvelseskjøre klasse B fra du fyller 16 år, når du har fullført trafikalt grunnkurs."),
    ("Fra hvilken alder kan du ta førerkort klasse B?", "18 år", ["17 år", "16 år", "20 år"],
     "Førerprøven for klasse B kan du ta tidligst når du har fylt 18 år."),
    ("Hvor gammel må en ledsager ved privat øvelseskjøring minst være?", "25 år", ["18 år", "21 år", "30 år"],
     "En ledsager må ha fylt 25 år og ha hatt førerrett for klasse B sammenhengende i minst fem år."),
    ("Hvor lenge må en ledsager ha hatt førerrett for klasse B?", "Sammenhengende i minst fem år", ["Minst ett år", "Minst tre år", "Minst ti år"],
     "Ledsageren må ha hatt førerrett for klassen sammenhengende i minst fem år."),
    ("Hvilket kurs må du ha fullført før du får øvelseskjøre?", "Trafikalt grunnkurs", ["Et førstehjelpskurs på to timer", "Sikkerhetskurs på bane", "Ingen kurs"],
     "Før du får øvelseskjøre, må du ha fullført trafikalt grunnkurs, som også har et eget førstehjelpskurs og et mørkekurs."),
    ("Hva lærer du på sikkerhetskurs på bane?", "Hvordan bilen oppfører seg på glatt føre og hvorfor du må tilpasse farten", ["Hvordan motoren er bygget", "Hvordan du parallellparkerer", "Hvordan du skifter dekk"],
     "Sikkerhetskurs på bane viser hvor lang bremselengden blir på glatt veg og hvor lett du mister kontrollen."),
    ("Hvor mange spørsmål har teoriprøven for klasse B?", "45", ["30", "60", "70"],
     "Teoriprøven for klasse B har 45 spørsmål."),
    ("Hvor mange feil kan du høyst ha og likevel bestå teoriprøven?", "7", ["3", "10", "15"],
     "Du kan ha høyst 7 feil av 45 spørsmål. Med 8 feil eller flere har du ikke bestått."),
    ("Hvor lenge varer prøvetiden etter at du har fått førerkort?", "To år", ["Ett år", "Fem år", "Seks måneder"],
     "De to første årene med førerkort er prøvetid."),
    ("Hva skjer hvis du mister førerretten i prøvetiden?", "Du må ta ny førerprøve før du får førerkort igjen",
     ["Du får bare en advarsel", "Du får bare en høyere bot", "Du må øvelseskjøre ett år ekstra"],
     "Blir førerretten inndratt i prøvetiden, må du ta ny førerprøve, både teori og praktisk prøve."),
    ("Hvor lenge er en bestått teoriprøve gyldig?", "I tre år", ["I to måneder", "I ett år", "Hele livet"],
     "Etter bestått teoriprøve har du tre år på deg til å bestå førerprøven."),
    ("Hvilken forsikring må en bil på vegen ha?", "Trafikkforsikring (ansvarsforsikring)", ["Kaskoforsikring", "Reiseforsikring", "Innboforsikring"],
     "Alle motorvogner i bruk må ha trafikkforsikring. Den dekker skader på personer og på andres eiendom."),
    ("Hvor mange prikker fører til at du mister førerretten?", "8 prikker i løpet av 3 år", ["4 prikker på ett år", "12 prikker på 5 år", "Det finnes ikke prikker"],
     "Får du 8 prikker eller mer i løpet av tre år, mister du førerretten i seks måneder. Prikkene slettes etter tre år."),
]
K_TF = [
    "øvelseskjøring med personbil får du gjøre fra du er [16|15|17|18] år",
    "førerkort klasse B kan du ta fra du er [18|17|16|20] år",
    "en ledsager må ha fylt [25|18|21|30] år",
    "en ledsager må ha hatt førerrett for klasse B sammenhengende i minst [fem|ett|to|ti] år",
    "før du får øvelseskjøre, må du ha fullført [trafikalt grunnkurs|sikkerhetskurs på bane|teoriprøven|førerprøven]",
    "teoriprøven for klasse B har [45|30|60|70] spørsmål",
    "på teoriprøven kan du ha høyst [7|3|10|15] feil",
    "prøvetiden etter førerkortet er [to|ett|fem|ti] år",
    "en bestått teoriprøve er gyldig i [tre|ett|to|fem] år",
    "en bil på vegen må ha [trafikkforsikring|kaskoforsikring|reiseforsikring|innboforsikring]",
    "med 8 prikker i løpet av tre år mister du førerretten i [seks måneder|ett år|to uker|fem år]",
    ("bilen skal ha L-skilt bak når du øvelseskjører", "bilen trenger ikke noe skilt når du øvelseskjører"),
    ("du skal ha med deg førerkortet når du kjører", "førerkortet trenger du aldri å ha med deg"),
]


def supervisor(R, lv):
    age = R.choice([20, 22, 23, 24, 25, 27, 30, 45, 62])
    yrs = R.choice([2, 3, 4, 5, 6, 8, 20])
    yrs = min(yrs, age - 18)
    cont = R.random() < 0.8
    ok = age >= 25 and yrs >= 5 and cont
    why = []
    if age < 25:
        why.append("ledsageren er under 25 år")
    if yrs < 5:
        why.append("ledsageren har hatt førerrett kortere enn fem år")
    if not cont:
        why.append("ledsageren har ikke hatt førerretten sammenhengende")
    a = "Ja, alle kravene er oppfylt" if ok else "Nei, fordi " + why[0]
    w = ["Ja, alle kravene er oppfylt", "Nei, fordi ledsageren er under 25 år", "Nei, fordi ledsageren har hatt førerrett kortere enn fem år",
         "Nei, fordi ledsageren har ikke hatt førerretten sammenhengende", "Nei, fordi ledsageren må være trafikklærer"]
    w = pick3(R, w, a)
    who = R.choice(["Tanten din", "Faren din", "Naboen din", "Storebroren din", "Moren din", "Farmoren din"])
    return item("%s er %d år og har hatt førerkort klasse B i %d år%s. Kan hun eller han være ledsageren din ved øvelseskjøring?"
                % (who, age, yrs, "" if cont else ", men mistet det en periode for tre år siden"), a, w,
                "En ledsager må ha fylt 25 år og ha hatt førerrett for klasse B sammenhengende i minst fem år.")


def score(R, lv):
    wrong = R.choice(list(range(0, 15)))
    ok = wrong <= 7
    a = "Ja, du kan ha høyst 7 feil" if ok else "Nei, du kan ha høyst 7 feil"
    w = ["Ja, du kan ha høyst 7 feil", "Nei, du kan ha høyst 7 feil", "Ja, du kan ha høyst 15 feil", "Nei, alle 45 må være riktige"]
    w = [x for x in w if x != a]
    return item("På teoriprøven har du %d riktige av 45 spørsmål. Har du bestått?" % (45 - wrong), a, w,
                "Grensen er høyst 7 feil, altså minst 38 riktige. Du har %d feil og har %s." % (wrong, "bestått" if ok else "ikke bestått ennå"))


MONTHS = ["januar", "februar", "mars", "april", "mai", "juni", "juli", "august", "september", "oktober", "november", "desember"]


def window(R, lv):
    got = R.choice([2020, 2021, 2022, 2023, 2024])
    gm = R.randrange(12)
    gap = R.choice([1, 2, 4, 5, 6])
    now = got + (gap if gap <= 2 else gap - 1)
    nm = R.randrange(12)
    months = (now - got) * 12 + (nm - gm)
    if months <= 0 or abs(months - 36) < 2:
        return None
    ok = months < 36
    a = "Ja, teoriprøven er gyldig i tre år" if ok else "Nei, det har gått mer enn tre år"
    w = ["Ja, teoriprøven er gyldig i tre år", "Nei, det har gått mer enn tre år", "Ja, teoriprøven gjelder hele livet", "Nei, førerprøven må tas samme uke"]
    w = [x for x in w if x != a]
    return item("Du besto teoriprøven i %s %d. Nå er det %s %d, og du skal ta førerprøven. Er teoriprøven fortsatt gyldig?"
                % (MONTHS[gm], got, MONTHS[nm], now), a, w,
                "En bestått teoriprøve er gyldig i tre år. Det har gått omtrent %d måneder. %s"
                % (months, "Det er innenfor tre år." if ok else "Da må du ta teoriprøven på nytt."))


def probation(R, lv):
    got = R.choice([2019, 2020, 2021, 2022, 2023, 2024, 2025])
    gm = R.randrange(12)
    now = got + R.choice([0, 1, 2, 3, 4])
    nm = R.randrange(12)
    months = (now - got) * 12 + (nm - gm)
    if months < 0 or abs(months - 24) < 1:
        return None
    within = months < 24
    a = "Ja, prøvetiden varer i to år" if within else "Nei, prøvetiden er slutt etter to år"
    w = ["Ja, prøvetiden varer i to år", "Nei, prøvetiden er slutt etter to år", "Ja, prøvetiden varer i fem år", "Nei, det finnes ingen prøvetid for bil"]
    w = [x for x in w if x != a]
    return item("Du fikk førerkort klasse B i %s %d. Nå er det %s %d. Har du fortsatt prøvetid?" % (MONTHS[gm], got, MONTHS[nm], now), a, w,
                "Prøvetiden er to år fra du fikk førerkortet. Det har gått omtrent %d måneder." % months)


def points(R, lv):
    pts = [R.choice([2, 3, 3, 4]) for _ in range(R.choice([2, 3]))]
    tot = sum(pts)
    lost = tot >= 8
    a = "Ja, med %d prikker mister du førerretten i seks måneder" % tot if lost else "Nei, du har %d prikker, og grensen er 8 på tre år" % tot
    w = ["Ja, med %d prikker mister du førerretten i seks måneder" % tot, "Nei, du har %d prikker, og grensen er 8 på tre år" % tot,
         "Ja, med %d prikker mister du førerretten i fem år" % tot, "Nei, prikker gjelder bare i prøvetiden"]
    w = [x for x in w if x != a]
    txt = " og ".join("%d prikker" % p for p in pts)
    return item("I løpet av to år har du fått %s for ulike overtredelser. Mister du førerretten?" % txt, a, w,
                "%s = %d prikker. Med 8 prikker eller mer i løpet av tre år mister du førerretten i seks måneder." % (" + ".join(str(p) for p in pts), tot))


INSP = [(2, "Nei, første EU-kontroll skal skje senest fire år etter at bilen ble registrert første gang"),
        (3, "Nei, første EU-kontroll skal skje senest fire år etter at bilen ble registrert første gang"),
        (4, "Ja, første EU-kontroll skal skje senest fire år etter at bilen ble registrert første gang")]


def inspection(R, lv):
    yrs, a = R.choice(INSP)
    if R.random() < 0.5:
        w = [x for x in ["Ja, første EU-kontroll skal skje senest fire år etter at bilen ble registrert første gang",
                         "Nei, første EU-kontroll skal skje senest fire år etter at bilen ble registrert første gang",
                         "Ja, en ny bil skal kontrolleres hvert år", "Nei, en ny bil skal aldri kontrolleres"] if x != a]
        return item("Bilen din ble registrert første gang for %d år siden og har aldri vært på EU-kontroll. Er det tid for den første kontrollen nå?" % yrs, a, w,
                    "En ny personbil skal på EU-kontroll senest fire år etter første registrering og deretter minst hvert andre år.")
    k = R.randrange(2)
    q = ["Når skal en ny personbil på EU-kontroll første gang?", "Hvor ofte skal en personbil på EU-kontroll etter den første kontrollen?"][k]
    a = ["Senest fire år etter første registrering", "Minst hvert andre år"][k]
    w = [x for x in ["Senest fire år etter første registrering", "Minst hvert andre år", "Hvert år fra første dag", "Hvert femte år", "Bare når den skal selges"] if x != a]
    R.shuffle(w)
    return item(q, a, w[:3], "En ny personbil skal på EU-kontroll første gang senest fire år etter første registrering og deretter minst hvert andre år.")


# ================================================================ alkohol, rus, mobil og tretthet
A_QA = [
    ("Hvilken promillegrense gjelder for bilførere i Norge?", "0,2 promille", ["0,5 promille", "0,8 promille", "1,0 promille"],
     "Grensen er 0,2 promille i blodet eller 0,1 milligram per liter utåndingsluft."),
    ("Hva skjer som hovedregel hvis du kjører med mer enn 0,5 promille?", "Du mister førerretten og får en høy bot, ofte også fengsel",
     ["Du får bare en advarsel", "Ingenting, grensen er 0,8 promille", "Du får bare noen prikker"],
     "Over 0,5 promille mister du førerretten. Over 1,2 promille blir straffen som hovedregel ubetinget fengsel."),
    ("Hva gjelder for narkotika når du kjører?", "Det er forbudt å kjøre påvirket, og for mange stoffer finnes faste grenser",
     ["Det er ingen regler", "Samme grense som 0,8 promille alkohol", "Det er bare forbudt om natta"],
     "Det er forbudt å kjøre påvirket av narkotika. For mange stoffer finnes faste grenser som tilsvarer promillegrensene."),
    ("Hvordan er legemidler som kan påvirke kjøreevnen merket?", "Med en rød varseltrekant på pakningen", ["Med en grønn sirkel", "Med et blått kryss", "De er ikke merket"],
     "Legemidler som kan påvirke kjøreevnen, har en rød varseltrekant på pakningen. Les pakningsvedlegget."),
    ("Hvor mye alkohol forbrenner kroppen omtrent per time?", "Omtrent 0,1 gram per kilo kroppsvekt", ["Omtrent 1 gram per kilo kroppsvekt", "Et helt glass vin på 10 minutter", "Ingenting, alkoholen blir værende"],
     "En tommelfingerregel er at kroppen forbrenner omtrent 0,1 gram alkohol per kilo kroppsvekt i timen. Kaffe, kald dusj eller mat gjør det ikke raskere."),
    ("Får du holde mobilen i hånden mens du kjører?", "Nei, det er forbudt", ["Ja, hvis du kjører sakte", "Ja, når du står i kø", "Ja, hvis samtalen er kort"],
     "Det er forbudt å bruke håndholdt mobiltelefon under kjøring, også når du står stille i kø. Det gir bot og 3 prikker."),
    ("Er det trygt å snakke i mobil med handsfree?", "Det er lov, men det tar likevel oppmerksomhet", ["Ja, det tar ikke oppmerksomhet", "Nei, det er alltid forbudt", "Ja, men bare på motorvei"],
     "Handsfree er lov, men samtalen tar likevel oppmerksomhet. Unngå krevende samtaler i vanskelig trafikk."),
    ("Hva er den beste måten å bli kvitt trøtthet bak rattet på?", "Å stanse på et trygt sted og sove en stund", ["Å åpne vinduet", "Å skru opp radioen", "Å drikke kaffe og kjøre videre med en gang"],
     "Det eneste som hjelper mot trøtthet, er søvn. Åpent vindu og høy musikk hjelper bare en kort stund."),
    ("Hvor ofte bør du ta pause på en lang biltur?", "Omtrent annenhver time", ["Hver sjette time", "Hvert tiende minutt", "Bare når du fyller drivstoff"],
     "Ta en pause omtrent annenhver time, slik at du holder deg opplagt."),
    ("Hva skjer med reaksjonsevnen når du har drukket alkohol?", "Den blir dårligere, og du tar større risiko", ["Den blir bedre", "Den påvirkes ikke", "Den blir bedre, men synet dårligere"],
     "Alkohol gjør at du reagerer seinere, ser dårligere og tar større risiko, allerede ved lave verdier."),
    ("Hva gjelder dagen etter en fest der du har drukket mye?", "Du kan fortsatt ha alkohol i blodet og være over grensen", ["Du er alltid edru etter en natts søvn", "En dusj gjør deg edru", "Kaffe gjør at du får kjøre"],
     "Alkohol forbrennes sakte. Etter mye alkohol kan du fortsatt være påvirket neste morgen."),
]
A_TF = [
    "promillegrensen for bilførere i Norge er [0,2|0,5|0,8|1,0] promille",
    "over [0,5|0,2|0,1|2,0] promille mister du førerretten",
    "over [1,2|0,2|0,3|3,0] promille blir straffen som hovedregel ubetinget fengsel",
    "legemidler som kan påvirke kjøreevnen, har en [rød varseltrekant|grønn sirkel|blå firkant|gul stjerne] på pakningen",
    "kroppen forbrenner omtrent [0,1|1|0,01|2] gram alkohol per kilo kroppsvekt i timen",
    "å holde mobilen i hånden mens du kjører, er [forbudt|lov|lov i kø|lov ved rødt lys]",
    "bruk av håndholdt mobil under kjøring gir [3|1|8|12] prikker",
    "på en lang tur bør du ta pause omtrent [annenhver time|hver sjette time|hvert tiende minutt|hver tolvte time]",
    "mot trøtthet hjelper bare [søvn|kaffe|åpent vindu|høy musikk]",
    ("alkohol og rusmidler sammen er ekstra farlig", "alkohol og rusmidler opphever hverandre"),
    ("du kan være over promillegrensen morgenen etter en fest", "etter en natts søvn er du alltid edru"),
]


def burn(R, lv):
    kg = R.choice([50, 60, 70, 80, 90, 100])
    glasses = R.choice([1, 2, 3, 4, 5, 6])
    g = glasses * 12
    h = g / (0.1 * kg)
    hr = round(h * 2) / 2
    a = "Omtrent %s %s" % (d(float(hr)), "time" if hr == 1 else "timer")
    alts = {round(h) + 3, max(0.5, round(hr / 2 * 2) / 2 / 2), glasses * 1.0, hr * 2}
    w = ["Omtrent %s %s" % (d(float(x)), "time" if x == 1 else "timer") for x in sorted(alts) if abs(x - hr) > 0.9]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("Du veier %d kg og har drukket %d alkoholenheter, altså omtrent %d gram alkohol. Hvor lang tid tar det omtrent før kroppen har forbrent alt? "
                "Regn med 0,1 gram per kilo kroppsvekt i timen." % (kg, glasses, g), a, w[:3],
                "Kroppen forbrenner 0,1 × %d = %s gram i timen. %d ÷ %s ≈ %s timer." % (kg, d(float(0.1 * kg)), g, d(float(0.1 * kg)), d(float(hr))))


LIMIT_A = ["Det er under grensen på 0,2 promille, men alkoholen påvirker deg likevel", "Nei, det er over grensen på 0,2 promille",
           "Nei, og over 0,5 promille mister du førerretten", "Nei, og over 1,2 promille blir det som regel ubetinget fengsel"]


def limit(R, lv):
    prom = R.choice([0.05, 0.1, 0.15, 0.25, 0.3, 0.4, 0.6, 0.8, 1.0, 1.4, 1.6])
    if prom < 0.2:
        a = LIMIT_A[0]
    elif prom <= 0.5:
        a = LIMIT_A[1]
    elif prom <= 1.2:
        a = LIMIT_A[2]
    else:
        a = LIMIT_A[3]
    w = [x for x in LIMIT_A + ["Ja, grensen er 0,8 promille"] if x != a]
    R.shuffle(w)
    p = ("%.2f" % prom).rstrip("0").rstrip(".").replace(".", ",")
    return item("En blodprøve viser %s promille alkohol. Får du kjøre?" % p, a, w[:3],
                "Grensen er 0,2 promille. Over 0,5 promille mister du førerretten, og over 1,2 promille blir straffen som hovedregel ubetinget fengsel. "
                "Også under grensen påvirker alkoholen hvordan du kjører.")


def breath(R, lv):
    mg = R.choice([0.05, 0.08, 0.12, 0.15, 0.2, 0.3, 0.45, 0.5, 0.7, 0.8])
    if mg < 0.10:
        a = "Under grensen, men du kan likevel være påvirket"
    elif mg <= 0.25:
        a = "Over grensen på 0,2 promille"
    elif mg <= 0.60:
        a = "Over 0,5 promille, og du mister førerretten"
    else:
        a = "Over 1,2 promille, og straffen blir som regel ubetinget fengsel"
    w = [x for x in ["Under grensen, men du kan likevel være påvirket", "Over grensen på 0,2 promille", "Over 0,5 promille, og du mister førerretten",
                     "Over 1,2 promille, og straffen blir som regel ubetinget fengsel"] if x != a]
    p = ("%.2f" % mg).replace(".", ",")
    return item("En utåndingsprøve viser %s milligram alkohol per liter utåndingsluft. Hva gjelder?" % p, a, w,
                "0,1 mg/l utåndingsluft tilsvarer 0,2 promille, 0,25 mg/l tilsvarer 0,5 promille og 0,6 mg/l tilsvarer 1,2 promille.")


def blind(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110])
    t = R.choice([1, 2, 3, 4])
    m = round(v / 3.6 * t)
    a = "Omtrent %d meter" % m
    w = ["Omtrent %d meter" % x for x in sorted({round(v / 3.6), m * 2, max(5, m // 2), m + 15, round(v * t / 10)}) if x != m]
    R.shuffle(w)
    return item("Du kjører i %d km/t og ser på mobilen i %d sekund%s. Hvor langt kjører du uten å se på vegen?" % (v, t, "" if t == 1 else "er"),
                a, w[:3], "%d km/t er omtrent %s meter per sekund (%d ÷ 3,6). Ganger %d blir det omtrent %d meter i blinde." % (v, d(round(v / 3.6, 1)), v, t, m))


def pauses(R, lv):
    hrs = R.choice([3, 4, 5, 6, 7, 8, 9, 10])
    n = max(1, -(-hrs // 2) - 1)
    a = "%d %s" % (n, "pause" if n == 1 else "pauser")
    w = ["%d %s" % (x, "pause" if x == 1 else "pauser") for x in sorted({0, n + 1, n + 2, hrs, max(1, n - 1)}) if x != n]
    R.shuffle(w)
    return item("Du kjører %d timer til hytta og tar pause omtrent annenhver time. Hvor mange pauser tar du minst på vegen?" % hrs, a, w[:3],
                "En pause omtrent annenhver time: på %d timers kjøring blir det minst %d." % (hrs, n))


PHONE = [("Du står stille ved rødt lys og vil lese en melding.", "La være, fordi du ikke får holde mobilen i hånden når du kjører"),
         ("Navigasjonen sitter i en holder, og du vil sjekke vegen.", "Et raskt blikk er lov, men ikke med mobilen i hånden"),
         ("Du står i kø på motorveien, og mobilen ringer.", "Ikke svare med mobilen i hånden; bruke handsfree eller ringe opp seinere"),
         ("Du vil svare på en viktig melding.", "Først stanse på et trygt sted"),
         ("Passasjeren din vil vise deg noe på mobilen sin.", "Ikke se, men holde blikket på vegen")]


def phone(R, lv):
    sit, a = R.choice(PHONE)
    w = pick3(R, [x[1] for x in PHONE] + ["Skrive fort, det er lov når du kjører sakte", "Legge mobilen i fanget og skrive"], a)
    return item("%s Hva er riktig?" % sit, a, w, "Det er forbudt å holde mobilen i hånden når du kjører, også når du står stille i trafikken.")


TIRED = [("Du gjesper hele tiden, og øyelokkene føles tunge.", "Stanse på et trygt sted og hvile eller sove en stund"),
         ("Du har kjørt i tre timer uten pause.", "Ta en pause"),
         ("Du har tatt et legemiddel med rød varseltrekant.", "Ikke kjøre og lese pakningsvedlegget"),
         ("Du har drukket to øl og skal hjem.", "La bilen stå og komme deg hjem på en annen måte"),
         ("Du husker ikke de siste kilometerne.", "Stanse ved første trygge sted, fordi du sannsynligvis er for trøtt")]


def tired(R, lv):
    sit, a = R.choice(TIRED)
    w = pick3(R, [x[1] for x in TIRED] + ["Åpne vinduet og kjøre videre", "Skru opp musikken og kjøre videre", "Drikke sterk kaffe og kjøre videre med en gang"], a)
    return item("%s Hva gjør du?" % sit, a, w, "Å kjøre trøtt, påvirket eller ukonsentrert er farlig. Stans, hvil eller la bilen stå.")


def widmark(R, lv):
    kg = R.choice([55, 60, 70, 80, 90])
    glasses = R.choice([2, 3, 4, 5])
    g = glasses * 12
    prom = g / (kg * 0.7)
    p = round(prom, 1)
    if p == 0.2 or p < 0.1:
        return None
    a = "Omtrent %s promille" % d(float(p))
    w = ["Omtrent %s promille" % d(float(x)) for x in sorted({round(p / 2, 1), round(p * 2, 1), round(p + 0.3, 1), round(g / kg, 1)}) if abs(x - p) > 0.05 and x > 0]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("En person som veier %d kg, drikker %d alkoholenheter (12 gram alkohol hver) på kort tid. Omtrent hvor høy blir promillen? "
                "Bruk tommelfingerregelen gram alkohol ÷ (kroppsvekt × 0,7)." % (kg, glasses), a, w[:3],
                "%d × 12 = %d gram. %d ÷ (%d × 0,7) ≈ %s promille, altså %s grensen på 0,2 promille." % (glasses, g, g, kg, d(float(p)), "over" if p > 0.2 else "under"))


# ================================================================ vinter, mørke og vilt
W_QA = [
    ("Hvilken minste mønsterdybde gjelder for dekk om vinteren?", "3 mm", ["1,6 mm", "5 mm", "1 mm"],
     "Fra 1. november til og med første søndag etter 2. påskedag skal dekkene ha minst 3 mm mønster. Ellers i året er kravet 1,6 mm."),
    ("Hvilken minste mønsterdybde gjelder for dekk om sommeren?", "1,6 mm", ["3 mm", "0,5 mm", "4 mm"],
     "Om sommeren er kravet minst 1,6 mm mønster, men mer mønster gir bedre grep på våt veg."),
    ("Når får du bruke piggdekk på Østlandet?", "Fra 1. november til og med første søndag etter 2. påskedag", ["1. desember–31. mars", "Hele året", "Bare i januar og februar"],
     "Sør for Nordland gjelder piggdekkperioden fra 1. november til og med første søndag etter 2. påskedag. I Nordland, Troms og Finnmark er perioden lengre."),
    ("Hvilket lys skal bilen ha på når du kjører om dagen?", "Kjørelys eller nærlys, hele døgnet", ["Ikke noe lys om dagen", "Bare parkeringslys", "Tåkelys"],
     "I Norge skal du alltid kjøre med lys, også om dagen."),
    ("Når skal du blende ned fra fjernlys?", "Når du møter eller kjører tett bak et annet kjøretøy", ["Bare i tettbygd strøk", "Aldri, fjernlys er alltid best", "Bare når det regner"],
     "Fjernlys blender andre. Blend ned når du møter trafikk, kjører tett bak noen eller når gående og syklister kan bli blendet."),
    ("Når får du bruke tåkebaklys?", "Bare når sikten er sterkt nedsatt av tåke eller snøvær", ["Alltid når det er mørkt", "Når det regner litt", "Når du har tilhenger"],
     "Tåkebaklyset er svært sterkt og blender den som kjører bak deg. Bruk det bare når sikten er sterkt nedsatt."),
    ("Hvor kan det være glatt selv om resten av vegen er tørr?", "På bruer og i skyggefulle partier", ["På rette strekninger i sola", "I tunneler om sommeren", "På ny asfalt i varmen"],
     "Bruer kjøles ned raskere enn bakken, og skyggefulle partier tiner seinere. Der kan det være glatt selv om resten av vegen er tørr."),
    ("Hvilke dyr må du melde fra til politiet om hvis du har kjørt på dem?", "Blant annet elg, hjort, rådyr, villrein og store rovdyr", ["Bare elg", "Alle dyr, også mus", "Ingen dyr, det holder å kjøre videre"],
     "Påkjørsel av hjortevilt som elg, hjort, rådyr og villrein og av store rovdyr skal meldes til politiet, også om dyret løper videre."),
    ("Hva gjør du etter en påkjørsel av en elg?", "Setter ut varseltrekanten, merker stedet og ringer politiet", ["Kjører videre hvis bilen virker", "Tar dyret med hjem", "Prøver selv å spore dyret"],
     "Varsle trafikken, merk stedet og ring politiet, slik at det kan komme et ettersøksekvipasje. Ikke gå bort til et skadet dyr."),
    ("Hvordan virker en bil med ABS ved kraftig bremsing?", "Du kan bremse hardt og likevel styre", ["Bremselengden blir alltid kortere på is", "Du skal pumpe med bremsen", "Den virker bare på tørr veg"],
     "Med ABS låser ikke hjulene, og du kan styre mens du bremser hardt. Bremselengden på is blir likevel lang."),
    ("Hvorfor skal du senke farten i skumringen på landevegen?", "Sikten er dårligere, og viltet er mye i bevegelse da", ["Fordi det er forbudt å kjøre fort", "Fordi motoren går dårligere", "Fordi det er mer trafikk"],
     "I skumringen ser du dårligere, og dyr er mye i bevegelse. Med lavere fart rekker du å stanse."),
    ("Hva skal du gjøre før du kjører en kald vintermorgen?", "Fjerne snø og is fra alle ruter, lys og taket", ["Bare skrape et lite hull i frontruta", "Kjøre fort for å varme opp bilen", "Bruke vindusviskerne på isen"],
     "Du skal ha fri sikt gjennom alle ruter. Fjern også snø fra taket, så den ikke blåser ut over andre eller glir ned på frontruta."),
]
W_TF = [
    "om vinteren skal dekkene ha minst [3|1,6|5|1] mm mønster",
    "om sommeren skal dekkene ha minst [1,6|3|0,5|4] mm mønster",
    "piggdekk er på Østlandet tillatt fra [1. november|1. oktober|1. desember|15. november]",
    "i Norge skal du kjøre med lys [hele døgnet|bare om natta|bare i tunneler|bare om vinteren]",
    "du blender ned når du [møter et kjøretøy|kjører på en tom veg|står parkert|kjører i dagslys]",
    "tåkebaklys får du bare bruke når sikten er [sterkt nedsatt|litt dårligere|god|mørk men klar]",
    "det blir ofte glatt først på [bruer|rette strekninger i sola|bensinstasjoner|parkeringsplasser]",
    "påkjørsel av elg skal meldes til [politiet|kommunen|bilforhandleren|ingen]",
    "viltet er mest i bevegelse [i grålysningen og skumringen|midt på dagen|bare om vinteren|bare i helgene]",
    ("med ABS kan du styre mens du bremser hardt", "med ABS blir bremselengden alltid kort også på is"),
    ("påkjørsel av et rådyr må meldes til politiet", "påkjørsel av et rådyr trenger du ikke å melde fra om"),
]
TREAD = [(1.2, "sommer"), (1.6, "sommer"), (2.0, "sommer"), (2.5, "vinter"), (3.0, "vinter"), (3.5, "vinter"), (1.4, "sommer"), (2.8, "vinter"), (4.0, "vinter")]


def tread(R, lv):
    mm, kind = R.choice(TREAD)
    lim = 1.6 if kind == "sommer" else 3.0
    ok = mm >= lim
    a = ("Ja, minst %s mm kreves" if ok else "Nei, minst %s mm kreves") % d(lim)
    w = [x for x in ["Ja, minst %s mm kreves" % d(lim), "Nei, minst %s mm kreves" % d(lim), "Ja, mønsterdybden spiller ingen rolle", "Nei, minst 5 mm kreves"] if x != a]
    when = "i juli" if kind == "sommer" else "i januar"
    return item("Dekkene dine har %s mm mønster. Får du kjøre med dem %s?" % (d(mm), when), a, w,
                "Om sommeren kreves minst 1,6 mm og i vinterperioden (1. november til og med første søndag etter 2. påskedag) minst 3 mm.")


DATES = [("20. oktober", False), ("15. november", True), ("10. desember", True), ("20. januar", True), ("1. mars", True),
         ("15. mai", False), ("1. juli", False), ("1. september", False)]


def winter(R, lv):
    date, ok = R.choice(DATES)
    a = "Ja, piggdekk er tillatt i denne perioden" if ok else "Nei, piggdekk er tillatt fra 1. november til og med første søndag etter 2. påskedag"
    w = pick3(R, ["Ja, piggdekk er tillatt i denne perioden", "Nei, piggdekk er tillatt fra 1. november til og med første søndag etter 2. påskedag",
                  "Ja, piggdekk er tillatt hele året", "Nei, piggdekk er aldri tillatt i Norge", "Bare hvis det ligger snø på vegen"], a)
    return item("Du bor på Østlandet. Det er %s. Får du kjøre med piggdekk?" % date, a, w,
                "Sør for Nordland er piggdekk tillatt fra 1. november til og med første søndag etter 2. påskedag. Er det vinterføre utenom perioden, kan de også brukes da. "
                "I noen byer må du betale piggdekkgebyr.")


ANIMALS = [("en elg", True), ("et rådyr", True), ("en hjort", True), ("en villrein", True), ("en bjørn", True), ("en ulv", True), ("en gaupe", True),
           ("en hare", False), ("en rev", False), ("en grevling", False), ("en fasan", False)]


def wildlife(R, lv):
    an, must = R.choice(ANIMALS)
    a = "Ja, du må melde fra til politiet" if must else "Nei, det må ikke meldes, men du bør hjelpe hvis dyret lider"
    w = [x for x in ["Ja, du må melde fra til politiet", "Nei, det må ikke meldes, men du bør hjelpe hvis dyret lider",
                     "Ja, men bare til forsikringsselskapet", "Nei, ingen viltpåkjørsler må meldes"] if x != a]
    return item("Du kjører på %s på en landeveg. Må du melde fra til politiet?" % an, a, w,
                "Påkjørsel av hjortevilt som elg, hjort, rådyr og villrein og av store rovdyr skal meldes til politiet, også om dyret løper videre. "
                "Merk stedet, slik at ettersøket finner det.")


LAMP = [("En bil kommer mot deg på en mørk landeveg.", "Nærlys"), ("Du kjører i mørket 50 meter bak en annen bil.", "Nærlys"),
        ("Du kjører på en mørk veg uten annen trafikk.", "Fjernlys går fint"), ("Det er mørkt, og du kjører i tettbygd strøk med gatelys.", "Nærlys"),
        ("Det er tett tåke, og du ser bare 30 meter.", "Nærlys og tåkebaklys"), ("Det regner kraftig i dagslys.", "Nærlys"),
        ("En syklist nærmer seg på en mørk veg.", "Nærlys")]


def lamp(R, lv):
    sit, a = R.choice(LAMP)
    w = [x for x in ["Nærlys", "Fjernlys går fint", "Nærlys og tåkebaklys", "Bare parkeringslys", "Tåkebaklys uten nærlys"] if x != a]
    R.shuffle(w)
    return item("%s Hvilket lys bruker du?" % sit, a, w[:3],
                "Nærlys i mørket og ved dårlig sikt. Fjernlys bare når du ikke blender noen. Tåkebaklys bare når sikten er sterkt nedsatt.")


def fogspeed(R, lv):
    vis = R.choice([20, 30, 40, 50, 60, 70, 80, 100, 120])
    best = None
    for v in (20, 30, 40, 50, 60, 70, 80):
        if sum(stop_dist(v)) <= vis:
            best = v
    if not best:
        return None
    a = "%d km/t" % best
    w = near(R, ["%d km/t" % x for x in (20, 30, 40, 50, 60, 70, 80, 90) if x != best], a)
    st = sum(stop_dist(best))
    return item("I tåke ser du bare %d meter. Hva er den høyeste farten der du rekker å stanse innenfor den strekningen? "
                "Regn stopplengden som farten ÷ 3,6 + (farten ÷ 10)² ÷ 2." % vis, a, w,
                "I %d km/t er stopplengden omtrent %d meter, som er innenfor %d meter. I %d km/t ville den blitt for lang." % (best, round(st), vis, best + 10))


def ice(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80])
    f = R.choice([2, 3, 4, 5])
    b = round((v / 10) ** 2 / 2)
    s = b * f
    a = "Omtrent %d meter" % s
    w = ["Omtrent %d meter" % x for x in sorted({round(b), s * 2, round(b * (f + 2)), max(5, s - 15)}) if x != s]
    R.shuffle(w)
    road = {2: "våt veg", 3: "snødekt veg", 4: "isete veg", 5: "blank is"}[f]
    return item("Du kjører i %d km/t. På tørr asfalt er bremselengden omtrent %d meter. Anta at den blir %d ganger så lang på %s. Hvor lang blir den?"
                % (v, round(b), f, road), a, w[:3], "%d × %d ≈ %d meter. Senk farten og øk avstanden når føret er dårlig." % (round(b), f, s))


# ================================================================ bilen, barn og ulykker
B_QA = [
    ("Hvem har ansvaret for at barn under 15 år bruker belte eller barnesete?", "Føreren", ["Barnet selv", "Forelderen som ikke kjører", "Ingen"],
     "Føreren har ansvaret for at barn under 15 år bruker bilbelte eller annet sikringsutstyr."),
    ("Hvilken sikring skal et barn som er lavere enn 135 cm, bruke i bilen?", "Barnesete eller beltepute tilpasset barnet", ["Bare vanlig bilbelte", "Ingen sikring på korte turer", "Å sitte på fanget til en voksen"],
     "Barn som er lavere enn 135 cm, skal bruke sikringsutstyr tilpasset barnets vekt og høyde."),
    ("Får et barn som er lavere enn 140 cm, sitte foran en aktivert kollisjonspute?", "Nei", ["Ja, hvis barnet har belte", "Ja, på korte turer", "Ja, hvis føreren kjører sakte"],
     "Barn som er lavere enn 140 cm, får ikke sitte i et sete med aktivert kollisjonspute foran."),
    ("Hvor lenge anbefales det at barn sitter bakovervendt?", "Så lenge som mulig, gjerne til de er fire år", ["Bare den første måneden", "Til de er ett år og så aldri mer", "Det spiller ingen rolle"],
     "Et bakovervendt barnesete beskytter hode og nakke best ved en kollisjon. Barn anbefales å sitte bakovervendt så lenge som mulig, gjerne til fire år."),
    ("Hva er rekkefølgen når du kommer til en ulykke?", "Sikre skadestedet, varsle og gi førstehjelp", ["Gi førstehjelp, så sikre og til slutt varsle", "Varsle forsikringsselskapet først", "Flytte bilene først"],
     "Først sikrer du stedet så ingen blir skadet, så varsler du nødetatene og gir førstehjelp."),
    ("Hvordan gir du hjerte-lungeredning til en voksen?", "30 brystkompresjoner og 2 innblåsninger", ["15 kompresjoner og 1 innblåsning", "5 innblåsninger og så stoppe", "Bare løfte bena"],
     "Ved HLR veksler du mellom 30 brystkompresjoner og 2 innblåsninger til hjelpen kommer eller en hjertestarter er klar."),
    ("Hvilket nummer ringer du for ambulanse?", "113", ["110", "112", "02800"],
     "113 er medisinsk nødhjelp. 112 er politiet og 110 er brannvesenet."),
    ("Hva plikter du hvis du er innblandet i en trafikkulykke?", "Stanse, hjelpe skadde og oppgi navn og adresse", ["Kjøre videre hvis skaden er liten", "Bare ringe forsikringsselskapet", "Flytte bilen før noen ser det"],
     "Den som er innblandet i en trafikkulykke, skal stanse, hjelpe etter evne og oppgi navn og adresse. Å stikke av er straffbart."),
    ("Hvor setter du varseltrekanten når bilen står stille på en landeveg?", "Godt bak bilen, slik at trafikken rekker å senke farten", ["Rett bak bilen", "Foran bilen", "Inne i bilen"],
     "Sett varseltrekanten godt bak bilen, på veger med høy fart gjerne 150–250 meter, slik at andre rekker å reagere. Ta på refleksvesten først."),
    ("Hvilket utstyr skal du alltid ha i bilen?", "Refleksvest og varseltrekant", ["Snøkjettinger hele året", "Brannslukker og stige", "Startkabler og jekk"],
     "I Norge skal du ha refleksvest og varseltrekant i bilen. Ta på vesten før du går ut på vegen."),
    ("Når kontrollerer du dekktrykket best?", "Når dekkene er kalde", ["Rett etter en lang tur", "Bare om vinteren", "Det trengs aldri"],
     "Dekktrykket skal kontrolleres når dekkene er kalde. Riktig trykk står i instruksjonsboka eller på et merke i bilen."),
    ("Hvordan kjører du for å spare drivstoff?", "Med jevn fart, tidlig giring oppover og ved å trille mot rødt lys", ["Med kraftige akselerasjoner", "Med høyt turtall", "Med bilen på tomgang når du venter"],
     "Økonomisk kjøring: gir opp tidlig, hold jevn fart, trill mot hindringer og unngå tomgang."),
]
B_TF = [
    "for at barn under 15 år bruker belte, har [føreren|barnet|passasjerene|ingen] ansvaret",
    "barn lavere enn [135|110|160|100] cm skal bruke barnesete eller beltepute",
    "barn lavere enn [140|100|160|120] cm får ikke sitte foran en aktivert kollisjonspute",
    "ved en ulykke sikrer du først [skadestedet|bilen din|bagasjen|mobilen]",
    "ved hjerte-lungeredning på en voksen gir du [30|15|10|50] brystkompresjoner og 2 innblåsninger",
    "for ambulanse ringer du [113|110|112|02800]",
    "den som er innblandet i en trafikkulykke, skal [stanse og hjelpe|kjøre videre|bare ringe forsikringsselskapet|flytte bilen først]",
    "dekktrykket kontrollerer du best når dekkene er [kalde|varme|nye|slitte]",
    "i bilen skal du ha [refleksvest og varseltrekant|snøkjettinger og stige|brannslukker og jekk|tau og spade]",
    "bakovervendt barnesete anbefales gjerne til barnet er [fire|ett|to|ti] år",
    ("å stikke av fra en trafikkulykke er straffbart", "du får kjøre videre fra en ulykke hvis skaden er liten"),
    ("økonomisk kjøring betyr å gire opp tidlig", "økonomisk kjøring betyr å kjøre på høyt turtall"),
]


def child(R, lv):
    cm = R.choice([90, 105, 120, 130, 134, 136, 138, 141, 150, 160])
    seat = R.choice(["fram", "bak"])
    if seat == "fram":
        ok = cm >= 140
        a = "Ja, barnet er minst 140 cm" if ok else "Nei, barn lavere enn 140 cm får ikke sitte foran en aktivert kollisjonspute"
        w = [x for x in ["Ja, barnet er minst 140 cm", "Nei, barn lavere enn 140 cm får ikke sitte foran en aktivert kollisjonspute",
                         "Ja, hvis barnet har belte på", "Nei, barn får aldri sitte foran"] if x != a]
        return item("Et barn som er %d cm høyt, vil sitte i forsetet, og passasjerkollisjonsputen er aktivert. Får barnet sitte der?" % cm, a, w,
                    "Barn som er lavere enn 140 cm, får ikke sitte foran en aktivert kollisjonspute.")
    need = cm < 135
    a = "Barnesete eller beltepute" if need else "Vanlig bilbelte holder, hvis det sitter riktig"
    w = [x for x in ["Barnesete eller beltepute", "Vanlig bilbelte holder, hvis det sitter riktig", "Ingen sikring på korte turer", "Å sitte på fanget til en voksen"] if x != a]
    return item("Et barn som er %d cm høyt, skal sitte i baksetet. Hva trenger barnet?" % cm, a, w,
                "Barn som er lavere enn 135 cm, skal bruke barnesete, beltepute eller annen sikring tilpasset barnet.")


CRASH = [("Du ser en ulykke der en fører er skadet.", "Parkere trygt, slå på nødblinklyset, ta på refleksvesten og ringe 113"),
         ("Du rygger inn i en parkert bil, og eieren er ikke der.", "Legge igjen navn og telefonnummer på bilen eller kontakte politiet"),
         ("Etter et lite sammenstøt er ingen skadet, og bilene kan kjøres.", "Flytte bilene til siden og fylle ut et skademeldingsskjema"),
         ("En person ligger bevisstløs og puster ikke normalt.", "Ringe 113 og starte hjerte-lungeredning"),
         ("En skadd person blør kraftig fra armen.", "Trykke direkte på såret for å stanse blødningen"),
         ("Bilen stopper på motorveien.", "Kjøre ut på vegskulderen, slå på nødblinklyset og vente bak autovernet")]


def crash(R, lv):
    sit, a = R.choice(CRASH)
    w = pick3(R, [x[1] for x in CRASH] + ["Kjøre videre fordi det ikke var din skyld", "Bli stående midt i vegen og se på skaden"], a)
    return item("%s Hva gjør du?" % sit, a, w, "Sørg først for at stedet er trygt, hjelp etter evne og ring 113 ved skadde. Å stikke av fra en ulykke er straffbart.")


ABC = [("Det brenner i bilen, og en person sitter fastspent.", "Sikre skadestedet og få personen i trygghet"),
       ("Personen ligger på ryggen og snorker og rallar.", "Åpne luftveiene"),
       ("Personen blør kraftig fra beinet.", "Stanse blødningen"),
       ("Personen er blek, kaldsvett og har rask puls.", "Forebygge sjokk og holde personen varm"),
       ("Bilen står midt i en uoversiktlig sving med trafikk som kommer.", "Sikre skadestedet og varsle trafikken"),
       ("Personen puster ikke, og leppene er blå.", "Starte hjerte-lungeredning")]


def abc(R, lv):
    sit, a = R.choice(ABC)
    w = pick3(R, [x[1] for x in ABC] + ["Vente til ambulansen kommer uten å gjøre noe", "Gi personen noe å drikke"], a)
    return item("Ved en ulykke ser du dette: %s Hva gjør du først?" % sit, a, w,
                "Sikre stedet, varsle og gi førstehjelp: frie luftveier, pust, stans store blødninger og forebygg sjokk.")


def fuel(R, lv):
    km = R.choice([120, 250, 300, 450, 600, 800])
    l = R.choice([4, 5, 6, 7, 8])
    price = R.choice([19, 20, 21, 22, 23])
    liters = km * l / 100
    cost = round(liters * price)
    a = "Omtrent %s kroner" % num(cost)
    w = ["Omtrent %s kroner" % num(x) for x in sorted({round(km * price / 100), cost * 2, round(cost / 2), cost + 100}) if x != cost]
    R.shuffle(w)
    return item("Bilen bruker %d liter per 100 km. Bensinen koster %d kroner literen. Hva koster drivstoffet til en tur på %d km?" % (l, price, km), a, w[:3],
                "%d km × %d liter ÷ 100 = %s liter. %s × %d ≈ %s kroner. Med økonomisk kjøring kan forbruket bli lavere."
                % (km, l, d(float(liters)), d(float(liters)), price, num(cost)))


UNITS = [
    U("forerkort-ledsager-og-provetid", 9, "Førerkort klasse B, ledsager, teoriprøve, prikker og prøvetid", "Førerkort og prøvetid",
      "Teoriprøven klasse B: øvelseskjøring fra 16 år, ledsager, trafikalt grunnkurs, teoriprøven, prøvetid, prikkbelastning og EU-kontroll. 1000 spørsmål.",
      "Øvelseskjør fra 16, førerkort fra 18", "Hvem som kan være ledsager, hvordan teoriprøven er, hva prøvetiden og prikkene betyr og når bilen skal på EU-kontroll.",
      "Trafikalt grunnkurs, øvelseskjøring, prøver, prøvetid, prikkbelastning, forsikring og EU-kontroll",
      ["Du får <b>øvelseskjøre</b> fra 16 år etter trafikalt grunnkurs. En <b>ledsager</b> må ha fylt 25 år og ha hatt førerrett for klasse B sammenhengende i minst fem år.",
       "<b>Teoriprøven</b> har 45 spørsmål, og du kan ha høyst 7 feil. Den er gyldig i tre år.",
       "<b>Prøvetiden</b> varer i to år. Med <b>8 prikker</b> i løpet av tre år mister du førerretten i seks måneder."],
      [("Fetteren din er 24 år og har hatt førerkort i 6 år. Kan han være ledsager?", ["En ledsager må ha fylt 25 år"], "Nei, han er for ung")],
      ["Tro at det holder at ledsageren har førerkort.", "Tro at prøvetiden bare er ett år.", "Tro at du kan ha 10 feil på teoriprøven."],
      [("Hvor lenge gjelder en bestått teoriprøve?", "I tre år. Består du ikke førerprøven innen da, må du ta teoriprøven på nytt."),
       ("Må jeg ha førerkortet med meg?", "Ja, du skal ha med førerkortet når du kjører og vise det til politiet hvis du blir stanset.")],
      dict(qa=K_QA, tf=K_TF, topic="førerkort og prøvetid"),
      [(18, ctx(supervisor, GEN2)), (12, ctx(score, GEN2)), (12, ctx(window, GEN2)), (12, ctx(probation, GEN2)), (12, ctx(points, GEN2)), (10, ctx(inspection, GEN2))]),
    U("alkohol-rus-mobil-og-tretthet", 10, "Alkohol, rusmidler, legemidler, mobil og tretthet", "Alkohol, mobil og tretthet",
      "Teoriprøven klasse B: 0,2 promille, 0,5 og 1,2 promille, utåndingsprøve, forbrenning av alkohol, narkotika, legemidler, mobil i hånden og tretthet. 1000 spørsmål.",
      "0,2 promille er grensen, mobilen ut av hånden", "Regn på promille og forbrenning, hva som gjelder for rusmidler og legemidler, mobilen og hvordan du merker at du er for trøtt.",
      "Ruspåvirket kjøring, distraksjon og tretthet",
      ["<b>Promillegrensen</b> er 0,2 (0,1 mg/l utåndingsluft). Over 0,5 promille mister du førerretten, og over 1,2 promille blir det som regel ubetinget fengsel.",
       "Det er forbudt å kjøre påvirket av <b>narkotika</b>. Legemidler med <b>rød varseltrekant</b> kan påvirke kjøreevnen.",
       "Du får ikke holde <b>mobilen</b> i hånden når du kjører. Mot <b>trøtthet</b> hjelper bare hvile og søvn."],
      [("Du veier 60 kg og har drukket 3 enheter (36 gram alkohol). Hvor lang tid tar forbrenningen?", ["0,1 × 60 = 6 gram i timen", "36 ÷ 6 = 6 timer"], "Omtrent 6 timer")],
      ["Tro at kaffe eller en kald dusj gjør deg edru.", "Lese en melding med mobilen i hånden ved rødt lys.", "Kjøre videre trøtt med vinduet åpent."],
      [("Er det lov å ringe med handsfree?", "Ja, men samtalen tar likevel oppmerksomhet. Unngå krevende samtaler."),
       ("Kan jeg være over grensen morgenen etter?", "Ja. Har du drukket mye, kan det være alkohol igjen i blodet neste dag.")],
      dict(qa=A_QA, tf=A_TF, topic="alkohol, mobil og tretthet"),
      [(16, ctx(burn, GEN2)), (12, ctx(limit, GEN2)), (10, ctx(breath, GEN2)), (12, ctx(blind, GEN2)), (8, ctx(pauses, GEN2)), (8, ctx(phone, GEN2)),
       (8, ctx(tired, GEN2)), (12, ctx(widmark, GEN2))]),
    U("vinter-morke-og-vilt", 11, "Vinter, mørke og vilt: dekk, glatt føre, lys og viltpåkjørsler", "Vinter, mørke og vilt",
      "Teoriprøven klasse B: piggdekk og mønsterdybde, glatt føre og bremselengde, kjørelys, nærlys, fjernlys og tåkebaklys og hva du gjør ved en viltpåkjørsel. 1000 spørsmål.",
      "3 mm mønster om vinteren, 1,6 mm om sommeren", "Mønsterdybde, piggdekkperioden, når du blender ned, hvor fort du kan kjøre i tåke og hvilke viltpåkjørsler du skal melde.",
      "Dekk, føre, lys og viltpåkjørsler",
      ["Om vinteren skal dekkene ha minst <b>3 mm</b> mønster, om sommeren minst <b>1,6 mm</b>. Piggdekk er på Østlandet tillatt fra <b>1. november</b> til første søndag etter 2. påskedag.",
       "Du kjører alltid med lys. I mørket bruker du <b>nærlys</b>, og <b>fjernlys</b> når du ikke blender noen. Tåkebaklys bare når sikten er sterkt nedsatt.",
       "Ved en <b>viltpåkjørsel</b> med for eksempel elg eller rådyr setter du ut varseltrekanten, merker stedet og ringer politiet."],
      [("Du ser 40 meter i tåke. Hvor fort kan du kjøre?", ["I 50 km/t: 14 + 13 ≈ 27 m", "I 60 km/t: 17 + 18 ≈ 35 m", "I 70 km/t: 19 + 25 ≈ 44 m, for langt"], "60 km/t")],
      ["Beholde fjernlyset når du møter en bil.", "Kjøre med 2 mm mønster i januar.", "Kjøre videre etter å ha kjørt på et rådyr."],
      [("Når kan jeg bruke piggdekk?", "Sør for Nordland fra 1. november til og med første søndag etter 2. påskedag, og ellers når det er vinterføre."),
       ("Hva gjør jeg hvis jeg har kjørt på et dyr som løp videre?", "Merk stedet og ring politiet. De sender et ettersøksekvipasje.")],
      dict(qa=W_QA, tf=W_TF, topic="vinter, mørke og vilt"),
      [(12, ctx(tread, GEN2)), (12, ctx(winter, GEN2)), (14, ctx(wildlife, WX)), (10, ctx(lamp, GEN2)), (14, ctx(fogspeed, GEN2)), (14, ctx(ice, GEN2))]),
    U("bilen-barn-og-ulykker", 12, "Bilbelte, barn i bilen, førstehjelp og trafikkulykker", "Bilen, barn og ulykker",
      "Teoriprøven klasse B: bilbelte, barnesete og kollisjonspute, sikre–varsle–hjelpe, hjerte-lungeredning, varseltrekant og refleksvest og økonomisk kjøring. 1000 spørsmål.",
      "Barn under 135 cm: barnesete eller beltepute", "Hvem som har ansvaret for barnas sikring, regelen om kollisjonsputen, førstehjelp og hva du plikter ved en ulykke.",
      "Sikringsutstyr, barn i bil, førstehjelp og plikter ved trafikkulykke",
      ["<b>Føreren</b> har ansvaret for at barn under 15 år er sikret. Barn under <b>135 cm</b> skal ha barnesete eller beltepute.",
       "Barn lavere enn <b>140 cm</b> får ikke sitte foran en aktivert kollisjonspute.",
       "Ved en ulykke: <b>sikre, varsle, hjelpe</b>. Ring <b>113</b> for ambulanse og gi HLR med 30 kompresjoner og 2 innblåsninger."],
      [("Et barn som er 130 cm, skal sitte i baksetet. Hva trengs?", ["Barnet er lavere enn 135 cm"], "Barnesete eller beltepute")],
      ["La et lite barn sitte foran en aktivert kollisjonspute.", "Kjøre videre fra en ulykke fordi skaden virker liten.", "Sette varseltrekanten rett bak bilen."],
      [("Hvem får bot hvis et barn ikke er sikret?", "Føreren har ansvaret for barn under 15 år."),
       ("Hva gjør jeg først ved en ulykke?", "Sikre skadestedet, slik at verken du eller de skadde blir utsatt for mer fare, for eksempel fra trafikk eller brann.")],
      dict(qa=B_QA, tf=B_TF, topic="bilen, barn og ulykker"),
      [(18, ctx(child, GEN2)), (14, ctx(crash, GEN2)), (14, ctx(abc, GEN2)), (14, ctx(fuel, GEN2))]),
]
