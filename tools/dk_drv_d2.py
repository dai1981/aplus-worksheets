# -*- coding: utf-8 -*-
"""Teoriprøven kategori B, del 2: vigepligt og kryds, hastighed og afstand, overhaling og motorvej,
standsning og parkering (drv.py dk faerdselsregler)."""
import drv
import dk_drv_signs as S
from dk_drv_d1 import ctx, pick3, GEN, WX, stop_dist
from sci_common import item
from us_dmv import near, cap


def U(*a, **k):
    return drv.U("dk", *a, **k)


def num(x):
    return "{:,}".format(int(x)).replace(",", ".")


VEH = [("en personbil", "personbilen"), ("en varevogn", "varevognen"), ("en cyklist", "cyklisten"), ("en knallertfører", "knallertføreren"),
       ("en motorcyklist", "motorcyklisten"), ("en lastbil", "lastbilen"), ("en taxa", "taxaen"), ("en bus", "bussen")]


def dec(x):
    return ("%.1f" % x).replace(".", ",").replace(",0", "")


# ================================================================ vigepligt og kryds
V_QA = [
    ("Hvem har forkørselsret i et kryds uden tavler, afmærkning eller lys?", "Trafikken fra højre", ["Trafikken fra venstre", "Det største køretøj", "Den, der kommer først"],
     "I et kryds uden tavler gælder højre vigepligt: du skal holde tilbage for køretøjer fra højre, også cyklister og knallerter."),
    ("Har en cyklist fra højre forkørselsret efter reglen om højre vigepligt?", "Ja", ["Nej, biler kører før cyklister", "Kun i byzone", "Kun hvis cyklisten rækker hånden op"],
     "Højre vigepligt gælder for alle køretøjer, også cykler og knallerter."),
    ("Du kører ud fra en parkeringsplads og ind på vejen. Hvem har forkørselsret?", "Al trafik på vejen; du har ubetinget vigepligt",
     ["Dig, hvis du kommer fra højre", "Kun bilerne på vejen", "Ingen, du kan køre med det samme"],
     "Den, der kører ud fra en parkeringsplads, en ejendom, en tankstation, en sti eller et opholds- og legeområde, har ubetinget vigepligt for al trafik på vejen."),
    ("Du svinger til venstre i et kryds. En modkørende bil kører ligeud. Hvem kører først?", "Den modkørende bil", ["Dig, fordi du blinker", "Dig, fordi du kom først", "Den, der kommer fra højre"],
     "Den, der svinger til venstre, skal holde tilbage for modkørende, der kører ligeud eller svinger til højre."),
    ("Hvornår skal du holde tilbage for fodgængere ved et fodgængerfelt uden lys?", "Når de går eller er ved at gå ud i fodgængerfeltet",
     ["Kun når de allerede er midt på vejen", "Kun når det er børn", "Aldrig, bilerne har forret"],
     "Ved et fodgængerfelt uden lys skal du holde tilbage for fodgængere, som går eller er ved at gå ud i feltet."),
    ("Hvad gælder, når du svinger og krydser en cykelsti?", "Du skal holde tilbage for cyklister og knallerter på cykelstien",
     ["Cyklisterne skal altid holde tilbage for dig", "Det gælder kun om natten", "Du skal bruge hornet som advarsel"],
     "Når du svinger, skal du holde tilbage for kørende på cykelstien eller i cykelbanen og for gående, som krydser den vej, du svinger ind på."),
    ("En rutebus blinker for at køre ud fra et stoppested i byzone. Hvad gør du?", "Sænker farten og standser om nødvendigt, så bussen kan køre ud",
     ["Kører hurtigt forbi, før bussen kører", "Bruger hornet", "Overhaler bussen"],
     "I byzone skal du give en rutebus, der vil køre ud fra et stoppested, mulighed for at køre ud."),
    ("Et udrykningskøretøj med blink og sirene kommer bagfra. Hvad gør du?", "Giver fri bane uden at bringe andre i fare",
     ["Kører videre, fordi du har forkørselsret", "Bremser brat midt i vognbanen", "Sætter farten op, så det ikke kan komme forbi"],
     "Et udrykningskøretøj med blink og sirene skal du give fri bane. Gør det roligt og sikkert."),
    ("En person med hvid stok vil gå over vejen. Hvad gør du?", "Standser og lader personen gå over", ["Bruger hornet som advarsel", "Kører langsomt uden om personen", "Kører videre, hvis der ikke er fodgængerfelt"],
     "En fodgænger med hvid stok eller førerhund skal du altid standse for."),
    ("Har letbanen forkørselsret, når du krydser sporet?", "Ja, du skal holde tilbage for letbanen, også når den kommer fra venstre", ["Nej, aldrig", "Kun hvis letbanen kommer fra højre", "Kun om natten"],
     "Kørende skal holde tilbage for sporvogne og letbaner, også når de kommer fra venstre."),
    ("Du svinger til højre, og en cyklist til højre for dig kører ligeud på cykelstien. Hvem kører først?", "Cyklisten", ["Dig, fordi du blinker", "Den, der kom først", "Dig, fordi bilen er hurtigere"],
     "Når du svinger, skal du holde tilbage for cyklister, der kører ligeud. Se i spejlet og over skulderen."),
    ("Du kører ud fra en grusvej, der fører til en ejendom. Hvem har forkørselsret?", "Trafikken på vejen; du har ubetinget vigepligt", ["Dig, fordi du kommer fra højre", "Den, der er størst", "Ingen"],
     "Den, der kører ud fra en ejendom eller en markvej, har ubetinget vigepligt for trafikken på vejen."),
]
V_TF = [
    "i et kryds uden tavler gælder [højre vigepligt|venstre vigepligt|hovedvejsreglen|stoppligt]",
    "højre vigepligt gælder også [cyklister og knallerter|kun biler|kun lastbiler|kun om natten]",
    "den, der kører ud fra en parkeringsplads, har [ubetinget vigepligt|forkørselsret|stoppligt|altid grønt lys]",
    "den, der svinger til venstre, skal holde tilbage for modkørende, der [kører ligeud|holder stille|parkerer|svinger til venstre]",
    "ved et fodgængerfelt uden lys skal du holde tilbage for fodgængere, som [er ved at gå ud i det|står på den anden side af vejen|står på fortovet langt væk|sidder i en bil]",
    "når du svinger hen over en cykelsti, skal du holde tilbage for [cyklister på stien|alle biler|busser|fodgængere på fortovet langt væk]",
    "i [byzone|landzone|motorvejskryds|parkeringshuse] skal du give en rutebus mulighed for at køre ud fra et stoppested",
    "et udrykningskøretøj med blink og sirene skal du [give fri bane|køre fra|standse foran|bruge hornet mod]",
    "en fodgænger med hvid stok skal du [altid standse for|kun lade gå ved fodgængerfelt|aldrig lade gå|bruge hornet mod]",
    "du skal holde tilbage for [letbanen|cyklisten|bussen|lastbilen], også når den kommer fra venstre",
    ("cyklister fra højre har forkørselsret efter reglen om højre vigepligt", "cyklister fra højre skal altid holde tilbage for biler"),
    ("den ubetingede vigepligt ved udkørsel gælder også fra en tankstation", "den ubetingede vigepligt ved udkørsel gælder kun fra parkeringshuse"),
]
SIDES = ["højre", "venstre"]


def xing(R, lv):
    who, the = R.choice(VEH + [("en letbane", "letbanen")])
    side = R.choice(SIDES)
    me = R.choice(["køre ligeud", "svinge til højre", "svinge til venstre"])
    if who == "en letbane":
        a, why = "Letbanen", "Du skal holde tilbage for letbanen, også når den kommer fra venstre."
    elif side == "højre":
        a, why = cap(the), "I et kryds uden tavler gælder højre vigepligt, også for cyklister og knallerter."
    else:
        a, why = "Dig", "%s kommer fra venstre. Med højre vigepligt er det %s, der skal holde tilbage for dig." % (cap(who), the)
    w = pick3(R, ["Dig", cap(the), "Den, der kom først til krydset", "Det største køretøj", "Den, der kører hurtigst"], a)
    return item("Du nærmer dig et kryds uden tavler, afmærkning eller lys og skal %s. Fra %s kommer %s. Hvem har forkørselsret?" % (me, side, who), a, w, why)


EXIT = [("du kører ud fra en parkeringsplads", "Du har ubetinget vigepligt for al trafik", "Den, der kører ud fra en parkeringsplads, har ubetinget vigepligt."),
        ("du kører ud fra en indkørsel til et hus", "Du har ubetinget vigepligt for al trafik", "Den ubetingede vigepligt gælder også, når du kører ud fra en ejendom."),
        ("du kører ud fra et opholds- og legeområde", "Du har ubetinget vigepligt for al trafik", "Den, der kører ud fra et opholds- og legeområde, har ubetinget vigepligt."),
        ("du kører ud fra en tankstation", "Du har ubetinget vigepligt for al trafik", "Den ubetingede vigepligt gælder ved udkørsel fra tankstationer."),
        ("du kører ud fra en markvej", "Du har ubetinget vigepligt for al trafik", "Den, der kører ud fra en markvej eller en privat vej, har ubetinget vigepligt."),
        ("du bakker ud fra en parkeringsplads", "Du skal lade al trafik passere", "Den, der bakker eller kører ud fra en parkering, skal lade al trafik passere.")]


def exits(R, lv):
    sit, a, why = R.choice(EXIT)
    who = R.choice(["en cyklist fra venstre", "en bil fra venstre", "en fodgænger på fortovet", "en knallert fra venstre", "en bil fra højre", "en bus fra højre"])
    w = pick3(R, ["Dig, fordi du kommer fra højre", "Dig, fordi du var der først", "Dig, fordi den anden kører langsomt", "Dig, hvis du blinker"], a)
    return item("%s. Der kommer %s. Hvem har forkørselsret?" % (cap(sit), who), a, w, why)


TURN = [("Du svinger til højre. Til højre for dig kører en cyklist ligeud på cykelstien.", "Cyklisten kører først"),
        ("Du svinger til venstre. En modkørende bil kører ligeud.", "Den modkørende bil kører først"),
        ("Du svinger til venstre. En modkørende bil svinger til højre ind på samme vej.", "Den modkørende bil kører først"),
        ("Du svinger til højre. På den vej, du svinger ind på, går en fodgænger over.", "Fodgængeren går først"),
        ("Du kører ligeud. En modkørende bil vil svinge til venstre foran dig.", "Du kører først, fordi du kører ligeud"),
        ("Du svinger til venstre. Bag dig vil en motorcykel køre forbi i venstre side.", "Du ser i spejlet og lader motorcyklen passere først")]


def turning(R, lv):
    sit, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Du kører først, fordi du blinker", "Den, der kom først, kører først"], a)
    return item(sit + " Hvem kører først?", a, w,
                "Den, der svinger, holder tilbage for modkørende, der kører ligeud eller svinger til højre, og for gående og cyklister, der krydser vejen.")


SIGNSIT = [("", "et kryds uden tavler eller afmærkning"), ("hv", "et kryds, hvor du kører på hovedvej"),
           ("vp", "et kryds, hvor der er hajtænder og en vigepligtstavle ved din vej")]
DIRS = {"højre": "fra højre", "venstre": "fra venstre", "mod": "forfra (modkørende)"}


def pair_xing(R, lv):
    sg, where = R.choice(SIGNSIT)
    pos = R.choice(["højre", "venstre", "mod"])
    me = R.choice(["ligeud", "højre", "venstre"])
    other = R.choice(["ligeud", "højre", "venstre"])
    who, the = R.choice(VEH)
    if pos == "mod":
        if me == "venstre" and other != "venstre":
            a, why = cap(the), "I kører på samme vej. Den, der svinger til venstre, holder tilbage for modkørende, der kører ligeud eller svinger til højre."
        elif other == "venstre" and me != "venstre":
            a, why = "Dig", "I kører på samme vej. %s svinger til venstre og skal holde tilbage for dig." % cap(the)
        else:
            return None
    elif sg == "hv":
        a, why = "Dig", "Du kører på hovedvej, så trafikken fra sidevejene har ubetinget vigepligt over for dig."
    elif sg == "vp":
        a, why = cap(the), "Ved din vej er der ubetinget vigepligt, så du holder tilbage for trafikken på den anden vej."
    elif pos == "højre":
        a, why = cap(the), "Højre vigepligt gælder: trafikken fra højre har forkørselsret, også cyklister og knallerter."
    else:
        a, why = "Dig", "%s kommer fra venstre. Med højre vigepligt er det dig, der har forkørselsret." % cap(the)
    mv = {"ligeud": "køre ligeud", "højre": "svinge til højre", "venstre": "svinge til venstre"}
    w = pick3(R, ["Dig", cap(the), "Den, der kom først", "Det største køretøj", "Den, der blinker"], a)
    return item("Du nærmer dig %s og skal %s. %s kommer %s og skal %s. Hvem kører først?" % (where, mv[me], cap(who), DIRS[pos], mv[other]), a, w, why)


PED = [("En fodgænger står ved kanten af et fodgængerfelt uden lys og kigger ud på vejen.", "Standser og lader fodgængeren gå over"),
       ("Et barn løber ud i et fodgængerfelt lige foran dig.", "Bremser og standser"),
       ("En bil i vognbanen ved siden af er standset foran et fodgængerfelt.", "Standser også, fordi nogen kan gå ud foran bilen"),
       ("En cyklist er på vej ud i en cykelsti-overkørsel fra højre.", "Holder tilbage for cyklisten"),
       ("En fodgænger står på fortovet langt fra fodgængerfeltet og taler i telefon.", "Kører forsigtigt videre"),
       ("Ved et fodgængerfelt med lys viser dit lys grønt, og en fodgænger går over for rødt.", "Er klar til at standse og bruger ikke hornet unødigt")]


def peds(R, lv):
    sit, a = R.choice(PED)
    w = pick3(R, [x[1] for x in PED] + ["Bruger hornet, så fodgængeren venter", "Kører forbi i venstre side"], a)
    return item("%s Hvad gør du?" % sit, a, w,
                "Ved et fodgængerfelt uden lys skal du holde tilbage for fodgængere, som går eller er ved at gå ud i det. Kør aldrig forbi et køretøj, der er standset foran et fodgængerfelt.")


# ================================================================ hastighed og afstand
H_QA = [
    ("Hvor stor afstand bør du mindst holde til bilen foran på tør vej?", "Mindst 2 sekunder", ["Et halvt sekund", "5 meter", "1 sekund"],
     "En tommelfingerregel er at holde mindst 2 sekunders afstand: tæl fra bilen foran passerer et fast punkt, til du selv passerer det. Mere i regn og på glat vej."),
    ("Hvordan ændrer bremselængden sig, hvis du kører dobbelt så hurtigt?", "Den bliver cirka fire gange så lang", ["Den bliver dobbelt så lang", "Den bliver lige så lang", "Den bliver halvt så lang"],
     "Bremselængden vokser med kvadratet på farten. Dobbelt fart giver cirka fire gange så lang bremselængde."),
    ("Hvad er reaktionslængden?", "Den strækning, du kører, fra du ser faren, til du begynder at bremse",
     ["Strækningen fra du bremser, til du holder stille", "Afstanden til bilen foran", "Strækningen, du skal bruge til at overhale"],
     "Reaktionslængden plus bremselængden er tilsammen stoplængden."),
    ("Hvad gør reaktionstiden længere?", "Træthed, alkohol, narkotika og uopmærksomhed", ["En fuld tank", "Vinterdæk", "En let bil"],
     "Træthed, alkohol, narkotika, visse lægemidler og mobiltelefonen gør, at du reagerer senere."),
    ("Hvor hurtigt må du højst køre i personbil med påhængsvogn uden 100 km/t-godkendelse?", "80 km/t", ["70 km/t", "90 km/t", "110 km/t"],
     "Med påhængsvogn må du højst køre 80 km/t, også hvor vejen har en højere grænse. Er vogntoget 100 km/t-godkendt, må du køre 100 km/t på motorvej."),
    ("Hvornår skal du køre langsommere end hastighedsgrænsen?", "Når udsyn, vejr, føre eller trafik kræver det",
     ["Aldrig, du skal køre efter grænsen", "Kun når politiet siger det", "Kun i byzone"],
     "Hastighedsgrænsen er den højeste tilladte fart. Du skal altid kunne standse på den strækning, du kan se er fri."),
    ("Hvad er akvaplaning?", "Dækkene mister grebet, fordi der kommer et lag vand under dem",
     ["Motoren bliver overophedet", "Bremserne bliver for varme", "Ruderne dugger"],
     "Ved akvaplaning glider dækkene på vand. Slip speederen, hold rattet lige, og brems ikke brat."),
    ("Hvorfor skal du holde større afstand, når det regner?", "Fordi bremselængden er længere på våd vej", ["Fordi du må køre hurtigere", "Fordi der er mindre trafik", "Det behøver du ikke"],
     "På våd vej er grebet dårligere og bremselængden længere. Hold derfor mere end 2 sekunders afstand."),
    ("Hvor meget længere kan bremselængden blive på is end på tør asfalt?", "Mange gange længere, ofte op til ti gange", ["Lige så lang", "Halvt så lang", "Kun nogle få meter længere"],
     "På is kan bremselængden blive meget længere end på tør vej. Sænk farten, og hold stor afstand."),
    ("Hvorfor er det farligt at køre for tæt på en lastbil?", "Du kan ikke se vejen foran, og chaufføren kan ikke se dig i spejlene",
     ["Lastbiler bremser altid dårligere end biler", "Det er forbudt at køre bag lastbiler", "Det er kun farligt om natten"],
     "Kører du tæt på en lastbil, skjuler den udsynet, og du kommer ind i den døde vinkel. Hold afstand."),
]
H_TF = [
    "på tør vej bør du holde mindst [2|1|et halvt|10] sekunders afstand",
    "kører du dobbelt så hurtigt, bliver bremselængden cirka [fire|to|tre|otte] gange så lang",
    "stoplængden er reaktionslængden plus [bremselængden|følgeafstanden|overhalingslængden|udsynslængden]",
    "med påhængsvogn uden 100 km/t-godkendelse må du højst køre [80|70|90|110] km/t",
    "med et 100 km/t-godkendt vogntog må du på motorvej højst køre [100|80|110|130] km/t",
    "ved akvaplaning skal du [slippe speederen|bremse hårdt|give gas|dreje kraftigt på rattet]",
    "på våd vej er bremselængden [længere|kortere|lige så lang|ligegyldig]",
    "alkohol og træthed gør reaktionstiden [længere|kortere|uændret|ligegyldig]",
    "på is kan bremselængden blive [mange gange længere|kortere|lige så lang|kun en meter længere]",
    ("hastighedsgrænsen er den højeste tilladte fart og ikke et mål", "du skal altid køre præcis efter hastighedsgrænsen"),
    ("du skal kunne standse på den strækning, du kan se er fri", "på en lige vej må du køre hurtigere, end du kan nå at standse"),
]


def stopcalc(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100, 110, 120])
    react, brake = stop_dist(v)
    k = R.randrange(3)
    if k == 0:
        s = round(react)
        a = "Cirka %d meter" % s
        w = ["Cirka %d meter" % x for x in sorted({round(brake), round(react + brake), s * 2, max(3, s - 6), s + 5}) if x != s]
        R.shuffle(w)
        return item("Du kører %d km/t, og din reaktionstid er 1 sekund. Hvor mange meter kører du, før du begynder at bremse? (farten ÷ 3,6)" % v, a, w[:3],
                    "%d ÷ 3,6 ≈ %d meter i sekundet, altså cirka %d meter på 1 sekund." % (v, round(react), s))
    if k == 1:
        s = round(brake)
        a = "Cirka %d meter" % s
        w = ["Cirka %d meter" % x for x in sorted({round(react), round(react + brake), s * 2, max(4, s // 2), s * 3}) if x != s]
        R.shuffle(w)
        return item("Du kører %d km/t på tør vej. Hvor lang er bremselængden cirka? Regn med (farten ÷ 10)² ÷ 2." % v, a, w[:3],
                    "(%d ÷ 10)² ÷ 2 = %d² ÷ 2 ≈ %d meter." % (v, v // 10, s))
    s = round(react + brake)
    a = "Cirka %d meter" % s
    w = ["Cirka %d meter" % x for x in sorted({round(react), round(brake), s * 2, s + 15, max(5, s - 10)}) if x != s]
    R.shuffle(w)
    return item("Du kører %d km/t. Hvor lang er stoplængden cirka med 1 sekunds reaktionstid (farten ÷ 3,6) og bremselængden (farten ÷ 10)² ÷ 2?" % v, a, w[:3],
                "Reaktionslængde %d m + bremselængde %d m = cirka %d m." % (round(react), round(brake), s))


def gap(R, lv):
    v = R.choice([50, 60, 72, 80, 90, 100, 108, 126])
    sec = R.choice([2, 3, 4, 6])
    d = round(v / 3.6 * sec)
    a = "Cirka %d meter" % d
    w = ["Cirka %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (sec + 1)), max(5, d // 2)}) if x != d]
    R.shuffle(w)
    cond = {2: "på tør vej og holder 2 sekunders afstand", 3: "i regn og holder 3 sekunders afstand",
            4: "i kraftig regn og holder 4 sekunders afstand", 6: "på sneklædt vej og holder 6 sekunders afstand"}[sec]
    return item("Du kører %d km/t %s. Hvor mange meter er det cirka?" % (v, cond), a, w[:3],
                "%d km/t er cirka %d meter i sekundet (%d ÷ 3,6). Gange %d giver cirka %d meter." % (v, round(v / 3.6), v, sec, d))


TRAIL = [("en personbil uden påhængsvogn", "en motorvej skiltet 130", "130 km/t"), ("en personbil med påhængsvogn uden 100 km/t-godkendelse", "en motorvej skiltet 130", "80 km/t"),
         ("et 100 km/t-godkendt vogntog", "en motorvej skiltet 130", "100 km/t"), ("en personbil med påhængsvogn", "en landevej uden for byzone uden tavler", "80 km/t"),
         ("en personbil uden påhængsvogn", "en landevej uden for byzone uden tavler", "80 km/t"), ("en personbil med påhængsvogn", "en gade i byzone uden tavler", "50 km/t"),
         ("en personbil uden påhængsvogn", "en vej skiltet 90", "90 km/t"), ("en personbil med påhængsvogn uden 100 km/t-godkendelse", "en vej skiltet 90", "80 km/t"),
         ("et 100 km/t-godkendt vogntog", "en landevej skiltet 90", "80 km/t"), ("en personbil uden påhængsvogn", "en motortrafikvej uden andre tavler", "80 km/t")]


def trailer(R, lv):
    who, road, a = R.choice(TRAIL)
    w = near(R, [x for x in ["50 km/t", "60 km/t", "80 km/t", "90 km/t", "100 km/t", "110 km/t", "130 km/t"] if x != a], a)
    return item("Du kører %s på %s. Hvad er den højeste tilladte hastighed?" % (who, road), a, w,
                "Med påhængsvogn gælder højst 80 km/t, og kun et 100 km/t-godkendt vogntog må køre 100 km/t, og kun på motorvej. Aldrig mere end vejens grænse. Her gælder %s." % a)


WEATHER = [("Det regner kraftigt, og der står store vandpytter på vejen.", "Sænke farten og holde større afstand"),
           ("Du kører i tæt tåge og kan se mindre end 50 meter.", "Sænke farten, bruge nærlys og tågebaglygte og holde større afstand"),
           ("Bilen begynder pludselig at glide på en vandpyt.", "Slippe speederen, holde rattet lige og ikke bremse brat"),
           ("Der har været frost, og på broen kan der være glat.", "Sænke farten før broen og undgå at bremse brat"),
           ("Du bliver blændet af lav sol.", "Sænke farten og slå solskærmen ned"),
           ("Det blæser kraftigt fra siden på en høj bro.", "Sænke farten og holde godt fast i rattet")]


def weather(R, lv):
    sit, a = R.choice(WEATHER)
    w = pick3(R, [x[1] for x in WEATHER] + ["Give gas for at komme hurtigt forbi", "Tænde det lange lys", "Køre tættere på bilen foran"], a)
    return item("%s Hvad gør du?" % sit, a, w, "Tilpas altid farten og afstanden til vejr, føre og udsyn.")


def ratio(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([1.5, 2, 3])
    v2 = int(v1 * f)
    b1 = R.choice([8, 10, 12, 15, 18, 20])
    b2 = round(b1 * f * f)
    a = "Cirka %d meter" % b2
    w = ["Cirka %d meter" % x for x in sorted({round(b1 * f), b1 + (v2 - v1), round(b1 * f * f * f), b2 // 2 + 1, b1 * 2}) if x != b2]
    R.shuffle(w)
    return item("Ved %d km/t er din bremselængde %d meter. Hvor lang er den cirka ved %d km/t på samme vej?" % (v1, b1, v2), a, w[:3],
                "Bremselængden vokser med kvadratet på farten: %s gange så hurtigt giver %s gange så lang bremselængde. %d × %s ≈ %d meter."
                % (dec(f), dec(f * f), b1, dec(f * f), b2))


def slow_react(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1.5, 2, 2.5])
    why = {1: "Du er udhvilet og opmærksom", 1.5: "Du er træt efter en lang dag", 2: "Du kigger hurtigt på mobilen", 2.5: "Du har drukket alkohol"}[t]
    d = round(v / 3.6 * t)
    a = "Cirka %d meter" % d
    w = ["Cirka %d meter" % x for x in sorted({round(v / 3.6), d * 2, round(v / 3.6 * (t + 1)), max(4, d - 10), d + 7}) if x != d]
    R.shuffle(w)
    return item("%s. Din reaktionstid er %s sekund%s. Du kører %d km/t. Hvor langt kører du, før du begynder at bremse?" % (why, dec(t), "" if t == 1 else "er", v), a, w[:3],
                "%d ÷ 3,6 = %d meter i sekundet. Gange %s giver cirka %d meter." % (v, round(v / 3.6), dec(t), d))


def follow_secs(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 2, 3, 4])
    d = round(v / 3.6 * t)
    lab = lambda x: "%d sekund%s, altså %s" % (x, "" if x == 1 else "er", "nok på tør vej" if x >= 2 else "for lidt")
    a = lab(t)
    w = [lab(x) for x in (1, 2, 3, 4) if x != t]
    R.shuffle(w)
    return item("Du kører %d km/t på tør vej og holder %d meters afstand til bilen foran. Hvor mange sekunder er det?" % (v, d), a, w[:3],
                "%d km/t er %d meter i sekundet. %d ÷ %d = %d sekund%s. Du skal holde mindst cirka 2 sekunder." % (v, round(v / 3.6), d, round(v / 3.6), t, "" if t == 1 else "er"))


# ================================================================ overhaling og motorvej
O_QA = [
    ("I hvilken side overhaler du?", "Venstre", ["Højre", "Hvor der er mest plads", "I begge sider"],
     "Du overhaler som regel i venstre side. I højre side må du kun overhale i bestemte tilfælde."),
    ("Hvornår må du overhale i højre side?", "Når køretøjet foran svinger til venstre og har placeret sig til venstre",
     ["Når køretøjet foran kører for langsomt", "Altid på motorvej", "Når du har travlt"],
     "Til højre må du overhale et køretøj, der svinger til venstre. Når trafikken kører i kø i flere vognbaner, må du også passere til højre."),
    ("Hvor er det forbudt at overhale?", "I og lige før et fodgængerfelt og en jernbaneoverkørsel og i et vejkryds",
     ["På en lige vej", "På motorvej", "Uden for byzone"],
     "Overhaling er forbudt i og lige før fodgængerfelter, jernbaneoverkørsler og vejkryds og der, hvor udsynet er dårligt, for eksempel før en bakketop."),
    ("Hvad gør du, når nogen overhaler dig?", "Holder til højre og sætter ikke farten op", ["Sætter farten op", "Kører ud til venstre", "Bremser brat"],
     "Den, der bliver overhalet, må ikke sætte farten op og skal holde til højre, så den, der overhaler, kan komme sikkert ind igen."),
    ("Hvilken vognbane bruger du normalt på motorvejen?", "Den højre", ["Den venstre", "Den midterste", "Nødsporet"],
     "Kør i den højre vognbane. De andre vognbaner bruges til overhaling."),
    ("Hvem har forkørselsret, når du kører ind på motorvejen fra tilkørslen?", "Trafikken på motorvejen", ["Dig, fordi du kommer fra højre", "Den, der kører hurtigst", "Den, der kommer først"],
     "Fra tilkørslen tilpasser du farten på accelerationssporet og kører ind i et hul. Du må ikke tvinge trafikken på motorvejen til at bremse."),
    ("Hvordan kører du, når to vognbaner bliver til én, og trafikken går langsomt?", "Kører frem til enden af vognbanen og fletter efter lynlåsprincippet",
     ["Skifter vognbane så tidligt som muligt", "Lukker ingen ind", "Standser og venter, til vognbanen er tom"],
     "Når en vognbane slutter, og trafikken går langsomt, bruger alle begge vognbaner frem til sammenfletningen og fletter så skiftevis, efter lynlåsprincippet."),
    ("Hvornår må du standse i nødsporet på motorvejen?", "Kun ved motorstop eller i en nødsituation", ["For at indstille navigationen", "For at holde en pause", "For at tage telefonen"],
     "På motorvej må du kun standse i nødsituationer. Ved motorstop skal du så vidt muligt gå om bag autoværnet og ringe efter hjælp."),
    ("Hvad gør du, hvis du kører forbi frakørslen på motorvejen?", "Kører videre til næste frakørsel", ["Bakker tilbage", "Vender i midterrabatten", "Standser i nødsporet"],
     "På motorvej må du ikke vende, bakke eller standse. Tag næste frakørsel."),
    ("Hvor sænker du farten, når du skal køre fra motorvejen?", "På decelerationssporet", ["Allerede i venstre vognbane", "Midt på motorvejen før frakørslen", "Efter frakørslen i krydset"],
     "Skift til decelerationssporet i god tid, og sænk farten der, ikke på selve motorvejen."),
    ("Hvorfor skal du passe på ved siden af en lastbil, der svinger til højre?", "Chaufføren kan måske ikke se dig i den døde vinkel",
     ["Lastbilen har altid forkørselsret", "Lastbiler må ikke svinge", "Der må du parkere"],
     "Til højre for en lastbil er der en stor død vinkel. Bliv holdende bag lastbilen, når den skal svinge til højre."),
]
O_TF = [
    "du overhaler som regel i [venstre|højre|begge|den] side",
    "i højre side må du overhale et køretøj, der [svinger til venstre|kører for langsomt|er en lastbil|kører i nødsporet]",
    "overhaling er forbudt i og lige før et [fodgængerfelt|lige vejstykke|motorvejsstykke|parkeringsområde]",
    "den, der bliver overhalet, må ikke [sætte farten op|holde til højre|holde farten|se i spejlet]",
    "på motorvejen kører du normalt i den [højre|venstre|midterste|yderste venstre] vognbane",
    "fra tilkørslen tilpasser du farten på [accelerationssporet|decelerationssporet|nødsporet|midterrabatten]",
    "når en vognbane slutter i langsom trafik, fletter I [skiftevis ved enden|så tidligt som muligt|kun efter at have standset|aldrig]",
    "i motorvejens nødspor må du kun standse i [nødsituationer|træthed|telefonsamtaler|kø]",
    "på motorvej må du [ikke vende|vende, hvis der er roligt|vende i midterrabatten|bakke til frakørslen]",
    "du sænker farten for at køre fra motorvejen på [decelerationssporet|venstre vognbane|accelerationssporet|midterrabatten]",
    ("ved motorstop på motorvejen skal du så vidt muligt gå om bag autoværnet", "ved motorstop på motorvejen skal du altid blive siddende i bilen"),
    ("før en bakketop, hvor du ikke kan se modkørende, er overhaling forbudt", "før en bakketop må du overhale, hvis du kører hurtigt nok"),
]
OV = [("Foran dig svinger en bil til venstre og har placeret sig til venstre.", "Du må passere bilen i højre side, hvis det kan ske sikkert"),
      ("Foran dig kører en traktor lige før et fodgængerfelt, hvor der står folk.", "Ikke overhale, men blive bag traktoren"),
      ("Foran dig kører en lastbil lige før en jernbaneoverkørsel.", "Ikke overhale, fordi overhaling er forbudt lige før en jernbaneoverkørsel"),
      ("Du vil overhale en cyklist på en smal vej, og der kommer modkørende.", "Blive bag cyklisten, til du kan overhale sikkert"),
      ("En motorcyklist overhaler dig.", "Holde til højre og ikke sætte farten op"),
      ("Du nærmer dig en bakketop bag en bil, der kører langsomt.", "Vente med overhalingen, til du kan se, at vejen er fri"),
      ("På motorvejen holder venstre vognbane i kø, mens højre vognbane, hvor du kører, bevæger sig.", "Du må passere i højre side, fordi trafikken kører i kø")]


def overtake(R, lv):
    sit, a = R.choice(OV)
    w = pick3(R, [x[1] for x in OV] + ["Køre hurtigt forbi og bruge hornet", "Overhale i nødsporet til højre"], a)
    return item("%s Hvad er rigtigt?" % sit, a, w, "Du overhaler i venstre side og kun, når det kan ske sikkert. Lige før fodgængerfelter, jernbaneoverkørsler og bakketoppe er overhaling forbudt.")


MERGE = [("Du kører på accelerationssporet, og højre vognbane på motorvejen er tæt.", "Tilpasse farten og køre ind i et hul uden at tvinge andre til at bremse"),
         ("Du kører i højre vognbane på motorvejen og ser en bil på accelerationssporet.", "Om muligt give plads ved at slippe speederen eller skifte vognbane, hvis det er sikkert"),
         ("To vognbaner bliver til én, og trafikken står næsten stille.", "Køre frem til enden af din vognbane og flette skiftevis"),
         ("Du skal køre fra motorvejen.", "Skifte til decelerationssporet i god tid og sænke farten der"),
         ("Bilen får motorstop på motorvejen.", "Om muligt køre ind i nødsporet, tænde havariblinket og vente bag autoværnet")]


def merge(R, lv):
    sit, a = R.choice(MERGE)
    w = pick3(R, [x[1] for x in MERGE] + ["Standse på accelerationssporet og vente", "Bremse kraftigt på motorvejen"], a)
    return item("%s Hvad gør du?" % sit, a, w, "Den, der kører ind på motorvejen, tilpasser sig trafikken der. Ved sammenfletning i kø fletter alle ved enden.")


PLACES = [("lige før et fodgængerfelt uden lys", False), ("på en jernbaneoverkørsel", False), ("før en bakketop, hvor du ikke kan se modkørende", False),
          ("i et skarpt sving med dårligt udsyn", False), ("hvor der er spærrelinje i din side", False), ("i et vejkryds med højre vigepligt", False),
          ("ved tavlen overhaling forbudt, når du vil overhale en personbil", False),
          ("på en lige vej med godt udsyn og almindelig midterlinje", True), ("på en motorvej i venstre vognbane", True), ("ved tavlen overhaling forbudt, når du vil overhale en cyklist", True),
          ("på en lang lige strækning uden modkørende", True)]


def where_pass(R, lv):
    where, ok = R.choice(PLACES)
    who = R.choice(["en traktor, der kører langsomt", "en personbil, der kører 50 km/t", "en lastbil", "en cyklist", "en varevogn"])
    if "cyklist" in where:
        who = "en cyklist"
    if "personbil" in where:
        who = "en personbil"
    a = "Ja, hvis det kan ske sikkert" if ok else "Nej, der er overhaling forbudt"
    w = [x for x in ["Ja, hvis det kan ske sikkert", "Nej, der er overhaling forbudt", "Kun hvis du bruger hornet først", "Ja, hvis du kører hurtigt nok"] if x != a]
    return item("Foran dig kører %s. Må du overhale %s?" % (who, where), a, w,
                "Overhaling er forbudt i og lige før fodgængerfelter, jernbaneoverkørsler og vejkryds, hvor udsynet er dårligt, og over en spærrelinje. "
                "Tavlen overhaling forbudt gælder ikke overhaling af cyklister.")


def pass_time(R, lv):
    mine = R.choice([80, 90, 100])
    slow = R.choice([50, 60, 70])
    extra = R.choice([30, 40, 50, 60])
    rel = (mine - slow) / 3.6
    t = extra / rel
    if t < 3:
        return None
    a = "Cirka %d sekunder" % round(t)
    w = ["Cirka %d sekunder" % x for x in sorted({max(2, round(extra / (mine / 3.6))), round(t) * 2, max(2, round(t) - 3), round(t) + 4, round(t) + 2}) if x != round(t)]
    R.shuffle(w)
    return item("Du overhaler en lastbil, der kører %d km/t. Du kører %d km/t og skal %d meter længere frem end lastbilen. Hvor lang tid tager overhalingen cirka?"
                % (slow, mine, extra), a, w[:3],
                "Du kører %d km/t hurtigere, altså %d ÷ 3,6 ≈ %s meter i sekundet. %d ÷ %s ≈ %d sekunder. En overhaling tager længere tid, end mange tror."
                % (mine - slow, mine - slow, dec(round(rel, 1)), extra, dec(round(rel, 1)), round(t)))


def pass_dist(R, lv):
    mine = R.choice([80, 90, 100])
    t = R.choice([8, 10, 12, 15])
    onc = R.choice([70, 80, 90])
    d = round((mine + onc) / 3.6 * t)
    f = lambda x: "Cirka %s meter" % num(x)
    a = f(d)
    w = [f(x) for x in sorted({round(mine / 3.6 * t), round(onc / 3.6 * t), d * 2, round(d / 2), d + 150}) if x != d]
    R.shuffle(w)
    return item("En overhaling tager %d sekunder. Du kører %d km/t, og en modkørende bil kører %d km/t. Hvor langt væk skal den modkørende bil mindst være, når du begynder overhalingen?"
                % (t, mine, onc), a, w[:3],
                "I nærmer jer hinanden med %d + %d = %d km/t, altså cirka %d meter i sekundet. På %d sekunder bliver det cirka %s meter."
                % (mine, onc, mine + onc, round((mine + onc) / 3.6), t, num(d)))


# ================================================================ standsning og parkering
P_QA = [
    ("Hvor tæt på et vejkryds må du standse eller parkere?", "Ikke nærmere end 10 meter fra nærmeste side af den skærende kørebane", ["5 meter", "2 meter", "30 meter"],
     "Du må ikke standse eller parkere i et vejkryds eller nærmere end 10 meter fra nærmeste side af den skærende kørebane."),
    ("Hvor tæt før et fodgængerfelt må du standse eller parkere?", "Ikke nærmere end 5 meter", ["2 meter", "10 meter", "20 meter"],
     "Du må ikke standse eller parkere på et fodgængerfelt eller nærmere end 5 meter før det."),
    ("Må du parkere på fortovet?", "Nej, heller ikke delvis", ["Ja, hvis kørebanen er fri", "Ja, med to hjul", "Ja, med havariblinket tændt"],
     "Du må ikke standse eller parkere på fortov, gangsti eller cykelsti, heller ikke med to hjul."),
    ("I hvilken side af en vej med dobbeltrettet trafik skal du parkere?", "I højre side i kørselsretningen", ["I venstre side", "Midt på vejen", "Det er ligegyldigt"],
     "Du skal standse og parkere i højre side. På en ensrettet vej må du også bruge venstre side."),
    ("Hvor tæt på en jernbaneoverkørsel må du parkere?", "Ikke nærmere end 30 meter", ["10 meter", "5 meter", "100 meter"],
     "Standsning er forbudt på en jernbaneoverkørsel, og parkering er forbudt nærmere end 30 meter fra den."),
    ("Må du standse på et fodgængerfelt for at sætte nogen af?", "Nej", ["Ja, hvis det går hurtigt", "Ja, om natten", "Ja, hvis ingen går over"],
     "På et fodgængerfelt må du ikke standse, heller ikke et øjeblik."),
    ("Må du parkere i en cykelbane?", "Nej", ["Ja, hvis du bliver siddende i bilen", "Ja, for at læsse", "Ja, med havariblinket tændt"],
     "I en cykelbane og på en cykelsti må du ikke standse eller parkere."),
    ("Under tavlen står tallene (8–14). Hvornår gælder tiden i parentes?", "Om lørdagen",
     ["Om søn- og helligdagen", "På hverdage", "Kun om sommeren"],
     "Tal uden parentes gælder hverdage undtagen lørdage, tal i parentes gælder lørdage, og røde tal gælder søn- og helligdage."),
    ("Hvad betyder røde tal på en undertavle?", "Tiden gælder søn- og helligdage", ["Tiden gælder hverdage", "Tiden gælder lørdage", "Forbuddet gælder altid"],
     "Røde tal på undertavlen gælder søn- og helligdage."),
    ("Må du parkere i en tunnel?", "Nej, i tunneler må du ikke standse eller parkere", ["Ja, med havariblinket tændt", "Ja, om natten", "Ja, i højst ti minutter"],
     "I tunneler må du ikke standse eller parkere, undtagen i nødsituationer."),
    ("Hvad skal du gøre, når du parkerer på en stejl nedkørsel?", "Trække parkeringsbremsen og dreje hjulene ind mod kantstenen",
     ["Bare lade bilen stå i frigear", "Dreje hjulene ud mod vejen", "Lade motoren køre"],
     "På en bakke trækker du parkeringsbremsen, lader bilen stå i gear eller P og drejer hjulene, så bilen ikke kan trille ud på vejen."),
    ("Hvordan indstiller du P-skiven?", "På det næste hele kvarter efter det tidspunkt, hvor du parkerede",
     ["På det tidspunkt, hvor du skal køre", "På det tidspunkt, du kørte hjemmefra", "Du behøver den ikke, hvor parkering er tidsbegrænset"],
     "Der, hvor P-skive kræves, indstiller du den på det næste hele kvarter efter ankomsten. Kommer du 9.07, stiller du den på 9.15."),
]
P_TF = [
    "du må ikke standse eller parkere nærmere end [10|5|2|30] meter fra nærmeste side af en skærende kørebane",
    "du må ikke standse eller parkere nærmere end 5 meter før et [fodgængerfelt|parkeringsområde|vejskilt|træ]",
    "på en vej med dobbeltrettet trafik parkerer du i [højre|venstre|valgfri|midterste] side",
    "på et fodgængerfelt må du [ikke standse|standse kort|parkere om natten|parkere med havariblinket tændt]",
    "på fortovet må du [ikke parkere, heller ikke delvis|parkere en time|parkere med havariblinket tændt|parkere om natten]",
    "røde tal på en undertavle gælder [søn- og helligdage|hverdage|lørdage|hele året]",
    "tal i parentes på en undertavle gælder [lørdage|søn- og helligdage|hverdage|kun sommeren]",
    "nærmere end [30|10|5|100] meter fra en jernbaneoverkørsel må du ikke parkere",
    "i en tunnel må du [ikke parkere|parkere med havariblinket tændt|parkere om natten|parkere i ti minutter]",
    "P-skiven stiller du på det næste hele [kvarter|time|halve time|minut] efter ankomsten",
    ("i en cykelbane må du ikke standse", "i en cykelbane må du parkere, hvis du bliver siddende i bilen"),
    ("på en ensrettet vej må du parkere i venstre side", "på en ensrettet vej må du aldrig parkere i venstre side"),
]
DAYS = [("en tirsdag", "hverdag"), ("en torsdag", "hverdag"), ("en mandag", "hverdag"), ("en fredag", "hverdag"),
        ("en lørdag", "lørdag"), ("en søndag", "helligdag"), ("juledag", "helligdag"), ("Kristi himmelfartsdag", "helligdag")]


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
    a = "Ja, forbuddet gælder nu" if inside else "Nej, forbuddet gælder ikke nu"
    w = ["Ja, forbuddet gælder nu", "Nej, forbuddet gælder ikke nu", "Det afhænger af, om du har havariblinket tændt", "Kun hvis du parkerer mere end en time"]
    w = [x for x in w if x != a]
    txt = "sort <b>%d–%d</b>, sort i parentes <b>(%d–%d)</b> og rødt <b>%d–%d</b>" % (a1, a2, b1, b2, c1, c2)
    return item(S.one("parkering-forbudt") + "Under tavlen »parkering forbudt« står tiderne %s. Det er %s klokken %d.00. Gælder forbuddet?" % (txt, d, h), a, w,
                "Sorte tal gælder hverdage, sorte tal i parentes lørdage og røde tal søn- og helligdage. "
                "%s gælder tiden %d–%d, og klokken %d er %s den tid." % (cap(d), rule[0], rule[1], h, "inden for" if inside else "uden for"))


def ptime(R, lv):
    hrs = R.choice([1, 2, 3])
    h = R.randrange(7, 16)
    m = R.choice([2, 7, 11, 18, 23, 26, 34, 39, 41, 48, 52, 56])
    q = ((m // 15) + 1) * 15
    sh, sm = (h + 1, 0) if q == 60 else (h, q)
    eh, em = sh + hrs, sm
    a = "Klokken %d.%02d" % (eh, em)
    cand = {(h + hrs, m), (eh + 1, em), (eh - 1, em), (sh + hrs, (sm + 30) % 60)}
    w = ["Klokken %d.%02d" % x for x in sorted(cand) if x != (eh, em)]
    R.shuffle(w)
    return item(S.one("parkering") + "Under parkeringstavlen står »%d time%s« og et P-skive-symbol. Du parkerer klokken %d.%02d og stiller P-skiven rigtigt. Hvornår skal du senest flytte bilen?"
                % (hrs, "" if hrs == 1 else "r", h, m), a, w[:3],
                "P-skiven stilles på det næste hele kvarter: %d.%02d. Med %d time%s skal du flytte bilen senest %d.%02d." % (sh, sm, hrs, "" if hrs == 1 else "r", eh, em))


SPOT = [("2 meter før et fodgængerfelt", "Nej, nærmere end 5 meter før et fodgængerfelt må du ikke standse"),
        ("6 meter fra en skærende kørebane", "Nej, nærmere end 10 meter fra en skærende kørebane må du ikke standse"),
        ("15 meter før et fodgængerfelt", "Ja, hvis ingen tavler forbyder det"),
        ("hvor der er parkering forbudt, for at sætte en passager af", "Ja, det er standsning, og det er tilladt"),
        ("hvor der er standsning forbudt, for at sætte en passager af", "Nej, der må du ikke standse"),
        ("på fortovet med to hjul", "Nej, du må ikke parkere på fortovet, heller ikke delvis"),
        ("i venstre side af en gade med dobbeltrettet trafik", "Nej, du skal standse og parkere i højre side"),
        ("i venstre side af en ensrettet gade", "Ja, hvis ingen tavler forbyder det"),
        ("20 meter fra en jernbaneoverkørsel for at parkere en time", "Nej, nærmere end 30 meter fra en jernbaneoverkørsel må du ikke parkere"),
        ("25 meter fra en skærende kørebane", "Ja, hvis ingen tavler forbyder det"),
        ("inde i en tunnel for at tage et billede", "Nej, i en tunnel må du ikke standse")]


def spot(R, lv):
    where, a = R.choice(SPOT)
    w = pick3(R, [x[1] for x in SPOT if x[1].split(",")[0] != a.split(",")[0]] + ["Ja, med havariblinket tændt", "Ja, hvis det går hurtigt"], a)
    return item("Du vil standse bilen %s. Må du det?" % where, a, w,
                "Du må ikke standse eller parkere på eller nærmere end 5 meter før et fodgængerfelt, nærmere end 10 meter fra en skærende kørebane, på fortov, "
                "i cykelbaner og i tunneler, og du må ikke parkere nærmere end 30 meter fra en jernbaneoverkørsel. Parker i højre side, undtagen på ensrettede veje.")


UNITS = [
    U("vigepligt-og-kryds", 5, "Vigepligt: højre vigepligt, udkørsel, sving og fodgængerfelt", "Vigepligt og kryds",
      "Teoriprøve kategori B: højre vigepligt, ubetinget vigepligt ved udkørsel, venstresving, fodgængerfelt, cykelsti, bus, letbane og udrykningskøretøjer. 1000 spørgsmål med svar.",
      "Uden tavler: trafik fra højre kører først", "Højre vigepligt og ubetinget vigepligt ved udkørsel, hvem der kører først, når du svinger, fodgængere, cyklister og udrykning.",
      "Vigepligt i kryds, ved udkørsel, ved fodgængerfelter og cykelstier",
      ["I et kryds uden tavler gælder <b>højre vigepligt</b>: hold tilbage for alle køretøjer fra højre, også cyklister.",
       "Den, der kører ud fra en parkeringsplads, en ejendom, en tankstation eller en sti, har <b>ubetinget vigepligt</b>.",
       "Den, der <b>svinger</b>, holder tilbage for modkørende, der kører ligeud, og for gående og cyklister, der krydser vejen."],
      [("Du skal svinge til venstre. En modkørende cyklist kører ligeud. Hvem kører først?", ["Den, der svinger til venstre, holder tilbage for modkørende, der kører ligeud"], "Cyklisten")],
      ["At glemme, at cyklister fra højre også har forkørselsret.", "At tro, at du har forkørselsret, når du kører ud fra en parkeringsplads.", "At køre forbi en bil, der er standset foran et fodgængerfelt."],
      [("Gælder højre vigepligt også på parkeringspladser?", "Nej. Når du kører ud fra en parkeringsplads, har du ubetinget vigepligt for trafikken på vejen."),
       ("Hvad gør jeg, når et udrykningskøretøj kommer?", "Giv fri bane på en sikker måde, for eksempel ved at køre ind til siden og sænke farten.")],
      dict(qa=V_QA, tf=V_TF, topic="vigepligt"),
      [(18, ctx(xing, GEN)), (12, ctx(exits, GEN)), (14, ctx(turning, GEN)), (22, ctx(pair_xing, GEN)), (14, ctx(peds, WX))]),
    U("hastighed-og-afstand", 6, "Hastighed og afstand: 2 sekunder, stoplængde, påhængsvogn og vejr", "Hastighed og afstand",
      "Teoriprøve kategori B: 2-sekundersreglen, reaktionslængde, bremselængde og stoplængde, hastighed med påhængsvogn, akvaplaning og føre. 1000 spørgsmål med svar.",
      "Dobbelt fart giver fire gange bremselængden", "Regn stoplængde og afstand ud, hvor hurtigt du må køre med påhængsvogn, og hvordan vejr og træthed påvirker dig.",
      "Tilpasning af hastighed, afstand og stoplængde",
      ["Hold mindst <b>2 sekunders</b> afstand på tør vej, mere i regn og på sne og is.",
       "<b>Stoplængden</b> er reaktionslængden plus bremselængden. Bremselængden vokser med kvadratet på farten.",
       "Med <b>påhængsvogn</b> må du højst køre 80 km/t, med et 100 km/t-godkendt vogntog 100 km/t på motorvej. Tilpas altid farten til føre og udsyn."],
      [("Hvor lang er stoplængden ved 80 km/t?", ["Reaktionslængde: 80 ÷ 3,6 ≈ 22 m", "Bremselængde: (80 ÷ 10)² ÷ 2 = 32 m"], "Cirka 54 meter")],
      ["At tro, at bremselængden kun bliver dobbelt så lang ved dobbelt fart.", "At holde samme afstand i regn som på tør vej.", "At køre 130 km/t med påhængsvogn, fordi motorvejen har den grænse."],
      [("Hvorfor mindst 2 sekunder?", "Det giver tid til at opdage faren, reagere og bremse. På våd eller glat vej skal du bruge endnu mere."),
       ("Hvor hurtigt må jeg køre med påhængsvogn?", "Højst 80 km/t. Er vogntoget 100 km/t-godkendt, må du køre 100 km/t på motorvej, men aldrig hurtigere end vejens grænse.")],
      dict(qa=H_QA, tf=H_TF, topic="hastighed og afstand"),
      [(22, ctx(stopcalc, GEN)), (14, ctx(gap, GEN)), (12, ctx(trailer, GEN)), (10, ctx(weather, GEN)), (12, ctx(ratio, GEN)), (12, ctx(slow_react, GEN)),
       (12, ctx(follow_secs, GEN))]),
    U("overhaling-og-motorvej", 7, "Overhaling, fletning og kørsel på motorvej", "Overhaling og motorvej",
      "Teoriprøve kategori B: overhaling i venstre og højre side, hvor overhaling er forbudt, tilkørsel og frakørsel, lynlåsprincippet, nødsporet og motorstop på motorvej. 1000 spørgsmål.",
      "Overhal til venstre, kør i højre vognbane", "Hvornår du må passere i højre side, hvor det er forbudt, hvordan du kører ind på motorvejen, og hvordan fletning virker.",
      "Overhaling, vognbaneskift, fletning og kørsel på motorvej",
      ["Du overhaler i <b>venstre</b> side. I højre side må du passere et køretøj, der svinger til venstre.",
       "Overhaling er forbudt i og lige før <b>fodgængerfelter</b>, <b>jernbaneoverkørsler</b> og <b>vejkryds</b> og der, hvor udsynet er dårligt.",
       "På <b>motorvejen</b> kører du i højre vognbane. Fra tilkørslen tilpasser du farten, og når en vognbane slutter i kø, <b>fletter</b> I skiftevis."],
      [("Du overhaler en lastbil, der kører 60 km/t, med 80 km/t og skal 40 meter længere frem. Hvor lang tid tager det?", ["Forskel 20 km/t ≈ 5,6 m/s", "40 ÷ 5,6 ≈ 7 sekunder"], "Cirka 7 sekunder")],
      ["At sætte farten op, når nogen overhaler dig.", "At skifte vognbane længe før sammenfletningen og ikke lukke andre ind.", "At vende eller bakke på motorvejen efter en frakørsel, du kørte forbi."],
      [("Må jeg overhale i højre side på motorvejen?", "Kun når trafikken kører i kø i flere vognbaner. Ellers overhaler du i venstre side."),
       ("Hvad gør jeg ved motorstop på motorvejen?", "Kør om muligt ind i nødsporet, tænd havariblinket, sæt advarselstrekanten op og vent bag autoværnet. Ring 112, hvis der er fare.")],
      dict(qa=O_QA, tf=O_TF, topic="overhaling og motorvej"),
      [(20, ctx(overtake, GEN)), (16, ctx(merge, GEN)), (14, ctx(pass_time, GEN)), (12, ctx(pass_dist, GEN)), (14, ctx(where_pass, WX))]),
    U("standsning-og-parkering", 8, "Standsning og parkering: 5 og 10 meter, P-skive og undertavler", "Standsning og parkering",
      "Teoriprøve kategori B: hvor du må standse og parkere, 10 meter fra kryds, 5 meter før fodgængerfelt, 30 meter fra jernbaneoverkørsel, P-skive og tiderne på undertavler. 1000 spørgsmål.",
      "10 meter fra kryds, 5 meter før fodgængerfelt", "Forskellen på at standse og at parkere, parkering på en bakke, P-skiven og hvordan du læser sorte og røde tal og tal i parentes.",
      "Regler om standsning og parkering",
      ["Du må ikke standse eller parkere nærmere end <b>10 meter</b> fra en skærende kørebane eller nærmere end <b>5 meter</b> før et fodgængerfelt.",
       "Du parkerer i <b>højre</b> side, ikke på fortovet og ikke i tunneler. Nærmere end 30 meter fra en jernbaneoverkørsel må du ikke parkere.",
       "På undertavler gælder <b>sorte</b> tal hverdage, tal i <b>parentes</b> lørdage og <b>røde</b> tal søn- og helligdage. P-skiven stilles på næste hele kvarter."],
      [("Undertavlen viser 8–18, (9–13) og røde 11–15. Det er lørdag klokken 14. Gælder forbuddet?", ["Lørdag: tallene i parentes, 9–13", "14 er efter 13"], "Nej")],
      ["At standse nogle få meter før et fodgængerfelt for at sætte nogen af.", "At parkere med to hjul på fortovet.", "At læse de røde tal, som om de gjaldt lørdage."],
      [("Må jeg standse for at sætte nogen af, hvor der er parkering forbudt?", "Ja. Standsning under 3 minutter eller for af- og påstigning eller af- og pålæsning er ikke parkering. Ved standsning forbudt må du slet ikke standse."),
       ("Hvordan stiller jeg P-skiven?", "På det næste hele kvarter efter ankomsten. Kommer du 10.05, stiller du den på 10.15.")],
      dict(qa=P_QA, tf=P_TF, topic="standsning og parkering"),
      [(22, ctx(plate, GEN)), (18, ctx(ptime, GEN)), (24, ctx(spot, GEN))]),
]
