# -*- coding: utf-8 -*-
"""Polska / biologia, chemia, fizyka i geografia, klasy 7–8（podstawa programowa, klasy VII–VIII）"""
from pl_sci import H, nq, num


def UNITS(grade):
    return {"klasa-7": K7, "klasa-8": K8}[grade]()


# ------------------------------------------------------------ obliczenia
def c_gestosc(R):
    rows = [("woda", 1.0), ("aluminium", 2.7), ("żelazo", 7.9), ("miedź", 8.9), ("ołów", 11.3), ("lód", 0.92), ("olej", 0.9), ("złoto", 19.3)]
    name, d = R.choice(rows)
    r = R.random()
    if r < 0.5:
        V = R.choice([10, 20, 50, 100, 200, 250, 500])
        m = d * V
        return nq("Gęstość substancji %s to %s g/cm³. Jaką masę ma %d cm³ tej substancji?" % (name, num(d), V), m, [V / d, d + V, m * 10], "g",
                  "m = d · V = %s · %d = <b>%s g</b>." % (num(d), V, num(m)))
    V = R.choice([5, 10, 20, 25, 40, 50])
    m = d * V
    return nq("Próbka ma masę %s g i objętość %d cm³. Jaka jest jej gęstość?" % (num(m), V), d, [m * V, V / m, d * 10], "g/cm³",
              "d = m : V = %s : %d = <b>%s g/cm³</b>. To %s." % (num(m), V, num(d), name))


EL = [("H", 1, 1, "wodór"), ("He", 2, 4, "hel"), ("C", 6, 12, "węgiel"), ("N", 7, 14, "azot"), ("O", 8, 16, "tlen"), ("Na", 11, 23, "sód"), ("Mg", 12, 24, "magnez"),
      ("Al", 13, 27, "glin"), ("S", 16, 32, "siarka"), ("Cl", 17, 35, "chlor"), ("K", 19, 39, "potas"), ("Ca", 20, 40, "wapń"), ("F", 9, 19, "fluor"), ("Ne", 10, 20, "neon"), ("P", 15, 31, "fosfor")]


def c_atom(R):
    sym, Z, A, name = R.choice(EL)
    r = R.random()
    if r < 0.35:
        return nq("Atom %s (%s) ma liczbę atomową Z = %d i liczbę masową A = %d. Ile ma neutronów?" % (name, sym, Z, A), A - Z, [A, Z, A + Z], "",
                  "Liczba neutronów = A − Z = %d − %d = <b>%d</b>." % (A, Z, A - Z))
    if r < 0.7:
        return nq("Ile elektronów ma obojętny atom %s (Z = %d)?" % (name, Z), Z, [A, A - Z if A - Z != Z else A + 1, Z + 2], "",
                  "W obojętnym atomie liczba elektronów równa się liczbie protonów, czyli Z = <b>%d</b>." % Z)
    return nq("Ile protonów ma jądro atomu %s (%s)?" % (name, sym), Z, [A, A - Z if A - Z != Z else Z + 1, Z + 1], "", "Liczba protonów to liczba atomowa: <b>%d</b>." % Z)


def c_ruch(R):
    r = R.random()
    if r < 0.4:
        v = R.choice([2, 4, 5, 10, 12, 15, 20, 25, 30])
        t = R.choice([4, 5, 8, 10, 20, 30, 60])
        return nq("Ciało porusza się ruchem jednostajnym z prędkością %d m/s przez %d s. Jaką drogę przebędzie?" % (v, t), v * t, [v + t, v * t * 10, v * t / 2.0], "m",
                  "s = v · t = %d · %d = <b>%d m</b>." % (v, t, v * t))
    if r < 0.7:
        s = R.choice([100, 200, 400, 600, 1000, 1500, 3000])
        t = R.choice([10, 20, 25, 40, 50, 100, 200])
        v = s / float(t)
        return nq("Rowerzysta przejechał %s m w %d s. Jaka była jego średnia prędkość?" % (num(s), t), v, [s * t, v * 3.6, v + 5], "m/s",
                  "v = s : t = %s : %d = <b>%s m/s</b>." % (num(s), t, num(v)))
    v = R.choice([18, 36, 54, 72, 90, 108, 126, 144])
    return nq("Samochód jedzie z prędkością %d km/h. Ile to metrów na sekundę?" % v, v / 3.6, [v * 3.6, v / 10.0, v / 3.6 + 5], "m/s",
              "Dzielimy przez 3,6: %d : 3,6 = <b>%s m/s</b>." % (v, num(v / 3.6)))


def c_sila(R):
    r = R.random()
    if r < 0.4:
        m = R.choice([2, 5, 10, 20, 50, 80, 100, 1000])
        a = R.choice([0.5, 1, 2, 3, 4, 5])
        F = m * a
        return nq("Na ciało o masie %d kg działa siła wypadkowa nadająca mu przyspieszenie %s m/s². Jaka jest ta siła?" % (m, num(a)), F, [m / a, m + a, F * 10], "N",
                  "F = m · a = %d · %s = <b>%s N</b>." % (m, num(a), num(F)))
    if r < 0.7:
        m = R.choice([0.5, 1, 2, 5, 10, 40, 60, 75])
        return nq("Jaki ciężar ma ciało o masie %s kg? Przyjmij g = 10 N/kg." % num(m), m * 10, [m, m / 10.0, m * 100], "N", "F = m · g = %s · 10 = <b>%s N</b>." % (num(m), num(m * 10)))
    F = R.choice([10, 20, 50, 100, 200, 500])
    m = R.choice([2, 4, 5, 10, 20, 25])
    return nq("Siła %d N działa na wózek o masie %d kg. Jakie przyspieszenie uzyska wózek?" % (F, m), F / float(m), [F * m, m / float(F), F / float(m) + 2], "m/s²",
              "a = F : m = %d : %d = <b>%s m/s²</b>." % (F, m, num(F / float(m))))


def c_praca(R):
    r = R.random()
    if r < 0.3:
        F = R.choice([10, 20, 50, 100, 200, 500])
        s = R.choice([2, 3, 5, 10, 20, 50])
        return nq("Siła %d N przesunęła skrzynię o %d m w kierunku działania siły. Jaką pracę wykonała?" % (F, s), F * s, [F + s, F / float(s), F * s * 10], "J",
                  "W = F · s = %d · %d = <b>%s J</b>." % (F, s, num(F * s)))
    if r < 0.55:
        W = R.choice([600, 1200, 1800, 3000, 6000, 12000])
        t = R.choice([10, 20, 30, 60, 120])
        return nq("Silnik wykonał pracę %s J w czasie %d s. Jaka jest jego moc?" % (num(W), t), W / float(t), [W * t, t / float(W) * 1000, W / float(t) * 2], "W",
                  "P = W : t = %s : %d = <b>%s W</b>." % (num(W), t, num(W / float(t))))
    if r < 0.8:
        m = R.choice([1, 2, 5, 10, 20, 50])
        h = R.choice([2, 3, 5, 10, 20])
        return nq("Ile wynosi energia potencjalna ciężkości ciała o masie %d kg na wysokości %d m? Przyjmij g = 10 N/kg." % (m, h), m * 10 * h, [m * h, m * 10 + h, m * 100 * h], "J",
                  "Ep = m · g · h = %d · 10 · %d = <b>%s J</b>." % (m, h, num(m * 10 * h)))
    m = R.choice([1, 2, 4, 10, 50])
    v = R.choice([2, 4, 6, 10, 20])
    return nq("Oblicz energię kinetyczną ciała o masie %d kg poruszającego się z prędkością %d m/s." % (m, v), m * v * v / 2.0, [m * v, m * v * v, m * v / 2.0], "J",
              "Ek = m · v² : 2 = %d · %d : 2 = <b>%s J</b>." % (m, v * v, num(m * v * v / 2.0)))


def c_prad(R):
    r = R.random()
    if r < 0.35:
        U = R.choice([3, 4.5, 6, 9, 12, 24, 230])
        I = R.choice([0.1, 0.2, 0.5, 1, 2, 3])
        Rr = U / I
        return nq("Przez opornik płynie prąd %s A przy napięciu %s V. Jaki jest jego opór?" % (num(I), num(U)), Rr, [U * I, I / U, Rr * 2], "Ω",
                  "R = U : I = %s : %s = <b>%s Ω</b>." % (num(U), num(I), num(Rr)))
    if r < 0.65:
        U = R.choice([6, 12, 230])
        I = R.choice([0.5, 1, 2, 4, 5, 10])
        return nq("Urządzenie podłączone do napięcia %d V pobiera prąd %s A. Jaka jest jego moc?" % (U, num(I)), U * I, [U / I, U + I, U * I * 10], "W",
                  "P = U · I = %d · %s = <b>%s W</b>." % (U, num(I), num(U * I)))
    P = R.choice([100, 500, 1000, 2000, 2500])
    t = R.choice([1, 2, 3, 5, 10])
    return nq("Czajnik o mocy %s W pracuje %d h. Ile kilowatogodzin energii zużyje?" % (num(P), t), P * t / 1000.0, [P * t, P / 1000.0, P * t / 100.0], "kWh",
              "E = P · t = %s kW · %d h = <b>%s kWh</b>." % (num(P / 1000.0), t, num(P * t / 1000.0)))


def c_fale(R):
    r = R.random()
    if r < 0.4:
        f = R.choice([2, 5, 10, 50, 100, 440, 1000])
        lam = R.choice([0.5, 1, 2, 3, 0.34, 0.8])
        return nq("Fala ma długość %s m i częstotliwość %d Hz. Z jaką prędkością się rozchodzi?" % (num(lam), f), lam * f, [lam / f, f / lam, lam * f * 10], "m/s",
                  "v = λ · f = %s · %d = <b>%s m/s</b>." % (num(lam), f, num(lam * f)))
    if r < 0.7:
        T = R.choice([0.1, 0.2, 0.5, 1, 2, 4, 0.25])
        return nq("Wahadło wykonuje jedno pełne drganie w czasie %s s. Jaka jest częstotliwość drgań?" % num(T), 1 / T, [T, 2 / T, 1 / T + 1], "Hz",
                  "f = 1 : T = 1 : %s = <b>%s Hz</b>." % (num(T), num(1 / T)))
    t = R.choice([2, 3, 4, 5, 6, 9])
    return nq("Grzmot usłyszeliśmy %d s po błyskawicy. Jak daleko jest burza? Prędkość dźwięku w powietrzu to około 340 m/s." % t, 340 * t, [340.0 / t, 340 + t, 34 * t], "m",
              "s = v · t = 340 · %d = <b>%s m</b>." % (t, num(340 * t)))


MASY = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 64}
ZW = [("H₂O", {"H": 2, "O": 1}, "woda"), ("CO₂", {"C": 1, "O": 2}, "tlenek węgla(IV)"), ("NaCl", {"Na": 1, "Cl": 1}, "chlorek sodu"), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}, "węglan wapnia"),
      ("H₂SO₄", {"H": 2, "S": 1, "O": 4}, "kwas siarkowy(VI)"), ("NaOH", {"Na": 1, "O": 1, "H": 1}, "wodorotlenek sodu"), ("CH₄", {"C": 1, "H": 4}, "metan"), ("NH₃", {"N": 1, "H": 3}, "amoniak"),
      ("MgO", {"Mg": 1, "O": 1}, "tlenek magnezu"), ("HNO₃", {"H": 1, "N": 1, "O": 3}, "kwas azotowy(V)"), ("C₂H₅OH", {"C": 2, "H": 6, "O": 1}, "etanol"), ("KOH", {"K": 1, "O": 1, "H": 1}, "wodorotlenek potasu"),
      ("CuO", {"Cu": 1, "O": 1}, "tlenek miedzi(II)"), ("Ca(OH)₂", {"Ca": 1, "O": 2, "H": 2}, "wodorotlenek wapnia"), ("Fe₂O₃", {"Fe": 2, "O": 3}, "tlenek żelaza(III)")]


def c_chem(R):
    r = R.random()
    if r < 0.5:
        f, d, name = R.choice(ZW)
        m = sum(MASY[e] * k for e, k in d.items())
        wr = [sum(MASY[e] for e in d), m + 16, m - 1 if m > 2 else m + 2, sum(MASY[e] * k for e, k in d.items() if e != "H") or m + 4]
        return nq("Oblicz masę cząsteczkową związku %s (%s). Masy atomowe: %s." % (f, name, ", ".join("%s = %s u" % (e, num(MASY[e])) for e in d)), m, wr, "u",
                  "%s = <b>%s u</b>." % (" + ".join("%d · %s" % (k, num(MASY[e])) if k > 1 else num(MASY[e]) for e, k in d.items()), num(m)))
    ms = R.choice([5, 10, 20, 25, 30, 40, 50])
    mw = R.choice([45, 80, 90, 150, 170, 200, 450])
    cp = ms * 100.0 / (ms + mw)
    if abs(cp - round(cp, 1)) > 1e-9:
        return None
    return nq("W %d g wody rozpuszczono %d g soli. Jakie jest stężenie procentowe roztworu?" % (mw, ms), cp, [ms * 100.0 / mw, ms + mw, cp * 2], "%",
              "Cp = ms : mr · 100%% = %d : %d · 100%% = <b>%s%%</b>." % (ms, ms + mw, num(cp)))


def c_gen(R):
    r = R.random()
    if r < 0.5:
        n = R.choice([40, 80, 100, 120, 200, 400])
        cross, frac, opis = R.choice([("Aa × Aa", 0.75, "z cechą dominującą"), ("Aa × Aa", 0.25, "z cechą recesywną"), ("Aa × aa", 0.5, "z cechą recesywną"), ("AA × aa", 1.0, "z cechą dominującą")])
        v = n * frac
        return nq("Krzyżujemy %s. Ilu potomków %s spodziewamy się wśród %d?" % (cross, opis, n), v, [n * (1 - frac) if frac != 0.5 else n * 0.25, n, n * frac / 2], "",
                  "Z szachownicy Punnetta: %s potomstwa, czyli %s · %d = <b>%s</b>." % (num(frac * 100) + "%", num(frac), n, num(v)))
    p = R.choice([25, 50, 75])
    n = R.choice([4, 8, 12, 20])
    return nq("Prawdopodobieństwo urodzenia dziecka z daną cechą wynosi %d%%. Ilu dzieci z tą cechą można się spodziewać wśród %d?" % (p, n), n * p / 100.0, [n * (100 - p) / 100.0, n, p / 10.0], "",
              "%d%% z %d = <b>%s</b>." % (p, n, num(n * p / 100.0)))


# ------------------------------------------------------------ klasa 7
def K7():
    return [
        H("BI", "uklad-pokarmowy-i-odzywianie", "Układ pokarmowy i odżywianie", "Układ pokarmowy",
          "Składniki pokarmowe i ich znaczenie, budowa i funkcje układu pokarmowego, trawienie i wchłanianie, zasady zdrowego odżywiania, choroby układu pokarmowego.",
          "składniki pokarmowe, narządy układu pokarmowego, enzymy i zdrowa dieta",
          "Trawienie rozkłada pokarm na proste związki", "Wchłanianie zachodzi głównie w jelicie cienkim.",
          ["Pokarm zawiera białka, cukry (węglowodany), tłuszcze, witaminy, sole mineralne i wodę. Białka budują ciało, cukry i tłuszcze dają energię.",
           "Trawienie zaczyna się w jamie ustnej (ślina), dalej w żołądku (sok żołądkowy) i w jelicie cienkim, gdzie składniki są wchłaniane do krwi.",
           "Wątroba wytwarza żółć, która rozdrabnia tłuszcze. Trzustka wydziela sok trzustkowy z enzymami."],
          [("Gdzie zaczyna się trawienie skrobi?", ["W ślinie jest enzym amylaza."], "w jamie ustnej"), ("Który składnik jest głównym materiałem budulcowym?", ["Z niego są mięśnie."], "białko")],
          [("Trawienie białek zaczyna się w jamie ustnej", "Białka zaczynają być trawione w żołądku"), ("Witaminy dostarczają energii", "Witaminy regulują procesy życiowe, energii dostarczają cukry i tłuszcze")],
          [("Co to jest błonnik?", "To niestrawiony składnik roślin (warzywa, kasze, pieczywo razowe). Pomaga w pracy jelit."),
           ("Dlaczego brak witaminy C szkodzi?", "Niedobór witaminy C osłabia odporność, a długotrwały powoduje szkorbut – krwawienie dziąseł.")],
          [("Narządy układu pokarmowego", [("jama ustna", "rozdrabnianie pokarmu i trawienie skrobi"), ("przełyk", "transport pokarmu do żołądka"), ("żołądek", "trawienie białek w kwaśnym środowisku"),
                                           ("jelito cienkie", "trawienie i wchłanianie składników do krwi"), ("jelito grube", "wchłanianie wody i formowanie kału"), ("wątroba", "wytwarzanie żółci"),
                                           ("trzustka", "wydzielanie soku trawiennego z enzymami")], "Jaką funkcję pełni {k}?", "Który narząd odpowiada za: {v}?"),
           ("Składniki pokarmowe", [("białka", "budulec mięśni i enzymów"), ("węglowodany", "główne źródło energii"), ("tłuszcze", "zapas energii i ochrona narządów"), ("witaminy", "regulują procesy życiowe"),
                                    ("wapń", "budowa kości i zębów"), ("żelazo", "składnik hemoglobiny"), ("błonnik", "poprawia pracę jelit"), ("woda", "rozpuszczalnik i środowisko reakcji")],
            "Jaką rolę pełni składnik: {k}?", "Który składnik pokarmowy to {v}?"),
           ("Źródła składników", {"bogate w białko": ["jajka", "chude mięso", "twaróg", "soczewica", "ryby", "fasola"],
                                  "bogate w węglowodany": ["chleb", "makaron", "ryż", "ziemniaki", "kasza", "miód"],
                                  "bogate w witaminę C": ["natka pietruszki", "czarna porzeczka", "papryka", "kiwi", "kapusta kiszona", "cytryna"]})],
          ["Trawienie skrobi zaczyna się w jamie ustnej.", "Białka są trawione w żołądku.", "Wątroba wytwarza żółć.", "Składniki są wchłaniane w jelicie cienkim.", "Jelito grube wchłania wodę.",
           "Białka są głównym budulcem ciała.", "Wapń jest potrzebny kościom.", "Błonnik wspomaga pracę jelit."],
          [("Żółć wytwarza trzustka.", "Żółć wytwarza wątroba."), ("Witaminy są głównym źródłem energii.", "Energii dostarczają głównie węglowodany i tłuszcze."),
           ("Wchłanianie zachodzi w przełyku.", "Wchłanianie zachodzi głównie w jelicie cienkim."), ("W żołądku jest środowisko zasadowe.", "W żołądku jest środowisko kwaśne."),
           ("Jelito grube trawi białka.", "Jelito grube wchłania wodę."), ("Żelazo buduje zęby.", "Żelazo jest składnikiem hemoglobiny."),
           ("Błonnik jest szkodliwy.", "Błonnik wspomaga trawienie."), ("Tłuszcze są trawione w przełyku.", "Tłuszcze są trawione głównie w jelicie cienkim.")],
          "układzie pokarmowym", "living-things-and-ecosystems"),
        H("BI", "uklad-krazenia-i-oddechowy", "Układ krwionośny i oddechowy", "Krążenie i oddychanie",
          "Budowa i funkcje serca, naczyń krwionośnych i krwi, duży i mały obieg krwi, budowa układu oddechowego, wymiana gazowa, oddychanie komórkowe, profilaktyka chorób.",
          "serce, naczynia, krew, obiegi krwi, płuca i wymiana gazowa",
          "Tętnice od serca, żyły do serca", "W płucach krew pobiera tlen i oddaje dwutlenek węgla.",
          ["Serce ma cztery jamy: dwa przedsionki i dwie komory. Tętnice wyprowadzają krew z serca, a żyły doprowadzają ją do serca.",
           "W małym obiegu krew płynie z serca do płuc i z powrotem. W dużym obiegu krew zanosi tlen do wszystkich narządów.",
           "W pęcherzykach płucnych tlen przechodzi do krwi, a dwutlenek węgla do powietrza. W komórkach tlen służy do uzyskiwania energii."],
          [("Które krwinki przenoszą tlen?", ["Zawierają hemoglobinę."], "czerwone krwinki"), ("Gdzie zaczyna się duży obieg krwi?", ["Najsilniejsza komora serca."], "w lewej komorze")],
          [("Wszystkie tętnice niosą krew bogatą w tlen", "Tętnice płucne niosą krew odtlenowaną"), ("Oddychanie to tylko wdech i wydech", "Oddychanie to też uzyskiwanie energii w komórkach")],
          [("Jak dbać o serce?", "Ruszać się codziennie, jeść mniej soli i tłuszczów zwierzęcych, nie palić i dbać o prawidłową masę ciała."),
           ("Dlaczego palenie szkodzi?", "Dym zawiera substancje smoliste i tlenek węgla. Uszkadzają płuca i naczynia, zwiększają ryzyko raka i chorób serca.")],
          [("Składniki krwi", [("czerwone krwinki", "transport tlenu"), ("białe krwinki", "obrona przed drobnoustrojami"), ("płytki krwi", "krzepnięcie krwi"), ("osocze", "transport składników pokarmowych"),
                               ("hemoglobina", "barwnik wiążący tlen"), ("przeciwciała", "rozpoznają i unieszkodliwiają zarazki")], "Jaką rolę pełnią lub pełni: {k}?", "Co odpowiada za: {v}?"),
           ("Narządy oddechowe i krążenia", [("tchawica", "przewodzi powietrze do oskrzeli"), ("krtań", "wytwarzanie głosu"), ("pęcherzyki płucne", "wymiana gazowa"), ("przepona", "mięsień pomagający w oddychaniu"),
                                             ("lewa komora", "tłoczy krew do dużego obiegu"), ("prawa komora", "tłoczy krew do płuc"), ("naczynia włosowate", "wymiana substancji z komórkami"), ("zastawki", "nie pozwalają krwi cofać się")],
            "Co robi {k}?", "Co odpowiada za: {v}?"),
           ("Naczynia krwionośne", {"tętnice": ["aorta", "tętnica płucna", "tętnica szyjna", "tętnica wieńcowa", "tętnica udowa", "tętnica nerkowa"],
                                    "żyły": ["żyła główna górna", "żyła główna dolna", "żyła płucna", "żyła wrotna", "żyła szyjna", "żyła udowa"]})],
          ["Tętnice wyprowadzają krew z serca.", "Żyły doprowadzają krew do serca.", "Czerwone krwinki przenoszą tlen.", "Płytki krwi biorą udział w krzepnięciu.", "Wymiana gazowa zachodzi w pęcherzykach płucnych.",
           "Serce ma cztery jamy.", "Lewa komora tłoczy krew do aorty.", "Palenie uszkadza płuca."],
          [("Żyły wyprowadzają krew z serca.", "Krew z serca wyprowadzają tętnice."), ("Białe krwinki przenoszą tlen.", "Tlen przenoszą czerwone krwinki."),
           ("Serce ma dwie jamy.", "Serce ma cztery jamy."), ("Wymiana gazowa zachodzi w tchawicy.", "Zachodzi w pęcherzykach płucnych."),
           ("Płytki krwi bronią przed bakteriami.", "Płytki krwi odpowiadają za krzepnięcie."), ("Mały obieg krwi prowadzi do nóg.", "Mały obieg prowadzi do płuc."),
           ("Zastawki przepuszczają krew w obie strony.", "Zastawki nie pozwalają krwi się cofać."), ("Przepona to kość.", "Przepona to mięsień.")],
          "krążeniu i oddychaniu", "living-things-and-ecosystems"),
        H("BI", "uklad-nerwowy-i-zmysly", "Układ nerwowy i narządy zmysłów", "Układ nerwowy",
          "Budowa i funkcje układu nerwowego, neuron, odruchy bezwarunkowe i warunkowe, budowa i działanie oka i ucha, higiena układu nerwowego i zmysłów, układ hormonalny.",
          "mózg, rdzeń kręgowy, neuron, odruchy, oko, ucho i hormony",
          "Mózg i rdzeń kręgowy to ośrodkowy układ nerwowy", "Odruch bezwarunkowy jest wrodzony.",
          ["Układ nerwowy dzielimy na ośrodkowy (mózgowie i rdzeń kręgowy) i obwodowy (nerwy). Podstawową komórką jest neuron.",
           "Odruch bezwarunkowy jest wrodzony, np. cofnięcie ręki od gorącego. Odruch warunkowy jest nabyty przez naukę, np. zatrzymanie się na czerwonym świetle.",
           "Oko odbiera światło dzięki siatkówce. Ucho odbiera dźwięki, a w uchu wewnętrznym jest też narząd równowagi."],
          [("Która część mózgowia odpowiada za równowagę?", ["Leży z tyłu, pod półkulami."], "móżdżek"), ("Gdzie w oku powstaje obraz?", ["Są tam pręciki i czopki."], "na siatkówce")],
          [("Odruch kolanowy wymaga myślenia", "To odruch bezwarunkowy, przebiega przez rdzeń kręgowy"), ("Krótkowidz źle widzi z bliska", "Krótkowidz dobrze widzi z bliska, a źle z daleka")],
          [("Jak dbać o oczy?", "Robić przerwy przy ekranie, czytać przy dobrym świetle i patrzeć czasem w dal."),
           ("Co szkodzi układowi nerwowemu?", "Za mało snu, stres, alkohol, narkotyki i napoje energetyczne.")],
          [("Części układu nerwowego", [("kora mózgowa", "myślenie, pamięć i mowa"), ("móżdżek", "równowaga i koordynacja ruchów"), ("rdzeń przedłużony", "oddychanie i praca serca"),
                                        ("rdzeń kręgowy", "przewodzenie impulsów i odruchy bezwarunkowe"), ("nerwy", "przewodzą impulsy między narządami a ośrodkiem"), ("neuron", "komórka przewodząca impulsy")],
            "Za co odpowiada {k}?", "Co odpowiada za: {v}?"),
           ("Oko i ucho", [("siatkówka", "odbiera światło"), ("soczewka", "skupia promienie światła"), ("źrenica", "reguluje ilość wpadającego światła"), ("rogówka", "przezroczysta ochrona przodu oka"),
                           ("błona bębenkowa", "drga pod wpływem dźwięku"), ("ślimak", "zamienia drgania na impulsy nerwowe"), ("kanały półkoliste", "narząd równowagi"), ("kosteczki słuchowe", "przenoszą drgania do ucha wewnętrznego")],
            "Co robi {k}?", "Która część oka lub ucha {v}?"),
           ("Rodzaje odruchów", {"odruchy bezwarunkowe": ["cofnięcie ręki od gorącego", "kichanie", "mruganie", "odruch kolanowy", "ssanie u niemowlęcia", "zwężanie źrenic w jasnym świetle"],
                                 "odruchy warunkowe": ["zatrzymanie się na czerwonym świetle", "ślinienie się na widok ulubionego dania", "jazda na rowerze", "pisanie na klawiaturze", "reakcja psa na dźwięk smyczy", "wstanie na dzwonek"]})],
          ["Mózgowie i rdzeń kręgowy tworzą ośrodkowy układ nerwowy.", "Móżdżek odpowiada za równowagę.", "Obraz powstaje na siatkówce.", "Kichanie jest odruchem bezwarunkowym.",
           "Neuron przewodzi impulsy nerwowe.", "Narząd równowagi jest w uchu wewnętrznym.", "Sen jest potrzebny układowi nerwowemu.", "Źrenica zwęża się w jasnym świetle."],
          [("Móżdżek odpowiada za mowę.", "Móżdżek odpowiada za równowagę."), ("Obraz powstaje na rogówce.", "Obraz powstaje na siatkówce."),
           ("Jazda na rowerze to odruch wrodzony.", "To odruch warunkowy, nabyty."), ("Rdzeń kręgowy leży w czaszce.", "Rdzeń kręgowy leży w kanale kręgosłupa."),
           ("Narząd równowagi jest w nosie.", "Jest w uchu wewnętrznym."), ("Krótkowidz źle widzi z bliska.", "Krótkowidz źle widzi z daleka."),
           ("Neuron to rodzaj krwinki.", "Neuron to komórka nerwowa."), ("Stres pomaga w nauce, im więcej, tym lepiej.", "Długotrwały stres szkodzi układowi nerwowemu.")],
          "układzie nerwowym i zmysłach", "living-things-and-ecosystems"),
        H("CH", "substancje-i-ich-wlasciwosci", "Substancje i ich właściwości", "Substancje",
          "Właściwości fizyczne i chemiczne substancji, gęstość, mieszaniny i metody ich rozdzielania, zjawiska fizyczne i reakcje chemiczne, metale i niemetale, bezpieczna praca w pracowni.",
          "właściwości substancji, gęstość, mieszaniny, metale i niemetale",
          "d = m : V", "W reakcji chemicznej powstaje nowa substancja.",
          ["Substancje rozpoznajemy po właściwościach: stanie skupienia, barwie, zapachu, gęstości, rozpuszczalności, przewodzeniu ciepła i prądu.",
           "Gęstość to masa jednostki objętości: d = m : V. Woda ma gęstość 1 g/cm³, dlatego lód (0,92 g/cm³) pływa.",
           "Metale przewodzą prąd i ciepło, mają połysk i są kowalne. Niemetale zwykle nie przewodzą prądu (wyjątek: grafit)."],
          [("Próbka 40 g ma objętość 5 cm³. Gęstość?", ["d = 40 : 5"], "8 g/cm³"), ("Czy spalanie magnezu to zjawisko fizyczne?", ["Powstaje biały tlenek magnezu."], "nie, to reakcja chemiczna")],
          [("Rdzewienie to zjawisko fizyczne", "Rdza to nowa substancja, to reakcja chemiczna"), ("Wszystkie metale są stałe", "Rtęć jest metalem ciekłym w temperaturze pokojowej")],
          [("Jak bezpiecznie pracować w pracowni chemicznej?", "Nosić okulary i fartuch, nie wąchać i nie próbować substancji, odczynniki wlewać zawsze tylko do wody, a nie odwrotnie (zwłaszcza kwas)."),
           ("Co oznaczają piktogramy na opakowaniach?", "Ostrzegają przed zagrożeniem: płomień – łatwopalne, czaszka – toksyczne, probówki z kroplą – żrące.")],
          [("Metale i niemetale", {"metale": ["żelazo", "miedź", "glin", "cynk", "srebro", "rtęć"], "niemetale": ["siarka", "węgiel", "tlen", "azot", "chlor", "fosfor"]}),
           ("Rozdzielanie mieszanin", [("woda i piasek", "sączenie"), ("woda i sól", "odparowanie"), ("opiłki żelaza i siarka", "przyciąganie magnesem"), ("woda i olej", "rozdzielacz"),
                                       ("alkohol i woda", "destylacja"), ("barwniki atramentu", "chromatografia"), ("kasza i mąka", "przesiewanie")], "Jak rozdzielić: {k}?", "Co rozdzielamy przez: {v}?"),
           ("Zjawisko fizyczne czy reakcja?", {"zjawiska fizyczne": ["topnienie lodu", "rozpuszczanie soli w wodzie", "sublimacja jodu", "skraplanie pary", "kruszenie kredy", "parowanie alkoholu"],
                                              "reakcje chemiczne": ["spalanie magnezu", "rdzewienie żelaza", "fermentacja soku", "czernienie srebra", "spalanie świecy", "pieczenie chleba"]})],
          ["Gęstość to masa podzielona przez objętość.", "Lód ma mniejszą gęstość niż woda.", "Metale przewodzą prąd.", "Grafit przewodzi prąd.", "Rtęć jest ciekłym metalem.",
           "Destylacja rozdziela alkohol i wodę.", "W reakcji chemicznej powstaje nowa substancja.", "Rdzewienie żelaza to reakcja chemiczna."],
          [("Lód tonie w wodzie.", "Lód pływa, bo ma mniejszą gęstość."), ("Siarka jest metalem.", "Siarka jest niemetalem."),
           ("Topnienie lodu to reakcja chemiczna.", "To zjawisko fizyczne."), ("Wszystkie niemetale przewodzą prąd.", "Większość niemetali nie przewodzi prądu."),
           ("Gęstość to objętość razy masa.", "Gęstość to masa podzielona przez objętość."), ("Wodę wlewamy do kwasu.", "Kwas wlewamy do wody."),
           ("Sól oddzielimy od wody przez sączenie.", "Sól odzyskamy przez odparowanie."), ("Rtęć jest ciałem stałym.", "Rtęć jest cieczą.")],
          "substancjach", "matter", calc=c_gestosc),
        H("CH", "budowa-atomu-i-uklad-okresowy", "Budowa atomu i układ okresowy", "Atom i układ okresowy",
          "Budowa atomu: protony, neutrony, elektrony, liczba atomowa i masowa, izotopy, układ okresowy pierwiastków, grupy i okresy, symbole pierwiastków.",
          "protony, neutrony, elektrony, liczba atomowa i masowa, grupy i okresy",
          "Z – liczba protonów, A – protony + neutrony", "Liczba neutronów = A − Z.",
          ["Atom składa się z jądra (protony i neutrony) oraz elektronów krążących wokół niego. Proton ma ładunek dodatni, elektron ujemny, neutron jest obojętny.",
           "Liczba atomowa Z to liczba protonów. Liczba masowa A to suma protonów i neutronów. W obojętnym atomie elektronów jest tyle, ile protonów.",
           "W układzie okresowym pierwiastki są ułożone według rosnącej liczby atomowej. Pionowe kolumny to grupy, poziome wiersze to okresy."],
          [("Atom ma Z = 11 i A = 23. Ile ma neutronów?", ["23 − 11"], "12"), ("Jaki symbol ma sód?", ["Od łacińskiej nazwy natrium."], "Na")],
          [("Liczba masowa to liczba elektronów", "Liczba masowa to suma protonów i neutronów"), ("Symbol potasu to P", "P to fosfor, a potas to K")],
          [("Kto ułożył układ okresowy?", "Dmitrij Mendelejew w 1869 roku. Polski udział w odkryciach to m.in. polon i rad odkryte przez Marię Skłodowską-Curie."),
           ("Co to są izotopy?", "Atomy tego samego pierwiastka o różnej liczbie neutronów, np. węgiel-12 i węgiel-14.")],
          [("Symbole pierwiastków", [("wodór", "H"), ("tlen", "O"), ("węgiel", "C"), ("azot", "N"), ("sód", "Na"), ("potas", "K"), ("żelazo", "Fe"), ("miedź", "Cu"), ("srebro", "Ag"), ("złoto", "Au"),
                                     ("siarka", "S"), ("chlor", "Cl"), ("wapń", "Ca"), ("fosfor", "P")], "Jaki symbol ma {k}?", "Jaki pierwiastek ma symbol {v}?"),
           ("Cząstki w atomie", [("proton", "ładunek dodatni, w jądrze"), ("neutron", "brak ładunku, w jądrze"), ("elektron", "ładunek ujemny, wokół jądra"), ("jądro atomowe", "zawiera protony i neutrony"),
                                 ("liczba atomowa", "liczba protonów"), ("liczba masowa", "suma protonów i neutronów"), ("izotopy", "różna liczba neutronów")], "Co wiesz o: {k}?", "Czego dotyczy opis: {v}?"),
           ("Grupy układu okresowego", {"litowce (grupa 1)": ["lit", "sód", "potas", "rubid", "cez", "frans"], "fluorowce (grupa 17)": ["fluor", "chlor", "brom", "jod", "astat", "tenes"],
                                        "helowce (grupa 18)": ["hel", "neon", "argon", "krypton", "ksenon", "radon"]})],
          ["Proton ma ładunek dodatni.", "Elektron ma ładunek ujemny.", "Neutron nie ma ładunku.", "Liczba atomowa to liczba protonów.", "Symbol żelaza to Fe.",
           "Helowce są w grupie 18.", "Izotopy różnią się liczbą neutronów.", "W obojętnym atomie elektronów jest tyle, ile protonów."],
          [("Elektron ma ładunek dodatni.", "Elektron ma ładunek ujemny."), ("Neutrony krążą wokół jądra.", "Neutrony są w jądrze."),
           ("Symbol srebra to S.", "Symbol srebra to Ag."), ("Liczba atomowa to liczba neutronów.", "Liczba atomowa to liczba protonów."),
           ("Izotopy różnią się liczbą protonów.", "Różnią się liczbą neutronów."), ("Okresy to pionowe kolumny.", "Okresy to wiersze, grupy to kolumny."),
           ("Sód jest helowcem.", "Sód jest litowcem."), ("Symbol potasu to P.", "Symbol potasu to K.")],
          "budowie atomu", "matter", calc=c_atom),
        H("CH", "tlen-wodor-i-powietrze", "Powietrze, tlen i wodór", "Powietrze i tlen",
          "Skład powietrza, właściwości i otrzymywanie tlenu, tlenki, spalanie, wodór, dwutlenek węgla, efekt cieplarniany, zanieczyszczenia powietrza i ochrona atmosfery.",
          "skład powietrza, tlen, wodór, dwutlenek węgla, tlenki i smog",
          "Powietrze to w 78% azot i w 21% tlen", "Tlen podtrzymuje spalanie, ale sam się nie pali.",
          ["Powietrze to mieszanina gazów: około 78% azotu, 21% tlenu, prawie 1% argonu, trochę dwutlenku węgla i pary wodnej.",
           "Tlen podtrzymuje spalanie. W reakcjach z tlenem powstają tlenki, np. tlenek magnezu MgO czy tlenek węgla(IV) CO₂.",
           "Wodór jest najlżejszym gazem i spala się z wodą jako produktem. Dwutlenek węgla wykrywamy wodą wapienną, która mętnieje."],
          [("Jak wykryć dwutlenek węgla?", ["Przepuszczamy go przez wodę wapienną."], "woda wapienna mętnieje"), ("Co powstaje przy spalaniu wodoru?", ["2H₂ + O₂ → 2H₂O"], "woda")],
          [("Tlen jest palny", "Tlen podtrzymuje spalanie, ale sam się nie pali"), ("Smog to mgła", "Smog to mieszanina mgły i zanieczyszczeń, m.in. pyłów z pieców i spalin")],
          [("Skąd się bierze smog w Polsce zimą?", "Głównie z palenia węglem i śmieciami w domowych piecach oraz ze spalin samochodów."),
           ("Czym groźny jest tlenek węgla(II)?", "To czad – bezbarwny, bezwonny i trujący gaz. Powstaje przy niepełnym spalaniu. W domu z piecem gazowym warto mieć czujnik czadu.")],
          [("Gazy w powietrzu", [("azot", "około 78% powietrza"), ("tlen", "około 21% powietrza, podtrzymuje spalanie"), ("argon", "gaz szlachetny, prawie 1%"), ("dwutlenek węgla", "pochłaniany przez rośliny w fotosyntezie"),
                                  ("para wodna", "tworzy chmury i opady"), ("ozon", "chroni przed promieniowaniem UV")], "Co wiesz o gazie: {k}?", "Który gaz to {v}?"),
           ("Właściwości gazów", [("tlen", "podtrzymuje spalanie, tląca się łuczywka zapala się"), ("wodór", "najlżejszy gaz, spala się z charakterystycznym szczeknięciem"), ("dwutlenek węgla", "mętni wodę wapienną"),
                                  ("azot", "mało aktywny, służy do pakowania żywności"), ("hel", "lekki i niepalny, wypełnia balony"), ("tlenek węgla(II)", "trujący czad")], "Jak rozpoznać gaz: {k}?", "Który gaz {v}?"),
           ("Źródła zanieczyszczeń", {"zanieczyszczenia powietrza": ["spaliny samochodów", "dym z pieców węglowych", "palenie śmieci", "pyły z fabryk", "spalanie drewna w kominku", "wypalanie traw"],
                                      "ochrona powietrza": ["pompa ciepła zamiast pieca na węgiel", "jazda rowerem", "elektrownia wiatrowa", "filtry w kominach", "komunikacja miejska", "sadzenie drzew"]})],
          ["W powietrzu jest około 21% tlenu.", "Azot jest głównym składnikiem powietrza.", "Tlen podtrzymuje spalanie.", "Dwutlenek węgla mętni wodę wapienną.", "Wodór jest najlżejszym gazem.",
           "Przy spalaniu wodoru powstaje woda.", "Czad jest trujący.", "Ozon chroni przed promieniowaniem UV."],
          [("Tlen stanowi 78% powietrza.", "78% powietrza to azot."), ("Tlen jest palny.", "Tlen podtrzymuje spalanie, ale sam się nie pali."),
           ("Dwutlenek węgla barwi wodę wapienną na niebiesko.", "Woda wapienna mętnieje."), ("Wodór jest cięższy od powietrza.", "Wodór jest najlżejszym gazem."),
           ("Czad ma silny zapach.", "Czad jest bezwonny."), ("Smog to czysta mgła.", "Smog zawiera pyły i zanieczyszczenia."),
           ("Hel jest palny.", "Hel jest niepalny."), ("Rośliny wydzielają dwutlenek węgla w fotosyntezie.", "W fotosyntezie rośliny pobierają dwutlenek węgla i wydzielają tlen.")],
          "powietrzu i gazach", "matter"),
        H("FI", "ruch-i-predkosc", "Ruch i prędkość", "Ruch i prędkość",
          "Względność ruchu, tor i droga, ruch jednostajny prostoliniowy, prędkość i jej jednostki, ruch przyspieszony i opóźniony, przyspieszenie, wykresy ruchu.",
          "tor, droga, prędkość, przyspieszenie i jednostki",
          "v = s : t", "1 m/s = 3,6 km/h",
          ["Ruch to zmiana położenia względem układu odniesienia. Pasażer w pociągu jest w spoczynku względem fotela, ale porusza się względem peronu.",
           "W ruchu jednostajnym ciało w równych odstępach czasu pokonuje równe odcinki drogi. Prędkość v = s : t, mierzymy ją w m/s lub km/h.",
           "W ruchu przyspieszonym prędkość rośnie. Przyspieszenie mówi, o ile zmienia się prędkość w ciągu sekundy (m/s²)."],
          [("90 km/h to ile m/s?", ["90 : 3,6"], "25 m/s"), ("Ile czasu zajmie pokonanie 300 m z prędkością 5 m/s?", ["t = s : v = 300 : 5"], "60 s")],
          [("Prędkość to czas podzielony przez drogę", "Prędkość to droga podzielona przez czas"), ("Tor i droga to to samo", "Tor to linia ruchu, a droga to jej długość")],
          [("Jak zamieniać km/h na m/s?", "Dzielimy przez 3,6. Odwrotnie – mnożymy przez 3,6: 10 m/s = 36 km/h."),
           ("Co pokazuje wykres s(t)?", "Jak zmienia się droga w czasie. W ruchu jednostajnym jest to prosta – im bardziej stroma, tym większa prędkość.")],
          [("Pojęcia ruchu", [("tor", "linia, po której porusza się ciało"), ("droga", "długość toru"), ("prędkość", "droga przebyta w jednostce czasu"), ("przyspieszenie", "zmiana prędkości w jednostce czasu"),
                              ("układ odniesienia", "ciało, względem którego opisujemy ruch"), ("ruch jednostajny", "stała prędkość"), ("ruch opóźniony", "prędkość maleje")], "Co to jest {k}?", "Jak nazywa się {v}?"),
           ("Jednostki", [("prędkość", "m/s"), ("droga", "m"), ("czas", "s"), ("przyspieszenie", "m/s²"), ("siła", "N"), ("masa", "kg"), ("energia", "J"), ("moc", "W"),
                          ("ciśnienie", "Pa"), ("objętość", "m³"), ("gęstość", "kg/m³"), ("częstotliwość", "Hz"), ("napięcie elektryczne", "V"), ("natężenie prądu", "A")],
            "Jaka jest jednostka wielkości: {k}?", "Jaką wielkość mierzymy w {v}?"),
           ("Rodzaje ruchu", {"ruch przyspieszony": ["ruszający samochód", "spadające jabłko", "rowerzysta zjeżdżający z górki", "startujący samolot", "rozpędzająca się kolejka", "sprinter po starcie"],
                              "ruch opóźniony": ["hamujący autobus", "toczona piłka zatrzymująca się na trawie", "rzucony w górę kamień", "lądujący samolot na pasie", "sanki na płaskim śniegu", "zwalniający pociąg przed stacją"],
                              "ruch jednostajny": ["schody ruchome", "taśma na lotnisku", "wskazówka zegara", "samochód z tempomatem na prostej", "spadochroniarz z otwartym spadochronem", "ruchomy chodnik"]})],
          ["Prędkość to droga podzielona przez czas.", "Ruch jest względny.", "Tor to linia ruchu.", "1 m/s to 3,6 km/h.", "W ruchu przyspieszonym prędkość rośnie.",
           "Przyspieszenie mierzymy w m/s².", "W ruchu jednostajnym prędkość jest stała.", "Hamujący autobus porusza się ruchem opóźnionym."],
          [("Prędkość to czas podzielony przez drogę.", "Prędkość to droga podzielona przez czas."), ("Tor i droga to to samo.", "Droga to długość toru."),
           ("1 m/s to 36 km/h.", "1 m/s to 3,6 km/h."), ("W ruchu opóźnionym prędkość rośnie.", "W ruchu opóźnionym prędkość maleje."),
           ("Przyspieszenie mierzymy w m/s.", "Przyspieszenie mierzymy w m/s²."), ("Pasażer w jadącym pociągu zawsze jest w spoczynku.", "Zależy od układu odniesienia."),
           ("Spadające jabłko porusza się ruchem jednostajnym.", "Spadające jabłko przyspiesza."), ("Prędkość mierzymy w niutonach.", "W niutonach mierzymy siłę.")],
          "ruchu", "forces-and-motion", calc=c_ruch),
        H("FI", "sily-i-zasady-dynamiki", "Siły i zasady dynamiki Newtona", "Zasady dynamiki",
          "Siła jako miara oddziaływania, siła wypadkowa, trzy zasady dynamiki Newtona, siła ciężkości, siły oporu i tarcia, ciśnienie i siła wyporu.",
          "siła wypadkowa, bezwładność, F = m · a, akcja i reakcja, tarcie i wypór",
          "F = m · a", "Siła ciężkości: F = m · g, g ≈ 10 N/kg",
          ["I zasada dynamiki: gdy siły się równoważą, ciało pozostaje w spoczynku albo porusza się ruchem jednostajnym prostoliniowym.",
           "II zasada: siła wypadkowa nadaje ciału przyspieszenie: F = m · a. Większa siła – większe przyspieszenie, większa masa – mniejsze.",
           "III zasada: gdy ciało A działa na ciało B, to B działa na A siłą o tej samej wartości i przeciwnym zwrocie (akcja i reakcja)."],
          [("Siła 20 N działa na ciało 4 kg. Przyspieszenie?", ["a = F : m = 20 : 4"], "5 m/s²"), ("Ile waży (jaki ciężar ma) ciało 3 kg?", ["F = m · g = 3 · 10"], "30 N")],
          [("Masa i ciężar to to samo", "Masa w kg, ciężar to siła w N"), ("Gdy nie działa siła, ciało się zatrzymuje", "Ciało porusza się dalej ruchem jednostajnym; zatrzymuje je tarcie")],
          [("Dlaczego zapinamy pasy?", "Przy gwałtownym hamowaniu nasze ciało przez bezwładność porusza się dalej. Pasy je zatrzymują."),
           ("Dlaczego statek nie tonie?", "Działa na niego siła wyporu równa ciężarowi wypartej wody. Kadłub wypiera dużo wody.")],
          [("Zasady dynamiki w życiu", [("pasażer leci do przodu przy hamowaniu", "I zasada (bezwładność)"), ("pusty wózek łatwiej rozpędzić niż pełny", "II zasada"), ("odrzut przy strzale", "III zasada"),
                                        ("rakieta wyrzuca gazy i leci w górę", "III zasada"), ("piłka toczy się, aż zatrzyma ją tarcie", "I zasada (bezwładność)"), ("mocniejsze kopnięcie – szybsza piłka", "II zasada"),
                                        ("pływak odpycha wodę do tyłu i płynie do przodu", "III zasada"), ("obrus wyciągnięty szybko spod naczyń", "I zasada (bezwładność)")], "Którą zasadę dynamiki ilustruje: {k}?", None),
           ("Rodzaje sił", [("siła ciężkości", "przyciąganie przez Ziemię"), ("siła tarcia", "przeciwdziała przesuwaniu się po powierzchni"), ("siła oporu", "działa na ciało w powietrzu lub wodzie"),
                            ("siła wyporu", "działa w górę na ciało zanurzone w cieczy"), ("siła sprężystości", "działa w ściśniętej sprężynie"), ("siła wypadkowa", "zastępuje kilka sił działających razem")],
            "Co opisuje {k}?", "Jaka siła {v}?"),
           ("Zmniejszanie i zwiększanie oporu i tarcia", {"zmniejsza opór lub tarcie": ["opływowy kształt samochodu", "smarowanie łańcucha", "łożyska", "pochylenie się kolarza", "kombinezon pływaka", "wosk na nartach"],
                                                           "zwiększa opór lub tarcie": ["spadochron", "bieżnik opony", "piasek na lodzie", "kolce w butach", "hamulce rowerowe", "szorstka podeszwa"]})],
          ["F = m · a.", "Masę mierzymy w kilogramach.", "Ciężar to siła.", "Siła wyporu działa w górę.", "Akcja i reakcja mają równe wartości.",
           "Bezwładność opisuje I zasada dynamiki.", "Siłę mierzymy w niutonach.", "Tarcie przeciwdziała ruchowi."],
          [("Masę mierzymy w niutonach.", "Masę mierzymy w kilogramach."), ("Siła wyporu działa w dół.", "Siła wyporu działa w górę."),
           ("Większa masa daje większe przyspieszenie przy tej samej sile.", "Większa masa daje mniejsze przyspieszenie."), ("Akcja jest zawsze większa od reakcji.", "Mają równe wartości."),
           ("Bez siły ciało od razu się zatrzymuje.", "Bez siły ciało porusza się dalej jednostajnie."), ("Spadochron zmniejsza opór powietrza.", "Spadochron zwiększa opór."),
           ("Ciężar ciała o masie 2 kg to 2 N.", "Ciężar to około 20 N."), ("Smarowanie zwiększa tarcie.", "Smarowanie zmniejsza tarcie.")],
          "siłach i zasadach dynamiki", "forces-and-motion", calc=c_sila),
        H("FI", "praca-moc-i-energia", "Praca, moc i energia", "Praca, moc i energia",
          "Praca mechaniczna, moc, energia potencjalna ciężkości i kinetyczna, zasada zachowania energii, energia wewnętrzna i ciepło, przekazywanie ciepła.",
          "praca, moc, energia potencjalna i kinetyczna, zasada zachowania energii, ciepło",
          "W = F · s, P = W : t", "Ep = m · g · h, Ek = m · v² : 2",
          ["Praca mechaniczna jest wykonywana, gdy siła przesuwa ciało: W = F · s. Jednostką pracy jest dżul (J).",
           "Moc mówi, jak szybko wykonywana jest praca: P = W : t. Jednostką mocy jest wat (W).",
           "Energia potencjalna ciężkości zależy od wysokości (Ep = m · g · h), kinetyczna od prędkości (Ek = m · v² : 2). Energia nie znika, zmienia tylko postać."],
          [("Siła 50 N przesuwa paczkę o 4 m. Praca?", ["W = 50 · 4"], "200 J"), ("Silnik wykonał 1200 J w 10 s. Moc?", ["P = 1200 : 10"], "120 W")],
          [("Trzymając ciężką torbę w miejscu, wykonujemy pracę mechaniczną", "W fizyce praca nie jest wykonywana, gdy ciało się nie przesuwa"), ("Energia może zniknąć", "Energia zamienia się w inną postać, np. w ciepło")],
          [("Co to jest kilowatogodzina?", "To energia, którą zużywa urządzenie o mocy 1 kW przez godzinę. Za kWh płacimy w rachunku za prąd."),
           ("Jak przekazywane jest ciepło?", "Przez przewodzenie (łyżka w gorącej herbacie), konwekcję (ruch ciepłego powietrza) i promieniowanie (ciepło Słońca).")],
          [("Przemiany energii", [("spadająca piłka", "potencjalna zamienia się w kinetyczną"), ("hamujący samochód", "kinetyczna zamienia się w wewnętrzną (ciepło)"), ("elektrownia wodna", "potencjalna wody zamienia się w elektryczną"),
                                  ("napięty łuk", "sprężystości zamienia się w kinetyczną strzały"), ("panel słoneczny", "promieniowania zamienia się w elektryczną"), ("wahadło", "kinetyczna i potencjalna zamieniają się na przemian"),
                                  ("czajnik elektryczny", "elektryczna zamienia się w wewnętrzną wody")], "Jaka przemiana energii zachodzi tu: {k}?", "Gdzie zachodzi przemiana: energia {v}?"),
           ("Wielkości i jednostki", [("praca", "dżul (J)"), ("moc", "wat (W)"), ("energia", "dżul (J)"), ("siła", "niuton (N)"), ("energia elektryczna w domu", "kilowatogodzina (kWh)"), ("temperatura", "stopień Celsjusza lub kelwin")],
            "W czym mierzymy: {k}?", None, ["metr (m)", "kilogram (kg)"]),
           ("Przekazywanie ciepła", {"przewodzenie": ["nagrzewająca się łyżka w herbacie", "gorący kaloryfer grzejący dłoń", "patelnia na kuchence", "zimna poręcz w zimie", "nagrzany kamień pod stopami", "lód topniejący w dłoni"],
                                     "konwekcja": ["ciepłe powietrze unosi się nad kaloryferem", "krążenie wody w garnku", "wiatr od morza", "dym unoszący się z ogniska", "ogrzewanie pokoju przez grzejnik", "lot szybowca w kominie powietrza"],
                                     "promieniowanie": ["ciepło Słońca", "ciepło ogniska na twarzy", "promiennik podczerwieni", "nagrzewanie się ciemnego auta na słońcu", "ciepło lampy grzewczej", "ciepło żarówki"]})],
          ["Praca to siła razy przesunięcie.", "Moc mierzymy w watach.", "Energia nie znika.", "Ep zależy od wysokości.", "Ek zależy od prędkości.",
           "Podczas hamowania wydziela się ciepło.", "Kilowatogodzina to jednostka energii.", "Ciepło Słońca dociera przez promieniowanie."],
          [("Moc mierzymy w dżulach.", "Moc mierzymy w watach."), ("Energia może zniknąć bez śladu.", "Energia zmienia postać, ale nie znika."),
           ("Ek zależy od wysokości.", "Ek zależy od prędkości."), ("Trzymając torbę bez ruchu, wykonujemy pracę mechaniczną.", "Bez przesunięcia praca mechaniczna nie jest wykonywana."),
           ("Kilowatogodzina to jednostka mocy.", "To jednostka energii."), ("Ciepło Słońca dociera przez przewodzenie.", "Dociera przez promieniowanie."),
           ("Ep nie zależy od masy.", "Ep zależy od masy i wysokości."), ("Praca to siła podzielona przez drogę.", "Praca to siła razy droga.")],
          "pracy i energii", "energy", calc=c_praca),
        H("GE", "srodowisko-przyrodnicze-polski", "Środowisko przyrodnicze Polski", "Środowisko Polski",
          "Położenie Polski, rzeźba terenu ukształtowana przez lądolód, klimat Polski, rzeki i jeziora, Morze Bałtyckie, gleby, lasy i obszary chronione.",
          "położenie, rzeźba, klimat, wody, gleby i parki narodowe",
          "Polska leży w Europie Środkowej", "Lądolód ukształtował północ Polski.",
          ["Polska leży w Europie Środkowej, nad Morzem Bałtyckim. Graniczy z siedmioma państwami: Niemcami, Czechami, Słowacją, Ukrainą, Białorusią, Litwą i Rosją.",
           "Rzeźbę północnej Polski ukształtował lądolód skandynawski: powstały pojezierza, moreny i jeziora rynnowe. Na południu są wyżyny i góry: Sudety i Karpaty z Tatrami.",
           "Klimat Polski jest umiarkowany przejściowy: ścierają się wpływy oceaniczne (z zachodu) i kontynentalne (ze wschodu). Najdłuższa rzeka to Wisła, druga – Odra."],
          [("Ile państw graniczy z Polską?", ["Policz sąsiadów od zachodu."], "7"), ("Który lądolód ukształtował pojezierza?", ["Przyszedł z północy."], "skandynawski")],
          [("Najwyższy szczyt Polski leży w Sudetach", "Rysy leżą w Tatrach, w Karpatach"), ("Klimat Polski jest oceaniczny", "Klimat Polski jest umiarkowany przejściowy")],
          [("Dlaczego pogoda w Polsce jest zmienna?", "Nad Polską ścierają się masy powietrza z oceanu i z głębi lądu, dlatego pogoda często się zmienia."),
           ("Jakie jest największe jezioro Polski?", "Śniardwy na Pojezierzu Mazurskim. Najgłębsze jest jezioro Hańcza.")],
          [("Obiekty przyrodnicze Polski", [("Rysy", "najwyższy szczyt Polski"), ("Śniardwy", "największe jezioro"), ("Hańcza", "najgłębsze jezioro"), ("Wisła", "najdłuższa rzeka"), ("Odra", "druga co do długości rzeka"),
                                            ("Bieszczady", "góry na południowym wschodzie"), ("Żuławy Wiślane", "depresja w delcie Wisły"), ("Pustynia Błędowska", "obszar lotnych piasków")], "Czym jest {k}?", "Jak się nazywa: {v}?"),
           ("Sąsiedzi Polski", [("Niemcy", "na zachodzie"), ("Czechy", "na południu"), ("Słowacja", "na południu"), ("Ukraina", "na wschodzie"), ("Białoruś", "na wschodzie"), ("Litwa", "na północnym wschodzie"),
                                ("Rosja (obwód królewiecki)", "na północy")], "Gdzie leży sąsiad Polski: {k}?", "Który kraj graniczy z Polską {v}?"),
           ("Pasy rzeźby Polski", {"pobrzeża": ["Mierzeja Helska", "Słowiński Park Narodowy", "Żuławy Wiślane", "Zalew Szczeciński", "wydmy w Łebie", "klify w Jastrzębiej Górze"],
                                   "pojezierza": ["Mazury", "Śniardwy", "Kaszuby", "jezioro Hańcza", "Pojezierze Pomorskie", "moreny czołowe"],
                                   "góry": ["Tatry", "Bieszczady", "Karkonosze", "Pieniny", "Beskidy", "Góry Stołowe"]})],
          ["Polska graniczy z siedmioma państwami.", "Rysy to najwyższy szczyt Polski.", "Wisła to najdłuższa rzeka Polski.", "Śniardwy to największe jezioro Polski.", "Klimat Polski jest umiarkowany przejściowy.",
           "Pojezierza ukształtował lądolód.", "Żuławy Wiślane leżą poniżej poziomu morza.", "Tatry należą do Karpat."],
          [("Polska graniczy z Austrią.", "Polska nie graniczy z Austrią."), ("Najgłębsze jezioro to Śniardwy.", "Najgłębsze jest jezioro Hańcza."),
           ("Rysy leżą w Sudetach.", "Rysy leżą w Tatrach."), ("Klimat Polski jest zwrotnikowy.", "Jest umiarkowany przejściowy."),
           ("Pojezierza są na południu Polski.", "Pojezierza są na północy."), ("Odra jest dłuższa od Wisły.", "Wisła jest dłuższa."),
           ("Karkonosze leżą nad morzem.", "Karkonosze to góry na południowym zachodzie."), ("Litwa leży na zachód od Polski.", "Litwa leży na północnym wschodzie.")],
          "środowisku przyrodniczym Polski", "earths-systems"),
        H("GE", "ludnosc-i-gospodarka-polski", "Ludność i gospodarka Polski", "Ludność i gospodarka",
          "Liczba i rozmieszczenie ludności Polski, przyrost naturalny, migracje, urbanizacja, największe miasta, rolnictwo, przemysł, usługi, energetyka i turystyka.",
          "ludność, miasta, migracje, rolnictwo, przemysł, energetyka i turystyka",
          "Polska ma około 37 mln mieszkańców", "Najwięcej ludzi mieszka na południu i w dużych miastach.",
          ["Polska liczy około 37 milionów mieszkańców. Najgęściej zaludnione są województwa śląskie i małopolskie, najrzadziej – podlaskie i warmińsko-mazurskie.",
           "Największe miasta to Warszawa, Kraków, Wrocław, Łódź i Poznań. Coraz więcej ludzi wyprowadza się z centrów miast na przedmieścia.",
           "W gospodarce Polski największą rolę odgrywają usługi. Ważne są też przemysł (samochodowy, spożywczy, elektroniczny) i rolnictwo."],
          [("Które miasto jest najludniejsze?", ["To stolica."], "Warszawa"), ("Co to jest przyrost naturalny?", ["Porównujemy urodzenia i zgony."], "różnica między liczbą urodzeń a zgonów")],
          [("W Polsce rodzi się coraz więcej dzieci", "Od lat w Polsce rodzi się mniej dzieci niż umiera osób"), ("Większość Polaków pracuje w rolnictwie", "Najwięcej osób pracuje w usługach")],
          [("Dlaczego Śląsk jest gęsto zaludniony?", "Od XIX wieku rozwijało się tam górnictwo węgla i przemysł, które przyciągały ludzi do pracy."),
           ("Skąd Polska ma energię?", "Wciąż dużo z węgla, ale rośnie udział wiatru, Słońca i gazu. Planowana jest też elektrownia jądrowa na Pomorzu.")],
          [("Województwa i ich stolice", [("mazowieckie", "Warszawa"), ("małopolskie", "Kraków"), ("dolnośląskie", "Wrocław"), ("wielkopolskie", "Poznań"), ("pomorskie", "Gdańsk"), ("śląskie", "Katowice"),
                                         ("łódzkie", "Łódź"), ("podlaskie", "Białystok"), ("lubelskie", "Lublin"), ("warmińsko-mazurskie", "Olsztyn")], "Które miasto jest siedzibą władz województwa {k}?", "Siedzibą którego województwa jest {v}?"),
           ("Pojęcia demograficzne", [("przyrost naturalny", "różnica liczby urodzeń i zgonów"), ("emigracja", "wyjazd z kraju na stałe"), ("imigracja", "przyjazd do kraju na stałe"),
                                      ("urbanizacja", "wzrost liczby ludności w miastach"), ("gęstość zaludnienia", "liczba osób na 1 km²"), ("suburbanizacja", "przeprowadzki z miasta na przedmieścia"),
                                      ("starzenie się społeczeństwa", "rośnie odsetek osób starszych")], "Co oznacza {k}?", "Jak nazywamy: {v}?"),
           ("Sektory gospodarki", {"rolnictwo": ["uprawa pszenicy", "sady jabłoniowe na Mazowszu", "hodowla bydła na Podlasiu", "uprawa ziemniaków", "pszczelarstwo", "uprawa rzepaku"],
                                   "przemysł": ["fabryka samochodów", "huta miedzi w Głogowie", "kopalnia węgla na Śląsku", "stocznia w Gdańsku", "zakład przetwórstwa mleka", "fabryka mebli"],
                                   "usługi": ["szkoła", "szpital", "bank", "hotel w Zakopanem", "sklep internetowy", "transport kolejowy"]})],
          ["Polska ma około 37 milionów mieszkańców.", "Warszawa jest największym miastem Polski.", "Kraków jest stolicą województwa małopolskiego.", "Najwięcej osób pracuje w usługach.",
           "Przyrost naturalny w Polsce jest ujemny.", "Śląsk jest gęsto zaludniony.", "Emigracja to wyjazd z kraju.", "Społeczeństwo Polski się starzeje."],
          [("Polska ma 80 milionów mieszkańców.", "Ma około 37 milionów."), ("Stolicą województwa pomorskiego jest Szczecin.", "Stolicą jest Gdańsk."),
           ("Większość Polaków pracuje w rolnictwie.", "Najwięcej osób pracuje w usługach."), ("Podlaskie jest najgęściej zaludnione.", "Najgęściej zaludnione jest śląskie."),
           ("Imigracja to wyjazd z kraju.", "Imigracja to przyjazd do kraju."), ("W Polsce rodzi się coraz więcej dzieci.", "Urodzeń jest mniej niż zgonów."),
           ("Szpital należy do rolnictwa.", "Szpital to usługi."), ("Urbanizacja to przeprowadzki na wieś.", "Urbanizacja to wzrost liczby ludności w miastach.")],
          "ludności i gospodarce Polski", "earths-systems"),
    ]


# ------------------------------------------------------------ klasa 8
def K8():
    return [
        H("BI", "genetyka", "Genetyka", "Genetyka",
          "DNA, gen, chromosom, kod genetyczny, dziedziczenie cech według Mendla, allele dominujące i recesywne, krzyżówki genetyczne, dziedziczenie płci i grup krwi, mutacje.",
          "DNA, geny, allele, krzyżówki, płeć, grupy krwi i mutacje",
          "Gen to fragment DNA z informacją o cesze", "Allel dominujący zapisujemy wielką literą.",
          ["Informacja genetyczna jest zapisana w DNA. DNA tworzy chromosomy w jądrze komórkowym. Człowiek ma 46 chromosomów (23 pary).",
           "Gen to fragment DNA zawierający informację o jednej cesze. Każdy gen ma dwie wersje – allele: jeden od matki, drugi od ojca.",
           "Allel dominujący (A) ujawnia się zawsze, recesywny (a) tylko u homozygoty aa. Wyniki krzyżówek przewidujemy szachownicą Punnetta."],
          [("Rodzice Aa × Aa. Jaki procent dzieci będzie aa?", ["AA, Aa, Aa, aa"], "25%"), ("Kto decyduje o płci dziecka?", ["Ojciec przekazuje X albo Y."], "chromosom od ojca")],
          [("Heterozygota ma dwa takie same allele", "Heterozygota ma dwa różne allele (Aa)"), ("Mutacje są zawsze szkodliwe", "Mutacje mogą być szkodliwe, obojętne lub korzystne")],
          [("Co to jest genotyp i fenotyp?", "Genotyp to zestaw alleli (np. Aa), a fenotyp to wygląd lub cecha, którą widać (np. brązowe oczy)."),
           ("Do czego służą badania DNA?", "Do ustalania ojcostwa, wykrywania chorób genetycznych i w kryminalistyce.")],
          [("Pojęcia genetyczne", [("gen", "fragment DNA z informacją o cesze"), ("allel", "jedna z wersji genu"), ("chromosom", "struktura z DNA w jądrze"), ("homozygota", "dwa jednakowe allele"),
                                   ("heterozygota", "dwa różne allele"), ("genotyp", "zestaw alleli organizmu"), ("fenotyp", "widoczne cechy organizmu"), ("mutacja", "trwała zmiana w DNA")], "Co to jest {k}?", "Jak nazywamy: {v}?"),
           ("Genotypy", [("AA", "homozygota dominująca"), ("aa", "homozygota recesywna"), ("Aa", "heterozygota"), ("XX", "kobieta"), ("XY", "mężczyzna")], "Jak nazywamy genotyp: {k}?", None,
            ["mutant", "allel"]),
           ("Choroby i cechy", {"choroby genetyczne": ["mukowiscydoza", "hemofilia", "zespół Downa", "fenyloketonuria", "daltonizm", "anemia sierpowata"],
                                "choroby zakaźne": ["grypa", "gruźlica", "ospa wietrzna", "odra", "borelioza", "angina"]})],
          ["Informacja genetyczna jest zapisana w DNA.", "Człowiek ma 46 chromosomów.", "Gen ma dwa allele.", "Mężczyzna ma chromosomy XY.", "Allel dominujący zapisujemy wielką literą.",
           "Mukowiscydoza jest chorobą genetyczną.", "Fenotyp to widoczne cechy.", "Mutacja to zmiana w DNA."],
          [("Człowiek ma 23 chromosomy w każdej komórce ciała.", "Ma 46, czyli 23 pary."), ("Heterozygota ma dwa takie same allele.", "Ma dwa różne allele."),
           ("Kobieta ma chromosomy XY.", "Kobieta ma XX."), ("Grypa jest chorobą genetyczną.", "Grypa jest chorobą zakaźną."),
           ("Allel recesywny ujawnia się zawsze.", "Recesywny ujawnia się tylko u aa."), ("Wszystkie mutacje są szkodliwe.", "Mogą być też obojętne lub korzystne."),
           ("Genotyp to kolor oczu.", "Kolor oczu to fenotyp."), ("DNA jest tylko w komórkach mózgu.", "DNA jest w prawie wszystkich komórkach.")],
          "genetyce", "living-things-and-ecosystems", calc=c_gen),
        H("BI", "ewolucja-i-ekologia", "Ewolucja i ekologia", "Ewolucja i ekologia",
          "Dowody ewolucji, dobór naturalny i sztuczny, pochodzenie człowieka; populacja i jej cechy, zależności między organizmami, ekosystem, łańcuchy pokarmowe, obieg materii i przepływ energii.",
          "dobór naturalny, skamieniałości, populacja, zależności, łańcuchy pokarmowe",
          "Przeżywają organizmy najlepiej przystosowane", "Energia płynie, materia krąży.",
          ["Ewolucja to stopniowe zmiany organizmów w ciągu wielu pokoleń. Dowodami są skamieniałości, podobieństwa budowy i DNA.",
           "Dobór naturalny: przeżywają i rozmnażają się osobniki najlepiej przystosowane. Dobór sztuczny prowadzi człowiek, tworząc rasy i odmiany.",
           "W ekosystemie energia przepływa od producentów do konsumentów i ucieka jako ciepło, a materia krąży dzięki destruentom."],
          [("Kto opisał dobór naturalny?", ["Podróżował na statku Beagle."], "Karol Darwin"), ("Jaka zależność łączy jemiołę i drzewo?", ["Jemioła pobiera wodę z drzewa."], "półpasożytnictwo")],
          [("Organizmy zmieniają się, bo tego chcą", "Zmiany wynikają z mutacji i doboru naturalnego"), ("W łańcuchu pokarmowym energii przybywa", "Na każdym poziomie energii ubywa")],
          [("Co to jest gatunek inwazyjny?", "Gatunek przeniesiony przez człowieka, który wypiera rodzime gatunki, np. barszcz Sosnowskiego czy szop pracz."),
           ("Dlaczego bioróżnorodność jest ważna?", "Bogate ekosystemy lepiej znoszą zmiany. Każdy gatunek pełni w nich jakąś rolę.")],
          [("Zależności między organizmami", [("pszczoła i kwiat", "mutualizm"), ("lis i zając", "drapieżnictwo"), ("tasiemiec i człowiek", "pasożytnictwo"), ("sarna i jeleń jedzące tę samą trawę", "konkurencja"),
                                              ("grzyb i glon w porostach", "mutualizm"), ("kleszcz i pies", "pasożytnictwo"), ("sowa i mysz", "drapieżnictwo"), ("dwa drzewa walczące o światło", "konkurencja")],
            "Jaka zależność łączy: {k}?", None),
           ("Dowody i mechanizmy ewolucji", [("skamieniałości", "szczątki organizmów sprzed milionów lat"), ("narządy homologiczne", "podobna budowa, różna funkcja, np. ręka i skrzydło nietoperza"),
                                             ("narządy szczątkowe", "zanikające narządy, np. kość ogonowa człowieka"), ("dobór naturalny", "przeżywają osobniki najlepiej przystosowane"),
                                             ("dobór sztuczny", "człowiek wybiera osobniki do rozmnażania"), ("archeopteryks", "forma przejściowa między gadami a ptakami")], "Czym jest {k}?", "Co to jest: {v}?"),
           ("Poziomy w ekosystemie", {"producenci": ["sosna", "trawa", "glony", "fitoplankton", "mech", "pszenica"], "konsumenci": ["sarna", "lis", "dzięcioł", "biedronka", "szczupak", "człowiek"],
                                      "destruenci": ["bakterie glebowe", "grzyby pleśniowe", "dżdżownica", "pierścienica rozkładająca liście", "drożdże w glebie", "huba na martwym drzewie"]})],
          ["Karol Darwin opisał dobór naturalny.", "Skamieniałości są dowodem ewolucji.", "Pszczoła i kwiat to przykład mutualizmu.", "Tasiemiec jest pasożytem.", "Rośliny są producentami.",
           "Energia w łańcuchu pokarmowym ubywa.", "Destruenci rozkładają szczątki.", "Dobór sztuczny prowadzi człowiek."],
          [("Dobór naturalny opisał Mendel.", "Opisał go Karol Darwin."), ("Lis i zając to przykład mutualizmu.", "To drapieżnictwo."),
           ("W łańcuchu pokarmowym energii przybywa.", "Energii ubywa."), ("Grzyby są producentami.", "Grzyby są destruentami."),
           ("Organizmy zmieniają się, bo chcą.", "Zmiany wynikają z mutacji i doboru naturalnego."), ("Kleszcz pomaga psu.", "Kleszcz jest pasożytem."),
           ("Materia w ekosystemie znika.", "Materia krąży dzięki destruentom."), ("Dobór sztuczny zachodzi bez udziału człowieka.", "Dobór sztuczny prowadzi człowiek.")],
          "ewolucji i ekologii", "living-things-and-ecosystems"),
        H("BI", "ochrona-przyrody-i-roznorodnosc", "Różnorodność biologiczna i ochrona przyrody", "Ochrona przyrody",
          "Różnorodność biologiczna i jej zagrożenia, formy ochrony przyrody w Polsce, gatunki chronione i wymarłe, zrównoważony rozwój, ochrona środowiska na co dzień.",
          "bioróżnorodność, zagrożenia, parki narodowe, gatunki chronione i zrównoważony rozwój",
          "Chronimy gatunki i całe ekosystemy", "W Polsce są 23 parki narodowe.",
          ["Różnorodność biologiczna to bogactwo genów, gatunków i ekosystemów. Zagrażają jej m.in. niszczenie siedlisk, zanieczyszczenia, gatunki inwazyjne i zmiana klimatu.",
           "Formy ochrony przyrody w Polsce: parki narodowe, rezerwaty, parki krajobrazowe, obszary Natura 2000, pomniki przyrody i ochrona gatunkowa.",
           "Zrównoważony rozwój oznacza korzystanie z zasobów tak, by wystarczyło ich także dla przyszłych pokoleń."],
          [("Który gatunek uratowano w Puszczy Białowieskiej?", ["To największy ssak Europy."], "żubra"), ("Jaki dziki przodek bydła wyginął w Polsce w XVII wieku?", ["Ostatni osobnik padł w 1627 roku."], "tur")],
          [("Park krajobrazowy jest chroniony ściślej niż park narodowy", "Najściślejszą ochroną są parki narodowe"), ("Barszcz Sosnowskiego to rodzima roślina", "To gatunek inwazyjny i parzący")],
          [("Jak każdy może chronić przyrodę?", "Segregować śmieci, nie zostawiać odpadów w lesie, oszczędzać wodę i energię, sadzić rośliny miododajne."),
           ("Co to jest Czerwona Księga?", "Spis gatunków zagrożonych wyginięciem, z oceną, jak bardzo są zagrożone.")],
          [("Parki narodowe", [("Białowieski", "żubry i puszcza nizinna"), ("Tatrzański", "kozice i świstaki"), ("Słowiński", "ruchome wydmy"), ("Biebrzański", "bagna i łosie"),
                               ("Wigierski", "jeziora i bobry"), ("Karkonoski", "torfowiska i Śnieżka"), ("Pieniński", "przełom Dunajca"), ("Kampinoski", "wydmy i puszcza pod Warszawą")],
            "Z czego słynie park narodowy {k}?", "Który park narodowy słynie z tego: {v}?"),
           ("Zagrożenia bioróżnorodności", {"zagrożenia": ["wycinanie lasów", "osuszanie bagien", "gatunki inwazyjne", "kłusownictwo", "zanieczyszczenie rzek", "nadmierne połowy ryb"],
                                            "działania ochronne": ["tworzenie rezerwatów", "przejścia dla zwierząt nad autostradami", "ogrody botaniczne i banki nasion", "reintrodukcja gatunków", "ograniczenie połowów", "budki lęgowe dla ptaków"]}),
           ("Gatunki chronione i inwazyjne", {"gatunki chronione w Polsce": ["żubr", "niedźwiedź brunatny", "wilk", "bocian czarny", "szarotka", "storczyk"],
                                              "gatunki inwazyjne w Polsce": ["barszcz Sosnowskiego", "szop pracz", "norka amerykańska", "nawłoć kanadyjska", "rak pręgowaty", "jenot"]})],
          ["W Polsce są 23 parki narodowe.", "Żubry żyją w Puszczy Białowieskiej.", "Barszcz Sosnowskiego jest gatunkiem inwazyjnym.", "Wilk jest w Polsce chroniony.",
           "Osuszanie bagien zagraża przyrodzie.", "Natura 2000 to europejska sieć obszarów chronionych.", "Zrównoważony rozwój dba o przyszłe pokolenia.", "Tur wyginął w XVII wieku."],
          [("Szop pracz jest rodzimym gatunkiem Polski.", "To gatunek inwazyjny z Ameryki."), ("Park krajobrazowy chroni przyrodę ściślej niż park narodowy.", "Najściślej chronią parki narodowe."),
           ("Wycinanie lasów chroni bioróżnorodność.", "Wycinanie lasów jej zagraża."), ("Żubr wyginął w Polsce.", "Żubra uratowano i żyje w Puszczy Białowieskiej."),
           ("W Polsce jest 5 parków narodowych.", "Jest ich 23."), ("Kozice żyją nad Bałtykiem.", "Kozice żyją w Tatrach."),
           ("Gatunki inwazyjne pomagają rodzimym.", "Wypierają rodzime gatunki."), ("Przejścia dla zwierząt szkodzą przyrodzie.", "Pomagają zwierzętom bezpiecznie migrować.")],
          "ochronie przyrody", "earths-systems"),
        H("CH", "kwasy-i-wodorotlenki", "Kwasy, wodorotlenki i odczyn roztworów", "Kwasy i wodorotlenki",
          "Wzory i właściwości kwasów i wodorotlenków, dysocjacja jonowa, wskaźniki i skala pH, odczyn kwasowy, obojętny i zasadowy, reakcja zobojętniania, bezpieczne obchodzenie się z kwasami i zasadami.",
          "wzory kwasów i wodorotlenków, wskaźniki, skala pH i zobojętnianie",
          "pH poniżej 7 – kwaśne, powyżej 7 – zasadowe", "Kwas + zasada → sól + woda.",
          ["Kwasy mają w cząsteczce atomy wodoru i resztę kwasową, np. HCl, H₂SO₄. W wodzie odszczepiają jony H⁺, które nadają odczyn kwasowy.",
           "Wodorotlenki zbudowane są z metalu i grup OH, np. NaOH, Ca(OH)₂. Roztwory wodorotlenków mają odczyn zasadowy.",
           "Odczyn mierzymy w skali pH: poniżej 7 kwasowy, 7 obojętny, powyżej 7 zasadowy. Fenoloftaleina barwi się na malinowo w zasadach."],
          [("Jaki odczyn ma roztwór o pH 3?", ["pH mniejsze od 7."], "kwasowy"), ("Co powstaje w reakcji HCl i NaOH?", ["Kwas + zasada → sól + woda"], "NaCl i H₂O")],
          [("Do kwasu wlewamy wodę", "Zawsze wlewamy kwas do wody, powoli"), ("Fenoloftaleina barwi się w kwasie na malinowo", "W kwasie jest bezbarwna, malinowa jest w zasadzie")],
          [("Jakie kwasy są w kuchni?", "Kwas octowy w occie, kwas cytrynowy w cytrynach, kwas mlekowy w jogurcie i kefirze."),
           ("Co zrobić, gdy kwas lub zasada dostanie się na skórę?", "Natychmiast spłukać dużą ilością zimnej wody i powiedzieć nauczycielowi.")],
          [("Wzory i nazwy", [("HCl", "kwas chlorowodorowy"), ("H₂SO₄", "kwas siarkowy(VI)"), ("HNO₃", "kwas azotowy(V)"), ("H₃PO₄", "kwas fosforowy(V)"), ("H₂CO₃", "kwas węglowy"),
                               ("NaOH", "wodorotlenek sodu"), ("KOH", "wodorotlenek potasu"), ("Ca(OH)₂", "wodorotlenek wapnia")], "Jak nazywa się związek {k}?", "Jaki wzór ma {v}?"),
           ("Odczyn substancji", [("sok z cytryny", "kwasowy"), ("ocet", "kwasowy"), ("sok żołądkowy", "kwasowy"), ("woda destylowana", "obojętny"), ("roztwór soli kuchennej", "obojętny"),
                                  ("mydło", "zasadowy"), ("płyn do udrażniania rur", "zasadowy"), ("woda wapienna", "zasadowy"), ("cola", "kwasowy"), ("roztwór sody oczyszczonej", "zasadowy")],
            "Jaki odczyn ma {k}?", None, ["utleniający", "metaliczny"]),
           ("Wskaźniki", [("fenoloftaleina w zasadzie", "barwa malinowa"), ("fenoloftaleina w kwasie", "bezbarwna"), ("oranż metylowy w kwasie", "barwa czerwona"), ("oranż metylowy w zasadzie", "barwa żółta"),
                          ("uniwersalny papierek w kwasie", "barwa czerwona lub różowa"), ("uniwersalny papierek w zasadzie", "barwa niebieska lub granatowa"), ("wywar z czerwonej kapusty w zasadzie", "barwa zielona")],
            "Jaką barwę ma {k}?", None)],
          ["pH mniejsze od 7 oznacza odczyn kwasowy.", "Woda destylowana ma odczyn obojętny.", "Fenoloftaleina w zasadzie jest malinowa.", "Kwas + zasada daje sól i wodę.", "NaOH to wodorotlenek sodu.",
           "Kwas wlewamy do wody.", "Ocet ma odczyn kwasowy.", "Mydło ma odczyn zasadowy."],
          [("pH 10 oznacza odczyn kwasowy.", "pH 10 to odczyn zasadowy."), ("Fenoloftaleina w kwasie jest malinowa.", "W kwasie jest bezbarwna."),
           ("Do kwasu wlewamy wodę.", "Kwas wlewamy do wody."), ("HCl to wodorotlenek.", "HCl to kwas chlorowodorowy."),
           ("Woda destylowana ma pH 2.", "Ma pH 7."), ("Mydło ma odczyn kwasowy.", "Mydło ma odczyn zasadowy."),
           ("Zobojętnianie daje kwas i zasadę.", "Daje sól i wodę."), ("Ca(OH)₂ to kwas węglowy.", "To wodorotlenek wapnia.")],
          "kwasach i wodorotlenkach", "matter"),
        H("CH", "sole-i-reakcje-chemiczne", "Sole i reakcje chemiczne", "Sole i reakcje",
          "Budowa i nazwy soli, sposoby otrzymywania soli, rozpuszczalność, reakcje strąceniowe, zapis i uzgadnianie równań reakcji, prawo zachowania masy, obliczenia masy cząsteczkowej.",
          "wzory i nazwy soli, równania reakcji, prawo zachowania masy i masa cząsteczkowa",
          "Masa substratów = masa produktów", "Sól to metal i reszta kwasowa.",
          ["Sole zbudowane są z kationów metalu i anionów reszty kwasowej, np. NaCl – chlorek sodu, CaCO₃ – węglan wapnia.",
           "Sole otrzymujemy m.in. w reakcji kwasu z zasadą, kwasu z metalem, kwasu z tlenkiem metalu.",
           "W reakcji chemicznej atomy się nie tworzą ani nie znikają. Masa substratów równa się masie produktów. Równanie uzgadniamy, dobierając współczynniki."],
          [("Oblicz masę cząsteczkową H₂O (H = 1 u, O = 16 u).", ["2 · 1 + 16"], "18 u"), ("Uzgodnij: H₂ + O₂ → H₂O", ["2H₂ + O₂ → 2H₂O"], "współczynniki 2, 1, 2")],
          [("Współczynnik zmieniamy, dopisując indeks", "Indeksów we wzorze nie zmieniamy, dobieramy tylko współczynniki"), ("Masa produktów jest mniejsza, bo gaz uleciał", "Masa się zgadza, jeśli policzymy też gaz")],
          [("Gdzie spotykamy sole?", "Sól kuchenna (NaCl), kreda i marmur (CaCO₃), gips (CaSO₄), saletra w nawozach (azotany)."),
           ("Co to jest reakcja strąceniowa?", "Reakcja, w której powstaje nierozpuszczalna sól wypadająca jako osad.")],
          [("Nazwy soli", [("NaCl", "chlorek sodu"), ("CaCO₃", "węglan wapnia"), ("CuSO₄", "siarczan(VI) miedzi(II)"), ("KNO₃", "azotan(V) potasu"), ("Na₂SO₄", "siarczan(VI) sodu"),
                            ("CaCl₂", "chlorek wapnia"), ("AgCl", "chlorek srebra"), ("Ca₃(PO₄)₂", "fosforan(V) wapnia")], "Jak nazywa się sól {k}?", "Jaki wzór ma {v}?"),
           ("Sposoby otrzymywania soli", [("HCl + NaOH", "NaCl + H₂O"), ("2HCl + Mg", "MgCl₂ + H₂"), ("2HCl + CaO", "CaCl₂ + H₂O"), ("H₂SO₄ + 2KOH", "K₂SO₄ + 2H₂O"), ("2HNO₃ + CuO", "Cu(NO₃)₂ + H₂O"),
                                          ("H₂SO₄ + Zn", "ZnSO₄ + H₂")], "Jakie są produkty reakcji: {k} → ?", "Jakie substraty dają: ? → {v}"),
           ("Sole w życiu", {"sole rozpuszczalne w wodzie": ["chlorek sodu", "azotan(V) potasu", "siarczan(VI) miedzi(II)", "chlorek wapnia", "siarczan(VI) sodu", "azotan(V) srebra"],
                             "sole praktycznie nierozpuszczalne": ["węglan wapnia", "chlorek srebra", "siarczan(VI) baru", "fosforan(V) wapnia", "węglan magnezu", "siarczek miedzi(II)"]})],
          ["Masa substratów równa się masie produktów.", "NaCl to chlorek sodu.", "Kreda to węglan wapnia.", "Kwas z zasadą daje sól i wodę.", "Kwas z magnezem daje sól i wodór.",
           "W równaniu dobieramy współczynniki.", "Masa cząsteczkowa wody to 18 u.", "Chlorek srebra jest praktycznie nierozpuszczalny."],
          [("W reakcji chemicznej atomy znikają.", "Atomy się nie tworzą i nie znikają."), ("CaCO₃ to chlorek wapnia.", "CaCO₃ to węglan wapnia."),
           ("Uzgadniając równanie, zmieniamy indeksy.", "Dobieramy tylko współczynniki."), ("Kwas z metalem daje sól i wodę.", "Kwas z metalem daje sól i wodór."),
           ("Masa produktów zawsze jest mniejsza od masy substratów.", "Masy są równe."), ("Węglan wapnia dobrze rozpuszcza się w wodzie.", "Jest praktycznie nierozpuszczalny."),
           ("Masa cząsteczkowa H₂O to 17 u.", "To 18 u."), ("NaCl to siarczan sodu.", "NaCl to chlorek sodu.")],
          "solach i reakcjach", "matter", calc=c_chem),
        H("CH", "zwiazki-wegla", "Związki węgla z wodorem i pochodne", "Związki węgla",
          "Węglowodory nasycone i nienasycone (alkany, alkeny, alkiny), szeregi homologiczne, alkohole, kwasy karboksylowe, estry, tłuszcze, białka i cukry.",
          "alkany, alkeny, alkiny, alkohole, kwasy karboksylowe, tłuszcze, białka i cukry",
          "Alkany mają tylko wiązania pojedyncze", "Grupa –OH to alkohol, –COOH to kwas karboksylowy.",
          ["Węglowodory zbudowane są tylko z węgla i wodoru. Alkany mają wiązania pojedyncze (CₙH₂ₙ₊₂), alkeny – jedno podwójne (CₙH₂ₙ), alkiny – jedno potrójne (CₙH₂ₙ₋₂).",
           "Alkohole mają grupę hydroksylową –OH (etanol C₂H₅OH). Kwasy karboksylowe mają grupę karboksylową –COOH (kwas octowy CH₃COOH).",
           "Tłuszcze to estry glicerolu i kwasów tłuszczowych. Białka są zbudowane z aminokwasów, a skrobia i celuloza z glukozy."],
          [("Jaki wzór ma propan?", ["Alkan z 3 atomami węgla: C₃H₂·₃₊₂"], "C₃H₈"), ("Jak wykryć skrobię?", ["Używamy roztworu jodu."], "jod barwi ją na granatowo")],
          [("Metanol można pić jak etanol", "Metanol jest silnie trujący, już mała ilość może spowodować ślepotę lub śmierć"), ("Wszystkie tłuszcze są stałe", "Oleje roślinne są ciekłe")],
          [("Skąd pochodzą węglowodory?", "Głównie z ropy naftowej i gazu ziemnego. Z ropy otrzymuje się benzynę, olej napędowy i asfalt."),
           ("Jak wykryć białko?", "Kwas azotowy(V) barwi białko na żółto (reakcja ksantoproteinowa), a stężony roztwór soli ścina białko.")],
          [("Wzory związków", [("metan", "CH₄"), ("etan", "C₂H₆"), ("propan", "C₃H₈"), ("eten", "C₂H₄"), ("etyn", "C₂H₂"), ("etanol", "C₂H₅OH"), ("kwas octowy", "CH₃COOH"), ("glukoza", "C₆H₁₂O₆")],
            "Jaki wzór ma {k}?", "Jaki związek ma wzór {v}?"),
           ("Grupy związków", {"alkany": ["metan", "etan", "propan", "butan", "pentan", "heksan"], "alkeny i alkiny": ["eten", "propen", "buten", "etyn", "propyn", "butyn"],
                               "alkohole": ["metanol", "etanol", "glicerol", "propanol", "butanol", "glikol etylenowy"], "kwasy karboksylowe": ["kwas octowy", "kwas mrówkowy", "kwas masłowy", "kwas stearynowy", "kwas palmitynowy", "kwas oleinowy"]}),
           ("Związki w życiu", [("etanol", "składnik napojów alkoholowych i płynów do spryskiwaczy"), ("kwas octowy", "składnik octu"), ("glicerol", "składnik kosmetyków"), ("metan", "główny składnik gazu ziemnego"),
                                ("celuloza", "budulec ścian komórek roślin, papier"), ("skrobia", "zapas cukru w ziemniakach"), ("eten", "przyspiesza dojrzewanie owoców, surowiec polietylenu")],
            "Gdzie spotykamy {k}?", "Który związek to {v}?")],
          ["Metan ma wzór CH₄.", "Alkany mają tylko wiązania pojedyncze.", "Etanol ma grupę –OH.", "Kwas octowy jest składnikiem octu.", "Jod barwi skrobię na granatowo.",
           "Metanol jest trujący.", "Białka zbudowane są z aminokwasów.", "Gaz ziemny to głównie metan."],
          [("Alkeny mają tylko wiązania pojedyncze.", "Alkeny mają wiązanie podwójne."), ("Metanol można bezpiecznie pić.", "Metanol jest silnie trujący."),
           ("Etan ma wzór C₂H₄.", "Etan to C₂H₆, a C₂H₄ to eten."), ("Jod barwi białko na granatowo.", "Jod barwi na granatowo skrobię."),
           ("Białka zbudowane są z glukozy.", "Białka zbudowane są z aminokwasów."), ("Grupa –COOH to alkohol.", "Grupa –COOH to grupa karboksylowa."),
           ("Wszystkie tłuszcze są stałe.", "Oleje roślinne są ciekłe."), ("Gaz ziemny to głównie etanol.", "Gaz ziemny to głównie metan.")],
          "związkach węgla", "matter"),
        H("FI", "prad-elektryczny", "Prąd elektryczny", "Prąd elektryczny",
          "Elektryzowanie ciał, ładunki elektryczne, przewodniki i izolatory, natężenie i napięcie prądu, prawo Ohma, opór, połączenia szeregowe i równoległe, moc i praca prądu, bezpieczeństwo.",
          "ładunki, natężenie, napięcie, prawo Ohma, moc prądu i kWh",
          "I = U : R (prawo Ohma)", "P = U · I, E = P · t",
          ["Ładunki jednoimienne się odpychają, różnoimienne przyciągają. Prąd to uporządkowany ruch ładunków. Natężenie (A) mierzymy amperomierzem, napięcie (V) woltomierzem.",
           "Prawo Ohma: natężenie prądu jest wprost proporcjonalne do napięcia: I = U : R. Opór R mierzymy w omach (Ω).",
           "Moc prądu to P = U · I. Energię elektryczną zużytą w domu liczymy w kilowatogodzinach: E = P · t."],
          [("Napięcie 12 V, natężenie 0,5 A. Opór?", ["R = U : I = 12 : 0,5"], "24 Ω"), ("Żelazko 2000 W pracuje 30 min. Ile kWh?", ["2 kW · 0,5 h"], "1 kWh")],
          [("Amperomierz włączamy równolegle", "Amperomierz włączamy szeregowo, a woltomierz równolegle"), ("Przy połączeniu równoległym opór się sumuje", "Sumuje się przy połączeniu szeregowym")],
          [("Ile kosztuje praca urządzenia?", "Mnożymy moc w kW przez czas w godzinach i przez cenę 1 kWh, np. 2 kW · 3 h · 1 zł = 6 zł."),
           ("Dlaczego w domu gniazdka są połączone równolegle?", "Wtedy każde urządzenie ma pełne napięcie 230 V i działa niezależnie od innych.")],
          [("Wielkości elektryczne", [("natężenie prądu", "amper (A)"), ("napięcie", "wolt (V)"), ("opór elektryczny", "om (Ω)"), ("moc", "wat (W)"), ("ładunek elektryczny", "kulomb (C)"),
                                      ("energia elektryczna", "kilowatogodzina (kWh)")], "W czym mierzymy: {k}?", "Jaką wielkość mierzymy w jednostce: {v}?"),
           ("Przyrządy i elementy", [("amperomierz", "mierzy natężenie, włączamy szeregowo"), ("woltomierz", "mierzy napięcie, włączamy równolegle"), ("bezpiecznik", "przerywa obwód przy przeciążeniu"),
                                     ("opornik", "ogranicza natężenie prądu"), ("dioda LED", "świeci przy przepływie prądu w jedną stronę"), ("ogniwo", "źródło napięcia"), ("uziemienie", "odprowadza ładunek do ziemi")],
            "Co robi {k}?", "Który element {v}?"),
           ("Przewodniki i izolatory", {"przewodniki": ["miedź", "srebro", "aluminium", "grafit", "roztwór soli", "ciało człowieka"],
                                        "izolatory": ["guma", "porcelana", "szkło", "suche drewno", "PCV", "powietrze suche"]})],
          ["I = U : R.", "Natężenie mierzymy w amperach.", "Woltomierz włączamy równolegle.", "Ładunki jednoimienne się odpychają.", "Moc prądu P = U · I.",
           "Miedź jest przewodnikiem.", "W domu napięcie w gniazdku wynosi 230 V.", "Bezpiecznik chroni przed przeciążeniem."],
          [("Napięcie mierzymy w amperach.", "Napięcie mierzymy w woltach."), ("Amperomierz włączamy równolegle.", "Amperomierz włączamy szeregowo."),
           ("Ładunki różnoimienne się odpychają.", "Różnoimienne się przyciągają."), ("Guma dobrze przewodzi prąd.", "Guma jest izolatorem."),
           ("Opór mierzymy w watach.", "Opór mierzymy w omach."), ("Kilowatogodzina to jednostka mocy.", "To jednostka energii."),
           ("Większe napięcie daje mniejsze natężenie przy tym samym oporze.", "Większe napięcie daje większe natężenie."), ("Ciało człowieka nie przewodzi prądu.", "Ciało człowieka przewodzi prąd.")],
          "prądzie elektrycznym", "energy", calc=c_prad),
        H("FI", "drgania-i-fale", "Drgania i fale", "Drgania i fale",
          "Ruch drgający, okres i częstotliwość, wahadło, fale mechaniczne, długość i prędkość fali, dźwięk, jego wysokość i głośność, infradźwięki i ultradźwięki, fale elektromagnetyczne.",
          "okres, częstotliwość, długość fali, dźwięk, ultradźwięki i fale elektromagnetyczne",
          "v = λ · f", "f = 1 : T, częstotliwość w hercach",
          ["Okres T to czas jednego pełnego drgania, a częstotliwość f to liczba drgań w ciągu sekundy: f = 1 : T. Jednostką częstotliwości jest herc (Hz).",
           "Fala przenosi energię, nie przenosząc materii. Prędkość fali v = λ · f, gdzie λ to długość fali.",
           "Człowiek słyszy dźwięki od około 20 Hz do 20 000 Hz. Niższe to infradźwięki, wyższe – ultradźwięki. Światło i fale radiowe to fale elektromagnetyczne."],
          [("Wahadło wykonuje 2 drgania na sekundę. Okres?", ["T = 1 : f = 1 : 2"], "0,5 s"), ("Fala ma λ = 2 m i f = 5 Hz. Prędkość?", ["v = 2 · 5"], "10 m/s")],
          [("Fala przenosi wodę z miejsca na miejsce", "Fala przenosi energię, cząsteczki wody drgają w miejscu"), ("Wyższy dźwięk to głośniejszy dźwięk", "Wysokość zależy od częstotliwości, głośność od amplitudy")],
          [("Gdzie stosuje się ultradźwięki?", "W badaniu USG, w echosondach statków, w myjkach ultradźwiękowych. Nietoperze i delfiny używają ich do echolokacji."),
           ("Jak szybko biegnie światło?", "Około 300 000 km/s. Dźwięk w powietrzu biegnie tylko około 340 m/s.")],
          [("Pojęcia ruchu drgającego i fal", [("okres", "czas jednego pełnego drgania"), ("częstotliwość", "liczba drgań w ciągu sekundy"), ("amplituda", "największe wychylenie z położenia równowagi"),
                                               ("długość fali", "odległość między sąsiednimi grzbietami"), ("echo", "fala dźwiękowa odbita od przeszkody"), ("rezonans", "silne drgania przy pobudzaniu z częstotliwością własną")],
            "Co to jest {k}?", "Jak nazywamy: {v}?"),
           ("Rodzaje fal", {"fale mechaniczne": ["dźwięk", "fala na wodzie", "fala sejsmiczna", "ultradźwięki", "infradźwięki", "fala na linie"],
                            "fale elektromagnetyczne": ["światło widzialne", "fale radiowe", "mikrofale", "promieniowanie rentgenowskie", "podczerwień", "nadfiolet"]}),
           ("Zastosowania fal", [("ultradźwięki", "badanie USG"), ("mikrofale", "podgrzewanie jedzenia w kuchence"), ("promieniowanie rentgenowskie", "zdjęcie złamanej kości"), ("fale radiowe", "radio i telefonia komórkowa"),
                                 ("podczerwień", "pilot do telewizora i kamera termowizyjna"), ("nadfiolet", "opalanie, wykrywanie fałszywych banknotów"), ("infradźwięki", "porozumiewanie się słoni")],
            "Gdzie wykorzystujemy {k}?", "Jakie fale wykorzystujemy tu: {v}?")],
          ["Częstotliwość mierzymy w hercach.", "f = 1 : T.", "Fala przenosi energię.", "Dźwięk nie rozchodzi się w próżni.", "Ultradźwięki mają częstotliwość powyżej 20 000 Hz.",
           "Światło jest falą elektromagnetyczną.", "Echo to odbity dźwięk.", "USG wykorzystuje ultradźwięki."],
          [("Częstotliwość mierzymy w sekundach.", "Częstotliwość mierzymy w hercach."), ("Fala przenosi wodę na brzeg.", "Fala przenosi energię, nie materię."),
           ("Dźwięk rozchodzi się w próżni.", "W próżni dźwięk się nie rozchodzi."), ("Dźwięk jest szybszy od światła.", "Światło jest dużo szybsze."),
           ("Ultradźwięki słyszy każdy człowiek.", "Człowiek ich nie słyszy."), ("Światło to fala mechaniczna.", "Światło to fala elektromagnetyczna."),
           ("Większa amplituda daje wyższy dźwięk.", "Większa amplituda daje głośniejszy dźwięk."), ("Rentgen wykorzystuje ultradźwięki.", "Rentgen wykorzystuje promieniowanie rentgenowskie.")],
          "drganiach i falach", "waves-and-light", calc=c_fale),
        H("FI", "optyka", "Optyka", "Optyka",
          "Rozchodzenie się światła, cień i półcień, odbicie od zwierciadeł płaskich i kulistych, załamanie światła, soczewki skupiające i rozpraszające, oko i wady wzroku, rozszczepienie światła.",
          "odbicie, załamanie, zwierciadła, soczewki, wady wzroku i rozszczepienie",
          "Kąt padania = kąt odbicia", "Krótkowzroczność korygują soczewki rozpraszające.",
          ["Światło w ośrodku jednorodnym biegnie po liniach prostych. Prawo odbicia: kąt odbicia równa się kątowi padania.",
           "Przechodząc z jednego ośrodka do drugiego, światło zmienia kierunek – załamuje się. Soczewka skupiająca zbiera promienie w ognisku, rozpraszająca je rozprasza.",
           "Krótkowzroczność korygujemy soczewkami rozpraszającymi, a dalekowzroczność – skupiającymi. Pryzmat rozszczepia światło białe na barwy tęczy."],
          [("Promień pada na lustro pod kątem 30°. Pod jakim kątem się odbija?", ["Kąt odbicia = kąt padania."], "30°"), ("Jaką soczewkę mają okulary krótkowidza?", ["Obraz powstaje przed siatkówką."], "rozpraszającą")],
          [("Lupa to soczewka rozpraszająca", "Lupa to soczewka skupiająca"), ("Kąt padania mierzymy od powierzchni lustra", "Kąty mierzymy od prostej prostopadłej do powierzchni")],
          [("Dlaczego łyżeczka w herbacie wygląda na złamaną?", "Światło załamuje się na granicy wody i powietrza, więc obraz zanurzonej części jest przesunięty."),
           ("Skąd się bierze tęcza?", "Krople deszczu działają jak małe pryzmaty: rozszczepiają światło słoneczne na barwy.")],
          [("Zjawiska optyczne", [("odbicie", "obraz w lustrze"), ("załamanie", "łyżeczka w wodzie wygląda na złamaną"), ("rozszczepienie", "tęcza i pryzmat"), ("rozproszenie", "jasne, niebieskie niebo w dzień"),
                                  ("cień", "obszar, do którego nie dociera światło"), ("całkowite wewnętrzne odbicie", "przesyłanie światła w światłowodzie")], "Gdzie widzimy {k}?", "Jakie zjawisko widzimy: {v}?"),
           ("Przyrządy optyczne", [("lupa", "soczewka skupiająca, powiększa obraz"), ("okulary dla krótkowidza", "soczewki rozpraszające"), ("okulary dla dalekowidza", "soczewki skupiające"),
                                   ("lusterko samochodowe wypukłe", "zwierciadło wypukłe, szersze pole widzenia"), ("reflektor latarki", "zwierciadło wklęsłe"), ("peryskop", "dwa lustra płaskie"),
                                   ("mikroskop", "dwie soczewki skupiające")], "Jak działa {k}?", "Który przyrząd to {v}?"),
           ("Soczewki i zwierciadła", {"skupiają światło": ["soczewka skupiająca", "lupa", "zwierciadło wklęsłe", "obiektyw aparatu", "soczewka oka", "kropla wody na liściu"],
                                       "rozpraszają światło": ["soczewka rozpraszająca", "zwierciadło wypukłe", "okulary krótkowidza", "lusterko na skrzyżowaniu", "wizjer w drzwiach", "łyżka (strona wypukła)"]})],
          ["Kąt odbicia równa się kątowi padania.", "Lupa to soczewka skupiająca.", "Krótkowzroczność korygują soczewki rozpraszające.", "Pryzmat rozszczepia światło białe.", "Światło biegnie po liniach prostych.",
           "Tęcza powstaje przez rozszczepienie światła.", "Peryskop ma lustra płaskie.", "Zwierciadło wklęsłe skupia światło."],
          [("Kąt odbicia jest dwa razy większy od kąta padania.", "Kąty są równe."), ("Lupa rozprasza światło.", "Lupa skupia światło."),
           ("Krótkowidz nosi soczewki skupiające.", "Krótkowidz nosi soczewki rozpraszające."), ("Światło białe jest jedną barwą.", "Składa się z wielu barw."),
           ("Zwierciadło wypukłe skupia światło.", "Zwierciadło wypukłe rozprasza światło."), ("Kąty mierzymy od powierzchni lustra.", "Mierzymy je od prostej prostopadłej."),
           ("Światło biegnie po łuku.", "Biegnie po liniach prostych."), ("Tęcza powstaje przez odbicie od chmur.", "Tęcza to rozszczepienie światła w kroplach.")],
          "optyce", "waves-and-light"),
        H("GE", "kontynenty-i-regiony-swiata", "Kontynenty i regiony świata", "Kontynenty świata",
          "Położenie i środowisko przyrodnicze Azji, Afryki, Ameryk, Australii i Antarktydy, największe góry, rzeki i pustynie świata, wybrane państwa i ich gospodarka.",
          "kontynenty, najwyższe góry, najdłuższe rzeki, pustynie i państwa",
          "Azja to największy kontynent", "Mount Everest to najwyższy szczyt Ziemi.",
          ["Na Ziemi jest siedem kontynentów: Azja, Afryka, Ameryka Północna, Ameryka Południowa, Antarktyda, Europa i Australia. Największa jest Azja.",
           "Najwyższy szczyt to Mount Everest w Himalajach (8848 m n.p.m.). Najdłuższe rzeki to Nil i Amazonka.",
           "W Afryce leży największa gorąca pustynia – Sahara. Antarktyda jest pokryta lądolodem i nie ma stałych mieszkańców."],
          [("Na którym kontynencie leży Sahara?", ["To kontynent na południe od Europy."], "w Afryce"), ("Która rzeka niesie najwięcej wody?", ["Płynie przez Brazylię."], "Amazonka")],
          [("Australia jest największym kontynentem", "Australia jest najmniejszym kontynentem"), ("Na Antarktydzie żyją niedźwiedzie polarne", "Niedźwiedzie polarne żyją w Arktyce, na Antarktydzie są pingwiny")],
          [("Ile ludzi mieszka na Ziemi?", "Ponad 8 miliardów. Najwięcej w Azji, zwłaszcza w Indiach i Chinach."),
           ("Co to są Chiny i Indie dla gospodarki świata?", "To najludniejsze państwa i wielkie gospodarki, ważni producenci przemysłowi i rolni.")],
          [("Rekordy świata", [("Mount Everest", "najwyższy szczyt Ziemi"), ("Nil", "jedna z najdłuższych rzek świata"), ("Amazonka", "rzeka o największym przepływie wody"), ("Sahara", "największa gorąca pustynia"),
                               ("Bajkał", "najgłębsze jezioro świata"), ("Morze Kaspijskie", "największe jezioro świata"), ("Rów Mariański", "najgłębsze miejsce w oceanie"), ("Grenlandia", "największa wyspa świata")],
            "Czym wyróżnia się {k}?", "Jak się nazywa: {v}?"),
           ("Obiekty i kontynenty", [("Himalaje", "Azja"), ("Kilimandżaro", "Afryka"), ("Andy", "Ameryka Południowa"), ("Góry Skaliste", "Ameryka Północna"), ("Wielka Rafa Koralowa", "Australia"),
                                     ("Nil", "Afryka"), ("Amazonka", "Ameryka Południowa"), ("Missisipi", "Ameryka Północna"), ("Jangcy", "Azja"), ("Sahara", "Afryka"), ("Gobi", "Azja"), ("Alpy", "Europa")],
            "Na którym kontynencie leży obiekt: {k}?", "Co znajduje się na kontynencie: {v}?"),
           ("Państwa i stolice", [("Chiny", "Pekin"), ("Indie", "Nowe Delhi"), ("Japonia", "Tokio"), ("Egipt", "Kair"), ("Brazylia", "Brasília"), ("Stany Zjednoczone", "Waszyngton"), ("Kanada", "Ottawa"),
                                  ("Australia", "Canberra"), ("Nigeria", "Abudża"), ("Kenia", "Nairobi")], "Jaka jest stolica państwa: {k}?", "Którego państwa stolicą jest {v}?")],
          ["Azja jest największym kontynentem.", "Mount Everest to najwyższy szczyt Ziemi.", "Sahara leży w Afryce.", "Amazonka płynie w Ameryce Południowej.", "Na Antarktydzie żyją pingwiny.",
           "Australia jest najmniejszym kontynentem.", "Bajkał to najgłębsze jezioro świata.", "Pekin jest stolicą Chin."],
          [("Australia jest największym kontynentem.", "Największa jest Azja."), ("Sahara leży w Azji.", "Sahara leży w Afryce."),
           ("Mount Everest leży w Andach.", "Leży w Himalajach."), ("Na Antarktydzie żyją niedźwiedzie polarne.", "Tam żyją pingwiny."),
           ("Stolicą Kanady jest Toronto.", "Stolicą Kanady jest Ottawa."), ("Nil płynie w Ameryce Południowej.", "Nil płynie w Afryce."),
           ("Grenlandia leży w Australii.", "Grenlandia leży w Ameryce Północnej."), ("Stolicą Brazylii jest Rio de Janeiro.", "Stolicą Brazylii jest Brasília.")],
          "kontynentach świata", "earths-systems"),
        H("GE", "klimat-i-strefy-swiata", "Strefy klimatyczne i krajobrazy świata", "Strefy klimatyczne",
          "Strefy klimatyczne i roślinne świata, czynniki kształtujące klimat, klimatogramy, wilgotne lasy równikowe, sawanny, pustynie, tajga, tundra, monsun, zmiany klimatu.",
          "strefy klimatyczne, krajobrazy świata, monsun i zmiany klimatu",
          "Im dalej od równika, tym chłodniej", "Na równiku jest gorąco i wilgotno przez cały rok.",
          ["Klimat zależy głównie od szerokości geograficznej, odległości od morza, wysokości nad poziomem morza i prądów morskich.",
           "Od równika ku biegunom są strefy: równikowa, zwrotnikowa, podzwrotnikowa, umiarkowana, okołobiegunowa. Każdej odpowiada krajobraz: las równikowy, sawanna, pustynia, tajga, tundra.",
           "Monsun to wiatr zmieniający kierunek z porami roku. Latem przynosi do Azji Południowej ulewne deszcze."],
          [("Gdzie rośnie tajga?", ["Lasy iglaste w chłodnym klimacie."], "w strefie umiarkowanej chłodnej, np. na Syberii"), ("Co przynosi letni monsun w Indiach?", ["Wieje znad oceanu."], "ulewne deszcze")],
          [("Na równiku są cztery pory roku", "Na równiku jest gorąco przez cały rok, nie ma pór roku jak w Polsce"), ("Pustynie są zawsze gorące", "Są też pustynie zimne, np. Gobi zimą i Antarktyda")],
          [("Co to jest klimatogram?", "Wykres, który pokazuje średnie temperatury (linia) i opady (słupki) w kolejnych miesiącach."),
           ("Jakie są skutki ocieplenia klimatu?", "Topnienie lodowców, wzrost poziomu morza, częstsze susze, ulewy i fale upałów.")],
          [("Krajobrazy świata", [("wilgotny las równikowy", "gorąco i deszczowo przez cały rok, wielopiętrowa roślinność"), ("sawanna", "trawy z pojedynczymi drzewami, pora sucha i deszczowa"),
                                  ("pustynia gorąca", "bardzo mało opadów, duże dobowe wahania temperatury"), ("step", "trawy, gorące lato i mroźna zima"), ("tajga", "lasy iglaste i długie mroźne zimy"),
                                  ("tundra", "mchy, porosty i wieczna zmarzlina"), ("lądolód", "lód pokrywający cały ląd, np. Antarktyda")], "Jaki jest krajobraz: {k}?", "Który krajobraz to {v}?"),
           ("Zwierzęta i krajobrazy", [("lew", "sawanna"), ("wielbłąd", "pustynia gorąca"), ("orangutan", "wilgotny las równikowy"), ("renifer", "tundra"), ("niedźwiedź polarny", "obszary polarne Arktyki"),
                                       ("pingwin cesarski", "Antarktyda"), ("ryś syberyjski", "tajga"), ("żyrafa", "sawanna"), ("tukan", "wilgotny las równikowy"), ("fenek", "pustynia gorąca")],
            "W jakim krajobrazie żyje {k}?", "Jakie zwierzę jest typowe dla krajobrazu: {v}?"),
           ("Czynniki klimatu", {"oziębiają klimat": ["duża wysokość nad poziomem morza", "zimny prąd morski", "duża odległość od równika", "pokrywa śnieżna i lodowa", "wiatry z obszarów polarnych", "położenie w głębi wielkiego lądu zimą"],
                                 "ocieplają klimat": ["ciepły prąd morski (Golfsztrom)", "bliskość równika", "położenie w dolinie osłoniętej górami", "efekt cieplarniany", "ciepłe wiatry z pustyni", "duże miasta (wyspa ciepła)"]})],
          ["Na równiku jest gorąco przez cały rok.", "Tajga to lasy iglaste.", "W tundrze jest wieczna zmarzlina.", "Monsun przynosi deszcze w Indiach.", "Lwy żyją na sawannie.",
           "Golfsztrom ociepla klimat Europy.", "Klimatogram pokazuje temperatury i opady.", "Im wyżej w górach, tym chłodniej."],
          [("Na równiku są cztery pory roku.", "Na równiku jest gorąco przez cały rok."), ("Tajga to pustynia.", "Tajga to lasy iglaste."),
           ("Renifery żyją w lesie równikowym.", "Renifery żyją w tundrze."), ("Pingwiny żyją w Arktyce.", "Pingwiny żyją na Antarktydzie."),
           ("Im wyżej w górach, tym cieplej.", "Im wyżej, tym chłodniej."), ("Golfsztrom oziębia Europę.", "Golfsztrom ją ociepla."),
           ("Na pustyni pada najwięcej deszczu.", "Na pustyni opadów jest bardzo mało."), ("Monsun zawsze wieje z tego samego kierunku.", "Monsun zmienia kierunek z porami roku.")],
          "strefach klimatycznych", "earths-systems"),
    ]
