# -*- coding: utf-8 -*-
"""Own makers for AP Physics C: Mechanics and AP Physics C: Electricity and Magnetism (calculus-based).
maker(R, lv) → item or None (us_ap_own.item). g = 9.8 m/s², k = 8.99 × 10⁹ N·m²/C², ε₀ = 8.85 × 10⁻¹², μ₀ = 4π × 10⁻⁷."""
import math
from us_ap_own import num, item, nq, body

G = 9.8
K = 8.99e9
E0 = 8.85e-12
MU = 4 * math.pi * 1e-7

CARTS = ["cart", "block", "puck", "crate", "sled", "toy car", "robot", "drone", "particle", "bead"]
SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"


def sup(n):
    return "".join(SUP["0123456789-".index(c)] for c in str(n))


def sci(x):
    if x == 0:
        return "0"
    e = int(math.floor(math.log10(abs(x))))
    if -2 <= e <= 4:
        return num(x)
    m = x / 10 ** e
    s = num(m)
    if s in ("10", "−10"):
        e += 1
        s = num(m / 10)
    return "%s × 10%s" % (s, sup(e))


def sq(q, v, wrongs, unit, e):
    u = " " + unit if unit else ""
    a = sci(v) + u
    ws = [sci(w) + u for w in wrongs if w and w > 0 and sci(w) != sci(v)]
    return item(q, a, ws, e)


def pol(cs, v="t"):
    """cs: {power: coef} → '3t³ − 2t + 5'"""
    out = []
    for p in sorted(cs, reverse=True):
        c = cs[p]
        if c == 0:
            continue
        a = abs(c)
        s = ("" if a == 1 and p else str(a)) + (v if p else "") + (sup(p) if p > 1 else "")
        out.append(("− " if c < 0 else "+ ") + s if out else ("−" if c < 0 else "") + s)
    return " ".join(out) or "0"


# ------------------------------------------------------------------ Mechanics
def kin(R, lv):
    k = R.randrange(8)
    o = R.choice(CARTS)
    a, b, c = R.randint(1, 5), R.randint(-9, 9), R.randint(-12, 12)
    if k == 0:
        t = R.randint(1, 5)
        v = 3 * a * t * t + 2 * b * t + c
        if v <= 0:
            return None
        return nq("A %s moves along the x-axis with position x(t) = %s, where x is in meters and t in seconds. What is its speed at t = %d s?" % (o, pol({3: a, 2: b, 1: c}), t),
                  v, [a * t ** 3 + b * t * t + c * t, 6 * a * t + 2 * b, 3 * a * t * t + b * t + c, v + c], "m/s",
                  "v = dx/dt = %s; at t = %d s, v = %d m/s." % (pol({2: 3 * a, 1: 2 * b, 0: c}), t, v))
    if k == 1:
        t = R.randint(1, 6)
        acc = 6 * a * t + 2 * b
        if acc <= 0:
            return None
        return nq("The position of a %s is x(t) = %s (SI units). What is the magnitude of its acceleration at t = %d s?" % (o, pol({3: a, 2: b, 1: c}), t),
                  acc, [3 * a * t * t + 2 * b * t + c, 6 * a * t, 3 * a * t + 2 * b, acc + 2 * b], "m/s²",
                  "a = d²x/dt² = %s; at t = %d s, a = %d m/s²." % (pol({1: 6 * a, 0: 2 * b}), t, acc))
    if k == 2:
        p, q = R.randint(1, 6), R.randint(1, 6)
        T = R.randint(2, 6)
        dx = p * T ** 3 / 3 + q * T * T / 2
        return nq("A %s starts from rest at the origin. Its velocity is v(t) = %s m/s. How far does it travel in the first %d s?" % (o, pol({2: p, 1: q}), T),
                  dx, [p * T * T + q * T, 2 * p * T + q, p * T ** 3 + q * T * T, dx / 2], "m",
                  "Δx = ∫₀^%d (%s) dt = %s·t³/3 + %s·t²/2 evaluated to %d s = %s m." % (T, pol({2: p, 1: q}), p, q, T, num(dx)))
    if k == 3:
        j, T = R.randint(1, 6), R.randint(2, 6)
        v0 = R.randint(0, 8)
        v = v0 + j * T * T / 2
        return nq("A %s has acceleration a(t) = %dt m/s² and velocity %d m/s at t = 0. What is its velocity at t = %d s?" % (o, j, v0, T),
                  v, [v0 + j * T, j * T * T / 2, v0 + j * T * T, v0 + j * T ** 3 / 6], "m/s",
                  "v = v₀ + ∫₀^%d %dt dt = %d + %d·%d²/2 = %s m/s." % (T, j, v0, j, T, num(v)))
    if k == 4:
        m = R.choice([0.5, 1.0, 2.0, 4.0, 5.0, 8.0])
        bb = R.choice([0.2, 0.5, 1.0, 2.0, 4.0])
        vt = m * G / bb
        return nq("A %s kg %s falls from rest and feels air resistance F = −bv with b = %s kg/s. What is its terminal speed?" % (num(m), R.choice(["ball", "probe", "pinecone", "package", "sphere"]), num(bb)),
                  vt, [m / bb, G / bb, bb * G / m, m * G * bb], "m/s",
                  "At terminal speed, bv = mg, so v_T = mg/b = %s × 9.8 / %s = %s m/s." % (num(m), num(bb), num(vt)))
    if k == 5:
        m, bb = R.choice([1.0, 2.0, 4.0, 5.0]), R.choice([0.5, 1.0, 2.0])
        tau = m / bb
        return nq("A %s of mass %s kg slides on a frictionless surface and is slowed by a drag force −bv with b = %s kg/s, so v(t) = v₀e^(−t/τ). What is the time constant τ?" % (o, num(m), num(bb)),
                  tau, [bb / m, m * bb, m * G / bb, 2 * tau], "s", "m dv/dt = −bv gives v = v₀e^(−bt/m), so τ = m/b = %s s." % num(tau))
    if k == 6:
        p, q = R.randint(1, 4), R.randint(2, 12)
        tz = math.sqrt(q / (3 * p))
        return nq("The position of a %s is x(t) = %s (SI units), for t ≥ 0. At what time is it momentarily at rest?" % (o, pol({3: p, 1: -q})),
                  tz, [q / (3 * p), math.sqrt(q / p), math.sqrt(q / (6 * p)), 2 * tz], "s",
                  "v = %s = 0 gives t² = %d/%d, so t = %s s." % (pol({2: 3 * p, 0: -q}), q, 3 * p, num(tz)))
    p, q, T = R.randint(1, 4), R.randint(1, 9), R.randint(2, 5)
    x = p * T ** 3 + q * T
    va = x / T
    return nq("A %s has position x(t) = %s (SI units). What is its average velocity from t = 0 to t = %d s?" % (o, pol({3: p, 1: q}), T),
              va, [3 * p * T * T + q, x, (3 * p * T * T + q + q) / 2, va + q], "m/s",
              "v_avg = Δx/Δt = %d / %d = %s m/s (not the average of the two instantaneous speeds)." % (x, T, num(va)))


def dyn(R, lv):
    k = R.randrange(7)
    if k == 0:
        m1, m2 = R.randint(1, 8), R.randint(1, 8)
        if m1 == m2:
            return None
        a = abs(m1 - m2) * G / (m1 + m2)
        return nq("An Atwood machine has masses of %d kg and %d kg on a light string over a frictionless, massless pulley. What is the magnitude of the acceleration?" % (m1, m2),
                  a, [abs(m1 - m2) * G / max(m1, m2), G, (m1 + m2) * G / abs(m1 - m2), abs(m1 - m2) * G], "m/s²",
                  "a = (m₁ − m₂)g/(m₁ + m₂) = %d × 9.8 / %d = %s m/s²." % (abs(m1 - m2), m1 + m2, num(a)))
    if k == 1:
        th = R.choice([20, 25, 30, 35, 40, 45])
        mu = R.choice([0.10, 0.15, 0.20, 0.25, 0.30])
        a = G * (math.sin(math.radians(th)) - mu * math.cos(math.radians(th)))
        o = R.choice(["block", "crate", "box", "sled"])
        if a <= 0:
            return None
        return nq("A %s slides down a %d° incline with coefficient of kinetic friction %s. What is its acceleration?" % (o, th, num(mu)),
                  a, [G * math.sin(math.radians(th)), G * (math.sin(math.radians(th)) + mu * math.cos(math.radians(th))),
                      G * (math.cos(math.radians(th)) - mu * math.sin(math.radians(th))), G * mu], "m/s²",
                  "a = g(sin θ − μ cos θ) = 9.8(sin %d° − %s cos %d°) = %s m/s²." % (th, num(mu), th, num(a)))
    if k == 2:
        m = R.randint(40, 90)
        a = R.choice([1.0, 1.5, 2.0, 2.5, 3.0])
        up = R.random() < 0.5
        n = m * (G + a) if up else m * (G - a)
        return nq("A %d kg person stands on a scale in an elevator that is %s at %s m/s². What does the scale read?" % (m, "accelerating upward" if up else "accelerating downward", num(a)),
                  n, [m * G, m * (G - a) if up else m * (G + a), m * a, m * G + a], "N",
                  "N − mg = ma (taking the direction of acceleration as positive): N = m(g %s a) = %s N." % ("+" if up else "−", num(n)))
    if k == 3:
        r, v = R.choice([30, 40, 50, 60, 80, 100, 120]), R.choice([10, 12, 15, 18, 20, 25])
        th = math.degrees(math.atan(v * v / (r * G)))
        return nq("A car rounds a frictionless banked curve of radius %d m at %d m/s. What banking angle is needed?" % (r, v),
                  th, [math.degrees(math.atan(r * G / (v * v))), math.degrees(math.asin(min(1, v * v / (r * G)))), math.degrees(math.atan(v / (r * G))), th / 2], "°",
                  "tan θ = v²/(rg) = %d² / (%d × 9.8), so θ = %s°." % (v, r, num(th)))
    if k == 4:
        F0, m = R.randint(4, 30), R.randint(1, 6)
        c = R.randint(1, 4)
        T = R.randint(2, 5)
        v = (F0 * T - c * T * T / 2) / m
        if v <= 0:
            return None
        return nq("A net force F(t) = %d − %dt newtons acts on a %d kg %s that starts from rest. What is its speed at t = %d s?" % (F0, c, m, R.choice(CARTS), T),
                  v, [(F0 - c * T) / m * T, (F0 - c * T) / m, F0 * T / m, (F0 * T - c * T * T) / m], "m/s",
                  "v = (1/m)∫₀^%d F dt = (%d·%d − %d·%d²/2)/%d = %s m/s." % (T, F0, T, c, T, m, num(v)))
    if k == 5:
        m1, m2, F = R.randint(1, 6), R.randint(1, 6), R.randint(6, 40)
        a = F / (m1 + m2)
        c = m2 * a
        return nq("A horizontal %d N force pushes a %d kg block, which pushes a %d kg block ahead of it on a frictionless floor. What force does the first block exert on the second?" % (F, m1, m2),
                  c, [F, m1 * a, F - m2 * a + m1 * a, F / 2], "N", "a = F/(m₁ + m₂) = %s m/s²; the contact force accelerates only m₂: %d × %s = %s N." % (num(a), m2, num(a), num(c)))
    L, th = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 2.0]), R.choice([20, 25, 30, 35, 40, 45, 50])
    r = L * math.sin(math.radians(th))
    v = math.sqrt(G * r * math.tan(math.radians(th)))
    return nq("A conical pendulum has a %s m string making %d° with the vertical. What is the speed of the bob?" % (num(L), th),
              v, [math.sqrt(G * L), math.sqrt(G * r / math.tan(math.radians(th))), math.sqrt(G * L * math.tan(math.radians(th))), v * 2], "m/s",
              "tan θ = v²/(rg) with r = L sin θ = %s m, so v = √(g r tan θ) = %s m/s." % (num(r), num(v)))


def work(R, lv):
    k = R.randrange(6)
    if k == 0:
        c, n, a, b = R.randint(1, 6), R.choice([2, 3]), R.randint(0, 2), R.randint(3, 5)
        W = c * (b ** (n + 1) - a ** (n + 1)) / (n + 1)
        return nq("A force F(x) = %dx%s newtons acts along the x-axis. How much work does it do as an object moves from x = %d m to x = %d m?" % (c, sup(n), a, b),
                  W, [c * (b ** n - a ** n), c * b ** (n + 1) / n, c * (b - a) ** (n + 1), W * (n + 1)], "J",
                  "W = ∫ F dx = %d·x%s/%d from %d to %d = %s J." % (c, sup(n + 1), n + 1, a, b, num(W)))
    if k == 1:
        kk, x = R.choice([50, 80, 100, 120, 200, 250, 400]), R.choice([0.05, 0.1, 0.15, 0.2, 0.25, 0.3])
        U = 0.5 * kk * x * x
        return nq("A spring with k = %d N/m is stretched %s m from equilibrium. How much elastic potential energy does it store?" % (kk, num(x)),
                  U, [kk * x * x, kk * x, 0.5 * kk * x, U * 4], "J", "U = ½kx² = ½ × %d × %s² = %s J." % (kk, num(x), num(U)))
    if k == 2:
        a, b, x = R.randint(1, 5), R.randint(1, 9), R.randint(1, 4)
        F = 3 * a * x * x - 2 * b * x
        if F == 0:
            return None
        return nq("A particle moves in a potential U(x) = %s joules (x in meters). What is the magnitude of the force on it at x = %d m?" % (pol({3: -a, 2: b}, "x"), x),
                  abs(F), [abs(-a * x ** 3 + b * x * x), abs(6 * a * x - 2 * b), abs(3 * a * x * x + 2 * b * x), abs(F) + b], "N",
                  "F = −dU/dx = %s; at x = %d m, |F| = %d N." % (pol({2: 3 * a, 1: -2 * b}, "x"), x, abs(F)))
    if k == 3:
        F, v = R.randint(200, 3000), R.randint(5, 40)
        P = F * v
        return nq("A %s moves at a constant %d m/s while its engine pushes with %s N against friction and drag. What power does the engine deliver?" % (R.choice(["truck", "boat", "snowmobile", "tractor", "bus"]), v, "{:,}".format(F)),
                  P, [F / v, F * v * v, 0.5 * F * v, F + v], "W", "P = Fv = %s × %d = %s W." % ("{:,}".format(F), v, num(P)))
    if k == 4:
        m, h, v0 = R.randint(1, 10), R.randint(2, 30), R.randint(0, 8)
        v = math.sqrt(v0 * v0 + 2 * G * h)
        return nq("A %d kg %s leaves a frictionless track at height %d m with speed %d m/s. What is its speed at ground level?" % (m, R.choice(["ball", "cart", "block", "skateboarder doll"]), h, v0),
                  v, [math.sqrt(2 * G * h), v0 + math.sqrt(2 * G * h), math.sqrt(v0 * v0 + G * h), v0 + G * h / 10], "m/s",
                  "½mv² = ½mv₀² + mgh, so v = √(v₀² + 2gh) = %s m/s (mass cancels)." % num(v))
    a, b = R.randint(1, 6), R.randint(4, 30)
    xe = math.sqrt(b / (3 * a))
    return nq("A particle in a potential U(x) = %s (SI units) has equilibrium points. At what positive x is the equilibrium point?" % pol({3: a, 1: -b}, "x"),
              xe, [b / (3 * a), math.sqrt(b / a), (b / a) ** (1 / 3), 2 * xe], "m",
              "Equilibrium where dU/dx = %s = 0, so x = √(%d/%d) = %s m (a minimum of U, so it is stable)." % (pol({2: 3 * a, 0: -b}, "x"), b, 3 * a, num(xe)))


def mom(R, lv):
    k = R.randrange(6)
    if k == 0:
        c, T = R.randint(2, 12), R.randint(2, 6)
        J = c * T ** 3 / 6
        return nq("During a collision a force F(t) = %dt(%d − t) newtons acts for %d s. What is the magnitude of the impulse?" % (c, T, T),
                  J, [c * T ** 3 / 4, c * T * T, c * T ** 2 / 2, c * T ** 3 / 3], "N·s",
                  "J = ∫₀^%d %dt(%d − t) dt = %d(%d·t²/2 − t³/3) = %s N·s." % (T, c, T, c, T, num(J)))
    if k == 1:
        L, a = R.choice([1, 2, 3, 4]), R.randint(1, 9)
        if R.random() < 0.5:
            xc = 2 * L / 3
            return nq("A thin rod of length %d m lies from x = 0 to x = %d m with linear density λ = %dx kg/m. Where is its center of mass?" % (L, L, a),
                      xc, [L / 2, L / 3, 3 * L / 4, L], "m", "x_cm = ∫xλ dx / ∫λ dx = (%d·L³/3)/(%d·L²/2) = 2L/3 = %s m." % (a, a, num(xc)))
        xc = 3 * L / 4
        return nq("A rod of length %d m from x = 0 to x = %d m has density λ = %dx² kg/m. Where is its center of mass?" % (L, L, a),
                  xc, [L / 2, 2 * L / 3, L / 3, L], "m", "x_cm = (%d·L⁴/4)/(%d·L³/3) = 3L/4 = %s m." % (a, a, num(xc)))
    if k == 2:
        m1, m2, v1 = R.randint(1, 8), R.randint(1, 8), R.randint(2, 12)
        v = m1 * v1 / (m1 + m2)
        return nq("A %d kg %s moving at %d m/s collides with and sticks to a %d kg %s at rest. What is their common speed?" % (m1, R.choice(CARTS), v1, m2, R.choice(CARTS)),
                  v, [v1, v1 / 2, m2 * v1 / (m1 + m2), m1 * v1 / m2], "m/s", "Momentum is conserved: v = m₁v₁/(m₁ + m₂) = %s m/s." % num(v))
    if k == 3:
        m1, m2, v1 = R.randint(1, 8), R.randint(1, 8), R.randint(2, 12)
        if m1 == m2:
            return None
        v2 = 2 * m1 * v1 / (m1 + m2)
        return nq("A %d kg %s at %d m/s makes a head-on elastic collision with a %d kg %s at rest. What is the speed of the second one afterward?" % (m1, R.choice(CARTS), v1, m2, R.choice(CARTS)),
                  v2, [v1, m1 * v1 / (m1 + m2), abs(m1 - m2) * v1 / (m1 + m2), m1 * v1 / m2], "m/s",
                  "For a 1-D elastic collision with m₂ at rest, v₂ = 2m₁v₁/(m₁ + m₂) = %s m/s." % num(v2))
    if k == 4:
        m, M, h = R.choice([0.01, 0.02, 0.05]), R.choice([1.0, 2.0, 4.0, 5.0]), R.choice([0.05, 0.1, 0.15, 0.2, 0.3])
        v = (m + M) / m * math.sqrt(2 * G * h)
        return nq("A %s kg bullet embeds in a %s kg ballistic pendulum, which rises %s m. What was the bullet’s speed?" % (num(m), num(M), num(h)),
                  v, [math.sqrt(2 * G * h), M / m * math.sqrt(G * h), (m + M) / m * math.sqrt(G * h), (m + M) / m * 2 * G * h], "m/s",
                  "After impact V = √(2gh); momentum: v = (m + M)V/m = %s m/s." % num(v))
    ms = [R.randint(1, 6) for _ in range(3)]
    xs = R.sample(range(-4, 9), 3)
    xc = sum(a * b for a, b in zip(ms, xs)) / sum(ms)
    if xc <= 0:
        return None
    return nq("Masses of %d kg, %d kg and %d kg sit on the x-axis at x = %s m, %s m and %s m. Where is the center of mass?" % (ms[0], ms[1], ms[2], *[num(x) for x in xs]),
              xc, [sum(xs) / 3, sum(ms) / 3, abs(xc) + 1, sum(a * b for a, b in zip(ms, xs)) / 3], "m",
              "x_cm = Σmx/Σm = %d / %d = %s m." % (sum(a * b for a, b in zip(ms, xs)), sum(ms), num(xc)))


SHAPES = [("thin rod of length %s m about its center", "1/12", 1 / 12), ("thin rod of length %s m about one end", "1/3", 1 / 3), ("solid disk of radius %s m about its axis", "1/2", 1 / 2),
          ("thin hoop of radius %s m about its axis", "1", 1.0), ("solid sphere of radius %s m about a diameter", "2/5", 0.4), ("thin spherical shell of radius %s m about a diameter", "2/3", 2 / 3)]


def rot(R, lv):
    k = R.randrange(6)
    if k == 0:
        nm, fr, c = R.choice(SHAPES)
        m = R.randint(1, 9)
        r = R.choice([0.1, 0.2, 0.25, 0.3, 0.5, 0.8, 1.0, 1.5, 2.0])
        I = c * m * r * r
        ws = [x * m * r * r for _, _, x in SHAPES if abs(x - c) > 1e-9]
        return nq("What is the moment of inertia of a %d kg %s?" % (m, nm % num(r)), I, ws, "kg·m²",
                  "I = %s·M%s² = %s × %d × %s² = %s kg·m²." % (fr, "L" if "rod" in nm else "R", fr, m, num(r), num(I)))
    if k == 1:
        m, L = R.randint(1, 8), R.choice([0.5, 1.0, 1.2, 1.5, 2.0])
        d = L / 2
        I = m * L * L / 12 + m * d * d
        return nq("A uniform %d kg rod is %s m long. Using the parallel-axis theorem, find its moment of inertia about an axis through one end." % (m, num(L)),
                  I, [m * L * L / 12, m * L * L / 2, m * L * L, m * d * d], "kg·m²",
                  "I = I_cm + Md² = (1/12)ML² + M(L/2)² = (1/3)ML² = %s kg·m²." % num(I))
    if k == 2:
        M, m, r = R.randint(2, 10), R.randint(1, 5), R.choice([0.1, 0.2, 0.25, 0.3, 0.5])
        a = m * G / (m + M / 2)
        return nq("A %d kg block hangs from a light string wrapped around a %d kg solid-disk pulley of radius %s m. What is the block’s acceleration?" % (m, M, num(r)),
                  a, [G, m * G / (m + M), m * G / M, m * G / (m + 2 * M)], "m/s²",
                  "mg − T = ma and Tr = (½Mr²)(a/r) give a = mg/(m + M/2) = %s m/s²." % num(a))
    if k == 3:
        F, r, I = R.randint(5, 60), R.choice([0.1, 0.2, 0.3, 0.4, 0.5]), R.choice([0.02, 0.05, 0.1, 0.2, 0.5])
        al = F * r / I
        return nq("A %d N force is applied tangentially to the rim of a %s of radius %s m and moment of inertia %s kg·m². What is its angular acceleration?" % (F, R.choice(["wheel", "flywheel", "spool", "turntable", "pulley"]), num(r), num(I)),
                  al, [F / I, F * r * I, F / (r * I), F * r], "rad/s²", "α = τ/I = Fr/I = %d × %s / %s = %s rad/s²." % (F, num(r), num(I), num(al)))
    if k == 4:
        a, b, T = R.randint(1, 6), R.randint(1, 9), R.randint(1, 5)
        w = 3 * a * T * T + b
        return nq("The angular position of a %s is θ(t) = %s radians. What is its angular velocity at t = %d s?" % (R.choice(["rotor", "wheel", "gear", "fan", "door"]), pol({3: a, 1: b}), T),
                  w, [a * T ** 3 + b * T, 6 * a * T, 3 * a * T + b, w + b], "rad/s", "ω = dθ/dt = %s; at t = %d s, ω = %d rad/s." % (pol({2: 3 * a, 0: b}), T, w))
    m, r, th, F = R.randint(1, 8), R.choice([0.2, 0.5, 1.0, 1.5]), R.choice([30, 45, 60, 90]), R.randint(5, 50)
    tq = F * r * math.sin(math.radians(th))
    return nq("A %d N force acts %s m from a pivot at %d° to the lever arm. What is the magnitude of the torque?" % (F, num(r), th),
              tq, [F * r, F * r * math.cos(math.radians(th)), F / r, tq / 2] if th != 90 else [F / r, F * r / 2, F + r, F * r * 0.866], "N·m",
              "τ = rF sin θ = %s × %d × sin %d° = %s N·m." % (num(r), F, th, num(tq)))


ROLL = [("solid sphere", 0.4, "2/5"), ("solid cylinder", 0.5, "1/2"), ("hoop", 1.0, "1"), ("hollow sphere", 2 / 3, "2/3")]


def rot2(R, lv):
    k = R.randrange(6)
    if k == 0:
        nm, c, fr = R.choice(ROLL)
        h = R.randint(1, 12)
        v = math.sqrt(2 * G * h / (1 + c))
        ws = [math.sqrt(2 * G * h)] + [math.sqrt(2 * G * h / (1 + x)) for _, x, _ in ROLL if x != c]
        return nq("A %s rolls without slipping from rest down a ramp of vertical height %d m. What is its speed at the bottom?" % (nm, h),
                  v, ws, "m/s", "mgh = ½mv² + ½(%s mr²)(v/r)², so v = √(2gh/(1 + %s)) = %s m/s." % (fr, fr, num(v)))
    if k == 1:
        nm, c, fr = R.choice(ROLL)
        f = c / (1 + c)
        return nq("What fraction of the total kinetic energy of a rolling %s is rotational?" % nm, f,
                  [c, 1 / (1 + c), 0.5, f / 2], "", "K_rot/K_total = (½·%s mv²)/(½mv²(1 + %s)) = %s." % (fr, fr, num(f)))
    if k == 2:
        I1, w1, I2 = R.choice([2.0, 3.0, 4.0, 5.0, 6.0]), R.randint(2, 10), R.choice([1.0, 1.5, 2.0, 2.5])
        if I2 >= I1:
            return None
        w2 = I1 * w1 / I2
        return nq("A skater spinning at %d rad/s with moment of inertia %s kg·m² pulls in her arms, reducing it to %s kg·m². What is her new angular speed?" % (w1, num(I1), num(I2)),
                  w2, [w1, I2 * w1 / I1, w1 * (I1 - I2), w1 + I1 - I2], "rad/s", "L is conserved: I₁ω₁ = I₂ω₂, so ω₂ = %s rad/s." % num(w2))
    if k == 3:
        I1, w = R.choice([2.0, 4.0, 5.0, 8.0]), R.randint(4, 12)
        I2 = R.choice([1.0, 2.0, 3.0, 4.0])
        wf = I1 * w / (I1 + I2)
        return nq("A turntable (I = %s kg·m²) spins at %d rad/s. A non-rotating disk (I = %s kg·m²) is dropped onto it and they spin together. What is the final angular speed?" % (num(I1), w, num(I2)),
                  wf, [w, I2 * w / (I1 + I2), w / 2, I1 * w / I2], "rad/s", "I₁ω = (I₁ + I₂)ω_f, so ω_f = %s rad/s (kinetic energy is lost)." % num(wf))
    if k == 4:
        m, v, r = R.randint(1, 6), R.randint(2, 15), R.choice([0.5, 1.0, 2.0, 3.0])
        L = m * v * r
        return nq("A %d kg particle moves at %d m/s in a straight line that passes %s m from the origin at its closest point. What is its angular momentum about the origin?" % (m, v, num(r)),
                  L, [m * v, m * v / r, 0.5 * m * v * v, m * v * r * r], "kg·m²/s", "L = mvr⊥ = %d × %d × %s = %s kg·m²/s (constant along the line)." % (m, v, num(r), num(L)))
    I, w0, tq = R.choice([0.5, 1.0, 2.0, 4.0]), R.randint(5, 30), R.choice([1.0, 2.0, 5.0])
    t = I * w0 / tq
    return nq("A %s with I = %s kg·m² spins at %d rad/s. A constant friction torque of %s N·m slows it. How long until it stops?" % (R.choice(["flywheel", "wheel", "rotor", "spinning top"]), num(I), w0, num(tq)),
              t, [w0 / tq, tq * w0 / I, I / (tq * w0), t * 2], "s", "Angular impulse: τt = Iω₀, so t = %s s." % num(t))


def osc(R, lv):
    k = R.randrange(6)
    A = R.choice([0.05, 0.1, 0.15, 0.2, 0.25, 0.3])
    if k == 0:
        m, kk = R.choice([0.2, 0.5, 1.0, 2.0, 4.0]), R.choice([20, 50, 80, 100, 200, 400])
        T = 2 * math.pi * math.sqrt(m / kk)
        return nq("A %s kg mass on a spring with k = %d N/m oscillates on a frictionless surface. What is the period?" % (num(m), kk),
                  T, [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk, math.pi * math.sqrt(m / kk)], "s", "T = 2π√(m/k) = %s s." % num(T))
    if k == 1:
        w = R.choice([2, 3, 4, 5, 6, 8, 10])
        v = A * w
        return nq("An oscillator has x(t) = %s cos(%dt) meters. What is its maximum speed?" % (num(A), w),
                  v, [A * w * w, A, A / w, w], "m/s", "v = dx/dt = −Aω sin ωt, so v_max = Aω = %s m/s." % num(v))
    if k == 2:
        w = R.choice([2, 3, 4, 5, 6, 8, 10])
        a = A * w * w
        return nq("An object moves as x(t) = %s sin(%dt) meters. What is the magnitude of its maximum acceleration?" % (num(A), w),
                  a, [A * w, A, w * w, a / 2], "m/s²", "a = −ω²x, so a_max = Aω² = %s m/s²." % num(a))
    if k == 3:
        m, L = R.randint(1, 5), R.choice([0.5, 1.0, 1.2, 1.5, 2.0])
        T = 2 * math.pi * math.sqrt(2 * L / (3 * G))
        return nq("A uniform rod of length %s m swings about one end as a physical pendulum (small angles). What is its period?" % num(L),
                  T, [2 * math.pi * math.sqrt(L / G), 2 * math.pi * math.sqrt(L / (2 * G)), 2 * math.pi * math.sqrt(3 * L / (2 * G)), math.sqrt(2 * L / (3 * G))], "s",
                  "T = 2π√(I/(Mgd)) with I = ML²/3 and d = L/2, so T = 2π√(2L/(3g)) = %s s." % num(T))
    if k == 4:
        kk = R.choice([20, 50, 80, 100, 200])
        E = 0.5 * kk * A * A
        return nq("A mass on a spring (k = %d N/m) oscillates with amplitude %s m. What is the total mechanical energy?" % (kk, num(A)),
                  E, [kk * A * A, kk * A, 0.5 * kk * A, E / 2], "J", "E = ½kA² = %s J (it does not depend on the mass)." % num(E))
    w = R.choice([2, 4, 5, 10])
    t = R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
    x = A * math.cos(w * t)
    if abs(x) < 0.005:
        return None
    return nq("An oscillator has x(t) = %s cos(%dt) meters (angle in radians). How far is it from equilibrium at t = %s s?" % (num(A), w, num(t)),
              abs(x), [A, A * abs(math.sin(w * t)), A * math.cos(math.radians(w * t)), abs(x) / 2], "m",
              "x = %s cos(%s rad) = %s m (use radians, not degrees)." % (num(A), num(w * t), num(x)))


# ------------------------------------------------------------------ Electricity and magnetism
def gauss(R, lv):
    k = R.randrange(7)
    if k == 0:
        q, r = R.randint(1, 9), R.choice([0.1, 0.2, 0.3, 0.5, 1.0, 2.0])
        E = K * q * 1e-6 / r ** 2
        return sq("What is the magnitude of the electric field %s m from a point charge of %d μC?" % (num(r), q),
                  E, [K * q * 1e-6 / r, K * q / r ** 2, E * 2, K * q * 1e-6 / (2 * r) ** 2], "N/C", "E = kq/r² = %s N/C." % sci(E))
    if k == 1:
        lam, r = R.randint(1, 9), R.choice([0.02, 0.05, 0.1, 0.2, 0.5])
        E = lam * 1e-6 / (2 * math.pi * E0 * r)
        return sq("A long straight line carries %d μC/m of charge. Using Gauss’s law, what is the field %s m from the line?" % (lam, num(r)),
                  E, [lam * 1e-6 / (4 * math.pi * E0 * r * r), lam * 1e-6 / (E0 * r), lam * 1e-6 / (2 * E0), E / 2], "N/C",
                  "A cylindrical Gaussian surface gives E(2πrL) = λL/ε₀, so E = λ/(2πε₀r) = %s N/C." % sci(E))
    if k == 2:
        s = R.randint(1, 9)
        E = s * 1e-6 / (2 * E0)
        return sq("A large flat sheet of insulating material has surface charge density %d μC/m². What is the field near it?" % s,
                  E, [s * 1e-6 / E0, s * 1e-6 / (4 * E0), s * 1e-6 / (2 * math.pi * E0), E * 3], "N/C",
                  "A pillbox through the sheet gives 2EA = σA/ε₀, so E = σ/(2ε₀) = %s N/C." % sci(E))
    if k == 3:
        Q, R0 = R.randint(1, 9), R.choice([0.1, 0.2, 0.5])
        r = R0 * R.choice([0.25, 0.5, 0.75])
        E = K * Q * 1e-6 * r / R0 ** 3
        return sq("A solid insulating sphere of radius %s m has a uniform charge of %d μC. What is the field %s m from its center?" % (num(R0), Q, num(r)),
                  E, [K * Q * 1e-6 / r ** 2, K * Q * 1e-6 / R0 ** 2, K * Q * 1e-6 * r * r / R0 ** 3, E * (R0 / r)], "N/C",
                  "Inside, only the enclosed charge Q(r/R)³ counts: E = kQr/R³ = %s N/C." % sci(E))
    if k == 4:
        q = R.randint(1, 9)
        Phi = q * 1e-6 / E0
        return sq("A %d μC charge sits inside a closed %s. What is the total electric flux through the surface?" % (q, R.choice(["cube", "sphere", "box", "cylinder", "irregular surface"])),
                  Phi, [K * q * 1e-6, q * 1e-6 * E0, Phi / 6, Phi * 4 * math.pi], "N·m²/C", "Gauss’s law: Φ = q_enc/ε₀ = %s N·m²/C, whatever the shape." % sci(Phi))
    if k == 5:
        E, A, th = R.randint(100, 900), R.choice([0.1, 0.2, 0.5, 1.0]), R.choice([0, 30, 45, 60])
        Phi = E * A * math.cos(math.radians(th))
        return nq("A uniform %d N/C field passes through a flat %s m² area. The field makes %d° with the area’s normal. What is the flux?" % (E, num(A), th),
                  Phi, [E * A * math.sin(math.radians(th)) or E * A / 2, E * A if th else E * A * 2, E / A, Phi / 2], "N·m²/C", "Φ = EA cos θ = %s N·m²/C." % num(Phi))
    Q, r = R.randint(1, 9), R.choice([0.1, 0.2, 0.3])
    q2 = R.randint(1, 9)
    Fc = K * Q * q2 * 1e-12 / r ** 2
    return nq("Two point charges of %d μC and %d μC are %s m apart. What is the magnitude of the force between them?" % (Q, q2, num(r)),
              Fc, [K * Q * q2 * 1e-12 / r, Fc * 2, Fc / 4, K * (Q + q2) * 1e-12 / r ** 2], "N", "F = kq₁q₂/r² = %s N." % num(Fc))


def pot(R, lv):
    k = R.randrange(6)
    if k == 0:
        q, r = R.randint(1, 9), R.choice([0.1, 0.2, 0.3, 0.5, 1.0])
        V = K * q * 1e-6 / r
        return sq("What is the electric potential %s m from a %d μC point charge (V = 0 at infinity)?" % (num(r), q),
                  V, [K * q * 1e-6 / r ** 2, V * 2, V / 2, K * q * 1e-6 * r], "V", "V = kq/r = %s V." % sci(V))
    if k == 1:
        q1, q2, d = R.randint(1, 9), R.randint(1, 9), R.choice([0.2, 0.4, 0.6, 1.0])
        V = K * (q1 + q2) * 1e-6 / (d / 2)
        return sq("Charges of %d μC and %d μC are %s m apart. What is the potential at the midpoint?" % (q1, q2, num(d)),
                  V, [K * abs(q1 - q2) * 1e-6 / (d / 2), K * (q1 + q2) * 1e-6 / d, K * (q1 + q2) * 1e-6 / (d / 2) ** 2, V / 2], "V",
                  "Potentials add as scalars: V = k(q₁ + q₂)/(d/2) = %s V." % sci(V))
    if k == 2:
        E, d = R.randint(100, 5000), R.choice([0.01, 0.02, 0.05, 0.1, 0.2])
        V = E * d
        return nq("A uniform field of %s N/C points in the +x direction. What is the magnitude of the potential difference between two points %s m apart along x?" % ("{:,}".format(E), num(d)),
                  V, [E / d, E * d * d, E, V * 2], "V", "ΔV = −E·Δx, so |ΔV| = %s V (potential drops along the field)." % num(V))
    if k == 3:
        a, x = R.randint(2, 50), R.randint(1, 5)
        E = 2 * a * x
        return nq("The potential in a region is V(x) = %dx² volts (x in meters). What is the magnitude of the electric field at x = %d m?" % (a, x),
                  E, [a * x * x, a * x, 2 * a, E * x], "V/m", "E = −dV/dx = −%dx, so |E| = %d V/m at x = %d m." % (2 * a, E, x))
    if k == 4:
        q, V = R.randint(1, 9), R.randint(50, 900)
        W = q * 1e-6 * V
        return sq("How much work does an external agent do to move a %d μC charge slowly through a potential difference of +%d V?" % (q, V),
                  W, [q * V, q * 1e-6 / V, W * 2, V / (q * 1e-6)], "J", "W = qΔV = %s J." % sci(W))
    q1, q2, d = R.randint(1, 9), R.randint(1, 9), R.choice([0.1, 0.2, 0.5])
    U = K * q1 * q2 * 1e-12 / d
    return nq("Two point charges of %d μC and %d μC are brought from far apart to %s m apart. What is the potential energy of the pair?" % (q1, q2, num(d)),
              U, [K * q1 * q2 * 1e-12 / d ** 2, U * 2, U / 2, K * (q1 + q2) * 1e-6 / d * 1e-6], "J", "U = kq₁q₂/r = %s J." % num(U))


def cap(R, lv):
    k = R.randrange(7)
    if k == 0:
        A, d = R.choice([0.01, 0.02, 0.05, 0.1, 0.2]), R.choice([0.001, 0.002, 0.005])
        C = E0 * A / d
        return sq("A parallel-plate capacitor has plates of area %s m² separated by %s mm of air. What is its capacitance?" % (num(A), num(d * 1000)),
                  C, [E0 * d / A, A / d, E0 * A / (d * 1000), C * 4 * math.pi], "F", "C = ε₀A/d = %s F." % sci(C))
    if k == 1:
        C, V = R.randint(2, 50), R.randint(6, 200)
        U = 0.5 * C * 1e-6 * V * V
        return sq("A %d μF capacitor is charged to %d V. How much energy does it store?" % (C, V),
                  U, [C * 1e-6 * V * V, C * 1e-6 * V, 0.5 * C * 1e-6 * V, U * 4], "J", "U = ½CV² = %s J." % sci(U))
    if k == 2:
        a, b = R.randint(1, 20), R.randint(1, 20)
        if a == b:
            return None
        s = a * b / (a + b)
        return nq("Capacitors of %d μF and %d μF are connected in series. What is the equivalent capacitance?" % (a, b),
                  s, [a + b, (a + b) / 2, abs(a - b), a * b], "μF", "1/C = 1/%d + 1/%d, so C = %s μF (series capacitance is less than either)." % (a, b, num(s)))
    if k == 3:
        a, b, c = R.randint(1, 12), R.randint(1, 12), R.randint(1, 12)
        eq = (a + b) * c / (a + b + c)
        return nq("%d μF and %d μF capacitors are in parallel, and that pair is in series with a %d μF capacitor. What is the equivalent capacitance?" % (a, b, c),
                  eq, [a + b + c, (a * b / (a + b)) + c, a * b * c / (a * b + b * c + a * c), (a + b) * c], "μF",
                  "Parallel: %d μF; then series with %d μF: %d × %d / %d = %s μF." % (a + b, c, a + b, c, a + b + c, num(eq)))
    if k == 4:
        C, V, kap = R.randint(2, 20), R.randint(10, 100), R.choice([2, 3, 4, 5])
        V2 = V / kap
        return nq("A %d μF capacitor is charged to %d V and disconnected. A dielectric with κ = %d is then inserted. What is the new voltage?" % (C, V, kap),
                  V2, [V * kap, V, V / kap ** 2, V - kap], "V", "Q stays the same and C becomes κC, so V = Q/(κC) = V₀/κ = %s V." % num(V2))
    if k == 5:
        C, V, kap = R.randint(2, 20), R.randint(10, 100), R.choice([2, 3, 4, 5])
        Q = kap * C * V
        return nq("A %d μF capacitor stays connected to a %d V battery while a dielectric with κ = %d is inserted. What is the new charge?" % (C, V, kap),
                  Q, [C * V, C * V / kap, kap * kap * C * V, C * V + kap], "μC", "V stays the same and C becomes κC, so Q = κCV = %s μC." % num(Q))
    C, V = R.randint(2, 50), R.randint(6, 200)
    Q = C * V
    return nq("What charge is on a %d μF capacitor connected across %d V?" % (C, V), Q, [C / V, V / C, 0.5 * C * V, Q * 2], "μC", "Q = CV = %s μC." % num(Q))


def rc(R, lv):
    k = R.randrange(6)
    Rr = R.choice([1, 2, 5, 10, 20, 50, 100])
    C = R.choice([10, 20, 50, 100, 200, 500])
    tau = Rr * 1000 * C * 1e-6
    if k == 0:
        return nq("A %d kΩ resistor is in series with a %d μF capacitor. What is the time constant?" % (Rr, C),
                  tau, [Rr * C, Rr / C, C / Rr * 1e-3, tau * math.log(2)], "s", "τ = RC = %d × 10³ Ω × %d × 10⁻⁶ F = %s s." % (Rr, C, num(tau)))
    if k == 1:
        n = R.choice([1, 2, 3])
        f = 1 - math.exp(-n)
        return nq("An uncharged capacitor charges through a resistor from a battery. What percentage of its final charge does it have after %d time constant%s?" % (n, "" if n == 1 else "s"),
                  100 * f, [100 * math.exp(-n), 100 * n / 3, 50 * n, 100 * (1 - math.exp(-n - 1))], "%", "q = Q(1 − e^(−t/τ)) = Q(1 − e^(−%d)) = %s%% of Q." % (n, num(100 * f)))
    if k == 2:
        V = R.randint(6, 24)
        I = V / (Rr * 1000)
        return sq("A %d V battery charges an uncharged %d μF capacitor through a %d kΩ resistor. What is the current at the instant the switch closes?" % (V, C, Rr),
                  I, [V / (Rr * 1000 + C), V * C * 1e-6, I / math.e, V / Rr], "A", "At t = 0 the capacitor acts like a wire: I = V/R = %s A." % sci(I))
    if k == 3:
        t = tau * math.log(2)
        return nq("A capacitor discharges through a %d kΩ resistor; C = %d μF. How long until the charge is half its initial value?" % (Rr, C),
                  t, [tau, tau / 2, 2 * tau, tau * math.e / 2], "s", "q = Q₀e^(−t/τ) = Q₀/2 gives t = τ ln 2 = %s s." % num(t))
    if k == 4:
        V, R1, R2 = R.randint(6, 24), R.randint(1, 10), R.randint(1, 10)
        I = V / (R1 + R2)
        return item("A %d V battery, a %d Ω resistor, a %d Ω resistor and a capacitor are all in series. Long after the switch closes, what is the current?" % (V, R1, R2),
                    "0 A", [num(I) + " A", num(V / R1) + " A", num(V / R2) + " A"], "Once the capacitor is fully charged no current flows through it, so the current is 0.")
    V, R1, R2 = R.randint(6, 24), R.randint(2, 12), R.randint(2, 12)
    I = V / R1
    return nq("A %d V battery drives a %d Ω resistor in series with a parallel combination of a %d Ω resistor and a capacitor. What is the steady-state current from the battery?" % (V, R1, R2),
              V / (R1 + R2), [I, V / R2, V / (R1 + R2 / 2)], "A",
              "In steady state the capacitor branch carries no current, so I = V/(R₁ + R₂) = %s A." % num(V / (R1 + R2)))


def mag(R, lv):
    k = R.randrange(7)
    if k == 0:
        I, r = R.randint(1, 30), R.choice([0.01, 0.02, 0.05, 0.1, 0.2])
        B = MU * I / (2 * math.pi * r)
        return sq("A long straight wire carries %d A. What is the magnetic field %s m from it?" % (I, num(r)),
                  B, [MU * I / (2 * r), MU * I / r, MU * I / (4 * math.pi * r * r), B * 2], "T", "Ampère’s law: B = μ₀I/(2πr) = %s T." % sci(B))
    if k == 1:
        n, I = R.choice([500, 1000, 2000, 4000, 5000]), R.randint(1, 10)
        B = MU * n * I
        return sq("A long solenoid has %s turns per meter and carries %d A. What is the field inside?" % ("{:,}".format(n), I),
                  B, [MU * I / n, MU * n * I / (2 * math.pi), MU * n, B * 2], "T", "B = μ₀nI = %s T." % sci(B))
    if k == 2:
        I, Rr = R.randint(1, 20), R.choice([0.05, 0.1, 0.2, 0.5])
        B = MU * I / (2 * Rr)
        return sq("A circular loop of radius %s m carries %d A. What is the magnetic field at its center?" % (num(Rr), I),
                  B, [MU * I / (2 * math.pi * Rr), MU * I / Rr, MU * I * Rr / 2, B * math.pi], "T", "Biot–Savart gives B = μ₀I/(2R) at the center = %s T." % sci(B))
    if k == 3:
        I, L, B, th = R.randint(1, 20), R.choice([0.1, 0.2, 0.5, 1.0]), R.choice([0.05, 0.1, 0.2, 0.5]), R.choice([30, 60, 90])
        Fm = I * L * B * math.sin(math.radians(th))
        return nq("A %s m wire carrying %d A sits in a %s T field at %d° to the field. What is the magnetic force on it?" % (num(L), I, num(B), th),
                  Fm, [I * L * B * math.cos(math.radians(th)) or I * L * B / 3, I * B / L, I * L * B * 2 if th == 90 else I * L * B, Fm / 2], "N", "F = ILB sin θ = %s N." % num(Fm))
    if k == 4:
        I1, I2, d = R.randint(1, 20), R.randint(1, 20), R.choice([0.01, 0.02, 0.05, 0.1])
        f = MU * I1 * I2 / (2 * math.pi * d)
        return sq("Two long parallel wires %s m apart carry %d A and %d A in the same direction. What is the magnitude of the force per meter between them?" % (num(d), I1, I2),
                  f, [MU * I1 * I2 / (2 * d), MU * I1 * I2 / (2 * math.pi * d * d), f * 2], "N/m",
                  "F/L = μ₀I₁I₂/(2πd) = %s N/m; parallel currents attract." % sci(f))
    if k == 5:
        v, B = R.choice([1e5, 2e5, 5e5, 1e6, 2e6]), R.choice([0.01, 0.05, 0.1, 0.2, 0.5])
        m, q, nm = R.choice([(1.67e-27, 1.6e-19, "proton"), (9.11e-31, 1.6e-19, "electron"), (6.64e-27, 3.2e-19, "alpha particle")])
        r = m * v / (q * B)
        return sq("A%s %s moves at %s m/s perpendicular to a %s T magnetic field. What is the radius of its circular path?" % ("n" if nm[0] in "ae" else "", nm, sci(v), num(B)),
                  r, [q * B / (m * v), m * v * v / (q * B), m / (q * B), r * 2], "m", "qvB = mv²/r, so r = mv/(qB) = %s m." % sci(r))
    I, R0 = R.randint(1, 30), R.choice([0.002, 0.005, 0.01])
    r = R0 * R.choice([0.25, 0.5, 0.75])
    B = MU * I * r / (2 * math.pi * R0 * R0)
    return sq("A long wire of radius %s mm carries %d A spread uniformly over its cross section. What is B at %s mm from the axis (inside the wire)?" % (num(R0 * 1000), I, num(r * 1000)),
              B, [MU * I / (2 * math.pi * r), MU * I / (2 * math.pi * R0), MU * I * r * r / (2 * math.pi * R0 ** 3), B * 2], "T",
              "Ampère’s law with enclosed current I(r/R)²: B = μ₀Ir/(2πR²) = %s T." % sci(B))


def ind(R, lv):
    k = R.randrange(7)
    if k == 0:
        N, A, b = R.randint(10, 500), R.choice([0.01, 0.02, 0.05, 0.1]), R.choice([0.1, 0.2, 0.5, 1.0, 2.0])
        e = N * A * b
        return nq("A %d-turn coil of area %s m² sits perpendicular to a field B(t) = %st teslas. What emf is induced?" % (N, num(A), num(b)),
                  e, [A * b, N * b, N * A * b * 2, N * A], "V", "ε = −N dΦ/dt = −NA dB/dt, so |ε| = %d × %s × %s = %s V." % (N, num(A), num(b), num(e)))
    if k == 1:
        B, L, v = R.choice([0.1, 0.2, 0.5, 1.0]), R.choice([0.1, 0.2, 0.5, 1.0]), R.randint(1, 20)
        e = B * L * v
        return nq("A %s m conducting rod slides at %d m/s along rails, perpendicular to a %s T field. What emf is induced?" % (num(L), v, num(B)),
                  e, [B * v / L, B * L / v, B * L * v * v, e * 2], "V", "Motional emf: ε = BLv = %s V." % num(e))
    if k == 2:
        L, Rr = R.choice([0.01, 0.05, 0.1, 0.2, 0.5, 1.0]), R.choice([2, 5, 10, 20, 50])
        t = L / Rr
        return nq("An RL circuit has L = %s H and R = %d Ω. What is the time constant?" % (num(L), Rr),
                  t, [L * Rr, Rr / L, L / Rr * math.log(2), 2 * t], "s", "τ = L/R = %s s." % num(t))
    if k == 3:
        L, I = R.choice([0.01, 0.05, 0.1, 0.2, 0.5, 2.0]), R.randint(1, 10)
        U = 0.5 * L * I * I
        return nq("A %s H inductor carries %d A. How much energy is stored in its magnetic field?" % (num(L), I),
                  U, [L * I * I, L * I, 0.5 * L * I, U * 4], "J", "U = ½LI² = %s J." % num(U))
    if k == 4:
        L, C = R.choice([0.01, 0.05, 0.1, 0.5]), R.choice([1e-6, 2e-6, 5e-6, 1e-5, 1e-4])
        w = 1 / math.sqrt(L * C)
        return sq("An LC circuit has L = %s H and C = %s F. What is its angular frequency of oscillation?" % (num(L), sci(C)),
                  w, [math.sqrt(L * C), 1 / (L * C), w / (2 * math.pi), math.sqrt(L / C)], "rad/s", "ω = 1/√(LC) = %s rad/s." % sci(w))
    if k == 5:
        N, A, Bm, w = R.randint(20, 300), R.choice([0.01, 0.02, 0.05]), R.choice([0.1, 0.2, 0.5]), R.choice([50, 100, 200, 377])
        e = N * A * Bm * w
        return nq("A %d-turn coil of area %s m² rotates at %d rad/s in a %s T field. What is the peak emf?" % (N, num(A), w, num(Bm)),
                  e, [N * A * Bm, N * A * Bm * w / (2 * math.pi), A * Bm * w, e / math.sqrt(2)], "V", "Φ = NBA cos ωt, so ε_max = NBAω = %s V." % num(e))
    V, Rr, L = R.randint(6, 24), R.choice([2, 5, 10, 20]), R.choice([0.1, 0.5, 1.0])
    I = V / Rr * (1 - math.exp(-1))
    return nq("A %d V battery is switched into a series circuit with a %d Ω resistor and a %s H inductor. What is the current one time constant later?" % (V, Rr, num(L)),
              I, [V / Rr, V / Rr * math.exp(-1), V / Rr / 2, V * L / Rr], "A", "I = (V/R)(1 − e^(−t/τ)); at t = τ, I = 0.632 × %s = %s A." % (num(V / Rr), num(I)))


import re as _re
_WH = _re.compile(r"What is (the |its |their )?([^?]*)\?$")
_ALT = ["What is {0}{1}?", "Find {0}{1}.", "Calculate {0}{1}.", "Determine {0}{1}.", "Which value is closest to {0}{1}?"]


def wrap(mk):
    def f(R, lv):
        it = mk(R, lv)
        if it:
            m = _WH.search(it["q"])
            if m:
                it["q"] = it["q"][:m.start()] + R.choice(_ALT).format(m.group(1) or "", m.group(2))
        return it
    return f


MAKERS = {"pc_kin": kin, "pc_dyn": dyn, "pc_work": work, "pc_mom": mom, "pc_rot": rot, "pc_rot2": rot2, "pc_osc": osc,
          "pc_gauss": gauss, "pc_pot": pot, "pc_cap": cap, "pc_rc": rc, "pc_mag": mag, "pc_ind": ind}
MAKERS = {k: wrap(v) for k, v in MAKERS.items()}


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "c1": (body(["In AP Physics C, motion is described with calculus: <b>v = dx/dt</b> and <b>a = dv/dt</b>. Going the other way, displacement is the area under v(t): Δx = ∫v dt, and Δv = ∫a dt.",
                 "Constant-acceleration equations work only when a is constant. If x(t) or a(t) is a polynomial, differentiate or integrate instead.",
                 "With a drag force −bv, the speed approaches the <b>terminal speed</b> v_T = mg/b exponentially with time constant τ = m/b."],
                [("x(t) = 2t³ − 3t² + 4 (SI). Find a at t = 2 s.", ["v = 6t² − 6t", "a = 12t − 6"], "18 m/s²")],
                ["Using v = v₀ + at when the acceleration changes with time.", "Forgetting the initial velocity when integrating a(t).",
                 "Averaging two instantaneous velocities to get the average velocity; use Δx/Δt."]),
           _f(("What calculus does AP Physics C: Mechanics use?", "Derivatives and integrals of polynomial, exponential and trigonometric functions, and simple separable differential equations such as m dv/dt = mg − bv."),
              ("How is the average velocity found?", "Divide the displacement by the elapsed time: v_avg = Δx/Δt. It equals the average of the starting and ending velocities only when the acceleration is constant."))),
    "c2": (body(["Draw a free-body diagram for each object, then write <b>ΣF = ma</b> along each axis. Connected objects share the same acceleration.",
                 "Friction: f_k = μ_k N. On an incline, N = mg cos θ and the component of gravity along the slope is mg sin θ.",
                 "For circular motion the net inward force is <b>mv²/r</b>. If F depends on time, integrate: v = (1/m)∫F dt."],
                [("A 3 kg and a 5 kg mass hang over a light pulley. Find a.", ["a = (m₂ − m₁)g/(m₁ + m₂)", "= 2 × 9.8 / 8"], "2.45 m/s²")],
                ["Treating the tension as equal to mg when the masses accelerate.", "Using N = mg on an incline or in an accelerating elevator.",
                 "Adding a separate “centripetal force” to the free-body diagram."]),
           _f(("Is centripetal force a separate force?", "No. It is the name for the net inward force, supplied by tension, gravity, friction or the normal force."),
              ("What is terminal velocity?", "The constant speed at which drag balances weight, so the net force and the acceleration are zero."))),
    "c3": (body(["Work by a variable force is an integral: <b>W = ∫F dx</b>. For a spring, W = ½kx².",
                 "A conservative force comes from a potential energy: <b>F = −dU/dx</b>. Equilibrium is where dU/dx = 0; a minimum of U is stable, a maximum is unstable.",
                 "Power is the rate of doing work: P = dW/dt = Fv."],
                [("F(x) = 3x² N. Work from x = 0 to x = 2 m?", ["W = ∫₀² 3x² dx", "= x³ from 0 to 2"], "8 J")],
                ["Multiplying F by Δx when F changes with x.", "Getting the sign of F = −dU/dx wrong.", "Forgetting that work by friction turns mechanical energy into thermal energy."]),
           _f(("How do I find the force from a potential energy graph?", "The force is minus the slope of U(x): where U slopes upward, the force points toward smaller x."),
              ("When is mechanical energy conserved?", "When only conservative forces (gravity, springs) do work. Friction or applied forces change the total mechanical energy."))),
    "c4": (body(["Impulse is the area under the force–time graph: <b>J = ∫F dt = Δp</b>.",
                 "Momentum is conserved for a system when the net external force is zero. In a perfectly inelastic collision the objects stick together and kinetic energy is lost.",
                 "The center of mass of a continuous object is <b>x_cm = ∫x dm / ∫dm</b>; with linear density λ(x), dm = λ dx."],
                [("A rod from 0 to 2 m has λ = 3x kg/m. Find x_cm.", ["∫xλ dx = x³ → 8", "∫λ dx = 1.5x² → 6"], "1.33 m")],
                ["Conserving kinetic energy in an inelastic collision.", "Forgetting that momentum is a vector; directions matter.",
                 "Using the middle of a rod as the center of mass when its density is not uniform."]),
           _f(("What is conserved in an elastic collision?", "Both momentum and kinetic energy. In an inelastic collision only momentum is conserved."),
              ("How does a ballistic pendulum work?", "Momentum is conserved during the very short collision; then mechanical energy is conserved as the block swings up, so v = (m + M)√(2gh)/m."))),
    "c5": (body(["Torque is <b>τ = rF sin θ</b> and Newton’s second law for rotation is <b>Στ = Iα</b>.",
                 "Moment of inertia: I = Σmr² or ∫r² dm. Common results: rod about center ML²/12, about an end ML²/3, disk ½MR², hoop MR², solid sphere (2/5)MR².",
                 "The <b>parallel-axis theorem</b> moves the axis: I = I_cm + Md². A massive pulley has different tensions on its two sides."],
                [("A 2 kg rod is 3 m long. Find I about one end.", ["I_cm = (1/12)(2)(3²) = 1.5", "+ Md² = 2 × 1.5² = 4.5"], "6 kg·m²")],
                ["Using the same tension on both sides of a pulley that has mass.", "Forgetting the sin θ in the torque.", "Using the parallel-axis theorem from an axis that is not through the center of mass."]),
           _f(("Why does a hoop have a larger moment of inertia than a disk of the same mass?", "All of the hoop’s mass is at the largest radius, while much of the disk’s mass is near the axis."),
              ("How is rotational kinematics like linear kinematics?", "θ, ω and α play the roles of x, v and a, so ω = ω₀ + αt and θ = ω₀t + ½αt² when α is constant."))),
    "c6": (body(["A rolling object has translational and rotational kinetic energy: <b>K = ½Mv² + ½Iω²</b> with v = ωR when it rolls without slipping.",
                 "Angular momentum is <b>L = Iω</b> for a rigid body and <b>L = r × p</b> for a particle. With no net external torque, L is conserved.",
                 "Angular impulse equals the change in angular momentum: ∫τ dt = ΔL."],
                [("A solid sphere rolls from rest down a 7 m high ramp. Find v.", ["mgh = ½mv²(1 + 2/5)", "v = √(10gh/7)"], "9.9 m/s")],
                ["Forgetting rotational kinetic energy for a rolling object.", "Conserving kinetic energy when two disks lock together; only L is conserved.",
                 "Thinking a particle moving in a straight line has zero angular momentum."]),
           _f(("Which reaches the bottom of a ramp first, a hoop or a solid sphere?", "The solid sphere: a smaller fraction of its energy goes into rotation, so it moves faster."),
              ("Why does a skater spin faster with arms pulled in?", "Pulling in the arms lowers I; with no external torque, L = Iω stays constant, so ω increases."))),
    "c7": (body(["Simple harmonic motion has x(t) = <b>A cos(ωt + φ)</b>. Then v = −Aω sin(ωt + φ) and a = −ω²x.",
                 "For a spring, ω = √(k/m) and T = 2π√(m/k). For a physical pendulum, T = 2π√(I/(mgd)); a simple pendulum has T = 2π√(L/g).",
                 "Energy moves between kinetic and potential, and the total is ½kA²."],
                [("x(t) = 0.2 cos(5t) m. Find v_max.", ["v_max = Aω", "= 0.2 × 5"], "1 m/s")],
                ["Using degrees instead of radians inside cos(ωt).", "Thinking the period depends on the amplitude.", "Mixing up ω (rad/s) and f (Hz): ω = 2πf."]),
           _f(("Does the period of a mass on a spring depend on gravity?", "No. T = 2π√(m/k) for a horizontal or a vertical spring; gravity only shifts the equilibrium position."),
              ("Where is the speed greatest in SHM?", "At equilibrium (x = 0), where all the energy is kinetic; the acceleration is greatest at the turning points."))),
    "c8": (body(["Coulomb’s law: <b>F = kq₁q₂/r²</b>. The field of a point charge is E = kq/r², pointing away from positive charges.",
                 "<b>Gauss’s law</b>: the flux through any closed surface is Φ = q_enc/ε₀. Choose a surface where E is constant: a sphere, a cylinder or a pillbox.",
                 "Results: line of charge E = λ/(2πε₀r); infinite sheet E = σ/(2ε₀); inside a uniform solid sphere E = kQr/R³; inside a conductor E = 0."],
                [("A line carries 2 μC/m. Find E at 0.1 m.", ["E = λ/(2πε₀r)", "= 2 × 10⁻⁶ / (2π × 8.85 × 10⁻¹² × 0.1)"], "3.6 × 10⁵ N/C")],
                ["Using the total charge instead of the enclosed charge.", "Thinking flux depends on the shape or size of the closed surface.", "Using E = kq/r² inside a charged solid sphere."]),
           _f(("When is Gauss’s law useful for finding E?", "When the charge has high symmetry (spherical, cylindrical or planar) so E is constant over the Gaussian surface."),
              ("Why is the field zero inside a conductor?", "In electrostatic equilibrium free charges move until the field inside is zero; any net charge sits on the surface."))),
    "c9": (body(["Electric potential is energy per charge: <b>V = kq/r</b> for a point charge, and potentials of several charges simply add (they are scalars).",
                 "The field is the negative gradient of the potential: <b>E = −dV/dx</b>, and ΔV = −∫E·dl. In a uniform field, |ΔV| = Ed.",
                 "Work to move a charge slowly is W = qΔV; the potential energy of two charges is U = kq₁q₂/r."],
                [("V(x) = 4x² V. Find |E| at x = 3 m.", ["E = −dV/dx = −8x", "at x = 3"], "24 V/m")],
                ["Adding potentials as vectors.", "Forgetting the minus sign: E points from high to low potential.", "Using 1/r² for potential instead of 1/r."]),
           _f(("Can the potential be zero where the field is not?", "Yes. Midway between equal and opposite charges V = 0, but the field is not zero."),
              ("What is an equipotential surface?", "A surface where V is the same everywhere; the field is perpendicular to it, and no work is done moving a charge along it."))),
    "c10": (body(["Capacitance is <b>C = Q/V</b>; for parallel plates, C = ε₀A/d, and a dielectric multiplies it by κ.",
                  "In parallel, capacitances add; in series, 1/C = 1/C₁ + 1/C₂. Stored energy is <b>U = ½CV² = Q²/(2C)</b>.",
                  "If the capacitor is disconnected, Q stays fixed; if it stays connected to a battery, V stays fixed."],
                 [("6 μF and 3 μF are in series. Find C.", ["1/C = 1/6 + 1/3", "= 1/2"], "2 μF")],
                 ["Using the series rule for parallel capacitors (it is the opposite of resistors).", "Keeping V fixed after the battery is disconnected.",
                  "Forgetting that a dielectric lowers the voltage of an isolated capacitor."]),
            _f(("What does a dielectric do?", "Its molecules polarize and reduce the field between the plates, so the capacitance increases by the factor κ."),
               ("Where is the charge on a conductor?", "On its outer surface; inside a conductor in equilibrium there is no net charge and no field."))),
    "c11": (body(["Use <b>Kirchhoff’s rules</b>: currents into a junction equal currents out, and voltage changes around any loop add to zero.",
                  "An RC circuit charges as q = Q(1 − e^(−t/τ)) and discharges as q = Q₀e^(−t/τ) with <b>τ = RC</b>.",
                  "Just after the switch closes an uncharged capacitor acts like a wire; after a long time it acts like a break in the circuit."],
                 [("R = 10 kΩ, C = 100 μF. Find τ.", ["τ = RC", "= 10⁴ × 10⁻⁴"], "1 s")],
                 ["Using kΩ and μF without converting to Ω and F.", "Thinking a charged capacitor still carries current in steady state.", "Taking 1 time constant as the time to fully charge (it reaches 63%)."]),
            _f(("What does the time constant mean?", "After one τ a charging capacitor reaches about 63% of its final charge; a discharging one falls to about 37%."),
               ("How does resistance depend on the wire?", "R = ρL/A: longer wires have more resistance and thicker wires have less."))),
    "c12": (body(["A moving charge feels <b>F = qv × B</b>; a wire feels F = IL × B. The force is perpendicular to both v and B, so it does no work.",
                  "Currents make fields. <b>Ampère’s law</b> gives B = μ₀I/(2πr) near a long wire and B = μ₀nI inside a long solenoid; the <b>Biot–Savart law</b> gives B = μ₀I/(2R) at the center of a loop.",
                  "A charged particle in a uniform field moves in a circle of radius r = mv/(qB)."],
                 [("A wire carries 10 A. Find B at 0.05 m.", ["B = μ₀I/(2πr)", "= 4π × 10⁻⁷ × 10 / (2π × 0.05)"], "4 × 10⁻⁵ T")],
                 ["Using the right-hand rule for negative charges without reversing.", "Thinking the magnetic force changes a particle’s speed.", "Mixing up the loop formula μ₀I/(2R) with the wire formula μ₀I/(2πr)."]),
            _f(("Why do parallel currents attract?", "Each wire sits in the other’s field; the right-hand rule shows the force on each points toward the other."),
               ("How is Ampère’s law like Gauss’s law?", "Both use symmetry: Ampère relates the line integral of B around a loop to the enclosed current, ∮B·dl = μ₀I_enc."))),
    "c13": (body(["Magnetic flux is <b>Φ = ∫B·dA</b> (BA cos θ for a uniform field). <b>Faraday’s law</b>: ε = −N dΦ/dt.",
                  "<b>Lenz’s law</b>: the induced current opposes the change in flux. A rod moving along rails has motional emf ε = BLv.",
                  "An inductor resists changes in current: ε = −L dI/dt. An RL circuit has τ = L/R, stored energy ½LI², and an LC circuit oscillates with ω = 1/√(LC)."],
                 [("A 50-turn coil of 0.02 m² sits in B = 0.4t T. Find ε.", ["ε = NA dB/dt", "= 50 × 0.02 × 0.4"], "0.4 V")],
                 ["Thinking a large constant flux induces an emf; only a changing flux does.", "Getting the direction from Lenz’s law backward.", "Using τ = RL instead of L/R."]),
            _f(("What does Lenz’s law say?", "The induced emf drives a current whose magnetic field opposes the change in flux that caused it."),
               ("How does an inductor behave in a circuit?", "Just after a switch closes it blocks sudden changes in current, acting like an open circuit; after a long time it acts like a wire."))),
}
