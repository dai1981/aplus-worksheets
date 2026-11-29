# -*- coding: utf-8 -*-
"""Polska / liceum, klasa 3（zakres podstawowy）: biologia, chemia, fizyka, geografia"""
from pl_sci import H, nq, num


def UNITS(grade):
    return L3()


# ------------------------------------------------------------ obliczenia
def c_mendel(R):
    r = R.random()
    n = R.choice([40, 80, 100, 120, 160, 200, 400, 800])
    if r < 0.4:
        cross, frac, opis = R.choice([("Aa × Aa", 0.75, "z fenotypem dominującym"), ("Aa × Aa", 0.25, "z fenotypem recesywnym"), ("Aa × aa", 0.5, "z fenotypem recesywnym"),
                                      ("Aa × Aa", 0.5, "heterozygot"), ("AA × aa", 1.0, "heterozygot"), ("Aa × AA", 0.5, "homozygot dominujących")])
        return nq("Krzyżujemy %s. Ilu potomków %s spodziewamy się wśród %d?" % (cross, opis, n), n * frac, [n * (1 - frac) if frac != 0.5 else n * 0.25, n, n * frac / 2], "",
                  "Z szachownicy Punnetta: %s potomstwa, czyli <b>%s</b>." % (num(frac * 100) + "%", num(n * frac)))
    if r < 0.7:
        frac, opis = R.choice([(9 / 16.0, "z obiema cechami dominującymi"), (1 / 16.0, "z obiema cechami recesywnymi"), (3 / 16.0, "z pierwszą cechą dominującą i drugą recesywną")])
        n = R.choice([160, 320, 480, 640, 800, 1600])
        return nq("Krzyżujemy dwie podwójne heterozygoty AaBb × AaBb (geny niesprzężone). Ilu potomków %s spodziewamy się wśród %d?" % (opis, n), n * frac, [n * 0.75, n * 0.25, n * frac * 2], "",
                  "Stosunek fenotypów to 9 : 3 : 3 : 1, więc %s · %d = <b>%s</b>." % (num(frac * 16) + "/16", n, num(n * frac)))
    p = R.choice([(50, "córka nosicielka", "matka nosicielka hemofilii i zdrowy ojciec – jaka część córek będzie nosicielkami"),
                  (50, "chory syn", "matka nosicielka hemofilii i zdrowy ojciec – jaka część synów będzie chora"),
                  (0, "chora córka", "matka nosicielka hemofilii i zdrowy ojciec – jaka część córek będzie chora"),
                  (100, "córka nosicielka", "matka zdrowa (nie nosicielka) i ojciec z hemofilią – jaka część córek będzie nosicielkami"),
                  (0, "chory syn", "matka zdrowa (nie nosicielka) i ojciec z hemofilią – jaka część synów będzie chora")])
    v, _, q = p
    wr = [x for x in (0, 25, 50, 75, 100) if x != v]
    return nq("Rodzice: %s?" % q, v, wr, "%",
              "Gen hemofilii leży na chromosomie X: synowie dostają chromosom X od matki, a córki – po jednym od matki i od ojca. Odpowiedź: <b>%d%%</b>." % v)


def c_org(R):
    n = R.randint(1, 8)
    names = {1: "met", 2: "et", 3: "prop", 4: "but", 5: "pent", 6: "heks", 7: "hept", 8: "okt"}
    r = R.random()
    if r < 0.35:
        return nq("Ile atomów wodoru ma cząsteczka alkanu o %d atomach węgla (%san)?" % (n, names[n]), 2 * n + 2, [2 * n, 2 * n - 2 if n > 1 else 6, n + 2], "",
                  "Alkany: CₙH₂ₙ₊₂, więc 2 · %d + 2 = <b>%d</b>." % (n, 2 * n + 2))
    if r < 0.65 and n >= 2:
        return nq("Ile atomów wodoru ma cząsteczka alkenu o %d atomach węgla (%sen)?" % (n, names[n]), 2 * n, [2 * n + 2, 2 * n - 2 if n > 1 else 1, n], "",
                  "Alkeny: CₙH₂ₙ, więc 2 · %d = <b>%d</b>." % (n, 2 * n))
    M = 12 * n + 2 * n + 2
    return nq("Oblicz masę molową %sanu (C%sH%s). M(C) = 12 g/mol, M(H) = 1 g/mol." % (names[n], "" if n == 1 else n, 2 * n + 2), M, [12 * n + n, 12 * n, M + 2], "g/mol",
              "M = %d · 12 + %d · 1 = <b>%d g/mol</b>." % (n, 2 * n + 2, M))


def c_obwod(R):
    r = R.random()
    if r < 0.3:
        U, I = R.choice([4.5, 6, 9, 12, 24, 230]), R.choice([0.2, 0.5, 1, 2, 3])
        return nq("Przez opornik płynie prąd %s A przy napięciu %s V. Jaki jest jego opór?" % (num(I), num(U)), U / I, [U * I, I / U, U / I * 2], "Ω", "R = U : I = <b>%s Ω</b>." % num(U / I))
    R1, R2 = R.choice([2, 3, 4, 5, 6, 10, 12, 20]), R.choice([2, 3, 4, 6, 10, 12, 20, 30])
    if r < 0.55:
        return nq("Oporniki %d Ω i %d Ω połączono szeregowo. Jaki jest opór zastępczy?" % (R1, R2), R1 + R2, [R1 * R2 / float(R1 + R2), R1 * R2, abs(R1 - R2) or 1], "Ω",
                  "Przy połączeniu szeregowym opory dodajemy: <b>%d Ω</b>." % (R1 + R2))
    if r < 0.8:
        Rz = R1 * R2 / float(R1 + R2)
        return nq("Oporniki %d Ω i %d Ω połączono równolegle. Jaki jest opór zastępczy?" % (R1, R2), Rz, [R1 + R2, R1 * R2, (R1 + R2) / 2.0], "Ω",
                  "1 : Rz = 1 : %d + 1 : %d, Rz = %d · %d : (%d + %d) = <b>%s Ω</b>." % (R1, R2, R1, R2, R1, R2, num(Rz)))
    P, t = R.choice([60, 100, 1000, 1500, 2000, 2200]), R.choice([2, 3, 5, 10, 30])
    return nq("Urządzenie o mocy %s W pracuje %d h. Ile kWh energii zużyje?" % (num(P), t), P * t / 1000.0, [P * t, P / 1000.0, P * t / 100.0], "kWh", "E = P · t = %s kW · %d h = <b>%s kWh</b>." % (num(P / 1000.0), t, num(P * t / 1000.0)))


def c_fale(R):
    r = R.random()
    if r < 0.3:
        f = R.choice([50, 100, 200, 440, 1000, 2000])
        v = 340
        return nq("Dźwięk o częstotliwości %s Hz rozchodzi się w powietrzu z prędkością 340 m/s. Jaka jest długość fali?" % num(f), v / float(f), [v * f, f / float(v), v / float(f) * 10], "m",
                  "λ = v : f = 340 : %s = <b>%s m</b>." % (num(f), num(v / float(f))))
    if r < 0.6:
        T, k = R.choice([5, 8, 10, 12, 30, 5730]), R.choice([1, 2, 3, 4])
        m0 = R.choice([16, 32, 64, 80, 160, 320])
        return nq("Okres połowicznego rozpadu izotopu wynosi %s lat. Ile gramów z %d g zostanie po %s latach?" % (num(T), m0, num(T * k)), m0 / 2.0 ** k, [m0 / (2.0 * k), m0 - m0 / 2.0 * k if m0 - m0 / 2.0 * k > 0 else m0 / 3.0, m0 / 2.0 ** (k + 1)], "g",
                  "%s połowicznego rozpadu: %d : 2<sup>%d</sup> = <b>%s g</b>." % ({1: "Minął 1 okres", 2: "Minęły 2 okresy", 3: "Minęły 3 okresy", 4: "Minęły 4 okresy"}[k], m0, k, num(m0 / 2.0 ** k)))
    lam = R.choice([1, 2, 3, 10, 100, 300, 1000])
    f = 300000000.0 / lam
    return nq("Fala radiowa ma długość %s m. Jaka jest jej częstotliwość? Prędkość światła to 3 · 10⁸ m/s." % num(lam), f, [300000000.0 * lam, lam / 300000000.0, f / 10], "Hz",
              "f = c : λ = 3 · 10⁸ : %s = <b>%s Hz</b>." % (num(lam), num(f)))


def c_gosp(R):
    r = R.random()
    if r < 0.5:
        a, b = R.choice([(12, 3), (30, 6), (45, 9), (8, 2), (60, 15), (25, 5), (40, 8), (90, 30), (75, 15), (36, 9)])
        return nq("Gospodarstwo zebrało %d t pszenicy z %d ha. Jakie były plony?" % (a, b), a * 10.0 / b, [a * 1.0 / b, a * b, a * 100.0 / b], "dt/ha",
                  "1 t = 10 dt, więc %d · 10 : %d = <b>%s dt/ha</b>." % (a, b, num(a * 10.0 / b)))
    tot, part = R.choice([(400, 60), (500, 75), (800, 200), (200, 50), (300, 90), (1000, 150), (250, 100), (600, 120)])
    return nq("Z %d osób pracujących %d pracuje w rolnictwie. Jaki procent zatrudnionych pracuje w rolnictwie?" % (tot, part), part * 100.0 / tot, [tot * 1.0 / part, (tot - part) * 100.0 / tot, part * 1.0 / tot], "%",
              "%d : %d · 100%% = <b>%s%%</b>." % (part, tot, num(part * 100.0 / tot)))


# ------------------------------------------------------------ liceum, klasa 3
def L3():
    return [
        H("BI", "genetyka-klasyczna-i-dziedziczenie", "Genetyka klasyczna i dziedziczenie cech", "Genetyka klasyczna",
          "Prawa Mendla, genotyp i fenotyp, allele dominujące i recesywne, krzyżówki jednogenowe i dwugenowe, dziedziczenie grup krwi, dziedziczenie cech sprzężonych z płcią, choroby genetyczne człowieka.",
          "prawa Mendla, krzyżówki, grupy krwi, cechy sprzężone z płcią",
          "Aa × Aa daje fenotypy 3 : 1", "Hemofilia i daltonizm dziedziczą się z chromosomem X.",
          ["Każda cecha zależy od pary alleli. Allel dominujący (A) ujawnia się zawsze, recesywny (a) tylko u homozygoty aa.",
           "Krzyżówka dwóch heterozygot Aa × Aa daje genotypy AA : Aa : aa = 1 : 2 : 1 i fenotypy 3 : 1. Dla dwóch genów niesprzężonych fenotypy są w stosunku 9 : 3 : 3 : 1.",
           "Grupy krwi układu AB0 zależą od trzech alleli: Iᴬ, Iᴮ (kodominujące) i i (recesywny). Geny hemofilii i daltonizmu leżą na chromosomie X, dlatego chorują częściej mężczyźni."],
          [("Aa × Aa, 200 potomków", ["¾ fenotyp dominujący"], "150 dominujących, 50 recesywnych"), ("Matka IᴬIᴮ, ojciec ii", ["dzieci Iᴬi lub Iᴮi"], "grupa A lub B")],
          [("Fenotyp to zestaw genów", "Zestaw alleli to genotyp; fenotyp to wygląd i cechy"), ("Allel recesywny nigdy się nie ujawnia", "Ujawnia się u homozygoty recesywnej aa")],
          [("Dlaczego daltonizm częściej mają mężczyźni?", "Mężczyźni mają jeden chromosom X, więc jeden allel recesywny wystarczy, by się ujawnił."),
           ("Co to jest krzyżówka testowa?", "Krzyżowanie osobnika o fenotypie dominującym z homozygotą recesywną, by sprawdzić jego genotyp.")],
          [("Pojęcia genetyczne", [("genotyp", "zestaw alleli danego osobnika"), ("fenotyp", "zespół cech ujawniających się u osobnika"), ("allel dominujący", "ujawnia się także u heterozygoty"),
                                   ("allel recesywny", "ujawnia się tylko u homozygoty"), ("homozygota", "osobnik z dwoma jednakowymi allelami"), ("heterozygota", "osobnik z dwoma różnymi allelami"),
                                   ("kodominacja", "oba allele ujawniają się jednocześnie"), ("nosicielka", "kobieta z jednym allelem choroby, sama zdrowa"), ("krzyżówka testowa", "krzyżowanie z homozygotą recesywną"),
                                   ("gen sprzężony z płcią", "gen leżący na chromosomie X")], "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Grupy krwi dzieci", [("IᴬIᴬ × ii", "tylko grupa A"), ("Iᴬi × ii", "grupa A lub 0"), ("IᴬIᴮ × ii", "grupa A lub B"), ("IᴮIᴮ × ii", "tylko grupa B"), ("Iᴮi × Iᴮi", "grupa B lub 0"),
                                  ("IᴬIᴮ × IᴬIᴮ", "grupa A, B lub AB"), ("Iᴬi × Iᴮi", "grupa A, B, AB lub 0"), ("ii × ii", "tylko grupa 0"), ("IᴬIᴬ × IᴮIᴮ", "tylko grupa AB"), ("IᴬIᴮ × IᴬIᴬ", "grupa A lub AB"),
                                  ("IᴮIᴮ × IᴬIᴮ", "grupa B lub AB")],
            "Jakie grupy krwi mogą mieć dzieci rodziców o genotypach {k}?", "Która para rodziców może mieć dzieci: {v}?"),
           ("Choroby genetyczne", {"sprzężone z chromosomem X": ["hemofilia", "daltonizm", "dystrofia mięśniowa Duchenne’a"], "autosomalne recesywne": ["mukowiscydoza", "fenyloketonuria", "albinizm", "anemia sierpowata"],
                                   "zmiany liczby chromosomów": ["zespół Downa", "zespół Turnera", "zespół Klinefeltera"]})],
          ["Heterozygota ma dwa różne allele.", "Aa × Aa daje fenotypy w stosunku 3 : 1.", "Osoba ii ma grupę krwi 0.", "Hemofilia jest sprzężona z chromosomem X.", "Zespół Downa to trisomia 21. chromosomu.",
           "Allele Iᴬ i Iᴮ są kodominujące.", "Allel recesywny ujawnia się u homozygoty.", "Mężczyźni częściej chorują na daltonizm."],
          [("Fenotyp to zestaw alleli.", "To genotyp; fenotyp to cechy osobnika."), ("Aa × Aa daje fenotypy 1 : 1.", "Daje fenotypy 3 : 1."),
           ("Osoba IᴬIᴮ ma grupę 0.", "Ma grupę AB."), ("Mukowiscydoza jest sprzężona z płcią.", "Mukowiscydoza jest autosomalna recesywna."),
           ("Kobiety częściej chorują na hemofilię.", "Częściej chorują mężczyźni."), ("Allel recesywny nigdy się nie ujawnia.", "Ujawnia się u homozygoty recesywnej."),
           ("Zespół Downa wynika ze sprzężenia z płcią.", "Zespół Downa to trisomia 21. chromosomu."), ("Homozygota ma dwa różne allele.", "Homozygota ma dwa jednakowe allele.")],
          "dziedziczeniu cech", "living-things-and-ecosystems", calc=c_mendel),
        H("BI", "ekologia-ewolucja-i-ochrona-przyrody", "Ekologia, ewolucja i ochrona przyrody", "Ekologia i ewolucja",
          "Populacja i jej cechy, zależności między organizmami, łańcuchy i sieci troficzne, obieg materii i przepływ energii, różnorodność biologiczna i jej ochrona, dobór naturalny, dowody ewolucji.",
          "populacje, zależności, sieci troficzne, dobór naturalny i ochrona przyrody",
          "Energia przepływa, materia krąży", "Dobór naturalny utrwala korzystne cechy.",
          ["Populacja to osobniki jednego gatunku na danym terenie. Ma liczebność, zagęszczenie, strukturę wieku i rozmieszczenie.",
           "Między organizmami występują zależności: konkurencja, drapieżnictwo, pasożytnictwo, mutualizm. Energia przepływa przez łańcuch troficzny i jest tracona, a materia krąży w ekosystemie.",
           "Ewolucja to zmiany gatunków w czasie. Dobór naturalny sprawia, że lepiej przystosowane osobniki częściej przeżywają i mają potomstwo."],
          [("Trawa → zając → lis", ["trawa to producent", "lis to konsument II rzędu"], "łańcuch troficzny"), ("Porosty – grzyb i glon", ["oba odnoszą korzyść"], "mutualizm")],
          [("Energia krąży w ekosystemie", "Energia przepływa i jest tracona jako ciepło, krąży materia"), ("Ewolucja zachodzi w ciągu życia osobnika", "Ewolucja dotyczy populacji w ciągu wielu pokoleń")],
          [("Co to jest gatunek inwazyjny?", "Gatunek obcy, który szybko się rozprzestrzenia i wypiera rodzime gatunki, np. barszcz Sosnowskiego."),
           ("Jakie są dowody ewolucji?", "Skamieniałości, podobieństwo budowy narządów, podobieństwo DNA i rozwoju zarodkowego.")],
          [("Zależności między organizmami", [("grzyb i glon w porostach", "mutualizm"), ("kleszcz i pies", "pasożytnictwo"), ("lis i zając", "drapieżnictwo"), ("dwa drzewa walczące o światło", "konkurencja"),
                                              ("tasiemiec w jelicie człowieka", "pasożytnictwo"), ("bakterie brodawkowe i groch", "mutualizm"), ("wilk i sarna", "drapieżnictwo"),
                                              ("sikory i wróble jedzące te same nasiona", "konkurencja"), ("pszczoła i kwiat", "mutualizm"), ("jemioła na topoli", "pasożytnictwo"),
                                              ("mrówki i mszyce", "mutualizm"), ("bocian i żaba", "drapieżnictwo"), ("chwasty i zboże na polu", "konkurencja"), ("huba na pniu żywego drzewa", "pasożytnictwo")],
            "Jaka zależność łączy: {k}?", "Który przykład pokazuje: {v}?", (), False),
           ("Pojęcia ekologiczne", [("populacja", "osobniki jednego gatunku na danym terenie"), ("biocenoza", "wszystkie populacje na danym terenie"), ("ekosystem", "biocenoza razem z biotopem"),
                                    ("producent", "organizm wytwarzający materię organiczną z nieorganicznej"), ("konsument", "organizm odżywiający się innymi organizmami"), ("destruent", "organizm rozkładający martwą materię"),
                                    ("nisza ekologiczna", "rola gatunku i jego wymagania w ekosystemie"), ("sukcesja", "stopniowe zmiany biocenozy w czasie"), ("dobór naturalny", "przeżywanie lepiej przystosowanych osobników"),
                                    ("bioróżnorodność", "różnorodność genów, gatunków i ekosystemów")], "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Formy ochrony przyrody", {"ochrona obszarowa": ["park narodowy", "rezerwat przyrody", "park krajobrazowy", "obszar Natura 2000"], "ochrona indywidualna": ["pomnik przyrody", "stanowisko dokumentacyjne", "użytek ekologiczny"],
                                       "ochrona gatunkowa ex situ": ["ogród botaniczny", "ogród zoologiczny", "bank nasion"]})],
          ["Energia przepływa przez ekosystem.", "Materia krąży w ekosystemie.", "Porost to przykład mutualizmu.", "Kleszcz to pasożyt.", "Producenci wytwarzają materię organiczną.",
           "Dobór naturalny utrwala korzystne cechy.", "Skamieniałości są dowodem ewolucji.", "Park narodowy to forma ochrony obszarowej."],
          [("Energia krąży w ekosystemie.", "Energia przepływa, krąży materia."), ("Lis i zając to mutualizm.", "To drapieżnictwo."), ("Destruenci wytwarzają materię organiczną.", "Destruenci rozkładają martwą materię."),
           ("Ewolucja zachodzi w ciągu życia jednego osobnika.", "Ewolucja dotyczy populacji przez wiele pokoleń."), ("Pomnik przyrody to forma ochrony obszarowej.", "To forma ochrony indywidualnej."),
           ("Populacja to wiele gatunków.", "Populacja to osobniki jednego gatunku."), ("Pszczoła i kwiat to pasożytnictwo.", "To mutualizm."), ("Ogród botaniczny to ochrona in situ.", "To ochrona ex situ – poza naturalnym miejscem.")],
          "ekologii i ewolucji", "living-things-and-ecosystems"),
        H("CH", "weglowodory", "Węglowodory: alkany, alkeny i alkiny", "Węglowodory",
          "Szereg homologiczny alkanów, alkenów i alkinów, wzory ogólne, nazewnictwo, izomeria, właściwości i reakcje (spalanie, substytucja, addycja), źródła węglowodorów: ropa naftowa i gaz ziemny.",
          "alkany, alkeny i alkiny, wzory, reakcje i ropa naftowa",
          "Alkany CₙH₂ₙ₊₂, alkeny CₙH₂ₙ", "Alkeny odbarwiają wodę bromową.",
          ["Węglowodory zawierają tylko węgiel i wodór. Alkany mają wiązania pojedyncze (CₙH₂ₙ₊₂), alkeny jedno wiązanie podwójne (CₙH₂ₙ), alkiny jedno potrójne (CₙH₂ₙ₋₂).",
           "Alkany reagują głównie przez spalanie i substytucję. Alkeny i alkiny ulegają addycji – przyłączają np. brom, dlatego odbarwiają wodę bromową.",
           "Głównym źródłem węglowodorów są ropa naftowa i gaz ziemny. Ropę rozdziela się na frakcje w destylacji frakcjonowanej."],
          [("Wzór alkanu o 4 atomach węgla", ["CₙH₂ₙ₊₂", "n = 4"], "C₄H₁₀ (butan)"), ("Etylen i woda bromowa", ["addycja bromu"], "woda bromowa się odbarwia")],
          [("Etan odbarwia wodę bromową", "Alkany nie odbarwiają wody bromowej, robią to alkeny i alkiny"), ("Wzór alkenów to CₙH₂ₙ₊₂", "Alkeny mają wzór CₙH₂ₙ")],
          [("Co to są izomery?", "Związki o tym samym wzorze sumarycznym, ale innej budowie, np. butan i izobutan."),
           ("Dlaczego niepełne spalanie jest groźne?", "Powstaje tlenek węgla(II) – czad, trujący i bezwonny gaz.")],
          [("Wzory i nazwy", [("CH₄", "metan"), ("C₂H₆", "etan"), ("C₃H₈", "propan"), ("C₄H₁₀", "butan"), ("C₂H₄", "eten (etylen)"), ("C₃H₆", "propen"), ("C₂H₂", "etyn (acetylen)"),
                              ("C₅H₁₂", "pentan"), ("C₆H₁₄", "heksan"), ("C₄H₈", "buten"), ("C₃H₄", "propyn"), ("C₈H₁₈", "oktan")], "Jaką nazwę ma związek {k}?", "Jaki wzór ma {v}?"),
           ("Reakcje i pojęcia", [("spalanie całkowite", "powstaje CO₂ i woda"), ("spalanie niecałkowite", "powstaje CO lub sadza i woda"), ("substytucja", "zastąpienie atomu wodoru innym atomem"),
                                  ("addycja", "przyłączenie cząsteczki do wiązania wielokrotnego"), ("polimeryzacja", "łączenie wielu cząsteczek monomeru w polimer"), ("izomeria", "ten sam wzór sumaryczny, inna budowa"),
                                  ("szereg homologiczny", "związki różniące się o grupę CH₂"), ("destylacja frakcjonowana", "rozdzielanie ropy naftowej na frakcje"), ("kraking", "rozkład długich łańcuchów na krótsze")],
            "Na czym polega {k}?", "Które pojęcie to {v}?"),
           ("Rodzaje węglowodorów", {"alkany": ["metan", "etan", "propan", "butan", "oktan"], "alkeny": ["eten", "propen", "buten"], "alkiny": ["etyn", "propyn", "butyn"]})],
          ["Alkany mają wzór CₙH₂ₙ₊₂.", "Alkeny odbarwiają wodę bromową.", "Etyn to acetylen.", "Metan jest głównym składnikiem gazu ziemnego.", "Polietylen powstaje w polimeryzacji etenu.",
           "Przy niecałkowitym spalaniu powstaje czad.", "Alkeny mają wiązanie podwójne.", "Ropę rozdziela się w destylacji frakcjonowanej."],
          [("Alkany odbarwiają wodę bromową.", "Robią to alkeny i alkiny."), ("Alkeny mają wzór CₙH₂ₙ₊₂.", "Alkeny mają wzór CₙH₂ₙ."), ("Etyn to etylen.", "Etyn to acetylen, a eten to etylen."),
           ("Alkany ulegają głównie addycji.", "Alkany ulegają substytucji, a alkeny addycji."), ("Butan ma wzór C₄H₈.", "Butan to C₄H₁₀."), ("Czad ma silny zapach.", "Czad jest bezwonny."),
           ("Polietylen powstaje z metanu.", "Powstaje w polimeryzacji etenu."), ("Węglowodory zawierają tlen.", "Węglowodory zawierają tylko węgiel i wodór.")],
          "węglowodorach", "matter", calc=c_org),
        H("CH", "pochodne-weglowodorow-i-zwiazki-w-zywnosci", "Pochodne węglowodorów i związki w żywności", "Pochodne węglowodorów",
          "Alkohole, kwasy karboksylowe, estry, tłuszcze, mydła, aminy i aminokwasy, białka, cukry (glukoza, sacharoza, skrobia, celuloza); ich właściwości, wykrywanie i znaczenie w życiu codziennym.",
          "alkohole, kwasy, estry, tłuszcze, białka i cukry",
          "Grupa –OH: alkohol, –COOH: kwas", "Kwas + alkohol → ester + woda.",
          ["Alkohole mają grupę hydroksylową –OH (np. etanol), kwasy karboksylowe grupę karboksylową –COOH (np. kwas octowy).",
           "Reakcja kwasu z alkoholem to estryfikacja. Tłuszcze to estry glicerolu i kwasów tłuszczowych. Mydła to sole kwasów tłuszczowych.",
           "Białka zbudowane są z aminokwasów; ścinają się pod wpływem temperatury i soli metali ciężkich. Cukry: glukoza (prosty), sacharoza (dwucukier), skrobia i celuloza (wielocukry)."],
          [("Etanol + kwas octowy", ["estryfikacja"], "octan etylu i woda"), ("Jak wykryć skrobię?", ["płyn Lugola"], "zabarwienie granatowe")],
          [("Etanol ma odczyn zasadowy", "Roztwór etanolu ma odczyn obojętny"), ("Wszystkie tłuszcze są stałe", "Tłuszcze roślinne (oleje) są zwykle ciekłe")],
          [("Dlaczego mydło myje?", "Ma część lubiącą wodę i część lubiącą tłuszcz, dzięki czemu otacza krople brudu i wymywa je wodą."),
           ("Co to jest denaturacja białka?", "Nieodwracalne zniszczenie struktury białka, np. przy gotowaniu jajka.")],
          [("Związki i grupy", [("etanol", "alkohol z grupą –OH"), ("glicerol", "alkohol z trzema grupami –OH"), ("kwas octowy", "kwas karboksylowy z grupą –COOH"), ("octan etylu", "ester o zapachu owocowym"),
                                ("metyloamina", "amina z grupą –NH₂"), ("glicyna", "najprostszy aminokwas"), ("glukoza", "cukier prosty"), ("sacharoza", "dwucukier z buraków i trzciny"),
                                ("skrobia", "wielocukier zapasowy roślin"), ("celuloza", "wielocukier budujący ściany komórek roślin"), ("stearynian sodu", "mydło"), ("metanol", "trujący alkohol")],
            "Czym jest {k}?", "Który związek to {v}?"),
           ("Wykrywanie i właściwości", [("skrobia z płynem Lugola", "granatowe zabarwienie"), ("białko ze stężonym kwasem azotowym(V)", "żółte zabarwienie (reakcja ksantoproteinowa)"),
                                         ("glukoza w próbie Trommera", "ceglastoczerwony osad"), ("alkeny z wodą bromową", "odbarwienie roztworu"), ("białko podczas ogrzewania", "ścinanie się (denaturacja)"),
                                         ("mydło w twardej wodzie", "osad i słabe pienienie"), ("tłuszcz na bibule", "tłusta, półprzezroczysta plama"), ("kwas octowy z papierkiem uniwersalnym", "czerwone zabarwienie")],
            "Co obserwujemy: {k}?", "W jakim doświadczeniu obserwujemy: {v}?"),
           ("Grupy związków", {"alkohole": ["metanol", "etanol", "glicerol", "propanol"], "kwasy karboksylowe": ["kwas octowy", "kwas mrówkowy", "kwas stearynowy", "kwas oleinowy"],
                               "cukry": ["glukoza", "fruktoza", "sacharoza", "skrobia", "celuloza"], "estry": ["octan etylu", "tłuszcze", "woski"]})],
          ["Etanol ma grupę –OH.", "Kwas octowy ma grupę –COOH.", "Estry powstają z kwasu i alkoholu.", "Mydła to sole kwasów tłuszczowych.", "Białka zbudowane są z aminokwasów.",
           "Skrobia barwi płyn Lugola na granatowo.", "Metanol jest trujący.", "Oleje roślinne są zwykle ciekłe."],
          [("Etanol ma odczyn zasadowy.", "Roztwór etanolu jest obojętny."), ("Estry powstają z dwóch alkoholi.", "Estry powstają z kwasu i alkoholu."),
           ("Glukoza to wielocukier.", "Glukoza to cukier prosty."), ("Białka zbudowane są z glukozy.", "Białka zbudowane są z aminokwasów."),
           ("Metanol można bezpiecznie pić.", "Metanol jest silnie trujący."), ("Wszystkie tłuszcze są stałe.", "Oleje roślinne są ciekłe."),
           ("Mydło to ester.", "Mydło to sól kwasu tłuszczowego."), ("Denaturacja białka jest odwracalna.", "Denaturacja jest nieodwracalna.")],
          "pochodnych węglowodorów", "matter"),
        H("FI", "prad-elektryczny-i-magnetyzm", "Prąd elektryczny i magnetyzm", "Prąd i magnetyzm",
          "Ładunek elektryczny, napięcie i natężenie prądu, prawo Ohma, łączenie oporników, praca i moc prądu, pole magnetyczne magnesu i przewodnika z prądem, elektromagnes, silnik, indukcja elektromagnetyczna, prądnica.",
          "prawo Ohma, łączenie oporników, moc prądu, pole magnetyczne i indukcja",
          "R = U : I", "Zmienne pole magnetyczne wytwarza prąd.",
          ["Prawo Ohma: natężenie prądu jest proporcjonalne do napięcia, I = U : R. Moc prądu P = U · I, a energia E = P · t.",
           "Przy łączeniu szeregowym opory dodajemy. Przy równoległym opór zastępczy jest mniejszy od każdego z oporów.",
           "Wokół przewodnika z prądem powstaje pole magnetyczne – tak działa elektromagnes i silnik elektryczny. Zmiana pola magnetycznego w zwojnicy wytwarza prąd indukcyjny – tak działa prądnica."],
          [("U = 12 V, R = 4 Ω", ["I = 12 : 4"], "3 A"), ("4 Ω i 4 Ω równolegle", ["4 · 4 : (4 + 4)"], "2 Ω")],
          [("Przy połączeniu równoległym opory dodaję", "Dodajemy opory przy połączeniu szeregowym"), ("Magnes przyciąga wszystkie metale", "Przyciąga tylko ferromagnetyki: żelazo, nikiel, kobalt")],
          [("Dlaczego w domu gniazdka łączy się równolegle?", "Każde urządzenie dostaje to samo napięcie 230 V i działa niezależnie od innych."),
           ("Jak działa transformator?", "Zmienny prąd w uzwojeniu pierwotnym wytwarza zmienne pole magnetyczne, które indukuje napięcie w uzwojeniu wtórnym.")],
          [("Wielkości elektryczne", [("napięcie", "wolt (V)"), ("natężenie prądu", "amper (A)"), ("opór elektryczny", "om (Ω)"), ("moc prądu", "wat (W)"), ("ładunek elektryczny", "kulomb (C)"),
                                      ("energia elektryczna w rachunkach", "kilowatogodzina (kWh)"), ("częstotliwość prądu w sieci", "herc (Hz)"), ("indukcja magnetyczna", "tesla (T)")],
            "W jakiej jednostce mierzy się {k}?", "Jaką wielkość mierzy się w jednostce {v}?"),
           ("Urządzenia i zjawiska", [("elektromagnes", "pole magnetyczne prądu w zwojnicy z rdzeniem"), ("silnik elektryczny", "obrót zwojnicy z prądem w polu magnetycznym"),
                                      ("prądnica", "indukcja prądu przy obracaniu zwojnicy w polu magnetycznym"), ("transformator", "zmiana napięcia prądu przemiennego"), ("kompas", "ustawianie się igły magnetycznej w polu Ziemi"),
                                      ("bezpiecznik", "przerywanie obwodu przy zbyt dużym prądzie"), ("żarówka", "świecenie rozgrzanego prądem włókna"), ("piorunochron", "odprowadzanie ładunku pioruna do ziemi")],
            "Na jakim zjawisku opiera się działanie: {k}?", "Które urządzenie działa dzięki: {v}?"),
           ("Materiały", {"przewodniki": ["miedź", "srebro", "aluminium", "grafit", "woda z solą"], "izolatory": ["guma", "szkło", "porcelana", "plastik", "suche drewno"], "ferromagnetyki": ["żelazo", "nikiel", "kobalt", "stal"]})],
          ["I = U : R.", "Przy połączeniu szeregowym opory dodajemy.", "Moc prądu P = U · I.", "Wokół przewodnika z prądem jest pole magnetyczne.", "Prądnica działa dzięki indukcji.",
           "Miedź dobrze przewodzi prąd.", "Gniazdka w domu są połączone równolegle.", "Żelazo jest ferromagnetykiem."],
          [("Przy połączeniu równoległym opory dodajemy.", "Dodajemy przy szeregowym; przy równoległym opór maleje."), ("Napięcie mierzymy w amperach.", "Napięcie mierzymy w woltach."),
           ("Magnes przyciąga aluminium.", "Aluminium nie jest ferromagnetykiem."), ("Guma dobrze przewodzi prąd.", "Guma jest izolatorem."),
           ("Silnik zamienia ruch na prąd.", "Silnik zamienia prąd na ruch; odwrotnie działa prądnica."), ("Bezpiecznik zwiększa natężenie prądu.", "Bezpiecznik przerywa obwód przy zbyt dużym prądzie."),
           ("Opór mierzymy w watach.", "Opór mierzymy w omach."), ("Stały magnes w nieruchomej zwojnicy wytwarza prąd.", "Prąd indukuje się tylko przy zmianie pola magnetycznego.")],
          "prądzie i magnetyzmie", "energy", calc=c_obwod),
        H("FI", "fale-swiatlo-i-fizyka-jadrowa", "Fale, światło i fizyka jądrowa", "Fale i fizyka jądrowa",
          "Ruch drgający i fale mechaniczne, dźwięk, fale elektromagnetyczne i ich widmo, odbicie i załamanie światła, soczewki, budowa jądra atomowego, promieniowanie jądrowe, rozpad promieniotwórczy, energetyka jądrowa.",
          "fale i dźwięk, widmo elektromagnetyczne, światło, promieniowanie jądrowe",
          "v = λ · f", "Po okresie połowicznego rozpadu zostaje połowa jąder.",
          ["Fala przenosi energię bez przenoszenia materii. Prędkość fali v = λ · f, gdzie λ to długość fali, a f – częstotliwość.",
           "Fale elektromagnetyczne (radiowe, mikrofale, podczerwień, światło, ultrafiolet, rentgenowskie, gamma) rozchodzą się w próżni z prędkością 3 · 10⁸ m/s.",
           "Jądra niektórych izotopów są nietrwałe i emitują promieniowanie alfa, beta lub gamma. Czas połowicznego rozpadu to czas, po którym rozpada się połowa jąder."],
          [("f = 440 Hz w powietrzu", ["λ = 340 : 440"], "około 0,77 m"), ("80 g, 3 okresy połowicznego rozpadu", ["80 : 2 : 2 : 2"], "10 g")],
          [("Dźwięk rozchodzi się w próżni", "Dźwięk potrzebuje ośrodka; w próżni się nie rozchodzi"), ("Promieniowanie gamma ma ładunek", "Gamma to fala elektromagnetyczna bez ładunku")],
          [("Dlaczego niebo jest niebieskie?", "Światło niebieskie jest silniej rozpraszane w atmosferze niż czerwone."),
           ("Jak chronić się przed promieniowaniem?", "Zwiększając odległość od źródła, skracając czas i stosując osłony, np. ołów lub beton.")],
          [("Widmo elektromagnetyczne", [("fale radiowe", "radio i telewizja"), ("mikrofale", "kuchenka mikrofalowa i telefonia"), ("podczerwień", "kamera termowizyjna i pilot"), ("światło widzialne", "widzenie barw"),
                                         ("ultrafiolet", "opalanie i sterylizacja"), ("promieniowanie rentgenowskie", "prześwietlanie kości"), ("promieniowanie gamma", "niszczenie komórek nowotworowych")],
            "Do czego wykorzystuje się {k}?", "Jakie promieniowanie wykorzystuje się w zastosowaniu: {v}?"),
           ("Promieniowanie jądrowe", [("promieniowanie alfa", "jądra helu, zatrzymuje je kartka papieru"), ("promieniowanie beta", "elektrony, zatrzymuje je cienka blacha aluminiowa"),
                                       ("promieniowanie gamma", "fala elektromagnetyczna, osłabia ją gruba warstwa ołowiu"), ("czas połowicznego rozpadu", "czas, po którym rozpada się połowa jąder"),
                                       ("rozszczepienie jądra", "podział ciężkiego jądra na lżejsze z wydzieleniem energii"), ("synteza termojądrowa", "łączenie lekkich jąder, źródło energii Słońca"),
                                       ("izotop promieniotwórczy", "odmiana pierwiastka o nietrwałym jądrze"), ("datowanie radiowęglowe", "określanie wieku szczątków na podstawie węgla-14")],
            "Czym jest {k}?", "Które pojęcie to {v}?"),
           ("Zjawiska falowe", {"odbicie": ["echo", "obraz w lustrze", "działanie peryskopu"], "załamanie": ["łyżeczka „złamana” w szklance wody", "działanie soczewki", "tęcza po deszczu"],
                                "dyfrakcja i interferencja": ["barwne plamy na bańce mydlanej", "ugięcie fali na szczelinie", "słyszenie dźwięku zza rogu budynku"]})],
          ["Fala przenosi energię, a nie materię.", "Dźwięk nie rozchodzi się w próżni.", "Światło w próżni ma prędkość 3 · 10⁸ m/s.", "Promieniowanie alfa zatrzymuje kartka papieru.", "Słońce świeci dzięki syntezie termojądrowej.",
           "Promieniowanie rentgenowskie służy do prześwietleń.", "Echo to odbicie dźwięku.", "Tęcza powstaje dzięki załamaniu światła."],
          [("Dźwięk rozchodzi się w próżni.", "Dźwięk potrzebuje ośrodka."), ("Promieniowanie gamma zatrzymuje kartka papieru.", "Kartka zatrzymuje promieniowanie alfa."),
           ("Fala przenosi materię.", "Fala przenosi energię."), ("Elektrownie jądrowe wykorzystują syntezę termojądrową.", "Wykorzystują rozszczepienie jąder."),
           ("Ultrafiolet służy do prześwietlania kości.", "Do tego służy promieniowanie rentgenowskie."), ("Echo to załamanie dźwięku.", "Echo to odbicie dźwięku."),
           ("Po okresie połowicznego rozpadu nic nie zostaje.", "Zostaje połowa jąder."), ("Mikrofale to rodzaj dźwięku.", "Mikrofale to fale elektromagnetyczne.")],
          "falach i promieniowaniu", "waves-and-light", calc=c_fale),
        H("GE", "rolnictwo-przemysl-i-uslugi", "Rolnictwo, przemysł i usługi na świecie", "Rolnictwo, przemysł i usługi",
          "Czynniki rozwoju rolnictwa, uprawy i chów zwierząt na świecie, przemysł i jego lokalizacja, źródła energii, usługi, transport, turystyka, globalizacja i podział na kraje o różnym poziomie rozwoju.",
          "rolnictwo, przemysł, energia, usługi, transport i globalizacja",
          "Sektory: rolnictwo, przemysł, usługi", "W krajach wysoko rozwiniętych dominują usługi.",
          ["Rolnictwo zależy od czynników przyrodniczych (klimat, gleby, ukształtowanie) i pozaprzyrodniczych (technika, rynek, polityka). Plony podajemy w decytonach z hektara (dt/ha).",
           "Przemysł lokalizuje się blisko surowców, rynku zbytu, siły roboczej lub dróg transportu. Nowoczesne gałęzie (np. elektronika) wybierają miejsca z wykwalifikowaną kadrą.",
           "Gospodarkę dzielimy na trzy sektory: rolnictwo (I), przemysł (II) i usługi (III). W krajach wysoko rozwiniętych najwięcej osób pracuje w usługach."],
          [("40 t pszenicy z 8 ha", ["40 t = 400 dt", "400 : 8"], "50 dt/ha"), ("Dolina Krzemowa", ["blisko uczelni"], "przemysł zaawansowanych technologii")],
          [("Plony to cały zbiór", "Plony to zbiór z jednego hektara"), ("Najwięcej ludzi pracuje w przemyśle w krajach bogatych", "W krajach bogatych dominuje sektor usług")],
          [("Co to jest globalizacja?", "Proces łączenia się gospodarek, kultur i społeczeństw świata, np. przez handel, internet i międzynarodowe firmy."),
           ("Dlaczego odnawialne źródła energii są ważne?", "Nie wyczerpują się i mniej zanieczyszczają środowisko niż węgiel czy ropa.")],
          [("Uprawy i regiony", [("ryż", "Azja Południowo-Wschodnia, ciepło i bardzo wilgotno"), ("kawa", "wyżyny strefy międzyzwrotnikowej, np. Brazylia"), ("kakaowiec", "wilgotne tropiki Afryki Zachodniej"),
                                  ("herbata", "zbocza górskie w Indiach, Chinach i na Sri Lance"), ("oliwka", "kraje śródziemnomorskie"), ("bawełna", "ciepłe obszary z nawadnianiem"),
                                  ("trzcina cukrowa", "strefa międzyzwrotnikowa, Brazylia i Indie"), ("żyto", "chłodniejsze obszary strefy umiarkowanej, np. Polska")],
            "Gdzie najczęściej uprawia się {k}?", "Która roślina jest typowa dla obszaru: {v}?"),
           ("Źródła energii", [("węgiel kamienny", "nieodnawialne paliwo kopalne"), ("ropa naftowa", "paliwo do silników i surowiec chemiczny"), ("gaz ziemny", "paliwo kopalne o najmniejszej emisji CO₂ przy spalaniu"),
                               ("energia słoneczna", "odnawialna, panele fotowoltaiczne"), ("energia wiatru", "odnawialna, turbiny wiatrowe"), ("energia wody", "odnawialna, elektrownie na rzekach i zaporach"),
                               ("energia geotermalna", "odnawialna, ciepło z wnętrza Ziemi"), ("energia jądrowa", "rozszczepienie uranu w reaktorze")], "Czym charakteryzuje się {k}?", "Które źródło energii to {v}?"),
           ("Sektory gospodarki", {"rolnictwo (sektor I)": ["uprawa zbóż", "hodowla bydła", "rybołówstwo", "leśnictwo"], "przemysł (sektor II)": ["produkcja samochodów", "hutnictwo", "elektrownia", "budownictwo"],
                                   "usługi (sektor III)": ["handel", "turystyka", "edukacja", "bankowość", "transport"]})],
          ["Plony podajemy w dt/ha.", "Ryż wymaga ciepła i dużej wilgotności.", "Kawa pochodzi z obszarów międzyzwrotnikowych.", "Węgiel kamienny jest nieodnawialny.", "W krajach bogatych dominują usługi.",
           "Turystyka należy do usług.", "Energia wiatru jest odnawialna.", "Oliwki uprawia się nad Morzem Śródziemnym."],
          [("Węgiel kamienny jest odnawialny.", "Węgiel jest nieodnawialnym paliwem kopalnym."), ("W krajach bogatych najwięcej osób pracuje w rolnictwie.", "Najwięcej pracuje w usługach."),
           ("Kawa rośnie w tundrze.", "Kawa rośnie w strefie międzyzwrotnikowej."), ("Rybołówstwo to przemysł.", "Rybołówstwo należy do rolnictwa."), ("Turystyka to przemysł.", "Turystyka należy do usług."),
           ("Energia słoneczna jest nieodnawialna.", "Jest odnawialna."), ("Plony to cały zbiór gospodarstwa.", "Plony to zbiór z hektara."), ("Ryż uprawia się głównie na pustyniach.", "Ryż wymaga dużo wody.")],
          "gospodarce świata", "earths-systems", calc=c_gosp),
        H("GE", "srodowisko-i-gospodarka-polski", "Środowisko przyrodnicze i gospodarka Polski", "Środowisko i gospodarka Polski",
          "Położenie Polski, ukształtowanie powierzchni i budowa geologiczna, klimat, wody, gleby i lasy, zasoby naturalne, rolnictwo, przemysł i energetyka, transport, turystyka, ochrona środowiska w Polsce.",
          "krainy geograficzne, klimat, surowce, rolnictwo, przemysł i turystyka Polski",
          "Polska leży w klimacie przejściowym", "Rzeźbę północnej Polski ukształtował lądolód.",
          ["Polska leży w Europie Środkowej, w strefie klimatu umiarkowanego przejściowego – ścierają się wpływy oceaniczne i kontynentalne.",
           "Na północy rzeźba jest polodowcowa (pojezierza, moreny), w środku – niziny, na południu wyżyny i góry: Sudety, Karpaty z Tatrami (Rysy 2499 m).",
           "Ważne surowce to węgiel kamienny (Górny Śląsk), węgiel brunatny (Bełchatów), miedź (Legnicko-Głogowski Okręg Miedziowy), siarka i sól. Rośnie udział energii odnawialnej."],
          [("Gdzie leży największa elektrownia na węgiel brunatny?", ["Kopalnia odkrywkowa w łódzkim"], "w Bełchatowie"), ("Najwyższy szczyt Polski", ["Tatry Wysokie"], "Rysy, 2499 m n.p.m.")],
          [("Najwyższy szczyt Polski to Śnieżka", "Najwyższe są Rysy (2499 m); Śnieżka (1603 m) to szczyt Sudetów"), ("Polska ma klimat oceaniczny", "Polska ma klimat umiarkowany przejściowy")],
          [("Dlaczego na Pomorzu są jeziora?", "Pozostawił je lądolód skandynawski, który topniejąc utworzył rynny i zagłębienia."),
           ("Jakie są parki narodowe w Polsce?", "Jest ich 23, np. Tatrzański, Białowieski, Biebrzański, Słowiński, Kampinoski.")],
          [("Surowce i miejsca", [("węgiel kamienny", "Górnośląskie Zagłębie Węglowe"), ("węgiel brunatny", "okolice Bełchatowa i Turowa"), ("rudy miedzi", "Legnicko-Głogowski Okręg Miedziowy"),
                                  ("sól kamienna", "Wieliczka i Bochnia"), ("siarka", "okolice Tarnobrzega"), ("bursztyn", "wybrzeże Bałtyku"), ("gaz ziemny", "Podkarpacie i Niż Polski"), ("rudy cynku i ołowiu", "okolice Olkusza")],
            "Gdzie w Polsce występuje {k}?", "Jaki surowiec występuje w miejscu: {v}?"),
           ("Parki narodowe i krainy", [("Tatrzański Park Narodowy", "najwyższe góry Polski"), ("Białowieski Park Narodowy", "puszcza z żubrami"), ("Słowiński Park Narodowy", "ruchome wydmy nad Bałtykiem"),
                                        ("Biebrzański Park Narodowy", "największe w Polsce bagna i torfowiska"), ("Karkonoski Park Narodowy", "najwyższa część Sudetów ze Śnieżką"), ("Ojcowski Park Narodowy", "wapienne skałki i jaskinie Jury"),
                                        ("Wigierski Park Narodowy", "jeziora Pojezierza Suwalskiego"), ("Kampinoski Park Narodowy", "puszcza i wydmy przy Warszawie")],
            "Co chroni {k}?", "Który park narodowy chroni: {v}?"),
           ("Krainy i rzeźba", {"rzeźba polodowcowa": ["Pojezierze Mazurskie", "Pojezierze Pomorskie", "Pojezierze Wielkopolskie"], "wyżyny": ["Wyżyna Lubelska", "Wyżyna Krakowsko-Częstochowska", "Wyżyna Śląska"],
                                "góry": ["Tatry", "Bieszczady", "Karkonosze", "Pieniny", "Góry Świętokrzyskie"]})],
          ["Polska ma klimat umiarkowany przejściowy.", "Rysy to najwyższy szczyt Polski.", "Pojezierza powstały dzięki lądolodowi.", "Węgiel brunatny wydobywa się koło Bełchatowa.",
           "Miedź wydobywa się na Dolnym Śląsku.", "W Białowieży żyją żubry.", "Ruchome wydmy chroni Słowiński Park Narodowy.", "Tatry leżą w Karpatach."],
          [("Najwyższy szczyt Polski to Śnieżka.", "Najwyższe są Rysy."), ("Polska ma klimat oceaniczny.", "Polska ma klimat umiarkowany przejściowy."), ("Miedź wydobywa się w Wieliczce.", "W Wieliczce jest sól, miedź – w okolicach Legnicy i Głogowa."),
           ("Pojezierza powstały dzięki wulkanom.", "Ukształtował je lądolód."), ("Żubry żyją w Tatrach.", "Żubry żyją w Puszczy Białowieskiej."), ("Tatry leżą w Sudetach.", "Tatry leżą w Karpatach."),
           ("Bursztyn występuje w górach.", "Bursztyn występuje nad Bałtykiem."), ("Bieszczady to wyżyna.", "Bieszczady to góry.")],
          "Polsce", "earths-systems"),
    ]
