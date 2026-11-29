# -*- coding: utf-8 -*-
"""Polska / liceum, klasa 2（zakres podstawowy）: biologia, chemia, fizyka, geografia"""
from pl_sci import H, nq, num


def UNITS(grade):
    return L2()


# ------------------------------------------------------------ obliczenia
def c_dna(R):
    r = R.random()
    if r < 0.35:
        a = R.choice([10, 15, 20, 22, 25, 30, 35, 40])
        return nq("W cząsteczce DNA adenina stanowi %d%% zasad azotowych. Jaki procent stanowi guanina?" % a, 50 - a, [a, 100 - a, 100 - 2 * a if 100 - 2 * a != 50 - a else 50], "%",
                  "A = T = %d%%, więc G + C = %d%%, a G = C = <b>%d%%</b>." % (a, 100 - 2 * a, 50 - a))
    if r < 0.65:
        k = R.choice([30, 60, 90, 150, 300, 450, 600, 900, 1200])
        return nq("Fragment mRNA ma %s nukleotydów (bez kodonu STOP). Ile aminokwasów zakoduje?" % num(k), k / 3, [k, k / 2, k * 3], "", "Jeden kodon to 3 nukleotydy: %s : 3 = <b>%s</b>." % (num(k), num(k / 3)))
    n2 = R.choice([8, 14, 24, 46, 48, 20, 16, 38])
    if R.random() < 0.5:
        return nq("Komórka o %d chromosomach dzieli się mitotycznie. Ile chromosomów ma każda komórka potomna?" % n2, n2, [n2 / 2, n2 * 2, n2 + 1], "", "Mitoza daje komórki o tej samej liczbie chromosomów: <b>%d</b>." % n2)
    return nq("Komórka diploidalna o %d chromosomach przechodzi mejozę. Ile chromosomów mają komórki potomne?" % n2, n2 / 2, [n2, n2 * 2, n2 / 4], "", "Mejoza zmniejsza liczbę chromosomów o połowę: <b>%s</b>." % num(n2 / 2))


MM = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 64}
ZW = [("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2}), ("NaCl", {"Na": 1, "Cl": 1}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}), ("H₂SO₄", {"H": 2, "S": 1, "O": 4}),
      ("NaOH", {"Na": 1, "O": 1, "H": 1}), ("CH₄", {"C": 1, "H": 4}), ("NH₃", {"N": 1, "H": 3}), ("MgO", {"Mg": 1, "O": 1}), ("HCl", {"H": 1, "Cl": 1}), ("Al₂O₃", {"Al": 2, "O": 3}),
      ("CuSO₄", {"Cu": 1, "S": 1, "O": 4}), ("KOH", {"K": 1, "O": 1, "H": 1}), ("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}), ("Fe₂O₃", {"Fe": 2, "O": 3})]


def c_mol(R):
    f, d = R.choice(ZW)
    M = sum(MM[e] * k for e, k in d.items())
    r = R.random()
    if r < 0.35:
        return nq("Oblicz masę molową związku %s. Masy molowe: %s." % (f, ", ".join("%s = %s g/mol" % (e, num(MM[e])) for e in d)), M, [sum(MM[e] for e in d), M + 16, M * 2], "g/mol",
                  "M = %s = <b>%s g/mol</b>." % (" + ".join("%d · %s" % (k, num(MM[e])) if k > 1 else num(MM[e]) for e, k in d.items()), num(M)))
    nmol = R.choice([0.1, 0.2, 0.25, 0.5, 2, 3, 4, 5])
    if r < 0.7:
        return nq("Ile gramów waży %s mola %s (M = %s g/mol)?" % (num(nmol), f, num(M)), nmol * M, [M / nmol, nmol + M, M], "g", "m = n · M = %s · %s = <b>%s g</b>." % (num(nmol), num(M), num(nmol * M)))
    return nq("Ile moli to %s g %s (M = %s g/mol)?" % (num(nmol * M), f, num(M)), nmol, [nmol * M * M, M / (nmol * M), nmol * 2], "mol", "n = m : M = %s : %s = <b>%s mol</b>." % (num(nmol * M), num(M), num(nmol)))


def c_roztw(R):
    r = R.random()
    if r < 0.35:
        ms, mr = R.choice([(5, 50), (10, 200), (20, 80), (15, 300), (30, 120), (25, 500), (40, 250), (12, 60)])
        return nq("W %d g roztworu jest %d g substancji. Jakie jest stężenie procentowe?" % (mr, ms), ms * 100.0 / mr, [ms * 100.0 / (mr + ms), mr * 1.0 / ms, ms * 100.0 / mr * 2], "%",
                  "Cp = ms : mr · 100%% = %d : %d · 100%% = <b>%s%%</b>." % (ms, mr, num(ms * 100.0 / mr)))
    if r < 0.65:
        n, V = R.choice([0.1, 0.2, 0.5, 1, 2]), R.choice([0.1, 0.25, 0.5, 1, 2])
        c = n / V
        return nq("W %s dm³ roztworu jest %s mola substancji. Jakie jest stężenie molowe?" % (num(V), num(n)), c, [n * V, V / n, c * 10], "mol/dm³", "c = n : V = %s : %s = <b>%s mol/dm³</b>." % (num(n), num(V), num(c)))
    k = R.choice([1, 2, 3, 4, 5])
    if R.random() < 0.5:
        return nq("Stężenie jonów H⁺ w roztworze wynosi 10⁻%s mol/dm³. Jakie jest pH?" % "¹²³⁴⁵"[k - 1], k, [14 - k, k + 1, 10 * k], "", "pH = −log[H⁺] = <b>%d</b>. Roztwór jest kwaśny." % k)
    return nq("Roztwór ma pH = %d. Jakie jest stężenie jonów H⁺?" % k, 10 ** -k, [10 ** -(14 - k), 10 ** k if k < 5 else 10 ** -(k + 1), k / 10.0], "mol/dm³",
              "[H⁺] = 10<sup>−pH</sup> = <b>%s mol/dm³</b>." % num(10 ** -k))


def c_energia(R):
    r = R.random()
    if r < 0.3:
        m, h = R.choice([1, 2, 5, 10, 50, 60]), R.choice([2, 5, 10, 20, 45])
        v = (2 * 10 * h) ** 0.5
        return nq("Ciało o masie %d kg spada z wysokości %d m. Z jaką prędkością uderzy w ziemię (pomiń opór powietrza, g = 10 m/s²)?" % (m, h), v, [2 * 10 * h, 10 * h, v * 2], "m/s",
                  "m · g · h = m · v² : 2, więc v = √(2gh) = √%d = <b>%s m/s</b>." % (20 * h, num(v)))
    if r < 0.55:
        W, t = R.choice([1200, 3000, 6000, 9000, 36000]), R.choice([10, 20, 30, 60])
        return nq("Dźwig wykonał pracę %s J w czasie %d s. Jaka była jego moc?" % (num(W), t), W / float(t), [W * t, t / float(W), W / float(t) * 10], "W", "P = W : t = <b>%s W</b>." % num(W / float(t)))
    if r < 0.8:
        Wu, Wc = R.choice([(30, 100), (40, 200), (180, 600), (75, 300), (900, 1200), (450, 500)])
        return nq("Silnik pobrał %d J energii i wykonał pracę użyteczną %d J. Jaka jest jego sprawność?" % (Wc, Wu), Wu * 100.0 / Wc, [Wc * 1.0 / Wu * 100, 100 - Wu * 100.0 / Wc, Wu * 1.0 / Wc], "%",
                  "η = Wu : Wc · 100%% = %d : %d · 100%% = <b>%s%%</b>." % (Wu, Wc, num(Wu * 100.0 / Wc)))
    m, v = R.choice([2, 4, 10, 50, 1000]), R.choice([2, 4, 5, 10, 20])
    return nq("Jaką energię kinetyczną ma ciało o masie %s kg poruszające się z prędkością %d m/s?" % (num(m), v), m * v * v / 2.0, [m * v, m * v * v, m * v / 2.0], "J",
              "Ek = m · v² : 2 = %s · %d : 2 = <b>%s J</b>." % (num(m), v * v, num(m * v * v / 2.0)))


def c_grav(R):
    r = R.random()
    if r < 0.35:
        m = R.choice([6, 12, 30, 45, 48, 50, 55, 60, 65, 70, 72, 80, 90])
        return nq("Astronauta ma masę %d kg. Jaki jest jego ciężar na Księżycu, gdzie przyspieszenie grawitacyjne to około 1,6 m/s²?" % m, m * 1.6, [m * 10, m, m / 1.6], "N",
                  "F = m · g = %d · 1,6 = <b>%s N</b>." % (m, num(m * 1.6)))
    if r < 0.65:
        k = R.choice([2, 3, 4, 5, 6, 7, 8, 10])
        return nq("Jak zmieni się siła grawitacji między dwoma ciałami, gdy odległość między nimi wzrośnie %d razy? Podaj, ile razy zmaleje." % k, k * k, [k, 2 * k, k ** 3], "",
                  "F ∼ 1 : r², więc siła zmaleje %d² = <b>%d razy</b>." % (k, k * k))
    t = R.choice([1, 2, 3, 4, 5, 8.3, 10, 20, 60])
    return nq("Światło biegnie z prędkością około 300 000 km/s. Jaką drogę przebywa w ciągu %s s?" % num(t), 300000 * t, [300000 / t, 3000 * t, 300000 * t * 60], "km",
              "s = v · t = 300 000 · %s = <b>%s km</b>." % (num(t), num(300000 * t)))


def c_ludnosc(R):
    r = R.random()
    if r < 0.35:
        u, z = R.choice([9, 10, 12, 14, 18, 22, 25, 30, 35, 40]), R.choice([6, 7, 8, 9, 10, 11, 12, 13])
        return nq("Współczynnik urodzeń wynosi %d‰, a zgonów %d‰. Ile wynosi współczynnik przyrostu naturalnego?" % (u, z), u - z, [u + z, z - u if z != u else 1, (u - z) * 10], "‰",
                  "Przyrost naturalny = urodzenia − zgony = %d − %d = <b>%s‰</b>." % (u, z, num(u - z))) if u != z else None
    if r < 0.65:
        P, A = R.choice([(38, 312), (83, 357), (68, 244), (10, 79), (37, 9985), (1400, 9597), (47, 506), (10, 93)])
        return nq("Kraj o powierzchni %s tys. km² ma %s mln mieszkańców. Jaka jest gęstość zaludnienia?" % (num(A), num(P)), round(P * 1000.0 / A), [round(A * 1000.0 / P), P + A, round(P * 100.0 / A)], "os./km²",
                  "%s mln : %s tys. km² ≈ <b>%s os./km²</b>." % (num(P), num(A), num(round(P * 1000.0 / A))))
    m, a = R.choice([(6, 10), (15, 25), (30, 50), (60, 100), (12, 20), (7, 10), (45, 60), (9, 12), (18, 40), (8, 16), (21, 30), (28, 35), (36, 40), (24, 80)])
    return nq("W kraju mieszka %d mln osób, z czego %d mln w miastach. Ile wynosi wskaźnik urbanizacji?" % (a, m), m * 100.0 / a, [a * 100.0 / m, (a - m) * 100.0 / a, m * 1.0 / a], "%",
              "Wskaźnik urbanizacji = %d : %d · 100%% = <b>%s%%</b>." % (m, a, num(m * 100.0 / a)))


# ------------------------------------------------------------ liceum, klasa 2
def L2():
    return [
        H("BI", "metabolizm-enzymy-i-oddychanie", "Metabolizm: enzymy, fotosynteza i oddychanie", "Metabolizm",
          "Anabolizm i katabolizm, ATP jako przenośnik energii, budowa i działanie enzymów, czynniki wpływające na aktywność enzymów, fotosynteza, oddychanie tlenowe i fermentacja.",
          "enzymy, ATP, fotosynteza, oddychanie tlenowe i fermentacja",
          "Enzymy przyspieszają reakcje", "Oddychanie: glukoza + tlen → CO₂ + woda + energia.",
          ["Metabolizm to wszystkie reakcje w komórce. Anabolizm buduje związki złożone (np. fotosynteza), katabolizm je rozkłada (np. oddychanie).",
           "Enzymy to biokatalizatory, najczęściej białka. Działają w określonej temperaturze i pH; wysoka temperatura je niszczy (denaturacja).",
           "Fotosynteza w chloroplastach wytwarza glukozę i tlen z CO₂ i wody dzięki energii światła. Oddychanie tlenowe w mitochondriach uwalnia energię z glukozy i magazynuje ją w ATP."],
          [("Produkty fotosyntezy", ["6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂"], "glukoza i tlen"), ("Co powstaje przy fermentacji mlekowej?", ["Zachodzi w mięśniach przy braku tlenu."], "kwas mlekowy")],
          [("Rośliny tylko fotosyntetyzują, nie oddychają", "Rośliny oddychają przez całą dobę, a fotosyntezę prowadzą na świetle"), ("Enzymy zużywają się w reakcji", "Enzym po reakcji jest niezmieniony i może działać dalej")],
          [("Dlaczego przy wysiłku bolą mięśnie?", "Brakuje tlenu i mięśnie przechodzą na fermentację mlekową."),
           ("Do czego komórce ATP?", "To przenośnik energii. Jego rozkład daje energię do pracy mięśni, transportu i syntez.")],
          [("Procesy i miejsca", [("fotosynteza", "chloroplasty"), ("oddychanie tlenowe", "mitochondria"), ("synteza białek", "rybosomy"), ("trawienie wewnątrzkomórkowe", "lizosomy"),
                                  ("replikacja DNA", "jądro komórkowe"), ("fermentacja mlekowa w mięśniach", "cytoplazma"), ("pakowanie i wydzielanie substancji", "aparat Golgiego"),
                                  ("magazynowanie wody i barwników", "wakuola"), ("kontrola wymiany substancji", "błona komórkowa")],
            "Gdzie zachodzi {k}?", "Jaki proces zachodzi w miejscu: {v}?"),
           ("Pojęcia metabolizmu", [("anabolizm", "reakcje syntezy, które pochłaniają energię"), ("katabolizm", "reakcje rozkładu, które uwalniają energię"), ("enzym", "biokatalizator przyspieszający reakcję"),
                                    ("substrat", "związek, na który działa enzym"), ("centrum aktywne", "miejsce enzymu wiążące substrat"), ("denaturacja", "nieodwracalne zniszczenie struktury białka"),
                                    ("ATP", "uniwersalny przenośnik energii"), ("chlorofil", "barwnik pochłaniający światło"), ("fermentacja alkoholowa", "rozkład glukozy do etanolu i CO₂ przez drożdże"),
                                    ("fermentacja mlekowa", "rozkład glukozy do kwasu mlekowego")], "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Fotosynteza, oddychanie i fermentacja", {"fotosynteza": ["zachodzi w chloroplastach", "pochłania dwutlenek węgla", "wydziela tlen", "wymaga światła", "magazynuje energię w glukozie"],
                                                      "oddychanie tlenowe": ["zachodzi w mitochondriach", "pochłania tlen", "wydziela dwutlenek węgla i wodę", "uwalnia najwięcej energii z glukozy"],
                                                      "fermentacja": ["zachodzi bez dostępu tlenu", "daje mało ATP", "prowadzą ją drożdże", "powstaje kwas mlekowy lub etanol"]})],
          ["Enzymy są najczęściej białkami.", "Fotosynteza zachodzi w chloroplastach.", "Oddychanie tlenowe zachodzi w mitochondriach.", "Produktem fotosyntezy jest tlen.",
           "Wysoka temperatura niszczy enzymy.", "ATP przenosi energię w komórce.", "Drożdże prowadzą fermentację alkoholową.", "Rośliny oddychają przez całą dobę."],
          [("Rośliny nie oddychają.", "Rośliny oddychają przez całą dobę."), ("Fotosynteza zachodzi w mitochondriach.", "Fotosynteza zachodzi w chloroplastach."),
           ("Enzymy zużywają się w reakcji.", "Enzymy po reakcji są niezmienione."), ("Produktem fotosyntezy jest CO₂.", "Produktami są glukoza i tlen."),
           ("Fermentacja wymaga tlenu.", "Fermentacja zachodzi bez tlenu."), ("Anabolizm to reakcje rozkładu.", "Anabolizm to reakcje syntezy."),
           ("Chlorofil jest w mitochondriach.", "Chlorofil jest w chloroplastach."), ("Każdy enzym działa w każdym pH.", "Każdy enzym ma swoje optymalne pH.")],
          "metabolizmie", "living-things-and-ecosystems"),
        H("BI", "dna-kod-genetyczny-i-podzialy-komorki", "DNA, kod genetyczny i podziały komórki", "DNA i podziały komórki",
          "Budowa DNA i RNA, komplementarność zasad, replikacja, kod genetyczny, ekspresja genu (transkrypcja i translacja), cykl komórkowy, mitoza i mejoza, mutacje.",
          "budowa DNA, kod genetyczny, mitoza, mejoza i mutacje",
          "A łączy się z T, G z C", "Mitoza – 2 komórki jak macierzysta, mejoza – 4 haploidalne.",
          ["DNA to podwójna helisa z nukleotydów. Zasady łączą się w pary: adenina z tyminą, guanina z cytozyną. W RNA zamiast tyminy jest uracyl.",
           "Kod genetyczny jest trójkowy: trzy nukleotydy (kodon) odpowiadają jednemu aminokwasowi. Transkrypcja przepisuje DNA na mRNA, translacja na rybosomach tworzy białko.",
           "Mitoza daje dwie komórki identyczne genetycznie (wzrost, regeneracja). Mejoza daje cztery komórki haploidalne – gamety lub zarodniki."],
          [("Nić DNA: ATG CCA", ["A–T, T–A, G–C, C–G"], "TAC GGT"), ("Człowiek: 46 chromosomów, gameta", ["mejoza dzieli na pół"], "23 chromosomy")],
          [("W RNA jest tymina", "W RNA zamiast tyminy jest uracyl"), ("Mejoza daje dwie komórki", "Mejoza daje cztery komórki potomne")],
          [("Co to jest mutacja?", "Trwała zmiana w materiale genetycznym. Może być neutralna, szkodliwa lub korzystna."),
           ("Dlaczego kod jest uniwersalny?", "Te same kodony oznaczają te same aminokwasy u prawie wszystkich organizmów – to dowód wspólnego pochodzenia.")],
          [("Składniki i pojęcia", [("deoksyryboza", "cukier budujący DNA"), ("ryboza", "cukier budujący RNA"), ("tymina", "zasada występująca tylko w DNA"), ("uracyl", "zasada występująca tylko w RNA"),
                                    ("kodon", "trzy nukleotydy mRNA kodujące aminokwas"), ("antykodon", "trzy nukleotydy tRNA pasujące do kodonu"), ("gen", "odcinek DNA z informacją o budowie białka"),
                                    ("chromosom", "DNA upakowany razem z białkami"), ("nukleotyd", "cukier, reszta fosforanowa i zasada azotowa"), ("podwójna helisa", "kształt cząsteczki DNA"),
                                    ("mRNA", "przenosi informację z jądra do rybosomu"), ("tRNA", "przynosi aminokwasy do rybosomu")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Procesy genetyczne", [("replikacja", "podwojenie cząsteczki DNA przed podziałem"), ("transkrypcja", "przepisanie informacji z DNA na mRNA"), ("translacja", "synteza białka na rybosomie według mRNA"),
                                   ("mitoza", "podział dający dwie identyczne komórki"), ("mejoza", "podział redukujący liczbę chromosomów o połowę"), ("mutacja", "trwała zmiana materiału genetycznego"),
                                   ("crossing-over", "wymiana odcinków między chromosomami homologicznymi"), ("cytokineza", "podział cytoplazmy po podziale jądra")],
            "Na czym polega {k}?", "Który proces to {v}?"),
           ("Mitoza czy mejoza", {"mitoza": ["dwie komórki potomne", "komórki identyczne genetycznie", "wzrost i regeneracja tkanek", "liczba chromosomów się nie zmienia", "komórki potomne diploidalne (2n) z komórki 2n"],
                                  "mejoza": ["cztery komórki potomne", "powstawanie gamet", "redukcja liczby chromosomów", "zachodzi crossing-over", "komórki potomne haploidalne (n)", "dwa następujące po sobie podziały"]})],
          ["Adenina łączy się z tyminą.", "W RNA jest uracyl.", "Kodon to trzy nukleotydy.", "Mitoza daje dwie identyczne komórki.", "Mejoza daje komórki haploidalne.",
           "Translacja zachodzi na rybosomach.", "Replikacja zachodzi przed podziałem komórki.", "Gamety człowieka mają po 23 chromosomy."],
          [("Adenina łączy się z guaniną.", "Adenina łączy się z tyminą (w RNA z uracylem)."), ("W RNA jest tymina.", "W RNA jest uracyl."),
           ("Mitoza tworzy gamety.", "Gamety powstają w mejozie."), ("Kodon to dwa nukleotydy.", "Kodon to trzy nukleotydy."),
           ("Translacja zachodzi w jądrze.", "Translacja zachodzi na rybosomach w cytoplazmie."), ("Mejoza daje dwie komórki.", "Mejoza daje cztery komórki."),
           ("Każda mutacja jest szkodliwa.", "Mutacje mogą być neutralne, szkodliwe lub korzystne."), ("DNA ma rybozę.", "DNA ma deoksyrybozę.")],
          "DNA i podziałach komórki", "living-things-and-ecosystems", calc=c_dna),
        H("CH", "mol-i-stechiometria", "Mol i obliczenia stechiometryczne", "Mol i stechiometria",
          "Mol i masa molowa, liczba Avogadra, objętość molowa gazów, prawo zachowania masy, interpretacja równań reakcji, obliczenia stechiometryczne, typy reakcji chemicznych.",
          "mol, masa molowa, równania reakcji i typy reakcji",
          "n = m : M", "1 mol to 6,02 · 10²³ drobin.",
          ["Mol to porcja substancji zawierająca 6,02 · 10²³ drobin (liczba Avogadra). Masa molowa M to masa 1 mola w gramach.",
           "Liczba moli: n = m : M. W warunkach normalnych 1 mol gazu zajmuje 22,4 dm³.",
           "W reakcji masa substratów równa się masie produktów (prawo zachowania masy). Współczynniki w równaniu podają stosunek moli."],
          [("Ile moli to 36 g wody?", ["M = 18 g/mol", "36 : 18"], "2 mole"), ("2H₂ + O₂ → 2H₂O", ["2 mole H₂ i 1 mol O₂ dają 2 mole wody"], "stosunek 2 : 1 : 2")],
          [("Masa molowa H₂O to 17 g/mol", "2 · 1 + 16 = 18 g/mol"), ("Współczynniki to stosunek mas", "Współczynniki to stosunek moli")],
          [("Po co chemikom mol?", "Atomy są za małe, by je liczyć. Mol pozwala przeliczać masę substancji na liczbę drobin."),
           ("Co mówi prawo zachowania masy?", "W reakcji atomy się nie tworzą i nie znikają, więc masa substratów równa się masie produktów.")],
          [("Typy reakcji", [("N₂ + 3H₂ → 2NH₃", "synteza"), ("CaCO₃ → CaO + CO₂", "analiza"), ("Zn + 2HCl → ZnCl₂ + H₂", "wymiana pojedyncza"), ("NaOH + HCl → NaCl + H₂O", "zobojętnianie"),
                             ("2KClO₃ → 2KCl + 3O₂", "analiza"), ("Fe + S → FeS", "synteza"), ("CuO + H₂ → Cu + H₂O", "wymiana pojedyncza"), ("AgNO₃ + NaCl → AgCl + NaNO₃", "wymiana podwójna"),
                             ("CH₄ + 2O₂ → CO₂ + 2H₂O", "spalanie"), ("CaO + H₂O → Ca(OH)₂", "synteza"),
                             ("2HgO → 2Hg + O₂", "analiza"), ("Mg + CuSO₄ → MgSO₄ + Cu", "wymiana pojedyncza"), ("BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl", "wymiana podwójna"),
                             ("KOH + HNO₃ → KNO₃ + H₂O", "zobojętnianie"), ("C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O", "spalanie")], "Jaki to typ reakcji: {k}?", "Która reakcja to {v}?", (), False),
           ("Masy molowe", [("H₂O", "18 g/mol"), ("CO₂", "44 g/mol"), ("NaCl", "58,5 g/mol"), ("O₂", "32 g/mol"), ("CH₄", "16 g/mol"), ("NH₃", "17 g/mol"), ("CaCO₃", "100 g/mol"), ("NaOH", "40 g/mol"),
                            ("H₂SO₄", "98 g/mol"), ("HCl", "36,5 g/mol")], "Jaka jest masa molowa {k}?", "Który związek ma masę molową {v}?"),
           ("Pierwiastki i związki", {"substancje proste": ["O₂", "N₂", "Fe", "Cu", "S", "H₂", "Cl₂"], "związki chemiczne": ["H₂O", "CO₂", "NaCl", "NH₃", "CaCO₃", "CH₄", "MgO"]})],
          ["1 mol zawiera 6,02 · 10²³ drobin.", "n = m : M.", "Masa molowa wody to 18 g/mol.", "W warunkach normalnych 1 mol gazu zajmuje 22,4 dm³.",
           "Masa substratów równa się masie produktów.", "Współczynniki w równaniu podają stosunek moli.", "Rozkład CaCO₃ to reakcja analizy.", "Spalanie metanu daje CO₂ i wodę."],
          [("Masa molowa wody to 17 g/mol.", "To 18 g/mol."), ("W reakcji masa produktów jest większa.", "Masa się nie zmienia."), ("1 mol to 100 drobin.", "1 mol to 6,02 · 10²³ drobin."),
           ("Współczynniki to stosunek mas.", "Współczynniki to stosunek moli."), ("n = M : m.", "n = m : M."), ("Fe + S → FeS to analiza.", "To synteza."),
           ("1 mol każdego gazu w warunkach normalnych zajmuje 1 dm³.", "Zajmuje 22,4 dm³."), ("Zobojętnianie to reakcja kwasu z metalem.", "Zobojętnianie to reakcja kwasu z zasadą.")],
          "molu i reakcjach", "matter", calc=c_mol),
        H("CH", "roztwory-kwasy-zasady-i-ph", "Roztwory, kwasy, zasady i pH", "Roztwory i pH",
          "Roztwory i ich rodzaje, rozpuszczalność, stężenie procentowe i molowe, dysocjacja elektrolityczna, kwasy, zasady i sole, odczyn roztworu i skala pH, wskaźniki, reakcja zobojętniania.",
          "stężenia roztworów, dysocjacja, kwasy, zasady i skala pH",
          "pH &lt; 7 kwaśne, pH &gt; 7 zasadowe", "Kwasy dysocjują z wytworzeniem jonów H⁺.",
          ["Stężenie procentowe Cp = ms : mr · 100%, a stężenie molowe c = n : V.",
           "Kwasy w wodzie dysocjują na kationy wodoru H⁺ i aniony reszty kwasowej. Zasady dysocjują z wytworzeniem anionów OH⁻.",
           "Odczyn opisuje skala pH od 0 do 14: pH &lt; 7 – kwaśny, pH = 7 – obojętny, pH &gt; 7 – zasadowy. pH = −log[H⁺]."],
          [("20 g soli w 200 g roztworu", ["20 : 200 · 100%"], "10%"), ("[H⁺] = 10⁻³ mol/dm³", ["pH = 3"], "odczyn kwaśny")],
          [("pH 9 to odczyn kwaśny", "pH powyżej 7 to odczyn zasadowy"), ("Stężenie to masa substancji przez masę wody", "Dzielimy przez masę całego roztworu")],
          [("Jak sprawdzić odczyn w domu?", "Wywar z czerwonej kapusty zmienia barwę: w kwasie jest czerwony, w zasadzie zielony lub żółty."),
           ("Co to jest zobojętnianie?", "Reakcja kwasu z zasadą, w której jony H⁺ i OH⁻ tworzą wodę.")],
          [("Substancje i odczyn", [("sok z cytryny", "kwaśny"), ("ocet", "kwaśny"), ("sok żołądkowy", "kwaśny"), ("coca-cola", "kwaśny"), ("woda destylowana", "obojętny"), ("roztwór soli kuchennej", "obojętny"),
                                    ("woda z mydłem", "zasadowy"), ("roztwór sody oczyszczonej", "zasadowy"), ("woda wapienna", "zasadowy"), ("środek do udrażniania rur", "zasadowy"), ("krew", "lekko zasadowy"),
                                    ("sok pomarańczowy", "kwaśny"), ("roztwór amoniaku", "zasadowy"), ("roztwór cukru", "obojętny"), ("kwaśny deszcz", "kwaśny")],
            "Jaki odczyn ma {k}?", "Która substancja ma odczyn {v}?", (), False),
           ("Wskaźniki", [("fenoloftaleina w zasadzie", "malinowa"), ("fenoloftaleina w kwasie", "bezbarwna"), ("oranż metylowy w kwasie", "czerwony"), ("oranż metylowy w zasadzie", "żółty"),
                          ("papierek uniwersalny w mocnym kwasie", "czerwony"), ("papierek uniwersalny w mocnej zasadzie", "granatowy"), ("wywar z czerwonej kapusty w zasadzie", "zielony"),
                          ("oranż metylowy w wodzie destylowanej", "pomarańczowy"), ("wywar z czerwonej kapusty w kwasie", "czerwony"), ("lakmus w kwasie", "czerwony"), ("lakmus w zasadzie", "niebieski"),
                          ("fenoloftaleina w wodzie destylowanej", "bezbarwna"), ("papierek uniwersalny w wodzie destylowanej", "żółtozielony"), ("fenoloftaleina w roztworze sody oczyszczonej", "malinowa")],
            "Jaką barwę ma {k}?", "Gdzie obserwujemy taką barwę: {v}?", (), False),
           ("Elektrolity", {"kwasy": ["HCl", "H₂SO₄", "HNO₃", "H₂CO₃", "H₃PO₄"], "zasady": ["NaOH", "KOH", "Ca(OH)₂", "Ba(OH)₂"], "sole": ["NaCl", "CaCO₃", "KNO₃", "CuSO₄", "Na₂SO₄"]})],
          ["Roztwór o pH 3 jest kwaśny.", "Woda destylowana ma pH 7.", "Kwasy dysocjują z wytworzeniem H⁺.", "Zasady dysocjują z wytworzeniem OH⁻.", "Fenoloftaleina w zasadzie jest malinowa.",
           "Zobojętnianie daje sól i wodę.", "Cp = ms : mr · 100%.", "NaOH to zasada."],
          [("Roztwór o pH 10 jest kwaśny.", "pH 10 to odczyn zasadowy."), ("Fenoloftaleina w kwasie jest malinowa.", "W kwasie jest bezbarwna."),
           ("Zasady dysocjują z wytworzeniem H⁺.", "Zasady tworzą jony OH⁻."), ("NaCl to kwas.", "NaCl to sól."), ("Woda z mydłem ma odczyn kwaśny.", "Ma odczyn zasadowy."),
           ("Stężenie molowe to masa przez objętość.", "c = n : V – liczba moli przez objętość."), ("pH 7 to odczyn zasadowy.", "pH 7 to odczyn obojętny."),
           ("Ocet ma odczyn zasadowy.", "Ocet ma odczyn kwaśny.")],
          "roztworach i pH", "matter", calc=c_roztw),
        H("FI", "praca-moc-i-energia", "Praca, moc i energia mechaniczna", "Praca, moc i energia",
          "Praca i moc, energia kinetyczna i potencjalna grawitacji, zasada zachowania energii mechanicznej, sprawność urządzeń, przemiany energii w przyrodzie i technice.",
          "praca, moc, energia kinetyczna i potencjalna, sprawność",
          "Energia całkowita się nie zmienia", "Ep = m · g · h, Ek = m · v² : 2",
          ["Praca W = F · s, gdy siła działa wzdłuż przesunięcia. Moc P = W : t mówi, jak szybko wykonywana jest praca.",
           "Energia kinetyczna Ek = m · v² : 2, energia potencjalna grawitacji Ep = m · g · h.",
           "Bez tarcia i oporów suma Ek + Ep jest stała – energia zmienia tylko postać. Sprawność η = Wu : Wc · 100% pokazuje, jaka część energii jest wykorzystana."],
          [("Spadek z 20 m bez oporu", ["mgh = mv² : 2", "v = √(2 · 10 · 20)"], "20 m/s"), ("Silnik: 1000 J pobrane, 250 J użyteczne", ["250 : 1000 · 100%"], "25%")],
          [("Ciało w spoczynku nie ma energii", "Może mieć energię potencjalną, np. kamień na półce"), ("Sprawność może przekraczać 100%", "Żadne urządzenie nie ma sprawności 100% ani większej")],
          [("Dlaczego piłka nie odbija się na tę samą wysokość?", "Część energii zamienia się na ciepło i dźwięk przy uderzeniu."),
           ("Czym jest kilowatogodzina?", "Jednostką energii: tyle zużywa urządzenie o mocy 1 kW pracujące 1 godzinę (3 600 000 J).")],
          [("Przemiany energii", [("elektrownia wodna", "energia potencjalna wody na energię elektryczną"), ("panel słoneczny", "energia promieniowania na energię elektryczną"), ("silnik elektryczny", "energia elektryczna na mechaniczną"),
                                  ("żarówka", "energia elektryczna na światło i ciepło"), ("silnik samochodu", "energia chemiczna paliwa na mechaniczną"), ("dynamo rowerowe", "energia mechaniczna na elektryczną"),
                                  ("akumulator podczas ładowania", "energia elektryczna na chemiczną"), ("fotosynteza", "energia światła na energię chemiczną"), ("turbina wiatrowa", "energia kinetyczna wiatru na elektryczną")],
            "Jaka przemiana energii zachodzi w urządzeniu lub procesie: {k}?", "Gdzie zachodzi przemiana: {v}?"),
           ("Wielkości", [("praca", "iloczyn siły i przesunięcia"), ("moc", "praca wykonana w jednostce czasu"), ("energia kinetyczna", "energia ciała w ruchu"), ("energia potencjalna grawitacji", "energia ciała na wysokości"),
                          ("sprawność", "stosunek energii użytecznej do pobranej"), ("dżul", "jednostka pracy i energii"), ("wat", "jednostka mocy"), ("kilowatogodzina", "jednostka energii elektrycznej w rachunkach")],
            "Czym jest {k}?", "Które pojęcie to {v}?"),
           ("Rodzaje energii", {"energia kinetyczna": ["jadący rower", "lecąca piłka", "płynąca rzeka", "wiejący wiatr", "biegnący pies", "jadący pociąg"], "energia potencjalna": ["woda w zbiorniku zapory", "kamień na krawędzi skały", "naciągnięta cięciwa łuku", "ściśnięta sprężyna", "jabłko wiszące na gałęzi", "wagonik na szczycie kolejki górskiej"]})],
          ["Praca to iloczyn siły i przesunięcia.", "Moc mierzymy w watach.", "Bez oporów energia mechaniczna jest stała.", "Ep = m · g · h.", "Sprawność jest zawsze mniejsza od 100%.",
           "Panel słoneczny zamienia energię światła na elektryczną.", "1 kWh to 3 600 000 J.", "Ściśnięta sprężyna ma energię potencjalną."],
          [("Moc mierzymy w dżulach.", "Moc mierzymy w watach."), ("Sprawność może wynosić 120%.", "Sprawność zawsze jest mniejsza od 100%."),
           ("Ciało w spoczynku nie ma żadnej energii.", "Może mieć energię potencjalną."), ("Ek = m · v.", "Ek = m · v² : 2."), ("Żarówka zamienia światło na prąd.", "Żarówka zamienia prąd na światło i ciepło."),
           ("Przy spadku energia mechaniczna rośnie.", "Bez oporów jest stała, energia potencjalna przechodzi w kinetyczną."), ("Dynamo zamienia prąd na ruch.", "Dynamo zamienia ruch na prąd."),
           ("kWh to jednostka mocy.", "kWh to jednostka energii.")],
          "pracy i energii", "energy", calc=c_energia),
        H("FI", "grawitacja-i-astronomia", "Grawitacja i elementy astronomii", "Grawitacja i astronomia",
          "Prawo powszechnego ciążenia, ruch po okręgu i siła dośrodkowa, ruch satelitów, stan nieważkości, budowa Układu Słonecznego, gwiazdy i galaktyki, jednostki odległości w astronomii.",
          "prawo grawitacji, satelity, Układ Słoneczny, gwiazdy i galaktyki",
          "F ∼ m₁ · m₂ : r²", "Rok świetlny to odległość, nie czas.",
          ["Każde dwa ciała przyciągają się siłą grawitacji. Siła rośnie z masami i maleje z kwadratem odległości: dwa razy dalej – cztery razy słabiej.",
           "Siła grawitacji utrzymuje Księżyc i satelity na orbitach – działa jak siła dośrodkowa. W stacji kosmicznej astronauci są w stanie nieważkości, bo stale spadają razem ze stacją.",
           "Układ Słoneczny ma osiem planet. Słońce to gwiazda w Drodze Mlecznej. Rok świetlny to droga, jaką światło przebywa w ciągu roku."],
          [("Odległość 3 razy większa", ["F ∼ 1 : r²", "3² = 9"], "siła 9 razy mniejsza"), ("60 kg na Księżycu (g ≈ 1,6 m/s²)", ["60 · 1,6"], "96 N")],
          [("W kosmosie nie ma grawitacji", "Grawitacja działa wszędzie; nieważkość to swobodny spadek"), ("Rok świetlny to jednostka czasu", "To jednostka odległości")],
          [("Dlaczego Księżyc nie spada na Ziemię?", "Spada cały czas, ale ma tak dużą prędkość, że krąży wokół Ziemi zamiast w nią uderzyć."),
           ("Co to jest jednostka astronomiczna?", "Średnia odległość Ziemi od Słońca, około 150 mln km.")],
          [("Planety", [("Merkury", "planeta najbliżej Słońca"), ("Wenus", "najgorętsza planeta"), ("Ziemia", "jedyna znana planeta z życiem"), ("Mars", "czerwona planeta z najwyższym wulkanem"),
                        ("Jowisz", "największa planeta"), ("Saturn", "planeta z wyraźnymi pierścieniami"), ("Uran", "planeta obracająca się „na boku”"), ("Neptun", "planeta najdalej od Słońca")],
            "Co wyróżnia planetę {k}?", "Która planeta to {v}?"),
           ("Pojęcia astronomiczne", [("rok świetlny", "droga światła w ciągu roku"), ("jednostka astronomiczna", "średnia odległość Ziemi od Słońca"), ("galaktyka", "ogromny zbiór gwiazd, gazu i pyłu"),
                                      ("Droga Mleczna", "galaktyka, w której leży Układ Słoneczny"), ("satelita geostacjonarny", "satelita stale nad tym samym punktem równika"), ("stan nieważkości", "swobodny spadek razem ze statkiem"),
                                      ("orbita", "tor ciała krążącego wokół innego"), ("gwiazda", "kula gazu świecąca dzięki reakcjom jądrowym")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Ciała niebieskie", {"planety": ["Mars", "Wenus", "Jowisz", "Saturn", "Neptun"], "gwiazdy": ["Słońce", "Syriusz", "Gwiazda Polarna", "Betelgeza"], "księżyce": ["Księżyc", "Tytan", "Europa", "Ganimedes", "Fobos"]})],
          ["Siła grawitacji maleje z kwadratem odległości.", "Jowisz jest największą planetą.", "Rok świetlny to jednostka odległości.", "Słońce jest gwiazdą.", "Grawitacja utrzymuje satelity na orbitach.",
           "Na Księżycu ciężar jest około 6 razy mniejszy.", "Merkury leży najbliżej Słońca.", "Słońce leży w Drodze Mlecznej."],
          [("W kosmosie nie ma grawitacji.", "Grawitacja działa wszędzie."), ("Rok świetlny to jednostka czasu.", "To jednostka odległości."), ("Słońce jest planetą.", "Słońce jest gwiazdą."),
           ("Dwa razy dalej – siła dwa razy mniejsza.", "Dwa razy dalej – siła cztery razy mniejsza."), ("Na Księżycu masa ciała maleje.", "Masa się nie zmienia, maleje ciężar."),
           ("Mars jest największą planetą.", "Największy jest Jowisz."), ("Tytan jest gwiazdą.", "Tytan jest księżycem Saturna."), ("Układ Słoneczny ma dziewięć planet.", "Ma osiem planet.")],
          "grawitacji i astronomii", "earth-and-space", calc=c_grav),
        H("GE", "litosfera-i-hydrosfera", "Litosfera i hydrosfera", "Litosfera i hydrosfera",
          "Budowa wnętrza Ziemi, minerały i skały, tektonika płyt, wulkanizm i trzęsienia ziemi, procesy rzeźbotwórcze, wody oceaniczne, rzeki i jeziora, obieg wody, wody podziemne, lodowce.",
          "wnętrze Ziemi, skały, płyty litosfery, wulkany, rzeki i oceany",
          "Płyty litosfery stale się przesuwają", "Na granicach płyt powstają wulkany i trzęsienia ziemi.",
          ["Ziemia ma skorupę, płaszcz i jądro. Litosfera jest podzielona na płyty, które przesuwają się po plastycznej astenosferze.",
           "Gdzie płyty się rozsuwają, powstają grzbiety śródoceaniczne; gdzie się zderzają – góry fałdowe i rowy oceaniczne. Na granicach płyt występują wulkany i trzęsienia ziemi.",
           "Skały dzielimy na magmowe (np. granit, bazalt), osadowe (np. wapień, piaskowiec) i metamorficzne (np. marmur, gnejs). Woda krąży między oceanem, atmosferą i lądem."],
          [("Skała powstała z zastygłej lawy", ["szybkie stygnięcie na powierzchni"], "bazalt"), ("Himalaje", ["zderzenie płyty indyjskiej z euroazjatycką"], "góry fałdowe")],
          [("Marmur to skała osadowa", "Marmur to skała metamorficzna, powstał z wapienia"), ("Wulkany są tylko na lądach", "Najwięcej wulkanów jest na dnie oceanów")],
          [("Dlaczego Islandia ma tyle wulkanów?", "Leży na Grzbiecie Śródatlantyckim, gdzie rozsuwają się płyty litosfery."),
           ("Skąd się bierze sól w morzu?", "Rzeki wypłukują sole z lądu i niosą je do oceanu, a woda paruje i sól zostaje.")],
          [("Skały", {"skały magmowe": ["granit", "bazalt", "pumeks", "gabro", "sjenit", "andezyt"], "skały osadowe": ["wapień", "piaskowiec", "sól kamienna", "węgiel kamienny", "kreda", "less"],
                      "skały metamorficzne": ["marmur", "gnejs", "kwarcyt", "łupek łyszczykowy"]}),
           ("Procesy i formy", [("rozsuwanie płyt", "grzbiet śródoceaniczny"), ("zderzenie płyt kontynentalnych", "góry fałdowe"), ("subdukcja płyty oceanicznej", "rów oceaniczny"),
                                ("erozja rzeczna", "dolina w kształcie litery V"), ("działalność lodowca górskiego", "dolina w kształcie litery U"), ("działalność wiatru", "wydmy"),
                                ("rozpuszczanie wapieni", "jaskinie krasowe"), ("akumulacja rzeki przy ujściu", "delta")], "Jaka forma powstaje wskutek: {k}?", "Dzięki jakiemu procesowi powstaje {v}?"),
           ("Wody", {"wody podziemne": ["źródło", "gejzer", "studnia artezyjska", "wody mineralne"], "wody powierzchniowe": ["rzeka", "jezioro", "bagno", "staw"],
                     "wody oceaniczne": ["prąd morski", "pływy", "fala tsunami", "rafa koralowa"]})],
          ["Litosfera dzieli się na płyty.", "Granit to skała magmowa.", "Marmur powstaje z wapienia.", "Himalaje powstały przez zderzenie płyt.", "Jaskinie krasowe powstają w wapieniach.",
           "Islandia leży na granicy płyt.", "Lodowiec górski tworzy doliny w kształcie U.", "Delta powstaje przy ujściu rzeki."],
          [("Marmur to skała osadowa.", "Marmur to skała metamorficzna."), ("Płyty litosfery są nieruchome.", "Płyty stale się przesuwają."), ("Bazalt to skała osadowa.", "Bazalt to skała magmowa wylewna."),
           ("Rzeka tworzy dolinę w kształcie U.", "Rzeka tworzy dolinę V, lodowiec – U."), ("Wydmy tworzy lodowiec.", "Wydmy tworzy wiatr."), ("Gejzer to woda powierzchniowa.", "Gejzer to wypływ wód podziemnych."),
           ("Jaskinie powstają w granicie.", "Jaskinie krasowe powstają w wapieniu."), ("Rów oceaniczny powstaje przy rozsuwaniu płyt.", "Rów powstaje przy subdukcji.")],
          "litosferze i hydrosferze", "earths-systems"),
        H("GE", "ludnosc-i-urbanizacja", "Ludność świata i urbanizacja", "Ludność i urbanizacja",
          "Rozmieszczenie ludności i gęstość zaludnienia, przyrost naturalny i przejście demograficzne, struktura wieku i płci, migracje, urbanizacja i jej skutki, największe aglomeracje świata.",
          "przyrost naturalny, gęstość zaludnienia, migracje i urbanizacja",
          "Przyrost naturalny = urodzenia − zgony", "Wskaźnik urbanizacji to odsetek ludności w miastach.",
          ["Gęstość zaludnienia to liczba mieszkańców na 1 km². Najgęściej zaludnione są Azja Południowa i Wschodnia oraz Europa Zachodnia.",
           "Przyrost naturalny to różnica między liczbą urodzeń a zgonów. W krajach bogatych jest niski lub ujemny, w wielu krajach Afryki – wysoki.",
           "Urbanizacja to wzrost liczby i znaczenia miast. Wskaźnik urbanizacji to odsetek ludności mieszkającej w miastach."],
          [("Urodzenia 12‰, zgony 10‰", ["12 − 10"], "przyrost 2‰"), ("Kraj 40 mln, w miastach 24 mln", ["24 : 40 · 100%"], "60%")],
          [("Gęstość zaludnienia to liczba ludności", "To liczba ludności na 1 km²"), ("Migracja to tylko wyjazd za granicę", "Migracje mogą być też wewnętrzne, np. ze wsi do miasta")],
          [("Co to jest piramida wieku?", "Wykres pokazujący liczbę kobiet i mężczyzn w kolejnych grupach wieku."),
           ("Dlaczego ludzie migrują?", "Z powodów ekonomicznych (praca), politycznych (wojny), rodzinnych i klimatycznych.")],
          [("Pojęcia demograficzne", [("przyrost naturalny", "różnica między liczbą urodzeń a zgonów"), ("gęstość zaludnienia", "liczba mieszkańców na 1 km²"), ("emigracja", "wyjazd z kraju na stałe"),
                                      ("imigracja", "przyjazd do kraju na stałe"), ("saldo migracji", "różnica między liczbą imigrantów a emigrantów"), ("urbanizacja", "wzrost liczby i znaczenia miast"),
                                      ("aglomeracja", "duże miasto z otaczającymi je miejscowościami"), ("suburbanizacja", "przenoszenie się ludności z centrum na przedmieścia"), ("starzenie się społeczeństwa", "wzrost udziału osób starszych")],
            "Co oznacza pojęcie: {k}?", "Które pojęcie to {v}?"),
           ("Kraje i cechy", [("Indie", "najludniejszy kraj świata"), ("Japonia", "bardzo duży udział osób starszych"), ("Niger", "bardzo wysoki przyrost naturalny"), ("Kanada", "mała gęstość zaludnienia i dużo imigrantów"),
                              ("Bangladesz", "bardzo duża gęstość zaludnienia"), ("Singapur", "miasto-państwo w 100% zurbanizowane"), ("Australia", "ludność skupiona na wybrzeżach"), ("Mongolia", "jedna z najmniejszych gęstości zaludnienia na świecie")],
            "Co wyróżnia kraj: {k}?", "Który kraj to {v}?"),
           ("Przyczyny migracji", {"ekonomiczne": ["szukanie lepiej płatnej pracy", "bezrobocie w kraju", "chęć poprawy warunków życia"], "polityczne": ["wojna", "prześladowania", "brak wolności"],
                                   "środowiskowe": ["susze", "powodzie", "podnoszenie się poziomu morza"]})],
          ["Przyrost naturalny to urodzenia minus zgony.", "Indie są najludniejszym krajem świata.", "Japonia ma dużo osób starszych.", "Wskaźnik urbanizacji to odsetek mieszkańców miast.",
           "Emigracja to wyjazd z kraju.", "Bangladesz jest gęsto zaludniony.", "Suburbanizacja to przenoszenie się na przedmieścia.", "Wojna jest polityczną przyczyną migracji."],
          [("Przyrost naturalny to urodzenia plus zgony.", "To urodzenia minus zgony."), ("Emigracja to przyjazd do kraju.", "Emigracja to wyjazd z kraju."),
           ("Kanada jest gęsto zaludniona.", "Kanada ma małą gęstość zaludnienia."), ("Japonia ma bardzo młode społeczeństwo.", "Japonia ma starzejące się społeczeństwo."),
           ("Niger ma ujemny przyrost naturalny.", "Niger ma bardzo wysoki przyrost."), ("Urbanizacja to wyludnianie się miast.", "Urbanizacja to wzrost znaczenia miast."),
           ("Gęstość zaludnienia to liczba ludności kraju.", "To liczba osób na 1 km²."), ("Susze to polityczna przyczyna migracji.", "Susze to przyczyna środowiskowa.")],
          "ludności i urbanizacji", "earths-systems", calc=c_ludnosc),
    ]
