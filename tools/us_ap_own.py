# -*- coding: utf-8 -*-
"""Own question makers for the AP practice (us_ap.py). Each maker(R, lv) returns {"q", "c", "a", "e"} or None.
lv in [0, 1): 0 = starter, 1 = exam level."""
import math
from fractions import Fraction as F

G = 9.8


def num(x, sig=3):
    """number with 3 significant figures, commas, − for negatives"""
    if isinstance(x, F):
        x = float(x)
    if x == 0:
        return "0"
    neg = x < 0
    x = abs(x)
    d = sig - 1 - int(math.floor(math.log10(x)))
    v = round(x, d)
    if d <= 0:
        s = "{:,}".format(int(round(v)))
    else:
        s = ("%." + str(d) + "f") % v
        if "." in s:
            s = s.rstrip("0").rstrip(".")
        ip, _, fp = s.partition(".")
        s = "{:,}".format(int(ip)) + ("." + fp if fp else "")
    return ("−" if neg else "") + s


def item(q, ans, wrong, e):
    seen, c = {ans}, [ans]
    for w in wrong:
        if w and w not in seen:
            seen.add(w)
            c.append(w)
        if len(c) == 4:
            break
    if len(c) < 4:
        return None
    return {"q": q, "c": c, "a": 0, "e": e}


def nq(q, v, wrongs, unit, e):
    """numeric answer; wrongs are values"""
    u = (" " + unit) if unit and unit not in ("%", "°") else (unit or "")
    a = num(v) + u
    ws = [num(w) + u for w in wrongs if w is not None and w > 0 and num(w) != num(v)]
    return item(q, a, ws, e)


def bank(rows):
    """rows: (question, answer, [wrongs], explanation) → maker that picks one row and shuffles the wrongs"""
    def mk(R, lv):
        q, a, w, e = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, e)
    return mk


def pick(R, *makers):
    return R.choice(makers)


# ------------------------------------------------------------------ AP Physics 1
OBJ = ["wheel", "disk", "fan blade", "turntable", "grinding wheel", "merry-go-round", "bicycle wheel", "flywheel"]


def rot_kin(R, lv):
    k = R.randrange(6)
    o = R.choice(OBJ)
    if k == 0:
        w0, a, t = R.randint(0, 12), R.randint(1, 9), R.randint(2, 10)
        w = w0 + a * t
        return nq("A %s starts at %d rad/s and speeds up with a constant angular acceleration of %d rad/s². What is its angular velocity after %d s?" % (o, w0, a, t),
                  w, [a * t, w0 + a, w0 * t + a, w + w0], "rad/s", "ω = ω₀ + αt = %d + %d × %d = %d rad/s." % (w0, a, t, w))
    if k == 1:
        a, t = R.randint(2, 8), R.randint(2, 9)
        th = F(1, 2) * a * t * t
        return nq("A %s starts from rest and has a constant angular acceleration of %d rad/s². Through what angle does it turn in %d s?" % (o, a, t),
                  th, [a * t * t, a * t, F(a * t, 2), th / 2], "rad", "θ = ½αt² = ½ × %d × %d² = %s rad." % (a, t, num(th)))
    if k == 2:
        r, w = R.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 1.2, 1.5]), R.randint(3, 20)
        v = r * w
        return nq("A point on the rim of a %s of radius %s m moves with angular velocity %d rad/s. What is its linear speed?" % (o, num(r), w),
                  v, [w / r, r * w * w, 2 * math.pi * r * w, w], "m/s", "v = rω = %s × %d = %s m/s." % (num(r), w, num(v)))
    if k == 3:
        rpm = R.choice([30, 45, 60, 90, 120, 150, 180, 240, 300, 600])
        w = rpm * 2 * math.pi / 60
        return nq("A %s turns at %d revolutions per minute. What is its angular velocity?" % (o, rpm),
                  w, [rpm / 60, rpm * 2 * math.pi, rpm / (2 * math.pi), w * 2], "rad/s", "ω = %d × 2π / 60 = %s rad/s." % (rpm, num(w)))
    if k == 4:
        w0, w1, t = R.randint(10, 40), R.randint(0, 9), R.randint(2, 8)
        a = F(w1 - w0, t)
        return nq("A %s slows from %d rad/s to %d rad/s in %d s. What is the magnitude of its angular acceleration?" % (o, w0, w1, t),
                  abs(a), [F(w0 + w1, t), F(w0, t), abs(a) * t, F(w0 - w1, 2 * t)], "rad/s²",
                  "α = (ω − ω₀)/t = (%d − %d)/%d, so the magnitude is %s rad/s²." % (w1, w0, t, num(abs(a))))
    r, a = R.choice([0.1, 0.2, 0.25, 0.4, 0.5]), R.randint(2, 12)
    return nq("A %s of radius %s m has an angular acceleration of %d rad/s². What is the tangential acceleration of a point on its rim?" % (o, num(r), a),
              r * a, [a / r, r * a * a, a, 2 * r * a], "m/s²", "aₜ = rα = %s × %d = %s m/s²." % (num(r), a, num(r * a)))


TORQUE_C = bank([
    ("Where should you push on a door to open it with the smallest force?", "at the edge farthest from the hinges",
     ["next to the hinges", "at the center of the door", "it makes no difference"], "Torque = rF; a larger r needs a smaller F for the same torque."),
    ("A net torque on an object causes", "an angular acceleration", ["a constant angular velocity", "zero rotational inertia", "a decrease in mass"],
     "Newton’s second law for rotation: τ_net = Iα."),
    ("An object is in rotational equilibrium when", "the net torque on it is zero", ["it is not moving", "the net force on it is zero", "all forces act at its center"],
     "Rotational equilibrium needs zero net torque (the angular velocity is constant)."),
    ("Which change increases the rotational inertia of a spinning skater?", "stretching her arms out",
     ["pulling her arms in", "spinning faster", "spinning slower"], "Rotational inertia grows when mass is farther from the axis."),
    ("For the same force, which gives the largest torque about a bolt?", "a long wrench, force perpendicular to it",
     ["a short wrench, force perpendicular to it", "a long wrench, force along its length", "a short wrench, force along its length"],
     "τ = rF sin θ is largest for large r and θ = 90°."),
    ("A force acts along a line through the axis of rotation. Its torque is", "zero", ["maximum", "equal to the force", "equal to the force times the radius"],
     "The lever arm is zero, so τ = 0."),
    ("Two children balance on a seesaw. The heavier child must sit", "closer to the pivot", ["farther from the pivot", "at the same distance as the lighter child", "at the pivot"],
     "Balanced torques: m₁r₁ = m₂r₂, so the larger mass has the smaller lever arm."),
    ("Which object has the greatest rotational inertia about its central axis (same mass and radius)?", "a hoop",
     ["a solid disk", "a solid sphere", "a hollow sphere"], "A hoop has all its mass at the rim: I = MR²."),
    ("The SI unit of torque is", "N·m", ["N/m", "J/s", "kg·m/s"], "Torque = force × lever arm, so N·m (not written as joules)."),
    ("A solid disk and a hoop of the same mass and radius get the same net torque. Which has the larger angular acceleration?", "the solid disk",
     ["the hoop", "both the same", "neither accelerates"], "α = τ/I and the disk has the smaller I (½MR² < MR²)."),
])


def torque(R, lv):
    k = R.randrange(6)
    if k == 0:
        return TORQUE_C(R, lv)
    if k == 1:
        r, f, th = R.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.8, 1.2]), R.randint(10, 90), R.choice([30, 45, 60, 90])
        t = r * f * math.sin(math.radians(th))
        return nq("A %d N force is applied %s m from a pivot at %d° to the lever arm. What is the torque?" % (f, num(r), th),
                  t, [r * f, r * f * math.cos(math.radians(th)), f / r, t * 2], "N·m", "τ = rF sin θ = %s × %d × sin %d° = %s N·m." % (num(r), f, th, num(t)))
    if k == 2:
        m1, r1 = R.randint(20, 60), R.choice([1.0, 1.2, 1.5, 2.0])
        m2 = R.randint(25, 70)
        if m2 == m1:
            return None
        r2 = m1 * r1 / m2
        return nq("A %d kg child sits %s m from the pivot of a seesaw. How far from the pivot must a %d kg child sit on the other side to balance it?" % (m1, num(r1), m2),
                  r2, [m2 * r1 / m1, r1, r1 * (m1 + m2) / m2, r2 / 2], "m", "m₁r₁ = m₂r₂, so r₂ = %d × %s / %d = %s m." % (m1, num(r1), m2, num(r2)))
    if k == 3:
        I, t = R.choice([0.5, 1.2, 2.0, 2.5, 4.0, 6.0, 8.0]), R.randint(2, 30)
        return nq("A net torque of %d N·m acts on a wheel with rotational inertia %s kg·m². What is its angular acceleration?" % (t, num(I)),
                  t / I, [t * I, I / t, t / (2 * I), t / I + I], "rad/s²", "α = τ/I = %d / %s = %s rad/s²." % (t, num(I), num(t / I)))
    if k == 4:
        M, R_ = R.randint(2, 20), R.choice([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
        shape, c, name = R.choice([("solid disk", 0.5, "½MR²"), ("hoop", 1.0, "MR²"), ("solid sphere", 0.4, "⅖MR²"), ("thin rod about its center", None, "")])
        if c is None:
            L = R.choice([0.5, 1.0, 1.2, 1.5, 2.0])
            I = M * L * L / 12
            return nq("What is the rotational inertia of a thin %d kg rod %s m long rotating about its center?" % (M, num(L)),
                      I, [M * L * L / 3, M * L * L, M * L * L / 2, M * L / 12], "kg·m²", "I = ML²/12 = %d × %s² / 12 = %s kg·m²." % (M, num(L), num(I)))
        I = c * M * R_ * R_
        others = [x * M * R_ * R_ for x in (0.5, 1.0, 0.4, 0.4 * 5 / 3) if x != c] + [c * M * R_]
        return nq("What is the rotational inertia of a %d kg %s of radius %s m about its central axis?" % (M, shape, num(R_)),
                  I, others, "kg·m²", "I = %s = %s kg·m²." % (name, num(I)))
    m, d, L = R.randint(2, 12), R.choice([0.5, 1.0, 1.5]), R.choice([2.0, 3.0, 4.0])
    W = m * G
    t = W * d
    return nq("A %d kg mass hangs %s m from the pivot of a horizontal beam. What torque does its weight exert about the pivot? (g = 9.8 m/s²)" % (m, num(d)),
              t, [m * d, W / d, W * L, t / 2], "N·m", "τ = mgd = %d × 9.8 × %s = %s N·m." % (m, num(d), num(t)))


SHAPES = [("solid sphere", F(2, 5)), ("solid cylinder", F(1, 2)), ("hoop", F(1)), ("hollow sphere", F(2, 3))]


def rot_energy(R, lv):
    k = R.randrange(5)
    if k == 0:
        I, w = R.choice([0.2, 0.5, 1.2, 2.0, 3.0, 4.5]), R.randint(2, 20)
        ke = 0.5 * I * w * w
        return nq("A wheel with rotational inertia %s kg·m² spins at %d rad/s. What is its rotational kinetic energy?" % (num(I), w),
                  ke, [I * w * w, 0.5 * I * w, I * w, ke / 2], "J", "K = ½Iω² = ½ × %s × %d² = %s J." % (num(I), w, num(ke)))
    if k == 1:
        sh, c = R.choice(SHAPES)
        h = R.choice([0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
        v = math.sqrt(2 * G * h / (1 + float(c)))
        return nq("A %s rolls without slipping from rest down a ramp of vertical height %s m. What is its speed at the bottom? (g = 9.8 m/s²)" % (sh, num(h)),
                  v, [math.sqrt(2 * G * h), math.sqrt(G * h), 2 * G * h / (1 + float(c)), math.sqrt(2 * G * h * (1 + float(c)))], "m/s",
                  "mgh = ½mv² + ½Iω² with I = %s MR², so v = √(2gh/(1 + %s)) = %s m/s." % (str(c), str(c), num(v)))
    if k == 2:
        return bank([
            ("A hoop, a solid cylinder and a solid sphere roll from rest down the same ramp. Which reaches the bottom first?", "the solid sphere",
             ["the hoop", "the solid cylinder", "all at the same time"], "The sphere has the smallest I/(MR²), so the largest fraction of energy goes to translation."),
            ("A ball rolls without slipping. Compared with sliding without friction down the same ramp, its speed at the bottom is", "smaller",
             ["larger", "the same", "zero"], "Some energy becomes rotational kinetic energy."),
            ("When a rolling object goes down a ramp, its gravitational potential energy becomes", "translational and rotational kinetic energy",
             ["only translational kinetic energy", "only rotational kinetic energy", "thermal energy only"], "For rolling, K = ½mv² + ½Iω²."),
            ("Doubling the angular velocity of a flywheel multiplies its rotational kinetic energy by", "4", ["2", "8", "½"], "K = ½Iω², so K ∝ ω²."),
            ("Which quantity is the rotational analog of mass?", "rotational inertia", ["torque", "angular momentum", "angular velocity"], "I plays the role of m: τ = Iα and K = ½Iω²."),
            ("Work done by a constant torque τ through angle θ is", "τθ", ["τ/θ", "½τθ²", "τω"], "W = τΔθ, like W = Fd."),
        ])(R, lv)
    if k == 3:
        t, th = R.randint(5, 60), R.choice([2, 3, 4, 5, 6, 8, 10, 12])
        return nq("A constant torque of %d N·m turns a wheel through %d rad. How much work does it do?" % (t, th),
                  t * th, [F(t, th), F(t * th, 2), t * th * 2, t + th], "J", "W = τθ = %d × %d = %d J." % (t, th, t * th))
    m, v, sh_c = R.randint(1, 10), R.randint(2, 8), R.choice(SHAPES)
    sh, c = sh_c
    kt = 0.5 * m * v * v
    kr = kt * float(c)
    return nq("A %d kg %s rolls without slipping at %d m/s. What is its rotational kinetic energy?" % (m, sh, v),
              kr, [kt, kt + kr, kt * (1 - float(c)), 2 * kr], "J", "K_rot = ½Iω² = %s × ½mv² = %s × %s = %s J." % (str(c), str(c), num(kt), num(kr)))


def ang_mom(R, lv):
    k = R.randrange(4)
    if k == 0:
        I, w = R.choice([0.5, 1.5, 2.0, 3.5, 4.0, 6.0]), R.randint(2, 15)
        return nq("A disk with rotational inertia %s kg·m² spins at %d rad/s. What is its angular momentum?" % (num(I), w),
                  I * w, [0.5 * I * w * w, I / w, I * w * w, 2 * I * w], "kg·m²/s", "L = Iω = %s × %d = %s kg·m²/s." % (num(I), w, num(I * w)))
    if k == 1:
        I1, w1 = R.choice([2.0, 2.4, 3.0, 4.0, 5.0]), R.randint(2, 8)
        I2 = R.choice([0.8, 1.0, 1.2, 1.5, 1.6])
        if I2 >= I1:
            return None
        w2 = I1 * w1 / I2
        return nq("A skater spins at %d rad/s with rotational inertia %s kg·m². She pulls in her arms so her rotational inertia becomes %s kg·m². What is her new angular velocity?" % (w1, num(I1), num(I2)),
                  w2, [I2 * w1 / I1, w1, w1 * (I1 - I2), w2 / 2], "rad/s", "Angular momentum is conserved: I₁ω₁ = I₂ω₂, so ω₂ = %s × %d / %s = %s rad/s." % (num(I1), w1, num(I2), num(w2)))
    if k == 2:
        m, v, r = R.randint(1, 8), R.randint(2, 12), R.choice([0.5, 1.0, 1.5, 2.0, 3.0])
        return nq("A %d kg ball moves at %d m/s in a circle of radius %s m. What is its angular momentum about the center?" % (m, v, num(r)),
                  m * v * r, [m * v / r, m * v * v * r, 0.5 * m * v * v, m * r], "kg·m²/s", "L = mvr = %d × %d × %s = %s kg·m²/s." % (m, v, num(r), num(m * v * r)))
    return bank([
        ("A spinning skater pulls in her arms. What happens to her angular velocity?", "it increases", ["it decreases", "it stays the same", "it becomes zero"],
         "L = Iω is conserved and I decreases, so ω increases."),
        ("Angular momentum of a system is conserved when", "the net external torque is zero", ["the net force is zero", "no work is done", "the system is at rest"],
         "Only an external torque changes angular momentum."),
        ("A planet is closest to the Sun. Compared with when it is farthest, its speed is", "greater", ["smaller", "the same", "zero"],
         "Angular momentum mvr is conserved, so smaller r means larger v."),
        ("A skater pulls in her arms and spins faster. Her rotational kinetic energy", "increases", ["decreases", "stays the same", "becomes zero"],
         "K = L²/(2I); L is constant and I decreases, so K increases (she does work pulling in)."),
        ("Angular impulse equals", "the change in angular momentum", ["the change in kinetic energy", "torque divided by time", "force times distance"],
         "τΔt = ΔL."),
        ("A diver tucks during a somersault in order to", "decrease rotational inertia and spin faster", ["increase rotational inertia and spin faster", "decrease angular momentum", "increase gravity"],
         "Tucking brings mass closer to the axis, so I decreases and ω increases."),
    ])(R, lv)


def shm(R, lv):
    k = R.randrange(7)
    if k == 0:
        m, kk = R.choice([0.2, 0.25, 0.4, 0.5, 0.8, 1.0, 1.5, 2.0]), R.choice([10, 20, 40, 50, 80, 100, 200])
        T = 2 * math.pi * math.sqrt(m / kk)
        return nq("A %s kg mass oscillates on a spring with spring constant %d N/m. What is the period?" % (num(m), kk),
                  T, [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk, T / 2], "s",
                  "T = 2π√(m/k) = 2π√(%s/%d) = %s s." % (num(m), kk, num(T)))
    if k == 1:
        L = R.choice([0.25, 0.5, 0.8, 1.0, 1.5, 2.0, 2.5, 4.0])
        T = 2 * math.pi * math.sqrt(L / G)
        return nq("What is the period of a simple pendulum %s m long? (g = 9.8 m/s²)" % num(L),
                  T, [2 * math.pi * math.sqrt(G / L), math.sqrt(L / G), 2 * math.pi * L / G, T * 2], "s", "T = 2π√(L/g) = 2π√(%s/9.8) = %s s." % (num(L), num(T)))
    if k == 2:
        T = R.choice([0.2, 0.25, 0.4, 0.5, 0.8, 1.25, 2.0, 2.5, 4.0])
        return nq("An oscillator has a period of %s s. What is its frequency?" % num(T),
                  1 / T, [T, 2 * math.pi / T, 1 / (2 * T), 2 / T], "Hz", "f = 1/T = 1/%s = %s Hz." % (num(T), num(1 / T)))
    if k == 3:
        kk, A = R.choice([20, 40, 50, 80, 100, 150, 200, 400]), R.choice([0.02, 0.04, 0.05, 0.08, 0.1, 0.12, 0.15, 0.2])
        E = 0.5 * kk * A * A
        return nq("A spring with k = %d N/m oscillates with amplitude %s m. What is the total mechanical energy?" % (kk, num(A)),
                  E, [kk * A * A, 0.5 * kk * A, kk * A, E / 2], "J", "E = ½kA² = ½ × %d × %s² = %s J." % (kk, num(A), num(E)))
    if k == 4:
        kk, m, A = R.choice([20, 50, 80, 100, 200]), R.choice([0.2, 0.5, 0.8, 1.0, 2.0]), R.choice([0.05, 0.1, 0.15, 0.2])
        v = A * math.sqrt(kk / m)
        return nq("A %s kg mass on a spring (k = %d N/m) oscillates with amplitude %s m. What is its maximum speed?" % (num(m), kk, num(A)),
                  v, [A * kk / m, A * math.sqrt(m / kk), math.sqrt(kk / m), v * v], "m/s", "v_max = Aω = A√(k/m) = %s × √(%d/%s) = %s m/s." % (num(A), kk, num(m), num(v)))
    if k == 5:
        f = R.choice([2, 3, 4, 9, F(1, 4), F(1, 2)])
        what = R.choice(["mass", "spring constant"])
        if what == "mass":
            q = "The mass on a spring is multiplied by %s. By what factor does the period change?" % num(f)
            ans = math.sqrt(f)
        else:
            q = "The spring constant is multiplied by %s (same mass). By what factor does the period change?" % num(f)
            ans = 1 / math.sqrt(f)
        return nq(q, ans, [float(f), 1 / float(f), 1.0, 1 / ans], "", "T = 2π√(m/k), so T changes by a factor of %s." % num(ans))
    return bank([
        ("In simple harmonic motion, the restoring force is", "proportional to the displacement and opposite to it",
         ["constant", "proportional to the velocity", "zero at the ends"], "F = −kx."),
        ("Where is the speed of an oscillating mass on a spring greatest?", "at the equilibrium position", ["at maximum displacement", "halfway to the end", "it is the same everywhere"],
         "All the energy is kinetic at x = 0."),
        ("Where is the acceleration of an oscillating mass greatest?", "at maximum displacement", ["at the equilibrium position", "halfway to the end", "it is zero everywhere"],
         "a = −(k/m)x is largest when |x| is largest."),
        ("Increasing the amplitude of a pendulum (small angles) changes its period", "very little: the period stays about the same",
         ["by doubling it", "by halving it", "to zero"], "For small angles T = 2π√(L/g) does not depend on amplitude."),
        ("A pendulum is taken to the Moon, where g is smaller. Its period", "increases", ["decreases", "stays the same", "becomes zero"], "T = 2π√(L/g)."),
        ("Which change does NOT change the period of a mass–spring system?", "a larger amplitude", ["a larger mass", "a stiffer spring", "a smaller mass"],
         "T = 2π√(m/k) does not depend on amplitude."),
        ("At the end points of a mass–spring oscillation, the energy is", "all elastic potential energy", ["all kinetic energy", "half kinetic and half potential", "zero"],
         "The mass is momentarily at rest, so K = 0."),
    ])(R, lv)


FLUID_C = bank([
    ("A block floats in water. The buoyant force on it is", "equal to its weight", ["greater than its weight", "less than its weight", "zero"],
     "A floating object is in equilibrium: F_b = mg."),
    ("Archimedes’ principle says the buoyant force equals", "the weight of the fluid displaced", ["the weight of the object", "the volume of the object", "the pressure at the bottom"],
     "F_b = ρ_fluid V_displaced g."),
    ("Pressure in a liquid at rest increases with", "depth", ["the width of the container", "the shape of the container", "the area of the bottom"],
     "P = P₀ + ρgh depends only on depth."),
    ("Water flows from a wide pipe into a narrow pipe. In the narrow pipe its speed is", "greater", ["smaller", "the same", "zero"],
     "Continuity: A₁v₁ = A₂v₂."),
    ("Where a fluid flows faster (same height), its pressure is", "lower", ["higher", "the same", "always zero"], "Bernoulli: P + ½ρv² is constant."),
    ("A hydraulic lift works because", "pressure is transmitted equally through the fluid", ["the fluid is compressed", "energy is created", "the fluid is lighter than air"],
     "Pascal’s principle: F₁/A₁ = F₂/A₂."),
    ("An object denser than water placed in water will", "sink", ["float", "float half-submerged", "rise"], "It displaces less weight of water than its own weight."),
    ("The SI unit of pressure is the", "pascal (N/m²)", ["newton (kg·m/s²)", "joule (N·m)", "watt (J/s)"], "1 Pa = 1 N/m²."),
    ("A ship floats lower in fresh water than in seawater because fresh water", "is less dense", ["is more dense", "has more salt", "has higher pressure"],
     "It must displace a larger volume of the less dense water."),
    ("Absolute pressure equals gauge pressure plus", "atmospheric pressure", ["zero", "the density", "ρgh"], "P_abs = P_gauge + P_atm."),
])
FLU = [("water", 1000), ("seawater", 1030), ("oil", 900), ("glycerin", 1260)]


def fluids(R, lv):
    k = R.randrange(8)
    if k == 0:
        return FLUID_C(R, lv)
    if k == 1:
        m, V = R.choice([0.5, 1.2, 2.7, 4.0, 7.8, 11.3, 19.3]), R.choice([0.001, 0.002, 0.0005, 0.004])
        return nq("A %s kg block has a volume of %s m³. What is its density?" % (num(m), num(V)), m / V, [V / m, m * V, m / V / 10, m / V * 2], "kg/m³",
                  "ρ = m/V = %s / %s = %s kg/m³." % (num(m), num(V), num(m / V)))
    if k == 2:
        fl, rho = R.choice(FLU)
        h = R.choice([2, 5, 8, 10, 12, 15, 20, 30, 50])
        P = rho * G * h
        return nq("What is the gauge pressure %d m below the surface of %s (density %s kg/m³)? (g = 9.8 m/s²)" % (h, fl, num(rho, 4)),
                  P, [rho * h, P + 101000, rho * G / h, P / 2], "Pa", "P = ρgh = %s × 9.8 × %d = %s Pa." % (num(rho, 4), h, num(P)))
    if k == 3:
        fl, rho = R.choice(FLU)
        V = R.choice([0.001, 0.002, 0.005, 0.01, 0.02, 0.05])
        Fb = rho * V * G
        return nq("An object of volume %s m³ is fully submerged in %s (density %s kg/m³). What is the buoyant force? (g = 9.8 m/s²)" % (num(V), fl, num(rho, 4)),
                  Fb, [rho * V, rho * G, Fb * 2, V * G], "N", "F_b = ρVg = %s × %s × 9.8 = %s N." % (num(rho, 4), num(V), num(Fb)))
    if k == 4:
        rho_o = R.choice([200, 300, 400, 500, 600, 700, 800, 900])
        fl, rho = R.choice(FLU[:2])
        frac = rho_o / rho * 100
        return nq("A block of density %d kg/m³ floats in %s (%s kg/m³). What percentage of its volume is below the surface?" % (rho_o, fl, num(rho, 4)),
                  frac, [100 - frac, rho / rho_o * 100, 50, frac / 2], "%", "Fraction submerged = ρ_object/ρ_fluid = %d/%s = %s%%." % (rho_o, num(rho, 4), num(frac)))
    if k == 5:
        A1, v1 = R.choice([0.02, 0.05, 0.1, 0.2]), R.choice([1, 2, 3, 4])
        r = R.choice([2, 3, 4, 5])
        A2 = A1 / r
        v2 = v1 * r
        return nq("Water flows at %d m/s through a pipe of cross-sectional area %s m². The pipe narrows to %s m². What is the speed in the narrow part?" % (v1, num(A1), num(A2)),
                  v2, [v1 / r, v1, v1 * r * r, v2 + v1], "m/s", "A₁v₁ = A₂v₂, so v₂ = %s × %d / %s = %s m/s." % (num(A1), v1, num(A2), num(v2)))
    if k == 6:
        F1, A1, A2 = R.randint(50, 400), R.choice([0.01, 0.02, 0.05]), R.choice([0.5, 1.0, 2.0])
        F2 = F1 * A2 / A1
        return nq("In a hydraulic lift, a %d N force pushes on a piston of area %s m². What force acts on the output piston of area %s m²?" % (F1, num(A1), num(A2)),
                  F2, [F1 * A1 / A2, F1, F1 * (A2 - A1), F2 / 10], "N", "F₁/A₁ = F₂/A₂, so F₂ = %d × %s / %s = %s N." % (F1, num(A2), num(A1), num(F2)))
    v1, v2 = R.randint(1, 4), R.randint(5, 10)
    dP = 0.5 * 1000 * (v2 * v2 - v1 * v1)
    return nq("Water speeds up from %d m/s to %d m/s in a horizontal pipe. By how much does the pressure drop? (ρ = 1,000 kg/m³)" % (v1, v2),
              dP, [0.5 * 1000 * (v2 - v1) ** 2, 1000 * (v2 * v2 - v1 * v1), 0.5 * 1000 * v2 * v2, dP / 10], "Pa",
              "Bernoulli: ΔP = ½ρ(v₂² − v₁²) = ½ × 1,000 × (%d² − %d²) = %s Pa." % (v2, v1, num(dP)))


# ------------------------------------------------------------------ AP Environmental Science
AIR_ROWS = [
    ("sulfur dioxide (SO₂)", "burning coal", "primary"), ("nitrogen oxides (NOₓ)", "vehicle exhaust and power plants", "primary"),
    ("carbon monoxide (CO)", "incomplete combustion", "primary"), ("particulate matter (PM2.5)", "burning fuels, wildfires and dust", "primary"),
    ("tropospheric ozone (O₃)", "sunlight reacting with NOₓ and VOCs", "secondary"), ("sulfuric acid in rain", "SO₂ reacting with water", "secondary"),
    ("nitric acid in rain", "NOₓ reacting with water", "secondary"), ("peroxyacetyl nitrate (PAN)", "photochemical smog reactions", "secondary"),
    ("volatile organic compounds (VOCs)", "gasoline vapor, paints and solvents", "primary"), ("lead", "old leaded gasoline and smelting", "primary"),
    ("radon", "uranium decaying in rocks under buildings", "primary"), ("mercury", "coal-fired power plants", "primary"),
]
AIR_BANK = [
    ("What is a secondary air pollutant?", "a pollutant formed by reactions in the atmosphere", ["a pollutant released directly from a source", "a pollutant only found indoors", "a pollutant made by plants"],
     "Secondary pollutants such as ozone and acid rain form from primary pollutants."),
    ("Photochemical smog forms most on", "hot, sunny afternoons in cities with heavy traffic", ["cold, cloudy nights", "windy, rainy mornings", "snowy days in the countryside"],
     "Sunlight drives reactions between NOₓ and VOCs that make ozone."),
    ("During a thermal inversion,", "a warm layer of air traps cooler, polluted air near the ground", ["warm air rises quickly and carries pollutants away", "rain washes pollutants out", "the ozone layer thins"],
     "Normally air cools with height; an inversion stops vertical mixing."),
    ("Which device removes particulates from smokestack gases?", "an electrostatic precipitator", ["a catalytic converter", "a vapor recovery nozzle", "a cooling tower"],
     "Charged plates attract and collect particles."),
    ("A catalytic converter in a car reduces emissions of", "CO, NOₓ and hydrocarbons", ["CO₂ only", "sulfur dioxide only", "particulates only"], "It oxidizes CO and hydrocarbons and reduces NOₓ."),
    ("Wet and dry scrubbers in power plants mainly remove", "sulfur dioxide", ["carbon dioxide", "water vapor", "methane"], "Limestone slurry reacts with SO₂."),
    ("Which indoor air pollutant is a colorless, odorless radioactive gas?", "radon", ["carbon monoxide", "formaldehyde", "asbestos"], "Radon comes from uranium decay in soil and rock."),
    ("Acid rain harms lakes mainly by", "lowering the pH and releasing toxic aluminum", ["raising the temperature", "adding nitrogen gas", "increasing salinity"],
     "Low pH dissolves aluminum from soils, which harms fish gills."),
    ("Which rock or soil buffers lakes against acid rain?", "limestone", ["granite", "sandstone", "shale"], "Calcium carbonate neutralizes acid."),
    ("Noise pollution can harm wildlife by", "masking mating and warning calls", ["increasing the pH of water", "adding particulates to the air", "thinning the ozone layer"],
     "Animals that communicate by sound cannot hear each other."),
    ("Why is carbon monoxide dangerous indoors?", "it binds to hemoglobin and reduces oxygen delivery", ["it causes acid rain", "it destroys the ozone layer", "it is radioactive"],
     "CO binds hemoglobin much more strongly than oxygen."),
    ("Which law gave the EPA authority to set national air quality standards in the United States?", "the Clean Air Act", ["the Clean Water Act", "the Endangered Species Act", "the Montreal Protocol"],
     "The Clean Air Act sets limits for criteria air pollutants."),
    ("Which is a criteria air pollutant regulated under the Clean Air Act?", "ground-level ozone", ["carbon dioxide", "methane", "water vapor"],
     "The six criteria pollutants are CO, lead, NO₂, ozone, particulates and SO₂."),
    ("Smog that forms from burning coal in cold, damp weather is called", "industrial (gray) smog", ["photochemical smog", "brown smog", "acid fog only"],
     "Industrial smog is sulfur dioxide and soot."),
    ("Tropospheric ozone is harmful because it", "irritates lungs and damages plant leaves", ["blocks UV radiation", "absorbs CO₂", "neutralizes acid rain"],
     "Ozone is good high in the stratosphere but a pollutant near the ground."),
]


def air(R, lv):
    k = R.randrange(7)
    if k <= 1:
        q, a, w, e = R.choice(AIR_BANK)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, e)
    if k == 2:
        p, src, _ = R.choice(AIR_ROWS)
        others = [x[1] for x in AIR_ROWS if x[1] != src]
        R.shuffle(others)
        return item("What is a major source of %s?" % p, src, others, "%s: %s." % (p[0].upper() + p[1:], src))
    if k == 3:
        p, src, t = R.choice(AIR_ROWS)
        return item("Is %s a primary or a secondary pollutant?" % p, t + " pollutant",
                    [("secondary" if t == "primary" else "primary") + " pollutant", "not a pollutant", "both, depending on the season"],
                    "%s comes from %s, so it is a %s pollutant." % (p[0].upper() + p[1:], src, t))
    if k == 4:
        a, b = R.randint(3, 6), R.randint(1, 3)
        b = a - b
        if b < 2:
            return None
        n = 10 ** (a - b)
        return nq("Rain with pH %d is how many times more acidic than rain with pH %d?" % (b, a), n, [a - b, 2 * (a - b), n / 10, n * 10], "",
                  "Each pH unit is a factor of 10, so 10^%d = %s times." % (a - b, num(n)))
    if k == 5:
        c0 = R.choice([120, 150, 200, 240, 300, 400, 500])
        p = R.choice([30, 40, 50, 60, 75, 80, 90, 95])
        c1 = c0 * (100 - p) / 100
        return nq("A scrubber removes %d%% of the SO₂ from a plant that emits %d tons per year. How many tons are still emitted?" % (p, c0), c1,
                  [c0 * p / 100, c0 - p, c0, c1 / 2], "tons", "%d × (1 − %d/100) = %s tons." % (c0, p, num(c1)))
    L, f = R.choice([20, 30, 40, 50, 60]), R.choice([2.3, 2.4])
    w = R.choice([10, 12, 15, 20, 25])
    kg = L * w * f
    return nq("A car uses %d L of gasoline a week. Burning 1 L of gasoline releases about %s kg of CO₂. How much CO₂ does the car release in %d weeks?" % (L, num(f), w),
              kg, [L * f, L * w, kg / 10, kg * 2], "kg", "%d × %d × %s = %s kg of CO₂." % (L, w, num(f), num(kg)))


WATER_BANK = [
    ("What is a point source of pollution?", "a single, identifiable source such as a pipe", ["runoff from many farms", "air pollution from all cars in a city", "acid rain over a region"],
     "Point sources come from one place; nonpoint sources are diffuse."),
    ("Which is an example of nonpoint source pollution?", "fertilizer runoff from many farms", ["a factory discharge pipe", "a sewage outfall", "an oil tanker spill"],
     "It comes from a wide area, not one pipe."),
    ("Eutrophication begins when a lake receives too much", "nitrogen and phosphorus", ["oxygen", "salt", "sediment-free water"], "Nutrients cause algal blooms."),
    ("Why do fish die during eutrophication?", "decomposing algae use up the dissolved oxygen", ["the water becomes too acidic", "the nutrients are poisonous", "the water freezes"],
     "Bacteria decomposing dead algae consume oxygen, creating hypoxic dead zones."),
    ("Thermal pollution harms aquatic life because warm water", "holds less dissolved oxygen", ["holds more dissolved oxygen", "is more acidic", "is saltier"],
     "Gas solubility falls as temperature rises."),
    ("Biomagnification means a pollutant's concentration", "increases at each higher trophic level", ["decreases up the food chain", "is the same in all organisms", "only builds up in plants"],
     "Predators eat many prey and store fat-soluble pollutants."),
    ("Bioaccumulation is the build-up of a pollutant", "in one organism over its lifetime", ["across many trophic levels", "in the air", "in groundwater only"],
     "Bioaccumulation is within one organism; biomagnification is across trophic levels."),
    ("Which pollutant biomagnifies in food chains?", "mercury", ["carbon dioxide", "phosphate", "sediment"], "Methylmercury is stored in tissues and builds up in predators."),
    ("DDT thinned the eggshells of", "birds of prey such as bald eagles", ["trout", "honeybees", "earthworms"], "DDT biomagnified to high levels in top predators."),
    ("An endocrine disruptor", "interferes with hormones", ["blocks sunlight", "adds nutrients to water", "lowers water temperature"], "Examples include atrazine and some plastics chemicals."),
    ("In primary sewage treatment,", "solids settle out and are removed", ["bacteria break down organic matter", "chlorine kills pathogens", "nutrients are removed by algae"],
     "Primary treatment is physical: screens and settling tanks."),
    ("In secondary sewage treatment,", "bacteria break down dissolved organic matter", ["large objects are screened out", "the water is boiled", "salt is removed"],
     "Secondary treatment is biological."),
    ("LD50 is the dose that", "kills 50% of a test population", ["has no effect", "is safe for humans", "kills 100% of the population"], "LD50 is a measure of acute toxicity."),
    ("A substance with a lower LD50 is", "more toxic", ["less toxic", "equally toxic", "not toxic"], "A smaller dose kills half the population."),
    ("Wetlands help reduce water pollution by", "filtering sediment and absorbing nutrients", ["warming the water", "adding nitrogen", "speeding up runoff"],
     "Wetland plants and soils trap pollutants."),
    ("Which law regulates the discharge of pollutants into U.S. surface waters?", "the Clean Water Act", ["the Clean Air Act", "the Endangered Species Act", "CERCLA"],
     "The Clean Water Act sets water quality standards."),
    ("A sanitary landfill reduces groundwater pollution with", "a clay or plastic liner and leachate collection", ["open burning", "deep ocean dumping", "uncovered piles"],
     "The liner stops leachate from reaching groundwater."),
    ("Which method reduces solid waste most?", "reducing what you use", ["incinerating waste", "landfilling waste", "exporting waste"], "Reduce comes before reuse and recycle."),
    ("Persistent organic pollutants (POPs) are a problem because they", "break down slowly and dissolve in fat", ["break down quickly", "only stay in water", "are not toxic"],
     "They last for years and biomagnify."),
    ("A low dissolved oxygen level in a stream usually means", "the water is polluted", ["the water is very clean", "the water is cold", "the stream is fast-flowing"],
     "Organic pollution and warm water lower dissolved oxygen."),
]


def water_poll(R, lv):
    k = R.randrange(6)
    if k <= 1:
        q, a, w, e = R.choice(WATER_BANK)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, e)
    if k == 2:
        ld, m = R.choice([5, 10, 25, 50, 100, 200, 500]), R.choice([0.2, 0.25, 0.3, 0.5, 2, 5, 20, 60, 70])
        d = ld * m
        return nq("The LD50 of a pesticide is %d mg/kg. What dose would be expected to kill half of a group of %s kg animals?" % (ld, num(m)),
                  d, [ld / m, ld, d * 2, d / 10], "mg", "Dose = LD50 × body mass = %d × %s = %s mg." % (ld, num(m), num(d)))
    if k == 3:
        c, f = R.choice([0.01, 0.02, 0.05, 0.1]), R.choice([10, 5])
        lv_ = R.randint(2, 4)
        r = c * f ** lv_
        return nq("A pollutant is %s ppm in plankton and its concentration rises %d times at each trophic level. What is its concentration %d levels higher?" % (num(c), f, lv_),
                  r, [c * f * lv_, c * f, r * f, c + f * lv_], "ppm", "%s × %d^%d = %s ppm." % (num(c), f, lv_, num(r)))
    if k == 4:
        p = R.choice([1, 2, 3.5, 5, 7, 10, 14])
        d = 70 / p
        return nq("A population grows by %s%% per year. Using the rule of 70, about how many years will it take to double?" % num(p),
                  d, [p * 70 / 100, 100 / p, 2 * d, 70 * p], "years", "Doubling time ≈ 70 / %s = %s years." % (num(p), num(d)))
    a, b = R.choice([8, 9, 10, 11, 12]), R.choice([2, 3, 4, 5, 6])
    p = (b - a) / a * 100
    return nq("Dissolved oxygen in a stream fell from %d mg/L above a sewage outfall to %d mg/L below it. What is the percentage change?" % (a, b),
              abs(p), [b / a * 100, a - b, abs(b - a) / b * 100, abs(p) / 2], "%", "(%d − %d)/%d × 100 = −%s%%, a decrease of %s%%." % (b, a, a, num(abs(p)), num(abs(p))))


# ------------------------------------------------------------------ AP Calculus AB
def fr(x):
    x = F(x)
    if x.denominator == 1:
        return ("−" if x < 0 else "") + str(abs(x.numerator))
    return ("−" if x < 0 else "") + "%d/%d" % (abs(x.numerator), x.denominator)


def poly(cs, v="x"):
    """cs = {power: coef}"""
    out = []
    for p in sorted(cs, reverse=True):
        c = F(cs[p])
        if c == 0:
            continue
        s = "−" if c < 0 else "+"
        a = abs(c)
        cc = "" if (a == 1 and p != 0) else fr(a)
        t = cc + ("" if p == 0 else v if p == 1 else "%s<sup>%d</sup>" % (v, p))
        out.append((s, t))
    if not out:
        return "0"
    s = ("−" if out[0][0] == "−" else "") + out[0][1]
    for sg, t in out[1:]:
        s += " %s %s" % (sg, t)
    return s


def limits(R, lv):
    k = R.randrange(6)
    if k == 0:
        a, b = R.randint(1, 9), R.randint(-9, 9)
        if b in (0, a, -a):
            return None
        # (x² + (b−a)x − ab)/(x − a) = x + b
        q = "Find lim<sub>x→%d</sub> (%s)/(x − %d)." % (a, poly({2: 1, 1: b - a, 0: -a * b}), a)
        ans = a + b
        return item(q, fr(ans), [fr(x) for x in (b, a - b, 0, ans + 1, "DNE")] if False else [fr(b), fr(a - b), "does not exist", fr(2 * a + b)],
                    "Factor: (x − %d)(x %s %d)/(x − %d) = x %s %d, so the limit is %d %s %d = %s." % (a, "+" if b > 0 else "−", abs(b), a, "+" if b > 0 else "−", abs(b), a, "+" if b > 0 else "−", abs(b), fr(ans)))
    if k == 1:
        n = R.randint(1, 3)
        m = n if R.random() < .6 else R.choice([n - 1, n + 1])
        if m < 1:
            return None
        a, b = R.randint(1, 9) * R.choice([1, -1]), R.randint(1, 9)
        num_ = poly({n: a, 0: R.randint(1, 9)})
        den = poly({m: b, 1 if m > 1 else 0: R.randint(1, 5)})
        if n == m:
            ans = fr(F(a, b))
        elif n < m:
            ans = "0"
        else:
            ans = "∞" if a > 0 else "−∞"
        opts = {fr(F(a, b)), "0", "∞" if a > 0 else "−∞", fr(F(b, a)), "1"}
        opts.discard(ans)
        return item("Find lim<sub>x→∞</sub> (%s)/(%s)." % (num_, den), ans, sorted(opts),
                    "Compare the highest powers: degree %d over degree %d gives %s." % (n, m, ans))
    if k == 2:
        a = R.randint(1, 6)
        side = R.choice(["+", "−"])
        ans = "∞" if side == "+" else "−∞"
        return item("Find lim<sub>x→%d<sup>%s</sup></sub> 1/(x − %d)." % (a, side, a), ans, ["−∞" if ans == "∞" else "∞", "0", "1/%d" % a],
                    "As x → %d from the %s, x − %d is a small %s number, so the quotient → %s." % (a, "right" if side == "+" else "left", a, "positive" if side == "+" else "negative", ans))
    if k == 3:
        a, m, b = R.randint(1, 5), R.randint(2, 5), R.randint(-5, 5)
        # f = m x + b for x < a, k x² for x ≥ a; continuous: k a² = m a + b
        kk = F(m * a + b, a * a)
        return item("For what value of k is f(x) = %s (x &lt; %d), f(x) = kx<sup>2</sup> (x ≥ %d) continuous at x = %d?" % (poly({1: m, 0: b}), a, a, a),
                    fr(kk), [fr(F(m * a + b, a)), fr(m * a + b), fr(F(m, a)), fr(kk + 1)],
                    "The two pieces must meet: k·%d² = %d·%d %s %d, so k = %s." % (a, m, a, "+" if b >= 0 else "−", abs(b), fr(kk)))
    if k == 4:
        c = R.randint(2, 9)
        return bank([
            ("Find lim<sub>x→0</sub> sin(%dx)/x." % c, str(c), ["1", "0", "1/%d" % c], "lim sin(kx)/x = k."),
            ("Find lim<sub>x→0</sub> sin(x)/(%dx)." % c, "1/%d" % c, ["%d" % c, "1", "0"], "sin x / x → 1, so the limit is 1/%d." % c),
            ("Find lim<sub>x→0</sub> (1 − cos x)/x.", "0", ["1", "½", "does not exist"], "This standard limit equals 0."),
            ("Find lim<sub>x→0</sub> (e<sup>%dx</sup> − 1)/x." % c, str(c), ["1", "0", "e<sup>%d</sup>" % c], "By L’Hôpital’s rule: %de<sup>%dx</sup>/1 → %d." % (c, c, c)),
        ])(R, lv)
    return bank([
        ("The intermediate value theorem guarantees a root of f on [a, b] if", "f is continuous on [a, b] and f(a), f(b) have opposite signs",
         ["f is differentiable on (a, b)", "f(a) = f(b)", "f is increasing"], "A continuous function must take every value between f(a) and f(b)."),
        ("If lim<sub>x→a⁻</sub> f(x) = 3 and lim<sub>x→a⁺</sub> f(x) = 5, then lim<sub>x→a</sub> f(x)", "does not exist",
         ["equals 4", "equals 3", "equals 5"], "The one-sided limits must be equal."),
        ("A function f is continuous at x = a when", "lim<sub>x→a</sub> f(x) = f(a)", ["f(a) is defined", "the limit exists", "f is differentiable at a"],
         "All three conditions: f(a) defined, the limit exists, and they are equal."),
        ("The graph of y = (x² − 9)/(x − 3) has, at x = 3,", "a removable discontinuity (a hole)", ["a vertical asymptote", "a jump discontinuity", "no discontinuity"],
         "The factor x − 3 cancels; the limit is 6 but f(3) is undefined."),
        ("The squeeze theorem is used to find lim<sub>x→0</sub> x² sin(1/x). The limit is", "0", ["1", "does not exist", "∞"],
         "−x² ≤ x² sin(1/x) ≤ x² and both bounds → 0."),
        ("The line y = 2 is a horizontal asymptote of f when", "lim<sub>x→∞</sub> f(x) = 2", ["f(2) = 0", "lim<sub>x→2</sub> f(x) = ∞", "f′(2) = 0"],
         "Horizontal asymptotes come from limits at infinity."),
    ])(R, lv)


def related_rates(R, lv):
    k = R.randrange(5)
    if k == 0:
        r, dr = R.randint(2, 20), R.randint(1, 5)
        return item("The radius of a circular ripple grows at %d cm/s. How fast is the area growing when the radius is %d cm?" % (dr, r),
                    "%dπ cm²/s" % (2 * r * dr), ["%dπ cm²/s" % (r * dr), "%dπ cm²/s" % (r * r * dr), "%dπ cm²/s" % (2 * r), "%d cm²/s" % (2 * r * dr)],
                    "A = πr², dA/dt = 2πr dr/dt = 2π(%d)(%d) = %dπ cm²/s." % (r, dr, 2 * r * dr))
    if k == 1:
        r, dr = R.randint(2, 12), R.randint(1, 4)
        return item("A spherical balloon’s radius grows at %d cm/s. How fast is its volume growing when r = %d cm?" % (dr, r),
                    "%dπ cm³/s" % (4 * r * r * dr), ["%dπ cm³/s" % (4 * r * dr), "%dπ cm³/s" % (r * r * dr), "%dπ cm³/s" % (4 * r ** 3 * dr // 3 if (4 * r ** 3 * dr) % 3 == 0 else 2 * r * r * dr), "%dπ cm³/s" % (8 * r * dr)],
                    "V = (4/3)πr³, dV/dt = 4πr² dr/dt = 4π(%d²)(%d) = %dπ cm³/s." % (r, dr, 4 * r * r * dr))
    if k == 2:
        L, x, dx = R.choice([(10, 6, 2), (10, 8, 1), (13, 5, 2), (13, 12, 1), (5, 3, 1), (5, 4, 2), (25, 7, 3), (25, 24, 1), (17, 8, 2), (17, 15, 1)])
        y = int(math.sqrt(L * L - x * x))
        dy = F(-x * dx, y)
        return item("A %d ft ladder leans on a wall. Its foot slides away at %d ft/s. How fast is the top sliding down when the foot is %d ft from the wall?" % (L, dx, x),
                    fr(-dy) + " ft/s", [fr(F(y * dx, x)) + " ft/s", fr(dx) + " ft/s", fr(F(x * dx, L)) + " ft/s", fr(-dy * 2) + " ft/s"],
                    "x² + y² = %d², so 2x dx/dt + 2y dy/dt = 0. y = %d, dy/dt = −(%d)(%d)/%d = %s ft/s; the top slides down at %s ft/s." % (L, y, x, dx, y, fr(dy), fr(-dy)))
    if k == 3:
        s, ds = R.randint(2, 15), R.randint(1, 4)
        return item("Each edge of a cube grows at %d cm/s. How fast is the volume increasing when an edge is %d cm?" % (ds, s),
                    "%d cm³/s" % (3 * s * s * ds), ["%d cm³/s" % (s ** 3), "%d cm³/s" % (3 * s * ds), "%d cm³/s" % (s * s * ds), "%d cm³/s" % (6 * s * ds)],
                    "V = s³, dV/dt = 3s² ds/dt = 3(%d²)(%d) = %d cm³/s." % (s, ds, 3 * s * s * ds))
    x0 = R.randint(1, 6)
    dx = R.randint(1, 5)
    a = R.randint(2, 4)
    return item("A point moves on y = x<sup>%d</sup> so that dx/dt = %d. Find dy/dt when x = %d." % (a, dx, x0),
                str(a * x0 ** (a - 1) * dx), [str(a * x0 ** (a - 1)), str(x0 ** a * dx), str(a * x0 ** a * dx), str((a - 1) * x0 ** (a - 1) * dx)],
                "dy/dt = %d x<sup>%d</sup> dx/dt = %d(%d)<sup>%d</sup>(%d) = %d." % (a, a - 1, a, x0, a - 1, dx, a * x0 ** (a - 1) * dx))


def diffeq(R, lv):
    k = R.randrange(5)
    if k == 0:
        x, y, a, b = R.randint(-3, 4), R.randint(-3, 4), R.randint(1, 3), R.randint(-3, 3)
        v = a * x + b * y
        if b == 0:
            return None
        ex = poly({1: a}) + (" + " if b > 0 else " − ") + ("" if abs(b) == 1 else str(abs(b))) + "y"
        return item("For the slope field of dy/dx = %s, what is the slope at the point (%d, %d)?" % (ex, x, y),
                    fr(v), [fr(a * y + b * x), fr(v + 1), fr(-v) if v else "1", fr(a + b)],
                    "Substitute: %d(%d) %s %d(%d) = %s." % (a, x, "+" if b >= 0 else "−", abs(b), y, fr(v)))
    if k == 1:
        y0, kk, t = R.randint(2, 50), R.choice([F(1, 2), F(1, 3), F(1, 4), 2, 3, F(1, 10)]), R.randint(1, 6)
        return item("If dy/dt = %sy and y(0) = %d, what is y(%d)?" % (fr(kk), y0, t),
                    "%de<sup>%s</sup>" % (y0, fr(kk * t)), ["%de<sup>%s</sup>" % (y0, fr(kk)), "e<sup>%s</sup>" % fr(kk * t), "%d + %s" % (y0, fr(kk * t)), "%de<sup>%s</sup>" % (y0, fr(-kk * t))],
                    "dy/dt = ky gives y = y₀e<sup>kt</sup> = %de<sup>%s</sup>." % (y0, fr(kk * t)))
    if k == 2:
        h = R.choice([2, 3, 5, 8, 10, 20, 30])
        m0, t = R.choice([80, 100, 160, 200, 400, 640]), h * R.randint(1, 4)
        n = t // h
        return item("A substance decays exponentially with a half-life of %d years. Starting with %d g, how much remains after %d years?" % (h, m0, t),
                    num(m0 / 2 ** n) + " g", [num(m0 / 2 / n) + " g" if n > 1 else num(m0 / 4) + " g", num(m0 - m0 / 2 * n) + " g" if m0 - m0 / 2 * n > 0 else num(m0 / 8) + " g", num(m0 / 2 ** (n + 1)) + " g", num(m0 * 2 ** -max(1, n - 1)) + " g"],
                    "%d years is %d half-lives: %d × (½)<sup>%d</sup> = %s g." % (t, n, m0, n, num(m0 / 2 ** n)))
    if k == 3:
        L = R.choice([100, 200, 500, 1000, 2500])
        kk = R.choice(["0.2", "0.05", "0.3", "0.1"])
        return item("A population satisfies dP/dt = %sP(1 − P/%s). What is the carrying capacity?" % (kk, "{:,}".format(L)),
                    "{:,}".format(L), ["{:,}".format(L // 2), kk, "{:,}".format(L * 2)],
                    "Logistic growth dP/dt = kP(1 − P/L) has carrying capacity L = %s; growth is fastest at P = %s." % ("{:,}".format(L), "{:,}".format(L // 2)))
    return bank([
        ("Which is the general solution of dy/dx = y?", "y = Ce<sup>x</sup>", ["y = e<sup>x</sup> + C", "y = Cx", "y = x²/2 + C"], "Separate: dy/y = dx, ln|y| = x + C."),
        ("Which is the general solution of dy/dx = 2xy?", "y = Ce<sup>x²</sup>", ["y = Ce<sup>2x</sup>", "y = x²y + C", "y = e<sup>x²</sup> + C"],
         "dy/y = 2x dx, ln|y| = x² + C."),
        ("To solve dy/dx = x/y, first", "multiply both sides by y dx to separate the variables", ["integrate both sides with respect to x", "differentiate again", "set y = 0"],
         "y dy = x dx, then integrate: y²/2 = x²/2 + C."),
        ("In a slope field for dy/dx = x, the segments are horizontal along", "the y-axis (x = 0)", ["the x-axis", "the line y = x", "nowhere"], "The slope is 0 where x = 0."),
        ("In a logistic model, the population grows fastest when it is", "half the carrying capacity", ["equal to the carrying capacity", "zero", "twice the carrying capacity"],
         "dP/dt = kP(1 − P/L) is largest at P = L/2."),
        ("The solution of dy/dx = −0.5y with y(0) = 10 models", "exponential decay", ["exponential growth", "logistic growth", "linear decay"],
         "y = 10e<sup>−0.5x</sup> decreases toward 0."),
    ])(R, lv)


def int_app(R, lv):
    k = R.randrange(5)
    if k == 0:
        a, b = 0, R.randint(1, 6)
        n = R.randint(1, 3)
        avg = F(b ** (n + 1), (n + 1) * b)
        return item("What is the average value of f(x) = x<sup>%d</sup> on [0, %d]?" % (n, b) if n > 1 else "What is the average value of f(x) = x on [0, %d]?" % b,
                    fr(avg), [fr(F(b ** (n + 1), n + 1)), fr(F(b ** n, 2)), fr(F(b ** n, 1)), fr(avg * 2)],
                    "Average = (1/%d)∫₀<sup>%d</sup> x<sup>%d</sup> dx = (1/%d)(%d<sup>%d</sup>/%d) = %s." % (b, b, n, b, b, n + 1, n + 1, fr(avg)))
    if k == 1:
        c = R.randint(1, 6)
        # area between y = c x and y = x² from 0 to c : c^3/6
        A = F(c ** 3, 6)
        return item("Find the area of the region between y = %s and y = x<sup>2</sup>." % poly({1: c}),
                    fr(A), [fr(F(c ** 3, 2)), fr(F(c ** 3, 3)), fr(A * 2), fr(F(c ** 2, 6))],
                    "They meet at x = 0 and x = %d. Area = ∫₀<sup>%d</sup> (%s − x²) dx = %d³/2 − %d³/3 = %s." % (c, c, poly({1: c}), c, c, fr(A)))
    if k == 2:
        n, b = R.randint(1, 2), R.randint(1, 4)
        V = F(b ** (2 * n + 1), 2 * n + 1)
        return item("The region under y = x<sup>%d</sup> from x = 0 to x = %d is revolved about the x-axis. What is the volume?" % (n, b) if n > 1 else
                    "The region under y = x from x = 0 to x = %d is revolved about the x-axis. What is the volume?" % b,
                    fr(V) + "π", [fr(F(b ** (n + 1), n + 1)) + "π", fr(V), fr(V * 2) + "π", fr(F(b ** (2 * n + 1), 2 * n)) + "π"],
                    "Disc method: V = π∫₀<sup>%d</sup> (x<sup>%d</sup>)² dx = π · %d<sup>%d</sup>/%d = %sπ." % (b, n, b, 2 * n + 1, 2 * n + 1, fr(V)))
    if k == 3:
        a, b = R.randint(1, 4), R.randint(2, 8)
        # v(t) = a t − b on [0, T]; displacement and distance
        T = R.randint(1, 4) * 2
        disp = F(a * T * T, 2) - b * T
        return item("A particle has velocity v(t) = %s m/s for 0 ≤ t ≤ %d. What is its displacement over this interval?" % (poly({1: a, 0: -b}, "t"), T),
                    fr(disp) + " m", [fr(a * T - b) + " m", fr(F(a * T * T, 2)) + " m", fr(disp + 2 * b) + " m", fr(-disp) + " m" if disp else "1 m"],
                    "Displacement = ∫₀<sup>%d</sup> (%s) dt = %d·%d²/2 − %d·%d = %s m." % (T, poly({1: a, 0: -b}, "t"), a, T, b, T, fr(disp)))
    return bank([
        ("Total distance traveled from t = a to t = b is", "∫ₐᵇ |v(t)| dt", ["∫ₐᵇ v(t) dt", "v(b) − v(a)", "∫ₐᵇ a(t) dt"], "Distance counts motion in both directions as positive."),
        ("The washer method is used when the solid", "has a hole: an outer radius R and an inner radius r", ["has no hole", "is made by revolving a line segment", "has square cross sections"],
         "V = π∫(R² − r²) dx."),
        ("If water flows into a tank at rate r(t) L/min, the water added from t = 0 to t = 10 is", "∫₀¹⁰ r(t) dt", ["r(10) − r(0)", "r′(10)", "10·r(0)"],
         "Integrating a rate gives the net change."),
        ("A solid has square cross sections perpendicular to the x-axis with side s(x). Its volume is", "∫ s(x)² dx", ["π∫ s(x)² dx", "∫ s(x) dx", "½∫ s(x)² dx"],
         "Volume = ∫ (area of cross section) dx."),
        ("The average value of f on [a, b] is", "(1/(b − a))∫ₐᵇ f(x) dx", ["(f(a) + f(b))/2", "∫ₐᵇ f(x) dx", "(f(b) − f(a))/(b − a)"], "Average value = integral ÷ length."),
    ])(R, lv)


def diffeq2(R, lv):
    sn = lambda v: ("−%d" % -v) if v < 0 else str(v)
    k = R.randrange(10)
    if k == 7:
        # equilibrium solutions
        a, b = sorted(R.sample([-4, -3, -2, -1, 1, 2, 3, 4, 5, 6], 2))
        c = R.choice([1, 2, 3, -1, -2])
        ex = ("" if c == 1 else "−" if c == -1 else fr(c)) + "(y %s %d)(y %s %d)" % ("−" if a > 0 else "+", abs(a), "−" if b > 0 else "+", abs(b))
        return item("What are the equilibrium (constant) solutions of dy/dx = %s?" % ex,
                    "y = %s and y = %s" % (sn(a), sn(b)), ["y = %s and y = %s" % (sn(-a), sn(-b)), "y = 0 only", "y = %s and y = %s" % (sn(a), sn(-b)) if a != -b else "y = %s only" % sn(b), "y = %s only" % sn(a)],
                    "Constant solutions make dy/dx = 0 for all x: y = %s or y = %s." % (sn(a), sn(b)))
    if k == 8:
        # increasing / decreasing / concavity from the DE
        T = R.choice(["x-y", "x+y", "xy", "y-x2", "x2-y", "2x-y"])
        x, y = R.randint(-3, 3), R.randint(-3, 3)
        d1 = {"x-y": x - y, "x+y": x + y, "xy": x * y, "y-x2": y - x * x, "x2-y": x * x - y, "2x-y": 2 * x - y}[T]
        ex = {"x-y": "x − y", "x+y": "x + y", "xy": "xy", "y-x2": "y − x²", "x2-y": "x² − y", "2x-y": "2x − y"}[T]
        ans = "increasing" if d1 > 0 else "decreasing" if d1 < 0 else "has a horizontal tangent"
        others = [o for o in ["increasing", "decreasing", "has a horizontal tangent", "has a vertical tangent"] if o != ans]
        return item("A solution curve of dy/dx = %s passes through (%s, %s). At that point the curve is" % (ex, sn(x), sn(y)), ans, others,
                    "dy/dx = %s at (%s, %s), so the curve is %s there." % (fr(d1), sn(x), sn(y), ans))
    if k == 9:
        # slope field: where are the segments horizontal?
        rows = [("dy/dx = x − y", "along the line y = x"), ("dy/dx = x + y", "along the line y = −x"), ("dy/dx = y", "along the x-axis (y = 0)"),
                ("dy/dx = x", "along the y-axis (x = 0)"), ("dy/dx = y − 2", "along the line y = 2"), ("dy/dx = x + 1", "along the line x = −1"),
                ("dy/dx = xy", "along both axes"), ("dy/dx = y − 2x", "along the line y = 2x"), ("dy/dx = x² − 4", "along the lines x = 2 and x = −2"),
                ("dy/dx = y² − 9", "along the lines y = 3 and y = −3")]
        i = R.randrange(len(rows))
        w = [r[1] for j, r in enumerate(rows) if j != i]
        R.shuffle(w)
        return item("In the slope field of %s, where are the line segments horizontal?" % rows[i][0], rows[i][1], w,
                    "Segments are horizontal where dy/dx = 0: %s." % rows[i][1])
    if k == 0:
        # particular solution of dy/dx = a x^n, y(0) = c
        n, a, c = R.choice([1, 2, 3]), R.choice([2, 3, 4, 6, 8, 9, 12, -2, -3, -6]), R.randint(-9, 12)
        sol = poly({n + 1: F(a, n + 1), 0: c})
        return item("Find the particular solution of dy/dx = %s with y(0) = %s." % (poly({n: a}), sn(c)),
                    "y = " + sol,
                    ["<i>y</i> = " + poly({n + 1: a, 0: c}), "<i>y</i> = " + poly({n - 1: a * n, 0: c}) if n > 1 else "<i>y</i> = " + poly({0: a + c}),
                     "<i>y</i> = " + poly({n + 1: F(a, n + 1)}) + " + C", "<i>y</i> = " + poly({n + 1: F(a, n + 1), 0: -c})],
                    "Antidifferentiate: y = %s + C. Then y(0) = %s gives C = %s." % (poly({n + 1: F(a, n + 1)}), sn(c), sn(c)))
    if k == 1:
        # second derivative from a differential equation
        T = R.choice(["x+y", "xy", "x2+y", "y-x", "2x+3y", "x-y"])  # noqa
        x, y = R.randint(-3, 3), R.randint(-3, 4)
        if T == "x+y":
            d1 = x + y; d2 = 1 + d1; ex = "x + y"; rule = "d²y/dx² = 1 + dy/dx"
        elif T == "xy":
            d1 = x * y; d2 = y + x * d1; ex = "xy"; rule = "d²y/dx² = y + x·dy/dx"
        elif T == "x2+y":
            d1 = x * x + y; d2 = 2 * x + d1; ex = "x² + y"; rule = "d²y/dx² = 2x + dy/dx"
        elif T == "y-x":
            d1 = y - x; d2 = d1 - 1; ex = "y − x"; rule = "d²y/dx² = dy/dx − 1"
        elif T == "2x+3y":
            d1 = 2 * x + 3 * y; d2 = 2 + 3 * d1; ex = "2x + 3y"; rule = "d²y/dx² = 2 + 3·dy/dx"
        else:
            d1 = x - y; d2 = 1 - d1; ex = "x − y"; rule = "d²y/dx² = 1 − dy/dx"
        return item("If dy/dx = %s, what is d²y/dx² at the point (%s, %s)?" % (ex, sn(x), sn(y)),
                    fr(d2), [fr(d1), fr(d2 + 1) if d2 + 1 != d1 else fr(d2 - 2), fr(-d2) if d2 else "2", fr(d2 - 1) if d2 - 1 != d1 else fr(d2 + 3)],
                    "Differentiate implicitly: %s. At (%s, %s), dy/dx = %s, so d²y/dx² = %s." % (rule, sn(x), sn(y), fr(d1), fr(d2)))
    if k == 2:
        # tangent line approximation from the DE
        T = R.choice(["x+y", "xy", "y-x", "x2-y"])
        x, y = R.randint(0, 3), R.randint(1, 5)
        h = R.choice([F(1, 10), F(1, 5), F(1, 2)])
        d1 = {"x+y": x + y, "xy": x * y, "y-x": y - x, "x2-y": x * x - y}[T]
        if d1 == 0:
            return None
        ex = {"x+y": "x + y", "xy": "xy", "y-x": "y − x", "x2-y": "x² − y"}[T]
        v = y + d1 * h
        hs = num(float(h))
        return item("The solution of dy/dx = %s passes through (%d, %d). Use the tangent line at that point to estimate y(%s)." % (ex, x, y, num(float(x + h))),
                    num(float(v)), [num(float(y + d1)), num(float(d1 * h)), num(float(y - d1 * h)) if d1 else num(float(y + h)), num(float(x + h + d1 * h))],
                    "Slope at (%d, %d) is %s, so y ≈ %d + %s(%s) = %s." % (x, y, fr(d1), y, fr(d1), hs, num(float(v))))
    if k == 3:
        # Newton's law of cooling
        Ta, T0 = R.choice([18, 20, 21, 22, 25]), R.choice([60, 75, 80, 90, 95])
        kk = R.choice([F(1, 10), F(1, 20), F(1, 5), F(1, 4)])
        T = R.randint(Ta + 5, T0 - 5)
        rate = -kk * (T - Ta)
        return item("A drink cools according to dT/dt = −%s(T − %d), where T is in °C and t in minutes. How fast is the temperature changing when T = %d°C?" % (fr(kk), Ta, T),
                    num(float(rate)) + " °C per minute", [num(float(-rate)) + " °C per minute", num(float(-kk * T)) + " °C per minute",
                                                          num(float(-kk * (T0 - Ta))) + " °C per minute", num(float(rate) - 1) + " °C per minute"],
                    "Substitute: −%s(%d − %d) = %s °C per minute (negative because it is cooling)." % (fr(kk), T, Ta, num(float(rate))))
    if k == 4:
        # verify a solution y = e^{kx} or y = Cx^n
        kk = R.choice([2, 3, 4, 5, -2, -3, F(1, 2)])
        return item("For which value of r is y = e<sup>rx</sup> a solution of dy/dx = %sy?" % ("" if kk == 1 else fr(kk)),
                    "r = " + fr(kk), ["r = " + fr(-kk), "r = " + fr(F(1) / kk), "r = " + fr(kk + 1), "r = 0"],
                    "dy/dx = re<sup>rx</sup> = ry, so r must equal %s." % fr(kk))
    if k == 5:
        # separable: dy/dx = k x^n y  -> y = C e^{k x^{n+1}/(n+1)}
        n, a = R.choice([1, 2, 3]), R.choice([2, 3, 4, 6, 8, -2, -4])
        e = poly({n + 1: F(a, n + 1)})
        return item("Which is the general solution of dy/dx = %sy?" % poly({n: a}),
                    "<i>y</i> = Ce<sup>%s</sup>" % e, ["<i>y</i> = Ce<sup>%s</sup>" % poly({n + 1: a}), "<i>y</i> = e<sup>%s</sup> + C" % e,
                                                "<i>y</i> = %s + C" % poly({n + 1: F(a, n + 1)}), "<i>y</i> = Ce<sup>%s</sup>" % poly({n - 1: a * n}) if n > 1 else "<i>y</i> = Ce<sup>%s</sup>" % fr(a)],
                    "Separate: dy/y = %s dx, so ln|y| = %s + C and y = Ce<sup>%s</sup>." % (poly({n: a}), e, e))
    # translate words into a differential equation
    rows = [("The rate of change of a population P is proportional to P.", "dP/dt = kP"),
            ("The rate of change of y is proportional to the square of y.", "dy/dt = ky²"),
            ("The rate of change of the temperature T is proportional to the difference between T and the room temperature 20.", "dT/dt = k(T − 20)"),
            ("The rate at which the volume V decreases is proportional to the square root of V.", "dV/dt = −k√V"),
            ("The rate of change of y is proportional to the product of y and 100 − y.", "dy/dt = ky(100 − y)"),
            ("The rate of change of the amount A is inversely proportional to A.", "dA/dt = k/A"),
            ("The rate of change of y with respect to x is proportional to x.", "dy/dx = kx"),
            ("The rate of change of the mass M is proportional to the cube of M.", "dM/dt = kM³")]
    i = R.randrange(len(rows))
    q, a = rows[i]
    w = [r[1] for j, r in enumerate(rows) if j != i]
    R.shuffle(w)
    return item("Which differential equation describes this? " + q, a, w, "“Proportional to” means equal to a constant k times that quantity: " + a + ".")


MAKERS = {"rot_kin": rot_kin, "torque": torque, "rot_energy": rot_energy, "ang_mom": ang_mom, "shm": shm, "fluids": fluids,
          "air": air, "water_poll": water_poll, "limits": limits, "related_rates": related_rates, "diffeq": diffeq, "diffeq2": diffeq2, "int_app": int_app}


# ------------------------------------------------------------------ AP Statistics
def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def d(x, k=3):
    s = ("%." + str(k) + "f") % x
    return ("−" + s[1:]) if s.startswith("-") else s


PROP_CTX = [("adults in a city", "support a new park"), ("students at a high school", "walk to school"), ("voters in a state", "favor a ballot measure"),
            ("customers of a store", "are satisfied with its service"), ("teenagers in a county", "own a smartphone"), ("drivers on a highway", "exceed the speed limit"),
            ("seeds from a supplier", "germinate"), ("patients at a clinic", "get the flu vaccine"), ("employees of a company", "work from home at least once a week"),
            ("households in a town", "recycle regularly"), ("visitors to a website", "click on an ad"), ("adults in a country", "exercise three times a week"),
            ("college students", "drink coffee daily"), ("residents of a city", "use public transit"), ("shoppers at a mall", "pay with a phone")]
MEAN_CTX = [("battery life", "hours"), ("commute time", "minutes"), ("weight of cereal boxes", "grams"), ("reaction time", "milliseconds"),
            ("daily screen time", "hours"), ("length of fish", "cm"), ("price of a textbook", "dollars"), ("sleep per night", "hours"),
            ("height of seedlings", "cm"), ("wait time at a clinic", "minutes"), ("weekly study time", "hours"), ("tire tread depth", "mm")]
ZS = {90: 1.645, 95: 1.960, 99: 2.576}


def stat_one(R, lv):
    k = R.randrange(7)
    what, unit = R.choice(MEAN_CTX)
    if k == 0:
        mu, sd = R.randint(20, 90), R.randint(3, 12)
        x = mu + R.choice([-2, -1.5, -1, 0.5, 1, 1.5, 2, 2.5]) * sd
        z = (x - mu) / sd
        return nq("The %s has mean %d %s and standard deviation %d %s. What is the z-score of %s %s?" % (what, mu, unit, sd, unit, num(x), unit),
                  abs(z), [abs(x - mu), abs(z) * 2, abs(x / sd), abs(z) + 1], "", "z = (x − μ)/σ = (%s − %d)/%d = %s." % (num(x), mu, sd, d(z, 2))) if z > 0 else \
            item("The %s has mean %d %s and standard deviation %d %s. What is the z-score of %s %s?" % (what, mu, unit, sd, unit, num(x), unit),
                 d(z, 2), [d(-z, 2), d(z * 2, 2), d((x - mu), 2), d(z - 1, 2)], "z = (x − μ)/σ = (%s − %d)/%d = %s." % (num(x), mu, sd, d(z, 2)))
    if k == 1:
        data = sorted(R.randint(10, 60) for _ in range(R.choice([7, 9, 11])))
        n = len(data)
        med = data[n // 2]
        lo, hi = data[:n // 2], data[n // 2 + 1:]
        q1, q3 = lo[len(lo) // 2] if len(lo) % 2 else (lo[len(lo) // 2 - 1] + lo[len(lo) // 2]) / 2, hi[len(hi) // 2] if len(hi) % 2 else (hi[len(hi) // 2 - 1] + hi[len(hi) // 2]) / 2
        iqr = q3 - q1
        if iqr <= 0:
            return None
        return nq("Data (%s): %s. What is the interquartile range?" % (unit, ", ".join(map(str, data))), iqr,
                  [data[-1] - data[0], q3, med - q1, iqr * 1.5], "", "Q1 = %s and Q3 = %s, so IQR = %s." % (num(q1), num(q3), num(iqr)))
    if k == 2:
        q1, q3 = R.randint(20, 40), R.randint(45, 70)
        iqr = q3 - q1
        up = q3 + 1.5 * iqr
        return nq("For a set of %s data, Q1 = %d and Q3 = %d. Using the 1.5 × IQR rule, values above what number are outliers?" % (what, q1, q3), up,
                  [q3 + iqr, q3 * 1.5, q1 + 1.5 * iqr, up + iqr], "", "IQR = %d, so the upper fence is %d + 1.5 × %d = %s." % (iqr, q3, iqr, num(up)))
    if k == 3:
        z = R.choice([-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2])
        p = Phi(z) * 100
        return nq("In a normal distribution, about what percent of values lie below z = %s?" % d(z, 1), p, [100 - p, abs(z) * 34, 50 + abs(z) * 10, p / 2], "%",
                  "Using the standard normal table, P(Z &lt; %s) ≈ %s%%." % (d(z, 1), num(p)))
    if k == 4:
        a, b = R.randint(2, 5), R.randint(-20, 20)
        mu, sd = R.randint(10, 60), R.randint(2, 9)
        return item("Each value of a data set with mean %d and standard deviation %d is multiplied by %d and then %d is added. What are the new mean and standard deviation?" % (mu, sd, a, b) if b >= 0 else
                    "Each value of a data set with mean %d and standard deviation %d is multiplied by %d and then %d is subtracted. What are the new mean and standard deviation?" % (mu, sd, a, -b),
                    "mean %d, SD %d" % (a * mu + b, a * sd), ["mean %d, SD %d" % (a * mu + b, a * sd + b), "mean %d, SD %d" % (a * mu, a * sd), "mean %d, SD %d" % (a * mu + b, sd)],
                    "Multiplying scales both; adding a constant shifts the mean but not the SD.")
    if k == 5:
        return bank([
            ("A distribution with a long tail to the right is", "skewed right, with mean greater than median", ["skewed left, with mean less than median", "symmetric", "skewed right, with mean less than median"],
             "The few large values pull the mean toward the tail."),
            ("Which measure of center is resistant to outliers?", "the median", ["the mean", "the range", "the standard deviation"], "Extreme values barely move the median."),
            ("Which measure of spread is resistant to outliers?", "the interquartile range", ["the standard deviation", "the range", "the variance"], "IQR uses only the middle 50%."),
            ("A percentile of 80 means a value is", "greater than or equal to 80% of the data", ["80% of the maximum", "80 points above the mean", "in the top 80% of the data"],
             "Percentile = percent of values at or below it."),
            ("To compare distributions, describe", "shape, center, spread and unusual features in context", ["only the mean", "only the largest value", "only the sample size"],
             "Always compare SOCS (shape, outliers, center, spread)."),
            ("In a normal distribution, about 95% of values are within", "2 standard deviations of the mean", ["1 standard deviation of the mean", "3 standard deviations of the mean", "the IQR"],
             "68–95–99.7 rule."),
        ])(R, lv)
    mu, sd = R.randint(40, 80), R.randint(4, 10)
    k2 = R.choice([1, 2])
    return item("The %s is approximately normal with mean %d and SD %d. About what percent of values are between %d and %d?" % (what, mu, sd, mu - k2 * sd, mu + k2 * sd),
                {1: "68%", 2: "95%"}[k2], ["50%", "99.7%", {1: "95%", 2: "68%"}[k2]], "By the empirical rule, %s of values are within %d SD of the mean." % ({1: "68%", 2: "95%"}[k2], k2))


REG_CTX = [("hours studied", "test score"), ("temperature (°F)", "ice cream sales"), ("age of a car (years)", "price (thousand dollars)"),
           ("height (cm)", "arm span (cm)"), ("advertising spending", "monthly sales"), ("study time (hours)", "GPA"),
           ("fertilizer (kg)", "crop yield (bushels)"), ("distance (miles)", "delivery time (minutes)"), ("square footage", "home price (thousand dollars)"),
           ("minutes of exercise", "resting heart rate")]


def stat_two(R, lv):
    k = R.randrange(6)
    x, y = R.choice(REG_CTX)
    a, b = R.randint(5, 60), R.choice([0.5, 1.2, 2, 2.5, 3, 4.5, -0.8, -1.5, -2])
    if k == 0:
        xv = R.randint(2, 20)
        yh = a + b * xv
        return nq("The least-squares regression line is ŷ = %d %s %s x, where x is %s and y is %s. Predict y when x = %d." % (a, "+" if b > 0 else "−", num(abs(b)), x, y, xv),
                  yh, [a * xv + b, b * xv, a + b, yh + a], "", "ŷ = %d %s %s(%d) = %s." % (a, "+" if b > 0 else "−", num(abs(b)), xv, num(yh))) if yh > 0 else None
    if k == 1:
        xv = R.randint(2, 20)
        yh = a + b * xv
        res = R.choice([-6, -4, -3, -2, 2, 3, 5, 7])
        yo = yh + res
        return item("For ŷ = %d %s %s x (x = %s), a point has x = %d and y = %s. What is the residual?" % (a, "+" if b > 0 else "−", num(abs(b)), x, xv, num(yo)),
                    num(res), [num(-res), num(yo), num(yh), num(res * 2)], "Residual = y − ŷ = %s − %s = %s." % (num(yo), num(yh), num(res)))
    if k == 2:
        return item("The slope of the regression line predicting %s from %s is %s. Which interpretation is correct?" % (y, x, num(b)),
                    "For each 1-unit increase in %s, the predicted %s %s by %s." % (x, y, "increases" if b > 0 else "decreases", num(abs(b))),
                    ["For each 1-unit increase in %s, the %s %s by exactly %s." % (x, y, "increases" if b > 0 else "decreases", num(abs(b))),
                     "For each 1-unit increase in %s, the predicted %s %s by %s." % (y, x, "increases" if b > 0 else "decreases", num(abs(b))),
                     "When %s is 0, the predicted %s is %s." % (x, y, num(b))],
                    "The slope is the predicted change in y for each 1-unit increase in x.")
    if k == 3:
        r = R.choice([0.3, 0.45, 0.6, 0.7, 0.8, 0.85, 0.9, -0.5, -0.7, -0.9])
        return nq("The correlation between %s and %s is r = %s. What percent of the variation in %s is explained by the linear model?" % (x, y, d(r, 2), y),
                  r * r * 100, [abs(r) * 100, (1 - r * r) * 100, abs(r) * 50, r * r * 10], "%", "r² = (%s)² = %s, so %s%%." % (d(r, 2), d(r * r, 4), num(r * r * 100)))
    if k == 4:
        n1, n2 = R.randint(20, 80), R.randint(20, 80)
        y1, y2 = R.randint(5, n1 - 5), R.randint(5, n2 - 5)
        g1, g2 = R.choice([("freshmen", "seniors"), ("boys", "girls"), ("morning class", "afternoon class"), ("city residents", "rural residents")])
        return nq("In a two-way table, %d of %d %s and %d of %d %s said yes. What proportion of %s said yes?" % (y1, n1, g1, y2, n2, g2, g1),
                  F(y1, n1), [F(y1, y1 + y2), F(y1 + y2, n1 + n2), F(y1, n1 + n2), F(n1 - y1, n1)], "",
                  "Conditional proportion: %d/%d = %s." % (y1, n1, d(y1 / n1, 3)))
    return bank([
        ("Correlation does not imply causation because", "a lurking variable may affect both variables", ["r is always small", "scatterplots are inaccurate", "the slope may be negative"],
         "Only a well-designed experiment shows causation."),
        ("A residual plot with a clear curved pattern means", "a linear model is not appropriate", ["the linear model is a good fit", "r = 1", "there are no outliers"],
         "A good linear fit leaves a random scatter of residuals."),
        ("Extrapolation means", "predicting outside the range of the x-values used", ["predicting within the data range", "removing outliers", "computing r"],
         "Predictions far outside the data are unreliable."),
        ("Which value of r shows the strongest linear relationship?", "−0.92", ["0.75", "0.10", "−0.50"], "Strength is |r|; −0.92 is closest to ±1."),
        ("A point with an x-value far from the others that changes the slope a lot is", "influential", ["a residual", "a lurking variable", "a confounding variable"],
         "High-leverage points can be influential."),
        ("The units of the correlation r are", "none: r has no units", ["the units of y", "the units of x", "units of y per unit of x"], "r is standardized."),
    ])(R, lv)


COLLECT = [
    ("A sample in which every group of n individuals has an equal chance of being chosen is a", "simple random sample", ["stratified random sample", "cluster sample", "convenience sample"],
     "Every possible sample of size n is equally likely."),
    ("Dividing the population into similar groups and taking an SRS from each group is", "stratified random sampling", ["cluster sampling", "systematic random sampling", "a census"],
     "Strata are similar within; sample from every stratum."),
    ("Choosing a few groups at random and sampling everyone in them is", "cluster sampling", ["stratified random sampling", "simple random sampling", "voluntary response sampling"],
     "Clusters are chosen at random, then all individuals in them are used."),
    ("A radio host asks listeners to call in with their opinion. This is", "a voluntary response sample", ["a simple random sample", "a stratified sample", "a census"],
     "People choose themselves; strong opinions are overrepresented."),
    ("Sampling whoever is easiest to reach is", "convenience sampling", ["cluster sampling", "stratified sampling", "random assignment"], "It is likely to be biased."),
    ("Undercoverage occurs when", "some groups in the population are left out of the sampling frame", ["people refuse to answer", "the question is worded poorly", "the sample is too large"],
     "The sampling frame misses part of the population."),
    ("Nonresponse bias occurs when", "people chosen for the sample do not respond", ["the question is leading", "some people are left out of the frame", "the sample is random"],
     "Those who respond may differ from those who do not."),
    ("A question worded to push people toward one answer causes", "response bias", ["undercoverage", "nonresponse", "sampling variability"], "Wording affects answers."),
    ("The main difference between an experiment and an observational study is that an experiment", "imposes treatments on the subjects", ["uses a larger sample", "always uses animals", "has no variability"],
     "Only experiments assign treatments."),
    ("Random assignment of treatments in an experiment", "creates roughly equivalent groups so causation can be concluded", ["allows results to be generalized to the population", "removes all variability", "makes the study observational"],
     "Random assignment balances other variables between groups."),
    ("Random selection of subjects from a population", "allows results to be generalized to that population", ["proves causation", "removes the need for a control group", "eliminates confounding"],
     "Random sampling → generalize; random assignment → causation."),
    ("In a double-blind experiment,", "neither the subjects nor those measuring the response know who gets which treatment", ["only the subjects do not know", "there is no control group", "there are two treatments"],
     "Blinding both reduces bias."),
    ("A placebo is used to", "control for the effect of believing you are being treated", ["increase the sample size", "make the study observational", "measure the response"],
     "The placebo effect is real; a fake treatment controls for it."),
    ("Grouping similar experimental units and randomly assigning treatments within each group is", "blocking", ["stratifying", "clustering", "blinding"],
     "A randomized block design reduces variability."),
    ("A matched pairs design", "compares two treatments on pairs of similar units or on the same unit", ["uses three treatments", "has no randomization", "uses only one subject"],
     "Each pair gets both treatments in random order, or one of each."),
    ("A variable that is related to both the explanatory and response variables and is not controlled is", "a confounding variable", ["a response variable", "a treatment", "a placebo"],
     "Its effect cannot be separated from the treatment."),
    ("The variable that the researcher changes in an experiment is the", "explanatory variable (factor)", ["response variable", "confounding variable", "lurking variable"],
     "The response is what is measured."),
    ("Why is replication important in an experiment?", "using many units reduces the effect of chance variation", ["it makes the study observational", "it removes the need for randomization", "it removes bias in the question"],
     "Larger groups give more reliable comparisons."),
    ("A census", "collects data from every individual in the population", ["uses a random sample", "is always cheaper than a sample", "never has bias"], "Censuses are often impractical."),
    ("Which sampling method is most likely to be biased?", "asking the first 50 people who enter a gym", ["choosing 50 names at random from a full list", "an SRS from each grade", "a systematic sample from a random start"],
     "Convenience samples do not represent the population."),
]


def stat_collect(R, lv):
    k = R.randrange(4)
    if k <= 1:
        q, a, w, e = R.choice(COLLECT)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, e)
    if k == 2:
        pop, grp = R.choice([("students at a school", "grade level"), ("employees of a company", "department"), ("voters in a state", "county"),
                              ("residents of a city", "neighborhood"), ("members of a club", "age group"), ("patients at a hospital", "ward")])
        n, g = R.choice([40, 60, 80, 100, 120]), R.choice([4, 5])
        return item("To survey %d %s, a researcher takes an SRS of %d from each %s (%d groups). What type of sample is this?" % (n, pop, n // g, grp, g),
                    "a stratified random sample", ["a cluster sample", "a simple random sample", "a systematic random sample"],
                    "Each %s is a stratum, and an SRS is taken from every stratum." % grp)
    N, n = R.choice([(500, 50), (1000, 100), (1200, 60), (800, 40), (900, 30), (2000, 100)])
    kk = N // n
    return nq("A systematic random sample of %d is taken from a list of %s names. Every how-many-th name should be chosen after a random start?" % (n, "{:,}".format(N)),
              kk, [n, N, kk * 2, kk + 10], "", "Interval = %s ÷ %d = %d; choose a random start from 1 to %d, then every %dth name." % ("{:,}".format(N), n, kk, kk, kk))


def stat_prob(R, lv):
    k = R.randrange(7)
    if k == 0:
        n, p, x = R.randint(5, 12), R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7]), None
        x = R.randint(0, min(n, 4))
        v = math.comb(n, x) * p ** x * (1 - p) ** (n - x)
        return item("X is binomial with n = %d and p = %s. Find P(X = %d)." % (n, d(p, 2), x), d(v, 4),
                    [d(p ** x * (1 - p) ** (n - x), 4), d(math.comb(n, x) * p ** x, 4), d(1 - v, 4), d(x / n, 4)],
                    "P(X = %d) = C(%d, %d)(%s)<sup>%d</sup>(%s)<sup>%d</sup> = %s." % (x, n, x, d(p, 2), x, d(1 - p, 2), n - x, d(v, 4)))
    if k == 1:
        n, p = R.randint(10, 200), R.choice([0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8])
        mu, sd = n * p, math.sqrt(n * p * (1 - p))
        if R.random() < .5:
            return nq("X is binomial with n = %d and p = %s. What is the mean of X?" % (n, d(p, 2)), mu, [n * (1 - p), sd, n * p * (1 - p), mu / 2], "",
                      "μ = np = %d × %s = %s." % (n, d(p, 2), num(mu)))
        return nq("X is binomial with n = %d and p = %s. What is the standard deviation of X?" % (n, d(p, 2)), sd, [n * p * (1 - p), mu, math.sqrt(n * p), sd * 2], "",
                  "σ = √(np(1 − p)) = √(%d × %s × %s) = %s." % (n, d(p, 2), d(1 - p, 2), num(sd)))
    if k == 2:
        p, kk = R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5]), R.randint(2, 6)
        v = (1 - p) ** (kk - 1) * p
        return item("A player makes a free throw with probability %s. What is the probability that the first make is on attempt %d?" % (d(p, 2), kk), d(v, 4),
                    [d(p ** (kk - 1) * (1 - p), 4), d((1 - p) ** kk, 4), d(kk * p, 4) if kk * p < 1 else d(p / kk, 4), d(p, 4)],
                    "Geometric: (1 − p)<sup>%d</sup>p = %s<sup>%d</sup> × %s = %s." % (kk - 1, d(1 - p, 2), kk - 1, d(p, 2), d(v, 4)))
    if k == 3:
        vals = sorted(R.sample(range(0, 10), 3))
        ps = R.choice([(0.2, 0.5, 0.3), (0.1, 0.6, 0.3), (0.25, 0.25, 0.5), (0.3, 0.3, 0.4), (0.4, 0.4, 0.2), (0.5, 0.2, 0.3)])
        ev = sum(v * p for v, p in zip(vals, ps))
        return nq("A random variable takes the values %d, %d and %d with probabilities %s, %s and %s. What is its expected value?" % (vals[0], vals[1], vals[2], d(ps[0], 2), d(ps[1], 2), d(ps[2], 2)),
                  ev, [sum(vals) / 3, max(vals) * max(ps), ev + 1, sum(vals) * 0.5], "", "E(X) = Σ x·P(x) = %s." % num(ev)) if ev > 0 else None
    if k == 4:
        m1, s1, m2, s2 = R.randint(10, 50), R.randint(2, 8), R.randint(10, 50), R.randint(2, 8)
        sd = math.sqrt(s1 * s1 + s2 * s2)
        what = R.choice(["X + Y", "X − Y"])
        mu = m1 + m2 if what == "X + Y" else m1 - m2
        return item("X and Y are independent with μ<sub>X</sub> = %d, σ<sub>X</sub> = %d, μ<sub>Y</sub> = %d, σ<sub>Y</sub> = %d. What are the mean and SD of %s?" % (m1, s1, m2, s2, what),
                    "mean %d, SD %s" % (mu, num(sd)), ["mean %d, SD %d" % (mu, s1 + s2), "mean %d, SD %s" % (mu, num(abs(s1 - s2))) if s1 != s2 else "mean %d, SD 0" % mu,
                                                       "mean %d, SD %s" % (m1 + m2 if what == "X − Y" else m1 - m2, num(sd))],
                    "Means add or subtract; variances add for independent variables: SD = √(%d² + %d²) = %s." % (s1, s2, num(sd)))
    if k == 5:
        a, b, ab = R.choice([(0.4, 0.5, 0.2), (0.3, 0.6, 0.18), (0.5, 0.4, 0.1), (0.6, 0.3, 0.15), (0.25, 0.4, 0.1), (0.7, 0.5, 0.35)])
        what = R.choice(["P(A or B)", "P(A | B)", "independent"])
        if what == "P(A or B)":
            return item("P(A) = %s, P(B) = %s and P(A and B) = %s. Find P(A or B)." % (d(a, 2), d(b, 2), d(ab, 2)), d(a + b - ab, 2),
                        [d(a + b, 2) if a + b <= 1 else d(a * b, 2), d(a * b, 2) if a * b != ab else d(1 - ab, 2), d(ab, 2)], "P(A or B) = P(A) + P(B) − P(A and B).")
        if what == "P(A | B)":
            return item("P(A) = %s, P(B) = %s and P(A and B) = %s. Find P(A | B)." % (d(a, 2), d(b, 2), d(ab, 2)), d(ab / b, 2),
                        [d(ab / a, 2), d(ab, 2), d(a * b, 2) if abs(a * b - ab / b) > .005 else d(1 - ab / b, 2)], "P(A | B) = P(A and B)/P(B) = %s/%s." % (d(ab, 2), d(b, 2)))
        ind = abs(a * b - ab) < 1e-9
        return item("P(A) = %s, P(B) = %s and P(A and B) = %s. Are A and B independent?" % (d(a, 2), d(b, 2), d(ab, 2)),
                    "Yes, because P(A)·P(B) = P(A and B)" if ind else "No, because P(A)·P(B) ≠ P(A and B)",
                    ["No, because P(A)·P(B) ≠ P(A and B)" if ind else "Yes, because P(A)·P(B) = P(A and B)", "Yes, because they are mutually exclusive", "No, because P(A) + P(B) ≠ 1"],
                    "P(A)·P(B) = %s and P(A and B) = %s." % (d(a * b, 2), d(ab, 2)))
    n = R.randint(5, 12)
    r = R.randint(2, min(4, n - 1))
    if R.random() < .5:
        return nq("In how many ways can a committee of %d be chosen from %d people?" % (r, n), math.comb(n, r), [math.perm(n, r), n * r, math.comb(n, r) * 2, n ** r], "",
                  "Order does not matter: C(%d, %d) = %d." % (n, r, math.comb(n, r)))
    return nq("In how many ways can %d people finish first, second and so on in a race of %d runners (top %d places)?" % (r, n, r), math.perm(n, r),
              [math.comb(n, r), n * r, n ** r, math.perm(n, r) // 2], "", "Order matters: P(%d, %d) = %d." % (n, r, math.perm(n, r)))


def stat_samp(R, lv):
    k = R.randrange(6)
    who, act = R.choice(PROP_CTX)
    if k == 0:
        p, n = R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), R.choice([50, 100, 150, 200, 400, 500, 1000])
        sd = math.sqrt(p * (1 - p) / n)
        return item("%d%% of %s %s. For random samples of %d, what is the standard deviation of the sample proportion p̂?" % (round(p * 100), who, act, n), d(sd, 4),
                    [d(math.sqrt(p * (1 - p)), 4), d(p * (1 - p) / n, 4), d(math.sqrt(p / n), 4)], "σ<sub>p̂</sub> = √(p(1 − p)/n) = √(%s × %s / %d) = %s." % (d(p, 2), d(1 - p, 2), n, d(sd, 4)))
    if k == 1:
        what, unit = R.choice(MEAN_CTX)
        mu, s, n = R.randint(20, 90), R.randint(4, 20), R.choice([16, 25, 36, 49, 64, 100])
        return nq("The %s has mean %d %s and SD %d %s. What is the standard deviation of the sample mean for samples of size %d?" % (what, mu, unit, s, unit, n),
                  s / math.sqrt(n), [s / n, s, s * math.sqrt(n), s / math.sqrt(n) * 2], unit, "σ<sub>x̄</sub> = σ/√n = %d/√%d = %s %s." % (s, n, num(s / math.sqrt(n)), unit))
    if k == 2:
        p, n = R.choice([0.1, 0.2, 0.3, 0.5, 0.6, 0.8, 0.9, 0.95, 0.05]), R.choice([20, 30, 40, 50, 80, 100, 200])
        ok = n * p >= 10 and n * (1 - p) >= 10
        return item("For samples of size %d from a population with p = %s, is the sampling distribution of p̂ approximately normal?" % (n, d(p, 2)),
                    "Yes: np and n(1 − p) are both at least 10" if ok else "No: np or n(1 − p) is less than 10",
                    ["No: np or n(1 − p) is less than 10" if ok else "Yes: np and n(1 − p) are both at least 10", "Yes: n is at least 30", "No: p must be 0.5"],
                    "np = %s and n(1 − p) = %s." % (num(n * p), num(n * (1 - p))))
    if k == 3:
        what, unit = R.choice(MEAN_CTX)
        mu, s, n = R.randint(30, 90), R.randint(6, 18), R.choice([25, 36, 49, 64, 100])
        x = mu + R.choice([1, 1.5, 2, -1, -1.5, -2]) * s / math.sqrt(n)
        z = (x - mu) / (s / math.sqrt(n))
        pr = 1 - Phi(z) if z > 0 else Phi(z)
        return item("The %s is normal with mean %d %s and SD %d %s. For an SRS of %d, what is the probability that x̄ is %s %s %s?" % (what, mu, unit, s, unit, n, "above" if z > 0 else "below", num(x), unit),
                    d(pr, 4), [d(1 - pr, 4), d(1 - Phi(abs(x - mu) / s), 4), d(pr / 2, 4)], "z = (%s − %d)/(%d/√%d) = %s, so P = %s." % (num(x), mu, s, n, d(z, 2), d(pr, 4)))
    if k == 4:
        return bank([
            ("The central limit theorem says that for large n, the sampling distribution of x̄ is", "approximately normal, whatever the population shape",
             ["exactly the same as the population", "always skewed", "uniform"], "Rule of thumb: n ≥ 30."),
            ("As the sample size increases, the standard deviation of the sampling distribution", "decreases", ["increases", "stays the same", "becomes the population SD"],
             "σ<sub>x̄</sub> = σ/√n."),
            ("A statistic is unbiased if", "the mean of its sampling distribution equals the parameter", ["it has a small standard deviation", "the sample is large", "it never varies"],
             "Unbiased means centered on the true value."),
            ("To cut the standard deviation of x̄ in half, the sample size must be", "multiplied by 4", ["doubled", "halved", "multiplied by 8"], "σ/√(4n) = ½ σ/√n."),
            ("The 10% condition checks that", "the sample is less than 10% of the population, so observations are nearly independent",
             ["the sample size is at least 10", "np is at least 10", "the data are normal"], "Sampling without replacement is OK if n ≤ 0.1N."),
            ("A parameter describes", "a population", ["a sample", "a sampling distribution only", "a random variable only"], "A statistic describes a sample."),
        ])(R, lv)
    p, n = R.choice([0.3, 0.4, 0.5, 0.6, 0.7]), R.choice([100, 200, 400, 500])
    return nq("If %d%% of %s %s, what is the mean of the sampling distribution of p̂ for samples of %d?" % (round(p * 100), who, act, n), p * 100, [p * n, (1 - p) * 100, 50, p * 50], "%",
              "μ<sub>p̂</sub> = p = %d%%." % round(p * 100))


def stat_prop(R, lv):
    k = R.randrange(7)
    who, act = R.choice(PROP_CTX)
    n = R.choice([100, 150, 200, 250, 300, 400, 500, 600, 800, 1000])
    x = round(n * R.uniform(0.15, 0.85))
    ph = x / n
    if k == 0:
        c = R.choice([90, 95, 99])
        z = ZS[c]
        me = z * math.sqrt(ph * (1 - ph) / n)
        return item("In a random sample of %d %s, %d %s. Find a %d%% confidence interval for the true proportion. (z* = %s)" % (n, who, x, act, c, d(z, 3)),
                    "(%s, %s)" % (d(ph - me), d(ph + me)), ["(%s, %s)" % (d(ph - me / 2), d(ph + me / 2)), "(%s, %s)" % (d(ph - z * math.sqrt(ph * (1 - ph))), d(min(.999, ph + z * math.sqrt(ph * (1 - ph))))),
                                                            "(%s, %s)" % (d(ph - 2 * me), d(min(.999, ph + 2 * me)))],
                    "p̂ = %s, ME = %s√(%s × %s / %d) = %s." % (d(ph), d(z, 3), d(ph), d(1 - ph), n, d(me)))
    if k == 1:
        p0 = R.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7])
        z = (ph - p0) / math.sqrt(p0 * (1 - p0) / n)
        return item("H<sub>0</sub>: p = %s. In a sample of %d %s, %d %s. What is the test statistic?" % (d(p0, 2), n, who, x, act), "z = " + d(z, 2),
                    ["z = " + d((ph - p0) / math.sqrt(ph * (1 - ph) / n) + (0.3 if abs(z) < 0.2 else 0), 2), "z = " + d((ph - p0) / (p0 * (1 - p0) / n) ** 0.5 / math.sqrt(n), 2), "z = " + d(-z, 2)],
                    "z = (p̂ − p₀)/√(p₀(1 − p₀)/n) = (%s − %s)/√(%s × %s / %d) = %s." % (d(ph), d(p0, 2), d(p0, 2), d(1 - p0, 2), n, d(z, 2)))
    if k == 2:
        z = R.choice([1.2, 1.5, 1.75, 1.96, 2.1, 2.33, 2.5, 2.8, -1.4, -1.8, -2.2, -2.6])
        alt = R.choice([">", "<", "≠"])
        if alt == ">":
            pv = 1 - Phi(z)
        elif alt == "<":
            pv = Phi(z)
        else:
            pv = 2 * (1 - Phi(abs(z)))
        return item("A one-proportion z test of H<sub>0</sub>: p = p₀ against H<sub>a</sub>: p %s p₀ gives z = %s. What is the P-value?" % (alt, d(z, 2)), d(pv, 4),
                    [d(1 - pv, 4), d(pv / 2, 4) if alt == "≠" else d(min(1, 2 * pv), 4), d(Phi(-abs(z)) if alt == "≠" else 2 * (1 - Phi(abs(z))), 4)],
                    "Use the standard normal distribution: P-value = %s." % d(pv, 4))
    if k == 3:
        pv, a = R.choice([0.003, 0.012, 0.021, 0.038, 0.046, 0.062, 0.08, 0.15, 0.27]), R.choice([0.01, 0.05, 0.1])
        rej = pv < a
        return item("A test gives P-value = %s at significance level α = %s. What is the conclusion about %s who %s?" % (d(pv), d(a, 2), who, act),
                    "Reject H₀: there is convincing evidence for Hₐ" if rej else "Fail to reject H₀: there is not convincing evidence for Hₐ",
                    ["Fail to reject H₀: there is not convincing evidence for Hₐ" if rej else "Reject H₀: there is convincing evidence for Hₐ", "Accept H₀: H₀ is proven true", "Reject Hₐ: H₀ is proven true"],
                    "Compare: %s %s %s." % (d(pv), "&lt;" if rej else "≥", d(a, 2)))
    if k == 4:
        me, c = R.choice([0.01, 0.02, 0.03, 0.04, 0.05]), R.choice([90, 95, 99])
        z = ZS[c]
        nn = math.ceil((z / me) ** 2 * 0.25)
        return nq("How large a sample is needed to estimate the proportion of %s who %s within %d percentage points with %d%% confidence? (use p* = 0.5, z* = %s)" % (who, act, round(me * 100), c, d(z, 3)),
                  nn, [math.ceil((z / me) ** 2 * 0.5), math.ceil(z / me), math.ceil((z / me) ** 2), nn // 2], "", "n = (z*/ME)² × 0.25 = (%s/%s)² × 0.25 → %s." % (d(z, 3), d(me, 2), "{:,}".format(nn)))
    if k == 5:
        n2 = R.choice([100, 200, 300, 400])
        x2 = round(n2 * R.uniform(0.15, 0.85))
        p2 = x2 / n2
        return item("In two random samples, %d of %d and %d of %d %s %s. What is p̂₁ − p̂₂?" % (x, n, x2, n2, who, act), d(ph - p2),
                    [d((x + x2) / (n + n2)), d(p2 - ph), d(ph + p2) if ph + p2 < 1 else d((x - x2) / (n + n2))], "p̂₁ − p̂₂ = %s − %s = %s." % (d(ph), d(p2), d(ph - p2)))
    return bank([
        ("A Type I error is", "rejecting H₀ when H₀ is true", ["failing to reject H₀ when H₀ is false", "accepting Hₐ when Hₐ is true", "using the wrong test"],
         "The probability of a Type I error is α."),
        ("A Type II error is", "failing to reject H₀ when H₀ is false", ["rejecting H₀ when H₀ is true", "rejecting Hₐ", "using α = 0.05"],
         "Power = 1 − P(Type II error)."),
        ("A 95% confidence level means", "about 95% of intervals made this way capture the true parameter", ["there is a 95% chance p is in this interval", "95% of the data are in the interval", "the sample is 95% accurate"],
         "Confidence refers to the method, not one interval."),
        ("To make a confidence interval narrower, you can", "increase the sample size", ["increase the confidence level", "decrease the sample size", "use a larger z*"], "ME = z*√(p̂(1 − p̂)/n)."),
        ("The power of a test increases when", "the sample size increases", ["α decreases", "the effect size decreases", "the standard deviation increases"],
         "More data make a real difference easier to detect."),
        ("A P-value is", "the probability of a result at least as extreme as the sample, assuming H₀ is true", ["the probability H₀ is true", "the probability Hₐ is true", "the significance level"],
         "Small P-values are evidence against H₀."),
        ("Which is a condition for a one-proportion z interval?", "np̂ ≥ 10 and n(1 − p̂) ≥ 10", ["n ≥ 30", "the population is normal", "σ is known"], "The large counts condition."),
    ])(R, lv)


TSTAR = {(9, 95): 2.262, (14, 95): 2.145, (19, 95): 2.093, (24, 95): 2.064, (29, 95): 2.045, (9, 90): 1.833, (14, 90): 1.761, (19, 90): 1.729,
         (24, 90): 1.711, (29, 90): 1.699, (9, 99): 3.250, (14, 99): 2.977, (19, 99): 2.861, (24, 99): 2.797, (29, 99): 2.756}


def stat_mean(R, lv):
    k = R.randrange(6)
    what, unit = R.choice(MEAN_CTX)
    n = R.choice([10, 15, 20, 25, 30])
    xb, s = R.randint(20, 90) + R.choice([0, 0.5, 0.2, 0.8]), R.randint(3, 15) + R.choice([0, 0.4, 0.6])
    se = s / math.sqrt(n)
    if k == 0:
        c = R.choice([90, 95, 99])
        t = TSTAR[(n - 1, c)]
        me = t * se
        return item("A random sample of %d gives a mean %s of %s %s with s = %s. Find the %d%% confidence interval for μ. (t* = %s)" % (n, what, num(xb), unit, num(s), c, d(t, 3)),
                    "(%s, %s)" % (d(xb - me, 2), d(xb + me, 2)), ["(%s, %s)" % (d(xb - t * s, 2), d(xb + t * s, 2)), "(%s, %s)" % (d(xb - me / 2, 2), d(xb + me / 2, 2)),
                                                                  "(%s, %s)" % (d(xb - 1.96 * s / n, 2), d(xb + 1.96 * s / n, 2))],
                    "x̄ ± t*·s/√n = %s ± %s × %s/√%d = %s ± %s." % (num(xb), d(t, 3), num(s), n, num(xb), d(me, 2)))
    if k == 1:
        return nq("A one-sample t interval uses a random sample of %d %s measurements. How many degrees of freedom does it have?" % (n, what), n - 1, [n, n - 2, n + 1, 2 * n - 2], "",
                  "df = n − 1 = %d." % (n - 1))
    if k == 2:
        mu0 = round(xb + R.choice([-3, -2, -1.5, 1, 2, 2.5, 3]) * se, 1)
        t = (xb - mu0) / se
        return item("H<sub>0</sub>: μ = %s %s. A sample of %d has x̄ = %s and s = %s. What is the t statistic?" % (num(mu0), unit, n, num(xb), num(s)), "t = " + d(t, 2),
                    ["t = " + d((xb - mu0) / s, 2), "t = " + d((xb - mu0) / (s / n), 2), "t = " + d(-t, 2)], "t = (x̄ − μ₀)/(s/√n) = (%s − %s)/(%s/√%d) = %s." % (num(xb), num(mu0), num(s), n, d(t, 2)))
    if k == 3:
        dbar, sd = R.choice([1.2, 2.5, 3.1, 4.0, -1.5, -2.2]), R.choice([2.0, 3.5, 4.2, 5.0])
        t = dbar / (sd / math.sqrt(n))
        return item("In a matched pairs study of %s, %d subjects were measured before and after. The mean difference is %s %s with SD %s. Find the t statistic for H<sub>0</sub>: μ<sub>d</sub> = 0." % (what, n, num(dbar), unit, num(sd)),
                    "t = " + d(t, 2), ["t = " + d(dbar / sd, 2), "t = " + d(dbar / (sd / n), 2), "t = " + d(-t, 2)], "t = d̄/(s<sub>d</sub>/√n) = %s/(%s/√%d) = %s; df = %d." % (num(dbar), num(sd), n, d(t, 2), n - 1))
    if k == 4:
        return nq("A sample of %d %s values has standard deviation s = %s %s. What is the standard error of the mean?" % (n, what, num(s), unit), se,
                  [s / n, s, s * math.sqrt(n), se * 2], unit, "SE = s/√n = %s/√%d = %s." % (num(s), n, num(se)))
    return bank([
        ("Why use t instead of z for inference about a mean?", "σ is unknown and is estimated by s", ["the sample is always small", "the data are categorical", "the population is skewed"],
         "Estimating σ adds variability, so t has heavier tails."),
        ("As degrees of freedom increase, the t distribution", "gets closer to the standard normal distribution", ["gets more spread out", "becomes skewed", "becomes uniform"],
         "Large df → t ≈ z."),
        ("A matched pairs t procedure is used when", "each observation in one group is paired with one in the other", ["the two samples are independent", "the data are categorical", "σ is known"],
         "Analyze the differences as one sample."),
        ("Which is a condition for a one-sample t interval?", "random sample and a roughly normal population or n ≥ 30", ["np ≥ 10", "σ is known", "the sample is exactly 30"],
         "Check Random, 10%, and Normal/Large Sample."),
        ("A 95% t interval for μ is (12.1, 15.3). Which value of μ₀ would a two-sided test at α = 0.05 reject?", "16", ["13", "14.5", "12.5"],
         "Values outside the interval are rejected."),
        ("For two independent samples, the test for a difference in means uses", "a two-sample t test", ["a matched pairs t test", "a chi-square test", "a one-proportion z test"],
         "Use the two-sample t procedure."),
    ])(R, lv)


def stat_chi(R, lv):
    k = R.randrange(6)
    if k == 0:
        r_, c_ = R.randint(2, 4), R.randint(2, 5)
        return nq("A chi-square test for independence uses a two-way table with %d rows and %d columns. How many degrees of freedom are there?" % (r_, c_),
                  (r_ - 1) * (c_ - 1), [r_ * c_, r_ * c_ - 1, r_ + c_ - 2, (r_ - 1) * c_], "", "df = (r − 1)(c − 1) = %d × %d = %d." % (r_ - 1, c_ - 1, (r_ - 1) * (c_ - 1)))
    if k == 1:
        cats = R.randint(3, 8)
        return nq("A chi-square goodness-of-fit test has %d categories. How many degrees of freedom are there?" % cats, cats - 1, [cats, cats - 2, cats + 1, 2 * cats], "",
                  "df = number of categories − 1 = %d." % (cats - 1))
    if k == 2:
        rt, ct, N = R.randint(20, 90), R.randint(20, 90), R.choice([100, 120, 150, 200, 250])
        e = rt * ct / N
        return nq("In a two-way table with grand total %d, a row total is %d and a column total is %d. What is the expected count for that cell?" % (N, rt, ct), e,
                  [rt * ct, rt / ct * N, (rt + ct) / 2, e * 2], "", "Expected = (row total × column total)/grand total = %d × %d / %d = %s." % (rt, ct, N, num(e)))
    if k == 3:
        n_ = R.randint(3, 5)
        N = R.choice([60, 90, 120, 150, 180, 240])
        exp_ = N / n_
        obs = [round(exp_ + R.randint(-8, 8)) for _ in range(n_ - 1)]
        obs.append(N - sum(obs))
        if min(obs) <= 0:
            return None
        chi = sum((o - exp_) ** 2 / exp_ for o in obs)
        what = R.choice(["die faces", "candy colors", "days of the week a store is busiest", "favorite seasons", "blood types in a sample", "lunch choices"])
        return item("A test checks whether %d %s are equally common. Observed counts: %s (total %d). What is the chi-square statistic?" % (n_, what, ", ".join(map(str, obs)), N),
                    d(chi, 2), [d(sum(abs(o - exp_) for o in obs) / exp_, 2), d(sum((o - exp_) ** 2 for o in obs), 2), d(chi / n_, 2)],
                    "Expected = %s each; χ² = Σ (O − E)²/E = %s." % (num(exp_), d(chi, 2)))
    if k == 4:
        return bank([
            ("Which test checks whether a categorical variable fits a claimed distribution?", "chi-square goodness-of-fit test", ["chi-square test for independence", "two-sample t test", "one-proportion z test"],
             "One categorical variable, one sample, compared with claimed proportions."),
            ("Which test checks for an association between two categorical variables in one sample?", "chi-square test for independence",
             ["chi-square test for homogeneity", "chi-square goodness-of-fit test", "matched pairs t test"], "One sample, two variables."),
            ("Which test compares the distribution of a categorical variable across several populations?", "chi-square test for homogeneity",
             ["chi-square test for independence", "goodness-of-fit test", "linear regression t test"], "Several samples or treatments, one variable."),
            ("A condition for chi-square tests is that", "all expected counts are at least 5", ["all observed counts are at least 10", "the data are normal", "n ≥ 30"],
             "Large expected counts make the chi-square model accurate."),
            ("A large chi-square statistic means", "observed counts are far from expected counts", ["observed counts match expected counts", "H₀ is true", "the sample is small"],
             "Large χ² gives a small P-value."),
            ("The chi-square distribution is", "skewed right and takes only nonnegative values", ["symmetric about 0", "skewed left", "uniform"],
             "χ² is a sum of squares."),
        ])(R, lv)
    chi, df = R.choice([(3.2, 2), (6.1, 2), (7.8, 3), (11.4, 3), (9.5, 4), (4.2, 4), (12.6, 5), (16.9, 6), (5.0, 1), (2.1, 1)])
    crit = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592}[df]
    rej = chi > crit
    return item("A chi-square test with df = %d gives χ² = %s. The critical value at α = 0.05 is %s. What is the conclusion?" % (df, d(chi, 1), d(crit)),
                "Reject H₀: the result is significant" if rej else "Fail to reject H₀: the result is not significant",
                ["Fail to reject H₀: the result is not significant" if rej else "Reject H₀: the result is significant", "Accept H₀", "Reject Hₐ"],
                "χ² = %s is %s the critical value %s." % (d(chi, 1), "greater than" if rej else "less than", d(crit)))


def stat_slope(R, lv):
    k = R.randrange(5)
    x, y = R.choice(REG_CTX)
    n = R.choice([12, 15, 20, 22, 25, 30])
    b, se = R.choice([0.8, 1.5, 2.3, 3.1, 4.2, -1.1, -2.6]), R.choice([0.3, 0.45, 0.6, 0.8, 1.1])
    if k == 0:
        t = b / se
        return item("Computer output for regressing %s on %s (n = %d) shows slope b = %s with SE = %s. What is the t statistic for H<sub>0</sub>: β = 0?" % (y, x, n, num(b), num(se)),
                    "t = " + d(t, 2), ["t = " + d(b * se, 2), "t = " + d(se / b, 2), "t = " + d(-t, 2)], "t = b/SE<sub>b</sub> = %s/%s = %s, df = %d." % (num(b), num(se), d(t, 2), n - 2))
    if k == 1:
        return nq("A t test for the slope of a regression line uses n = %d points. How many degrees of freedom are there?" % n, n - 2, [n - 1, n, n + 2, 2 * n], "", "df = n − 2 = %d." % (n - 2))
    if k == 2:
        t = R.choice([2.074, 2.101, 2.048, 2.228, 2.179])
        me = t * se
        return item("For regressing %s on %s, b = %s and SE<sub>b</sub> = %s. With t* = %s, what is the 95%% confidence interval for the slope?" % (y, x, num(b), num(se), d(t, 3)),
                    "(%s, %s)" % (d(b - me, 2), d(b + me, 2)), ["(%s, %s)" % (d(b - 1.96 * se, 2), d(b + 1.96 * se, 2)), "(%s, %s)" % (d(b - se, 2), d(b + se, 2)), "(%s, %s)" % (d(b - me / 2, 2), d(b + me / 2, 2))],
                    "b ± t*·SE = %s ± %s × %s = %s ± %s." % (num(b), d(t, 3), num(se), num(b), d(me, 2)))
    if k == 3:
        lo, hi = sorted([round(b - R.uniform(0.2, 2), 2), round(b + R.uniform(0.2, 2), 2)])
        has0 = lo < 0 < hi
        return item("A 95%% confidence interval for the slope relating %s to %s is (%s, %s). What can you conclude?" % (y, x, d(lo, 2), d(hi, 2)),
                    "There is no convincing evidence of a linear relationship (0 is in the interval)" if has0 else "There is convincing evidence of a linear relationship (0 is not in the interval)",
                    ["There is convincing evidence of a linear relationship (0 is not in the interval)" if has0 else "There is no convincing evidence of a linear relationship (0 is in the interval)",
                     "The correlation is exactly 0", "The slope is exactly the midpoint of the interval"],
                    "A slope of 0 means no linear relationship; check whether 0 is inside the interval.")
    return bank([
        ("Which is a condition for inference about the slope of a regression line?", "the residuals are roughly normal with equal spread", ["the x-values are normal", "np ≥ 10", "σ is known"],
         "LINER: Linear, Independent, Normal residuals, Equal SD, Random."),
        ("The null hypothesis for a test about a regression slope is usually", "H₀: β = 0", ["H₀: b = 0", "H₀: r = 1", "H₀: μ = 0"], "β is the population slope."),
        ("In computer regression output, the value labeled SE Coef for the slope is", "the standard error of the slope", ["the correlation", "the residual", "the y-intercept"],
         "It measures how much b varies from sample to sample."),
        ("A residual plot that fans out as x increases violates the condition of", "equal standard deviation of residuals", ["linearity", "randomness", "independence"],
         "The spread of y should be the same for all x."),
        ("The standard deviation of the residuals, s, measures", "the typical prediction error", ["the slope", "the correlation", "the number of points"],
         "s is the typical distance of points from the line."),
    ])(R, lv)


MAKERS.update({"stat_one": stat_one, "stat_two": stat_two, "stat_collect": stat_collect, "stat_prob": stat_prob, "stat_samp": stat_samp,
               "stat_prop": stat_prop, "stat_mean": stat_mean, "stat_chi": stat_chi, "stat_slope": stat_slope})


# ------------------------------------------------------------------ more variety for thin makers
SPRING_OBJ = ["a toy on a spring", "a car on its suspension", "a block on a horizontal spring", "a mass hanging from a spring", "a bungee jumper (modeled as a spring)",
              "a weight on a lab spring", "a diving board with a diver", "a tuning-fork prong (modeled as a spring)"]
PEND_OBJ = ["a simple pendulum", "a clock pendulum", "a playground swing", "a ball on a string", "a wrecking ball", "a lamp hanging from a ceiling"]


def shm2(R, lv):
    k = R.randrange(6)
    o = R.choice(SPRING_OBJ)
    if k == 0:
        m, kk = R.choice([0.2, 0.25, 0.4, 0.5, 0.8, 1.0, 1.5, 2.0, 5.0, 10.0]), R.choice([10, 20, 40, 50, 80, 100, 200, 500, 1000])
        f = math.sqrt(kk / m) / (2 * math.pi)
        return nq("%s has mass %s kg and spring constant %d N/m. What is its frequency of oscillation?" % (o[0].upper() + o[1:], num(m), kk),
                  f, [math.sqrt(kk / m), 2 * math.pi * math.sqrt(m / kk), 1 / f, f * 2], "Hz", "f = (1/2π)√(k/m) = %s Hz." % num(f))
    if k == 1:
        T, m = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 2.0]), R.choice([0.2, 0.5, 1.0, 2.0])
        kk = 4 * math.pi ** 2 * m / (T * T)
        return nq("%s with mass %s kg oscillates with period %s s. What is the spring constant?" % (o[0].upper() + o[1:], num(m), num(T)),
                  kk, [m / (T * T), 2 * math.pi * m / T, kk / (2 * math.pi), kk * T], "N/m", "k = 4π²m/T² = %s N/m." % num(kk))
    if k == 2:
        o2 = R.choice(PEND_OBJ)
        T = R.choice([0.8, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0])
        L = G * (T / (2 * math.pi)) ** 2
        return nq("%s has a period of %s s. How long is it? (g = 9.8 m/s²)" % (o2[0].upper() + o2[1:], num(T)),
                  L, [G * T / (2 * math.pi), T * T / G, L * 2 * math.pi, G * T * T], "m", "L = g(T/2π)² = %s m." % num(L))
    if k == 3:
        kk, x = R.choice([20, 40, 50, 80, 100, 150, 200, 300]), R.choice([0.02, 0.03, 0.05, 0.08, 0.1, 0.15])
        return nq("%s is displaced %s m from equilibrium. The spring constant is %d N/m. What is the magnitude of the restoring force?" % (o[0].upper() + o[1:], num(x), kk),
                  kk * x, [kk / x, 0.5 * kk * x * x, kk * x * x, kk * x / 2], "N", "|F| = kx = %d × %s = %s N." % (kk, num(x), num(kk * x)))
    if k == 4:
        kk, A, x = R.choice([50, 100, 200, 400]), R.choice([0.1, 0.2, 0.25]), None
        x = round(A * R.choice([0.5, 0.6, 0.8]), 3)
        K = 0.5 * kk * (A * A - x * x)
        return nq("%s (k = %d N/m) oscillates with amplitude %s m. What is its kinetic energy when it is %s m from equilibrium?" % (o[0].upper() + o[1:], kk, num(A), num(x)),
                  K, [0.5 * kk * x * x, 0.5 * kk * A * A, 0.5 * kk * (A - x) ** 2, K * 2], "J", "K = ½k(A² − x²) = %s J." % num(K))
    o2 = R.choice(PEND_OBJ)
    f = R.choice([2, 4, 9, F(1, 4)])
    return nq("The length of %s is multiplied by %s. By what factor does its period change?" % (o2, num(f)), math.sqrt(f), [float(f), 1 / float(f), 1 / math.sqrt(f), 1.0], "",
              "T = 2π√(L/g), so T changes by √%s = %s." % (num(f), num(math.sqrt(f))))


VEH = [("small car", 120), ("SUV", 210), ("pickup truck", 250), ("city bus", 1300), ("motorcycle", 90), ("hybrid car", 95), ("delivery van", 230), ("diesel truck", 900)]
DEV = [("a scrubber", "SO₂", "a coal power plant"), ("an electrostatic precipitator", "particulate matter", "a cement factory"),
       ("a catalytic converter", "carbon monoxide", "a car"), ("a baghouse filter", "particulate matter", "a steel mill"),
       ("low-NOₓ burners", "nitrogen oxides", "a gas power plant"), ("vapor recovery nozzles", "VOCs", "a gas station")]
GAS = [("carbon dioxide", 420), ("methane", 1.9), ("ozone (in smog)", 0.08), ("carbon monoxide (in a garage)", 35), ("nitrogen dioxide", 0.05), ("sulfur dioxide", 0.075)]


def air2(R, lv):
    k = R.randrange(5)
    if k == 0:
        v, g = R.choice(VEH)
        km = R.choice([20, 50, 80, 150, 300, 500])
        return nq("A %s emits about %d g of CO₂ per km. How many kilograms of CO₂ does it emit in %d km?" % (v, g, km), g * km / 1000,
                  [g * km, g / km, g * km / 100, g * km / 10000], "kg", "%d g/km × %d km = %s g = %s kg." % (g, km, "{:,}".format(g * km), num(g * km / 1000)))
    if k == 1:
        dv, pol, src = R.choice(DEV)
        e, p = R.choice([200, 400, 600, 800, 1200, 1500]), R.choice([60, 75, 80, 90, 95, 99])
        r = e * (100 - p) / 100
        return nq("%s on %s removes %d%% of the %s. If %s tons would be released without it, how many tons are released with it?" % (dv[0].upper() + dv[1:], src, p, pol, "{:,}".format(e)),
                  r, [e * p / 100, e - p, r * 10, e / p], "tons", "%s × (1 − %d/100) = %s tons." % ("{:,}".format(e), p, num(r)))
    if k == 2:
        gname, ppm = R.choice(GAS)
        return nq("The air contains about %s ppm of %s. What is this as a percentage of the air?" % (num(ppm), gname), ppm / 10000,
                  [ppm / 100, ppm / 1000000, ppm / 1000, ppm], "%", "1 ppm = 0.0001%%, so %s ppm = %s%%." % (num(ppm), num(ppm / 10000)))
    if k == 3:
        kwh, f = R.choice([500, 800, 900, 1000, 1200, 1500]), R.choice([(1.0, "coal"), (0.45, "natural gas"), (0.8, "oil")])
        return nq("A household uses %s kWh of electricity a month from %s power, which emits about %s kg of CO₂ per kWh. How much CO₂ is that per year?" % ("{:,}".format(kwh), f[1], num(f[0])),
                  kwh * 12 * f[0], [kwh * f[0], kwh * 12, kwh * 12 * f[0] / 10, kwh * 365 * f[0]], "kg", "%s × 12 × %s = %s kg." % ("{:,}".format(kwh), num(f[0]), num(kwh * 12 * f[0])))
    p, src, t = R.choice(AIR_ROWS)
    others = [x[0] for x in AIR_ROWS if x[1] != src]
    R.shuffle(others)
    return item("Which pollutant comes mainly from %s?" % src, p, others, "%s comes from %s." % (p[0].upper() + p[1:], src))


CHEM = [("atrazine (herbicide)", 1869), ("caffeine", 192), ("nicotine", 50), ("table salt", 3000), ("malathion (insecticide)", 1000), ("glyphosate (herbicide)", 5600),
        ("aspirin", 200), ("ethanol", 7060), ("carbaryl (insecticide)", 230), ("DDT", 113)]
PREY = [("zooplankton", "small fish", "large fish", "osprey"), ("algae", "snails", "sunfish", "heron"), ("phytoplankton", "krill", "seals", "orcas"),
        ("plankton", "minnows", "trout", "eagles"), ("grass", "insects", "shrews", "hawks")]
POLL = ["mercury", "DDT", "PCBs", "a pesticide", "methylmercury", "a flame retardant"]
STREAMS = ["a river below a paper mill", "a creek downstream from a farm", "a pond near a golf course", "a lake fed by city storm drains", "an estuary near a sewage plant"]


def water2(R, lv):
    k = R.randrange(5)
    if k == 0:
        c, ld = R.choice(CHEM)
        m = R.choice([0.02, 0.25, 0.3, 2, 5, 10, 20, 70])
        return nq("The oral LD50 of %s in rats is %s mg/kg. What dose would be expected to kill half of a group of %s kg animals?" % (c, "{:,}".format(ld), num(m)),
                  ld * m, [ld / m, ld, ld * m * 2, ld * m / 1000], "mg", "%s mg/kg × %s kg = %s mg." % ("{:,}".format(ld), num(m), num(ld * m)))
    if k == 1:
        ch = R.choice(PREY)
        pol = R.choice(POLL)
        c0, f = R.choice([0.002, 0.005, 0.01, 0.04]), R.choice([5, 10])
        n = R.randint(1, 3)
        return nq("%s in %s is %s ppm. Its concentration increases %d times at each level of the food chain %s. What is the concentration in %s?" % (pol[0].upper() + pol[1:], ch[0], num(c0), f, " → ".join(ch), ch[n]),
                  c0 * f ** n, [c0 * f * n, c0 * f ** (n + 1), c0, c0 * f ** (n - 1) if n > 1 else c0 * 2], "ppm", "%s × %d<sup>%d</sup> = %s ppm." % (num(c0), f, n, num(c0 * f ** n)))
    if k == 2:
        st = R.choice(STREAMS)
        a, b = R.choice([8, 9, 10, 11, 12]), R.choice([2, 3, 4, 5, 6])
        return item("Dissolved oxygen in %s fell from %d mg/L to %d mg/L. Which is the most likely cause?" % (st, a, b),
                    "decomposition of organic matter or algae using up oxygen", ["an increase in dissolved oxygen from photosynthesis at night", "colder water holding less oxygen", "a decrease in nutrients"],
                    "Bacteria that decompose organic pollution or dead algae consume dissolved oxygen; warm water also holds less.")
    if k == 3:
        n0, p = R.choice([1000, 5000, 10000, 20000]), R.choice([10, 20, 25, 40, 50, 75, 90])
        return nq("A sewage plant receives water with %s coliform bacteria per 100 mL. Treatment removes %d%%. How many remain per 100 mL?" % ("{:,}".format(n0), p),
                  n0 * (100 - p) / 100, [n0 * p / 100, n0 - p, n0 / p, n0], "", "%s × (1 − %d/100) = %s." % ("{:,}".format(n0), p, num(n0 * (100 - p) / 100)))
    q, a, w, e = R.choice(WATER_BANK)
    w = list(w)
    R.shuffle(w)
    return item(q, a, w, e)


POPS = [("students at a high school", "grade"), ("employees of a hospital", "department"), ("residents of a county", "town"), ("members of a gym", "membership type"),
        ("teachers in a district", "school"), ("customers of a bank", "branch"), ("farms in a state", "region"), ("players in a youth league", "age group"),
        ("passengers on a cruise ship", "deck"), ("voters in a city", "ward")]
SCEN = [
    ("assigns numbers to all {pop}, then uses a random number generator to choose {n} of them", "a simple random sample"),
    ("chooses {n} {pop} at random from each {grp}", "a stratified random sample"),
    ("randomly selects 3 of the {grp}s and surveys all {pop} in those {grp}s", "a cluster sample"),
    ("chooses a random starting point on an alphabetical list of {pop} and then takes every 20th name", "a systematic random sample"),
    ("surveys the first {n} {pop} who walk past the entrance", "a convenience sample"),
    ("posts a link and lets any of the {pop} respond online", "a voluntary response sample"),
]
STUDY = [
    ("Researchers record the sleep and grades of {n} {pop} without changing anything.", "an observational study"),
    ("Researchers randomly assign {n} {pop} to drink coffee or water and then measure reaction time.", "an experiment"),
    ("A survey asks {n} {pop} how many hours they exercise each week.", "a sample survey"),
    ("Researchers compare the health records of {pop} who smoked and who did not over 20 years.", "an observational study"),
    ("Half of {n} {pop} are randomly given a new app and half are not; test scores are compared.", "an experiment"),
]
EXP = [("a new fertilizer", "plant height", "plots of land"), ("a vitamin supplement", "number of colds", "volunteers"),
       ("a study method", "test score", "students"), ("a tire design", "braking distance", "cars"), ("a dose of a drug", "blood pressure", "patients"),
       ("water temperature", "time to dissolve", "sugar cubes"), ("background music", "number of words recalled", "participants"),
       ("a type of feed", "weight gain", "chickens"), ("a coating", "rust after one month", "steel plates"), ("screen brightness", "battery life", "phones")]
BIAS = [
    ("Only people with landline phones are called for a survey.", "undercoverage"),
    ("Many people who were selected never return the questionnaire.", "nonresponse bias"),
    ("The question asks, “Don’t you agree that the beautiful park should be protected?”", "response bias (wording)"),
    ("A website asks visitors to vote on whether the website is useful.", "voluntary response bias"),
    ("An interviewer asks students in front of their teacher whether they cheat.", "response bias"),
    ("A survey of a city’s residents uses a list of homeowners only.", "undercoverage"),
    ("People are asked to report their own weight.", "response bias"),
    ("Only 15% of the people mailed a survey send it back.", "nonresponse bias"),
]


def collect2(R, lv):
    k = R.randrange(5)
    pop, grp = R.choice(POPS)
    n = R.choice([20, 30, 40, 50, 60, 80, 100])
    if k == 0:
        t, a = R.choice(SCEN)
        w = [x[1] for x in SCEN if x[1] != a]
        R.shuffle(w)
        return item("A researcher studying %s %s. What type of sample is this?" % (pop, t.format(pop=pop, grp=grp, n=n)), a, w, "This describes %s." % a)
    if k == 1:
        t, a = R.choice(STUDY)
        w = [x for x in ["an observational study", "an experiment", "a sample survey", "a census"] if x != a]
        return item(t.format(pop=pop, n=n) + " What kind of study is this?", a, w, "An experiment imposes a treatment; an observational study does not.")
    if k == 2:
        tr, resp, units = R.choice(EXP)
        which = R.choice(["explanatory", "response", "units"])
        ans = {"explanatory": tr, "response": resp, "units": units}[which]
        w = [x for x in (tr, resp, units)] + ["the researchers"]
        w = [x for x in w if x != ans]
        q = {"explanatory": "What is the explanatory variable?", "response": "What is the response variable?", "units": "What are the experimental units?"}[which]
        return item("An experiment tests whether %s affects %s, using %d %s. %s" % (tr, resp, n, units, q), ans, w,
                    "Explanatory: %s; response: %s; units: %s." % (tr, resp, units))
    if k == 3:
        t, a = R.choice(BIAS)
        w = [x for x in ["undercoverage", "nonresponse bias", "response bias (wording)", "voluntary response bias", "response bias"] if x != a and not (a.startswith("response") and x.startswith("response"))]
        return item("%s Which problem is most likely? (study of %s)" % (t, pop), a, w, "This is %s." % a)
    tr, resp, units = R.choice(EXP)
    return item("To test %s on %s, %d %s are split by %s and treatments are randomly assigned within each group. What design is this?" % (tr, resp, n, units, R.choice(["age", "size", "location", "type"])),
                "a randomized block design", ["a completely randomized design", "a matched pairs design", "an observational study"],
                "Random assignment within groups of similar units is blocking.")


CHI_CTX = [("favorite sport", "grade level"), ("type of pet", "home location (city or rural)"), ("music preference", "age group"), ("lunch choice", "school"),
           ("phone brand", "age group"), ("mode of transport", "neighborhood"), ("eye color", "hair color"), ("vote", "region"), ("blood type", "country")]


def chi2(R, lv):
    k = R.randrange(4)
    v1, v2 = R.choice(CHI_CTX)
    if k == 0:
        r_, c_ = R.randint(2, 4), R.randint(2, 5)
        return nq("A chi-square test for an association between %s (%d categories) and %s (%d categories) is carried out. How many degrees of freedom are there?" % (v1, c_, v2, r_),
                  (r_ - 1) * (c_ - 1), [r_ * c_, r_ * c_ - 1, r_ + c_ - 2, (r_ - 1) * c_], "", "df = (%d − 1)(%d − 1) = %d." % (r_, c_, (r_ - 1) * (c_ - 1)))
    if k == 1:
        rt, ct, N = R.randint(20, 90), R.randint(20, 90), R.choice([120, 150, 180, 200, 240, 300])
        e = rt * ct / N
        return nq("A table of %s by %s has grand total %d. One row total is %d and one column total is %d. What is the expected count for that cell?" % (v1, v2, N, rt, ct),
                  e, [rt * ct, rt / ct * N, (rt + ct) / 2, e * 2], "", "(%d × %d)/%d = %s." % (rt, ct, N, num(e)))
    if k == 2:
        o, e = R.randint(10, 60), R.randint(10, 60)
        if o == e:
            return None
        c = (o - e) ** 2 / e
        return item("In a chi-square test about %s, one cell has observed count %d and expected count %d. What is that cell's contribution to χ²?" % (v1, o, e), d(c, 2),
                    [d(abs(o - e) / e, 2), d((o - e) ** 2 / o, 2), d((o - e) ** 2, 2)], "(O − E)²/E = (%d − %d)²/%d = %s." % (o, e, e, d(c, 2)))
    samp = R.choice(["one random sample of students, classified by both variables", "separate random samples from each %s" % v2.split(" (")[0]])
    a = "chi-square test for independence" if samp.startswith("one") else "chi-square test for homogeneity"
    return item("Data on %s and %s come from %s. Which test should be used?" % (v1, v2, samp), a,
                ["chi-square test for homogeneity" if a.endswith("independence") else "chi-square test for independence", "chi-square goodness-of-fit test", "two-sample t test"],
                "One sample, two variables → independence; several samples, one variable → homogeneity.")


def slope2(R, lv):
    x, y = R.choice(REG_CTX)
    k = R.randrange(3)
    n = R.choice([10, 14, 18, 24, 28, 35, 40])
    b, se = R.choice([0.6, 1.2, 1.9, 2.7, 3.4, -0.9, -1.8, -3.2]), R.choice([0.25, 0.4, 0.55, 0.7, 0.9, 1.3])
    if k == 0:
        return item("A regression of %s on %s for %d observations gives b = %s with SE<sub>b</sub> = %s. What are the t statistic and degrees of freedom for H<sub>0</sub>: β = 0?" % (y, x, n, num(b), num(se)),
                    "t = %s, df = %d" % (d(b / se, 2), n - 2), ["t = %s, df = %d" % (d(b / se, 2), n - 1), "t = %s, df = %d" % (d(b * se, 2), n - 2), "t = %s, df = %d" % (d(se / b, 2), n - 2)],
                    "t = b/SE = %s, df = n − 2 = %d." % (d(b / se, 2), n - 2))
    if k == 1:
        r = R.choice([0.42, 0.55, 0.63, 0.71, 0.84, -0.48, -0.66, -0.79])
        return item("For %d %s and %s pairs, r = %s and the slope is %s. What is the sign of the slope's t statistic?" % (n, x, y, d(r, 2), num(b if (b > 0) == (r > 0) else -b)),
                    "positive" if r > 0 else "negative", ["negative" if r > 0 else "positive", "zero", "it cannot be determined"],
                    "The slope and r have the same sign, and t = b/SE has the sign of b.")
    sres = R.choice([1.5, 2.2, 3.4, 4.8, 6.1])
    return item("Regression output for %s predicted from %s shows s = %s. What does s measure?" % (y, x, num(sres)),
                "the typical distance between actual and predicted %s" % y, ["the slope of the line", "the correlation between %s and %s" % (x, y), "the typical value of %s" % x],
                "s is the standard deviation of the residuals.")


def mean2(R, lv):
    what, unit = R.choice(MEAN_CTX)
    k = R.randrange(3)
    n1, n2 = R.choice([12, 15, 20, 25]), R.choice([12, 15, 20, 25])
    x1, x2 = R.randint(30, 80), R.randint(30, 80)
    s1, s2 = R.randint(3, 12), R.randint(3, 12)
    if x1 == x2:
        return None
    se = math.sqrt(s1 * s1 / n1 + s2 * s2 / n2)
    if k == 0:
        return item("Two independent samples of %s: n₁ = %d, x̄₁ = %d, s₁ = %d and n₂ = %d, x̄₂ = %d, s₂ = %d. What is the standard error of x̄₁ − x̄₂?" % (what, n1, x1, s1, n2, x2, s2),
                    d(se, 2), [d(math.sqrt(s1 * s1 + s2 * s2), 2), d(s1 / math.sqrt(n1) + s2 / math.sqrt(n2), 2), d(math.sqrt(s1 / n1 + s2 / n2), 2)],
                    "SE = √(s₁²/n₁ + s₂²/n₂) = %s." % d(se, 2))
    if k == 1:
        return item("Two independent samples of %s: x̄₁ = %d, x̄₂ = %d, SE of the difference = %s. What is the two-sample t statistic?" % (what, x1, x2, d(se, 2)),
                    d((x1 - x2) / se, 2), [d((x2 - x1) / se, 2), d((x1 - x2) * se, 2), d((x1 - x2) / se / 2, 2)], "t = (x̄₁ − x̄₂)/SE = %s." % d((x1 - x2) / se, 2))
    return item("A study of %s measures the same %d people before and after a program. Which procedure is appropriate?" % (what, n1),
                "a matched pairs t test on the differences", ["a two-sample t test", "a one-proportion z test", "a chi-square test for independence"],
                "The two measurements on each person are paired.")


MAKERS.update({"shm2": shm2, "air2": air2, "water2": water2, "collect2": collect2, "chi2": chi2, "slope2": slope2, "mean2": mean2})


FL_OBJ = ["a block of wood", "an ice cube", "a plastic ball", "a cork", "a steel bolt", "a submarine model", "a rock", "a buoy", "a log", "a coin"]
TANKS = ["a swimming pool", "a lake", "an aquarium", "a water tower", "a dam reservoir", "the ocean", "a diving tank", "a fish pond"]
PIPES = ["a garden hose", "a water main", "an artery (modeled as a pipe)", "a fire hose", "a river channel", "an irrigation pipe"]


def fluids2(R, lv):
    k = R.randrange(6)
    if k == 0:
        o = R.choice(FL_OBJ)
        V, rho = R.choice([0.0002, 0.0005, 0.001, 0.002, 0.004]), R.choice([500, 700, 917, 2600, 7800])
        m = V * rho
        return nq("%s has volume %s m³ and density %d kg/m³. What is its mass?" % (o[0].upper() + o[1:], num(V), rho), m, [rho / V, V / rho, m * 10, m / 2], "kg",
                  "m = ρV = %d × %s = %s kg." % (rho, num(V), num(m)))
    if k == 1:
        t = R.choice(TANKS)
        h = R.choice([1.5, 2, 3, 4, 6, 10, 25, 40, 100])
        P = 101000 + 1000 * G * h
        return nq("What is the absolute pressure %s m below the surface of %s? (ρ = 1,000 kg/m³, g = 9.8 m/s², P<sub>atm</sub> = 101,000 Pa)" % (num(h), t),
                  P, [1000 * G * h, 101000, 101000 * h, P * 2], "Pa", "P = P<sub>atm</sub> + ρgh = 101,000 + 1,000 × 9.8 × %s = %s Pa." % (num(h), num(P)))
    if k == 2:
        o = R.choice(FL_OBJ)
        m, V = R.choice([0.5, 1, 2, 3, 5]), R.choice([0.001, 0.002, 0.004, 0.006])
        W, Fb = m * G, 1000 * V * G
        if abs(W - Fb) < 0.5:
            return None
        return item("%s of mass %s kg and volume %s m³ is placed in water (1,000 kg/m³). What happens?" % (o[0].upper() + o[1:], num(m), num(V)),
                    "it floats" if Fb > W else "it sinks", ["it sinks" if Fb > W else "it floats", "it stays exactly where it is put at any depth", "it rises out of the water"],
                    "Weight = %s N; buoyant force when fully under = %s N." % (num(W), num(Fb)))
    if k == 3:
        p = R.choice(PIPES)
        d1, v1, d2 = R.choice([2, 4, 6, 8]), R.choice([1, 2, 3]), None
        d2 = d1 // 2
        v2 = v1 * (d1 / d2) ** 2
        return nq("Water flows at %d m/s through %s %d cm in diameter that narrows to %d cm. What is the speed in the narrow part?" % (v1, p, d1, d2), v2,
                  [v1 * d1 / d2, v1 / 4, v1, v2 * 2], "m/s", "A ∝ d², so v₂ = v₁(d₁/d₂)² = %d × 4 = %s m/s." % (v1, num(v2)))
    if k == 4:
        o = R.choice(FL_OBJ)
        W, Wa = R.choice([10, 20, 30, 40, 50]), None
        Fb = R.choice([2, 4, 5, 8])
        Wa = W - Fb
        return nq("%s weighs %d N in air and %d N when fully submerged in water. What is the buoyant force?" % (o[0].upper() + o[1:], W, Wa), Fb, [W, Wa, W + Wa, Fb * 2], "N",
                  "F_b = %d − %d = %d N." % (W, Wa, Fb))
    t = R.choice(TANKS)
    h = R.choice([1, 2, 3, 5, 8, 12, 20])
    v = math.sqrt(2 * G * h)
    return nq("Water flows out of a small hole %d m below the water surface in %s. What is its speed? (g = 9.8 m/s²)" % (h, t), v, [2 * G * h, math.sqrt(G * h), G * h, v / 2], "m/s",
              "Torricelli: v = √(2gh) = √(2 × 9.8 × %d) = %s m/s." % (h, num(v)))


MAKERS["fluids2"] = fluids2


def body(think, examples, mistakes):
    h = "<h2>How to think about it</h2>" + "".join("<p>%s</p>" % t for t in think)
    from ws_common import example
    for q, steps, a in examples:
        h += example(q, steps, a)
    h += "<h2>Common mistakes</h2><ul>" + "".join("<li>%s</li>" % m for m in mistakes) + "</ul>"
    return h


TEXT = {
    "fluids": (body(["<b>Pressure is force per area</b>: P = F/A. In a fluid at rest, pressure grows with depth: P = P₀ + ρgh.",
                     "<b>Buoyant force</b> equals the weight of the fluid displaced: F_b = ρ_fluid V g. An object floats when it can displace its own weight.",
                     "Moving fluids obey <b>continuity</b> (A₁v₁ = A₂v₂) and <b>Bernoulli’s equation</b> (P + ½ρv² + ρgh is constant along a streamline)."],
                    [("A 0.002 m³ object is fully under water. What is the buoyant force?", ["F_b = ρVg", "= 1,000 × 0.002 × 9.8"], "19.6 N")],
                    ["Using the object’s density instead of the fluid’s density in F_b = ρVg.", "Forgetting atmospheric pressure when absolute pressure is asked.",
                     "Thinking a narrow pipe slows the fluid; it speeds up."]),
               [{"q": "Why do objects float?", "a": "An object floats when the buoyant force (the weight of the displaced fluid) can equal its weight. Objects less dense than the fluid float."},
                {"q": "What is the difference between gauge and absolute pressure?", "a": "Gauge pressure is measured relative to the atmosphere; absolute pressure adds atmospheric pressure: P_abs = P_gauge + P_atm."},
                {"q": "What does Bernoulli’s equation say?", "a": "Along a streamline, P + ½ρv² + ρgh stays constant, so where a fluid moves faster its pressure is lower."}]),
    "means": (body(["When σ is unknown, estimate it with s and use the <b>t distribution</b> with df = n − 1.",
                    "A confidence interval is <b>x̄ ± t*·s/√n</b>; a test uses <b>t = (x̄ − μ₀)/(s/√n)</b>.",
                    "For paired data, analyze the <b>differences</b> as one sample; for two independent groups, use the two-sample t procedure with SE = √(s₁²/n₁ + s₂²/n₂)."],
                   [("n = 25, x̄ = 52, s = 10, t* = 2.064. Find the 95% interval.", ["SE = 10/√25 = 2", "ME = 2.064 × 2 = 4.13"], "(47.87, 56.13)")],
                   ["Dividing by n instead of √n.", "Using z* instead of t* when σ is unknown.", "Treating paired data as two independent samples."]),
              [{"q": "When do I use t instead of z?", "a": "Use t for means when the population standard deviation σ is unknown and estimated by the sample standard deviation s."},
               {"q": "What are the conditions for a t interval?", "a": "Random sample or random assignment, the 10% condition when sampling without replacement, and a roughly normal population or a large sample (n ≥ 30)."},
               {"q": "What is a matched pairs design?", "a": "Each subject gets both treatments (or subjects are paired), so you analyze the differences with a one-sample t procedure."}]),
    "chi": (body(["Chi-square tests compare <b>observed counts</b> with the <b>expected counts</b> if H₀ were true: χ² = Σ (O − E)²/E.",
                  "Goodness of fit: one variable, df = categories − 1. Homogeneity or independence: two-way table, df = (r − 1)(c − 1).",
                  "Expected count in a two-way table = row total × column total ÷ grand total. All expected counts should be at least 5."],
                 [("Observed 30, expected 25 in one cell. Contribution to χ²?", ["(30 − 25)² / 25", "= 25/25"], "1")],
                 ["Dividing by the observed count instead of the expected count.", "Using the number of cells for df instead of (r − 1)(c − 1).",
                  "Confusing the test for homogeneity (several samples) with the test for independence (one sample)."]),
            [{"q": "Which chi-square test should I use?", "a": "Goodness of fit for one categorical variable against claimed proportions; homogeneity for one variable across several populations; independence for two variables in one sample."},
             {"q": "Why must expected counts be at least 5?", "a": "The chi-square distribution is only a good model for the statistic when expected counts are large enough."},
             {"q": "What does a large χ² mean?", "a": "Observed counts are far from expected counts, which gives a small P-value and evidence against H₀."}]),
    "slope": (body(["The sample slope b estimates the population slope β. Its standard error SE<sub>b</sub> appears in computer output.",
                    "Interval: <b>b ± t*·SE<sub>b</sub></b> with df = n − 2. Test of H₀: β = 0: <b>t = b/SE<sub>b</sub></b>.",
                    "Check the conditions: linear form, independent observations, normal residuals, equal spread of residuals, random data (LINER)."],
                   [("b = 2.4, SE<sub>b</sub> = 0.8, n = 22. Find t.", ["t = 2.4/0.8", "df = 22 − 2 = 20"], "t = 3, df = 20")],
                   ["Using df = n − 1 instead of n − 2.", "Reading the intercept row instead of the slope row of the output.",
                    "Concluding causation from a significant slope in an observational study."]),
              [{"q": "What does a confidence interval for the slope tell me?", "a": "A range of plausible values for the true change in y per unit of x. If it does not contain 0, there is evidence of a linear relationship."},
               {"q": "Where do I find SE<sub>b</sub>?", "a": "In regression output, in the row for the explanatory variable, under SE Coef (standard error of the coefficient)."},
               {"q": "Why is df = n − 2?", "a": "Two parameters (slope and intercept) are estimated from the data."}]),
    "props": (body(["A confidence interval for a proportion is <b>p̂ ± z*√(p̂(1 − p̂)/n)</b>; a test of H₀: p = p₀ uses <b>z = (p̂ − p₀)/√(p₀(1 − p₀)/n)</b>.",
                    "Compare the P-value with α: if P &lt; α, reject H₀ and conclude Hₐ in context.",
                    "A Type I error rejects a true H₀ (probability α); a Type II error fails to reject a false H₀. Power is 1 − P(Type II)."],
                   [("p̂ = 0.6, n = 400, 95%. Find the margin of error.", ["√(0.6 × 0.4/400) = 0.0245", "1.96 × 0.0245"], "0.048")],
                   ["Using p̂ instead of p₀ in the standard deviation for a test.", "Saying “accept H₀”.", "Interpreting 95% confidence as a 95% chance that p is in this interval."]),
              [{"q": "What are the conditions for inference about a proportion?", "a": "Random sample, n ≤ 10% of the population, and at least 10 successes and 10 failures (large counts)."},
               {"q": "How do I make a confidence interval narrower?", "a": "Use a larger sample or a lower confidence level."},
               {"q": "What does a P-value mean?", "a": "The probability, assuming H₀ is true, of a sample result at least as extreme as the one observed."}]),
}
