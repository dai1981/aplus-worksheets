# -*- coding: utf-8 -*-
"""
Vägmärken för körkortsteori B (drv.py se), ritade i en ruta 100 x 100.
Grupper enligt vägmärkesförordningen (2007:90): varningsmärken (A, gul botten och röd kant), väjningspliktsmärken (B),
förbudsmärken (C, gul botten och röd kant), påbudsmärken (D, blå) och anvisningsmärken (E).
Högertrafik: cirkulationsplats moturs. Rött och gult samtidigt betyder att det snart blir grönt.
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
    return PL.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def yring(inner=""):
    """svenska förbudsmärken har gul botten"""
    return circ(50, 50, 48, RED) + circ(50, 50, 37, YEL) + inner


def speed(v):
    return lambda: yring(T(50, 63, str(v), 34 if v < 100 else 27))


def ytri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 22), (83, 81), (17, 81)], YEL) + inner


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
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(20, 17), (80, 17), (50, 71)], YEL)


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
    return yring(car(22, 40, 0.7, RED, YEL) + car(52, 40, 0.7, BLK, YEL))


def no_entry():
    return circ(50, 50, 48, RED, WHT, 1.5) + rect(18, 42, 64, 16, WHT, r=2)


def closed():
    return yring()


def no_park():
    return circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76", RED, 9)


def no_stop():
    return circ(50, 50, 48, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76M76 24L24 76", RED, 9)


def zone_sign(v):
    return lambda: (rect(4, 10, 92, 80, WHT, GRY, 1.5, 5) + T(50, 26, "ZON", 14, BLK)
                    + circ(50, 58, 24, RED) + circ(50, 58, 18, YEL) + T(50, 66, str(v), 20, BLK))


# ---------------------------------------------------------------- varningsmärken (A)
S("kurva", "A", "", "varning för farlig kurva", "det kommer en farlig kurva", "Sänka farten före kurvan.", pl("zakret-prawo"))
S("kurvor", "A", "", "varning för flera farliga kurvor", "det kommer flera farliga kurvor, den första åt vänster", "Sänka farten i god tid.", pl("zakrety-lewo"))
S("korsning", "A", "", "varning för vägkorsning", "det kommer en korsning där högerregeln gäller", "Sänka farten och lämna företräde åt trafik från höger.", pl("rownorzedne"))
S("cirk-a", "A", "", "varning för cirkulationsplats", "det kommer en cirkulationsplats", "Sänka farten och förbereda dig för väjningsplikt.", pl("rondo-a"))
S("bommar", "A", "", "varning för järnvägskorsning med bommar", "det kommer en järnvägskorsning med bommar", "Sänka farten och se efter ljus och bommar.", pl("przejazd-zapory"))
S("utan-bommar", "A", "", "varning för järnvägskorsning utan bommar", "det kommer en järnvägskorsning utan bommar", "Sänka farten och se noga efter tåg.", pl("przejazd-bez"))
S("avsmalnande", "A", "", "varning för avsmalnande väg", "vägen blir smalare från båda sidor", "Sänka farten och se upp för mötande trafik.", pl("zwezenie"))
S("vagarbete", "A", "", "varning för vägarbete", "det pågår arbete på vägen", "Sänka farten och se upp för vägarbetare och maskiner.", pl("roboty"))
S("slirig", "A", "", "varning för slirig vägbana", "vägbanan kan vara hal", "Köra lugnt och undvika hastiga inbromsningar och styrrörelser.", pl("sliska"))
S("overgangsstalle-a", "A", "", "varning för övergångsställe", "det kommer ett övergångsställe", "Sänka farten och se upp för gående.", pl("piesi-a"))
S("barn", "A", "", "varning för barn", "det kan finnas barn, till exempel vid en skola eller lekplats", "Köra långsamt och vara beredd att bromsa.", pl("dzieci"))
S("alg", "A", "", "varning för älg", "en älg kan komma ut på vägen", "Sänka farten och hålla uppsikt över vägkanterna, särskilt i skymning.", moose)
S("radjur", "A", "", "varning för rådjur", "rådjur kan korsa vägen", "Sänka farten och se upp i vägrenen, särskilt i gryning och skymning.", pl("zwierzeta"))
S("nedforsbacke", "A", "", "varning för brant nedförslutning", "det kommer en brant nedförsbacke", "Växla ner i tid och motorbromsa.", pl("zjazd"))
S("ojamn", "A", "", "varning för ojämn väg", "vägbanan är ojämn eller det kommer ett farthinder", "Sänka farten.", pl("nierowna"))
S("cyklister", "A", "", "varning för cyklande och mopedförare", "cyklister och mopedförare kan korsa eller köra ut på vägen", "Se upp för cyklister och hålla avstånd.", pl("rowerzysci"))
S("sparvag", "A", "", "varning för spårväg", "en spårväg korsar vägen", "Sänka farten och se upp för spårvagnen.", pl("tramwaj"))
S("signaler-a", "A", "", "varning för trafiksignal", "det kommer en trafiksignal", "Vara beredd att stanna om signalen visar rött.", pl("sygnaly-a"))
S("fara", "A", "", "varning för annan fara", "det kommer en fara som inte har ett eget märke", "Sänka farten; en tilläggstavla kan tala om vad det är.", pl("inne"))
S("is", "A", "", "varning för halka", "vägbanan kan vara frusen eller snöig", "Köra mycket försiktigt och öka avståndet.", pl("oszronienie"))
S("kryss", "A", "", "kryssmärke", "här är en järnvägskorsning med ett spår: tåget har alltid företräde", "Stanna om ett tåg närmar sig och låta tåget passera.", kryss)
S("kryss-2", "A", "", "kryssmärke för flera spår", "här är en järnvägskorsning med mer än ett spår", "Stanna om ett tåg närmar sig; ett tåg kan dölja ett annat.", lambda: kryss(True))

# ---------------------------------------------------------------- väjningspliktsmärken (B)
S("vajningsplikt", "B", "B1", "väjningsplikt", "du har väjningsplikt mot trafiken på vägen du kör in på", "Sänka farten, stanna om det behövs och lämna företräde.", give_way)
S("stopplikt", "B", "B2", "stopplikt", "du måste stanna och sedan lämna företräde", "Alltid stanna vid stopplinjen och sedan lämna företräde.", stop_sign)
S("huvudled", "B", "B4", "huvudled", "du kör på en huvudled och trafik från anslutande vägar har väjningsplikt mot dig",
  "Köra vidare, men se upp för förare som inte lämnar företräde.", huvudled)
S("huvudled-slut", "B", "B5", "huvudled upphör", "huvudleden upphör", "Vara uppmärksam: efter märket gäller andra regler, ofta högerregeln.", lambda: huvudled(True))

# ---------------------------------------------------------------- förbudsmärken (C)
for v in (30, 40, 50, 60, 70, 80):
    S("max-%d" % v, "C", "C31", "hastighetsbegränsning %d km/h" % v, "du får inte köra fortare än %d km/h" % v,
      "Inte köra fortare än %d km/h och sänka farten när det behövs." % v, speed(v))
S("stangd", "C", "", "förbud mot trafik med fordon", "inga fordon får köra på vägen i någon riktning", "Inte köra in; att leda en cykel går bra.", closed)
S("infart", "C", "", "förbud mot infart med fordon", "du får inte köra in på vägen från det här hållet", "Inte köra in och välja en annan väg.", no_entry)
S("cykel-forbud", "C", "", "förbud mot trafik med cykel och moped klass II", "cyklister och förare av moped klass II får inte köra här", "Som cyklist stiga av och leda cykeln.", uk("no-cycling"))
S("vanster-forbud", "C", "", "förbud mot sväng i korsning", "du får inte svänga vänster i nästa korsning", "Inte svänga vänster; köra rakt fram eller höger.", uk("no-left-turn"))
S("hoger-forbud", "C", "", "förbud mot sväng åt höger", "du får inte svänga höger i nästa korsning", "Inte svänga höger; köra rakt fram eller vänster.", uk("no-right-turn"))
S("u-sving", "C", "", "förbud mot U-sväng", "du får inte göra en U-sväng här", "Inte vända på den här platsen.", uk("no-u-turn"))
S("omkorning", "C", "", "förbud mot omkörning", "du får inte köra om motordrivna fordon med fler än två hjul; cyklister, mopeder och motorcyklar får du köra om",
  "Stanna kvar bakom bilen framför tills förbudet upphör.", no_overtake)
S("parkering-forbud", "C", "", "förbud att parkera fordon", "du får inte parkera här; att stanna för att släppa av någon eller lasta går bra",
  "Inte parkera; bara stanna kort för att släppa av eller på passagerare eller lasta.", no_park)
S("stanna-forbud", "C", "", "förbud att stanna och parkera fordon", "du får varken stanna eller parkera här", "Inte stanna, inte ens för att släppa av någon.", no_stop)
S("zon-30", "C", "", "zon med hastighetsbegränsning 30 km/h", "i hela området får du inte köra fortare än 30 km/h", "Inte köra fortare än 30 km/h i hela zonen.", zone_sign(30))

# ---------------------------------------------------------------- påbudsmärken (D)
S("cirkulation", "D", "", "cirkulationsplats", "trafiken kör runt mittön i pilarnas riktning", "Köra moturs runt mittön.", pl("ruch-okrezny"))
S("hoger-om", "D", "", "påbjuden passage höger om", "du måste passera på höger sida om märket", "Köra till höger om märket.", pl("nakaz-omijania"))
S("rakt-fram", "D", "", "påbjuden körriktning rakt fram", "du måste köra rakt fram", "Köra rakt fram, inte svänga.", pl("nakaz-prosto"))
S("cykelbana", "D", "", "påbjuden cykelbana", "banan är för cyklister och förare av moped klass II", "Inte köra bil på cykelbanan.", pl("droga-rowerow"))
S("gangbana", "D", "", "påbjuden gångbana", "banan är bara för gående", "Inte köra fordon på gångbanan.", pl("droga-pieszych"))

# ---------------------------------------------------------------- anvisningsmärken (E)
S("motorvag", "E", "E1", "motorväg", "här börjar en motorväg", "Bara köra med ett fordon som kan och får köra i minst 40 km/h.", motorvag)
S("motorvag-slut", "E", "", "motorväg upphör", "motorvägen upphör", "Förbereda dig på lägre fart och annan trafik.", lambda: motorvag(True))
S("motortrafikled", "E", "", "motortrafikled", "här börjar en motortrafikled", "Bara köra med ett fordon som kan och får köra i minst 40 km/h.", motortrafikled)
S("motortrafikled-slut", "E", "", "motortrafikled upphör", "motortrafikleden upphör", "Förbereda dig på annan trafik och lägre fart.", lambda: motortrafikled(True))
S("tattbebyggt", "E", "", "tättbebyggt område", "här börjar ett tättbebyggt område; om inget annat anges gäller 50 km/h", "Sänka farten till högst 50 km/h om inget annat anges.", town)
S("tattbebyggt-slut", "E", "", "tättbebyggt område upphör", "det tättbebyggda området upphör", "Utanför tättbebyggt område gäller 70 km/h om inget annat anges.", lambda: town(True))
S("gangfart", "E", "", "gångfartsområde", "här börjar ett gångfartsområde: högst gångfart och gående har företräde", "Köra i gångfart och bara parkera på markerade platser.", gangfart)
S("gangfart-slut", "E", "", "gångfartsområde upphör", "gångfartsområdet upphör", "Lämna företräde åt trafiken när du kör ut från området.", lambda: gangfart(True))
S("parkering", "E", "", "parkering", "här får du parkera", "Här får du parkera; läs tilläggstavlorna.", de("parken"))
S("overgangsstalle", "E", "", "övergångsställe", "här är ett övergångsställe", "Lämna företräde åt gående som är ute på eller på väg ut på övergångsstället.", de("fussgaengerueberweg"))
S("atervandsvag", "E", "", "återvändsväg", "vägen är återvändsväg för fordon", "Bara köra in om du ska dit eller vill vända.", de("sackgasse"))
S("enkelriktat", "E", "", "enkelriktad trafik", "vägen får bara köras i pilens riktning", "Bara köra i pilens riktning.", one_way)

GROUP_NAMES = {"A": "varningsmärken", "B": "väjningspliktsmärken", "C": "förbudsmärken", "D": "påbudsmärken", "E": "anvisningsmärken"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='vägmärke'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='fyra vägmärken A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- trafiksignal (i Sverige finns rött och gult samtidigt) ----------
LIGHTS = [
    ("rott", ["on", None, None], "rött ljus", "Stanna före stopplinjen och vänta."),
    ("rott-gult", ["on", "on", None], "rött och gult ljus samtidigt", "Förbereda dig på att köra, men vänta tills det blir grönt."),
    ("gront", [None, None, "on"], "grönt ljus", "Köra om vägen är fri; vid sväng lämna företräde åt gående och cyklister."),
    ("gult", [None, "on", None], "gult ljus", "Stanna, om det inte går att stanna säkert."),
    ("gult-blink", [None, "flash", None], "blinkande gult ljus", "Köra försiktigt; vägmärkena och de vanliga väjningsreglerna gäller."),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='trafiksignal'>%s</svg></div>" % light(st, fl)


# ---------- linjer på vägen (du kör uppåt på höger sida) ----------
CENTRE = {
    "sparr": ("spärrlinje (heldragen linje)", "S", False),
    "dubbel": ("dubbel spärrlinje", "SS", False),
    "mitt": ("mittlinje (korta streck)", "B", True),
    "varning": ("varningslinje (långa streck och korta mellanrum)", "V", True),
    "halv-bruten": ("spärrlinje och streckad linje bredvid varandra, streckad på din sida", "BS", True),
    "halv-hel": ("spärrlinje och streckad linje bredvid varandra, heldragen på din sida", "SB", False),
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
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='väg sedd uppifrån'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


def teeth_svg():
    g = rect(0, 0, 160, 120, "#5b5f63", r=0) + path("M0 44H160", WHT, 2)
    g += "".join(poly([(14 + 22 * i, 52), (30 + 22 * i, 52), (22 + 22 * i, 66)], WHT) for i in range(6))
    g += rect(52, 78, 24, 36, "#2b6cb0", r=5) + rect(55, 84, 18, 9, "#cfe3ff", r=2)
    return "<div class='qfig'><svg viewBox='0 0 160 120' width='160' role='img' aria-label='väjningslinje med vita trianglar'>%s</svg></div>" % g
