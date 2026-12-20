# -*- coding: utf-8 -*-
"""Testy na prawo jazdy kat. B, część 3: prawo jazdy i punkty karne, alkohol i bezpieczeństwo, pierwsza pomoc, światła i warunki jazdy (drv.py pl kierowca-i-bezpieczenstwo)."""
import drv
from sci_common import item
from us_dmv import near, cap
from pl_common import pl
from pl_drv_d1 import ctx, pick3, WX, pkt, zl

GEN = ["", "Prowadzisz samochód rodziców.", "Jedziesz rano do pracy.", "Jedziesz ze znajomymi na wycieczkę.", "Jest weekend.", "Jedziesz na zakupy."]


def U(*a, **k):
    return drv.U("pl", *a, **k)


# ================================================================ prawo jazdy, punkty, mandaty
J_QA = [
    ("Od ilu lat można zdobyć prawo jazdy kategorii B?", "Od 18 lat", ["Od 16 lat", "Od 17 lat", "Od 21 lat"], "Prawo jazdy kategorii B można uzyskać po ukończeniu 18 lat."),
    ("Jak długo trwa okres próbny nowego kierowcy?", "2 lata", ["6 miesięcy", "1 rok", "5 lat"],
     "Okres próbny trwa 2 lata od dnia wydania pierwszego prawa jazdy kategorii B."),
    ("Jak długo nowy kierowca musi mieć na samochodzie znak z zielonym liściem?", "8 miesięcy", ["2 lata", "1 miesiąc", "Nie musi go mieć"],
     "Przez 8 miesięcy od otrzymania pierwszego prawa jazdy kat. B kierowca oznacza pojazd zielonym liściem."),
    ("Ile punktów karnych może zebrać doświadczony kierowca?", "24 punkty", ["20 punktów", "30 punktów", "12 punktów"],
     "Po przekroczeniu 24 punktów kierowca jest kierowany na egzamin kontrolny."),
    ("Ile punktów karnych może zebrać kierowca w pierwszym roku okresu próbnego?", "20 punktów", ["24 punkty", "10 punktów", "6 punktów"],
     "W pierwszym roku okresu próbnego limit wynosi 20 punktów. Po jego przekroczeniu traci się uprawnienia."),
    ("Kiedy znikają punkty karne?", "Po roku od dnia zapłacenia mandatu", ["Po miesiącu", "Po 3 latach", "Na koniec roku kalendarzowego"],
     "Punkty karne kasuje się po upływie roku od dnia zapłacenia grzywny lub uprawomocnienia się kary."),
    ("O ile punktów może zmniejszyć konto kurs w WORD?", "O 6 punktów", ["O 10 punktów", "O 2 punkty", "Do zera"],
     "Kurs redukujący punkty karne w WORD odejmuje 6 punktów. Kierowca w okresie próbnym nie może z niego skorzystać."),
    ("Czy musisz wozić ze sobą prawo jazdy, dowód rejestracyjny i polisę OC?", "Nie, policja sprawdza je w bazie danych",
     ["Tak, wszystkie trzy dokumenty", "Tylko polisę OC", "Tylko dowód rejestracyjny"],
     "Od 2018 roku nie trzeba wozić tych dokumentów; policja sprawdza je w centralnej ewidencji. Trzeba mieć przy sobie dokument tożsamości."),
    ("Kiedy nowy samochód osobowy musi przejść pierwsze badanie techniczne?", "Po 3 latach od pierwszej rejestracji", ["Po roku", "Po 5 latach", "Co miesiąc"],
     "Nowy samochód osobowy bada się pierwszy raz po 3 latach, potem po 2 latach, a następnie co roku."),
    ("Ile osób, łącznie z kierowcą, może przewozić samochód, którym kierujesz z prawem jazdy kat. B?", "Najwyżej 9", ["Najwyżej 5", "Najwyżej 12", "Bez ograniczeń"],
     "Kategoria B uprawnia do kierowania samochodem o dopuszczalnej masie całkowitej do 3,5 t i liczbie miejsc nie większej niż 9 łącznie z kierowcą."),
    ("Jaką największą dopuszczalną masę całkowitą może mieć samochód prowadzony z prawem jazdy kat. B?", "3,5 t", ["2,5 t", "7,5 t", "12 t"],
     "Prawo jazdy kat. B obejmuje samochody o dopuszczalnej masie całkowitej do 3,5 t."),
    ("Ile pytań ma egzamin teoretyczny na prawo jazdy kat. B?", "32 pytania", ["20 pytań", "40 pytań", "74 pytania"],
     "Egzamin ma 32 pytania: 20 podstawowych i 12 specjalistycznych. Można zdobyć 74 punkty, a do zaliczenia trzeba 68."),
    ("Co grozi za przekroczenie prędkości o ponad 50 km/h w obszarze zabudowanym?", "Zatrzymanie prawa jazdy na 3 miesiące, mandat i punkty",
     ["Tylko pouczenie", "Tylko mandat bez punktów", "Konfiskata samochodu w każdym przypadku"],
     "Za przekroczenie prędkości o więcej niż 50 km/h w obszarze zabudowanym policja zatrzymuje prawo jazdy na 3 miesiące."),
]
J_TF = [
    "prawo jazdy kat. B można zdobyć od [18|16|17|21] lat",
    "okres próbny trwa [2 lata|6 miesięcy|1 rok|5 lat]",
    "zielony liść nowy kierowca umieszcza na samochodzie przez [8 miesięcy|2 lata|1 miesiąc|5 lat]",
    "limit punktów karnych doświadczonego kierowcy to [24|20|30|12]",
    "limit punktów w pierwszym roku okresu próbnego to [20|24|30|10]",
    "punkty karne kasuje się po [roku od zapłacenia mandatu|miesiącu|3 latach|5 latach]",
    "kurs w WORD zmniejsza liczbę punktów o [6|10|2|24]",
    "korzystanie z telefonu trzymanego w ręku kosztuje [500 zł i 12 punktów|50 zł i 1 punkt|100 zł bez punktów|5000 zł i 24 punkty]",
    "niezapięcie pasów przez kierowcę kosztuje [100 zł i 5 punktów|500 zł i 15 punktów|20 zł i 1 punkt|1000 zł i 10 punktów]",
    "nieustąpienie pierwszeństwa pieszemu na przejściu kosztuje [1500 zł i 15 punktów|100 zł i 2 punkty|300 zł i 5 punktów|50 zł i 1 punkt]",
    "kategoria B obejmuje samochody o dopuszczalnej masie całkowitej do [3,5 t|2,5 t|7,5 t|12 t]",
    "nowy samochód osobowy przechodzi pierwsze badanie techniczne po [3 latach|roku|5 latach|10 latach]",
    ("ponowne przekroczenie prędkości o ponad 30 km/h w ciągu 2 lat oznacza podwójny mandat", "każde kolejne wykroczenie w ciągu roku zmniejsza mandat"),
    ("kierowca w okresie próbnym nie może skorzystać z kursu redukującego punkty", "kierowca w okresie próbnym może co miesiąc zmniejszać punkty kursem"),
]
OFF = [("rozmowa przez telefon trzymany w ręku", 500, 12), ("jazda bez zapiętych pasów", 100, 5), ("przewożenie dziecka bez fotelika", 300, 10),
       ("przejazd na czerwonym świetle", 500, 15), ("nieustąpienie pierwszeństwa pieszemu na przejściu", 1500, 15),
       ("wyprzedzanie bezpośrednio przed przejściem dla pieszych", 1500, 15), ("omijanie pojazdu, który zatrzymał się przed przejściem dla pieszych", 1500, 15),
       ("przekroczenie prędkości o 12 km/h", 100, 2), ("przekroczenie prędkości o 24 km/h", 300, 5), ("przekroczenie prędkości o 35 km/h", 800, 9),
       ("przekroczenie prędkości o 45 km/h", 1000, 11), ("przekroczenie prędkości o 8 km/h", 50, 1), ("przekroczenie prędkości o 18 km/h", 200, 3),
       ("przekroczenie prędkości o 28 km/h", 400, 7)]


def fine_q(R, lv):
    o, z, p = R.choice(OFF)
    if R.random() < 0.5:
        a = "%s i %s" % (zl(z), pkt(p))
        w = near(R, ["%s i %s" % (zl(x[1]), pkt(x[2])) for x in OFF if (x[1], x[2]) != (z, p)], a)
        return item("Jaki mandat i ile punktów karnych grozi za to wykroczenie: %s?" % o, a, w, "Taryfikator: %s – %s i %s." % (o, zl(z), pkt(p)))
    a = cap(pkt(p))
    w = near(R, [cap(pkt(x)) for x in sorted({x[2] for x in OFF} - {p})], a)
    return item("Ile punktów karnych dostanie kierowca za to wykroczenie: %s?" % o, a, w, "Za to wykroczenie jest %s i %s." % (zl(z), pkt(p)))


def points_sum(R, lv):
    k = R.choice([2, 3])
    picks = R.sample(OFF, k)
    tot = sum(x[2] for x in picks)
    novice = R.random() < 0.5
    lim = 20 if novice else 24
    who = "Masz prawo jazdy od 7 miesięcy." if novice else "Masz prawo jazdy od 6 lat."
    over = tot > lim
    a = "%s – %s" % (cap(pkt(tot)), "limit przekroczony" if over else "limit nie jest przekroczony")
    w = ["%s – %s" % (cap(pkt(x)), y) for x, y in ((tot, "limit nie jest przekroczony" if over else "limit przekroczony"),
                                                   (tot + R.choice([3, 5]), "limit przekroczony"), (max(1, tot - R.choice([4, 6])), "limit nie jest przekroczony"))]
    w = list(dict.fromkeys(x for x in w if x != a))
    return item("%s W ciągu kilku miesięcy popełniasz te wykroczenia: %s. Ile masz punktów karnych i czy przekraczasz limit?" % (who, "; ".join(x[0] for x in picks)),
                a, w, "%s = %s. Limit to %s%s." % (" + ".join(str(x[2]) for x in picks), pkt(tot), pkt(lim), " (pierwszy rok okresu próbnego)" if novice else ""))


def expire(R, lv):
    m = R.choice([3, 5, 7, 9, 10, 11, 13, 14, 16, 18])
    p = R.choice([5, 7, 9, 11, 12, 15])
    gone = m >= 12
    a = "Nie, punkty już zniknęły" if gone else "Tak, nadal są na twoim koncie"
    w = [x for x in ["Nie, punkty już zniknęły", "Tak, nadal są na twoim koncie", "Tak, punkty nigdy nie znikają", "Nie, znikają po tygodniu"] if x != a]
    return item("%d miesięcy temu zapłaciłeś mandat za wykroczenie, za które dostałeś %s. Czy te punkty nadal liczą się do limitu?" % (m, pkt(p)), a, w,
                "Punkty karne znikają po roku od dnia zapłacenia mandatu.")


# ================================================================ alkohol, telefon, pasy, zmęczenie
K_QA = [
    ("Od jakiego stężenia alkoholu we krwi mówimy o stanie po użyciu alkoholu?", "Od 0,2 ‰ do 0,5 ‰", ["Od 0,05 ‰", "Od 0,8 ‰", "Od 1,5 ‰"],
     "Stan po użyciu alkoholu to 0,2–0,5 ‰ we krwi albo 0,1–0,25 mg alkoholu w 1 dm³ wydychanego powietrza."),
    ("Od jakiego stężenia alkoholu we krwi mówimy o stanie nietrzeźwości?", "Powyżej 0,5 ‰", ["Powyżej 0,2 ‰", "Powyżej 1 ‰", "Powyżej 2 ‰"],
     "Stan nietrzeźwości to ponad 0,5 ‰ we krwi albo ponad 0,25 mg w 1 dm³ wydychanego powietrza."),
    ("Czym jest jazda w stanie nietrzeźwości?", "Przestępstwem", ["Wykroczeniem", "Zachowaniem dozwolonym przy małej prędkości", "Tylko naruszeniem zasad kultury"],
     "Jazda po użyciu alkoholu to wykroczenie, a jazda w stanie nietrzeźwości – przestępstwo. Sąd orzeka zakaz prowadzenia pojazdów na co najmniej 3 lata."),
    ("Co może orzec sąd wobec kierowcy, który miał co najmniej 1,5 ‰ alkoholu we krwi?", "Przepadek (konfiskatę) samochodu",
     ["Tylko pouczenie", "Tylko mandat 100 zł", "Nic, jeśli nie spowodował wypadku"],
     "Od 2024 roku sąd orzeka przepadek pojazdu, gdy kierowca ma co najmniej 1,5 ‰ alkoholu we krwi (albo równowartość tej wartość w kosztach)."),
    ("Czy możesz rozmawiać przez telefon podczas jazdy?", "Tylko przez zestaw głośnomówiący, bez trzymania telefonu w ręku",
     ["Tak, krótko, trzymając telefon w ręku", "Tak, gdy stoisz w korku z telefonem w ręku", "Nigdy, nawet przez zestaw głośnomówiący"],
     "Nie wolno korzystać z telefonu wymagającego trzymania w ręku. Zestaw głośnomówiący jest dozwolony."),
    ("Kto musi zapinać pasy bezpieczeństwa?", "Kierowca i wszyscy pasażerowie", ["Tylko kierowca", "Tylko osoby na przednich siedzeniach", "Tylko dzieci"],
     "Pasy muszą mieć zapięte wszystkie osoby w samochodzie wyposażonym w pasy."),
    ("Do jakiego wzrostu dziecko musi jechać w foteliku lub na podstawce?", "Do 150 cm", ["Do 120 cm", "Do 170 cm", "Do 3 lat, bez względu na wzrost"],
     "Dziecko poniżej 150 cm wzrostu przewozi się w foteliku albo innym urządzeniu przytrzymującym dopasowanym do jego wzrostu i wagi."),
    ("Kiedy wolno przewozić dziecko w foteliku tyłem do kierunku jazdy na przednim siedzeniu?", "Gdy poduszka powietrzna pasażera jest wyłączona",
     ["Zawsze", "Nigdy", "Tylko w obszarze zabudowanym"],
     "Fotelika ustawionego tyłem nie wolno montować przed czynną poduszką powietrzną."),
    ("Jak często warto robić przerwę w długiej podróży?", "Mniej więcej co 2 godziny", ["Co 6 godzin", "Tylko gdy zapali się kontrolka paliwa", "Nie trzeba robić przerw"],
     "Zmęczenie wydłuża czas reakcji. Przerwa co około 2 godziny pomaga zachować koncentrację."),
    ("Co jest najlepszym sposobem na senność za kierownicą?", "Zatrzymać się w bezpiecznym miejscu i odpocząć lub się przespać",
     ["Otworzyć okno i jechać dalej", "Głośniej włączyć muzykę", "Przyspieszyć, żeby szybciej dojechać"],
     "Kawa, zimne powietrze i muzyka działają krótko. Bezpieczny jest tylko odpoczynek."),
    ("Jak alkohol wpływa na kierowcę?", "Wydłuża czas reakcji i daje fałszywe poczucie pewności siebie",
     ["Poprawia koncentrację", "Skraca czas reakcji", "Nie ma wpływu przy małej ilości"],
     "Już mała ilość alkoholu pogarsza ocenę odległości i prędkości oraz wydłuża reakcję."),
]
K_TF = [
    "stan po użyciu alkoholu zaczyna się od [0,2|0,05|0,8|1,5] ‰ we krwi",
    "stan nietrzeźwości to ponad [0,5|0,2|1,0|2,0] ‰ we krwi",
    "jazda w stanie nietrzeźwości jest [przestępstwem|wykroczeniem|dozwolona przy małej prędkości|tylko niegrzeczna]",
    "jazda w stanie po użyciu alkoholu jest [wykroczeniem|przestępstwem|dozwolona|zachowaniem bez kary]",
    "dziecko poniżej [150|120|170|100] cm wzrostu przewozi się w foteliku lub na podstawce",
    "przez telefon wolno rozmawiać podczas jazdy tylko przez [zestaw głośnomówiący|telefon w ręku|SMS-y|wideorozmowę]",
    "w długiej podróży warto robić przerwę mniej więcej co [2|6|8|10] godziny",
    "fotelik tyłem do kierunku jazdy na przednim siedzeniu można przewozić, gdy poduszka powietrzna jest [wyłączona|włączona|zakryta kocem|napompowana]",
    "pasy bezpieczeństwa zapinają [wszyscy w samochodzie|tylko kierowca|tylko pasażer z przodu|tylko dzieci]",
    ("alkohol wydłuża czas reakcji", "mała ilość alkoholu poprawia koncentrację kierowcy"),
    ("kawa nie zastąpi odpoczynku przy senności", "przy senności wystarczy otworzyć okno i jechać dalej"),
]
BAC = [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0]


def fmt(x, d=2):
    return ("%.*f" % (d, x)).rstrip("0").rstrip(".").replace(".", ",") if x != int(x) else "%d" % x


def bac_state(R, lv):
    if R.random() < 0.5:
        b = R.randint(2, 250) / 100
        if b in (0.2, 0.5):
            return None
        st = "stan nietrzeźwości (przestępstwo)" if b > 0.5 else ("stan po użyciu alkoholu (wykroczenie)" if b >= 0.2 else "brak stanu po użyciu alkoholu w rozumieniu przepisów")
        q = "Badanie krwi wykazało %s ‰ alkoholu. W jakim stanie jest kierowca?" % fmt(b)
    else:
        b = R.randint(2, 120) / 100
        if b in (0.1, 0.25):
            return None
        st = "stan nietrzeźwości (przestępstwo)" if b > 0.25 else ("stan po użyciu alkoholu (wykroczenie)" if b >= 0.1 else "brak stanu po użyciu alkoholu w rozumieniu przepisów")
        q = "Alkomat wykazał %s mg alkoholu w 1 dm³ wydychanego powietrza. W jakim stanie jest kierowca?" % fmt(b)
    a = cap(st)
    w = [cap(x) for x in ["stan nietrzeźwości (przestępstwo)", "stan po użyciu alkoholu (wykroczenie)", "brak stanu po użyciu alkoholu w rozumieniu przepisów",
                          "stan dozwolony dla kierowców zawodowych"] if cap(x) != a]
    return item(q, a, w, "Po użyciu: 0,2–0,5 ‰ (0,1–0,25 mg/dm³). Nietrzeźwość: ponad 0,5 ‰ (ponad 0,25 mg/dm³). Najbezpieczniej prowadzić bez alkoholu.")


def burn(R, lv):
    b = R.randint(3, 22) / 10
    r = R.choice([0.1, 0.15])
    target = R.choice([0.0, 0.2])
    h = round((b - target) / r, 1)
    if abs(h - round(h)) > 0.05:
        return None
    h = int(round(h))
    a = "Około %d godz." % h
    w = ["Około %d godz." % x for x in sorted({max(1, h // 2), h * 2, h + 2, max(1, h - 2), h + 4}) if x != h]
    R.shuffle(w)
    return item("Masz %s ‰ alkoholu we krwi. Przyjmij, że organizm usuwa %s ‰ na godzinę. Po ilu godzinach stężenie spadnie do %s ‰?" % (fmt(b), fmt(r), fmt(target)),
                a, w[:3], "(%s − %s) ÷ %s = %d godz. To tylko przybliżenie – tempo jest różne u różnych osób, dlatego najbezpieczniej nie prowadzić po alkoholu."
                % (fmt(b), fmt(target), fmt(r), h))


CHILD = [(95, "W foteliku dopasowanym do wzrostu i wagi"), (120, "W foteliku albo na podstawce dopasowanej do wzrostu i wagi"),
         (140, "W foteliku albo na podstawce, bo ma mniej niż 150 cm"), (155, "Na zwykłym siedzeniu z zapiętym pasem"), (165, "Na zwykłym siedzeniu z zapiętym pasem")]


def child(R, lv):
    h = R.choice([x for x in range(80, 176, 3) if x != 150])
    a = "W foteliku albo na podstawce dopasowanej do wzrostu i wagi" if h < 150 else "Na zwykłym siedzeniu z zapiętym pasem"
    age = R.choice(["Wieziesz siostrzeńca", "Wieziesz córkę", "Wieziesz syna", "Wieziesz kolegę syna"])
    w = pick3(R, ["W foteliku albo na podstawce dopasowanej do wzrostu i wagi", "Na zwykłym siedzeniu z zapiętym pasem",
                  "Na kolanach dorosłego", "Bez pasa, bo jedziecie krótko"], a)
    return item("%s, który ma %d cm wzrostu, na tylnym siedzeniu. Jak musi jechać?" % (age, h) if "córkę" not in age else
                "%s, która ma %d cm wzrostu, na tylnym siedzeniu. Jak musi jechać?" % (age, h), a, w,
                "Dziecko poniżej 150 cm jedzie w foteliku lub na podstawce dopasowanej do wzrostu i wagi. Wyższe dziecko zapina zwykły pas.")


SITU = [("Czujesz, że oczy same ci się zamykają.", "Zatrzymać się w bezpiecznym miejscu i odpocząć"),
        ("Dzwoni telefon, a nie masz zestawu głośnomówiącego.", "Nie odbierać albo zatrzymać się w bezpiecznym miejscu i dopiero wtedy odebrać"),
        ("Wieczorem wypiłeś dwa piwa, a rano masz jechać do pracy.", "Nie prowadzić, dopóki nie masz pewności, że jesteś trzeźwy"),
        ("Pasażer z tyłu nie chce zapiąć pasów.", "Poprosić, żeby zapiął pasy, i nie ruszać, dopóki tego nie zrobi"),
        ("Zażyłeś lek, na którego opakowaniu jest ostrzeżenie dla kierowców.", "Nie prowadzić, dopóki lek działa"),
        ("Jedziesz już trzecią godzinę bez przerwy.", "Zrobić przerwę na odpoczynek")]


def situ(R, lv):
    sit, a = R.choice(SITU)
    w = pick3(R, [x[1] for x in SITU] + ["Głośniej włączyć muzykę i jechać dalej", "Przyspieszyć, żeby szybciej dojechać"], a)
    return item("%s Co robisz?" % sit, a, w, "Bezpieczna jazda wymaga trzeźwości, uwagi i odpoczynku. Telefon trzymany w ręku i zmęczenie to częste przyczyny wypadków.")


def slow_react(R, lv):
    v = R.choice(range(40, 141, 10))
    t0 = 1.0
    t1 = R.choice([1.5, 2.0, 2.5])
    extra = round(v / 3.6 * (t1 - t0))
    a = "Około %d m" % extra
    w = ["Około %d m" % x for x in sorted({round(v / 3.6), extra * 2, max(3, extra // 2), extra + 10}) if x != extra]
    R.shuffle(w)
    return item("Trzeźwy kierowca reaguje w 1 s. Po alkoholu lub ze zmęczenia czas reakcji wydłuża się do %s s. Ile metrów więcej przejedziesz przy %d km/h, zanim zaczniesz hamować?"
                % (fmt(t1, 1), v), a, w[:3],
                "%d km/h ≈ %.1f m/s. Dodatkowy czas %s s × %.1f m/s ≈ %d m." % (v, v / 3.6, fmt(t1 - t0, 1), v / 3.6, extra))


# ================================================================ pierwsza pomoc i wypadki
F_QA = [
    ("Jaki jest numer alarmowy w całej Unii Europejskiej?", "112", ["997", "999", "911"], "Numer 112 działa w całej UE. W Polsce działają też 999 (pogotowie), 998 (straż) i 997 (policja)."),
    ("Jaki numer ma w Polsce pogotowie ratunkowe?", "999", ["997", "998", "986"], "Pogotowie ratunkowe – 999, straż pożarna – 998, policja – 997, numer alarmowy – 112."),
    ("Czym różni się wypadek od kolizji?", "W wypadku są ranni lub zabici, a w kolizji tylko szkody materialne",
     ["Wypadek jest tylko na autostradzie", "Kolizja to wypadek w nocy", "Nie ma różnicy"],
     "Kolizja to zdarzenie z samymi szkodami w pojazdach. Wypadek to zdarzenie, w którym ktoś został ranny lub zginął."),
    ("Co robisz najpierw po dojechaniu na miejsce wypadku?", "Zabezpieczasz miejsce: światła awaryjne, kamizelka i trójkąt",
     ["Od razu wyciągasz poszkodowanych z samochodów", "Robisz zdjęcia", "Odjeżdżasz, bo pomoc już jedzie"],
     "Najpierw własne bezpieczeństwo i zabezpieczenie miejsca, potem ocena poszkodowanych i wezwanie pomocy."),
    ("W jakim tempie uciska się klatkę piersiową podczas resuscytacji?", "100–120 razy na minutę", ["30–40 razy na minutę", "200 razy na minutę", "10 razy na minutę"],
     "Uciskasz środek klatki piersiowej 100–120 razy na minutę na głębokość 5–6 cm."),
    ("Jaki jest stosunek uciśnięć do oddechów ratowniczych u dorosłego?", "30 uciśnięć i 2 oddechy", ["15 uciśnięć i 2 oddechy", "5 uciśnięć i 1 oddech", "2 uciśnięcia i 30 oddechów"],
     "U dorosłego wykonujesz 30 uciśnięć, potem 2 oddechy, i powtarzasz."),
    ("Jak długo oceniasz oddech poszkodowanego?", "Do 10 sekund", ["Minutę", "3 minuty", "1 sekundę"],
     "Oceniasz oddech, patrząc, słuchając i wyczuwając, nie dłużej niż 10 sekund."),
    ("Jak ułożysz nieprzytomnego, który normalnie oddycha?", "W pozycji bocznej ustalonej", ["Na plecach z nogami w górze", "Na brzuchu z głową w dół", "W pozycji siedzącej"],
     "Pozycja boczna ustalona chroni drogi oddechowe przed zadławieniem."),
    ("Kiedy zdejmujesz kask motocykliście po wypadku?", "Gdy nie oddycha i trzeba prowadzić resuscytację",
     ["Zawsze od razu", "Nigdy", "Tylko gdy sam o to poprosi przez radio"],
     "Kask zdejmuje się, gdy jest to potrzebne do udrożnienia dróg oddechowych i resuscytacji, najlepiej we dwie osoby."),
    ("Jak tamujesz silny krwotok z rany na nodze?", "Uciskasz ranę bezpośrednio, najlepiej przez opatrunek",
     ["Polewasz ranę zimną wodą i czekasz", "Podnosisz poszkodowanego do siedzenia", "Nie robisz nic do przyjazdu karetki"],
     "Bezpośredni ucisk rany to najskuteczniejszy sposób na zatrzymanie krwotoku."),
    ("Co robisz, gdy uczestniczysz w kolizji bez rannych?", "Zatrzymujesz się, zabezpieczasz miejsce i usuwasz pojazdy, by nie tamowały ruchu",
     ["Odjeżdżasz bez rozmowy", "Zostawiasz samochody na środku skrzyżowania do przyjazdu policji", "Zawsze czekasz na policję kilka godzin"],
     "Po kolizji trzeba się zatrzymać, nie stwarzać zagrożenia i usunąć pojazdy z miejsca, jeśli nie są potrzebne do ustaleń. Można spisać oświadczenie."),
    ("Czego nie robisz po wypadku z rannymi, zanim przyjedzie policja?", "Nie zmieniasz położenia pojazdów i śladów bez potrzeby",
     ["Nie wzywasz pomocy", "Nie udzielasz pierwszej pomocy", "Nie włączasz świateł awaryjnych"],
     "Po wypadku udzielasz pomocy, wzywasz służby i zostajesz na miejscu. Nie zmieniasz położenia pojazdów, jeśli to nie konieczne."),
]
F_TF = [
    "numer alarmowy w całej Unii Europejskiej to [112|997|999|911]",
    "w Polsce pogotowie ratunkowe ma numer [999|997|998|986]",
    "w Polsce straż pożarna ma numer [998|999|997|112 tylko w nocy]",
    "u dorosłego wykonujesz [30 uciśnięć i 2 oddechy|15 uciśnięć i 2 oddechy|5 uciśnięć i 1 oddech|2 uciśnięcia i 30 oddechów]",
    "klatkę piersiową uciskasz [100–120|30–40|200–220|10–20] razy na minutę",
    "głębokość uciśnięć u dorosłego to [5–6 cm|1–2 cm|10–12 cm|15 cm]",
    "oddech oceniasz nie dłużej niż [10 sekund|1 minutę|3 minuty|1 sekundę]",
    "nieprzytomnego, który oddycha, układasz w pozycji [bocznej ustalonej|na plecach|na brzuchu|siedzącej]",
    "wypadek to zdarzenie, w którym są [ranni lub zabici|tylko porysowane samochody|tylko zniszczone znaki|tylko świadkowie]",
    "silny krwotok tamujesz przez [bezpośredni ucisk rany|polewanie rany wodą|podanie wody do picia|czekanie]",
    ("po kolizji można spisać wspólne oświadczenie sprawców", "po kolizji zawsze trzeba zostawić samochody na jezdni do wieczora"),
    ("najpierw dbasz o własne bezpieczeństwo, potem pomagasz poszkodowanym", "najpierw biegniesz po jezdni do rannych, nie patrząc na ruch"),
]
FA = [("Poszkodowany jest nieprzytomny i nie oddycha.", "Wezwać pomoc (112) i zacząć resuscytację: 30 uciśnięć i 2 oddechy"),
      ("Poszkodowany jest nieprzytomny, ale oddycha normalnie.", "Ułożyć go w pozycji bocznej ustalonej i wezwać pomoc"),
      ("Poszkodowany ma silny krwotok z ramienia.", "Uciskać ranę przez opatrunek i wezwać pomoc"),
      ("Poszkodowany ma oparzoną dłoń.", "Chłodzić oparzenie letnią wodą przez kilkanaście minut"),
      ("Samochód po wypadku stoi na środku drogi poza obszarem zabudowanym, jest ciemno.", "Włączyć światła awaryjne, założyć kamizelkę i ustawić trójkąt"),
      ("Motocyklista leży nieprzytomny w kasku i oddycha.", "Nie zdejmować kasku, wezwać pomoc i kontrolować oddech"),
      ("Przy drodze stoi defibrylator AED, a ktoś nie oddycha.", "Prowadzić resuscytację i jak najszybciej użyć AED według jego poleceń")]


def first_aid(R, lv):
    sit, a = R.choice(FA)
    w = pick3(R, [x[1] for x in FA] + ["Podać poszkodowanemu alkohol na rozgrzewkę", "Odjechać, bo pomocy udzielą inni"], a)
    return item("Dojeżdżasz na miejsce wypadku. %s Co robisz?" % sit, a, w,
                "Najpierw bezpieczeństwo i wezwanie pomocy (112). Brak oddechu – resuscytacja 30:2. Oddech jest – pozycja boczna ustalona. Krwotok – bezpośredni ucisk.")


def cpr(R, lv):
    rate = R.choice(range(100, 121, 2))
    t = R.choice([1, 2, 3, 4, 5])
    k = R.randrange(2)
    if k == 0:
        n = rate * t
        a = "Około %d" % n
        w = ["Około %d" % x for x in sorted({n // 2, n * 2, n + 60, max(30, n - 60)}) if x != n]
        R.shuffle(w)
        return item("Uciskasz klatkę piersiową w tempie %d razy na minutę. Ile uciśnięć wykonasz w ciągu %d %s (bez przerw na oddechy)?"
                    % (rate, t, pl(t, "minuty", "minut", "minut")), a, w[:3], "%d × %d = %d uciśnięć." % (rate, t, n))
    c = R.choice(range(2, 13))
    a = "%d uciśnięć i %d oddechów" % (30 * c, 2 * c)
    w = ["%d uciśnięć i %d oddechów" % (x, y) for x, y in ((15 * c, 2 * c), (30 * c, c), (30 * c + 30, 2 * c + 2), (20 * c, 2 * c)) if (x, y) != (30 * c, 2 * c)]
    return item("Wykonujesz resuscytację dorosłego. Ile uciśnięć i oddechów ratowniczych zrobisz w %d pełnych cyklach?" % c, a, w[:3],
                "Jeden cykl to 30 uciśnięć i 2 oddechy: %d × 30 = %d, %d × 2 = %d." % (c, 30 * c, c, 2 * c))


VICT = [("osoba nieprzytomna, która nie oddycha", 1), ("osoba z silnym krwotokiem z uda", 2), ("osoba nieprzytomna, która oddycha", 3),
        ("osoba przytomna ze złamaną ręką", 4), ("osoba przytomna z otarciem kolana", 5), ("osoba w szoku, blada i spocona, ale przytomna", 4)]


def triage(R, lv):
    k = R.choice([2, 3])
    vs = R.sample(VICT, k)
    if len({x[1] for x in vs}) < k:
        return None
    best = min(vs, key=lambda x: x[1])
    a = cap(best[0])
    w = [cap(x[0]) for x in vs if x != best] + [cap(x[0]) for x in R.sample([v for v in VICT if v not in vs], 4 - k)]
    return item("Na miejscu wypadku są: %s. Kto najpilniej potrzebuje pomocy?" % "; ".join(x[0] for x in vs), a, w[:3],
                "Najpierw ratujesz życie: brak oddechu, potem silny krwotok, potem nieprzytomny oddychający, a na końcu lżejsze urazy.")


STEPS = ["zabezpieczyć miejsce zdarzenia", "sprawdzić przytomność poszkodowanego", "udrożnić drogi oddechowe i ocenić oddech",
         "wezwać pomoc pod numer 112", "rozpocząć uciskanie klatki piersiowej"]


def step_order(R, lv):
    i, j = sorted(R.sample(range(len(STEPS)), 2))
    a = cap(STEPS[i])
    w = [cap(STEPS[j])] + [cap(x) for x in R.sample([x for t, x in enumerate(STEPS) if t not in (i, j)], 2)]
    return item("Poszkodowany po wypadku leży i nie reaguje. Co robisz wcześniej: „%s” czy „%s”?" % (STEPS[i], STEPS[j]) if R.random() < 0.5 else
                "Poszkodowany po wypadku leży i nie reaguje. Co robisz wcześniej: „%s” czy „%s”?" % (STEPS[j], STEPS[i]), a, w,
                "Kolejność: %s." % ", ".join(STEPS))


EVENTS = [("dwa samochody mają wgniecione zderzaki, nikt nie jest ranny", "Kolizja"), ("rowerzysta ma złamaną nogę", "Wypadek"),
          ("samochód uderzył w słupek, kierowca jest cały", "Kolizja"), ("pieszy został potrącony i jest ranny", "Wypadek"),
          ("pasażer uderzył głową w szybę i stracił przytomność", "Wypadek"), ("dwa samochody otarły się lusterkami na parkingu", "Kolizja"),
          ("motocyklista przewrócił się i ma ranę głowy", "Wypadek"), ("samochód wjechał w płot, nikomu nic się nie stało", "Kolizja")]


def event(R, lv):
    sit, a = R.choice(EVENTS)
    w = [x for x in ["Kolizja", "Wypadek", "Ani kolizja, ani wypadek", "Przestępstwo drogowe w każdym przypadku"] if x != a]
    return item("Zdarzenie drogowe: %s. Jak je nazwiesz?" % sit, a, w, "Kolizja to zdarzenie tylko ze szkodami materialnymi. Wypadek – są ranni lub zabici.")


NUM = [("pali się samochód", "998 albo 112"), ("ktoś jest ranny i potrzebuje karetki", "999 albo 112"), ("chcesz zgłosić pijanego kierowcę", "997 albo 112"),
       ("jesteś za granicą w Unii Europejskiej i doszło do wypadku", "112")]


def number(R, lv):
    sit, a = R.choice(NUM)
    w = [x for x in ["998 albo 112", "999 albo 112", "997 albo 112", "112", "986"] if x != a]
    R.shuffle(w)
    return item("Widzisz, że %s. Pod jaki numer dzwonisz?" % sit, a, w[:3], "112 – numer alarmowy, 999 – pogotowie, 998 – straż pożarna, 997 – policja.")


# ================================================================ światła, pogoda, holowanie, technika
S_QA = [
    ("Jakie światła musisz mieć włączone podczas jazdy w dzień przy dobrej widoczności?", "Światła mijania albo światła do jazdy dziennej",
     ["Żadne", "Światła drogowe", "Światła przeciwmgłowe tylne"],
     "W Polsce przez całą dobę jedziesz z włączonymi światłami mijania albo światłami do jazdy dziennej."),
    ("Kiedy możesz włączyć tylne światło przeciwmgłowe?", "Gdy widoczność spada poniżej 50 m", ["Zawsze w nocy", "Gdy pada lekki deszcz", "W każdym tunelu"],
     "Tylne światło przeciwmgłowe włączasz przy widoczności mniejszej niż 50 m i wyłączasz, gdy widoczność się poprawi."),
    ("Kiedy musisz przełączyć światła drogowe na mijania?", "Gdy możesz oślepić innych kierowców lub pieszych",
     ["Tylko w obszarze zabudowanym", "Nigdy", "Tylko gdy pada śnieg"],
     "Światła drogowe przełączasz na mijania, gdy zbliża się pojazd z przeciwka, jedziesz blisko za innym pojazdem lub możesz oślepić pieszych."),
    ("Jaka jest najmniejsza dozwolona głębokość bieżnika opony samochodu osobowego?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"],
     "Bieżnik musi mieć co najmniej 1,6 mm, ale dla bezpieczeństwa lepiej wymienić opony wcześniej, zwłaszcza zimowe."),
    ("Czy w Polsce opony zimowe są obowiązkowe?", "Nie, ale trzeba dostosować pojazd i jazdę do warunków", ["Tak, od listopada do marca", "Tak, przez cały rok", "Tak, tylko w górach"],
     "W Polsce nie ma ogólnego obowiązku opon zimowych, ale kierowca musi jechać bezpiecznie w panujących warunkach. Przy znaku C-18 trzeba założyć łańcuchy."),
    ("Co robisz, gdy samochód zaczyna wpadać w poślizg na wodzie (aquaplaning)?", "Zdejmujesz nogę z gazu, trzymasz kierownicę prosto i nie hamujesz gwałtownie",
     ["Mocno hamujesz", "Gwałtownie skręcasz", "Przyspieszasz"],
     "Na warstwie wody opony tracą kontakt z jezdnią. Pomaga łagodne zwolnienie i spokojne trzymanie kierownicy."),
    ("Jak hamujesz awaryjnie w samochodzie z ABS?", "Mocno i zdecydowanie wciskasz hamulec do końca", ["Pulsacyjnie, kilka razy krótko", "Delikatnie", "Ręcznym hamulcem"],
     "ABS sam zapobiega blokowaniu kół. Kierowca mocno wciska pedał i omija przeszkodę."),
    ("Jaką długość może mieć lina holownicza?", "4–6 m", ["1–2 m", "10–12 m", "Dowolną"],
     "Przy holowaniu na lince odległość między pojazdami wynosi 4–6 m. Przy połączeniu sztywnym – do 3 m."),
    ("Jak oznaczasz pojazd holowany?", "Trójkątem ostrzegawczym z tyłu, po lewej stronie", ["Zieloną flagą na dachu", "Nie trzeba go oznaczać", "Włączonymi światłami drogowymi"],
     "Pojazd holowany oznacza się trójkątem ostrzegawczym umieszczonym z tyłu po lewej stronie."),
    ("Z jaką prędkością możesz holować w obszarze zabudowanym?", "Najwyżej 30 km/h", ["Najwyżej 50 km/h", "Najwyżej 60 km/h", "Najwyżej 10 km/h"],
     "Podczas holowania obowiązuje 30 km/h w obszarze zabudowanym i 60 km/h poza nim."),
    ("Jak jeździć ekonomicznie?", "Płynnie, na wyższych biegach i bez gwałtownego przyspieszania",
     ["Na niskich biegach z wysokimi obrotami", "Z często wciśniętym sprzęgłem", "Z bagażnikiem dachowym przez cały rok"],
     "Płynna jazda, wczesna zmiana biegów i właściwe ciśnienie w oponach zmniejszają zużycie paliwa i emisję spalin."),
    ("Co musisz zrobić zimą przed jazdą?", "Usunąć śnieg i lód z szyb, świateł, tablic rejestracyjnych i dachu",
     ["Wystarczy oczyścić kawałek przedniej szyby", "Nic, śnieg zsunie się podczas jazdy", "Włączyć tylko ogrzewanie"],
     "Pojazd musi zapewniać dobrą widoczność, a śnieg z dachu może zsunąć się na szybę albo spaść na inne pojazdy."),
]
S_TF = [
    "przez całą dobę jedziesz z włączonymi światłami [mijania lub do jazdy dziennej|drogowymi|przeciwmgłowymi tylnymi|awaryjnymi]",
    "tylne światło przeciwmgłowe włączasz przy widoczności poniżej [50|150|300|500] m",
    "najmniejsza dozwolona głębokość bieżnika to [1,6|0,5|3|8] mm",
    "lina holownicza może mieć [4–6|1–2|10–12|20] m",
    "połączenie sztywne przy holowaniu może mieć do [3|6|10|15] m",
    "w obszarze zabudowanym holujesz najwyżej [30|50|70|10] km/h",
    "poza obszarem zabudowanym holujesz najwyżej [60|90|30|120] km/h",
    "pojazd holowany oznacza się [trójkątem ostrzegawczym z tyłu po lewej|zieloną flagą|światłami drogowymi|klaksonem]",
    "przy znaku C-18 trzeba mieć założone [łańcuchy przeciwpoślizgowe|opony letnie|bagażnik dachowy|światła przeciwmgłowe]",
    "w samochodzie z ABS hamujesz awaryjnie, wciskając hamulec [mocno do końca|delikatnie|pulsacyjnie|tylko ręcznym]",
    ("w Polsce nie ma ogólnego obowiązku opon zimowych", "w Polsce opony zimowe są obowiązkowe przez cały rok"),
    ("śnieg z dachu samochodu trzeba usunąć przed jazdą", "śnieg z dachu wolno zostawić, bo sam spadnie"),
]
LIGHT_S = [("W dzień jest dobra widoczność.", "Światła mijania lub do jazdy dziennej"),
           ("Gęsta mgła, widać tylko na 40 m.", "Światła mijania, przednie przeciwmgłowe i tylne przeciwmgłowe"),
           ("Noc, droga poza miastem bez oświetlenia, nikt nie jedzie z przeciwka.", "Światła drogowe"),
           ("Noc, z przeciwka zbliża się samochód.", "Światła mijania"),
           ("Twój samochód zepsuł się i stoi na poboczu.", "Światła awaryjne"),
           ("Lekka mżawka, widać na 300 m.", "Światła mijania")]


def light_scene(R, lv):
    sit, a = R.choice(LIGHT_S)
    w = pick3(R, [x[1] for x in LIGHT_S] + ["Tylko światła pozycyjne", "Żadne światła"], a)
    return item("%s Jakich świateł używasz?" % sit, a, w,
                "Światła mijania – przez całą dobę. Drogowe – na nieoświetlonej drodze, gdy nikogo nie oślepiasz. Tylne przeciwmgłowe – przy widoczności poniżej 50 m.")


def tread(R, lv):
    d = R.choice([x / 10 for x in range(5, 81, 1) if x != 16])
    ok = d >= 1.6
    a = "Tak, bieżnik jest dozwolony" if ok else "Nie, bieżnik musi mieć co najmniej 1,6 mm"
    w = [x for x in ["Tak, bieżnik jest dozwolony", "Nie, bieżnik musi mieć co najmniej 1,6 mm", "Nie, bieżnik musi mieć co najmniej 8 mm",
                     "Tak, głębokość bieżnika nie ma znaczenia"] if x != a]
    return item("Bieżnik twojej opony ma %s mm. Czy możesz legalnie jechać na tej oponie?" % fmt(d, 1), a, w,
                "Najmniejsza dozwolona głębokość bieżnika to 1,6 mm. Przy płytkim bieżniku droga hamowania na mokrym jest dużo dłuższa.")


def tow(R, lv):
    inner = R.random() < 0.5
    lim = 30 if inner else 60
    v = R.choice([x for x in (20, 30, 40, 50, 60, 70, 80) if x != lim])
    ok = v <= lim
    wo = "w obszarze zabudowanym" if inner else "poza obszarem zabudowanym"
    a = "Tak, limit to %d km/h" % lim if ok else "Nie, możesz holować najwyżej %d km/h" % lim
    w = [x for x in ["Tak, limit to %d km/h" % lim, "Nie, możesz holować najwyżej %d km/h" % lim, "Tak, holowanie nie ma limitu prędkości",
                     "Nie, możesz holować najwyżej %d km/h" % (lim // 3)] if x != a]
    return item("Holujesz na lince zepsuty samochód kolegi %s. Czy możesz jechać %d km/h?" % (wo, v), a, w,
                "Podczas holowania wolno jechać najwyżej 30 km/h w obszarze zabudowanym i 60 km/h poza nim.")


def fuel(R, lv):
    km = R.choice(range(100, 1001, 50))
    l100 = R.choice([5, 6, 6.5, 7, 8, 9])
    lit = km * l100 / 100
    if lit != int(lit):
        return None
    lit = int(lit)
    a = "%d l" % lit
    w = ["%d l" % x for x in sorted({lit // 2, lit * 2, lit + 10, max(5, lit - 8), int(km / l100)}) if x != lit]
    R.shuffle(w)
    return item("Twój samochód spala średnio %s l na 100 km. Ile litrów paliwa zużyjesz na trasie %d km?" % (fmt(l100, 1), km), a, w[:3],
                "%d km ÷ 100 × %s l = %d l. Płynna jazda zmniejsza zużycie paliwa." % (km, fmt(l100, 1), lit))


def fog_light(R, lv):
    d = R.choice([x for x in range(20, 401, 10) if x != 50])
    ok = d < 50
    a = "Tak, bo widoczność jest mniejsza niż 50 m" if ok else "Nie, bo widoczność wynosi co najmniej 50 m"
    w = [x for x in ["Tak, bo widoczność jest mniejsza niż 50 m", "Nie, bo widoczność wynosi co najmniej 50 m", "Tak, tylne przeciwmgłowe można włączać zawsze",
                     "Nie, tylne przeciwmgłowe wolno włączać tylko w tunelu"] if x != a]
    return item("Jest mgła i widzisz drogę na około %d m. Czy możesz włączyć tylne światło przeciwmgłowe?" % d, a, w,
                "Tylne światło przeciwmgłowe można włączyć tylko przy widoczności poniżej 50 m, bo inaczej oślepia kierowców za tobą.")


def see_stop(R, lv):
    v = R.choice(range(30, 121, 10))
    d = R.choice(range(20, 151, 10))
    stop = round(v / 10 * 3 + (v / 10) ** 2 / 2)
    if abs(stop - d) < 5:
        return None
    ok = stop <= d
    a = "Tak, droga zatrzymania wynosi około %d m" % stop if ok else "Nie, droga zatrzymania wynosi około %d m" % stop
    w = [x for x in ["Tak, droga zatrzymania wynosi około %d m" % stop, "Nie, droga zatrzymania wynosi około %d m" % stop,
                     "Tak, bo widoczność nie ma znaczenia", "Nie, trzeba jechać najwyżej 10 km/h"] if x != a]
    return item("We mgle widzisz drogę na %d m. Jedziesz %d km/h. Czy zdążysz zatrzymać się przed przeszkodą, którą zobaczysz na granicy widoczności? "
                "(Reakcja: prędkość ÷ 10 × 3, hamowanie: (prędkość ÷ 10)² ÷ 2.)" % (d, v), a, w,
                "Droga zatrzymania: %d + %d = %d m. Prędkość trzeba dobrać tak, żeby zatrzymać się na odcinku, który widzisz." % (round(v / 10 * 3), round((v / 10) ** 2 / 2), stop))


def rope(R, lv):
    d = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 10])
    ok = 4 <= d <= 6
    a = "Tak, lina może mieć 4–6 m" if ok else "Nie, lina musi mieć 4–6 m"
    w = [x for x in ["Tak, lina może mieć 4–6 m", "Nie, lina musi mieć 4–6 m", "Tak, długość liny nie ma znaczenia", "Nie, lina musi mieć 10–12 m"] if x != a]
    return item("Chcesz holować samochód kolegi na lince o długości %d m. Czy to dozwolone?" % d, a, w,
                "Przy holowaniu na lince odległość między pojazdami wynosi 4–6 m, a przy połączeniu sztywnym najwyżej 3 m.")


UNITS = [
    U("prawo-jazdy-punkty-i-mandaty", 1, "Prawo jazdy, okres próbny, punkty karne i mandaty", "Prawo jazdy i punkty karne",
      "Testy na prawo jazdy kat. B: okres próbny i zielony liść, limit 24 i 20 punktów, kasowanie punktów, mandaty z taryfikatora, dokumenty i badanie techniczne. 1000 pytań.",
      "Limit 24 punkty, w 1. roku próbnym 20", "Okres próbny i 8 miesięcy z zielonym liściem, punkty karne i ich kasowanie, mandaty za telefon, pasy, pieszych i prędkość.",
      "Uprawnienia do kierowania, okres próbny, punkty karne i mandaty (ustawa o kierujących pojazdami i taryfikator)",
      ["Prawo jazdy kat. B zdobywasz od <b>18 lat</b>. Przez <b>2 lata</b> trwa okres próbny, a przez <b>8 miesięcy</b> oznaczasz auto zielonym liściem.",
       "Limit punktów to <b>24</b>, a w pierwszym roku okresu próbnego <b>20</b>. Punkty znikają <b>rok po zapłaceniu mandatu</b>.",
       "Najdroższe wykroczenia wobec pieszych kosztują <b>1500 zł i 15 punktów</b>. Telefon w ręku to <b>500 zł i 12 punktów</b>."],
      [("Masz prawo jazdy od 7 miesięcy i dostałeś 12 + 9 punktów. Czy przekraczasz limit?", ["12 + 9 = 21", "Limit w 1. roku okresu próbnego: 20"],
        "Tak, 21 punktów to więcej niż 20")],
      ["Myślenie, że punkty znikają na koniec roku kalendarzowego.", "Liczenie limitu 24 punktów w pierwszym roku po egzaminie.", "Rozmowa przez telefon trzymany w ręku w korku."],
      [("Kiedy znikną moje punkty karne?", "Po roku od dnia zapłacenia mandatu (albo uprawomocnienia się kary)."),
       ("Czy muszę wozić prawo jazdy?", "Nie. Policja sprawdza uprawnienia w bazie danych, ale trzeba mieć przy sobie dokument tożsamości.")],
      dict(qa=J_QA, tf=J_TF, topic="prawie jazdy i punktach karnych", w_roman=4, w_count=3),
      [(24, ctx(fine_q, GEN)), (20, ctx(points_sum, GEN)), (12, ctx(expire, GEN))]),
    U("alkohol-telefon-pasy-i-zmeczenie", 2, "Alkohol, telefon, pasy, foteliki i zmęczenie", "Alkohol i bezpieczeństwo",
      "Testy na prawo jazdy kat. B: stan po użyciu alkoholu i nietrzeźwość, promile i mg/dm³, przepadek pojazdu, telefon, pasy, foteliki dla dzieci i zmęczenie. 1000 pytań.",
      "0,2 ‰ – wykroczenie, ponad 0,5 ‰ – przestępstwo", "Stan po użyciu i nietrzeźwość, alkomat w mg/dm³, telefon i zestaw głośnomówiący, pasy, fotelik do 150 cm i przerwy w podróży.",
      "Alkohol i inne środki, korzystanie z telefonu, pasy bezpieczeństwa, przewożenie dzieci i zmęczenie kierowcy",
      ["<b>0,2–0,5 ‰</b> (0,1–0,25 mg/dm³) to stan po użyciu alkoholu – wykroczenie. <b>Ponad 0,5 ‰</b> to nietrzeźwość – przestępstwo.",
       "Telefon tylko przez <b>zestaw głośnomówiący</b>. Pasy zapinają <b>wszyscy</b>, a dziecko poniżej <b>150 cm</b> jedzie w foteliku lub na podstawce.",
       "Zmęczenie działa jak alkohol: przerwa mniej więcej <b>co 2 godziny</b>, a przy senności tylko odpoczynek."],
      [("Alkomat pokazał 0,3 mg/dm³. W jakim stanie jesteś?", ["0,3 mg/dm³ to więcej niż 0,25 mg/dm³"], "Stan nietrzeźwości (przestępstwo)")],
      ["Myślenie, że po nocy alkohol na pewno już zniknął.", "Fotelik tyłem przed czynną poduszką powietrzną.", "Walka z sennością kawą i głośną muzyką."],
      [("Ile alkoholu wolno mieć kierowcy?", "Poniżej 0,2 ‰ nie ma wykroczenia, ale najbezpieczniej prowadzić całkowicie trzeźwym."),
       ("Czy mogę rozmawiać przez słuchawkę?", "Tak, jeśli nie trzymasz telefonu w ręku. Nawet wtedy rozmowa odciąga uwagę od drogi.")],
      dict(qa=K_QA, tf=K_TF, topic="alkoholu i bezpieczeństwie", w_roman=3, w_count=2),
      [(14, ctx(slow_react, WX)), (24, ctx(bac_state, GEN)), (12, ctx(burn, GEN)), (14, ctx(child, GEN)), (14, ctx(situ, GEN))]),
    U("pierwsza-pomoc-i-wypadki", 3, "Pierwsza pomoc, wypadek i kolizja", "Pierwsza pomoc",
      "Testy na prawo jazdy kat. B: numery alarmowe, wypadek i kolizja, zabezpieczenie miejsca, resuscytacja 30:2, pozycja boczna ustalona, krwotok i kask motocyklisty. 1000 pytań.",
      "112, potem 30 uciśnięć i 2 oddechy", "Numery 112 i 999, różnica między wypadkiem a kolizją, zabezpieczenie miejsca, resuscytacja, pozycja boczna, krwotok, oparzenie i AED.",
      "Obowiązki uczestnika zdarzenia drogowego i pierwsza pomoc",
      ["Najpierw <b>bezpieczeństwo</b>: światła awaryjne, kamizelka, trójkąt. Potem oceniasz poszkodowanych i dzwonisz pod <b>112</b>.",
       "Brak oddechu: <b>30 uciśnięć i 2 oddechy</b>, 100–120 uciśnięć na minutę, głębokość 5–6 cm. Oddycha, ale jest nieprzytomny: <b>pozycja boczna ustalona</b>.",
       "<b>Kolizja</b> to tylko szkody, <b>wypadek</b> – są ranni lub zabici. Po wypadku zostajesz na miejscu i nie ruszasz śladów bez potrzeby."],
      [("Ile uciśnięć wykonasz w 2 minuty w tempie 110 na minutę?", ["110 × 2 = 220"], "Około 220")],
      ["Wbieganie na jezdnię do rannych bez zabezpieczenia miejsca.", "Zdejmowanie kasku motocykliście, który oddycha.", "Zbyt płytkie i zbyt wolne uciśnięcia."],
      [("Czy muszę udzielić pierwszej pomocy?", "Tak. Każdy uczestnik i świadek wypadku powinien udzielić pomocy i wezwać służby, nie narażając własnego życia."),
       ("Czy po kolizji muszę wzywać policję?", "Nie zawsze. Jeśli nikt nie jest ranny i kierowcy się zgadzają, można spisać oświadczenie.")],
      dict(qa=F_QA, tf=F_TF, topic="pierwszej pomocy", w_roman=3, w_count=2),
      [(18, ctx(triage, GEN)), (12, ctx(step_order, GEN)), (12, ctx(event, GEN)), (8, ctx(number, GEN)), (28, ctx(first_aid, GEN)), (18, cpr)]),
    U("swiatla-pogoda-holowanie-i-technika", 4, "Światła, jazda w złych warunkach, holowanie i stan techniczny", "Światła i warunki jazdy",
      "Testy na prawo jazdy kat. B: światła mijania i drogowe, przeciwmgłowe, opony i bieżnik 1,6 mm, aquaplaning, ABS, zima, holowanie i ekonomiczna jazda. 1000 pytań.",
      "Mijania przez całą dobę, przeciwmgłowe tylne poniżej 50 m", "Kiedy jakie światła, bieżnik 1,6 mm i zima, aquaplaning i hamowanie z ABS, holowanie 4–6 m i 30/60 km/h, ekojazda.",
      "Używanie świateł, jazda w trudnych warunkach, holowanie oraz stan techniczny i ekonomiczna jazda",
      ["Przez całą dobę jedziesz na <b>światłach mijania</b> lub do jazdy dziennej. <b>Tylne przeciwmgłowe</b> – tylko przy widoczności poniżej 50 m.",
       "Bieżnik musi mieć co najmniej <b>1,6 mm</b>. Przy <b>aquaplaningu</b> zdejmujesz nogę z gazu i nie hamujesz gwałtownie, z <b>ABS</b> hamujesz mocno do końca.",
       "Holujesz na lince <b>4–6 m</b>, z trójkątem z tyłu holowanego, najwyżej <b>30 km/h</b> w obszarze zabudowanym i <b>60 km/h</b> poza nim."],
      [("Holujesz poza obszarem zabudowanym. Możesz jechać 70 km/h?", ["Poza obszarem zabudowanym limit holowania to 60 km/h"], "Nie, najwyżej 60 km/h")],
      ["Jazda z tylnym światłem przeciwmgłowym w lekkim deszczu.", "Pulsacyjne hamowanie w samochodzie z ABS.", "Zostawianie śniegu na dachu samochodu."],
      [("Czy muszę mieć opony zimowe?", "W Polsce nie ma ogólnego obowiązku, ale musisz jechać bezpiecznie w warunkach zimowych, a przy znaku C-18 założyć łańcuchy."),
       ("Kiedy wolno włączyć światła drogowe?", "Na drodze nieoświetlonej, gdy nie oślepiasz innych kierowców ani pieszych.")],
      dict(qa=S_QA, tf=S_TF, topic="światłach i warunkach jazdy", w_roman=3, w_count=2),
      [(14, ctx(fog_light, GEN)), (16, ctx(see_stop, GEN)), (8, ctx(rope, GEN)), (20, ctx(light_scene, WX[:1] + GEN[1:])), (14, ctx(tread, GEN)), (14, ctx(tow, GEN)), (12, ctx(fuel, GEN))]),
]
