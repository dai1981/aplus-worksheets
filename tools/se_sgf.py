# -*- coding: utf-8 -*-
"""Sverige / gymnasiet: Fysik nivå 1b och nivå 2（Gy25, ämnesplanen i fysik, FYSK）。g = 9,82 m/s²"""
import math
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"
G = 9.82


def f_kin(R):
    k = R.choice(["v", "s", "a", "fall", "broms", "medel"])
    if k == "v":
        v0, a, t = R.choice([(0, 2.5, 4), (5, 1.5, 6), (12, 3, 5), (0, 4, 7.5), (20, -2, 6), (15, -3, 4), (8, 0.5, 10)])
        v = v0 + a * t
        return nq("Ett föremål har starthastigheten %s m/s och accelerationen %s m/s². Vilken hastighet har det efter %s s?" % (num(v0), num(a), num(t)), v, [v0 + a, a * t, v0 * t, v + 2 * v0 + 1], "m/s",
                  "v = v₀ + at = %s + %s · %s = %s m/s." % (num(v0), num(a), num(t), num(v)), neg=True)
    if k == "s":
        v0, a, t = R.choice([(0, 2, 5), (4, 1, 6), (10, 2, 3), (0, 3, 8), (6, 0.5, 10), (0, 1.2, 15)])
        s = v0 * t + a * t * t / 2
        return nq("Ett föremål har starthastigheten %s m/s och accelerationen %s m/s². Hur långt kommer det på %s s?" % (num(v0), num(a), num(t)), s, [v0 * t + a * t * t, v0 * t, a * t * t / 2 + v0, (v0 + a * t) * t], "m",
                  "s = v₀t + at²/2 = %s · %s + %s · %s²/2 = %s m." % (num(v0), num(t), num(a), num(t), num(s)))
    if k == "a":
        v0, v1, t = R.choice([(0, 27, 9), (10, 25, 5), (30, 0, 6), (5, 35, 12), (0, 100 / 3.6, 4), (20, 8, 3)])
        a = (v1 - v0) / t
        return nq("Hastigheten ändras från %s m/s till %s m/s på %s s. Vilken är accelerationen?" % (num(v0), num(v1), num(t)), a, [(v1 - v0) * t, v1 / t, (v1 + v0) / t, a * 2], "m/s²",
                  "a = Δv ÷ Δt = (%s − %s) ÷ %s = %s m/s²." % (num(v1), num(v0), num(t), num(a)), neg=True)
    if k == "fall":
        t = R.choice([1, 1.5, 2, 2.5, 3, 4])
        s = G * t * t / 2
        return nq("En sten släpps från vila och faller fritt i %s s. Hur långt faller den? (Försumma luftmotståndet, g = 9,82 m/s².)" % num(t), s, [G * t, G * t * t, s / 2, G * t / 2], "m",
                  "s = gt²/2 = 9,82 · %s²/2 = %s m." % (num(t), num(s)))
    if k == "broms":
        v0, a = R.choice([(20, 5), (25, 6.25), (30, 7.5), (15, 3), (10, 4), (27, 9)])
        s = v0 * v0 / (2 * a)
        return nq("En bil som kör %s m/s bromsar med retardationen %s m/s² till stillastående. Hur lång är bromssträckan?" % (num(v0), num(a)), s, [v0 * v0 / a, v0 / a, v0 * a, v0 / (2 * a)], "m",
                  "v² = v₀² − 2as ger s = v₀² ÷ (2a) = %s ÷ %s = %s m." % (num(v0 * v0), num(2 * a), num(s)))
    s1, t1, s2, t2 = R.choice([(100, 10, 200, 30), (300, 20, 100, 30), (50, 5, 150, 15), (400, 40, 200, 10), (120, 8, 180, 22)])
    v = (s1 + s2) / (t1 + t2)
    return nq("En cyklist åker %d m på %d s och sedan %d m på %d s. Vilken är medelhastigheten för hela sträckan?" % (s1, t1, s2, t2), v, [(s1 / t1 + s2 / t2) / 2, s1 / t1, s2 / t2, (s1 + s2) / t2], "m/s",
              "v = total sträcka ÷ total tid = %d ÷ %d = %s m/s." % (s1 + s2, t1 + t2, num(v)))


def f_force(R):
    k = R.choice(["res", "fr", "imp", "p", "mom", "kraft"])
    if k == "res":
        m, F, f = R.choice([(10, 50, 20), (1200, 3000, 600), (5, 30, 5), (80, 400, 160), (2, 14, 4), (1500, 4500, 1500)])
        a = (F - f) / m
        return nq("En dragkraft på %s N verkar på %s kg. Friktionen är %s N. Vilken blir accelerationen?" % (num(F), num(m), num(f)), a, [F / m, (F + f) / m, f / m, F - f], "m/s²",
                  "a = (F − F_f) ÷ m = (%s − %s) ÷ %s = %s m/s²." % (num(F), num(f), num(m), num(a)))
    if k == "fr":
        mu, m = R.choice([(0.2, 10), (0.3, 20), (0.5, 4), (0.1, 50), (0.4, 15), (0.25, 8)])
        F = mu * m * G
        return nq("En låda på %d kg dras på ett horisontellt golv med friktionstalet %s. Hur stor är friktionskraften?" % (m, num(mu)), F, [mu * m, m * G, mu * G, F * 2], "N",
                  "F_f = μ · mg = %s · %d · 9,82 = %s N." % (num(mu), m, num(F)))
    if k == "imp":
        F, t = R.choice([(500, 0.02), (2000, 0.005), (150, 0.1), (60, 0.5), (8000, 0.01), (300, 0.04)])
        return nq("En kraft på %s N verkar under %s s. Hur stor är impulsen?" % (num(F), num(t)), F * t, [F / t, t / F, F + t, F * t * 10], "Ns",
                  "I = F · Δt = %s · %s = %s Ns." % (num(F), num(t), num(F * t)))
    if k == "p":
        m1, v1, m2 = R.choice([(2, 3, 1), (1000, 10, 1500), (60, 4, 40), (0.5, 8, 1.5), (3, 6, 3), (80, 5, 20)])
        v = m1 * v1 / (m1 + m2)
        return nq("En kropp på %s kg med hastigheten %s m/s kolliderar med en stillastående kropp på %s kg och de fastnar i varandra. Vilken blir den gemensamma hastigheten?" % (num(m1), num(v1), num(m2)), v,
                  [m1 * v1 / m2, v1 / 2, v1, (m1 + m2) * v1 / m1], "m/s", "Rörelsemängden bevaras: %s · %s = %s · v, v = %s m/s." % (num(m1), num(v1), num(m1 + m2), num(v)))
    if k == "mom":
        F, l = R.choice([(50, 0.3), (200, 0.15), (40, 2), (120, 0.25), (15, 0.8), (600, 1.5)])
        return nq("En kraft på %s N verkar vinkelrätt %s m från vridningsaxeln. Vilket är kraftmomentet?" % (num(F), num(l)), F * l, [F / l, l / F, F + l, F * l * 10], "Nm",
                  "M = F · l = %s · %s = %s Nm." % (num(F), num(l), num(F * l)))
    m, v = R.choice([(0.16, 30), (1200, 25), (70, 8), (0.058, 50), (2, 15), (1500, 20)])
    return nq("Vilken rörelsemängd har en kropp med massan %s kg och hastigheten %s m/s?" % (num(m), num(v)), m * v, [m / v, m * v * v / 2, v / m, m + v], "kgm/s",
              "p = mv = %s · %s = %s kgm/s." % (num(m), num(v), num(m * v)))


def f_press(R):
    k = R.choice(["hyd", "ark", "gas", "gasT", "p"])
    if k == "hyd":
        h = R.choice([2, 5, 10, 20, 30, 50, 100])
        p = 1000 * G * h
        return nq("Hur stort är vattentrycket (utöver lufttrycket) på %d m djup? Använd ρ = 1 000 kg/m³ och g = 9,82 m/s²." % h, p, [1000 * h, G * h, p / 1000, p + 101300], "Pa",
                  "p = ρgh = 1 000 · 9,82 · %d = %s Pa." % (h, num(p)))
    if k == "ark":
        V = R.choice([0.001, 0.002, 0.005, 0.01, 0.05, 0.1, 0.02])
        F = 1000 * V * G
        return nq("En sten med volymen %s m³ är helt nedsänkt i vatten (ρ = 1 000 kg/m³). Hur stor är lyftkraften?" % num(V), F, [1000 * V, V * G, F * 10, F / 2], "N",
                  "F = ρ · V · g = 1 000 · %s · 9,82 = %s N." % (num(V), num(F)))
    if k == "gas":
        p1, V1, V2 = R.choice([(100, 2, 1), (200, 3, 6), (150, 4, 2), (100, 10, 4), (300, 1, 3), (120, 5, 2)])
        p2 = p1 * V1 / V2
        return nq("En gas har trycket %d kPa och volymen %d dm³. Volymen ändras till %d dm³ vid konstant temperatur. Vilket blir trycket?" % (p1, V1, V2), p2, [p1 * V2 / V1, p1, p1 * V1 * V2, p1 + V1 - V2], "kPa",
                  "pV = konstant: p₂ = %d · %d ÷ %d = %s kPa." % (p1, V1, V2, num(p2)))
    if k == "gasT":
        V1, t1, t2 = R.choice([(2, 27, 127), (3, 0, 273), (5, 27, -73), (4, 127, 27), (6, 100, 200), (2, -23, 227)])
        T1, T2 = t1 + 273, t2 + 273
        V2 = V1 * T2 / T1
        return nq("En gas har volymen %d dm³ vid %d °C. Den värms eller kyls till %d °C vid konstant tryck. Vilken blir volymen?" % (V1, t1, t2), V2, [V1 * t2 / t1 if t1 else V1 * 2, V1, V1 * T1 / T2, V1 + (t2 - t1) / 100], "dm³",
                  "V/T = konstant (T i kelvin): V₂ = %d · %d ÷ %d = %s dm³." % (V1, T2, T1, num(V2)))
    F, A = R.choice([(700, 0.035), (12000, 0.12), (50, 0.0001), (900, 0.3), (1500, 0.005)])
    return nq("En kraft på %s N verkar på arean %s m². Vilket blir trycket?" % (num(F), num(A)), F / A, [F * A, A / F, F / A / 1000, F - A], "Pa",
              "p = F ÷ A = %s ÷ %s = %s Pa." % (num(F), num(A), num(F / A)))


def f_work(R):
    k = R.choice(["W", "Ep", "Ek", "P", "v", "c"])
    if k == "W":
        F, s = R.choice([(50, 4), (200, 10), (35, 20), (120, 2.5), (600, 30), (15, 80)])
        return nq("En kraft på %s N flyttar en låda %s m i kraftens riktning. Hur stort arbete utförs?" % (num(F), num(s)), F * s, [F / s, s / F, F + s, F * s / 2], "J",
                  "W = F · s = %s · %s = %s J." % (num(F), num(s), num(F * s)))
    if k == "Ep":
        m, h = R.choice([(2, 5), (60, 12), (0.5, 30), (1200, 8), (75, 2.5), (10, 40)])
        return nq("Hur mycket ökar lägesenergin när %s kg lyfts %s m? (g = 9,82 m/s²)" % (num(m), num(h)), m * G * h, [m * h, m * G, m * G * h / 2, m * 10 * h * 10], "J",
                  "E_p = mgh = %s · 9,82 · %s = %s J." % (num(m), num(h), num(m * G * h)))
    if k == "Ek":
        m, v = R.choice([(1200, 15), (0.15, 40), (70, 9), (2, 6), (900, 25), (0.06, 60)])
        return nq("Vilken rörelseenergi har %s kg med farten %s m/s?" % (num(m), num(v)), m * v * v / 2, [m * v, m * v * v, m * v / 2, m * v * v * 2], "J",
                  "E_k = mv²/2 = %s · %s²/2 = %s J." % (num(m), num(v), num(m * v * v / 2)))
    if k == "P":
        W, t = R.choice([(3000, 6), (12000, 60), (500, 2), (90000, 30), (2400, 8), (7200, 120)])
        return nq("Ett arbete på %s J utförs på %s s. Vilken är effekten?" % (num(W), num(t)), W / t, [W * t, t / W, W / t / 60, W - t], "W",
                  "P = W ÷ t = %s ÷ %s = %s W." % (num(W), num(t), num(W / t)))
    if k == "v":
        h = R.choice([1.25, 5, 10, 20, 45, 80, 2])
        v = math.sqrt(2 * G * h)
        return nq("Ett föremål släpps från höjden %s m. Vilken fart har det när det når marken om luftmotståndet försummas?" % num(h), v, [2 * G * h, G * h, math.sqrt(G * h), v * 2], "m/s",
                  "mgh = mv²/2 ger v = √(2gh) = √(2 · 9,82 · %s) = %s m/s." % (num(h), num(v)))
    m, dT, c, nm = R.choice([(2, 60, 4180, "vatten"), (0.5, 80, 4180, "vatten"), (1, 20, 900, "aluminium"), (3, 15, 4180, "vatten"), (0.2, 100, 450, "järn"), (5, 10, 4180, "vatten")])
    E = c * m * dT
    return nq("Hur mycket energi krävs för att värma %s kg %s %d grader? (c = %s J/(kg·K))" % (num(m), nm, dT, num(c)), E, [c * dT, c * m, E / 1000, m * dT], "J",
              "E = cmΔT = %s · %s · %d = %s J." % (num(c), num(m), dT, num(E)))


def f_el(R):
    k = R.choice(["U", "Rs", "Rp", "P", "E", "F", "q"])
    if k == "U":
        Rr, I = R.choice([(47, 0.2), (1000, 0.012), (220, 0.05), (12, 2.5), (5.6, 1.5), (330, 0.03)])
        return nq("Strömmen genom en resistor på %s Ω är %s A. Hur stor är spänningen över den?" % (num(Rr), num(I)), Rr * I, [Rr / I, I / Rr, Rr + I, Rr * I * 1000], "V",
                  "U = RI = %s · %s = %s V." % (num(Rr), num(I), num(Rr * I)))
    if k == "Rs":
        a, b, c = R.choice([(10, 20, 30), (100, 220, 470), (5, 5, 10), (47, 33, 20), (12, 18, 30)])
        return nq("Tre resistorer på %d Ω, %d Ω och %d Ω seriekopplas. Vilken är ersättningsresistansen?" % (a, b, c), a + b + c, [1 / (1 / a + 1 / b + 1 / c), a * b * c, (a + b + c) / 3, a + b], "Ω",
                  "R = R₁ + R₂ + R₃ = %d Ω." % (a + b + c))
    if k == "Rp":
        a, b = R.choice([(6, 3), (10, 15), (20, 30), (12, 4), (100, 100), (60, 30)])
        r = 1 / (1 / a + 1 / b)
        return nq("Två resistorer på %d Ω och %d Ω parallellkopplas. Vilken är ersättningsresistansen?" % (a, b), r, [a + b, (a + b) / 2, a * b, abs(a - b)], "Ω",
                  "1/R = 1/%d + 1/%d ger R = %s Ω." % (a, b, num(r)))
    if k == "P":
        U, Rr = R.choice([(230, 53), (12, 4), (230, 26.5), (9, 18), (24, 6), (230, 115)])
        return nq("En apparat med resistansen %s Ω ansluts till %s V. Vilken effekt utvecklas?" % (num(Rr), num(U)), U * U / Rr, [U / Rr, U * Rr, U * U * Rr, U / Rr * 2], "W",
                  "P = U²/R = %s²/%s = %s W." % (num(U), num(Rr), num(U * U / Rr)))
    if k == "E":
        P, t, pris = R.choice([(2000, 1.5, 1.8), (1500, 4, 2.2), (800, 6, 1.5), (3000, 2, 2), (60, 300, 2)])
        e = P * t / 1000
        return nq("En apparat på %s W används %s h. Elpriset är %s kr/kWh. Vad kostar det?" % (num(P), num(t), num(pris)), e * pris, [P * t * pris, e, e * pris * 100, P * pris / 1000], "kr",
                  "E = %s kW · %s h = %s kWh. Kostnad: %s · %s = %s kr." % (num(P / 1000), num(t), num(e), num(e), num(pris), num(e * pris)))
    if k == "F":
        E, q = R.choice([(500, 2e-6), (1000, 3e-6), (2e4, 1.6e-19), (300, 5e-6), (5000, 4e-9)])
        return nq("En laddning på %s C befinner sig i ett elektriskt fält med fältstyrkan %s N/C. Hur stor är kraften?" % (num(q), num(E)), E * q, [E / q, q / E, E * q * 10, E + q], "N",
                  "F = qE = %s · %s = %s N." % (num(q), num(E), num(E * q)))
    I, t = R.choice([(2, 10), (0.5, 60), (3, 120), (0.1, 3600), (5, 30), (1.5, 40)])
    return nq("En ström på %s A går under %s s. Hur stor laddning passerar?" % (num(I), num(t)), I * t, [I / t, t / I, I + t, I * t / 60], "C",
              "Q = It = %s · %s = %s C." % (num(I), num(t), num(I * t)))


def f_nuc(R):
    k = R.choice(["half", "mc2", "nuk", "akt", "foton"])
    if k == "half":
        m, T, n = R.choice([(40, 5730, 2), (100, 8, 3), (64, 30, 4), (12, 12, 2), (200, 1600, 3), (80, 28, 2)])
        return nq("En isotop har halveringstiden %s år. Hur mycket finns kvar av %d g efter %s år?" % (num(T), m, num(T * n)), m / 2 ** n, [m / (2 * n), m - m / 2 ** n, m / 2, m / 2 ** (n + 1)], "g",
                  "%s år är %d halveringstider: %d · (1/2)^%d = %s g." % (num(T * n), n, m, n, num(m / 2 ** n)))
    if k == "mc2":
        m = R.choice([0.001, 0.002, 1e-6, 0.01, 1e-3 * 0.5, 2e-5])
        E = m * 9e16
        return nq("Hur mycket energi motsvarar massan %s kg enligt E = mc²? (c = 3,00 · 10⁸ m/s)" % num(m), E, [m * 3e8, E / 1000, m * 9e8, E * 10], "J",
                  "E = mc² = %s · (3,00 · 10⁸)² = %s J." % (num(m), num(E)))
    if k == "nuk":
        z, a, nm, typ = R.choice([(92, 238, "uran-238", "alfa"), (88, 226, "radium-226", "alfa"), (6, 14, "kol-14", "beta"), (19, 40, "kalium-40", "beta"), (84, 210, "polonium-210", "alfa"),
                                  (38, 90, "strontium-90", "beta")])
        if typ == "alfa":
            ans = "atomnummer %d och masstal %d" % (z - 2, a - 4)
            w = ["atomnummer %d och masstal %d" % (z + 1, a), "atomnummer %d och masstal %d" % (z - 4, a - 2), "atomnummer %d och masstal %d" % (z - 1, a)]
            e = "Alfasönderfall: atomnumret minskar med 2 och masstalet med 4."
        else:
            ans = "atomnummer %d och masstal %d" % (z + 1, a)
            w = ["atomnummer %d och masstal %d" % (z - 1, a), "atomnummer %d och masstal %d" % (z - 2, a - 4), "atomnummer %d och masstal %d" % (z, a - 1)]
            e = "Betasönderfall (β⁻): en neutron blir en proton, atomnumret ökar med 1 och masstalet är oförändrat."
        return it("%s (atomnummer %d) sönderfaller med %ssönderfall. Vad får dotterkärnan?" % (nm[0].upper() + nm[1:], z, typ), ans, w, e)
    if k == "akt":
        A0, n = R.choice([(8000, 3), (1200, 2), (6400, 4), (500, 1), (3200, 5), (900, 2)])
        return nq("En källa har aktiviteten %s Bq. Vilken aktivitet har den efter %d halveringstider?" % (num(A0), n), A0 / 2 ** n, [A0 / (2 * n), A0 - A0 / 2 ** n, A0 / 2 ** (n + 1), A0 / n], "Bq",
                  "%s · (1/2)^%d = %s Bq." % (num(A0), n, num(A0 / 2 ** n)))
    lam = R.choice([400e-9, 500e-9, 600e-9, 700e-9, 300e-9, 450e-9])
    E = 6.63e-34 * 3e8 / lam
    return nq("Vilken energi har en foton med våglängden %s nm? (h = 6,63 · 10⁻³⁴ Js, c = 3,00 · 10⁸ m/s)" % num(lam * 1e9), E, [6.63e-34 * lam, E * 1e9, 6.63e-34 / lam, E / 3e8], "J",
              "E = hc/λ = 6,63 · 10⁻³⁴ · 3,00 · 10⁸ ÷ %s = %s J." % (num(lam), num(E)))


def f_osc(R):
    k = R.choice(["fjader", "pendel", "f", "cent", "ac", "omega"])
    if k == "fjader":
        m, kk = R.choice([(0.5, 20), (0.2, 50), (1, 40), (2, 200), (0.1, 10), (0.8, 80)])
        T = 2 * math.pi * math.sqrt(m / kk)
        return nq("En vikt på %s kg hänger i en fjäder med fjäderkonstanten %s N/m. Vilken svängningstid får den?" % (num(m), num(kk)), T, [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk, T * 2], "s",
                  "T = 2π√(m/k) = 2π√(%s/%s) = %s s." % (num(m), num(kk), num(T)))
    if k == "pendel":
        l = R.choice([0.25, 0.5, 1, 1.5, 2, 4, 0.1])
        T = 2 * math.pi * math.sqrt(l / G)
        return nq("En pendel är %s m lång. Vilken svängningstid har den? (g = 9,82 m/s²)" % num(l), T, [2 * math.pi * math.sqrt(G / l), math.sqrt(l / G), 2 * math.pi * l / G, T / 2], "s",
                  "T = 2π√(l/g) = 2π√(%s/9,82) = %s s." % (num(l), num(T)))
    if k == "f":
        T = R.choice([0.5, 0.25, 2, 0.02, 0.001, 4, 0.1])
        return nq("Svängningstiden är %s s. Vilken är frekvensen?" % num(T), 1 / T, [T, 2 * math.pi / T, T * 60, 1 / T / 2], "Hz", "f = 1/T = 1/%s = %s Hz." % (num(T), num(1 / T)))
    if k == "cent":
        m, v, r = R.choice([(1200, 15, 50), (0.2, 4, 0.5), (60, 10, 20), (1000, 20, 100), (0.5, 6, 1.2), (80, 12, 30)])
        F = m * v * v / r
        return nq("En kropp med massan %s kg rör sig med farten %s m/s i en cirkel med radien %s m. Hur stor är centripetalkraften?" % (num(m), num(v), num(r)), F, [m * v / r, m * v * v * r, v * v / r, m * r / v], "N",
                  "F = mv²/r = %s · %s²/%s = %s N." % (num(m), num(v), num(r), num(F)))
    if k == "ac":
        v, r = R.choice([(10, 50), (20, 100), (5, 2), (30, 150), (8, 4), (15, 45)])
        return nq("Vilken centripetalacceleration har en kropp som rör sig med %s m/s i en cirkel med radien %s m?" % (num(v), num(r)), v * v / r, [v / r, v * r, v * v * r, v * v / r / 2], "m/s²",
                  "a = v²/r = %s²/%s = %s m/s²." % (num(v), num(r), num(v * v / r)))
    r, T = R.choice([(0.5, 2), (10, 5), (1.2, 0.8), (6.4e6, 86400), (50, 20), (0.3, 0.5)])
    v = 2 * math.pi * r / T
    return nq("En kropp går ett varv runt en cirkel med radien %s m på %s s. Vilken fart har den?" % (num(r), num(T)), v, [math.pi * r / T, r / T, 2 * math.pi * T / r, v * 2], "m/s",
              "v = 2πr/T = 2π · %s/%s = %s m/s." % (num(r), num(T), num(v)))


def f_proj(R):
    k = R.choice(["hor", "tid", "topp", "eU", "Ek", "qE"])
    if k == "hor":
        h, v = R.choice([(5, 10), (20, 15), (1.25, 8), (45, 20), (10, 12), (2, 5)])
        t = math.sqrt(2 * h / G)
        return nq("En boll kastas horisontellt med %s m/s från höjden %s m. Hur långt ifrån kastpunkten landar den horisontellt?" % (num(v), num(h)), v * t, [v * 2 * h / G, v * h / G, t, v * t * 2], "m",
                  "t = √(2h/g) = %s s. Sträckan är v · t = %s · %s = %s m." % (num(t), num(v), num(t), num(v * t)))
    if k == "tid":
        h = R.choice([5, 20, 1.25, 45, 10, 80])
        t = math.sqrt(2 * h / G)
        return nq("Hur lång tid tar det för ett föremål att falla %s m från vila? (g = 9,82 m/s²)" % num(h), t, [2 * h / G, h / G, math.sqrt(h / G), t * 2], "s", "t = √(2h/g) = √(2 · %s/9,82) = %s s." % (num(h), num(t)))
    if k == "topp":
        v0 = R.choice([10, 15, 20, 25, 30, 12])
        hmax = v0 * v0 / (2 * G)
        return nq("En boll kastas rakt upp med %s m/s. Hur högt når den? (Försumma luftmotståndet.)" % num(v0), hmax, [v0 * v0 / G, v0 / G, v0 * G / 2, hmax * 4], "m",
                  "h = v₀²/(2g) = %s/(2 · 9,82) = %s m." % (num(v0 * v0), num(hmax)))
    if k == "eU":
        U = R.choice([100, 500, 1000, 2000, 5000, 250])
        E = 1.602e-19 * U
        return nq("En elektron accelereras från vila genom spänningen %s V. Vilken rörelseenergi får den? (e = 1,602 · 10⁻¹⁹ C)" % num(U), E, [1.602e-19 / U, U / 1.602e-19, E * 1000, 1.602e-19 * U * U], "J",
                  "E = eU = 1,602 · 10⁻¹⁹ · %s = %s J." % (num(U), num(E)))
    if k == "qE":
        U, d = R.choice([(100, 0.02), (500, 0.05), (1000, 0.01), (200, 0.004), (50, 0.025), (3000, 0.06)])
        return nq("Två parallella plattor har spänningen %s V och avståndet %s m. Hur stor är den elektriska fältstyrkan mellan dem?" % (num(U), num(d)), U / d, [U * d, d / U, U / d / 100, U], "V/m",
                  "E = U/d = %s/%s = %s V/m." % (num(U), num(d), num(U / d)))
    v0, ang = R.choice([(20, 30), (20, 60), (15, 45), (25, 30), (10, 60), (30, 45)])
    vx, vy = v0 * math.cos(math.radians(ang)), v0 * math.sin(math.radians(ang))
    return nq("En boll kastas med %s m/s i vinkeln %d° mot horisontalplanet. Hur stor är den lodräta komposanten av starthastigheten?" % (num(v0), ang), vy, [vx, v0, v0 * ang / 90, vy * 2], "m/s",
              "v_y = v₀ · sin %d° = %s · %s = %s m/s." % (ang, num(v0), num(math.sin(math.radians(ang))), num(vy)))


def f_wave(R):
    k = R.choice(["v", "lam", "gitter", "sta", "db", "ljud"])
    if k == "v":
        f, lam = R.choice([(440, 0.78), (50, 6.8), (1000, 0.34), (2, 1.5), (256, 1.33), (5, 0.4)])
        return nq("En våg har frekvensen %s Hz och våglängden %s m. Vilken är våghastigheten?" % (num(f), num(lam)), f * lam, [f / lam, lam / f, f + lam, f * lam * 2], "m/s",
                  "v = fλ = %s · %s = %s m/s." % (num(f), num(lam), num(f * lam)))
    if k == "lam":
        f = R.choice([340, 680, 170, 1360, 85, 3400, 20])
        return nq("Ljud går 340 m/s i luft. Vilken våglängd har en ton med frekvensen %s Hz?" % num(f), 340 / f, [340 * f, f / 340, 340 / f / 2, 340 / f * 2], "m",
                  "λ = v/f = 340/%s = %s m." % (num(f), num(340 / f)))
    if k == "gitter":
        d_mm, lam, kk = R.choice([(1 / 300, 600e-9, 1), (1 / 600, 500e-9, 1), (1 / 500, 633e-9, 1), (1 / 300, 450e-9, 2), (1 / 100, 650e-9, 1), (1 / 600, 400e-9, 2)])
        d = d_mm / 1000
        s = kk * lam / d
        ang = math.degrees(math.asin(s))
        return nq("Ett gitter har %d ritsar per mm och belyses med ljus med våglängden %s nm. Under vilken vinkel syns maximum av ordning %d?" % (round(1 / d_mm), num(lam * 1e9), kk), ang,
                  [math.degrees(math.asin(s / 2)) if kk == 1 else math.degrees(math.asin(s / 2)), s * 100, ang * 2 if ang * 2 < 90 else ang / 3, 90 - ang], "°",
                  "d sin θ = kλ: sin θ = %d · %s ÷ %s = %s, θ = %s°." % (kk, num(lam), num(d), num(s), num(ang)))
    if k == "sta":
        L, n = R.choice([(0.65, 1), (1.2, 2), (0.5, 3), (2, 1), (0.8, 4), (1.5, 3)])
        lam = 2 * L / n
        return nq("En sträng med längden %s m svänger med %d bukar (stående våg, fast i båda ändar). Vilken är våglängden?" % (num(L), n), lam, [L / n, 2 * L * n, L, 4 * L / n], "m",
                  "L = n · λ/2 ger λ = 2L/n = 2 · %s/%d = %s m." % (num(L), n, num(lam)))
    if k == "db":
        a, n = R.choice([(60, 2), (70, 10), (80, 2), (50, 100), (65, 10), (75, 4)])
        L = a + 10 * math.log10(n)
        return nq("En ljudkälla ger %s dB. Hur hög ljudnivå blir det med %d likadana källor? (L = L₁ + 10 lg n)" % (num(a), n), L, [a * n, a + n, a + 10 * n, a * 2 if n == 2 else a + 3], "dB",
                  "L = %s + 10 lg %d = %s dB." % (num(a), n, num(L)))
    t = R.choice([0.5, 1, 1.5, 2, 3, 4])
    return nq("Ett eko hörs %s s efter att du ropat mot en klippvägg. Hur långt bort är väggen? (v = 340 m/s)" % num(t), 340 * t / 2, [340 * t, 340 / t, 170 / t, 340 * t * 2], "m",
              "Ljudet går fram och tillbaka: s = vt/2 = 340 · %s/2 = %s m." % (num(t), num(340 * t / 2)))


def f_ind(R):
    k = R.choice(["BIl", "qvB", "emk", "trafo", "trafoI", "flux"])
    if k == "BIl":
        B, I, l = R.choice([(0.2, 3, 0.5), (0.05, 10, 0.2), (1.5, 2, 0.1), (0.8, 5, 0.25), (0.3, 4, 0.6), (0.01, 20, 1)])
        return nq("En ledare med längden %s m för strömmen %s A vinkelrätt mot ett magnetfält med flödestätheten %s T. Hur stor är kraften?" % (num(l), num(I), num(B)), B * I * l, [B * I, B * l, I * l, B * I / l], "N",
                  "F = BIl = %s · %s · %s = %s N." % (num(B), num(I), num(l), num(B * I * l)))
    if k == "qvB":
        v, B = R.choice([(2e6, 0.1), (5e5, 0.2), (1e7, 0.01), (3e6, 0.05), (8e5, 0.5)])
        F = 1.602e-19 * v * B
        return nq("En elektron rör sig med %s m/s vinkelrätt mot ett magnetfält på %s T. Hur stor är kraften på den? (e = 1,602 · 10⁻¹⁹ C)" % (num(v), num(B)), F, [1.602e-19 * v, 1.602e-19 * B, v * B, F * 1000], "N",
                  "F = qvB = 1,602 · 10⁻¹⁹ · %s · %s = %s N." % (num(v), num(B), num(F)))
    if k == "emk":
        B, l, v = R.choice([(0.5, 0.2, 4), (0.1, 1, 10), (0.05, 2, 20), (1.2, 0.1, 3), (0.3, 0.5, 6), (0.8, 0.25, 5)])
        return nq("En stav med längden %s m rör sig med %s m/s vinkelrätt mot ett magnetfält på %s T. Vilken spänning induceras?" % (num(l), num(v), num(B)), B * l * v, [B * l, B * v, l * v, B * l / v], "V",
                  "e = Blv = %s · %s · %s = %s V." % (num(B), num(l), num(v), num(B * l * v)))
    if k == "trafo":
        U1, N1, N2 = R.choice([(230, 1000, 50), (230, 500, 1500), (12, 100, 2000), (10000, 2000, 46), (230, 2300, 120), (400, 800, 200)])
        U2 = U1 * N2 / N1
        return nq("En transformator har %s varv på primärsidan och %s varv på sekundärsidan. Primärspänningen är %s V. Vilken är sekundärspänningen?" % (num(N1), num(N2), num(U1)), U2,
                  [U1 * N1 / N2, U1, U1 * N2, U1 / N1], "V", "U₂/U₁ = N₂/N₁: U₂ = %s · %s/%s = %s V." % (num(U1), num(N2), num(N1), num(U2)))
    if k == "trafoI":
        U1, I1, U2 = R.choice([(230, 0.5, 12), (230, 2, 23), (10000, 5, 400), (230, 1, 115), (120, 3, 24)])
        I2 = U1 * I1 / U2
        return nq("En ideal transformator tar %s A vid %s V och ger %s V. Vilken ström ger den på sekundärsidan?" % (num(I1), num(U1), num(U2)), I2, [I1 * U2 / U1, I1, U1 * U2 / I1, I2 / 2], "A",
                  "Effekten bevaras: U₁I₁ = U₂I₂, I₂ = %s · %s/%s = %s A." % (num(U1), num(I1), num(U2), num(I2)))
    B, A = R.choice([(0.2, 0.05), (0.5, 0.01), (1.2, 0.002), (0.05, 0.5), (0.8, 0.03)])
    return nq("Ett magnetfält med flödestätheten %s T går vinkelrätt genom en slinga med arean %s m². Hur stort är det magnetiska flödet?" % (num(B), num(A)), B * A, [B / A, A / B, B + A, B * A * 10], "Wb",
              "Φ = BA = %s · %s = %s Wb." % (num(B), num(A), num(B * A)))


def f_mod(R):
    k = R.choice(["gamma", "dil", "foto", "debroglie", "fe", "gräns"])
    h, c, e, me = 6.63e-34, 3e8, 1.602e-19, 9.11e-31
    if k == "gamma":
        b = R.choice([0.6, 0.8, 0.5, 0.9, 0.99, 0.28])
        g = 1 / math.sqrt(1 - b * b)
        return nq("Beräkna faktorn γ för en kropp som rör sig med %s c." % num(b), g, [1 - b * b, math.sqrt(1 - b * b), 1 / (1 - b), g * g], "",
                  "γ = 1/√(1 − v²/c²) = 1/√(1 − %s²) = %s." % (num(b), num(g)))
    if k == "dil":
        b, t0 = R.choice([(0.6, 10), (0.8, 6), (0.5, 2), (0.6, 1), (0.8, 30), (0.99, 2.2)])
        g = 1 / math.sqrt(1 - b * b)
        return nq("En klocka i en rymdfarkost som rör sig med %s c visar att %s s har gått. Hur lång tid har gått för en observatör på jorden?" % (num(b), num(t0)), g * t0, [t0 / g, t0, t0 * b, g * t0 * 2], "s",
                  "Tidsdilatation: t = γ · t₀ = %s · %s = %s s." % (num(g), num(t0), num(g * t0)))
    if k == "foto":
        f, W = R.choice([(1.2e15, 2.3), (1.5e15, 4.3), (8e14, 2.3), (1e15, 2.1), (2e15, 4.7), (9e14, 1.9)])
        Ek = h * f / e - W
        return nq("Ljus med frekvensen %s Hz träffar en metall med utträdesarbetet %s eV. Vilken maximal rörelseenergi får elektronerna? (h = 6,63 · 10⁻³⁴ Js, 1 eV = 1,602 · 10⁻¹⁹ J)" % (num(f), num(W)),
                  Ek, [h * f / e, h * f / e + W, W, Ek * 2], "eV", "E_k = hf − W = %s eV − %s eV = %s eV." % (num(h * f / e), num(W), num(Ek)))
    if k == "debroglie":
        v = R.choice([1e6, 2e6, 5e5, 3e6, 1e7, 4e5])
        lam = h / (me * v)
        return nq("Vilken de Broglie-våglängd har en elektron med farten %s m/s? (m = 9,11 · 10⁻³¹ kg, h = 6,63 · 10⁻³⁴ Js)" % num(v), lam, [h * me * v, me * v / h, h / me, lam * 1000], "m",
                  "λ = h/(mv) = 6,63 · 10⁻³⁴ ÷ (9,11 · 10⁻³¹ · %s) = %s m." % (num(v), num(lam)))
    if k == "fe":
        lam = R.choice([400e-9, 500e-9, 600e-9, 250e-9, 700e-9, 450e-9])
        E = h * c / lam / e
        return nq("Vilken energi i elektronvolt har en foton med våglängden %s nm?" % num(lam * 1e9), E, [h * c / lam, E * 1000, h / lam / e, E / 2], "eV",
                  "E = hc/λ = %s J = %s eV." % (num(h * c / lam), num(E)))
    W = R.choice([2.3, 4.3, 2.1, 4.7, 1.9, 3.7])
    f0 = W * e / h
    return nq("En metall har utträdesarbetet %s eV. Vilken är gränsfrekvensen för fotoelektrisk effekt?" % num(W), f0, [W / h, h / (W * e), W * e * h, f0 / 2], "Hz",
              "f₀ = W/h = %s · 1,602 · 10⁻¹⁹ ÷ 6,63 · 10⁻³⁴ = %s Hz." % (num(W), num(f0)))


def f_astro(R):
    k = R.choice(["wien", "hubble", "ly", "doppler", "t"])
    if k == "wien":
        T = R.choice([5800, 3000, 10000, 6000, 20000, 3500])
        lam = 2.90e-3 / T
        return nq("En stjärna har yttemperaturen %s K. Vid vilken våglängd strålar den mest? (Wiens lag: λ_max · T = 2,90 · 10⁻³ m·K)" % num(T), lam, [2.90e-3 * T, T / 2.90e-3, lam * 1000, lam / 2], "m",
                  "λ_max = 2,90 · 10⁻³ ÷ %s = %s m." % (num(T), num(lam)))
    if k == "t":
        lam = R.choice([500e-9, 290e-9, 1e-6, 725e-9, 966e-9, 400e-9])
        T = 2.90e-3 / lam
        return nq("En stjärnas strålning har maximum vid %s nm. Vilken yttemperatur har den?" % num(lam * 1e9), T, [2.90e-3 * lam, lam / 2.90e-3, T / 1000, T * 2], "K",
                  "T = 2,90 · 10⁻³ ÷ %s = %s K." % (num(lam), num(T)))
    if k == "hubble":
        d = R.choice([10, 50, 100, 200, 500, 1000])
        v = 70 * d
        return nq("En galax ligger %s Mpc bort. Vilken flykthastighet har den enligt Hubbles lag (H₀ = 70 km/s per Mpc)?" % num(d), v, [70 / d, d / 70, 70 + d, v * 1000], "km/s",
                  "v = H₀ · d = 70 · %s = %s km/s." % (num(d), num(v)))
    if k == "ly":
        n = R.choice([1, 4.2, 8.6, 10, 25, 100])
        s = n * 9.46e15
        return nq("Hur långt är %s ljusår i meter? (1 ljusår = 9,46 · 10¹⁵ m)" % num(n), s, [9.46e15 / n, n * 3e8, n * 9.46e12, s * 1000], "m", "%s · 9,46 · 10¹⁵ = %s m." % (num(n), num(s)))
    lam0, lam = R.choice([(656.3, 659.6), (656.3, 650.0), (486.1, 487.6), (486.1, 484.0), (656.3, 662.9)])
    v = (lam - lam0) / lam0 * 3e5
    return nq("En spektrallinje med vilovåglängden %s nm uppmäts till %s nm. Vilken radialhastighet har stjärnan? (v = Δλ/λ₀ · c, c = 3,00 · 10⁵ km/s; negativ betyder att den närmar sig)" % (num(lam0), num(lam)),
              v, [(lam - lam0) * 3e5, -v, (lam - lam0) / lam * 3, v * 1000], "km/s",
              "v = (%s − %s)/%s · 3,00 · 10⁵ = %s km/s." % (num(lam), num(lam0), num(lam0), num(v)), neg=True)


def UNITS(grade):
    if grade == "fysik-1b":
        return [
            H("F", "RK", "rorelse-och-acceleration", "Rörelse och acceleration", "Kinematik",
              "Likformig och likformigt accelererad rörelse. Hastighet, acceleration och fritt fall, och hur rörelser beskrivs i grafer.",
              "medelhastighet, acceleration, rörelseformlerna, fritt fall och v–t-grafer",
              "v = v₀ + at och s = v₀t + at²/2", "Lutningen i en s–t-graf är hastigheten, i en v–t-graf accelerationen. Arean under v–t-grafen är sträckan.",
              ["Vid likformig rörelse är hastigheten konstant: s = vt. Vid likformigt accelererad rörelse gäller v = v₀ + at och s = v₀t + at²/2.",
               "Utan tid kan man använda v² = v₀² + 2as. Vid fritt fall är accelerationen g = 9,82 m/s².",
               "I en s–t-graf är lutningen hastigheten. I en v–t-graf är lutningen accelerationen och arean under grafen sträckan."],
              [("En bil accelererar från 0 till 20 m/s på 8 s. Hur långt kör den?", ["a = 20/8 = 2,5 m/s².", "s = at²/2 = 2,5 · 64/2 = 80."], "80 m.")],
              [("Acceleration betyder alltid att farten ökar.", "En bromsande bil har en acceleration motriktad rörelsen."), ("Arean under s–t-grafen ger sträckan.", "Det är arean under v–t-grafen.")],
              [("Varför faller en fjäder långsammare än en sten?", "Luftmotståndet; i vakuum faller de lika snabbt."), ("Vad är skillnaden på fart och hastighet?", "Hastighet är en vektor med riktning.")],
              [("Grafer", [("lutningen i en s–t-graf", "hastigheten", "q"), ("lutningen i en v–t-graf", "accelerationen", "q"), ("arean under en v–t-graf", "sträckan", "q"), ("arean under en a–t-graf", "hastighetsändringen", "q"),
                           ("en horisontell linje i en s–t-graf", "vila", "f"), ("en horisontell linje i en v–t-graf", "konstant hastighet", "f"), ("en rak lutande linje i en s–t-graf", "konstant hastighet", "f"),
                           ("en rak lutande linje i en v–t-graf", "konstant acceleration", "f"), ("en kurva som blir allt brantare i en s–t-graf", "ökande hastighet", "f"),
                           ("en linje som sjunker mot noll i en v–t-graf", "inbromsning", "f")],
                "Vad visar {k}?", "Vad i en graf visar {v}?", (), True, "{k}: {v}"),
               ("Formler", [("v = v₀ + at", "hastigheten efter tiden t vid konstant acceleration"), ("s = v₀t + at²/2", "sträckan vid konstant acceleration"), ("v² = v₀² + 2as", "samband utan tiden"),
                            ("s = vt", "sträckan vid konstant hastighet"), ("a = Δv/Δt", "medelaccelerationen"), ("v = Δs/Δt", "medelhastigheten"), ("s = gt²/2", "fallsträckan från vila")],
                "Vad beskriver {k}?", "Vilken formel beskriver {v}?", (), True, "{k}: {v}"),
               ("Storheter", {"vektorerna": ["hastighet", "acceleration", "förflyttning", "kraft", "rörelsemängd", "impuls", "tyngdkraft"],
                              "skalärerna": ["fart", "tid", "sträcka", "massa", "energi", "temperatur", "effekt"]})],
              ["Arean under en v–t-graf är sträckan.", "Lutningen i en s–t-graf är hastigheten.", "g = 9,82 m/s² nära jordytan.", "Hastighet är en vektor.",
               "Vid konstant hastighet är accelerationen noll.", "I vakuum faller alla föremål lika snabbt.", "v² = v₀² + 2as gäller vid konstant acceleration."],
              [("Arean under en s–t-graf är sträckan.", "Det gäller v–t-grafen."), ("Fart är en vektor.", "Fart är en skalär."), ("Tunga föremål faller snabbare i vakuum.", "Alla faller lika snabbt."),
               ("Acceleration betyder alltid ökad fart.", "Den kan också vara en inbromsning."), ("Lutningen i en v–t-graf är sträckan.", "Den är accelerationen.")],
              "rörelse", "forces-and-motion", calc=f_kin, s4="Räkna med rörelse"),

            H("F", "RK", "krafter-och-impuls", "Krafter, rörelsemängd och impuls", "Krafter och impuls",
              "Krafter och rörelse enligt Newtons lagar, friktion, kraftmoment, rörelsemängd och impuls.",
              "Newtons lagar, friktion, kraftmoment, rörelsemängdens bevarande och impuls",
              "F = ma och p = mv", "Impulsen F·Δt ger ändringen i rörelsemängd. Rörelsemängden bevaras vid stötar.",
              ["Newtons andra lag: den resulterande kraften är F = ma. Friktionskraften är ofta F_f = μN, där N är normalkraften.",
               "Rörelsemängd är p = mv. Impulsen I = FΔt är lika med ändringen i rörelsemängd. I ett slutet system bevaras rörelsemängden vid kollisioner.",
               "Kraftmoment är M = F · l, där l är hävarmen. En kropp är i jämvikt när summan av krafterna och summan av momenten är noll."],
              [("En boll på 0,4 kg ändrar hastighet från +10 till −10 m/s. Vilken impuls?", ["Δp = 0,4 · (−10 − 10).", "= −8 Ns."], "8 Ns i motsatt riktning.")],
              [("Rörelsemängden bevaras inte vid oelastiska stötar.", "Rörelsemängden bevaras alltid i ett slutet system; det är rörelseenergin som minskar."), ("Kraftmoment beror bara på kraften.", "Det beror också på hävarmen.")],
              [("Varför har bilar krockzoner?", "De gör att krocken tar längre tid så att kraften blir mindre vid samma impuls."), ("Vad är normalkraft?", "Kraften från underlaget vinkelrätt mot ytan.")],
              [("Begrepp", [("rörelsemängd", "massa gånger hastighet"), ("impuls", "kraft gånger tid"), ("kraftmoment", "kraft gånger hävarm"), ("normalkraft", "kraft från underlaget vinkelrätt mot ytan"),
                            ("friktionstal", "förhållandet mellan friktionskraft och normalkraft"), ("resulterande kraft", "vektorsumman av alla krafter"), ("jämvikt", "summan av krafter och moment är noll"),
                            ("elastisk stöt", "rörelseenergin bevaras")],
                "Vad betyder {k}?", D),
               ("Enheter", [("kraft", "N"), ("rörelsemängd", "kgm/s"), ("impuls", "Ns"), ("kraftmoment", "Nm"), ("acceleration", "m/s²"), ("massa", "kg"), ("friktionstal", "saknar enhet")],
                "Vilken enhet har {k}?", "Vilken storhet har enheten {v}?", (), True, "{k}: {v}"),
               ("Exempel", [("krockkudden i en bil", "förlänger krocktiden så att kraften minskar"), ("en raket i rymden", "skjuter ut gas bakåt och får rörelsemängd framåt"), ("en lång skiftnyckel", "ger stor hävarm och stort moment"),
                            ("vinterdäck med dubbar", "ökar friktionen mot isen"), ("en gungbräda i balans", "momenten åt båda hållen är lika stora"), ("rekyl när man skjuter", "kulans och vapnets rörelsemängd tar ut varandra")],
                "Vilken fysik förklarar {k}?", D)],
              ["F = ma.", "Rörelsemängden bevaras i ett slutet system.", "Impuls är kraft gånger tid.", "Kraftmoment är kraft gånger hävarm.", "Krockkuddar förlänger krocktiden.",
               "Friktionskraften är μN.", "Vid jämvikt är momentsumman noll."],
              [("Rörelsemängden bevaras inte vid oelastiska stötar.", "Den bevaras; rörelseenergin minskar."), ("Impuls är massa gånger acceleration.", "Impuls är kraft gånger tid."), ("Friktionstalet har enheten newton.", "Det saknar enhet."),
               ("Kraftmoment beror inte på hävarmen.", "M = F · l."), ("Krockkuddar ökar kraften på kroppen.", "De minskar kraften.")],
              "krafter och impuls", "forces-and-motion", calc=f_force, s4="Räkna med krafter"),

            H("F", "RK", "tryck-och-gaser", "Tryck, Arkimedes princip och gaser", "Tryck och gaser",
              "Tryck i vätskor och gaser, Arkimedes princip och allmänna gaslagen som modell, till exempel för atmosfären.",
              "tryck, hydrostatiskt tryck, lyftkraft och gaslagarna",
              "p = ρgh och pV/T = konstant", "Lyftkraften är tyngden av den undanträngda vätskan. Temperaturen ska vara i kelvin i gaslagarna.",
              ["Tryck är kraft per area: p = F/A. I en vätska ökar trycket med djupet: p = ρgh.",
               "Arkimedes princip: en kropp i en vätska får en lyftkraft som är lika med tyngden av den undanträngda vätskan, F = ρVg.",
               "För en gas gäller pV/T = konstant om mängden är konstant, där T är i kelvin. Allmänna gaslagen pV = nRT beskriver sambandet med substansmängden."],
              [("En gas på 2 dm³ och 100 kPa trycks ihop till 1 dm³ vid konstant temperatur. Vilket tryck?", ["pV = konstant.", "100 · 2 = p · 1."], "200 kPa.")],
              [("Temperaturen kan vara i °C i gaslagen.", "Den måste vara i kelvin."), ("Lyftkraften beror på kroppens vikt.", "Den beror på den undanträngda vätskans volym och densitet.")],
              [("Varför flyger en varmluftsballong?", "Varm luft har lägre densitet, och lyftkraften blir större än tyngden."), ("Vad är absoluta nollpunkten?", "0 K, cirka −273 °C.")],
              [("Samband", [("p = F/A", "tryck i allmänhet"), ("p = ρgh", "tryck på djupet i en vätska"), ("F = ρVg", "lyftkraft enligt Arkimedes"), ("pV = konstant", "Boyles lag vid konstant temperatur"),
                            ("V/T = konstant", "volym och temperatur vid konstant tryck"), ("pV = nRT", "allmänna gaslagen"), ("T = t + 273", "omräkning från grader Celsius till kelvin")],
                "Vad beskriver {k}?", "Vilket samband beskriver {v}?", (), True, "{k}: {v}"),
               ("Flyta eller sjunka?", {"det som flyter i sötvatten": ["is", "en kork", "en tom plastflaska", "trä av gran", "en isbit", "en badboll"],
                                       "det som sjunker i sötvatten": ["en järnspik", "en sten", "en guldring", "en blykula", "en glaskula", "en mynt av koppar"]}),
               ("Begrepp", [("pascal", "en newton per kvadratmeter"), ("hydrostatiskt tryck", "trycket av en vätska på ett visst djup"), ("lyftkraft", "uppåtriktad kraft från en vätska eller gas"),
                            ("kelvin", "temperaturenhet med nollan vid absoluta nollpunkten"), ("lufttryck", "cirka 101 kPa vid havsytan"), ("ideal gas", "modell där partiklarna saknar volym och attraktion"),
                            ("densitet", "massa per volym")],
                "Vad betyder {k}?", D)],
              ["Trycket i vatten ökar med djupet.", "Lyftkraften är tyngden av den undanträngda vätskan.", "Temperaturen ska anges i kelvin i gaslagarna.", "0 K är cirka −273 °C.",
               "Lufttrycket vid havsytan är cirka 101 kPa.", "Boyles lag gäller vid konstant temperatur.", "En pascal är en newton per kvadratmeter."],
              [("Temperaturen anges i °C i gaslagarna.", "Den anges i kelvin."), ("Trycket i vatten minskar med djupet.", "Det ökar."), ("Lyftkraften beror på kroppens massa.", "Den beror på undanträngd volym."),
               ("0 K är 0 °C.", "0 K är cirka −273 °C."), ("Om volymen halveras vid konstant temperatur halveras trycket.", "Trycket fördubblas.")],
              "tryck och gaser", "matter", calc=f_press, s4="Räkna med tryck och gaser"),

            H("F", "EL", "energi-och-arbete", "Energi, arbete och effekt", "Energi",
              "Energiformer, energiprincipen, arbete, effekt och verkningsgrad. Värmekapacitet och energiöverföring.",
              "arbete, lägesenergi, rörelseenergi, effekt, verkningsgrad och värmekapacitet",
              "Energi bevaras, W = Fs", "E_p = mgh, E_k = mv²/2 och E = cmΔT. Effekt är energi per tid.",
              ["Arbete är W = Fs när kraften verkar i rörelseriktningen. Arbete överför energi.",
               "Lägesenergi E_p = mgh och rörelseenergi E_k = mv²/2. Utan friktion bevaras summan: mekanisk energi.",
               "Effekt är P = W/t. Verkningsgrad är nyttig energi delat med tillförd energi. Energi för uppvärmning är E = cmΔT, där c är specifik värmekapacitet."],
              [("En boll släpps från 5 m. Vilken fart har den vid marken?", ["mgh = mv²/2.", "v = √(2 · 9,82 · 5) ≈ 9,9."], "cirka 9,9 m/s.")],
              [("Arbete utförs när man bär en väska horisontellt.", "Kraften uppåt är vinkelrät mot rörelsen, så inget arbete utförs på väskan."), ("Effekt och energi är samma sak.", "Effekt är energi per tidsenhet.")],
              [("Varför har vatten hög värmekapacitet?", "Vätebindningarna gör att mycket energi krävs för att höja temperaturen."), ("Vad är en kilowattimme i joule?", "3,6 miljoner joule.")],
              [("Formler", [("W = Fs", "arbete"), ("E_p = mgh", "lägesenergi"), ("E_k = mv²/2", "rörelseenergi"), ("P = W/t", "effekt"), ("η = E_nyttig/E_tillförd", "verkningsgrad"),
                            ("E = cmΔT", "energi för uppvärmning"), ("E = Pt", "energi ur effekt och tid")],
                "Vad beräknas med {k}?", "Vilken formel ger {v}?", (), True, "{k} ger {v}"),
               ("Specifik värmekapacitet", [("vatten", "4,18 kJ/(kg·K)"), ("is", "2,2 kJ/(kg·K)"), ("aluminium", "0,90 kJ/(kg·K)"), ("järn", "0,45 kJ/(kg·K)"), ("koppar", "0,39 kJ/(kg·K)"),
                                            ("luft", "1,0 kJ/(kg·K)"), ("bly", "0,13 kJ/(kg·K)")],
                "Ungefär vilken specifik värmekapacitet har {k}?", "Vilket ämne har ungefär {v}?", (), True, "{k}: {v}"),
               ("Energiprincipen", [("en pendel på väg ner", "lägesenergi blir rörelseenergi"), ("en bil som bromsar", "rörelseenergi blir värme"), ("ett vattenkraftverk", "lägesenergi blir elektrisk energi"),
                                    ("en solcell", "strålning blir elektrisk energi"), ("en spänd båge", "elastisk energi blir rörelseenergi"), ("en elvärmare", "elektrisk energi blir värme"),
                                    ("en studsande boll som stannar", "mekanisk energi blir värme")],
                "Vilken omvandling sker i {k}?", D)],
              ["Arbete är kraft gånger sträcka.", "Effekt mäts i watt.", "Vatten har hög specifik värmekapacitet.", "En kilowattimme är 3,6 miljoner joule.", "Utan friktion bevaras den mekaniska energin.",
               "En bromsande bil omvandlar rörelseenergi till värme.", "Verkningsgraden är alltid mindre än 1."],
              [("Effekt mäts i joule.", "Effekt mäts i watt."), ("En kilowattimme är 1 000 J.", "Den är 3,6 miljoner J."), ("Vatten har låg värmekapacitet.", "Vatten har hög värmekapacitet."),
               ("Verkningsgraden kan vara större än 1.", "Den är alltid mindre än 1."), ("E_k = mv.", "E_k = mv²/2.")],
              "energi och arbete", "energy", calc=f_work, s4="Räkna med energi"),

            H("F", "EL", "elektricitet-och-elektriska-falt", "Elektricitet och elektriska fält", "Elektricitet",
              "Elektrisk laddning, elektriska fält, ström, spänning och resistans, och hur elektrisk energi används i samhället.",
              "laddning, fältstyrka, Ohms lag, ersättningsresistans, effekt och energi",
              "Q = It, U = RI och P = UI", "Ett elektriskt fält ger kraften F = qE. Resistanser adderas i serie och som inverterade värden parallellt.",
              ["Laddning mäts i coulomb. Elementarladdningen är 1,602 · 10⁻¹⁹ C. Ström är laddning per tid: I = Q/t.",
               "Ett elektriskt fält har fältstyrkan E = F/q. Mellan två parallella plattor är E = U/d.",
               "Ohms lag U = RI. I serie: R = R₁ + R₂. Parallellt: 1/R = 1/R₁ + 1/R₂. Effekt P = UI = U²/R, och energin E = Pt."],
              [("Två resistorer på 6 Ω och 3 Ω parallellkopplas. Ersättningsresistans?", ["1/R = 1/6 + 1/3 = 1/2.", "R = 2."], "2 Ω.")],
              [("Ersättningsresistansen parallellt är summan.", "Den blir mindre än den minsta resistansen."), ("Strömmen förbrukas i kretsen.", "Laddningen bevaras; energi omvandlas.")],
              [("Varför används högspänning i kraftledningar?", "Lägre ström ger mindre förluster i ledningarna."), ("Vad är en kondensator?", "En komponent som lagrar laddning och energi i ett elektriskt fält.")],
              [("Storheter", [("laddning", "coulomb"), ("ström", "ampere"), ("spänning", "volt"), ("resistans", "ohm"), ("effekt", "watt"), ("elektrisk fältstyrka", "volt per meter"), ("energi", "joule")],
                "Vilken enhet har {k}?", "Vilken storhet mäts i {v}?", (), True, "{k}: {v}"),
               ("Samband", [("Q = It", "laddning ur ström och tid"), ("U = RI", "Ohms lag"), ("P = UI", "effekt ur spänning och ström"), ("E = U/d", "fältstyrka mellan plattor"),
                            ("F = qE", "kraft på en laddning i ett fält"), ("R = R₁ + R₂", "seriekopplade resistorer"), ("1/R = 1/R₁ + 1/R₂", "parallellkopplade resistorer")],
                "Vad beskriver {k}?", "Vilket samband beskriver {v}?", (), True, "{k}: {v}"),
               ("Serie eller parallell?", {"det som gäller seriekoppling": ["samma ström genom alla komponenter", "resistanserna adderas", "spänningarna adderas", "ersättningsresistansen ökar med fler komponenter", "en bruten komponent bryter hela kretsen", "spänningen delas mellan komponenterna", "julgransbelysning av äldre typ"],
                                           "det som gäller parallellkoppling": ["samma spänning över alla grenar", "strömmarna adderas", "ersättningsresistansen minskar med fler grenar", "grenarna fungerar oberoende", "hushållets uttag kopplas så", "strömmen delas mellan grenarna", "varje gren har full spänning"]})],
              ["Elementarladdningen är 1,602 · 10⁻¹⁹ C.", "I = Q/t.", "Fältstyrkan mellan plattor är U/d.", "Parallellkoppling minskar ersättningsresistansen.", "P = U²/R.",
               "Högspänning minskar förlusterna i ledningar.", "Laddning mäts i coulomb."],
              [("Parallellt är ersättningsresistansen summan.", "Den blir mindre än varje enskild resistans."), ("Laddning mäts i ampere.", "Laddning mäts i coulomb."), ("Strömmen förbrukas i lampan.", "Laddningen bevaras."),
               ("Fältstyrkan mäts i watt.", "Den mäts i V/m eller N/C."), ("Lågspänning minskar förlusterna i kraftledningar.", "Högspänning gör det.")],
              "elektricitet", "energy", calc=f_el, s4="Räkna med el"),

            H("F", "ST", "karnfysik-och-stralning", "Kärnfysik, strålning och standardmodellen", "Kärnfysik",
              "Elektromagnetisk strålning, radioaktivt sönderfall och strålning i medicin och teknik. Kärnreaktioner, fission och fusion. Standardmodellen.",
              "elektromagnetiska spektrumet, sönderfall, halveringstid, E = mc², fission, fusion och elementarpartiklar",
              "E = mc² förklarar kärnenergin", "Alfa: Z − 2, A − 4. Beta: Z + 1. Massdefekten blir energi.",
              ["Det elektromagnetiska spektrumet sträcker sig från radiovågor via synligt ljus till gammastrålning. Fotonens energi är E = hf.",
               "Vid alfasönderfall minskar atomnumret med 2 och masstalet med 4. Vid betasönderfall (β⁻) blir en neutron en proton. Halveringstiden är tiden tills hälften av kärnorna sönderfallit.",
               "Vid fission klyvs tunga kärnor och vid fusion slås lätta kärnor ihop. Massdefekten omvandlas till energi enligt E = mc². Standardmodellen beskriver kvarkar, leptoner och kraftbärande partiklar."],
              [("Vad blir radium-226 efter ett alfasönderfall?", ["Z: 88 − 2 = 86.", "A: 226 − 4 = 222."], "radon-222.")],
              [("Betasönderfall ändrar masstalet.", "Masstalet är oförändrat; atomnumret ökar med 1."), ("Fusion och fission är samma sak.", "Fusion slår ihop lätta kärnor, fission klyver tunga.")],
              [("Vad består en proton av?", "Två uppkvarkar och en nedkvark."), ("Hur dateras fossil med kol-14?", "Andelen kol-14 halveras på cirka 5 730 år.")],
              [("Spektrumet", [("radiovågor", "längst våglängd, används för kommunikation"), ("mikrovågor", "värmer mat och används i radar"), ("infraröd strålning", "värmestrålning"),
                               ("synligt ljus", "våglängder mellan cirka 400 och 700 nm"), ("ultraviolett strålning", "kan ge solbränna"), ("röntgenstrålning", "går igenom mjuk vävnad"), ("gammastrålning", "kortast våglängd och högst energi")],
                "Vad stämmer om {k}?", D),
               ("Partiklar", [("kvarkar", "bygger upp protoner och neutroner"), ("elektronen", "en lepton med negativ laddning"), ("neutrinon", "nästan masslös lepton som sällan växelverkar"),
                              ("fotonen", "bär den elektromagnetiska kraften"), ("gluonen", "bär den starka kraften"), ("Higgsbosonen", "hänger ihop med att partiklar har massa"), ("W- och Z-bosonerna", "bär den svaga kraften")],
                "Vad stämmer om {k}?", D),
               ("Fission eller fusion?", {"det som gäller fission": ["uran-235 klyvs", "sker i dagens kärnkraftverk", "kedjereaktion med neutroner", "ger långlivat avfall", "tunga kärnor delas", "plutonium-239 kan användas", "styrstavar reglerar reaktionen"],
                                          "det som gäller fusion": ["väte blir helium", "sker i solen", "kräver mycket hög temperatur", "lätta kärnor slås ihop", "forskas på i ITER", "deuterium och tritium kan användas", "ger energi i alla stjärnor"]})],
              ["Gammastrålning har kortast våglängd.", "Vid alfasönderfall minskar masstalet med 4.", "Fusion sker i solen.", "En proton består av två uppkvarkar och en nedkvark.", "E = mc².",
               "Kol-14 har halveringstiden cirka 5 730 år.", "Fotonen bär den elektromagnetiska kraften."],
              [("Betasönderfall minskar masstalet med 4.", "Det gör alfasönderfall."), ("Fission sker i solen.", "Fusion sker i solen."), ("Radiovågor har kortast våglängd.", "De har längst våglängd."),
               ("En proton består av tre nedkvarkar.", "Två upp och en ned."), ("Gluonen bär den svaga kraften.", "Gluonen bär den starka kraften.")],
              "kärnfysik", "energy", calc=f_nuc, s4="Räkna med kärnfysik"),
        ]
    return [
        H("F", "VA", "svangningar-och-cirkular-rorelse", "Harmonisk svängning och cirkulär rörelse", "Svängningar",
          "Harmonisk svängningsrörelse och cirkulär rörelse. Svängningstid, frekvens, centripetalkraft och centripetalacceleration.",
          "fjäderpendel, matematisk pendel, frekvens, centripetalkraft och banfart",
          "T = 2π√(m/k) och F = mv²/r", "Vid harmonisk svängning är kraften proportionell mot utslaget. I cirkelrörelse pekar kraften mot centrum.",
          ["En harmonisk svängning uppstår när den återförande kraften är proportionell mot utslaget, som hos en fjäder: F = −kx. Svängningstiden är T = 2π√(m/k).",
           "För en matematisk pendel med små utslag är T = 2π√(l/g). Frekvensen är f = 1/T.",
           "Vid likformig cirkulär rörelse är farten v = 2πr/T. Accelerationen a = v²/r och centripetalkraften F = mv²/r pekar mot cirkelns centrum."],
          [("En pendel är 1 m lång. Vilken svängningstid?", ["T = 2π√(l/g).", "2π√(1/9,82) ≈ 2,0."], "cirka 2,0 s.")],
          [("Pendelns svängningstid beror på massan.", "Den beror på längden och g, inte på massan."), ("Centripetalkraften pekar utåt.", "Den pekar mot centrum; det utåtriktade är en upplevd tröghetseffekt.")],
          [("Vad är resonans?", "När en kropp drivs med sin egenfrekvens och utslagen blir mycket stora."), ("Varför lutar man in i kurvan på cykeln?", "För att få en kraft mot kurvans centrum.")],
          [("Begrepp", [("svängningstid", "tiden för en hel svängning"), ("frekvens", "antal svängningar per sekund"), ("amplitud", "största utslaget"), ("fjäderkonstant", "kraften per meter förlängning"),
                        ("centripetalkraft", "kraft mot cirkelns centrum"), ("banfart", "farten längs cirkelbanan"), ("resonans", "stora utslag vid egenfrekvensen"), ("dämpning", "svängningen förlorar energi")],
            "Vad betyder {k}?", D),
           ("Vad påverkar?", [("fjäderpendelns svängningstid", "massan och fjäderkonstanten"), ("den matematiska pendelns svängningstid", "längden och tyngdaccelerationen"),
                              ("centripetalkraften", "massan, farten och radien"), ("frekvensen", "svängningstiden"), ("centripetalaccelerationen", "farten och radien"), ("banfarten", "radien och omloppstiden")],
            "Vad beror {k} på?", D),
           ("Sant om rörelserna", {"det som gäller harmonisk svängning": ["kraften är proportionell mot utslaget", "rörelsen kan beskrivas med en sinusfunktion", "farten är störst i jämviktsläget", "accelerationen är störst vid vändlägena", "svängningstiden är oberoende av amplituden", "en vikt i en fjäder är ett exempel", "utslaget varierar mellan två vändlägen"],
                                   "det som gäller likformig cirkelrörelse": ["farten är konstant", "riktningen ändras hela tiden", "accelerationen pekar mot centrum", "kraften är vinkelrät mot hastigheten", "en satellit i cirkelbana är ett exempel", "omloppstiden är konstant", "en karusell som snurrar jämnt är ett exempel"]})],
          ["Pendelns svängningstid beror inte på massan.", "f = 1/T.", "Centripetalkraften pekar mot centrum.", "Farten är störst i jämviktsläget.", "Resonans ger stora utslag.",
           "T = 2π√(m/k) för en fjäderpendel.", "Vid likformig cirkelrörelse ändras hastighetens riktning."],
          [("Pendelns svängningstid beror på massan.", "Den beror på längden."), ("Centripetalkraften pekar utåt.", "Den pekar mot centrum."), ("Farten är störst vid vändlägena.", "Den är störst i jämviktsläget."),
           ("Vid cirkelrörelse med konstant fart är accelerationen noll.", "Accelerationen är v²/r mot centrum."), ("Frekvens mäts i sekunder.", "Frekvens mäts i hertz.")],
          "svängningar och cirkelrörelse", "forces-and-motion", calc=f_osc, s4="Räkna med svängningar"),

        H("F", "RK", "kastrorelse-och-partiklar-i-falt", "Kaströrelse och laddade partiklar i fält", "Kaströrelse",
          "Rörelse i två dimensioner i gravitationsfält och elektriska fält: kaströrelse och laddade partiklar mellan plattor.",
          "horisontellt och snett kast, komposanter, accelerationsspänning och fältstyrka",
          "Dela upp i x och y", "Vågrätt: konstant hastighet. Lodrätt: acceleration g. En laddning får energin qU.",
          ["Vid kaströrelse delar man upp rörelsen i en vågrät och en lodrät komposant. Vågrätt är hastigheten konstant, lodrätt är accelerationen g nedåt.",
           "Vid snett kast är v_x = v₀ cos α och v_y = v₀ sin α. Kastvidden blir störst vid 45° om luftmotståndet försummas.",
           "En laddad partikel i ett homogent elektriskt fält påverkas av kraften F = qE och får en parabolisk bana som vid kast. Accelereras den genom spänningen U får den energin qU."],
          [("En boll rullar av ett 1,25 m högt bord med 2 m/s. Hur långt från bordet landar den?", ["t = √(2 · 1,25/9,82) ≈ 0,50 s.", "s = 2 · 0,50 = 1,0."], "cirka 1,0 m.")],
          [("Den vågräta hastigheten minskar under kastet.", "Utan luftmotstånd är den konstant."), ("En tung kula faller snabbare i ett horisontellt kast.", "Falltiden beror bara på höjden.")],
          [("Vad är en elektronvolt?", "Energin en elektron får genom spänningen 1 V, 1,602 · 10⁻¹⁹ J."), ("Var används elektriska fält för att styra partiklar?", "I partikelacceleratorer och gamla bildrörs-tv.")],
          [("Komposanter", [("den vågräta hastigheten vid kast", "konstant utan luftmotstånd"), ("den lodräta hastigheten vid kast", "ändras med g varje sekund"), ("accelerationen vid kast", "g riktad nedåt"),
                            ("hastigheten i banans högsta punkt", "bara vågrät"), ("falltiden vid horisontellt kast", "beror bara på höjden"), ("kastvidden utan luftmotstånd", "störst vid 45°")],
            "Vad gäller för {k}?", D),
           ("Partiklar i fält", [("F = qE", "kraften på en laddning i ett elektriskt fält"), ("E = U/d", "fältstyrkan mellan två plattor"), ("W = qU", "energin en laddning får genom en spänning"),
                                 ("en elektronvolt", "1,602 · 10⁻¹⁹ J"), ("en elektron mellan plattor", "böjs av mot den positiva plattan"), ("en proton mellan plattor", "böjs av mot den negativa plattan")],
            "Vad stämmer om {k}?", D),
           ("Kast eller inte?", {"det som är exempel på kaströrelse": ["en kulstötares kula", "vattnet från en trädgårdsslang", "en fotboll som sparkas", "en elektron mellan laddade plattor", "en hoppare i längdhopp", "en kastad basketboll", "en golfboll efter utslaget"],
                                 "det som inte är kaströrelse": ["en bil på rak väg", "en satellit i cirkelbana", "en hiss som åker uppåt", "en pendel", "en stillastående boll", "en rulltrappa", "jorden kring solen"]})],
          ["Vid kast är den vågräta hastigheten konstant utan luftmotstånd.", "Accelerationen vid kast är g nedåt.", "Kastvidden är störst vid 45° utan luftmotstånd.", "En elektron böjs mot den positiva plattan.",
           "E = U/d mellan parallella plattor.", "En elektronvolt är 1,602 · 10⁻¹⁹ J.", "Falltiden vid horisontellt kast beror bara på höjden."],
          [("Den vågräta hastigheten ökar under kastet.", "Den är konstant."), ("Kastvidden är störst vid 90°.", "Den är störst vid 45°."), ("En elektron böjs mot den negativa plattan.", "Den böjs mot den positiva."),
           ("Hastigheten är noll i banans högsta punkt.", "Bara den lodräta komposanten är noll."), ("En tyngre kula faller snabbare i horisontellt kast.", "Falltiden beror bara på höjden.")],
          "kaströrelse", "forces-and-motion", calc=f_proj, s4="Räkna med kast och fält"),

        H("F", "VA", "vagor-interferens-och-diffraktion", "Vågor, interferens och diffraktion", "Vågor",
          "Vågrörelse, interferens, diffraktion, stående vågor och resonans. Akustik och ljudnivå.",
          "v = fλ, interferens, gitter, stående vågor och decibel",
          "v = fλ och d sin θ = kλ", "Konstruktiv interferens när vägskillnaden är ett helt antal våglängder. Stående vågor har noder och bukar.",
          ["För alla vågor gäller v = fλ. Ljud är longitudinella vågor, ljus transversella elektromagnetiska vågor.",
           "När vågor möts interfererar de. Konstruktiv interferens ger förstärkning, destruktiv utsläckning. För ett gitter gäller d sin θ = kλ.",
           "Stående vågor bildas när vågor reflekteras fram och tillbaka. På en sträng fast i båda ändar är L = nλ/2. Ljudnivån L mäts i decibel; tio gånger högre intensitet ger 10 dB mer."],
          [("Ljud på 680 Hz går 340 m/s. Våglängd?", ["λ = v/f.", "340 ÷ 680 = 0,5."], "0,5 m.")],
          [("Diffraktion gäller bara ljus.", "Alla vågor böjs runt hinder, även ljud och vattenvågor."), ("Två ljudkällor på 60 dB ger 120 dB.", "Dubbel intensitet ger bara 3 dB mer, alltså 63 dB.")],
          [("Varför hörs ljud runt ett hörn men ljus syns inte?", "Ljudets våglängd är lång jämfört med öppningen, så det böjs mer."), ("Vad är dopplereffekt?", "Frekvensen ändras när källan och mottagaren rör sig mot eller från varandra.")],
          [("Begrepp", [("interferens", "vågor adderas när de möts"), ("diffraktion", "vågor böjs runt hinder"), ("nod", "punkt utan rörelse i en stående våg"), ("buk", "punkt med störst utslag i en stående våg"),
                        ("gitter", "många smala spalter med lika avstånd"), ("longitudinell våg", "svänger i utbredningsriktningen"), ("transversell våg", "svänger vinkelrätt mot utbredningsriktningen"),
                        ("dopplereffekt", "frekvensen ändras när källan rör sig")],
            "Vad betyder {k}?", D),
           ("Longitudinell eller transversell?", {"de longitudinella vågorna": ["ljud i luft", "P-vågor vid jordbävning", "ultraljud i kroppen", "tryckvågor i en fjäder", "ljud i vatten", "ljud i stål", "infraljud"],
                                                  "de transversella vågorna": ["ljus", "radiovågor", "S-vågor vid jordbävning", "vågor på en sträng", "röntgenstrålning", "mikrovågor", "gammastrålning"]}),
           ("Samband", [("v = fλ", "våghastighet, frekvens och våglängd"), ("d sin θ = kλ", "gitterformeln"), ("L = nλ/2", "stående våg på en sträng"), ("f = 1/T", "frekvens och period"),
                        ("L₂ = L₁ + 10 lg n", "ljudnivå för n likadana källor"), ("vägskillnad = kλ", "villkor för konstruktiv interferens")],
            "Vad beskriver {k}?", "Vilket samband beskriver {v}?", (), True, "{k}: {v}")],
          ["v = fλ gäller för alla vågor.", "Ljud är longitudinella vågor.", "Ljus är transversella vågor.", "Diffraktion gäller alla vågor.", "Dubbel intensitet ger 3 dB mer.",
           "En stående våg har noder och bukar.", "Dopplereffekten ändrar den uppfattade frekvensen."],
          [("Ljus är longitudinella vågor.", "Ljus är transversella vågor."), ("Två källor på 60 dB ger 120 dB.", "De ger cirka 63 dB."), ("Diffraktion gäller bara ljus.", "Alla vågor diffrakteras."),
           ("I en nod är utslaget störst.", "I en nod står mediet still."), ("Ljud är transversella vågor i luft.", "Ljud i luft är longitudinellt.")],
          "vågor", "waves-and-light", calc=f_wave, s4="Räkna med vågor"),

        H("F", "EL", "elektromagnetisk-induktion", "Elektromagnetism och induktion", "Induktion",
          "Samband mellan elektriska och magnetiska fält, induktion, generatorer, växelström och transformatorer.",
          "magnetisk kraft, flöde, Faradays induktionslag, Lenz lag, generatorn och transformatorn",
          "Ändrat flöde inducerar spänning", "F = BIl på en ledare, F = qvB på en laddning. U₂/U₁ = N₂/N₁ i en transformator.",
          ["En strömförande ledare i ett magnetfält påverkas av kraften F = BIl. En laddning i rörelse påverkas av F = qvB.",
           "Magnetiskt flöde är Φ = BA. När flödet genom en slinga ändras induceras en spänning (Faradays lag). Lenz lag säger att den inducerade strömmen motverkar ändringen.",
           "En generator omvandlar rörelse till växelström. En transformator ändrar spänningen: U₂/U₁ = N₂/N₁, och för en ideal transformator bevaras effekten."],
          [("En transformator har 1 000 och 50 varv. Vilken spänning ger 230 V in?", ["U₂ = 230 · 50/1 000.", "= 11,5."], "11,5 V.")],
          [("En transformator fungerar med likström.", "Den kräver växelström, så att flödet ändras."), ("Ett starkt men konstant magnetfält inducerar spänning.", "Det krävs en ändring av flödet.")],
          [("Hur fungerar en induktionshäll?", "Ett växlande magnetfält inducerar strömmar i kastrullens botten som värmer den."), ("Varför har man högspänning i elnätet?", "Lägre ström ger mindre förluster.")],
          [("Begrepp", [("magnetiskt flöde", "flödestäthet gånger area"), ("tesla", "enheten för magnetisk flödestäthet"), ("weber", "enheten för magnetiskt flöde"), ("induktion", "ändrat flöde ger spänning"),
                        ("Lenz lag", "den inducerade strömmen motverkar ändringen"), ("växelström", "strömmen byter riktning periodiskt"), ("virvelströmmar", "inducerade strömmar i metallbitar")],
            "Vad betyder {k}?", D),
           ("Samband", [("F = BIl", "kraften på en strömförande ledare"), ("F = qvB", "kraften på en laddning i rörelse"), ("Φ = BA", "magnetiskt flöde"), ("e = Blv", "inducerad spänning i en rörlig stav"),
                        ("U₂/U₁ = N₂/N₁", "transformatorns spänningar"), ("U₁I₁ = U₂I₂", "effekten i en ideal transformator")],
            "Vad beskriver {k}?", "Vilket samband beskriver {v}?", (), True, "{k}: {v}"),
           ("Tillämpningar", [("generatorn", "rörelse blir elektrisk energi"), ("elmotorn", "elektrisk energi blir rörelse"), ("transformatorn", "ändrar växelspänning"), ("induktionshällen", "virvelströmmar värmer kastrullen"),
                              ("virvelströmsbromsen", "inducerade strömmar bromsar tåg"), ("högtalaren", "ström i en spole rör ett membran"), ("den trådlösa laddaren", "växlande fält överför energi till mobilen")],
            "Vad gör {k}?", D)],
          ["F = BIl.", "Magnetiskt flöde mäts i weber.", "Ändrat flöde inducerar spänning.", "En transformator kräver växelström.", "Lenz lag säger att den inducerade strömmen motverkar ändringen.",
           "En generator ger växelström.", "En ideal transformator bevarar effekten."],
          [("En transformator fungerar med likström.", "Den kräver växelström."), ("Ett konstant flöde inducerar spänning.", "Flödet måste ändras."), ("Magnetisk flödestäthet mäts i weber.", "Den mäts i tesla."),
           ("En elmotor gör el av rörelse.", "Det gör en generator."), ("Den inducerade strömmen förstärker ändringen.", "Den motverkar ändringen.")],
          "induktion", "energy", calc=f_ind, s4="Räkna med induktion"),

        H("F", "ST", "relativitet-och-kvantfysik", "Relativitetsteori och kvantfysik", "Modern fysik",
          "Einsteins beskrivning av rörelse och energi vid höga hastigheter. Fotoelektrisk effekt, fotoner och materievågor.",
          "tidsdilatation, längdkontraktion, E = mc², fotoner, fotoelektrisk effekt och de Broglie",
          "Ljusets fart är lika för alla", "Rörliga klockor går långsammare. Ljus består av fotoner med energin hf.",
          ["Enligt speciella relativitetsteorin är ljusets fart c lika stor för alla observatörer. Rörliga klockor går långsammare: t = γt₀, där γ = 1/√(1 − v²/c²).",
           "Ljus består av fotoner med energin E = hf. Vid fotoelektrisk effekt frigörs elektroner om fotonens energi är större än utträdesarbetet: E_k = hf − W.",
           "Partiklar har vågegenskaper. En partikel med rörelsemängden p har de Broglie-våglängden λ = h/p. Det används i elektronmikroskop."],
          [("Vilken γ-faktor har 0,8 c?", ["γ = 1/√(1 − 0,64).", "= 1/0,6."], "cirka 1,67.")],
          [("Starkare ljus ger elektroner med högre energi.", "Intensiteten ger fler elektroner; energin beror på frekvensen."), ("Relativitetsteorin gäller bara i rymden.", "Den gäller alltid, men effekterna märks vid höga farter.")],
          [("Varför behöver GPS-satelliter relativitetsteori?", "Deras klockor påverkas av både fart och gravitation och måste korrigeras."), ("Vad visade Einstein 1905?", "Bland annat att ljus beter sig som partiklar i fotoelektrisk effekt.")],
          [("Begrepp", [("tidsdilatation", "rörliga klockor går långsammare"), ("längdkontraktion", "rörliga föremål blir kortare i rörelseriktningen"), ("foton", "ljusets energikvantum"),
                        ("utträdesarbete", "minsta energin för att frigöra en elektron"), ("gränsfrekvens", "lägsta frekvens som ger fotoelektrisk effekt"), ("de Broglie-våglängd", "en partikels våglängd"),
                        ("vilomassa", "massan mätt i vila")],
            "Vad betyder {k}?", D),
           ("Samband", [("E = hf", "fotonens energi"), ("E_k = hf − W", "fotoelektrisk effekt"), ("λ = h/p", "materievåglängd"), ("t = γt₀", "tidsdilatation"), ("E = mc²", "massa och energi"),
                        ("γ = 1/√(1 − v²/c²)", "relativistiska faktorn")],
            "Vad beskriver {k}?", "Vilket samband beskriver {v}?", (), True, "{k}: {v}"),
           ("Våg eller partikel?", {"det som visar ljusets vågegenskaper": ["interferens i dubbelspalt", "diffraktion i gitter", "färger i en såpbubbla", "polarisation", "färgerna i en cd-skiva", "ljusets böjning runt en tunn tråd", "Youngs dubbelspaltsförsök"],
                                    "det som visar ljusets partikelegenskaper": ["fotoelektrisk effekt", "solceller som frigör elektroner", "att ljus absorberas i bestämda energipaket", "comptonspridning", "att en kamerasensor räknar enskilda fotoner", "att UV-ljus men inte rött ljus frigör elektroner", "linjespektrum från atomer"]})],
          ["Ljusets fart är lika för alla observatörer.", "Rörliga klockor går långsammare.", "E = hf.", "Fotoelektrisk effekt kräver en lägsta frekvens.", "Partiklar har vågegenskaper.",
           "GPS behöver relativistiska korrektioner.", "Starkare ljus ger fler fotoelektroner."],
          [("Starkare ljus ger elektroner med högre energi.", "Det ger fler elektroner."), ("Rörliga klockor går snabbare.", "De går långsammare."), ("Bara ljus har vågegenskaper.", "Även partiklar har det."),
           ("Ljusets fart beror på observatören.", "Den är lika för alla."), ("E = mc gäller.", "E = mc².")],
          "modern fysik", "energy", calc=f_mod, s4="Räkna med modern fysik"),

        H("F", "UN", "universum-och-spektra", "Universum, spektra och strålningsbalans", "Astrofysik",
          "Universums storskaliga utveckling, stjärn- och planetbildning, elektronstruktur och spektra, exoplaneter och metoder för att studera universum. Strålningsbalans.",
          "spektrallinjer, Wiens lag, Hubbles lag, rödförskjutning, exoplaneter och jordens strålningsbalans",
          "Ljuset avslöjar stjärnorna", "Spektrallinjer visar ämnen, Wiens lag temperaturen och rödförskjutningen hastigheten.",
          ["När elektroner byter energinivå sänds eller absorberas fotoner med bestämda våglängder. Därför har varje grundämne sitt eget linjespektrum.",
           "Wiens förskjutningslag λ_max · T = 2,90 · 10⁻³ m·K ger en stjärnas temperatur. Rödförskjutning visar att galaxer avlägsnar sig. Hubbles lag: v = H₀d.",
           "Exoplaneter upptäcks med transitmetoden och radialhastighetsmetoden. Jordens temperatur bestäms av balansen mellan inkommande solstrålning och utgående värmestrålning."],
          [("En stjärna har maximum vid 500 nm. Vilken temperatur?", ["T = 2,90 · 10⁻³ ÷ 500 · 10⁻⁹.", "≈ 5 800 K."], "cirka 5 800 K.")],
          [("Röda stjärnor är hetast.", "Blå stjärnor är hetast; röda är svalast."), ("Rödförskjutning betyder att stjärnan är röd.", "Den betyder att ljuset förskjuts mot längre våglängder när källan avlägsnar sig.")],
          [("Vad är den kosmiska bakgrundsstrålningen?", "Mikrovågsstrålning som finns kvar från universums tidiga skede."), ("Vad är transitmetoden?", "En planet som passerar framför sin stjärna gör den lite svagare.")],
          [("Metoder", [("spektroskopi", "visar vilka ämnen en stjärna innehåller"), ("Wiens lag", "ger stjärnans yttemperatur"), ("rödförskjutning", "visar att källan avlägsnar sig"),
                        ("transitmetoden", "upptäcker planeter som passerar framför stjärnan"), ("radialhastighetsmetoden", "upptäcker planeter genom att stjärnan gungar"), ("parallax", "ger avståndet till närbelägna stjärnor"),
                        ("Hubbles lag", "ger avståndet till avlägsna galaxer")],
            "Vad används {k} till?", D),
           ("Stjärnfärg", [("blå", "hetast"), ("vit", "mycket het"), ("gul", "som solen, cirka 5 800 K"), ("orange", "svalare än solen"), ("röd", "svalast")],
            "Vad säger färgen {k} om en stjärnas temperatur?", None, ("ingenting",), True, "En {k} stjärna är {v}"),
           ("Begrepp", [("linjespektrum", "bestämda våglängder från ett grundämne"), ("absorptionsspektrum", "mörka linjer i ett kontinuerligt spektrum"), ("kosmisk bakgrundsstrålning", "rest från universums tidiga skede"),
                        ("rödförskjutning", "längre våglängd när källan avlägsnar sig"), ("exoplanet", "planet runt en annan stjärna"), ("strålningsbalans", "inkommande och utgående strålning är lika"),
                        ("albedo", "andel av strålningen som reflekteras")],
            "Vad betyder {k}?", D)],
          ["Varje grundämne har ett eget linjespektrum.", "Blå stjärnor är hetast.", "Rödförskjutning visar att galaxer avlägsnar sig.", "Exoplaneter kan upptäckas med transitmetoden.",
           "Wiens lag ger stjärnans temperatur.", "Den kosmiska bakgrundsstrålningen är mikrovågor.", "Jordens temperatur beror på strålningsbalansen."],
          [("Röda stjärnor är hetast.", "Blå är hetast."), ("Rödförskjutning betyder att källan närmar sig.", "Den betyder att källan avlägsnar sig."), ("Alla grundämnen har samma spektrum.", "Varje ämne har ett eget."),
           ("Albedo är andelen strålning som absorberas.", "Det är andelen som reflekteras."), ("Den kosmiska bakgrundsstrålningen är gammastrålning.", "Den är mikrovågor.")],
          "astrofysik", "earth-and-space", calc=f_astro, s4="Räkna med stjärnor och galaxer"),
    ]
