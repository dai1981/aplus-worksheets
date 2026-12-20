# -*- coding: utf-8 -*-
"""Testy na prawo jazdy kat. B, część 2: pierwszeństwo, prędkość i odstępy, wyprzedzanie i autostrada, zatrzymanie i postój (drv.py pl przepisy-ruchu-drogowego)."""
import drv
import pl_drv_signs as S
from sci_common import item
from us_dmv import near, cap
from pl_drv_d1 import ctx, pick3, GEN, WX, pkt, zl

ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("pl", *a, **k)


VEH = ["samochód osobowy", "samochód dostawczy", "autobus", "motocykl", "bus", "ciągnik rolniczy"]
GENV = ["", "Prowadzisz samochód rodziców.", "Jedziesz rano do pracy.", "Jest wieczór.", "Pada deszcz.", "Na drodze jest duży ruch.", "Jedziesz ze znajomymi na wycieczkę."]

# ================================================================ pierwszeństwo i skrzyżowania
P_QA = [
    ("Komu ustępujesz pierwszeństwa na skrzyżowaniu dróg równorzędnych?", "Pojazdom nadjeżdżającym z prawej strony",
     ["Pojazdom nadjeżdżającym z lewej strony", "Pojazdom większym od twojego", "Nikomu, jeśli jedziesz prosto"],
     "Na skrzyżowaniu bez znaków i sygnałów obowiązuje zasada prawej ręki."),
    ("Kto ma pierwszeństwo na skrzyżowaniu równorzędnym: samochód czy tramwaj?", "Tramwaj", ["Samochód z prawej strony", "Ten, kto pierwszy wjechał", "Samochód jadący prosto"],
     "Na skrzyżowaniu równorzędnym pojazd szynowy ma pierwszeństwo przed pojazdem bezszynowym."),
    ("Skręcasz w lewo na skrzyżowaniu. Komu musisz ustąpić?", "Pojazdom z przeciwka jadącym prosto lub skręcającym w prawo",
     ["Nikomu, bo jesteś już na skrzyżowaniu", "Tylko pojazdom z lewej strony", "Tylko pieszym"],
     "Skręcający w lewo ustępuje pojazdom z przeciwka, które jadą na wprost albo skręcają w prawo."),
    ("Zmieniasz kierunek jazdy, a obok w tym samym kierunku jedzie prosto tramwaj. Kto ma pierwszeństwo?", "Tramwaj",
     ["Ty, bo masz włączony kierunkowskaz", "Ten, kto jest szybszy", "Ty, bo jedziesz drogą z pierwszeństwem"],
     "Kierowca zmieniający kierunek jazdy ustępuje pierwszeństwa pojazdowi szynowemu jadącemu w tym samym kierunku."),
    ("Kiedy pieszy ma pierwszeństwo na przejściu dla pieszych?", "Gdy jest na przejściu albo na nie wchodzi",
     ["Tylko gdy jest już na środku jezdni", "Tylko gdy podniesie rękę", "Nigdy, jeśli nie ma sygnalizacji"],
     "Kierowca musi ustąpić pierwszeństwa pieszemu, który znajduje się na przejściu lub na nie wchodzi."),
    ("Wyjeżdżasz z parkingu na drogę publiczną. Komu ustępujesz pierwszeństwa?", "Wszystkim pojazdom i pieszym na drodze",
     ["Tylko pojazdom z prawej", "Nikomu, jeśli włączysz kierunkowskaz", "Tylko pieszym"],
     "Wyjazd z parkingu, posesji, drogi wewnętrznej lub ze strefy zamieszkania to włączanie się do ruchu. Ustępujesz wszystkim uczestnikom ruchu."),
    ("Jak rozpoznasz pojazd uprzywilejowany?", "Po niebieskich światłach błyskowych i jednocześnie sygnale dźwiękowym",
     ["Tylko po niebieskich światłach", "Tylko po napisie na boku", "Po włączonych światłach awaryjnych"],
     "Pojazd jest uprzywilejowany, gdy ma włączone jednocześnie niebieskie światła błyskowe i sygnał dźwiękowy o zmiennym tonie."),
    ("Słyszysz syrenę i widzisz niebieskie światła karetki za sobą. Co robisz?", "Ułatwiasz przejazd, zjeżdżając na prawo, a w razie potrzeby się zatrzymujesz",
     ["Przyspieszasz, żeby uciec przed karetką", "Zatrzymujesz się na środku jezdni", "Jedziesz dalej tak samo"],
     "Pojazdowi uprzywilejowanemu trzeba ułatwić przejazd: zjechać na prawo, a w razie potrzeby się zatrzymać."),
    ("Czy możesz wjechać na skrzyżowanie na zielonym świetle, jeśli za skrzyżowaniem jest korek?", "Nie, nie wolno wjeżdżać, gdy nie ma miejsca za skrzyżowaniem",
     ["Tak, bo świeci zielone", "Tak, jeśli włączysz światła awaryjne", "Tak, jeśli to krótki korek"],
     "Nie wolno wjeżdżać na skrzyżowanie, jeśli nie ma miejsca do kontynuowania jazdy za nim."),
    ("Autobus w obszarze zabudowanym sygnalizuje ruszanie z oznaczonego przystanku. Co robisz?", "Zmniejszasz prędkość i w razie potrzeby się zatrzymujesz, żeby mógł ruszyć",
     ["Przyspieszasz, żeby go wyprzedzić", "Używasz klaksonu", "Omijasz go z prawej strony"],
     "W obszarze zabudowanym trzeba umożliwić autobusowi włączenie się do ruchu z oznaczonego przystanku."),
    ("Kto ma pierwszeństwo, gdy wyjeżdżasz z drogi gruntowej na drogę asfaltową?", "Pojazdy na drodze asfaltowej",
     ["Ty, jeśli jedziesz z prawej strony", "Ten, kto jest szybszy", "Ty, bo wyjeżdżasz prosto"],
     "Wyjeżdżając z drogi gruntowej na drogę o twardej nawierzchni, ustępujesz pierwszeństwa pojazdom na tej drodze."),
    ("Na skrzyżowaniu z sygnalizacją zielone światło nie działa i miga żółte. Co decyduje o pierwszeństwie?", "Znaki drogowe, a gdy ich nie ma – zasada prawej ręki",
     ["Wielkość pojazdów", "Kolejność dojazdu do skrzyżowania", "Nic, każdy jedzie, kiedy chce"],
     "Przy żółtym migającym świetle obowiązują znaki i ogólne zasady pierwszeństwa."),
]
P_TF = [
    "na skrzyżowaniu równorzędnym ustępujesz pojazdom z [prawej|lewej|każdej|przeciwnej] strony",
    "na skrzyżowaniu równorzędnym pierwszeństwo przed samochodem ma [tramwaj|rower|motocykl|pieszy na chodniku]",
    "skręcając w lewo, ustępujesz pojazdom z przeciwka jadącym [prosto lub w prawo|tylko w lewo|tylko wolno|tylko w nocy]",
    "pieszy ma pierwszeństwo, gdy jest na przejściu albo [na nie wchodzi|stoi na chodniku daleko od przejścia|idzie wzdłuż jezdni|czeka na autobus]",
    "pojazd uprzywilejowany ma włączone niebieskie światła i [sygnał dźwiękowy|światła awaryjne|światła przeciwmgłowe|kierunkowskaz]",
    "wyjeżdżając z posesji, ustępujesz pierwszeństwa [wszystkim uczestnikom ruchu|tylko pojazdom z prawej|tylko pieszym|nikomu]",
    "wyjazd ze strefy zamieszkania to [włączanie się do ruchu|skrzyżowanie równorzędne|wymijanie|omijanie]",
    "autobusowi ruszającemu z oznaczonego przystanku w obszarze zabudowanym należy [umożliwić włączenie się do ruchu|zajechać drogę|dać sygnał klaksonem|go wyprzedzić z prawej]",
    "na skrzyżowanie nie wolno wjechać, gdy [za nim nie ma miejsca|świeci zielone|nikogo nie ma|jest dzień]",
    ("zmieniając kierunek jazdy, ustępujesz tramwajowi jadącemu w tym samym kierunku", "zmieniając kierunek jazdy, masz zawsze pierwszeństwo przed tramwajem"),
    ("pojazd z samymi niebieskimi światłami, bez sygnału dźwiękowego, nie jest uprzywilejowany", "pojazd z samymi światłami awaryjnymi jest uprzywilejowany"),
]
CROSS = [("jedziesz prosto", "z prawej", "jedzie prosto", "Ustąpić, bo pojazd jest z prawej strony"),
         ("jedziesz prosto", "z lewej", "jedzie prosto", "Jechać, bo to pojazd z lewej strony musi ci ustąpić"),
         ("skręcasz w lewo", "z przeciwka", "jedzie prosto", "Ustąpić, bo skręcając w lewo ustępujesz pojazdom z przeciwka jadącym prosto"),
         ("skręcasz w lewo", "z przeciwka", "skręca w prawo", "Ustąpić, bo skręcając w lewo ustępujesz pojazdom z przeciwka skręcającym w prawo"),
         ("jedziesz prosto", "z przeciwka", "skręca w lewo", "Jechać, bo pojazd z przeciwka skręcający w lewo musi ci ustąpić"),
         ("skręcasz w prawo", "z lewej", "jedzie prosto", "Jechać, bo to pojazd z lewej strony musi ci ustąpić"),
         ("skręcasz w prawo", "z prawej", "jedzie prosto", "Ustąpić, bo pojazd jest z prawej strony")]


def crossing(R, lv):
    you, side, does, a = R.choice(CROSS)
    who = R.choice(VEH)
    w = pick3(R, [x[3] for x in CROSS] + ["Jechać, bo mój samochód jest szybszy", "Użyć klaksonu i jechać"], a)
    return item("Skrzyżowanie bez znaków i sygnalizacji. Ty %s. %s nadjeżdża %s, który %s. Co robisz?" % (you, cap(side), who, does), a, w,
                "Na skrzyżowaniu równorzędnym obowiązuje zasada prawej ręki, a skręcający w lewo ustępuje pojazdom z przeciwka jadącym prosto lub w prawo.")


SIGN2 = [("ustap", "z lewej", "Ustąpić, bo przy twojej drodze stoi znak A-7"), ("ustap", "z prawej", "Ustąpić, bo przy twojej drodze stoi znak A-7"),
         ("stop", "z lewej", "Zatrzymać się i ustąpić, bo stoi znak „stop”"), ("stop", "z prawej", "Zatrzymać się i ustąpić, bo stoi znak „stop”"),
         ("pierwszenstwo", "z prawej", "Jechać, bo jedziesz drogą z pierwszeństwem"), ("podporzadkowana", "z prawej", "Jechać, bo na tym skrzyżowaniu masz pierwszeństwo"),
         ("rownorzedne", "z prawej", "Ustąpić, bo na skrzyżowaniu równorzędnym pojazd z prawej ma pierwszeństwo"),
         ("rownorzedne", "z lewej", "Jechać, bo na skrzyżowaniu równorzędnym pojazd z lewej musi ci ustąpić")]


def crossing2(R, lv):
    k, side, a = R.choice(SIGN2)
    who = R.choice(VEH)
    w = pick3(R, [x[2] for x in SIGN2] + ["Jechać, bo jestem szybszy"], a)
    return item(S.one(k) + "Przed skrzyżowaniem przy twojej drodze stoi ten znak. Jedziesz prosto. %s nadjeżdża %s. Co robisz?" % (cap(side), who), a, w,
                "Znaki są ważniejsze niż zasada prawej ręki. Znak %s „%s”: %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


PED = [("Pieszy stoi na krawędzi chodnika przy przejściu i stawia stopę na jezdni.", "Zatrzymać się i przepuścić pieszego"),
       ("Pieszy jest na środku przejścia dla pieszych.", "Zatrzymać się i przepuścić pieszego"),
       ("Pieszy idzie chodnikiem wzdłuż ulicy, daleko od przejścia.", "Jechać dalej ostrożnie"),
       ("Pieszy przechodzi przez jezdnię w miejscu bez przejścia, tuż przed tobą.", "Zwolnić i w razie potrzeby się zatrzymać, żeby go nie potrącić"),
       ("Na przejściu bez sygnalizacji stoi już samochód z lewego pasa, który przepuszcza pieszego.", "Zatrzymać się, bo nie wolno omijać pojazdu, który stanął przed przejściem")]


def pedestrian(R, lv):
    sit, a = R.choice(PED)
    w = pick3(R, [x[1] for x in PED] + ["Użyć klaksonu, żeby pieszy się cofnął", "Przyspieszyć, żeby przejechać przed pieszym"], a)
    return item("Zbliżasz się do przejścia dla pieszych. %s Co robisz?" % sit, a, w,
                "Pieszy na przejściu i wchodzący na nie ma pierwszeństwo. Nie wolno omijać ani wyprzedzać pojazdu, który zatrzymał się przed przejściem.")


EMERG = [("Za tobą jedzie karetka z niebieskimi światłami i syreną.", "Zjechać na prawo i ułatwić jej przejazd"),
         ("Za tobą jedzie radiowóz z samymi niebieskimi światłami, bez syreny.", "Zachować ostrożność; nie jest to pojazd uprzywilejowany, ale warto ułatwić mu przejazd"),
         ("Stoisz na czerwonym, a za tobą jedzie straż pożarna na sygnałach.", "Ułatwić przejazd, jeśli można to zrobić bezpiecznie, nie stwarzając zagrożenia"),
         ("Z przeciwka jedzie karetka na sygnałach i zbliża się do twojego pasa.", "Zwolnić, zjechać na prawo i w razie potrzeby się zatrzymać")]


def emergency(R, lv):
    sit, a = R.choice(EMERG)
    w = pick3(R, [x[1] for x in EMERG] + ["Przyspieszyć, żeby nie przeszkadzać", "Zatrzymać się na środku pasa"], a)
    return item("%s Co robisz?" % sit, a, w,
                "Pojazd uprzywilejowany ma jednocześnie niebieskie światła i sygnał dźwiękowy. Trzeba ułatwić mu przejazd, ale nie stwarzać zagrożenia.")


# ================================================================ prędkość i odstępy
V_QA = [
    ("Jaka jest dopuszczalna prędkość samochodu osobowego w obszarze zabudowanym w nocy?", "50 km/h", ["60 km/h", "70 km/h", "40 km/h"],
     "W obszarze zabudowanym obowiązuje 50 km/h przez całą dobę, jeśli znaki nie mówią inaczej."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego poza obszarem zabudowanym na drodze dwujezdniowej z co najmniej dwoma pasami w każdym kierunku?",
     "100 km/h", ["90 km/h", "110 km/h", "120 km/h"],
     "Na takiej drodze (nie ekspresowej) samochód osobowy może jechać do 100 km/h."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego z przyczepą poza obszarem zabudowanym?", "70 km/h", ["80 km/h", "90 km/h", "60 km/h"],
     "Samochód osobowy z przyczepą może jechać do 70 km/h poza obszarem zabudowanym, a na autostradzie i drodze ekspresowej do 80 km/h."),
    ("Jaka jest dopuszczalna prędkość samochodu osobowego z przyczepą na autostradzie?", "80 km/h", ["70 km/h", "100 km/h", "140 km/h"],
     "Z przyczepą na autostradzie i drodze ekspresowej jedziesz do 80 km/h."),
    ("Jak duży odstęp musisz zachować na autostradzie przy prędkości 120 km/h?", "Co najmniej 60 m", ["Co najmniej 20 m", "Co najmniej 120 m", "Co najmniej 30 m"],
     "Na autostradzie i drodze ekspresowej odstęp w metrach musi wynosić co najmniej połowę prędkości w km/h."),
    ("Co to jest korytarz życia?", "Wolne miejsce między pasami, które robią kierowcy w korku dla pojazdów uprzywilejowanych",
     ["Pas tylko dla autobusów", "Pobocze dla pieszych", "Pas do wyprzedzania na autostradzie"],
     "Gdy ruch zwalnia, kierowcy na lewym pasie zjeżdżają w lewo, a na pozostałych pasach w prawo."),
    ("Jak tworzysz korytarz życia na drodze z trzema pasami, gdy jedziesz środkowym pasem?", "Zjeżdżasz w prawo",
     ["Zjeżdżasz w lewo", "Zatrzymujesz się na środku pasa", "Wjeżdżasz na pobocze z lewej"],
     "Tylko pojazdy z lewego pasa zjeżdżają w lewo. Wszystkie pozostałe, także ze środkowego pasa, zjeżdżają w prawo."),
    ("Jak jedziesz, gdy kończy się twój pas ruchu (jazda na suwak)?", "Dojeżdżasz do końca pasa i włączasz się na zmianę z pojazdami na sąsiednim pasie",
     ["Zjeżdżasz jak najwcześniej na sąsiedni pas", "Czekasz, aż wszyscy przejadą", "Jedziesz poboczem"],
     "Przy utrudnieniach ruchu kierowcy jadą do końca kończącego się pasa i włączają się naprzemiennie."),
    ("Od czego zależy droga zatrzymania?", "Od czasu reakcji kierowcy i drogi hamowania",
     ["Tylko od mocy silnika", "Tylko od koloru nawierzchni", "Od liczby pasażerów i nic więcej"],
     "Droga zatrzymania to droga przebyta w czasie reakcji i droga hamowania. Wydłuża ją duża prędkość, mokra nawierzchnia i zmęczenie."),
    ("Ile razy wydłuża się droga hamowania, gdy prędkość rośnie dwa razy?", "Około cztery razy", ["Dwa razy", "Trzy razy", "Nie zmienia się"],
     "Droga hamowania rośnie z kwadratem prędkości: dwa razy szybciej to około cztery razy dłuższe hamowanie."),
    ("Jaka prędkość obowiązuje nowego kierowcę w obszarze zabudowanym w ciągu 8 miesięcy od otrzymania prawa jazdy?", "50 km/h", ["40 km/h", "30 km/h", "60 km/h"],
     "Przez 8 miesięcy nowy kierowca może jechać najwyżej 50 km/h w obszarze zabudowanym, 80 km/h poza nim i 100 km/h na autostradzie i drodze ekspresowej."),
    ("Jaka prędkość obowiązuje nowego kierowcę na autostradzie w ciągu 8 miesięcy od otrzymania prawa jazdy?", "100 km/h", ["140 km/h", "120 km/h", "80 km/h"],
     "W ciągu pierwszych 8 miesięcy nowy kierowca może jechać na autostradzie i drodze ekspresowej najwyżej 100 km/h."),
]
V_TF = [
    "w obszarze zabudowanym samochód osobowy może jechać do [50|60|70|40] km/h przez całą dobę",
    "na autostradzie samochód osobowy może jechać do [140|130|120|150] km/h",
    "na jednojezdniowej drodze ekspresowej samochód osobowy może jechać do [100|120|90|140] km/h",
    "samochód osobowy z przyczepą poza obszarem zabudowanym może jechać do [70|90|60|100] km/h",
    "na autostradzie odstęp w metrach musi wynosić co najmniej [połowę prędkości|jedną dziesiątą prędkości|całą prędkość|10 metrów]",
    "przy tworzeniu korytarza życia pojazdy z lewego pasa zjeżdżają w [lewo|prawo|tył|górę]",
    "jadąc na suwak, włączasz się do ruchu [na końcu kończącego się pasa|jak najwcześniej|tylko poboczem|dopiero po zatrzymaniu wszystkich]",
    "gdy prędkość rośnie dwa razy, droga hamowania rośnie [mniej więcej czterokrotnie|dwukrotnie|ośmiokrotnie|tylko o połowę]",
    "przez 8 miesięcy nowy kierowca może jechać poza obszarem zabudowanym najwyżej [80|90|100|70] km/h",
    "na mokrej nawierzchni droga hamowania jest [dłuższa|krótsza|taka sama|zawsze o połowę krótsza]",
    ("trzeba jechać z prędkością, która pozwala zatrzymać się przed przeszkodą", "wolno zawsze jechać z prędkością ze znaku, nawet we mgle"),
    ("dopuszczalna prędkość to górna granica, a nie wymagana prędkość", "trzeba zawsze jechać dokładnie z dopuszczalną prędkością"),
]
ROADS = [("w obszarze zabudowanym", 50, 50), ("poza obszarem zabudowanym na zwykłej drodze", 90, 80),
         ("na jednojezdniowej drodze ekspresowej", 100, 100), ("na dwujezdniowej drodze ekspresowej", 120, 100), ("na autostradzie", 140, 100)]


def via_limit(R, lv):
    wo, v, new = R.choice(ROADS)
    novice = R.random() < 0.35
    lim = new if novice else v
    a = "%d km/h" % lim
    w = near(R, ["%d km/h" % x for x in (50, 60, 70, 80, 90, 100, 110, 120, 130, 140) if x != lim], a)
    who = "Prawo jazdy masz od 3 miesięcy." if novice else "Prawo jazdy masz od 5 lat."
    return item("%s Jedziesz samochodem osobowym %s. Znaki nie mówią nic o prędkości. Jaką prędkość możesz najwyżej osiągnąć?" % (who, wo), a, w,
                "%s samochód osobowy może jechać do %d km/h. %s" % (cap(wo), v,
                "W ciągu 8 miesięcy od otrzymania prawa jazdy obowiązuje cię jednak %d km/h." % new if novice else "Ograniczenia dla nowych kierowców już cię nie obowiązują."))


def gap(R, lv):
    v = R.choice([80, 90, 100, 110, 120, 130, 140])
    a = "Co najmniej %d m" % (v // 2)
    w = ["Co najmniej %d m" % x for x in sorted({v, v // 4, v // 10, v // 2 + 20, 2 * v}) if x != v // 2]
    R.shuffle(w)
    return item("Jedziesz autostradą z prędkością %d km/h. Jaki najmniejszy odstęp musisz zachować od pojazdu przed tobą?" % v, a, w[:3],
                "Na autostradzie i drodze ekspresowej odstęp w metrach to co najmniej połowa prędkości w km/h: %d ÷ 2 = %d m." % (v, v // 2))


def reaction(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    t = R.choice([1, 1, 2])
    d = round(v / 3.6 * t)
    a = "Około %d m" % d
    w = ["Około %d m" % x for x in sorted({round(v / 3.6), d * 2, max(5, d - 10), d + 15, v}) if x != d]
    R.shuffle(w)
    return item("Jedziesz %d km/h. Twój czas reakcji wynosi %d s. Ile metrów przejedziesz, zanim zaczniesz hamować?" % (v, t), a, w[:3],
                "%d km/h to %d m/s (km/h ÷ 3,6). W ciągu %d s przejedziesz około %d m." % (v, round(v / 3.6), t, d))


def lane_corr(R, lv):
    n = R.choice([2, 3, 4])
    i = R.randrange(n)
    names = {2: ["lewym", "prawym"], 3: ["lewym", "środkowym", "prawym"], 4: ["pierwszym od lewej", "drugim od lewej", "trzecim od lewej", "prawym"]}[n]
    a = "Zjechać w lewo" if i == 0 else "Zjechać w prawo"
    w = [x for x in ["Zjechać w lewo", "Zjechać w prawo", "Zostać na środku pasa", "Wjechać na pobocze z lewej strony"] if x != a]
    return item("Na drodze z %d pasami w twoim kierunku tworzy się korek. Jedziesz %s pasem. Jak tworzysz korytarz życia?" % (n, names[i]), a, w,
                "Pojazdy z lewego pasa zjeżdżają w lewo, a wszystkie pozostałe w prawo. Między lewym pasem a resztą powstaje korytarz.")


def stop_dist(R, lv):
    v = R.choice(range(30, 150, 10))
    wet = R.random() < 0.4
    react = round(v / 10 * 3)
    brake = round((v / 10) ** 2 / 2 * (2 if wet else 1))
    k = R.randrange(3)
    if k == 0:
        a, val = "Około %d m" % react, react
        q = "Jedziesz %d km/h. Ile metrów przejedziesz w czasie reakcji, licząc prędkość ÷ 10 × 3?" % v
        e = "%d ÷ 10 × 3 = %d m." % (v, react)
    elif k == 1:
        a, val = "Około %d m" % brake, brake
        q = "Jedziesz %d km/h po %s nawierzchni. Jaka jest droga hamowania, licząc (prędkość ÷ 10)² ÷ 2%s?" % (v, "mokrej" if wet else "suchej", " i podwajając wynik na mokrej" if wet else "")
        e = "(%d ÷ 10)² ÷ 2 = %d m%s." % (v, round((v / 10) ** 2 / 2), ", a na mokrej nawierzchni dwa razy więcej: %d m" % brake if wet else "")
    else:
        val = react + brake
        a = "Około %d m" % val
        q = "Jedziesz %d km/h po %s nawierzchni. Jaka jest cała droga zatrzymania (reakcja: prędkość ÷ 10 × 3; hamowanie: (prędkość ÷ 10)² ÷ 2%s)?" % (
            v, "mokrej" if wet else "suchej", ", na mokrej × 2" if wet else "")
        e = "Reakcja %d m + hamowanie %d m = %d m." % (react, brake, val)
    w = ["Około %d m" % x for x in sorted({max(3, val // 2), val * 2, val + 10, max(3, val - 10), val + 25}) if x != val]
    R.shuffle(w)
    return item(q, a, w[:3], e)


ROADS2 = [("w obszarze zabudowanym", 50, 50, 50), ("poza obszarem zabudowanym na zwykłej drodze", 90, 80, 70),
          ("na dwujezdniowej drodze ekspresowej", 120, 100, 80), ("na autostradzie", 140, 100, 80), ("na jednojezdniowej drodze ekspresowej", 100, 100, 80)]


def speed_ok(R, lv):
    wo, v, new, trailer = R.choice(ROADS2)
    who = R.randrange(3)
    lim = (v, new, trailer)[who]
    sp = R.choice([x for x in range(40, 151, 10) if abs(x - lim) <= 40 and x != lim])
    desc = ["Prawo jazdy masz od 4 lat i jedziesz samochodem osobowym", "Prawo jazdy masz od 2 miesięcy i jedziesz samochodem osobowym",
            "Jedziesz samochodem osobowym z przyczepą"][who]
    ok = sp <= lim
    a = "Tak, limit to %d km/h" % lim if ok else "Nie, możesz jechać najwyżej %d km/h" % lim
    w = ["Tak, limit to %d km/h" % x for x in (v, new, trailer, 140) if x != lim and x >= sp][:2] + ["Nie, możesz jechać najwyżej %d km/h" % x for x in (v, new, trailer, 30) if x != lim and x < sp][:2]
    w = list(dict.fromkeys(w))
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("%s %s. Znaki nie mówią nic o prędkości. Czy możesz jechać %d km/h?" % (desc, wo, sp), a, w[:3],
                "%s: %d km/h (nowy kierowca przez 8 miesięcy: %d km/h, z przyczepą: %d km/h)." % (cap(wo), v, new, trailer))


def brake_ratio(R, lv):
    v1 = R.choice([30, 40, 50, 60, 70])
    k = R.choice([2, 3])
    if v1 * k > 150:
        return None
    d1 = R.choice([5, 8, 10, 12, 15, 18, 20])
    d2 = d1 * k * k
    a = "Około %d m" % d2
    w = ["Około %d m" % x for x in sorted({d1 * k, d1 * k * k * k, d1 + k * 10, d2 // 2 + d1}) if x != d2]
    R.shuffle(w)
    return item("Przy %d km/h twoja droga hamowania wynosi %d m. Jaka będzie mniej więcej przy %d km/h na tej samej nawierzchni?" % (v1, d1, v1 * k), a, w[:3],
                "Droga hamowania rośnie z kwadratem prędkości: %d razy szybciej to %d razy dłuższa droga, czyli %d × %d = %d m." % (k, k * k, d1, k * k, d2))


def gap_ok(R, lv):
    v = R.choice([80, 90, 100, 110, 120, 130, 140])
    d = R.choice([20, 30, 40, 45, 50, 55, 60, 65, 70, 80, 100])
    road = R.choice(["autostradą", "drogą ekspresową"])
    ok = d >= v / 2
    a = "Tak, wystarczy co najmniej %d m" % (v // 2) if ok else "Nie, musisz zachować co najmniej %d m" % (v // 2)
    w = [x for x in ["Tak, wystarczy co najmniej %d m" % (v // 2), "Nie, musisz zachować co najmniej %d m" % (v // 2),
                     "Tak, na autostradzie nie ma przepisów o odstępie", "Nie, musisz zachować co najmniej %d m" % v] if x != a]
    return item("Jedziesz %s z prędkością %d km/h, %d m za innym samochodem. Czy zachowujesz wymagany odstęp?" % (road, v, d), a, w,
                "Odstęp w metrach musi wynosić co najmniej połowę prędkości w km/h: %d ÷ 2 = %d m." % (v, v // 2))


# ================================================================ wyprzedzanie, wymijanie, autostrada
W_QA = [
    ("Z której strony wyprzedzasz zwykle inne pojazdy?", "Z lewej strony", ["Z prawej strony", "Z tej, gdzie jest więcej miejsca", "Poboczem"],
     "Wyprzedza się z lewej strony. Z prawej tylko w kilku sytuacjach, na przykład pojazd skręcający w lewo."),
    ("Kiedy wolno wyprzedzać z prawej strony?", "Gdy pojazd przed tobą sygnalizuje skręt w lewo i zjeżdża do lewej krawędzi",
     ["Zawsze, gdy prawy pas jest pusty", "Na każdym rondzie", "Gdy kierowca przed tobą jedzie wolno"],
     "Z prawej wolno wyprzedzić pojazd skręcający w lewo, a także na drodze jednokierunkowej z wieloma pasami i w obszarze zabudowanym na drodze dwujezdniowej z kilkoma pasami w jednym kierunku."),
    ("Czy wolno wyprzedzać pojazd tuż przed przejściem dla pieszych?", "Nie, wyprzedzanie na przejściu i bezpośrednio przed nim jest zabronione",
     ["Tak, jeśli nikogo nie widać", "Tak, jeśli jedziesz wolniej niż 30 km/h", "Tak, w nocy"],
     "Nie wolno wyprzedzać pojazdu na przejściu dla pieszych i bezpośrednio przed nim (wyjątek: przejście z sygnalizacją świetlną)."),
    ("Jaki najmniejszy odstęp zachowujesz, wyprzedzając rowerzystę?", "Co najmniej 1 m", ["Co najmniej 30 cm", "Co najmniej 3 m", "Wystarczy, żeby go nie dotknąć"],
     "Wyprzedzając rower, motorower lub motocykl, zachowujesz odstęp nie mniejszy niż 1 m."),
    ("Czym różni się omijanie od wymijania?", "Omija się przeszkodę lub stojący pojazd, a wymija się pojazd jadący z przeciwka",
     ["Omija się pojazd z przeciwka, a wymija przeszkodę", "To dwie nazwy tego samego manewru", "Omijanie jest tylko na autostradzie"],
     "Wymijanie to przejeżdżanie obok pojazdu jadącego z przeciwka. Omijanie to przejeżdżanie obok przeszkody albo stojącego pojazdu."),
    ("Czy wolno wyprzedzać na przejeździe kolejowym?", "Nie, na przejeździe kolejowym i bezpośrednio przed nim wyprzedzanie jest zabronione",
     ["Tak, jeśli zapory są podniesione", "Tak, jeśli pociągu nie widać", "Tak, w obszarze zabudowanym"],
     "Wyprzedzanie pojazdów na przejazdach kolejowych i tuż przed nimi jest zakazane."),
    ("Kogo nie wolno zmuszać do zmiany prędkości podczas wyprzedzania?", "Wyprzedzanego i jadących z przeciwka",
     ["Tylko pieszych", "Nikogo, jeśli masz mocny samochód", "Tylko rowerzystów"],
     "Wyprzedzasz tylko wtedy, gdy nie zmusisz wyprzedzanego ani pojazdów z przeciwka do zmiany prędkości lub kierunku."),
    ("Którym pasem jedziesz na autostradzie, gdy nie wyprzedzasz?", "Prawym", ["Lewym", "Środkowym, zawsze", "Pasem awaryjnym"],
     "Na autostradzie zajmujesz prawy pas. Lewy służy do wyprzedzania."),
    ("Czy wolno zawracać na autostradzie?", "Nie", ["Tak, na pasie awaryjnym", "Tak, gdy nikt nie jedzie", "Tak, w nocy"],
     "Na autostradzie i drodze ekspresowej nie wolno zawracać ani cofać."),
    ("Gdzie wolno się zatrzymać na autostradzie?", "Tylko w miejscach wyznaczonych, na przykład na MOP-ie, albo w razie awarii na pasie awaryjnym",
     ["Wszędzie na prawym pasie", "Na lewym pasie przy barierze", "Na wjeździe na autostradę"],
     "Na autostradzie zatrzymujesz się tylko w miejscach do tego przeznaczonych. Awaria to wyjątek: wtedy pas awaryjny i trójkąt 100 m za pojazdem."),
    ("Pojazd przed tobą na drodze dwukierunkowej wyprzedza inny pojazd. Czy możesz zacząć wyprzedzać jego?", "Nie, nie wolno wyprzedzać pojazdu, który sam wyprzedza",
     ["Tak, jeśli masz mocny silnik", "Tak, gdy nikt nie jedzie z przeciwka daleko", "Tak, zawsze"],
     "Na drodze dwukierunkowej nie wolno wyprzedzać pojazdu, który wyprzedza inny pojazd."),
]
W_TF = [
    "zwykle wyprzedza się z [lewej|prawej|dowolnej|tylnej] strony",
    "wyprzedzając rowerzystę, zachowujesz odstęp co najmniej [1 m|30 cm|10 cm|50 cm]",
    "wymijanie to przejeżdżanie obok pojazdu [jadącego z przeciwka|stojącego przy krawędzi|jadącego przed tobą|zaparkowanego]",
    "omijanie to przejeżdżanie obok [przeszkody lub stojącego pojazdu|pojazdu z przeciwka|pojazdu jadącego obok|pieszego na chodniku]",
    "na autostradzie zajmujesz [prawy|lewy|środkowy|awaryjny] pas, gdy nie wyprzedzasz",
    "na autostradzie nie wolno [zawracać|jechać prawym pasem|włączać kierunkowskazu|wyprzedzać lewym pasem]",
    "nie wolno wyprzedzać na przejściu dla pieszych i [bezpośrednio przed nim|kilometr przed nim|tylko w nocy|tylko w deszczu]",
    "z prawej strony wolno wyprzedzić pojazd, który [skręca w lewo|skręca w prawo|stoi na poboczu|jedzie szybciej]",
    "na drodze dwukierunkowej nie wolno wyprzedzać pojazdu, który [sam wyprzedza|jedzie wolno|jest ciężarówką|ma przyczepę]",
    ("przed wyprzedzaniem sprawdzasz, czy nikt nie zaczął wyprzedzać ciebie", "przed wyprzedzaniem nie trzeba patrzeć w lusterko"),
    ("wyprzedzanie na skrzyżowaniu jest co do zasady zabronione, z wyjątkiem ronda i skrzyżowania z sygnalizacją", "na każdym skrzyżowaniu wolno swobodnie wyprzedzać"),
]
OVT = [("tuż przed przejściem dla pieszych bez sygnalizacji", False), ("na przejeździe kolejowym", False), ("na prostej drodze z linią przerywaną i dobrą widocznością", True),
       ("tuż przed szczytem wzniesienia", False), ("na zakręcie oznaczonym znakiem ostrzegawczym", False), ("na rondzie, gdy masz miejsce na drugim pasie", True),
       ("na skrzyżowaniu z działającą sygnalizacją świetlną", True), ("na skrzyżowaniu równorzędnym bez sygnalizacji", False),
       ("gdy z przeciwka zbliża się ciężarówka i nie zdążysz wrócić", False), ("przed szczytem wzniesienia z linią ciągłą", False),
       ("na prostym odcinku poza obszarem zabudowanym bez znaków zakazu", True), ("na przejeździe dla rowerzystów", False),
       ("gdy kierowca za tobą już rozpoczął wyprzedzanie ciebie", False), ("na drodze jednokierunkowej z dwoma pasami, prawym pasem", True),
       ("w tunelu z jednym pasem w każdym kierunku", False), ("gdy pojazd przed tobą sam wyprzedza rowerzystę na drodze dwukierunkowej", False),
       ("w obszarze zabudowanym na dwujezdniowej drodze z dwoma pasami w twoim kierunku, prawym pasem", True), ("gdy pojazd przed tobą sygnalizuje skręt w lewo i stoi przy osi jezdni (wyprzedzasz z prawej)", True)]


def overtake(R, lv):
    where, ok = R.choice(OVT)
    who = R.choice(["wolną ciężarówką", "ciągnikiem rolniczym", "samochodem dostawczym", "autobusem"])
    a = "Tak, jeśli zachowasz ostrożność i nikogo nie zmusisz do zmiany prędkości" if ok else "Nie, wyprzedzanie w tym miejscu jest zabronione lub niebezpieczne"
    w = [x for x in ["Tak, jeśli zachowasz ostrożność i nikogo nie zmusisz do zmiany prędkości", "Nie, wyprzedzanie w tym miejscu jest zabronione lub niebezpieczne",
                     "Tak, jeśli użyjesz klaksonu", "Tak, ale tylko z włączonymi światłami awaryjnymi"] if x != a]
    return item("Jedziesz za %s. Czy możesz wyprzedzać%s %s?" % (who, "," if where.startswith("gdy") else "", where), a, w,
                "Nie wolno wyprzedzać przed przejściem dla pieszych i na nim, na przejeździe kolejowym, przed szczytem wzniesienia, na oznaczonym zakręcie "
                "i na skrzyżowaniu (oprócz ronda i skrzyżowania z sygnalizacją). Zawsze trzeba mieć dość miejsca i widoczności.")


def bike_gap(R, lv):
    d = R.choice([0.3, 0.5, 0.8, 1.0, 1.2, 1.5, 2.0])
    ok = d >= 1.0
    s = ("%.1f m" % d).replace(".", ",").replace(",0 m", " m")
    a = "Tak, odstęp jest wystarczający" if ok else "Nie, odstęp musi wynosić co najmniej 1 m"
    w = [x for x in ["Tak, odstęp jest wystarczający", "Nie, odstęp musi wynosić co najmniej 1 m", "Tak, jeśli użyjesz klaksonu", "Nie, odstęp musi wynosić co najmniej 3 m"] if x != a]
    return item("Wyprzedzasz rowerzystę i zostawiasz mu %s wolnego miejsca. Czy to zgodne z przepisami?" % s, a, w,
                "Wyprzedzając rowerzystę, motorowerzystę lub motocyklistę, zachowujesz odstęp co najmniej 1 m.")


def overtake_time(R, lv):
    v1 = R.choice([60, 70, 72, 80, 90])
    dv = R.choice([10, 18, 20, 30])
    L = R.choice([20, 30, 40, 50])
    dist = L + 40
    t = dist / (dv / 3.6)
    a = "Około %d s" % round(t)
    w = ["Około %d s" % x for x in sorted({round(t / 2), round(t * 2), round(t) + 4, max(1, round(t) - 4), round(t) + 8}) if x != round(t)]
    R.shuffle(w)
    return item("Wyprzedzasz pojazd jadący %d km/h. Jedziesz o %d km/h szybciej. Razem z odstępami musisz przejechać względem niego %d m. "
                "Ile mniej więcej potrwa wyprzedzanie?" % (v1, dv, dist), a, w[:3],
                "Różnica prędkości %d km/h to około %.1f m/s (÷ 3,6). %d m ÷ %.1f m/s ≈ %d s. Przez cały ten czas potrzebujesz wolnego lewego pasa."
                % (dv, dv / 3.6, dist, dv / 3.6, round(t)))


MEET = [("Na twoim pasie stoi zepsuty samochód, a z przeciwka jedzie ciężarówka.", "Zatrzymać się i przepuścić ciężarówkę, bo przeszkoda jest na twoim pasie"),
        ("Na pasie z przeciwka stoi samochód dostawczy, a ty jedziesz prosto.", "Jechać ostrożnie, bo przeszkoda jest na pasie z przeciwka"),
        ("Droga jest wąska, a z przeciwka jedzie autobus.", "Zwolnić i zjechać jak najbliżej prawej krawędzi"),
        ("Na prostej drodze omijasz rowerzystę stojącego na poboczu.", "Zachować bezpieczny odstęp i nie zajeżdżać drogi pojazdom z przeciwka"),
        ("W nocy z przeciwka jedzie samochód z włączonymi światłami.", "Przełączyć światła drogowe na mijania, żeby go nie oślepić"),
        ("Na twoim pasie pracują drogowcy, a pas z przeciwka jest pusty.", "Ominąć ich ostrożnie, zmniejszając prędkość")]


def meeting(R, lv):
    sit, a = R.choice(MEET)
    w = pick3(R, [x[1] for x in MEET] + ["Użyć klaksonu i jechać środkiem", "Przyspieszyć, żeby szybciej minąć przeszkodę"], a)
    return item("%s Co robisz?" % sit, a, w,
                "Kierowca, który ma przeszkodę na swoim pasie, ustępuje pojazdom z przeciwka. Wymijając, trzymasz się prawej strony i zachowujesz odstęp.")


MOTOR = [("Wjeżdżasz na autostradę pasem rozbiegowym.", "Rozpędzić się na pasie rozbiegowym i ustąpić pojazdom na prawym pasie"),
         ("Przegapiłeś zjazd z autostrady.", "Jechać do następnego zjazdu"),
         ("Na autostradzie pęka ci opona.", "Zjechać na pas awaryjny, włączyć światła awaryjne i ustawić trójkąt około 100 m za pojazdem"),
         ("Na autostradzie jedziesz prawym pasem, a przed tobą jest wolny ciągnik siodłowy.", "Wyprzedzić lewym pasem i wrócić na prawy"),
         ("Chcesz odpocząć podczas jazdy autostradą.", "Zjechać na MOP i tam się zatrzymać"),
         ("Na autostradzie tworzy się korek.", "Zrobić korytarz życia i włączyć światła awaryjne, żeby ostrzec jadących za tobą")]


def motorway(R, lv):
    sit, a = R.choice(MOTOR)
    w = pick3(R, [x[1] for x in MOTOR] + ["Cofnąć się pasem awaryjnym", "Zawrócić przez pas zieleni"], a)
    return item("%s Co robisz?" % sit, a, w,
                "Na autostradzie nie wolno cofać ani zawracać, a zatrzymywać się można tylko w miejscach wyznaczonych lub w razie awarii.")


# ================================================================ zatrzymanie i postój
Z_QA = [
    ("Jak blisko skrzyżowania nie wolno się zatrzymywać?", "Na skrzyżowaniu i w odległości mniejszej niż 10 m od niego", ["Mniej niż 2 m", "Mniej niż 30 m", "Mniej niż 50 m"],
     "Zatrzymanie jest zabronione na skrzyżowaniu i bliżej niż 10 m od niego (z wyjątkiem niektórych skrzyżowań w kształcie litery T)."),
    ("Jak blisko przed przejściem dla pieszych nie wolno się zatrzymywać?", "Mniej niż 10 m przed przejściem", ["Mniej niż 2 m", "Mniej niż 5 m", "Mniej niż 50 m"],
     "Zatrzymanie jest zabronione na przejściu i bliżej niż 10 m przed nim. Na drodze dwukierunkowej o dwóch pasach także 10 m za nim."),
    ("Jak daleko od słupka przystanku autobusowego nie wolno się zatrzymywać?", "W odległości mniejszej niż 15 m", ["Mniej niż 5 m", "Mniej niż 50 m", "Mniej niż 100 m"],
     "Nie wolno zatrzymywać się bliżej niż 15 m od słupka lub znaku przystanku."),
    ("Czy wolno się zatrzymać na przejeździe kolejowym?", "Nie, zatrzymanie na przejeździe kolejowym jest zabronione", ["Tak, na 1 minutę", "Tak, gdy zapory są podniesione", "Tak, w nocy"],
     "Na przejazdach kolejowych i tramwajowych nie wolno się zatrzymywać."),
    ("Czy wolno się zatrzymać w tunelu, na moście lub na wiadukcie?", "Nie, poza miejscami do tego wyznaczonymi",
     ["Tak, zawsze na 1 minutę", "Tak, jeśli włączysz światła awaryjne", "Tak, ale tylko w tunelu"],
     "Zatrzymanie w tunelu, na moście i wiadukcie jest zabronione, chyba że są tam wyznaczone miejsca."),
    ("Ile miejsca dla pieszych musisz zostawić, parkując na chodniku tam, gdzie to dozwolone?", "Co najmniej 1,5 m", ["Co najmniej 50 cm", "Co najmniej 3 m", "Nie trzeba zostawiać miejsca"],
     "Parkując na chodniku, zostawiasz pieszym pas szerokości co najmniej 1,5 m."),
    ("Jak ustawiasz pojazd, zatrzymując się na jezdni drogi dwukierunkowej?", "Przy prawej krawędzi jezdni, równolegle do niej",
     ["Przy lewej krawędzi", "Ukośnie na środku", "Tyłem do kierunku jazdy"],
     "Na jezdni dwukierunkowej zatrzymujesz pojazd jak najbliżej prawej krawędzi i równolegle do niej."),
    ("W jakiej odległości za pojazdem ustawiasz trójkąt ostrzegawczy poza obszarem zabudowanym?", "30–50 m", ["5–10 m", "100–150 m", "Na dachu samochodu"],
     "Poza obszarem zabudowanym trójkąt stawia się 30–50 m za pojazdem, na autostradzie i drodze ekspresowej 100 m, a w obszarze zabudowanym tuż za pojazdem."),
    ("W jakiej odległości za pojazdem ustawiasz trójkąt ostrzegawczy na autostradzie?", "Około 100 m", ["30–50 m", "10 m", "500 m"],
     "Na autostradzie i drodze ekspresowej trójkąt ustawiasz około 100 m za pojazdem."),
    ("Gdzie ustawiasz trójkąt ostrzegawczy w obszarze zabudowanym?", "Bezpośrednio za pojazdem albo na nim, nie wyżej niż 1 m nad jezdnią",
     ["50 m za pojazdem", "100 m za pojazdem", "Przed pojazdem"],
     "W obszarze zabudowanym trójkąt stoi tuż za pojazdem lub na nim, na wysokości nie większej niż 1 m."),
    ("Co musisz zrobić, zostawiając samochód na postoju?", "Wyłączyć silnik i zabezpieczyć pojazd przed uruchomieniem przez osobę niepowołaną",
     ["Zostawić włączony silnik zimą", "Zostawić kluczyk w stacyjce", "Włączyć światła drogowe"],
     "Przed oddaleniem się od pojazdu wyłączasz silnik i zabezpieczasz pojazd. Na spadku wybierz bieg i skręć koła."),
    ("Czy wolno parkować na drodze dla rowerów?", "Nie", ["Tak, do 10 minut", "Tak, w nocy", "Tak, z włączonymi światłami awaryjnymi"],
     "Na drodze dla rowerów, pasie ruchu dla rowerów i przejeździe dla rowerzystów nie wolno się zatrzymywać ani parkować."),
]
Z_TF = [
    "nie wolno się zatrzymywać bliżej niż [10|2|30|50] m od skrzyżowania",
    "nie wolno się zatrzymywać bliżej niż [10|3|25|40] m przed przejściem dla pieszych",
    "nie wolno się zatrzymywać bliżej niż [15|5|50|100] m od słupka przystanku",
    "parkując na chodniku, zostawiasz pieszym co najmniej [1,5|0,5|3|5] m",
    "poza obszarem zabudowanym trójkąt ostrzegawczy stawiasz [30–50|5–10|100–150|200–300] m za pojazdem",
    "na autostradzie trójkąt ostrzegawczy stawiasz około [100|30|10|500] m za pojazdem",
    "w obszarze zabudowanym trójkąt stawiasz [tuż za pojazdem lub na nim|100 m za pojazdem|50 m przed pojazdem|na środku jezdni]",
    "zatrzymanie jest zabronione na [przejeździe kolejowym|parkingu|poboczu poza obszarem zabudowanym|wyznaczonym miejscu postoju]",
    "na jezdni dwukierunkowej zatrzymujesz pojazd przy [prawej|lewej|dowolnej|środkowej] krawędzi",
    ("w tunelu nie wolno się zatrzymywać poza wyznaczonymi miejscami", "w tunelu wolno się zatrzymać w każdym miejscu na minutę"),
    ("przed odejściem od samochodu wyłączasz silnik", "zimą wolno zostawić samochód z włączonym silnikiem bez kierowcy"),
]
PLACES = [("9 m od skrzyżowania", False, "Zatrzymanie bliżej niż 10 m od skrzyżowania jest zabronione."),
          ("12 m od skrzyżowania, przy prawej krawędzi jezdni", True, "Odległość od skrzyżowania jest większa niż 10 m."),
          ("6 m przed przejściem dla pieszych", False, "Zatrzymanie bliżej niż 10 m przed przejściem jest zabronione."),
          ("11 m przed przejściem dla pieszych, przy prawej krawędzi", True, "To dalej niż 10 m od przejścia."),
          ("10 m od słupka przystanku autobusowego", False, "Zatrzymanie bliżej niż 15 m od słupka przystanku jest zabronione."),
          ("20 m od słupka przystanku, przy prawej krawędzi", True, "To dalej niż 15 m od przystanku."),
          ("na przejeździe tramwajowym", False, "Na przejazdach tramwajowych nie wolno się zatrzymywać."),
          ("na moście bez wyznaczonych miejsc", False, "Na moście nie wolno się zatrzymywać poza wyznaczonymi miejscami."),
          ("na drodze dla rowerów", False, "Na drodze dla rowerów nie wolno się zatrzymywać."),
          ("na wyznaczonym miejscu parkingowym", True, "Wyznaczone miejsce służy do postoju."),
          ("w tunelu bez wyznaczonych miejsc", False, "W tunelu nie wolno się zatrzymywać poza wyznaczonymi miejscami.")]


def park(R, lv):
    where, ok, why = R.choice(PLACES)
    want = R.choice(["wysadzić pasażera", "zatrzymać się na minutę", "poczekać chwilę na kolegę"])
    a = "Tak" if ok else "Nie"
    w = ["Nie" if ok else "Tak", "Tylko z włączonymi światłami awaryjnymi", "Tylko jeśli zostaniesz w samochodzie"]
    return item("W obszarze zabudowanym chcesz %s. Nie ma znaków zakazu. Czy możesz zatrzymać samochód %s?" % (want, where), a, w, why)


TRI = [("w obszarze zabudowanym", "Tuż za pojazdem albo na nim, nie wyżej niż 1 m"), ("poza obszarem zabudowanym", "30–50 m za pojazdem"),
       ("autostradą", "Około 100 m za pojazdem"), ("drogą ekspresową", "Około 100 m za pojazdem")]


def triangle(R, lv):
    wo, a = R.choice(TRI)
    why = R.choice(["Złapałeś gumę", "Zepsuł się silnik", "Skończyło się paliwo", "Zgasł silnik i nie chce zapalić"])
    w = pick3(R, [x[1] for x in TRI] + ["5 m przed pojazdem", "Na środku sąsiedniego pasa"], a)
    return item("Jedziesz %s. %s, więc musisz zatrzymać samochód na jezdni. Gdzie ustawiasz trójkąt ostrzegawczy?" % (wo, why), a, w,
                "Trójkąt: w obszarze zabudowanym tuż za pojazdem lub na nim, poza nim 30–50 m za pojazdem, na autostradzie i drodze ekspresowej około 100 m.")


DIST = [("od skrzyżowania", 10), ("przed przejściem dla pieszych", 10), ("od słupka przystanku autobusowego", 15)]


def park_dist(R, lv):
    what, lim = R.choice(DIST)
    d = R.choice([x for x in range(2, 31) if x != lim])
    ok = d >= lim
    want = R.choice(["wysadzić pasażera", "zatrzymać się na chwilę", "odebrać kolegę"])
    a = "Tak, bo zakaz obowiązuje do %d m" % lim if ok else "Nie, bo trzeba zachować co najmniej %d m" % lim
    w = [x for x in ["Tak, bo zakaz obowiązuje do %d m" % lim, "Nie, bo trzeba zachować co najmniej %d m" % lim,
                     "Tak, jeśli włączysz światła awaryjne", "Nie, bo trzeba zachować co najmniej %d m" % (lim + 20)] if x != a]
    return item("Chcesz %s. Zatrzymujesz się przy prawej krawędzi %d m %s. Nie ma znaków. Czy to dozwolone?" % (want, d, what), a, w,
                "Nie wolno zatrzymywać się bliżej niż 10 m od skrzyżowania i przed przejściem dla pieszych ani bliżej niż 15 m od przystanku.")


def walkway(R, lv):
    d = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0])
    ok = d >= 1.5
    sd = ("%.1f" % d).replace(".", ",").replace(",0", "")
    a = "Tak, zostaje wystarczająco miejsca" if ok else "Nie, pieszym trzeba zostawić co najmniej 1,5 m"
    w = [x for x in ["Tak, zostaje wystarczająco miejsca", "Nie, pieszym trzeba zostawić co najmniej 1,5 m", "Tak, jeśli to tylko na noc",
                     "Nie, pieszym trzeba zostawić co najmniej 3 m"] if x != a]
    return item("Znak pozwala parkować na chodniku. Po zaparkowaniu zostaje pieszym %s m szerokości chodnika. Czy dobrze zaparkowałeś?" % sd, a, w,
                "Parkując na chodniku, zostawiasz pieszym pas co najmniej 1,5 m.")


UNITS = [
    U("pierwszenstwo-i-skrzyzowania", 1, "Pierwszeństwo: prawa ręka, tramwaj, piesi i pojazdy uprzywilejowane", "Pierwszeństwo i skrzyżowania",
      "Testy na prawo jazdy kat. B: pierwszeństwo przejazdu – zasada prawej ręki, skręt w lewo, tramwaj, pieszy na przejściu, włączanie się do ruchu i pojazdy uprzywilejowane. 1000 pytań.",
      "Na równorzędnym: ustąp temu z prawej", "Zasada prawej ręki i znaki, skręt w lewo, tramwaj, pieszy wchodzący na przejście, wyjazd z posesji i karetka na sygnale.",
      "Pierwszeństwo przejazdu na skrzyżowaniach, wobec pieszych i pojazdów uprzywilejowanych (ustawa Prawo o ruchu drogowym)",
      ["Na skrzyżowaniu <b>równorzędnym</b> ustępujesz pojazdom z <b>prawej</b>, ale <b>tramwaj</b> ma pierwszeństwo przed samochodem.",
       "Skręcając <b>w lewo</b>, ustępujesz pojazdom z przeciwka jadącym prosto lub w prawo. <b>Pieszy</b> wchodzący na przejście ma pierwszeństwo.",
       "Wyjazd z <b>posesji, parkingu czy strefy zamieszkania</b> to włączanie się do ruchu: ustępujesz wszystkim."],
      [("Skrzyżowanie równorzędne. Jedziesz prosto, z prawej nadjeżdża samochód, z lewej tramwaj. Kto jedzie pierwszy?",
        ["Tramwaj ma pierwszeństwo przed pojazdami bezszynowymi", "Samochód z prawej ma pierwszeństwo przed tobą"], "Tramwaj, potem samochód z prawej, na końcu ty")],
      ["Wjechanie przed pieszego, który dopiero stawia stopę na przejściu.", "Wyjazd z parkingu z przekonaniem, że obowiązuje zasada prawej ręki.",
       "Omijanie samochodu, który zatrzymał się przed przejściem."],
      [("Czy pieszy ma pierwszeństwo, zanim wejdzie na przejście?", "Tak, gdy na nie wchodzi. Kierowca musi ustąpić pieszemu wchodzącemu na przejście i będącemu na nim."),
       ("Czy radiowóz z samymi niebieskimi światłami jest pojazdem uprzywilejowanym?", "Nie. Pojazd uprzywilejowany ma jednocześnie niebieskie światła i sygnał dźwiękowy.")],
      dict(qa=P_QA, tf=P_TF, topic="pierwszeństwie", w_roman=4, w_count=3),
      [(22, ctx(crossing, GENV)), (20, ctx(crossing2, GENV)), (14, ctx(pedestrian, GENV)), (10, ctx(emergency, GENV))]),
    U("predkosc-i-odstepy", 2, "Prędkość, odstępy, korytarz życia i jazda na suwak", "Prędkość i odstępy",
      "Testy na prawo jazdy kat. B: dopuszczalne prędkości, limity dla nowych kierowców, odstęp na autostradzie, droga zatrzymania, korytarz życia i jazda na suwak. 1000 pytań.",
      "50 – 90 – 100 – 120 – 140 km/h", "Limity prędkości i 8 miesięcy nowego kierowcy, przyczepa, odstęp połowy prędkości, czas reakcji, korytarz życia i suwak.",
      "Dopuszczalne prędkości, odstępy między pojazdami i zachowanie w korku (ustawa Prawo o ruchu drogowym)",
      ["Samochód osobowy: <b>50 km/h</b> w obszarze zabudowanym, <b>90</b> poza nim, <b>100/120</b> na drodze ekspresowej i <b>140</b> na autostradzie.",
       "Przez <b>8 miesięcy</b> nowy kierowca jedzie najwyżej 50, 80 i 100 km/h. Na autostradzie odstęp w metrach to <b>połowa prędkości</b>.",
       "W korku robisz <b>korytarz życia</b>: lewy pas w lewo, reszta w prawo. Gdy pas się kończy, jedziesz <b>na suwak</b> do jego końca."],
      [("Jedziesz autostradą 130 km/h. Jaki odstęp musisz zachować?", ["Połowa prędkości w metrach", "130 ÷ 2 = 65"], "Co najmniej 65 m")],
      ["Jazda 140 km/h na autostradzie w pierwszych miesiącach po egzaminie.", "Zjeżdżanie w lewo ze środkowego pasa przy korytarzu życia.",
       "Włączanie się do ruchu daleko przed końcem pasa zamiast na suwak."],
      [("Czy 50 km/h w obszarze zabudowanym obowiązuje też w nocy?", "Tak, od 2021 roku limit 50 km/h obowiązuje przez całą dobę."),
       ("Jak długo obowiązują nowego kierowcę niższe limity prędkości?", "Przez 8 miesięcy od otrzymania pierwszego prawa jazdy kat. B: 50, 80 i 100 km/h.")],
      dict(qa=V_QA, tf=V_TF, topic="prędkości i odstępach", w_roman=3, w_count=2),
      [(16, ctx(stop_dist, WX)), (16, ctx(speed_ok, WX)), (10, ctx(brake_ratio, WX)), (12, ctx(gap_ok, WX)), (22, ctx(via_limit, WX)), (14, ctx(gap, WX)), (14, ctx(reaction, WX)), (12, ctx(lane_corr, GENV))]),
    U("wyprzedzanie-wymijanie-i-autostrada", 3, "Wyprzedzanie, wymijanie, omijanie i jazda autostradą", "Wyprzedzanie i autostrada",
      "Testy na prawo jazdy kat. B: wyprzedzanie z lewej i z prawej, gdzie nie wolno wyprzedzać, odstęp od rowerzysty, wymijanie, omijanie i zasady na autostradzie. 1000 pytań.",
      "Wyprzedzasz z lewej, rowerzysta – 1 m", "Gdzie nie wolno wyprzedzać, kiedy wolno z prawej, odstęp 1 m od roweru, wymijanie i omijanie, prawy pas i zakazy na autostradzie.",
      "Wyprzedzanie, wymijanie, omijanie oraz zasady ruchu na autostradzie i drodze ekspresowej",
      ["Wyprzedzasz <b>z lewej</b>. Z prawej tylko pojazd skręcający w lewo i na drogach z kilkoma pasami w jednym kierunku.",
       "Nie wyprzedzasz <b>przed przejściem dla pieszych i na nim</b>, na <b>przejeździe kolejowym</b>, przed szczytem wzniesienia i na zakrętach oznaczonych znakami.",
       "Rowerzystę wyprzedzasz z odstępem <b>co najmniej 1 m</b>. Na autostradzie jedziesz <b>prawym pasem</b>, nie zawracasz i nie cofasz."],
      [("Ciągnik jedzie przed tobą przed przejściem dla pieszych bez sygnalizacji. Możesz go wyprzedzić?", ["Bezpośrednio przed przejściem wyprzedzanie jest zabronione"],
        "Nie, czekasz, aż przejedziecie przejście")],
      ["Wyprzedzanie tuż przed przejściem dla pieszych.", "Zbyt mały odstęp od rowerzysty.", "Jazda lewym pasem autostrady, gdy prawy jest wolny."],
      [("Kiedy wolno wyprzedzać z prawej strony?", "Gdy pojazd przed tobą skręca w lewo, na drodze jednokierunkowej z wieloma pasami oraz w obszarze zabudowanym na drodze dwujezdniowej z kilkoma pasami w jednym kierunku."),
       ("Co zrobić, gdy samochód zepsuje się na autostradzie?", "Zjechać na pas awaryjny, włączyć światła awaryjne, ustawić trójkąt około 100 m za pojazdem i wezwać pomoc.")],
      dict(qa=W_QA, tf=W_TF, topic="wyprzedzaniu i autostradzie", w_roman=3, w_count=2),
      [(12, ctx(overtake_time, WX)), (12, ctx(meeting, GENV)), (12, ctx(motorway, GENV)), (12, ctx(gap_ok, WX)), (26, ctx(overtake, GENV)), (12, ctx(bike_gap, GENV)), (10, ctx(gap, WX)), (10, ctx(lane_corr, GENV))]),
    U("zatrzymanie-i-postoj", 4, "Zatrzymanie i postój: odległości, trójkąt ostrzegawczy i parkowanie", "Zatrzymanie i postój",
      "Testy na prawo jazdy kat. B: zatrzymanie i postój – 10 m od skrzyżowania i przejścia, 15 m od przystanku, chodnik, tunel, most, trójkąt ostrzegawczy i zabezpieczenie pojazdu. 1000 pytań.",
      "Skrzyżowanie i przejście – 10 m, przystanek – 15 m", "Gdzie nie wolno się zatrzymywać, parkowanie na chodniku, ustawienie pojazdu, trójkąt ostrzegawczy w mieście, poza nim i na autostradzie.",
      "Zatrzymanie i postój pojazdu, zakazy zatrzymania oraz oznaczanie pojazdu unieruchomionego",
      ["<b>Zatrzymanie</b> trwa do 1 minuty, <b>postój</b> dłużej. Nie zatrzymujesz się bliżej niż <b>10 m</b> od skrzyżowania i przed przejściem oraz <b>15 m</b> od przystanku.",
       "Na chodniku zostawiasz pieszym <b>1,5 m</b>. W tunelu, na moście i na przejeździe kolejowym się nie zatrzymujesz.",
       "Trójkąt ostrzegawczy: w mieście <b>tuż za pojazdem</b>, poza nim <b>30–50 m</b>, na autostradzie <b>100 m</b>."],
      [("Awaria na drodze poza obszarem zabudowanym. Gdzie stawiasz trójkąt?", ["Poza obszarem zabudowanym: 30–50 m za pojazdem"], "30–50 m za pojazdem")],
      ["Zatrzymanie tuż przy przejściu dla pieszych, które zasłania pieszych innym kierowcom.", "Parkowanie na chodniku bez zostawienia 1,5 m dla pieszych.",
       "Trójkąt ustawiony tuż za samochodem na autostradzie."],
      [("Czy mogę wysadzić pasażera 5 m przed przejściem dla pieszych?", "Nie. Zatrzymanie bliżej niż 10 m przed przejściem jest zabronione."),
       ("Czy muszę mieć gaśnicę i trójkąt?", "Tak. W samochodzie osobowym obowiązkowo wozisz gaśnicę i trójkąt ostrzegawczy.")],
      dict(qa=Z_QA, tf=Z_TF, topic="zatrzymaniu i postoju", w_roman=3, w_count=2),
      [(24, ctx(park_dist, GENV)), (12, ctx(walkway, GENV)), (26, ctx(park, GENV)), (16, ctx(triangle, GENV))]),
]
