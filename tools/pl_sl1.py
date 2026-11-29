# -*- coding: utf-8 -*-
"""Polska / liceum, klasa 1（zakres podstawowy）: biologia, chemia, fizyka, geografia"""
from pl_sci import H, nq, num


def UNITS(grade):
    return L1()


# ------------------------------------------------------------ obliczenia
def c_izotopy(R):
    rows = [("chlor", "Cl", 17, [(35, 75), (37, 25)]), ("bor", "B", 5, [(10, 20), (11, 80)]), ("lit", "Li", 3, [(6, 8), (7, 92)]), ("miedź", "Cu", 29, [(63, 70), (65, 30)]),
            ("brom", "Br", 35, [(79, 50), (81, 50)]), ("gal", "Ga", 31, [(69, 60), (71, 40)]), ("srebro", "Ag", 47, [(107, 52), (109, 48)]), ("magnez", "Mg", 12, [(24, 80), (25, 10), (26, 10)])]
    name, sym, Z, iso = R.choice(rows)
    r = R.random()
    if r < 0.45:
        m = sum(a * p for a, p in iso) / 100.0
        return nq("Pierwiastek %s (%s) występuje w postaci izotopów: %s. Oblicz jego średnią masę atomową." % (name, sym, ", ".join("%d%s – %d%%" % (a, sym, p) for a, p in iso)), m,
                  [sum(a for a, _ in iso) / float(len(iso)), m + 1, iso[0][0], m - 0.5], "u",
                  "m = (%s) : 100 = <b>%s u</b>." % (" + ".join("%d · %d" % (a, p) for a, p in iso), num(m)))
    a = R.choice([x for x, _ in iso])
    if r < 0.75:
        return nq("Ile neutronów ma jądro izotopu %d%s (Z = %d)?" % (a, sym, Z), a - Z, [a, Z, a + Z], "", "Liczba neutronów = A − Z = %d − %d = <b>%d</b>." % (a, Z, a - Z))
    return nq("Ile nukleonów ma jądro izotopu %d%s?" % (a, sym), a, [a - Z, Z, a + Z], "", "Liczba nukleonów to liczba masowa A = <b>%d</b>." % a)


def c_kin(R):
    r = R.random()
    if r < 0.3:
        v0, v, t = R.choice([0, 2, 5, 10]), R.choice([10, 20, 25, 30, 40]), R.choice([2, 4, 5, 8, 10])
        if v <= v0:
            return None
        a = (v - v0) / float(t)
        return nq("Samochód zwiększył prędkość z %d m/s do %d m/s w ciągu %d s. Jakie było jego przyspieszenie?" % (v0, v, t), a, [(v + v0) / float(t), v * t, a * 2], "m/s²",
                  "a = Δv : Δt = (%d − %d) : %d = <b>%s m/s²</b>." % (v, v0, t, num(a)))
    if r < 0.55:
        a, t = R.choice([1, 2, 3, 4, 5, 0.5]), R.choice([2, 3, 4, 5, 6, 10])
        s = a * t * t / 2.0
        return nq("Ciało rusza z miejsca z przyspieszeniem %s m/s². Jaką drogę przebędzie w ciągu %d s?" % (num(a), t), s, [a * t, a * t * t, a * t / 2.0], "m",
                  "s = a · t² : 2 = %s · %d : 2 = <b>%s m</b>." % (num(a), t * t, num(s)))
    if r < 0.8:
        a, t = R.choice([1, 2, 3, 4, 5, 9.81]), R.choice([2, 3, 4, 5, 6])
        v = a * t
        return nq("Ciało rusza z miejsca z przyspieszeniem %s m/s². Jaką prędkość osiągnie po %d s?" % (num(a), t), v, [a * t * t / 2.0, a / t, v + a], "m/s",
                  "v = a · t = %s · %d = <b>%s m/s</b>." % (num(a), t, num(v)))
    h = R.choice([5, 20, 45, 80, 125, 180])
    t = (2 * h / 10.0) ** 0.5
    return nq("Kamień spada swobodnie z wysokości %d m. Po jakim czasie spadnie na ziemię? Przyjmij g = 10 m/s²." % h, t, [h / 10.0, t * 2, (h / 10.0) ** 0.5], "s",
              "h = g · t² : 2, t = √(2h : g) = √(%s) = <b>%s s</b>." % (num(2 * h / 10.0), num(t)))


def c_dyn(R):
    r = R.random()
    if r < 0.3:
        m, a = R.choice([2, 5, 10, 50, 80, 1000, 1200]), R.choice([0.5, 1, 2, 3, 4])
        return nq("Jaka siła wypadkowa nadaje ciału o masie %s kg przyspieszenie %s m/s²?" % (num(m), num(a)), m * a, [m / a, m + a, m * a * 10], "N", "F = m · a = <b>%s N</b>." % num(m * a))
    if r < 0.55:
        m, mu = R.choice([2, 5, 10, 20, 40, 50]), R.choice([0.1, 0.2, 0.25, 0.3, 0.5])
        T = mu * m * 10
        return nq("Skrzynia o masie %d kg leży na poziomej podłodze. Współczynnik tarcia wynosi %s. Jaka jest siła tarcia kinetycznego podczas przesuwania? Przyjmij g = 10 m/s²." % (m, num(mu)), T, [mu * m, m * 10, T * 2], "N",
                  "T = μ · m · g = %s · %d · 10 = <b>%s N</b>." % (num(mu), m, num(T)))
    if r < 0.8:
        m, v = R.choice([0.2, 0.5, 2, 5, 60, 1000]), R.choice([2, 4, 5, 10, 20, 30])
        return nq("Oblicz pęd ciała o masie %s kg poruszającego się z prędkością %d m/s." % (num(m), v), m * v, [m * v * v / 2.0, m / v, m + v], "kg · m/s", "p = m · v = <b>%s kg · m/s</b>." % num(m * v))
    F, m = R.choice([10, 20, 40, 60, 100, 300]), R.choice([2, 4, 5, 10, 20])
    Fop = R.choice([0, F // 4, F // 2])
    a = (F - Fop) / float(m)
    return nq("Na wózek o masie %d kg działa siła ciągu %d N i siła oporu %d N. Jakie przyspieszenie ma wózek?" % (m, F, Fop), a, [(F + Fop) / float(m), F / float(m) if Fop else F * m, a * m], "m/s²",
              "Siła wypadkowa: %d − %d = %d N, a = F : m = <b>%s m/s²</b>." % (F, Fop, F - Fop, num(a)))


def c_mapa(R):
    r = R.random()
    if r < 0.4:
        sk = R.choice([10000, 25000, 50000, 100000, 200000, 500000, 1000000])
        cm = R.choice([2, 3, 4, 5, 6, 8, 12, 15])
        km = cm * sk / 100000.0
        return nq("Na mapie w skali 1 : %s odległość między miastami wynosi %d cm. Jaka jest odległość w terenie?" % (num(sk), cm), km, [km * 10, km / 10, cm * sk / 1000.0], "km",
                  "1 cm na mapie to %s km w terenie, więc %d · %s = <b>%s km</b>." % (num(sk / 100000.0), cm, num(sk / 100000.0), num(km)))
    if r < 0.7:
        a, b = R.choice([0, 15, 30, 45, 60, 75, 90, 120, 135, 150]), R.choice([0, 15, 30, 45, 60, 75, 90, 105, 120])
        if a == b:
            return None
        h = abs(a - b) / 15.0
        return nq("Ile godzin wynosi różnica czasu słonecznego między miejscowościami o długości geograficznej %d°E i %d°E?" % (a, b), h, [abs(a - b) / 10.0, abs(a - b), h + 1], "h",
                  "1 h to 15° długości geograficznej: %d° : 15° = <b>%s h</b>." % (abs(a - b), num(h)))
    phi = R.choice([0, 10, 20, 23.5, 30, 40, 50, 54, 60, 66.5])
    return nq("Jaka jest wysokość Słońca w południe w dniu równonocy na szerokości geograficznej %s°N?" % num(phi), 90 - phi, [phi, 90 + phi if 90 + phi <= 180 else 45, 90 - phi / 2.0], "°",
              "W dniu równonocy h = 90° − φ = 90° − %s° = <b>%s°</b>." % (num(phi), num(90 - phi)))


# ------------------------------------------------------------ liceum, klasa 1
def L1():
    return [
        H("BI", "chemiczne-podstawy-zycia", "Chemiczne podstawy życia", "Chemiczne podstawy życia",
          "Pierwiastki biogenne, znaczenie wody, budowa i funkcje węglowodanów, lipidów, białek i kwasów nukleinowych, wykrywanie związków organicznych w materiale biologicznym.",
          "pierwiastki biogenne, woda, cukry, tłuszcze, białka i kwasy nukleinowe",
          "Organizmy zbudowane są głównie z C, H, O, N", "Białka zbudowane są z aminokwasów połączonych wiązaniami peptydowymi.",
          ["Najwięcej w organizmach jest węgla, wodoru, tlenu i azotu – to makroelementy. Mikroelementy, np. żelazo i jod, są potrzebne w małych ilościach.",
           "Woda jest rozpuszczalnikiem, środowiskiem reakcji i chroni przed nagłymi zmianami temperatury.",
           "Węglowodany i tłuszcze dają energię, białka budują ciało i pełnią funkcje enzymów, a kwasy nukleinowe (DNA i RNA) przechowują informację genetyczną."],
          [("Z czego zbudowana jest skrobia?", ["To wielocukier zapasowy roślin."], "z cząsteczek glukozy"), ("Jak wykryć skrobię?", ["Płyn Lugola zmienia barwę."], "płyn Lugola barwi ją na granatowo")],
          [("Glukoza to wielocukier", "Glukoza to cukier prosty (monosacharyd)"), ("Celuloza jest materiałem zapasowym", "Celuloza buduje ściany komórek roślin; zapasowa jest skrobia")],
          [("Dlaczego woda jest dobrym rozpuszczalnikiem?", "Jej cząsteczki są polarne, więc otaczają jony i cząsteczki polarne, rozpuszczając je."),
           ("Czym różni się DNA od RNA?", "DNA ma deoksyrybozę i tyminę, zwykle dwie nici. RNA ma rybozę i uracyl, zwykle jedną nić.")],
          [("Związki i ich funkcje", [("glukoza", "główne źródło energii w komórce"), ("skrobia", "materiał zapasowy roślin"), ("glikogen", "materiał zapasowy zwierząt i grzybów"),
                                     ("celuloza", "budulec ściany komórkowej roślin"), ("chityna", "budulec szkieletu stawonogów i ściany komórek grzybów"), ("fosfolipidy", "budulec błon komórkowych"),
                                     ("hemoglobina", "transport tlenu we krwi"), ("kolagen", "budulec ścięgien i skóry"), ("DNA", "przechowywanie informacji genetycznej"), ("ATP", "przenośnik energii w komórce")],
            "Jaką funkcję pełni {k}?", "Który związek to {v}?"),
           ("Pierwiastki i ich rola", [("żelazo", "składnik hemoglobiny"), ("jod", "składnik hormonów tarczycy"), ("magnez", "składnik chlorofilu"), ("wapń", "budowa kości i zębów"),
                                       ("fosfor", "składnik ATP i kwasów nukleinowych"), ("fluor", "składnik szkliwa zębów"), ("potas", "przewodzenie impulsów nerwowych"), ("siarka", "składnik niektórych aminokwasów")],
            "Jaką rolę pełni {k} w organizmie?", "Który pierwiastek to {v}?"),
           ("Grupy związków", {"węglowodany": ["glukoza", "fruktoza", "sacharoza", "laktoza", "skrobia", "celuloza", "glikogen"],
                               "lipidy": ["tłuszcze właściwe", "fosfolipidy", "cholesterol", "woski", "steroidy"],
                               "białka": ["enzymy", "hemoglobina", "kolagen", "keratyna", "przeciwciała", "insulina"]})],
          ["Białka są zbudowane z aminokwasów.", "Skrobia jest materiałem zapasowym roślin.", "Glikogen jest magazynowany w wątrobie i mięśniach.", "Żelazo jest składnikiem hemoglobiny.",
           "Woda jest dobrym rozpuszczalnikiem związków polarnych.", "DNA zawiera deoksyrybozę.", "Fosfolipidy budują błony komórkowe.", "Płyn Lugola wykrywa skrobię."],
          [("Glukoza jest wielocukrem.", "Glukoza to cukier prosty."), ("Celuloza jest materiałem zapasowym zwierząt.", "Celuloza buduje ściany komórek roślin."),
           ("RNA zawiera tyminę.", "RNA zawiera uracyl zamiast tyminy."), ("Jod jest składnikiem chlorofilu.", "Składnikiem chlorofilu jest magnez."),
           ("Tłuszcze są zbudowane z aminokwasów.", "Z aminokwasów zbudowane są białka."), ("Enzymy to cukry.", "Enzymy to najczęściej białka."),
           ("Woda szybko zmienia temperaturę.", "Woda ma duże ciepło właściwe i wolno się nagrzewa."), ("Kolagen to wielocukier.", "Kolagen to białko.")],
          "związkach budujących organizmy", "living-things-and-ecosystems"),
        H("BI", "budowa-komorki", "Budowa i funkcje komórki", "Budowa komórki",
          "Komórka prokariotyczna i eukariotyczna, budowa i funkcje organelli, różnice między komórką roślinną, zwierzęcą, grzybową i bakteryjną, błona komórkowa i transport substancji, podziały komórki.",
          "organelle, komórki roślinne, zwierzęce i bakteryjne, błona i transport",
          "Komórka to podstawowa jednostka życia", "Komórka eukariotyczna ma jądro, prokariotyczna – nie.",
          ["Komórka prokariotyczna (bakterie) nie ma jądra – DNA leży w cytoplazmie. Komórka eukariotyczna (rośliny, zwierzęta, grzyby) ma jądro i organelle otoczone błonami.",
           "Mitochondria wytwarzają energię w procesie oddychania, chloroplasty przeprowadzają fotosyntezę, rybosomy wytwarzają białka.",
           "Błona komórkowa jest półprzepuszczalna: woda przechodzi przez nią w osmozie, a inne substancje w dyfuzji lub transporcie aktywnym."],
          [("Która komórka ma ścianę z celulozy?", ["Tę ścianę mają rośliny."], "komórka roślinna"), ("Co się stanie z krwinką w wodzie destylowanej?", ["Woda wnika do komórki (osmoza)."], "pęcznieje i pęka")],
          [("Bakterie mają jądro komórkowe", "Bakterie to prokarionty – nie mają jądra"), ("Komórki zwierzęce mają chloroplasty", "Chloroplasty mają tylko komórki roślin i niektórych protistów")],
          [("Dlaczego mitochondria nazywa się centrami energetycznymi?", "Zachodzi w nich oddychanie komórkowe, w którym powstaje ATP – nośnik energii."),
           ("Co to jest osmoza?", "To przenikanie wody przez błonę półprzepuszczalną z roztworu o mniejszym stężeniu do roztworu o większym stężeniu.")],
          [("Organelle i ich funkcje", [("jądro komórkowe", "przechowuje DNA i kieruje pracą komórki"), ("mitochondrium", "oddychanie komórkowe i wytwarzanie ATP"), ("chloroplast", "fotosynteza"),
                                       ("rybosom", "synteza białek"), ("siateczka śródplazmatyczna", "transport i synteza substancji w komórce"), ("aparat Golgiego", "modyfikacja i wydzielanie substancji"),
                                       ("wakuola", "magazynowanie wody i substancji, utrzymanie turgoru"), ("lizosom", "trawienie wewnątrzkomórkowe"), ("błona komórkowa", "kontrola wymiany substancji z otoczeniem"),
                                       ("ściana komórkowa", "ochrona i nadawanie kształtu komórce roślin")], "Jaką funkcję pełni {k}?", "Który element komórki odpowiada za: {v}?"),
           ("Transport przez błonę", [("dyfuzja prosta", "ruch cząsteczek zgodnie z gradientem stężeń bez nakładu energii"), ("osmoza", "przenikanie wody przez błonę półprzepuszczalną"),
                                      ("transport aktywny", "przenoszenie substancji wbrew gradientowi z nakładem ATP"), ("endocytoza", "pobieranie dużych cząstek przez wpuklenie błony"),
                                      ("egzocytoza", "wydzielanie substancji przez zlanie pęcherzyka z błoną"), ("dyfuzja ułatwiona", "przejście substancji przez białka kanałowe bez nakładu energii"),
                                      ("plazmoliza", "odstawanie protoplastu od ściany w roztworze hipertonicznym"), ("turgor", "napięcie ściany komórki roślinnej wypełnionej wodą")],
            "Na czym polega {k}?", "Jak nazywa się zjawisko: {v}?"),
           ("Typy komórek", {"cecha komórki roślinnej": ["chloroplasty", "ściana z celulozy", "skrobia jako materiał zapasowy", "plastydy"],
                             "cecha komórki bakteryjnej": ["brak jądra komórkowego", "nukleoid", "plazmidy", "ściana z mureiny"],
                             "cecha komórki grzybowej": ["ściana z chityny", "glikogen jako materiał zapasowy", "strzępki tworzące grzybnię"]})],
          ["Bakterie nie mają jądra komórkowego.", "W mitochondriach zachodzi oddychanie komórkowe.", "Rybosomy wytwarzają białka.", "Komórki roślin mają ścianę z celulozy.",
           "Osmoza to przenikanie wody przez błonę.", "Transport aktywny wymaga energii z ATP.", "Lizosomy trawią substancje wewnątrz komórki.", "Chloroplasty zawierają chlorofil."],
          [("Komórki zwierzęce mają ścianę komórkową.", "Komórki zwierzęce nie mają ściany komórkowej."), ("Fotosynteza zachodzi w mitochondriach.", "Fotosynteza zachodzi w chloroplastach."),
           ("Bakterie mają jądro z błoną.", "Bakterie nie mają jądra; ich DNA tworzy nukleoid."), ("Dyfuzja prosta wymaga ATP.", "Dyfuzja prosta nie wymaga energii."),
           ("Rybosomy trawią białka.", "Rybosomy wytwarzają białka."), ("W roztworze hipertonicznym komórka pęcznieje.", "W roztworze hipertonicznym komórka traci wodę."),
           ("Ściana komórek grzybów jest z celulozy.", "Ściana komórek grzybów jest z chityny."), ("Wakuola wytwarza białka.", "Wakuola magazynuje wodę i substancje.")],
          "budowie komórki", "living-things-and-ecosystems"),
        H("CH", "budowa-atomu-i-uklad-okresowy", "Budowa atomu i układ okresowy", "Budowa atomu i układ okresowy",
          "Budowa atomu, liczba atomowa i masowa, izotopy i średnia masa atomowa, konfiguracja elektronowa, położenie pierwiastka w układzie okresowym, zmiany właściwości w grupach i okresach.",
          "protony, neutrony, elektrony, izotopy, konfiguracja i układ okresowy",
          "Z – protony, A – protony + neutrony", "Numer grupy i okresu wynika z konfiguracji elektronów.",
          ["Atom ma jądro z protonami i neutronami (nukleonami) oraz elektrony wokół jądra. Liczba atomowa Z to liczba protonów, liczba masowa A – liczba nukleonów.",
           "Izotopy to atomy tego samego pierwiastka o różnej liczbie neutronów. Średnia masa atomowa uwzględnia procentową zawartość izotopów.",
           "Numer okresu to liczba powłok elektronowych, a w grupach 1–2 i 13–18 liczba elektronów walencyjnych wynika z numeru grupy. W grupie elektroujemność maleje w dół, w okresie rośnie w prawo."],
          [("Ile neutronów ma ³⁵Cl (Z = 17)?", ["35 − 17"], "18"), ("Położenie sodu (2, 8, 1)", ["3 powłoki, 1 elektron walencyjny"], "okres 3, grupa 1")],
          [("Liczba masowa to liczba neutronów", "Liczba masowa to suma protonów i neutronów"), ("Izotopy mają różną liczbę protonów", "Izotopy różnią się liczbą neutronów")],
          [("Dlaczego masa atomowa chloru to 35,5 u?", "To średnia z izotopów ³⁵Cl (ok. 75%) i ³⁷Cl (ok. 25%)."),
           ("Co to są elektrony walencyjne?", "Elektrony z ostatniej powłoki. Biorą udział w tworzeniu wiązań chemicznych.")],
          [("Pierwiastki i położenie", [("sód", "okres 3, grupa 1"), ("magnez", "okres 3, grupa 2"), ("glin", "okres 3, grupa 13"), ("węgiel", "okres 2, grupa 14"), ("azot", "okres 2, grupa 15"),
                                        ("tlen", "okres 2, grupa 16"), ("chlor", "okres 3, grupa 17"), ("neon", "okres 2, grupa 18"), ("potas", "okres 4, grupa 1"), ("wapń", "okres 4, grupa 2"), ("lit", "okres 2, grupa 1"), ("siarka", "okres 3, grupa 16")],
            "Gdzie w układzie okresowym leży {k}?", "Który pierwiastek leży w miejscu: {v}?"),
           ("Pojęcia", [("liczba atomowa", "liczba protonów w jądrze"), ("liczba masowa", "suma protonów i neutronów"), ("izotopy", "atomy pierwiastka o różnej liczbie neutronów"),
                        ("elektrony walencyjne", "elektrony ostatniej powłoki"), ("nukleony", "protony i neutrony"), ("elektroujemność", "zdolność atomu do przyciągania elektronów w wiązaniu"),
                        ("okres", "poziomy rząd układu okresowego"), ("grupa", "pionowa kolumna układu okresowego"), ("kation", "jon dodatni"), ("anion", "jon ujemny")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Grupy pierwiastków", {"metale alkaliczne": ["lit", "sód", "potas", "rubid", "cez"], "fluorowce": ["fluor", "chlor", "brom", "jod"],
                                   "gazy szlachetne": ["hel", "neon", "argon", "krypton", "ksenon"], "metale ziem alkalicznych": ["beryl", "magnez", "wapń", "stront", "bar"]})],
          ["Liczba atomowa to liczba protonów.", "Izotopy różnią się liczbą neutronów.", "Numer okresu to liczba powłok elektronowych.", "Gazy szlachetne leżą w grupie 18.",
           "Fluor ma największą elektroujemność.", "Atom obojętny ma tyle elektronów, ile protonów.", "Sód leży w grupie 1.", "Kation to jon dodatni."],
          [("Liczba masowa to liczba elektronów.", "Liczba masowa to liczba nukleonów."), ("Izotopy mają różną liczbę protonów.", "Izotopy mają tę samą liczbę protonów."),
           ("Elektroujemność rośnie w dół grupy.", "Elektroujemność maleje w dół grupy."), ("Neon jest metalem alkalicznym.", "Neon jest gazem szlachetnym."),
           ("Anion to jon dodatni.", "Anion to jon ujemny."), ("Chlor leży w grupie 1.", "Chlor leży w grupie 17."),
           ("Neutron ma ładunek ujemny.", "Neutron nie ma ładunku."), ("Elektrony są w jądrze atomu.", "Elektrony są wokół jądra.")],
          "budowie atomu", "matter", calc=c_izotopy),
        H("CH", "wiazania-chemiczne", "Wiązania chemiczne", "Wiązania chemiczne",
          "Wiązanie jonowe, kowalencyjne niespolaryzowane i spolaryzowane, metaliczne; elektroujemność a rodzaj wiązania; właściwości substancji jonowych i kowalencyjnych; oddziaływania międzycząsteczkowe.",
          "wiązania jonowe, kowalencyjne i metaliczne, właściwości substancji",
          "Duża różnica elektroujemności – wiązanie jonowe", "Wiązanie kowalencyjne to wspólna para elektronów.",
          ["Wiązanie kowalencyjne powstaje przez uwspólnienie par elektronów. Gdy atomy są takie same (np. Cl₂), wiązanie jest niespolaryzowane; gdy różne (np. HCl) – spolaryzowane.",
           "Wiązanie jonowe powstaje, gdy metal oddaje elektrony niemetalowi i powstają kationy i aniony, np. Na⁺ i Cl⁻. Zwykle różnica elektroujemności przekracza 1,7.",
           "Związki jonowe mają wysokie temperatury topnienia, a w stanie stopionym i w roztworze przewodzą prąd. Metale mają wiązanie metaliczne – „chmurę” swobodnych elektronów."],
          [("Rodzaj wiązania w NaCl", ["metal i niemetal, duża różnica elektroujemności"], "jonowe"), ("Rodzaj wiązania w O₂", ["dwa jednakowe atomy"], "kowalencyjne niespolaryzowane")],
          [("W HCl jest wiązanie jonowe", "W HCl jest wiązanie kowalencyjne spolaryzowane"), ("Kryształ NaCl przewodzi prąd", "Przewodzi dopiero po stopieniu lub rozpuszczeniu w wodzie")],
          [("Dlaczego metale przewodzą prąd?", "W wiązaniu metalicznym elektrony mogą swobodnie się poruszać."),
           ("Co to są wiązania wodorowe?", "Oddziaływania między cząsteczkami, np. wody. Dzięki nim woda ma wysoką temperaturę wrzenia.")],
          [("Substancje i wiązania", [("NaCl", "jonowe"), ("KBr", "jonowe"), ("MgO", "jonowe"), ("CaCl₂", "jonowe"), ("H₂", "kowalencyjne niespolaryzowane"), ("Cl₂", "kowalencyjne niespolaryzowane"),
                                      ("N₂", "kowalencyjne niespolaryzowane"), ("O₂", "kowalencyjne niespolaryzowane"), ("HCl", "kowalencyjne spolaryzowane"), ("H₂O", "kowalencyjne spolaryzowane"),
                                      ("NH₃", "kowalencyjne spolaryzowane"), ("CO₂", "kowalencyjne spolaryzowane"), ("Fe", "metaliczne"), ("Cu", "metaliczne"), ("Al", "metaliczne")],
            "Jakie wiązanie występuje w substancji {k}?", "Która substancja ma wiązanie: {v}?", (), False),
           ("Właściwości substancji", [("chlorek sodu", "wysoka temperatura topnienia, przewodzi prąd po stopieniu"), ("miedź", "przewodzi prąd w stanie stałym, jest kowalna"),
                                       ("diament", "bardzo twardy, nie przewodzi prądu"), ("grafit", "miękki, przewodzi prąd"), ("woda", "wysoka temperatura wrzenia dzięki wiązaniom wodorowym"),
                                       ("tlen", "gaz w temperaturze pokojowej, cząsteczki niepolarne"), ("cukier", "rozpuszcza się w wodzie, roztwór nie przewodzi prądu"), ("rtęć", "metal ciekły w temperaturze pokojowej")],
            "Jakie właściwości ma {k}?", "Która substancja: {v}?"),
           ("Rodzaje cząstek", {"składają się z jonów": ["NaCl", "KCl", "MgO", "CaF₂", "Na₂O", "LiF"], "składają się z cząsteczek": ["H₂O", "CO₂", "NH₃", "CH₄", "O₂", "HCl"]})],
          ["W NaCl występuje wiązanie jonowe.", "W cząsteczce Cl₂ wiązanie jest niespolaryzowane.", "W HCl wiązanie jest spolaryzowane.", "Metale mają wiązanie metaliczne.",
           "Stopiony NaCl przewodzi prąd.", "Wiązanie kowalencyjne to wspólna para elektronów.", "Grafit przewodzi prąd.", "Wiązania wodorowe podnoszą temperaturę wrzenia wody."],
          [("W HCl jest wiązanie jonowe.", "W HCl jest wiązanie kowalencyjne spolaryzowane."), ("Stały NaCl dobrze przewodzi prąd.", "Przewodzi dopiero po stopieniu lub rozpuszczeniu."),
           ("W O₂ wiązanie jest spolaryzowane.", "Dwa jednakowe atomy tworzą wiązanie niespolaryzowane."), ("Diament przewodzi prąd.", "Diament nie przewodzi prądu."),
           ("Wiązanie jonowe tworzą dwa niemetale.", "Wiązanie jonowe tworzy zwykle metal z niemetalem."), ("Związki jonowe topią się w niskiej temperaturze.", "Związki jonowe mają wysoką temperaturę topnienia."),
           ("Woda składa się z jonów.", "Woda składa się z cząsteczek."), ("Elektrony w metalu są nieruchome.", "W metalu elektrony swobodnie się poruszają.")],
          "wiązaniach chemicznych", "matter"),
        H("FI", "kinematyka", "Kinematyka: ruch jednostajny i jednostajnie przyspieszony", "Kinematyka",
          "Opis ruchu: tor, droga, przemieszczenie, prędkość średnia i chwilowa, ruch jednostajny prostoliniowy, ruch jednostajnie przyspieszony i opóźniony, spadek swobodny, wykresy zależności drogi i prędkości od czasu.",
          "prędkość, przyspieszenie, droga w ruchu przyspieszonym, spadek swobodny",
          "a = Δv : Δt", "W ruchu przyspieszonym z miejsca s = at² : 2.",
          ["W ruchu jednostajnym prostoliniowym prędkość jest stała, a droga rośnie proporcjonalnie do czasu: s = v · t.",
           "W ruchu jednostajnie przyspieszonym prędkość rośnie o tyle samo w każdej sekundzie. Przyspieszenie a = Δv : Δt. Gdy ciało rusza z miejsca: v = a · t, s = a · t² : 2.",
           "Spadek swobodny to ruch jednostajnie przyspieszony z przyspieszeniem g ≈ 9,81 m/s² (w zadaniach często 10 m/s²)."],
          [("Rusza z miejsca, a = 2 m/s², t = 5 s", ["v = 2 · 5", "s = 2 · 25 : 2"], "v = 10 m/s, s = 25 m"), ("Z 0 do 20 m/s w 4 s", ["a = 20 : 4"], "5 m/s²")],
          [("W ruchu przyspieszonym s = a · t", "Tak liczymy prędkość. Droga z miejsca to s = a · t² : 2"), ("Cięższe ciała spadają szybciej", "Bez oporu powietrza wszystkie spadają z tym samym przyspieszeniem g")],
          [("Czym różni się droga od przemieszczenia?", "Droga to długość toru. Przemieszczenie to wektor od początku do końca ruchu."),
           ("Co pokazuje pole pod wykresem v(t)?", "Drogę przebytą przez ciało.")],
          [("Wielkości i jednostki", [("prędkość", "m/s"), ("przyspieszenie", "m/s²"), ("droga", "m"), ("czas", "s"), ("siła", "N"), ("masa", "kg"), ("częstotliwość", "Hz"), ("pęd", "kg · m/s"),
                                       ("praca", "J"), ("moc", "W"), ("ciśnienie", "Pa"), ("gęstość", "kg/m³"), ("napięcie elektryczne", "V"), ("natężenie prądu", "A")],
            "W jakich jednostkach mierzy się {k}?", "Jaka wielkość ma jednostkę {v}?", (), False),
           ("Rodzaje ruchu", [("ruch jednostajny prostoliniowy", "stała prędkość, tor jest linią prostą"), ("ruch jednostajnie przyspieszony", "prędkość rośnie o tyle samo w równych odstępach czasu"),
                              ("ruch jednostajnie opóźniony", "prędkość maleje o tyle samo w równych odstępach czasu"), ("spadek swobodny", "ruch w dół z przyspieszeniem g bez prędkości początkowej"),
                              ("ruch jednostajny po okręgu", "stała wartość prędkości, zmienny kierunek"), ("rzut pionowy w górę", "ruch opóźniony do zatrzymania, potem spadek")],
            "Czym charakteryzuje się {k}?", "Jaki to ruch: {v}?"),
           ("Wykresy ruchu", {"ruch jednostajny": ["wykres v(t) to pozioma linia", "wykres s(t) to prosta nachylona", "przyspieszenie równe zero", "w równych odstępach czasu ciało przebywa równe drogi"],
                              "ruch jednostajnie przyspieszony": ["wykres v(t) to prosta rosnąca", "wykres s(t) to część paraboli", "w kolejnych sekundach drogi są coraz dłuższe", "prędkość rośnie o stałą wartość"],
                              "ruch jednostajnie opóźniony": ["wykres v(t) to prosta malejąca", "prędkość maleje o stałą wartość", "przyspieszenie skierowane przeciwnie do prędkości"]})],
          ["W ruchu jednostajnym prędkość jest stała.", "Przyspieszenie mierzymy w m/s².", "Pole pod wykresem v(t) to droga.", "W spadku swobodnym a = g.",
           "W ruchu przyspieszonym z miejsca v = a · t.", "Bez oporu powietrza wszystkie ciała spadają jednakowo.", "Prędkość średnia to droga przez czas.", "W ruchu opóźnionym prędkość maleje."],
          [("W ruchu jednostajnym przyspieszenie jest stałe i dodatnie.", "W ruchu jednostajnym przyspieszenie jest równe zero."), ("Cięższe ciała spadają szybciej.", "Bez oporu powietrza wszystkie spadają z tym samym przyspieszeniem."),
           ("Przyspieszenie mierzymy w m/s.", "Przyspieszenie mierzymy w m/s²."), ("Wykres v(t) w ruchu jednostajnym jest rosnący.", "W ruchu jednostajnym wykres v(t) to pozioma linia."),
           ("Droga z miejsca to s = a · t.", "Droga z miejsca to s = a · t² : 2."), ("Droga i przemieszczenie zawsze są równe.", "Są równe tylko w ruchu prostoliniowym w jedną stronę."),
           ("W ruchu po okręgu prędkość się nie zmienia.", "Zmienia się kierunek prędkości."), ("g na Ziemi wynosi około 1 m/s².", "g wynosi około 9,81 m/s².")],
          "ruchu ciał", "forces-and-motion", calc=c_kin),
        H("FI", "dynamika-i-zasady-newtona", "Dynamika: zasady dynamiki Newtona", "Zasady dynamiki",
          "Trzy zasady dynamiki Newtona, siła wypadkowa, masa i bezwładność, siła tarcia, siły oporu ruchu, pęd i zasada zachowania pędu.",
          "zasady Newtona, siła wypadkowa, tarcie i pęd",
          "F = m · a", "Każdej akcji towarzyszy reakcja równa co do wartości.",
          ["I zasada: gdy siły się równoważą, ciało spoczywa lub porusza się ruchem jednostajnym prostoliniowym (bezwładność).",
           "II zasada: siła wypadkowa nadaje ciału przyspieszenie a = F : m. Im większa masa, tym mniejsze przyspieszenie.",
           "III zasada: gdy ciało A działa na B, to B działa na A siłą o tej samej wartości i przeciwnym zwrocie. Siła tarcia T = μ · m · g przeciwdziała ruchowi.",
           "Pęd p = m · v. W układzie izolowanym całkowity pęd się nie zmienia."],
          [("m = 1000 kg, a = 2 m/s²", ["F = 1000 · 2"], "2000 N"), ("Odrzut karabinu", ["pęd pocisku = pęd karabinu"], "zasada zachowania pędu")],
          [("Siła akcji i reakcji się równoważą", "Działają na różne ciała, więc się nie równoważą"), ("Bez siły ciało się zatrzymuje", "Bez sił wypadkowych ciało porusza się jednostajnie albo spoczywa")],
          [("Dlaczego w autobusie przy hamowaniu lecimy do przodu?", "Z bezwładności – nasze ciało dąży do zachowania ruchu."),
           ("Jak działa silnik rakiety?", "Wyrzuca gazy do tyłu, a gazy pchają rakietę do przodu (III zasada i zasada zachowania pędu).")],
          [("Zjawiska i zasady", [("pasażer pochyla się do przodu przy hamowaniu", "I zasada dynamiki"), ("ten sam silnik szybciej rozpędza lżejszy samochód", "II zasada dynamiki"),
                                  ("wiosłem odpychamy wodę, a łódka płynie do przodu", "III zasada dynamiki"), ("na lodzie łatwo się poślizgnąć", "mała siła tarcia"),
                                  ("spadochron spowalnia skoczka", "siła oporu powietrza"), ("skoczek odbija się od trampoliny", "III zasada dynamiki"), ("pasy bezpieczeństwa chronią przy zderzeniu", "I zasada dynamiki"),
                                  ("pchając ścianę, czujemy, że ściana pcha nas", "III zasada dynamiki"), ("ta sama siła nadaje piłce tenisowej większe przyspieszenie niż kuli do kręgli", "II zasada dynamiki"),
                                  ("szybko wyciągnięty obrus zostawia naczynia na stole", "I zasada dynamiki"),
                                  ("łyżwiarz odpycha się od bandy i odjeżdża do tyłu", "III zasada dynamiki"), ("pusty wózek w sklepie łatwiej rozpędzić niż pełny", "II zasada dynamiki"),
                                  ("buty z kolcami nie ślizgają się na bieżni", "duża siła tarcia"), ("liść spada wolniej niż kamień", "siła oporu powietrza")],
            "Co wyjaśnia sytuację: {k}?", "W której sytuacji widać: {v}?", (), False),
           ("Pojęcia dynamiki", [("bezwładność", "dążenie ciała do zachowania stanu ruchu"), ("siła wypadkowa", "suma wszystkich sił działających na ciało"), ("pęd", "iloczyn masy i prędkości"),
                                 ("siła tarcia", "siła przeciwdziałająca ruchowi po powierzchni"), ("ciężar", "siła, z jaką Ziemia przyciąga ciało"), ("niuton", "jednostka siły"),
                                 ("współczynnik tarcia", "liczba opisująca szorstkość stykających się powierzchni"), ("masa", "miara bezwładności ciała")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Siły", {"zmniejszają tarcie": ["smarowanie olejem", "łożyska kulkowe", "gładka powierzchnia", "poduszka powietrzna", "wosk na ślizgach nart", "kółka zamiast płozów"],
                     "zwiększają tarcie": ["piasek na oblodzonym chodniku", "bieżnik opony", "kolce w butach", "łańcuchy na koła", "magnezja na dłoniach gimnastyka", "chropowata podeszwa"]})],
          ["Siła wypadkowa nadaje ciału przyspieszenie.", "Akcja i reakcja mają równe wartości.", "Pęd to iloczyn masy i prędkości.", "Masa jest miarą bezwładności.",
           "Siła tarcia przeciwdziała ruchowi.", "Niuton to jednostka siły.", "Bieżnik opony zwiększa tarcie.", "W układzie izolowanym pęd jest zachowany."],
          [("Akcja i reakcja się równoważą.", "Działają na różne ciała, więc się nie równoważą."), ("Bez siły ciało zawsze się zatrzymuje.", "Bez siły wypadkowej ciało zachowuje stan ruchu."),
           ("Większa masa daje większe przyspieszenie.", "Przy tej samej sile większa masa daje mniejsze przyspieszenie."), ("Smarowanie zwiększa tarcie.", "Smarowanie zmniejsza tarcie."),
           ("Pęd mierzymy w niutonach.", "Pęd mierzymy w kg · m/s."), ("Ciężar i masa to to samo.", "Ciężar to siła, masa to miara bezwładności."),
           ("Tarcie zawsze pomaga w ruchu.", "Tarcie przeciwdziała ruchowi względem podłoża."), ("Rakieta odpycha się od powietrza.", "Rakieta odpycha wyrzucane gazy i leci także w próżni.")],
          "zasadach dynamiki", "forces-and-motion", calc=c_dyn),
        H("GE", "mapa-i-ziemia-we-wszechswiecie", "Mapa i Ziemia we Wszechświecie", "Mapa i Ziemia we Wszechświecie",
          "Skala i odwzorowania kartograficzne, współrzędne geograficzne, Ziemia w Układzie Słonecznym, ruch obrotowy i obiegowy Ziemi oraz ich następstwa, strefy czasowe, wysokość Słońca nad horyzontem.",
          "skala mapy, czas słoneczny i strefowy, ruchy Ziemi i oświetlenie",
          "15° długości = 1 godzina", "W równonoc w południe h = 90° − φ.",
          ["Skala 1 : 100 000 oznacza, że 1 cm na mapie to 100 000 cm, czyli 1 km w terenie.",
           "Ziemia obraca się z zachodu na wschód w ciągu doby. Dlatego co 15° długości geograficznej czas słoneczny różni się o 1 godzinę, a na wschodzie jest później.",
           "Ruch obiegowy Ziemi wokół Słońca i nachylenie osi powodują pory roku. W dniu równonocy Słońce w południe stoi w zenicie nad równikiem."],
          [("Skala 1 : 50 000, 6 cm na mapie", ["1 cm = 0,5 km", "6 · 0,5"], "3 km"), ("Różnica długości 45°", ["45° : 15°"], "3 godziny")],
          [("Na zachodzie jest później", "Na wschodzie jest później, bo tam Słońce wschodzi wcześniej"), ("Skala 1 : 10 000 jest mniejsza niż 1 : 100 000", "1 : 10 000 to większa skala – mapa bardziej szczegółowa")],
          [("Czym różni się czas słoneczny od strefowego?", "Czas słoneczny zależy od położenia Słońca w danym miejscu, a strefowy jest jednakowy w całej strefie czasowej."),
           ("Dlaczego mamy pory roku?", "Bo oś Ziemi jest nachylona do płaszczyzny orbity i w ciągu roku zmienia się kąt padania promieni słonecznych.")],
          [("Daty i zjawiska", [("21 marca", "równonoc wiosenna"), ("22 czerwca", "przesilenie letnie"), ("23 września", "równonoc jesienna"), ("22 grudnia", "przesilenie zimowe"),
                                ("ruch obrotowy", "następstwo dnia i nocy"), ("ruch obiegowy", "pory roku"), ("dzień polarny", "Słońce nie zachodzi przez całą dobę"),
                                ("noc polarna", "Słońce nie wschodzi przez całą dobę")], "Co dzieje się w dniu lub wskutek: {k}?", "Kiedy lub dlaczego występuje: {v}?"),
           ("Pojęcia kartograficzne", [("południk", "linia łącząca bieguny"), ("równoleżnik", "okrąg równoległy do równika"), ("szerokość geograficzna", "odległość kątowa od równika"),
                                        ("długość geograficzna", "odległość kątowa od południka zerowego"), ("skala liczbowa", "zapis 1 : 50 000"), ("poziomica", "linia łącząca punkty o tej samej wysokości"),
                                        ("odwzorowanie kartograficzne", "sposób przeniesienia powierzchni Ziemi na płaszczyznę"), ("azymut", "kąt między kierunkiem północnym a kierunkiem marszu")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Strefy oświetlenia", {"strefa międzyzwrotnikowa": ["Słońce może stać w zenicie", "małe różnice długości dnia w roku", "gorący klimat"],
                                   "strefy okołobiegunowe": ["występuje dzień polarny", "występuje noc polarna", "Słońce nisko nad horyzontem"],
                                   "strefy umiarkowane": ["leży w nich Polska", "leżą między zwrotnikiem a kołem podbiegunowym", "nie ma w nich dnia ani nocy polarnej"]})],
          ["15° długości geograficznej to 1 h różnicy czasu.", "Na wschodzie czas słoneczny jest późniejszy.", "Ruch obrotowy powoduje dzień i noc.", "22 czerwca to przesilenie letnie.",
           "W równonoc dzień i noc trwają po 12 h na całej Ziemi.", "Poziomice łączą punkty o tej samej wysokości.", "Skala 1 : 100 000 to 1 km w 1 cm.", "Za kołem podbiegunowym występuje dzień polarny."],
          [("Na zachodzie jest później.", "Na wschodzie jest później."), ("Pory roku powoduje ruch obrotowy.", "Pory roku powoduje ruch obiegowy i nachylenie osi."),
           ("22 grudnia to przesilenie letnie.", "22 grudnia to przesilenie zimowe na półkuli północnej."), ("Ziemia obraca się z zachodu na wschód w rok.", "Pełny obrót trwa dobę."),
           ("Równoleżnik łączy bieguny.", "Bieguny łączy południk."), ("Skala 1 : 10 000 jest mniejsza niż 1 : 100 000.", "Jest większa – mapa jest dokładniejsza."),
           ("W Polsce Słońce bywa w zenicie.", "W Polsce Słońce nigdy nie jest w zenicie."), ("1 h to 10° długości geograficznej.", "1 h to 15° długości geograficznej.")],
          "mapach i ruchach Ziemi", "earth-and-space", calc=c_mapa),
        H("GE", "atmosfera-i-klimaty-swiata", "Atmosfera, pogoda i klimaty świata", "Atmosfera i klimat",
          "Budowa atmosfery, ciśnienie atmosferyczne i wiatry, cyrkulacja atmosferyczna, fronty atmosferyczne, czynniki klimatotwórcze, strefy i typy klimatów, klimatogramy, zmiany klimatu.",
          "warstwy atmosfery, ciśnienie i wiatry, fronty, strefy klimatyczne",
          "Wiatr wieje od wyżu do niżu", "Temperatura w troposferze spada o ok. 0,6°C na 100 m.",
          ["Atmosfera ma warstwy: troposferę (tu powstaje pogoda), stratosferę (z warstwą ozonową), mezosferę i termosferę.",
           "Wiatr wieje z obszaru wyższego ciśnienia (wyżu) do niższego (niżu). W niżu powietrze się wznosi i powstają chmury oraz opady.",
           "Na klimat wpływają: szerokość geograficzna, odległość od morza, wysokość nad poziomem morza, prądy morskie i ukształtowanie terenu."],
          [("Temperatura na dole góry 15°C, wysokość 2000 m wyżej", ["spadek 0,6°C na 100 m", "15 − 12"], "około 3°C"), ("Pasaty", ["wieją od zwrotników ku równikowi"], "stałe wiatry strefy międzyzwrotnikowej")],
          [("Pogoda i klimat to to samo", "Pogoda to stan atmosfery teraz, klimat – wieloletni przebieg pogody"), ("Warstwa ozonowa jest w troposferze", "Warstwa ozonowa leży w stratosferze")],
          [("Co to jest front atmosferyczny?", "Granica między masami powietrza o różnej temperaturze. Przy froncie powstają chmury i opady."),
           ("Co to jest monsun?", "Wiatr, który zmienia kierunek z porami roku. Latem wieje znad oceanu i przynosi ulewy.")],
          [("Warstwy i zjawiska", [("troposfera", "tu powstają chmury i opady"), ("stratosfera", "tu leży warstwa ozonowa"), ("mezosfera", "tu spalają się meteory"), ("termosfera", "tu powstają zorze polarne"),
                                   ("wyż baryczny", "obszar podwyższonego ciśnienia, zwykle bezchmurnie"), ("niż baryczny", "obszar obniżonego ciśnienia, zachmurzenie i opady"),
                                   ("front ciepły", "ciepłe powietrze nasuwa się na chłodne, długotrwałe opady"), ("front chłodny", "chłodne powietrze wypiera ciepłe, przelotne ulewy i burze")],
            "Co charakteryzuje: {k}?", "Do czego odnosi się opis: {v}?"),
           ("Wiatry", [("pasaty", "stałe wiatry wiejące od zwrotników ku równikowi"), ("monsuny", "wiatry zmieniające kierunek z porami roku"), ("bryza", "dobowy wiatr na wybrzeżu"),
                       ("fen", "ciepły, suchy wiatr spływający z gór"), ("bora", "zimny, porywisty wiatr spływający z gór nad Adriatyk"), ("wiatry zachodnie", "stałe wiatry strefy umiarkowanej"),
                       ("cyklon tropikalny", "silny wir niżowy nad ciepłym oceanem"), ("tornado", "lądowa trąba powietrzna o bardzo małej średnicy")],
            "Czym jest {k}?", "Która nazwa pasuje do opisu: {v}?"),
           ("Czynniki klimatu", {"obniżają temperaturę": ["pokrywa lodowa i śnieżna", "zimny prąd morski", "duża szerokość geograficzna", "wiatry znad obszarów polarnych", "napływ powietrza arktycznego", "długa noc polarna"],
                                 "zwiększają opady": ["wiatry znad oceanu", "dowietrzne stoki gór", "niż baryczny", "ciepły prąd morski u wybrzeży", "przejście frontu atmosferycznego", "wznoszenie się wilgotnego powietrza"]})],
          ["Pogoda powstaje w troposferze.", "Warstwa ozonowa leży w stratosferze.", "Wiatr wieje od wyżu do niżu.", "W niżu powietrze się wznosi.",
           "Temperatura spada z wysokością w troposferze.", "Pasaty wieją ku równikowi.", "Halny w Tatrach to wiatr typu fen.", "Monsun zmienia kierunek z porami roku."],
          [("Wiatr wieje od niżu do wyżu.", "Wiatr wieje od wyżu do niżu."), ("Warstwa ozonowa jest w troposferze.", "Jest w stratosferze."),
           ("W wyżu zwykle są ulewy.", "W wyżu zwykle jest bezchmurnie."), ("Im wyżej w górach, tym cieplej.", "Temperatura spada z wysokością."),
           ("Pogoda to wieloletni stan atmosfery.", "To klimat jest wieloletnim przebiegiem pogody."), ("Fen to zimny i wilgotny wiatr.", "Fen to ciepły i suchy wiatr."),
           ("Pasaty wieją od równika ku biegunom.", "Pasaty wieją od zwrotników ku równikowi."), ("Zimny prąd morski zwiększa opady.", "Zimny prąd morski zmniejsza opady.")],
          "atmosferze i klimacie", "earths-systems"),
    ]
