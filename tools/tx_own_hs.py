# -*- coding: utf-8 -*-
"""Texas science, high school courses: self-made units for TEKS student expectations not covered by the reused units."""
import math
from tx_own import H, nq, num, it


def UNITS(grade):
    return {"biology": BIO, "chemistry": CHEM, "physics": PHYS, "earth-systems-science": ESS}[grade]()


# ------------------------------------------------------------ chemistry calculations
AM = {"H": 1.01, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Mg": 24.31, "S": 32.07, "Cl": 35.45, "Ca": 40.08, "Fe": 55.85, "K": 39.10}
CMP = [("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2}), ("NaCl", {"Na": 1, "Cl": 1}), ("CH₄", {"C": 1, "H": 4}), ("NH₃", {"N": 1, "H": 3}),
       ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}), ("MgO", {"Mg": 1, "O": 1}), ("Fe₂O₃", {"Fe": 2, "O": 3}), ("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}),
       ("SO₂", {"S": 1, "O": 2}), ("KCl", {"K": 1, "Cl": 1}), ("CaCl₂", {"Ca": 1, "Cl": 2})]
EMP = [("C₆H₁₂O₆", "CH₂O", 6), ("C₂H₄", "CH₂", 2), ("H₂O₂", "HO", 2), ("C₂H₆", "CH₃", 2), ("C₄H₁₀", "C₂H₅", 2), ("N₂O₄", "NO₂", 2),
       ("C₆H₆", "CH", 6), ("P₄O₁₀", "P₂O₅", 2), ("C₈H₁₈", "C₄H₉", 2), ("C₃H₆", "CH₂", 3)]


def c_percent(R):
    k = R.choice(["pct", "pct", "emp", "mm"])
    if k == "emp":
        mol, emp, n = R.choice(EMP)
        others = [e for m, e, _ in EMP if e != emp]
        return it("What is the empirical formula of %s?" % mol, emp, R.sample(sorted(set(others)), 3),
                  "Divide the subscripts of %s by their greatest common factor, %d, to get %s." % (mol, n, emp))
    f, comp = R.choice(CMP)
    m = sum(AM[e] * c for e, c in comp.items())
    if k == "mm":
        return nq("What is the molar mass of %s? (H 1.01, C 12.01, N 14.01, O 16.00, Na 22.99, Mg 24.31, S 32.07, Cl 35.45, Ca 40.08, Fe 55.85, K 39.10)" % f, m,
                  [m * 2, m / 2, sum(AM[e] for e in comp)], "g/mol", "Add the atomic masses: %s = %s g/mol." % (" + ".join("%d × %s" % (c, num(AM[e], 4)) for e, c in comp.items()), num(m, 4)), d=4)
    e = R.choice(sorted(comp))
    part = AM[e] * comp[e]
    p = 100 * part / m
    return nq("What percent of the mass of %s is %s? (molar mass of %s = %s g/mol, %s = %s g/mol)" % (f, e, f, num(m, 4), e, num(AM[e], 4)), p,
              [100 * AM[e] / m, 100 - p, 100 * comp[e] / sum(comp.values())], "%",
              "Percent = (%d × %s) ÷ %s × 100 = %s%%." % (comp[e], num(AM[e], 4), num(m, 4), num(p)))


def c_gas(R):
    k = R.choice(["boyle", "charles", "ideal", "dalton", "ktoc"])
    if k == "boyle":
        p1, v1 = R.choice([100, 150, 200, 300]), R.choice([2.0, 3.0, 4.0, 6.0])
        p2 = p1 * R.choice([2, 3, 4])
        v2 = p1 * v1 / p2
        return nq("A gas at %s kPa fills %s L. At constant temperature, the pressure rises to %s kPa. What is the new volume?" % (p1, num(v1), p2), v2,
                  [v1 * p2 / p1, v1, v1 + (p2 - p1) / 100], "L", "Boyle's law: P₁V₁ = P₂V₂, so V₂ = %s × %s ÷ %s = %s L." % (p1, num(v1), p2, num(v2)))
    if k == "charles":
        t1 = R.choice([200, 250, 300, 400])
        t2 = t1 * R.choice([1.5, 2, 3]) if t1 != 400 else 600
        v1 = R.choice([1.0, 2.0, 3.0, 5.0])
        v2 = v1 * t2 / t1
        return nq("A balloon holds %s L of gas at %s K. At constant pressure it is heated to %s K. What is the new volume?" % (num(v1), t1, num(t2)), v2,
                  [v1 * t1 / t2, v1 + (t2 - t1), v1], "L", "Charles's law: V₁/T₁ = V₂/T₂, so V₂ = %s × %s ÷ %s = %s L." % (num(v1), num(t2), t1, num(v2)))
    if k == "ideal":
        n = R.choice([0.5, 1.0, 2.0, 3.0])
        T = R.choice([273, 300, 350, 400])
        V = R.choice([10.0, 20.0, 25.0, 50.0])
        P = n * 8.31 * T / V
        return nq("What is the pressure of %s mol of an ideal gas at %s K in a %s L container? (R = 8.31 L·kPa/(mol·K))" % (num(n), T, num(V)), P,
                  [n * 8.31 * V / T, n * T / V, P / 2], "kPa", "PV = nRT, so P = nRT ÷ V = %s × 8.31 × %s ÷ %s = %s kPa." % (num(n), T, num(V), num(P)))
    if k == "dalton":
        ps = R.sample([10, 20, 25, 30, 40, 50, 60], 3)
        return nq("A mixture contains nitrogen at %d kPa, oxygen at %d kPa and argon at %d kPa. What is the total pressure?" % tuple(ps), sum(ps),
                  [max(ps), sum(ps) / 3, sum(ps) - min(ps)], "kPa", "Dalton's law: P(total) = %d + %d + %d = %d kPa." % (ps[0], ps[1], ps[2], sum(ps)))
    c = R.choice([0, 10, 25, 37, 50, 100, -20])
    return nq("Convert %s °C to kelvins." % num(c), c + 273, [c, 273 - c, c + 100], "K", "K = °C + 273 = %s + 273 = %d K." % (num(c), c + 273))


def c_molar(R):
    k = R.choice(["M", "mol", "dil", "vol"])
    if k == "M":
        n = R.choice([0.10, 0.25, 0.50, 1.0, 2.0])
        V = R.choice([0.25, 0.50, 1.0, 2.0])
        return nq("%s mol of NaCl is dissolved to make %s L of solution. What is the molarity?" % (num(n), num(V)), n / V,
                  [n * V, V / n, n], "M", "M = moles ÷ liters = %s ÷ %s = %s M." % (num(n), num(V), num(n / V)))
    if k == "mol":
        M = R.choice([0.10, 0.20, 0.50, 1.5, 2.0])
        V = R.choice([0.25, 0.50, 2.0, 3.0])
        return nq("How many moles of solute are in %s L of a %s M solution?" % (num(V), num(M)), M * V,
                  [M / V, V / M, M + V], "mol", "moles = M × L = %s × %s = %s mol." % (num(M), num(V), num(M * V)))
    if k == "vol":
        M = R.choice([0.10, 0.20, 0.25, 0.50])
        n = M * R.choice([2, 4, 5, 10])
        return nq("What volume of a %s M solution contains %s mol of solute?" % (num(M), num(n)), n / M,
                  [n * M, M / n, n], "L", "V = moles ÷ M = %s ÷ %s = %s L." % (num(n), num(M), num(n / M)))
    M1 = R.choice([1.0, 2.0, 3.0, 6.0, 12.0])
    V2 = R.choice([100, 250, 500, 1000])
    M2 = M1 / R.choice([2, 4, 5, 10])
    V1 = M2 * V2 / M1
    return nq("How many mL of %s M stock solution are needed to make %d mL of %s M solution?" % (num(M1), V2, num(M2)), V1,
              [M1 * V2 / M2, V2 - V1, M1 * M2 * V2 / 100], "mL", "M₁V₁ = M₂V₂, so V₁ = %s × %d ÷ %s = %s mL." % (num(M2), V2, num(M1), num(V1)))


def c_ph(R):
    k = R.choice(["ph", "ph", "conc", "acid"])
    e = R.choice([1, 2, 3, 4, 5, 9, 10, 11, 12, 13])
    if k == "ph":
        return nq("A solution has [H⁺] = 1 × 10⁻%s M. What is its pH?" % str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), e,
                  [14 - e, e + 1, e - 1 if e > 1 else 0.5], "", "pH = −log[H⁺] = −log(1 × 10⁻%d) = %d." % (e, e))
    if k == "conc":
        sup = str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
        wrong = ["1 × 10⁻%s M" % str(14 - e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), "1 × 10%s M" % sup, "%d M" % e]
        return it("A solution has a pH of %d. What is [H⁺]?" % e, "1 × 10⁻%s M" % sup, wrong, "[H⁺] = 10⁻ᵖᴴ = 1 × 10⁻%s M." % sup)
    lab = "acidic" if e < 7 else "basic"
    return it("A solution has [H⁺] = 1 × 10⁻%s M (pH %d). Is it acidic, basic or neutral?" % (str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), e),
              lab, ["basic" if e < 7 else "acidic", "neutral", "it depends on the volume"], "pH %d is %s 7, so the solution is %s." % (e, "below" if e < 7 else "above", lab))


def c_light(R):
    k = R.choice(["f", "lam", "E", "E"])
    c, h = 3.00e8, 6.63e-34
    lam_nm = R.choice([400, 450, 500, 550, 600, 650, 700])
    lam = lam_nm * 1e-9
    f = c / lam
    if k == "f":
        return nq("What is the frequency of light with a wavelength of %d nm (%s m)? (c = 3.00 × 10⁸ m/s)" % (lam_nm, num(lam)), f,
                  [lam / c, c * lam, f / 10], "Hz", "f = c ÷ λ = 3.00 × 10⁸ ÷ %s = %s Hz." % (num(lam), num(f)))
    if k == "lam":
        f2 = R.choice([5.0e14, 6.0e14, 7.5e14, 4.0e14, 1.0e15])
        return nq("What is the wavelength of light with a frequency of %s Hz? (c = 3.00 × 10⁸ m/s)" % num(f2), c / f2,
                  [f2 / c, c * f2, c / f2 * 10], "m", "λ = c ÷ f = 3.00 × 10⁸ ÷ %s = %s m." % (num(f2), num(c / f2)))
    f2 = R.choice([4.0e14, 5.0e14, 6.0e14, 7.5e14, 1.0e15, 1.5e15])
    return nq("What is the energy of one photon with a frequency of %s Hz? (h = 6.63 × 10⁻³⁴ J·s)" % num(f2), h * f2,
              [h / f2, f2 / h, h * f2 * 10], "J", "E = hf = 6.63 × 10⁻³⁴ × %s = %s J." % (num(f2), num(h * f2)))


# ------------------------------------------------------------ physics calculations
def c_vector(R):
    a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25)])
    k = R.choice(["mag", "same", "opp", "comp", "ang"])
    if k == "mag":
        return nq("A hiker walks %d km east and then %d km north. What is the size of her displacement?" % (a, b), c,
                  [a + b, abs(a - b), a * b / 2], "km", "√(%d² + %d²) = √%d = %d km." % (a, b, a * a + b * b, c))
    if k == "same":
        return nq("Two forces of %d N and %d N act in the same direction. What is the resultant?" % (a, b), a + b, [abs(b - a), c, a * b], "N",
                  "Vectors in the same direction add: %d + %d = %d N." % (a, b, a + b))
    if k == "opp":
        return nq("A force of %d N acts east and a force of %d N acts west. What is the size of the resultant?" % (b, a), b - a, [a + b, c, b], "N",
                  "Opposite vectors subtract: %d − %d = %d N east." % (b, a, b - a))
    if k == "comp":
        v = R.choice([10, 20, 30, 40])
        th = R.choice([30, 60])
        x = v * math.cos(math.radians(th))
        return nq("A velocity of %d m/s points %d° above the horizontal. What is its horizontal component? (cos %d° = %s)" % (v, th, th, num(math.cos(math.radians(th)), 3)), x,
                  [v * math.sin(math.radians(th)), v, v / 2 if th == 30 else v * 0.866], "m/s", "vₓ = v cos θ = %d × %s = %s m/s." % (v, num(math.cos(math.radians(th)), 3), num(x)))
    return it("Which of these is a vector quantity: %d m/s, %d m/s north, %d kg or %d s?" % (a, b, c, a), "%d m/s north" % b, ["%d m/s" % a, "%d kg" % c, "%d s" % a],
              "A vector has size and direction; only %d m/s north gives a direction." % b)


def c_proj(R):
    k = R.choice(["fall", "range", "ac", "fc", "vx"])
    g = 9.8
    if k in ("fall", "range"):
        t = R.choice([1.0, 2.0, 3.0])
        hgt = 0.5 * g * t * t
        v = R.choice([5, 8, 10, 15, 20])
        if k == "fall":
            return nq("A ball rolls off a table that is %s m high. How long does it take to hit the floor? (g = 9.8 m/s²)" % num(hgt), t,
                      [t * 2, hgt / g, math.sqrt(hgt / g)], "s", "t = √(2h ÷ g) = √(2 × %s ÷ 9.8) = %s s." % (num(hgt), num(t)))
        return nq("A ball is launched horizontally at %d m/s from a cliff and falls for %s s. How far from the cliff does it land?" % (v, num(t)), v * t,
                  [v / t, 0.5 * g * t * t, v * t * t], "m", "Horizontal distance = vₓ × t = %d × %s = %s m (horizontal speed stays constant)." % (v, num(t), num(v * t)))
    if k == "vx":
        v = R.choice([6, 12, 18, 25])
        return it("A package is dropped from a plane moving horizontally at %d m/s. Ignoring air resistance, what is its horizontal speed after 2 s?" % v,
                  "%d m/s" % v, ["0 m/s", "%d m/s" % (v + 20), "%s m/s" % num(v / 2)], "Gravity acts only vertically, so the horizontal speed stays %d m/s." % v)
    v = R.choice([2, 4, 5, 6, 10])
    r = R.choice([1, 2, 4, 5, 10])
    if v * v % r:
        return None
    if k == "ac":
        return nq("An object moves in a circle of radius %d m at %d m/s. What is its centripetal acceleration?" % (r, v), v * v / r,
                  [v / r, v * r, v * v * r], "m/s²", "a = v² ÷ r = %d² ÷ %d = %s m/s²." % (v, r, num(v * v / r)))
    m = R.choice([2, 5, 10, 50])
    return nq("A %d kg object moves in a circle of radius %d m at %d m/s. What centripetal force is needed?" % (m, r, v), m * v * v / r,
              [m * v / r, v * v / r, m * v * v * r], "N", "F = mv² ÷ r = %d × %d² ÷ %d = %s N." % (m, v, r, num(m * v * v / r)))


def c_circuit(R):
    k = R.choice(["I", "V", "R", "series", "parallel", "P"])
    if k == "I":
        V, Rr = R.choice([(12, 4), (9, 3), (6, 2), (12, 6), (120, 60), (24, 8)])
        return nq("A %d V battery is connected to a %d Ω resistor. What is the current?" % (V, Rr), V / Rr, [V * Rr, Rr / V, V + Rr], "A",
                  "I = V ÷ R = %d ÷ %d = %s A." % (V, Rr, num(V / Rr)))
    if k == "V":
        I, Rr = R.choice([(2, 5), (0.5, 10), (3, 4), (1.5, 6), (0.2, 50)])
        return nq("A current of %s A flows through a %d Ω resistor. What is the voltage across it?" % (num(I), Rr), I * Rr, [I / Rr, Rr / I, I + Rr], "V",
                  "V = IR = %s × %d = %s V." % (num(I), Rr, num(I * Rr)))
    if k == "R":
        V, I = R.choice([(12, 3), (9, 0.5), (6, 2), (120, 2), (24, 4)])
        return nq("A device draws %s A from a %d V source. What is its resistance?" % (num(I), V), V / I, [V * I, I / V, V - I], "Ω",
                  "R = V ÷ I = %d ÷ %s = %s Ω." % (V, num(I), num(V / I)))
    if k == "series":
        a, b, c = R.sample([2, 3, 4, 5, 6, 8, 10], 3)
        return nq("Resistors of %d Ω, %d Ω and %d Ω are connected in series. What is the total resistance?" % (a, b, c), a + b + c,
                  [1 / (1 / a + 1 / b + 1 / c), max(a, b, c), (a + b + c) / 3], "Ω", "In series, resistances add: %d + %d + %d = %d Ω." % (a, b, c, a + b + c))
    if k == "parallel":
        a, b = R.choice([(6, 3), (4, 4), (12, 6), (10, 10), (20, 5), (6, 12)])
        t = 1 / (1 / a + 1 / b)
        return nq("Two resistors of %d Ω and %d Ω are connected in parallel. What is the total resistance?" % (a, b), t, [a + b, (a + b) / 2, abs(a - b) or a * 2], "Ω",
                  "1/R = 1/%d + 1/%d, so R = %s Ω. The total is less than the smallest resistor." % (a, b, num(t)))
    V, I = R.choice([(120, 0.5), (12, 2), (9, 1.5), (240, 4), (6, 0.25)])
    return nq("A %d V appliance draws %s A. What is its power?" % (V, num(I)), V * I, [V / I, I / V, V + I], "W", "P = VI = %d × %s = %s W." % (V, num(I), num(V * I)))


def c_work(R):
    k = R.choice(["W", "P", "t", "lift", "none"])
    F = R.choice([10, 20, 25, 40, 50, 100, 150])
    d = R.choice([2, 3, 4, 5, 10])
    if k == "W":
        return nq("A student pushes a cart with a %d N force for %d m in the direction of the force. How much work is done?" % (F, d), F * d,
                  [F / d, F + d, d / F], "J", "W = Fd = %d × %d = %d J." % (F, d, F * d))
    if k == "P":
        t = R.choice([2, 4, 5, 10])
        return nq("A motor does %d J of work in %d s. What is its power?" % (F * d, t), F * d / t, [F * d * t, t / (F * d), F * d], "W",
                  "P = W ÷ t = %d ÷ %d = %s W." % (F * d, t, num(F * d / t)))
    if k == "t":
        Pw = R.choice([50, 100, 200, 500])
        W = Pw * R.choice([2, 4, 5, 10])
        return nq("How long does a %d W motor take to do %d J of work?" % (Pw, W), W / Pw, [W * Pw, Pw / W, W - Pw], "s", "t = W ÷ P = %d ÷ %d = %s s." % (W, Pw, num(W / Pw)))
    if k == "lift":
        m = R.choice([2, 5, 10, 20])
        h = R.choice([1, 2, 3, 5])
        return nq("How much work is done lifting a %d kg box straight up %d m at constant speed? (g = 9.8 m/s²)" % (m, h), m * 9.8 * h,
                  [m * h, m * 9.8 / h, m * 9.8], "J", "W = mgh = %d × 9.8 × %d = %s J." % (m, h, num(m * 9.8 * h)))
    return it("A waiter carries a %d N tray at constant height across a %d m room. How much work does he do on the tray (lifting force only)?" % (F, d),
              "0 J", ["%d J" % (F * d), "%d J" % F, "%s J" % num(F / d)], "The lifting force is vertical and the motion is horizontal, so no work is done by that force.")


def c_shm(R):
    k = R.choice(["Tf", "fT", "pend", "spring", "hooke"])
    if k == "Tf":
        f = R.choice([0.5, 2, 4, 5, 10, 20])
        return nq("A spring vibrates with a frequency of %s Hz. What is its period?" % num(f), 1 / f, [f, f * 2, 1 / (2 * f)], "s", "T = 1 ÷ f = 1 ÷ %s = %s s." % (num(f), num(1 / f)))
    if k == "fT":
        T = R.choice([0.1, 0.25, 0.5, 2, 4])
        return nq("A pendulum has a period of %s s. What is its frequency?" % num(T), 1 / T, [T, T * 2, 1 / (2 * T)], "Hz", "f = 1 ÷ T = 1 ÷ %s = %s Hz." % (num(T), num(1 / T)))
    if k == "pend":
        L = R.choice([0.25, 0.5, 1.0, 2.0, 4.0])
        T = 2 * math.pi * math.sqrt(L / 9.8)
        return nq("What is the period of a simple pendulum %s m long? (T = 2π√(L/g), g = 9.8 m/s²)" % num(L), T, [2 * math.pi * L / 9.8, math.sqrt(L / 9.8), T * 2], "s",
                  "T = 2π√(%s ÷ 9.8) = %s s." % (num(L), num(T)))
    if k == "spring":
        m = R.choice([0.5, 1.0, 2.0, 4.0])
        kk = R.choice([50, 100, 200, 400])
        T = 2 * math.pi * math.sqrt(m / kk)
        return nq("A %s kg mass hangs on a spring with k = %d N/m. What is the period of its oscillation? (T = 2π√(m/k))" % (num(m), kk), T,
                  [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk], "s", "T = 2π√(%s ÷ %d) = %s s." % (num(m), kk, num(T)))
    kk = R.choice([20, 50, 100, 200, 500])
    x = R.choice([0.02, 0.05, 0.1, 0.2])
    return nq("A spring with k = %d N/m is stretched %s m. What is the restoring force? (F = kx)" % (kk, num(x)), kk * x, [kk / x, x / kk, kk * x * x], "N",
              "F = kx = %d × %s = %s N." % (kk, num(x), num(kk * x)))


def c_optics(R):
    k = R.choice(["lens", "mag", "mirror", "malus"])
    if k == "lens":
        f, do = R.choice([(10, 15), (10, 20), (10, 30), (5, 10), (20, 30), (20, 60), (15, 30), (12, 36)])
        di = 1 / (1 / f - 1 / do)
        return nq("An object is %d cm from a convex lens with a focal length of %d cm. Where does the image form? (1/f = 1/dₒ + 1/dᵢ)" % (do, f), di,
                  [do - f, 1 / (1 / f + 1 / do), do + f], "cm", "1/dᵢ = 1/%d − 1/%d, so dᵢ = %s cm on the other side of the lens (a real image)." % (f, do, num(di)))
    if k == "mag":
        do, di = R.choice([(20, 20), (30, 15), (15, 30), (60, 30), (12, 36), (40, 10)])
        return nq("A convex lens forms a real image %d cm from the lens when the object is %d cm away. What is the size of the magnification?" % (di, do), di / do,
                  [do / di, di * do, di - do if di > do else do - di], "", "|M| = dᵢ ÷ dₒ = %d ÷ %d = %s." % (di, do, num(di / do)))
    if k == "mirror":
        d = R.choice([1, 2, 3, 5, 0.5])
        return nq("A person stands %s m in front of a plane mirror. How far is the person from their image?" % num(d), 2 * d, [d, d / 2, 4 * d], "m",
                  "The image is %s m behind the mirror, so the distance is %s + %s = %s m." % (num(d), num(d), num(d), num(2 * d)))
    I0 = R.choice([40, 80, 100, 120, 200])
    th, c2 = R.choice([(0, 1.0), (60, 0.25), (90, 0.0), (45, 0.5), (30, 0.75)])
    return nq("Polarized light of intensity %d W/m² passes through a polarizer turned %d° from the light's polarization. What intensity gets through? (Malus's law: I = I₀ cos² θ)" % (I0, th),
              I0 * c2, [I0 * math.cos(math.radians(th)), I0 * (1 - c2), I0 / 2 if c2 != 0.5 else I0], "W/m²",
              "I = %d × cos² %d° = %d × %s = %s W/m²." % (I0, th, I0, num(c2), num(I0 * c2))) if c2 > 0 else it(
        "Polarized light of intensity %d W/m² meets a polarizer turned 90° from its polarization. How much light gets through? (I = I₀ cos² θ)" % I0,
        "none (0 W/m²)", ["%d W/m²" % I0, "%d W/m²" % (I0 // 2), "%d W/m²" % (I0 // 4)], "cos 90° = 0, so I = 0: the polarizer blocks the light.")


# ------------------------------------------------------------ Earth science calculations
def c_dating(R):
    k = R.choice(["left", "age", "hl", "frac"])
    iso = R.choice([("carbon-14", 5730), ("potassium-40", 1.25e9), ("uranium-235", 7.04e8), ("rubidium-87", 4.9e10)])
    name, hl = iso
    n = R.choice([1, 2, 3, 4])
    if k == "left":
        m0 = R.choice([80, 160, 200, 400])
        return nq("A sample starts with %d g of %s. How much is left after %d half-lives?" % (m0, name, n), m0 / 2 ** n, [m0 / (2 * n), m0 - m0 / 2 ** n, m0 / 2 ** (n + 1)], "g",
                  "Each half-life halves the amount: %d ÷ 2^%d = %s g." % (m0, n, num(m0 / 2 ** n)))
    if k == "age":
        return nq("A rock has %s of its original %s left. Its half-life is %s years. How old is the rock?" % ({1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n], name, num(hl)), n * hl,
                  [hl, n * hl / 2, (n + 1) * hl], "years", "%s left means %d half-lives: %d × %s = %s years." % ({1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n], n, n, num(hl), num(n * hl)))
    if k == "frac":
        return it("What fraction of a radioactive isotope remains after %s?" % ("1 half-life" if n == 1 else "%d half-lives" % n), {1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n],
                  [x for x in ["1/2", "1/3", "1/4", "1/8", "1/16", "1/6"] if x != {1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n]][:3],
                  "After %s, (1/2)^%d = %s remains." % ("1 half-life" if n == 1 else "%d half-lives" % n, n, {1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n]))
    t = n * hl
    return nq("After %s years, %s of a sample of %s is left. What is its half-life?" % (num(t), {1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n], name), hl,
              [t, t * 2, t / (2 ** n)], "years", "%s left = %d half-lives, so half-life = %s ÷ %d = %s years." % ({1: "1/2", 2: "1/4", 3: "1/8", 4: "1/16"}[n], n, num(t), n, num(hl)))


def c_map(R):
    k = R.choice(["ci", "rise", "scale", "grad"])
    if k == "ci":
        ci = R.choice([10, 20, 25, 50, 100])
        n = R.choice([3, 4, 5, 6])
        base = R.choice([100, 200, 500, 1000])
        return nq("On a topographic map with a contour interval of %d ft, a hilltop is %d lines above the %s ft contour. About how high is the hilltop contour?" % (ci, n, num(base)),
                  base + ci * n, [base + n, base + ci, ci * n], "ft", "%s + %d × %d = %s ft." % (num(base), n, ci, num(base + ci * n)))
    if k == "rise":
        a, b = R.sample([200, 300, 400, 500, 600, 800, 1000, 1200], 2)
        return nq("Point A is at %s ft and point B is at %s ft on a topographic map. What is the difference in elevation?" % (num(a), num(b)), abs(a - b),
                  [a + b, (a + b) / 2, max(a, b)], "ft", "|%s − %s| = %s ft." % (num(a), num(b), num(abs(a - b))))
    if k == "scale":
        s = R.choice([(1, 2), (1, 5), (2, 10), (1, 0.5)])
        d = R.choice([2, 3, 4, 6, 8])
        km = d * s[1] / s[0]
        return nq("On a map, %d cm represents %s km. Two towns are %d cm apart on the map. How far apart are they?" % (s[0], num(s[1]), d), km, [d, d * s[0], km / 2, km * 2], "km",
                  "%d cm × (%s km ÷ %d cm) = %s km." % (d, num(s[1]), s[0], num(km)))
    rise = R.choice([100, 200, 300, 400])
    run = R.choice([1, 2, 4, 5])
    return nq("A trail rises %d m over a horizontal distance of %d km. What is the gradient?" % (rise, run), rise / run, [rise * run, run / rise * 1000, rise], "m/km",
              "Gradient = rise ÷ run = %d ÷ %d = %s m/km." % (rise, run, num(rise / run)))


# ------------------------------------------------------------ units
def BIO():
    return [
        H("Biological Structures, Functions, and Processes", "B.5B, B.5D", "prokaryotes-eukaryotes-and-viruses", "Prokaryotes, Eukaryotes and Viruses", "Prokaryotes, Eukaryotes and Viruses",
          "Compare the structures of prokaryotic and eukaryotic cells, including their complexity, and compare the structures of viruses to cells and explain how viruses spread and cause disease.",
          "nucleus, organelles, ribosomes, cell size, virus structure and viral replication",
          "Prokaryotes lack a nucleus; eukaryotes have one.",
          "Viruses are not cells: they are genetic material in a protein coat and can reproduce only inside a host cell.",
          "<p><b>Prokaryotic cells</b> (bacteria and archaea) are small (about 1-10 µm), have no nucleus and no membrane-bound organelles, and have a circular DNA molecule, ribosomes, a cell membrane and usually a cell wall.</p>"
          "<p><b>Eukaryotic cells</b> (plants, animals, fungi, protists) are larger (about 10-100 µm) and have a nucleus and membrane-bound organelles such as mitochondria. The endosymbiotic theory explains mitochondria and chloroplasts as engulfed prokaryotes.</p>"
          "<p><b>Viruses</b> are DNA or RNA inside a protein <b>capsid</b>, sometimes with an envelope. They have no ribosomes or metabolism. In the <b>lytic cycle</b> a virus makes copies and bursts the cell; in the <b>lysogenic cycle</b> its genes hide in the host DNA.</p>",
          [("A cell has ribosomes and DNA but no nucleus. What kind of cell is it?", ["Ribosomes are in all cells.", "No nucleus means prokaryotic."], "a prokaryotic cell"),
           ("Why do antibiotics not cure the flu?", ["Antibiotics target bacterial structures.", "Flu is caused by a virus, which has none of them."], "the flu is caused by a virus, not bacteria")],
          ["Thinking prokaryotes have no DNA. Their DNA is in the cytoplasm, in a region called the nucleoid.", "Calling a virus a living cell.",
           "Thinking only eukaryotes have ribosomes. All cells have them."],
          [("Why are viruses not considered living by many biologists?", "They cannot reproduce or carry out metabolism on their own; they need a host cell."),
           ("What evidence supports the endosymbiotic theory?", "Mitochondria and chloroplasts have their own circular DNA and ribosomes like bacteria and a double membrane.")],
          [("Which has it?", [("a nucleus", "eukaryotic cells only"), ("mitochondria", "eukaryotic cells only"), ("ribosomes", "both prokaryotic and eukaryotic cells"),
                              ("a cell membrane", "both prokaryotic and eukaryotic cells"), ("DNA", "both prokaryotic and eukaryotic cells"), ("a nucleoid region", "prokaryotic cells only"),
                              ("an endoplasmic reticulum", "eukaryotic cells only"), ("a protein capsid", "viruses only"), ("cytoplasm", "both prokaryotic and eukaryotic cells")],
            "Which have {k}?", "Which structure is found in {v}?"),
           ("Virus terms", [("capsid", "the protein coat of a virus"), ("envelope", "a lipid layer some viruses take from the host membrane"),
                            ("lytic cycle", "a virus copies itself and bursts the host cell"), ("lysogenic cycle", "viral DNA joins host DNA and is copied with it"),
                            ("host cell", "the cell a virus infects and uses to reproduce"), ("vaccine", "trains the immune system to recognize a pathogen"),
                            ("retrovirus", "an RNA virus that makes DNA with reverse transcriptase, such as HIV"), ("bacteriophage", "a virus that infects bacteria")],
            "What is a {k}?", "Which term is this: {v}?"),
           ("Sort them", {"a prokaryote": ["E. coli", "Streptococcus", "cyanobacteria", "Salmonella", "an archaean from a hot spring", "Lactobacillus"],
                          "a eukaryote": ["yeast", "an amoeba", "a human liver cell", "a mushroom", "an oak leaf cell", "Paramecium"],
                          "a virus": ["influenza", "HIV", "the measles virus", "a bacteriophage", "SARS-CoV-2", "the rabies virus"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Prokaryotic cells have no nucleus.", "Both prokaryotes and eukaryotes have ribosomes.", "Viruses can reproduce only inside a host cell.", "A capsid is made of protein.",
           "Eukaryotic cells are usually larger than prokaryotic cells.", "Antibiotics do not kill viruses.", "Mitochondria are found in eukaryotic cells.", "Bacteria are prokaryotes."],
          [("Prokaryotes have no DNA.", "Prokaryotes have DNA in a nucleoid region."), ("Viruses have their own ribosomes.", "Viruses use the host cell's ribosomes."),
           ("Antibiotics cure viral infections.", "Antibiotics act on bacteria, not viruses."), ("Eukaryotic cells lack membrane-bound organelles.", "Eukaryotic cells have them."),
           ("Viruses are larger than most bacteria.", "Most viruses are much smaller than bacteria."), ("Yeast is a prokaryote.", "Yeast is a eukaryotic fungus."),
           ("In the lysogenic cycle the cell bursts at once.", "That is the lytic cycle.")],
          "cells and viruses", "living-things-and-ecosystems"),

        H("Biological Structures, Functions, and Processes", "B.5C", "cell-membrane-transport", "Cell Membrane Transport", "Membrane Transport",
          "Investigate homeostasis through the cellular transport of molecules, including diffusion, osmosis and active transport.",
          "diffusion, osmosis, tonicity, facilitated diffusion, active transport, endocytosis and exocytosis",
          "Passive transport is free; active transport uses ATP.",
          "Water moves by osmosis toward the side with more solute. Pumps move substances against their concentration gradient.",
          "<p>The cell membrane is a selectively permeable phospholipid bilayer.</p><ul><li><b>Passive transport</b> (no energy): <b>diffusion</b> from high to low concentration, <b>facilitated diffusion</b> through channel or carrier proteins, and <b>osmosis</b> (diffusion of water).</li>"
          "<li><b>Active transport</b> uses ATP to move substances from low to high concentration, such as the sodium-potassium pump.</li><li><b>Endocytosis</b> brings large particles in; <b>exocytosis</b> sends materials out in vesicles.</li></ul>"
          "<p>Tonicity: in a <b>hypotonic</b> solution water enters the cell (animal cells can burst); in a <b>hypertonic</b> solution water leaves (cells shrink); in an <b>isotonic</b> solution there is no net movement.</p>",
          [("A red blood cell is placed in distilled water. What happens?", ["Distilled water is hypotonic to the cell.", "Water moves in by osmosis."], "it swells and may burst"),
           ("Glucose enters a cell through a carrier protein, down its gradient, without ATP. What process is this?", ["No energy, but a protein helps."], "facilitated diffusion")],
          ["Thinking water moves toward the side with less solute. It moves toward more solute.", "Thinking facilitated diffusion uses energy.",
           "Mixing up hypotonic and hypertonic."],
          [("Why do plant cells not burst in fresh water?", "The cell wall resists swelling, so the cell becomes firm (turgid) instead."),
           ("Why does salt kill garden slugs?", "Salt makes a hypertonic environment that pulls water out of their cells.")],
          [("Kinds of transport", [("diffusion", "particles move from high to low concentration with no energy"), ("osmosis", "water moves across a membrane"),
                                   ("facilitated diffusion", "a protein channel helps molecules move down their gradient"), ("active transport", "uses ATP to move substances against a gradient"),
                                   ("sodium-potassium pump", "pumps 3 Na⁺ out and 2 K⁺ in using ATP"), ("endocytosis", "the membrane surrounds a particle and brings it in"),
                                   ("exocytosis", "vesicles fuse with the membrane to release materials"), ("phagocytosis", "a white blood cell engulfs a bacterium")],
            "What happens in {k}?", "Which process is this: {v}?"),
           ("Tonicity", [("a hypotonic solution", "water enters the cell, which swells"), ("a hypertonic solution", "water leaves the cell, which shrinks"),
                         ("an isotonic solution", "no net movement of water"), ("a plant cell in fresh water", "becomes turgid but does not burst"),
                         ("a plant cell in salt water", "plasmolysis: the membrane pulls away from the wall"), ("a red blood cell in distilled water", "may swell and burst"),
                         ("a red blood cell in very salty water", "shrivels"), ("an IV saline drip", "isotonic, so blood cells keep their shape")],
            "What happens in {k}?", "Which situation causes this: {v}?"),
           ("Energy needed?", {"passive transport": ["diffusion of oxygen into a cell", "osmosis", "facilitated diffusion of glucose", "CO₂ leaving a cell", "water through aquaporins", "ions through open channels"],
                               "active transport": ["the sodium-potassium pump", "root cells taking in minerals from dilute soil", "endocytosis", "exocytosis", "proton pumps", "phagocytosis"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Diffusion moves particles from high to low concentration.", "Osmosis is the diffusion of water.", "Active transport uses ATP.", "Cells shrink in a hypertonic solution.",
           "Facilitated diffusion uses membrane proteins.", "The membrane is selectively permeable.", "Exocytosis releases materials from a cell.", "Membrane transport helps maintain homeostasis."],
          [("Facilitated diffusion uses ATP.", "Facilitated diffusion is passive."), ("Water moves toward the side with less solute.", "Water moves toward more solute."),
           ("Cells swell in a hypertonic solution.", "They shrink; they swell in a hypotonic solution."), ("Active transport moves substances only down a gradient.", "It can move them against a gradient."),
           ("The cell membrane lets everything through.", "It is selectively permeable."), ("Endocytosis releases materials from the cell.", "Exocytosis releases; endocytosis takes in."),
           ("Plant cells burst in fresh water.", "Their cell walls stop them from bursting.")],
          "membrane transport", "living-things-and-ecosystems"),

        H("Growth and Cell Differentiation", "B.6C", "cell-cycle-regulation-and-cancer", "Cell Cycle Regulation and Cancer", "Cell Cycle and Cancer",
          "Relate disruptions of the cell cycle to the development of diseases such as cancer.",
          "checkpoints, regulatory proteins, mutations, tumors and how treatments work",
          "Cancer is uncontrolled cell division.",
          "Checkpoints stop damaged cells from dividing. Mutations in genes that control the cell cycle let cells divide without control and form tumors.",
          "<p>The <b>cell cycle</b> (G₁, S, G₂ and mitosis) is controlled by <b>checkpoints</b> and regulatory proteins such as cyclins.</p>"
          "<ul><li><b>Proto-oncogenes</b> help cells divide; a mutated form (<b>oncogene</b>) acts like a stuck accelerator.</li><li><b>Tumor suppressor genes</b> such as p53 stop or repair damaged cells; losing them is like failed brakes.</li>"
          "<li><b>Cancer</b>: cells divide uncontrollably, form a <b>tumor</b>, and may spread (<b>metastasis</b>). Benign tumors stay in one place; malignant tumors invade other tissues.</li>"
          "<li>Risk factors include UV light, tobacco smoke and some viruses. Chemotherapy and radiation target rapidly dividing cells.</li></ul>",
          [("A mutation inactivates p53. Why can this lead to cancer?", ["p53 stops the cycle when DNA is damaged."], "damaged cells keep dividing"),
           ("Why does chemotherapy cause hair loss?", ["It targets cells that divide quickly.", "Hair follicle cells divide quickly too."], "it also harms fast-dividing healthy cells")],
          ["Thinking cancer is caused by one mutation. Usually several mutations build up.", "Thinking all tumors are cancer. Benign tumors do not spread.",
           "Mixing up oncogenes and tumor suppressor genes."],
          [("What does the G₁ checkpoint check?", "Whether the cell is large enough, has enough nutrients and has undamaged DNA before it copies its DNA."),
           ("What is metastasis?", "When cancer cells break away and spread through blood or lymph to form new tumors elsewhere.")],
          [("Cell cycle terms", [("G₁ checkpoint", "checks cell size, nutrients and DNA damage before DNA is copied"), ("G₂ checkpoint", "checks that DNA was copied correctly before mitosis"),
                                 ("M checkpoint", "checks that chromosomes are attached to spindle fibers"), ("cyclins", "proteins that rise and fall to drive the cell cycle"),
                                 ("p53", "a tumor suppressor protein that halts division when DNA is damaged"), ("apoptosis", "programmed cell death"),
                                 ("S phase", "DNA replication"), ("mitosis", "division of the nucleus")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Cancer terms", [("oncogene", "a mutated gene that pushes cells to divide"), ("tumor suppressor gene", "a gene that normally slows division or repairs DNA"),
                             ("benign tumor", "a mass that does not spread"), ("malignant tumor", "a mass that invades nearby tissue"), ("metastasis", "spread of cancer to other parts of the body"),
                             ("carcinogen", "a substance or agent that can cause cancer"), ("chemotherapy", "drugs that attack rapidly dividing cells"), ("biopsy", "removing tissue to test for cancer")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Raises or lowers risk?", {"a factor that raises cancer risk": ["UV light from tanning beds", "tobacco smoke", "asbestos", "HPV infection", "radon gas", "heavy alcohol use"],
                                       "a factor that lowers cancer risk": ["wearing sunscreen", "not smoking", "the HPV vaccine", "regular screening", "a diet rich in vegetables", "avoiding radon exposure"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Cancer is uncontrolled cell division.", "Checkpoints help stop damaged cells from dividing.", "p53 is a tumor suppressor.", "Benign tumors do not spread.",
           "Metastasis is the spread of cancer cells.", "UV light can damage DNA.", "Chemotherapy targets rapidly dividing cells.", "Several mutations usually build up before cancer forms."],
          [("All tumors are cancerous.", "Benign tumors are not cancer."), ("Oncogenes stop cell division.", "Oncogenes push cells to divide."), ("Cancer cells obey checkpoints.", "Cancer cells ignore checkpoints."),
           ("Apoptosis makes cells divide faster.", "Apoptosis is programmed cell death."), ("Cancer is always caused by one mutation.", "Usually many mutations are involved."),
           ("Sunscreen increases cancer risk.", "Sunscreen lowers skin cancer risk."), ("DNA is copied during mitosis.", "DNA is copied during S phase.")],
          "the cell cycle and cancer", "living-things-and-ecosystems"),

        H("Mechanisms of Genetics", "B.7C, B.7D", "mutations-and-molecular-technologies", "Mutations and Molecular Technologies", "Mutations and Biotechnology",
          "Identify and illustrate changes in DNA and evaluate their significance, and discuss molecular technologies such as polymerase chain reaction, gel electrophoresis and genetic engineering that are used in research.",
          "point and frameshift mutations, chromosome changes, PCR, gel electrophoresis and genetic engineering",
          "Mutations change DNA; some matter, some do not.",
          "Insertions and deletions shift the reading frame. PCR copies DNA, gels sort it by size, and genetic engineering moves genes.",
          "<p>A <b>mutation</b> is a change in the DNA sequence.</p><ul><li><b>Substitution</b>: one base replaced. It can be silent (same amino acid), missense (different amino acid) or nonsense (stop codon).</li>"
          "<li><b>Insertion</b> or <b>deletion</b> of bases not in multiples of three causes a <b>frameshift</b>, changing every codon after it.</li><li>Chromosome mutations: deletion, duplication, inversion, translocation, and nondisjunction (extra or missing chromosomes).</li></ul>"
          "<p><b>Molecular technologies</b>: <b>PCR</b> makes millions of copies of a DNA segment; <b>gel electrophoresis</b> separates DNA fragments by size (small fragments move farthest); <b>genetic engineering</b> inserts a gene into another organism, such as bacteria making human insulin.</p>",
          [("The sequence THE CAT ATE becomes THE CTA TE. What kind of mutation is this?", ["One letter was lost and the reading frame shifted."], "a deletion causing a frameshift"),
           ("In gel electrophoresis, which DNA fragments travel farthest?", ["DNA is negative and moves toward the positive end.", "Small pieces move more easily."], "the smallest fragments")],
          ["Thinking every mutation is harmful. Many are neutral and some are helpful.", "Thinking large DNA fragments move farthest in a gel.",
           "Thinking a substitution always changes the protein. Silent mutations do not."],
          [("Why is a frameshift usually worse than a substitution?", "It changes every codon after the mutation, so most of the protein is wrong."),
           ("How is genetic engineering used in medicine?", "Bacteria with the human insulin gene make insulin for people with diabetes; gene therapy is also being developed.")],
          [("Kinds of mutations", [("substitution", "one base is replaced by another"), ("silent mutation", "the codon changes but codes for the same amino acid"),
                                   ("missense mutation", "one amino acid is changed"), ("nonsense mutation", "a codon becomes a stop codon"),
                                   ("insertion", "one or more bases are added"), ("deletion", "one or more bases are removed"),
                                   ("frameshift", "the reading frame shifts after an insertion or deletion"), ("nondisjunction", "chromosomes fail to separate during meiosis"),
                                   ("translocation", "a piece of one chromosome attaches to another")],
            "What is a {k}?", "Which mutation is this: {v}?"),
           ("Technologies", [("PCR", "makes millions of copies of a DNA segment"), ("gel electrophoresis", "separates DNA fragments by size"), ("restriction enzyme", "cuts DNA at a specific sequence"),
                             ("plasmid", "a small ring of bacterial DNA used to carry genes"), ("genetic engineering", "changing an organism's DNA, often by adding a gene"),
                             ("CRISPR", "a tool that edits DNA at a chosen site"), ("DNA fingerprinting", "compares DNA band patterns to identify people"),
                             ("transgenic organism", "an organism with a gene from another species")],
            "What does {k} do or mean?", "Which technology is this: {v}?"),
           ("Examples", {"an example of a gene mutation": ["sickle cell anemia", "cystic fibrosis", "Tay-Sachs disease", "a silent DNA change", "a frameshift in a gene", "hemophilia"],
                         "an application of biotechnology": ["bacteria making human insulin", "insect-resistant Bt corn", "DNA evidence in a crime case", "paternity testing", "COVID-19 PCR tests", "golden rice with vitamin A"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["A mutation is a change in the DNA sequence.", "A frameshift changes all codons after it.", "Some mutations have no effect on the protein.", "PCR copies DNA.",
           "Small DNA fragments travel farthest in a gel.", "Restriction enzymes cut DNA at specific sequences.", "Bacteria can be engineered to make insulin.", "Nondisjunction can cause extra chromosomes."],
          [("All mutations are harmful.", "Many are neutral and some are helpful."), ("Large DNA fragments move farthest in a gel.", "Small fragments move farthest."),
           ("PCR cuts DNA into pieces.", "PCR copies DNA; restriction enzymes cut it."), ("A silent mutation changes the amino acid.", "A silent mutation codes for the same amino acid."),
           ("A deletion of three bases always causes a frameshift.", "Three bases remove one codon without shifting the frame."), ("DNA moves toward the negative end of a gel.", "DNA is negative and moves toward the positive end."),
           ("Genetic engineering can only be done in plants.", "It is done in bacteria, plants and animals.")],
          "mutations and biotechnology", "living-things-and-ecosystems"),

        H("Matter Cycling, Energy Flow, and Enzymes", "B.11B", "enzymes", "Enzymes", "Enzymes",
          "Investigate and explain the role of enzymes in facilitating cellular processes.",
          "active sites, activation energy, substrates and how temperature and pH affect enzymes",
          "Enzymes lower activation energy.",
          "Each enzyme fits a specific substrate at its active site. High temperature or the wrong pH changes its shape (denaturation) and stops it working.",
          "<p><b>Enzymes</b> are proteins that act as <b>catalysts</b>: they speed up reactions by lowering the <b>activation energy</b>, and they are not used up.</p>"
          "<ul><li>The <b>substrate</b> binds to the <b>active site</b>, which has a specific shape (lock-and-key, or induced fit).</li><li>Each enzyme has an <b>optimum</b> temperature and pH. Human enzymes work best near 37 °C; pepsin in the stomach works best near pH 2.</li>"
          "<li>Too much heat or the wrong pH <b>denatures</b> the enzyme: its shape changes and the substrate no longer fits.</li><li>Inhibitors can block the active site (competitive) or bind elsewhere (noncompetitive).</li></ul>",
          [("Amylase breaks down starch. What is the substrate?", ["The substrate is what the enzyme acts on."], "starch"),
           ("An enzyme is heated to 80 °C and stops working. Why?", ["Heat changes the protein's shape."], "it denatured and the active site lost its shape")],
          ["Thinking enzymes are used up in reactions.", "Thinking enzymes add energy. They lower the energy needed.", "Thinking higher temperature always speeds up an enzyme."],
          [("Why does an enzyme work on only one substrate?", "The active site has a specific shape that fits only certain molecules."),
           ("What happens to the rate as substrate increases?", "It rises until all active sites are busy, then levels off (saturation).")],
          [("Enzyme terms", [("enzyme", "a protein catalyst"), ("substrate", "the molecule an enzyme acts on"), ("active site", "the region where the substrate binds"),
                             ("activation energy", "the energy needed to start a reaction"), ("denaturation", "loss of an enzyme's shape"), ("product", "what the reaction makes"),
                             ("competitive inhibitor", "blocks the active site"), ("noncompetitive inhibitor", "binds elsewhere and changes the enzyme's shape"),
                             ("optimum", "the condition where an enzyme works best")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Enzymes and substrates", [("amylase", "starch"), ("lactase", "lactose"), ("protease", "proteins"), ("lipase", "fats"), ("catalase", "hydrogen peroxide"),
                                       ("pepsin", "proteins in the stomach"), ("DNA polymerase", "nucleotides for new DNA"), ("sucrase", "sucrose")],
            "Which substrate does {k} act on?", "Which enzyme acts on {v}?"),
           ("Effects on enzyme activity", {"a change that can denature an enzyme": ["very high temperature", "a strongly acidic pH for a blood enzyme", "boiling", "a strongly basic pH for pepsin", "heavy metal ions", "an extreme salt concentration"],
                                           "a change that can raise the reaction rate": ["warming toward the optimum temperature", "adding more substrate", "adding more enzyme", "moving to the optimum pH", "removing an inhibitor", "stirring the mixture"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Enzymes are proteins.", "Enzymes lower activation energy.", "Enzymes are not used up in reactions.", "High temperatures can denature enzymes.", "The substrate binds at the active site.",
           "Pepsin works best in acid.", "Each enzyme has an optimum pH.", "Lactase breaks down lactose."],
          [("Enzymes are used up in reactions.", "Enzymes can be used again."), ("Enzymes raise activation energy.", "Enzymes lower it."), ("Any substrate fits any enzyme.", "Active sites are specific."),
           ("Higher temperature always speeds up enzymes.", "Too much heat denatures them."), ("Enzymes are made of fats.", "Enzymes are proteins."), ("Amylase breaks down proteins.", "Amylase breaks down starch."),
           ("Denatured enzymes work faster.", "Denatured enzymes stop working.")],
          "enzymes", "living-things-and-ecosystems"),

        H("Multicellular Organism Systems", "B.12B", "plant-systems", "Plant Systems", "Plant Systems",
          "Explain how the interactions that occur among systems in plants facilitate transport, reproduction and response.",
          "roots, xylem and phloem, stomata, flowers and pollination, and plant hormones and tropisms",
          "Xylem carries water up; phloem carries sugar.",
          "Root, shoot and reproductive systems work together. Stomata control gas exchange, and hormones such as auxin drive growth responses.",
          "<p>A plant has a <b>root system</b> and a <b>shoot system</b> (stems, leaves, flowers).</p><ul><li><b>Transport</b>: <b>xylem</b> carries water and minerals up from the roots; <b>phloem</b> carries sugars from leaves to other parts. Transpiration through <b>stomata</b> pulls water up.</li>"
          "<li><b>Reproduction</b>: flowers have stamens (anther, filament) and pistils (stigma, style, ovary). Pollination leads to fertilization, seeds and fruit.</li>"
          "<li><b>Response</b>: hormones such as <b>auxin</b> cause <b>tropisms</b>: phototropism (toward light), gravitropism (roots down) and thigmotropism (vines coiling). Guard cells close stomata in drought.</li></ul>",
          [("A plant stem bends toward a window. What causes this?", ["Auxin builds up on the shaded side.", "Those cells grow longer."], "phototropism caused by auxin"),
           ("Which tissue carries sugar from the leaves to the roots?", ["Sugar moves down to be stored."], "phloem")],
          ["Mixing up xylem and phloem.", "Thinking stomata are only for water. They also let CO₂ in and O₂ out.", "Thinking pollination is the same as fertilization."],
          [("How do guard cells help a plant survive drought?", "They close the stomata to reduce water loss by transpiration."),
           ("How do the root and shoot systems depend on each other?", "Roots supply water and minerals to the shoots; leaves make sugar that feeds the roots.")],
          [("Plant structures", [("xylem", "carries water and minerals up from the roots"), ("phloem", "carries sugars through the plant"), ("stomata", "openings for gas exchange"),
                                 ("guard cells", "open and close the stomata"), ("root hairs", "increase surface area for absorbing water"), ("cuticle", "a waxy layer that reduces water loss"),
                                 ("anther", "makes pollen"), ("stigma", "the sticky tip that receives pollen"), ("ovary", "contains ovules and becomes the fruit")],
            "Which job fits the {k}?", "Which structure fits this description: {v}?"),
           ("Plant responses", [("phototropism", "growing toward light"), ("gravitropism", "roots growing down in response to gravity"), ("thigmotropism", "a vine coiling around a support when touched"),
                                ("auxin", "a hormone that causes cell elongation"), ("ethylene", "a gas hormone that ripens fruit"), ("abscisic acid", "a hormone that closes stomata in drought"),
                                ("gibberellin", "a hormone that promotes stem growth and seed germination"), ("dormancy", "a resting period, as in seeds or winter buds")],
            "What does the term {k} mean?", "Which response or hormone is this: {v}?"),
           ("Which system?", {"part of the shoot system": ["leaves", "stems", "flowers", "buds", "stomata", "fruits"],
                              "part of the root system": ["taproot", "root hairs", "root cap", "fibrous roots", "root nodules", "lateral roots"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Xylem carries water up from the roots.", "Phloem carries sugars.", "Stomata allow gas exchange.", "Auxin causes stems to bend toward light.", "The ovary becomes the fruit.",
           "Pollen is made in the anther.", "Guard cells can close stomata to save water.", "Roots and leaves depend on each other."],
          [("Phloem carries water up from the roots.", "Xylem carries water; phloem carries sugar."), ("Stomata only let water in.", "Stomata let CO₂ in and O₂ and water vapor out."),
           ("Roots grow upward because of gravity.", "Roots grow down in response to gravity."), ("Pollination and fertilization are the same thing.", "Pollination moves pollen; fertilization joins gametes."),
           ("The stigma makes pollen.", "The anther makes pollen."), ("Ethylene keeps fruit from ripening.", "Ethylene ripens fruit."), ("Plants cannot respond to their environment.", "Tropisms are plant responses.")],
          "plant systems", "living-things-and-ecosystems"),

        H("Interdependence within Environmental Systems", "B.13A, B.13C", "ecological-relationships-and-the-nitrogen-cycle", "Ecological Relationships and the Nitrogen Cycle", "Relationships and Nitrogen",
          "Investigate and evaluate how ecological relationships such as predation, parasitism, commensalism, mutualism and competition influence ecosystem stability, and explain the significance of the carbon and nitrogen cycles and the consequences of disrupting them.",
          "symbiosis, predation, competition, nitrogen fixation, nitrification, denitrification and fertilizer runoff",
          "Mutualism +/+, commensalism +/0, parasitism +/−.",
          "Bacteria fix nitrogen gas into forms plants can use. Too much fertilizer runoff causes algal blooms and dead zones.",
          "<p><b>Ecological relationships</b>: <b>predation</b> (one eats another), <b>competition</b> (both need the same resource), <b>mutualism</b> (both benefit), <b>commensalism</b> (one benefits, the other is unaffected), <b>parasitism</b> (one benefits, the host is harmed).</p>"
          "<p>The <b>nitrogen cycle</b>: air is 78% N₂, but most organisms cannot use it.</p><ul><li><b>Nitrogen fixation</b>: bacteria (some in root nodules of legumes) turn N₂ into ammonia; lightning also fixes nitrogen.</li>"
          "<li><b>Nitrification</b>: bacteria change ammonia into nitrites and nitrates that plants absorb.</li><li><b>Denitrification</b>: bacteria return nitrogen to the air as N₂.</li></ul>"
          "<p>Fertilizer runoff adds extra nitrogen to water, causing <b>eutrophication</b>: algal blooms use up oxygen, creating dead zones such as the one in the Gulf of Mexico.</p>",
          [("Clownfish live among sea anemones, and both benefit. What is the relationship?", ["Both partners gain."], "mutualism"),
           ("Why do farmers plant beans or clover to improve soil?", ["Legume root nodules hold nitrogen-fixing bacteria."], "they add usable nitrogen to the soil")],
          ["Mixing up commensalism and mutualism.", "Thinking plants take nitrogen gas straight from the air.", "Thinking more nutrients always help a lake."],
          [("What is a dead zone?", "An area of water with too little oxygen for most life, often caused by nutrient runoff and algal blooms."),
           ("How do predators keep ecosystems stable?", "They keep prey populations from growing too large and overusing plants or other resources.")],
          [("Relationships", [("mutualism", "both species benefit"), ("commensalism", "one benefits and the other is not affected"), ("parasitism", "one benefits and the host is harmed"),
                              ("predation", "one organism hunts and eats another"), ("competition", "organisms struggle for the same limited resource"), ("symbiosis", "a close, long-term relationship between species")],
            "What does the term {k} mean?", "Which relationship is this: {v}?"),
           ("Examples", [("bees and flowers", "mutualism"), ("clownfish and sea anemones", "mutualism"), ("legumes and nitrogen-fixing bacteria", "mutualism"),
                         ("barnacles on a whale", "commensalism"), ("cattle egrets following cattle", "commensalism"), ("ticks on a deer", "parasitism"),
                         ("tapeworms in an intestine", "parasitism"), ("a hawk eating a mouse", "predation"), ("two plants sharing limited water", "competition")],
            "What relationship is {k}?", "Which pair shows {v}?", (), "{k}: {v}"),
           ("Nitrogen cycle", [("nitrogen fixation", "bacteria change N₂ gas into ammonia"), ("nitrification", "bacteria change ammonia into nitrates"),
                               ("denitrification", "bacteria return N₂ gas to the air"), ("assimilation", "plants absorb nitrates to build proteins"),
                               ("ammonification", "decomposers release ammonia from dead matter"), ("lightning", "fixes some nitrogen in the atmosphere"),
                               ("eutrophication", "extra nutrients cause algal blooms and oxygen loss"), ("fertilizer runoff", "carries extra nitrates into rivers")],
            "What does the term {k} mean?", "Which process or term is this: {v}?")],
          ["In mutualism both species benefit.", "A tick on a deer is parasitism.", "Bacteria fix nitrogen gas into ammonia.", "Plants absorb nitrogen as nitrates.",
           "Fertilizer runoff can cause algal blooms.", "Denitrification returns nitrogen to the air.", "Predators help keep prey populations in check.", "Legumes host nitrogen-fixing bacteria."],
          [("Plants take nitrogen gas directly from the air.", "Bacteria must fix it first."), ("In commensalism both species are harmed.", "One benefits and the other is unaffected."),
           ("Parasitism benefits both species.", "The host is harmed."), ("More nitrogen in a lake always makes it healthier.", "Extra nitrogen can cause dead zones."),
           ("Denitrification adds nitrates to soil.", "Denitrification returns N₂ to the air."), ("Competition only happens between different species.", "Members of the same species compete too."),
           ("Bees and flowers are an example of parasitism.", "Bees and flowers show mutualism.")],
          "ecological relationships and nutrient cycles", "living-things-and-ecosystems"),
    ]


def CHEM():
    return [
        H("Atomic Theory", "C.6E", "electron-configurations-and-lewis-structures", "Electron Configurations and Lewis Structures", "Electron Configurations",
          "Express the arrangement of electrons in atoms of representative elements using electron configurations and Lewis valence electron dot structures.",
          "orbitals, filling order, valence electrons and electron dot diagrams",
          "Fill orbitals 1s, 2s, 2p, 3s, 3p, 4s, 3d …",
          "Valence electrons are in the outer shell. Representative elements have the same number as the last digit of their group number.",
          "<p>An <b>electron configuration</b> lists the orbitals and the electrons in each: oxygen (8 electrons) is <b>1s² 2s² 2p⁴</b>.</p>"
          "<ul><li>Filling order (Aufbau): 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p. An s orbital holds 2, a p sublevel 6 and a d sublevel 10 electrons.</li>"
          "<li><b>Valence electrons</b> are in the highest energy level. Groups 1, 2, 13-18 have 1, 2, 3-8 valence electrons (helium has 2).</li>"
          "<li>A <b>Lewis dot structure</b> shows the symbol with one dot per valence electron: N has 5 dots.</li></ul>",
          [("Write the electron configuration of sodium (11 electrons).", ["1s² 2s² 2p⁶ uses 10.", "One more goes in 3s."], "1s² 2s² 2p⁶ 3s¹"),
           ("How many dots go around Cl in its Lewis structure?", ["Chlorine is in group 17."], "7")],
          ["Filling 3d before 4s.", "Counting all electrons as valence electrons.", "Putting more than 2 electrons in one s orbital."],
          [("Why do elements in a group have similar properties?", "They have the same number of valence electrons, which take part in bonding."),
           ("What is the noble gas shortcut?", "Write the previous noble gas in brackets: sodium is [Ne] 3s¹.")],
          [("Configurations", [("H", "1s¹"), ("He", "1s²"), ("Li", "1s² 2s¹"), ("C", "1s² 2s² 2p²"), ("N", "1s² 2s² 2p³"), ("O", "1s² 2s² 2p⁴"), ("F", "1s² 2s² 2p⁵"),
                               ("Ne", "1s² 2s² 2p⁶"), ("Na", "1s² 2s² 2p⁶ 3s¹"), ("Mg", "1s² 2s² 2p⁶ 3s²"), ("Al", "1s² 2s² 2p⁶ 3s² 3p¹"), ("Cl", "1s² 2s² 2p⁶ 3s² 3p⁵")],
            "What is the electron configuration of {k}?", "Which element has the configuration {v}?"),
           ("Valence electrons", [("Na", "1"), ("K", "1"), ("Mg", "2"), ("Ca", "2"), ("B", "3"), ("Al", "3"), ("C", "4"), ("Si", "4"), ("N", "5"), ("P", "5"),
                                  ("O", "6"), ("S", "6"), ("F", "7"), ("Cl", "7"), ("Ne", "8"), ("Ar", "8")],
            "How many valence electrons does {k} have?", "Which element has {v} valence electrons?", (), "{k} has {v} valence electrons"),
           ("Orbital words", [("s sublevel", "holds up to 2 electrons"), ("p sublevel", "holds up to 6 electrons"), ("d sublevel", "holds up to 10 electrons"),
                              ("Aufbau principle", "electrons fill the lowest energy orbitals first"), ("Pauli exclusion principle", "an orbital holds at most two electrons with opposite spins"),
                              ("Hund's rule", "electrons fill equal orbitals singly before pairing"), ("valence electrons", "electrons in the outermost energy level"),
                              ("Lewis dot structure", "shows valence electrons as dots around a symbol")],
            "What does the term {k} mean?", "Which idea or term is this: {v}?")],
          ["Oxygen's configuration is 1s² 2s² 2p⁴.", "A p sublevel holds up to 6 electrons.", "Chlorine has 7 valence electrons.", "4s fills before 3d.", "An orbital holds at most two electrons.",
           "Elements in the same group have the same number of valence electrons.", "Lewis structures show valence electrons.", "Neon has a full outer shell."],
          [("3d fills before 4s.", "4s fills before 3d."), ("An s orbital holds 6 electrons.", "An s orbital holds 2."), ("Carbon has 6 valence electrons.", "Carbon has 4 valence electrons."),
           ("Lewis structures show all electrons.", "They show only valence electrons."), ("Sodium's configuration is 1s² 2s² 2p⁷.", "Sodium is 1s² 2s² 2p⁶ 3s¹."),
           ("Magnesium has 12 valence electrons.", "Magnesium has 2 valence electrons."), ("Hund's rule says electrons pair up first.", "They fill singly first.")],
          "electron configurations", "matter"),

        H("Atomic Theory", "C.6C", "light-and-emission-spectra", "Light and Emission Spectra", "Light and Spectra",
          "Calculate and use the mathematical relationships between energy, frequency and wavelength of light using the electromagnetic spectrum, and relate them to the quantization of energy in the emission spectrum.",
          "c = λf, E = hf, the electromagnetic spectrum and bright-line spectra",
          "c = λf and E = hf.",
          "Higher frequency means shorter wavelength and more energy. Electrons dropping between levels emit photons of set energies: bright lines.",
          "<p>Light travels at <b>c = 3.00 × 10⁸ m/s</b>. Its wavelength λ and frequency f are related by <b>c = λf</b>. The energy of one photon is <b>E = hf</b>, with h = 6.63 × 10⁻³⁴ J·s.</p>"
          "<ul><li>Electromagnetic spectrum from low to high energy: radio, microwave, infrared, visible (red → violet), ultraviolet, X-rays, gamma rays.</li>"
          "<li>Electrons in atoms have only certain energy levels (energy is <b>quantized</b>). When an electron drops to a lower level it emits a photon of a specific energy, so each element has its own <b>emission (bright-line) spectrum</b>.</li></ul>",
          [("Which has more energy per photon: red or violet light?", ["Violet has the higher frequency."], "violet"),
           ("Why does neon glow only certain colors?", ["Its electrons drop between fixed energy levels."], "only certain photon energies are emitted")],
          ["Thinking longer wavelengths have more energy.", "Thinking a spectrum of one element is continuous.", "Forgetting to convert nm to m."],
          [("How do astronomers know what stars are made of?", "Each element has a unique spectrum, so lines in starlight identify the elements."),
           ("What is a photon?", "A packet (quantum) of light energy, E = hf.")],
          [("Spectrum order", [("radio waves", "lowest frequency and longest wavelength"), ("microwaves", "used to heat food and in radar"), ("infrared", "felt as heat"),
                               ("visible light", "the only part our eyes detect"), ("ultraviolet", "causes sunburn"), ("X-rays", "pass through soft tissue for medical images"),
                               ("gamma rays", "highest frequency and energy"), ("red light", "lowest energy visible color"), ("violet light", "highest energy visible color")],
            "Which description fits {k}?", "Which kind of radiation is this: {v}?"),
           ("Spectra terms", [("quantized energy", "energy that comes only in certain amounts"), ("ground state", "the lowest energy state of an electron"),
                              ("excited state", "a higher energy state after absorbing energy"), ("emission spectrum", "bright lines from an element's emitted light"),
                              ("continuous spectrum", "all colors with no gaps, as from a hot solid"), ("absorption spectrum", "dark lines where light is absorbed"),
                              ("photon", "a packet of light energy"), ("Planck's constant", "6.63 × 10⁻³⁴ J·s")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Relationships", {"a change that increases photon energy": ["higher frequency", "shorter wavelength", "moving from red toward violet", "moving from infrared to ultraviolet", "moving from visible to X-ray", "a bigger electron energy drop"],
                              "a change that decreases photon energy": ["lower frequency", "longer wavelength", "moving from violet toward red", "moving from ultraviolet to infrared", "moving from microwave to radio", "a smaller electron energy drop"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["c = λf.", "E = hf.", "Shorter wavelength means higher frequency.", "Violet photons have more energy than red photons.", "Each element has a unique emission spectrum.",
           "Electron energy levels are quantized.", "Gamma rays have the highest energy.", "Light travels at 3.00 × 10⁸ m/s in a vacuum."],
          [("Longer wavelengths have higher frequencies.", "Longer wavelength means lower frequency."), ("Radio waves have the most energy.", "Gamma rays have the most energy."),
           ("Emission spectra are continuous for every element.", "Gases of single elements give bright-line spectra."), ("Red light has more energy than blue light.", "Blue light has more energy."),
           ("E = h ÷ f.", "E = hf."), ("Electrons can have any energy in an atom.", "Their energy levels are quantized."), ("Electrons give off light when they move to a higher level.", "They emit light when they drop to a lower level.")],
          "light and spectra", "waves-and-light", calc=c_light),

        H("Chemical Bonding", "C.7B", "naming-compounds-and-writing-formulas", "Naming Compounds and Writing Formulas", "Naming Compounds",
          "Name and write the chemical formulas for ionic and covalent compounds using International Union of Pure and Applied Chemistry (IUPAC) nomenclature rules.",
          "ionic compounds, polyatomic ions, transition metals with Roman numerals and covalent prefixes",
          "Ionic: metal + nonmetal-ide. Covalent: use prefixes.",
          "Charges in an ionic compound must add to zero. Covalent names use mono-, di-, tri- and so on to count atoms.",
          "<p><b>Ionic compounds</b> (metal + nonmetal): name the cation, then the anion ending in <b>-ide</b>: NaCl is sodium chloride. Balance charges: Ca²⁺ and Cl⁻ give CaCl₂.</p>"
          "<ul><li>Transition metals use a Roman numeral for the charge: FeCl₃ is iron(III) chloride.</li><li>Polyatomic ions keep their names: NaNO₃ is sodium nitrate, CaCO₃ calcium carbonate, (NH₄)₂SO₄ ammonium sulfate.</li></ul>"
          "<p><b>Covalent compounds</b> (two nonmetals) use prefixes: mono-, di-, tri-, tetra-, penta-, hexa-. CO₂ is carbon dioxide, N₂O₄ dinitrogen tetroxide. Mono- is dropped on the first element.</p>",
          [("Write the formula for aluminum oxide.", ["Al³⁺ and O²⁻.", "2 × (+3) + 3 × (−2) = 0"], "Al₂O₃"), ("Name PCl₅.", ["Two nonmetals: use prefixes."], "phosphorus pentachloride")],
          ["Using prefixes for ionic compounds (calling CaCl₂ calcium dichloride).", "Forgetting the Roman numeral for transition metals.", "Writing charges in the final formula."],
          [("How do you know if a compound is ionic or covalent?", "A metal (or ammonium) with a nonmetal is usually ionic; two nonmetals are covalent."),
           ("Why does iron need a Roman numeral?", "Iron can form Fe²⁺ or Fe³⁺, so the numeral shows which one is in the compound.")],
          [("Ionic compounds", [("NaCl", "sodium chloride"), ("MgO", "magnesium oxide"), ("CaCl₂", "calcium chloride"), ("K₂S", "potassium sulfide"), ("Al₂O₃", "aluminum oxide"),
                                ("FeCl₃", "iron(III) chloride"), ("CuO", "copper(II) oxide"), ("NaNO₃", "sodium nitrate"), ("CaCO₃", "calcium carbonate"), ("NH₄Cl", "ammonium chloride"),
                                ("Na₂SO₄", "sodium sulfate"), ("KOH", "potassium hydroxide")],
            "What is the name of {k}?", "What is the formula for {v}?", (), "{k} is {v}"),
           ("Covalent compounds", [("CO₂", "carbon dioxide"), ("CO", "carbon monoxide"), ("N₂O₄", "dinitrogen tetroxide"), ("PCl₅", "phosphorus pentachloride"), ("SO₃", "sulfur trioxide"),
                                   ("CCl₄", "carbon tetrachloride"), ("N₂O", "dinitrogen monoxide"), ("SF₆", "sulfur hexafluoride"), ("P₂O₅", "diphosphorus pentoxide"), ("NO₂", "nitrogen dioxide")],
            "What is the name of {k}?", "What is the formula for {v}?", (), "{k} is {v}"),
           ("Ions", [("NO₃⁻", "nitrate"), ("SO₄²⁻", "sulfate"), ("CO₃²⁻", "carbonate"), ("OH⁻", "hydroxide"), ("NH₄⁺", "ammonium"), ("PO₄³⁻", "phosphate"),
                     ("Cl⁻", "chloride"), ("O²⁻", "oxide"), ("Fe³⁺", "iron(III)"), ("Cu²⁺", "copper(II)")],
            "What is the name of the ion {k}?", "What is the formula of the {v} ion?", (), "{k} is the {v} ion")],
          ["NaCl is sodium chloride.", "Covalent compounds use prefixes.", "CaCl₂ is calcium chloride.", "FeCl₃ is iron(III) chloride.", "The charges in an ionic formula add to zero.",
           "CO₂ is carbon dioxide.", "NO₃⁻ is the nitrate ion.", "Two nonmetals form a covalent compound."],
          [("CaCl₂ is calcium dichloride.", "Ionic compounds do not use prefixes: calcium chloride."), ("CO is carbon dioxide.", "CO is carbon monoxide."),
           ("Iron compounds never need Roman numerals.", "Iron can be 2+ or 3+, so the numeral is needed."), ("Al₂O₃ is aluminum trioxide.", "It is aluminum oxide."),
           ("SO₄²⁻ is the sulfite ion.", "SO₄²⁻ is sulfate."), ("Covalent compounds form between a metal and a nonmetal.", "Covalent compounds form between nonmetals."),
           ("The formula for magnesium oxide is MgO₂.", "Mg²⁺ and O²⁻ give MgO.")],
          "naming compounds", "matter"),

        H("Matter Accounting in Substances", "C.8C, C.8D", "percent-composition-and-empirical-formulas", "Percent Composition and Empirical Formulas", "Percent Composition",
          "Calculate the percent composition of compounds, and differentiate between empirical and molecular formulas.",
          "molar mass, percent by mass, empirical formulas and molecular formulas",
          "Percent = mass of element ÷ molar mass × 100.",
          "An empirical formula is the simplest whole-number ratio of atoms. The molecular formula is a whole-number multiple of it.",
          "<p><b>Percent composition</b> = (mass of the element in one mole ÷ molar mass of the compound) × 100. In H₂O: H = 2 × 1.01 ÷ 18.02 × 100 = 11.2%.</p>"
          "<p>The <b>empirical formula</b> gives the simplest ratio: glucose C₆H₁₂O₆ has the empirical formula CH₂O. The <b>molecular formula</b> is the actual number of atoms, a multiple of the empirical formula.</p>"
          "<ul><li>To find an empirical formula from percent data: assume 100 g, convert grams to moles, divide by the smallest number of moles, and round to whole numbers.</li></ul>",
          [("What is the percent of carbon in CO₂? (C 12.01, O 16.00)", ["Molar mass = 12.01 + 32.00 = 44.01 g/mol", "12.01 ÷ 44.01 × 100"], "27.3%"),
           ("A compound has the empirical formula CH₂ and a molar mass of 42 g/mol. What is its molecular formula?", ["CH₂ = 14 g/mol", "42 ÷ 14 = 3"], "C₃H₆")],
          ["Forgetting to multiply by the number of atoms of the element.", "Thinking empirical and molecular formulas are always different. For water they are the same.",
           "Rounding mole ratios like 1.5 to 2 instead of doubling."],
          [("Can two compounds have the same empirical formula?", "Yes. C₂H₂ and C₆H₆ both have the empirical formula CH."),
           ("Do the percents of all elements in a compound add to 100%?", "Yes, within rounding.")],
          [("Empirical formulas", [("C₆H₁₂O₆", "CH₂O"), ("C₂H₄", "CH₂"), ("H₂O₂", "HO"), ("C₂H₆", "CH₃"), ("N₂O₄", "NO₂"), ("C₆H₆", "CH"), ("P₄O₁₀", "P₂O₅"),
                                   ("C₄H₁₀", "C₂H₅"), ("H₂O", "H₂O"), ("CO₂", "CO₂")],
            "What is the empirical formula of {k}?", "Which molecular formula has the empirical formula {v}?", (), "the empirical formula of {k} is {v}"),
           ("Molar masses", [("H₂O", "18.02 g/mol"), ("CO₂", "44.01 g/mol"), ("NaCl", "58.44 g/mol"), ("CH₄", "16.05 g/mol"), ("NH₃", "17.04 g/mol"),
                             ("CaCO₃", "100.09 g/mol"), ("O₂", "32.00 g/mol"), ("C₆H₁₂O₆", "180.18 g/mol"), ("MgO", "40.31 g/mol")],
            "What is the molar mass of {k}?", "Which compound has a molar mass of {v}?"),
           ("Formula words", [("empirical formula", "the simplest whole-number ratio of atoms"), ("molecular formula", "the actual number of each atom in a molecule"),
                              ("percent composition", "the percent by mass of each element"), ("molar mass", "the mass of one mole in grams"),
                              ("mole ratio", "the ratio of moles of elements in a compound"), ("subscript", "a small number showing how many atoms"),
                              ("formula unit", "the simplest ratio of ions in an ionic compound"), ("law of definite proportions", "a compound always has the same percent by mass")],
            "What does the term {k} mean?", "Which term is this: {v}?")],
          ["Percent composition gives the percent by mass of each element.", "C₆H₁₂O₆ has the empirical formula CH₂O.", "The molecular formula is a multiple of the empirical formula.",
           "The molar mass of water is about 18 g/mol.", "Water's empirical and molecular formulas are the same.", "Percents of all elements add to 100%.",
           "C₂H₂ and C₆H₆ have the same empirical formula.", "A compound always has the same percent composition."],
          [("Empirical formulas are always different from molecular formulas.", "For H₂O they are the same."), ("Percent composition is found by counting atoms only.", "It uses masses, not just atom counts."),
           ("The empirical formula of C₂H₄ is C₂H₄.", "It is CH₂."), ("The percents in a compound add to 200%.", "They add to 100%."),
           ("Molar mass is measured in liters.", "Molar mass is in g/mol."), ("A compound's percent composition changes with sample size.", "It stays the same."),
           ("Hydrogen is 50% of the mass of water.", "Hydrogen is about 11% of water's mass.")],
          "percent composition", "matter", calc=c_percent),

        H("Kinetic Molecular Theory and Gases", "C.10A, C.10B, C.10C", "gas-laws", "Gas Laws", "Gas Laws",
          "Describe the postulates of the kinetic molecular theory, describe and calculate the relationships among volume, pressure, number of moles and temperature for an ideal gas, and define and apply Dalton's law of partial pressure.",
          "kinetic molecular theory, Boyle's, Charles's and the ideal gas law, and partial pressures",
          "PV = nRT (temperature in kelvins).",
          "Pressure and volume are inversely related; volume and temperature are directly related. Partial pressures add to the total pressure.",
          "<p><b>Kinetic molecular theory</b>: gas particles are far apart, move fast and randomly, have elastic collisions, and their average kinetic energy is proportional to the Kelvin temperature.</p>"
          "<ul><li><b>Boyle's law</b>: P₁V₁ = P₂V₂ (constant T). <b>Charles's law</b>: V₁/T₁ = V₂/T₂ (constant P). <b>Gay-Lussac's law</b>: P₁/T₁ = P₂/T₂.</li>"
          "<li><b>Ideal gas law</b>: PV = nRT, with R = 8.31 L·kPa/(mol·K). Always use kelvins: K = °C + 273.</li><li><b>Dalton's law</b>: P(total) = P₁ + P₂ + P₃ + …</li></ul>",
          [("A gas at 100 kPa fills 6.0 L. The pressure doubles at constant temperature. What is the volume?", ["P₁V₁ = P₂V₂", "100 × 6.0 = 200 × V₂"], "3.0 L"),
           ("Convert 27 °C to kelvins.", ["K = °C + 273"], "300 K")],
          ["Using °C instead of kelvins.", "Thinking pressure and volume rise together. At constant temperature, they are inversely related.", "Forgetting that gas particles keep moving at any temperature above absolute zero."],
          [("Why do tires look flat on cold mornings?", "Lower temperature means slower particles and fewer, softer collisions, so pressure drops."),
           ("What is STP?", "Standard temperature and pressure: 273 K (0 °C) and 101.3 kPa (1 atm).")],
          [("Gas laws", [("Boyle's law", "P₁V₁ = P₂V₂ at constant temperature"), ("Charles's law", "V₁/T₁ = V₂/T₂ at constant pressure"), ("Gay-Lussac's law", "P₁/T₁ = P₂/T₂ at constant volume"),
                         ("ideal gas law", "PV = nRT"), ("Dalton's law", "total pressure equals the sum of partial pressures"), ("Avogadro's law", "equal volumes of gases at the same T and P have equal moles"),
                         ("combined gas law", "P₁V₁/T₁ = P₂V₂/T₂")],
            "Which statement describes {k}?", "Which law is this: {v}?"),
           ("Kinetic molecular theory", [("gas particles", "are far apart compared with their size"), ("collisions", "are elastic, with no loss of total kinetic energy"),
                                         ("particle motion", "is fast, random and in straight lines between collisions"), ("temperature", "is proportional to average kinetic energy"),
                                         ("pressure", "comes from particles hitting container walls"), ("absolute zero", "0 K, where particle motion is at a minimum"),
                                         ("an ideal gas", "has no attractions between particles and no particle volume"), ("a real gas", "behaves least ideally at high pressure and low temperature")],
            "Which statement about {k} is part of the theory?", "Which term matches: {v}?"),
           ("Effects", {"a change that increases gas pressure": ["heating a sealed can", "pushing a piston in", "adding more gas to a tire", "shrinking the container", "raising the temperature in a fixed volume", "pumping air into a ball"],
                        "a change that decreases gas pressure": ["cooling a sealed can", "pulling a piston out", "letting gas out of a tire", "enlarging the container", "taking a balloon into cold air", "opening the valve of a tank"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Gas laws use kelvin temperatures.", "At constant temperature, pressure and volume are inversely related.", "Heating a gas at constant pressure increases its volume.", "PV = nRT.",
           "Partial pressures add to the total pressure.", "Gas pressure comes from particle collisions.", "0 °C equals 273 K.", "Average kinetic energy depends on temperature."],
          [("Gas laws use Celsius temperatures.", "Use kelvins."), ("At constant temperature, pressure and volume increase together.", "They are inversely related."),
           ("Cooling a balloon makes it larger.", "Cooling makes it smaller."), ("Partial pressures multiply to give the total.", "They add."),
           ("Gas particles are packed closely together.", "They are far apart."), ("0 K equals 0 °C.", "0 °C equals 273 K."), ("Ideal gas particles attract each other strongly.", "Ideal gases have no attractions.")],
          "gases", "matter", calc=c_gas),

        H("Solutions", "C.11A, C.11B, C.11C, C.11E, C.11F", "solutions-and-molarity", "Solutions and Molarity", "Solutions and Molarity",
          "Explain the unique role of water in solutions in terms of polarity, distinguish among types of solutions including electrolytes and nonelectrolytes and unsaturated, saturated and supersaturated solutions, investigate how temperature affects solubility and how temperature, agitation and surface area affect dissolution rate, and calculate molarity and dilutions.",
          "polarity, electrolytes, saturation, solubility curves, molarity and M₁V₁ = M₂V₂",
          "Molarity = moles of solute ÷ liters of solution.",
          "Water dissolves ionic and polar substances because it is polar. To dilute, use M₁V₁ = M₂V₂.",
          "<p>Water is <b>polar</b>: its oxygen end is slightly negative and its hydrogen ends slightly positive, so it surrounds ions and polar molecules (like dissolves like).</p>"
          "<ul><li><b>Electrolytes</b> (NaCl, HCl) make ions in water and conduct electricity; <b>nonelectrolytes</b> (sugar, ethanol) do not.</li>"
          "<li><b>Unsaturated</b>: can dissolve more. <b>Saturated</b>: holds the maximum at that temperature. <b>Supersaturated</b>: holds more than the maximum and crystallizes easily.</li>"
          "<li>Most solids dissolve more at higher temperatures; gases dissolve less in warm water. Stirring, heating and crushing speed up dissolving.</li></ul>"
          "<p><b>Molarity</b>: M = mol ÷ L. <b>Dilution</b>: M₁V₁ = M₂V₂.</p>",
          [("0.50 mol of KCl is dissolved in water to make 0.25 L of solution. What is the molarity?", ["M = 0.50 ÷ 0.25"], "2.0 M"),
           ("How do you make 500 mL of 1.0 M HCl from 6.0 M stock?", ["V₁ = 1.0 × 500 ÷ 6.0 = 83 mL", "Add 83 mL of stock to water to make 500 mL."], "about 83 mL of stock")],
          ["Dividing by liters of solvent instead of liters of solution.", "Thinking gases dissolve better in warm water.", "Forgetting to convert mL to L."],
          [("Why does oil not dissolve in water?", "Oil is nonpolar and water is polar; like dissolves like."),
           ("Why do fish struggle in warm water?", "Less oxygen gas dissolves in warm water.")],
          [("Solution types", [("unsaturated", "can dissolve more solute at that temperature"), ("saturated", "holds the maximum solute at that temperature"),
                               ("supersaturated", "holds more solute than normally possible and crystallizes easily"), ("electrolyte", "forms ions in water and conducts electricity"),
                               ("nonelectrolyte", "dissolves without forming ions"), ("solute", "the substance being dissolved"), ("solvent", "the substance doing the dissolving"),
                               ("molarity", "moles of solute per liter of solution")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Electrolyte or not?", [("NaCl", "strong electrolyte"), ("HCl", "strong electrolyte"), ("KOH", "strong electrolyte"), ("CaCl₂", "strong electrolyte"),
                                    ("acetic acid", "weak electrolyte"), ("ammonia", "weak electrolyte"), ("sugar", "nonelectrolyte"), ("ethanol", "nonelectrolyte"), ("glucose", "nonelectrolyte")],
            "In water, {k} is a:", "Which substance is a {v}?", (), "{k} is a {v}"),
           ("Factors", {"a factor that speeds up dissolving of a solid": ["stirring", "heating the solvent", "crushing the solute", "shaking", "using smaller crystals", "using powder instead of a lump"],
                        "a factor that raises gas solubility in water": ["lower temperature", "higher pressure of the gas", "a sealed soda bottle", "cold water", "deep, cold ocean water", "pressurizing with CO₂"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Water is a polar molecule.", "Like dissolves like.", "Electrolytes conduct electricity in solution.", "A saturated solution holds the maximum solute.", "Gases dissolve better in cold water.",
           "Molarity is moles per liter of solution.", "M₁V₁ = M₂V₂ is used for dilutions.", "Sugar is a nonelectrolyte."],
          [("Gases dissolve better in hot water.", "Gases dissolve better in cold water."), ("Sugar water conducts electricity well.", "Sugar is a nonelectrolyte."),
           ("Molarity is moles per kilogram of solvent.", "Molarity is moles per liter of solution."), ("A supersaturated solution holds less than a saturated one.", "It holds more."),
           ("Oil dissolves easily in water.", "Nonpolar oil does not mix with polar water."), ("Stirring slows dissolving.", "Stirring speeds it up."),
           ("Diluting a solution increases its molarity.", "Diluting decreases molarity.")],
          "solutions", "matter", calc=c_molar),

        H("Acids and Bases", "C.12A, C.12B, C.12C, C.12D, C.12E", "acids-bases-and-ph", "Acids, Bases and pH", "Acids, Bases and pH",
          "Name and write formulas for acids and bases using IUPAC nomenclature rules, define acids and bases and distinguish between Arrhenius and Brønsted-Lowry definitions, differentiate between strong and weak acids and bases, predict products in acid-base reactions that form water, and define pH and calculate it from hydrogen ion concentration.",
          "naming acids, Arrhenius and Brønsted-Lowry definitions, strong and weak acids, neutralization and pH",
          "pH = −log[H⁺].",
          "Arrhenius acids make H⁺ in water; Brønsted-Lowry acids donate protons. An acid plus a hydroxide base gives a salt and water.",
          "<p><b>Arrhenius</b>: acids produce H⁺ (H₃O⁺) in water; bases produce OH⁻. <b>Brønsted-Lowry</b>: acids donate protons; bases accept protons (NH₃ is a base because it accepts H⁺).</p>"
          "<ul><li><b>Strong acids</b> ionize completely (HCl, HNO₃, H₂SO₄); <b>weak acids</b> only partly (acetic acid, HF). Strong bases: NaOH, KOH. A weak base: NH₃.</li>"
          "<li>Naming: HCl is hydrochloric acid, HNO₃ nitric acid, H₂SO₄ sulfuric acid, HC₂H₃O₂ acetic acid, H₃PO₄ phosphoric acid.</li>"
          "<li><b>Neutralization</b>: HCl + NaOH → NaCl + H₂O.</li><li><b>pH = −log[H⁺]</b>. Each pH unit is a factor of 10.</li></ul>",
          [("What is the pH of a solution with [H⁺] = 1 × 10⁻³ M?", ["pH = −log(10⁻³)"], "3"),
           ("Predict the products of HNO₃ + KOH.", ["An acid plus a hydroxide gives salt and water."], "KNO₃ + H₂O")],
          ["Thinking a strong acid is the same as a concentrated acid.", "Forgetting that each pH unit is ten times.", "Thinking NH₃ is not a base because it has no OH⁻. It is a Brønsted-Lowry base."],
          [("What is a conjugate acid-base pair?", "Two species that differ by one proton, such as NH₄⁺ and NH₃."),
           ("How much more acidic is pH 3 than pH 5?", "100 times, because each unit is a factor of 10.")],
          [("Naming acids and bases", [("HCl", "hydrochloric acid"), ("HNO₃", "nitric acid"), ("H₂SO₄", "sulfuric acid"), ("H₃PO₄", "phosphoric acid"), ("HC₂H₃O₂", "acetic acid"),
                                       ("HF", "hydrofluoric acid"), ("H₂CO₃", "carbonic acid"), ("NaOH", "sodium hydroxide"), ("KOH", "potassium hydroxide"), ("Ca(OH)₂", "calcium hydroxide")],
            "What is the name of {k}?", "What is the formula of {v}?", (), "{k} is {v}"),
           ("Strong or weak?", [("HCl", "strong acid"), ("HNO₃", "strong acid"), ("H₂SO₄", "strong acid"), ("HBr", "strong acid"), ("acetic acid", "weak acid"), ("HF", "weak acid"),
                                ("carbonic acid", "weak acid"), ("NaOH", "strong base"), ("KOH", "strong base"), ("NH₃", "weak base")],
            "Is {k} a strong acid, a weak acid, a strong base or a weak base?", "Which is a {v}?", (), "{k} is a {v}"),
           ("Definitions", [("Arrhenius acid", "produces H⁺ ions in water"), ("Arrhenius base", "produces OH⁻ ions in water"), ("Brønsted-Lowry acid", "donates a proton"),
                            ("Brønsted-Lowry base", "accepts a proton"), ("strong acid", "ionizes completely in water"), ("weak acid", "ionizes only partly in water"),
                            ("neutralization", "an acid and a base react to form a salt and water"), ("conjugate base", "what remains after an acid donates a proton"),
                            ("pH", "the negative logarithm of the hydrogen ion concentration")],
            "What does the term {k} mean?", "Which term is this: {v}?")],
          ["pH = −log[H⁺].", "HCl is a strong acid.", "Acetic acid is a weak acid.", "A Brønsted-Lowry acid donates protons.", "NH₃ is a Brønsted-Lowry base.",
           "Neutralization forms a salt and water.", "pH 3 is ten times more acidic than pH 4.", "Strong acids ionize completely."],
          [("A strong acid is always concentrated.", "Strength is about ionization, not concentration."), ("pH 3 is twice as acidic as pH 4.", "It is ten times as acidic."),
           ("NH₃ cannot be a base because it has no OH⁻.", "It accepts protons, so it is a Brønsted-Lowry base."), ("Acetic acid is a strong acid.", "Acetic acid is weak."),
           ("Arrhenius bases produce H⁺.", "Arrhenius bases produce OH⁻."), ("HNO₃ is sulfuric acid.", "HNO₃ is nitric acid."), ("Neutralization of HCl by NaOH makes H₂ gas.", "It makes NaCl and water.")],
          "acids and bases", "matter", calc=c_ph),
    ]


def PHYS():
    return [
        H("Motion and Forces", "P.5B", "vectors-and-scalars", "Vectors and Scalars", "Vectors",
          "Define scalar and vector quantities related to one- and two-dimensional motion and combine vectors using both graphical vector addition and the Pythagorean theorem.",
          "scalars, vectors, adding vectors head to tail, the Pythagorean theorem and components",
          "A vector has size and direction.",
          "Add vectors head to tail. For perpendicular vectors, the resultant is √(a² + b²).",
          "<p>A <b>scalar</b> has only size (distance, speed, mass, time, energy). A <b>vector</b> has size and direction (displacement, velocity, acceleration, force).</p>"
          "<ul><li>Add vectors <b>head to tail</b>; the <b>resultant</b> goes from the first tail to the last head.</li><li>Same direction: add. Opposite directions: subtract.</li>"
          "<li>Perpendicular vectors: resultant = √(a² + b²), direction θ = tan⁻¹(b/a).</li><li>A vector at angle θ has components vₓ = v cos θ and v_y = v sin θ.</li></ul>",
          [("A plane flies 300 km north and 400 km east. What is its displacement?", ["√(300² + 400²) = √250,000"], "500 km, northeast (about 53° east of north)"),
           ("Is 25 m/s west a speed or a velocity?", ["It has a direction."], "a velocity")],
          ["Adding perpendicular vectors as plain numbers (300 + 400 = 700).", "Calling speed a vector.", "Mixing up sine and cosine for components."],
          [("Can the resultant of two vectors be zero?", "Yes, if they have equal size and point in opposite directions."),
           ("Why is distance a scalar but displacement a vector?", "Distance is the total path length; displacement is the straight-line change in position with a direction.")],
          [("Scalar or vector?", [("speed", "scalar"), ("distance", "scalar"), ("mass", "scalar"), ("time", "scalar"), ("energy", "scalar"), ("temperature", "scalar"),
                                  ("velocity", "vector"), ("displacement", "vector"), ("acceleration", "vector"), ("force", "vector"), ("momentum", "vector"), ("weight", "vector")],
            "Is {k} a scalar or a vector?", "Which quantity is a {v}?", (), "{k} is a {v}"),
           ("Vector words", [("resultant", "the single vector equal to the sum of vectors"), ("head-to-tail method", "drawing vectors one after another to add them"),
                             ("component", "the part of a vector along one axis"), ("magnitude", "the size of a vector"), ("direction", "where a vector points, such as 30° north of east"),
                             ("Pythagorean theorem", "finds the resultant of two perpendicular vectors"), ("equilibrant", "a vector equal and opposite to the resultant")],
            "What is the {k}?", "Which term is this: {v}?"),
           ("Resultants", [("3 m east + 4 m north", "5 m"), ("6 N right + 8 N up", "10 N"), ("5 m/s + 12 m/s at right angles", "13 m/s"), ("10 N east + 10 N west", "0 N"),
                           ("7 m north + 3 m south", "4 m"), ("9 N + 12 N at right angles", "15 N"), ("8 km east + 15 km south", "17 km"), ("20 N left + 5 N left", "25 N")],
            "What is the magnitude of the resultant of {k}?", "Which combination has a resultant of {v}?")],
          ["Velocity is a vector.", "Speed is a scalar.", "Vectors are added head to tail.", "Perpendicular vectors combine using the Pythagorean theorem.", "Two equal and opposite vectors add to zero.",
           "Force is a vector.", "Displacement includes direction.", "A component is the part of a vector along one axis."],
          [("Speed is a vector.", "Speed is a scalar; velocity is a vector."), ("3 m east plus 4 m north equals 7 m.", "The resultant is 5 m."), ("Mass is a vector.", "Mass is a scalar."),
           ("Vectors are added tail to tail.", "They are added head to tail."), ("The resultant of two vectors is always larger than each.", "Opposite vectors can give a smaller resultant."),
           ("Distance and displacement are always equal.", "Displacement is straight-line change in position with a direction."), ("Time is a vector.", "Time is a scalar.")],
          "vectors", "forces-and-motion", calc=c_vector),

        H("Motion and Forces", "P.5D", "projectile-and-circular-motion", "Projectile and Circular Motion", "Projectiles and Circles",
          "Describe and analyze acceleration in uniform circular and horizontal projectile motion in two dimensions using equations.",
          "horizontal launches, independence of motion, centripetal acceleration and centripetal force",
          "Horizontal speed stays constant; vertical speed grows.",
          "In uniform circular motion, acceleration points to the center: a = v² ÷ r and F = mv² ÷ r.",
          "<p><b>Horizontal projectile motion</b>: horizontal and vertical motions are independent.</p><ul><li>Horizontal: constant velocity, x = vₓt.</li>"
          "<li>Vertical: free fall from rest, y = ½gt² with g = 9.8 m/s². A ball dropped and a ball launched horizontally from the same height land at the same time.</li></ul>"
          "<p><b>Uniform circular motion</b>: constant speed but changing direction, so the object accelerates toward the center.</p><ul><li><b>Centripetal acceleration</b> a = v² ÷ r. <b>Centripetal force</b> F = mv² ÷ r, supplied by tension, friction or gravity.</li>"
          "<li>If the force disappears, the object moves off in a straight line tangent to the circle.</li></ul>",
          [("A ball rolls off a 4.9 m ledge. How long until it lands?", ["4.9 = ½ × 9.8 × t²", "t² = 1"], "1.0 s"),
           ("A 2 kg ball on a 1 m string moves at 3 m/s in a circle. What is the tension?", ["F = mv² ÷ r = 2 × 9 ÷ 1"], "18 N")],
          ["Thinking a faster horizontal launch makes the ball fall more slowly.", "Thinking circular motion at constant speed has no acceleration.",
           "Thinking there is an outward 'centrifugal' force pushing objects out."],
          [("What supplies the centripetal force for the Moon?", "Earth's gravity pulls the Moon toward Earth's center."),
           ("Why does a car need friction to turn?", "Friction between the tires and road is the centripetal force that pulls the car into the curve.")],
          [("Projectile facts", [("horizontal velocity", "stays constant (ignoring air resistance)"), ("vertical velocity", "increases by 9.8 m/s each second downward"),
                                 ("horizontal acceleration", "zero"), ("vertical acceleration", "9.8 m/s² downward"), ("time of flight", "depends only on the drop height for a horizontal launch"),
                                 ("range", "horizontal speed × time of flight"), ("path shape", "a parabola")],
            "For a horizontal projectile, what is true of the {k}?", "Which quantity is this: {v}?"),
           ("Circular motion terms", [("centripetal acceleration", "points toward the center of the circle"), ("centripetal force", "the net force toward the center"),
                                      ("tangential velocity", "points along the circle at each moment"), ("period", "time for one full circle"), ("radius", "distance from the center to the path"),
                                      ("tension in a string", "the centripetal force for a ball swung on a string"), ("friction on tires", "the centripetal force for a car on a curve"),
                                      ("gravity on a satellite", "the centripetal force for an orbit")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Predictions", [("doubling speed in a circle", "centripetal force becomes four times as large"), ("doubling the radius at the same speed", "centripetal acceleration is halved"),
                            ("cutting a whirling ball's string", "the ball moves in a straight line tangent to the circle"),
                            ("launching faster horizontally from a cliff", "the ball lands farther away but in the same time"),
                            ("dropping one ball and launching another horizontally from the same height", "both hit the ground at the same time"),
                            ("doubling the mass in a circle at the same speed and radius", "the needed centripetal force doubles")],
            "What happens when {k}?", "Which change causes this: {v}?")],
          ["Horizontal and vertical motions of a projectile are independent.", "A horizontally launched ball has constant horizontal velocity.", "Centripetal acceleration points toward the center.",
           "a = v² ÷ r.", "A dropped ball and a launched ball from the same height land together.", "Friction provides the centripetal force for a turning car.", "Gravity keeps satellites in orbit.",
           "Constant speed in a circle still means acceleration."],
          [("A faster horizontal launch makes a ball fall more slowly.", "Fall time depends only on height."), ("Circular motion at constant speed has no acceleration.", "The direction changes, so it accelerates."),
           ("Centripetal force points away from the center.", "It points toward the center."), ("A projectile's horizontal velocity increases as it falls.", "It stays constant."),
           ("If the string breaks, a whirling ball flies straight outward from the center.", "It moves along a tangent."), ("Doubling speed doubles centripetal force.", "It quadruples it."),
           ("The vertical acceleration of a projectile is zero.", "It is 9.8 m/s² downward.")],
          "projectile and circular motion", "forces-and-motion", calc=c_proj),

        H("Nature of Forces", "P.6C, P.6D, P.6E", "charge-and-electric-circuits", "Charge and Electric Circuits", "Charge and Circuits",
          "Investigate and describe conservation of charge during the processes of induction, conduction and polarization, analyze and build series and parallel circuits, and calculate current, potential difference, resistance and power using Ohm's law.",
          "conservation of charge, series and parallel circuits, Ohm's law and electric power",
          "V = IR and P = VI.",
          "Charge is never created or destroyed. Series circuits have one path; parallel circuits split the current, and each branch gets the full voltage.",
          "<p><b>Charge is conserved</b>: rubbing, conduction (touching) and induction move electrons but do not create charge. Polarization shifts charges inside a neutral object.</p>"
          "<ul><li><b>Ohm's law</b>: V = IR. <b>Power</b>: P = VI (watts).</li><li><b>Series</b>: one path, same current everywhere, R(total) = R₁ + R₂ + …, voltages add up to the source voltage. One bulb out → all go out.</li>"
          "<li><b>Parallel</b>: several branches, same voltage across each, currents add, 1/R(total) = 1/R₁ + 1/R₂ + …, so the total is less than the smallest resistor. Homes are wired in parallel.</li>"
          "<li>An <b>ammeter</b> goes in series; a <b>voltmeter</b> goes in parallel.</li></ul>",
          [("A 12 V battery is connected to resistors of 2 Ω and 4 Ω in series. What is the current?", ["R = 2 + 4 = 6 Ω", "I = 12 ÷ 6"], "2 A"),
           ("A charged rod is brought near a metal sphere without touching it. What happens?", ["Electrons in the sphere shift."], "the sphere becomes polarized")],
          ["Adding parallel resistances directly.", "Putting a voltmeter in series.", "Thinking charge is created when you rub a balloon. Electrons are only moved."],
          [("Why are homes wired in parallel?", "Each appliance gets the full voltage and can be switched on or off without affecting the others."),
           ("What is the difference between conduction and induction?", "Conduction transfers charge by contact; induction rearranges or separates charge without contact.")],
          [("Series or parallel?", [("one path for current", "series"), ("the same current through every part", "series"), ("total resistance is the sum", "series"),
                                    ("one burned-out bulb turns off all the bulbs", "series"), ("the same voltage across each branch", "parallel"), ("total resistance is less than the smallest resistor", "parallel"),
                                    ("branch currents add to the total current", "parallel"), ("household outlets", "parallel")],
            "Which kind of circuit has {k}?", None, ["neither", "an open circuit"], "{k}: {v}"),
           ("Circuit quantities", [("current", "flow of charge, in amperes"), ("voltage", "energy per charge, in volts"), ("resistance", "opposition to current, in ohms"),
                                   ("power", "rate of energy use, in watts"), ("ammeter", "measures current and is placed in series"), ("voltmeter", "measures voltage and is placed in parallel"),
                                   ("Ohm's law", "V = IR"), ("short circuit", "a low-resistance path that lets a dangerous current flow")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Charging", [("conduction", "charging by touching a charged object"), ("induction", "charging without contact by separating charges and grounding"),
                         ("polarization", "charges shift within a neutral object"), ("friction", "rubbing transfers electrons between materials"),
                         ("grounding", "connecting to Earth to remove excess charge"), ("conservation of charge", "total charge stays the same in a closed system"),
                         ("conductor", "a material in which electrons move freely"), ("insulator", "a material that holds charges in place")],
            "What does the term {k} mean?", "Which process or term is this: {v}?")],
          ["V = IR.", "Charge is conserved.", "In series, the current is the same everywhere.", "In parallel, each branch has the same voltage.", "Total parallel resistance is less than the smallest resistor.",
           "An ammeter is connected in series.", "P = VI.", "Homes are wired in parallel."],
          [("Rubbing a balloon creates new charge.", "Electrons are transferred; charge is conserved."), ("In series circuits, resistances use 1/R sums.", "In series, resistances simply add."),
           ("A voltmeter is connected in series.", "A voltmeter is connected in parallel."), ("In parallel, every branch has the same current.", "Each branch has the same voltage."),
           ("Adding a parallel branch increases total resistance.", "It decreases total resistance."), ("Power equals V ÷ I.", "P = VI."), ("Induction requires touching.", "Induction works without contact.")],
          "electric circuits", "energy", calc=c_circuit),

        H("Energy and Momentum", "P.7A", "work-and-power", "Work and Power", "Work and Power",
          "Calculate and explain work and power in one dimension, and identify when work is and is not being done by or on a system.",
          "W = Fd, when work is zero, P = W ÷ t, joules and watts",
          "W = Fd and P = W ÷ t.",
          "Work is done only when a force moves an object along the force's direction. Power is how fast work is done.",
          "<p><b>Work</b>: W = Fd (joules), where d is the displacement in the direction of the force. If the force is at an angle θ, W = Fd cos θ.</p>"
          "<ul><li><b>No work</b> is done if the object does not move, or if the force is perpendicular to the motion (carrying a box horizontally).</li><li>Lifting at constant speed: W = mgh.</li>"
          "<li><b>Power</b>: P = W ÷ t (watts). 1 W = 1 J/s. A stronger motor does the same work in less time.</li></ul>",
          [("A 20 N force pushes a box 5 m. How much work is done?", ["W = 20 × 5"], "100 J"), ("A crane lifts a load using 6,000 J in 3 s. What is its power?", ["P = 6,000 ÷ 3"], "2,000 W")],
          ["Counting work when nothing moves, such as pushing a wall.", "Thinking power and work are the same.", "Using mass instead of weight (mg) for lifting."],
          [("Does a weightlifter holding a barbell overhead do work on it?", "No. The barbell does not move, so no work is done on it while it is held still."),
           ("What is a kilowatt-hour?", "Energy equal to 1,000 W used for one hour, 3.6 million joules.")],
          [("Is work done?", [("pushing a stalled car that does not move", "no work"), ("lifting a box onto a shelf", "work is done"), ("carrying a bag across a level floor (lifting force)", "no work"),
                              ("pulling a sled across snow", "work is done"), ("holding a heavy suitcase still", "no work"), ("climbing stairs", "work is done"),
                              ("a satellite in a circular orbit (gravity)", "no work"), ("friction slowing a sliding block", "work is done")],
            "Is work done in this case: {k}?", None, ["only power is done", "negative mass"], "{k}: {v}"),
           ("Units and terms", [("joule", "unit of work and energy"), ("watt", "unit of power, one joule per second"), ("newton", "unit of force"), ("kilowatt-hour", "unit of electrical energy on bills"),
                                ("horsepower", "about 746 watts"), ("work", "force times displacement in the force's direction"), ("power", "the rate of doing work"), ("efficiency", "useful output work ÷ input work")],
            "What is a {k}?", "Which unit or term is this: {v}?"),
           ("More or less power?", {"more power": ["running up the stairs", "a 100 W bulb compared with a 40 W bulb", "lifting a box in 2 s instead of 5 s", "a sports car engine", "a 1,500 W hair dryer", "a crane lifting quickly"],
                                    "less power": ["walking up the stairs", "a 40 W bulb compared with a 100 W bulb", "lifting a box in 5 s instead of 2 s", "a lawn mower engine", "a 5 W night light", "a crane lifting slowly"]},
            "Which of these needs or uses {g}?", "Which of these does NOT need or use {g}?")],
          ["W = Fd.", "Work is measured in joules.", "Power is measured in watts.", "No work is done if the object does not move.", "Running up stairs takes more power than walking.",
           "A force perpendicular to motion does no work.", "P = W ÷ t.", "Lifting a box at constant speed takes work equal to mgh."],
          [("Pushing on a wall that does not move does work.", "No displacement means no work."), ("Power is measured in joules.", "Power is in watts."), ("Work and power are the same quantity.", "Power is work per unit time."),
           ("Carrying a box horizontally at constant height does work on it by lifting.", "The lifting force is perpendicular to motion."), ("A watt equals one newton.", "A watt equals one joule per second."),
           ("Walking up stairs takes more power than running.", "Running takes more power."), ("W = F ÷ d.", "W = Fd.")],
          "work and power", "energy", calc=c_work),

        H("Waves", "P.8A", "simple-harmonic-motion", "Simple Harmonic Motion", "Simple Harmonic Motion",
          "Examine and describe simple harmonic motion such as masses on springs and pendulums and wave energy propagation in various types of media.",
          "restoring forces, period and frequency, springs, pendulums and energy in oscillations",
          "T = 1 ÷ f.",
          "A pendulum's period depends on its length; a spring's depends on mass and stiffness. Energy changes between kinetic and potential.",
          "<p><b>Simple harmonic motion</b> (SHM) is back-and-forth motion caused by a <b>restoring force</b> that points toward equilibrium and grows with displacement (Hooke's law, F = kx).</p>"
          "<ul><li><b>Period</b> T = time for one cycle; <b>frequency</b> f = 1 ÷ T (hertz).</li><li><b>Pendulum</b>: T = 2π√(L/g), so it depends on length, not on mass or (small) amplitude.</li>"
          "<li><b>Mass on a spring</b>: T = 2π√(m/k).</li><li>Speed is greatest at equilibrium (max kinetic energy) and zero at the ends (max potential energy).</li>"
          "<li>Waves carry the energy of oscillations through media such as springs, strings, water and air.</li></ul>",
          [("A pendulum swings 10 times in 20 s. What is its period?", ["T = 20 ÷ 10"], "2 s"), ("Where is a swinging pendulum moving fastest?", ["Potential energy becomes kinetic energy."], "at the bottom (equilibrium)")],
          ["Thinking a heavier pendulum bob swings faster. Period does not depend on mass.", "Mixing up period and frequency.", "Thinking speed is greatest at the ends."],
          [("How can you make a pendulum clock run slower?", "Make the pendulum longer; a longer pendulum has a longer period."),
           ("Why does a stiffer spring vibrate faster?", "A larger spring constant k gives a stronger restoring force and a shorter period.")],
          [("SHM terms", [("period", "time for one complete cycle"), ("frequency", "cycles per second"), ("amplitude", "maximum distance from equilibrium"),
                          ("equilibrium position", "the rest position where the net force is zero"), ("restoring force", "a force pointing back toward equilibrium"),
                          ("spring constant", "a measure of a spring's stiffness"), ("Hooke's law", "F = kx"), ("hertz", "the unit of frequency")],
            "What is the {k}?", "Which term is this: {v}?"),
           ("What changes the period?", [("making a pendulum longer", "the period increases"), ("making a pendulum shorter", "the period decreases"),
                                         ("using a heavier pendulum bob", "the period stays the same"), ("adding mass to a spring", "the period increases"),
                                         ("using a stiffer spring", "the period decreases"), ("taking a pendulum to the Moon", "the period increases because g is smaller"),
                                         ("a slightly larger pendulum swing", "the period stays about the same")],
            "What happens to the period when {k}?", "Which change makes it so that {v}?"),
           ("Energy in an oscillation", {"a point of maximum kinetic energy": ["a pendulum at the bottom of its swing", "a spring mass passing equilibrium", "the middle of a swing's path", "a child on a swing at the lowest point", "a guitar string passing its rest position", "a bobbing mass at its rest point"],
                                         "a point of maximum potential energy": ["a pendulum at the top of its swing", "a spring at its greatest stretch", "a spring fully compressed", "a child on a swing at the highest point", "a guitar string at its farthest displacement", "a bobbing mass at its lowest point"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Period equals 1 divided by frequency.", "A pendulum's period depends on its length.", "A pendulum's period does not depend on the bob's mass.", "Hooke's law is F = kx.",
           "Speed is greatest at equilibrium.", "Adding mass to a spring increases its period.", "Frequency is measured in hertz.", "A restoring force points toward equilibrium."],
          [("A heavier bob makes a pendulum swing faster.", "Period does not depend on mass."), ("Frequency equals the period.", "f = 1 ÷ T."), ("Speed is greatest at the ends of the swing.", "Speed is zero at the ends."),
           ("A longer pendulum has a shorter period.", "A longer pendulum has a longer period."), ("A stiffer spring vibrates more slowly.", "A stiffer spring vibrates faster."),
           ("The restoring force points away from equilibrium.", "It points toward equilibrium."), ("Amplitude is the time for one cycle.", "Amplitude is the maximum displacement.")],
          "simple harmonic motion", "waves-and-light", calc=c_shm),

        H("Waves", "P.8D, P.8G", "wave-behavior-mirrors-and-lenses", "Wave Behavior, Mirrors and Lenses", "Wave Behavior and Lenses",
          "Investigate behaviors of waves, including reflection, refraction, diffraction, interference, standing waves, the Doppler effect and polarization and superposition, and describe and predict image formation as a consequence of reflection from a plane mirror and refraction through a thin convex lens.",
          "reflection, refraction, diffraction, interference, Doppler effect, plane mirrors and convex lenses",
          "Angle of incidence = angle of reflection.",
          "A plane mirror makes a virtual image as far behind it as the object is in front. A convex lens makes a real image of objects beyond f.",
          "<ul><li><b>Reflection</b>: a wave bounces off a surface; angle of incidence = angle of reflection.</li><li><b>Refraction</b>: a wave bends as it changes speed entering a new medium.</li>"
          "<li><b>Diffraction</b>: a wave spreads around obstacles or through openings. <b>Interference</b>: overlapping waves add (constructive) or cancel (destructive). <b>Standing waves</b> have nodes and antinodes.</li>"
          "<li><b>Doppler effect</b>: a source moving toward you sounds higher; moving away, lower.</li></ul>"
          "<p><b>Plane mirror</b>: the image is virtual, upright, the same size and the same distance behind the mirror. <b>Convex lens</b>: 1/f = 1/dₒ + 1/dᵢ. Object beyond f → real, inverted image; object inside f → virtual, upright, enlarged image (a magnifying glass).</p>",
          [("A siren on an ambulance moves away from you. How does its pitch sound?", ["Waves spread out behind a moving source."], "lower"),
           ("An object is 30 cm from a convex lens with f = 10 cm. Where is the image?", ["1/dᵢ = 1/10 − 1/30 = 2/30"], "15 cm on the other side, real and inverted")],
          ["Thinking a plane mirror image is behind the glass surface at half the distance.", "Thinking the Doppler effect changes the speed of sound. It changes the observed frequency.",
           "Mixing up diffraction and refraction."],
          [("Why does a straw look bent in water?", "Light refracts as it passes from water to air, changing direction at the surface."),
           ("What are noise-canceling headphones based on?", "Destructive interference: the headphones make a sound wave that cancels incoming noise.")],
          [("Wave behaviors", [("reflection", "a wave bounces off a surface"), ("refraction", "a wave bends as its speed changes in a new medium"), ("diffraction", "a wave spreads around an obstacle or through a gap"),
                               ("constructive interference", "overlapping crests add to a larger wave"), ("destructive interference", "a crest and trough cancel"),
                               ("standing wave", "a wave pattern with fixed nodes and antinodes"), ("Doppler effect", "the observed frequency changes when the source or observer moves"),
                               ("polarization", "filtering a transverse wave to vibrate in one plane")],
            "What does the term {k} mean?", "Which behavior is this: {v}?"),
           ("Examples", [("an echo in a canyon", "reflection"), ("a straw looking bent in water", "refraction"), ("hearing a voice around a corner", "diffraction"),
                         ("a rainbow forming in raindrops", "refraction"), ("noise-canceling headphones", "interference"), ("a guitar string vibrating in segments", "standing wave"),
                         ("a passing train's horn dropping in pitch", "Doppler effect"), ("glare reduced by sunglasses", "polarization"), ("seeing yourself in a mirror", "reflection")],
            "Which wave behavior explains {k}?", "Which example shows {v}?", (), "{k}: {v}"),
           ("Images", [("plane mirror", "virtual, upright, same size, same distance behind the mirror"), ("convex lens, object beyond 2f", "real, inverted and smaller"),
                       ("convex lens, object at 2f", "real, inverted and the same size"), ("convex lens, object between f and 2f", "real, inverted and larger"),
                       ("convex lens, object inside f", "virtual, upright and larger"), ("magnifying glass", "a convex lens with the object inside the focal point"),
                       ("camera lens", "makes a real, smaller image on the sensor")],
            "What image is formed by a {k}?", "Which setup forms an image that is {v}?")],
          ["The angle of incidence equals the angle of reflection.", "Refraction happens when a wave changes speed.", "A plane mirror forms a virtual image.", "A source moving away sounds lower in pitch.",
           "A magnifying glass is a convex lens.", "Destructive interference can cancel sound.", "Diffraction lets sound bend around corners.", "A convex lens can form a real, inverted image."],
          [("A plane mirror forms a real image in front of the mirror.", "The image is virtual and behind the mirror."), ("The Doppler effect changes the speed of sound in air.", "It changes the observed frequency."),
           ("Refraction is a wave bouncing back.", "That is reflection; refraction is bending."), ("A source moving toward you sounds lower.", "It sounds higher."),
           ("A convex lens always forms upright images.", "It forms inverted real images for objects beyond f."), ("Constructive interference makes waves smaller.", "It makes them larger."),
           ("Diffraction only happens with light.", "All waves can diffract.")],
          "wave behavior and optics", "waves-and-light", calc=c_optics),

        H("Quantum Phenomena", "P.9B, P.9D", "polarization-and-quantum-applications", "Polarization and Quantum Applications", "Polarization and Quantum",
          "Investigate Malus's law and describe examples of applications of wave polarization, including 3-D movie glasses and LCD computer screens, and give examples of applications of quantum phenomena, including the Heisenberg uncertainty principle, quantum computing and cybersecurity.",
          "polarizers, Malus's law, 3-D glasses, LCD screens, the uncertainty principle, qubits and quantum cryptography",
          "Malus's law: I = I₀ cos² θ.",
          "Polarizers pass light vibrating in one plane. Quantum ideas such as uncertainty and superposition power quantum computers and secure communication.",
          "<p>Light is a transverse wave, so it can be <b>polarized</b>. A polarizing filter passes only the part of the light vibrating along its axis.</p>"
          "<ul><li>Unpolarized light through one polarizer: half the intensity gets through.</li><li><b>Malus's law</b>: polarized light through a second polarizer at angle θ: I = I₀ cos² θ. At 90°, no light passes.</li>"
          "<li>Uses: polarized sunglasses cut glare, 3-D movie glasses send a different image to each eye, LCD screens control light with liquid crystals between polarizers.</li></ul>"
          "<p><b>Quantum applications</b>: the <b>Heisenberg uncertainty principle</b> says position and momentum cannot both be known exactly. <b>Qubits</b> can be in a superposition of 0 and 1, which quantum computers use. <b>Quantum cryptography</b> detects eavesdroppers because measuring a quantum state disturbs it.</p>",
          [("Polarized light of 100 W/m² passes through a polarizer at 60°. What intensity gets through?", ["cos 60° = 0.5, cos² 60° = 0.25", "100 × 0.25"], "25 W/m²"),
           ("Why can't sound be polarized?", ["Polarization needs a transverse wave."], "sound in air is a longitudinal wave")],
          ["Thinking polarizers block light at 0°. At 0°, all polarized light passes.", "Using cos θ instead of cos² θ.", "Thinking a qubit is just a faster ordinary bit."],
          [("How do polarized sunglasses reduce glare?", "Light reflected from water or roads is partly polarized horizontally, and the lenses block horizontally polarized light."),
           ("Why is quantum key distribution secure?", "Any attempt to measure the photons changes their states, so the users can detect an eavesdropper.")],
          [("Polarization uses", [("polarized sunglasses", "to block horizontally polarized glare from water and roads"), ("3-D movie glasses", "to send a different image to each eye"),
                                  ("an LCD screen", "to control light with liquid crystals between polarizers"), ("a photographer's polarizing filter", "to darken skies and remove reflections"),
                                  ("stress analysis in plastics", "to show colored stress patterns between crossed polarizers"), ("crossed polarizers", "to block all light at 90°")],
            "How is polarization used in {k}?", "Which device or setup is used {v}?", (), "{k}: used {v}"),
           ("Quantum ideas", [("Heisenberg uncertainty principle", "position and momentum cannot both be known exactly"), ("qubit", "a quantum bit that can be in a superposition of 0 and 1"),
                              ("superposition", "a quantum system existing in a combination of states"), ("entanglement", "linked particles whose measurements are correlated"),
                              ("quantum cryptography", "secure communication that reveals eavesdropping"), ("photon", "a quantum of light"), ("quantum computer", "a computer that uses qubits"),
                              ("quantum tunneling", "a particle passing through a barrier it classically could not cross")],
            "What does the term {k} mean?", "Which quantum idea is this: {v}?"),
           ("Can it be polarized?", {"a wave that can be polarized": ["visible light", "radio waves", "microwaves", "a wave on a rope", "infrared light", "ultraviolet light"],
                                     "a wave that cannot be polarized": ["sound in air", "ultrasound in water", "a compression wave in a spring", "P waves in Earth", "a sound wave in steel", "longitudinal waves"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Only transverse waves can be polarized.", "Malus's law is I = I₀ cos² θ.", "Crossed polarizers at 90° block the light.", "LCD screens use polarizers.", "Polarized sunglasses reduce glare.",
           "A qubit can be in a superposition of states.", "Measuring a quantum state can disturb it.", "The uncertainty principle limits how exactly position and momentum can be known."],
          [("Sound in air can be polarized.", "Sound in air is longitudinal and cannot be polarized."), ("At 0°, a polarizer blocks all polarized light.", "At 0°, the light passes."),
           ("Malus's law uses cos θ, not cos² θ.", "I = I₀ cos² θ."), ("A qubit can only be 0 or 1.", "It can be in a superposition."),
           ("The uncertainty principle comes from poor instruments.", "It is a basic property of nature."), ("3-D glasses work by making the screen brighter.", "They send different images to each eye."),
           ("Quantum cryptography cannot detect eavesdropping.", "Eavesdropping disturbs the quantum states and can be detected.")],
          "polarization and quantum phenomena", "waves-and-light", calc=c_optics),
    ]


def ESS():
    return [
        H("Earth in Space and Time", "ESS.5A, ESS.5C", "formation-of-the-solar-system-and-moon", "Formation of the Solar System and the Moon", "Solar System Formation",
          "Analyze how gravitational condensation of solar nebular gas and dust can lead to the accretion of planetesimals and protoplanets, and examine past and current hypotheses about the origin of the Moon, including the collision of Earth with a Mars-sized planetesimal.",
          "the solar nebula, accretion, the frost line, planetesimals and the giant-impact hypothesis",
          "Gravity pulled a nebula into the Sun and planets.",
          "Dust grains stuck together into planetesimals and protoplanets. The Moon most likely formed after a Mars-sized body hit the early Earth.",
          "<p>About 4.6 billion years ago a cloud of gas and dust (the <b>solar nebula</b>) collapsed under gravity. It spun faster and flattened into a disk, with the young Sun at the center.</p>"
          "<ul><li>Dust grains collided and stuck together (<b>accretion</b>) into <b>planetesimals</b>, which grew into <b>protoplanets</b>.</li>"
          "<li>Inside the <b>frost line</b> only rock and metal could condense, forming the rocky inner planets; beyond it ices also condensed, so giant planets grew and captured gas.</li></ul>"
          "<p><b>Moon origin</b>: the leading <b>giant-impact hypothesis</b> says a Mars-sized body (Theia) hit Earth, and debris formed the Moon. Evidence: Moon rocks match Earth's mantle isotopes, the Moon has a small iron core, and Moon rocks show the Moon was once molten. Older ideas: capture, fission and co-formation.</p>",
          [("Why are the inner planets rocky?", ["Near the Sun it was too warm for ices to condense."], "only rock and metal could condense inside the frost line"),
           ("What evidence supports the giant-impact hypothesis?", ["Compare Moon rocks with Earth rocks."], "Moon rocks have oxygen isotopes like Earth's mantle")],
          ["Thinking planets formed separately from the Sun at different times.", "Thinking the Moon was captured as the main accepted idea.", "Thinking the nebula was already shaped like planets."],
          [("Why is the solar system mostly flat?", "The spinning nebula flattened into a disk, so planets formed in nearly the same plane and orbit in the same direction."),
           ("Why does the Moon have such a small iron core?", "In the giant impact, most of Earth's and Theia's iron stayed in Earth; the Moon formed mostly from mantle material.")],
          [("Formation terms", [("solar nebula", "the cloud of gas and dust that formed the solar system"), ("accretion", "small particles sticking together to grow larger"),
                                ("planetesimal", "a rocky or icy body kilometers across that formed from dust"), ("protoplanet", "a large body growing into a planet"),
                                ("frost line", "the distance beyond which ices could condense"), ("protoplanetary disk", "the flattened spinning disk around the young Sun"),
                                ("differentiation", "dense material sinking to form layers inside a planet"), ("solar wind", "charged particles from the Sun that cleared remaining gas")],
            "What does the term {k} mean?", "Which term is this: {v}?"),
           ("Moon hypotheses", [("giant-impact hypothesis", "a Mars-sized body hit Earth and debris formed the Moon"), ("capture hypothesis", "Earth's gravity captured a passing body"),
                                ("fission hypothesis", "a fast-spinning Earth threw off part of itself"), ("co-formation hypothesis", "Earth and the Moon formed together from the same cloud"),
                                ("Theia", "the name for the Mars-sized body in the impact hypothesis"), ("lunar magma ocean", "evidence that the early Moon was molten")],
            "What does the {k} say or mean?", "Which idea is this: {v}?"),
           ("Inner or outer planets?", {"a feature of the inner planets": ["rocky surfaces", "formed inside the frost line", "small size", "few or no moons", "high density", "no rings"],
                                        "a feature of the outer planets": ["large size", "thick atmospheres of hydrogen and helium", "formed beyond the frost line", "many moons", "ring systems", "low density"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["The solar system formed from a nebula about 4.6 billion years ago.", "Gravity caused the nebula to collapse.", "Planetesimals grew by accretion.", "The inner planets are rocky.",
           "Giant planets formed beyond the frost line.", "The giant-impact hypothesis is the leading idea for the Moon's origin.", "Moon rocks are similar to Earth's mantle.", "The nebula flattened into a disk."],
          [("The planets formed long before the Sun.", "The Sun and planets formed from the same nebula at about the same time."), ("The inner planets are made mostly of ice.", "They are rocky."),
           ("The Moon has a large iron core like Earth.", "The Moon's iron core is small."), ("Accretion means particles moving apart.", "Accretion means particles sticking together."),
           ("Giant planets formed inside the frost line.", "They formed beyond it."), ("The capture hypothesis is the leading explanation for the Moon.", "The giant-impact hypothesis is."),
           ("The solar nebula was shaped like a cube.", "It flattened into a spinning disk.")],
          "the solar system's formation", "earth-and-space"),

        H("Earth in Space and Time", "ESS.7A, ESS.7B", "relative-and-radiometric-dating", "Relative and Radiometric Dating", "Dating Rocks",
          "Describe how radiometric dating methods determine the ages of igneous rocks and meteorites and evaluate their precision, reliability and limitations, and apply relative dating methods, including principles of stratigraphy and index fossils, to place rock layers in order.",
          "superposition, cross-cutting relationships, unconformities, index fossils, half-life and isotopes",
          "Relative dating orders; radiometric dating gives years.",
          "Lower layers are usually older. A half-life is the time for half of a radioactive isotope to decay.",
          "<p><b>Relative dating</b> puts events in order.</p><ul><li><b>Superposition</b>: in undisturbed layers, the oldest is at the bottom.</li><li><b>Original horizontality</b>: sediments are laid down flat.</li>"
          "<li><b>Cross-cutting relationships</b>: a fault or intrusion is younger than the rocks it cuts.</li><li><b>Unconformity</b>: a gap from erosion or no deposition. <b>Index fossils</b> (widespread, short-lived species) date and match layers.</li></ul>"
          "<p><b>Radiometric dating</b> uses the steady decay of isotopes. After each <b>half-life</b>, half the parent isotope remains. It works best on igneous rocks and meteorites; carbon-14 (half-life 5,730 years) dates organic remains younger than about 50,000 years.</p>",
          [("A dike of granite cuts through three layers of sandstone. Which is younger?", ["Cross-cutting relationships."], "the granite dike"),
           ("A rock has 1/4 of its original uranium-235 left. How many half-lives have passed?", ["1 → 1/2 → 1/4"], "2 half-lives")],
          ["Thinking carbon-14 can date dinosaur bones. It works only for about the last 50,000 years.", "Thinking a fault is older than the layers it cuts.", "Thinking half the isotope is gone after two half-lives. Three-quarters is gone."],
          [("Why is radiometric dating used mainly on igneous rocks?", "The radioactive 'clock' starts when minerals crystallize from magma; sedimentary rocks are made of older grains."),
           ("What makes a good index fossil?", "It lived for a short time, was widespread, was abundant and is easy to recognize.")],
          [("Relative dating principles", [("law of superposition", "the oldest undisturbed layer is at the bottom"), ("original horizontality", "sediment layers form flat"),
                                           ("cross-cutting relationships", "a feature that cuts rock is younger than the rock"), ("unconformity", "a gap in the rock record"),
                                           ("index fossil", "a short-lived, widespread fossil used to date layers"), ("inclusions", "pieces of rock inside another are older than it"),
                                           ("faunal succession", "fossils appear in a definite order in layers"), ("correlation", "matching rock layers from different places")],
            "What does the term {k} mean?", "Which principle or term is this: {v}?"),
           ("Isotopes", [("carbon-14", "half-life of 5,730 years, dates once-living material"), ("uranium-238", "half-life of 4.5 billion years, dates the oldest rocks"),
                         ("potassium-40", "half-life of 1.25 billion years, dates volcanic rocks"), ("parent isotope", "the radioactive isotope that decays"),
                         ("daughter isotope", "the stable product of decay"), ("half-life", "time for half of the parent isotope to decay"),
                         ("radiometric dating", "finding an absolute age from isotope ratios"), ("meteorite dating", "shows the solar system is about 4.6 billion years old")],
            "What does the term {k} mean?", "Which isotope or term is this: {v}?"),
           ("Relative or absolute?", {"a relative dating method": ["superposition", "cross-cutting relationships", "index fossils", "unconformities", "correlation of layers", "inclusions"],
                                      "an absolute (numeric) dating method": ["carbon-14 dating", "uranium-lead dating", "potassium-argon dating", "counting tree rings", "counting ice core layers", "rubidium-strontium dating"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["The oldest undisturbed layer is at the bottom.", "A fault is younger than the rocks it cuts.", "After one half-life, half the parent isotope remains.", "Index fossils help match rock layers.",
           "Carbon-14 dates once-living material.", "Radiometric dating works best on igneous rocks.", "An unconformity is a gap in the rock record.", "Meteorites help date the solar system."],
          [("Carbon-14 can date 100-million-year-old dinosaur bones.", "Carbon-14 works for about the last 50,000 years."), ("A fault is older than the rocks it cuts.", "It is younger."),
           ("After two half-lives, half the isotope remains.", "One quarter remains."), ("The top layer is the oldest in undisturbed rocks.", "The bottom layer is the oldest."),
           ("Index fossils lived for a very long time.", "Good index fossils lived for a short time."), ("Relative dating gives exact ages in years.", "Relative dating only gives order."),
           ("Sedimentary rocks are the best for radiometric dating.", "Igneous rocks are best.")],
          "dating rocks", "earths-systems", calc=c_dating),

        H("Solid Earth", "ESS.8G", "plate-boundaries", "Plate Boundaries", "Plate Boundaries",
          "Distinguish the location, type and relative motion of convergent, divergent and transform plate boundaries using evidence from the distribution of earthquakes and volcanoes.",
          "divergent, convergent and transform boundaries, the features they make and earthquake and volcano patterns",
          "Divergent apart, convergent together, transform sideways.",
          "Most earthquakes and volcanoes occur along plate boundaries. Deep earthquakes and volcanic arcs mark subduction zones.",
          "<ul><li><b>Divergent</b>: plates move apart. Mid-ocean ridges (Mid-Atlantic Ridge), rift valleys (East Africa). Shallow earthquakes and basaltic volcanoes.</li>"
          "<li><b>Convergent</b>: plates move together. Ocean-continent: subduction, trench and volcanic mountains (Andes). Ocean-ocean: trench and island arc (Japan, Mariana Trench). Continent-continent: tall mountains with no volcanoes (Himalayas). Earthquakes from shallow to very deep.</li>"
          "<li><b>Transform</b>: plates slide past each other (San Andreas Fault). Shallow earthquakes, no volcanoes.</li></ul>"
          "<p>The <b>Ring of Fire</b> around the Pacific has many subduction zones, so it has most of the world's volcanoes and large earthquakes.</p>",
          [("Earthquakes get deeper going inland from a trench, and volcanoes form on land. What boundary is this?", ["A dipping zone of quakes marks a sinking plate."], "an ocean-continent convergent boundary (subduction)"),
           ("Why are there no volcanoes in the Himalayas?", ["Both plates are continental and too buoyant to subduct."], "it is a continent-continent collision")],
          ["Thinking transform boundaries make volcanoes.", "Thinking all convergent boundaries have subduction. Continent-continent collisions do not.", "Thinking plates move fast. They move a few centimeters per year."],
          [("Why does the denser plate subduct?", "Oceanic lithosphere is denser than continental lithosphere, so it sinks beneath it."),
           ("What is a hot spot?", "A plume of hot mantle that makes volcanoes away from plate boundaries, such as Hawaii.")],
          [("Boundary types", [("divergent boundary", "plates move apart"), ("convergent boundary", "plates move toward each other"), ("transform boundary", "plates slide past each other"),
                               ("subduction zone", "one plate sinks beneath another"), ("mid-ocean ridge", "an underwater mountain chain at a divergent boundary"),
                               ("trench", "a deep ocean valley where a plate subducts"), ("rift valley", "a valley where a continent is splitting"), ("volcanic island arc", "a curved chain of volcanic islands at an ocean-ocean boundary")],
            "What is a {k}?", "Which term is this: {v}?"),
           ("Examples", [("the Mid-Atlantic Ridge", "divergent"), ("the East African Rift", "divergent"), ("Iceland", "divergent"), ("the Andes Mountains", "convergent ocean-continent"),
                         ("the Cascade volcanoes", "convergent ocean-continent"), ("the Himalayas", "convergent continent-continent"), ("Japan", "convergent ocean-ocean"),
                         ("the Mariana Trench", "convergent ocean-ocean"), ("the San Andreas Fault", "transform")],
            "What kind of boundary formed {k}?", "Which feature is at a {v} boundary?", (), "{k}: {v}"),
           ("Features", {"a feature of convergent boundaries": ["deep ocean trenches", "volcanic island arcs", "folded mountain ranges", "deep earthquakes", "subduction zones", "explosive volcanoes"],
                         "a feature of divergent boundaries": ["mid-ocean ridges", "rift valleys", "new oceanic crust", "seafloor spreading", "shallow earthquakes along a ridge", "pillow basalts"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Plates move apart at divergent boundaries.", "The San Andreas Fault is a transform boundary.", "Subduction happens at convergent boundaries.", "Mid-ocean ridges form at divergent boundaries.",
           "The Himalayas formed from a continent-continent collision.", "Deep earthquakes occur at subduction zones.", "Most volcanoes are near plate boundaries.", "Oceanic plates are denser than continental plates."],
          [("Transform boundaries form many volcanoes.", "Transform boundaries have earthquakes but no volcanoes."), ("Mid-ocean ridges form at convergent boundaries.", "They form at divergent boundaries."),
           ("Continental plates subduct beneath oceanic plates.", "Denser oceanic plates subduct."), ("Plates move several meters per day.", "They move a few centimeters per year."),
           ("The Himalayas have many volcanoes from subduction.", "They formed by collision with no subduction volcanoes."), ("Deep earthquakes occur at mid-ocean ridges.", "Ridges have shallow earthquakes."),
           ("Earthquakes are spread evenly over Earth.", "They are concentrated along plate boundaries.")],
          "plate boundaries", "earths-systems"),

        H("Solid Earth", "ESS.9A", "reading-topographic-and-geologic-maps", "Reading Topographic and Geologic Maps", "Topographic and Geologic Maps",
          "Interpret Earth surface features using a variety of methods such as satellite imagery, aerial photography, and topographic and geologic maps.",
          "contour lines, contour intervals, slope, relief, map scales, geologic map symbols and satellite images",
          "Close contour lines mean a steep slope.",
          "Contour lines connect points of equal elevation. V-shaped contours point upstream. Geologic maps show rock units and their ages.",
          "<p><b>Topographic maps</b> show elevation with <b>contour lines</b>.</p><ul><li>The <b>contour interval</b> is the elevation change between lines. Every fifth line is a darker <b>index contour</b>.</li>"
          "<li>Lines close together = steep; far apart = gentle. Closed circles = hilltops; hachured circles = depressions.</li><li>Where contours cross a stream they form a <b>V pointing upstream</b>.</li></ul>"
          "<p><b>Geologic maps</b> use colors and symbols for rock units, faults and the strike and dip of layers. <b>Satellite images</b> and <b>aerial photos</b> show land use, floods, fires and landforms over large areas and over time.</p>",
          [("On a map, contour lines are crowded on the east side of a hill. Which side is steeper?", ["Closer lines mean a faster change in elevation."], "the east side"),
           ("Contours form a V that points north where they cross a creek. Which way does the creek flow?", ["The V points upstream."], "south")],
          ["Thinking contour lines can cross. They never cross.", "Thinking a V in contours points downstream.", "Confusing the contour interval with the map scale."],
          [("What is relief?", "The difference between the highest and lowest elevations in an area."),
           ("How can satellite images help after a flood?", "Comparing images before and after shows which areas were covered by water and how the land changed.")],
          [("Map features", [("contour line", "connects points of equal elevation"), ("contour interval", "elevation difference between neighboring contour lines"), ("index contour", "a darker, labeled contour line"),
                             ("closely spaced contours", "a steep slope"), ("widely spaced contours", "a gentle slope"), ("closed circular contours", "a hilltop"),
                             ("hachured contours", "a depression"), ("V-shaped contours", "a stream valley; the V points upstream"), ("relief", "the difference between highest and lowest points")],
            "On a topographic map, what does this show: {k}?", "Which map feature shows {v}?"),
           ("Map tools", [("topographic map", "shows elevation and landforms with contour lines"), ("geologic map", "shows rock units, ages and faults"), ("satellite image", "shows large areas from space"),
                          ("aerial photograph", "a picture taken from an airplane or drone"), ("map scale", "relates map distance to real distance"), ("legend", "explains map symbols and colors"),
                          ("strike and dip symbol", "shows the direction and tilt of rock layers"), ("profile", "a side view of elevation along a line")],
            "What does a {k} show or do?", "Which tool or feature is this: {v}?"),
           ("Steep or gentle?", {"a sign of a steep slope": ["contour lines very close together", "a cliff face", "many lines in a short distance", "a canyon wall", "a rapid change in elevation", "contour lines nearly touching"],
                                 "a sign of a gentle slope": ["contour lines far apart", "a wide floodplain", "few lines over a long distance", "a coastal plain", "a slow change in elevation", "a flat prairie"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Contour lines connect points of equal elevation.", "Close contour lines show a steep slope.", "Contour lines never cross.", "V-shaped contours point upstream.",
           "A geologic map shows rock units.", "The contour interval is the same across a map.", "Satellite images can show changes over time.", "Closed circles of contours often show hilltops."],
          [("Contour lines often cross each other.", "Contour lines never cross."), ("Widely spaced contours show a steep slope.", "They show a gentle slope."),
           ("V-shaped contours point downstream.", "They point upstream."), ("The contour interval is the map scale.", "The interval is an elevation difference; the scale is distance."),
           ("Geologic maps only show roads and cities.", "They show rock units, faults and structures."), ("Hachured contours show hilltops.", "Hachures show depressions."),
           ("Satellite images cannot show landforms.", "They show many landforms and changes.")],
          "maps", "earths-systems", calc=c_map),

        H("Fluid Earth", "ESS.10A, ESS.10B, ESS.10C", "ocean-circulation", "Ocean Circulation", "Ocean Circulation",
          "Describe how the composition and structure of the oceans lead to thermohaline circulation, model how changes to the deep ocean affect thermohaline circulation, and analyze how wind, tides, the Coriolis effect, density and ocean basin shape drive surface ocean circulation.",
          "density, salinity and temperature, the global conveyor belt, gyres, the Coriolis effect and upwelling",
          "Cold, salty water sinks and drives deep currents.",
          "Winds and the Coriolis effect drive surface currents in gyres. Density differences drive the slow deep circulation that links the world's oceans.",
          "<p>The ocean is layered: a warm mixed surface layer, the <b>thermocline</b> where temperature drops quickly, and cold deep water.</p>"
          "<ul><li><b>Thermohaline circulation</b>: water near Greenland and Antarctica becomes cold and salty (sea ice forming leaves salt behind), so it is dense and sinks. It spreads through the deep oceans and rises again, a loop that takes about 1,000 years (the global conveyor belt).</li>"
          "<li>Adding fresh water (melting ice) makes surface water less dense and can slow this circulation.</li>"
          "<li><b>Surface currents</b> are driven by winds, deflected by the <b>Coriolis effect</b> (right in the Northern Hemisphere) and shaped by continents into <b>gyres</b>. The Gulf Stream carries warm water from the Gulf of Mexico toward Europe.</li><li><b>Upwelling</b> brings cold, nutrient-rich water up along some coasts.</li></ul>",
          [("Why does water sink near Greenland?", ["Cold water is dense.", "Sea ice formation leaves salty water behind."], "it is cold and salty, so it is dense"),
           ("Which way do gyres in the Northern Hemisphere rotate?", ["The Coriolis effect deflects to the right."], "clockwise")],
          ["Thinking deep currents are driven mainly by wind.", "Thinking warm water sinks.", "Thinking the Coriolis effect deflects currents left in the Northern Hemisphere."],
          [("How does the Gulf Stream affect climate?", "It carries heat northward, making western Europe milder than other places at the same latitude."),
           ("Why are upwelling zones good for fishing?", "Upwelling brings nutrients to the surface, which feed plankton and the fish that eat them.")],
          [("Ocean terms", [("thermohaline circulation", "deep currents driven by differences in temperature and salinity"), ("salinity", "the amount of dissolved salt in seawater"),
                            ("thermocline", "the layer where temperature drops quickly with depth"), ("gyre", "a large circular system of surface currents"),
                            ("Coriolis effect", "deflection of moving water by Earth's rotation"), ("upwelling", "cold, nutrient-rich water rising to the surface"),
                            ("Gulf Stream", "a warm current flowing from the Gulf of Mexico across the Atlantic"), ("global conveyor belt", "the worldwide loop of deep and surface currents")],
            "What is the {k}?", "Which term is this: {v}?"),
           ("Density", [("cold, salty water", "very dense; sinks"), ("warm, fresh water", "least dense; floats"), ("melting glacier water", "lowers surface salinity"),
                        ("sea ice forming", "leaves salt behind and raises salinity"), ("evaporation in hot regions", "raises surface salinity"), ("heavy rainfall", "lowers surface salinity"),
                        ("warming surface water", "makes it less dense")],
            "What is true of {k}?", "What has this effect: {v}?"),
           ("Drivers", {"a driver of surface currents": ["wind", "the Coriolis effect", "the shape of ocean basins", "continents blocking flow", "trade winds", "the westerlies"],
                        "a driver of deep currents": ["water temperature", "salinity", "density differences", "sea ice formation", "cooling near the poles", "sinking water near Antarctica"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Cold, salty water is dense and sinks.", "Wind drives surface currents.", "The Coriolis effect deflects currents to the right in the Northern Hemisphere.", "Gyres are large circular current systems.",
           "Melting ice can slow thermohaline circulation.", "The Gulf Stream carries warm water northeast.", "Upwelling brings nutrients to the surface.", "Deep ocean circulation takes centuries."],
          [("Warm water sinks to form deep currents.", "Cold, salty water sinks."), ("Deep currents are driven mainly by wind.", "They are driven by density differences."),
           ("The Coriolis effect deflects currents left in the Northern Hemisphere.", "It deflects them to the right."), ("Fresh water is denser than salt water.", "Salt water is denser."),
           ("The Gulf Stream is a cold current.", "It is a warm current."), ("Upwelling brings warm, nutrient-poor water up.", "It brings cold, nutrient-rich water."),
           ("Thermohaline circulation completes a loop in a week.", "It takes about 1,000 years.")],
          "ocean circulation", "earths-systems"),

        H("Fluid Earth", "ESS.11B, ESS.11C", "atmosphere-layers-and-the-greenhouse-effect", "Atmosphere Layers and the Greenhouse Effect", "Atmosphere and Greenhouse Effect",
          "Describe how the atmosphere is stratified and how solar radiation forms the ozone layer, jet stream and atmospheric circulation cells, and model how greenhouse gases trap thermal energy near Earth's surface.",
          "troposphere, stratosphere and the ozone layer, Hadley cells, jet streams and greenhouse gases",
          "Weather is in the troposphere; ozone is in the stratosphere.",
          "Uneven heating makes circulation cells and jet streams. Greenhouse gases absorb infrared energy from Earth and send some back down.",
          "<p>The atmosphere has layers based on temperature: <b>troposphere</b> (weather, temperature falls with height), <b>stratosphere</b> (contains the <b>ozone layer</b>, temperature rises because ozone absorbs UV), <b>mesosphere</b> (meteors burn up) and <b>thermosphere</b> (auroras, very hot but thin).</p>"
          "<ul><li>The equator gets more direct sunlight than the poles. This uneven heating drives <b>Hadley, Ferrel and polar cells</b>, which create the trade winds and westerlies.</li>"
          "<li><b>Jet streams</b> are fast winds near the top of the troposphere, between cells.</li></ul>"
          "<p><b>Greenhouse effect</b>: sunlight passes through the air and warms the ground. The ground gives off infrared radiation, which water vapor, CO₂, methane and nitrous oxide absorb and re-emit, partly back toward the surface. Without it Earth would average about −18 °C; more greenhouse gases trap more heat.</p>",
          [("In which layer do airplanes cruise above most weather?", ["Weather happens in the troposphere."], "the lower stratosphere"),
           ("Which gas absorbs most UV radiation in the stratosphere?", ["It forms a layer 15-35 km up."], "ozone (O₃)")],
          ["Thinking the greenhouse effect is the same as the ozone hole.", "Thinking greenhouse gases block incoming sunlight. They absorb outgoing infrared.", "Thinking temperature always falls with height in every layer."],
          [("Is the greenhouse effect bad?", "The natural greenhouse effect keeps Earth livable. The concern is the extra warming from added greenhouse gases."),
           ("Why does the stratosphere get warmer with height?", "Ozone absorbs ultraviolet sunlight and heats the air, more at higher levels.")],
          [("Layers", [("troposphere", "the lowest layer, where weather happens"), ("stratosphere", "contains the ozone layer"), ("mesosphere", "where most meteors burn up"),
                       ("thermosphere", "where auroras occur"), ("ozone layer", "absorbs much of the Sun's ultraviolet radiation"), ("tropopause", "the boundary at the top of the troposphere"),
                       ("jet stream", "a fast band of wind near the top of the troposphere"), ("Hadley cell", "rising air at the equator and sinking air near 30° latitude")],
            "What is the {k}?", "Which layer or feature is this: {v}?"),
           ("Greenhouse gases", [("carbon dioxide", "released by burning fossil fuels and absorbed by plants"), ("methane", "released by cattle, wetlands and natural gas leaks"),
                                 ("water vapor", "the most abundant greenhouse gas"), ("nitrous oxide", "released by fertilizers"), ("ozone near the ground", "a pollutant and greenhouse gas in smog"),
                                 ("CFCs", "human-made chemicals that damage the ozone layer and trap heat")],
            "Which description fits {k}?", "Which gas is this: {v}?"),
           ("Radiation", {"something greenhouse gases absorb well": ["infrared radiation from the ground", "heat given off by oceans", "outgoing thermal energy", "long-wave radiation", "energy radiated by warm land", "infrared from clouds"],
                          "something that mostly passes through the air": ["visible sunlight", "much of the incoming solar energy", "short-wave radiation from the Sun", "light that reaches the ground", "the blue and green parts of sunlight", "sunlight on a clear day"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["Weather happens in the troposphere.", "The ozone layer is in the stratosphere.", "Ozone absorbs ultraviolet radiation.", "Greenhouse gases absorb infrared radiation.",
           "Without the greenhouse effect, Earth would be much colder.", "Uneven heating drives atmospheric circulation cells.", "Jet streams are fast winds high in the troposphere.", "Water vapor is a greenhouse gas."],
          [("Weather happens mainly in the stratosphere.", "Weather happens in the troposphere."), ("Greenhouse gases block incoming visible sunlight.", "They absorb outgoing infrared."),
           ("The greenhouse effect and the ozone hole are the same thing.", "They are different issues."), ("Temperature falls with height in every layer.", "It rises with height in the stratosphere."),
           ("Without any greenhouse effect Earth would be warmer.", "Earth would be about −18 °C."), ("The ozone layer is at ground level.", "It is about 15-35 km up."),
           ("Nitrogen gas is the main greenhouse gas.", "Nitrogen gas does not absorb infrared well.")],
          "the atmosphere", "earths-systems"),

        H("Fluid Earth", "ESS.11F, ESS.11G", "weather-systems-and-el-nino", "Weather Systems and El Niño", "Weather and El Niño",
          "Explain how thermal energy transfer between the hydrosphere, lithosphere and atmosphere influences weather, and describe how changing surface-ocean conditions, including the El Niño-Southern Oscillation, affect global weather and climate patterns.",
          "air masses, fronts, pressure systems, sea breezes, and El Niño and La Niña",
          "Warm air rises; fronts bring weather changes.",
          "Land heats and cools faster than water. El Niño warms the eastern Pacific and often brings Texas a wet, cool winter; La Niña, a dry one.",
          "<p>Weather comes from energy moving between the ocean, land and air.</p><ul><li>Land heats and cools faster than water, causing <b>sea breezes</b> by day and <b>land breezes</b> at night.</li>"
          "<li><b>Air masses</b> take on the temperature and humidity of where they form. A <b>cold front</b> brings quick, strong storms; a <b>warm front</b> brings steady rain.</li>"
          "<li><b>Low pressure</b>: rising air, clouds and storms. <b>High pressure</b>: sinking air and clear skies.</li><li>Evaporation stores energy as latent heat; condensation in clouds releases it and powers thunderstorms and hurricanes.</li></ul>"
          "<p><b>ENSO</b>: in <b>El Niño</b>, trade winds weaken and warm water spreads to the eastern Pacific; in <b>La Niña</b>, stronger trade winds bring cold water up off South America. These shifts change jet streams and weather worldwide.</p>",
          [("On a hot afternoon at Galveston, which way does the breeze blow?", ["Land warms faster; air over land rises.", "Cooler air from the sea moves in."], "from the sea toward the land"),
           ("What does El Niño usually bring to Texas in winter?", ["The subtropical jet stream strengthens over the southern U.S."], "cooler, wetter weather")],
          ["Thinking El Niño is a single storm.", "Mixing up sea and land breezes.", "Thinking high pressure brings storms."],
          [("Why do hurricanes form over warm ocean water?", "Warm water evaporates; when the vapor condenses in rising air it releases heat that powers the storm."),
           ("What is La Niña?", "The cool phase of ENSO, with colder-than-normal water in the eastern Pacific; it often brings drier, warmer winters to Texas.")],
          [("Weather terms", [("air mass", "a large body of air with similar temperature and humidity"), ("cold front", "cold air pushing under warm air, often with strong storms"),
                              ("warm front", "warm air sliding over cold air, often with steady rain"), ("low-pressure system", "rising air with clouds and storms"),
                              ("high-pressure system", "sinking air with clear skies"), ("sea breeze", "daytime wind from the sea toward warmer land"),
                              ("land breeze", "nighttime wind from cooler land toward the sea"), ("latent heat", "energy released when water vapor condenses")],
            "What is a {k}?", "Which term is this: {v}?"),
           ("ENSO", [("El Niño", "warm surface water spreads to the eastern Pacific"), ("La Niña", "colder than normal water in the eastern Pacific"), ("trade winds during El Niño", "weaken"),
                     ("trade winds during La Niña", "strengthen"), ("Southern Oscillation", "the see-saw of air pressure across the Pacific"), ("Texas winter in El Niño", "often cooler and wetter"),
                     ("Texas winter in La Niña", "often warmer and drier"), ("Peru's coast in El Niño", "upwelling weakens and fishing suffers")],
            "What happens or is true for {k}?", "When or what is this: {v}?"),
           ("Air masses", [("continental polar", "cold and dry, from Canada"), ("maritime tropical", "warm and humid, from the Gulf of Mexico"), ("continental tropical", "hot and dry, from the deserts of Mexico"),
                           ("maritime polar", "cool and moist, from the northern oceans"), ("continental arctic", "extremely cold, from the Arctic")],
            "What is a {k} air mass like?", "Which air mass is {v}?")],
          ["Land heats faster than water.", "A sea breeze blows from the sea during the day.", "Cold fronts often bring strong storms.", "Low pressure is linked to clouds and storms.",
           "El Niño warms the eastern Pacific.", "La Niña often brings drier winters to Texas.", "Condensation releases latent heat.", "Maritime tropical air comes from the Gulf of Mexico."],
          [("Water heats faster than land.", "Land heats faster."), ("A sea breeze blows from land to sea in the afternoon.", "It blows from sea to land."), ("High pressure brings storms.", "High pressure brings clear skies."),
           ("El Niño cools the eastern Pacific.", "El Niño warms it; La Niña cools it."), ("El Niño is a single hurricane.", "El Niño is a pattern of ocean and air changes."),
           ("Evaporation releases latent heat.", "Condensation releases it; evaporation stores it."), ("Continental polar air is warm and humid.", "It is cold and dry.")],
          "weather and ENSO", "earths-systems"),

        H("Earth and Human Activities", "ESS.12B, ESS.12C", "extreme-weather-and-its-impacts", "Extreme Weather and Its Impacts", "Extreme Weather",
          "Analyze the impact on humans of extreme weather events such as floods, hurricanes, tornadoes and thunderstorms, and analyze natural and anthropogenic factors that affect the severity and frequency of extreme weather events and the hazards they pose.",
          "hurricanes, tornadoes, floods, thunderstorms, warnings, preparedness and factors that make hazards worse",
          "A watch means possible; a warning means happening.",
          "Paving, building in floodplains and warmer oceans can raise the danger. Forecasts, warnings and planning reduce harm.",
          "<ul><li><b>Hurricanes</b> form over warm ocean water (above about 26 °C) and bring wind, heavy rain and <b>storm surge</b>, often the deadliest hazard. Hurricane Harvey (2017) flooded Houston with over 1.5 m of rain in places.</li>"
          "<li><b>Tornadoes</b> form from strong thunderstorms (supercells) and are rated on the Enhanced Fujita (EF) scale.</li><li><b>Floods</b>: flash floods are fast and dangerous. Texas Hill Country is called Flash Flood Alley. Turn around, don't drown.</li>"
          "<li><b>Thunderstorms</b> bring lightning, hail and damaging winds.</li></ul>"
          "<p>Factors: warmer oceans and air can feed heavier rain; paved surfaces increase runoff; building in floodplains and on coasts raises risk; wetlands and barrier islands lower it. A <b>watch</b> means conditions are right; a <b>warning</b> means the event is happening or about to.</p>",
          [("A tornado warning is issued for your county. What should you do?", ["A warning means a tornado is occurring or imminent."], "go to an interior room on the lowest floor now"),
           ("Why does a city with more pavement flood more easily?", ["Pavement does not soak up rain."], "more water runs off instead of soaking in")],
          ["Mixing up a watch and a warning.", "Driving through flooded roads. Just 30 cm of moving water can float a car.", "Thinking wind is always the deadliest part of a hurricane. Storm surge and flooding often are."],
          [("What is storm surge?", "A rise in sea level pushed ashore by a hurricane's winds, which can flood coastal areas quickly."),
           ("How do wetlands reduce flood damage?", "Wetlands soak up and slowly release water, and coastal marshes weaken storm surge.")],
          [("Hazards", [("storm surge", "seawater pushed onto land by a hurricane"), ("flash flood", "a rapid rise of water, often within hours of heavy rain"), ("tornado", "a rotating column of air touching the ground"),
                        ("lightning", "an electrical discharge from a thunderstorm"), ("hail", "balls of ice from strong thunderstorms"), ("drought", "a long period of below-normal rainfall"),
                        ("heat wave", "a period of unusually hot weather"), ("derecho", "a long line of damaging straight-line winds")],
            "What is a {k}?", "Which hazard is this: {v}?"),
           ("Scales and alerts", [("Saffir-Simpson scale", "rates hurricanes by wind speed from 1 to 5"), ("Enhanced Fujita scale", "rates tornadoes by damage from EF0 to EF5"),
                                  ("tornado watch", "conditions are right for tornadoes"), ("tornado warning", "a tornado is happening or about to happen"),
                                  ("hurricane watch", "hurricane conditions are possible within about 48 hours"), ("hurricane warning", "hurricane conditions are expected within about 36 hours"),
                                  ("flash flood warning", "flash flooding is happening or about to happen"), ("National Weather Service", "the U.S. agency that issues weather warnings")],
            "What is a {k}?", "Which scale or alert is this: {v}?"),
           ("Raises or lowers the risk?", {"a factor that raises flood risk": ["paving over fields", "building in a floodplain", "filling in wetlands", "heavy rain on dry, hard soil", "clogged storm drains", "warmer air holding more moisture"],
                                            "a factor that lowers flood risk": ["protecting wetlands", "building detention ponds", "keeping drains clear", "planting vegetation on slopes", "raising homes above flood level", "using flood warnings"]},
            "Which of these is {g}?", "Which of these is NOT {g}?")],
          ["A warning means the event is happening or about to happen.", "Storm surge can be the deadliest part of a hurricane.", "Hurricanes form over warm ocean water.", "Pavement increases runoff.",
           "Wetlands can reduce flood damage.", "Tornadoes are rated on the Enhanced Fujita scale.", "Flash floods can rise within hours.", "Driving into flooded roads is dangerous."],
          [("A watch means a tornado has been seen.", "A warning means that; a watch means conditions are right."), ("Hurricanes form over cold ocean water.", "They form over warm water."),
           ("Pavement helps rain soak into the ground.", "Pavement increases runoff."), ("It is safe to drive through moving floodwater.", "Even shallow moving water can sweep away a car."),
           ("Filling in wetlands lowers flood risk.", "It raises flood risk."), ("The Saffir-Simpson scale rates tornadoes.", "It rates hurricanes."),
           ("Hurricane wind is always the only danger.", "Storm surge and flooding are often deadlier.")],
          "extreme weather", "earths-systems"),
    ]
