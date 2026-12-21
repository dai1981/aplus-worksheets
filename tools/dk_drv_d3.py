# -*- coding: utf-8 -*-
"""Teoriprøven kategori B, del 3: kørekort, ledsager og klip, alkohol, narko, mobil og træthed, vinter, mørke og vildt,
bilen, børn og ulykker (drv.py dk foereren-og-sikkerhed)."""
import drv
from dk_drv_d1 import ctx, pick3, GEN, WX, stop_dist
from dk_drv_d2 import num
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("dk", *a, **k)


GEN2 = [g for g in GEN if "øvelseskør" not in g] + ["Du kører til en fødselsdagsfest.", "Du kører hjem fra træning.", "Du kører din bedstemor til supermarkedet.",
                                                   "Du kører i dine forældres bil.", "Du kører til dit fritidsjob."]


def d(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "") if isinstance(x, float) else str(x)


# ================================================================ kørekort, ledsager og klip
K_QA = [
    ("Fra hvilken alder kan du få kørekort til kategori B?", "17 år", ["16 år", "18 år", "21 år"],
     "Du kan få kørekort til kategori B, når du er fyldt 17 år."),
    ("Hvornår må en 17-årig køre alene uden ledsager?", "Mellem klokken 5 og 20", ["Hele døgnet", "Aldrig", "Kun i weekenderne"],
     "En 17-årig må køre alene mellem klokken 5 og 20. Mellem klokken 20 og 5 skal der være en ledsager med."),
    ("Hvor gammel skal en ledsager for en 17-årig mindst være?", "24 år", ["18 år", "21 år", "30 år"],
     "Ledsageren skal være fyldt 24 år, have haft kørekort til kategori B i mindst 5 år og ikke have fået frakendt førerretten de seneste 5 år."),
    ("Hvor længe skal ledsageren mindst have haft kørekort til kategori B?", "I mindst 5 år", ["I mindst 1 år", "I mindst 3 år", "I mindst 10 år"],
     "Ledsageren skal have haft kørekort til kategori B i mindst 5 år."),
    ("Må en 17-årig med kørekort køre bil i udlandet?", "Nej, kun i Danmark", ["Ja, i hele EU", "Ja, med en ledsager", "Ja, i Norden"],
     "Indtil du fylder 18 år, gælder dit kørekort kun i Danmark."),
    ("Hvilke dele er en fast del af køreuddannelsen til kategori B?", "Manøvrebane, køreteknisk anlæg (glatbane) og førstehjælp",
     ["Kun køretimer på vej", "Et kursus i motorlære", "Ingen kurser, kun prøverne"],
     "Uddannelsen har teori, køretimer, manøvrebane, et kursus på køreteknisk anlæg (glatbane) og et kursus i færdselsrelateret førstehjælp."),
    ("Hvad lærer du på det køretekniske anlæg (glatbanen)?", "Hvor lang bremselængden bliver på glat føre, og hvorfor farten skal tilpasses",
     ["Hvordan motoren er bygget", "Hvordan du parallelparkerer", "Hvordan du skifter dæk"],
     "På glatbanen oplever du, hvor let du mister grebet, og hvor lang bremselængden bliver på glat vej."),
    ("Hvor mange billeder har teoriprøven til kategori B?", "25", ["20", "30", "45"],
     "Teoriprøven består af 25 billeder med i alt 50 spørgsmål. Du må højst have 5 fejl."),
    ("Hvor mange fejl må du højst have for at bestå teoriprøven?", "5", ["3", "8", "10"],
     "Du må højst have 5 fejl. Med 6 fejl eller flere er prøven ikke bestået."),
    ("Hvad sker der, hvis du som ny bilist får 2 klip inden for de første 3 år?", "Du får kørselsforbud og skal bestå en ny teori- og køreprøve",
     ["Du får kun en advarsel", "Du skal betale en højere bøde", "Der sker ingenting"],
     "I de første 3 år med kørekort giver 2 klip kørselsforbud. Du skal så tage et særligt kursus og bestå en ny teoriprøve og køreprøve."),
    ("Hvor mange klip inden for 3 år giver betinget frakendelse for en erfaren bilist?", "3 klip", ["2 klip", "5 klip", "10 klip"],
     "Får du 3 klip inden for 3 år, mister du førerretten betinget og skal bestå en kontrollerende køreprøve."),
    ("Hvilken forsikring skal en bil på vejen have?", "Ansvarsforsikring", ["Kaskoforsikring", "Rejseforsikring", "Indboforsikring"],
     "Alle motorkøretøjer i brug skal have ansvarsforsikring. Den dækker skader på personer og på andres ting."),
    ("Hvor længe gælder et nyt kørekort til kategori B?", "15 år", ["5 år", "10 år", "Hele livet"],
     "Et kørekort til kategori B udstedes for 15 år ad gangen og skal så fornyes."),
]
K_TF = [
    "kørekort til kategori B kan du få, når du er fyldt [17|16|18|21] år",
    "en 17-årig må køre alene mellem klokken [5 og 20|7 og 22|6 og 18|8 og 24]",
    "en ledsager for en 17-årig skal være fyldt [24|18|21|30] år",
    "en ledsager skal have haft kørekort til kategori B i mindst [5|1|2|10] år",
    "indtil du fylder 18 år, gælder kørekortet kun i [Danmark|EU|Norden|hele verden]",
    "teoriprøven har [25|20|30|45] billeder",
    "til teoriprøven må du højst have [5|3|8|10] fejl",
    "i de første [3|1|2|5] år med kørekort giver 2 klip kørselsforbud",
    "3 klip inden for 3 år giver [betinget frakendelse|en advarsel|ubetinget frakendelse i 10 år|ingenting]",
    "en bil på vejen skal have [ansvarsforsikring|kaskoforsikring|rejseforsikring|indboforsikring]",
    "et kørekort til kategori B gælder i [15|5|10|50] år ad gangen",
    ("du skal have kørekortet med, når du kører", "du behøver aldrig at have kørekortet med"),
    ("køreuddannelsen indeholder et kursus i førstehjælp", "køreuddannelsen indeholder ingen førstehjælp"),
]


def supervisor(R, lv):
    age = R.choice([20, 21, 22, 23, 24, 25, 28, 35, 45, 62])
    yrs = R.choice([2, 3, 4, 5, 6, 8, 20])
    yrs = min(yrs, age - 18)
    clean = R.random() < 0.8
    ok = age >= 24 and yrs >= 5 and clean
    why = []
    if age < 24:
        why.append("ledsageren er under 24 år")
    if yrs < 5:
        why.append("ledsageren har haft kørekort i mindre end 5 år")
    if not clean:
        why.append("ledsageren har fået frakendt førerretten inden for de seneste 5 år")
    a = "Ja, alle kravene er opfyldt" if ok else "Nej, fordi " + why[0]
    w = ["Ja, alle kravene er opfyldt", "Nej, fordi ledsageren er under 24 år", "Nej, fordi ledsageren har haft kørekort i mindre end 5 år",
         "Nej, fordi ledsageren har fået frakendt førerretten inden for de seneste 5 år", "Nej, fordi ledsageren skal være kørelærer"]
    w = pick3(R, w, a)
    who = R.choice(["Din moster", "Din far", "Din nabo", "Din storebror", "Din mor", "Din farmor"])
    return item("Du er 17 år og vil køre klokken 22. %s er %d år og har haft kørekort til kategori B i %d år%s. Kan vedkommende være din ledsager?"
                % (who, age, yrs, "" if clean else ", men fik frakendt førerretten for to år siden"), a, w,
                "Ledsageren skal være fyldt 24 år, have haft kørekort til kategori B i mindst 5 år og ikke have fået frakendt førerretten de seneste 5 år.")


def score(R, lv):
    wrong = R.choice(list(range(0, 11)))
    ok = wrong <= 5
    a = "Ja, du må højst have 5 fejl" if ok else "Nej, du må højst have 5 fejl"
    w = ["Ja, du må højst have 5 fejl", "Nej, du må højst have 5 fejl", "Ja, du må have op til 10 fejl", "Nej, alt skal være rigtigt"]
    w = [x for x in w if x != a]
    return item("Til teoriprøven har du %d fejl ud af 50 spørgsmål. Har du bestået?" % wrong, a, w,
                "Grænsen er højst 5 fejl. Du har %d fejl og har %s." % (wrong, "bestået" if ok else "ikke bestået endnu"))


def alone(R, lv):
    h = R.choice([4, 5, 6, 7, 12, 15, 18, 19, 20, 21, 23, 0, 2])
    if h in (5, 20):
        return None
    ok = 5 <= h < 20
    a = "Ja, mellem klokken 5 og 20 må du køre alene" if ok else "Nej, mellem klokken 20 og 5 skal du have en ledsager med"
    w = [x for x in ["Ja, mellem klokken 5 og 20 må du køre alene", "Nej, mellem klokken 20 og 5 skal du have en ledsager med",
                     "Ja, du må altid køre alene", "Nej, en 17-årig må aldrig køre alene"] if x != a]
    return item("Du er 17 år og har lige fået kørekort. Klokken er %d.%02d, og du vil køre alene hjem. Må du det?" % (h, R.choice([0, 15, 30, 45])), a, w,
                "En 17-årig med kørekort må køre alene mellem klokken 5 og 20. Mellem klokken 20 og 5 skal der være en godkendt ledsager med.")


def klip(R, lv):
    new = R.random() < 0.5
    n = R.choice([1, 2, 3]) if not new else R.choice([1, 2])
    if new:
        a = "Kørselsforbud, og du skal bestå en ny teori- og køreprøve" if n >= 2 else "Ingen frakendelse endnu, men du har nu 1 klip"
    else:
        a = "Betinget frakendelse og en kontrollerende køreprøve" if n >= 3 else "Ingen frakendelse endnu, men du har nu %d klip" % n
    w = pick3(R, ["Kørselsforbud, og du skal bestå en ny teori- og køreprøve", "Betinget frakendelse og en kontrollerende køreprøve",
                  "Ingen frakendelse endnu, men du har nu %d klip" % n, "Ubetinget frakendelse i 10 år", "Kun en skriftlig advarsel"], a)
    txt = "Du har haft kørekort i 1 år" if new else "Du har haft kørekort i 12 år"
    return item("%s. Inden for de seneste 3 år har du fået %d klip. Hvad er følgen?" % (txt, n), a, w,
                "I de første 3 år med kørekort giver 2 klip kørselsforbud. Ellers giver 3 klip inden for 3 år betinget frakendelse.")


def inspection(R, lv):
    k = R.randrange(3)
    if k == 2:
        yrs = R.choice([2, 3, 4])
        a = "Ja, første syn skal ske 4 år efter første registrering" if yrs == 4 else "Nej, første syn skal ske 4 år efter første registrering"
        w = [x for x in ["Ja, første syn skal ske 4 år efter første registrering", "Nej, første syn skal ske 4 år efter første registrering",
                         "Ja, en ny bil skal synes hvert år", "Nej, en personbil skal aldrig synes"] if x != a]
        return item("Din bil blev registreret første gang for %d år siden og har aldrig været til syn. Er det tid til første syn nu?" % yrs, a, w,
                    "En ny personbil skal til syn første gang 4 år efter første registrering og derefter hvert andet år.")
    q = ["Hvornår skal en ny personbil til syn første gang?", "Hvor ofte skal en personbil til syn efter det første syn?"][k]
    a = ["4 år efter første registrering", "Hvert andet år"][k]
    w = [x for x in ["4 år efter første registrering", "Hvert andet år", "Hvert år fra første dag", "Hvert femte år", "Kun når den skal sælges"] if x != a]
    R.shuffle(w)
    return item(q, a, w[:3], "En ny personbil skal til syn første gang 4 år efter første registrering og derefter hvert andet år.")


# ================================================================ alkohol, narko, mobil og træthed
A_QA = [
    ("Hvilken promillegrænse gælder for de fleste bilister i Danmark?", "0,5 promille", ["0,2 promille", "0,8 promille", "1,0 promille"],
     "Grænsen er 0,5 promille i blodet eller 0,25 milligram pr. liter udåndingsluft."),
    ("Hvilken promillegrænse gælder for nye bilister i de første 3 år?", "0,2 promille", ["0,5 promille", "0,0 promille", "0,8 promille"],
     "I de første 3 år med kørekort er grænsen 0,2 promille (0,1 mg/l udåndingsluft)."),
    ("Hvad sker der som hovedregel, hvis du kører med mellem 0,5 og 1,2 promille?", "Du får en bøde og betinget frakendelse af kørekortet",
     ["Du får kun en advarsel", "Ingenting, grænsen er 1,2 promille", "Du får kun et klip"],
     "Over 0,5 promille får du en bøde og betinget frakendelse. Over 1,2 promille bliver frakendelsen ubetinget."),
    ("Hvad gælder for narkotika, når du kører?", "Det er forbudt at køre med euforiserende stoffer i blodet, også hvis du ikke føler dig påvirket",
     ["Der er ingen regler", "Det er kun forbudt om natten", "Det er tilladt i små mængder"],
     "Der er nultolerance over for euforiserende stoffer i trafikken. Det er nok, at stoffet kan måles i blodet."),
    ("Hvordan er medicin, der kan påvirke evnen til at køre bil, mærket?", "Med en rød advarselstrekant på pakningen", ["Med en grøn cirkel", "Med et blåt kryds", "Den er ikke mærket"],
     "Medicin, der kan påvirke evnen til at køre bil, har en rød advarselstrekant på pakningen. Læs indlægssedlen."),
    ("Hvor meget alkohol forbrænder kroppen cirka i timen?", "Cirka 0,1 gram pr. kilo kropsvægt", ["Cirka 1 gram pr. kilo kropsvægt", "En hel genstand på 10 minutter", "Ingenting, alkoholen bliver i kroppen"],
     "En tommelfingerregel er, at kroppen forbrænder cirka 0,1 gram alkohol pr. kilo kropsvægt i timen. Kaffe, kold bruser eller mad gør det ikke hurtigere."),
    ("Må du holde mobilen i hånden, mens du kører?", "Nej, det er forbudt", ["Ja, hvis du kører langsomt", "Ja, når du holder i kø", "Ja, hvis samtalen er kort"],
     "Det er forbudt at bruge en håndholdt mobiltelefon under kørsel, også når du holder stille i kø. Det giver en bøde på 1.500 kr. og et klip."),
    ("Er det sikkert at tale i mobil med håndfri?", "Det er tilladt, men det tager stadig opmærksomhed", ["Ja, det tager ingen opmærksomhed", "Nej, det er altid forbudt", "Ja, men kun på motorvej"],
     "Håndfri er tilladt, men samtalen tager stadig opmærksomhed. Undgå krævende samtaler i svær trafik."),
    ("Hvad er den bedste måde at komme af med træthed bag rattet?", "At standse et sikkert sted og sove en lur", ["At åbne vinduet", "At skrue op for radioen", "At drikke kaffe og køre videre med det samme"],
     "Det eneste, der hjælper mod træthed, er søvn. Åbent vindue og høj musik hjælper kun kort."),
    ("Hvor ofte bør du holde pause på en lang køretur?", "Cirka hver anden time", ["Hver sjette time", "Hvert tiende minut", "Kun når du tanker"],
     "Hold en pause cirka hver anden time, så du holder dig frisk."),
    ("Hvad sker der med reaktionsevnen, når du har drukket alkohol?", "Den bliver dårligere, og du tager større chancer", ["Den bliver bedre", "Den påvirkes ikke", "Den bliver bedre, men synet dårligere"],
     "Alkohol gør, at du reagerer senere, ser dårligere og tager større chancer, allerede ved lave promiller."),
    ("Hvad gælder dagen efter en fest, hvor du har drukket meget?", "Du kan stadig have alkohol i blodet og være over grænsen", ["Du er altid ædru efter en nats søvn", "Et bad gør dig ædru", "Kaffe gør, at du må køre"],
     "Alkohol forbrændes langsomt. Efter meget alkohol kan du stadig være påvirket næste morgen."),
]
A_TF = [
    "promillegrænsen for de fleste bilister i Danmark er [0,5|0,2|0,8|1,0] promille",
    "for nye bilister i de første 3 år er grænsen [0,2|0,5|0,8|1,0] promille",
    "over [1,2|0,5|0,2|3,0] promille bliver frakendelsen ubetinget",
    "0,25 mg alkohol pr. liter udåndingsluft svarer til [0,5|0,2|1,2|2,0] promille",
    "medicin, der kan påvirke kørslen, har en [rød advarselstrekant|grøn cirkel|blå firkant|gul stjerne] på pakningen",
    "kroppen forbrænder cirka [0,1|1|0,01|2] gram alkohol pr. kilo kropsvægt i timen",
    "at holde mobilen i hånden, mens du kører, er [forbudt|tilladt|tilladt i kø|tilladt for rødt lys]",
    "brug af håndholdt mobil under kørsel giver en bøde og [et klip|ingen klip|tre klip|ubetinget frakendelse]",
    "på en lang tur bør du holde pause cirka [hver anden time|hver sjette time|hvert tiende minut|hver tolvte time]",
    "mod træthed hjælper kun [søvn|kaffe|åbent vindue|høj musik]",
    ("alkohol og narkotika sammen er ekstra farligt", "alkohol og narkotika ophæver hinandens virkning"),
    ("du kan være over promillegrænsen morgenen efter en fest", "efter en nats søvn er du altid ædru"),
]


def burn(R, lv):
    kg = R.choice([50, 60, 70, 80, 90, 100])
    glasses = R.choice([1, 2, 3, 4, 5, 6])
    g = glasses * 12
    h = g / (0.1 * kg)
    hr = round(h * 2) / 2
    unit = lambda x: "time" if x == 1 else "timer"
    a = "Cirka %s %s" % (d(float(hr)), unit(hr))
    alts = {round(h) + 3, glasses * 1.0, hr * 2, round(hr / 2 * 2) / 2 if hr >= 2 else hr + 2}
    w = ["Cirka %s %s" % (d(float(x)), unit(x)) for x in sorted(alts) if abs(x - hr) > 0.9 and x > 0]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("Du vejer %d kg og har drukket %d genstande, altså cirka %d gram alkohol. Hvor lang tid tager det cirka, før kroppen har forbrændt det hele? "
                "Regn med 0,1 gram pr. kilo kropsvægt i timen." % (kg, glasses, g), a, w[:3],
                "Kroppen forbrænder 0,1 × %d = %s gram i timen. %d ÷ %s ≈ %s %s." % (kg, d(float(0.1 * kg)), g, d(float(0.1 * kg)), d(float(hr)), unit(hr)))


LIMIT_A = ["Ja, det er under grænsen på 0,5 promille, men alkoholen påvirker dig alligevel", "Nej, det er over grænsen, og du får betinget frakendelse",
           "Nej, og over 1,2 promille får du ubetinget frakendelse", "Nej, og over 2,0 promille kan bilen også blive konfiskeret"]


def limit(R, lv):
    prom = R.choice([0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.4, 1.6, 1.8, 2.2, 2.5])
    if prom < 0.5:
        a = LIMIT_A[0]
    elif prom <= 1.2:
        a = LIMIT_A[1]
    elif prom <= 2.0:
        a = LIMIT_A[2]
    else:
        a = LIMIT_A[3]
    w = [x for x in LIMIT_A + ["Ja, grænsen er 0,8 promille"] if x != a]
    R.shuffle(w)
    p = ("%.2f" % prom).rstrip("0").rstrip(".").replace(".", ",")
    yrs = R.choice([6, 9, 15, 25])
    return item("Du har haft kørekort i %d år. En blodprøve viser %s promille alkohol. Må du køre?" % (yrs, p), a, w[:3],
                "Grænsen er 0,5 promille. Mellem 0,5 og 1,2 promille får du betinget frakendelse, over 1,2 promille ubetinget frakendelse, "
                "og over 2,0 promille bliver straffen hårdere. Også under grænsen påvirker alkoholen din kørsel.")


def newlimit(R, lv):
    prom = R.choice([0.1, 0.15, 0.25, 0.3, 0.4, 0.45])
    new = R.random() < 0.6
    if new:
        ok = prom <= 0.2
        lim = "0,2"
    else:
        ok = prom <= 0.5
        lim = "0,5"
    a = ("Ja, grænsen for dig er %s promille" if ok else "Nej, grænsen for dig er %s promille") % lim
    w = [x for x in ["Ja, grænsen for dig er 0,2 promille", "Nej, grænsen for dig er 0,2 promille", "Ja, grænsen for dig er 0,5 promille",
                     "Nej, grænsen for dig er 0,5 promille"] if x != a]
    p = ("%.2f" % prom).rstrip("0").rstrip(".").replace(".", ",")
    return item("Du har haft kørekort i %s. En blodprøve viser %s promille. Er du inden for grænsen?" % ("1 år" if new else "8 år", p), a, w,
                "I de første 3 år med kørekort er grænsen 0,2 promille, ellers 0,5 promille.")


def breath(R, lv):
    mg = R.choice([0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.55, 0.7, 0.9, 1.1])
    if mg < 0.25:
        a = "Under grænsen på 0,5 promille, men du kan alligevel være påvirket"
    elif mg <= 0.60:
        a = "Over 0,5 promille, og du får betinget frakendelse"
    elif mg <= 1.0:
        a = "Over 1,2 promille, og du får ubetinget frakendelse"
    else:
        a = "Over 2,0 promille, og bilen kan blive konfiskeret"
    w = [x for x in ["Under grænsen på 0,5 promille, men du kan alligevel være påvirket", "Over 0,5 promille, og du får betinget frakendelse",
                     "Over 1,2 promille, og du får ubetinget frakendelse", "Over 2,0 promille, og bilen kan blive konfiskeret"] if x != a]
    p = ("%.2f" % mg).replace(".", ",")
    return item("Du har haft kørekort i mange år. En udåndingsprøve viser %s milligram alkohol pr. liter udåndingsluft. Hvad gælder?" % p, a, w,
                "0,25 mg/l udåndingsluft svarer til 0,5 promille, 0,6 mg/l til 1,2 promille og 1,0 mg/l til 2,0 promille.")


def blind(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110, 130])
    t = R.choice([1, 2, 3, 4])
    m = round(v / 3.6 * t)
    a = "Cirka %d meter" % m
    w = ["Cirka %d meter" % x for x in sorted({round(v / 3.6), m * 2, max(5, m // 2), m + 15, round(v * t / 10)}) if x != m]
    R.shuffle(w)
    return item("Du kører %d km/t og kigger på mobilen i %d sekund%s. Hvor langt kører du uden at se på vejen?" % (v, t, "" if t == 1 else "er"),
                a, w[:3], "%d km/t er cirka %s meter i sekundet (%d ÷ 3,6). Gange %d giver cirka %d meter i blinde." % (v, d(round(v / 3.6, 1)), v, t, m))


def pauses(R, lv):
    hrs = R.choice([3, 4, 5, 6, 7, 8, 9, 10])
    n = max(1, -(-hrs // 2) - 1)
    a = "%d %s" % (n, "pause" if n == 1 else "pauser")
    w = ["%d %s" % (x, "pause" if x == 1 else "pauser") for x in sorted({0, n + 1, n + 2, hrs, max(1, n - 1)}) if x != n]
    R.shuffle(w)
    return item("Du kører %d timer til et sommerhus i Sverige og holder pause cirka hver anden time. Hvor mange pauser holder du mindst undervejs?" % hrs, a, w[:3],
                "En pause cirka hver anden time: på %d timers kørsel bliver det mindst %d." % (hrs, n))


PHONE = [("Du holder stille for rødt lys og vil læse en besked.", "Lade være, fordi du ikke må holde mobilen i hånden under kørsel"),
         ("Navigationen sidder i en holder, og du vil tjekke vejen.", "Et hurtigt blik er tilladt, men ikke med mobilen i hånden"),
         ("Du holder i kø på motorvejen, og mobilen ringer.", "Ikke svare med mobilen i hånden, men bruge håndfri eller ringe tilbage senere"),
         ("Du vil svare på en vigtig besked.", "Først standse et sikkert sted"),
         ("Din passager vil vise dig noget på sin mobil.", "Ikke kigge, men holde blikket på vejen")]


def phone(R, lv):
    sit, a = R.choice(PHONE)
    w = pick3(R, [x[1] for x in PHONE] + ["Skrive hurtigt, det er tilladt, når du kører langsomt", "Lægge mobilen i skødet og skrive"], a)
    return item("%s Hvad er rigtigt?" % sit, a, w, "Det er forbudt at holde mobilen i hånden under kørsel, også når du holder stille i trafikken.")


TIRED = [("Du gaber hele tiden, og øjenlågene føles tunge.", "Standse et sikkert sted og hvile eller sove en lur"),
         ("Du har kørt i tre timer uden pause.", "Holde en pause"),
         ("Du har taget medicin med rød advarselstrekant.", "Ikke køre og læse indlægssedlen"),
         ("Du har drukket to øl og skal hjem.", "Lade bilen stå og komme hjem på en anden måde"),
         ("Du kan ikke huske de sidste kilometer.", "Standse ved første sikre sted, fordi du sandsynligvis er for træt")]


def tired(R, lv):
    sit, a = R.choice(TIRED)
    w = pick3(R, [x[1] for x in TIRED] + ["Åbne vinduet og køre videre", "Skrue op for musikken og køre videre", "Drikke stærk kaffe og køre videre med det samme"], a)
    return item("%s Hvad gør du?" % sit, a, w, "Det er farligt at køre træt, påvirket eller ukoncentreret. Stands, hvil, eller lad bilen stå.")


def widmark(R, lv):
    kg = R.choice([55, 60, 70, 80, 90])
    glasses = R.choice([2, 3, 4, 5])
    g = glasses * 12
    prom = g / (kg * 0.7)
    p = round(prom, 1)
    if p == 0.5 or p < 0.1:
        return None
    a = "Cirka %s promille" % d(float(p))
    w = ["Cirka %s promille" % d(float(x)) for x in sorted({round(p / 2, 1), round(p * 2, 1), round(p + 0.3, 1), round(g / kg, 1)}) if abs(x - p) > 0.05 and x > 0]
    w = list(dict.fromkeys(w))
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item("En person, der vejer %d kg, drikker %d genstande (12 gram alkohol hver) på kort tid. Hvor høj bliver promillen cirka? "
                "Brug tommelfingerreglen gram alkohol ÷ (kropsvægt × 0,7)." % (kg, glasses), a, w[:3],
                "%d × 12 = %d gram. %d ÷ (%d × 0,7) ≈ %s promille, altså %s grænsen på 0,5 promille." % (glasses, g, g, kg, d(float(p)), "over" if p > 0.5 else "under"))


# ================================================================ vinter, mørke og vildt
W_QA = [
    ("Hvilken mindste mønsterdybde skal dækkene på en personbil have?", "1,6 mm", ["3 mm", "0,5 mm", "4 mm"],
     "Mønsterdybden skal være mindst 1,6 mm hele året. Til vinterkørsel anbefales mere, gerne mindst 3 mm."),
    ("Er vinterdæk påbudt i Danmark?", "Nej, men de anbefales til vinterkørsel", ["Ja, fra 1. november", "Ja, hele året", "Ja, kun i Jylland"],
     "Der er ikke krav om vinterdæk i Danmark, men de giver bedre greb på sne og is."),
    ("Hvornår må du bruge pigdæk i Danmark?", "Fra 1. november til 15. april", ["Hele året", "1. december–31. marts", "Kun i januar og februar"],
     "Pigdæk er tilladt fra 1. november til 15. april."),
    ("Hvilket lys skal bilen have tændt om dagen?", "Kørelys eller nærlys, hele døgnet", ["Intet lys om dagen", "Kun parkeringslys", "Tågelys"],
     "I Danmark skal du altid køre med lys, også om dagen."),
    ("Hvornår skal du skifte fra fjernlys til nærlys?", "Når du møder eller kører tæt bag et andet køretøj", ["Kun i byzone", "Aldrig, fjernlys er altid bedst", "Kun når det regner"],
     "Fjernlys blænder andre. Skift til nærlys, når du møder trafik, kører tæt bag nogen, eller når gående og cyklister kan blive blændet."),
    ("Hvornår må du bruge tågebaglygten?", "Kun når udsynet er stærkt nedsat af tåge, sne eller kraftig regn", ["Altid når det er mørkt", "Når det regner lidt", "Når du har påhængsvogn"],
     "Tågebaglygten er meget kraftig og blænder den, der kører bag dig. Brug den kun, når udsynet er stærkt nedsat."),
    ("Hvor kan der være glat, selv om resten af vejen er tør?", "På broer og i skyggefulde partier", ["På lige strækninger i solen", "I tunneler om sommeren", "På ny asfalt i varmen"],
     "Broer køles hurtigere ned end jorden, og skyggefulde steder tør senere op. Der kan være glat, selv om resten af vejen er tør."),
    ("Hvilke dyr skal du ringe til politiet om, hvis du har påkørt dem?", "Hjortevildt som rådyr, krondyr og dådyr", ["Kun krondyr", "Alle dyr, også mus", "Ingen dyr, du kan køre videre"],
     "Påkører du hjortevildt, skal du ringe til politiet på 114, også hvis dyret løber videre, så en schweisshundefører kan finde det."),
    ("Hvad gør du efter at have påkørt et rådyr?", "Sætter advarselstrekanten op, markerer stedet og ringer til politiet på 114", ["Kører videre, hvis bilen virker", "Tager dyret med hjem", "Prøver selv at finde dyret"],
     "Advar trafikken, marker stedet, og ring til politiet, så en schweisshundefører kan komme. Gå ikke hen til et såret dyr."),
    ("Hvordan virker en bil med ABS ved kraftig opbremsning?", "Du kan bremse hårdt og stadig styre", ["Bremselængden bliver altid kortere på is", "Du skal pumpe med bremsen", "Den virker kun på tør vej"],
     "Med ABS låser hjulene ikke, og du kan styre, mens du bremser hårdt. Bremselængden på is bliver alligevel lang."),
    ("Hvorfor skal du sænke farten i tusmørket på landevejen?", "Udsynet er dårligere, og vildtet er meget i bevægelse", ["Fordi det er forbudt at køre hurtigt", "Fordi motoren kører dårligere", "Fordi der er mere trafik"],
     "I tusmørket ser du dårligere, og dyrene er meget i bevægelse. Med lavere fart når du at standse."),
    ("Hvad skal du gøre, før du kører en kold vintermorgen?", "Fjerne sne og is fra alle ruder, lygter og taget", ["Kun skrabe et lille hul i forruden", "Køre hurtigt for at varme bilen op", "Bruge vinduesviskerne på isen"],
     "Du skal have frit udsyn gennem alle ruder. Fjern også sne fra taget, så den ikke blæser ud over andre eller glider ned på forruden."),
]
W_TF = [
    "dækkene skal mindst have [1,6|3|0,5|4] mm mønster",
    "vinterdæk er i Danmark [ikke påbudt|påbudt fra 1. november|påbudt hele året|forbudt]",
    "pigdæk er tilladt fra [1. november|1. oktober|1. december|15. november] til 15. april",
    "i Danmark skal du køre med lys [hele døgnet|kun om natten|kun i tunneler|kun om vinteren]",
    "du skifter til nærlys, når du [møder et køretøj|kører på en tom vej|holder parkeret|kører i dagslys]",
    "tågebaglygten må du kun bruge, når udsynet er [stærkt nedsat|lidt dårligere|godt|mørkt men klart]",
    "der bliver ofte glat først på [broer|lige strækninger i solen|tankstationer|parkeringspladser]",
    "påkørsel af et rådyr skal du melde til [politiet på 114|kommunen|bilforhandleren|ingen]",
    "vildtet er mest i bevægelse [ved daggry og i tusmørket|midt på dagen|kun om vinteren|kun i weekenderne]",
    ("med ABS kan du styre, mens du bremser hårdt", "med ABS bliver bremselængden altid kort, også på is"),
    ("påkørsel af hjortevildt skal meldes til politiet", "påkørsel af et rådyr behøver du ikke at melde"),
]
TREAD = [(1.2, "juli"), (1.6, "juli"), (2.0, "januar"), (2.5, "januar"), (3.0, "januar"), (1.4, "januar"), (1.0, "oktober"), (2.8, "april"), (4.0, "juli"), (1.5, "december")]


def tread(R, lv):
    mm, month = R.choice(TREAD)
    ok = mm >= 1.6
    a = "Ja, kravet er mindst 1,6 mm hele året" if ok else "Nej, kravet er mindst 1,6 mm hele året"
    w = [x for x in ["Ja, kravet er mindst 1,6 mm hele året", "Nej, kravet er mindst 1,6 mm hele året", "Ja, mønsterdybden er ligegyldig",
                     "Nej, om vinteren kræves mindst 3 mm" if month in ("januar", "december") else "Nej, kravet er mindst 5 mm"] if x != a]
    return item("Dine dæk har %s mm mønster. Må du køre med dem i %s?" % (d(mm), month), a, w,
                "Kravet er mindst 1,6 mm mønster hele året. Til vinterkørsel anbefales mindst 3 mm, men det er ikke et krav.")


DATES = [("20. oktober", False), ("15. november", True), ("10. december", True), ("20. januar", True), ("1. marts", True), ("10. april", True),
         ("1. maj", False), ("1. juli", False), ("1. september", False)]


def winter(R, lv):
    date, ok = R.choice(DATES)
    a = "Ja, pigdæk er tilladt i denne periode" if ok else "Nej, pigdæk er tilladt fra 1. november til 15. april"
    w = pick3(R, ["Ja, pigdæk er tilladt i denne periode", "Nej, pigdæk er tilladt fra 1. november til 15. april",
                  "Ja, pigdæk er tilladt hele året", "Nej, pigdæk er aldrig tilladt i Danmark", "Kun hvis der ligger sne på vejen"], a)
    return item("Det er %s. Må du køre med pigdæk?" % date, a, w, "I Danmark er pigdæk tilladt fra 1. november til 15. april.")


ANIMALS = [("et rådyr", True), ("en kronhjort", True), ("en dåhjort", True), ("en sikahjort", True), ("et rådyr, der løber videre ind i skoven", True),
           ("en fasan", False), ("en due", False), ("en krage", False), ("en solsort", False)]


def wildlife(R, lv):
    an, must = R.choice(ANIMALS)
    a = "Ja, du skal ringe til politiet på 114" if must else "Nej, det skal ikke meldes"
    w = [x for x in ["Ja, du skal ringe til politiet på 114", "Nej, det skal ikke meldes",
                     "Ja, men kun til forsikringsselskabet", "Nej, ingen påkørsler af vildt skal meldes"] if x != a]
    return item("Du påkører %s på en landevej. Skal du melde det til politiet?" % an, a, w,
                "Påkørsel af hjortevildt som rådyr, krondyr, dådyr og sikahjort skal meldes til politiet på 114, også hvis dyret løber videre. "
                "Marker stedet, så schweisshunden kan finde dyret.")


LAMP = [("En bil kommer imod dig på en mørk landevej.", "Nærlys"), ("Du kører i mørke 50 meter bag en anden bil.", "Nærlys"),
        ("Du kører på en mørk vej uden anden trafik.", "Fjernlys er fint"), ("Det er mørkt, og du kører i byzone med gadelys.", "Nærlys"),
        ("Der er tæt tåge, og du kan kun se 30 meter.", "Nærlys og tågebaglygte"), ("Det regner kraftigt i dagslys.", "Nærlys"),
        ("En cyklist nærmer sig på en mørk vej.", "Nærlys")]


def lamp(R, lv):
    sit, a = R.choice(LAMP)
    w = [x for x in ["Nærlys", "Fjernlys er fint", "Nærlys og tågebaglygte", "Kun parkeringslys", "Tågebaglygte uden nærlys"] if x != a]
    R.shuffle(w)
    return item("%s Hvilket lys bruger du?" % sit, a, w[:3],
                "Nærlys i mørke og ved dårligt udsyn. Fjernlys kun, når du ikke blænder nogen. Tågebaglygte kun, når udsynet er stærkt nedsat.")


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
    return item("I tåge kan du kun se %d meter. Hvad er den højeste fart, hvor du når at standse inden for den strækning? "
                "Regn stoplængden som farten ÷ 3,6 + (farten ÷ 10)² ÷ 2." % vis, a, w,
                "Ved %d km/t er stoplængden cirka %d meter, som er inden for %d meter. Ved %d km/t ville den blive for lang." % (best, round(st), vis, best + 10))


def ice(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80])
    f = R.choice([2, 3, 4, 5])
    b = round((v / 10) ** 2 / 2)
    s = b * f
    a = "Cirka %d meter" % s
    w = ["Cirka %d meter" % x for x in sorted({b, s * 2, b * (f + 2), max(5, s - 15)}) if x != s]
    R.shuffle(w)
    road = {2: "våd vej", 3: "snedækket vej", 4: "isglat vej", 5: "blank is"}[f]
    return item("Du kører %d km/t. På tør asfalt er bremselængden cirka %d meter. Antag, at den bliver %d gange så lang på %s. Hvor lang bliver den?"
                % (v, b, f, road), a, w[:3], "%d × %d = %d meter. Sænk farten, og hold større afstand, når føret er dårligt." % (b, f, s))


# ================================================================ bilen, børn og ulykker
B_QA = [
    ("Hvem har ansvaret for, at børn under 15 år bruger sele eller autostol?", "Føreren", ["Barnet selv", "Den forælder, der ikke kører", "Ingen"],
     "Føreren har ansvaret for, at børn under 15 år bruger sikkerhedssele eller andet sikkerhedsudstyr."),
    ("Hvilket sikkerhedsudstyr skal et barn under 135 cm bruge i bilen?", "Autostol, selepude eller andet udstyr, der passer til barnet",
     ["Kun almindelig sikkerhedssele", "Intet udstyr på korte ture", "At sidde på skødet af en voksen"],
     "Børn under 135 cm skal bruge sikkerhedsudstyr, der passer til barnets vægt og højde."),
    ("Må en bagudvendt autostol sidde foran en aktiveret airbag?", "Nej, aldrig", ["Ja, hvis barnet er fastspændt", "Ja, på korte ture", "Ja, hvis føreren kører langsomt"],
     "En bagudvendt autostol må aldrig sidde på et sæde med en aktiveret airbag foran. Slå airbaggen fra, eller placer barnet et andet sted."),
    ("Hvor længe anbefales det, at børn sidder bagudvendt?", "Så længe som muligt, gerne til de er 3–4 år", ["Kun den første måned", "Til de er et år og så aldrig mere", "Det er ligegyldigt"],
     "En bagudvendt autostol beskytter hoved og nakke bedst ved en kollision. Det anbefales at lade børn sidde bagudvendt så længe som muligt."),
    ("Hvad er rækkefølgen i førstehjælpens fire hovedpunkter?", "Stands ulykken, livreddende førstehjælp, tilkald hjælp og almindelig førstehjælp",
     ["Almindelig førstehjælp, tilkald hjælp og til sidst stands ulykken", "Ring først til forsikringsselskabet", "Flyt først bilerne"],
     "Først stands ulykken, så ingen kommer til skade, så livreddende førstehjælp, så tilkald hjælp og til sidst almindelig førstehjælp."),
    ("Hvordan giver du hjerte-lunge-redning til en voksen?", "30 brystkompressioner og 2 indblæsninger", ["15 kompressioner og 1 indblæsning", "5 indblæsninger og så stoppe", "Kun løfte benene"],
     "Ved HLR skifter du mellem 30 brystkompressioner og 2 indblæsninger, til hjælpen kommer, eller en hjertestarter er klar."),
    ("Hvilket nummer ringer du til ved en ulykke med tilskadekomne?", "112", ["114", "113", "1813"],
     "112 er alarmnummeret for ambulance, brandvæsen og politi. 114 er politiets nummer, når det ikke haster."),
    ("Hvad har du pligt til, hvis du er involveret i et færdselsuheld?", "At standse, hjælpe tilskadekomne og opgive navn og adresse", ["At køre videre, hvis skaden er lille", "Kun at ringe til forsikringsselskabet", "At flytte bilen, før nogen ser det"],
     "Den, der er involveret i et færdselsuheld, skal standse, hjælpe efter evne og opgive navn og adresse. Flugtkørsel er strafbart."),
    ("Hvor sætter du advarselstrekanten, når bilen holder stille på en landevej?", "Et godt stykke bag bilen, så trafikken når at sænke farten", ["Lige bag bilen", "Foran bilen", "Inde i bilen"],
     "Sæt advarselstrekanten et godt stykke bag bilen, så andre når at reagere. På motorvej skal den stå længere væk end i byen."),
    ("Hvilket udstyr skal du altid have i bilen?", "En advarselstrekant", ["Snekæder hele året", "Brandslukker og stige", "Startkabler og donkraft"],
     "I Danmark skal du have en advarselstrekant i bilen. En refleksvest er en god idé, når du skal ud på vejen."),
    ("Hvornår kontrollerer du dæktrykket bedst?", "Når dækkene er kolde", ["Lige efter en lang tur", "Kun om vinteren", "Det er aldrig nødvendigt"],
     "Dæktrykket skal kontrolleres, når dækkene er kolde. Det rigtige tryk står i instruktionsbogen eller på et mærkat i bilen."),
    ("Hvordan kører du for at spare brændstof?", "Med jævn fart, tidlige gearskift op og ved at lade bilen rulle mod rødt lys", ["Med kraftige accelerationer", "Med højt omdrejningstal", "Med motoren i tomgang, mens du venter"],
     "Økonomisk kørsel: skift tidligt op, hold jævn fart, lad bilen rulle mod forhindringer, og undgå tomgang."),
]
B_TF = [
    "for at børn under 15 år bruger sele, har [føreren|barnet|passagererne|ingen] ansvaret",
    "børn under [135|110|160|100] cm skal bruge autostol, selepude eller andet sikkerhedsudstyr",
    "en bagudvendt autostol må [aldrig|altid|på korte ture|om dagen] sidde foran en aktiveret airbag",
    "ved en ulykke skal du først [standse ulykken|ringe til forsikringsselskabet|tage billeder|flytte bagagen]",
    "ved hjerte-lunge-redning på en voksen giver du [30|15|10|50] brystkompressioner og 2 indblæsninger",
    "ved en ulykke med tilskadekomne ringer du [112|114|113|1813]",
    "den, der er involveret i et færdselsuheld, skal [standse og hjælpe|køre videre|kun ringe til forsikringsselskabet|flytte bilen først]",
    "dæktrykket kontrollerer du bedst, når dækkene er [kolde|varme|nye|slidte]",
    "i bilen skal du altid have [en advarselstrekant|snekæder|en stige|en spade]",
    "politiet ringer du til på [114|112|113|1813], når det ikke haster",
    ("flugtkørsel fra et færdselsuheld er strafbart", "du må køre videre fra et uheld, hvis skaden er lille"),
    ("økonomisk kørsel betyder at skifte tidligt op i gear", "økonomisk kørsel betyder at køre med højt omdrejningstal"),
]


def child(R, lv):
    cm = R.choice([90, 105, 120, 130, 134, 136, 138, 141, 150, 160])
    if R.random() < 0.35:
        rear = R.random() < 0.6
        if rear:
            a = "Nej, en bagudvendt autostol må aldrig sidde foran en aktiveret airbag"
        else:
            a = "Ja, hvis barnet sidder i godkendt udstyr, der passer til det"
        w = [x for x in ["Nej, en bagudvendt autostol må aldrig sidde foran en aktiveret airbag", "Ja, hvis barnet sidder i godkendt udstyr, der passer til det",
                         "Ja, hvis barnet bare har sele på", "Nej, børn må aldrig sidde foran"] if x != a]
        return item("Et barn skal sidde på forsædet i en %s autostol, og passagerairbaggen er aktiveret. Må barnet sidde der?" % ("bagudvendt" if rear else "fremadvendt"), a, w,
                    "En bagudvendt autostol må aldrig sidde foran en aktiveret airbag. Ellers må børn sidde foran i udstyr, der passer til dem, men bagsædet er det sikreste.")
    need = cm < 135
    a = "Autostol eller selepude" if need else "Almindelig sikkerhedssele er nok, hvis den sidder rigtigt"
    w = [x for x in ["Autostol eller selepude", "Almindelig sikkerhedssele er nok, hvis den sidder rigtigt", "Intet udstyr på korte ture", "At sidde på skødet af en voksen"] if x != a]
    return item("Et barn, der er %d cm højt, skal sidde på bagsædet. Hvad har barnet brug for?" % cm, a, w,
                "Børn under 135 cm skal bruge autostol, selepude eller andet sikkerhedsudstyr, der passer til barnet.")


CRASH = [("Du ser en ulykke, hvor en fører er kommet til skade.", "Parkere sikkert, tænde havariblinket, sætte advarselstrekanten op og ringe 112"),
         ("Du bakker ind i en parkeret bil, og ejeren er her ikke.", "Efterlade navn og telefonnummer på bilen eller kontakte politiet"),
         ("Efter et lille sammenstød er ingen kommet til skade, og bilerne kan køre.", "Flytte bilerne ind til siden og udfylde en skadesanmeldelse"),
         ("En person ligger bevidstløs og trækker ikke vejret normalt.", "Ringe 112 og starte hjerte-lunge-redning"),
         ("En tilskadekommen bløder kraftigt fra armen.", "Trykke direkte på såret for at standse blødningen"),
         ("Bilen går i stå på motorvejen.", "Køre ind i nødsporet, tænde havariblinket og vente bag autoværnet")]


def crash(R, lv):
    sit, a = R.choice(CRASH)
    w = pick3(R, [x[1] for x in CRASH] + ["Køre videre, fordi det ikke var din skyld", "Blive stående midt på vejen og se på skaden"], a)
    return item("%s Hvad gør du?" % sit, a, w, "Sørg først for, at stedet er sikkert, hjælp efter evne, og ring 112 ved tilskadekomne. Flugtkørsel er strafbart.")


ABC = [("Det brænder i bilen, og en person sidder fastspændt.", "Standse ulykken og få personen i sikkerhed"),
       ("Personen ligger på ryggen og snorker og gisper.", "Skabe frie luftveje"),
       ("Personen bløder kraftigt fra benet.", "Standse blødningen"),
       ("Personen er bleg, koldsved og har hurtig puls.", "Forebygge chok og holde personen varm"),
       ("Bilen holder midt i et uoverskueligt sving, og der kommer trafik.", "Standse ulykken og advare trafikken"),
       ("Personen trækker ikke vejret, og læberne er blå.", "Starte hjerte-lunge-redning")]


def abc(R, lv):
    sit, a = R.choice(ABC)
    w = pick3(R, [x[1] for x in ABC] + ["Vente på ambulancen uden at gøre noget", "Give personen noget at drikke"], a)
    return item("Ved en ulykke ser du dette: %s Hvad gør du først?" % sit, a, w,
                "Stands ulykken, giv livreddende førstehjælp (frie luftveje, vejrtrækning, stands store blødninger), tilkald hjælp og forebyg chok.")


def fuel(R, lv):
    km = R.choice([120, 250, 300, 450, 600, 800])
    l = R.choice([4, 5, 6, 7, 8])
    price = R.choice([12, 13, 14, 15])
    liters = km * l / 100
    cost = round(liters * price)
    a = "Cirka %s kr." % num(cost)
    w = ["Cirka %s kr." % num(x) for x in sorted({round(km * price / 100), cost * 2, round(cost / 2), cost + 100}) if x != cost]
    R.shuffle(w)
    return item("Bilen bruger %d liter pr. 100 km. Benzinen koster %d kr. literen. Hvad koster brændstoffet til en tur på %d km?" % (l, price, km), a, w[:3],
                "%d km × %d liter ÷ 100 = %s liter. %s × %d ≈ %s kr. Med økonomisk kørsel kan forbruget blive lavere."
                % (km, l, d(float(liters)), d(float(liters)), price, num(cost)))


UNITS = [
    U("koerekort-ledsager-og-klip", 9, "Kørekort til kategori B, 17 år, ledsager, teoriprøve og klip", "Kørekort og klip",
      "Teoriprøve kategori B: kørekort fra 17 år, kørsel alene mellem 5 og 20, ledsager, teoriprøven, klip, kørselsforbud for nye bilister og syn. 1000 spørgsmål.",
      "Kørekort fra 17, alene mellem 5 og 20", "Hvem der kan være ledsager, hvordan teoriprøven er, hvad klip og kørselsforbud betyder, og hvornår bilen skal til syn.",
      "Køreuddannelse, 17-årsordningen, prøver, klippekort, forsikring og syn",
      ["Du kan få <b>kørekort</b> fra 17 år. En 17-årig må køre alene mellem klokken 5 og 20, ellers skal en <b>ledsager</b> på mindst 24 år med 5 års kørekort være med.",
       "<b>Teoriprøven</b> har 25 billeder, og du må højst have 5 fejl.",
       "I de første 3 år giver <b>2 klip</b> kørselsforbud. Ellers giver <b>3 klip</b> inden for 3 år betinget frakendelse."],
      [("Din fætter er 23 år og har haft kørekort i 5 år. Kan han være din ledsager klokken 21?", ["En ledsager skal være fyldt 24 år"], "Nej, han er for ung")],
      ["At tro, at det er nok, at ledsageren har kørekort.", "At tro, at en 17-årig må køre alene om natten.", "At tro, at du må have 10 fejl til teoriprøven."],
      [("Må jeg som 17-årig køre i Tyskland?", "Nej. Indtil du fylder 18 år, gælder kørekortet kun i Danmark."),
       ("Skal jeg have kørekortet med?", "Ja, du skal have kørekortet med, når du kører, og vise det til politiet, hvis du bliver standset.")],
      dict(qa=K_QA, tf=K_TF, topic="kørekort og klip"),
      [(18, ctx(supervisor, GEN2)), (12, ctx(score, GEN2)), (12, ctx(alone, GEN2)), (14, ctx(klip, GEN2)), (10, ctx(inspection, GEN2))]),
    U("alkohol-narko-mobil-og-traethed", 10, "Alkohol, narkotika, medicin, mobil og træthed", "Alkohol, mobil og træthed",
      "Teoriprøve kategori B: 0,5 og 0,2 promille, betinget og ubetinget frakendelse, udåndingsprøve, forbrænding af alkohol, narkotika, medicin, mobil og træthed. 1000 spørgsmål.",
      "0,5 promille, 0,2 for nye bilister", "Regn promille og forbrænding ud, hvad der gælder for narkotika og medicin, mobilen og hvordan du mærker, at du er for træt.",
      "Spirituskørsel, narkokørsel, uopmærksomhed og træthed",
      ["<b>Promillegrænsen</b> er 0,5 (0,25 mg/l udåndingsluft), for nye bilister i de første 3 år 0,2. Over 1,2 promille bliver frakendelsen ubetinget.",
       "Der er <b>nultolerance</b> over for narkotika i trafikken. Medicin med <b>rød advarselstrekant</b> kan påvirke din kørsel.",
       "Du må ikke holde <b>mobilen</b> i hånden under kørsel. Mod <b>træthed</b> hjælper kun hvile og søvn."],
      [("Du vejer 60 kg og har drukket 3 genstande (36 gram alkohol). Hvor lang tid tager forbrændingen?", ["0,1 × 60 = 6 gram i timen", "36 ÷ 6 = 6 timer"], "Cirka 6 timer")],
      ["At tro, at kaffe eller et koldt bad gør dig ædru.", "At læse en besked med mobilen i hånden for rødt lys.", "At køre videre træt med vinduet åbent."],
      [("Må jeg tale i telefon med håndfri?", "Ja, men samtalen tager stadig opmærksomhed. Undgå krævende samtaler."),
       ("Kan jeg være over grænsen morgenen efter?", "Ja. Har du drukket meget, kan der stadig være alkohol i blodet næste dag.")],
      dict(qa=A_QA, tf=A_TF, topic="alkohol, mobil og træthed"),
      [(14, ctx(burn, GEN2)), (12, ctx(limit, GEN2)), (8, ctx(newlimit, GEN2)), (10, ctx(breath, GEN2)), (12, ctx(blind, GEN2)), (8, ctx(pauses, GEN2)),
       (8, ctx(phone, GEN2)), (8, ctx(tired, GEN2)), (12, ctx(widmark, GEN2))]),
    U("vinter-moerke-og-vildt", 11, "Vinter, mørke og vildt: dæk, glat føre, lys og påkørsel af vildt", "Vinter, mørke og vildt",
      "Teoriprøve kategori B: mønsterdybde og pigdæk, glat føre og bremselængde, kørelys, nærlys, fjernlys og tågebaglygte, og hvad du gør, når du påkører et rådyr. 1000 spørgsmål.",
      "1,6 mm mønster hele året, lys hele døgnet", "Mønsterdybde, pigdæk, hvornår du skifter til nærlys, hvor hurtigt du kan køre i tåge, og hvilke påkørsler af vildt du skal melde.",
      "Dæk, føre, lys og påkørsel af vildt",
      ["Dækkene skal have mindst <b>1,6 mm</b> mønster hele året. Vinterdæk er ikke påbudt, og <b>pigdæk</b> er tilladt fra 1. november til 15. april.",
       "Du kører altid med lys. I mørke bruger du <b>nærlys</b> og <b>fjernlys</b>, når du ikke blænder nogen. Tågebaglygte kun, når udsynet er stærkt nedsat.",
       "Påkører du <b>hjortevildt</b> som rådyr eller krondyr, sætter du advarselstrekanten op, markerer stedet og ringer til politiet på <b>114</b>."],
      [("Du kan se 40 meter i tåge. Hvor hurtigt kan du køre?", ["Ved 50 km/t: 14 + 13 ≈ 27 m", "Ved 60 km/t: 17 + 18 ≈ 35 m", "Ved 70 km/t: 19 + 25 ≈ 44 m, for langt"], "60 km/t")],
      ["At beholde fjernlyset, når du møder en bil.", "At køre med 1,4 mm mønster.", "At køre videre efter at have påkørt et rådyr."],
      [("Hvornår må jeg bruge pigdæk?", "Fra 1. november til 15. april."),
       ("Hvad gør jeg, hvis jeg har påkørt et rådyr, der løb videre?", "Marker stedet, og ring til politiet på 114. De sender en schweisshundefører.")],
      dict(qa=W_QA, tf=W_TF, topic="vinter, mørke og vildt"),
      [(12, ctx(tread, GEN2)), (12, ctx(winter, GEN2)), (14, ctx(wildlife, WX)), (10, ctx(lamp, GEN2)), (14, ctx(fogspeed, GEN2)), (14, ctx(ice, GEN2))]),
    U("bilen-boern-og-ulykker", 12, "Sele, børn i bilen, førstehjælp og færdselsuheld", "Bilen, børn og ulykker",
      "Teoriprøve kategori B: sikkerhedssele, autostol og airbag, førstehjælpens fire hovedpunkter, hjerte-lunge-redning, advarselstrekant og økonomisk kørsel. 1000 spørgsmål.",
      "Børn under 135 cm: autostol eller selepude", "Hvem der har ansvaret for børnenes sikkerhed, reglen om airbag og bagudvendt autostol, førstehjælp og dine pligter ved et uheld.",
      "Sikkerhedsudstyr, børn i bil, førstehjælp og pligter ved færdselsuheld",
      ["<b>Føreren</b> har ansvaret for, at børn under 15 år er fastspændt. Børn under <b>135 cm</b> skal have autostol, selepude eller andet passende udstyr.",
       "En <b>bagudvendt autostol</b> må aldrig sidde foran en aktiveret airbag.",
       "Ved en ulykke: <b>stands ulykken</b>, giv livreddende førstehjælp, ring <b>112</b>, og giv almindelig førstehjælp. HLR er 30 kompressioner og 2 indblæsninger."],
      [("Et barn på 130 cm skal sidde på bagsædet. Hvad skal der til?", ["Barnet er under 135 cm"], "Autostol eller selepude")],
      ["At sætte en bagudvendt autostol foran en aktiveret airbag.", "At køre videre fra et uheld, fordi skaden virker lille.", "At stille advarselstrekanten lige bag bilen."],
      [("Hvem får bøden, hvis et barn ikke er fastspændt?", "Føreren har ansvaret for børn under 15 år."),
       ("Hvad gør jeg først ved en ulykke?", "Stands ulykken, så hverken du eller de tilskadekomne udsættes for mere fare, for eksempel fra trafik eller brand.")],
      dict(qa=B_QA, tf=B_TF, topic="bilen, børn og ulykker"),
      [(18, ctx(child, GEN2)), (14, ctx(crash, GEN2)), (14, ctx(abc, GEN2)), (14, ctx(fuel, GEN2))]),
]
