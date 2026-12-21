# -*- coding: utf-8 -*-
"""
Færdselstavler til teoriprøven kategori B (drv.py dk), tegnet i et felt på 100 x 100.
Grupper efter bekendtgørelsen om vejafmærkning: advarselstavler (A, hvid bund og rød kant), vigepligtstavler (B), forbudstavler (C),
påbudstavler (D, blå) og oplysningstavler (E). Højrekørsel: rundkørsel mod uret. Rødt og gult samtidig betyder, at der snart bliver grønt.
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
    """forbudstavler med hvid bund"""
    return circ(50, 50, 48, RED) + circ(50, 50, 37, WHT) + inner


def speed(v):
    return lambda: yring(T(50, 63, str(v), 34 if v < 100 else 27))


def ytri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 22), (83, 81), (17, 81)], WHT) + inner


def _unused_moose():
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
    g = rect(6, 6, 88, 88, WHT, BLK, 2, 6)
    g += poly([(16, 70), (16, 48), (28, 36), (40, 48), (40, 70)], BLK) + poly([(42, 70), (42, 40), (54, 28), (66, 40), (66, 70)], BLK)
    g += poly([(68, 70), (68, 52), (77, 43), (86, 52), (86, 70)], BLK) + path("M12 74H88", BLK, 3)
    if end:
        g += path("M12 86L88 14", RED, 6)
    return g


def motorvag(end=False):
    g = square(GRN) + path("M30 88C36 60 40 40 44 20M70 88C64 60 60 40 56 20", WHT, 6) + path("M50 86V72M50 60V48M50 38V28", WHT, 3)
    g += rect(36, 14, 28, 6, WHT, r=1)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def motortrafikled(end=False):
    g = square(GRN) + car(32, 38, 1.0, WHT, GRN)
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
    return lambda: (rect(4, 10, 92, 80, WHT, GRY, 1.5, 5) + T(50, 26, "ZONE", 14, BLK)
                    + circ(50, 58, 24, RED) + circ(50, 58, 18, WHT) + T(50, 66, str(v), 20, BLK))


# ---------------------------------------------------------------- advarselstavler (A)
S("kurve", "A", "", "farligt sving", "der kommer et farligt sving", "Sænke farten før svinget.", pl("zakret-prawo"))
S("kurver", "A", "", "flere farlige sving", "der kommer flere farlige sving, det første til venstre", "Sænke farten i god tid.", pl("zakrety-lewo"))
S("kryds", "A", "", "vejkryds", "der kommer et vejkryds, hvor højre vigepligt gælder", "Sænke farten og holde tilbage for trafik fra højre.", pl("rownorzedne"))
S("rundkorsel-a", "A", "", "rundkørsel", "der kommer en rundkørsel", "Sænke farten og gøre dig klar til at holde tilbage.", pl("rondo-a"))
S("bomme", "A", "", "jernbaneoverkørsel med bomme", "der kommer en jernbaneoverkørsel med bomme", "Sænke farten og se efter lys og bomme.", pl("przejazd-zapory"))
S("uden-bomme", "A", "", "jernbaneoverkørsel uden bomme", "der kommer en jernbaneoverkørsel uden bomme", "Sænke farten og se godt efter tog.", pl("przejazd-bez"))
S("indsnaevring", "A", "", "indsnævret vej", "vejen bliver smallere fra begge sider", "Sænke farten og se efter modkørende.", pl("zwezenie"))
S("vejarbejde", "A", "", "vejarbejde", "der foregår arbejde på vejen", "Sænke farten og se efter vejarbejdere og maskiner.", pl("roboty"))
S("glat", "A", "", "glat kørebane", "kørebanen kan være glat", "Køre roligt og undgå bratte opbremsninger og rattbevægelser.", pl("sliska"))
S("fodgaengere-a", "A", "", "fodgængerfelt", "der kommer et fodgængerfelt", "Sænke farten og se efter fodgængere.", pl("piesi-a"))
S("born", "A", "", "børn", "der kan være børn, for eksempel ved en skole eller legeplads", "Køre langsomt og være klar til at bremse.", pl("dzieci"))
S("vildt", "A", "", "vildt", "rådyr og andet vildt kan krydse vejen", "Sænke farten og holde øje med vejkanten, især i skumringen.", pl("zwierzeta"))
S("kvaeg", "A", "", "kvæg", "der kan være kreaturer på vejen", "Sænke farten og være klar til at standse.", lambda: ytri(path("M30 62H66M34 62V74M40 62V74M60 62V74M66 62V74", BLK, 3) + poly([(28, 62), (30, 50), (66, 50), (72, 58), (68, 62)], BLK)))
S("bakke", "A", "", "stejl nedkørsel", "der kommer en stejl nedkørsel", "Skifte til et lavere gear i tide og bruge motorbremsen.", pl("zjazd"))
S("ujaevn", "A", "", "ujævn vej", "kørebanen er ujævn, eller der kommer et bump", "Sænke farten.", pl("nierowna"))
S("cyklister", "A", "", "cyklister", "cyklister og knallertførere kan krydse eller køre ud på vejen", "Se efter cyklister og holde god afstand.", pl("rowerzysci"))
S("letbane", "A", "", "letbane", "en letbane krydser vejen", "Sænke farten og se efter letbanetoget.", pl("tramwaj"))
S("lys-a", "A", "", "signalregulering", "der kommer et lyskryds", "Være klar til at standse, hvis lyset viser rødt.", pl("sygnaly-a"))
S("fare", "A", "", "anden fare", "der kommer en fare, som ikke har sin egen tavle", "Sænke farten; en undertavle kan fortælle, hvad det er.", pl("inne"))
S("sne", "A", "", "risiko for is og sne", "kørebanen kan være isglat eller sneklædt", "Køre meget forsigtigt og øge afstanden.", pl("oszronienie"))
S("krydsmaerke", "A", "", "krydsmærke", "her er en jernbaneoverkørsel med ét spor: toget har altid forret", "Standse, hvis et tog nærmer sig, og lade toget passere.", kryss)
S("krydsmaerke-2", "A", "", "krydsmærke for flere spor", "her er en jernbaneoverkørsel med mere end ét spor", "Standse, hvis et tog nærmer sig; ét tog kan skjule et andet.", lambda: kryss(True))

# ---------------------------------------------------------------- vigepligtstavler (B)
S("vigepligt", "B", "B 11", "ubetinget vigepligt", "du har ubetinget vigepligt for trafikken på den vej, du kører ind på", "Sænke farten, standse om nødvendigt og holde tilbage.", give_way)
S("stop", "B", "B 12", "stop", "du skal standse helt og derefter holde tilbage", "Altid standse ved stoplinjen og derefter holde tilbage.", stop_sign)
S("hovedvej", "B", "", "hovedvej", "du kører på en hovedvej, og trafikken fra sidevejene har ubetinget vigepligt over for dig",
  "Køre videre, men se efter førere, som ikke holder tilbage.", huvudled)
S("hovedvej-slut", "B", "", "hovedvej ophører", "hovedvejen ophører", "Være opmærksom: efter tavlen gælder andre regler, ofte højre vigepligt.", lambda: huvudled(True))

# ---------------------------------------------------------------- forbudstavler (C)
for v in (30, 40, 50, 60, 70, 80, 90, 100):
    S("fart-%d" % v, "C", "C 55", "hastighedsbegrænsning %d km/t" % v, "du må ikke køre hurtigere end %d km/t" % v,
      "Ikke køre hurtigere end %d km/t og sænke farten, når det er nødvendigt." % v, speed(v))
S("lukket", "C", "", "al kørsel forbudt", "ingen køretøjer må køre på vejen i nogen retning", "Ikke køre ind; at trække en cykel er tilladt.", closed)
S("indkorsel", "C", "C 19", "indkørsel forbudt", "du må ikke køre ind på vejen fra denne retning", "Ikke køre ind, men vælge en anden vej.", no_entry)
S("cykel-forbud", "C", "", "cykling forbudt", "cyklister må ikke køre her", "Som cyklist stå af og trække cyklen.", uk("no-cycling"))
S("venstre-forbud", "C", "", "venstresving forbudt", "du må ikke svinge til venstre i næste kryds", "Ikke svinge til venstre; køre ligeud eller til højre.", uk("no-left-turn"))
S("hojre-forbud", "C", "", "højresving forbudt", "du må ikke svinge til højre i næste kryds", "Ikke svinge til højre; køre ligeud eller til venstre.", uk("no-right-turn"))
S("u-vending", "C", "", "U-vending forbudt", "du må ikke vende her", "Ikke vende på dette sted.", uk("no-u-turn"))
S("overhaling", "C", "C 41", "overhalingsforbud", "du må ikke overhale motorkøretøjer med mere end to hjul",
  "Blive bag køretøjet foran, til forbuddet ophører.", no_overtake)
S("parkering-forbudt", "C", "C 62", "parkering forbudt", "du må ikke parkere her; standsning i under 3 minutter og af- og påstigning er tilladt",
  "Ikke parkere; kun standse kort for af- og påstigning eller af- og pålæsning.", no_park)
S("standsning-forbudt", "C", "C 61", "standsning forbudt", "du må hverken standse eller parkere her", "Ikke standse, heller ikke for at sætte nogen af.", no_stop)
S("zone-40", "C", "", "zone med hastighedsbegrænsning 40 km/t", "i hele området må du ikke køre hurtigere end 40 km/t", "Ikke køre hurtigere end 40 km/t i hele zonen.", zone_sign(40))

# ---------------------------------------------------------------- påbudstavler (D)
S("rundkorsel", "D", "", "rundkørsel", "trafikken kører rundt om midterøen i pilenes retning", "Køre mod uret rundt om midterøen.", pl("ruch-okrezny"))
S("hojre-om", "D", "", "påbudt passage til højre", "du skal passere til højre for tavlen", "Køre til højre for tavlen.", pl("nakaz-omijania"))
S("ligeud", "D", "", "påbudt kørselsretning ligeud", "du skal køre ligeud", "Køre ligeud, ikke svinge.", pl("nakaz-prosto"))
S("cykelsti", "D", "", "cykelsti", "vejen er en cykelsti", "Ikke køre bil på cykelstien.", pl("droga-rowerow"))
S("gangsti", "D", "", "gangsti", "vejen er kun for gående", "Ikke køre med køretøjer på gangstien.", pl("droga-pieszych"))

# ---------------------------------------------------------------- oplysningstavler (E)
S("motorvej", "E", "E 42", "motorvej", "her begynder en motorvej", "Kun køre med et køretøj, som må og kan køre mindst 40 km/t.", motorvag)
S("motorvej-slut", "E", "E 44", "motorvej ophører", "motorvejen ophører", "Gøre dig klar til lavere fart og anden trafik.", lambda: motorvag(True))
S("motortrafikvej", "E", "E 43", "motortrafikvej", "her begynder en motortrafikvej", "Kun køre med et køretøj, som må og kan køre mindst 40 km/t.", motortrafikled)
S("motortrafikvej-slut", "E", "E 45", "motortrafikvej ophører", "motortrafikvejen ophører", "Gøre dig klar til anden trafik og lavere fart.", lambda: motortrafikled(True))
S("byzone", "E", "E 55", "tættere bebygget område (byzone)", "her begynder byzone: 50 km/t, med mindre andet er skiltet", "Sænke farten til højst 50 km/t, hvis ikke andet er skiltet.", town)
S("byzone-slut", "E", "E 56", "byzone ophører", "byzonen ophører", "Herefter gælder 80 km/t, hvis ikke andet er skiltet.", lambda: town(True))
S("opholdsomrade", "E", "E 51", "opholds- og legeområde", "her begynder et opholds- og legeområde: højst 15 km/t, og de gående har forret", "Køre højst 15 km/t og kun parkere på afmærkede pladser.", gangfart)
S("opholdsomrade-slut", "E", "E 52", "opholds- og legeområde ophører", "opholds- og legeområdet ophører", "Holde tilbage for trafikken, når du kører ud af området.", lambda: gangfart(True))
S("parkering", "E", "E 33", "parkering", "her må du parkere", "Her må du parkere; læs undertavlerne.", de("parken"))
S("fodgaengerfelt", "E", "E 17", "fodgængerfelt", "her er et fodgængerfelt", "Holde tilbage for gående, som er ude i eller på vej ud i fodgængerfeltet.", de("fussgaengerueberweg"))
S("blind-vej", "E", "", "blind vej", "vejen er blind for kørende", "Kun køre ind, hvis du skal derhen eller vil vende.", de("sackgasse"))
S("ensrettet", "E", "", "ensrettet færdsel", "vejen må kun befærdes i pilens retning", "Kun køre i pilens retning.", one_way)

GROUP_NAMES = {"A": "advarselstavler", "B": "vigepligtstavler", "C": "forbudstavler", "D": "påbudstavler", "E": "oplysningstavler"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='færdselstavle'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='fire færdselstavler A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- lyskurve (i Danmark findes rødt og gult samtidig) ----------
LIGHTS = [
    ("rodt", ["on", None, None], "rødt lys", "Standse før stoplinjen og vente."),
    ("rodt-gult", ["on", "on", None], "rødt og gult lys samtidig", "Gøre dig klar til at køre, men vente til der bliver grønt."),
    ("gront", [None, None, "on"], "grønt lys", "Køre, hvis vejen er fri; ved sving holde tilbage for gående og cyklister."),
    ("gult", [None, "on", None], "gult lys", "Standse, med mindre du ikke kan standse sikkert."),
    ("gult-blink", [None, "flash", None], "blinkende gult lys", "Køre forsigtigt; tavlerne og de almindelige vigepligtsregler gælder."),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='lyskurv'>%s</svg></div>" % light(st, fl)


# ---------- afmærkning (du kører opad i højre side; midterlinjer er hvide i Danmark) ----------
CENTRE = {
    "spaerre": ("spærrelinje (fuldt optrukket hvid linje)", "S", False),
    "dobbelt": ("dobbelt spærrelinje", "SS", False),
    "midt": ("almindelig vognbanelinje (korte streger)", "B", True),
    "varsel": ("varsellinje (lange streger og korte mellemrum)", "V", True),
    "halv-brudt": ("spærrelinje og punkteret linje ved siden af hinanden, punkteret i din side", "BS", True),
    "halv-hel": ("spærrelinje og punkteret linje ved siden af hinanden, fuldt optrukket i din side", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        elif p == "V":
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='30 8'/>" % (x, WHT)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='10 22'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='vej set ovenfra'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


def teeth_svg():
    g = rect(0, 0, 160, 120, "#5b5f63", r=0) + path("M0 44H160", WHT, 2)
    g += "".join(poly([(14 + 22 * i, 52), (30 + 22 * i, 52), (22 + 22 * i, 66)], WHT) for i in range(6))
    g += rect(52, 78, 24, 36, "#2b6cb0", r=5) + rect(55, 84, 18, 9, "#cfe3ff", r=2)
    return "<div class='qfig'><svg viewBox='0 0 160 120' width='160' role='img' aria-label='hajtænder'>%s</svg></div>" % g
