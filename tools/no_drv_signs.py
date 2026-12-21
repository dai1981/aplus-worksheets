# -*- coding: utf-8 -*-
"""
Trafikkskilt for teoriprøven klasse B (drv.py no), tegnet i en rute 100 x 100.
Grupper etter skiltforskriften: fareskilt (A, hvit bunn og rød kant), vikepliktskilt (B), forbudsskilt (C, hvit bunn og rød kant),
påbudsskilt (D, blå) og opplysningsskilt (E, blå). Høyretrafikk: rundkjøring mot klokka. Rødt og gult samtidig betyr at det snart blir grønt.
  SIGNS[key]: group, nr, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import pl_drv_signs as PL
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, car, light, n

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
GRY = "#555"

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def pl(k):
    f = PL.SIGNS[k]["draw"]
    return lambda: f().replace(YEL, WHT).replace(YEL.lower(), WHT)


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def yring(inner=""):
    """norske forbudsskilt har hvit bunn"""
    return circ(50, 50, 48, RED) + circ(50, 50, 37, WHT) + inner


def speed(v):
    return lambda: yring(T(50, 63, str(v), 34 if v < 100 else 27))


def ytri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 22), (83, 81), (17, 81)], WHT) + inner


def moose():
    g = poly([(34, 64), (36, 52), (58, 50), (66, 56), (66, 64)], BLK)
    g += path("M38 64V76M44 64V76M58 64V76M64 64V76", BLK, 3)
    g += poly([(58, 50), (66, 40), (72, 42), (70, 50), (66, 56)], BLK)
    g += path("M66 40L60 32M66 40L64 30M68 40L74 32", BLK, 2.5)
    return ytri(g)


def kryss(double=False):
    g = path("M18 18L82 82M82 18L18 82", RED, 14) + path("M18 18L82 82M82 18L18 82", WHT, 8)
    if double:
        g += rect(40, 84, 20, 14, WHT, RED, 2) + path("M44 92H56", RED, 2)
    return g


def huvudled(end=False):
    g = poly([(50, 4), (96, 50), (50, 96), (4, 50)], WHT, GRY, 1) + poly([(50, 16), (84, 50), (50, 84), (16, 50)], YEL)
    if end:
        g += path("M22 78L78 22", BLK, 5)
    return g


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(20, 17), (80, 17), (50, 71)], WHT)


def stop_sign():
    return octagon() + T(50, 59, "STOP", 25, WHT)


def square(fill=BLU):
    return rect(6, 6, 88, 88, fill, WHT, 2, 6)


def town(end=False):
    g = square()
    g += poly([(16, 70), (16, 48), (28, 36), (40, 48), (40, 70)], WHT) + poly([(42, 70), (42, 40), (54, 28), (66, 40), (66, 70)], WHT)
    g += poly([(68, 70), (68, 52), (77, 43), (86, 52), (86, 70)], WHT) + path("M12 74H88", WHT, 3)
    if end:
        g += path("M12 86L88 14", RED, 6)
    return g


def motorvag(end=False):
    g = square() + path("M30 88C36 60 40 40 44 20M70 88C64 60 60 40 56 20", WHT, 6) + path("M50 86V72M50 60V48M50 38V28", WHT, 3)
    g += rect(36, 14, 28, 6, WHT, r=1)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def motortrafikled(end=False):
    g = square() + car(32, 38, 1.0, WHT, BLU)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def gangfart(end=False):
    g = DE.calm()
    if end:
        g += path("M10 84L90 16", RED, 6)
    return g


def one_way():
    return square() + arrow("M50 82V34", (50, 18), -90, 12, 22, WHT)


def no_overtake():
    return yring(car(22, 40, 0.7, RED, WHT) + car(52, 40, 0.7, BLK, WHT))


def no_entry():
    return circ(50, 50, 48, RED, WHT, 1.5) + rect(18, 42, 64, 16, WHT, r=2)


def closed():
    return yring()


def no_park():
    return circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76", RED, 9)


def no_stop():
    return circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76M76 24L24 76", RED, 9)


def zone_sign(v):
    return lambda: (rect(4, 10, 92, 80, WHT, GRY, 1.5, 5) + T(50, 26, "SONE", 14, BLK)
                    + circ(50, 58, 24, RED) + circ(50, 58, 18, WHT) + T(50, 66, str(v), 20, BLK))


# ---------------------------------------------------------------- fareskilt (A)
S("kurve", "A", "100", "farlig sving", "det kommer en farlig sving", "Senke farten før svingen.", pl("zakret-prawo"))
S("kurver", "A", "102", "farlige svinger", "det kommer flere farlige svinger, den første til venstre", "Senke farten i god tid.", pl("zakrety-lewo"))
S("kryss", "A", "", "vegkryss", "det kommer et kryss der høyreregelen gjelder", "Senke farten og vike for trafikk fra høyre.", pl("rownorzedne"))
S("rundkjoring-a", "A", "", "rundkjøring", "det kommer en rundkjøring", "Senke farten og gjøre deg klar til å vike.", pl("rondo-a"))
S("bommer", "A", "", "planovergang med bommer", "det kommer en planovergang med bommer", "Senke farten og se etter lys og bommer.", pl("przejazd-zapory"))
S("uten-bommer", "A", "", "planovergang uten bommer", "det kommer en planovergang uten bommer", "Senke farten og se godt etter tog.", pl("przejazd-bez"))
S("smalere", "A", "", "smalere veg", "vegen blir smalere fra begge sider", "Senke farten og se opp for møtende trafikk.", pl("zwezenie"))
S("vegarbeid", "A", "", "vegarbeid", "det pågår arbeid på vegen", "Senke farten og se opp for vegarbeidere og maskiner.", pl("roboty"))
S("glatt", "A", "", "glattkjøring", "kjørebanen kan være glatt", "Kjøre rolig og unngå brå bremsing og rattbevegelser.", pl("sliska"))
S("gangfelt-a", "A", "", "gangfelt", "det kommer et gangfelt", "Senke farten og se opp for gående.", pl("piesi-a"))
S("barn", "A", "", "barn", "det kan være barn, for eksempel ved en skole eller lekeplass", "Kjøre sakte og være klar til å bremse.", pl("dzieci"))
S("elg", "A", "", "elg", "en elg kan komme ut i vegen", "Senke farten og følge med på vegkantene, særlig i skumringen.", moose)
S("dyr", "A", "", "rådyr", "rådyr kan krysse vegen", "Senke farten og se opp i vegkanten, særlig i grålysningen og skumringen.", pl("zwierzeta"))
S("bakke", "A", "", "bratt bakke", "det kommer en bratt nedoverbakke", "Gire ned i tide og bruke motorbremsen.", pl("zjazd"))
S("ujevn", "A", "", "ujevn veg", "kjørebanen er ujevn eller det kommer et fartshump", "Senke farten.", pl("nierowna"))
S("syklende", "A", "", "syklende", "syklister og mopedførere kan krysse eller kjøre ut i vegen", "Se opp for syklister og holde god avstand.", pl("rowerzysci"))
S("sporveg", "A", "", "sporvogn", "en sporveg krysser vegen", "Senke farten og se opp for trikken.", pl("tramwaj"))
S("lys-a", "A", "", "trafikklys", "det kommer et trafikklys", "Være klar til å stanse hvis lyset viser rødt.", pl("sygnaly-a"))
S("fare", "A", "", "annen fare", "det kommer en fare som ikke har et eget skilt", "Senke farten; et underskilt kan fortelle hva det er.", pl("inne"))
S("is", "A", "", "glatt kjørebane på grunn av is eller snø", "kjørebanen kan være frosset eller snødekt", "Kjøre svært forsiktig og øke avstanden.", pl("oszronienie"))
S("kryssmerke", "A", "", "kryssmerke", "her er en planovergang med ett spor: toget har alltid forrang", "Stanse hvis et tog nærmer seg og la toget passere.", kryss)
S("kryssmerke-2", "A", "", "kryssmerke for flere spor", "her er en planovergang med mer enn ett spor", "Stanse hvis et tog nærmer seg; ett tog kan skjule et annet.", lambda: kryss(True))

# ---------------------------------------------------------------- vikepliktskilt (B)
S("vikeplikt", "B", "202", "vikeplikt", "du har vikeplikt for trafikken på vegen du kjører inn på", "Senke farten, stanse om det trengs og vike.", give_way)
S("stopp", "B", "204", "stopp", "du må stanse helt og deretter vike", "Alltid stanse ved stopplinjen og deretter vike.", stop_sign)
S("forkjorsveg", "B", "206", "forkjørsveg", "du kjører på en forkjørsveg, og trafikk fra sidevegene har vikeplikt for deg",
  "Kjøre videre, men se opp for førere som ikke viker.", huvudled)
S("forkjorsveg-slutt", "B", "208", "slutt på forkjørsveg", "forkjørsvegen slutter", "Være oppmerksom: etter skiltet gjelder andre regler, ofte høyreregelen.", lambda: huvudled(True))

# ---------------------------------------------------------------- forbudsskilt (C)
for v in (30, 40, 50, 60, 70, 80, 90, 100):
    S("fart-%d" % v, "C", "362", "fartsgrense %d km/t" % v, "du får ikke kjøre fortere enn %d km/t" % v,
      "Ikke kjøre fortere enn %d km/t og senke farten når det trengs." % v, speed(v))
S("stengt", "C", "306.0", "forbudt for alle kjøretøy", "ingen kjøretøy får kjøre på vegen i noen retning", "Ikke kjøre inn; å trille en sykkel går bra.", closed)
S("innkjoring", "C", "302", "innkjøring forbudt", "du får ikke kjøre inn på vegen fra denne retningen", "Ikke kjøre inn, men velge en annen veg.", no_entry)
S("sykkel-forbud", "C", "", "forbudt for syklende", "syklister får ikke kjøre her", "Som syklist gå av og trille sykkelen.", uk("no-cycling"))
S("venstre-forbud", "C", "", "forbudt for venstresving", "du får ikke svinge til venstre i neste kryss", "Ikke svinge til venstre; kjøre rett fram eller til høyre.", uk("no-left-turn"))
S("hoyre-forbud", "C", "", "forbudt for høyresving", "du får ikke svinge til høyre i neste kryss", "Ikke svinge til høyre; kjøre rett fram eller til venstre.", uk("no-right-turn"))
S("u-sving", "C", "", "forbudt for u-sving", "du får ikke snu her", "Ikke snu på dette stedet.", uk("no-u-turn"))
S("forbikjoring", "C", "334", "forbikjøring forbudt", "du får ikke kjøre forbi motorvogner med mer enn to hjul",
  "Bli liggende bak bilen foran til forbudet slutter.", no_overtake)
S("parkering-forbudt", "C", "372", "parkering forbudt", "du får ikke parkere her; å stanse for å slippe av noen eller laste går bra",
  "Ikke parkere; bare stanse kort for å slippe av eller på passasjerer eller laste.", no_park)
S("stans-forbudt", "C", "370", "stans forbudt", "du får verken stanse eller parkere her", "Ikke stanse, heller ikke for å slippe av noen.", no_stop)
S("sone-30", "C", "", "fartsgrensesone 30 km/t", "i hele området får du ikke kjøre fortere enn 30 km/t", "Ikke kjøre fortere enn 30 km/t i hele sonen.", zone_sign(30))

# ---------------------------------------------------------------- påbudsskilt (D)
S("rundkjoring", "D", "", "påbudt kjøreretning i rundkjøring", "trafikken kjører rundt midtøya i pilenes retning", "Kjøre mot klokka rundt midtøya.", pl("ruch-okrezny"))
S("hoyre-om", "D", "", "påbudt kjørefelt til høyre", "du må passere på høyre side av skiltet", "Kjøre til høyre for skiltet.", pl("nakaz-omijania"))
S("rett-fram", "D", "", "påbudt kjøreretning rett fram", "du må kjøre rett fram", "Kjøre rett fram, ikke svinge.", pl("nakaz-prosto"))
S("sykkelveg", "D", "", "påbudt sykkelveg", "vegen er for syklister", "Ikke kjøre bil på sykkelvegen.", pl("droga-rowerow"))
S("gangveg", "D", "", "påbudt gangveg", "vegen er bare for gående", "Ikke kjøre kjøretøy på gangvegen.", pl("droga-pieszych"))

# ---------------------------------------------------------------- opplysningsskilt (E)
S("motorveg", "E", "503", "motorveg", "her begynner en motorveg", "Bare kjøre med et kjøretøy som kan og får kjøre minst 40 km/t.", motorvag)
S("motorveg-slutt", "E", "504", "motorveg slutter", "motorvegen slutter", "Gjøre deg klar for lavere fart og annen trafikk.", lambda: motorvag(True))
S("motortrafikkveg", "E", "505", "motortrafikkveg", "her begynner en motortrafikkveg", "Bare kjøre med et kjøretøy som kan og får kjøre minst 40 km/t.", motortrafikled)
S("motortrafikkveg-slutt", "E", "506", "motortrafikkveg slutter", "motortrafikkvegen slutter", "Gjøre deg klar for annen trafikk og lavere fart.", lambda: motortrafikled(True))
S("gatetun", "E", "", "gatetun", "her begynner et gatetun: høyst gangfart og de gående har forrang", "Kjøre i gangfart og bare parkere på merkede plasser.", gangfart)
S("gatetun-slutt", "E", "", "slutt på gatetun", "gatetunet slutter", "Vike for trafikken når du kjører ut av gatetunet.", lambda: gangfart(True))
S("parkering", "E", "552", "parkering", "her får du parkere", "Her får du parkere; les underskiltene.", de("parken"))
S("gangfelt", "E", "516", "gangfelt", "her er et gangfelt", "Vike for gående som er på vei ut i eller er i gangfeltet.", de("fussgaengerueberweg"))
S("blindveg", "E", "", "blindveg", "vegen er blindveg for kjøretøy", "Bare kjøre inn hvis du skal dit eller vil snu.", de("sackgasse"))
S("envegskjoring", "E", "", "envegskjøring", "vegen får bare kjøres i pilens retning", "Bare kjøre i pilens retning.", one_way)

GROUP_NAMES = {"A": "fareskilt", "B": "vikepliktskilt", "C": "forbudsskilt", "D": "påbudsskilt", "E": "opplysningsskilt"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='trafikkskilt'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='fire trafikkskilt A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- trafikklys (i Norge finnes rødt og gult samtidig) ----------
LIGHTS = [
    ("rodt", ["on", None, None], "rødt lys", "Stanse foran stopplinjen og vente."),
    ("rodt-gult", ["on", "on", None], "rødt og gult lys samtidig", "Gjøre deg klar til å kjøre, men vente til det blir grønt."),
    ("gront", [None, None, "on"], "grønt lys", "Kjøre hvis vegen er fri; ved sving vike for gående og syklister."),
    ("gult", [None, "on", None], "gult lys", "Stanse, hvis du ikke kan stanse trygt."),
    ("gult-blink", [None, "flash", None], "blinkende gult lys", "Kjøre forsiktig; skiltene og de vanlige vikepliktsreglene gjelder."),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='trafikklys'>%s</svg></div>" % light(st, fl)


# ---------- oppmerking (du kjører oppover på høyre side; midtlinjer er gule i Norge) ----------
CENTRE = {
    "sperre": ("sperrelinje (heltrukken gul linje)", "S", False),
    "dobbel": ("dobbel sperrelinje", "SS", False),
    "midt": ("vanlig midtlinje (korte streker)", "B", True),
    "varsel": ("varsellinje (lange streker og korte mellomrom)", "V", True),
    "halv-brutt": ("sperrelinje og stiplet linje ved siden av hverandre, stiplet på din side", "BS", True),
    "halv-hel": ("sperrelinje og stiplet linje ved siden av hverandre, heltrukken på din side", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, YEL, 3)
        elif p == "V":
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='30 8'/>" % (x, YEL)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='10 22'/>" % (x, YEL)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='veg sett ovenfra'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


def teeth_svg():
    g = rect(0, 0, 160, 120, "#5b5f63", r=0) + path("M0 44H160", WHT, 2)
    g += "".join(poly([(14 + 22 * i, 52), (30 + 22 * i, 52), (22 + 22 * i, 66)], WHT) for i in range(6))
    g += rect(52, 78, 24, 36, "#2b6cb0", r=5) + rect(55, 84, 18, 9, "#cfe3ff", r=2)
    return "<div class='qfig'><svg viewBox='0 0 160 120' width='160' role='img' aria-label='vikelinje med hvite trekanter'>%s</svg></div>" % g
