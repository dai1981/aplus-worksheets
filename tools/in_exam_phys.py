# -*- coding: utf-8 -*-
"""
Extra JEE Main / NEET physics makers (fn(R, lv) -> item) for in_exam: numbers chosen widely so that every unit can give
1000 different questions. Wrong answers come from real mistakes (forgetting a square, the factor ½, a cos/sin swap,
using diameter for radius, km for m ...). g = 10 m/s² is stated in the question when it is used.
M[name] = [(weight, maker)] for in_exam_units.
"""
import math
from uk_alsci import nf, nq, tq
from sci_common import item

G = 6.67e-11


def N(q, v, ws, unit, e, sf=3):
    u = (" " + unit) if unit and unit[0] not in "°%" else unit
    ws = [w for w in ws if w is not None and w == w and abs(w) < 1e40 and w != 0 or w == 0]
    return nq(q, v, ws, u, e, sf)


def n(x):
    return nf(x)


ANG = [(30, 0.5, math.sqrt(3) / 2), (37, 0.8, 0.6), (45, math.sqrt(0.5), math.sqrt(0.5)), (53, 0.6, 0.8), (60, math.sqrt(3) / 2, 0.5)]


# ------------------------------------------------------------------ work, energy and power
def en_work(R, lv):
    F, d = R.randint(2, 60) * 5, R.randint(2, 40)
    th, c, s = R.choice(ANG)
    W = F * d * c
    return N("A force of %d N pulls a box %d m along the floor. The force acts at %d° to the floor. How much work does it do?%s" % (F, d, th, " (cos 37° = 0.8, cos 53° = 0.6)" if th in (37, 53) else ""),
             W, [F * d, F * d * s, F * d * c / 2], "J", "W = Fd cos θ = %d × %d × cos %d° = <b>%s J</b>." % (F, d, th, n(W)))


def en_ke(R, lv):
    k = R.choice(["ke", "v", "p", "double"])
    m, v = R.choice([0.2, 0.5, 1, 2, 4, 5, 8, 10, 20, 50, 100, 500, 800, 1000, 1200, 1500]), R.randint(2, 40)
    if k == "ke":
        E = 0.5 * m * v * v
        return N("What is the kinetic energy of a %s kg body moving at %d m/s?" % (n(m), v), E, [m * v * v, 0.5 * m * v, m * v], "J", "K = ½mv² = ½ × %s × %d² = <b>%s J</b>." % (n(m), v, n(E)))
    if k == "v":
        E = 0.5 * m * v * v
        return N("A %s kg body has %s J of kinetic energy. What is its speed?" % (n(m), n(E)), v, [v * v, math.sqrt(E / m), 2 * E / m], "m/s", "v = √(2K/m) = √(2 × %s ÷ %s) = <b>%d m/s</b>." % (n(E), n(m), v))
    if k == "p":
        p = m * v
        E = p * p / (2 * m)
        return N("A body of mass %s kg has momentum %s kg m/s. What is its kinetic energy?" % (n(m), n(p)), E, [p * p / m, p / (2 * m), p * p * m / 2], "J", "K = p²/2m = %s² ÷ (2 × %s) = <b>%s J</b>." % (n(p), n(m), n(E)))
    f = R.choice([2, 3, 4])
    return N("By what factor does the kinetic energy of a car change when its speed becomes %d times as large?" % f, f * f, [f, 2 * f, f ** 3], "",
             "K ∝ v², so it changes by %d² = <b>%d</b>." % (f, f * f))


def en_wet(R, lv):
    k = R.choice(["v", "F", "stop"])
    m, F, d = R.choice([1, 2, 4, 5, 10, 20, 25, 50]), R.randint(2, 40) * 5, R.randint(2, 30)
    if k == "v":
        v = math.sqrt(2 * F * d / m)
        return N("A net force of %d N acts on a %d kg body at rest over a distance of %d m. What is its final speed?" % (F, m, d), v, [2 * F * d / m, math.sqrt(F * d / m), F * d / m], "m/s",
                 "Work done = gain in KE: Fd = ½mv², v = √(2Fd/m) = <b>%s m/s</b>." % n(v))
    u = R.randint(4, 30)
    if k == "F":
        Fb = m * u * u / (2 * d)
        return N("A %d kg trolley moving at %d m/s is stopped by a steady force over %d m. What is the force?" % (m, u, d), Fb, [m * u * u / d, m * u / d, m * u / (2 * d)], "N",
                 "½mu² = Fd, so F = mu²/2d = <b>%s N</b>." % n(Fb))
    mu = R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
    s = u * u / (2 * mu * 10)
    return N("A block slides on a rough floor with initial speed %d m/s. The coefficient of kinetic friction is %s. How far does it slide before stopping? (g = 10 m/s²)" % (u, n(mu)), s,
             [u * u / (mu * 10), u / (2 * mu * 10), u * u * mu / 20], "m", "μmg s = ½mu², so s = u²/(2μg) = %d² ÷ (2 × %s × 10) = <b>%s m</b>." % (u, n(mu), n(s)))


def en_power(R, lv):
    k = R.choice(["lift", "Fv", "eff", "pump"])
    if k == "lift":
        m, h, t = R.randint(2, 60) * 5, R.randint(2, 30), R.randint(2, 40)
        P = m * 10 * h / t
        return N("A motor lifts a %d kg load through %d m in %d s. What is its useful power? (g = 10 m/s²)" % (m, h, t), P, [m * h / t, m * 10 * h * t, m * 10 * h], "W",
                 "P = mgh/t = %d × 10 × %d ÷ %d = <b>%s W</b>." % (m, h, t, n(P)))
    if k == "Fv":
        F, v = R.randint(2, 80) * 50, R.randint(5, 40)
        return N("A car's engine pushes with a force of %d N while the car moves steadily at %d m/s. What power does the engine give?" % (F, v), F * v, [F / v, F * v / 2, F * v * v], "W",
                 "P = Fv = %d × %d = <b>%s W</b>." % (F, v, n(F * v)))
    if k == "eff":
        Pin, eff = R.randint(5, 80) * 100, R.choice([20, 25, 40, 50, 60, 75, 80, 90])
        t = R.randint(2, 20)
        out = Pin * eff / 100 * t
        return N("A machine takes in %d W and is %d%% efficient. How much useful work does it do in %d s?" % (Pin, eff, t), out, [Pin * t, Pin * eff * t, Pin * (100 - eff) / 100 * t], "J",
                 "Useful power = %d%% of %d W; work = %s W × %d s = <b>%s J</b>." % (eff, Pin, n(Pin * eff / 100), t, n(out)))
    V, h, t = R.randint(2, 40) * 100, R.randint(5, 40), R.randint(1, 20) * 60
    P = V * 10 * h / t
    return N("A pump raises %d L of water through %d m in %d minutes. What is its power? (1 L of water has mass 1 kg; g = 10 m/s²)" % (V, h, t // 60), P, [V * 10 * h / (t // 60), V * h / t, V * 10 * h], "W",
             "P = mgh/t = %d × 10 × %d ÷ %d s = <b>%s W</b>." % (V, h, t, n(P)))


def en_spring(R, lv):
    k = R.choice(["pe", "x", "v"])
    kk, x = R.randint(2, 80) * 25, R.randint(1, 30)
    E = 0.5 * kk * (x / 100) ** 2
    if k == "pe":
        return N("A spring of spring constant %d N/m is stretched by %d cm. How much energy does it store?" % (kk, x), E, [kk * (x / 100) ** 2, 0.5 * kk * x / 100, 0.5 * kk * x * x], "J",
                 "U = ½kx² = ½ × %d × (%s)² = <b>%s J</b>." % (kk, n(x / 100), n(E)))
    if k == "x":
        return N("A spring of spring constant %d N/m stores %s J. By how many centimetres is it stretched?" % (kk, n(E)), x, [x * x, 100 * E / kk, x / math.sqrt(2)], "cm",
                 "x = √(2U/k) = %s m = <b>%d cm</b>." % (n(x / 100), x))
    m = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2])
    v = math.sqrt(kk / m) * x / 100
    return N("A %s kg block on a smooth floor is pushed against a spring (k = %d N/m), compressing it %d cm, and let go. What is its speed when it leaves the spring?" % (n(m), kk, x), v,
             [kk * (x / 100) ** 2 / m, math.sqrt(kk / m), v * math.sqrt(2)], "m/s", "½kx² = ½mv², so v = x√(k/m) = <b>%s m/s</b>." % n(v))


def en_circle(R, lv):
    r = R.choice([0.2, 0.4, 0.5, 0.8, 1, 1.2, 1.5, 1.6, 2, 2.5, 3, 3.6, 4, 5, 6.4, 8, 10])
    k = R.choice(["bottom", "top", "tension"])
    if k == "bottom":
        v = math.sqrt(5 * 10 * r)
        return N("A stone on a string moves in a vertical circle of radius %s m. What is the least speed at the lowest point for it to complete the circle? (g = 10 m/s²)" % n(r), v,
                 [math.sqrt(10 * r), math.sqrt(2 * 10 * r), math.sqrt(3 * 10 * r)], "m/s", "v<sub>bottom</sub> = √(5gr) = √(5 × 10 × %s) = <b>%s m/s</b>." % (n(r), n(v)))
    if k == "top":
        v = math.sqrt(10 * r)
        return N("A bucket of water is swung in a vertical circle of radius %s m. What is the least speed at the top for the water to stay in? (g = 10 m/s²)" % n(r), v,
                 [math.sqrt(5 * 10 * r), math.sqrt(2 * 10 * r), 10 * r], "m/s", "At the top mg = mv²/r, so v = √(gr) = <b>%s m/s</b>." % n(v))
    m = R.choice([0.1, 0.2, 0.5, 1, 2])
    v = R.randint(int(math.sqrt(5 * 10 * r)) + 1, int(math.sqrt(5 * 10 * r)) + 8)
    T = m * v * v / r + m * 10
    return N("A %s kg ball on a string of length %s m moves in a vertical circle. At the lowest point its speed is %d m/s. What is the tension there? (g = 10 m/s²)" % (n(m), n(r), v), T,
             [m * v * v / r, m * v * v / r - m * 10, m * v * v / r + 2 * m * 10], "N", "T − mg = mv²/r, so T = %s + %s = <b>%s N</b>." % (n(m * v * v / r), n(m * 10), n(T)))


def en_coll(R, lv):
    m1, m2 = R.randint(1, 12), R.randint(1, 12)
    u = R.randint(2, 20)
    k = R.choice(["inel", "loss", "el1", "el2"])
    if k == "inel":
        v = m1 * u / (m1 + m2)
        return N("A %d kg trolley moving at %d m/s hits a %d kg trolley at rest and they stick together. What is their common speed?" % (m1, u, m2), v, [u, m2 * u / (m1 + m2), m1 * u / m2], "m/s",
                 "Momentum: %d × %d = %d v, so v = <b>%s m/s</b>." % (m1, u, m1 + m2, n(v)))
    if k == "loss":
        v = m1 * u / (m1 + m2)
        loss = 0.5 * m1 * u * u - 0.5 * (m1 + m2) * v * v
        return N("A %d kg body moving at %d m/s collides with a %d kg body at rest and they move off together. How much kinetic energy is lost?" % (m1, u, m2), loss,
                 [0.5 * m1 * u * u, 0.5 * (m1 + m2) * v * v, m1 * u * u - (m1 + m2) * v * v / 2], "J", "Before ½m₁u² = %s J, after ½(m₁ + m₂)v² = %s J; lost <b>%s J</b>." % (n(0.5 * m1 * u * u), n(0.5 * (m1 + m2) * v * v), n(loss)))
    if m1 == m2:
        m2 += 1
    v1, v2 = (m1 - m2) * u / (m1 + m2), 2 * m1 * u / (m1 + m2)
    if k == "el1":
        return N("A %d kg ball moving at %d m/s makes a head-on elastic collision with a %d kg ball at rest. What is the velocity of the first ball after the collision (positive = original direction)?" % (m1, u, m2), v1,
                 [-v1, v2, 0 if v1 else u], "m/s", "v₁ = (m₁ − m₂)u/(m₁ + m₂) = <b>%s m/s</b>." % n(v1))
    return N("A %d kg ball moving at %d m/s makes a head-on elastic collision with a %d kg ball at rest. What is the speed of the second ball afterwards?" % (m1, u, m2), v2,
             [m1 * u / (m1 + m2), u, abs(v1)], "m/s", "v₂ = 2m₁u/(m₁ + m₂) = <b>%s m/s</b>." % n(v2))


# ------------------------------------------------------------------ rotation
BODIES = [("a thin ring about its central axis", 1, "MR²"), ("a uniform disc about its central axis", 0.5, "½MR²"), ("a solid sphere about a diameter", 0.4, "⅖MR²"),
          ("a thin spherical shell about a diameter", 2 / 3, "⅔MR²"), ("a solid cylinder about its axis", 0.5, "½MR²"), ("a thin ring about a diameter", 0.5, "½MR²"),
          ("a uniform disc about a diameter", 0.25, "¼MR²")]


def ro_mi(R, lv):
    M, r = R.choice([0.5, 1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.5, 2])
    k = R.choice(["body", "rod", "rodend", "par"])
    if k == "body":
        b, f, fm = R.choice(BODIES)
        I = f * M * r * r
        ws = [M * r * r, 0.5 * M * r * r, 0.4 * M * r * r, 0.25 * M * r * r, 2 / 3 * M * r * r]
        return N("What is the moment of inertia of %s, of mass %s kg and radius %s m?" % (b, n(M), n(r)), I, [w for w in ws if abs(w - I) > 1e-9][:3], "kg m²",
                 "I = %s = <b>%s kg m²</b>." % (fm, n(I)))
    L = R.choice([0.3, 0.5, 0.6, 1, 1.2, 1.5, 2, 3])
    if k == "rod":
        I = M * L * L / 12
        return N("What is the moment of inertia of a uniform rod of mass %s kg and length %s m about an axis through its centre, perpendicular to the rod?" % (n(M), n(L)), I,
                 [M * L * L / 3, M * L * L, M * L * L / 2], "kg m²", "I = ML²/12 = <b>%s kg m²</b>." % n(I))
    if k == "rodend":
        I = M * L * L / 3
        return N("What is the moment of inertia of a uniform rod of mass %s kg and length %s m about an axis through one end, perpendicular to the rod?" % (n(M), n(L)), I,
                 [M * L * L / 12, M * L * L, M * L * L / 2], "kg m²", "I = ML²/3 = <b>%s kg m²</b>." % n(I))
    I = 1.5 * M * r * r
    return N("Using the parallel axis theorem, what is the moment of inertia of a uniform disc (mass %s kg, radius %s m) about an axis through a point on its rim, parallel to its central axis?" % (n(M), n(r)), I,
             [0.5 * M * r * r, M * r * r, 2 * M * r * r], "kg m²", "I = ½MR² + MR² = 3MR²/2 = <b>%s kg m²</b>." % n(I))


def ro_torque(R, lv):
    k = R.choice(["tau", "alpha", "kin", "cons"])
    if k == "tau":
        F, r = R.randint(2, 50) * 2, R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.5, 2])
        th, s, c = R.choice([(30, 0.5, 0), (90, 1, 0), (53, 0.8, 0), (37, 0.6, 0), (60, math.sqrt(3) / 2, 0)])
        t = F * r * s
        return N("A force of %d N acts at %s m from an axis, at %d° to the line joining the axis to the point. What is the torque?%s" % (F, n(r), th, " (sin 37° = 0.6, sin 53° = 0.8)" if th in (37, 53) else ""),
                 t, [F * r, F / r, F * r * math.sqrt(1 - s * s) if th != 90 else F * r / 2], "N m", "τ = rF sin θ = %s × %d × sin %d° = <b>%s N m</b>." % (n(r), F, th, n(t)))
    if k == "alpha":
        I, t = R.choice([0.1, 0.2, 0.5, 1, 2, 4, 5]), R.randint(1, 40)
        a = t / I
        return N("A torque of %d N m acts on a wheel of moment of inertia %s kg m². What is its angular acceleration?" % (t, n(I)), a, [t * I, I / t, t / I / 2], "rad/s²", "α = τ/I = <b>%s rad/s²</b>." % n(a))
    if k == "kin":
        w0, al, t = R.randint(0, 20), R.randint(1, 10), R.randint(2, 12)
        th = w0 * t + 0.5 * al * t * t
        return N("A wheel starts at %d rad/s and speeds up at %d rad/s². Through what angle does it turn in %d s?" % (w0, al, t), th, [w0 * t + al * t * t, w0 * t, 0.5 * al * t * t if w0 else al * t], "rad",
                 "θ = ω₀t + ½αt² = <b>%s rad</b>." % n(th))
    I1, w1, f = R.choice([1, 2, 3, 4, 5, 6]), R.randint(2, 20), R.choice([2, 3, 4, 0.5, 1.5, 2.5])
    I2 = I1 * f
    w2 = I1 * w1 / I2
    return N("A skater spins at %d rad/s with moment of inertia %s kg m². She changes her arms so that her moment of inertia becomes %s kg m². What is her new angular speed?" % (w1, n(I1), n(I2)),
             w2, [w1 * f, w1, w1 / f / f], "rad/s", "Angular momentum is conserved: I₁ω₁ = I₂ω₂, ω₂ = %s × %d ÷ %s = <b>%s rad/s</b>." % (n(I1), w1, n(I2), n(w2)))


def ro_roll(R, lv):
    b, k2, nm = R.choice([("a solid sphere", 0.4, "2/5"), ("a solid cylinder", 0.5, "1/2"), ("a ring", 1, "1"), ("a hollow sphere", 2 / 3, "2/3"), ("a disc", 0.5, "1/2")])
    k = R.choice(["v", "frac"])
    if k == "v":
        h = R.choice([0.2, 0.45, 0.5, 0.8, 1, 1.25, 1.8, 2, 2.45, 3.2, 5])
        v = math.sqrt(2 * 10 * h / (1 + k2))
        return N("%s rolls without slipping from rest down a slope of vertical height %s m. What is its speed at the bottom? (g = 10 m/s²)" % (b[0].upper() + b[1:], n(h)), v,
                 [math.sqrt(2 * 10 * h), math.sqrt(10 * h), math.sqrt(2 * 10 * h / (2 + k2))], "m/s", "mgh = ½mv²(1 + k²/R²) with k²/R² = %s, so v = <b>%s m/s</b>." % (nm, n(v)))
    m, v = R.randint(1, 20), R.randint(1, 15)
    KE = 0.5 * m * v * v * (1 + k2)
    return N("%s of mass %d kg rolls without slipping at %d m/s. What is its total kinetic energy?" % (b[0].upper() + b[1:], m, v), KE, [0.5 * m * v * v, 0.5 * m * v * v * k2, m * v * v * (1 + k2)], "J",
             "K = ½mv²(1 + k²/R²) = ½ × %d × %d² × (1 + %s) = <b>%s J</b>." % (m, v, nm, n(KE)))


def ro_com(R, lv):
    m1, m2 = R.randint(1, 15), R.randint(1, 15)
    d = R.randint(2, 30) * 10
    x = m2 * d / (m1 + m2)
    return N("Two particles of mass %d kg and %d kg are %d cm apart. How far is their centre of mass from the %d kg particle?" % (m1, m2, d, m1), x, [m1 * d / (m1 + m2), d / 2, m2 * d / m1 if m1 != m2 else d / 3], "cm",
             "x = m₂d/(m₁ + m₂) = %d × %d ÷ %d = <b>%s cm</b>." % (m2, d, m1 + m2, n(x)))


# ------------------------------------------------------------------ gravitation
def gr_force(R, lv):
    m1, m2 = R.choice([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]), R.choice([1, 2, 3, 5, 10, 20, 40, 60, 80, 100])
    r = R.choice([0.1, 0.2, 0.5, 1, 2, 3, 4, 5, 10])
    if R.random() < 0.5:
        return gr_pe(R, m1, m2)
    F = G * m1 * m2 / r ** 2
    return N("What is the gravitational force between masses of %d kg and %d kg placed %s m apart? (G = 6.67 × 10<sup>−11</sup> N m² kg<sup>−2</sup>)" % (m1, m2, n(r)), F,
             [G * m1 * m2 / r, G * m1 * m2 * r ** 2, G * (m1 + m2) / r ** 2], "N", "F = Gm₁m₂/r² = <b>%s N</b>." % n(F))


def gr_pe(R, M, m):
    """potential energy of two masses or the work to separate them"""
    r1 = R.randint(1, 20) / 10
    r2 = r1 * R.choice([2, 3, 4, 5])
    W = G * M * m * (1 / r1 - 1 / r2)
    return N("Masses of %d kg and %d kg are %s m apart. How much work is needed to pull them apart to %s m? (G = 6.67 × 10<sup>−11</sup> N m² kg<sup>−2</sup>)" % (M, m, n(r1), n(r2)), W,
             [G * M * m * (1 / r1 + 1 / r2), G * M * m / r2, G * M * m * (1 / r1 ** 2 - 1 / r2 ** 2)], "J", "W = GMm(1/r₁ − 1/r₂) = <b>%s J</b>." % n(W))


def gr_ratio(R, lv):
    k = R.choice(["r", "both", "planet"])
    if k == "r":
        f = R.choice([2, 3, 4, 5, 0.5, 1.5, 2.5])
        return N("By what factor does the gravitational force between two bodies change when the distance between them becomes %s times as large?" % n(f), 1 / f ** 2, [1 / f, f * f, f], "",
                 "F ∝ 1/r², so it becomes 1/%s² = <b>%s</b> times." % (n(f), n(1 / f ** 2)))
    if k == "both":
        a, b, f = R.choice([2, 3, 4]), R.choice([2, 3, 5]), R.choice([2, 3, 4])
        v = a * b / f ** 2
        return N("The masses of two bodies are made %d and %d times as large and the distance between them %d times as large. By what factor does the force change?" % (a, b, f), v, [a * b / f, a * b * f * f, (a + b) / f ** 2], "",
                 "F ∝ m₁m₂/r²: %d × %d ÷ %d² = <b>%s</b>." % (a, b, f, n(v)))
    mm, rr = R.randint(1, 60) / 4, R.choice([0.25, 0.5, 0.75, 1.5, 2, 2.5, 3, 4, 5])
    g = 9.8 * mm / rr ** 2
    return N("A planet has %s times the mass and %s times the radius of the Earth. What is g on its surface? (g = 9.8 m/s² on the Earth)" % (n(mm), n(rr)), g, [9.8 * mm / rr, 9.8 * mm * rr ** 2, 9.8 * rr / mm], "m/s²",
             "g = GM/R² ∝ M/R²: 9.8 × %s ÷ %s² = <b>%s m/s²</b>." % (n(mm), n(rr), n(g)))


def gr_height(R, lv):
    h = R.randint(1, 260) * 40
    k = R.choice(["h", "d"])
    if k == "h":
        g = 9.8 / (1 + h / 6400) ** 2
        return N("What is g at a height of %s km above the Earth's surface? (R = 6,400 km, g = 9.8 m/s² at the surface)" % n(h), g, [9.8 / (1 + h / 6400), 9.8 * (1 - 2 * h / 6400) if h < 3200 else 9.8 / (1 + h / 6400) ** 3, 9.8 * (1 - h / 6400) if h < 6400 else 9.8 / 2],
                 "m/s²", "g<sub>h</sub> = g/(1 + h/R)² = 9.8 ÷ (%s)² = <b>%s m/s²</b>." % (n(1 + h / 6400), n(g)))
    if h >= 6400:
        h = h % 6000 + 40
    g = 9.8 * (1 - h / 6400)
    return N("What is g at a depth of %s km below the Earth's surface? (R = 6,400 km, g = 9.8 m/s² at the surface)" % n(h), g, [9.8 / (1 + h / 6400) ** 2, 9.8 * (1 - 2 * h / 6400), 9.8 * h / 6400], "m/s²",
             "g<sub>d</sub> = g(1 − d/R) = 9.8 × %s = <b>%s m/s²</b>." % (n(1 - h / 6400), n(g)))


def gr_orbit(R, lv):
    k = R.choice(["v", "T", "kep", "esc", "energy"])
    if k == "v":
        h = R.randint(0, 200) * 100
        v = 6.4e6 * math.sqrt(9.8 / (6.4e6 + h * 1000)) / 1000
        return N("What is the orbital speed of a satellite %s km above the Earth's surface? (R = 6,400 km, g = 9.8 m/s²)" % n(h), v, [math.sqrt(2) * v, v * v, math.sqrt(9.8 * (6.4e6 + h * 1000)) / 1000 if h else 11.2], "km/s",
                 "v = √(GM/r) = R√(g/(R + h)) = <b>%s km/s</b>." % n(v))
    if k == "T":
        f = R.choice([4, 9, 16, 0.25, 2, 3, 1.21, 1.44, 6.25, 0.64])
        T1 = R.randint(1, 120)
        T2 = T1 * f ** 1.5
        return N("A satellite has a period of %d hours. Another satellite orbits at %s times its orbital radius. What is its period?" % (T1, n(f)), T2, [T1 * f, T1 * f * f, T1 * math.sqrt(f)], "hours",
                 "T² ∝ r³, so T = %d × %s<sup>3/2</sup> = <b>%s hours</b>." % (T1, n(f), n(T2)))
    if k == "kep":
        f = R.randint(2, 120) / 4
        return N("A planet orbits the Sun at %s times the Earth's mean distance. What is its period in Earth years?" % n(f), f ** 1.5, [f, f * f, math.sqrt(f)], "years",
                 "T² ∝ r³: T = %s<sup>3/2</sup> = <b>%s years</b>." % (n(f), n(f ** 1.5)))
    if k == "esc":
        mm, rr = R.randint(1, 80) / 4, R.choice([0.25, 0.5, 1.5, 2, 3, 4, 5, 6, 9])
        v = 11.2 * math.sqrt(mm / rr)
        return N("A planet has %s times the mass and %s times the radius of the Earth. What is its escape speed? (11.2 km/s on the Earth)" % (n(mm), n(rr)), v, [11.2 * mm / rr, 11.2 * math.sqrt(mm * rr), 11.2 * math.sqrt(rr / mm)], "km/s",
                 "v<sub>e</sub> = √(2GM/R) ∝ √(M/R): 11.2 × √(%s ÷ %s) = <b>%s km/s</b>." % (n(mm), n(rr), n(v)))
    m, h = R.randint(1, 60) * 50, R.randint(0, 64) * 100
    r = 6.4e6 + h * 1000
    E = -9.8 * 6.4e6 ** 2 * m / (2 * r)
    return N("What is the total energy of a %d kg satellite in a circular orbit %s km above the Earth? (R = 6,400 km, g = 9.8 m/s²)" % (m, n(h)), E, [-2 * E, E * 2, -E], "J",
             "E = −GMm/2r = −gR²m/2r = <b>%s J</b>." % n(E))


# ------------------------------------------------------------------ thermodynamics
def th_first(R, lv):
    Q, W = R.randint(1, 80) * 25, R.randint(1, 60) * 25
    k = R.choice(["U", "Q", "sign"])
    if k == "U":
        return N("A gas takes in %d J of heat and does %d J of work on its surroundings. What is the change in its internal energy?" % (Q, W), Q - W, [Q + W, W - Q, Q], "J",
                 "ΔU = Q − W = %d − %d = <b>%s J</b>." % (Q, W, n(Q - W)))
    if k == "Q":
        return N("The internal energy of a gas rises by %d J while %d J of work is done on it. How much heat does it take in?" % (Q, W), Q - W, [Q + W, W - Q, Q], "J",
                 "Work on the gas: W = −%d J. Q = ΔU + W = %d − %d = <b>%s J</b>." % (W, Q, W, n(Q - W)))
    return N("A gas is compressed: %d J of work is done on it and it gives out %d J of heat. What is the change in its internal energy?" % (Q, W), Q - W, [Q + W, -Q - W, W - Q], "J",
             "ΔU = Q − W = (−%d) − (−%d) = <b>%s J</b>." % (W, Q, n(Q - W)))


def th_proc(R, lv):
    k = R.choice(["iso", "isob", "adia", "cycle"])
    nm, T = R.randint(1, 5), R.choice([250, 273, 300, 320, 350, 400, 450, 500, 600])
    if k == "iso":
        r = R.choice([2, 3, 4, 5, 10, 0.5])
        W = nm * 8.31 * T * math.log(r)
        return N("%d mol of an ideal gas expands isothermally at %d K to %s times its volume. How much work does it do? (R = 8.31 J mol<sup>−1</sup> K<sup>−1</sup>)" % (nm, T, n(r)), W,
                 [nm * 8.31 * T * r, nm * 8.31 * T * math.log10(r), nm * 8.31 * T * (r - 1)], "J", "W = nRT ln(V₂/V₁) = %d × 8.31 × %d × ln %s = <b>%s J</b>." % (nm, T, n(r), n(W)))
    if k == "isob":
        P, V1, V2 = R.randint(1, 30) * 10, R.randint(1, 20), R.randint(21, 60)
        W = P * 1000 * (V2 - V1) / 1000
        return N("A gas at a constant pressure of %d kPa expands from %d L to %d L. How much work does it do?" % (P, V1, V2), W, [P * (V2 - V1), W * 1000, P * 1000 * V2 / 1000], "J",
                 "W = PΔV = %d × 10³ Pa × %d × 10<sup>−3</sup> m³ = <b>%s J</b>." % (P, V2 - V1, n(W)))
    if k == "adia":
        g, gn = R.choice([(5 / 3, "5/3 (monatomic)"), (1.4, "7/5 (diatomic)")])
        f = R.choice([2, 4, 8, 0.5, 0.25, 3, 1.5])
        T2 = T * (1 / f) ** (g - 1)
        return N("An ideal gas (γ = %s) at %d K expands adiabatically to %s times its volume. What is its final temperature?" % (gn, T, n(f)), T2, [T / f, T * f ** (g - 1), T * (1 / f) ** g], "K",
                 "TV<sup>γ−1</sup> is constant: T₂ = %d × (1/%s)<sup>%s</sup> = <b>%s K</b>." % (T, n(f), n(g - 1), n(T2)))
    Q1 = R.randint(4, 80) * 50
    eff = R.choice([10, 20, 25, 30, 40, 50, 60])
    return N("A heat engine takes in %d J from the hot reservoir in each cycle and is %d%% efficient. How much heat does it give to the cold reservoir per cycle?" % (Q1, eff), Q1 * (100 - eff) / 100,
             [Q1 * eff / 100, Q1, Q1 * (100 + eff) / 100], "J", "Work = %d%% of %d = %s J; Q₂ = Q₁ − W = <b>%s J</b>." % (eff, Q1, n(Q1 * eff / 100), n(Q1 * (100 - eff) / 100)))


def th_carnot(R, lv):
    Th = R.choice([400, 450, 500, 600, 727, 800, 900, 1000, 1200, 1500])
    Tc = R.choice([t for t in (200, 250, 273, 300, 350, 400) if t < Th - 50])
    k = R.choice(["eff", "cop", "C"])
    if k == "eff":
        e = 100 * (1 - Tc / Th)
        return N("A Carnot engine works between %d K and %d K. What is its efficiency?" % (Th, Tc), e, [100 * Tc / Th, 100 * (Th - Tc) / Tc, 100 * (1 - (Tc - 273) / (Th - 273)) if Tc > 273 else 50], "%",
                 "η = 1 − T₂/T₁ = 1 − %d/%d = <b>%s%%</b>." % (Tc, Th, n(e)))
    if k == "cop":
        c = Tc / (Th - Tc)
        return N("A Carnot refrigerator keeps its inside at %d K in a room at %d K. What is its coefficient of performance?" % (Tc, Th), c, [Th / (Th - Tc), (Th - Tc) / Tc, (Th - Tc) / Th], "",
                 "β = T₂/(T₁ − T₂) = %d/%d = <b>%s</b>." % (Tc, Th - Tc, n(c)))
    tc = Tc - 273
    th = Th - 273
    e = 100 * (1 - Tc / Th)
    return N("A Carnot engine works between %d °C and %d °C. What is its efficiency?" % (th, tc), e, [100 * (1 - tc / th) if tc > 0 else 100, 100 * Tc / Th, 100 * (th - tc) / Tc], "%",
             "Use kelvin: %d K and %d K. η = 1 − %d/%d = <b>%s%%</b>." % (Th, Tc, Tc, Th, n(e)))


# ------------------------------------------------------------------ kinetic theory
GASES = [("hydrogen", "H₂", 2), ("helium", "He", 4), ("nitrogen", "N₂", 28), ("oxygen", "O₂", 32), ("carbon dioxide", "CO₂", 44), ("argon", "Ar", 40), ("neon", "Ne", 20), ("methane", "CH₄", 16)]


def kt_rms(R, lv):
    nm, f, M = R.choice(GASES)
    T = R.randint(20, 300) * 5
    k = R.choice(["v", "v", "ratio", "T"])
    if k == "v":
        v = math.sqrt(3 * 8.31 * T / (M / 1000))
        return N("What is the rms speed of %s (%s, M = %d g/mol) molecules at %d K? (R = 8.31 J mol<sup>−1</sup> K<sup>−1</sup>)" % (nm, f, M, T), v,
                 [math.sqrt(3 * 8.31 * T / M), math.sqrt(8.31 * T / (M / 1000)), 3 * 8.31 * T / (M / 1000) / 1000], "m/s", "v<sub>rms</sub> = √(3RT/M) with M in kg/mol = <b>%s m/s</b>." % n(v))
    if k == "ratio":
        nm2, f2, M2 = R.choice([g for g in GASES if g[2] != M])
        return N("At the same temperature, what is the ratio of the rms speed of %s to that of %s?" % (f, f2), math.sqrt(M2 / M), [M2 / M, math.sqrt(M / M2), M / M2], "",
                 "v<sub>rms</sub> ∝ 1/√M: √(%d/%d) = <b>%s</b>." % (M2, M, n(math.sqrt(M2 / M))))
    f2 = R.choice([2, 3, 4, 9, 0.5, 0.25])
    return N("The absolute temperature of a gas is made %s times as large. By what factor does its rms speed change?" % n(f2), math.sqrt(f2), [f2, f2 * f2, 1 / f2], "",
             "v<sub>rms</sub> ∝ √T, so √%s = <b>%s</b>." % (n(f2), n(math.sqrt(f2))))


def kt_ke(R, lv):
    T = R.randint(10, 400) * 5
    k = R.choice(["mol", "molar", "gamma"])
    if k == "mol":
        E = 1.5 * 1.38e-23 * T
        return N("What is the average translational kinetic energy of a gas molecule at %d K? (k = 1.38 × 10<sup>−23</sup> J/K)" % T, E, [1.38e-23 * T, 3 * 1.38e-23 * T, 0.5 * 1.38e-23 * T], "J",
                 "E = (3/2)kT = <b>%s J</b>." % n(E))
    if k == "molar":
        nm = R.randint(1, 6)
        E = 1.5 * nm * 8.31 * T
        return N("What is the total translational kinetic energy of %d mol of an ideal gas at %d K? (R = 8.31 J mol<sup>−1</sup> K<sup>−1</sup>)" % (nm, T), E, [nm * 8.31 * T, 2.5 * nm * 8.31 * T, 1.5 * 8.31 * T], "J",
                 "E = (3/2)nRT = <b>%s J</b>." % n(E))
    a, b = R.randint(1, 5), R.randint(1, 5)
    Cv = (a * 1.5 + b * 2.5) / (a + b)
    gam = (Cv + 1) / Cv
    return N("A mixture has %d mol of a monatomic gas and %d mol of a diatomic gas. What is γ = C<sub>p</sub>/C<sub>v</sub> of the mixture?" % (a, b), gam, [(a * 5 / 3 + b * 1.4) / (a + b), 1.5, (5 / 3 + 1.4) / 2 if a != b else 1.55], "",
             "C<sub>v</sub> = (%d × 3R/2 + %d × 5R/2)/%d = %sR; γ = (C<sub>v</sub> + R)/C<sub>v</sub> = <b>%s</b>." % (a, b, a + b, n(Cv), n(gam)), sf=3)


def kt_gaslaw(R, lv):
    nm = R.randint(1, 20) / 2
    T = R.randint(54, 120) * 5
    V = R.randint(1, 50)
    P = nm * 8.31 * T / (V / 1000)
    k = R.choice(["P", "n"])
    if k == "P":
        return N("What is the pressure of %s mol of an ideal gas in %s L at %d K? (R = 8.31 J mol<sup>−1</sup> K<sup>−1</sup>)" % (n(nm), n(V), T), P, [nm * 8.31 * T / V, nm * 8.31 * (T - 273) / (V / 1000) if T > 300 else P * 2, P / nm / nm if nm != 1 else P / 2], "Pa",
                 "P = nRT/V = %s × 8.31 × %d ÷ %s m³ = <b>%s Pa</b>." % (n(nm), T, n(V / 1000), n(P)))
    return N("How many moles of an ideal gas occupy %s L at %d K and %s Pa? (R = 8.31 J mol<sup>−1</sup> K<sup>−1</sup>)" % (n(V), T, n(P)), nm, [nm * 1000, nm * T / 273, 2 * nm], "mol",
             "n = PV/RT = <b>%s mol</b>." % n(nm))


# ------------------------------------------------------------------ oscillations and waves
def wv_shm(R, lv):
    k = R.choice(["spring", "pend", "vmax", "amax", "energy"])
    if k == "spring":
        m, kk = R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 1, 2, 4, 5]), R.randint(1, 50) * 20
        T = 2 * math.pi * math.sqrt(m / kk)
        return N("A %s kg mass hangs on a spring of spring constant %d N/m. What is the period of its oscillation?" % (n(m), kk), T, [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk], "s",
                 "T = 2π√(m/k) = <b>%s s</b>." % n(T))
    if k == "pend":
        L = R.choice([0.1, 0.25, 0.4, 0.5, 0.8, 1, 1.2, 1.6, 2, 2.5, 3, 4, 5, 6.4, 10])
        T = 2 * math.pi * math.sqrt(L / 9.8)
        return N("What is the period of a simple pendulum of length %s m? (g = 9.8 m/s²)" % n(L), T, [2 * math.pi * math.sqrt(9.8 / L), math.sqrt(L / 9.8), 2 * math.pi * L / 9.8], "s",
                 "T = 2π√(L/g) = <b>%s s</b>." % n(T))
    A, f = R.randint(1, 20), R.choice([0.5, 1, 2, 2.5, 4, 5, 10])
    w = 2 * math.pi * f
    if k == "vmax":
        v = A / 100 * w
        return N("A body moves in SHM with amplitude %d cm and frequency %s Hz. What is its greatest speed?" % (A, n(f)), v, [A / 100 * f, A / 100 * w * w, A * w], "m/s", "v<sub>max</sub> = Aω = A × 2πf = <b>%s m/s</b>." % n(v))
    if k == "amax":
        a = A / 100 * w * w
        return N("A body moves in SHM with amplitude %d cm and frequency %s Hz. What is its greatest acceleration?" % (A, n(f)), a, [A / 100 * w, A / 100 * f * f, A * w * w], "m/s²", "a<sub>max</sub> = Aω² = <b>%s m/s²</b>." % n(a))
    kk = R.randint(1, 40) * 25
    E = 0.5 * kk * (A / 100) ** 2
    return N("A mass on a spring (k = %d N/m) oscillates with amplitude %d cm. What is the total energy of the oscillation?" % (kk, A), E, [kk * (A / 100) ** 2, 0.5 * kk * A / 100, 0.5 * kk * A * A], "J",
             "E = ½kA² = <b>%s J</b>." % n(E))


def wv_string(R, lv):
    k = R.choice(["v", "string", "open", "closed", "beat", "eq"])
    if k == "v":
        T, mu = R.randint(2, 50) * 10, R.choice([0.001, 0.002, 0.004, 0.005, 0.01, 0.02, 0.025, 0.05])
        v = math.sqrt(T / mu)
        return N("A string under a tension of %d N has a mass per unit length of %s kg/m. What is the speed of waves on it?" % (T, n(mu)), v, [T / mu, math.sqrt(mu / T), math.sqrt(T * mu)], "m/s",
                 "v = √(T/μ) = <b>%s m/s</b>." % n(v))
    L = R.choice([0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8, 1, 1.2, 1.5, 2])
    v = R.choice([100, 120, 150, 200, 240, 300, 330, 340, 400, 480, 600])
    h = R.randint(1, 4)
    if k == "string":
        f = h * v / (2 * L)
        return N("Waves travel at %d m/s on a string %s m long, fixed at both ends. What is the frequency of its harmonic number %d?" % (v, n(L), h), f, [h * v / L, h * v / (4 * L), v / (2 * L)], "Hz",
                 "f<sub>n</sub> = nv/2L = %d × %d ÷ %s = <b>%s Hz</b>." % (h, v, n(2 * L), n(f)))
    if k == "open":
        f = h * v / (2 * L)
        return N("Sound travels at %d m/s. What is frequency number %d of the harmonic series of an organ pipe %s m long, open at both ends?" % (v, h, n(L)), f, [h * v / (4 * L), (2 * h - 1) * v / (4 * L), h * v / L], "Hz",
                 "Open pipe: f<sub>n</sub> = nv/2L = <b>%s Hz</b>." % n(f))
    if k == "closed":
        f = (2 * h - 1) * v / (4 * L)
        return N("Sound travels at %d m/s. A pipe %s m long is closed at one end. What is the frequency of its harmonic (2n − 1) with n = %d?" % (v, n(L), h), f, [h * v / (4 * L), (2 * h - 1) * v / (2 * L), h * v / (2 * L)], "Hz",
                 "Closed pipe: f = (2n − 1)v/4L = %d × %d ÷ %s = <b>%s Hz</b>." % (2 * h - 1, v, n(4 * L), n(f)))
    if k == "beat":
        f1 = R.randint(200, 600)
        d = R.randint(2, 9)
        return N("Two tuning forks of frequency %d Hz and %d Hz sound together. How many beats are heard each second?" % (f1, f1 + d), d, [2 * d, f1 + d / 2, d / 2], "",
                 "Beat frequency = |f₁ − f₂| = <b>%d</b>." % d)
    A, kk, w = R.randint(1, 9), R.choice([0.5, 1, 2, 3, 4, 5, 10, 20]), R.choice([10, 20, 50, 100, 200, 314, 400, 500, 628, 1000])
    v = w / kk
    return N("A wave is y = %d sin(%sx − %dt), with x in metres and t in seconds. What is its speed?" % (A, n(kk), w), v, [w * kk, kk / w, A * w], "m/s", "v = ω/k = %d ÷ %s = <b>%s m/s</b>." % (w, n(kk), n(v)))


def wv_doppler(R, lv):
    f, vs = R.randint(20, 120) * 10, R.choice([10, 15, 17, 20, 25, 30, 34, 40, 50, 68])
    k = R.choice(["to", "away", "obs"])
    v = 340
    if k == "to":
        f2 = f * v / (v - vs)
        return N("A source of %d Hz moves at %d m/s towards a person at rest. What frequency does the person hear? (speed of sound 340 m/s)" % (f, vs), f2, [f * v / (v + vs), f * (v + vs) / v, f], "Hz",
                 "f′ = fv/(v − v<sub>s</sub>) = <b>%s Hz</b>." % n(f2))
    if k == "away":
        f2 = f * v / (v + vs)
        return N("A source of %d Hz moves at %d m/s away from a person at rest. What frequency does the person hear? (speed of sound 340 m/s)" % (f, vs), f2, [f * v / (v - vs), f * (v - vs) / v, f], "Hz",
                 "f′ = fv/(v + v<sub>s</sub>) = <b>%s Hz</b>." % n(f2))
    f2 = f * (v + vs) / v
    return N("A person moves at %d m/s towards a source of %d Hz at rest. What frequency does the person hear? (speed of sound 340 m/s)" % (vs, f), f2, [f * v / (v - vs), f * (v - vs) / v, f], "Hz",
             "f′ = f(v + v<sub>o</sub>)/v = <b>%s Hz</b>." % n(f2))


# ------------------------------------------------------------------ atoms and nuclei
IONS = [("hydrogen atom", 1), ("He⁺ ion", 2), ("Li²⁺ ion", 3)]


def at_bohr(R, lv):
    nm, Z = R.choice(IONS)
    k = R.choice(["E", "r", "ion", "lam", "lines"])
    if k == "E":
        nn = R.randint(1, 6)
        E = -13.6 * Z * Z / nn ** 2
        return N("What is the energy of the electron in orbit n = %d of a %s? (ground state of hydrogen: −13.6 eV)" % (nn, nm), E, [-13.6 * Z / nn ** 2, -13.6 * Z * Z / nn, -13.6 / nn ** 2 if Z > 1 else -13.6 / nn], "eV",
                 "E<sub>n</sub> = −13.6 Z²/n² = <b>%s eV</b>." % n(E))
    if k == "r":
        nn = R.randint(1, 6)
        r = 0.529 * nn * nn / Z
        return N("What is the radius of orbit n = %d of a %s? (Bohr radius 0.529 Å)" % (nn, nm), r, [0.529 * nn / Z, 0.529 * nn * nn * Z, 0.529 * nn * nn / Z / Z if Z > 1 else 0.529 * nn], "Å",
                 "r<sub>n</sub> = 0.529 n²/Z = <b>%s Å</b>." % n(r))
    if k == "ion":
        nn = R.randint(1, 4)
        E = 13.6 * Z * Z / nn ** 2
        return N("How much energy is needed to remove the electron from orbit n = %d of a %s?" % (nn, nm), E, [13.6 * Z / nn ** 2, 13.6 / nn ** 2 if Z > 1 else 13.6 / nn, 13.6 * Z * Z / nn], "eV",
                 "It must reach E = 0: 13.6 Z²/n² = <b>%s eV</b>." % n(E))
    if k == "lam":
        n1 = R.randint(1, 3)
        n2 = R.randint(n1 + 1, n1 + 4)
        inv = 1.097e7 * Z * Z * (1 / n1 ** 2 - 1 / n2 ** 2)
        lam = 1e9 / inv
        return N("What is the wavelength of the light given out when the electron of a %s falls from n = %d to n = %d? (R = 1.097 × 10⁷ m<sup>−1</sup>)" % (nm, n2, n1), lam,
                 [1e9 / (1.097e7 * Z * Z * (1 / n1 - 1 / n2)), 1e9 / (1.097e7 * (1 / n1 ** 2 - 1 / n2 ** 2)) if Z > 1 else lam * 2, 1e9 / (1.097e7 * Z * Z * (1 / n1 ** 2 + 1 / n2 ** 2))], "nm",
                 "1/λ = RZ²(1/%d² − 1/%d²), so λ = <b>%s nm</b>." % (n1, n2, n(lam)))
    nn = R.randint(2, 8)
    return N("An electron in a hydrogen atom is in level n = %d. How many different spectral lines can be given out as it falls to the ground state by all possible routes?" % nn, nn * (nn - 1) // 2,
             [nn - 1, nn * (nn + 1) // 2, nn * nn], "", "Number of lines = n(n − 1)/2 = <b>%d</b>." % (nn * (nn - 1) // 2))


def at_decay(R, lv):
    k = R.choice(["frac", "N", "time", "act", "lam"])
    T = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30])
    unit = R.choice(["hours", "days", "years", "minutes"])
    h = R.randint(1, 6)
    if k == "frac":
        return N("A radioactive isotope has a half-life of %d %s. What fraction of it is left after %d %s?" % (T, unit, h * T, unit), 0.5 ** h, [1 / (2 * h), 1 - 0.5 ** h, 0.5 ** (h + 1)], "",
                 "%d half-lives: (½)<sup>%d</sup> = <b>%s</b>." % (h, h, n(0.5 ** h)))
    if k == "N":
        N0 = R.choice([800, 1600, 2000, 3200, 4000, 6400, 8000, 10000, 12800, 16000])
        return N("A sample has %s undecayed nuclei. The half-life is %d %s. How many are left after %d %s?" % (n(N0), T, unit, h * T, unit), N0 * 0.5 ** h, [N0 / (2 * h), N0 - N0 * 0.5 ** h, N0 * 0.5 ** (h + 1)], "",
                 "N = N₀(½)<sup>t/T</sup> = %s × (½)<sup>%d</sup> = <b>%s</b>." % (n(N0), h, n(N0 * 0.5 ** h)))
    if k == "time":
        return N("The activity of a sample falls to 1/%d of its first value in %d %s. What is the half-life?" % (2 ** h, h * T, unit), T, [h * T / 2 ** h, h * T * 2, h * T], unit,
                 "1/%d = (½)<sup>%d</sup>, so %d half-lives in %d %s: T = <b>%d %s</b>." % (2 ** h, h, h, h * T, unit, T, unit))
    if k == "act":
        A0 = R.choice([400, 640, 800, 1000, 1200, 1600, 2400, 3200])
        return N("A sample's activity is %d Bq. Its half-life is %d %s. What is its activity after %d %s?" % (A0, T, unit, h * T, unit), A0 * 0.5 ** h, [A0 / h, A0 * (1 - 0.5 ** h), A0 * 0.5 ** (h - 1) if h > 1 else A0], "Bq",
                 "A = A₀(½)<sup>%d</sup> = <b>%s Bq</b>." % (h, n(A0 * 0.5 ** h)))
    lam = math.log(2) / T
    return N("What is the decay constant of an isotope with half-life %d %s?" % (T, unit), lam, [T / math.log(2), 1 / T, 0.5 / T], "per " + unit[:-1],
             "λ = ln 2/T = 0.693 ÷ %d = <b>%s per %s</b>." % (T, n(lam), unit[:-1]))


NUC = [("C", 6, 12), ("N", 7, 14), ("O", 8, 16), ("Na", 11, 23), ("Al", 13, 27), ("Fe", 26, 56), ("Cu", 29, 64), ("Ag", 47, 108), ("Ra", 88, 226), ("U", 92, 238), ("Th", 90, 232), ("Po", 84, 210), ("Pb", 82, 208), ("Bi", 83, 209), ("Co", 27, 60), ("Sr", 38, 90), ("I", 53, 131), ("Cs", 55, 137)]


def at_nuc(R, lv):
    k = R.choice(["rad", "be", "alpha", "beta", "count"])
    s, Z, A = R.choice(NUC)
    if k == "rad":
        r = 1.2 * A ** (1 / 3)
        return N("What is the radius of a nucleus of mass number %d? (R = R₀A<sup>1/3</sup>, R₀ = 1.2 fm)" % A, r, [1.2 * A, 1.2 * A ** 0.5, 1.2 * Z ** (1 / 3)], "fm", "R = 1.2 × %d<sup>1/3</sup> = <b>%s fm</b>." % (A, n(r)))
    if k == "be":
        dm = R.randint(10, 250) / 1000 * (A / 50 + 0.5)
        E = dm * 931.5
        return N("The mass defect of a nucleus of <sup>%d</sup>%s is %s u. What is its binding energy? (1 u = 931.5 MeV/c²)" % (A, s, nf(dm, 3)), E, [E / A, dm * 931.5 / 1000, dm * 9e16], "MeV",
                 "BE = Δm × 931.5 = <b>%s MeV</b>." % n(E))
    if k == "alpha":
        a = R.randint(1, 4)
        return tq("<sup>%d</sup>%s (Z = %d) gives out %d alpha particle%s. What are the mass number and atomic number of the product?" % (A, s, Z, a, "" if a == 1 else "s"),
                  "A = %d, Z = %d" % (A - 4 * a, Z - 2 * a), ["A = %d, Z = %d" % (A - 2 * a, Z - 4 * a), "A = %d, Z = %d" % (A - 4 * a, Z + 2 * a), "A = %d, Z = %d" % (A - 4 * a, Z - a)],
                  "Each α (⁴₂He) lowers A by 4 and Z by 2: A = %d, Z = %d." % (A - 4 * a, Z - 2 * a))
    if k == "beta":
        b = R.randint(1, 4)
        return tq("<sup>%d</sup>%s (Z = %d) gives out %d β⁻ particle%s. What are the mass number and atomic number of the product?" % (A, s, Z, b, "" if b == 1 else "s"),
                  "A = %d, Z = %d" % (A, Z + b), ["A = %d, Z = %d" % (A, Z - b), "A = %d, Z = %d" % (A - b, Z + b), "A = %d, Z = %d" % (A + b, Z)],
                  "β⁻ decay turns a neutron into a proton: A stays %d, Z rises by %d to %d." % (A, b, Z + b))
    a = R.randint(1, 8)
    b = R.randint(0, 6)
    A2, Z2 = A - 4 * a, Z - 2 * a + b
    return tq("<sup>%d</sup>%s (Z = %d) decays to a nucleus with A = %d and Z = %d. How many α and β⁻ particles are given out?" % (A, s, Z, A2, Z2), "%d α and %d β⁻" % (a, b),
              ["%d α and %d β⁻" % (a, b + 2), "%d α and %d β⁻" % (a + 1, b), "%d α and %d β⁻" % (b, a) if a != b else "%d α and %d β⁻" % (a, b + 1)],
              "ΔA = %d = 4 × %d α; Z falls by 2 × %d and rises by %d for β⁻." % (A - A2, a, a, b))


# ------------------------------------------------------------------ electronic devices
GATES = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b), "XOR": lambda a, b: a ^ b}


def _col(f, ins):
    return ", ".join(str(f(*x)) for x in ins)


def sm_gate(R, lv):
    k = R.choice(["one", "not", "two", "two"])
    AB = [(0, 0), (0, 1), (1, 0), (1, 1)]
    if k in ("one", "not"):
        g = R.choice(sorted(GATES))
        if k == "one":
            cols = {h: _col(GATES[h], AB) for h in GATES}
            q = "What is the output column of a %s gate for the inputs AB = 00, 01, 10, 11 (in that order)?" % g
        else:
            cols = {h: _col(lambda a, b, h=h: 1 - GATES[h](a, b), AB) for h in GATES}
            q = "The output of a %s gate goes through a NOT gate. What is the final output for AB = 00, 01, 10, 11 (in that order)?" % g
        right = cols[g]
        ws = sorted({v for h, v in cols.items() if v != right})
        R.shuffle(ws)
        return tq(q, right, ws, "%s%s gives %s." % ("NOT " if k == "not" else "", g, right))
    g1, g2 = R.choice(sorted(GATES)), R.choice(sorted(GATES))
    ins = R.sample([(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)], 4)
    f = lambda a, b, c, g1=g1, g2=g2: GATES[g2](GATES[g1](a, b), c)
    right = ", ".join(str(f(*x)) for x in ins)
    ws = set()
    for h1 in GATES:
        for h2 in GATES:
            v = ", ".join(str(GATES[h2](GATES[h1](a, b), c)) for a, b, c in ins)
            if v != right:
                ws.add(v)
    ws = sorted(ws)
    R.shuffle(ws)
    lst = "; ".join("ABC = %d%d%d" % x for x in ins)
    return tq("A and B go into a %s gate. Its output and C go into a %s gate. What is the final output for %s (in that order)?" % (g1, g2, lst), right, ws,
              "Y = %s(%s(A, B), C): %s." % (g2, g1, right))


def sm_circuit(R, lv):
    k = R.choice(["diode", "zener", "rect"])
    if k == "diode":
        V, Rr = R.randint(2, 24), R.choice([100, 150, 200, 220, 330, 470, 500, 1000])
        I = (V - 0.7) / Rr * 1000
        return N("A silicon diode (0.7 V drop) in forward bias is in series with a %d Ω resistor across a %d V supply. What is the current?" % (Rr, V), I, [V / Rr * 1000, (V + 0.7) / Rr * 1000, (V - 0.3) / Rr * 1000], "mA",
                 "I = (V − 0.7)/R = %s ÷ %d = <b>%s mA</b>." % (n(V - 0.7), Rr, n(I)))
    if k == "zener":
        Vz, Vin, Rs = R.choice([5, 6, 8, 9, 10, 12]), R.randint(14, 40), R.choice([100, 200, 250, 500, 1000])
        I = (Vin - Vz) / Rs * 1000
        return N("A %d V Zener diode is joined with a %d Ω series resistor to a %d V supply (no load). What current flows through the Zener diode?" % (Vz, Rs, Vin), I, [Vin / Rs * 1000, Vz / Rs * 1000, (Vin + Vz) / Rs * 1000], "mA",
                 "I = (V<sub>in</sub> − V<sub>Z</sub>)/R = %d ÷ %d = <b>%s mA</b>." % (Vin - Vz, Rs, n(I)))
    f = R.choice([50, 60, 100, 200, 400, 500, 1000])
    w = R.choice(["half", "full"])
    out = f if w == "half" else 2 * f
    return N("The input to a %s-wave rectifier has a frequency of %d Hz. What is the frequency of the ripple in the output?" % (w, f), out, [2 * f if w == "half" else f, f / 2, 4 * f], "Hz",
             "A %s-wave rectifier gives %s pulse per input cycle: <b>%d Hz</b>." % (w, "one" if w == "half" else "two", out))


def L(*fs):
    return [(4.0, f) for f in fs]


M = {"energy": L(en_work, en_ke, en_wet, en_power, en_spring, en_circle, en_coll),
     "rotation": L(ro_mi, ro_torque, ro_roll, ro_com),
     "grav": L(gr_force, gr_ratio, gr_height, gr_orbit, gr_orbit),
     "thermo": L(th_first, th_proc, th_carnot, th_proc),
     "gas": L(kt_rms, kt_ke, kt_gaslaw),
     "wave": L(wv_shm, wv_string, wv_doppler),
     "atom": L(at_bohr, at_decay, at_nuc),
     "semi": L(sm_gate, sm_gate, sm_circuit)}
