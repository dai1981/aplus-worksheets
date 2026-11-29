# -*- coding: utf-8 -*-
"""Nederland / bovenbouw havo/vwo: biologie, natuurkunde en scheikunde (examenprogramma’s, examenblad.nl).
UNITS("biologie" | "natuurkunde" | "scheikunde")"""
import math
from nl_sci import H, nq, num


def UNITS(grade):
    return {"biologie": BIO, "natuurkunde": NAT, "scheikunde": SCH}[grade]()


# ============================================================ rekenopgaven biologie
def c_erf2(R):
    r = R.random()
    if r < 0.4:
        cross, d = R.choice([("AaBb × AaBb", {"A_B_": 9, "A_bb": 3, "aaB_": 3, "aabb": 1}), ("AaBb × aabb", {"A_B_": 4, "A_bb": 4, "aaB_": 4, "aabb": 4})])
        g = R.choice(list(d))
        n = R.choice([80, 160, 240, 320, 400, 480, 640, 800])
        v = n * d[g] // 16
        return nq("Bij de kruising %s krijg je %d nakomelingen. Hoeveel verwacht je er met fenotype %s (_ = A of a, B of b)?" % (cross, n, g), v,
                  [n * d[g] // 4, n // 4 if n // 4 != v else n // 2, n - v if n - v != v else n // 8, n * 3 // 16 if n * 3 // 16 != v else n // 16], "",
                  "Het schema heeft 16 vakjes, %d daarvan geven %s. %d/16 van %d = <b>%d</b>." % (d[g], g, d[g], n, v))
    if r < 0.7:
        q2 = R.choice([0.04, 0.09, 0.16, 0.25, 0.36, 0.01, 0.49, 0.64])
        q = math.sqrt(q2)
        return nq("In een populatie heeft %s%% het recessieve fenotype (aa). Hoe groot is volgens Hardy-Weinberg de frequentie van allel a?" % num(q2 * 100), q,
                  [q2, 1 - q, 2 * q * (1 - q), q2 * 2], "",
                  "q² = %s, dus q = √%s = <b>%s</b>." % (num(q2), num(q2), num(q)))
    q = R.choice([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    p = 1 - q
    return nq("In een populatie is de frequentie van allel a gelijk aan %s. Welk percentage is volgens Hardy-Weinberg heterozygoot (Aa)?" % num(q), 2 * p * q * 100,
              [p * q * 100, q * q * 100, p * p * 100, 2 * q * 100], "%",
              "p = %s, dus 2pq = 2 · %s · %s = %s = <b>%s%%</b>." % (num(p), num(p), num(q), num(2 * p * q), num(2 * p * q * 100)))


def c_eco(R):
    r = R.random()
    if r < 0.4:
        E = R.choice([10000, 20000, 50000, 100000, 250000, 500000, 1000000])
        k = R.choice([1, 2, 3])
        v = E * 0.1 ** k
        lvl = {1: "planteneters (consumenten van de eerste orde)", 2: "consumenten van de tweede orde", 3: "consumenten van de derde orde"}[k]
        return nq("De producenten leggen %s kJ energie vast. Hoeveel energie komt er ongeveer bij de %s, als per stap 10%% wordt doorgegeven?" % (num(E), lvl), v,
                  [E * 0.1 ** (k + 1), E * 0.9 ** k, E * 0.1, E * 0.01 if k != 2 else E * 0.001], "kJ", "Per stap × 0,1: %s × 0,1^%d = <b>%s kJ</b>." % (num(E), k, num(v)))
    if r < 0.7:
        N0 = R.choice([50, 100, 200, 400, 500, 1000])
        g = R.choice([2, 3, 1.5])
        t = R.choice([2, 3, 4, 5])
        v = N0 * g ** t
        return nq("Een populatie bacteriën begint met %s cellen en wordt elk uur %s keer zo groot. Hoeveel cellen zijn er na %d uur?" % (num(N0), num(g), t), v,
                  [N0 * g * t, N0 + N0 * g * t, N0 * g ** (t - 1)], "", "N = %s · %s^%d = <b>%s</b>." % (num(N0), num(g), t, num(v)))
    a, b, c = R.randint(10, 60), R.randint(10, 60), R.randint(2, 10)
    v = a * b // c
    if a * b % c:
        return None
    return nq("Je vangt %d vlinders, merkt ze en laat ze vrij. Later vang je er %d, waarvan %d gemerkt. Schat de populatiegrootte (vangst-terugvangst)." % (a, b, c), v,
              [a + b, a * c // b if a * c // b else a + c, b * c, a * b], "", "N = (%d × %d) : %d = <b>%d</b>." % (a, b, c, v))


# ============================================================ rekenopgaven natuurkunde
def c_beweging(R):
    r = R.random()
    if r < 0.35:
        v0, v1 = R.choice([0, 0, 5, 10]), R.choice([10, 15, 20, 25, 30])
        t = R.choice([2, 4, 5, 8, 10])
        a = (v1 - v0) / t
        return nq("Een auto versnelt in %d s van %d m/s naar %d m/s. Hoe groot is de gemiddelde versnelling?" % (t, v0, v1), a, [v1 / t if v0 else (v1 + 5) / t, (v1 - v0) * t, (v1 + v0) / t], "m/s²",
                  "a = Δv : Δt = (%d − %d) : %d = <b>%s m/s²</b>." % (v1, v0, t, num(a)))
    if r < 0.7:
        m = R.choice([2, 5, 10, 50, 80, 800, 1200, 1500])
        a = R.choice([0.5, 1.5, 2, 2.5, 3, 4])
        return nq("Een voorwerp van %s kg krijgt een versnelling van %s m/s². Hoe groot is de resulterende kracht?" % (num(m), num(a)), m * a, [m / a, a / m, m * a * 9.81], "N",
                  "F = m · a = %s · %s = <b>%s N</b>." % (num(m), num(a), num(m * a)))
    a = R.choice([1, 2, 3, 4, 5, 9.81])
    t = R.choice([2, 3, 4, 5, 6])
    s = 0.5 * a * t * t
    return nq("Een voorwerp start vanuit stilstand met een constante versnelling van %s m/s². Welke afstand legt het af in %d s?" % (num(a), t), s, [a * t * t, a * t, 0.5 * a * t], "m",
              "s = ½ · a · t² = ½ · %s · %d² = <b>%s m</b>." % (num(a), t, num(s)))


def c_energie(R):
    r = R.random()
    if r < 0.3:
        m, v = R.choice([0.5, 2, 5, 60, 80, 1000, 1200]), R.choice([2, 4, 5, 10, 15, 20, 30])
        E = 0.5 * m * v * v
        return nq("Bereken de kinetische energie van een voorwerp van %s kg met een snelheid van %d m/s." % (num(m), v), E, [m * v * v, 0.5 * m * v, m * v], "J",
                  "Ek = ½ · m · v² = ½ · %s · %d² = <b>%s J</b>." % (num(m), v, num(E)))
    if r < 0.55:
        m, h = R.choice([0.5, 2, 5, 10, 60, 75]), R.choice([2, 5, 10, 20, 50, 100])
        E = m * 9.81 * h
        return nq("Een voorwerp van %s kg wordt %d m omhoog getild. Hoeveel zwaarte-energie krijgt het erbij? Gebruik g = 9,81 m/s²." % (num(m), h), E, [m * h, 0.5 * m * h * 9.81, m * 9.81], "J",
                  "Ez = m · g · h = %s · 9,81 · %d = <b>%s J</b>." % (num(m), h, num(E)))
    if r < 0.8:
        F, s = R.choice([10, 20, 50, 100, 250, 500]), R.choice([2, 5, 8, 10, 20, 40])
        return nq("Je duwt met een kracht van %d N een kar %d m vooruit, in de richting van de kracht. Hoeveel arbeid verricht je?" % (F, s), F * s, [F / s, s / F, F + s], "J",
                  "W = F · s = %d · %d = <b>%s J</b>." % (F, s, num(F * s)))
    W, t = R.choice([600, 1200, 3000, 6000, 9000, 18000]), R.choice([5, 10, 20, 30, 60])
    return nq("Een motor verricht %s J arbeid in %d s. Hoe groot is het vermogen?" % (num(W), t), W / t, [W * t, t / W, W / t / 1000], "W", "P = W : t = %s : %d = <b>%s W</b>." % (num(W), t, num(W / t)))


def c_schakeling(R):
    r = R.random()
    a, b = R.choice([(10, 15), (20, 30), (6, 12), (4, 12), (30, 60), (40, 40), (100, 25), (18, 9)])
    if r < 0.35:
        return nq("Twee weerstanden van %d Ω en %d Ω staan in serie. Hoe groot is de vervangingsweerstand?" % (a, b), a + b, [a * b / (a + b), abs(a - b) if a != b else a, a * b], "Ω",
                  "In serie: Rv = R₁ + R₂ = %d + %d = <b>%d Ω</b>." % (a, b, a + b))
    if r < 0.7:
        v = a * b / (a + b)
        return nq("Twee weerstanden van %d Ω en %d Ω staan parallel. Hoe groot is de vervangingsweerstand?" % (a, b), v, [a + b, (a + b) / 2, abs(a - b) if a != b else a * 2], "Ω",
                  "Parallel: 1/Rv = 1/%d + 1/%d, dus Rv = <b>%s Ω</b>." % (a, b, num(v)))
    U = R.choice([6, 9, 12, 24, 230])
    I = U / (a + b)
    return nq("Twee weerstanden van %d Ω en %d Ω staan in serie op een spanning van %d V. Hoe groot is de stroomsterkte?" % (a, b, U), I, [U / a, U * (a + b), U / (a * b / (a + b))], "A",
              "I = U : Rv = %d : %d = <b>%s A</b>." % (U, a + b, num(I)))


def c_golf(R):
    r = R.random()
    if r < 0.45:
        f, lam = R.choice([(440, 0.78), (256, 1.34), (1000, 0.343), (50, 6.86), (2000, 0.17), (170, 2)])
        v = f * lam
        return nq("Een geluidsgolf heeft een frequentie van %s Hz en een golflengte van %s m. Hoe groot is de golfsnelheid?" % (num(f), num(lam)), v, [f / lam, lam / f, f * lam * 2], "m/s",
                  "v = f · λ = %s · %s = <b>%s m/s</b>." % (num(f), num(lam), num(v)))
    if r < 0.75:
        T = R.choice([0.002, 0.005, 0.01, 0.02, 0.04, 0.25, 0.5, 2])
        return nq("Een trilling heeft een trillingstijd van %s s. Hoe groot is de frequentie?" % num(T), 1 / T, [T, 2 / T, 1 / T / 10], "Hz", "f = 1 : T = 1 : %s = <b>%s Hz</b>." % (num(T), num(1 / T)))
    f = R.choice([88e6, 100e6, 2.4e9, 5e14, 6e14, 1e15])
    lam = 3e8 / f
    return nq("Een elektromagnetische golf heeft een frequentie van %s Hz. Bereken de golflengte. Gebruik c = 3,00 × 10⁸ m/s." % num(f), lam, [f / 3e8, 3e8 * f, lam * 10], "m",
              "λ = c : f = 3,00 × 10⁸ : %s = <b>%s m</b>." % (num(f), num(lam)))


def c_straling(R):
    r = R.random()
    t12 = R.choice([2, 5, 8, 6, 12, 30])
    n = R.choice([1, 2, 3, 4, 5])
    A0 = R.choice([800, 1600, 3200, 6400, 12800])
    if r < 0.5:
        v = A0 / 2 ** n
        return nq("Een radioactieve bron heeft een halveringstijd van %d dagen en een activiteit van %s Bq. Wat is de activiteit na %d dagen?" % (t12, num(A0), t12 * n), v,
                  [A0 / (2 * n), A0 - A0 / 2 ** n, A0 / 2 ** (n + 1)], "Bq", "%d dagen = %d halveringstijden: %s · (½)^%d = <b>%s Bq</b>." % (t12 * n, n, num(A0), n, num(v)))
    if r < 0.8:
        v = 100 / 2 ** n
        return nq("Hoeveel procent van een radioactieve stof is na %d halveringstijden nog over?" % n, v, [100 - v, 100 / (2 * n), v / 2], "%", "(½)^%d = %s, dus <b>%s%%</b>." % (n, num(v / 100), num(v)))
    E = R.choice([0.5, 1, 2, 5, 10, 20])
    m = R.choice([0.5, 1, 2, 5, 10, 70])
    return nq("Een weefsel van %s kg absorbeert %s mJ stralingsenergie. Hoe groot is de stralingsdosis?" % (num(m), num(E)), E / 1000 / m, [E / m, E * m / 1000, E / 1000], "Gy",
              "D = E : m = %s : %s = <b>%s Gy</b>." % (num(E / 1000), num(m), num(E / 1000 / m)))


def c_cirkel(R):
    r = R.random()
    if r < 0.4:
        rad, T = R.choice([(0.5, 2), (2, 4), (10, 20), (0.2, 0.5), (50, 60), (5, 10), (1.5, 3)])
        v = 2 * math.pi * rad / T
        return nq("Een voorwerp draait in een cirkel met straal %s m en een omlooptijd van %s s. Hoe groot is de baansnelheid?" % (num(rad), num(T)), v, [math.pi * rad / T, 2 * math.pi * T / rad, rad / T], "m/s",
                  "v = 2πr : T = 2π · %s : %s ≈ <b>%s m/s</b>." % (num(rad), num(T), num(v)))
    if r < 0.75:
        m, v, rad = R.choice([1, 2, 5, 60, 80, 1000]), R.choice([2, 4, 5, 10, 20]), R.choice([1, 2, 5, 10, 25, 50])
        F = m * v * v / rad
        return nq("Een voorwerp van %s kg beweegt met %d m/s in een cirkel met straal %d m. Hoe groot is de middelpuntzoekende kracht?" % (num(m), v, rad), F, [m * v / rad, m * v * v * rad, m * v * v], "N",
                  "Fmpz = m · v² : r = %s · %d² : %d = <b>%s N</b>." % (num(m), v, rad, num(F)))
    M, r_ = 5.97e24, R.choice([6.37e6, 6.77e6, 7.0e6, 4.2e7, 1.27e7])
    g = 6.67e-11 * M / r_ ** 2
    return nq("Bereken de gravitatieversnelling op een afstand van %s m van het middelpunt van de aarde (M = 5,97 × 10²⁴ kg, G = 6,67 × 10⁻¹¹ N m² kg⁻²)." % num(r_), g, [g * r_, 9.81 if abs(g - 9.81) > 0.2 else 4.9, g / 2], "m/s²",
              "g = G · M : r² ≈ <b>%s m/s²</b>." % num(g))


def c_warmte(R):
    r = R.random()
    if r < 0.5:
        stof, c = R.choice([("water", 4180), ("aluminium", 880), ("koper", 387), ("ijzer", 460), ("olie", 1900)])
        m, dT = R.choice([0.2, 0.5, 1, 1.5, 2, 5]), R.choice([10, 20, 25, 40, 50, 80])
        Q = c * m * dT
        return nq("Hoeveel warmte is nodig om %s kg %s %d °C op te warmen? (c = %s J kg⁻¹ K⁻¹)" % (num(m), stof, dT, num(c)), Q, [c * m, c * dT, Q / 1000], "J",
                  "Q = c · m · ΔT = %s · %s · %d = <b>%s J</b>." % (num(c), num(m), dT, num(Q)))
    p1, V1 = R.choice([100, 150, 200, 300]), R.choice([2, 3, 4, 6, 8, 12])
    k = R.choice([2, 3, 4])
    if R.random() < 0.5:
        return nq("Een gas heeft bij constante temperatuur een druk van %d kPa en een volume van %d L. Het volume wordt %d keer zo klein. Hoe groot wordt de druk?" % (p1, V1, k), p1 * k, [p1 / k, p1 + k, p1 * V1], "kPa",
                  "p · V is constant: de druk wordt %d keer zo groot, <b>%s kPa</b>." % (k, num(p1 * k)))
    T1 = R.choice([250, 273, 300, 320])
    return nq("Een gas in een afgesloten vat heeft een druk van %d kPa bij %d K. Hoe groot is de druk bij %d K?" % (p1, T1, T1 * k), p1 * k, [p1 / k, p1 + T1, p1 * k * 2], "kPa",
              "p : T is constant: T wordt %d keer zo groot, dus p ook: <b>%s kPa</b>." % (k, num(p1 * k)))


# ============================================================ rekenopgaven scheikunde
M_A = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Cl": 35.45, "Ca": 40.08, "S": 32.06, "Mg": 24.31, "K": 39.10, "Fe": 55.85, "Cu": 63.55}
STOF = [("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2}), ("NaCl", {"Na": 1, "Cl": 1}), ("CH₄", {"C": 1, "H": 4}), ("NH₃", {"N": 1, "H": 3}),
        ("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}), ("H₂SO₄", {"H": 2, "S": 1, "O": 4}), ("MgO", {"Mg": 1, "O": 1}),
        ("C₂H₅OH", {"C": 2, "H": 6, "O": 1}), ("KCl", {"K": 1, "Cl": 1}), ("O₂", {"O": 2}), ("CuSO₄", {"Cu": 1, "S": 1, "O": 4}), ("Fe₂O₃", {"Fe": 2, "O": 3})]


def molm(d):
    return sum(M_A[e] * n for e, n in d.items())


def c_mol(R):
    f, d = R.choice(STOF)
    M = molm(d)
    r = R.random()
    if r < 0.3:
        return nq("Bereken de molaire massa van %s." % f, M, [sum(d.values()), M / 2, M + 16], "g/mol", "Tel de atoommassa’s op: M = <b>%s g/mol</b>." % num(M, 4), d=4)
    if r < 0.65:
        m = R.choice([1, 2, 5, 10, 18, 25, 44, 50, 100])
        n = m / M
        return nq("Hoeveel mol is %d g %s? (M = %s g/mol)" % (m, f, num(M, 4)), n, [m * M, M / m, n * 10], "mol", "n = m : M = %d : %s = <b>%s mol</b>." % (m, num(M, 4), num(n)))
    if r < 0.85:
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1.5, 2, 3])
        return nq("Hoeveel gram is %s mol %s? (M = %s g/mol)" % (num(n), f, num(M, 4)), n * M, [M / n, n / M, n * M / 10], "g", "m = n · M = %s · %s = <b>%s g</b>." % (num(n), num(M, 4), num(n * M)))
    n, V = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2]), R.choice([0.1, 0.25, 0.5, 1, 2])
    return nq("Je lost %s mol %s op tot %s L oplossing. Wat is de molariteit?" % (num(n), f, num(V)), n / V, [n * V, V / n, n / V / 10], "mol/L",
              "c = n : V = %s : %s = <b>%s mol/L</b>." % (num(n), num(V), num(n / V)))


def c_ph(R):
    r = R.random()
    if r < 0.4:
        k = R.randint(1, 13)
        return nq("Een oplossing heeft [H₃O⁺] = 1,0 × 10⁻%s mol/L. Wat is de pH?" % str(k).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), k, [14 - k if 14 - k != k else k + 1, k + 1, k * 10], "",
                  "pH = −log[H₃O⁺] = <b>%d</b>." % k)
    if r < 0.7:
        c = R.choice([0.1, 0.01, 0.001, 0.05, 0.02, 0.2, 0.5])
        ph = -math.log10(c)
        return nq("Bereken de pH van een oplossing van zoutzuur met een concentratie van %s mol/L (sterk zuur)." % num(c), round(ph, 2), [round(14 - ph, 2), c, round(ph + 1, 2)], "",
                  "Een sterk zuur splitst helemaal: [H₃O⁺] = %s. pH = −log(%s) = <b>%s</b>." % (num(c), num(c), num(round(ph, 2))), d=3)
    ph = R.randint(1, 13)
    poh = 14 - ph
    if poh == ph:
        return None
    return nq("Een oplossing bij 298 K heeft pH = %d. Wat is de pOH?" % ph, poh, [ph, poh + 1, 14 + ph], "", "pH + pOH = 14, dus pOH = 14 − %d = <b>%d</b>." % (ph, poh))


def c_reactie(R):
    r = R.random()
    if r < 0.5:
        rows = [("2 H₂ + O₂ → 2 H₂O", "H₂", "H₂O", 1, 1), ("N₂ + 3 H₂ → 2 NH₃", "N₂", "NH₃", 1, 2), ("CH₄ + 2 O₂ → CO₂ + 2 H₂O", "CH₄", "H₂O", 1, 2),
                ("2 Mg + O₂ → 2 MgO", "Mg", "MgO", 1, 1), ("C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O", "C₃H₈", "CO₂", 1, 3), ("CaCO₃ → CaO + CO₂", "CaCO₃", "CO₂", 1, 1),
                ("2 Na + Cl₂ → 2 NaCl", "Cl₂", "NaCl", 1, 2), ("N₂ + 3 H₂ → 2 NH₃", "H₂", "NH₃", 3, 2)]
        eqn, a, b, ka, kb = R.choice(rows)
        n = R.choice([0.5, 1, 1.5, 2, 3, 4, 6])
        v = n * kb / ka
        return nq("Gegeven: %s. Hoeveel mol %s ontstaat er uit %s mol %s?" % (eqn, b, num(n), a), v, [n, n * ka / kb if ka != kb else n * 2, v * 2], "mol",
                  "Molverhouding %s : %s = %d : %d, dus %s × %d : %d = <b>%s mol</b>." % (a, b, ka, kb, num(n), kb, ka, num(v)))
    t1 = R.choice([20, 30, 40, 50])
    k = R.choice([1, 2, 3])
    return nq("Een reactie verloopt bij %d °C in 240 s. Volgens de vuistregel verdubbelt de snelheid per 10 °C. Hoe lang duurt de reactie bij %d °C?" % (t1, t1 + 10 * k), 240 / 2 ** k,
              [240 * 2 ** k, 240 / (2 * k) if k != 1 else 60, 240 - 10 * k], "s", "%d keer verdubbelen: 240 : %d = <b>%s s</b>." % (k, 2 ** k, num(240 / 2 ** k)))


# ============================================================ BIOLOGIE
def BIO():
    return [
        H("BI", "dna-en-eiwitsynthese", "DNA, transcriptie en translatie", "DNA en eiwitsynthese",
          "De bouw van DNA en RNA, DNA-replicatie, transcriptie en translatie, de genetische code en het effect van mutaties op eiwitten.",
          "de bouw van DNA, replicatie, transcriptie, translatie en mutaties",
          "DNA → mRNA → eiwit", "Transcriptie in de kern, translatie op de ribosomen. Drie basen vormen een codon.",
          ["DNA is een dubbele helix van nucleotiden. Basenparen: A met T en C met G. In RNA komt U in plaats van T.",
           "Bij transcriptie maakt RNA-polymerase een mRNA-kopie van een gen. Bij translatie leest een ribosoom het mRNA per codon (drie basen) af.",
           "tRNA brengt het juiste aminozuur met een anticodon. Een mutatie verandert de basenvolgorde en soms het eiwit."],
          [("Complementaire DNA-streng van ATGCCA", ["A–T, T–A, G–C, C–G."], "TACGGT"), ("Hoeveel aminozuren codeert een mRNA van 300 basen?", ["300 : 3."], "100 codons, dus maximaal 100 aminozuren")],
          [("In DNA paart A met U", "In DNA paart A met T; U komt alleen in RNA voor"), ("Translatie gebeurt in de kern", "Translatie gebeurt bij de ribosomen in het cytoplasma")],
          [("Wat is het verschil tussen DNA en RNA?", "DNA is dubbelstrengs met deoxyribose en T, RNA is enkelstrengs met ribose en U."),
           ("Leidt elke mutatie tot een ander eiwit?", "Nee. Door de redundantie van de code kan een puntmutatie een codon geven dat voor hetzelfde aminozuur codeert.")],
          [("Begrippen",
            [("transcriptie", "het overschrijven van DNA naar mRNA"), ("translatie", "het vertalen van mRNA naar een eiwit"), ("replicatie", "het verdubbelen van DNA"),
             ("codon", "drie basen op het mRNA"), ("anticodon", "drie basen op het tRNA"), ("promotor", "het startpunt voor RNA-polymerase"), ("intron", "een deel van een gen dat wordt weggeknipt"),
             ("exon", "een deel van een gen dat blijft na splicing")], "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Moleculen en enzymen",
            [("DNA-polymerase", "bouwt een nieuwe DNA-streng"), ("RNA-polymerase", "maakt mRNA"), ("helicase", "trekt de twee DNA-strengen uit elkaar"),
             ("ribosoom", "koppelt aminozuren tot een eiwit"), ("tRNA", "brengt een aminozuur naar het ribosoom"), ("mRNA", "draagt de code van de kern naar het ribosoom"),
             ("ligase", "plakt stukjes DNA aan elkaar")], "Wat doet ‘{k}’?", "Wat ‘{v}’?"),
           ("Mutaties",
            [("puntmutatie", "één base is vervangen door een andere"), ("deletie", "een base is verdwenen"), ("insertie", "er is een base bijgekomen"),
             ("leesraamverschuiving", "alle codons na de mutatie veranderen"), ("stille mutatie", "het eiwit blijft hetzelfde"), ("nonsensmutatie", "er ontstaat te vroeg een stopcodon"),
             ("chromosoommutatie", "een groot stuk chromosoom verandert")], "Wat gebeurt er bij een ‘{k}’?", "Welke mutatie: ‘{v}’?")],
          ["In DNA paart A met T en C met G.", "Een codon bestaat uit drie basen.", "Translatie gebeurt bij de ribosomen.", "RNA bevat uracil in plaats van thymine.",
           "tRNA heeft een anticodon.", "Een deletie kan het leesraam verschuiven.", "DNA-replicatie is semiconservatief.", "Introns worden uit het pre-mRNA geknipt."],
          [("DNA is enkelstrengs.", "DNA is dubbelstrengs."), ("Een codon bestaat uit twee basen.", "Een codon bestaat uit drie basen."),
           ("Transcriptie gebeurt bij de ribosomen.", "Transcriptie gebeurt in de kern."), ("RNA bevat thymine.", "RNA bevat uracil."),
           ("Elke mutatie verandert het eiwit.", "Een stille mutatie verandert het eiwit niet."), ("Exons worden weggeknipt.", "Introns worden weggeknipt."),
           ("tRNA draagt de code van de kern naar het ribosoom.", "Dat doet mRNA."), ("Een ribosoom maakt DNA.", "Een ribosoom maakt eiwitten.")],
          "DNA en eiwitsynthese", "living-things-and-ecosystems"),
        H("BI", "genetica-en-kruisingen", "Genetica en kruisingen", "Genetica",
          "Monohybride en dihybride kruisingen, dominant, recessief en intermediair overerven, geslachtsgebonden overerving, stambomen en de regel van Hardy-Weinberg.",
          "kruisingsschema’s, dihybride kruisingen, X-chromosomale overerving en Hardy-Weinberg",
          "Genotype bepaalt mee het fenotype", "Bij AaBb × AaBb is de verhouding van de fenotypen 9 : 3 : 3 : 1.",
          ["Een gen heeft allelen. Een dominant allel (A) komt tot uiting als het er één keer is, een recessief allel (a) alleen als aa.",
           "Bij een dihybride kruising volg je twee genen. Bij AaBb × AaBb krijg je 9 : 3 : 3 : 1 als de genen niet gekoppeld zijn.",
           "Geslachtsgebonden genen liggen op het X-chromosoom. Hardy-Weinberg: p² + 2pq + q² = 1 voor een populatie in evenwicht."],
          [("Aa × Aa", ["AA, Aa, Aa, aa."], "3 : 1 dominant : recessief"), ("XᴴXʰ × XᴴY", ["Zonen: XᴴY of XʰY."], "50% van de zonen is lijder")],
          [("Een recessieve eigenschap komt nooit voor", "Hij komt voor bij aa, ook als beide ouders Aa zijn"), ("Vaders geven X-gebonden ziekten door aan zonen", "Zonen krijgen het Y-chromosoom van de vader")],
          [("Wat is een testkruising?", "Je kruist een individu met het dominante fenotype met aa. Uit de nakomelingen leer je of het AA of Aa is."),
           ("Waarom komen X-gebonden aandoeningen vaker voor bij mannen?", "Mannen hebben één X-chromosoom. Eén recessief allel is dan al genoeg.")],
          [("Begrippen",
            [("genotype", "de combinatie van allelen"), ("fenotype", "de zichtbare eigenschap"), ("homozygoot", "twee dezelfde allelen"), ("heterozygoot", "twee verschillende allelen"),
             ("dominant", "komt tot uiting als het één keer aanwezig is"), ("recessief", "komt alleen tot uiting bij twee dezelfde allelen"), ("intermediair", "het fenotype ligt tussen dat van de ouders in"),
             ("allel", "een variant van een gen")], "Wat betekent ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Kruisingen en verhoudingen",
            [("Aa × Aa", "3 : 1"), ("Aa × aa", "1 : 1"), ("AA × aa", "alle nakomelingen Aa"), ("AaBb × AaBb", "9 : 3 : 3 : 1"), ("AaBb × aabb", "1 : 1 : 1 : 1"),
             ("Rr × Rr bij intermediaire overerving", "1 : 2 : 1")], "Welke verhouding van fenotypen hoort bij ‘{k}’?", "Bij welke kruising hoort de verhouding ‘{v}’?"),
           ("Overerving bij de mens",
            [("rood-groenkleurenblindheid", "X-chromosomaal recessief"), ("hemofilie", "X-chromosomaal recessief"), ("cystic fibrosis", "autosomaal recessief"),
             ("de ziekte van Huntington", "autosomaal dominant"), ("bloedgroep AB", "codominant"), ("syndroom van Down", "een extra chromosoom 21")],
            "Hoe erft ‘{k}’ over?", "Welke aandoening of eigenschap: ‘{v}’?", (), True)],
          ["Aa × Aa geeft 3 : 1.", "Een heterozygoot heeft twee verschillende allelen.", "Mannen hebben één X-chromosoom.", "AaBb × AaBb geeft 9 : 3 : 3 : 1.",
           "Bij intermediaire overerving geeft Rr × Rr 1 : 2 : 1.", "Bloedgroep AB is codominant.", "Hemofilie komt vaker voor bij mannen.", "Bij Hardy-Weinberg geldt p + q = 1."],
          [("Aa × Aa geeft 1 : 1.", "Aa × Aa geeft 3 : 1."), ("Een homozygoot heeft twee verschillende allelen.", "Een homozygoot heeft twee dezelfde allelen."),
           ("Vrouwen hebben één X-chromosoom.", "Vrouwen hebben twee X-chromosomen."), ("Recessieve allelen komen altijd tot uiting.", "Alleen bij aa."),
           ("Een vader geeft zijn X-chromosoom aan zijn zoon.", "Een zoon krijgt het Y-chromosoom van zijn vader."), ("Bij Hardy-Weinberg geldt p · q = 1.", "Het is p + q = 1."),
           ("Het fenotype is de combinatie van allelen.", "Dat is het genotype."), ("Huntington is autosomaal recessief.", "Huntington is autosomaal dominant.")],
          "genetica", "living-things-and-ecosystems", calc=c_erf2, s4="Rekenen aan kruisingen en populaties"),
        H("BI", "stofwisseling-en-enzymen", "Stofwisseling en enzymen", "Stofwisseling",
          "Enzymen als biokatalysatoren, de invloed van temperatuur en pH, dissimilatie (aerobe en anaerobe verbranding, ATP) en assimilatie (fotosynthese).",
          "enzymen, ATP, aerobe en anaerobe dissimilatie en fotosynthese",
          "Enzymen versnellen reacties", "Assimilatie bouwt op en kost energie, dissimilatie breekt af en levert ATP.",
          ["Een enzym is een eiwit dat een reactie versnelt. Het substraat past in het actieve centrum (sleutel-slotmodel).",
           "Elk enzym heeft een optimumtemperatuur en een optimum-pH. Bij te hoge temperatuur denatureert het enzym.",
           "Dissimilatie: glucose + zuurstof → CO₂ + water + energie (ATP). Zonder zuurstof (anaeroob) ontstaat melkzuur of alcohol en minder ATP."],
          [("Pepsine in de maag", ["De maag is zuur."], "optimum bij pH ongeveer 2"), ("Spieren zonder zuurstof", ["Anaerobe dissimilatie."], "melkzuur en weinig ATP")],
          [("Enzymen worden opgebruikt", "Enzymen worden niet verbruikt en kunnen steeds opnieuw werken"), ("Planten doen alleen fotosynthese", "Planten dissimileren ook, dag en nacht")],
          [("Waarom werkt een enzym niet meer na koken?", "Door de hitte verandert de vorm van het eiwit (denaturatie). Het substraat past niet meer in het actieve centrum."),
           ("Wat is ATP?", "Een molecuul dat energie tijdelijk opslaat en overdraagt in de cel.")],
          [("Processen",
            [("fotosynthese", "glucose maken uit CO₂ en water met licht"), ("aerobe dissimilatie", "glucose afbreken met zuurstof"), ("melkzuurgisting", "glucose afbreken tot melkzuur zonder zuurstof"),
             ("alcoholische gisting", "glucose afbreken tot alcohol en CO₂"), ("eiwitsynthese", "aminozuren koppelen tot eiwitten"), ("vertering", "grote voedingsstoffen splitsen in kleine"),
             ("glycolyse", "glucose splitsen tot pyrodruivenzuur")], "Wat gebeurt er bij ‘{k}’?", "Welk proces: ‘{v}’?"),
           ("Plaats in de cel",
            [("fotosynthese", "bladgroenkorrel"), ("citroenzuurcyclus", "mitochondrium"), ("glycolyse", "cytoplasma"), ("eiwitsynthese", "ribosoom"), ("transcriptie", "celkern"),
             ("opslag van celvocht", "vacuole")], "Waar in de cel vindt ‘{k}’ plaats?", "Wat gebeurt er in: ‘{v}’?"),
           ("Assimilatie of dissimilatie?", {"assimilatie": ["fotosynthese", "eiwitsynthese", "vorming van glycogeen", "vorming van zetmeel", "vorming van vetten", "DNA-replicatie"],
                                              "dissimilatie": ["aerobe verbranding van glucose", "melkzuurgisting", "alcoholische gisting", "glycolyse", "citroenzuurcyclus", "afbraak van vetten tot energie"]})],
          ["Enzymen zijn eiwitten.", "Een enzym wordt niet verbruikt.", "Hoge temperatuur kan een enzym denatureren.", "Aerobe dissimilatie levert meer ATP dan anaerobe.",
           "Fotosynthese vindt plaats in de bladgroenkorrels.", "Gist vormt bij gisting alcohol en CO₂.", "Bij assimilatie wordt energie vastgelegd.", "Planten dissimileren dag en nacht."],
          [("Enzymen worden bij de reactie opgebruikt.", "Enzymen blijven over en werken opnieuw."), ("Fotosynthese vindt plaats in de mitochondriën.", "In de bladgroenkorrels."),
           ("Anaerobe dissimilatie levert meer ATP dan aerobe.", "Aerobe dissimilatie levert veel meer ATP."), ("Een enzym werkt bij elke pH even goed.", "Elk enzym heeft een optimum-pH."),
           ("Planten doen alleen overdag aan dissimilatie.", "Dissimilatie gaat dag en nacht door."), ("Bij melkzuurgisting ontstaat CO₂.", "Er ontstaat alleen melkzuur."),
           ("Assimilatie levert energie op.", "Assimilatie kost energie."), ("Enzymen zijn vetten.", "Enzymen zijn eiwitten.")],
          "stofwisseling en enzymen", "living-things-and-ecosystems"),
        H("BI", "ecologie-en-populaties", "Ecologie en populaties", "Ecologie",
          "Populaties, groei en draagkracht, relaties tussen organismen, energiestroom en kringlopen (koolstof en stikstof) en de invloed van de mens op ecosystemen.",
          "populatiegroei, relaties, energiestroom en de koolstof- en stikstofkringloop",
          "Energie stroomt, stoffen kringen rond", "Per voedselniveau gaat ongeveer 90% van de energie verloren als warmte.",
          ["Een populatie is een groep individuen van één soort in een gebied. Bij genoeg voedsel groeit hij exponentieel, daarna vlakt de groei af bij de draagkracht.",
           "Energie stroomt in één richting: van producent naar consumenten. Per stap wordt ongeveer 10% doorgegeven.",
           "Stoffen zoals koolstof en stikstof gaan rond in een kringloop. Reducenten maken van dode resten weer bruikbare stoffen."],
          [("100.000 kJ bij planten", ["10% naar planteneters."], "10.000 kJ"), ("40 gemerkt, 50 gevangen, 10 gemerkt", ["40 × 50 : 10."], "200 dieren")],
          [("Energie gaat in een kringloop", "Energie stroomt; alleen stoffen gaan in een kringloop"), ("Draagkracht is de maximale groeisnelheid", "Draagkracht is het maximale aantal individuen")],
          [("Waarom zijn voedselketens kort?", "Bij elke stap gaat zoveel energie verloren dat er na vier of vijf stappen te weinig over is."),
           ("Wat doen stikstofbindende bacteriën?", "Ze zetten stikstof (N₂) uit de lucht om in stoffen die planten kunnen opnemen.")],
          [("Relaties tussen organismen",
            [("predatie", "het ene dier eet het andere"), ("parasitisme", "de één profiteert, de ander wordt benadeeld"), ("mutualisme", "beide soorten profiteren"),
             ("commensalisme", "de één profiteert, de ander merkt er niets van"), ("concurrentie", "soorten strijden om dezelfde voedselbron"), ("symbiose", "twee soorten leven nauw samen")],
            "Wat is ‘{k}’?", "Welke relatie: ‘{v}’?"),
           ("Kringlopen",
            [("fotosynthese", "haalt CO₂ uit de lucht"), ("verbranding van fossiele brandstoffen", "brengt extra CO₂ in de lucht"), ("stikstofbinding", "zet N₂ om in ammonium"),
             ("nitrificatie", "zet ammonium om in nitraat"), ("denitrificatie", "zet nitraat om in N₂"), ("decompositie", "reducenten breken dode resten af"), ("dissimilatie", "geeft CO₂ af aan de lucht")],
            "Wat gebeurt er bij ‘{k}’?", "Welk proces: ‘{v}’?"),
           ("Begrippen",
            [("populatie", "alle individuen van één soort in een gebied"), ("levensgemeenschap", "alle populaties in een gebied"), ("ecosysteem", "levensgemeenschap samen met het milieu"),
             ("draagkracht", "het maximale aantal individuen dat een gebied kan onderhouden"), ("niche", "de rol van een soort in het ecosysteem"), ("habitat", "de plek waar een soort leeft"),
             ("biodiversiteit", "de verscheidenheid aan soorten")], "Wat betekent ‘{k}’?", "Welk begrip past bij ‘{v}’?")],
          ["Energie stroomt door een ecosysteem.", "Per stap wordt ongeveer 10% van de energie doorgegeven.", "Reducenten breken dode resten af.", "Stikstofbindende bacteriën zetten N₂ om.",
           "Mutualisme is gunstig voor beide soorten.", "Een parasiet benadeelt zijn gastheer.", "Fotosynthese haalt CO₂ uit de lucht.", "De draagkracht beperkt de groei van een populatie."],
          [("Energie gaat in een kringloop rond.", "Stoffen gaan rond, energie stroomt."), ("Per stap gaat 90% van de energie naar het volgende niveau.", "Ongeveer 10%."),
           ("Bij mutualisme wordt één soort benadeeld.", "Bij mutualisme profiteren beide."), ("Planten nemen N₂ direct uit de lucht op.", "Planten nemen nitraat of ammonium op."),
           ("Een populatie groeit altijd exponentieel.", "De groei wordt beperkt door de draagkracht."), ("Reducenten zijn producenten.", "Reducenten breken af."),
           ("Denitrificatie maakt nitraat.", "Denitrificatie zet nitraat om in N₂."), ("Een habitat is de rol van een soort.", "Dat is de niche.")],
          "ecologie", "living-things-and-ecosystems", calc=c_eco, s4="Rekenen aan populaties en energie"),
        H("BI", "homeostase-en-hormonen", "Homeostase en hormonen", "Homeostase",
          "Het constant houden van het interne milieu door terugkoppeling: hormonen, de regeling van de bloedsuikerspiegel, de lichaamstemperatuur en de waterhuishouding door de nieren.",
          "negatieve terugkoppeling, insuline en glucagon, temperatuur en de nieren",
          "Negatieve terugkoppeling houdt het constant", "Een afwijking zet een reactie in gang die de afwijking verkleint.",
          ["Homeostase is het constant houden van het interne milieu, zoals temperatuur, glucose en water in het bloed.",
           "Bij negatieve terugkoppeling zorgt een afwijking voor een reactie die de afwijking weer kleiner maakt.",
           "Hormonen zijn boodschapperstoffen die via het bloed naar doelcellen gaan. Ze werken langzamer maar langer dan zenuwen."],
          [("Na het eten stijgt glucose", ["Alvleesklier maakt insuline.", "Lever slaat glycogeen op."], "glucose daalt weer"), ("Te weinig water in het bloed", ["Meer ADH."], "nieren houden meer water vast")],
          [("Insuline verhoogt de bloedsuikerspiegel", "Insuline verlaagt hem; glucagon verhoogt hem"), ("Hormonen gaan via zenuwen", "Hormonen gaan via het bloed")],
          [("Wat is diabetes type 1?", "De alvleesklier maakt te weinig insuline, waardoor de bloedsuikerspiegel te hoog wordt."),
           ("Wat gebeurt er als je het koud hebt?", "Je gaat rillen, bloedvaten in de huid vernauwen en je produceert meer warmte.")],
          [("Hormonen en hun werking",
            [("insuline", "verlaagt de bloedsuikerspiegel"), ("glucagon", "verhoogt de bloedsuikerspiegel"), ("ADH", "laat de nieren meer water terugnemen"), ("adrenaline", "maakt het lichaam klaar voor actie"),
             ("thyroxine", "verhoogt de stofwisseling"), ("testosteron", "zorgt voor mannelijke geslachtskenmerken"), ("oestrogeen", "zorgt voor vrouwelijke geslachtskenmerken")],
            "Wat doet ‘{k}’?", "Welk hormoon ‘{v}’?"),
           ("Hormoonklieren",
            [("insuline", "alvleesklier"), ("ADH", "hypofyse"), ("adrenaline", "bijnieren"), ("thyroxine", "schildklier"), ("testosteron", "teelballen"), ("progesteron", "eierstokken"),
             ("melatonine", "pijnappelklier")], "Welke klier maakt ‘{k}’?", "Welk hormoon maakt de ‘{v}’?"),
           ("De nier",
            [("glomerulus", "hier wordt voorurine gefilterd"), ("kapsel van Bowman", "vangt de voorurine op"), ("nierbuisje", "neemt water en glucose terug"), ("urineleider", "voert urine naar de blaas"),
             ("nierslagader", "voert bloed naar de nier"), ("lis van Henle", "maakt het weefsel zout zodat water wordt teruggenomen")], "Wat is de functie van de ‘{k}’?", "Welk deel van de nier: ‘{v}’?")],
          ["Insuline verlaagt de bloedsuikerspiegel.", "Glucagon verhoogt de bloedsuikerspiegel.", "Hormonen gaan via het bloed.", "ADH laat de nieren water terugnemen.",
           "Bij negatieve terugkoppeling wordt een afwijking kleiner.", "Adrenaline wordt gemaakt in de bijnieren.", "In de glomerulus wordt bloed gefilterd.", "Rillen levert warmte op."],
          [("Insuline verhoogt de bloedsuikerspiegel.", "Insuline verlaagt hem."), ("Hormonen werken sneller dan zenuwen.", "Zenuwen werken sneller."),
           ("ADH wordt gemaakt in de alvleesklier.", "ADH komt uit de hypofyse."), ("Bij negatieve terugkoppeling wordt een afwijking groter.", "De afwijking wordt kleiner."),
           ("Glucose wordt in de urine uitgescheiden bij gezonde mensen.", "Glucose wordt teruggenomen in het nierbuisje."), ("Thyroxine komt uit de bijnieren.", "Uit de schildklier."),
           ("Bij kou verwijden de bloedvaten in de huid.", "Ze vernauwen, zodat je minder warmte verliest."), ("Glucagon wordt gemaakt in de hypofyse.", "In de alvleesklier.")],
          "homeostase en hormonen", "living-things-and-ecosystems"),
        H("BI", "zenuwstelsel-en-zintuigen", "Zenuwstelsel en zintuigen", "Zenuwstelsel",
          "De bouw van neuronen, de actiepotentiaal, synapsen en neurotransmitters, het centrale en autonome zenuwstelsel, reflexen en de werking van zintuigen.",
          "neuronen, actiepotentialen, synapsen, reflexen en zintuigen",
          "Elektrisch in de neuron, chemisch in de synaps", "In de synaps geeft een neurotransmitter het signaal door aan de volgende cel.",
          ["Een neuron heeft dendrieten, een cellichaam en een axon. Een impuls is een actiepotentiaal: de membraanpotentiaal wordt kort positief.",
           "In een synaps geeft het axoneinde een neurotransmitter af. Die bindt aan receptoren van de volgende cel.",
           "Bij een reflex gaat de impuls via de reflexboog door het ruggenmerg, zonder tussenkomst van de hersenen. Daardoor is hij snel."],
          [("Hand weg van hete pan", ["Reflexboog via het ruggenmerg."], "een reflex"), ("Wat doet een myelineschede?", ["Isoleert het axon."], "de impuls gaat sneller")],
          [("Een impuls springt als elektriciteit over de synaps", "Een neurotransmitter brengt het signaal over"), ("Bij een reflex beslissen eerst de hersenen", "Het ruggenmerg regelt de reflex")],
          [("Wat is het verschil tussen het orthosympathisch en parasympathisch zenuwstelsel?", "Het orthosympathisch zenuwstelsel maakt het lichaam actief (vechten of vluchten), het parasympathisch zorgt voor rust en vertering."),
           ("Waarom zie je in het donker geen kleuren?", "Staafjes werken bij weinig licht maar zien geen kleur. Kegeltjes zien kleur maar hebben meer licht nodig.")],
          [("Delen van het neuron",
            [("dendriet", "ontvangt impulsen"), ("axon", "geleidt de impuls van het cellichaam af"), ("myelineschede", "isoleert het axon en versnelt de impuls"), ("synaps", "de overgang naar de volgende cel"),
             ("cellichaam", "bevat de kern"), ("receptor", "bindt de neurotransmitter")], "Wat is de functie van ‘{k}’?", "Welk deel: ‘{v}’?"),
           ("Zintuigen",
            [("staafjes", "zien bij weinig licht, zonder kleur"), ("kegeltjes", "zien kleur bij veel licht"), ("lens", "breekt het licht op het netvlies"), ("slakkenhuis", "zet trillingen om in impulsen"),
             ("evenwichtsorgaan", "registreert de stand van het hoofd"), ("trommelvlies", "gaat trillen door geluid"), ("pupil", "laat licht het oog in")], "Wat doet ‘{k}’?", "Welk deel van een zintuig ‘{v}’?"),
           ("Zenuwstelsel",
            [("hersenen", "verwerken informatie en sturen bewuste bewegingen"), ("ruggenmerg", "regelt reflexen en geleidt impulsen"), ("orthosympathisch zenuwstelsel", "maakt het lichaam klaar voor actie"),
             ("parasympathisch zenuwstelsel", "zorgt voor rust en vertering"), ("sensorisch neuron", "geleidt impulsen van een zintuig"), ("motorisch neuron", "geleidt impulsen naar een spier"),
             ("schakelneuron", "verbindt neuronen in het ruggenmerg")], "Wat doet het ‘{k}’?", "Wat ‘{v}’?")],
          ["Een synaps gebruikt neurotransmitters.", "Een reflex loopt via het ruggenmerg.", "Myeline versnelt de impuls.", "Kegeltjes zien kleur.",
           "Het slakkenhuis zet trillingen om in impulsen.", "Een motorisch neuron gaat naar een spier.", "Bij een actiepotentiaal wordt de binnenkant kort positief.", "Staafjes werken bij weinig licht."],
          [("Een reflex wordt eerst door de hersenen beslist.", "Het ruggenmerg regelt de reflex."), ("Staafjes zien kleur.", "Kegeltjes zien kleur."),
           ("Een impuls springt elektrisch over de synaps.", "Een neurotransmitter brengt het signaal over."), ("Het parasympathisch zenuwstelsel maakt het lichaam klaar voor actie.", "Dat doet het orthosympathisch zenuwstelsel."),
           ("Een sensorisch neuron gaat naar een spier.", "Dat doet een motorisch neuron."), ("De lens zet licht om in impulsen.", "Dat doen staafjes en kegeltjes in het netvlies."),
           ("Myeline vertraagt de impuls.", "Myeline versnelt de impuls."), ("Het trommelvlies ligt in het slakkenhuis.", "Het trommelvlies ligt tussen de gehoorgang en het middenoor.")],
          "het zenuwstelsel", "living-things-and-ecosystems"),
        H("BI", "afweer-en-immuunsysteem", "Afweer en het immuunsysteem", "Immuunsysteem",
          "Aspecifieke en specifieke afweer, B- en T-lymfocyten, antistoffen, het geheugen van het immuunsysteem, vaccinatie, bloedgroepen en antibioticaresistentie.",
          "aspecifieke en specifieke afweer, lymfocyten, antistoffen en vaccinatie",
          "Antistoffen passen op één antigeen", "Na een infectie of vaccinatie blijven geheugencellen over.",
          ["De aspecifieke afweer (huid, slijm, fagocyten) werkt tegen alle ziekteverwekkers. De specifieke afweer richt zich op één antigeen.",
           "B-lymfocyten worden plasmacellen die antistoffen maken. T-helpercellen activeren, T-killercellen doden geïnfecteerde cellen.",
           "Na een eerste infectie blijven geheugencellen over. Bij een tweede infectie reageert het lichaam sneller en sterker. Vaccinatie gebruikt dit."],
          [("Vaccin tegen mazelen", ["Verzwakt virus of antigeen.", "Geheugencellen."], "actieve immunisatie"), ("Antiserum tegen slangengif", ["Kant-en-klare antistoffen."], "passieve immunisatie")],
          [("Antibiotica helpen tegen virussen", "Antibiotica werken alleen tegen bacteriën"), ("Een vaccin bevat antistoffen", "Een vaccin bevat antigenen; het lichaam maakt zelf antistoffen")],
          [("Waarom heb je soms twee keer per jaar griep?", "Het griepvirus verandert snel van antigeen. Je geheugencellen herkennen de nieuwe variant niet."),
           ("Hoe ontstaat antibioticaresistentie?", "Bij elk gebruik overleven de bacteriën die toevallig resistent zijn. Zij vermenigvuldigen zich verder.")],
          [("Cellen en stoffen",
            [("fagocyt", "eet ziekteverwekkers op"), ("B-lymfocyt", "wordt een plasmacel die antistoffen maakt"), ("T-helpercel", "activeert andere afweercellen"), ("T-killercel", "doodt geïnfecteerde lichaamscellen"),
             ("geheugencel", "herkent een antigeen bij een tweede infectie"), ("antistof", "bindt aan één bepaald antigeen"), ("antigeen", "een molecuul dat de afweer herkent")],
            "Wat doet een ‘{k}’?", "Wie of wat ‘{v}’?"),
           ("Aspecifiek of specifiek?", {"aspecifieke afweer": ["huid", "slijm in de luchtwegen", "maagzuur", "fagocyten", "koorts", "ontstekingsreactie"],
                                          "specifieke afweer": ["antistoffen", "B-lymfocyten", "T-killercellen", "geheugencellen", "plasmacellen", "T-helpercellen"]}),
           ("Immunisatie",
            [("vaccinatie", "actieve kunstmatige immunisatie"), ("doorgemaakte infectie", "actieve natuurlijke immunisatie"), ("antiserum", "passieve kunstmatige immunisatie"),
             ("antistoffen via moedermelk", "passieve natuurlijke immunisatie"), ("allergie", "een te sterke afweer tegen een onschuldige stof"), ("auto-immuunziekte", "de afweer valt eigen cellen aan")],
            "Wat is ‘{k}’?", "Wat past bij ‘{v}’?")],
          ["Antistoffen worden gemaakt door plasmacellen.", "Een vaccin bevat antigenen.", "Antibiotica werken tegen bacteriën.", "Geheugencellen zorgen voor een snellere tweede reactie.",
           "De huid hoort bij de aspecifieke afweer.", "T-killercellen doden geïnfecteerde cellen.", "Een antiserum geeft passieve immuniteit.", "Een antistof bindt aan één antigeen."],
          [("Antibiotica werken tegen virussen.", "Alleen tegen bacteriën."), ("Een vaccin bevat antistoffen.", "Een vaccin bevat antigenen."),
           ("Fagocyten maken antistoffen.", "Plasmacellen maken antistoffen."), ("Passieve immuniteit houdt levenslang.", "Passieve immuniteit is tijdelijk."),
           ("Een antistof past op alle antigenen.", "Een antistof past op één antigeen."), ("Maagzuur hoort bij de specifieke afweer.", "Maagzuur hoort bij de aspecifieke afweer."),
           ("Bij een tweede infectie reageert het lichaam trager.", "Het reageert sneller en sterker."), ("T-helpercellen maken antistoffen.", "Ze activeren andere afweercellen.")],
          "het immuunsysteem", "living-things-and-ecosystems"),
    ]


# ============================================================ NATUURKUNDE
def NAT():
    return [
        H("NK", "beweging-en-krachten", "Beweging en krachten", "Beweging en krachten",
          "Eenparige en eenparig versnelde bewegingen beschrijven met (s,t)- en (v,t)-diagrammen, en de wetten van Newton toepassen met resulterende kracht, wrijving en zwaartekracht.",
          "snelheid, versnelling, (v,t)-diagrammen en de wetten van Newton",
          "F = m · a", "Is de resulterende kracht 0, dan blijft de snelheid gelijk (eerste wet van Newton).",
          ["Gemiddelde snelheid v = s : t. Versnelling a = Δv : Δt. In een (v,t)-diagram is de oppervlakte onder de grafiek de afgelegde afstand.",
           "Eerste wet: zonder resulterende kracht blijft een voorwerp in rust of beweegt het eenparig. Tweede wet: F = m · a.",
           "Derde wet: als A een kracht op B uitoefent, oefent B een even grote, tegengestelde kracht op A uit."],
          [("Van 0 naar 20 m/s in 5 s", ["a = 20 : 5."], "4 m/s²"), ("1200 kg, a = 2 m/s²", ["F = 1200 · 2."], "2400 N")],
          [("Zonder kracht stopt een voorwerp", "Zonder resulterende kracht blijft de snelheid gelijk"), ("Massa en gewicht zijn hetzelfde", "Massa in kg, gewicht (zwaartekracht) in N")],
          [("Wat zie je in een (s,t)-diagram?", "De helling is de snelheid. Een rechte lijn betekent een eenparige beweging."),
           ("Waarom val je naar voren als de bus remt?", "Door je traagheid wil je met dezelfde snelheid doorgaan (eerste wet van Newton).")],
          [("Grootheden en eenheden",
            [("snelheid", "m/s"), ("versnelling", "m/s²"), ("kracht", "N"), ("massa", "kg"), ("afstand", "m"), ("tijd", "s"), ("impuls", "kg m/s")], "Wat is de eenheid van ‘{k}’?", "Welke grootheid heeft de eenheid ‘{v}’?"),
           ("Wetten en formules",
            [("eerste wet van Newton", "zonder resulterende kracht verandert de snelheid niet"), ("tweede wet van Newton", "F = m · a"), ("derde wet van Newton", "actie is min reactie"),
             ("gemiddelde snelheid", "v = s : t"), ("versnelling", "a = Δv : Δt"), ("zwaartekracht", "Fz = m · g"), ("eenparig versneld vanuit stilstand", "s = ½ · a · t²")],
            "Wat zegt of geeft ‘{k}’?", "Wat past bij ‘{v}’?"),
           ("Diagrammen",
            [("rechte lijn in een (s,t)-diagram", "constante snelheid"), ("horizontale lijn in een (s,t)-diagram", "het voorwerp staat stil"), ("horizontale lijn in een (v,t)-diagram", "constante snelheid"),
             ("stijgende rechte lijn in een (v,t)-diagram", "constante versnelling"), ("oppervlakte onder een (v,t)-grafiek", "de afgelegde afstand"), ("helling van een (v,t)-grafiek", "de versnelling")],
            "Wat betekent een ‘{k}’?", "Wat zie je bij ‘{v}’?")],
          ["F = m · a.", "Zonder resulterende kracht blijft de snelheid gelijk.", "De oppervlakte onder een (v,t)-grafiek is de afstand.", "Kracht meet je in newton.",
           "Actie is min reactie.", "De helling van een (s,t)-grafiek is de snelheid.", "Fz = m · g.", "Versnelling meet je in m/s²."],
          [("Zonder kracht komt een voorwerp altijd tot stilstand.", "Zonder resulterende kracht blijft de snelheid gelijk."), ("Massa meet je in newton.", "Massa meet je in kg."),
           ("De helling van een (v,t)-grafiek is de afstand.", "Dat is de versnelling; de oppervlakte is de afstand."), ("Actie en reactie werken op hetzelfde voorwerp.", "Ze werken op verschillende voorwerpen."),
           ("Een horizontale lijn in een (v,t)-diagram betekent stilstand.", "Dat betekent een constante snelheid."), ("F = m : a.", "F = m · a."),
           ("Versnelling meet je in m/s.", "In m/s²."), ("Een zwaarder voorwerp valt in vacuüm sneller.", "In vacuüm vallen alle voorwerpen even snel.")],
          "beweging en krachten", "forces-and-motion", calc=c_beweging, s4="Rekenen aan beweging en kracht"),
        H("NK", "arbeid-en-energie", "Arbeid, energie en vermogen", "Arbeid en energie",
          "Arbeid, kinetische energie, zwaarte-energie en veerenergie berekenen, de wet van behoud van energie toepassen en vermogen en rendement bepalen.",
          "arbeid, kinetische en zwaarte-energie, behoud van energie en vermogen",
          "Energie gaat niet verloren", "Bij een val wordt zwaarte-energie omgezet in kinetische energie.",
          ["Arbeid W = F · s, als de kracht in de richting van de verplaatsing werkt. Arbeid is energie die wordt overgedragen.",
           "Kinetische energie Ek = ½ · m · v². Zwaarte-energie Ez = m · g · h. Totaal blijft de energie behouden; door wrijving ontstaat warmte.",
           "Vermogen P = E : t (of W : t). Rendement = nuttige energie : totale energie × 100%."],
          [("2 kg, 10 m/s", ["½ · 2 · 10²."], "Ek = 100 J"), ("5 kg vanaf 10 m", ["Ez = 5 · 9,81 · 10."], "≈ 491 J, onderaan dezelfde Ek")],
          [("Ek = m · v²", "Ek = ½ · m · v²"), ("Arbeid bij een kracht loodrecht op de beweging", "Dan is de arbeid 0")],
          [("Waarom is een botsing bij 100 km/h zo veel erger dan bij 50 km/h?", "Ek hangt af van v²: twee keer zo snel geeft vier keer zoveel energie."),
           ("Wat betekent een rendement van 30%?", "Dat 30% van de toegevoerde energie nuttig wordt gebruikt en 70% (meestal als warmte) verloren gaat.")],
          [("Formules",
            [("arbeid", "W = F · s"), ("kinetische energie", "Ek = ½ · m · v²"), ("zwaarte-energie", "Ez = m · g · h"), ("vermogen", "P = E : t"), ("rendement", "nuttig : totaal × 100%"),
             ("veerenergie", "Ev = ½ · C · u²")], "Welke formule hoort bij ‘{k}’?", "Welke grootheid bereken je met ‘{v}’?"),
           ("Energieomzettingen",
            [("vallende appel", "zwaarte-energie naar kinetische energie"), ("remmende fiets", "kinetische energie naar warmte"), ("zonnepaneel", "stralingsenergie naar elektrische energie"),
             ("elektromotor", "elektrische energie naar kinetische energie"), ("dynamo", "kinetische energie naar elektrische energie"), ("waterkrachtcentrale", "zwaarte-energie naar elektrische energie"),
             ("katapult", "veerenergie naar kinetische energie")], "Welke omzetting vindt plaats bij een ‘{k}’?", "Waarbij gaat ‘{v}’?"),
           ("Eenheden",
            [("energie", "joule (J)"), ("vermogen", "watt (W)"), ("druk", "pascal (Pa)"), ("kracht", "newton (N)"), ("veerconstante", "N/m"), ("energie op de energierekening", "kilowattuur (kWh)"), ("frequentie", "hertz (Hz)")],
            "Wat is de eenheid van ‘{k}’?", "Welke grootheid meet je in ‘{v}’?")],
          ["Energie gaat nooit verloren.", "Ek = ½ · m · v².", "Bij een kracht loodrecht op de beweging is de arbeid 0.", "Vermogen meet je in watt.",
           "Twee keer zo snel geeft vier keer zoveel kinetische energie.", "Een dynamo zet beweging om in elektrische energie.", "Door wrijving ontstaat warmte.", "Rendement is nooit meer dan 100%."],
          [("Ek = m · v².", "Ek = ½ · m · v²."), ("Vermogen meet je in joule.", "Vermogen meet je in watt."), ("Een elektromotor zet beweging om in elektrische energie.", "Dat doet een dynamo."),
           ("Twee keer zo snel geeft twee keer zoveel kinetische energie.", "Vier keer zoveel, want v² telt."), ("Bij wrijving verdwijnt energie.", "Energie wordt omgezet in warmte."),
           ("Een rendement van 120% is mogelijk.", "Rendement is altijd kleiner dan 100%."), ("Ez = m · h.", "Ez = m · g · h."), ("Arbeid is kracht keer tijd.", "Arbeid is kracht keer afstand.")],
          "arbeid en energie", "energy", calc=c_energie, s4="Rekenen aan energie en vermogen"),
        H("NK", "elektrische-schakelingen", "Elektrische schakelingen", "Elektrische schakelingen",
          "Spanning, stroomsterkte en weerstand in serie- en parallelschakelingen, de wet van Ohm, vervangingsweerstand, elektrisch vermogen en energie, en componenten als LDR, NTC en diode.",
          "serie en parallel, de wet van Ohm, vervangingsweerstand en vermogen",
          "U = I · R", "Serie: weerstanden optellen. Parallel: de vervangingsweerstand wordt kleiner.",
          ["Wet van Ohm: U = I · R. In een serieschakeling is de stroom overal gelijk en verdeelt de spanning zich.",
           "In een parallelschakeling is de spanning over elke tak gelijk en verdeelt de stroom zich.",
           "Vervangingsweerstand: serie Rv = R₁ + R₂, parallel 1/Rv = 1/R₁ + 1/R₂. Vermogen P = U · I."],
          [("10 Ω en 15 Ω in serie", ["10 + 15."], "25 Ω"), ("6 Ω en 3 Ω parallel", ["1/6 + 1/3 = 1/2."], "2 Ω")],
          [("Parallel: Rv = R₁ + R₂", "Parallel wordt Rv kleiner: 1/Rv = 1/R₁ + 1/R₂"), ("De stroom wordt verbruikt in een lampje", "De stroom is voor en na het lampje gelijk; energie wordt omgezet")],
          [("Waarom staan apparaten thuis parallel?", "Zo krijgt elk apparaat 230 V en kun je ze los van elkaar aan- en uitzetten."),
           ("Wat is een NTC?", "Een weerstand die kleiner wordt als de temperatuur stijgt, gebruikt in thermometers.")],
          [("Serie of parallel?", {"serieschakeling": ["de stroom is overal gelijk", "de spanningen tellen op", "Rv = R₁ + R₂", "gaat één lampje kapot, dan gaan alle uit", "de spanning verdeelt zich", "lampjes in een ouderwetse kerstverlichting", "één stroomkring zonder vertakkingen"],
                                    "parallelschakeling": ["de spanning is over elke tak gelijk", "de stromen tellen op", "1/Rv = 1/R₁ + 1/R₂", "elk lampje kan apart branden", "de stroom verdeelt zich", "stopcontacten in huis", "elke tak heeft eigen stroom"]}),
           ("Componenten",
            [("LDR", "weerstand neemt af bij meer licht"), ("NTC", "weerstand neemt af bij hogere temperatuur"), ("PTC", "weerstand neemt toe bij hogere temperatuur"), ("diode", "laat stroom maar in één richting door"),
             ("LED", "geeft licht als er stroom in de doorlaatrichting loopt"), ("smeltveiligheid", "onderbreekt de stroom bij te grote stroomsterkte"), ("aardlekschakelaar", "schakelt uit bij lekstroom")],
            "Wat doet een ‘{k}’?", "Welke component ‘{v}’?"),
           ("Meten en eenheden",
            [("spanning", "volt, met een voltmeter parallel"), ("stroomsterkte", "ampère, met een ampèremeter in serie"), ("weerstand", "ohm"), ("elektrisch vermogen", "watt"),
             ("elektrische energie", "joule of kWh"), ("lading", "coulomb")], "Hoe meet je of in welke eenheid ‘{k}’?", "Welke grootheid: ‘{v}’?")],
          ["U = I · R.", "In serie is de stroom overal gelijk.", "Parallel is de spanning over elke tak gelijk.", "Een voltmeter schakel je parallel.",
           "Een NTC heeft bij hogere temperatuur een kleinere weerstand.", "Een diode laat stroom in één richting door.", "Parallel is Rv kleiner dan elke weerstand.", "P = U · I."],
          [("Een ampèremeter schakel je parallel.", "Een ampèremeter schakel je in serie."), ("In serie is de spanning overal gelijk.", "In serie is de stroom overal gelijk."),
           ("Parallel is Rv = R₁ + R₂.", "Dat geldt voor serie."), ("Een LDR heeft bij veel licht een grote weerstand.", "Bij veel licht is de weerstand klein."),
           ("De stroom wordt in een lampje verbruikt.", "De stroom blijft gelijk; energie wordt omgezet."), ("P = U : I.", "P = U · I."),
           ("Een diode geleidt in beide richtingen.", "Een diode geleidt in één richting."), ("Thuis staan apparaten in serie.", "Thuis staan ze parallel.")],
          "elektrische schakelingen", "energy", calc=c_schakeling, s4="Rekenen aan schakelingen"),
        H("NK", "trillingen-en-golven", "Trillingen en golven", "Trillingen en golven",
          "Trillingen beschrijven met amplitude, trillingstijd en frequentie, lopende en staande golven, golfsnelheid v = f · λ, geluid en het elektromagnetisch spectrum.",
          "trillingstijd, frequentie, golflengte, geluid en het elektromagnetisch spectrum",
          "v = f · λ", "f = 1 : T. Hogere frequentie geeft een hogere toon.",
          ["Een trilling heeft een amplitude (grootste uitwijking) en een trillingstijd T. De frequentie f = 1 : T.",
           "Een golf verplaatst energie, geen materie. Golfsnelheid v = f · λ. Bij een transversale golf trilt het medium loodrecht op de voortplanting, bij een longitudinale golf in dezelfde richting.",
           "Geluid is een longitudinale golf. Licht is een elektromagnetische golf die ook door vacuüm gaat, met snelheid c = 3,00 × 10⁸ m/s."],
          [("T = 0,02 s", ["f = 1 : 0,02."], "50 Hz"), ("f = 680 Hz, v = 340 m/s", ["λ = 340 : 680."], "0,5 m")],
          [("Een grotere amplitude geeft een hogere toon", "Een grotere amplitude geeft een hardere toon; de frequentie bepaalt de toonhoogte"), ("Geluid gaat door vacuüm", "Geluid heeft een medium nodig")],
          [("Wat is een staande golf?", "Een golf die heen en weer kaatst en een vast patroon geeft met knopen en buiken, zoals in een gitaarsnaar."),
           ("Waarom zie je bliksem eerder dan je de donder hoort?", "Licht gaat bijna een miljoen keer sneller dan geluid.")],
          [("Begrippen",
            [("amplitude", "de grootste uitwijking"), ("trillingstijd", "de tijd van één volledige trilling"), ("frequentie", "het aantal trillingen per seconde"), ("golflengte", "de afstand van één volledige golf"),
             ("knoop", "een punt in een staande golf dat stil blijft"), ("buik", "een punt in een staande golf met de grootste uitwijking"), ("resonantie", "meetrillen met de eigenfrequentie")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Het elektromagnetisch spectrum",
            [("radiogolven", "radio en tv"), ("microgolven", "magnetron en wifi"), ("infrarood", "warmtecamera en afstandsbediening"), ("zichtbaar licht", "zien"),
             ("ultraviolet", "zonnebrand en zonnebank"), ("röntgenstraling", "foto’s van botten"), ("gammastraling", "bestraling van tumoren")], "Waarvoor gebruik je ‘{k}’?", "Welke straling gebruik je voor ‘{v}’?"),
           ("Transversaal of longitudinaal?", {"transversale golven": ["licht", "radiogolven", "golf in een gespannen touw", "röntgenstraling", "zijwaartse golf in een slinky", "trilling van een gitaarsnaar"],
                                                "longitudinale golven": ["geluid in lucht", "een drukgolf in een veer", "echo", "ultrageluid bij een echo", "geluid in water", "P-golf bij een aardbeving"]})],
          ["f = 1 : T.", "v = f · λ.", "Geluid is een longitudinale golf.", "Licht gaat ook door vacuüm.", "Een golf verplaatst energie, geen materie.",
           "Een hogere frequentie geeft een hogere toon.", "Gammastraling heeft een kleinere golflengte dan radiogolven.", "In een knoop is er geen uitwijking."],
          [("Geluid gaat door vacuüm.", "Geluid heeft een medium nodig."), ("Een grotere amplitude geeft een hogere toon.", "Een grotere amplitude geeft een hardere toon."),
           ("v = f : λ.", "v = f · λ."), ("Een golf verplaatst materie.", "Een golf verplaatst energie."), ("Licht is een longitudinale golf.", "Licht is transversaal."),
           ("Radiogolven hebben een kleinere golflengte dan röntgenstraling.", "Radiogolven hebben een veel grotere golflengte."), ("f = T · 1.", "f = 1 : T."),
           ("Geluid gaat sneller dan licht.", "Licht gaat veel sneller.")],
          "trillingen en golven", "waves-and-light", calc=c_golf, s4="Rekenen aan trillingen en golven"),
        H("NK", "ioniserende-straling", "Ioniserende straling en radioactiviteit", "Ioniserende straling",
          "De bouw van de atoomkern, isotopen, alfa-, bèta- en gammastraling, vervalvergelijkingen, halveringstijd en activiteit, dosis en bescherming tegen straling.",
          "atoomkernen, alfa, bèta en gamma, halveringstijd, dosis en bescherming",
          "Na elke halveringstijd de helft over", "Bescherm je met afstand, afscherming en korte blootstellingstijd.",
          ["Een atoomkern bestaat uit protonen en neutronen. Isotopen hebben evenveel protonen maar een ander aantal neutronen.",
           "Bij alfaverval komt een heliumkern vrij, bij bètaverval een elektron, bij gammaverval een foton. Alfa heeft het kleinste doordringend vermogen, gamma het grootste.",
           "De halveringstijd is de tijd waarin de helft van de kernen vervalt. De activiteit (Bq) is het aantal vervallen per seconde. De dosis (Gy) is geabsorbeerde energie per kg."],
          [("6400 Bq, t½ = 8 dagen, na 24 dagen", ["24 : 8 = 3 halveringstijden.", "6400 : 8."], "800 Bq"), ("U-238 alfaverval", ["Massagetal −4, atoomnummer −2."], "Th-234")],
          [("Bestraald voedsel wordt zelf radioactief", "Bestraling maakt een voorwerp niet radioactief; besmetting wel"), ("Na twee halveringstijden is alles vervallen", "Er is dan nog een kwart over")],
          [("Wat is het verschil tussen bestraling en besmetting?", "Bij bestraling word je van buitenaf geraakt. Bij besmetting zit er een radioactieve stof op of in je lichaam."),
           ("Waarom gebruikt een ziekenhuis stoffen met een korte halveringstijd?", "Dan is de stof snel uit het lichaam vervallen en is de stralingsbelasting klein.")],
          [("Soorten straling",
            [("alfastraling", "heliumkernen, tegengehouden door papier"), ("bètastraling", "elektronen, tegengehouden door een paar mm aluminium"), ("gammastraling", "fotonen, alleen verzwakt door dik lood of beton"),
             ("röntgenstraling", "elektromagnetisch, gemaakt in een röntgenbuis"), ("neutronenstraling", "neutronen, vrijgekomen bij kernsplijting")], "Wat is ‘{k}’?", "Welke straling: ‘{v}’?"),
           ("Begrippen",
            [("isotoop", "atoom met hetzelfde aantal protonen, ander aantal neutronen"), ("halveringstijd", "tijd waarin de helft van de kernen vervalt"), ("activiteit", "aantal vervallen per seconde"),
             ("dosis", "geabsorbeerde stralingsenergie per kilogram"), ("ioniserend vermogen", "hoe goed straling elektronen uit atomen kan stoten"), ("doordringend vermogen", "hoe ver straling door stof komt"),
             ("besmetting", "een radioactieve stof op of in het lichaam")], "Wat betekent ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Eenheden en toepassingen",
            [("becquerel", "eenheid van activiteit"), ("gray", "eenheid van stralingsdosis"), ("sievert", "eenheid van equivalente dosis"), ("PET-scan", "een tracer die positronen uitzendt"),
             ("C-14-datering", "ouderdom van organisch materiaal bepalen"), ("Geiger-Müllerteller", "meet straling door ionisatie")], "Wat is ‘{k}’?", "Wat past bij ‘{v}’?")],
          ["Alfastraling wordt tegengehouden door papier.", "Isotopen hebben evenveel protonen.", "Na twee halveringstijden is een kwart over.", "Gammastraling heeft het grootste doordringend vermogen.",
           "Bestraling maakt een voorwerp niet radioactief.", "Activiteit meet je in becquerel.", "Bij alfaverval daalt het massagetal met 4.", "Afstand houden beschermt tegen straling."],
          [("Alfastraling gaat door dik lood.", "Alfastraling wordt al door papier tegengehouden."), ("Isotopen hebben evenveel neutronen.", "Isotopen hebben evenveel protonen."),
           ("Na twee halveringstijden is alles vervallen.", "Er is nog een kwart over."), ("Bestraald voedsel wordt radioactief.", "Bestraling maakt het niet radioactief."),
           ("Dosis meet je in becquerel.", "Dosis meet je in gray."), ("Bij bètaverval komt een heliumkern vrij.", "Bij bètaverval komt een elektron vrij."),
           ("Gammastraling wordt tegengehouden door papier.", "Gammastraling wordt pas door dik lood of beton verzwakt."), ("Een halveringstijd hangt af van de temperatuur.", "De halveringstijd ligt vast per isotoop.")],
          "ioniserende straling", "energy", calc=c_straling, s4="Rekenen aan verval en dosis"),
        H("NK", "cirkelbeweging-en-gravitatie", "Cirkelbeweging en gravitatie", "Cirkelbeweging en gravitatie",
          "Eenparige cirkelbeweging met baansnelheid en middelpuntzoekende kracht, de gravitatiewet van Newton en de beweging van satellieten en planeten.",
          "baansnelheid, middelpuntzoekende kracht, de gravitatiewet en satellieten",
          "Fmpz = m · v² : r", "Bij een satelliet levert de gravitatiekracht de middelpuntzoekende kracht.",
          ["Bij een eenparige cirkelbeweging is de baansnelheid v = 2πr : T. De richting verandert steeds, dus er is een middelpuntzoekende kracht Fmpz = m · v² : r.",
           "De gravitatiewet: Fg = G · m · M : r². Twee keer zo ver weg geeft een vier keer zo kleine kracht.",
           "Bij een satelliet in een cirkelbaan is de gravitatiekracht de middelpuntzoekende kracht. Een geostationaire satelliet heeft een omlooptijd van 24 uur."],
          [("r = 2 m, T = 4 s", ["v = 2π · 2 : 4."], "≈ 3,14 m/s"), ("Afstand verdubbelt", ["Fg ∼ 1/r²."], "kracht wordt 4 keer zo klein")],
          [("De middelpuntzoekende kracht is een extra kracht", "Het is de resulterende kracht, geleverd door bijvoorbeeld spankracht of gravitatie"), ("In een satelliet is er geen zwaartekracht", "Er is wel gravitatie; alles valt even snel, daardoor voel je je gewichtloos")],
          [("Waarom vliegt een kogel uit de bocht?", "Zonder middelpuntzoekende kracht gaat een voorwerp rechtdoor, langs de raaklijn."),
           ("Waarom gaan lage satellieten sneller rond?", "Dichter bij de aarde is de gravitatiekracht groter, dus is een grotere snelheid nodig voor de cirkelbaan.")],
          [("Wie levert de middelpuntzoekende kracht?",
            [("maan om de aarde", "gravitatiekracht"), ("kogel aan een touw", "spankracht"), ("auto in een bocht", "wrijvingskracht van de banden"), ("elektron om een kern", "elektrische kracht"),
             ("wasgoed in een draaiende centrifuge", "normaalkracht van de trommelwand"), ("geladen deeltje in een magneetveld", "lorentzkracht"), ("trein in een bocht", "kracht van de rails op de wielflens")],
            "Wat levert de middelpuntzoekende kracht bij ‘{k}’?", "Bij welke beweging levert ‘{v}’ de middelpuntzoekende kracht?"),
           ("Formules",
            [("baansnelheid", "v = 2πr : T"), ("middelpuntzoekende kracht", "Fmpz = m · v² : r"), ("gravitatiekracht", "Fg = G · m · M : r²"), ("frequentie", "f = 1 : T"),
             ("zwaartekracht aan het oppervlak", "Fz = m · g"), ("gravitatieversnelling", "g = G · M : r²")], "Welke formule hoort bij ‘{k}’?", "Welke grootheid: ‘{v}’?"),
           ("Begrippen",
            [("omlooptijd", "de tijd voor één rondje"), ("geostationaire baan", "een baan van 24 uur boven de evenaar"), ("gravitatieconstante", "G = 6,67 × 10⁻¹¹ N m² kg⁻²"),
             ("ontsnappingssnelheid", "de snelheid om aan de gravitatie te ontsnappen"), ("baanstraal", "de afstand tot het middelpunt van de baan"), ("gewichtloosheid", "je voelt geen gewicht, alles valt even snel")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?")],
          ["Bij een cirkelbeweging is er een middelpuntzoekende kracht.", "v = 2πr : T.", "Twee keer zo ver geeft een vier keer kleinere gravitatiekracht.", "Gravitatie houdt de maan in zijn baan.",
           "Een geostationaire satelliet draait in 24 uur rond.", "Zonder middelpuntzoekende kracht gaat een voorwerp rechtdoor.", "Lagere satellieten bewegen sneller.", "Fmpz = m · v² : r."],
          [("In een satelliet is er geen gravitatie.", "Er is wel gravitatie; je valt mee."), ("Twee keer zo ver geeft een twee keer kleinere gravitatiekracht.", "Vier keer kleiner."),
           ("Bij een eenparige cirkelbeweging is de resulterende kracht 0.", "Er is een middelpuntzoekende kracht."), ("De middelpuntzoekende kracht wijst naar buiten.", "Hij wijst naar het middelpunt."),
           ("Hogere satellieten bewegen sneller.", "Lagere satellieten bewegen sneller."), ("v = πr : T.", "v = 2πr : T."),
           ("Een geostationaire satelliet draait in 12 uur rond.", "In 24 uur."), ("Fmpz = m · v : r.", "Fmpz = m · v² : r.")],
          "cirkelbeweging en gravitatie", "forces-and-motion", calc=c_cirkel, s4="Rekenen aan cirkelbanen"),
        H("NK", "gassen-en-warmte", "Gassen en warmte", "Gassen en warmte",
          "Het deeltjesmodel, temperatuur in kelvin, soortelijke warmte, warmtetransport (geleiding, stroming, straling) en de gaswetten voor druk, volume en temperatuur.",
          "soortelijke warmte, warmtetransport, druk, volume en temperatuur van gassen",
          "Q = c · m · ΔT", "Voor een gas is p · V : T constant.",
          ["Temperatuur is een maat voor de gemiddelde bewegingsenergie van de deeltjes. T(K) = t(°C) + 273.",
           "Warmte Q = c · m · ΔT, met c de soortelijke warmte. Warmte gaat via geleiding, stroming of straling.",
           "Voor een vaste hoeveelheid gas geldt p · V : T is constant. Bij constante temperatuur: p · V constant (wet van Boyle)."],
          [("1 kg water 20 °C opwarmen", ["4180 · 1 · 20."], "83.600 J"), ("Volume halveert, T constant", ["p · V constant."], "druk verdubbelt")],
          [("Bij de gaswet rekenen in °C", "Reken altijd in kelvin"), ("Warmte en temperatuur zijn hetzelfde", "Warmte is energie (J), temperatuur meet je in °C of K")],
          [("Waarom voelt metaal kouder aan dan hout?", "Metaal geleidt warmte goed en voert de warmte van je hand snel af."),
           ("Waarom zet een fietsband uit in de zon?", "Bij een hogere temperatuur bewegen de deeltjes sneller en wordt de druk groter.")],
          [("Warmtetransport",
            [("geleiding", "warmte gaat door een stof zonder dat de stof beweegt"), ("stroming", "warmte gaat mee met bewegend gas of vloeistof"), ("straling", "warmte gaat als infrarood, ook door vacuüm"),
             ("isolatie", "beperkt het warmtetransport"), ("dubbel glas", "de luchtlaag geleidt slecht"), ("radiator", "verwarmt de lucht, die gaat stromen")], "Wat is of doet ‘{k}’?", "Wat past bij ‘{v}’?"),
           ("Gaswetten en begrippen",
            [("wet van Boyle", "p · V constant bij constante temperatuur"), ("absolute nulpunt", "0 K, de laagste temperatuur"), ("soortelijke warmte", "energie om 1 kg 1 K warmer te maken"),
             ("druk", "kracht per oppervlakte"), ("kelvin", "temperatuurschaal die bij het absolute nulpunt begint"), ("warmtecapaciteit", "energie om een voorwerp 1 K warmer te maken")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Goede of slechte geleider?", {"goede warmtegeleiders": ["koper", "aluminium", "ijzer", "zilver", "goud", "staal"],
                                            "slechte warmtegeleiders": ["lucht", "piepschuim", "wol", "hout", "kunststof", "glaswol"]})],
          ["Q = c · m · ΔT.", "0 °C is 273 K.", "Straling gaat ook door vacuüm.", "Bij constante temperatuur is p · V constant.", "Metaal geleidt warmte goed.",
           "Bij de gaswet reken je in kelvin.", "Lucht is een slechte warmtegeleider.", "Temperatuur hangt samen met de snelheid van de deeltjes."],
          [("0 °C is 0 K.", "0 °C is 273 K."), ("Geleiding gaat ook door vacuüm.", "Alleen straling gaat door vacuüm."), ("Bij de gaswet reken je in °C.", "Reken in kelvin."),
           ("Bij constante temperatuur is p : V constant.", "p · V is constant."), ("Lucht is een goede warmtegeleider.", "Lucht is een slechte geleider."),
           ("Warmte en temperatuur zijn hetzelfde.", "Warmte is energie, temperatuur een maat voor de deeltjesbeweging."), ("Q = c · ΔT.", "Q = c · m · ΔT."),
           ("Bij afkoelen bewegen de deeltjes sneller.", "Ze bewegen langzamer.")],
          "gassen en warmte", "energy", calc=c_warmte, s4="Rekenen aan warmte en gassen"),
    ]


# ============================================================ SCHEIKUNDE
def SCH():
    return [
        H("SK", "atoombouw-en-periodiek-systeem", "Atoombouw en het periodiek systeem", "Atoombouw",
          "De bouw van atomen (protonen, neutronen, elektronen), atoomnummer en massagetal, isotopen, de elektronenverdeling en de opbouw van het periodiek systeem in groepen en perioden.",
          "protonen, neutronen, elektronen, isotopen en het periodiek systeem",
          "Atoomnummer = aantal protonen", "Elementen in dezelfde groep hebben evenveel valentie-elektronen.",
          ["Een atoom heeft een kern met protonen (+) en neutronen (0), en daaromheen elektronen (−). Het atoomnummer is het aantal protonen.",
           "Het massagetal is protonen + neutronen. Isotopen van een element hebben evenveel protonen maar een ander aantal neutronen.",
           "In het periodiek systeem staan elementen op atoomnummer. Een groep (kolom) heeft dezelfde chemische eigenschappen, een periode (rij) hetzelfde aantal schillen."],
          [("²³Na (atoomnummer 11)", ["Protonen 11.", "Neutronen 23 − 11."], "11 p, 12 n, 11 e"), ("Cl⁻", ["17 protonen.", "Eén elektron extra."], "18 elektronen")],
          [("Massagetal = aantal neutronen", "Massagetal = protonen + neutronen"), ("Een ion heeft een ander aantal protonen", "Een ion heeft een ander aantal elektronen")],
          [("Waarom reageren edelgassen bijna niet?", "Hun buitenste schil is vol. Ze hoeven geen elektronen op te nemen of af te staan."),
           ("Wat zijn metalen en niet-metalen in het periodiek systeem?", "Metalen staan links en in het midden, niet-metalen rechts boven. Daartussen liggen de metalloïden.")],
          [("Deeltjes in het atoom",
            [("proton", "positief deeltje in de kern"), ("neutron", "ongeladen deeltje in de kern"), ("elektron", "negatief deeltje rond de kern"), ("atoomnummer", "het aantal protonen"),
             ("massagetal", "het aantal protonen plus neutronen"), ("isotoop", "atoom met een ander aantal neutronen"), ("ion", "geladen deeltje door winst of verlies van elektronen")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Groepen van het periodiek systeem",
            [("alkalimetalen", "groep 1, reageren heftig met water"), ("aardalkalimetalen", "groep 2"), ("halogenen", "groep 17, vormen ionen met lading 1−"), ("edelgassen", "groep 18, reageren bijna niet"),
             ("overgangsmetalen", "groepen 3 tot en met 12"), ("lanthaniden", "de eerste rij onder het periodiek systeem")], "Wat weet je van de ‘{k}’?", "Welke groep: ‘{v}’?"),
           ("Element en groep", {"alkalimetalen": ["natrium", "kalium", "lithium", "rubidium", "cesium"], "halogenen": ["chloor", "fluor", "broom", "jood"],
                                  "edelgassen": ["helium", "neon", "argon", "krypton", "xenon"], "aardalkalimetalen": ["magnesium", "calcium", "beryllium", "barium"]})],
          ["Het atoomnummer is het aantal protonen.", "Isotopen verschillen in het aantal neutronen.", "Edelgassen staan in groep 18.", "Een negatief ion heeft extra elektronen.",
           "Natrium is een alkalimetaal.", "Halogenen vormen ionen met lading 1−.", "Een neutron heeft geen lading.", "In een periode staan elementen met hetzelfde aantal schillen."],
          [("Het massagetal is het aantal neutronen.", "Het massagetal is protonen plus neutronen."), ("Isotopen hebben een ander aantal protonen.", "Ze hebben evenveel protonen."),
           ("Een ion heeft een ander aantal protonen.", "Een ion heeft een ander aantal elektronen."), ("Chloor is een edelgas.", "Chloor is een halogeen."),
           ("Elektronen zitten in de kern.", "Elektronen bewegen rond de kern."), ("Edelgassen reageren heftig.", "Edelgassen reageren bijna niet."),
           ("Een proton is negatief.", "Een proton is positief."), ("Magnesium is een alkalimetaal.", "Magnesium is een aardalkalimetaal.")],
          "atoombouw", "matter"),
        H("SK", "bindingen-en-stofeigenschappen", "Bindingen en stofeigenschappen", "Bindingen",
          "Atoombinding, ionbinding en metaalbinding, polaire en apolaire moleculen, waterstofbruggen en vanderwaalsbinding, en hoe bindingen het kookpunt en de oplosbaarheid bepalen.",
          "atoom-, ion- en metaalbinding, polariteit, waterstofbruggen en oplosbaarheid",
          "Soort zoekt soort", "Polaire stoffen lossen op in water, apolaire in apolaire oplosmiddelen.",
          ["Bij een atoombinding delen niet-metaalatomen elektronenparen. Bij een ionbinding trekken positieve en negatieve ionen elkaar aan. Metalen hebben een metaalbinding met vrije elektronen.",
           "Tussen moleculen werken vanderwaalskrachten. Moleculen met OH- of NH-groepen vormen ook waterstofbruggen, die sterker zijn.",
           "Hoe sterker de krachten tussen de deeltjes, hoe hoger het kookpunt. Polaire stoffen mengen met water (hydrofiel), apolaire niet (hydrofoob)."],
          [("Waarom kookt water hoger dan methaan?", ["Water vormt waterstofbruggen."], "sterkere krachten tussen de moleculen"), ("Lost olie op in water?", ["Olie is apolair."], "nee, olie is hydrofoob")],
          [("Bij koken breken de atoombindingen", "Bij koken breken de krachten tussen de moleculen"), ("Zout geleidt als vaste stof", "Zout geleidt alleen gesmolten of opgelost, als de ionen kunnen bewegen")],
          [("Waarom geleiden metalen stroom?", "In een metaalrooster bewegen vrije elektronen, die lading kunnen transporteren."),
           ("Waarom heeft zeep een kop en een staart?", "De kop is hydrofiel en de staart hydrofoob. Zo kan zeep vet aan water binden.")],
          [("Soorten binding",
            [("atoombinding", "gedeeld elektronenpaar tussen niet-metalen"), ("ionbinding", "aantrekking tussen positieve en negatieve ionen"), ("metaalbinding", "positieve atoomresten met vrije elektronen"),
             ("waterstofbrug", "binding tussen een H van OH of NH en een O of N"), ("vanderwaalsbinding", "zwakke aantrekking tussen alle moleculen"), ("polaire atoombinding", "elektronenpaar dat dichter bij één atoom zit")],
            "Wat is een ‘{k}’?", "Welke binding: ‘{v}’?"),
           ("Stof en bindingstype", {"zouten (ionbinding)": ["natriumchloride", "calciumcarbonaat", "kaliumnitraat", "magnesiumoxide", "kopersulfaat"],
                                      "moleculaire stoffen": ["water", "suiker", "ethanol", "methaan", "koolstofdioxide"],
                                      "metalen": ["ijzer", "koper", "aluminium", "zink", "goud"]}),
           ("Hydrofiel of hydrofoob?", {"hydrofiele stoffen": ["ethanol", "suiker", "azijnzuur", "glycerol", "ammoniak", "methanol"],
                                         "hydrofobe stoffen": ["olie", "hexaan", "benzine", "kaarsvet", "octaan", "paraffine"]})],
          ["Water vormt waterstofbruggen.", "Zout geleidt opgelost in water.", "Metalen hebben vrije elektronen.", "Olie is hydrofoob.", "Bij koken breken de krachten tussen moleculen.",
           "Ethanol mengt met water.", "Een ionbinding zit tussen positieve en negatieve ionen.", "Sterkere krachten tussen deeltjes geven een hoger kookpunt."],
          [("Vast zout geleidt stroom.", "Alleen gesmolten of opgelost."), ("Bij koken breken de atoombindingen.", "De krachten tussen de moleculen breken."),
           ("Olie mengt goed met water.", "Olie is hydrofoob."), ("Methaan vormt waterstofbruggen.", "Methaan heeft geen OH- of NH-groep."), ("Een atoombinding zit tussen metalen.", "Een atoombinding zit tussen niet-metalen."),
           ("Water is apolair.", "Water is polair."), ("Vanderwaalskrachten zijn sterker dan atoombindingen.", "Ze zijn veel zwakker."), ("Metalen geleiden geen stroom.", "Metalen geleiden goed.")],
          "bindingen", "matter"),
        H("SK", "rekenen-met-de-mol", "Rekenen met de mol", "Molrekenen",
          "De mol als hoeveelheid stof, molaire massa, rekenen met massa en molverhoudingen in reactievergelijkingen, en concentratie (molariteit) van oplossingen.",
          "molaire massa, mol en massa, molverhoudingen en molariteit",
          "n = m : M", "De coëfficiënten in een reactievergelijking geven de molverhouding.",
          ["Een mol is 6,02 × 10²³ deeltjes (getal van Avogadro). De molaire massa M (g/mol) is de massa van één mol en vind je door de atoommassa’s op te tellen.",
           "Aantal mol n = m : M. Omgekeerd m = n · M.",
           "In een kloppende reactievergelijking geven de coëfficiënten de molverhouding. Molariteit c = n : V in mol/L."],
          [("18 g water (M = 18,0)", ["n = 18 : 18."], "1,00 mol"), ("2 H₂ + O₂ → 2 H₂O, 4 mol H₂", ["H₂ : H₂O = 1 : 1."], "4 mol water")],
          [("Massaverhouding gelijk aan molverhouding", "Reken eerst om naar mol"), ("c = n · V", "c = n : V")],
          [("Waarom rekenen chemici met mol?", "Atomen zijn te klein om te tellen. Met de mol koppel je een aantal deeltjes aan een massa die je kunt wegen."),
           ("Wat is de massa van 1 mol koolstof?", "Ongeveer 12,0 gram.")],
          [("Begrippen",
            [("mol", "6,02 × 10²³ deeltjes"), ("molaire massa", "massa van één mol in g/mol"), ("molariteit", "aantal mol opgeloste stof per liter"), ("getal van Avogadro", "het aantal deeltjes in één mol"),
             ("coëfficiënt", "het getal voor een formule in een reactievergelijking"), ("index", "het kleine getal achter een atoom in een formule"), ("overmaat", "meer van een stof dan nodig voor de reactie")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Molaire massa’s",
            [("H₂O", "18,02 g/mol"), ("CO₂", "44,01 g/mol"), ("NaCl", "58,44 g/mol"), ("CH₄", "16,04 g/mol"), ("NH₃", "17,03 g/mol"), ("O₂", "32,00 g/mol"), ("C₆H₁₂O₆", "180,2 g/mol")],
            "Wat is de molaire massa van ‘{k}’?", "Welke stof heeft een molaire massa van ‘{v}’?"),
           ("Formules",
            [("aantal mol uit massa", "n = m : M"), ("massa uit aantal mol", "m = n · M"), ("molariteit", "c = n : V"), ("aantal mol uit molariteit", "n = c · V"),
             ("aantal deeltjes", "N = n · 6,02 × 10²³"), ("massapercentage", "massa deel : massa totaal × 100%")], "Welke formule gebruik je voor ‘{k}’?", "Waarvoor gebruik je ‘{v}’?")],
          ["Een mol bevat 6,02 × 10²³ deeltjes.", "n = m : M.", "De coëfficiënten geven de molverhouding.", "Molariteit meet je in mol/L.", "De molaire massa van water is ongeveer 18 g/mol.",
           "Bij stoffen in overmaat blijft er na de reactie iets over.", "m = n · M.", "c = n : V."],
          [("n = m · M.", "n = m : M."), ("Massaverhouding is gelijk aan molverhouding.", "Reken eerst om naar mol."), ("Een mol bevat 1000 deeltjes.", "6,02 × 10²³ deeltjes."),
           ("c = n · V.", "c = n : V."), ("De molaire massa van water is 10 g/mol.", "Ongeveer 18 g/mol."), ("De index geeft de molverhouding.", "De coëfficiënt geeft de molverhouding."),
           ("Molariteit meet je in g/L.", "In mol/L."), ("Bij een reactie verdwijnt massa.", "Massa blijft behouden.")],
          "rekenen met de mol", "matter", calc=c_mol, s4="Molrekenen"),
        H("SK", "zuren-en-basen", "Zuren, basen en pH", "Zuren en basen",
          "Zuren en basen als deeltjes die H⁺ afstaan of opnemen, sterke en zwakke zuren en basen, de pH-schaal, pH berekenen, indicatoren en neutralisatie en titratie.",
          "zuren en basen, sterk en zwak, pH berekenen, indicatoren en titratie",
          "Een zuur staat H⁺ af, een base neemt H⁺ op", "pH = −log[H₃O⁺]. Een pH-verschil van 1 is een factor 10.",
          ["Een zuur is een deeltje dat een H⁺ afstaat, een base neemt een H⁺ op. In water ontstaat bij een zuur H₃O⁺.",
           "Een sterk zuur splitst in water volledig, een zwak zuur maar gedeeltelijk (evenwicht). pH = −log[H₃O⁺]; bij 298 K is pH + pOH = 14.",
           "Bij een neutralisatie reageert een zuur met een base. Bij een titratie bepaal je met een indicator hoeveel base nodig is om een zuur te neutraliseren."],
          [("[H₃O⁺] = 0,001 mol/L", ["−log(0,001)."], "pH = 3"), ("pH 3 en pH 5", ["Verschil 2."], "100 keer zo zuur")],
          [("Een pH van 2 is twee keer zo zuur als pH 4", "Het is 10² = 100 keer zo zuur"), ("Een zwak zuur is een verdund zuur", "Zwak betekent gedeeltelijk gesplitst, verdund betekent lage concentratie")],
          [("Wat is een buffer?", "Een oplossing van een zwak zuur en de geconjugeerde base, die de pH bijna constant houdt bij toevoegen van een beetje zuur of base."),
           ("Waarom verandert een indicator van kleur?", "Een indicator is zelf een zwak zuur waarvan het zuur en de base een andere kleur hebben.")],
          [("Sterk of zwak?", {"sterke zuren": ["zoutzuur", "zwavelzuur", "salpeterzuur", "waterstofbromide", "waterstofjodide", "perchloorzuur"],
                                "zwakke zuren": ["azijnzuur", "koolzuur", "citroenzuur", "mierenzuur", "fosforzuur", "melkzuur"]}),
           ("pH en stoffen",
            [("maagzuur", "pH ongeveer 1,5"), ("cola", "pH ongeveer 2,5"), ("koffie", "pH ongeveer 5"), ("zuiver water", "pH 7"), ("bloed", "pH ongeveer 7,4"), ("zeewater", "pH ongeveer 8"),
             ("ontstopper", "pH ongeveer 14")], "Welke pH heeft ‘{k}’ ongeveer?", "Welke stof heeft ‘{v}’?"),
           ("Begrippen",
            [("zuur", "een deeltje dat H⁺ afstaat"), ("base", "een deeltje dat H⁺ opneemt"), ("neutralisatie", "reactie van een zuur met een base"), ("titratie", "bepalen van een concentratie met een maatoplossing"),
             ("indicator", "stof die van kleur verandert bij een bepaalde pH"), ("buffer", "oplossing die de pH constant houdt"), ("equivalentiepunt", "punt waarop zuur en base precies hebben gereageerd")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?")],
          ["pH = −log[H₃O⁺].", "Een zuur staat H⁺ af.", "Bij 298 K is pH + pOH = 14.", "Zoutzuur is een sterk zuur.", "Azijnzuur is een zwak zuur.",
           "Een pH-verschil van 1 is een factor 10.", "Zuiver water heeft bij 298 K pH 7.", "Een buffer houdt de pH bijna constant."],
          [("Een base staat H⁺ af.", "Een base neemt H⁺ op."), ("pH 2 is twee keer zo zuur als pH 4.", "Het is 100 keer zo zuur."), ("Azijnzuur is een sterk zuur.", "Azijnzuur is zwak."),
           ("Een zwak zuur is hetzelfde als een verdund zuur.", "Zwak betekent gedeeltelijk gesplitst."), ("Zuiver water heeft pH 0.", "Zuiver water heeft pH 7."),
           ("pH + pOH = 7.", "pH + pOH = 14 bij 298 K."), ("Een indicator verandert van kleur bij elke pH.", "Bij een bepaald omslagtraject."), ("Bloed is zuur met pH 4.", "Bloed heeft pH ongeveer 7,4.")],
          "zuren en basen", "matter", calc=c_ph, s4="Rekenen aan pH"),
        H("SK", "redoxreacties", "Redoxreacties en elektrochemie", "Redoxreacties",
          "Redoxreacties als overdracht van elektronen, oxidator en reductor, halfreacties opstellen, de redoxreeks, elektrochemische cellen, batterijen en elektrolyse.",
          "oxidator en reductor, halfreacties, elektrochemische cellen en elektrolyse",
          "Reductor staat elektronen af", "Oxidator neemt elektronen op. Samen vormen ze een redoxreactie.",
          ["Bij een redoxreactie gaan elektronen over van een reductor naar een oxidator. De reductor wordt geoxideerd, de oxidator gereduceerd.",
           "Je schrijft twee halfreacties en maakt het aantal elektronen gelijk. De sterkste oxidator reageert met de sterkste reductor (redoxreeks).",
           "In een elektrochemische cel levert een spontane redoxreactie stroom: de min-pool is de reductor. Bij elektrolyse dwing je met stroom een reactie af."],
          [("Zn + Cu²⁺ → Zn²⁺ + Cu", ["Zn staat 2 e⁻ af.", "Cu²⁺ neemt 2 e⁻ op."], "Zn is de reductor"), ("Elektrolyse van water", ["Stroom nodig."], "waterstof en zuurstof ontstaan")],
          [("De oxidator wordt geoxideerd", "De oxidator wordt gereduceerd"), ("Bij de min-pool vindt reductie plaats", "In een batterij is de min-pool de reductor (oxidatie)")],
          [("Hoe werkt een accu?", "Bij ontladen levert een redoxreactie stroom. Bij opladen draai je de reactie om met elektrische energie."),
           ("Waarom roest ijzer?", "IJzer is een reductor en reageert met zuurstof (oxidator) en water tot ijzeroxide.")],
          [("Begrippen",
            [("reductor", "deeltje dat elektronen afstaat"), ("oxidator", "deeltje dat elektronen opneemt"), ("oxidatie", "afstaan van elektronen"), ("reductie", "opnemen van elektronen"),
             ("halfreactie", "vergelijking van alleen de oxidator of de reductor"), ("elektrolyse", "een reactie afdwingen met elektrische stroom"), ("zoutbrug", "verbindt twee halfcellen en sluit de stroomkring")],
            "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Oxidator of reductor?", {"oxidatoren": ["zuurstof", "chloor", "Cu²⁺", "Ag⁺", "permanganaat", "Fe³⁺"],
                                       "reductoren": ["zink", "natrium", "magnesium", "ijzer", "aluminium", "waterstof"]}),
           ("Toepassingen",
            [("batterij", "levert stroom uit een spontane redoxreactie"), ("accu", "kan worden opgeladen"), ("brandstofcel", "maakt stroom uit waterstof en zuurstof"), ("verzinken", "beschermt ijzer tegen roesten"),
             ("aluminiumproductie", "elektrolyse van gesmolten aluminiumoxide"), ("verchromen", "een laagje metaal aanbrengen met elektrolyse")], "Wat doet of is ‘{k}’?", "Waarbij geldt ‘{v}’?")],
          ["Een reductor staat elektronen af.", "Een oxidator neemt elektronen op.", "Zink is een reductor.", "Bij elektrolyse is stroom nodig.", "Zuurstof is een oxidator.",
           "In een batterij levert een redoxreactie stroom.", "Een zoutbrug sluit de stroomkring.", "Verzinken beschermt ijzer tegen roest."],
          [("Een oxidator staat elektronen af.", "Een oxidator neemt elektronen op."), ("Een reductor wordt gereduceerd.", "Een reductor wordt geoxideerd."),
           ("Elektrolyse levert stroom op.", "Elektrolyse kost stroom."), ("Zink is een oxidator.", "Zink is een reductor."), ("Chloor is een reductor.", "Chloor is een oxidator."),
           ("Een batterij kan altijd worden opgeladen.", "Alleen een accu kan worden opgeladen."), ("Bij oxidatie worden elektronen opgenomen.", "Bij oxidatie worden elektronen afgestaan."),
           ("Roesten is geen redoxreactie.", "Roesten is een redoxreactie van ijzer met zuurstof.")],
          "redoxreacties", "matter"),
        H("SK", "reactiesnelheid-en-evenwicht", "Reactiesnelheid en chemisch evenwicht", "Reactiesnelheid en evenwicht",
          "Factoren die de reactiesnelheid bepalen (concentratie, temperatuur, verdelingsgraad, katalysator) volgens het botsende-deeltjesmodel, en dynamisch evenwicht en evenwichtsverschuiving.",
          "botsende deeltjes, factoren voor de reactiesnelheid, katalysatoren en evenwicht",
          "Meer effectieve botsingen, snellere reactie", "Bij een evenwicht zijn de heen- en terugreactie even snel.",
          ["Volgens het botsende-deeltjesmodel reageren deeltjes alleen bij een effectieve botsing, met genoeg energie (activeringsenergie) en in de goede richting.",
           "Hogere concentratie, hogere temperatuur, grotere verdelingsgraad en een katalysator maken een reactie sneller. Een katalysator verlaagt de activeringsenergie.",
           "Bij een dynamisch evenwicht verlopen heen- en terugreactie even snel; de concentraties blijven gelijk. Verander je de omstandigheden, dan verschuift het evenwicht."],
          [("Poeder in plaats van een blokje", ["Groter oppervlak."], "snellere reactie"), ("Extra product toevoegen", ["Evenwicht reageert tegen."], "verschuift naar links")],
          [("Een katalysator wordt verbruikt", "Een katalysator komt onveranderd terug"), ("Bij evenwicht stopt de reactie", "Heen- en terugreactie gaan even snel door")],
          [("Waarom bewaar je voedsel in de koelkast?", "Bij lage temperatuur verlopen de bederfreacties langzamer."),
           ("Wat is de evenwichtsvoorwaarde?", "Een vaste verhouding van concentraties (de evenwichtsconstante K) bij een bepaalde temperatuur.")],
          [("Wat doet de reactie sneller verlopen?",
            [("hogere temperatuur", "deeltjes bewegen sneller en botsen harder"), ("hogere concentratie", "meer botsingen per seconde"), ("grotere verdelingsgraad", "groter contactoppervlak"),
             ("katalysator", "verlaagt de activeringsenergie"), ("hogere druk bij gassen", "deeltjes zitten dichter op elkaar"), ("roeren", "deeltjes komen sneller bij elkaar")], "Waarom gaat de reactie sneller door ‘{k}’?", "Wat zorgt ervoor dat ‘{v}’?"),
           ("Begrippen",
            [("activeringsenergie", "minimale energie die nodig is om te reageren"), ("effectieve botsing", "botsing die tot een reactie leidt"), ("dynamisch evenwicht", "heen- en terugreactie even snel"),
             ("evenwichtsconstante", "vaste verhouding van concentraties bij evenwicht"), ("katalysator", "versnelt een reactie zonder verbruikt te worden"), ("reactiesnelheid", "afname van een concentratie per seconde"),
             ("enzym", "een biologische katalysator")], "Wat is ‘{k}’?", "Welk begrip past bij ‘{v}’?"),
           ("Evenwichtsverschuiving",
            [("beginstof toevoegen", "naar rechts, om de extra beginstof te verbruiken"), ("product toevoegen", "naar links, om het extra product te verbruiken"),
             ("product weghalen", "naar rechts, om nieuw product te maken"), ("beginstof weghalen", "naar links, om nieuwe beginstof te maken"),
             ("katalysator toevoegen", "niet, maar het evenwicht stelt zich sneller in"), ("temperatuur verhogen", "naar de endotherme kant"), ("temperatuur verlagen", "naar de exotherme kant"),
             ("druk verhogen bij gassen", "naar de kant met de minste gasdeeltjes")],
            "Hoe verschuift het evenwicht bij ‘{k}’?", "Bij welke verandering verschuift het evenwicht zo: ‘{v}’?")],
          ["Een katalysator verlaagt de activeringsenergie.", "Een hogere temperatuur maakt een reactie sneller.", "Bij evenwicht gaan heen- en terugreactie even snel.", "Fijn poeder reageert sneller dan een blokje.",
           "Een katalysator wordt niet verbruikt.", "Product toevoegen verschuift het evenwicht naar links.", "Een enzym is een biologische katalysator.", "Een hogere concentratie geeft meer botsingen."],
          [("Een katalysator wordt verbruikt.", "Een katalysator komt onveranderd terug."), ("Bij evenwicht stopt de reactie.", "Beide reacties gaan even snel door."),
           ("Een katalysator verschuift het evenwicht.", "Het evenwicht stelt zich alleen sneller in."), ("Lagere temperatuur maakt een reactie sneller.", "Hogere temperatuur maakt hem sneller."),
           ("Een blokje reageert sneller dan poeder.", "Poeder heeft een groter oppervlak en reageert sneller."), ("Elke botsing leidt tot een reactie.", "Alleen effectieve botsingen."),
           ("Bij evenwicht zijn de concentraties altijd gelijk aan elkaar.", "Ze blijven constant, maar zijn niet gelijk."), ("Een katalysator verhoogt de activeringsenergie.", "Hij verlaagt hem.")],
          "reactiesnelheid en evenwicht", "matter", calc=c_reactie, s4="Rekenen aan reacties"),
        H("SK", "koolstofchemie-en-polymeren", "Koolstofchemie en polymeren", "Koolstofchemie",
          "Koolwaterstoffen (alkanen, alkenen), karakteristieke groepen en naamgeving, isomerie, additie- en condensatiereacties, en polymeren zoals plastics, eiwitten en zetmeel.",
          "alkanen en alkenen, karakteristieke groepen, isomerie en polymeren",
          "De karakteristieke groep bepaalt de stofklasse", "Additiepolymeren uit alkenen, condensatiepolymeren met afsplitsing van water.",
          ["Alkanen hebben alleen enkele bindingen (CₙH₂ₙ₊₂), alkenen een dubbele binding (CₙH₂ₙ). De stamnaam geeft het aantal C-atomen: meth, eth, prop, but, pent.",
           "Karakteristieke groepen: −OH (alcohol), −COOH (carbonzuur), −NH₂ (amine). Isomeren hebben dezelfde molecuulformule maar een andere structuur.",
           "Bij additiepolymerisatie koppelen alkenen aan elkaar. Bij condensatiepolymerisatie koppelen monomeren onder afsplitsing van water, zoals bij eiwitten en polyesters."],
          [("CH₃–CH₂–OH", ["2 C-atomen, OH-groep."], "ethanol"), ("Etheen polymeriseert", ["Additie van de dubbele binding."], "polyetheen")],
          [("Propaan heeft een dubbele binding", "Propaan is een alkaan; propeen heeft een dubbele binding"), ("Isomeren zijn dezelfde stof", "Isomeren zijn verschillende stoffen met dezelfde molecuulformule")],
          [("Wat is het verschil tussen thermoplasten en thermoharders?", "Thermoplasten worden zacht bij verwarmen en zijn te recyclen. Thermoharders hebben crosslinks en verbranden voordat ze smelten."),
           ("Waarom ontkleurt broomwater bij een alkeen?", "Broom wordt geaddeerd aan de dubbele binding. Bij een alkaan gebeurt dat niet.")],
          [("Stamnamen",
            [("meth-", "1 koolstofatoom"), ("eth-", "2 koolstofatomen"), ("prop-", "3 koolstofatomen"), ("but-", "4 koolstofatomen"), ("pent-", "5 koolstofatomen"), ("hex-", "6 koolstofatomen"),
             ("hept-", "7 koolstofatomen"), ("oct-", "8 koolstofatomen")], "Hoeveel koolstofatomen betekent de stamnaam ‘{k}’?", "Welke stamnaam hoort bij ‘{v}’?"),
           ("Karakteristieke groepen",
            [("alcohol", "−OH"), ("carbonzuur", "−COOH"), ("amine", "−NH₂"), ("ester", "−COO−"), ("alkeen", "C=C"), ("halogeenalkaan", "−Cl of −Br"), ("aldehyde", "−CHO")],
            "Welke groep hoort bij een ‘{k}’?", "Welke stofklasse heeft de groep ‘{v}’?"),
           ("Polymeren",
            [("polyetheen", "additiepolymeer van etheen"), ("pvc", "additiepolymeer van chlooretheen"), ("eiwit", "condensatiepolymeer van aminozuren"), ("zetmeel", "condensatiepolymeer van glucose"),
             ("polyester", "condensatiepolymeer van een alcohol en een zuur"), ("nylon", "polyamide uit een diamine en een dizuur"), ("rubber", "polymeer met crosslinks")], "Wat is ‘{k}’?", "Welk polymeer: ‘{v}’?")],
          ["Alkanen hebben alleen enkele bindingen.", "Een alkeen heeft een dubbele binding.", "Ethanol heeft een OH-groep.", "Isomeren hebben dezelfde molecuulformule.",
           "Eiwitten zijn condensatiepolymeren.", "Bij condensatiepolymerisatie wordt water afgesplitst.", "Broomwater ontkleurt bij een alkeen.", "Thermoplasten worden zacht bij verwarmen."],
          [("Alkanen hebben een dubbele binding.", "Alkenen hebben een dubbele binding."), ("Isomeren hebben een andere molecuulformule.", "Dezelfde molecuulformule, andere structuur."),
           ("Een carbonzuur heeft een OH-groep als karakteristieke groep.", "Een carbonzuur heeft een COOH-groep."), ("Polyetheen is een condensatiepolymeer.", "Polyetheen is een additiepolymeer."),
           ("Bij additiepolymerisatie wordt water afgesplitst.", "Dat gebeurt bij condensatiepolymerisatie."), ("Prop- betekent 4 koolstofatomen.", "Prop- betekent 3 koolstofatomen."),
           ("Thermoharders smelten bij verwarmen.", "Thermoharders smelten niet; ze ontleden."), ("Broomwater ontkleurt bij een alkaan.", "Alleen bij een alkeen.")],
          "koolstofchemie", "matter"),
    ]
