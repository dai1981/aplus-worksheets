# -*- coding: utf-8 -*-
"""
Znaki drogowe do testów na prawo jazdy (drv.py pl), rysowane w polu 100 x 100.
Grupy według rozporządzenia w sprawie znaków i sygnałów drogowych: ostrzegawcze (A, żółte tło), zakazu (B), nakazu (C), informacyjne (D).
Ruch prawostronny: rondo przeciwnie do ruchu wskazówek zegara.
  SIGNS[key]: group, nr, name, meaning, action, draw; sign(key), one(key), board([keys]) jak w de_drv_signs.
"""
import uk_drv_signs as UK
import de_drv_signs as DE
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, person, car, bike, light, n

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
GRY = "#555"
ring, blue = UK.ring, UK.blue
INNER = "points='50,22 83,81 17,81' fill='%s'" % WHT

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def yellow(f):
    """polskie znaki ostrzegawcze mają żółte tło"""
    return lambda: f().replace(INNER, "points='50,22 83,81 17,81' fill='%s'" % YEL, 1)


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def a(k):
    return yellow(uk(k))


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(20, 17), (80, 17), (50, 71)], YEL)


def one_way():
    return DE.square() + arrow("M50 82V34", (50, 18), -90, 12, 22, WHT)


def houses(end=False):
    g = rect(4, 18, 92, 64, WHT, BLK, 2, 4)
    g += poly([(14, 70), (14, 48), (26, 36), (38, 48), (38, 70)], BLK) + poly([(40, 70), (40, 40), (52, 28), (64, 40), (64, 70)], BLK)
    g += poly([(66, 70), (66, 52), (76, 42), (86, 52), (86, 70)], BLK) + path("M10 72H90", BLK, 3)
    if end:
        g += path("M10 78L90 22", RED, 6)
    return g


def express(end=False):
    g = DE.square() + car(32, 32, 1.0, WHT, BLU) + path("M18 70H82M24 62V78M76 62V78", WHT, 4)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def x_tri():
    return yellow(lambda: UK.tri(path("M36 44L64 72M64 44L36 72", BLK, 7)))()


def roundabout_tri():
    return yellow(lambda: UK.tri("<g transform='translate(50 60) scale(0.7) translate(-50 -52)'>%s</g>"
                                 % UK.circ_arrows(BLK, 50, 52, 16, False, 5, 10)))()


def tram_tri():
    g = rect(32, 40, 36, 30, BLK, r=4) + rect(36, 45, 28, 10, YEL, r=1) + path("M50 40V30M42 30H58", BLK, 3)
    return yellow(lambda: UK.tri(g))()


def u_turn():
    return uk("no-u-turn")()


def zone30():
    return (rect(6, 10, 88, 80, WHT, GRY, 1.5, 6) + T(50, 28, "STREFA", 14) + circ(50, 56, 24, RED) + circ(50, 56, 17.5, WHT)
            + T(50, 65, "30", 23))


def post(k):
    g = rect(34, 6, 32, 88, WHT, GRY, 1.2, 2)
    for i in range(k):
        y = 30 + 24 * i
        g += poly([(34, y), (66, y - 14), (66, y - 2), (34, y + 12)], RED)
    return g


# ---------------------------------------------------------------- znaki ostrzegawcze (A)
S("zakret-prawo", "A", "A-1", "niebezpieczny zakręt w prawo", "przed tobą jest niebezpieczny zakręt w prawo",
  "Zmniejszyć prędkość przed zakrętem.", a("bend-right"))
S("zakrety-lewo", "A", "A-4", "niebezpieczne zakręty – pierwszy w lewo", "przed tobą są dwa zakręty, pierwszy w lewo",
  "Odpowiednio wcześniej zwolnić.", a("double-bend"))
S("rownorzedne", "A", "A-5", "skrzyżowanie dróg równorzędnych", "na najbliższym skrzyżowaniu obowiązuje zasada prawej ręki",
  "Zwolnić i ustąpić pierwszeństwa pojazdom nadjeżdżającym z prawej strony.", x_tri)
S("podporzadkowana", "A", "A-6a", "skrzyżowanie z drogą podporządkowaną występującą po obu stronach",
  "na najbliższym skrzyżowaniu masz pierwszeństwo przed pojazdami z dróg bocznych", "Jechać dalej, ale uważać na pojazdy wyjeżdżające z bocznych dróg.", yellow(de("vorfahrt")))
S("ustap", "A", "A-7", "ustąp pierwszeństwa", "musisz ustąpić pierwszeństwa pojazdom na drodze, na którą wjeżdżasz",
  "Zwolnić, w razie potrzeby się zatrzymać i ustąpić pierwszeństwa.", give_way)
S("rondo-a", "A", "A-8", "skrzyżowanie o ruchu okrężnym", "przed tobą jest skrzyżowanie o ruchu okrężnym (rondo)",
  "Zwolnić i przygotować się do ustąpienia pierwszeństwa.", roundabout_tri)
S("przejazd-zapory", "A", "A-9", "przejazd kolejowy z zaporami", "przed tobą jest przejazd kolejowy z zaporami lub półzaporami",
  "Zwolnić i obserwować zapory oraz sygnalizację.", a("level-crossing-barrier"))
S("przejazd-bez", "A", "A-10", "przejazd kolejowy bez zapór", "przed tobą jest przejazd kolejowy bez zapór",
  "Zwolnić i przed przejazdem upewnić się, że nie nadjeżdża pociąg.", a("level-crossing-no-barrier"))
S("nierowna", "A", "A-11", "nierówna droga", "nawierzchnia drogi jest nierówna", "Zwolnić, żeby nie stracić panowania nad pojazdem.", a("uneven-road"))
S("zwezenie", "A", "A-12a", "zwężenie jezdni – dwustronne", "jezdnia zwęża się z obu stron", "Zwolnić i uważać na pojazdy z przeciwka.", a("road-narrows"))
S("roboty", "A", "A-14", "roboty na drodze", "przed tobą są roboty drogowe", "Zwolnić i uważać na pracowników oraz maszyny.", a("road-works"))
S("sliska", "A", "A-15", "śliska jezdnia", "jezdnia może być śliska", "Zwolnić i unikać gwałtownego hamowania i skręcania.", a("slippery-road"))
S("piesi-a", "A", "A-16", "przejście dla pieszych", "przed tobą jest przejście dla pieszych", "Zwolnić i uważać na pieszych.", a("pedestrians"))
S("dzieci", "A", "A-17", "dzieci", "w pobliżu mogą być dzieci, na przykład przy szkole lub placu zabaw", "Zwolnić i być gotowym do hamowania.", a("children"))
S("zwierzeta", "A", "A-18b", "zwierzęta dzikie", "na jezdnię mogą wybiec dzikie zwierzęta", "Zwolnić i obserwować pobocza, zwłaszcza o zmierzchu.", yellow(de("wildwechsel")))
S("zjazd", "A", "A-22", "niebezpieczny spadek", "przed tobą jest stromy spadek drogi", "Wcześniej wrzucić niższy bieg i hamować silnikiem.", a("steep-hill-down"))
S("podjazd", "A", "A-23", "stromy podjazd", "przed tobą jest stromy podjazd", "Wcześniej zmienić bieg na niższy.", a("steep-hill-up"))
S("rowerzysci", "A", "A-24", "rowerzyści", "rowerzyści mogą przejeżdżać przez jezdnię lub wjeżdżać na nią", "Uważać na rowerzystów i zachować odstęp.", a("cycle-route"))
S("tramwaj", "A", "A-21", "tramwaj", "przed tobą tory tramwajowe przecinają jezdnię", "Zwolnić i uważać na tramwaj.", tram_tri)
S("sygnaly-a", "A", "A-29", "sygnały świetlne", "przed tobą jest sygnalizacja świetlna", "Być gotowym do zatrzymania, bo może się zapalić światło czerwone.", a("traffic-signals"))
S("inne", "A", "A-30", "inne niebezpieczeństwo", "przed tobą jest niebezpieczeństwo, dla którego nie ma osobnego znaku",
  "Zwolnić i uważać; tabliczka pod znakiem może określać rodzaj niebezpieczeństwa.", a("other-danger"))
S("oszronienie", "A", "A-32", "oszronienie jezdni", "jezdnia może być oblodzona lub oszroniona", "Jechać bardzo ostrożnie i zwiększyć odstęp.", a("ice"))

# ---------------------------------------------------------------- znaki zakazu (B)
S("zakaz-ruchu", "B", "B-1", "zakaz ruchu w obu kierunkach", "na tę drogę nie wolno wjeżdżać żadnym pojazdom",
  "Nie wjeżdżać; rower można prowadzić.", lambda: ring())
S("zakaz-wjazdu", "B", "B-2", "zakaz wjazdu", "nie wolno wjeżdżać na tę drogę z tego kierunku", "Nie wjeżdżać i wybrać inną drogę.", uk("no-entry"))
S("zakaz-rowerow", "B", "B-9", "zakaz wjazdu rowerów", "rowerzyści nie mogą tu jechać", "Jako rowerzysta zsiąść i prowadzić rower.", uk("no-cycling"))
S("stop", "B", "B-20", "stop", "musisz się zatrzymać i ustąpić pierwszeństwa",
  "Zawsze się zatrzymać – przy linii zatrzymania albo w miejscu, z którego widać drogę – i ustąpić pierwszeństwa.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("zakaz-lewo", "B", "B-21", "zakaz skręcania w lewo", "nie wolno skręcać w lewo na najbliższym skrzyżowaniu", "Nie skręcać w lewo; jechać prosto albo w prawo.", uk("no-left-turn"))
S("zakaz-prawo", "B", "B-22", "zakaz skręcania w prawo", "nie wolno skręcać w prawo na najbliższym skrzyżowaniu", "Nie skręcać w prawo; jechać prosto albo w lewo.", uk("no-right-turn"))
S("zakaz-zawracania", "B", "B-23", "zakaz zawracania", "nie wolno zawracać na najbliższym skrzyżowaniu", "Nie zawracać w tym miejscu.", u_turn)
S("zakaz-wyprzedzania", "B", "B-25", "zakaz wyprzedzania", "nie wolno wyprzedzać pojazdów silnikowych wielośladowych",
  "Jechać za pojazdem przed sobą, dopóki zakaz nie przestanie obowiązywać.", de("ueberholverbot"))
for v in (30, 40, 50, 70):
    S("predkosc-%d" % v, "B", "B-33", "ograniczenie prędkości do %d km/h" % v, "nie wolno jechać szybciej niż %d km/h" % v,
      "Jechać nie szybciej niż %d km/h, a wolniej, jeśli wymagają tego warunki." % v, speed(v))
S("zakaz-postoju", "B", "B-35", "zakaz postoju", "nie wolno tu parkować; zatrzymanie do 1 minuty jest dozwolone",
  "Nie parkować; można się tylko krótko zatrzymać, nie dłużej niż minutę.", uk("no-waiting"))
S("zakaz-zatrzymywania", "B", "B-36", "zakaz zatrzymywania się", "nie wolno się tu zatrzymywać ani parkować", "Nie zatrzymywać się nawet na chwilę.", uk("no-stopping"))
S("zakaz-pieszych", "B", "B-41", "zakaz ruchu pieszych", "piesi nie mogą tędy iść", "Jako pieszy wybrać inną drogę.", uk("no-pedestrians"))
S("koniec-zakazow", "B", "B-42", "koniec zakazów", "kończą się zakazy wyrażone wcześniejszymi znakami zakazu (oprócz zakazów postoju i zatrzymywania)",
  "Stosować znowu ogólne zasady, na przykład zwykłe ograniczenie prędkości.", de("ende-verbote"))
S("strefa-30", "B", "B-43", "strefa ograniczonej prędkości", "w całej strefie nie wolno jechać szybciej niż podana prędkość",
  "W całej strefie jechać nie szybciej niż 30 km/h.", zone30)

# ---------------------------------------------------------------- znaki nakazu (C)
S("nakaz-prawo", "C", "C-2", "nakaz jazdy w prawo za znakiem", "musisz skręcić w prawo za znakiem", "Skręcić w prawo.", de("rechts-abbiegen"))
S("nakaz-prosto", "C", "C-5", "nakaz jazdy prosto", "musisz jechać prosto", "Jechać prosto, nie skręcać.", uk("ahead-only"))
S("nakaz-omijania", "C", "C-9", "nakaz jazdy z prawej strony znaku", "musisz ominąć wysepkę lub przeszkodę z prawej strony",
  "Ominąć znak z prawej strony.", de("rechts-vorbei"))
S("ruch-okrezny", "C", "C-12", "ruch okrężny", "jazda po skrzyżowaniu dookoła wyspy w kierunku wskazanym strzałkami",
  "Jechać dookoła wyspy przeciwnie do ruchu wskazówek zegara.", de("kreisverkehr"))
S("droga-rowerow", "C", "C-13", "droga dla rowerów", "to jest droga dla rowerów; rowerzyści muszą z niej korzystać",
  "Nie wjeżdżać samochodem na drogę dla rowerów.", de("radweg"))
S("droga-pieszych", "C", "C-16", "droga dla pieszych", "ta droga jest przeznaczona dla pieszych", "Nie wjeżdżać pojazdem na drogę dla pieszych.", de("gehweg"))

# ---------------------------------------------------------------- znaki informacyjne (D)
S("pierwszenstwo", "D", "D-1", "droga z pierwszeństwem", "jedziesz drogą z pierwszeństwem i masz pierwszeństwo na skrzyżowaniach",
  "Jechać dalej, ale uważać na kierowców, którzy mogą nie ustąpić.", de("vorfahrtstrasse"))
S("koniec-pierwszenstwa", "D", "D-2", "koniec drogi z pierwszeństwem", "kończy się droga z pierwszeństwem",
  "Przygotować się do innych zasad pierwszeństwa, często zasady prawej ręki.", de("ende-vorfahrtstrasse"))
S("jednokierunkowa", "D", "D-3", "droga jednokierunkowa", "jezdnia jest przeznaczona do ruchu w jednym kierunku", "Jechać tylko w kierunku strzałki.", one_way)
S("bez-przejazdu", "D", "D-4a", "droga bez przejazdu", "droga nie ma przejazdu dla pojazdów", "Wjeżdżać tylko wtedy, gdy masz tam cel lub chcesz zawrócić.", de("sackgasse"))
S("przejscie", "D", "D-6", "przejście dla pieszych", "tu jest przejście dla pieszych", "Zbliżać się ostrożnie i ustąpić pierwszeństwa pieszym.", de("fussgaengerueberweg"))
S("ekspresowa", "D", "D-7", "droga ekspresowa", "tu zaczyna się droga ekspresowa", "Jechać tylko pojazdem, który może jechać co najmniej 40 km/h.", express)
S("koniec-ekspresowej", "D", "D-8", "koniec drogi ekspresowej", "kończy się droga ekspresowa", "Przygotować się do niższych ograniczeń prędkości.", lambda: express(True))
S("autostrada", "D", "D-9", "autostrada", "tu zaczyna się autostrada", "Jechać tylko pojazdem, który może jechać co najmniej 40 km/h.", uk("start-motorway"))
S("koniec-autostrady", "D", "D-10", "koniec autostrady", "kończy się autostrada", "Przygotować się do niższych ograniczeń prędkości i ruchu z przeciwka.", uk("end-motorway"))
S("parking", "D", "D-18", "parking", "tu jest miejsce przeznaczone do postoju pojazdów", "Tu można parkować, przestrzegając warunków na tabliczce.", de("parken"))
S("strefa-zamieszkania", "D", "D-40", "strefa zamieszkania", "pieszy może korzystać z całej szerokości drogi i ma pierwszeństwo; prędkość do 20 km/h",
  "Jechać nie szybciej niż 20 km/h i ustępować pieszym.", de("verkehrsberuhigt"))
S("obszar-zabudowany", "D", "D-42", "obszar zabudowany", "zaczyna się obszar zabudowany; obowiązuje prędkość do 50 km/h",
  "Zwolnić do 50 km/h.", houses)
S("koniec-obszaru", "D", "D-43", "koniec obszaru zabudowanego", "kończy się obszar zabudowany", "Poza obszarem zabudowanym jechać nie szybciej niż 90 km/h, jeśli znaki nie mówią inaczej.",
  lambda: houses(True))

GROUP_NAMES = {"A": "znaki ostrzegawcze", "B": "znaki zakazu", "C": "znaki nakazu", "D": "znaki informacyjne"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='znak drogowy'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='cztery znaki drogowe A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


def post_svg(k):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='110' role='img' aria-label='słupek wskaźnikowy'>%s</svg></div>" % post(k)


# ---------- sygnalizator ----------
LIGHTS = [
    ("czerwone", ["on", None, None], "sygnał czerwony", "Zatrzymać się przed linią zatrzymania i czekać."),
    ("czerwone-zolte", ["on", "on", None], "sygnał czerwony i żółty jednocześnie", "Stać dalej; za chwilę zapali się sygnał zielony."),
    ("zielone", [None, None, "on"], "sygnał zielony", "Jechać, jeśli droga jest wolna, a przy skręcaniu ustąpić pieszym i rowerzystom."),
    ("zolte", [None, "on", None], "sygnał żółty", "Zatrzymać się przed skrzyżowaniem, jeśli da się to zrobić bezpiecznie."),
    ("czerwone-strzalka", ["on", None, "right"], "sygnał czerwony i zieloną strzałkę w prawo",
     "Zatrzymać się, a potem skręcić w prawo, nie utrudniając ruchu innym."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='sygnalizator'>%s</svg></div>" % light(states, False)


# ---------- linie na jezdni (jedziesz prawym pasem w górę) ----------
CENTRE = {
    "ciagla": ("linia pojedyncza ciągła (P-2)", "S", False),
    "podwojna": ("linia podwójna ciągła (P-4)", "SS", False),
    "przerywana": ("linia pojedyncza przerywana (P-1)", "B", True),
    "jednostronna-przer": ("linia jednostronnie przekraczalna, po twojej stronie przerywana (P-3)", "BS", True),
    "jednostronna-ciagla": ("linia jednostronnie przekraczalna, po twojej stronie ciągła (P-3)", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='droga widziana z góry'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
