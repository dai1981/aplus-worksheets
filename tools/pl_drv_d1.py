# -*- coding: utf-8 -*-
"""Testy na prawo jazdy kat. B, część 1: znaki ostrzegawcze, zakazu, nakazu, informacyjne, sygnalizacja, polecenia policjanta i linie (drv.py pl znaki-i-sygnaly)."""
import drv
import pl_drv_signs as S
import pl_drv_q as Q
from sci_common import item
from us_dmv import near, cap
from pl_common import pl

A_, B_, C_, D_ = S.keys("A"), S.keys("B"), S.keys("C"), S.keys("D")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("pl", *a, **k)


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


GEN = ["", "Jedziesz samochodem osobowym.", "Jedziesz ze znajomymi na wycieczkę.", "Jedziesz z dwoma pasażerami.", "Jedziesz pożyczonym samochodem.",
       "Jedziesz z instruktorem na kursie.", "Jedziesz rano do pracy.", "Wieziesz dziecko do szkoły."]
WX = ["", "Jest noc.", "Pada deszcz.", "Jest mgła.", "Jest wczesny ranek.", "Oślepia cię słońce."]


def pkt(p):
    return "%d %s" % (p, pl(p, "punkt", "punkty", "punktów"))


def zl(x):
    return ("%d zł" % x) if x < 1000 else ("%d %03d zł" % (x // 1000, x % 1000)).replace(" ", "\u00a0", 1)


# taryfikator: przekroczenie prędkości (do km/h, zł, punkty)
SPEED = [(10, 50, 1), (15, 100, 2), (20, 200, 3), (25, 300, 5), (30, 400, 7), (40, 800, 9), (50, 1000, 11), (60, 1500, 13), (70, 2000, 14), (999, 2500, 15)]


def fine(over):
    for lim, z, p in SPEED:
        if over <= lim:
            return z, p


# ================================================================ znaki ostrzegawcze
A_QA = [
    ("Jaki kształt i kolor mają w Polsce znaki ostrzegawcze?", "Trójkąt wierzchołkiem do góry z czerwoną obwódką i żółtym tłem",
     ["Koło z czerwoną obwódką i białym tłem", "Niebieski kwadrat z białym symbolem", "Trójkąt wierzchołkiem w dół z czerwoną obwódką"],
     "Znaki ostrzegawcze (seria A) to trójkąty z czerwoną obwódką na żółtym tle, wierzchołkiem do góry. Wyjątkiem jest A-7 „ustąp pierwszeństwa”."),
    ("W jakiej odległości od miejsca niebezpiecznego stawia się zwykle znaki ostrzegawcze poza obszarem zabudowanym?", "150–300 m",
     ["Do 50 m", "500–700 m", "Dokładnie 1 km"],
     "Poza obszarem zabudowanym znaki ostrzegawcze stoją zwykle 150–300 m przed niebezpieczeństwem, w obszarze zabudowanym do 100 m, a na autostradach i drogach ekspresowych 300–500 m."),
    ("W jakiej odległości od miejsca niebezpiecznego stawia się znaki ostrzegawcze w obszarze zabudowanym?", "Do 100 m przed tym miejscem",
     ["150–300 m przed tym miejscem", "300–500 m przed tym miejscem", "Zawsze za tym miejscem"],
     "W obszarze zabudowanym jedzie się wolniej, dlatego znak stoi bliżej – do 100 m przed niebezpieczeństwem."),
    ("W jakiej odległości stawia się znaki ostrzegawcze na autostradzie i drodze ekspresowej?", "300–500 m przed niebezpieczeństwem",
     ["Do 100 m przed niebezpieczeństwem", "150–300 m przed niebezpieczeństwem", "Ponad 2 km przed niebezpieczeństwem"],
     "Przy dużych prędkościach potrzeba więcej miejsca, dlatego znaki stoją 300–500 m przed niebezpieczeństwem."),
    ("Czego wymaga od ciebie znak ostrzegawczy?", "Zachowania szczególnej ostrożności i dostosowania prędkości",
     ["Zatrzymania się przed znakiem", "Użycia sygnału dźwiękowego", "Włączenia świateł awaryjnych"],
     "Znak ostrzegawczy niczego nie zakazuje, ale uprzedza o niebezpieczeństwie. Trzeba jechać ostrożniej."),
    ("Pod znakiem ostrzegawczym jest tabliczka „200 m”. Co oznacza?", "Niebezpieczeństwo zaczyna się za około 200 m",
     ["Niebezpieczeństwo trwa na odcinku 200 m", "Dalej wolno jechać tylko 200 m", "Odstęp od pojazdu przed tobą ma wynosić 200 m"],
     "Tabliczka z samą odległością podaje, jak daleko od znaku jest miejsce niebezpieczne."),
    ("Pod znakiem ostrzegawczym jest tabliczka „1,5 km” ze strzałkami w górę i w dół. Co oznacza?", "Niebezpieczny odcinek ma około 1,5 km długości",
     ["Niebezpieczeństwo zaczyna się dopiero za 1,5 km", "Od tego miejsca obowiązuje 15 km/h", "Za 1,5 km zaczyna się autostrada"],
     "Tabliczka ze strzałkami podaje długość odcinka drogi, na którym występuje niebezpieczeństwo."),
    ("Co oznacza znak A-5 „skrzyżowanie dróg równorzędnych”?", "Na najbliższym skrzyżowaniu obowiązuje zasada prawej ręki",
     ["Na najbliższym skrzyżowaniu masz pierwszeństwo", "Na skrzyżowaniu trzeba się zawsze zatrzymać", "Skręcanie w prawo jest zakazane"],
     "Na skrzyżowaniu równorzędnym ustępujesz pierwszeństwa pojazdom nadjeżdżającym z prawej strony."),
    ("Co oznacza znak A-6a?", "Że na najbliższym skrzyżowaniu masz pierwszeństwo przed pojazdami z dróg bocznych",
     ["Że na najbliższym skrzyżowaniu obowiązuje zasada prawej ręki", "Że droga się kończy", "Że za skrzyżowaniem jest rondo"],
     "Gruba pionowa linia na znaku A-6a to twoja droga – ma pierwszeństwo. Cieńsze linie to drogi podporządkowane."),
    ("Słupek wskaźnikowy z trzema kreskami stoi przed przejazdem kolejowym. Gdzie?", "Najdalej od przejazdu, zwykle przy znaku A-9 lub A-10",
     ["Bezpośrednio przy torach", "W połowie drogi do przejazdu", "Za przejazdem kolejowym"],
     "Słupki mają trzy, dwie i jedną kreskę: trzy przy znaku ostrzegawczym, dwie w 2/3 odległości, a jedną w 1/3 odległości od znaku do przejazdu."),
    ("Co oznacza krzyż św. Andrzeja przed przejazdem kolejowym?", "Pojazd szynowy ma pierwszeństwo na przejeździe",
     ["Przejazd jest zamknięty na stałe", "Można jechać, bo przejazd ma zapory", "Trzeba zawrócić"],
     "Krzyż św. Andrzeja stoi bezpośrednio przed przejazdem bez zapór. Przed nim ustępujesz pierwszeństwa pociągowi."),
    ("Co oznacza znak „śliska jezdnia”?", "Jezdnia może być śliska, na przykład po deszczu",
     ["Za znakiem jest myjnia", "Dalej mogą jechać tylko pojazdy z oponami zimowymi", "Obowiązuje zakaz wyprzedzania"],
     "Na śliskiej jezdni jedź wolniej i unikaj gwałtownego hamowania, przyspieszania i skręcania."),
    ("Przed tobą na jezdnię wybiega sarna. Co jest najrozsądniejsze?", "Mocno hamować, trzymać prosto kierownicę i użyć klaksonu",
     ["Gwałtownie skręcić w bok, gdziekolwiek", "Przyspieszyć, żeby szybciej przejechać", "Zamknąć oczy i czekać"],
     "Gwałtowne omijanie często kończy się zderzeniem z drzewem albo z pojazdem z przeciwka. Lepiej hamować i trzymać tor jazdy."),
    ("Co oznacza znak A-30 „inne niebezpieczeństwo”?", "Niebezpieczeństwo, dla którego nie ma osobnego znaku",
     ["Kontrolę policyjną", "Koniec wszystkich zakazów", "Miejsce, w którym nie wolno się zatrzymać"],
     "Znak A-30 ostrzega przed niebezpieczeństwem bez własnego znaku. Często tabliczka pod nim podaje, o co chodzi."),
    ("Czym różni się znak A-9 od A-10?", "A-9 ostrzega przed przejazdem z zaporami, a A-10 przed przejazdem bez zapór",
     ["A-9 ostrzega przed tramwajem, a A-10 przed pociągiem", "A-9 stoi za przejazdem, a A-10 przed nim", "Nie ma różnicy"],
     "Na znaku A-9 jest płot (zapory), a na A-10 parowóz – przejazd bez zapór."),
]
A_TF = [
    "znaki ostrzegawcze mają kształt trójkąta wierzchołkiem [do góry|w dół|w lewo|w prawo]",
    "w Polsce znaki ostrzegawcze mają tło [żółte|białe|niebieskie|zielone]",
    "poza obszarem zabudowanym znaki ostrzegawcze stoją zwykle [150–300|20–50|500–700|1000–1500] m przed niebezpieczeństwem",
    "w obszarze zabudowanym znak ostrzegawczy stoi [do 100 m|300–500 m|1 km|2 km] przed niebezpieczeństwem",
    "na autostradzie znaki ostrzegawcze stoją [300–500|50–100|150–200|20–30] m przed niebezpieczeństwem",
    "znak A-5 oznacza na najbliższym skrzyżowaniu [zasadę prawej ręki|twoje pierwszeństwo|obowiązek zatrzymania|zakaz zawracania]",
    "słupek z jedną kreską stoi [najbliżej przejazdu kolejowego|najdalej od przejazdu|za przejazdem|przy znaku A-9]",
    "słupek z trzema kreskami stoi [najdalej od przejazdu kolejowego|najbliżej przejazdu|za przejazdem|na torach]",
    "na znaku A-10 jest [parowóz|płot|tramwaj|krzyż]",
    "przy znaku „zwierzęta dzikie” zwierzęta wychodzą na drogę najczęściej [o zmierzchu i o świcie|w samo południe|tylko w zimie|tylko w nocy z soboty na niedzielę]",
    "na śliskiej jezdni należy unikać [gwałtownego hamowania i skręcania|łagodnej jazdy|zwiększania odstępu|zmniejszania prędkości]",
    "przed stromym spadkiem należy wcześniej wrzucić [niższy bieg|najwyższy bieg|luz|wsteczny bieg]",
    "tabliczka z samą odległością pod znakiem ostrzegawczym podaje, [jak daleko jest niebezpieczeństwo|z jaką prędkością jechać|gdzie wolno parkować|jak długi jest obszar zabudowany]",
    ("znak ostrzegawczy wymaga szczególnej ostrożności", "znak ostrzegawczy zawsze zakazuje dalszej jazdy"),
    ("przy zwężeniu jezdni trzeba się liczyć z pojazdami z przeciwka", "przy zwężeniu jezdni zawsze masz pierwszeństwo"),
]
HAZ = [("inne", "Niebezpieczeństwo bez osobnego znaku"), ("dzieci", "Dzieci w pobliżu szkoły lub placu zabaw"), ("zwierzeta", "Dzikie zwierzęta na drodze"),
       ("sliska", "Śliska jezdnia"), ("oszronienie", "Oblodzona lub oszroniona jezdnia"), ("roboty", "Roboty drogowe"),
       ("piesi-a", "Przejście dla pieszych"), ("rowerzysci", "Rowerzyści przejeżdżający przez jezdnię"), ("przejazd-bez", "Przejazd kolejowy bez zapór"),
       ("przejazd-zapory", "Przejazd kolejowy z zaporami"), ("zjazd", "Stromy spadek drogi"), ("podjazd", "Stromy podjazd"),
       ("zwezenie", "Jezdnia zwężająca się z obu stron"), ("nierowna", "Nierówna nawierzchnia"), ("sygnaly-a", "Sygnalizacja świetlna"),
       ("zakret-prawo", "Niebezpieczny zakręt w prawo"), ("zakrety-lewo", "Dwa zakręty, pierwszy w lewo"), ("rownorzedne", "Skrzyżowanie dróg równorzędnych"),
       ("tramwaj", "Tory tramwajowe przecinające jezdnię"), ("rondo-a", "Rondo")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Przed czym ostrzega cię ten znak?", a, w, "Znak %s „%s”: %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


WHERE = [("poza obszarem zabudowanym", "150–300 m przed niebezpieczeństwem"), ("w obszarze zabudowanym", "do 100 m przed niebezpieczeństwem"),
         ("na autostradzie", "300–500 m przed niebezpieczeństwem"), ("na drodze ekspresowej", "300–500 m przed niebezpieczeństwem")]


def a_dist(R, lv):
    k = R.choice(A_[:20])
    wo, a = R.choice(WHERE)
    z = R.choice([None, 50, 80, 100, 150, 200, 250, 300, 400, 500])
    if z:
        opts = ["około %d m za znakiem" % x for x in (50, 80, 100, 150, 200, 250, 300, 400, 500) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Jedziesz %s. Pod tym znakiem jest tabliczka „%d m”. Gdzie zaczyna się niebezpieczeństwo?" % (wo, z),
                    "Około %d m za znakiem" % z, [cap(o) for o in opts[:3]], "Tabliczka podaje odległość od znaku do miejsca niebezpiecznego: około %d m." % z)
    w = ["Do 100 m przed niebezpieczeństwem", "150–300 m przed niebezpieczeństwem", "300–500 m przed niebezpieczeństwem", "Dokładnie w miejscu niebezpiecznym"]
    a = cap(a)
    return item(S.one(k) + "Jedziesz %s. Pod znakiem nie ma tabliczki. Gdzie zwykle stoi taki znak?" % wo, a, [x for x in w if x != a],
                "Znaki ostrzegawcze stoją: w obszarze zabudowanym do 100 m, poza nim 150–300 m, a na autostradach i drogach ekspresowych 300–500 m przed niebezpieczeństwem.")


def posts(R, lv):
    d = R.choice([150, 180, 210, 240, 270, 300])
    k = R.choice([1, 2, 3])
    m = {3: d, 2: d * 2 // 3, 1: d // 3}[k]
    a = "Około %d m" % m
    w = ["Około %d m" % x for x in sorted({d, d * 2 // 3, d // 3, d // 2, d + 60, 30}) if x != m]
    R.shuffle(w)
    return item(S.post_svg(k) + "Znak A-10 stoi %d m przed przejazdem kolejowym. Mijasz słupek wskaźnikowy jak na rysunku (%s). "
                "Jak daleko jest jeszcze do przejazdu?" % (d, "%d %s" % (k, pl(k, "kreska", "kreski", "kresek"))), a, w[:3],
                "Słupek z trzema kreskami stoi przy znaku, z dwiema w 2/3, a z jedną w 1/3 odległości od znaku do przejazdu. "
                "Tu: %d m × %s ≈ %d m." % (d, {3: "1", 2: "2/3", 1: "1/3"}[k], m))


def deer(R, lv):
    v = R.choice([50, 60, 70, 80, 90])
    react = v / 10 * 3
    brake = (v / 10) ** 2 / 2
    s = round(react + brake)
    a = "Około %d m" % s
    w = ["Około %d m" % x for x in sorted({round(react), round(brake), s * 2, s + 20, max(5, s - 20)}) if x != s]
    R.shuffle(w)
    return item(S.one("zwierzeta") + "Jedziesz %d km/h obok tego znaku. Ile metrów potrzebujesz mniej więcej do zatrzymania, licząc czas reakcji "
                "(prędkość ÷ 10 × 3) i drogę hamowania ((prędkość ÷ 10)² ÷ 2)?" % v, a, w[:3],
                "Droga reakcji: %d ÷ 10 × 3 = %d m. Droga hamowania: (%d ÷ 10)² ÷ 2 = %d m. Razem około %d m." % (v, round(react), v, round(brake), s))


# ================================================================ znaki zakazu i nakazu
B_QA = [
    ("Co musisz zrobić przy znaku B-20 „stop”?", "Zatrzymać się i ustąpić pierwszeństwa, nawet gdy droga jest pusta",
     ["Zatrzymać się tylko wtedy, gdy coś jedzie", "Powoli przejechać, jeśli droga wygląda na wolną", "Użyć klaksonu i ostrożnie wjechać"],
     "Przy znaku „stop” trzeba się zawsze zatrzymać: przy linii zatrzymania albo w miejscu, z którego widać drogę."),
    ("Co musisz zrobić przy znaku A-7 „ustąp pierwszeństwa”?", "Ustąpić pierwszeństwa i zatrzymać się tylko wtedy, gdy to potrzebne",
     ["Zawsze zatrzymać się na 3 sekundy", "Szybko przyspieszyć i włączyć się do ruchu", "Ostrzec klaksonem kierowców na drodze głównej"],
     "Przy znaku A-7 nie musisz się zawsze zatrzymywać, ale nie możesz utrudnić jazdy pojazdom na drodze, na którą wjeżdżasz."),
    ("Jaki kształt ma znak B-20 „stop”?", "Ośmiokąt", ["Trójkąt wierzchołkiem w dół", "Koło z czerwoną obwódką", "Żółty romb"],
     "Znak „stop” jako jedyny ma kształt ośmiokąta, dzięki czemu można go rozpoznać także od tyłu."),
    ("Co oznaczają okrągłe znaki z czerwoną obwódką na białym tle?", "Zakaz, na przykład wjazdu lub przekraczania prędkości",
     ["Ostrzeżenie przed niebezpieczeństwem", "Kierunek do miejscowości", "Nakaz jazdy w określonym kierunku"],
     "Okrągłe znaki z czerwoną obwódką to znaki zakazu (seria B), a okrągłe niebieskie – znaki nakazu (seria C)."),
    ("Co oznaczają okrągłe niebieskie znaki?", "Nakaz, na przykład kierunek jazdy albo drogę dla rowerów", ["Zakaz", "Ostrzeżenie", "Parking"],
     "Okrągłe niebieskie znaki to znaki nakazu – mówią, co musisz zrobić."),
    ("Czym różni się zatrzymanie od postoju?", "Zatrzymanie trwa do 1 minuty, a postój dłużej",
     ["Zatrzymanie trwa do 5 minut, a postój dłużej", "Zatrzymanie jest zawsze z włączonym silnikiem", "Nie ma żadnej różnicy"],
     "Postój to unieruchomienie pojazdu na dłużej niż 1 minutę. Krótsze unieruchomienie, które nie wynika z warunków ruchu, to zatrzymanie."),
    ("Czy przy znaku B-35 „zakaz postoju” możesz się zatrzymać na chwilę, żeby wysadzić pasażera?", "Tak, zatrzymanie do 1 minuty jest dozwolone",
     ["Nie, nie wolno się zatrzymać nawet na chwilę", "Tak, ale tylko na 10 minut", "Tak, jeśli włączysz światła awaryjne na pół godziny"],
     "Znak B-35 zakazuje postoju, czyli unieruchomienia dłuższego niż minuta. Krótkie zatrzymanie jest dozwolone."),
    ("Czy przy znaku B-36 „zakaz zatrzymywania się” możesz wysadzić pasażera?", "Nie, nie wolno się tu zatrzymywać nawet na chwilę",
     ["Tak, do 1 minuty", "Tak, jeśli włączysz światła awaryjne", "Tak, jeśli zostaniesz w samochodzie"],
     "Znak B-36 zakazuje każdego zatrzymania się i postoju."),
    ("Do jakiego miejsca obowiązuje zwykle znak B-33 „ograniczenie prędkości”?", "Do najbliższego skrzyżowania, chyba że wcześniej zostanie odwołany",
     ["Do końca miejscowości", "Zawsze przez 5 km", "Do końca dnia"],
     "Większość znaków zakazu obowiązuje od miejsca, w którym stoją, do najbliższego skrzyżowania albo do znaku odwołującego."),
    ("Co oznacza znak B-42 „koniec zakazów”?", "Kończą się zakazy wyrażone wcześniejszymi znakami, na przykład ograniczenie prędkości i zakaz wyprzedzania",
     ["Kończą się wszystkie przepisy ruchu drogowego", "Wolno parkować w każdym miejscu", "Kończy się droga z pierwszeństwem"],
     "Znak B-42 odwołuje zakazy z wcześniejszych znaków, ale nie zakazy postoju i zatrzymywania się."),
    ("Co oznacza znak C-12 „ruch okrężny” bez znaku A-7?", "Na tym rondzie pierwszeństwo mają pojazdy wjeżdżające z prawej strony",
     ["Pojazdy na rondzie mają zawsze pierwszeństwo", "Na rondzie nie wolno zawracać", "Trzeba się zawsze zatrzymać przed rondem"],
     "Sam znak C-12 nakazuje jazdę dookoła wyspy. Jeśli nie ma znaku A-7, obowiązuje zasada prawej ręki, więc pierwszeństwo mają pojazdy wjeżdżające."),
    ("Kto ma pierwszeństwo na rondzie oznaczonym znakami C-12 i A-7?", "Pojazdy jadące po rondzie", ["Pojazdy wjeżdżające na rondo", "Pojazdy większe", "Pojazdy z prawej strony"],
     "Znak A-7 przed rondem oznacza, że wjeżdżając musisz ustąpić pierwszeństwa pojazdom, które już są na rondzie."),
    ("Jak sygnalizujesz zamiar przy jeździe przez rondo?", "Przy wjeździe nie musisz włączać kierunkowskazu, przy zjeździe włączasz prawy",
     ["Przy wjeździe włączasz lewy kierunkowskaz i trzymasz go do zjazdu", "Nie używasz kierunkowskazów na rondzie", "Przy zjeździe włączasz lewy kierunkowskaz"],
     "Wjeżdżając na rondo, nie musisz sygnalizować. Zjeżdżając z ronda, zawsze włączasz prawy kierunkowskaz."),
    ("Czego zakazuje znak B-25 „zakaz wyprzedzania”?", "Wyprzedzania pojazdów silnikowych wielośladowych",
     ["Wyprzedzania rowerzystów", "Jazdy szybciej niż 50 km/h", "Zmiany pasa ruchu"],
     "Znak B-25 zakazuje wyprzedzania pojazdów silnikowych wielośladowych. Jednoślad, na przykład rower, wolno wyprzedzić, zachowując odstęp."),
]
B_TF = [
    "znak „stop” ma kształt [ośmiokąta|trójkąta|koła|kwadratu]",
    "przy znaku „stop” trzeba się zatrzymać [zawsze|tylko gdy coś jedzie|tylko w nocy|tylko w obszarze zabudowanym]",
    "postój to unieruchomienie pojazdu na dłużej niż [1 minutę|5 minut|15 minut|1 godzinę]",
    "znak B-35 to [zakaz postoju|zakaz zatrzymywania się|zakaz wjazdu|zakaz wyprzedzania]",
    "znak B-36 to [zakaz zatrzymywania się|zakaz postoju|zakaz ruchu pieszych|koniec zakazów]",
    "znak B-33 obowiązuje zwykle do [najbliższego skrzyżowania|końca województwa|najbliższej stacji paliw|końca dnia]",
    "znaki zakazu mają kształt [koła z czerwoną obwódką|trójkąta z czerwoną obwódką|niebieskiego kwadratu|żółtego rombu]",
    "znaki nakazu mają kształt [niebieskiego koła|czerwonego koła|żółtego trójkąta|białego prostokąta]",
    "zjeżdżając z ronda, włączasz [prawy kierunkowskaz|lewy kierunkowskaz|światła awaryjne|światła drogowe]",
    "jeśli przed rondem jest znak A-7, pierwszeństwo mają pojazdy [jadące po rondzie|wjeżdżające na rondo|większe|z lewej strony]",
    "znak B-25 zakazuje wyprzedzania pojazdów silnikowych [wielośladowych|jednośladowych|każdego rodzaju|tylko ciężarowych]",
    "znak B-1 zakazuje ruchu [wszystkich pojazdów|tylko ciężarówek|tylko rowerów|tylko pieszych]",
    ("znak B-42 nie odwołuje zakazu postoju ani zatrzymywania się", "znak B-42 odwołuje także zakaz zatrzymywania się"),
    ("przy znaku A-7 nie trzeba się zawsze zatrzymywać", "przy znaku A-7 trzeba się zawsze zatrzymać na 3 sekundy"),
]


def speed_scene(R, lv):
    lim = R.choice([30, 40, 50, 70])
    over = R.choice([4, 8, 12, 14, 17, 19, 22, 24, 27, 29, 33, 38, 44, 48, 53, 58, 64, 68, 75, 82])
    v = lim + over
    z, p = fine(over)
    k = R.randrange(4)
    if k == 0:
        a = "O %d km/h" % over
        w = ["O %d km/h" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("predkosc-%d" % lim) + "Mijasz ten znak z prędkością %d km/h. O ile przekraczasz dozwoloną prędkość?" % v, a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        a = zl(z)
        w = near(R, [zl(x[1]) for x in SPEED if x[1] != z], a)
        return item("Policja mierzy twoją prędkość: przekraczasz dozwoloną o %d km/h. Jaki mandat przewiduje taryfikator?" % over, a, w,
                    "Za przekroczenie o %d km/h: %s i %s." % (over, zl(z), pkt(p)))
    if k == 2:
        a = cap(pkt(p))
        w = [cap(pkt(x)) for x in sorted({x[2] for x in SPEED} - {p})]
        w = near(R, w, a)
        return item(S.one("predkosc-%d" % lim) + "Jedziesz %d km/h w miejscu, gdzie obowiązuje ten znak. Ile punktów karnych dostaniesz?" % v, a, w,
                    "Przekroczenie o %d km/h: %s i %s." % (over, zl(z), pkt(p)))
    inner = R.random() < 0.6
    lost = inner and over > 50
    a = "Tak, na 3 miesiące" if lost else "Nie, dostaniesz mandat i punkty karne"
    w = ["Tak, na 3 miesiące", "Nie, dostaniesz mandat i punkty karne", "Tak, na 6 lat", "Nie, dostaniesz tylko pouczenie"]
    w = [x for x in w if x != a]
    return item("Przekraczasz dozwoloną prędkość o %d km/h %s. Czy policja zatrzyma ci prawo jazdy?" % (over, "w obszarze zabudowanym" if inner else "na drodze ekspresowej"), a, w,
                "Za przekroczenie prędkości o więcej niż 50 km/h w obszarze zabudowanym policja zatrzymuje prawo jazdy na 3 miesiące. "
                "Tu: %s i %s." % (zl(z), pkt(p)))


HALT = [("zakaz-postoju", "B-35"), ("zakaz-zatrzymywania", "B-36")]
WANT = [("wysadzić pasażera", 0), ("poczekać 2 minuty na kolegę", 2), ("wyjąć z bagażnika walizkę dla pasażera (około pół minuty)", 0.5),
        ("zaparkować na godzinę", 60), ("poczekać 30 sekund, aż wsiądzie dziecko", 0.5), ("kupić bułki w piekarni (około 10 minut)", 10),
        ("zostawić samochód na noc", 600), ("odebrać paczkę od kuriera (około 5 minut)", 5)]


def halt_scene(R, lv):
    key, nr = R.choice(HALT)
    want, m = R.choice(WANT)
    if key == "zakaz-zatrzymywania":
        a, why = "Nie", "Znak B-36 zakazuje każdego zatrzymania się, także na chwilę."
    elif m <= 1:
        a, why = "Tak", "Znak B-35 zakazuje postoju, czyli unieruchomienia dłuższego niż 1 minuta. Krótkie zatrzymanie jest dozwolone."
    else:
        a, why = "Nie", "To byłby postój (dłużej niż 1 minuta), a znak B-35 go zakazuje."
    w = {"Tak": ["Nie", "Tylko z włączonymi światłami awaryjnymi", "Tylko z kartą parkingową"],
         "Nie": ["Tak", "Tylko z włączonymi światłami awaryjnymi", "Tylko z kartą parkingową"]}[a]
    return item(S.one(key) + "W tym miejscu stoi ten znak. Chcesz %s. Czy wolno?" % want, a, w, why)


ROUND = [("wjeżdżasz na rondo", "Nie musisz włączać kierunkowskazu"),
         ("zjeżdżasz pierwszym wyjazdem", "Włączasz prawy kierunkowskaz przed zjazdem"),
         ("jedziesz do trzeciego wyjazdu", "Na rondzie jedziesz bez kierunkowskazu, a prawy włączasz przed swoim zjazdem"),
         ("zawracasz, czyli objeżdżasz całe rondo", "Objeżdżasz wyspę przeciwnie do ruchu wskazówek zegara i włączasz prawy kierunkowskaz przed zjazdem")]
ROUND_W = ["Włączasz lewy kierunkowskaz i trzymasz go do zjazdu", "Włączasz światła awaryjne", "Włączasz lewy kierunkowskaz przed zjazdem"]


def roundabout(R, lv):
    if R.random() < 0.5:
        sit, a = R.choice(ROUND)
        w = pick3(R, [x[1] for x in ROUND if x[1] != a] + ROUND_W, a)
        return item(S.one("ruch-okrezny") + "Przed tobą jest ten znak, a ty %s. Jak sygnalizujesz?" % sit, a, w,
                    "Przy wjeździe na rondo kierunkowskaz nie jest wymagany. Przed zjazdem z ronda zawsze włączasz prawy kierunkowskaz.")
    a7 = R.random() < 0.5
    who = R.choice(["samochód dostawczy", "autobus", "motocykl", "samochód osobowy"])
    a = "Ty, bo pojazd wjeżdżający musi ustąpić pojazdom na rondzie" if a7 else "%s, bo bez znaku A-7 obowiązuje zasada prawej ręki" % cap(who)
    w = ["Ty, bo pojazd wjeżdżający musi ustąpić pojazdom na rondzie", "%s, bo bez znaku A-7 obowiązuje zasada prawej ręki" % cap(who),
         "Ten, kto szybciej jedzie", "%s, bo jest większy od samochodu osobowego" % cap(who)]
    w = [x for x in w if x != a]
    return item(S.one("ruch-okrezny") + "Jedziesz po rondzie. Z prawej strony na rondo wjeżdża %s. Przed wjazdem na rondo %s. Kto ma pierwszeństwo?"
                % (who, "stoją znaki C-12 i A-7" if a7 else "stoi tylko znak C-12"), a, w,
                "Znak A-7 przed rondem daje pierwszeństwo pojazdom na rondzie. Bez niego na rondzie obowiązuje zasada prawej ręki.")


# ================================================================ znaki informacyjne i tabliczki
D_QA = [
    ("Jaka prędkość obowiązuje od znaku D-42 „obszar zabudowany”?", "50 km/h", ["60 km/h", "40 km/h", "70 km/h"],
     "W obszarze zabudowanym dopuszczalna prędkość to 50 km/h przez całą dobę, jeśli znaki nie mówią inaczej."),
    ("Jaka prędkość obowiązuje samochód osobowy po znaku D-43 „koniec obszaru zabudowanego” na zwykłej drodze?", "90 km/h", ["70 km/h", "100 km/h", "110 km/h"],
     "Poza obszarem zabudowanym na zwykłej drodze samochód osobowy może jechać do 90 km/h."),
    ("Jaka prędkość obowiązuje w strefie zamieszkania (D-40)?", "20 km/h", ["10 km/h", "30 km/h", "50 km/h"],
     "W strefie zamieszkania jedziesz do 20 km/h, a pieszy może iść całą szerokością drogi i ma pierwszeństwo."),
    ("Kto ma pierwszeństwo w strefie zamieszkania?", "Piesi", ["Pojazdy", "Rowerzyści", "Pojazdy z prawej strony"],
     "W strefie zamieszkania pieszy korzysta z całej szerokości drogi i ma pierwszeństwo przed pojazdami."),
    ("Gdzie wolno parkować w strefie zamieszkania?", "Tylko w miejscach do tego wyznaczonych", ["Wszędzie, byle nie na chodniku", "Wszędzie przez maksymalnie godzinę", "Nigdzie"],
     "W strefie zamieszkania postój jest dozwolony tylko w wyznaczonych miejscach."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego na autostradzie?", "140 km/h", ["120 km/h", "130 km/h", "150 km/h"],
     "Na autostradzie samochód osobowy może jechać do 140 km/h."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego na dwujezdniowej drodze ekspresowej?", "120 km/h", ["100 km/h", "140 km/h", "110 km/h"],
     "Na dwujezdniowej drodze ekspresowej obowiązuje 120 km/h, a na jednojezdniowej 100 km/h."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego na jednojezdniowej drodze ekspresowej?", "100 km/h", ["90 km/h", "120 km/h", "80 km/h"],
     "Na jednojezdniowej drodze ekspresowej obowiązuje 100 km/h."),
    ("Jakie pojazdy mogą jechać autostradą?", "Pojazdy samochodowe, które mogą jechać co najmniej 40 km/h",
     ["Każdy pojazd, także rower", "Tylko samochody osobowe", "Pojazdy, które mogą jechać co najmniej 100 km/h"],
     "Na autostradę i drogę ekspresową mogą wjeżdżać pojazdy samochodowe, których prędkość konstrukcyjna jest nie mniejsza niż 40 km/h."),
    ("Co oznacza znak D-1 „droga z pierwszeństwem”?", "Że na skrzyżowaniach masz pierwszeństwo przed pojazdami z dróg bocznych",
     ["Że na skrzyżowaniach obowiązuje zasada prawej ręki", "Że droga jest jednokierunkowa", "Że kończy się obszar zabudowany"],
     "Żółty romb oznacza drogę z pierwszeństwem. Romb przekreślony oznacza jej koniec."),
    ("Co pokazuje gruba linia na tabliczce pod znakiem D-1 lub A-7?", "Przebieg drogi z pierwszeństwem na skrzyżowaniu",
     ["Drogę, na której obowiązuje zakaz wjazdu", "Najkrótszą drogę do miasta", "Pas ruchu dla autobusów"],
     "Tabliczka T-6 pokazuje układ skrzyżowania. Grubsza linia to droga z pierwszeństwem, cieńsze to drogi podporządkowane."),
    ("Co oznacza znak D-3 „droga jednokierunkowa”?", "Jezdnia jest przeznaczona do ruchu w jednym kierunku",
     ["Na drodze jest jeden pas ruchu", "Droga prowadzi tylko do jednego miasta", "Można jechać tylko prosto"],
     "Na drodze jednokierunkowej wszystkie pojazdy jadą w kierunku strzałki."),
    ("Co oznacza znak D-4a „droga bez przejazdu”?", "Dalej nie da się przejechać, droga się kończy",
     ["Za znakiem obowiązuje zakaz wjazdu", "Za znakiem jest droga prywatna", "Dalej mogą jechać tylko autobusy"],
     "Na drogę bez przejazdu wjeżdżasz tylko wtedy, gdy masz tam cel albo chcesz zawrócić."),
    ("Jak należy się zbliżać do przejścia dla pieszych (D-6)?", "Ostrożnie i z gotowością do ustąpienia pierwszeństwa pieszym",
     ["Szybko, żeby piesi poczekali", "Używając klaksonu", "Zawsze zatrzymując się, nawet gdy nikogo nie ma"],
     "Przed przejściem dla pieszych jedziesz ostrożnie. Ustępujesz pierwszeństwa pieszemu na przejściu i wchodzącemu na nie."),
    ("Co oznacza tabliczka pod znakiem B-35 „pn.–pt. 8–16”?", "Zakaz postoju obowiązuje od poniedziałku do piątku w godzinach 8–16",
     ["Zakaz obowiązuje tylko w weekend", "Wolno parkować tylko od 8 do 16", "Znak nie obowiązuje w ogóle"],
     "Tabliczka z dniami i godzinami ogranicza czas obowiązywania znaku."),
]
D_TF = [
    "w obszarze zabudowanym dopuszczalna prędkość wynosi [50|60|40|70] km/h",
    "poza obszarem zabudowanym na zwykłej drodze samochód osobowy może jechać do [90|80|100|110] km/h",
    "na autostradzie samochód osobowy może jechać do [140|120|130|150] km/h",
    "na dwujezdniowej drodze ekspresowej samochód osobowy może jechać do [120|100|140|110] km/h",
    "w strefie zamieszkania prędkość nie może przekraczać [20|30|10|50] km/h",
    "w strefie zamieszkania pierwszeństwo mają [piesi|pojazdy|rowerzyści|tramwaje]",
    "na autostradę mogą wjechać pojazdy, które mogą jechać co najmniej [40|60|80|100] km/h",
    "droga z pierwszeństwem jest oznaczona [żółtym rombem|czerwonym kołem|niebieskim kołem|ośmiokątem]",
    "na tabliczce z układem skrzyżowania droga z pierwszeństwem jest [grubsza|cieńsza|przerywana|czerwona]",
    "znak D-18 oznacza [parking|przejście dla pieszych|drogę jednokierunkową|stację paliw]",
    "znak D-42 oznacza początek [obszaru zabudowanego|autostrady|strefy zamieszkania|drogi ekspresowej]",
    "tabliczka „pn.–pt. 8–16” pod znakiem oznacza, że znak obowiązuje [w dni od poniedziałku do piątku w godzinach 8–16|tylko w weekend|przez całą dobę|tylko w nocy]",
    ("w strefie zamieszkania pieszy może iść całą szerokością drogi", "w strefie zamieszkania pieszy musi iść chodnikiem"),
    ("znak D-43 kończy obszar zabudowany", "znak D-43 zaczyna strefę zamieszkania"),
]
LIMIT = [("obszar-zabudowany", 50, "w obszarze zabudowanym"), ("koniec-obszaru", 90, "poza obszarem zabudowanym na zwykłej drodze"),
         ("strefa-zamieszkania", 20, "w strefie zamieszkania"), ("autostrada", 140, "na autostradzie"),
         ("ekspresowa", 120, "na dwujezdniowej drodze ekspresowej"), ("strefa-30", 30, "w strefie ograniczonej prędkości")]


def zone_speed(R, lv):
    k, v, wo = R.choice(LIMIT)
    a = "%d km/h" % v
    w = near(R, ["%d km/h" % x for x in (20, 30, 40, 50, 60, 70, 90, 100, 120, 140) if x != v], a)
    return item(S.one(k) + "Mijasz ten znak samochodem osobowym. Jaka dopuszczalna prędkość obowiązuje dalej, jeśli nie ma innych znaków?", a, w,
                "%s samochód osobowy może jechać do %d km/h." % (cap(wo), v))


DAYS = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]
TAB = [("pn.–pt. 8–16", range(0, 5), 8, 16), ("pn.–pt. 7–18", range(0, 5), 7, 18), ("pn.–sob. 9–17", range(0, 6), 9, 17), ("sob.–niedz. 10–20", range(5, 7), 10, 20)]


def tablica(R, lv):
    t, days, h1, h2 = R.choice(TAB)
    d = R.randrange(7)
    h = R.choice([6, 7, 9, 12, 15, 17, 19, 21])
    on = d in days and h1 <= h < h2
    a = "Nie, zakaz w tym czasie obowiązuje" if on else "Tak, w tym czasie zakaz nie obowiązuje"
    w = ["Nie, zakaz w tym czasie obowiązuje", "Tak, w tym czasie zakaz nie obowiązuje", "Tylko z włączonymi światłami awaryjnymi", "Tylko jeśli zostaniesz w samochodzie"]
    w = [x for x in w if x != a]
    return item(S.one("zakaz-postoju") + "Pod tym znakiem jest tabliczka „%s”. Jest %s, godzina %d:00. Czy możesz tu zaparkować na godzinę?" % (t, DAYS[d], h), a, w,
                "Tabliczka ogranicza czas obowiązywania znaku: %s. %s" % (t, "Teraz zakaz obowiązuje." if on else "Teraz zakaz nie obowiązuje."))


# ================================================================ sygnalizacja, policjant, linie
L_QA = [
    ("W jakiej kolejności zmieniają się światła na zwykłym sygnalizatorze?", "Zielone, żółte, czerwone, czerwone i żółte, zielone",
     ["Zielone, czerwone, żółte, zielone", "Czerwone, zielone, żółte, czerwone i żółte", "Zielone, żółte migające, czerwone"],
     "Po zielonym jest żółte, potem czerwone, potem czerwone i żółte razem, a potem znowu zielone."),
    ("Co oznacza sygnał żółty?", "Zakaz wjazdu za sygnalizator, chyba że nie da się bezpiecznie zatrzymać",
     ["Przyspiesz, zanim zapali się czerwone", "Można jechać bez ograniczeń", "Uwaga, zaraz zapali się zielone"],
     "Przy sygnale żółtym nie wolno wjeżdżać, jeśli można się bezpiecznie zatrzymać przed sygnalizatorem."),
    ("Co oznacza sygnał żółty migający?", "Trzeba zachować szczególną ostrożność, a pierwszeństwo wynika ze znaków lub przepisów",
     ["Sygnalizator się zepsuł i trzeba stanąć", "Wolno jechać tylko prosto", "Za chwilę zapali się czerwone"],
     "Żółte migające światło ostrzega. Obowiązują wtedy znaki drogowe i ogólne zasady pierwszeństwa."),
    ("Co możesz zrobić przy sygnale czerwonym z zieloną strzałką w prawo?", "Zatrzymać się, a potem skręcić w prawo, ustępując pieszym i innym pojazdom",
     ["Skręcić w prawo bez zatrzymania", "Jechać prosto, bo strzałka świeci", "Nic, trzeba czekać na zielone"],
     "Zielona strzałka pozwala skręcić w prawo po zatrzymaniu się, jeśli nie utrudnisz ruchu pieszym i innym pojazdom."),
    ("Kogo słuchasz, gdy policjant na skrzyżowaniu daje inny sygnał niż sygnalizator?", "Policjanta", ["Sygnalizatora", "Znaku drogowego", "Kierowcy przed sobą"],
     "Polecenia osoby kierującej ruchem są ważniejsze niż sygnały świetlne, a sygnały świetlne ważniejsze niż znaki drogowe."),
    ("Jaka jest hierarchia ważności w ruchu drogowym?", "Polecenia osoby kierującej ruchem, sygnały świetlne, znaki drogowe, przepisy",
     ["Znaki drogowe, sygnały świetlne, policjant, przepisy", "Przepisy, znaki, sygnały świetlne, policjant", "Sygnały świetlne, policjant, przepisy, znaki"],
     "Najważniejsze są polecenia osoby kierującej ruchem, potem sygnały świetlne, potem znaki, a na końcu ogólne przepisy."),
    ("Policjant stoi do ciebie przodem. Co to oznacza?", "Musisz się zatrzymać, jak przy sygnale czerwonym",
     ["Możesz jechać, jak przy sygnale zielonym", "Musisz skręcić w prawo", "Możesz jechać tylko prosto"],
     "Gdy policjant stoi przodem lub tyłem do ciebie, oznacza to zakaz wjazdu – jak sygnał czerwony."),
    ("Policjant stoi do ciebie bokiem. Co to oznacza?", "Możesz jechać, jak przy sygnale zielonym",
     ["Musisz się zatrzymać", "Uwaga, zaraz zmieni się sygnał", "Musisz zawrócić"],
     "Postawa bokiem do ciebie oznacza zezwolenie na wjazd – jak sygnał zielony."),
    ("Policjant podnosi ramię pionowo do góry. Co to oznacza?", "Uwagę: zaraz zmieni się sygnał, trzeba się zatrzymać, jeśli to możliwe",
     ["Możesz jechać szybciej", "Masz jechać za nim", "Masz zawrócić"],
     "Ramię podniesione pionowo do góry działa jak sygnał żółty."),
    ("Czy wolno przekroczyć linię pojedynczą ciągłą (P-2)?", "Nie", ["Tak, przy wyprzedzaniu", "Tak, jeśli nikt nie jedzie z przeciwka", "Tak, w nocy"],
     "Linii ciągłej nie wolno przekraczać ani po niej jechać."),
    ("Co oznacza linia przerywana z kreskami dłuższymi niż przerwy (P-6, linia ostrzegawcza)?", "Że za chwilę zacznie się linia ciągła",
     ["Że zaczyna się autostrada", "Że wolno zawrócić", "Że jest tu przejście dla pieszych"],
     "Linia ostrzegawcza uprzedza, że zbliża się linia ciągła. Wyprzedzanie trzeba wtedy kończyć."),
    ("Co oznacza linia złożona z białych trójkątów w poprzek pasa (P-13)?", "Linię warunkowego zatrzymania przy znaku A-7",
     ["Linię zatrzymania przy znaku „stop”", "Przejście dla pieszych", "Próg zwalniający"],
     "Trójkąty to linia warunkowego zatrzymania: zatrzymujesz się przy niej, jeśli musisz ustąpić pierwszeństwa."),
    ("Jaką barwę mają tymczasowe znaki poziome, na przykład przy robotach drogowych?", "Żółtą", ["Niebieską", "Czerwoną", "Zieloną"],
     "Żółte linie na jezdni są tymczasowe. Gdy różnią się od białych, obowiązują żółte."),
]
L_TF = [
    "po sygnale czerwonym zapala się sygnał [czerwony i żółty|zielony|żółty migający|żółty]",
    "po sygnale zielonym zapala się sygnał [żółty|czerwony|czerwony i żółty|zielony migający]",
    "przy zielonej strzałce przed skrętem w prawo trzeba się [zatrzymać|tylko rozejrzeć|nie zatrzymywać|cofnąć]",
    "polecenia policjanta są ważniejsze niż [sygnały świetlne|nic|tylko przepisy ogólne|tylko znaki poziome]",
    "sygnały świetlne są ważniejsze niż [znaki drogowe|polecenia policjanta|polecenia osoby kierującej ruchem|nic]",
    "policjant stojący do ciebie przodem oznacza [zakaz wjazdu|zezwolenie na jazdę|nakaz skrętu|koniec zakazów]",
    "ramię policjanta podniesione pionowo do góry działa jak sygnał [żółty|zielony|czerwony migający|zielona strzałka]",
    "linii [ciągłej|przerywanej|ostrzegawczej|krawędziowej przerywanej] nie wolno przekraczać",
    "linia ostrzegawcza ostrzega przed [linią ciągłą|przejściem dla pieszych|autostradą|końcem drogi]",
    "linia z trójkątów to linia [warunkowego zatrzymania|zatrzymania przy znaku „stop”|ostrzegawcza|krawędziowa]",
    "tymczasowe znaki poziome mają barwę [żółtą|niebieską|czerwoną|zieloną]",
    ("przy żółtym migającym świetle obowiązują znaki i ogólne zasady pierwszeństwa", "przy żółtym migającym świetle trzeba się zawsze zatrzymać"),
    ("przy sygnale czerwonym i żółtym trzeba jeszcze stać", "przy sygnale czerwonym i żółtym można już ruszać"),
]
POLICE = [("stoi do ciebie przodem", "Zatrzymać się i czekać", "Postawa przodem lub tyłem działa jak sygnał czerwony."),
          ("stoi do ciebie tyłem", "Zatrzymać się i czekać", "Postawa przodem lub tyłem działa jak sygnał czerwony."),
          ("stoi do ciebie bokiem", "Jechać, jeśli droga jest wolna", "Postawa bokiem działa jak sygnał zielony."),
          ("podnosi ramię pionowo do góry", "Zatrzymać się przed skrzyżowaniem, jeśli to bezpieczne", "Podniesione ramię działa jak sygnał żółty.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Sygnalizator nadaje sygnał zielony.", " Sygnalizator nadaje sygnał czerwony.", " Przy twojej drodze stoi znak „stop”.",
                     " Jedziesz drogą z pierwszeństwem."])
    w = pick3(R, ["Zatrzymać się i czekać", "Jechać, jeśli droga jest wolna", "Zatrzymać się przed skrzyżowaniem, jeśli to bezpieczne",
                  "Kierować się sygnalizatorem", "Tylko skręcić w prawo"], a)
    return item("Na skrzyżowaniu policjant kieruje ruchem. Policjant %s.%s Co robisz?" % (pose, lamp), a, w,
                "Polecenia osoby kierującej ruchem są ważniejsze niż sygnały świetlne i znaki. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60])
    stop = v / 10 * 3 + (v / 10) ** 2 / 2
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Zatrzymać się, bo mogę to zrobić bezpiecznie" if can else "Jechać dalej, bo nie mogę się już bezpiecznie zatrzymać"
    w = ["Zatrzymać się, bo mogę to zrobić bezpiecznie", "Jechać dalej, bo nie mogę się już bezpiecznie zatrzymać",
         "Mocno przyspieszyć, żeby zdążyć na żółtym", "Zatrzymać się na środku skrzyżowania"]
    w = [x for x in w if x != a]
    return item("Twoja prędkość to %d km/h. Zapala się sygnał żółty, gdy do linii zatrzymania masz %d m. Twoja droga zatrzymania wynosi około %d m. Co robisz?"
                % (v, d, round(stop)), a, w,
                "Jeśli możesz bezpiecznie zatrzymać się przed linią, przy żółtym musisz stanąć. Gdy droga zatrzymania (%d m) jest dłuższa niż odległość do linii (%d m), jedziesz dalej."
                % (round(stop), d))


ARROW = [("Na przejściu, na które skręcasz, idzie pieszy.", "Zatrzymać się i poczekać, aż pieszy przejdzie"),
         ("Z lewej strony jedzie samochód na zielonym świetle.", "Zatrzymać się i ustąpić pierwszeństwa samochodowi z lewej"),
         ("Nikogo nie ma ani na jezdni, ani na przejściu.", "Zatrzymać się, a potem skręcić w prawo"),
         ("Po drodze dla rowerów, przez którą skręcasz, jedzie rowerzysta.", "Zatrzymać się i przepuścić rowerzystę")]


def green_arrow(R, lv):
    sit, a = R.choice(ARROW)
    w = pick3(R, [x[1] for x in ARROW] + ["Skręcić w prawo bez zatrzymania", "Jechać prosto"], a)
    return item(S.light_svg(["on", None, "right"]) + "Chcesz skręcić w prawo. Świeci sygnał czerwony i zielona strzałka. %s Co robisz?" % sit, a, w,
                "Przy zielonej strzałce zawsze najpierw się zatrzymujesz, a skręcasz tylko wtedy, gdy nie utrudnisz ruchu pieszym i innym pojazdom.")


ORDER = [("Policjant daje znak, żeby jechać, a sygnalizator nadaje czerwone", "Jechać, bo ważniejsze jest polecenie policjanta"),
         ("Sygnalizator nadaje zielone, a przy twojej drodze stoi znak „ustąp pierwszeństwa”", "Jechać według sygnalizatora, bo sygnał jest ważniejszy niż znak"),
         ("Sygnalizator nadaje żółte migające, a przy twojej drodze stoi znak „stop”", "Zatrzymać się, bo przy żółtym migającym obowiązują znaki"),
         ("Na tymczasowym oznakowaniu są żółte linie, a pod nimi stare białe", "Kierować się żółtymi liniami"),
         ("Nie ma znaków ani sygnalizatora, a z prawej strony nadjeżdża samochód", "Ustąpić pierwszeństwa, bo obowiązuje zasada prawej ręki")]


def order(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Jechać, bo jestem na dłuższej drodze", "Zawsze czekać na policję"], a)
    return item("%s. Co robisz?" % sit, a, w,
                "Kolejność ważności: polecenia osoby kierującej ruchem, sygnały świetlne, znaki drogowe, ogólne przepisy. Żółte oznakowanie tymczasowe jest ważniejsze niż białe.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = cap(S.CENTRE[k][0])
    w = [cap(S.CENTRE[x][0]) for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Jedziesz niebieskim samochodem w górę rysunku. Jaka linia jest na środku jezdni?", a, w[:3],
                "Na rysunku jest %s. %s" % (S.CENTRE[k][0], "Tę linię wolno przekroczyć, gdy jest to bezpieczne." if S.may_cross(k) else "Tej linii nie wolno przekraczać."))


FLASH = [("znak A-7 „ustąp pierwszeństwa”", "z prawej", "Ustąpić pierwszeństwa, bo przy twojej drodze stoi znak A-7"),
         ("znak A-7 „ustąp pierwszeństwa”", "z lewej", "Ustąpić pierwszeństwa, bo przy twojej drodze stoi znak A-7"),
         ("znak D-1 „droga z pierwszeństwem”", "z prawej", "Jechać ostrożnie, bo masz pierwszeństwo jako jadący drogą z pierwszeństwem"),
         ("znak D-1 „droga z pierwszeństwem”", "z lewej", "Jechać ostrożnie, bo masz pierwszeństwo jako jadący drogą z pierwszeństwem"),
         ("znak B-20 „stop”", "z lewej", "Zatrzymać się i ustąpić pierwszeństwa, bo stoi znak „stop”"),
         ("nie ma żadnego znaku", "z prawej", "Ustąpić pierwszeństwa samochodowi z prawej, bo obowiązuje zasada prawej ręki"),
         ("nie ma żadnego znaku", "z lewej", "Jechać ostrożnie, bo samochód z lewej musi ci ustąpić zgodnie z zasadą prawej ręki")]


def yellow_flash(R, lv):
    sg, side, a = R.choice(FLASH)
    w = pick3(R, [x[2] for x in FLASH] + ["Czekać, aż zapali się zielone"], a)
    return item(S.light_svg([None, "on", None]) + "Na sygnalizatorze miga żółte światło. Przy twojej drodze %s. %s nadjeżdża samochód. Co robisz?"
                % (sg if sg.startswith("nie ") else "stoi " + sg, cap(side)), a, w,
                "Przy żółtym migającym sygnale pierwszeństwo wynika ze znaków, a gdy ich nie ma – z zasady prawej ręki.")


RAIL = [("Przed przejazdem kolejowym migają na przemian dwa czerwone światła.", "Zatrzymać się przed przejazdem i czekać, aż światła zgasną"),
        ("Przed przejazdem kolejowym zapory zaczynają się opuszczać.", "Nie wjeżdżać na przejazd i zatrzymać się przed nim"),
        ("Przed przejazdem kolejowym miga jedno białe światło (sygnał zezwalający).", "Przejechać przez przejazd ostrożnie, bez zatrzymywania się na torach"),
        ("Za przejazdem kolejowym jest korek, a za torami nie ma dla ciebie miejsca.", "Poczekać przed przejazdem, aż za torami zrobi się miejsce")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Szybko przejechać, zanim nadjedzie pociąg", "Objechać zapory slalomem"], a)
    return item("%s Co robisz?" % sit, a, w,
                "Czerwone światła i opuszczające się zapory zakazują wjazdu na przejazd. Na torach nie wolno się zatrzymywać, dlatego wjeżdżasz tylko wtedy, gdy za torami jest miejsce.")


UNITS = [
    U("znaki-ostrzegawcze", 1, "Znaki ostrzegawcze: zakręty, skrzyżowania, przejazdy i zwierzęta", "Znaki ostrzegawcze",
      "Testy na prawo jazdy kat. B: znaki ostrzegawcze – zakręty, skrzyżowania, śliska jezdnia, dzieci, zwierzęta, roboty drogowe i przejazdy kolejowe. 1000 pytań z odpowiedziami.",
      "Żółty trójkąt: uwaga i wolniej", "Gdzie stoją znaki ostrzegawcze, co mówią tabliczki i słupki przed przejazdem, jak reagować na zwierzęta i śliską drogę.",
      "Znaki ostrzegawcze (seria A), ich znaczenie i właściwe zachowanie",
      ["<b>Znaki ostrzegawcze</b> to trójkąty z czerwoną obwódką na <b>żółtym tle</b>. Niczego nie zakazują, ale wymagają <b>szczególnej ostrożności</b>.",
       "Stoją <b>do 100 m</b> przed niebezpieczeństwem w obszarze zabudowanym, <b>150–300 m</b> poza nim i <b>300–500 m</b> na autostradach. Tabliczka może podać inną odległość.",
       "<b>Słupki</b> przed przejazdem kolejowym mają trzy, dwie i jedną kreskę: trzy przy znaku, jedna najbliżej przejazdu."],
      [("Znak A-10 stoi 240 m przed przejazdem. Ile metrów do przejazdu zostało przy słupku z dwiema kreskami?",
        ["Słupek z dwiema kreskami stoi w 2/3 odległości", "240 × 2/3 = 160"], "Około 160 m")],
      ["Lekceważenie znaku, bo niebezpieczeństwa jeszcze nie widać.", "Gwałtowne omijanie zwierzęcia zamiast hamowania.", "Mylenie znaku A-9 (z zaporami) z A-10 (bez zapór)."],
      [("Czy przy znaku ostrzegawczym muszę się zatrzymać?", "Nie. Znak ostrzegawczy wymaga szczególnej ostrożności i, jeśli trzeba, zmniejszenia prędkości."),
       ("Co zrobić po zderzeniu z dzikim zwierzęciem?", "Włączyć światła awaryjne, ustawić trójkąt ostrzegawczy, zadzwonić na policję (112) i nie zabierać zwierzęcia.")],
      dict(qa=A_QA, tf=A_TF, topic="znakach ostrzegawczych"),
      [(14, ctx(Q.meaning(A_), GEN)), (10, ctx(Q.action(A_), GEN)), (8, ctx(Q.name(A_), GEN)), (12, Q.pick(A_, ALL)), (8, Q.odd_kind(A_, ALL)),
       (6, Q.pair(A_)), (4, Q.number(A_)), (8, ctx(hazard, WX)), (12, ctx(a_dist, GEN)), (10, ctx(posts, GEN)), (8, ctx(deer, WX))]),
    U("znaki-zakazu-i-nakazu", 2, "Znaki zakazu i nakazu: stop, ustąp pierwszeństwa, prędkość i rondo", "Znaki zakazu i nakazu",
      "Testy na prawo jazdy kat. B: znaki zakazu i nakazu – stop, ustąp pierwszeństwa, zakaz postoju i zatrzymywania się, ograniczenie prędkości, rondo i mandaty. 1000 pytań.",
      "Czerwona obwódka zakazuje, niebieskie koło nakazuje", "Stop i ustąp pierwszeństwa, postój i zatrzymanie, gdzie kończy się zakaz, pierwszeństwo na rondzie i mandaty za prędkość.",
      "Znaki zakazu (seria B) i nakazu (seria C), mandaty i punkty karne za przekroczenie prędkości",
      ["<b>Okrągłe znaki z czerwoną obwódką</b> zakazują, <b>okrągłe niebieskie</b> nakazują.",
       "Przy znaku <b>„stop”</b> zawsze się zatrzymujesz. Przy <b>„ustąp pierwszeństwa”</b> zatrzymujesz się tylko wtedy, gdy to potrzebne.",
       "<b>Zatrzymanie</b> trwa do 1 minuty, <b>postój</b> dłużej. Większość zakazów obowiązuje <b>do najbliższego skrzyżowania</b>."],
      [("Przekraczasz dozwoloną prędkość o 34 km/h. Jaki jest mandat?", ["34 km/h mieści się w przedziale 31–40 km/h", "Taryfikator: 800 zł i 9 punktów"],
        "800 zł i 9 punktów karnych")],
      ["Przejechanie znaku „stop” bez zatrzymania, bo droga była pusta.", "Mylenie zakazu postoju (B-35) z zakazem zatrzymywania się (B-36).",
       "Włączanie lewego kierunkowskazu przy wjeździe na rondo."],
      [("Kto ma pierwszeństwo na rondzie?", "Jeśli przed rondem jest znak A-7, pierwszeństwo mają pojazdy na rondzie. Sam znak C-12 oznacza zasadę prawej ręki."),
       ("Do kiedy obowiązuje znak ograniczenia prędkości?", "Do najbliższego skrzyżowania albo do znaku, który go odwołuje, na przykład B-34 lub B-42.")],
      dict(qa=B_QA, tf=B_TF, topic="znakach zakazu i nakazu"),
      [(12, ctx(Q.meaning(B_ + C_), GEN)), (10, ctx(Q.action(B_ + C_), GEN)), (6, Q.name(B_ + C_)), (10, Q.pick(B_ + C_, ALL)), (5, Q.odd_kind(B_ + C_, ALL)),
       (5, Q.pair(B_ + C_)), (4, Q.group_of(ALL)), (4, Q.shape), (22, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (10, ctx(roundabout, GEN))]),
    U("znaki-informacyjne-i-tabliczki", 3, "Znaki informacyjne: pierwszeństwo, obszar zabudowany, autostrada", "Znaki informacyjne i tabliczki",
      "Testy na prawo jazdy kat. B: znaki informacyjne i tabliczki – droga z pierwszeństwem, obszar zabudowany, strefa zamieszkania, autostrada, droga ekspresowa i limity prędkości. 1000 pytań.",
      "Romb daje pierwszeństwo, tablica z domami – 50 km/h", "Droga z pierwszeństwem, obszar zabudowany i limity prędkości, strefa zamieszkania, autostrada, przejście dla pieszych i tabliczki.",
      "Znaki informacyjne (seria D), tabliczki do znaków i dopuszczalne prędkości",
      ["<b>Żółty romb</b> to droga z pierwszeństwem, romb przekreślony to jej koniec.",
       "Od znaku <b>obszar zabudowany</b> jedziesz do 50 km/h, poza nim do 90 km/h, na drodze ekspresowej do 120 km/h, a na autostradzie do 140 km/h.",
       "<b>Tabliczki</b> działają tylko razem ze znakiem nad nimi. Mogą podawać godziny, dni, odległość albo układ skrzyżowania."],
      [("Pod znakiem B-35 jest tabliczka „pn.–pt. 8–16”. Jest sobota, 10:00. Czy możesz zaparkować?", ["Zakaz obowiązuje tylko od poniedziałku do piątku"],
        "Tak, w sobotę ten zakaz nie obowiązuje")],
      ["Zwalnianie do 50 km/h dopiero przy pierwszych domach, a nie od znaku.", "Jazda szybciej niż 20 km/h w strefie zamieszkania.",
       "Pomijanie tabliczki z godzinami pod znakiem."],
      [("Jaka prędkość obowiązuje w obszarze zabudowanym w nocy?", "Taka sama jak w dzień: 50 km/h, chyba że znaki pozwalają na więcej."),
       ("Kto może jechać autostradą?", "Pojazdy samochodowe, których prędkość konstrukcyjna jest nie mniejsza niż 40 km/h.")],
      dict(qa=D_QA, tf=D_TF, topic="znakach informacyjnych i tabliczkach"),
      [(10, ctx(Q.meaning(D_), GEN)), (8, ctx(Q.action(D_), GEN)), (6, Q.name(D_)), (10, Q.pick(D_, ALL)), (5, Q.odd_kind(D_, ALL)), (5, Q.pair(D_)),
       (5, Q.shape), (4, Q.number(D_)), (22, ctx(zone_speed, GEN)), (22, ctx(tablica, GEN))]),
    U("sygnaly-swietlne-policjant-i-linie", 4, "Sygnały świetlne, polecenia policjanta i znaki poziome", "Sygnały i znaki poziome",
      "Testy na prawo jazdy kat. B: kolejność świateł, zielona strzałka, polecenia policjanta, hierarchia znaków, linie ciągłe i przerywane oraz żółte oznakowanie tymczasowe. 1000 pytań.",
      "Zielone, żółte, czerwone, czerwone i żółte", "Sygnał żółty i zielona strzałka, polecenia policjanta i hierarchia ważności, linie na jezdni i tymczasowe żółte oznakowanie.",
      "Sygnały świetlne, polecenia osoby kierującej ruchem, znaki poziome i hierarchia ważności",
      ["Światła zmieniają się: <b>zielone – żółte – czerwone – czerwone i żółte – zielone</b>. Przy żółtym stajesz, jeśli możesz to zrobić bezpiecznie.",
       "<b>Hierarchia</b>: polecenia osoby kierującej ruchem, potem sygnały świetlne, potem znaki, a na końcu ogólne przepisy.",
       "<b>Linii ciągłej</b> nie przekraczasz, <b>przerywaną</b> możesz przekroczyć, gdy to bezpieczne. <b>Żółte</b> oznakowanie tymczasowe jest ważniejsze niż białe."],
      [("Sygnalizator nadaje zielone, a policjant stoi do ciebie przodem. Co robisz?", ["Polecenie policjanta jest ważniejsze niż sygnał", "Postawa przodem działa jak czerwone"],
        "Zatrzymuję się i czekam")],
      ["Skręcanie na zielonej strzałce bez zatrzymania.", "Ruszanie już przy czerwonym i żółtym.", "Przyspieszanie na żółtym, choć można bezpiecznie stanąć."],
      [("Czy mogę jechać na żółtym świetle?", "Tylko wtedy, gdy nie da się już bezpiecznie zatrzymać przed sygnalizatorem."),
       ("Co jest ważniejsze: policjant czy sygnalizator?", "Polecenia policjanta są ważniejsze niż sygnały świetlne i znaki.")],
      dict(qa=L_QA, tf=L_TF, topic="sygnałach i znakach poziomych", w_roman=3, w_count=2),
      [(10, ctx(line_name, GEN)), (12, ctx(yellow_flash, GEN)), (10, ctx(rail, GEN)), (12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (16, ctx(Q.centre, GEN)), (16, ctx(police, GEN)), (14, ctx(yellow_scene, GEN)),
       (12, ctx(green_arrow, GEN)), (10, ctx(order, GEN))]),
]
