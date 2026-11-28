# -*- coding: utf-8 -*-
"""Sverige / gymnasiet: Kemi nivå 1 och nivå 2（Gy25, ämnesplanen i kemi, KEMI）"""
import math
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"
MM = [("H₂O", "vatten", 18.0), ("CO₂", "koldioxid", 44.0), ("NaCl", "natriumklorid", 58.5), ("C₆H₁₂O₆", "glukos", 180.0), ("CH₄", "metan", 16.0),
      ("NH₃", "ammoniak", 17.0), ("CaCO₃", "kalciumkarbonat", 100.1), ("NaOH", "natriumhydroxid", 40.0), ("H₂SO₄", "svavelsyra", 98.1), ("O₂", "syrgas", 32.0),
      ("C₂H₅OH", "etanol", 46.1), ("HCl", "väteklorid", 36.5)]


def lg(x):
    return math.log10(x)


def f_mol(R):
    k = R.choice(["M", "n", "m", "N", "c", "spad"])
    f, nm, M = R.choice(MM)
    if k == "M":
        w = [x for _, _, x in MM if abs(x - M) > 1]
        return it("Vilken molmassa har %s (%s)?" % (nm, f), num(M) + " g/mol", [num(x) + " g/mol" for x in R.sample(w, 3)], "Summera atommassorna i %s: %s g/mol." % (f, num(M)))
    if k == "n":
        m = R.choice([9, 18, 36, 4.4, 88, 117, 50, 25, 100, 10])
        return nq("Hur stor substansmängd är %s g %s (M = %s g/mol)?" % (num(m), nm, num(M)), m / M, [m * M, M / m, m / M * 10, m / M / 2], "mol",
                  "n = m/M = %s ÷ %s = %s mol." % (num(m), num(M), num(m / M)))
    if k == "m":
        n = R.choice([0.1, 0.25, 0.5, 2, 1.5, 0.02, 3])
        return nq("Vilken massa har %s mol %s (M = %s g/mol)?" % (num(n), nm, num(M)), n * M, [n / M, M / n, n * M * 10, n + M], "g", "m = nM = %s · %s = %s g." % (num(n), num(M), num(n * M)))
    if k == "N":
        n = R.choice([0.5, 1, 2, 0.1, 3, 0.01])
        return nq("Hur många molekyler finns i %s mol? (N_A = 6,02 · 10²³ mol⁻¹)" % num(n), n * 6.02e23, [6.02e23 / n, n * 6.02e22, n * 6.02e24, 6.02e23], "",
                  "N = n · N_A = %s · 6,02 · 10²³ = %s." % (num(n), num(n * 6.02e23)))
    if k == "c":
        n, V = R.choice([(0.5, 0.25), (0.1, 0.5), (0.2, 2), (1.5, 0.75), (0.05, 0.1), (0.3, 1.5)])
        return nq("%s mol löses till %s dm³ lösning. Vilken koncentration får lösningen?" % (num(n), num(V)), n / V, [n * V, V / n, n / V / 10, n + V], "mol/dm³",
                  "c = n/V = %s ÷ %s = %s mol/dm³." % (num(n), num(V), num(n / V)))
    c1, V1, V2 = R.choice([(2, 0.05, 0.5), (1, 0.1, 0.25), (6, 0.01, 0.3), (0.5, 0.2, 1), (3, 0.025, 0.15)])
    return nq("%s dm³ av en lösning med koncentrationen %s mol/dm³ späds till %s dm³. Vilken blir koncentrationen?" % (num(V1), num(c1), num(V2)), c1 * V1 / V2, [c1 * V2 / V1, c1, c1 * V1, c1 / V2], "mol/dm³",
              "c₁V₁ = c₂V₂: c₂ = %s · %s ÷ %s = %s mol/dm³." % (num(c1), num(V1), num(V2), num(c1 * V1 / V2)))


def f_stoch(R):
    k = R.choice(["kvot", "massa", "begr", "gas", "utbyte"])
    if k == "kvot":
        eq, a, b, na, nb = R.choice([("2 H₂ + O₂ → 2 H₂O", 2, 2, "vätgas", "vatten"), ("CH₄ + 2 O₂ → CO₂ + 2 H₂O", 1, 2, "metan", "vatten"), ("N₂ + 3 H₂ → 2 NH₃", 3, 2, "vätgas", "ammoniak"),
                                     ("2 Mg + O₂ → 2 MgO", 2, 2, "magnesium", "magnesiumoxid"), ("C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O", 1, 3, "propan", "koldioxid"), ("2 Al + 3 Cl₂ → 2 AlCl₃", 3, 2, "klorgas", "aluminiumklorid")])
        n = R.choice([1, 2, 3, 0.5, 6, 1.5])
        ans = n * b / a
        return nq("Reaktionsformel: %s. Hur många mol %s bildas av %s mol %s?" % (eq, nb, num(n), na), ans, [n, n * a / b, n * a * b, ans * 2], "mol",
                  "%s och %s reagerar i molförhållandet %d:%d. Det ger %s · %d/%d = %s mol." % (na[0].upper() + na[1:], nb, a, b, num(n), b, a, num(ans)))
    if k == "massa":
        m = R.choice([10, 20, 50, 100, 5, 25])
        ans = m / 100.1 * 44.0
        return nq("Kalciumkarbonat sönderdelas: CaCO₃ → CaO + CO₂. Hur många gram koldioxid bildas av %d g CaCO₃? (M: 100,1 och 44,0 g/mol)" % m, ans, [m, m * 44 / 56.1, m / 44, m - ans], "g",
                  "n = %d/100,1 = %s mol. m(CO₂) = %s · 44,0 = %s g." % (m, num(m / 100.1), num(m / 100.1), num(ans)))
    if k == "begr":
        nH, nO = R.choice([(4, 1), (2, 2), (6, 2), (3, 3), (1, 1), (5, 1)])
        prod = min(nH, 2 * nO)
        lim = "vätgas" if nH < 2 * nO else ("syrgas" if nH > 2 * nO else "ingen, båda tar slut samtidigt")
        return it("2 H₂ + O₂ → 2 H₂O. Du har %d mol H₂ och %d mol O₂. Vilket ämne är begränsande?" % (nH, nO), lim,
                  [x for x in ["vätgas", "syrgas", "ingen, båda tar slut samtidigt", "vatten"] if x != lim],
                  "Det behövs 2 mol H₂ per mol O₂. %d mol O₂ kräver %d mol H₂. Det bildas %d mol vatten." % (nO, 2 * nO, prod))
    if k == "gas":
        n = R.choice([0.5, 1, 2, 0.25, 3, 0.1])
        return nq("Vilken volym har %s mol gas vid rumstemperatur och normalt tryck? (molvolym 24,5 dm³/mol)" % num(n), n * 24.5, [24.5 / n, n * 22.4, n, n * 24.5 * 2], "dm³",
                  "V = n · V_m = %s · 24,5 = %s dm³." % (num(n), num(n * 24.5)))
    teo, fakt = R.choice([(50, 40), (20, 18), (80, 60), (12, 9), (200, 150), (36, 30)])
    return nq("Det teoretiska utbytet är %s g men du får %s g. Vilket är utbytet i procent?" % (num(teo), num(fakt)), 100 * fakt / teo, [fakt / teo, 100 * teo / fakt, teo - fakt, 100 - 100 * fakt / teo], "%",
              "Utbyte = %s ÷ %s = %s %%." % (num(fakt), num(teo), num(100 * fakt / teo)))


def f_ph(R):
    k = R.choice(["ph", "h", "oh", "titr", "pOH"])
    if k == "ph":
        c = R.choice([0.1, 0.01, 0.001, 0.05, 0.02, 0.5])
        return nq("Vilket pH har saltsyra med koncentrationen %s mol/dm³? (HCl protolyseras fullständigt)" % num(c), -lg(c), [lg(c), c * 14, 14 + lg(c), -lg(c) + 1], "",
                  "pH = −lg[H₃O⁺] = −lg %s = %s." % (num(c), num(-lg(c))), neg=True)
    if k == "h":
        p = R.choice([1, 2, 3, 4, 5, 2.5, 3.5])
        return nq("En lösning har pH %s. Vilken är oxoniumjonkoncentrationen?" % num(p), 10 ** -p, [10 ** p, p, 10 ** -(14 - p), 10 ** -p * 10], "mol/dm³",
                  "[H₃O⁺] = 10^(−pH) = 10^(−%s) = %s mol/dm³." % (num(p), num(10 ** -p)))
    if k == "oh":
        c = R.choice([0.1, 0.01, 0.001, 0.05, 0.2])
        p = 14 + lg(c)
        return nq("Vilket pH har natriumhydroxidlösning med koncentrationen %s mol/dm³ vid 25 °C?" % num(c), p, [-lg(c), 14 - p if 14 - p != p else 7, lg(c), p + 1], "",
                  "pOH = −lg %s = %s, pH = 14 − pOH = %s." % (num(c), num(-lg(c)), num(p)))
    if k == "pOH":
        p = R.choice([3, 5, 9, 11, 12, 2])
        return nq("En lösning har pH %d vid 25 °C. Vilket är pOH?" % p, 14 - p, [p, 7 - p if 7 - p > 0 else 7 + p, 14 + p, (14 - p) / 2], "", "pOH = 14 − pH = 14 − %d = %d." % (p, 14 - p))
    cb, Vb, Va = R.choice([(0.1, 20, 25), (0.2, 15, 30), (0.1, 12.5, 10), (0.05, 40, 20), (0.15, 10, 25), (0.1, 30, 15)])
    ca = cb * Vb / Va
    return nq("%s cm³ saltsyra titreras med %s mol/dm³ NaOH. Ekvivalenspunkten nås vid %s cm³. Vilken koncentration har saltsyran?" % (num(Va), num(cb), num(Vb)), ca, [cb * Va / Vb, cb, cb * Vb, ca * 2], "mol/dm³",
              "n(NaOH) = n(HCl): c = %s · %s ÷ %s = %s mol/dm³." % (num(cb), num(Vb), num(Va), num(ca)))


def f_redox(R):
    k = R.choice(["ox", "cell", "elektroner", "ox2"])
    if k == "ox":
        sp, ox = R.choice([("Fe i Fe₂O₃", "+III"), ("Mn i MnO₄⁻", "+VII"), ("S i SO₄²⁻", "+VI"), ("C i CO₂", "+IV"), ("N i NH₃", "−III"), ("Cl i ClO⁻", "+I"), ("Cr i Cr₂O₇²⁻", "+VI"), ("Cu i CuO", "+II")])
        w = [x for x in ["+I", "+II", "+III", "+IV", "+VI", "+VII", "−II", "−III", "0"] if x != ox]
        return it("Vilket oxidationstal har %s?" % sp, ox, R.sample(w, 3), "Syre har oxidationstalet −II och väte +I. Summan ska bli jonens laddning. %s: %s." % (sp, ox))
    if k == "cell":
        a, b = R.choice([(("Zn", -0.76), ("Cu", 0.34)), (("Mg", -2.37), ("Cu", 0.34)), (("Fe", -0.44), ("Ag", 0.80)), (("Zn", -0.76), ("Ag", 0.80)), (("Pb", -0.13), ("Cu", 0.34)), (("Al", -1.66), ("Ni", -0.26))])
        E = b[1] - a[1]
        return nq("En galvanisk cell byggs av %s/%s²⁺ (E° = %s V) och %s/%s-joner (E° = %s V). Vilken är cellens emk under standardförhållanden?" % (a[0], a[0], num(a[1]), b[0], b[0], num(b[1])), E,
                  [a[1] + b[1], abs(a[1]), b[1], E / 2], "V", "E = E°(katod) − E°(anod) = %s − (%s) = %s V." % (num(b[1]), num(a[1]), num(E)), neg=True)
    if k == "elektroner":
        r, n = R.choice([("Zn → Zn²⁺", 2), ("Al → Al³⁺", 3), ("Fe²⁺ → Fe³⁺", 1), ("Cl₂ → 2 Cl⁻", 2), ("O₂ → 2 O²⁻", 4), ("Cu²⁺ → Cu", 2)])
        return nq("Hur många elektroner överförs i delreaktionen %s?" % r, n, [n + 1, n * 2, 1 if n != 1 else 3, n + 2], "elektroner", "Laddningen ändras med %d, så %d elektroner." % (n, n))
    m = R.choice([("zink i kopparsulfatlösning", "zinken oxideras och koppar fälls ut"), ("koppar i silvernitratlösning", "kopparn oxideras och silver fälls ut"),
                  ("järn i kopparsulfatlösning", "järnet oxideras och koppar fälls ut"), ("koppar i zinksulfatlösning", "ingen reaktion"), ("silver i kopparsulfatlösning", "ingen reaktion"),
                  ("magnesium i saltsyra", "magnesiet oxideras och vätgas bildas")])
    w = [x for x in ["zinken oxideras och koppar fälls ut", "kopparn oxideras och silver fälls ut", "järnet oxideras och koppar fälls ut", "ingen reaktion", "magnesiet oxideras och vätgas bildas"] if x != m[1]]
    return it("Vad händer när man lägger %s?" % m[0], m[1], R.sample(w, 3), "En mer oädel metall oxideras och tränger undan joner av en ädlare metall. %s: %s." % (m[0][0].upper() + m[0][1:], m[1]))


def f_rate(R):
    k = R.choice(["hast", "K", "Kq", "ordn", "temp"])
    if k == "hast":
        c1, c2, t = R.choice([(0.8, 0.5, 30), (1.0, 0.6, 20), (0.5, 0.2, 60), (2.0, 1.4, 15), (0.12, 0.06, 40)])
        r = (c1 - c2) / t
        return nq("Koncentrationen av en reaktant sjunker från %s till %s mol/dm³ på %d s. Vilken är medelreaktionshastigheten?" % (num(c1), num(c2), t), r, [(c1 - c2) * t, c1 / t, c2 / t, r * 10], "mol/(dm³·s)",
                  "v = Δc/Δt = (%s − %s)/%d = %s mol/(dm³·s)." % (num(c1), num(c2), t, num(r)))
    if k == "K":
        a, b, c = R.choice([(0.2, 0.5, 0.4), (0.1, 0.1, 0.3), (0.4, 0.2, 0.8), (0.05, 0.2, 0.1), (0.3, 0.3, 0.9)])
        K = c / (a * b)
        return nq("För jämvikten A + B ⇌ C är [A] = %s, [B] = %s och [C] = %s mol/dm³. Beräkna jämviktskonstanten K." % (num(a), num(b), num(c)), K, [a * b / c, c / (a + b), c * a * b, K / 2], "dm³/mol",
                  "K = [C]/([A][B]) = %s/(%s · %s) = %s dm³/mol." % (num(c), num(a), num(b), num(K)))
    if k == "Kq":
        K, Q = R.choice([(10, 2), (0.5, 3), (4, 4), (100, 250), (0.01, 0.001), (25, 5)])
        ans = "reaktionen går åt höger" if Q < K else ("reaktionen går åt vänster" if Q > K else "systemet är i jämvikt")
        return it("Jämviktskonstanten är %s och reaktionskvoten Q är %s. Vad händer?" % (num(K), num(Q)), ans,
                  [x for x in ["reaktionen går åt höger", "reaktionen går åt vänster", "systemet är i jämvikt", "reaktionen stannar helt"] if x != ans],
                  "Q < K: mer produkt bildas. Q > K: mer reaktant bildas. Q = K: jämvikt. Här: %s." % ans)
    if k == "ordn":
        n, f = R.choice([(1, 2), (2, 2), (1, 3), (2, 3), (0, 2), (2, 0.5)])
        ans = f ** n
        return nq("Reaktionen är av ordning %d med avseende på A. Hur många gånger ändras hastigheten om [A] ändras med faktorn %s?" % (n, num(f)), ans, [f, f * n if f * n != ans else f + n, f ** (n + 1), n], "gånger",
                  "v ∝ [A]^%d: %s^%d = %s." % (n, num(f), n, num(ans)))
    dT = R.choice([10, 20, 30, 40])
    ans = 2 ** (dT / 10)
    return nq("En tumregel säger att hastigheten fördubblas för varje 10 °C. Hur många gånger snabbare går reaktionen om temperaturen höjs %d °C?" % dT, ans, [dT / 10, 2 * dT / 10 if 2 * dT / 10 != ans else 3, dT / 5 + 1, ans * 2], "gånger",
              "%d °C är %d steg: 2^%d = %s." % (dT, dT // 10, dT // 10, num(ans)))


def f_buffer(R):
    k = R.choice(["hh", "pka", "ka", "svag"])
    if k == "hh":
        pKa, ratio = R.choice([(4.76, 1), (4.76, 10), (4.76, 0.1), (7.2, 1), (9.25, 2), (3.75, 0.5), (6.35, 10)])
        p = pKa + lg(ratio)
        return nq("En buffert har pKa = %s och förhållandet [A⁻]/[HA] = %s. Vilket pH har bufferten?" % (num(pKa), num(ratio)), p, [pKa - lg(ratio) if ratio != 1 else pKa + 1, pKa * ratio, 7, p + 1], "",
                  "pH = pKa + lg([A⁻]/[HA]) = %s + lg %s = %s." % (num(pKa), num(ratio), num(p)))
    if k == "pka":
        Ka = R.choice([1.8e-5, 6.3e-5, 1e-4, 4.3e-7, 5.6e-10, 1e-3])
        return nq("En syra har syrakonstanten Ka = %s mol/dm³. Vilket är pKa?" % num(Ka), -lg(Ka), [lg(Ka), 14 + lg(Ka), -lg(Ka) / 2, Ka * 1e5], "",
                  "pKa = −lg Ka = −lg %s = %s." % (num(Ka), num(-lg(Ka))))
    if k == "ka":
        pKa = R.choice([4.76, 3.75, 9.25, 6.35, 2.0, 10.33])
        return nq("En syra har pKa = %s. Vilket är Ka?" % num(pKa), 10 ** -pKa, [10 ** pKa, pKa, 10 ** -(14 - pKa), 10 ** -pKa * 10], "mol/dm³",
                  "Ka = 10^(−pKa) = %s mol/dm³." % num(10 ** -pKa))
    c, Ka = R.choice([(0.1, 1.8e-5), (0.01, 1.8e-5), (0.1, 6.3e-5), (1, 1.8e-5), (0.05, 1e-4)])
    h = math.sqrt(Ka * c)
    return nq("Beräkna pH i en %s mol/dm³ lösning av en svag syra med Ka = %s. (Anta [H₃O⁺] = √(Ka · c).)" % (num(c), num(Ka)), -lg(h), [-lg(c), -lg(Ka), -lg(Ka * c), -lg(h) / 2], "",
              "[H₃O⁺] = √(%s · %s) = %s, pH = %s." % (num(Ka), num(c), num(h), num(-lg(h))))


def f_thermo(R):
    k = R.choice(["q", "dh", "gibbs", "hess", "bind"])
    if k == "q":
        m, dT = R.choice([(200, 5), (100, 12), (500, 3), (250, 8), (150, 20), (50, 30)])
        q = 4.18 * m * dT
        return nq("När ett ämne löses i %d g vatten stiger temperaturen %d °C. Hur mycket energi frigjordes? (c = 4,18 J/(g·K))" % (m, dT), q, [4.18 * dT, m * dT, q / 1000, 4.18 * m], "J",
                  "q = cmΔT = 4,18 · %d · %d = %s J." % (m, dT, num(q)))
    if k == "dh":
        dH, n = R.choice([(-890, 2), (-286, 3), (-2220, 0.5), (-1370, 2), (+178, 2), (-394, 5)])
        return nq("ΔH = %s kJ per mol för en reaktion. Hur stor är entalpiändringen för %s mol?" % (num(dH), num(n)), dH * n, [dH / n, dH, dH * n * 2, -dH * n], "kJ",
                  "ΔH = %s · %s = %s kJ. Negativt tecken betyder exoterm." % (num(dH), num(n), num(dH * n)), neg=True)
    if k == "gibbs":
        dH, dS, T = R.choice([(-100, -0.2, 298), (50, 0.2, 298), (-50, 0.1, 298), (100, 0.1, 298), (40, 0.15, 400), (-120, -0.3, 500)])
        G_ = dH - T * dS
        return nq("Beräkna ΔG för en reaktion med ΔH = %s kJ/mol och ΔS = %s kJ/(mol·K) vid %d K." % (num(dH), num(dS), T), G_, [dH + T * dS, dH - dS, dH * T * dS, -G_], "kJ/mol",
                  "ΔG = ΔH − TΔS = %s − %d · (%s) = %s kJ/mol. Negativt ΔG betyder att reaktionen kan ske spontant." % (num(dH), T, num(dS), num(G_)), neg=True)
    if k == "hess":
        a, b = R.choice([(-394, 283), (-286, 44), (-110, -283), (-297, -99), (-242, -44)])
        return nq("Reaktion 1 har ΔH = %s kJ och reaktion 2 har ΔH = %s kJ. Vilket ΔH får summan av reaktionerna enligt Hess lag?" % (num(a), num(b)), a + b, [a - b, a * b, abs(a + b) if a + b < 0 else -(a + b), (a + b) / 2], "kJ",
                  "Hess lag: ΔH adderas. %s + (%s) = %s kJ." % (num(a), num(b), num(a + b)), neg=True)
    br, bild = R.choice([(436 + 243, 2 * 432), (2 * 436 + 498, 4 * 463), (945 + 3 * 436, 6 * 391), (413 * 4 + 2 * 498, 2 * 805 + 4 * 463)])
    dH = br - bild
    return nq("Att bryta bindningarna i reaktanterna kräver %s kJ och när produkternas bindningar bildas frigörs %s kJ. Vilket ΔH får reaktionen?" % (num(br), num(bild)), dH, [bild - br, br + bild, br, bild], "kJ",
              "ΔH = brutna − bildade = %s − %s = %s kJ." % (num(br), num(bild), num(dH)), neg=True)


def f_ana(R):
    k = R.choice(["lb", "rf", "ms", "konc", "fel"])
    if k == "lb":
        A, eps, l = R.choice([(0.5, 5000, 1), (0.25, 12500, 1), (0.8, 4000, 2), (0.3, 1500, 1), (1.2, 6000, 1)])
        c = A / (eps * l)
        return nq("Absorbansen är %s, molära absorptionskoefficienten %s dm³/(mol·cm) och kyvetten %d cm. Vilken koncentration har lösningen? (A = εcl)" % (num(A), num(eps), l), c,
                  [A * eps * l, eps / A, A / eps * 10, c * 2], "mol/dm³", "c = A/(εl) = %s/(%s · %d) = %s mol/dm³." % (num(A), num(eps), l, num(c)))
    if k == "rf":
        a, b = R.choice([(3, 6), (2.4, 8), (4.5, 9), (1.5, 6), (5, 8), (3.6, 9)])
        return nq("En fläck har vandrat %s cm och lösningsmedelsfronten %s cm. Vilket Rf-värde har ämnet?" % (num(a), num(b)), a / b, [b / a, a * b, b - a, a / b * 100], "",
                  "Rf = %s ÷ %s = %s." % (num(a), num(b), num(a / b)))
    if k == "ms":
        f, nm, M = R.choice(MM)
        w = [x for _, _, x in MM if abs(x - M) > 1]
        return it("I ett masspektrum syns molekyljonen (M⁺) vid m/z = %s. Vilket ämne kan det vara?" % num(round(M)), "%s (%s)" % (nm, f),
                  ["%s (%s)" % (n2, f2) for f2, n2, M2 in R.sample([x for x in MM if abs(x[2] - M) > 1], 3)], "Molekyljonens m/z motsvarar molmassan, cirka %s g/mol för %s." % (num(round(M)), f))
    if k == "konc":
        a1, c1, a2 = R.choice([(0.2, 0.01, 0.5), (0.4, 0.02, 0.1), (0.3, 0.005, 0.6), (0.15, 0.01, 0.45), (0.6, 0.03, 0.2)])
        c2 = c1 * a2 / a1
        return nq("En standardlösning på %s mol/dm³ ger absorbansen %s. Ett prov ger absorbansen %s. Vilken koncentration har provet?" % (num(c1), num(a1), num(a2)), c2, [c1 * a1 / a2, c1, a2 / a1, c2 * 10], "mol/dm³",
                  "Absorbansen är proportionell mot koncentrationen: c = %s · %s/%s = %s mol/dm³." % (num(c1), num(a2), num(a1), num(c2)))
    v = R.choice([("en våg som alltid visar 0,02 g för mycket", "ett systematiskt fel"), ("små slumpmässiga variationer i avläsningen av en byrett", "ett slumpmässigt fel"),
                  ("att alla mätvärden ligger nära varandra", "hög precision"), ("att medelvärdet ligger nära det sanna värdet", "hög noggrannhet"),
                  ("den lägsta halt en metod kan påvisa", "detektionsgräns")])
    w = [x for x in ["ett systematiskt fel", "ett slumpmässigt fel", "hög precision", "hög noggrannhet", "detektionsgräns"] if x != v[1]]
    return it("Vad kallas %s?" % v[0], v[1], R.sample(w, 3), "%s kallas %s." % (v[0][0].upper() + v[0][1:], v[1]))


def UNITS(grade):
    if grade == "kemi-1":
        return [
            H("K", "ME", "atombyggnad-och-kemisk-bindning", "Atombyggnad, periodiska systemet och kemisk bindning", "Kemisk bindning",
              "Periodiska systemet och trender, kemiska bindningar inom och mellan molekyler, och hur bindningarna förklarar ämnens egenskaper.",
              "elektronkonfiguration, elektronegativitet, jonbindning, kovalent bindning, metallbindning och intermolekylära krafter",
              "Bindningar förklarar egenskaper", "Elektronegativitetsskillnaden avgör bindningstypen. Vätebindningar ger vatten hög kokpunkt.",
              ["Atomer har elektroner i skal. Antalet valenselektroner bestämmer hur ämnet reagerar. Elektronegativiteten ökar åt höger och uppåt i periodiska systemet.",
               "Jonbindning bildas mellan metall och icke-metall, kovalent bindning när atomer delar elektronpar och metallbindning av fria elektroner mellan metalljoner.",
               "Mellan molekyler verkar dipol–dipolbindningar, vätebindningar och van der Waals-krafter. Starkare krafter mellan molekylerna ger högre kokpunkt."],
              [("Varför har vatten högre kokpunkt än metan?", ["Vatten bildar vätebindningar.", "Metan har bara svaga van der Waals-krafter."], "vätebindningarna mellan vattenmolekylerna är starka.")],
              [("Kokpunkten beror på bindningarna inne i molekylen.", "Vid kokning bryts bindningarna mellan molekylerna."), ("NaCl består av molekyler.", "NaCl är en jonförening i ett kristallgitter.")],
              [("Vad är elektronegativitet?", "En atoms förmåga att dra till sig elektroner i en bindning."), ("Varför leder metaller ström?", "De har fria elektroner som kan röra sig.")],
              [("Bindningstyp", [("NaCl", "jonbindning"), ("MgO", "jonbindning"), ("KBr", "jonbindning"), ("H₂O", "polär kovalent bindning"), ("NH₃", "polär kovalent bindning"),
                                 ("HCl", "polär kovalent bindning"), ("Cl₂", "opolär kovalent bindning"), ("CH₄", "opolär kovalent bindning"), ("Cu", "metallbindning"), ("Fe", "metallbindning")],
                "Vilken bindning finns i {k}?", "Vilket ämne har {v}?", (), True, "{k}: {v}"),
               ("Trender", [("atomradien", "minskar åt höger i en period"), ("elektronegativiteten", "ökar åt höger i en period"), ("joniseringsenergin", "ökar åt höger i en period"),
                            ("metallkaraktären", "ökar nedåt i en grupp"), ("ädelgasernas reaktivitet", "är mycket låg"), ("alkalimetallernas reaktivitet", "ökar nedåt i gruppen"),
                            ("halogenernas reaktivitet", "minskar nedåt i gruppen")],
                "Hur förändras {k}?", D),
               ("Krafter mellan molekyler", {"ämnena med vätebindningar": ["vatten", "etanol", "ammoniak", "ättiksyra", "fluorväte", "metanol"],
                                             "ämnena med bara van der Waals-krafter": ["metan", "hexan", "syrgas", "kvävgas", "jod", "koldioxid"]})],
              ["Elektronegativiteten ökar åt höger i en period.", "NaCl har jonbindning.", "Vatten bildar vätebindningar.", "Metaller har fria elektroner.", "Kokning bryter bindningar mellan molekyler.",
               "Klorgas har opolär kovalent bindning.", "Alkalimetallernas reaktivitet ökar nedåt i gruppen."],
              [("NaCl består av molekyler.", "NaCl är en jonförening."), ("Kokning bryter bindningarna inne i molekylen.", "Den bryter bindningar mellan molekylerna."), ("Metan bildar vätebindningar.", "Metan har bara van der Waals-krafter."),
               ("Atomradien ökar åt höger i en period.", "Den minskar."), ("Ädelgaser är mycket reaktiva.", "De är nästan inte reaktiva.")],
              "kemisk bindning", "matter"),

            H("K", "RJ", "substansmangd-och-stokiometri", "Substansmängd, molmassa och stökiometri", "Stökiometri",
              "Formler, substansmängdssamband, molmassa och begränsande reaktant. Massans och energins bevarande i kemiska reaktioner.",
              "mol, molmassa, Avogadros konstant, reaktionsformler, begränsande reaktant och utbyte",
              "n = m/M", "Reaktionsformelns koefficienter ger molförhållandet. Den begränsande reaktanten tar slut först.",
              ["En mol är 6,02 · 10²³ partiklar (Avogadros konstant). Molmassan M är massan av en mol, i g/mol.",
               "Substansmängd n = m/M. Koefficienterna i en balanserad reaktionsformel ger förhållandet mellan substansmängderna.",
               "Den reaktant som tar slut först kallas begränsande och avgör hur mycket produkt som bildas. Utbytet är verklig mängd delat med teoretisk mängd."],
              [("Hur många mol är 36 g vatten?", ["M(H₂O) = 18,0 g/mol.", "n = 36 ÷ 18,0 = 2,0."], "2,0 mol.")],
              [("Koefficienterna visar massförhållandet.", "De visar förhållandet mellan substansmängder (mol)."), ("Den reaktant det finns minst gram av är begränsande.", "Det avgörs av antalet mol och molförhållandet.")],
              [("Varför är utbytet ofta under 100 %?", "Förluster vid filtrering, sidoreaktioner och ofullständiga reaktioner."), ("Vad är molvolym?", "Volymen av en mol gas, cirka 24,5 dm³ vid rumstemperatur.")],
              [("Molmassor", [("H₂O", "18,0 g/mol"), ("CO₂", "44,0 g/mol"), ("NaCl", "58,5 g/mol"), ("CH₄", "16,0 g/mol"), ("NH₃", "17,0 g/mol"), ("O₂", "32,0 g/mol"), ("NaOH", "40,0 g/mol"),
                              ("C₆H₁₂O₆", "180 g/mol")],
                "Vilken molmassa har {k}?", "Vilket ämne har molmassan {v}?", (), True, "{k}: {v}"),
               ("Begrepp", [("substansmängd", "antal mol"), ("molmassa", "massan av en mol"), ("Avogadros konstant", "6,02 · 10²³ per mol"), ("begränsande reaktant", "tar slut först"),
                            ("överskott", "reaktant som blir kvar"), ("teoretiskt utbyte", "beräknad mängd produkt"), ("koefficient", "talet framför formeln i en reaktionsformel"), ("molvolym", "volymen av en mol gas")],
                "Vad betyder {k}?", D),
               ("Storheter och enheter", [("substansmängd", "mol"), ("molmassa", "g/mol"), ("massa", "g"), ("koncentration", "mol/dm³"), ("volym", "dm³"), ("molvolym", "dm³/mol")],
                "Vilken enhet används ofta för {k}?", "Vilken storhet har enheten {v}?", (), True, "{k}: {v}")],
              ["En mol är 6,02 · 10²³ partiklar.", "n = m/M.", "Koefficienterna ger molförhållandet.", "Den begränsande reaktanten tar slut först.", "Massan bevaras i kemiska reaktioner.",
               "Molmassan för vatten är 18,0 g/mol.", "Utbytet är ofta under 100 %."],
              [("Koefficienterna ger massförhållandet.", "De ger molförhållandet."), ("En mol är 1 000 partiklar.", "En mol är 6,02 · 10²³ partiklar."), ("n = M/m.", "n = m/M."),
               ("Massan ökar i en reaktion.", "Massan bevaras."), ("Molmassan för CO₂ är 28 g/mol.", "Den är 44,0 g/mol.")],
              "substansmängd", "matter", calc=f_stoch, s4="Räkna med stökiometri"),

            H("K", "RJ", "losningar-och-koncentration", "Lösningar och koncentration", "Koncentration",
              "Koncentrationer och substansmängdsberäkningar i lösningar. Spädning och beredning av lösningar.",
              "koncentration, spädning, löslighet, fällningsreaktioner och beredning av lösningar",
              "c = n/V", "Vid spädning är c₁V₁ = c₂V₂. Volymen anges i dm³.",
              ["Koncentration c = n/V anger hur många mol som finns per dm³ lösning.",
               "Vid spädning ändras inte substansmängden: c₁V₁ = c₂V₂.",
               "Löslighet beror på ämnet och temperaturen. Polära ämnen löser sig i polära lösningsmedel (lika löser lika). Vid fällning bildas ett svårlösligt salt."],
              [("Hur många mol NaCl finns i 0,5 dm³ av 0,2 mol/dm³?", ["n = c · V.", "0,2 · 0,5 = 0,1."], "0,1 mol.")],
              [("Volymen kan sättas in i cm³ i c = n/V.", "Räkna om till dm³: 250 cm³ = 0,250 dm³."), ("Vid spädning minskar substansmängden.", "Substansmängden är densamma; volymen ökar.")],
              [("Vad betyder lika löser lika?", "Polära ämnen löser sig i polära lösningsmedel, opolära i opolära."), ("Hur bereder man en lösning?", "Väg upp ämnet, lös i mindre vatten och späd till märket i en mätkolv.")],
              [("Löslighet", [("socker i vatten", "löser sig bra, båda är polära"), ("olja i vatten", "löser sig inte, olja är opolär"), ("jod i hexan", "löser sig, båda är opolära"),
                              ("NaCl i vatten", "löser sig, joner omges av vattenmolekyler"), ("silverklorid i vatten", "löser sig mycket dåligt"), ("etanol i vatten", "blandbara i alla proportioner")],
                "Hur löser sig {k}?", D),
               ("Begrepp", [("koncentration", "mol per dm³ lösning"), ("lösningsmedel", "ämnet som löser"), ("löst ämne", "ämnet som har löst sig"), ("mättad lösning", "inget mer kan lösa sig"),
                            ("fällning", "svårlösligt salt bildas"), ("mätkolv", "används för att späda till exakt volym"), ("spädning", "mer lösningsmedel tillsätts")],
                "Vad betyder {k}?", D),
               ("Fäller eller inte?", {"de som bildar en fällning": ["silvernitrat och natriumklorid", "bariumklorid och natriumsulfat", "blynitrat och kaliumjodid", "kalciumklorid och natriumkarbonat", "kopparsulfat och natriumhydroxid", "silvernitrat och kaliumbromid", "järn(III)klorid och natriumhydroxid"],
                                       "de som inte bildar någon fällning": ["natriumklorid och kaliumnitrat", "natriumsulfat och kaliumklorid", "kaliumnitrat och natriumnitrat", "natriumklorid och kaliumklorid", "ammoniumklorid och natriumnitrat", "kaliumklorid och natriumnitrat", "natriumsulfat och ammoniumnitrat"]})],
              ["c = n/V.", "Vid spädning gäller c₁V₁ = c₂V₂.", "Lika löser lika.", "Silverklorid är svårlösligt.", "250 cm³ är 0,250 dm³.", "Etanol och vatten är blandbara.",
               "Vid spädning ändras inte substansmängden."],
              [("Vid spädning minskar substansmängden.", "Den är oförändrad."), ("Olja löser sig i vatten.", "Olja är opolär och löser sig inte."), ("250 cm³ är 2,5 dm³.", "250 cm³ är 0,250 dm³."),
               ("c = V/n.", "c = n/V."), ("Silverklorid löser sig mycket bra i vatten.", "Det är svårlösligt.")],
              "lösningar", "matter", calc=f_mol, s4="Räkna med koncentration"),

            H("K", "RJ", "syror-baser-och-titrering", "Syror, baser, pH och titrering", "Syra–bas",
              "Syra–basreaktioner, pH, starka och svaga syror och baser, och titrering som kvantitativ analysmetod.",
              "protolys, pH, pOH, starka och svaga syror, neutralisation och titrering",
              "pH = −lg[H₃O⁺]", "En syra lämnar protoner, en bas tar upp. Vid ekvivalenspunkten har lika många mol reagerat.",
              ["Enligt Brønsted är en syra en protongivare och en bas en protontagare. Starka syror protolyseras fullständigt, svaga bara delvis.",
               "pH = −lg[H₃O⁺]. Vid 25 °C är pH + pOH = 14. En tiopotens ändring i koncentration ger en enhets ändring i pH.",
               "Vid titrering tillsätts en lösning med känd koncentration tills ekvivalenspunkten nås, ofta visat med en indikator. Då har syran och basen reagerat i rätt förhållande."],
              [("Vilket pH har 0,01 mol/dm³ HCl?", ["[H₃O⁺] = 0,01 = 10⁻².", "pH = −lg 10⁻² = 2."], "pH 2.")],
              [("En svag syra har alltid högt pH.", "Det beror också på koncentrationen."), ("Neutralisation ger alltid pH 7.", "En svag syra med stark bas ger basisk lösning vid ekvivalenspunkten.")],
              [("Vad är en indikator?", "En svag syra vars syra- och basform har olika färg."), ("Vad är en amfolyt?", "Ett ämne som kan vara både syra och bas, som vatten.")],
              [("Syror och baser", [("HCl", "stark syra"), ("HNO₃", "stark syra"), ("H₂SO₄", "stark syra"), ("CH₃COOH", "svag syra"), ("H₂CO₃", "svag syra"), ("NaOH", "stark bas"), ("KOH", "stark bas"),
                                    ("NH₃", "svag bas")],
                "Hur klassas {k}?", "Vilket ämne är en {v}?", (), True, "{k}: {v}"),
               ("Indikatorer", [("BTB", "gul i sur, blå i basisk lösning"), ("fenolftalein", "färglös i sur, rosa i basisk lösning"), ("metylorange", "röd i sur, gul i basisk lösning"),
                                ("lackmus", "röd i sur, blå i basisk lösning"), ("universalindikator", "visar ungefärligt pH med många färger")],
                "Hur skiftar {k}?", D),
               ("Begrepp", [("protolys", "överföring av en proton"), ("oxoniumjon", "H₃O⁺"), ("hydroxidjon", "OH⁻"), ("ekvivalenspunkt", "syra och bas har reagerat i rätt förhållande"),
                            ("byrett", "mäter tillsatt volym vid titrering"), ("amfolyt", "kan vara både syra och bas"), ("korresponderande bas", "det som blir kvar när syran lämnat en proton")],
                "Vad betyder {k}?", D)],
              ["pH = −lg[H₃O⁺].", "Starka syror protolyseras fullständigt.", "Vid 25 °C är pH + pOH = 14.", "Vatten är en amfolyt.", "Fenolftalein blir rosa i basisk lösning.",
               "En byrett används vid titrering.", "Ättiksyra är en svag syra."],
              [("Ättiksyra är en stark syra.", "Den är en svag syra."), ("pH + pOH = 7 vid 25 °C.", "Summan är 14."), ("Ett steg i pH är en faktor 2.", "Det är en faktor 10."),
               ("En bas lämnar protoner.", "En bas tar upp protoner."), ("Fenolftalein är rosa i sur lösning.", "Den är färglös i sur lösning.")],
              "syror och baser", "matter", calc=f_ph, s4="Räkna med pH och titrering"),

            H("K", "RJ", "redox-och-elektrokemi", "Redoxreaktioner och elektrokemi", "Redox",
              "Redoxreaktioner, oxidationstal och elektrokemi: galvaniska celler, elektrolys, batterier och korrosion.",
              "oxidation, reduktion, oxidationstal, spänningsserien, galvaniska celler och elektrolys",
              "Oxidation är elektronavgivning", "Den oädla metallen är anod och oxideras. Emk = E°(katod) − E°(anod).",
              ["Oxidation är när ett ämne avger elektroner, reduktion när det tar upp. Båda sker samtidigt i en redoxreaktion.",
               "Oxidationstal hjälper att hålla reda på elektronerna. Syre har oftast −II och väte +I.",
               "I en galvanisk cell sker en spontan redoxreaktion som ger ström. Anoden oxideras och katoden reduceras. Vid elektrolys driver en yttre spänning en reaktion som inte sker av sig själv."],
              [("Zink i kopparsulfatlösning. Vad oxideras?", ["Zink är oädlare än koppar.", "Zn → Zn²⁺ + 2 e⁻."], "zinken.")],
              [("Katoden oxideras i en galvanisk cell.", "Oxidation sker vid anoden."), ("Ädla metaller oxideras lättast.", "Oädla metaller oxideras lättast.")],
              [("Hur fungerar ett litiumjonbatteri?", "Litiumjoner vandrar mellan elektroderna när batteriet laddas ur och laddas."), ("Varför rostar järn snabbare med salt?", "Saltet gör vattnet ledande och påskyndar redoxreaktionen.")],
              [("Begrepp", [("oxidation", "avgivande av elektroner"), ("reduktion", "upptagande av elektroner"), ("oxidationsmedel", "tar upp elektroner och reduceras"), ("reduktionsmedel", "avger elektroner och oxideras"),
                            ("anod", "elektroden där oxidation sker"), ("katod", "elektroden där reduktion sker"), ("saltbrygga", "låter joner vandra mellan halvcellerna"), ("elektrolys", "en yttre spänning driver en redoxreaktion")],
                "Vad betyder {k}?", D),
               ("Standardpotentialer", [("Li/Li⁺", "−3,04 V"), ("Mg/Mg²⁺", "−2,37 V"), ("Zn/Zn²⁺", "−0,76 V"), ("Fe/Fe²⁺", "−0,44 V"), ("H₂/H⁺", "0 V"), ("Cu/Cu²⁺", "+0,34 V"),
                                        ("Ag/Ag⁺", "+0,80 V"), ("Au/Au³⁺", "+1,50 V")],
                "Vilken standardpotential har {k}?", "Vilket redoxpar har E° = {v}?", (), True, "{k}: {v}"),
               ("Tillämpningar", {"de galvaniska cellerna": ["ett alkaliskt batteri", "ett litiumjonbatteri som laddas ur", "en bränslecell", "Daniells cell", "ett blybatteri som laddas ur", "en citron med en zink- och en kopparelektrod", "en knappcell i en klocka"],
                                  "elektrolyserna": ["förkromning av en kran", "framställning av aluminium", "laddning av ett blybatteri", "rening av koppar", "framställning av klor ur saltvatten", "förgyllning av ett smycke", "framställning av vätgas ur vatten med el"]})],
              ["Oxidation är elektronavgivning.", "Anoden oxideras.", "Zink är oädlare än koppar.", "Syre har oftast oxidationstalet −II.", "Elektrolys kräver en yttre spänning.",
               "En saltbrygga låter joner vandra.", "Aluminium framställs genom elektrolys."],
              [("Reduktion är elektronavgivning.", "Reduktion är elektronupptagning."), ("Katoden oxideras.", "Anoden oxideras."), ("Koppar är oädlare än zink.", "Zink är oädlare."),
               ("Elektrolys sker spontant.", "Den drivs av en yttre spänning."), ("Ett reduktionsmedel tar upp elektroner.", "Det avger elektroner.")],
              "redox", "matter", calc=f_redox, s4="Räkna och resonera om redox"),

            H("K", "ME", "organisk-kemi-och-energi", "Organisk kemi och energi i reaktioner", "Organisk kemi",
              "Organiska ämnesklasser, som alkaner, alkoholer och karboxylsyror, och deras egenskaper. Endoterma och exoterma reaktioner.",
              "alkaner, alkener, alkoholer, karboxylsyror, estrar, isomeri och reaktionsentalpi",
              "Funktionella grupper ger egenskaper", "OH ger alkohol, COOH karboxylsyra. Exoterm reaktion: ΔH är negativ.",
              ["Alkaner, CₙH₂ₙ₊₂, har enkelbindningar. Alkener har en dubbelbindning och är mer reaktiva. Namnet anger antalet kolatomer: met-, et-, prop-, but-, pent-.",
               "Funktionella grupper ger ämnesklassen: hydroxylgrupp (–OH) i alkoholer, karboxylgrupp (–COOH) i karboxylsyror. En alkohol och en syra bildar en ester och vatten.",
               "Reaktioner som avger energi är exoterma (ΔH < 0), till exempel förbränning. Reaktioner som tar upp energi är endoterma (ΔH > 0)."],
              [("Vad heter alkoholen C₃H₇OH med OH på kol 1?", ["Tre kolatomer: prop-.", "Alkoholändelsen -ol."], "propan-1-ol.")],
              [("Isomerer har samma struktur.", "Isomerer har samma molekylformel men olika struktur."), ("Förbränning är endoterm.", "Förbränning är exoterm.")],
              [("Vad är en homolog serie?", "Ämnen där varje molekyl skiljer sig med en CH₂-grupp, som alkanerna."), ("Varför löser sig etanol i vatten men inte hexan?", "Etanol har en polär OH-grupp som bildar vätebindningar.")],
              [("Ämnesklasser", [("CH₃CH₂OH", "alkohol"), ("CH₃OH", "alkohol"), ("CH₃COOH", "karboxylsyra"), ("HCOOH", "karboxylsyra"), ("CH₃COOCH₃", "ester"), ("C₂H₆", "alkan"),
                                 ("C₃H₈", "alkan"), ("C₂H₄", "alken"), ("C₃H₆", "alken")],
                "Vilken ämnesklass hör {k} till?", "Vilken formel är en {v}?", (), True, "{k}: {v}"),
               ("Exoterm eller endoterm?", {"de exoterma processerna": ["förbränning av metan", "neutralisation", "cellandning", "rostning av järn", "kondensation av vattenånga", "stelning av vatten"],
                                            "de endoterma processerna": ["fotosyntes", "smältning av is", "avdunstning av vatten", "sönderdelning av kalksten", "upplösning av ammoniumnitrat i vatten", "kokning av vatten"]}),
               ("Begrepp", [("isomerer", "samma molekylformel men olika struktur"), ("homolog serie", "molekylerna skiljer sig med CH₂"), ("funktionell grupp", "atomgrupp som ger egenskaperna"),
                            ("mättat kolväte", "bara enkelbindningar"), ("omättat kolväte", "har dubbel- eller trippelbindningar"), ("förestring", "alkohol och syra bildar ester"), ("exoterm", "avger energi")],
                "Vad betyder {k}?", D)],
              ["Alkaner har bara enkelbindningar.", "Etanol är en alkohol.", "Förbränning är exoterm.", "Fotosyntes är endoterm.", "Isomerer har samma molekylformel.", "En ester bildas av alkohol och syra.",
               "Alkener har en dubbelbindning."],
              [("Förbränning är endoterm.", "Den är exoterm."), ("Isomerer har samma struktur.", "De har olika struktur."), ("Alkaner har dubbelbindningar.", "Alkaner har bara enkelbindningar."),
               ("Smältning av is är exoterm.", "Den är endoterm."), ("Ättiksyra är en alkohol.", "Ättiksyra är en karboxylsyra.")],
              "organisk kemi", "matter", calc=f_thermo, s4="Räkna med energi"),
        ]
    return [
        H("K", "RJ", "reaktionshastighet-och-mekanismer", "Reaktionshastighet och reaktionsmekanismer", "Reaktionshastighet",
          "Reaktionshastighet och faktorer som påverkar den. Reaktionsmekanismer som addition och substitution.",
          "hastighetsuttryck, aktiveringsenergi, katalysatorer, temperatur och reaktionsmekanismer",
          "Fler effektiva kollisioner ger snabbare reaktion", "Högre temperatur, koncentration och yta ökar hastigheten. Katalysatorer sänker aktiveringsenergin.",
          ["Reaktionshastigheten är koncentrationsändring per tidsenhet. Enligt kollisionsteorin måste partiklar kollidera med tillräcklig energi och rätt riktning.",
           "Hastigheten ökar med högre koncentration, temperatur och kontaktyta. En katalysator sänker aktiveringsenergin utan att förbrukas.",
           "Reaktionsmekanismen beskriver stegen i en reaktion. Vid addition tillförs atomer till en dubbelbindning, vid substitution byts en atom eller grupp ut."],
          [("Varför brinner trämjöl explosivt men inte en vedkubbe?", ["Trämjölet har enorm kontaktyta.", "Fler kollisioner med syre per sekund."], "den stora kontaktytan ger mycket snabb reaktion.")],
          [("En katalysator ändrar jämviktsläget.", "Den gör bara att jämvikten nås snabbare."), ("Alla kollisioner leder till reaktion.", "Bara kollisioner med tillräcklig energi och rätt riktning.")],
          [("Vad är aktiveringsenergi?", "Den minsta energi som krävs för att reaktionen ska starta."), ("Vad är ett hastighetsbestämmande steg?", "Det långsammaste steget i en mekanism.")],
          [("Påverkan", [("högre temperatur", "fler kollisioner har tillräcklig energi"), ("högre koncentration", "fler kollisioner per sekund"), ("finare fördelning", "större kontaktyta"),
                         ("katalysator", "lägre aktiveringsenergi"), ("inhibitor", "bromsar reaktionen"), ("lägre temperatur", "långsammare reaktion"), ("omrörning", "reaktanterna möts oftare")],
            "Hur påverkar {k} reaktionen?", D),
           ("Mekanismer", [("eten + brom → 1,2-dibrometan", "addition"), ("eten + väte → etan", "addition"), ("eten + vatten → etanol", "addition"), ("metan + klor → klormetan + väteklorid", "substitution"),
                           ("klormetan + hydroxidjon → metanol + kloridjon", "substitution"), ("etanol → eten + vatten", "eliminering"), ("2-brompropan → propen + vätebromid", "eliminering"),
                           ("många etenmolekyler → polyeten", "polymerisation")],
            "Vilken reaktionstyp är {k}?", "Vilken reaktion är en {v}?", (), True, "{k}: {v}"),
           ("Begrepp", [("aktiveringsenergi", "minsta energi för att reaktionen ska ske"), ("katalysator", "sänker aktiveringsenergin utan att förbrukas"), ("enzym", "biologisk katalysator"),
                        ("kollisionsteori", "partiklar måste krocka effektivt för att reagera"), ("reaktionsordning", "hur hastigheten beror på koncentrationen"), ("hastighetskonstant", "konstanten k i hastighetsuttrycket"),
                        ("intermediär", "kortlivat ämne i ett mellansteg")],
            "Vad betyder {k}?", D)],
          ["Högre temperatur ger snabbare reaktion.", "En katalysator förbrukas inte.", "Eten och brom reagerar genom addition.", "Enzymer är biologiska katalysatorer.", "Större kontaktyta ger snabbare reaktion.",
           "Det långsammaste steget bestämmer hastigheten.", "En katalysator sänker aktiveringsenergin."],
          [("En katalysator förbrukas i reaktionen.", "Den förbrukas inte."), ("Alla kollisioner ger reaktion.", "Bara effektiva kollisioner."), ("En katalysator flyttar jämvikten.", "Den ändrar inte jämviktsläget."),
           ("Lägre temperatur ger snabbare reaktion.", "Högre temperatur ger snabbare reaktion."), ("Metan och klor reagerar genom addition.", "Det är substitution.")],
          "reaktionshastighet", "matter", calc=f_rate, s4="Räkna med hastighet och jämvikt"),

        H("K", "RJ", "kemisk-jamvikt", "Kemisk jämvikt och jämviktskonstanter", "Jämvikt",
          "Jämvikter och jämviktskonstanter. Hur jämvikter påverkas av koncentration, tryck och temperatur. Tillämpningar i industrin.",
          "dynamisk jämvikt, jämviktskonstant, reaktionskvot och Le Chateliers princip",
          "Jämvikten motverkar förändringar", "Vid jämvikt går reaktionerna lika fort åt båda håll. K beror bara på temperaturen.",
          ["En kemisk jämvikt är dynamisk: reaktionen åt höger och åt vänster går lika fort, så koncentrationerna är konstanta.",
           "För aA + bB ⇌ cC + dD är K = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ). Om reaktionskvoten Q < K går reaktionen åt höger.",
           "Le Chateliers princip: om ett system i jämvikt störs förskjuts jämvikten så att störningen motverkas. K ändras bara av temperaturen."],
          [("N₂ + 3 H₂ ⇌ 2 NH₃ är exoterm. Gynnas ammoniak av högre temperatur?", ["Exoterm framåt betyder att värme är en produkt.", "Mer värme förskjuter åt vänster."], "nej, utbytet minskar men hastigheten ökar.")],
          [("Vid jämvikt har reaktionen stannat.", "Reaktionerna pågår men lika fort åt båda hållen."), ("Ändrad koncentration ändrar K.", "K ändras bara med temperaturen.")],
          [("Vad är Haber–Boschprocessen?", "Industriell framställning av ammoniak ur kväve och väte med katalysator och högt tryck."), ("Vad händer om man tar bort produkt?", "Jämvikten förskjuts åt höger och mer produkt bildas.")],
          [("Le Chatelier", [("att tillsätta mer reaktant", "jämvikten förskjuts åt höger"), ("att ta bort produkt", "jämvikten förskjuts åt höger"), ("att tillsätta mer produkt", "jämvikten förskjuts åt vänster"),
                             ("att höja trycket i N₂ + 3 H₂ ⇌ 2 NH₃", "jämvikten förskjuts åt höger"), ("att höja temperaturen i en exoterm reaktion", "jämvikten förskjuts åt vänster"),
                             ("att höja temperaturen i en endoterm reaktion", "jämvikten förskjuts åt höger"), ("att tillsätta en katalysator", "jämvikten nås snabbare men läget ändras inte")],
            "Vad händer vid {k}?", D),
           ("Begrepp", [("dynamisk jämvikt", "reaktionerna går lika fort åt båda hållen"), ("jämviktskonstant", "K, kvoten av koncentrationer vid jämvikt"), ("reaktionskvot", "Q, samma kvot när systemet inte är i jämvikt"),
                        ("Le Chateliers princip", "systemet motverkar en störning"), ("homogen jämvikt", "alla ämnen i samma fas"), ("heterogen jämvikt", "ämnen i olika faser"), ("löslighetsprodukt", "jämviktskonstant för ett svårlösligt salt")],
            "Vad betyder {k}?", D),
           ("Vad påverkar K?", {"det som ändrar K": ["höjd temperatur", "sänkt temperatur", "kylning av reaktionskärlet", "uppvärmning av reaktionskärlet", "att reaktionen körs vid en annan temperatur"],
                                "det som inte ändrar K": ["tillsatt reaktant", "borttagen produkt", "en katalysator", "ändrat tryck", "ändrad volym", "tillsatt produkt", "omrörning"]})],
          ["Vid jämvikt pågår reaktionerna åt båda håll.", "K beror bara på temperaturen.", "En katalysator ändrar inte jämviktsläget.", "Q < K betyder att reaktionen går åt höger.",
           "Le Chateliers princip beskriver hur jämvikter motverkar störningar.", "Borttagen produkt förskjuter jämvikten åt höger.", "Haber–Boschprocessen ger ammoniak."],
          [("Vid jämvikt har reaktionen stannat.", "Den pågår åt båda håll."), ("En katalysator ökar utbytet vid jämvikt.", "Den påverkar bara hastigheten."), ("K ändras om man tillsätter reaktant.", "Bara temperaturen ändrar K."),
           ("Q > K betyder att reaktionen går åt höger.", "Den går åt vänster."), ("Högre temperatur gynnar alltid produkterna.", "Det beror på om reaktionen är endoterm eller exoterm.")],
          "kemisk jämvikt", "matter", calc=f_rate, s4="Räkna med jämvikt"),

        H("K", "RJ", "syra-basjamvikt-och-buffert", "Syra–basjämvikter och buffertar", "Buffertar",
          "Syra–basjämvikter, syrakonstanter, buffertlösningar och pH-beräkningar.",
          "Ka, pKa, svaga syror, buffertar och buffertekvationen",
          "pH = pKa + lg([A⁻]/[HA])", "En buffert innehåller en svag syra och dess korresponderande bas och motverkar pH-ändringar.",
          ["För en svag syra HA ⇌ H⁺ + A⁻ är Ka = [H₃O⁺][A⁻]/[HA]. pKa = −lg Ka. Lägre pKa betyder starkare syra.",
           "pH i en svag syra kan uppskattas med [H₃O⁺] ≈ √(Ka · c).",
           "En buffert består av en svag syra och dess korresponderande bas. pH = pKa + lg([A⁻]/[HA]). Blodets buffert av kolsyra och vätekarbonat håller pH nära 7,4."],
          [("En buffert har lika mycket ättiksyra och acetat. pKa = 4,76. pH?", ["lg 1 = 0.", "pH = pKa."], "4,76.")],
          [("En buffert håller pH helt konstant.", "Den motverkar ändringar inom sin buffertkapacitet."), ("Hög Ka betyder svag syra.", "Hög Ka betyder starkare syra.")],
          [("Varför behöver blodet en buffert?", "Enzymerna fungerar bara inom ett smalt pH-intervall."), ("När är bufferten bäst?", "När pH ligger nära pKa, alltså när [HA] och [A⁻] är lika stora.")],
          [("Syror och pKa", [("saltsyra", "stark syra, protolyseras fullständigt"), ("vätesulfatjon", "pKa cirka 2"), ("myrsyra", "pKa cirka 3,75"), ("ättiksyra", "pKa cirka 4,76"),
                              ("kolsyra", "pKa cirka 6,35"), ("ammoniumjon", "pKa cirka 9,25"), ("vätekarbonatjon", "pKa cirka 10,3")],
            "Vad stämmer om {k}?", D),
           ("Buffertpar", [("ättiksyra", "acetatjon"), ("kolsyra", "vätekarbonatjon"), ("ammoniumjon", "ammoniak"), ("divätefosfatjon", "vätefosfatjon"), ("myrsyra", "formiatjon"), ("vätekarbonatjon", "karbonatjon")],
            "Vilken är den korresponderande basen till {k}?", "Vilken är den korresponderande syran till {v}?", (), True, "{k} och {v}"),
           ("Begrepp", [("Ka", "syrakonstant"), ("pKa", "minus logaritmen av syrakonstanten"), ("buffert", "motverkar pH-ändringar"), ("buffertkapacitet", "hur mycket syra eller bas bufferten tål"),
                        ("halvtitrerpunkt", "punkten där pH = pKa"), ("Kw", "vattnets jonprodukt, 1,0 · 10⁻¹⁴ vid 25 °C"), ("Kb", "baskonstant")],
            "Vad betyder {k}?", D)],
          ["Lägre pKa betyder starkare syra.", "En buffert motverkar pH-ändringar.", "Blodets pH är cirka 7,4.", "Vid halvtitrerpunkten är pH = pKa.", "Kw är 1,0 · 10⁻¹⁴ vid 25 °C.",
           "Ättiksyra och acetat bildar en buffert.", "En buffert fungerar bäst när pH är nära pKa."],
          [("Hög pKa betyder stark syra.", "Låg pKa betyder stark syra."), ("En buffert håller pH helt konstant oavsett mängd syra.", "Den har en begränsad kapacitet."), ("Blodets pH är cirka 5.", "Det är cirka 7,4."),
           ("Kw är 1,0 · 10⁻⁷ vid 25 °C.", "Kw är 1,0 · 10⁻¹⁴."), ("Saltsyra och klorid bildar en bra buffert.", "Saltsyra är stark, buffertar kräver en svag syra.")],
          "buffertar", "matter", calc=f_buffer, s4="Räkna med buffertar"),

        H("K", "ME", "termokemi-entalpi-och-gibbs", "Termokemi: entalpi, entropi och Gibbs fria energi", "Termokemi",
          "Materiens och energins bevarande med entalpiändringar, entropi och Gibbs fria energi. Hess lag och bindningsentalpier.",
          "ΔH, kalorimetri, Hess lag, bindningsentalpi, entropi och ΔG",
          "ΔG = ΔH − TΔS", "Negativ ΔG betyder att reaktionen kan ske spontant. Entalpier kan adderas enligt Hess lag.",
          ["Entalpiändringen ΔH är värmen som tas upp eller avges vid konstant tryck. Den kan mätas med kalorimetri: q = cmΔT.",
           "Hess lag: ΔH är oberoende av vägen, så entalpiändringar kan adderas. Med bindningsentalpier: ΔH = brutna bindningar − bildade bindningar.",
           "Entropi S beskriver oordning. Gibbs fria energi ΔG = ΔH − TΔS avgör om en reaktion är spontan: ΔG < 0 betyder spontan."],
          [("ΔH = −100 kJ/mol och ΔS = −0,2 kJ/(mol·K) vid 298 K. Spontan?", ["ΔG = −100 − 298 · (−0,2).", "= −100 + 59,6 = −40,4."], "ja, ΔG ≈ −40 kJ/mol.")],
          [("Alla exoterma reaktioner är spontana.", "ΔG avgör; entropin spelar också roll."), ("Att bryta bindningar frigör energi.", "Att bryta bindningar kräver energi.")],
          [("Varför löser sig ammoniumnitrat trots att det är endotermt?", "Entropin ökar så mycket att ΔG blir negativ."), ("Vad är standardbildningsentalpi?", "ΔH när en mol ämne bildas ur grundämnen i standardtillstånd.")],
          [("Begrepp", [("entalpi", "värmeinnehåll vid konstant tryck"), ("entropi", "mått på oordning"), ("Gibbs fria energi", "avgör om en reaktion är spontan"), ("kalorimeter", "mäter värme i en reaktion"),
                        ("Hess lag", "ΔH är oberoende av reaktionsvägen"), ("bindningsentalpi", "energi för att bryta en bindning"), ("exoterm", "ΔH är negativ"), ("endoterm", "ΔH är positiv")],
            "Vad betyder {k}?", D),
           ("Spontanitet", [("ΔH < 0 och ΔS > 0", "spontan vid alla temperaturer"), ("ΔH > 0 och ΔS < 0", "aldrig spontan"), ("ΔH < 0 och ΔS < 0", "spontan vid låg temperatur"),
                            ("ΔH > 0 och ΔS > 0", "spontan vid hög temperatur")],
            "När är en reaktion spontan om {k}?", "För vilka tecken är en reaktion {v}?", (), True, "{k}: {v}"),
           ("Entropin ökar eller minskar?", {"de processer där entropin ökar": ["is smälter", "vatten avdunstar", "ett salt löser sig", "en gas bildas ur ett fast ämne", "parfym sprids i ett rum", "vatten kokar", "kalksten sönderdelas till kalk och koldioxid"],
                                             "de processer där entropin minskar": ["vatten fryser", "ånga kondenserar", "gaser reagerar till färre gasmolekyler", "kristaller bildas ur en lösning", "proteiner veckas till en bestämd form", "is bildas på en sjö", "en polymer bildas av många monomerer"]})],
          ["ΔG < 0 betyder spontan reaktion.", "Att bryta bindningar kräver energi.", "Entropin ökar när is smälter.", "Hess lag säger att ΔH är oberoende av vägen.", "Exoterma reaktioner har negativ ΔH.",
           "ΔG = ΔH − TΔS.", "En reaktion med ΔH < 0 och ΔS > 0 är alltid spontan."],
          [("Alla exoterma reaktioner är spontana.", "ΔG avgör."), ("Att bryta bindningar frigör energi.", "Det kräver energi."), ("Entropin minskar när is smälter.", "Den ökar."),
           ("ΔG = ΔH + TΔS.", "ΔG = ΔH − TΔS."), ("Endoterma reaktioner har negativ ΔH.", "De har positiv ΔH.")],
          "termokemi", "energy", calc=f_thermo, s4="Räkna med entalpi och ΔG"),

        H("K", "LK", "livets-kemi", "Livets kemi: biomolekyler och metabolism", "Livets kemi",
          "Biomolekylers struktur och funktion: kolhydrater, lipider, proteiner och nukleinsyror. Metabolism på molekylär nivå.",
          "monosackarider, fetter, aminosyror, proteinstruktur, enzymer, DNA och ATP",
          "Struktur bestämmer funktion", "Proteiner byggs av aminosyror med peptidbindningar. Enzymer är proteiner som katalyserar.",
          ["Kolhydrater är byggda av monosackarider som glukos. Stärkelse och cellulosa är polysackarider av glukos med olika bindningar.",
           "Fetter (triglycerider) består av glycerol och tre fettsyror. Proteiner är kedjor av aminosyror sammanbundna med peptidbindningar och har primär-, sekundär-, tertiär- och kvartärstruktur.",
           "Enzymer är proteiner som katalyserar reaktioner i cellen. ATP lagrar energi. DNA och RNA är nukleinsyror byggda av nukleotider."],
          [("Vad bildas när två aminosyror binds ihop?", ["En peptidbindning bildas.", "Vatten avspaltas (kondensation)."], "en dipeptid och vatten.")],
          [("Stärkelse och cellulosa är samma ämne.", "Båda är av glukos men har olika bindningar och egenskaper."), ("Enzymer fungerar vid alla temperaturer.", "Hög värme denaturerar proteinet.")],
          [("Vad är en essentiell aminosyra?", "En aminosyra som kroppen inte kan bilda själv och måste få via maten."), ("Vad gör omättade fettsyror?", "De har dubbelbindningar och gör fettet flytande vid rumstemperatur.")],
          [("Biomolekyler", [("glukos", "monosackarid"), ("fruktos", "monosackarid"), ("sackaros", "disackarid"), ("laktos", "disackarid"), ("stärkelse", "polysackarid"), ("cellulosa", "polysackarid"),
                             ("triglycerid", "lipid"), ("kolesterol", "lipid"), ("hemoglobin", "protein"), ("amylas", "protein")],
            "Vilken typ av biomolekyl är {k}?", "Vilket ämne är en {v}?", (), True, "{k}: {v}"),
           ("Begrepp", [("peptidbindning", "binder ihop aminosyror"), ("denaturering", "proteinet förlorar sin form"), ("kondensation", "två molekyler binds och vatten avspaltas"), ("hydrolys", "en bindning bryts med vatten"),
                        ("aktivt säte", "den del av enzymet där substratet binder"), ("nukleotid", "byggsten i DNA och RNA"), ("ATP", "molekyl som lagrar energi i cellen"), ("triglycerid", "glycerol med tre fettsyror")],
            "Vad betyder {k}?", D),
           ("Proteinstruktur", [("primärstruktur", "ordningen av aminosyrorna"), ("sekundärstruktur", "α-helix och β-flak genom vätebindningar"), ("tertiärstruktur", "hela kedjans tredimensionella veckning"),
                                ("kvartärstruktur", "flera kedjor som sitter ihop"), ("disulfidbrygga", "kovalent bindning mellan två cysteiner"), ("denaturering", "strukturen förstörs av värme eller pH")],
            "Vad beskriver {k}?", D)],
          ["Stärkelse består av glukos.", "Proteiner byggs av aminosyror.", "Enzymer är proteiner.", "Hög temperatur kan denaturera enzymer.", "Fetter består av glycerol och fettsyror.",
           "DNA byggs av nukleotider.", "Vid kondensation avspaltas vatten."],
          [("Stärkelse och cellulosa har samma egenskaper.", "De har olika bindningar och egenskaper."), ("Enzymer är kolhydrater.", "Enzymer är proteiner."), ("Vid hydrolys bildas vatten.", "Vid hydrolys förbrukas vatten."),
           ("DNA byggs av aminosyror.", "DNA byggs av nukleotider."), ("Mättade fettsyror har många dubbelbindningar.", "Omättade fettsyror har dubbelbindningar.")],
          "livets kemi", "living-things-and-ecosystems"),

        H("K", "KA", "instrumentell-analys", "Kemisk analys med spektrofotometri och kromatografi", "Kemisk analys",
          "Analysmetoder som spektrofotometri, kromatografi och masspektrometri, och analys av prover och felkällor.",
          "Beer–Lamberts lag, kromatografi, masspektrometri, noggrannhet, precision och detektionsgräns",
          "A = εcl", "Absorbansen är proportionell mot koncentrationen. Kromatografi separerar, masspektrometri väger molekyler.",
          ["Vid spektrofotometri mäts hur mycket ljus en lösning absorberar. Enligt Beer–Lamberts lag är A = εcl, så absorbansen är proportionell mot koncentrationen.",
           "Kromatografi separerar ämnen efter hur de fördelas mellan en stationär och en mobil fas. Rf-värdet är ämnets sträcka delat med lösningsmedlets.",
           "Masspektrometri joniserar molekyler och sorterar jonerna efter massa per laddning (m/z). Noggrannhet anger hur nära det sanna värdet man ligger, precision hur nära varandra mätvärdena ligger."],
          [("En standard på 0,01 mol/dm³ har A = 0,20. Ett prov har A = 0,50. Koncentration?", ["A är proportionell mot c.", "0,01 · 0,50/0,20 = 0,025."], "0,025 mol/dm³.")],
          [("Hög precision betyder att resultatet är rätt.", "Precision är spridningen; noggrannhet är närheten till sanna värdet."), ("Rf kan vara större än 1.", "Ämnet kan inte vandra längre än lösningsmedelsfronten.")],
          [("Vad är en standardkurva?", "En graf med absorbans mot kända koncentrationer som används för att bestämma okända prover."), ("Vad är gaskromatografi?", "Kromatografi där den mobila fasen är en gas, ofta kopplad till masspektrometri.")],
          [("Metoder", [("spektrofotometri", "mäter ljusabsorption för att bestämma koncentration"), ("tunnskiktskromatografi", "separerar ämnen på en platta"), ("gaskromatografi", "separerar flyktiga ämnen i en kolonn"),
                        ("masspektrometri", "sorterar joner efter m/z"), ("titrering", "bestämmer koncentration med en lösning av känd halt"), ("IR-spektroskopi", "identifierar funktionella grupper"),
                        ("NMR-spektroskopi", "visar hur atomerna sitter i molekylen")],
            "Vad gör {k}?", D),
           ("Mätkvalitet", [("noggrannhet", "hur nära det sanna värdet resultatet ligger"), ("precision", "hur nära varandra mätvärdena ligger"), ("systematiskt fel", "fel som alltid går åt samma håll"),
                            ("slumpmässigt fel", "fel som varierar åt olika håll"), ("detektionsgräns", "lägsta halt som kan påvisas"), ("standardkurva", "kalibrering med kända koncentrationer"),
                            ("blankprov", "prov utan analyt för att nollställa")],
            "Vad betyder {k}?", D),
           ("Kvalitativ eller kvantitativ?", {"de kvalitativa analyserna": ["flamfärgning", "identifiering med masspektrum", "IR-spektrum av en okänd förening", "test med kalkvatten för koldioxid", "lackmuspapper", "fällningstest med silvernitrat för klorid", "tunnskiktskromatografi av bläck"],
                                              "de kvantitativa analyserna": ["titrering", "spektrofotometri med standardkurva", "gravimetri", "pH-mätning med pH-meter", "halten bly i vatten", "bestämning av alkoholhalten i vin", "mätning av järnhalten i ett kosttillskott"]})],
          ["Absorbansen är proportionell mot koncentrationen.", "Rf är alltid mellan 0 och 1.", "Masspektrometri sorterar joner efter m/z.", "Precision gäller spridningen.", "Ett systematiskt fel går alltid åt samma håll.",
           "IR-spektroskopi identifierar funktionella grupper.", "Titrering är en kvantitativ metod."],
          [("Rf kan vara större än 1.", "Rf är högst 1."), ("Hög precision betyder alltid rätt resultat.", "Det betyder liten spridning."), ("Absorbansen minskar med koncentrationen.", "Den ökar."),
           ("Ett slumpmässigt fel går alltid åt samma håll.", "Det gör ett systematiskt fel."), ("Flamfärgning är kvantitativ.", "Den är kvalitativ.")],
          "kemisk analys", "matter", calc=f_ana, s4="Räkna med analys"),
    ]
