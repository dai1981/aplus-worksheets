# -*- coding: utf-8 -*-
"""Ejercicios propios para es_exam.py (tipo x): MAKERS[nombre] = f(R, lv) → item.
f_* física, q_* química, b_* biología de la PAU."""
import math
from es_sci import it, num as _num, nq as _nq, NB

MAKERS = {}


def mk(name):
    def deco(f):
        MAKERS[name] = f
        return f
    return deco


def _r(x, d):
    try:
        return float("%.*g" % (d, x)) if x else x
    except TypeError:
        return x


def num(x, d=3):
    return _num(_r(x, d), d)


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    return _nq(q, _r(ans, d), [_r(w, d) for w in wrongs if w is not None], unit, e, d, neg)


def cap(t):
    return t[0].upper() + t[1:]


def tab(R, rows, fwd, back, efmt):
    """rows = [(término, descripción)]: en los dos sentidos"""
    k, v = R.choice(rows)
    e = cap(efmt % (k, v))
    if R.random() < 0.5:
        w = sorted({b for a, b in rows if b != v})
        return it(fwd % k, v, R.sample(w, 3), e) if len(w) >= 3 else None
    w = sorted({a for a, b in rows if a != k and b != v})
    return it(back % v, k, R.sample(w, 3), e) if len(w) >= 3 else None


def tf(R, true, false, topic):
    """afirmaciones verdaderas / falsas (false = [(falsa, corrección)])"""
    if R.random() < 0.5:
        a = R.choice(true)
        return it("¿Qué afirmación sobre %s es verdadera?" % topic, a, [f for f, _ in R.sample(false, 3)], a)
    f, c = R.choice(false)
    return it("¿Qué afirmación sobre %s es falsa?" % topic, f, R.sample(true, 3), "Es falsa: %s" % c)


G = 9.8
GT = "(g = 9,8 m/s²)"
GG = 6.67e-11
KE = 9e9
QE = 1.6e-19
ME = 9.11e-31
H = 6.63e-34
C = 3e8
MU = 4 * math.pi * 1e-7


def sci_t(x):
    return num(x)


# ============================================================ física: campo gravitatorio
@mk("f_grav")
def f_grav(R, lv):
    k = R.choice(["F", "g", "gn", "v", "T", "esc", "Ep", "kep", "planeta", "dist", "V", "geo"])
    if k == "F":
        m1, m2, r = R.choice([50, 60, 70, 80, 100, 500, 1000, 2000]), R.choice([40, 60, 75, 90, 100, 800, 1500]), R.choice([0.5, 1, 2, 4, 5, 10])
        F = GG * m1 * m2 / r ** 2
        return nq("¿Con qué fuerza se atraen dos masas de %s kg y %s kg separadas %s m? (G = 6,67 · 10⁻¹¹ N·m²/kg²)" % (num(m1), num(m2), num(r)), F,
                  [GG * m1 * m2 / r, GG * m1 * m2 * r ** 2, GG * (m1 + m2) / r ** 2, F * 2], "N",
                  "Ley de gravitación universal: F = G m₁ m₂ / r² = <b>%s N</b>." % num(F))
    if k == "g":
        M, Rp, name = R.choice([(5.97e24, 6.37e6, "la Tierra"), (7.35e22, 1.74e6, "la Luna"), (6.42e23, 3.39e6, "Marte"), (4.87e24, 6.05e6, "Venus")])
        g = GG * M / Rp ** 2
        return nq("Calcula la intensidad del campo gravitatorio en la superficie de %s (M = %s kg, R = %s m, G = 6,67 · 10⁻¹¹ N·m²/kg²)." % (name, num(M), num(Rp)), g,
                  [GG * M / Rp, GG * M * Rp ** 2, g * 2, GG * M / (2 * Rp) ** 2], "N/kg", "g = G M / R² = <b>%s N/kg</b>." % num(g))
    if k == "gn":
        n = R.choice([2, 3, 4, 5])
        g0 = 9.8
        h = n - 1
        return nq("La gravedad en la superficie terrestre es 9,8 N/kg. ¿Cuánto vale a una altura sobre la superficie igual a %d radio%s terrestre%s?" % (h, "" if h == 1 else "s", "" if h == 1 else "s"),
                  g0 / n ** 2, [g0 / n, g0 / h ** 2 if h > 1 else g0 / 3, g0 / (h + 1) / 2 if h > 1 else g0 / 8, g0 * n], "N/kg",
                  "A esa altura la distancia al centro es r = %d R, y g ∝ 1/r²: 9,8 / %d² = <b>%s N/kg</b>." % (n, n, num(g0 / n ** 2)))
    if k == "v":
        h = R.choice([300, 400, 500, 600, 800, 1000, 2000, 5000, 10000, 20000, 35800])
        r = 6.37e6 + h * 1000
        v = math.sqrt(GG * 5.97e24 / r)
        return nq("Un satélite describe una órbita circular a %s km de altura sobre la Tierra. ¿Cuál es su velocidad orbital? (M<sub>T</sub> = 5,97 · 10²⁴ kg, R<sub>T</sub> = 6370 km)" % num(h), v,
                  [math.sqrt(GG * 5.97e24 / (h * 1000)), math.sqrt(2 * GG * 5.97e24 / r), GG * 5.97e24 / r, v / 2], "m/s",
                  "Hay que usar la distancia al centro: r = R<sub>T</sub> + h = %s m; v = √(G M / r) = <b>%s m/s</b>." % (num(r), num(v)))
    if k == "T":
        h = R.choice([400, 500, 800, 1000, 2000, 5000, 10000, 20000])
        r = 6.37e6 + h * 1000
        T = 2 * math.pi * math.sqrt(r ** 3 / (GG * 5.97e24))
        return nq("¿Cuál es el periodo, en horas, de un satélite en órbita circular a %s km de altura? (M<sub>T</sub> = 5,97 · 10²⁴ kg, R<sub>T</sub> = 6370 km)" % num(h), T / 3600,
                  [T / 60, 2 * math.pi * math.sqrt((h * 1000) ** 3 / (GG * 5.97e24)) / 3600, T / 3600 / 2, math.sqrt(r ** 3 / (GG * 5.97e24)) / 3600], "h",
                  "T = 2π √(r³ / (G M)) con r = %s m: T = %s s = <b>%s h</b>." % (num(r), num(T), num(T / 3600)))
    if k == "esc":
        M, Rp, name = R.choice([(5.97e24, 6.37e6, "la Tierra"), (7.35e22, 1.74e6, "la Luna"), (6.42e23, 3.39e6, "Marte"), (1.90e27, 7.0e7, "Júpiter")])
        v = math.sqrt(2 * GG * M / Rp)
        return nq("Calcula la velocidad de escape desde la superficie de %s (M = %s kg, R = %s m)." % (name, num(M), num(Rp)), v,
                  [math.sqrt(GG * M / Rp), 2 * GG * M / Rp, v / 2, math.sqrt(2 * GG * M / Rp ** 2)], "m/s",
                  "La energía mecánica debe llegar a 0: ½ m v² − G M m / R = 0 → v = √(2 G M / R) = <b>%s m/s</b>." % num(v))
    if k == "Ep":
        m = R.choice([100, 200, 500, 800, 1000, 1500, 2000])
        h = R.choice([0, 400, 1000, 6370])
        r = 6.37e6 + h * 1000
        Ep = -GG * 5.97e24 * m / r
        return nq("¿Qué energía potencial gravitatoria tiene un satélite de %s kg a %s km de altura? (M<sub>T</sub> = 5,97 · 10²⁴ kg, R<sub>T</sub> = 6370 km)" % (num(m), num(h)), Ep,
                  [-Ep, -GG * 5.97e24 * m / r ** 2, Ep / 2, -GG * 5.97e24 * m / (h * 1000 if h else 6.37e5)], "J",
                  "E<sub>p</sub> = −G M m / r con r = %s m: <b>%s J</b>. Es negativa: el cero está en el infinito." % (num(r), num(Ep)), neg=True)
    if k == "kep":
        n, t = R.choice([(4, 8), (9, 27), (16, 64), (25, 125), (100, 1000)])
        return it("Según la tercera ley de Kepler, si el radio de la órbita de un satélite es %d veces el de otro, su periodo es…" % n, "%d veces mayor" % t,
                  ["%d veces mayor" % n, "%d veces mayor" % (n * n), "%d veces mayor" % int(math.sqrt(n))],
                  "T² ∝ r³, así que T ∝ r<sup>3/2</sup> = %d<sup>3/2</sup> = %d." % (n, t))
    if k == "planeta":
        a, b = R.choice([(2, 2), (2, 1), (1, 2), (3, 2), (0.5, 1), (4, 2), (1, 3)])
        g = 9.8 * a / b ** 2
        return nq("Un planeta tiene %s veces la masa de la Tierra y %s veces su radio. ¿Cuánto vale la gravedad en su superficie? (g<sub>T</sub> = 9,8 N/kg)" % (num(a), num(b)), g,
                  [9.8 * a / b, 9.8 * a * b ** 2, 9.8 * b / a, 9.8 * a * b], "N/kg",
                  "g = G M / R² → g<sub>P</sub> = g<sub>T</sub> · %s / %s² = <b>%s N/kg</b>." % (num(a), num(b), num(g)))
    if k == "dist":
        n = R.choice([2, 3, 4, 5, 10])
        return it("Si la distancia entre dos masas se multiplica por %d, la fuerza gravitatoria entre ellas…" % n, "se divide entre %d" % (n * n),
                  ["se divide entre %d" % n, "se multiplica por %d" % n, "se multiplica por %d" % (n * n)],
                  "F ∝ 1/r²: al multiplicar r por %d, F se divide entre %d² = %d." % (n, n, n * n))
    if k == "V":
        M, r = R.choice([(5.97e24, 6.37e6), (5.97e24, 1.274e7), (7.35e22, 1.74e6), (2e30, 1.5e11)])
        V = -GG * M / r
        return nq("Calcula el potencial gravitatorio creado por una masa de %s kg a %s m de su centro." % (num(M), num(r)), V,
                  [-V, -GG * M / r ** 2, V * 2, -GG * M * r], "J/kg", "V = −G M / r = <b>%s J/kg</b>." % num(V), neg=True)
    return tf(R, ["Un satélite geoestacionario tiene un periodo de 24 horas.",
                  "La velocidad orbital disminuye al aumentar el radio de la órbita.",
                  "La energía mecánica de un satélite en órbita circular es negativa.",
                  "La velocidad de escape no depende de la masa del objeto que escapa.",
                  "Las líneas de campo gravitatorio apuntan hacia la masa que lo crea.",
                  "El campo gravitatorio es conservativo."],
              [("Un satélite más alejado de la Tierra se mueve más rápido.", "cuanto mayor es el radio, menor es la velocidad orbital."),
               ("La velocidad de escape depende de la masa del cohete.", "v = √(2 G M / R) solo depende del planeta."),
               ("La energía potencial gravitatoria es positiva y vale cero en la superficie.", "se toma el cero en el infinito y es negativa."),
               ("Un satélite geoestacionario puede estar sobre el polo norte.", "tiene que estar sobre el ecuador."),
               ("En una órbita circular la fuerza gravitatoria realiza trabajo.", "es perpendicular a la velocidad y no realiza trabajo.")],
              "el campo gravitatorio y los satélites")


@mk("f_mec")
def f_mec(R, lv):
    k = R.choice(["F", "Ec", "Ep", "cons", "W", "P", "p", "cent"])
    if k == "F":
        m, a = R.choice([2, 4, 5, 8, 10, 12, 20, 50, 1200]), R.choice([0.5, 1.5, 2, 2.5, 3, 4, 6])
        return nq("¿Qué fuerza neta hay que aplicar a un cuerpo de %s kg para que acelere %s m/s²?" % (num(m), num(a)), m * a, [m / a, a / m, m * a * G, m + a], "N",
                  "Segunda ley de Newton: F = m a = %s · %s = <b>%s N</b>." % (num(m), num(a), num(m * a)))
    if k == "Ec":
        m, v = R.choice([0.5, 1, 2, 5, 60, 80, 1000, 1500]), R.choice([2, 3, 4, 5, 10, 20, 25, 30])
        E = 0.5 * m * v * v
        return nq("¿Qué energía cinética tiene un cuerpo de %s kg que se mueve a %s m/s?" % (num(m), num(v)), E, [m * v * v, 0.5 * m * v, m * v, E / 2], "J",
                  "E<sub>c</sub> = ½ m v² = <b>%s J</b>." % num(E))
    if k == "Ep":
        m, h = R.choice([0.5, 1, 2, 5, 10, 20, 50, 70]), R.choice([1.5, 2, 3, 5, 8, 10, 20, 30])
        E = m * G * h
        return nq("¿Cuánto aumenta la energía potencial de un cuerpo de %s kg al subirlo %s m? %s" % (num(m), num(h), GT), E, [m * h, 0.5 * m * G * h, m * G / h], "J",
                  "ΔE<sub>p</sub> = m g h = %s · 9,8 · %s = <b>%s J</b>." % (num(m), num(h), num(E)))
    if k == "cons":
        h = R.choice([1.25, 2.5, 5, 10, 20, 31.25, 45, 80])
        v = math.sqrt(2 * G * h)
        return nq("Un objeto se deja caer desde %s m de altura. ¿Con qué velocidad llega al suelo si no hay rozamiento? %s" % (num(h), GT), v,
                  [G * h, 2 * G * h, math.sqrt(G * h), h / G], "m/s", "m g h = ½ m v² → v = √(2 g h) = <b>%s m/s</b>." % num(v))
    if k == "W":
        F, s = R.choice([10, 20, 25, 40, 50, 80, 100, 150]), R.choice([2, 3, 4, 5, 8, 10, 12, 20])
        return nq("Una fuerza de %s N desplaza un cuerpo %s m en su misma dirección. ¿Qué trabajo realiza?" % (num(F), num(s)), F * s, [F / s, s / F, F + s, 0.5 * F * s], "J",
                  "W = F · d = <b>%s J</b>." % num(F * s))
    if k == "P":
        W, t = R.choice([600, 1200, 1500, 2400, 3000, 6000, 9000, 12000]), R.choice([2, 3, 4, 5, 6, 10, 12, 20, 30, 60])
        return nq("Un motor realiza un trabajo de %s J en %s s. ¿Qué potencia desarrolla?" % (num(W), num(t)), W / t, [W * t, t / W, W / (t * 60)], "W",
                  "P = W / t = <b>%s W</b>." % num(W / t))
    if k == "p":
        m1, m2, v1 = R.choice([1, 2, 3, 4, 5, 1000, 1500]), R.choice([1, 2, 3, 4, 6, 500, 1000]), R.choice([2, 4, 6, 8, 10, 12, 15])
        v = m1 * v1 / (m1 + m2)
        return nq("Un cuerpo de %s kg a %s m/s choca con otro de %s kg en reposo y quedan unidos. ¿Con qué velocidad se mueven juntos?" % (num(m1), num(v1), num(m2)), v,
                  [v1 / 2, m2 * v1 / (m1 + m2), v1, m1 * v1 / m2], "m/s",
                  "Se conserva el momento lineal: m₁ v₁ = (m₁ + m₂) v → v = <b>%s m/s</b>." % num(v))
    m, v, r = R.choice([0.2, 0.5, 1, 2, 5, 800, 1000, 1200]), R.choice([2, 4, 5, 10, 15, 20]), R.choice([0.5, 1, 2, 5, 20, 50, 100])
    F = m * v * v / r
    return nq("Un cuerpo de %s kg describe una circunferencia de %s m de radio a %s m/s. ¿Qué fuerza centrípeta actúa sobre él?" % (num(m), num(r), num(v)), F,
              [m * v / r, m * v * v * r, v * v / r, m * v * v], "N", "F = m v² / r = <b>%s N</b>." % num(F))


# ============================================================ física: campo eléctrico
@mk("f_elec")
def f_elec(R, lv):
    k = R.choice(["F", "E", "V", "W", "Ep", "v", "pl", "dist", "cero", "tf"])
    if k == "F":
        q1, q2, r = R.choice([1, 2, 3, 4, 5, 6, 8]), R.choice([1, 2, 3, 4, 5, 10]), R.choice([0.1, 0.2, 0.3, 0.5, 1, 2])
        F = KE * q1 * 1e-6 * q2 * 1e-6 / r ** 2
        return nq("¿Con qué fuerza se repelen dos cargas de %s μC y %s μC separadas %s m? (k = 9 · 10⁹ N·m²/C²)" % (num(q1), num(q2), num(r)), F,
                  [KE * q1 * q2 * 1e-12 / r, KE * q1 * q2 / r ** 2 * 1e-6, F * 2, KE * (q1 + q2) * 1e-6 / r ** 2], "N",
                  "Ley de Coulomb: F = k q₁ q₂ / r² = 9 · 10⁹ · %s · 10⁻⁶ · %s · 10⁻⁶ / %s² = <b>%s N</b>." % (num(q1), num(q2), num(r), num(F)))
    if k == "E":
        q, r = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([0.1, 0.2, 0.3, 0.5, 1, 2, 3])
        E = KE * q * 1e-6 / r ** 2
        return nq("Calcula el módulo del campo eléctrico creado por una carga de %s μC a %s m de distancia. (k = 9 · 10⁹ N·m²/C²)" % (num(q), num(r)), E,
                  [KE * q * 1e-6 / r, E * 2, KE * q / r ** 2, KE * q * 1e-6 * r ** 2], "N/C", "E = k q / r² = <b>%s N/C</b>." % num(E))
    if k == "V":
        q, r = R.choice([1, 2, 3, 4, 5, 6, 8, 10]), R.choice([0.1, 0.2, 0.3, 0.5, 1, 2, 3])
        V = KE * q * 1e-6 / r
        return nq("Calcula el potencial eléctrico creado por una carga de %s μC a %s m de distancia. (k = 9 · 10⁹ N·m²/C²)" % (num(q), num(r)), V,
                  [KE * q * 1e-6 / r ** 2, V * 2, KE * q / r, KE * q * 1e-6 * r], "V", "V = k q / r = <b>%s V</b>." % num(V))
    if k == "W":
        q, Va, Vb = R.choice([1, 2, 3, 4, 5]), R.choice([100, 200, 300, 500, 800]), R.choice([0, 50, 100, 150])
        W = q * 1e-6 * (Va - Vb)
        return nq("¿Qué trabajo realiza el campo eléctrico al llevar una carga de %s μC desde un punto a %s V hasta otro a %s V?" % (num(q), num(Va), num(Vb)), W,
                  [q * 1e-6 * (Va + Vb), q * (Va - Vb), W * 2, q * 1e-6 * Va * Vb if Vb else q * 1e-6 * Va / 2], "J",
                  "W = q (V<sub>A</sub> − V<sub>B</sub>) = %s · 10⁻⁶ · %s = <b>%s J</b>." % (num(q), num(Va - Vb), num(W)))
    if k == "Ep":
        q1, q2, r = R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4, 6]), R.choice([0.1, 0.2, 0.3, 0.5, 1])
        U = KE * q1 * q2 * 1e-12 / r
        return nq("¿Qué energía potencial eléctrica tiene un sistema de dos cargas de %s μC y %s μC separadas %s m? (k = 9 · 10⁹ N·m²/C²)" % (num(q1), num(q2), num(r)), U,
                  [KE * q1 * q2 * 1e-12 / r ** 2, U * 2, KE * q1 * q2 / r, U / 2], "J", "E<sub>p</sub> = k q₁ q₂ / r = <b>%s J</b>." % num(U))
    if k == "v":
        V = R.choice([50, 100, 200, 500, 1000, 2000, 5000])
        v = math.sqrt(2 * QE * V / ME)
        return nq("Un electrón parte del reposo y es acelerado por una diferencia de potencial de %s V. ¿Qué velocidad alcanza? (e = 1,6 · 10⁻¹⁹ C, m<sub>e</sub> = 9,11 · 10⁻³¹ kg)" % num(V), v,
                  [2 * QE * V / ME, math.sqrt(QE * V / ME), v * 2, math.sqrt(2 * QE * V / ME) / 10], "m/s",
                  "e ΔV = ½ m v² → v = √(2 e ΔV / m) = <b>%s m/s</b>." % num(v))
    if k == "pl":
        V, d = R.choice([10, 20, 50, 100, 200, 500, 1000]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2])
        E = V / d
        return nq("Entre dos placas paralelas separadas %s m hay una diferencia de potencial de %s V. ¿Cuánto vale el campo eléctrico uniforme entre ellas?" % (num(d), num(V)), E,
                  [V * d, d / V, E / 2], "V/m", "E = ΔV / d = <b>%s V/m</b>." % num(E))
    if k == "dist":
        n = R.choice([2, 3, 4, 5])
        if R.random() < 0.5:
            return it("Si la distancia a una carga puntual se multiplica por %d, el campo eléctrico…" % n, "se divide entre %d" % (n * n),
                      ["se divide entre %d" % n, "se multiplica por %d" % n, "no cambia"], "E ∝ 1/r²: se divide entre %d² = %d." % (n, n * n))
        return it("Si la distancia a una carga puntual se multiplica por %d, el potencial eléctrico…" % n, "se divide entre %d" % n,
                  ["se divide entre %d" % (n * n), "se multiplica por %d" % n, "no cambia"], "V ∝ 1/r: se divide entre %d." % n)
    if k == "cero":
        d = R.choice([1, 2, 3, 4, 6])
        q1, q2 = R.choice([(1, 4), (4, 1), (1, 9), (9, 1)])
        r1 = d * math.sqrt(q1) / (math.sqrt(q1) + math.sqrt(q2))
        return nq("Dos cargas positivas de %s μC y %s μC están separadas %s m. ¿A qué distancia de la primera se anula el campo eléctrico, en el segmento que las une?" % (num(q1), num(q2), num(d)), r1,
                  [d / 2, d * q1 / (q1 + q2), d - r1, d * q2 / (q1 + q2)], "m",
                  "k q₁ / x² = k q₂ / (d − x)² → x / (d − x) = √(q₁ / q₂) → x = <b>%s m</b>." % num(r1))
    return tf(R, ["Las líneas de campo eléctrico salen de las cargas positivas y entran en las negativas.",
                  "Una carga positiva libre se mueve hacia potenciales decrecientes.",
                  "Las superficies equipotenciales son perpendiculares a las líneas de campo.",
                  "El campo eléctrico en el interior de un conductor en equilibrio es nulo.",
                  "El trabajo del campo eléctrico no depende del camino seguido.",
                  "Según el teorema de Gauss, el flujo eléctrico a través de una superficie cerrada es Q / ε₀."],
              [("Al mover una carga sobre una superficie equipotencial el campo realiza trabajo.", "si V no cambia, W = q ΔV = 0."),
               ("Las líneas de campo eléctrico pueden cortarse.", "en cada punto el campo tiene una sola dirección."),
               ("El campo eléctrico es una magnitud escalar.", "el campo es un vector; el potencial es escalar."),
               ("Dos cargas del mismo signo se atraen.", "las cargas del mismo signo se repelen."),
               ("El potencial creado por una carga negativa es positivo.", "V = k q / r es negativo si q es negativa.")],
              "el campo eléctrico")


# ============================================================ física: campo magnético e inducción
@mk("f_mag")
def f_mag(R, lv):
    k = R.choice(["Fq", "r", "hilo", "sol", "FL", "flujo", "fem", "trafo", "hilos", "dir", "tf", "T"])
    if k == "Fq":
        q, v, B = R.choice([(QE, "un protón"), (QE, "un electrón")]), R.choice([1e5, 2e5, 5e5, 1e6, 2e6, 3e6]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        F = QE * v * B
        return nq("%s entra perpendicularmente en un campo magnético de %s T con una velocidad de %s m/s. ¿Qué fuerza magnética actúa sobre él? (e = 1,6 · 10⁻¹⁹ C)" % (cap(q[1]), num(B), num(v)), F,
                  [QE * v / B, F * 2, v * B, QE * B / v], "N", "Fuerza de Lorentz: F = q v B sen 90° = <b>%s N</b>." % num(F))
    if k == "r":
        m, name = R.choice([(1.67e-27, "un protón"), (9.11e-31, "un electrón")])
        v, B = R.choice([1e5, 2e5, 5e5, 1e6, 2e6]), R.choice([0.01, 0.02, 0.05, 0.1, 0.5])
        r = m * v / (QE * B)
        return nq("¿Qué radio tiene la trayectoria circular de %s que se mueve a %s m/s perpendicular a un campo de %s T? (e = 1,6 · 10⁻¹⁹ C, m = %s kg)" % (name, num(v), num(B), num(m)), r,
                  [QE * B / (m * v), m * v * QE * B, r * 2, m * v * v / (QE * B)], "m", "q v B = m v² / r → r = m v / (q B) = <b>%s m</b>." % num(r))
    if k == "hilo":
        I, d = R.choice([1, 2, 5, 10, 15, 20, 50]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        B = MU * I / (2 * math.pi * d)
        return nq("¿Qué campo magnético crea un hilo recto e indefinido por el que circulan %s A a %s m de él? (μ₀ = 4π · 10⁻⁷ T·m/A)" % (num(I), num(d)), B,
                  [MU * I / d, MU * I / (2 * math.pi * d * d), B * 2, MU * I * 2 * math.pi * d], "T", "B = μ₀ I / (2π d) = <b>%s T</b>." % num(B))
    if k == "sol":
        N, L, I = R.choice([100, 200, 500, 1000, 2000]), R.choice([0.1, 0.2, 0.25, 0.5]), R.choice([0.5, 1, 2, 3, 5])
        B = MU * N * I / L
        return nq("Un solenoide de %s espiras y %s m de longitud lleva una corriente de %s A. ¿Qué campo magnético hay en su interior? (μ₀ = 4π · 10⁻⁷ T·m/A)" % (num(N), num(L), num(I)), B,
                  [MU * N * I, MU * I / L, B * 2, MU * N * I * L], "T", "B = μ₀ N I / L = <b>%s T</b>." % num(B))
    if k == "FL":
        I, L, B = R.choice([1, 2, 3, 5, 10]), R.choice([0.1, 0.2, 0.5, 1, 2]), R.choice([0.05, 0.1, 0.2, 0.5, 1])
        return nq("Un conductor de %s m por el que pasan %s A está perpendicular a un campo de %s T. ¿Qué fuerza actúa sobre él?" % (num(L), num(I), num(B)), I * L * B,
                  [I * B / L, I * L / B, I * L * B * 2, L * B], "N", "F = I L B sen 90° = <b>%s N</b>." % num(I * L * B))
    if k == "flujo":
        B, S, ang = R.choice([0.1, 0.2, 0.5, 1, 2]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2]), R.choice([0, 60])
        Phi = B * S * math.cos(math.radians(ang))
        return nq("Una espira de %s m² forma un ángulo de %d° entre su vector superficie y un campo de %s T. ¿Cuánto vale el flujo magnético?" % (num(S), ang, num(B)), Phi,
                  [B * S, B / S, B * S * math.sin(math.radians(60)), Phi * 2] if ang else [B / S, B * S / 2, B + S, B * S * 2], "Wb",
                  "Φ = B S cos %d° = <b>%s Wb</b>." % (ang, num(Phi)))
    if k == "fem":
        N, dPhi, t = R.choice([1, 10, 50, 100, 200, 500]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2]), R.choice([0.01, 0.02, 0.05, 0.1, 0.5])
        e = N * dPhi / t
        return nq("El flujo a través de cada una de las %s espiras de una bobina cambia %s Wb en %s s. ¿Qué fuerza electromotriz media se induce?" % (num(N), num(dPhi), num(t)), e,
                  [dPhi / t, N * dPhi * t, e * 2, N * t / dPhi], "V", "Ley de Faraday: |ε| = N ΔΦ / Δt = <b>%s V</b>." % num(e))
    if k == "trafo":
        Np, Ns, Vp = R.choice([100, 200, 500, 1000, 2000]), R.choice([50, 100, 250, 4000, 10000]), R.choice([12, 120, 230, 400])
        Vs = Vp * Ns / Np
        return nq("Un transformador tiene %s espiras en el primario y %s en el secundario. Si el primario recibe %s V, ¿qué tensión da el secundario?" % (num(Np), num(Ns), num(Vp)), Vs,
                  [Vp * Np / Ns, Vp, Vp * Ns, Vs * 2], "V", "V<sub>s</sub> / V<sub>p</sub> = N<sub>s</sub> / N<sub>p</sub> → V<sub>s</sub> = <b>%s V</b>." % num(Vs))
    if k == "hilos":
        I1, I2, d = R.choice([1, 2, 5, 10]), R.choice([1, 2, 4, 5, 10]), R.choice([0.01, 0.05, 0.1, 0.2])
        F = MU * I1 * I2 / (2 * math.pi * d)
        return nq("Dos hilos paralelos separados %s m llevan %s A y %s A. ¿Qué fuerza por unidad de longitud se ejercen? (μ₀ = 4π · 10⁻⁷ T·m/A)" % (num(d), num(I1), num(I2)), F,
                  [MU * I1 * I2 / d, MU * I1 * I2 / (2 * math.pi * d * d), F * 2], "N/m", "F / L = μ₀ I₁ I₂ / (2π d) = <b>%s N/m</b>." % num(F))
    if k == "dir":
        return tab(R, [("las corrientes paralelas del mismo sentido", "se atraen"), ("las corrientes paralelas de sentidos opuestos", "se repelen"),
                       ("una carga que se mueve paralela al campo magnético", "no sufre fuerza magnética"),
                       ("una carga que entra perpendicular a un campo uniforme", "describe una circunferencia"),
                       ("un flujo magnético que aumenta en una espira", "induce una corriente que crea un campo opuesto"),
                       ("un imán en reposo dentro de una bobina", "no induce corriente")],
                   "¿Qué ocurre con %s?", "¿En qué caso ocurre esto: %s?", "%s: %s.")
    if k == "T":
        m, name = R.choice([(1.67e-27, "un protón"), (9.11e-31, "un electrón")])
        B = R.choice([0.01, 0.05, 0.1, 0.5, 1])
        T = 2 * math.pi * m / (QE * B)
        return nq("¿Cuál es el periodo del movimiento circular de %s en un campo magnético de %s T? (m = %s kg, e = 1,6 · 10⁻¹⁹ C)" % (name, num(B), num(m)), T,
                  [m / (QE * B), 2 * math.pi * QE * B / m, T * 2, math.pi * m / (QE * B)], "s", "T = 2π m / (q B), que no depende de la velocidad: <b>%s s</b>." % num(T))
    return tf(R, ["La fuerza magnética sobre una carga en movimiento es perpendicular a su velocidad.",
                  "La fuerza magnética no cambia el módulo de la velocidad de una carga.",
                  "Las líneas de campo magnético son cerradas.",
                  "La ley de Lenz dice que la corriente inducida se opone a la variación del flujo.",
                  "Un alternador transforma energía mecánica en energía eléctrica.",
                  "Un transformador solo funciona con corriente alterna."],
              [("La fuerza magnética realiza trabajo sobre una carga en movimiento.", "es perpendicular a la velocidad y no realiza trabajo."),
               ("Existen polos magnéticos aislados.", "no hay monopolos: las líneas son cerradas."),
               ("Un imán quieto junto a una espira induce corriente.", "solo hay inducción si cambia el flujo."),
               ("Un transformador eleva la tensión de la corriente continua.", "necesita corriente alterna para que cambie el flujo."),
               ("Una carga en reposo sufre fuerza en un campo magnético.", "F = q v B: si v = 0, no hay fuerza.")],
              "el magnetismo y la inducción")


# ============================================================ física: vibraciones y ondas
@mk("f_mas")
def f_mas(R, lv):
    k = R.choice(["Tm", "Tp", "vmax", "amax", "E", "f", "eq", "L"])
    if k == "Tm":
        m, kk = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2, 4]), R.choice([10, 20, 40, 50, 100, 200, 400])
        T = 2 * math.pi * math.sqrt(m / kk)
        return nq("Un muelle de constante %s N/m tiene colgada una masa de %s kg. ¿Cuál es el periodo de oscilación?" % (num(kk), num(m)), T,
                  [2 * math.pi * math.sqrt(kk / m), math.sqrt(m / kk), 2 * math.pi * m / kk, T * 2], "s", "T = 2π √(m / k) = <b>%s s</b>." % num(T))
    if k == "Tp":
        L = R.choice([0.25, 0.5, 1, 1.5, 2, 2.5, 4])
        T = 2 * math.pi * math.sqrt(L / G)
        return nq("¿Cuál es el periodo de un péndulo simple de %s m de longitud? %s" % (num(L), GT), T,
                  [2 * math.pi * math.sqrt(G / L), math.sqrt(L / G), 2 * math.pi * L / G, T * 2], "s", "T = 2π √(L / g) = <b>%s s</b>." % num(T))
    if k == "L":
        T = R.choice([1, 1.5, 2, 2.5, 3, 4])
        L = G * (T / (2 * math.pi)) ** 2
        return nq("¿Qué longitud debe tener un péndulo para que su periodo sea %s s? %s" % (num(T), GT), L,
                  [G * T / (2 * math.pi), G * T * T, L * 2, T * T / G], "m", "L = g T² / (4π²) = <b>%s m</b>." % num(L))
    if k == "vmax":
        A, f = R.choice([0.01, 0.02, 0.05, 0.1, 0.2]), R.choice([0.5, 1, 2, 2.5, 5, 10])
        v = A * 2 * math.pi * f
        return nq("Un oscilador armónico tiene una amplitud de %s m y una frecuencia de %s Hz. ¿Cuál es su velocidad máxima?" % (num(A), num(f)), v,
                  [A * f, A * (2 * math.pi * f) ** 2, v / 2, 2 * math.pi * f / A], "m/s", "v<sub>máx</sub> = A ω = A · 2π f = <b>%s m/s</b>." % num(v))
    if k == "amax":
        A, f = R.choice([0.01, 0.02, 0.05, 0.1, 0.2]), R.choice([0.5, 1, 2, 5])
        a = A * (2 * math.pi * f) ** 2
        return nq("Un oscilador armónico tiene una amplitud de %s m y una frecuencia de %s Hz. ¿Cuál es su aceleración máxima?" % (num(A), num(f)), a,
                  [A * 2 * math.pi * f, A * f * f, a / 2, A * (2 * math.pi * f) ** 3], "m/s²", "a<sub>máx</sub> = A ω² = <b>%s m/s²</b>." % num(a))
    if k == "E":
        kk, A = R.choice([20, 50, 100, 200, 400, 500]), R.choice([0.02, 0.05, 0.1, 0.2, 0.3])
        E = 0.5 * kk * A * A
        return nq("¿Qué energía mecánica tiene un oscilador de constante %s N/m y amplitud %s m?" % (num(kk), num(A)), E,
                  [kk * A * A, kk * A, 0.5 * kk * A, E * 4], "J", "E = ½ k A² = <b>%s J</b>." % num(E))
    if k == "f":
        w = R.choice([2, 4, 5, 10, 20, 50, 100])
        return nq("La ecuación de un oscilador es x = 0,05 sen(%s π t) en unidades del SI. ¿Cuál es su frecuencia?" % num(w), w / 2,
                  [w, w * math.pi, 2 / w, w / (2 * math.pi)], "Hz", "ω = %s π rad/s y f = ω / (2π) = <b>%s Hz</b>." % (num(w), num(w / 2)))
    A, w = R.choice([0.02, 0.05, 0.1, 0.2, 0.3]), R.choice([2, 4, 5, 10, 20])
    return nq("Un oscilador sigue la ecuación x = %s cos(%s t) en unidades del SI. ¿Cuál es su velocidad máxima?" % (num(A), num(w)), A * w,
              [A * w * w, A / w, w / A, A * w * 2 * math.pi], "m/s", "v<sub>máx</sub> = A ω = %s · %s = <b>%s m/s</b>." % (num(A), num(w), num(A * w)))


@mk("f_onda")
def f_onda(R, lv):
    k = R.choice(["v", "lam", "f", "eq_v", "eq_lam", "beta", "I", "dop", "tf", "tab"])
    if k == "v":
        lam, f = R.choice([0.2, 0.5, 0.8, 1, 1.5, 2, 3, 4]), R.choice([10, 20, 50, 100, 200, 440, 500])
        return nq("Una onda tiene una longitud de onda de %s m y una frecuencia de %s Hz. ¿Con qué velocidad se propaga?" % (num(lam), num(f)), lam * f,
                  [lam / f, f / lam, lam * f * 2], "m/s", "v = λ f = <b>%s m/s</b>." % num(lam * f))
    if k == "lam":
        f = R.choice([20, 50, 100, 200, 340, 440, 680, 1000, 2000])
        return nq("¿Qué longitud de onda tiene un sonido de %s Hz en el aire (v = 340 m/s)?" % num(f), 340 / f, [340 * f, f / 340, 340 / f * 2], "m",
                  "λ = v / f = 340 / %s = <b>%s m</b>." % (num(f), num(340 / f)))
    if k == "f":
        lam = R.choice([400e-9, 500e-9, 600e-9, 700e-9, 0.01, 0.1, 1, 3])
        f = C / lam
        return nq("¿Qué frecuencia tiene una onda electromagnética de %s m de longitud de onda en el vacío?" % num(lam), f, [C * lam, lam / C, f / 2], "Hz",
                  "f = c / λ = 3 · 10⁸ / %s = <b>%s Hz</b>." % (num(lam), num(f)))
    if k in ("eq_v", "eq_lam"):
        A, w, kk = R.choice([0.01, 0.02, 0.05, 0.1]), R.choice([2, 4, 10, 20, 100]), R.choice([0.5, 1, 2, 4, 5, 10])
        q = "Una onda viene dada por y = %s sen(%s π t − %s π x) en unidades del SI. " % (num(A), num(w), num(kk))
        if k == "eq_v":
            return nq(q + "¿Cuál es su velocidad de propagación?", w / kk, [kk / w, w * kk, w / kk * math.pi], "m/s",
                      "v = ω / k = %s π / (%s π) = <b>%s m/s</b>." % (num(w), num(kk), num(w / kk)))
        return nq(q + "¿Cuál es su longitud de onda?", 2 / kk, [kk / 2, 2 * kk, 1 / kk], "m", "λ = 2π / k = 2π / (%s π) = <b>%s m</b>." % (num(kk), num(2 / kk)))
    if k == "beta":
        e = R.choice([-8, -7, -6, -5, -4, -3, -2])
        b = 10 * (e + 12)
        return nq("¿Qué nivel de intensidad sonora corresponde a una intensidad de 10<sup>%d</sup> W/m²? (I₀ = 10⁻¹² W/m²)" % e, b, [b / 10, b + 10, b - 10, 10 * abs(e), 2 * b], "dB",
                  "β = 10 log(I / I₀) = 10 log(10<sup>%d</sup>) = <b>%d dB</b>." % (e + 12, b))
    if k == "I":
        P, r = R.choice([1, 2, 5, 10, 20, 50, 100]), R.choice([1, 2, 5, 10, 20])
        I = P / (4 * math.pi * r * r)
        return nq("Un foco sonoro emite %s W por igual en todas direcciones. ¿Qué intensidad llega a %s m?" % (num(P), num(r)), I,
                  [P / (4 * math.pi * r), P / (r * r), I * 2, P / (2 * math.pi * r * r), P / (4 * math.pi), I / 2], "W/m²", "I = P / (4π r²) = <b>%s W/m²</b>." % num(I))
    if k == "dop":
        f, vs = R.choice([400, 500, 600, 800, 1000]), R.choice([10, 20, 25, 30, 34, 40])
        fo = f * 340 / (340 - vs)
        return nq("Una ambulancia emite un sonido de %s Hz y se acerca a un observador en reposo a %s m/s. ¿Qué frecuencia percibe el observador? (v<sub>sonido</sub> = 340 m/s)" % (num(f), num(vs)), fo,
                  [f * 340 / (340 + vs), f * (340 + vs) / 340, f, f * (340 - vs) / 340], "Hz",
                  "Al acercarse la fuente la frecuencia aumenta: f′ = f v / (v − v<sub>F</sub>) = <b>%s Hz</b>." % num(fo))
    if k == "tab":
        return tab(R, [("la frecuencia", "número de oscilaciones por segundo"), ("la longitud de onda", "distancia entre dos puntos en fase consecutivos"),
                       ("la amplitud", "elongación máxima"), ("el periodo", "tiempo de una oscilación completa"),
                       ("el número de onda", "2π dividido entre la longitud de onda"), ("la intensidad", "energía por unidad de tiempo y de superficie"),
                       ("una onda transversal", "vibra perpendicular a la propagación"), ("una onda longitudinal", "vibra en la dirección de propagación"),
                       ("la difracción", "la onda bordea un obstáculo o una rendija"), ("una onda estacionaria", "tiene nodos y vientres fijos")],
                   "¿Qué es %s?", "¿Cómo se llama esto: %s?", "%s: %s.")
    return tf(R, ["El sonido es una onda longitudinal.", "Las ondas electromagnéticas se propagan en el vacío.",
                  "La frecuencia de una onda no cambia al pasar de un medio a otro.", "La intensidad de una onda esférica disminuye con el cuadrado de la distancia.",
                  "En una onda estacionaria la distancia entre dos nodos consecutivos es media longitud de onda.", "Una onda transporta energía, pero no materia."],
              [("El sonido se propaga en el vacío.", "es una onda mecánica y necesita un medio."),
               ("Al cambiar de medio cambia la frecuencia de la onda.", "cambian la velocidad y la longitud de onda; la frecuencia no."),
               ("La luz es una onda longitudinal.", "es una onda transversal."),
               ("Una onda transporta materia de un punto a otro.", "transporta energía, no materia."),
               ("Si una fuente sonora se aleja, el observador oye una frecuencia mayor.", "si se aleja, la frecuencia percibida disminuye.")],
              "las ondas")


@mk("f_opt")
def f_opt(R, lv):
    k = R.choice(["snell", "lim", "vn", "lente", "pot", "aum", "espejo", "tab", "tf", "lam"])
    if k == "snell":
        n2, s1 = R.choice([1.33, 1.5, 1.6, 2.42]), R.choice([0.5, math.sqrt(2) / 2, math.sqrt(3) / 2])
        a1 = {0.5: 30, round(math.sqrt(2) / 2, 6): 45, round(math.sqrt(3) / 2, 6): 60}[round(s1, 6)]
        a2 = math.degrees(math.asin(s1 / n2))
        return nq("Un rayo pasa del aire al agua o al vidrio, de índice %s, con un ángulo de incidencia de %d°. ¿Cuál es el ángulo de refracción?" % (num(n2), a1), a2,
                  [a1 / n2, a1 * n2, math.degrees(math.asin(min(1, s1 * n2 / 2))), 90 - a2], "°",
                  "Snell: sen %d° = %s · sen θ → θ = <b>%s°</b>." % (a1, num(n2), num(a2)))
    if k == "lim":
        n1 = R.choice([1.33, 1.5, 1.6, 2.42, 1.2, 1.25])
        L = math.degrees(math.asin(1 / n1))
        return nq("¿Cuál es el ángulo límite para la luz que pasa de un medio de índice %s al aire?" % num(n1), L,
                  [math.degrees(math.asin(1 / n1 / 2)), 90 - L, L / 2, math.degrees(math.atan(1 / n1))], "°",
                  "sen L = n<sub>aire</sub> / n = 1 / %s → L = <b>%s°</b>. Por encima de L hay reflexión total." % (num(n1), num(L)))
    if k == "vn":
        n = R.choice([1.2, 1.25, 1.33, 1.5, 1.6, 2, 2.42])
        return nq("¿A qué velocidad se propaga la luz en un medio de índice de refracción %s? (c = 3 · 10⁸ m/s)" % num(n), C / n, [C * n, n / C, C], "m/s",
                  "v = c / n = <b>%s m/s</b>." % num(C / n))
    if k == "lam":
        lam, n = R.choice([400, 450, 500, 550, 600, 650, 700]), R.choice([1.33, 1.5, 1.6, 2])
        return nq("Una luz de %s nm en el vacío entra en un medio de índice %s. ¿Qué longitud de onda tiene en ese medio?" % (num(lam), num(n)), lam / n, [lam * n, lam, lam / n / 2], "nm",
                  "La frecuencia no cambia y v = c / n, así que λ = λ₀ / n = <b>%s nm</b>." % num(lam / n))
    if k == "lente":
        f, s = R.choice([0.1, 0.2, 0.25, 0.5]), R.choice([-0.3, -0.4, -0.5, -0.6, -0.75, -1, -1.5])
        if abs(abs(s) - f) < 1e-9 or abs(s) < f:
            return None
        sp = 1 / (1 / f + 1 / s)
        return nq("Un objeto está a %s m delante de una lente convergente de %s m de distancia focal. ¿A qué distancia de la lente se forma la imagen?" % (num(-s), num(f)), sp,
                  [1 / (1 / f - 1 / s), f - s, -s - f, f * -s], "m",
                  "1/s′ − 1/s = 1/f′ con s = −%s m: 1/s′ = 1/%s − 1/%s → s′ = <b>%s m</b> (imagen real)." % (num(-s), num(f), num(-s), num(sp)))
    if k == "pot":
        f = R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 1, 2, -0.5, -0.25, -1])
        return nq("¿Qué potencia tiene una lente de %s m de distancia focal imagen?" % num(f), 1 / f, [f, 1 / f * 10, -1 / f, 100 / f if abs(f) < 1 else 1 / f / 100], "dioptrías",
                  "P = 1 / f′ (f′ en metros) = <b>%s dioptrías</b>%s." % (num(1 / f), ": es divergente" if f < 0 else ""), neg=True)
    if k == "aum":
        s, sp = R.choice([(-0.3, 0.6), (-0.4, 0.4), (-0.5, 1), (-0.6, 0.3), (-0.75, 1.5), (-1, 0.25)])
        m = sp / s
        return nq("Una lente forma la imagen a s′ = %s m de un objeto situado en s = %s m. ¿Cuál es el aumento lateral?" % (num(sp), num(s)), m,
                  [-m, s / sp, sp - s, sp * s], "", "Aumento lateral: β = s′ / s = %s / (%s) = <b>%s</b>: la imagen está invertida." % (num(sp), num(s), num(m)), neg=True)
    if k == "espejo":
        return tab(R, [("un espejo plano", "imagen virtual, derecha y del mismo tamaño"),
                       ("un espejo convexo", "imagen virtual, derecha y más pequeña"),
                       ("una lente divergente", "imagen virtual, derecha y más pequeña que el objeto"),
                       ("una lente convergente con el objeto entre el foco y la lente", "imagen virtual, derecha y mayor (lupa)"),
                       ("una lente convergente con el objeto lejos de la lente", "imagen real, invertida y más pequeña"),
                       ("un espejo cóncavo con el objeto en el centro de curvatura", "imagen real, invertida y del mismo tamaño")],
                   "¿Qué imagen da %s?", "¿Qué sistema da esta imagen: %s?", "%s: %s.")
    if k == "tab":
        return tab(R, [("la miopía", "se corrige con lentes divergentes"), ("la hipermetropía", "se corrige con lentes convergentes"),
                       ("el astigmatismo", "se corrige con lentes cilíndricas"), ("la presbicia", "se corrige con lentes convergentes para ver de cerca"),
                       ("la reflexión total", "se usa en la fibra óptica"), ("la dispersión", "separa la luz blanca en colores en un prisma")],
                   "¿Qué se cumple para %s?", "¿A qué se refiere esto: %s?", "%s: %s.")
    return tf(R, ["La luz tiene comportamiento de onda y de partícula.", "La reflexión total solo ocurre al pasar a un medio de menor índice.",
                  "Una lente divergente siempre da imágenes virtuales de objetos reales.", "La potencia de una lente se mide en dioptrías.",
                  "En la refracción cambia la velocidad de la luz.", "El índice de refracción de un medio es siempre mayor que 1."],
              [("La luz se propaga más deprisa en el agua que en el aire.", "en el agua v = c / 1,33, más despacio."),
               ("La miopía se corrige con lentes convergentes.", "se corrige con lentes divergentes."),
               ("La reflexión total ocurre al pasar del aire al agua.", "ocurre al pasar a un medio de menor índice."),
               ("Al refractarse la luz cambia su frecuencia.", "la frecuencia no cambia; cambian la velocidad y la longitud de onda."),
               ("Una lupa da una imagen real e invertida.", "la lupa da una imagen virtual, derecha y mayor.")],
              "la óptica")


# ============================================================ física moderna
@mk("f_rel")
def f_rel(R, lv):
    k = R.choice(["t", "L", "E", "def", "m", "tf"])
    b, g = R.choice([(0.6, 1.25), (0.8, 5 / 3), (0.5, 2 / math.sqrt(3)), (0.866, 2), (0.99, 7.09)])
    if k == "t":
        t0 = R.choice([1, 2, 5, 10, 20, 60])
        return nq("Una nave viaja a %s c. Un reloj de la nave marca %s s. ¿Cuánto tiempo mide un observador en la Tierra?" % (num(b), num(t0)), t0 * g,
                  [t0 / g, t0 * b, t0, t0 * g * g], "s", "Dilatación del tiempo: Δt = γ Δt₀ con γ = 1 / √(1 − v²/c²) = %s: <b>%s s</b>." % (num(g), num(t0 * g)))
    if k == "L":
        L0 = R.choice([10, 20, 50, 100, 200])
        return nq("Una regla mide %s m en reposo. ¿Qué longitud mide un observador respecto al que se mueve a %s c en la dirección de su longitud?" % (num(L0), num(b)), L0 / g,
                  [L0 * g, L0 * b, L0, L0 * (1 - b)], "m", "Contracción de la longitud: L = L₀ / γ = %s / %s = <b>%s m</b>." % (num(L0), num(g), num(L0 / g)))
    if k == "E":
        m = R.choice([1e-3, 1e-6, 0.001, 0.01, 0.1, 1, 9.11e-31, 1.67e-27])
        return nq("¿Qué energía equivale a una masa de %s kg? (c = 3 · 10⁸ m/s)" % num(m), m * C * C, [m * C, m * C * C / 2, m * C ** 3], "J",
                  "E = m c² = <b>%s J</b>." % num(m * C * C))
    if k == "def":
        dm = R.choice([0.0304, 0.0186, 0.0095, 0.0024, 0.0313, 0.0425])
        return nq("En una reacción nuclear se pierde una masa de %s u. ¿Qué energía se libera? (1 u equivale a 931,5 MeV)" % num(dm), dm * 931.5,
                  [dm / 931.5, dm * 931.5 * 1000, dm * 9e16], "MeV", "E = Δm · 931,5 MeV/u = <b>%s MeV</b>." % num(dm * 931.5))
    if k == "m":
        m0 = R.choice([1, 2, 5, 10])
        return nq("Una partícula tiene %s kg de masa en reposo y se mueve a %s c. ¿Cuánto vale su energía total? (c = 3 · 10⁸ m/s)" % (num(m0), num(b)), g * m0 * C * C,
                  [m0 * C * C, m0 * C * C / g, 0.5 * m0 * (b * C) ** 2], "J", "E = γ m c² = %s · %s · (3 · 10⁸)² = <b>%s J</b>." % (num(g), num(m0), num(g * m0 * C * C)))
    return tf(R, ["La velocidad de la luz en el vacío es la misma para todos los observadores inerciales.",
                  "Un reloj en movimiento marcha más despacio para un observador en reposo.",
                  "Ningún cuerpo con masa puede alcanzar la velocidad de la luz.", "La masa es una forma de energía: E = m c²."],
              [("La velocidad de la luz depende de la velocidad de la fuente.", "es la misma para todos los observadores inerciales."),
               ("Un objeto en movimiento se alarga en la dirección del movimiento.", "se contrae en esa dirección."),
               ("Con suficiente energía, un electrón puede superar la velocidad de la luz.", "la velocidad de la luz es un límite."),
               ("La dilatación del tiempo solo es una ilusión de los relojes mecánicos.", "afecta al tiempo mismo y se ha medido con muones y relojes atómicos.")],
              "la relatividad especial")


@mk("f_cuant")
def f_cuant(R, lv):
    k = R.choice(["Ef", "Elam", "foto", "umbral", "frenado", "debr", "bohr", "tf"])
    if k == "Ef":
        f = R.choice([4e14, 5e14, 6e14, 7.5e14, 1e15, 1.5e15, 3e15])
        return nq("¿Qué energía tiene un fotón de frecuencia %s Hz? (h = 6,63 · 10⁻³⁴ J·s)" % num(f), H * f, [H / f, f / H, H * f * 2], "J", "E = h f = <b>%s J</b>." % num(H * f))
    if k == "Elam":
        lam = R.choice([200, 300, 400, 450, 500, 550, 600, 700])
        E = H * C / (lam * 1e-9)
        return nq("¿Qué energía tiene un fotón de %s nm? (h = 6,63 · 10⁻³⁴ J·s, c = 3 · 10⁸ m/s)" % num(lam), E, [H * lam * 1e-9 / C, H * C / lam, E * 2], "J",
                  "E = h c / λ = <b>%s J</b>." % num(E))
    if k == "foto":
        W, f = R.choice([(2.3, 1e15), (2.3, 8e14), (4.3, 1.5e15), (1.9, 7e14), (2.1, 1e15), (4.7, 2e15)])
        Ec = H * f / QE - W
        if Ec <= 0:
            return None
        return nq("Sobre un metal de trabajo de extracción %s eV incide luz de %s Hz. ¿Qué energía cinética máxima tienen los electrones arrancados? (h = 6,63 · 10⁻³⁴ J·s, 1 eV = 1,6 · 10⁻¹⁹ J)" % (num(W), num(f)), Ec,
                  [H * f / QE + W, H * f / QE, W, Ec * 2], "eV", "E<sub>c</sub> = h f − W = %s eV − %s eV = <b>%s eV</b>." % (num(H * f / QE), num(W), num(Ec)))
    if k == "umbral":
        W = R.choice([1.9, 2.1, 2.3, 2.7, 4.3, 4.7, 5.1])
        f0 = W * QE / H
        return nq("¿Cuál es la frecuencia umbral de un metal cuyo trabajo de extracción es %s eV? (h = 6,63 · 10⁻³⁴ J·s, 1 eV = 1,6 · 10⁻¹⁹ J)" % num(W), f0,
                  [W / H, H / (W * QE), f0 / 2, W * QE * H], "Hz", "f₀ = W / h = %s · 1,6 · 10⁻¹⁹ / 6,63 · 10⁻³⁴ = <b>%s Hz</b>." % (num(W), num(f0)))
    if k == "frenado":
        Ec = R.choice([0.5, 1, 1.5, 2, 2.5, 3])
        return it("Los fotoelectrones más rápidos tienen %s eV de energía cinética. ¿Qué potencial de frenado los detiene?" % num(Ec), "%s V" % num(Ec),
                  ["%s V" % num(Ec * 2), "%s V" % num(Ec / 2), "%s V" % num(Ec * 1.6)],
                  "e V<sub>f</sub> = E<sub>c, máx</sub>: si E<sub>c</sub> = %s eV, V<sub>f</sub> = <b>%s V</b>." % (num(Ec), num(Ec)))
    if k == "debr":
        m, v, name = R.choice([(9.11e-31, 1e6, "un electrón"), (9.11e-31, 2e6, "un electrón"), (1.67e-27, 1e5, "un protón"), (0.145, 40, "una pelota de béisbol"), (9.11e-31, 5e5, "un electrón")])
        lam = H / (m * v)
        return nq("¿Cuál es la longitud de onda de De Broglie de %s de %s kg que se mueve a %s m/s? (h = 6,63 · 10⁻³⁴ J·s)" % (name, num(m), num(v)), lam,
                  [m * v / H, H * m * v, lam * 2], "m", "λ = h / (m v) = <b>%s m</b>." % num(lam))
    if k == "bohr":
        n1, n2 = R.choice([(1, 2), (2, 3), (1, 3), (2, 4), (3, 4), (2, 5), (3, 5)])
        E = 13.6 * (1 / n1 ** 2 - 1 / n2 ** 2)
        return nq("En el átomo de hidrógeno (E<sub>n</sub> = −13,6 / n² eV), ¿qué energía tiene el fotón emitido al pasar el electrón de n = %d a n = %d?" % (n2, n1), E,
                  [13.6 / n2 ** 2, 13.6 / n1 ** 2, 13.6 * (1 / n1 - 1 / n2), E * 2], "eV", "E = 13,6 (1/%d² − 1/%d²) = <b>%s eV</b>." % (n1, n2, num(E)))
    return tf(R, ["En el efecto fotoeléctrico, la energía de los electrones depende de la frecuencia de la luz.",
                  "Por debajo de la frecuencia umbral no se arrancan electrones, por intensa que sea la luz.",
                  "Las partículas materiales tienen asociada una longitud de onda.",
                  "El principio de incertidumbre limita la precisión con que se miden a la vez la posición y el momento."],
              [("Aumentar la intensidad de la luz aumenta la energía cinética de los fotoelectrones.", "aumenta el número de electrones, no su energía."),
               ("Cualquier luz arranca electrones si es muy intensa.", "hace falta superar la frecuencia umbral."),
               ("La energía de un fotón es proporcional a su longitud de onda.", "E = h c / λ: es inversamente proporcional."),
               ("En el modelo de Bohr el electrón puede tener cualquier energía.", "solo puede ocupar niveles de energía permitidos.")],
              "la física cuántica")


EL_NUC = {84: "Po", 86: "Rn", 88: "Ra", 90: "Th", 91: "Pa", 92: "U", 82: "Pb", 83: "Bi", 6: "C", 7: "N", 55: "Cs", 56: "Ba", 53: "I", 54: "Xe", 19: "K", 20: "Ca", 18: "Ar", 27: "Co", 28: "Ni", 38: "Sr", 39: "Y"}


@mk("f_nuc")
def f_nuc(R, lv):
    k = R.choice(["rest", "frac", "t", "alfa", "beta", "act", "enl", "tab", "tf"])
    T = R.choice([2, 5, 8, 10, 12, 20, 30, 1600, 5730])
    if k == "rest":
        n = R.choice([1, 2, 3, 4, 5])
        m0 = R.choice([16, 32, 64, 80, 100, 160, 200, 320])
        return nq("Un isótopo tiene un periodo de semidesintegración de %s años. De una muestra de %s g, ¿cuánto queda sin desintegrar al cabo de %s años?" % (num(T), num(m0), num(n * T)), m0 / 2 ** n,
                  [m0 / (2 * n), m0 - m0 / 2 ** n, m0 / 2 ** (n + 1), m0 / n], "g", "Han pasado %d periodos: m = %s / 2<sup>%d</sup> = <b>%s g</b>." % (n, num(m0), n, num(m0 / 2 ** n)))
    if k == "frac":
        n = R.choice([1, 2, 3, 4, 5, 6])
        ws = [x for x in dict.fromkeys(["1/%d" % (2 * n), "1/%d" % (2 ** (n + 1)), "%d/%d" % (2 ** n - 1, 2 ** n), "1/%d" % (n + 1), "1/%d" % (2 ** n * 2 + 2)]) if x != "1/%d" % (2 ** n)]
        return it("¿Qué fracción de los núcleos iniciales queda sin desintegrar después de %d periodos de semidesintegración?" % n, "1/%d" % (2 ** n), ws[:3], "Cada periodo la cantidad se reduce a la mitad: (1/2)<sup>%d</sup> = 1/%d." % (n, 2 ** n))
    if k == "t":
        n = R.choice([2, 3, 4, 5])
        return nq("El periodo de semidesintegración de un isótopo es %s años. ¿Cuánto tarda una muestra en reducirse a 1/%d de la inicial?" % (num(T), 2 ** n), n * T,
                  [T * 2 ** n, T / n, T * (2 ** n - 1), T], "años", "1/%d = (1/2)<sup>%d</sup>: hacen falta %d periodos, <b>%s años</b>." % (2 ** n, n, n, num(n * T)))
    if k == "alfa":
        Z, A = R.choice([(92, 238), (88, 226), (86, 222), (84, 210), (90, 232), (92, 235)])
        el = EL_NUC.get(Z - 2)
        if not el:
            return None
        return it("Un núcleo de %s-%d (Z = %d) emite una partícula alfa. ¿Qué núcleo se forma?" % (EL_NUC[Z], A, Z), "%s-%d (Z = %d)" % (el, A - 4, Z - 2),
                  ["%s-%d (Z = %d)" % (EL_NUC.get(Z - 4, el), A - 2, Z - 4) if Z - 4 in EL_NUC else "%s-%d (Z = %d)" % (el, A - 2, Z - 2),
                   "%s-%d (Z = %d)" % (EL_NUC.get(Z + 1, "?"), A, Z + 1) if Z + 1 in EL_NUC else "%s-%d (Z = %d)" % (el, A, Z - 2), "%s-%d (Z = %d)" % (EL_NUC[Z], A - 4, Z)],
                  "En la emisión alfa (⁴₂He) el número másico baja 4 y el atómico baja 2: <b>%s-%d</b>." % (el, A - 4))
    if k == "beta":
        Z, A = R.choice([(6, 14), (55, 137), (53, 131), (19, 40), (27, 60), (38, 90), (90, 234), (82, 210), (83, 210)])
        el = EL_NUC.get(Z + 1)
        if not el:
            return None
        return it("Un núcleo de %s-%d (Z = %d) sufre una desintegración beta menos. ¿Qué núcleo se forma?" % (EL_NUC[Z], A, Z), "%s-%d (Z = %d)" % (el, A, Z + 1),
                  ["%s-%d (Z = %d)" % (EL_NUC.get(Z - 1, el), A, Z - 1) if Z - 1 in EL_NUC else "%s-%d (Z = %d)" % (el, A - 1, Z + 1),
                   "%s-%d (Z = %d)" % (EL_NUC[Z], A - 1, Z), "%s-%d (Z = %d)" % (el, A + 1, Z + 1)],
                  "En la emisión β⁻ un neutrón se transforma en protón: A no cambia y Z aumenta en 1: <b>%s-%d</b>." % (el, A))
    if k == "act":
        n = R.choice([1, 2, 3, 4])
        A0 = R.choice([800, 1200, 1600, 2000, 3200, 4000])
        return nq("Una muestra tiene una actividad de %s Bq. ¿Qué actividad tendrá después de %d periodos de semidesintegración?" % (num(A0), n), A0 / 2 ** n,
                  [A0 / (2 * n), A0 - A0 / 2 ** n, A0 / 2 ** (n + 1), A0 / (n + 1), A0 * 2 ** n], "Bq", "La actividad también se reduce a la mitad en cada periodo: <b>%s Bq</b>." % num(A0 / 2 ** n))
    if k == "enl":
        A, dm = R.choice([(4, 0.0304), (12, 0.0989), (16, 0.137), (56, 0.528), (238, 1.93)])
        E = dm * 931.5
        return nq("El defecto de masa de un núcleo con A = %d es %s u. ¿Cuál es su energía de enlace por nucleón? (1 u equivale a 931,5 MeV)" % (A, num(dm)), E / A,
                  [E, E * A, dm / A, E / A / 2], "MeV/nucleón", "E<sub>enlace</sub> = %s · 931,5 = %s MeV; por nucleón: %s / %d = <b>%s MeV</b>." % (num(dm), num(E), num(E), A, num(E / A)))
    if k == "tab":
        return tab(R, [("la radiación alfa", "núcleos de helio, poco penetrante"), ("la radiación beta menos", "electrones procedentes del núcleo"),
                       ("la radiación gamma", "ondas electromagnéticas muy penetrantes"), ("la fisión nuclear", "un núcleo pesado se divide en dos más ligeros"),
                       ("la fusión nuclear", "dos núcleos ligeros se unen en uno más pesado"), ("el periodo de semidesintegración", "tiempo en que se desintegra la mitad de los núcleos"),
                       ("el defecto de masa", "diferencia entre la masa de los nucleones y la del núcleo"), ("los isótopos", "núcleos con igual Z y distinto número de neutrones")],
                   "¿Qué es %s?", "¿A qué se refiere esto: %s?", "%s: %s.")
    return tf(R, ["La fuerza nuclear fuerte mantiene unidos protones y neutrones.", "En la fusión del Sol se forma helio a partir de hidrógeno.",
                  "Los núcleos con mayor energía de enlace por nucleón son los más estables.", "Las centrales nucleares actuales funcionan por fisión."],
              [("La radiación gamma está formada por partículas con carga.", "son fotones, sin carga."),
               ("En la desintegración alfa el número atómico aumenta en 2.", "disminuye en 2."),
               ("Las centrales nucleares funcionan por fusión.", "funcionan por fisión del uranio."),
               ("El periodo de semidesintegración depende de la masa de la muestra.", "es una propiedad del isótopo.")],
              "la física nuclear")


# ============================================================ química
ELEM = [(1, "H", "hidrógeno"), (3, "Li", "litio"), (4, "Be", "berilio"), (5, "B", "boro"), (6, "C", "carbono"), (7, "N", "nitrógeno"),
        (8, "O", "oxígeno"), (9, "F", "flúor"), (10, "Ne", "neón"), (11, "Na", "sodio"), (12, "Mg", "magnesio"), (13, "Al", "aluminio"),
        (14, "Si", "silicio"), (15, "P", "fósforo"), (16, "S", "azufre"), (17, "Cl", "cloro"), (18, "Ar", "argón"), (19, "K", "potasio"),
        (20, "Ca", "calcio"), (21, "Sc", "escandio"), (22, "Ti", "titanio"), (23, "V", "vanadio"), (25, "Mn", "manganeso"), (26, "Fe", "hierro"),
        (27, "Co", "cobalto"), (28, "Ni", "níquel"), (30, "Zn", "cinc"), (31, "Ga", "galio"), (32, "Ge", "germanio"), (33, "As", "arsénico"),
        (34, "Se", "selenio"), (35, "Br", "bromo"), (36, "Kr", "kriptón"), (37, "Rb", "rubidio"), (38, "Sr", "estroncio")]
ORDER = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s"]
CAPA = {"s": 2, "p": 6, "d": 10}
SUPN = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def conf(Z, order=ORDER):
    out, left = [], Z
    for o in order:
        n = min(left, CAPA[o[-1]])
        if n:
            out.append((o, n))
        left -= n
        if not left:
            break
    return out


def cstr(c):
    return " ".join("%s%s" % (o, str(n).translate(SUPN)) for o, n in c)


def per_grp(Z):
    c = conf(Z)
    per = max(int(o[0]) for o, _ in c)
    last = c[-1]
    if last[0][-1] == "s":
        g = last[1] if Z != 2 else 18
    elif last[0][-1] == "p":
        g = 12 + last[1]
    else:
        g = 2 + last[1]
    return per, g


@mk("q_atom")
def q_atom(R, lv):
    k = R.choice(["conf", "conf", "per", "grp", "val", "qn", "ion", "prop", "prop", "tf"])
    Z, sym, name = R.choice(ELEM)
    if k == "conf":
        c = conf(Z)
        right = cstr(c)
        w = set()
        if any(o == "3d" for o, _ in c):
            w.add(cstr(conf(Z, ["1s", "2s", "2p", "3s", "3p", "3d", "4s", "4p"])))
        for d in (-1, 1, 2):
            if 0 < Z + d <= 38:
                w.add(cstr(conf(Z + d)))
        w.discard(right)
        w = sorted(w)
        if len(w) < 3:
            return None
        return it("¿Cuál es la configuración electrónica del %s (Z = %d) en su estado fundamental?" % (name, Z), right, R.sample(w, 3),
                  "Se llenan los orbitales por orden de energía (regla de Madelung, 4s antes que 3d) hasta colocar %d electrones: <b>%s</b>." % (Z, right))
    p, g = per_grp(Z)
    if k == "per":
        return it("¿En qué periodo del sistema periódico está el %s (Z = %d)?" % (name, Z), "%dº periodo" % p,
                  ["%dº periodo" % x for x in sorted({1, 2, 3, 4, 5} - {p})[:3]] if p != 1 else ["2º periodo", "3º periodo", "4º periodo"],
                  "Su configuración es %s: el nivel más alto ocupado es n = %d, así que está en el <b>%dº periodo</b>." % (cstr(conf(Z)), p, p))
    if k == "grp":
        ws = sorted({x for x in (g - 1, g + 1, g + 2, g - 2, 1, 2, 13, 17) if 1 <= x <= 18 and x != g})
        return it("¿A qué grupo del sistema periódico pertenece el %s (Z = %d)?" % (name, Z), "grupo %d" % g, ["grupo %d" % x for x in R.sample(ws, 3)],
                  "Su configuración termina en %s: pertenece al <b>grupo %d</b>." % (cstr(conf(Z)[-1:]), g))
    if k == "val":
        c = conf(Z)
        nmax = max(int(o[0]) for o, _ in c)
        v = sum(n for o, n in c if int(o[0]) == nmax)
        return nq("¿Cuántos electrones tiene el %s (Z = %d) en su capa de valencia (el nivel n más alto)?" % (name, Z), v,
                  [v + 1, v - 1 if v > 1 else v + 3, Z - v, v + 2, 8 - v if v < 8 else 2], "", "Configuración %s: en n = %d hay <b>%d electrones</b>." % (cstr(c), nmax, v))
    if k == "qn":
        good = [(1, 0, 0, "+½"), (2, 1, -1, "−½"), (2, 1, 1, "+½"), (3, 2, -2, "+½"), (3, 1, 0, "−½"), (4, 3, 3, "+½"), (3, 2, 1, "−½"), (4, 0, 0, "−½"), (4, 2, -1, "+½")]
        bad = [(1, 1, 0, "+½", "l debe ser menor que n"), (2, 2, 0, "−½", "l debe ser menor que n"), (2, 1, 2, "+½", "|mₗ| no puede superar a l"),
               (3, 1, -2, "+½", "|mₗ| no puede superar a l"), (3, 0, 1, "−½", "si l = 0, mₗ = 0"), (0, 0, 0, "+½", "n empieza en 1"),
               (3, 3, 0, "+½", "l debe ser menor que n"), (4, 2, 3, "−½", "|mₗ| no puede superar a l")]
        f = lambda t: "(%d, %d, %d, %s)" % t[:4]
        if R.random() < 0.5:
            a = R.choice(good)
            return it("¿Qué combinación de números cuánticos (n, l, mₗ, mₛ) es posible?", f(a), [f(b) for b in R.sample(bad, 3)],
                      "Se cumple n ≥ 1, 0 ≤ l ≤ n − 1 y −l ≤ mₗ ≤ l: <b>%s</b> es posible." % f(a))
        b = R.choice(bad)
        return it("¿Qué combinación de números cuánticos (n, l, mₗ, mₛ) es imposible?", f(b), [f(a) for a in R.sample(good, 3)], "%s es imposible: %s." % (f(b), b[4]))
    if k == "ion":
        Z, sym, name, q = R.choice([(11, "Na", "sodio", 1), (12, "Mg", "magnesio", 2), (13, "Al", "aluminio", 3), (8, "O", "oxígeno", -2), (9, "F", "flúor", -1),
                                    (17, "Cl", "cloro", -1), (16, "S", "azufre", -2), (19, "K", "potasio", 1), (20, "Ca", "calcio", 2), (7, "N", "nitrógeno", -3)])
        e = Z - q
        ion = "%s%s%s" % (sym, str(abs(q)) if abs(q) > 1 else "", "+" if q > 0 else "−")
        return nq("¿Cuántos electrones tiene el ion %s (Z = %d)?" % (ion, Z), e, [Z, Z + q, e + 1, e - 1], "", "Un ion %s tiene Z − carga = %d − (%s) = <b>%d electrones</b>." % (ion, Z, "%+d" % q, e))
    if k == "prop":
        prop, more = R.choice([("mayor radio atómico", "abajo-izquierda"), ("mayor energía de ionización", "arriba-derecha"),
                               ("mayor electronegatividad", "arriba-derecha"), ("mayor carácter metálico", "abajo-izquierda"), ("mayor afinidad electrónica", "arriba-derecha")])
        sets = [("Na", "Mg", "Al", "Cl"), ("Li", "Na", "K", "Rb"), ("F", "Cl", "Br", "I"), ("C", "N", "O", "F"), ("Be", "Mg", "Ca", "Sr"), ("Na", "Si", "S", "Cl")]
        grp = R.choice(sets)
        same_period = grp in [("Na", "Mg", "Al", "Cl"), ("C", "N", "O", "F"), ("Na", "Si", "S", "Cl")]
        if more == "abajo-izquierda":
            a = grp[0] if same_period else grp[-1]
        else:
            a = grp[-1] if same_period else grp[0]
        why = ("en un periodo, de izquierda a derecha aumenta la carga nuclear efectiva" if same_period else "en un grupo, hacia abajo aumenta el número de capas")
        return it("De estos elementos, ¿cuál tiene %s: %s?" % (prop, ", ".join(grp)), a, [x for x in grp if x != a],
                  "Tendencia: %s crece hacia %s del sistema periódico (%s). Respuesta: <b>%s</b>." % (prop.replace("mayor ", ""), "abajo y a la izquierda" if more == "abajo-izquierda" else "arriba y a la derecha", why, a))
    return tf(R, ["En un mismo periodo, el radio atómico disminuye de izquierda a derecha.", "Dos electrones de un átomo no pueden tener los cuatro números cuánticos iguales.",
                  "Según la regla de Hund, los electrones ocupan primero orbitales degenerados distintos con espines paralelos.",
                  "Los gases nobles tienen la capa de valencia completa.", "La energía de ionización aumenta hacia arriba en un grupo."],
              [("El orbital 3d se llena antes que el 4s.", "el 4s tiene menor energía y se llena antes."),
               ("El radio atómico aumenta de izquierda a derecha en un periodo.", "disminuye, porque aumenta la carga nuclear efectiva."),
               ("Un orbital puede contener tres electrones.", "como máximo dos, con espines opuestos."),
               ("El número cuántico l puede ser igual a n.", "l va de 0 a n − 1."),
               ("La electronegatividad aumenta hacia abajo en un grupo.", "disminuye hacia abajo.")],
              "la estructura atómica")


GEOM = [("CH₄", "tetraédrica", "sp³", "apolar"), ("NH₃", "piramidal trigonal", "sp³", "polar"), ("H₂O", "angular", "sp³", "polar"),
        ("CO₂", "lineal", "sp", "apolar"), ("BF₃", "trigonal plana", "sp²", "apolar"), ("BeCl₂", "lineal", "sp", "apolar"),
        ("CCl₄", "tetraédrica", "sp³", "apolar"), ("PCl₅", "bipirámide trigonal", "sp³d", "apolar"), ("SF₆", "octaédrica", "sp³d²", "apolar"),
        ("SO₂", "angular", "sp²", "polar"), ("H₂S", "angular", "sp³", "polar"), ("PH₃", "piramidal trigonal", "sp³", "polar"),
        ("CHCl₃", "tetraédrica", "sp³", "polar"), ("C₂H₄", "trigonal plana en cada carbono", "sp²", "apolar"), ("C₂H₂", "lineal", "sp", "apolar"),
        ("HCN", "lineal", "sp", "polar"), ("SO₃", "trigonal plana", "sp²", "apolar"), ("NF₃", "piramidal trigonal", "sp³", "polar")]
SUST = [("NaCl", "iónico"), ("KBr", "iónico"), ("MgO", "iónico"), ("CaF₂", "iónico"), ("Cu", "metálico"), ("Fe", "metálico"), ("Al", "metálico"),
        ("diamante", "covalente (red cristalina)"), ("SiO₂ (cuarzo)", "covalente (red cristalina)"), ("grafito", "covalente (red cristalina)"),
        ("H₂O", "covalente molecular"), ("CH₄", "covalente molecular"), ("Cl₂", "covalente molecular"), ("CO₂", "covalente molecular"), ("NH₃", "covalente molecular")]
FIM = [("HF", "enlaces de hidrógeno"), ("H₂O", "enlaces de hidrógeno"), ("NH₃", "enlaces de hidrógeno"), ("CH₃OH", "enlaces de hidrógeno"),
       ("HCl", "fuerzas dipolo-dipolo"), ("H₂S", "fuerzas dipolo-dipolo"), ("SO₂", "fuerzas dipolo-dipolo"),
       ("CH₄", "fuerzas de dispersión de London"), ("Cl₂", "fuerzas de dispersión de London"), ("CO₂", "fuerzas de dispersión de London"), ("I₂", "fuerzas de dispersión de London")]


@mk("q_enlace")
def q_enlace(R, lv):
    k = R.choice(["geo", "hib", "pol", "sust", "fim", "prop", "tf", "geo", "lewis"])
    if k in ("geo", "hib", "pol"):
        i = {"geo": 1, "hib": 2, "pol": 3}[k]
        rows = [(r[0], r[i]) for r in GEOM]
        what = {"geo": "geometría molecular", "hib": "hibridación del átomo central", "pol": "polaridad"}[k]
        mol, val = R.choice(rows)
        w = sorted({v for _, v in rows if v != val})
        if len(w) < 3:
            w = sorted({"polar", "apolar", "iónica", "metálica"} - {val})
        return it("Según la TRPECV, ¿qué %s tiene la molécula de %s?" % (what, mol), val, R.sample(w, 3),
                  "%s: geometría %s, hibridación %s, molécula %s." % ((mol,) + tuple(r for r in GEOM if r[0] == mol)[0][1:]))
    if k == "sust":
        return tab(R, SUST, "¿Qué tipo de enlace o sustancia es el %s?", "¿Qué sustancia es de este tipo: %s?", "%s: enlace %s.")
    if k == "fim":
        f, v = R.choice(FIM)
        if R.random() < 0.5:
            return it("¿Qué fuerzas intermoleculares predominan en el %s líquido?" % f, v, [x for x in ["enlaces de hidrógeno", "fuerzas dipolo-dipolo", "fuerzas de dispersión de London", "enlace iónico"] if x != v],
                      "%s: %s." % (f, v))
        return it("¿Qué sustancia tiene, sobre todo, %s entre sus moléculas?" % v, f, R.sample(sorted({a for a, b in FIM if b != v}), 3), "%s: %s." % (f, v))
    if k == "lewis":
        mol, pares = R.choice([("H₂O", 2), ("NH₃", 1), ("CH₄", 0), ("H₂S", 2), ("PH₃", 1), ("HF", 3), ("NF₃", 1), ("CCl₄", 0), ("SO₂", 1), ("BF₃", 0)])
        return nq("¿Cuántos pares de electrones no enlazantes tiene el átomo central en la molécula de %s?" % mol, pares, [pares + 1, pares + 2, pares + 3, pares - 1, 4], "",
                  "Según su estructura de Lewis, el átomo central del %s tiene <b>%d</b> par%s no enlazante%s." % (mol, pares, "" if pares == 1 else "es", "" if pares == 1 else "s"))
    if k == "prop":
        return tab(R, [("los compuestos iónicos", "conducen la electricidad fundidos o disueltos"), ("los metales", "conducen la electricidad en estado sólido"),
                       ("las redes covalentes", "son muy duras y tienen puntos de fusión muy altos"), ("las sustancias moleculares apolares", "tienen puntos de ebullición bajos"),
                       ("las sustancias con enlaces de hidrógeno", "tienen puntos de ebullición anormalmente altos"), ("los compuestos iónicos sólidos", "son frágiles y no conducen")],
                   "¿Qué propiedad tienen %s?", "¿Qué sustancias tienen esta propiedad: %s?", "%s: %s.")
    return tf(R, ["En la molécula de agua hay dos pares no enlazantes en el oxígeno.", "Una molécula con enlaces polares puede ser apolar por su geometría.",
                  "El punto de ebullición del agua es alto por los enlaces de hidrógeno.", "En un enlace iónico se transfieren electrones.",
                  "El carbono del metano tiene hibridación sp³."],
              [("El CO₂ es polar porque sus enlaces son polares.", "es lineal y los dipolos se anulan: es apolar."),
               ("El NaCl sólido conduce la electricidad.", "solo conduce fundido o disuelto."),
               ("Las fuerzas de London solo existen en moléculas polares.", "existen en todas las moléculas."),
               ("El amoniaco tiene geometría trigonal plana.", "es piramidal trigonal por su par no enlazante."),
               ("El diamante es un sólido molecular.", "es una red covalente.")],
              "el enlace químico")


DHF = [("CH₄(g)", -74.8), ("CO₂(g)", -393.5), ("H₂O(l)", -285.8), ("H₂O(g)", -241.8), ("C₂H₆(g)", -84.7), ("C₂H₄(g)", 52.3), ("C₃H₈(g)", -103.8),
       ("NH₃(g)", -46.1), ("C₂H₅OH(l)", -277.7), ("CO(g)", -110.5)]
COMB = [("CH₄", "CH₄ + 2 O₂ → CO₂ + 2 H₂O", -890.3, 16), ("C₂H₆", "2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O", -1559.7, 30), ("C₃H₈", "C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O", -2219.9, 44),
        ("C₂H₅OH", "C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O", -1366.8, 46), ("C₂H₄", "C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O", -1411, 28)]


@mk("q_termo")
def q_termo(R, lv):
    k = R.choice(["comb", "calor", "G", "T", "esp", "hess", "tf", "S"])
    if k == "comb":
        f, eq, dh, M = R.choice(COMB)
        return it("Con ΔH°f(CO₂) = −393,5 kJ/mol y ΔH°f(H₂O, l) = −285,8 kJ/mol, ¿qué signo tiene la entalpía de combustión del %s?" % f, "negativo: la reacción es exotérmica",
                  ["positivo: la reacción es endotérmica", "cero, porque los reactivos son elementos", "depende de la presión, no de la reacción"],
                  "Las combustiones liberan energía: ΔH°c del %s = %s kJ/mol." % (f, num(dh)))
    if k == "calor":
        f, eq, dh, M = R.choice(COMB)
        m = R.choice([8, 16, 32, 46, 50, 88, 100, 200, 500])
        Q = -dh * m / M
        return nq("La entalpía de combustión del %s (M = %d g/mol) es %s kJ/mol. ¿Cuánto calor se desprende al quemar %s g?" % (f, M, num(dh), num(m)), Q,
                  [-dh * M / m, -dh * m, -dh / m, Q * 2], "kJ", "n = %s / %d = %s mol; Q = n · |ΔH| = <b>%s kJ</b>." % (num(m), M, num(m / M), num(Q)))
    if k == "G":
        dH, dS, T = R.choice([-100, -50, 40, 80, 120, -200]), R.choice([-150, -100, 50, 100, 150, 200]), R.choice([298, 300, 400, 500, 1000])
        G = dH - T * dS / 1000
        return nq("Para una reacción ΔH = %s kJ y ΔS = %s J/K. ¿Cuánto vale ΔG a %s K?" % (num(dH), num(dS), num(T)), G,
                  [dH - T * dS, dH + T * dS / 1000, dH * T - dS, -G], "kJ", "ΔG = ΔH − T ΔS = %s − %s · %s / 1000 = <b>%s kJ</b> (ΔS en kJ/K)." % (num(dH), num(T), num(dS), num(G)), neg=True)
    if k == "T":
        dH, dS = R.choice([(40, 100), (80, 200), (120, 150), (60, 120), (178, 160), (90, 250)])
        T = dH * 1000 / dS
        return nq("Una reacción tiene ΔH = +%s kJ y ΔS = +%s J/K. ¿A partir de qué temperatura es espontánea?" % (num(dH), num(dS)), T,
                  [dH / dS, dS / dH * 1000, T - 273, dH * dS], "K", "Es espontánea si ΔG &lt; 0: T &gt; ΔH / ΔS = %s J / %s J/K = <b>%s K</b>." % (num(dH * 1000), num(dS), num(T)))
    if k == "esp":
        rows = [("ΔH &lt; 0 y ΔS &gt; 0", "espontánea a cualquier temperatura"), ("ΔH &gt; 0 y ΔS &lt; 0", "no espontánea a ninguna temperatura"),
                ("ΔH &lt; 0 y ΔS &lt; 0", "espontánea a temperaturas bajas"), ("ΔH &gt; 0 y ΔS &gt; 0", "espontánea a temperaturas altas")]
        a, b = R.choice(rows)
        return it("Si una reacción tiene %s, ¿cuándo es espontánea?" % a, b, [y for x, y in rows if y != b], "ΔG = ΔH − T ΔS: con %s es %s." % (a, b))
    if k == "hess":
        a, b = R.choice([(-393.5, -283), (-241.8, -285.8), (-110.5, -393.5), (-74.8, -890.3)])
        x = a - b
        return nq("Sabiendo que A → B tiene ΔH₁ = %s kJ y C → B tiene ΔH₂ = %s kJ, ¿cuánto vale ΔH para A → C?" % (num(a), num(b)), x,
                  [a + b, b - a, a * b / 100, -x - 10], "kJ", "Ley de Hess: A → B y B → C (la segunda invertida): ΔH = ΔH₁ − ΔH₂ = <b>%s kJ</b>." % num(x), neg=True)
    if k == "S":
        rows = [("la fusión del hielo", "aumenta"), ("la condensación del vapor de agua", "disminuye"), ("la disolución de sal en agua", "aumenta"),
                ("N₂(g) + 3 H₂(g) → 2 NH₃(g)", "disminuye"), ("CaCO₃(s) → CaO(s) + CO₂(g)", "aumenta"), ("la congelación del agua", "disminuye"),
                ("la evaporación del alcohol", "aumenta"), ("2 SO₂(g) + O₂(g) → 2 SO₃(g)", "disminuye")]
        f, v = R.choice(rows)
        return it("¿Qué ocurre con la entropía del sistema en %s?" % f, v, [x for x in ["aumenta", "disminuye", "no cambia", "se hace cero"] if x != v],
                  "La entropía %s cuando %s el desorden (más gas o más partículas libres): en %s %s." % (v, "aumenta" if v == "aumenta" else "disminuye", f, v))
    return tf(R, ["Una reacción exotérmica tiene ΔH negativa.", "La entalpía de formación de un elemento en su estado estándar es cero.",
                  "La ley de Hess permite sumar entalpías de reacciones.", "Si ΔG &lt; 0 la reacción es espontánea.", "La entropía mide el desorden del sistema."],
              [("Toda reacción exotérmica es espontánea.", "depende también de ΔS y de la temperatura."),
               ("La entalpía de formación del O₂(g) es −285,8 kJ/mol.", "la de un elemento en estado estándar es cero."),
               ("Un catalizador cambia la entalpía de reacción.", "solo cambia la energía de activación."),
               ("Si ΔG &gt; 0 la reacción es espontánea.", "es espontánea si ΔG &lt; 0.")],
              "la termoquímica")


@mk("q_cin")
def q_cin(R, lv):
    k = R.choice(["orden", "v", "k", "unid", "tab", "tf", "orden2"])
    if k == "orden":
        n, f = R.choice([(1, 2), (2, 2), (1, 3), (2, 3), (0, 2), (2, 4), (1, 4)])
        x = f ** n
        return nq("Una reacción es de orden %d respecto al reactivo A. Si [A] se multiplica por %d, ¿por cuánto se multiplica la velocidad?" % (n, f), x,
                  [f * n, f ** (n + 1), f + n, n + 1, f + 1, 2 * x if x else 3], "", "v = k [A]<sup>%d</sup>: %d<sup>%d</sup> = <b>%d</b>." % (n, f, n, x))
    if k == "orden2":
        f, r = R.choice([(2, 4), (2, 2), (3, 9), (3, 3), (2, 8), (2, 1)])
        n = round(math.log(r, f)) if r != 1 else 0
        return nq("Al duplicar o triplicar [A] (×%d) la velocidad inicial se multiplica por %d. ¿Cuál es el orden respecto a A?" % (f, r), n,
                  [n + 1, n + 2, n + 3, r], "", "%d<sup>n</sup> = %d → n = <b>%d</b>." % (f, r, n))
    if k == "v":
        kk, a, b, m, n = R.choice([0.01, 0.02, 0.05, 0.1, 0.5]), R.choice([0.1, 0.2, 0.5]), R.choice([0.1, 0.2, 0.3]), R.choice([1, 2]), R.choice([1, 2])
        v = kk * a ** m * b ** n
        return nq("La ecuación de velocidad es v = k [A]<sup>%d</sup> [B]<sup>%d</sup> con k = %s (unidades SI). ¿Cuánto vale v si [A] = %s M y [B] = %s M?" % (m, n, num(kk), num(a), num(b)), v,
                  [kk * a * b, kk * (a + b), v * 2, kk * a ** n * b ** m if m != n else kk * a * b * 10], "M/s", "v = %s · %s<sup>%d</sup> · %s<sup>%d</sup> = <b>%s M/s</b>." % (num(kk), num(a), m, num(b), n, num(v)))
    if k == "unid":
        n, u = R.choice([(0, "M·s⁻¹"), (1, "s⁻¹"), (2, "M⁻¹·s⁻¹"), (3, "M⁻²·s⁻¹")])
        w = [x for o, x in [(0, "M·s⁻¹"), (1, "s⁻¹"), (2, "M⁻¹·s⁻¹"), (3, "M⁻²·s⁻¹")] if o != n]
        return it("¿En qué unidades se expresa la constante de velocidad de una reacción de orden total %d?" % n, u, w,
                  "v se mide en M/s y v = k [ ]<sup>%d</sup>, así que k se mide en <b>%s</b>." % (n, u))
    if k == "tab":
        return tab(R, [("un catalizador", "disminuye la energía de activación"), ("un aumento de temperatura", "aumenta la fracción de choques eficaces"),
                       ("un aumento de la concentración", "aumenta el número de choques"), ("la división del sólido en trozos pequeños", "aumenta la superficie de contacto"),
                       ("un inhibidor", "disminuye la velocidad de reacción"), ("la energía de activación", "energía mínima para que un choque sea eficaz"),
                       ("el complejo activado", "especie inestable de máxima energía")],
                   "¿Qué efecto tiene %s?", "¿A qué corresponde esto: %s?", "%s: %s.")
    if k == "k":
        Ea = R.choice([50, 60, 80, 100])
        return it("Según la ecuación de Arrhenius k = A e<sup>−Ea/RT</sup>, si una reacción tiene Ea = %d kJ/mol y se eleva la temperatura, la constante k…" % Ea, "aumenta",
                  ["disminuye", "no cambia", "se hace cero"], "Al aumentar T, −Ea/RT se acerca a 0 y la exponencial crece: k <b>aumenta</b>.")
    return tf(R, ["Un catalizador acelera la reacción sin consumirse.", "La velocidad de reacción suele aumentar con la temperatura.",
                  "Los órdenes de reacción se determinan experimentalmente.", "Un catalizador no desplaza el equilibrio."],
              [("Un catalizador aumenta la energía de activación.", "la disminuye."),
               ("Los órdenes de reacción coinciden siempre con los coeficientes estequiométricos.", "se determinan experimentalmente."),
               ("Un catalizador aumenta el rendimiento de la reacción.", "solo acelera; no cambia el equilibrio."),
               ("Todos los choques entre moléculas producen reacción.", "solo los eficaces, con energía y orientación adecuadas.")],
              "la cinética química")


@mk("q_eq")
def q_eq(R, lv):
    k = R.choice(["Kc", "Kc2", "Kp", "Q", "lch", "lch", "alfa", "tf"])
    if k == "Kc":
        a, b, c = R.choice([0.1, 0.2, 0.4, 0.5]), R.choice([0.1, 0.2, 0.3, 0.5]), R.choice([0.2, 0.4, 0.6, 0.8, 1])
        K = c * c / (a * b)
        return nq("Para H₂(g) + I₂(g) ⇌ 2 HI(g), en el equilibrio [H₂] = %s M, [I₂] = %s M y [HI] = %s M. ¿Cuánto vale Kc?" % (num(a), num(b), num(c)), K,
                  [c / (a * b), a * b / c ** 2, 2 * c / (a * b), c * c / (a + b)], "", "Kc = [HI]² / ([H₂][I₂]) = %s² / (%s · %s) = <b>%s</b>." % (num(c), num(a), num(b), num(K)))
    if k == "Kc2":
        a, b, c = R.choice([0.1, 0.2, 0.5]), R.choice([0.1, 0.3, 0.5]), R.choice([0.05, 0.1, 0.2, 0.4])
        K = c * c / (a * b ** 3)
        return nq("Para N₂(g) + 3 H₂(g) ⇌ 2 NH₃(g), en el equilibrio [N₂] = %s M, [H₂] = %s M y [NH₃] = %s M. ¿Cuánto vale Kc?" % (num(a), num(b), num(c)), K,
                  [c * c / (a * b), c / (a * b ** 3), a * b ** 3 / c ** 2, c * c / (a * 3 * b)], "", "Kc = [NH₃]² / ([N₂][H₂]³) = <b>%s</b>." % num(K))
    if k == "Kp":
        Kc, T, dn = R.choice([0.5, 1, 2, 4, 10]), R.choice([300, 400, 500, 700, 1000]), R.choice([-2, -1, 1, 2])
        Kp = Kc * (0.082 * T) ** dn
        return nq("Una reacción tiene Kc = %s a %s K y Δn(gas) = %+d. ¿Cuánto vale Kp? (R = 0,082 atm·L/(mol·K))" % (num(Kc), num(T), dn), Kp,
                  [Kc * (0.082 * T) ** -dn, Kc * 0.082 * T, Kc, Kc * (8.31 * T) ** dn], "", "Kp = Kc (RT)<sup>Δn</sup> = %s · (0,082 · %s)<sup>%d</sup> = <b>%s</b>." % (num(Kc), num(T), dn, num(Kp)))
    if k == "Q":
        K, Q = R.choice([(4, 2), (4, 10), (50, 20), (50, 80), (0.5, 0.1), (0.5, 2)])
        a = "hacia la derecha (productos)" if Q < K else "hacia la izquierda (reactivos)"
        return it("Una reacción tiene Kc = %s. En un momento dado el cociente de reacción vale Qc = %s. ¿Hacia dónde evoluciona?" % (num(K), num(Q)), a,
                  [x for x in ["hacia la derecha (productos)", "hacia la izquierda (reactivos)", "no evoluciona: ya está en equilibrio", "depende del catalizador"] if x != a],
                  "Qc %s Kc: el sistema evoluciona <b>%s</b>." % ("&lt;" if Q < K else "&gt;", a))
    if k == "lch":
        rows = [("aumentar la presión en N₂ + 3 H₂ ⇌ 2 NH₃", "se desplaza hacia los productos"), ("disminuir la presión en N₂ + 3 H₂ ⇌ 2 NH₃", "se desplaza hacia los reactivos"),
                ("aumentar la temperatura en una reacción exotérmica", "se desplaza hacia los reactivos"), ("aumentar la temperatura en una reacción endotérmica", "se desplaza hacia los productos"),
                ("añadir un catalizador", "no se desplaza"), ("añadir más reactivo", "se desplaza hacia los productos"), ("retirar producto", "se desplaza hacia los productos"),
                ("aumentar la presión en H₂ + I₂ ⇌ 2 HI", "no se desplaza")]
        a, b = R.choice(rows)
        return it("Según el principio de Le Châtelier, ¿qué ocurre con el equilibrio al %s?" % a, b, [x for x in ["se desplaza hacia los productos", "se desplaza hacia los reactivos", "no se desplaza", "desaparece el equilibrio"] if x != b][:3],
                  "Al %s el equilibrio <b>%s</b>." % (a, b))
    if k == "alfa":
        c, alfa = R.choice([0.5, 1, 2]), R.choice([0.1, 0.2, 0.25, 0.4, 0.5])
        K = c * alfa * alfa / (1 - alfa)
        return nq("Un compuesto AB se disocia según AB ⇌ A + B. Con concentración inicial %s M el grado de disociación es %s. ¿Cuánto vale Kc?" % (num(c), num(alfa)), K,
                  [c * alfa * alfa, c * alfa / (1 - alfa), alfa * alfa / (1 - alfa), c * alfa], "", "Kc = c α² / (1 − α) = %s · %s² / (1 − %s) = <b>%s</b>." % (num(c), num(alfa), num(alfa), num(K)))
    return tf(R, ["En el equilibrio las velocidades directa e inversa son iguales.", "Kc solo depende de la temperatura.",
                  "Los sólidos y líquidos puros no aparecen en la expresión de Kc.", "Si Kc es muy grande, en el equilibrio predominan los productos."],
              [("En el equilibrio la reacción se detiene.", "es dinámico: siguen las dos reacciones a la misma velocidad."),
               ("Un catalizador aumenta el valor de Kc.", "Kc solo cambia con la temperatura."),
               ("En el equilibrio las concentraciones de reactivos y productos son iguales.", "son constantes, no iguales."),
               ("Al aumentar la presión, todo equilibrio gaseoso se desplaza a la derecha.", "se desplaza hacia donde hay menos moles de gas.")],
              "el equilibrio químico")


@mk("q_sol")
def q_sol(R, lv):
    k = R.choice(["Ks1", "s1", "Ks2", "prec", "ion"])
    if k == "Ks1":
        s = R.choice([1e-5, 2e-5, 1e-4, 1.3e-5, 5e-6, 1e-3])
        f = R.choice(["AgCl", "BaSO₄", "CaCO₃", "AgBr"])
        return nq("La solubilidad del %s en agua es %s mol/L. ¿Cuánto vale su producto de solubilidad?" % (f, num(s)), s * s, [s, 2 * s, 4 * s ** 3, s * s * 2], "",
                  "%s ⇌ catión + anión: Ks = s · s = s² = <b>%s</b>." % (f, num(s * s)))
    if k == "s1":
        Ks = R.choice([1e-10, 1.6e-10, 4e-10, 1e-8, 2.5e-9, 9e-12, 1e-12])
        s = math.sqrt(Ks)
        return nq("Un compuesto AB poco soluble tiene Ks = %s. ¿Cuál es su solubilidad en mol/L?" % num(Ks), s, [Ks, Ks / 2, (Ks / 4) ** (1 / 3), s * 2], "mol/L",
                  "Ks = s² → s = √Ks = <b>%s mol/L</b>." % num(s))
    if k == "Ks2":
        s = R.choice([1e-4, 2e-4, 1e-3, 5e-4, 2e-3])
        f = R.choice(["CaF₂", "PbI₂", "Mg(OH)₂", "PbCl₂"])
        return nq("La solubilidad del %s es %s mol/L. ¿Cuánto vale su producto de solubilidad?" % (f, num(s)), 4 * s ** 3, [s * s, 2 * s ** 3, s ** 3, 4 * s * s], "",
                  "%s ⇌ M²⁺ + 2 X⁻: Ks = s (2s)² = 4s³ = <b>%s</b>." % (f, num(4 * s ** 3)))
    if k == "prec":
        Ks, a, b = R.choice([(1.8e-10, 1e-4, 1e-4), (1.8e-10, 1e-6, 1e-5), (1.1e-10, 1e-3, 1e-6), (1.1e-10, 1e-6, 1e-6), (5e-13, 1e-5, 1e-6), (5e-13, 1e-7, 1e-7)])
        Q = a * b
        ans = "sí, porque Q &gt; Ks" if Q > Ks else "no, porque Q &lt; Ks"
        return it("Se mezclan iones de forma que [M⁺] = %s M y [X⁻] = %s M. Si Ks(MX) = %s, ¿precipita MX?" % (num(a), num(b), num(Ks)), ans,
                  [x for x in ["sí, porque Q &gt; Ks", "no, porque Q &lt; Ks", "sí, porque Q &lt; Ks", "no, porque Q &gt; Ks"] if x != ans],
                  "Q = %s · %s = %s, que es %s que Ks: %s." % (num(a), num(b), num(Q), "mayor" if Q > Ks else "menor", ans))
    return tab(R, [("añadir un ion común", "disminuye la solubilidad"), ("añadir un ácido a un hidróxido poco soluble", "aumenta la solubilidad"),
                   ("Q mayor que Ks", "se forma precipitado"), ("Q menor que Ks", "la disolución no está saturada"), ("Q igual a Ks", "la disolución está saturada")],
               "¿Qué ocurre con %s?", "¿En qué caso ocurre esto: %s?", "%s: %s.")


@mk("q_ph")
def q_ph(R, lv):
    k = R.choice(["fuerte", "base", "H", "pOH", "debil", "debil", "neutr", "dil", "sal", "par", "tf"])
    if k == "fuerte":
        e = R.choice([1, 2, 3, 4, 5])
        m = R.choice([1, 2, 5])
        c = m * 10 ** -e
        pH = -math.log10(c)
        return nq("¿Qué pH tiene una disolución de HCl %s M?" % num(c), pH, [14 - pH, e, -math.log10(c / 2), pH + 1], "", "HCl es un ácido fuerte: [H₃O⁺] = %s M y pH = −log %s = <b>%s</b>." % (num(c), num(c), num(pH)), d=3)
    if k == "base":
        e = R.choice([1, 2, 3, 4])
        m = R.choice([1, 2, 5])
        c = m * 10 ** -e
        pH = 14 + math.log10(c)
        return nq("¿Qué pH tiene una disolución de NaOH %s M a 25 °C?" % num(c), pH, [-math.log10(c), 14 - pH + 0.5, pH - 1, 7 + math.log10(c)], "",
                  "[OH⁻] = %s M, pOH = %s y pH = 14 − pOH = <b>%s</b>." % (num(c), num(-math.log10(c)), num(pH)))
    if k == "H":
        pH = R.choice([1, 2, 2.5, 3, 4, 5, 8, 9, 10, 11, 12])
        H3 = 10 ** -pH
        return nq("Una disolución tiene pH = %s. ¿Cuál es su concentración de H₃O⁺?" % num(pH), H3, [10 ** -(14 - pH), pH, 10 ** pH, H3 * 10], "M", "[H₃O⁺] = 10<sup>−pH</sup> = <b>%s M</b>." % num(H3))
    if k == "pOH":
        pH = R.choice([1, 2.5, 3, 4.2, 5, 8.5, 9, 10.3, 11, 12, 13])
        return nq("A 25 °C, una disolución tiene pH = %s. ¿Cuánto vale su pOH?" % num(pH), 14 - pH, [pH, 7 - pH if pH < 7 else pH - 7, 14 + pH, pH / 2], "", "pH + pOH = 14 → pOH = <b>%s</b>." % num(14 - pH))
    if k == "debil":
        c, Ka, name = R.choice([0.1, 0.01, 0.2, 0.5, 1]), *R.choice([(1.8e-5, "acético"), (6.3e-5, "benzoico"), (1.8e-4, "fórmico"), (4.9e-10, "cianhídrico")])
        x = math.sqrt(Ka * c)
        pH = -math.log10(x)
        return nq("¿Qué pH tiene una disolución de ácido %s %s M? (Ka = %s; supón la disociación pequeña)" % (name, num(c), num(Ka)), pH,
                  [-math.log10(c), -math.log10(Ka * c), -math.log10(Ka), 14 - pH], "",
                  "[H₃O⁺] ≈ √(Ka c) = √(%s · %s) = %s M; pH = <b>%s</b>." % (num(Ka), num(c), num(x), num(pH)))
    if k == "neutr":
        Va, ca, cb = R.choice([10, 20, 25, 50]), R.choice([0.1, 0.2, 0.5]), R.choice([0.1, 0.2, 0.25, 0.5])
        Vb = Va * ca / cb
        return nq("¿Qué volumen de NaOH %s M hace falta para neutralizar %s mL de HCl %s M?" % (num(cb), num(Va), num(ca)), Vb,
                  [Va * cb / ca, Va, Va * ca * cb, Vb * 2], "mL", "n(HCl) = n(NaOH): V<sub>b</sub> = V<sub>a</sub> c<sub>a</sub> / c<sub>b</sub> = <b>%s mL</b>." % num(Vb))
    if k == "dil":
        pH, f = R.choice([1, 2, 3, 4]), R.choice([10, 100, 1000])
        n = int(math.log10(f))
        return nq("Una disolución de un ácido fuerte tiene pH = %d. Se diluye %s veces con agua. ¿Qué pH tiene ahora?" % (pH, num(f)), pH + n,
                  [pH * f if pH * f < 14 else pH + 2 * n, pH - n if pH > n else pH + n + 1, pH + 2 * n, pH], "",
                  "[H₃O⁺] se divide entre %s, así que el pH sube %d unidades: <b>%d</b>." % (num(f), n, pH + n))
    if k == "sal":
        rows = [("NaCl", "neutro"), ("KNO₃", "neutro"), ("CH₃COONa", "básico"), ("Na₂CO₃", "básico"), ("NaCN", "básico"),
                ("NH₄Cl", "ácido"), ("NH₄NO₃", "ácido"), ("KCl", "neutro"), ("NaF", "básico"), ("NH₄Br", "ácido"), ("KCN", "básico")]
        why = {"neutro": "viene de un ácido fuerte y una base fuerte: no hay hidrólisis", "básico": "el anión procede de un ácido débil y se hidroliza dando OH⁻",
               "ácido": "el NH₄⁺ procede de una base débil y se hidroliza dando H₃O⁺"}
        f, v = R.choice(rows)
        return it("¿Qué carácter tiene una disolución acuosa de %s?" % f, v, [x for x in ["ácido", "básico", "neutro", "depende de la concentración"] if x != v],
                  "%s: %s, así que la disolución es <b>%s</b>." % (f, why[v], v))
    if k == "par":
        return tab(R, [("HCl", "Cl⁻"), ("H₂O (como ácido)", "OH⁻"), ("NH₄⁺", "NH₃"), ("CH₃COOH", "CH₃COO⁻"), ("H₂CO₃", "HCO₃⁻"), ("HCO₃⁻", "CO₃²⁻"),
                       ("H₃O⁺", "H₂O"), ("HNO₃", "NO₃⁻"), ("HF", "F⁻"), ("H₂SO₄", "HSO₄⁻")],
                   "Según Brønsted-Lowry, ¿cuál es la base conjugada de %s?", "¿De qué ácido es base conjugada el %s?", "Par ácido-base conjugado: %s / %s.")
    return tf(R, ["Según Brønsted-Lowry, un ácido cede protones.", "A 25 °C el agua pura tiene pH 7.", "Un ácido fuerte está totalmente disociado en agua.",
                  "Cuanto mayor es Ka, más fuerte es el ácido.", "Una disolución reguladora amortigua los cambios de pH."],
              [("Una disolución de pH 3 es menos ácida que una de pH 5.", "pH más bajo = más ácida."),
               ("El NH₄Cl da disoluciones básicas.", "el NH₄⁺ es un ácido débil: la disolución es ácida."),
               ("Diluir un ácido fuerte diez veces baja el pH una unidad.", "lo sube una unidad."),
               ("Un ácido débil tiene una Ka muy grande.", "tiene Ka pequeña: se disocia poco.")],
              "los ácidos y las bases")


EO = [("Li⁺/Li", -3.05), ("K⁺/K", -2.93), ("Mg²⁺/Mg", -2.37), ("Al³⁺/Al", -1.66), ("Zn²⁺/Zn", -0.76), ("Fe²⁺/Fe", -0.44), ("Ni²⁺/Ni", -0.25),
      ("Pb²⁺/Pb", -0.13), ("Cu²⁺/Cu", 0.34), ("Ag⁺/Ag", 0.80), ("Au³⁺/Au", 1.50)]
NOX = [("Mn en KMnO₄", 7), ("Cr en K₂Cr₂O₇", 6), ("S en H₂SO₄", 6), ("N en HNO₃", 5), ("S en SO₂", 4), ("C en CO₂", 4), ("N en NH₃", -3), ("Cl en HClO", 1),
       ("Cl en HClO₄", 7), ("Fe en Fe₂O₃", 3), ("O en H₂O₂", -1), ("C en CH₄", -4), ("N en NO₂", 4), ("P en H₃PO₄", 5), ("Mn en MnO₂", 4), ("S en H₂S", -2)]


@mk("q_redox")
def q_redox(R, lv):
    k = R.choice(["nox", "nox", "fem", "anodo", "fara", "q", "espont", "tab", "tf"])
    if k == "nox":
        a, n = R.choice(NOX)
        ws = sorted({x for x in (n + 1, n - 1, n + 2, -n, n - 2, 2) if x != n})
        f = lambda v: "%+d" % v if v else "0"
        return it("¿Qué número de oxidación tiene el %s?" % a, f(n), [f(x) for x in R.sample(ws, 3)],
                  "La suma de los números de oxidación es la carga total (O −2 salvo en peróxidos, H +1, metales alcalinos +1): el %s tiene <b>%s</b>." % (a, f(n)))
    (a, ea), (b, eb) = sorted(R.sample(EO, 2), key=lambda t: t[1])
    if k == "fem":
        E = eb - ea
        return nq("Se construye una pila con los electrodos %s (E° = %s V) y %s (E° = %s V). ¿Cuál es su fuerza electromotriz estándar?" % (a, num(ea, 3), b, num(eb, 3)), E,
                  [ea + eb, abs(ea) + abs(eb) if ea * eb < 0 else ea + eb + 1, ea - eb, E * 2], "V",
                  "E° = E°<sub>cátodo</sub> − E°<sub>ánodo</sub> = %s − (%s) = <b>%s V</b>." % (num(eb), num(ea), num(E)), neg=True)
    if k == "anodo":
        ma, mb = a.split("/")[1], b.split("/")[1]
        return it("En una pila formada por %s (E° = %s V) y %s (E° = %s V), ¿qué ocurre?" % (a, num(ea), b, num(eb)), "el %s se oxida en el ánodo" % ma,
                  ["el %s se oxida en el ánodo" % mb, "el %s se reduce en el cátodo" % ma, "los dos metales se reducen"],
                  "El electrodo de menor potencial de reducción (%s) actúa como ánodo y se oxida; el de %s es el cátodo." % (a, b))
    if k == "espont":
        ion, metal = b.split("/")[0], a.split("/")[1]
        return it("¿Es espontánea la reacción entre %s metálico y una disolución con iones %s?" % (metal, ion), "sí, porque E° de la reacción es positivo",
                  ["no, porque E° de la reacción es negativo", "solo si se añade un catalizador", "no, porque los metales no reaccionan con iones"],
                  "E° = %s − (%s) = %s V &gt; 0: el %s se oxida y el %s se reduce." % (num(eb), num(ea), num(eb - ea), metal, ion))
    if k == "fara":
        metal, M, n = R.choice([("cobre", 63.5, 2), ("plata", 107.9, 1), ("cinc", 65.4, 2), ("níquel", 58.7, 2), ("aluminio", 27, 3)])
        I, t = R.choice([1, 2, 2.5, 5, 10]), R.choice([600, 1200, 1800, 3600, 7200])
        m = I * t * M / (n * 96500)
        return nq("Se hace pasar una corriente de %s A durante %s s por una disolución de iones de %s (M = %s g/mol, carga %d+). ¿Qué masa de %s se deposita? (F = 96 500 C/mol)" % (num(I), num(t), metal, num(M), n, metal), m,
                  [I * t * M / 96500, I * t * M * n / 96500, I * t / (n * 96500), m * 2], "g",
                  "m = I t M / (n F) = %s · %s · %s / (%d · 96 500) = <b>%s g</b>." % (num(I), num(t), num(M), n, num(m)))
    if k == "q":
        n, mol = R.choice([1, 2, 3]), R.choice([0.1, 0.2, 0.5, 1])
        Q = n * mol * 96500
        return nq("¿Qué carga hace falta para depositar %s mol de un metal cuyo ion tiene carga %d+? (F = 96 500 C/mol)" % (num(mol), n), Q, [mol * 96500 if n > 1 else Q * 2, Q / n ** 2 if n > 1 else Q * 3, mol / 96500, n * 96500], "C",
                  "Q = n(e⁻) F = %d · %s · 96 500 = <b>%s C</b>." % (n, num(mol), num(Q)))
    if k == "tab":
        return tab(R, [("el ánodo", "electrodo donde ocurre la oxidación"), ("el cátodo", "electrodo donde ocurre la reducción"),
                       ("el oxidante", "especie que se reduce"), ("el reductor", "especie que se oxida"), ("el puente salino", "cierra el circuito y mantiene la neutralidad"),
                       ("la electrólisis", "reacción redox no espontánea producida por la corriente"), ("la oxidación", "pérdida de electrones"), ("la reducción", "ganancia de electrones")],
                   "¿Qué es %s?", "¿Qué es esto: %s?", "%s: %s.")
    return tf(R, ["En una pila los electrones van del ánodo al cátodo por el circuito externo.", "Un oxidante se reduce.",
                  "En la electrólisis se usa energía eléctrica para producir una reacción no espontánea.", "La oxidación es una pérdida de electrones."],
              [("En una pila el cátodo es el electrodo donde ocurre la oxidación.", "en el cátodo ocurre la reducción."),
               ("Un reductor gana electrones.", "un reductor pierde electrones: se oxida."),
               ("La fuerza electromotriz de una pila espontánea es negativa.", "es positiva."),
               ("La masa depositada en una electrólisis no depende de la carga.", "es proporcional a la carga (leyes de Faraday).")],
              "las reacciones redox")


ORG = [("CH₃–CH₂OH", "etanol", "alcohol"), ("CH₃–CHO", "etanal", "aldehído"), ("CH₃–CO–CH₃", "propanona", "cetona"), ("CH₃–COOH", "ácido etanoico", "ácido carboxílico"),
       ("CH₃–COO–CH₃", "etanoato de metilo", "éster"), ("CH₃–NH₂", "metilamina", "amina"), ("CH₃–CONH₂", "etanamida", "amida"), ("CH₃–O–CH₃", "dimetil éter", "éter"),
       ("CH₂=CH₂", "eteno", "alqueno"), ("CH≡CH", "etino", "alquino"), ("CH₃–CH₂–CH₃", "propano", "alcano"), ("C₆H₅–OH", "fenol", "fenol"),
       ("CH₃–CH₂–Cl", "cloroetano", "derivado halogenado"), ("CH₃–CH₂–CH₂OH", "propan-1-ol", "alcohol"), ("HCOOH", "ácido metanoico", "ácido carboxílico"),
       ("CH₃–CH₂–COOH", "ácido propanoico", "ácido carboxílico"), ("CH₃–CH=CH₂", "propeno", "alqueno"), ("C₆H₆", "benceno", "hidrocarburo aromático"),
       ("CH₃–CH₂–CHO", "propanal", "aldehído"), ("CH₃–CO–CH₂–CH₃", "butanona", "cetona")]
REAC = [("CH₂=CH₂ + H₂ → CH₃–CH₃", "adición"), ("CH₂=CH₂ + HCl → CH₃–CH₂Cl", "adición"), ("CH₃–CH₃ + Cl₂ → CH₃–CH₂Cl + HCl (con luz)", "sustitución"),
        ("CH₃–CH₂OH → CH₂=CH₂ + H₂O (H₂SO₄, calor)", "eliminación"), ("CH₃–COOH + CH₃OH → CH₃–COO–CH₃ + H₂O", "condensación (esterificación)"),
        ("n CH₂=CH₂ → (–CH₂–CH₂–)ₙ", "polimerización por adición"), ("C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O", "sustitución"),
        ("CH₃–CH₂Br + NaOH → CH₃–CH₂OH + NaBr", "sustitución"), ("CH₃–CHBr–CH₃ + KOH (etanol) → CH₂=CH–CH₃ + KBr + H₂O", "eliminación"),
        ("CH₄ + 2 O₂ → CO₂ + 2 H₂O", "combustión"), ("CH₃–CH₂OH + O₂ → CH₃–COOH + H₂O", "oxidación")]
ISO = [("butano y metilpropano", "isomería de cadena"), ("propan-1-ol y propan-2-ol", "isomería de posición"), ("etanol y dimetil éter", "isomería de función"),
       ("propanal y propanona", "isomería de función"), ("cis-but-2-eno y trans-but-2-eno", "isomería geométrica (cis-trans)"),
       ("los dos enantiómeros del ácido láctico", "isomería óptica"), ("but-1-eno y but-2-eno", "isomería de posición"), ("pentano y 2,2-dimetilpropano", "isomería de cadena")]


@mk("q_org")
def q_org(R, lv):
    k = R.choice(["nombre", "grupo", "reac", "iso", "c", "tf"])
    if k == "nombre":
        return tab(R, [(a, b) for a, b, _ in ORG], "¿Cómo se nombra el compuesto %s?", "¿Cuál es la fórmula del %s?", "%s: %s.")
    if k == "grupo":
        f, n, g = R.choice(ORG)
        w = sorted({x for _, _, x in ORG if x != g})
        return it("¿A qué familia de compuestos pertenece el %s (%s)?" % (n, f), g, R.sample(w, 3), "El %s es un compuesto de la familia: <b>%s</b>." % (n, g))
    if k == "reac":
        return tab(R, REAC, "¿Qué tipo de reacción es %s?", "¿Qué reacción es de este tipo: %s?", "%s: reacción de %s.")
    if k == "iso":
        a, b = R.choice(ISO)
        w = sorted({x for _, x in ISO if x != b})
        return it("¿Qué tipo de isomería presentan %s?" % a, b, R.sample(w, 3), "%s: %s." % (cap(a), b))
    if k == "c":
        name, n = R.choice([("propano", 3), ("butano", 4), ("pentano", 5), ("hexano", 6), ("heptano", 7), ("octano", 8), ("eteno", 2), ("propino", 3), ("but-1-eno", 4)])
        h = 2 * n + 2 if name.endswith("ano") else 2 * n if name.endswith("eno") else 2 * n - 2
        return nq("¿Cuántos átomos de hidrógeno tiene una molécula de %s?" % name, h, [h + 2, h - 2, h + 4, n, 3 * n if 3 * n != h else n + 1], "",
                  "Fórmula general: alcanos CₙH₂ₙ₊₂, alquenos CₙH₂ₙ, alquinos CₙH₂ₙ₋₂. El %s tiene <b>%d</b> H." % (name, h))
    return tf(R, ["El carbono forma cuatro enlaces covalentes.", "Los alcanos son hidrocarburos saturados.",
                  "El grupo funcional de los ácidos carboxílicos es –COOH.", "Un carbono asimétrico tiene cuatro sustituyentes distintos.",
                  "El polietileno se obtiene por polimerización del eteno."],
              [("Los alquenos tienen solo enlaces sencillos.", "tienen al menos un enlace doble C=C."),
               ("El etanol y el dimetil éter son el mismo compuesto.", "son isómeros de función."),
               ("Las reacciones de adición son típicas de los alcanos.", "son típicas de los compuestos con enlaces múltiples."),
               ("Un aldehído tiene el grupo carbonilo en el interior de la cadena.", "lo tiene en un extremo; en el interior es una cetona.")],
              "la química del carbono")


# ============================================================ biología
@mk("b_biom")
def b_biom(R, lv):
    k = R.choice(["enl", "func", "grupo", "char", "char", "tf", "ez"])
    if k == "enl":
        return tab(R, [("los monosacáridos de un polisacárido", "enlace O-glucosídico"), ("los aminoácidos de una proteína", "enlace peptídico"),
                       ("los ácidos grasos y la glicerina", "enlace éster"), ("los nucleótidos de un ácido nucleico", "enlace fosfodiéster"),
                       ("las bases de las dos cadenas del ADN", "puentes de hidrógeno"), ("la base y la pentosa de un nucleósido", "enlace N-glucosídico")],
                   "¿Qué enlace une %s?", "¿Qué une el %s?", "%s: %s.")
    if k == "func":
        return tab(R, [("el almidón", "reserva energética en vegetales"), ("el glucógeno", "reserva energética en animales"), ("la celulosa", "estructural en la pared vegetal"),
                       ("la quitina", "estructural en el exoesqueleto de artrópodos"), ("los triglicéridos", "reserva energética a largo plazo"),
                       ("los fosfolípidos", "forman las membranas celulares"), ("la hemoglobina", "transporte de oxígeno"), ("los anticuerpos", "defensa del organismo"),
                       ("el colágeno", "estructural en tejidos conjuntivos"), ("las enzimas", "catalizan reacciones químicas"), ("el ATP", "moneda energética de la célula"),
                       ("el colesterol", "da estabilidad a las membranas animales")],
                   "¿Qué función tiene %s?", "¿Qué biomolécula tiene esta función: %s?", "%s: %s.")
    if k == "grupo":
        return tab(R, [("la glucosa", "monosacárido"), ("la fructosa", "monosacárido"), ("la ribosa", "monosacárido"), ("la sacarosa", "disacárido"),
                       ("la lactosa", "disacárido"), ("la maltosa", "disacárido"), ("el almidón", "polisacárido"), ("la celulosa", "polisacárido"),
                       ("la insulina", "proteína"), ("la queratina", "proteína"), ("el colesterol", "esteroide"), ("la testosterona", "esteroide"),
                       ("la lecitina", "fosfolípido"), ("el ARN de transferencia", "ácido nucleico")],
                   "¿A qué grupo de biomoléculas pertenece %s?", "¿Qué biomolécula es de este tipo: %s?", "%s: %s.")
    if k == "char":
        a = R.choice([10, 15, 18, 20, 22, 25, 28, 30, 32, 35, 40])
        b = R.choice(["A", "T", "G", "C"])
        pair = {"A": "T", "T": "A", "G": "C", "C": "G"}
        other = "G" if b in "AT" else "A"
        val = 50 - a
        return nq("En una molécula de ADN bicatenario el %s%% de las bases son %s. ¿Qué porcentaje son %s?" % (num(a), b, other), val,
                  [a, 100 - a, 100 - 2 * a, val / 2], "%", "Chargaff: %s = %s = %s%%; %s + %s = 100 − 2 · %s = %s%%, así que %s = <b>%s%%</b>." % (b, pair[b], num(a), other, pair[other], num(a), num(100 - 2 * a), other, num(val)))
    if k == "ez":
        return tab(R, [("el centro activo", "región de la enzima donde se une el sustrato"), ("un inhibidor competitivo", "compite con el sustrato por el centro activo"),
                       ("la desnaturalización", "pérdida de la estructura tridimensional"), ("un cofactor", "molécula no proteica necesaria para la enzima"),
                       ("la Km", "concentración de sustrato a la mitad de la velocidad máxima"), ("la estructura primaria", "secuencia de aminoácidos"),
                       ("la estructura secundaria", "hélice α o lámina β")],
                   "¿Qué es %s?", "¿Cómo se llama esto: %s?", "%s: %s.")
    return tf(R, ["El agua tiene un elevado calor específico.", "Los aminoácidos se unen por enlaces peptídicos.", "El ARN tiene uracilo en lugar de timina.",
                  "La celulosa está formada por glucosas unidas por enlaces β.", "Las enzimas no se consumen en la reacción."],
              [("El almidón es una reserva energética de los animales.", "es de los vegetales; en los animales es el glucógeno."),
               ("La desnaturalización rompe los enlaces peptídicos.", "rompe la estructura tridimensional, no la primaria."),
               ("En el ADN la adenina se empareja con la guanina.", "la adenina se empareja con la timina."),
               ("Los lípidos son solubles en agua.", "son insolubles en agua."),
               ("La sacarosa es un monosacárido.", "es un disacárido de glucosa y fructosa.")],
              "las biomoléculas")


@mk("b_cel")
def b_cel(R, lv):
    k = R.choice(["org", "org", "fase", "cromo", "cromo", "dif", "tf"])
    if k == "org":
        return tab(R, [("la mitocondria", "respiración celular"), ("el cloroplasto", "fotosíntesis"), ("el ribosoma", "síntesis de proteínas"),
                       ("el aparato de Golgi", "modifica, empaqueta y secreta sustancias"), ("el retículo endoplasmático rugoso", "síntesis de proteínas de membrana y de exportación"),
                       ("el retículo endoplasmático liso", "síntesis de lípidos"), ("el lisosoma", "digestión celular"), ("la vacuola", "almacén de agua y sustancias"),
                       ("el núcleo", "contiene el ADN y dirige la célula"), ("el centrosoma", "organiza los microtúbulos del huso"), ("la membrana plasmática", "controla el paso de sustancias"),
                       ("la pared celular", "protege y da forma a la célula vegetal"), ("el peroxisoma", "elimina el peróxido de hidrógeno")],
                   "¿Qué función tiene %s?", "¿Qué orgánulo se encarga de esto: %s?", "%s: %s.")
    if k == "fase":
        return tab(R, [("la profase", "los cromosomas se condensan y desaparece la envoltura nuclear"), ("la metafase", "los cromosomas se alinean en el plano ecuatorial"),
                       ("la anafase", "las cromátidas hermanas se separan hacia los polos"), ("la telofase", "se forman dos núcleos y los cromosomas se descondensan"),
                       ("la fase S", "se replica el ADN"), ("la citocinesis", "se divide el citoplasma"), ("la profase I", "se produce el entrecruzamiento"),
                       ("la anafase I", "se separan los cromosomas homólogos")],
                   "¿Qué ocurre en %s?", "¿En qué fase ocurre esto: %s?", "%s: %s.")
    if k == "cromo":
        n2 = R.choice([8, 12, 14, 16, 20, 24, 36, 40, 46, 48, 78])
        q = R.choice(["gameto", "mitosis", "meiosisI", "cromatidas"])
        if q == "gameto":
            return nq("Una especie tiene 2n = %d. ¿Cuántos cromosomas tiene cada uno de sus gametos?" % n2, n2 // 2, [n2, n2 * 2, n2 // 4 if n2 % 4 == 0 else n2 // 2 + 1, n2 // 2 + 2], "",
                      "Los gametos son haploides: n = %d / 2 = <b>%d</b>." % (n2, n2 // 2))
        if q == "mitosis":
            return nq("Una célula con 2n = %d se divide por mitosis. ¿Cuántos cromosomas tiene cada célula hija?" % n2, n2, [n2 // 2, n2 * 2, n2 + 2, n2 * 4], "",
                      "La mitosis da dos células iguales a la madre: <b>%d</b> cromosomas." % n2)
        if q == "meiosisI":
            return nq("Una célula con 2n = %d termina la meiosis I. ¿Cuántos cromosomas tiene cada célula resultante?" % n2, n2 // 2, [n2, n2 * 2, n2 // 4 if n2 % 4 == 0 else n2 // 2 + 1, n2 + 2], "",
                      "En la meiosis I se separan los homólogos: cada célula tiene n = <b>%d</b> cromosomas (con dos cromátidas)." % (n2 // 2))
        return nq("Una célula con 2n = %d está en la metafase mitótica. ¿Cuántas cromátidas tiene?" % n2, n2 * 2, [n2, n2 // 2, n2 * 4, n2 * 2 + 2], "",
                  "Cada cromosoma tiene dos cromátidas tras la fase S: %d · 2 = <b>%d</b>." % (n2, n2 * 2))
    if k == "dif":
        return tab(R, [("la célula procariota", "no tiene núcleo ni orgánulos membranosos"), ("la célula eucariota", "tiene núcleo rodeado de membrana"),
                       ("la célula vegetal", "tiene pared de celulosa y cloroplastos"), ("la célula animal", "tiene centriolos y no tiene pared celular"),
                       ("la mitosis", "da dos células hijas idénticas"), ("la meiosis", "da cuatro células haploides distintas")],
                   "¿Qué caracteriza a %s?", "¿A qué se refiere esto: %s?", "%s: %s.")
    return tf(R, ["La membrana plasmática es una bicapa de fosfolípidos con proteínas.", "En la meiosis hay entrecruzamiento entre cromosomas homólogos.",
                  "Las mitocondrias tienen su propio ADN.", "Los ribosomas no tienen membrana.", "La ósmosis es el paso de agua a través de una membrana semipermeable."],
              [("Las bacterias tienen mitocondrias.", "son procariotas: no tienen orgánulos membranosos."),
               ("La mitosis produce células haploides.", "produce células con el mismo número de cromosomas que la madre."),
               ("Las células animales tienen pared celular.", "solo la tienen las vegetales, los hongos y las bacterias."),
               ("El transporte activo no gasta energía.", "gasta ATP."),
               ("Los cloroplastos están en las células animales.", "solo están en las células vegetales y en algas.")],
              "la célula")


@mk("b_met")
def b_met(R, lv):
    k = R.choice(["lugar", "lugar", "prod", "atp", "ferm", "fase", "tf"])
    if k == "lugar":
        return tab(R, [("la glucólisis", "el citosol"), ("el ciclo de Krebs", "la matriz mitocondrial"), ("la cadena respiratoria", "las crestas mitocondriales"),
                       ("la fase luminosa de la fotosíntesis", "los tilacoides"), ("el ciclo de Calvin", "el estroma del cloroplasto"),
                       ("la β-oxidación de los ácidos grasos", "la matriz mitocondrial"), ("la fermentación láctica", "el citosol"), ("la síntesis de proteínas", "los ribosomas")],
                   "¿Dónde ocurre %s?", "¿Qué proceso ocurre en %s?", "%s ocurre en %s.")
    if k == "prod":
        return tab(R, [("la glucólisis", "dos moléculas de piruvato"), ("la fermentación alcohólica", "etanol y CO₂"), ("la fermentación láctica", "lactato"),
                       ("la fase luminosa", "ATP, NADPH y O₂"), ("el ciclo de Calvin", "glúcidos a partir de CO₂"), ("la cadena respiratoria", "ATP y agua"),
                       ("la β-oxidación", "acetil-CoA")],
                   "¿Qué se obtiene en %s?", "¿Qué proceso da %s?", "%s: %s.")
    if k == "atp":
        n = R.choice([1, 2, 3, 4, 5, 10])
        q = R.choice(["resp", "gluc"])
        if q == "resp":
            return nq("Si cada glucosa da unas 36 moléculas de ATP en la respiración aerobia, ¿cuántas se obtienen de %d moléculas de glucosa?" % n, 36 * n, [2 * n, 38 * n + 2, 18 * n, 36 + n], "",
                      "36 ATP por glucosa: %d · 36 = <b>%d</b> ATP." % (n, 36 * n))
        return nq("La glucólisis rinde 2 ATP netos por glucosa. ¿Cuántos ATP netos rinde la fermentación de %d moléculas de glucosa?" % n, 2 * n, [36 * n, 4 * n, n, 2 * n + 2], "",
                  "La fermentación solo obtiene ATP en la glucólisis: %d · 2 = <b>%d</b> ATP." % (n, 2 * n))
    if k == "ferm":
        rows = [("el yogur", "fermentación láctica"), ("el pan", "fermentación alcohólica"), ("el vino", "fermentación alcohólica"), ("la cerveza", "fermentación alcohólica"),
                ("el vinagre", "fermentación acética"), ("la fatiga muscular tras un esfuerzo intenso", "fermentación láctica"), ("el queso", "fermentación láctica"), ("la sidra", "fermentación alcohólica")]
        f, v = R.choice(rows)
        return it("¿Qué proceso interviene en la producción o aparición de %s?" % f, v,
                  [x for x in ["fermentación láctica", "fermentación alcohólica", "fermentación acética", "respiración aerobia"] if x != v], "%s: %s." % (cap(f), v))
    if k == "fase":
        return tab(R, [("el anabolismo", "construye moléculas complejas y consume energía"), ("el catabolismo", "degrada moléculas y libera energía"),
                       ("la fotofosforilación", "síntesis de ATP con la energía de la luz"), ("la fosforilación oxidativa", "síntesis de ATP en la cadena respiratoria"),
                       ("la quimiosíntesis", "síntesis de materia orgánica con energía de reacciones químicas"), ("la fotólisis del agua", "rotura del agua que libera O₂")],
                   "¿Qué es %s?", "¿Cómo se llama esto: %s?", "%s: %s.")
    return tf(R, ["El O₂ de la fotosíntesis procede del agua.", "El oxígeno es el aceptor final de electrones en la respiración aerobia.",
                  "La glucólisis no necesita oxígeno.", "El ATP almacena energía en sus enlaces fosfato.", "Las plantas también respiran."],
              [("El O₂ de la fotosíntesis procede del CO₂.", "procede de la fotólisis del agua."),
               ("La fermentación produce más ATP que la respiración aerobia.", "produce mucho menos: 2 ATP por glucosa."),
               ("El ciclo de Krebs ocurre en el citosol.", "ocurre en la matriz mitocondrial."),
               ("El ciclo de Calvin necesita luz directamente.", "usa el ATP y el NADPH de la fase luminosa."),
               ("Las plantas no respiran, solo hacen la fotosíntesis.", "también respiran en sus mitocondrias.")],
              "el metabolismo")


COD = {"AUG": "Met", "UUU": "Phe", "UUC": "Phe", "GGC": "Gly", "GGA": "Gly", "GCU": "Ala", "GCA": "Ala", "UGG": "Trp", "AAA": "Lys", "AAG": "Lys",
       "UCU": "Ser", "AGC": "Ser", "CAU": "His", "GAU": "Asp", "GAA": "Glu", "CCC": "Pro", "UAC": "Tyr", "CUG": "Leu", "AUU": "Ile", "GUU": "Val"}
STOP = ["UAA", "UAG", "UGA"]


def _seq(R, n):
    return "".join(R.choice("ATGC") for _ in range(n))


@mk("b_gen")
def b_gen(R, lv):
    k = R.choice(["comp", "trans", "anti", "aa", "aa2", "cod", "tab", "tf", "mut"])
    pair = {"A": "T", "T": "A", "G": "C", "C": "G"}
    if k == "comp":
        s = _seq(R, R.choice([6, 8, 9, 10]))
        c = "".join(pair[x] for x in s)
        w = {"".join(pair[x] for x in s[::-1]), s, "".join({"A": "U", "T": "A", "G": "C", "C": "G"}[x] for x in s), c[::-1]} - {c}
        if len(w) < 3:
            return None
        return it("¿Cuál es la secuencia complementaria de la cadena de ADN 5′-%s-3′ (escrita de 3′ a 5′)?" % s, "3′-%s-5′" % c, ["3′-%s-5′" % x for x in sorted(w)[:3]],
                  "A se empareja con T y G con C: <b>3′-%s-5′</b>." % c)
    if k == "trans":
        s = _seq(R, R.choice([6, 8, 9]))
        m = "".join({"A": "U", "T": "A", "G": "C", "C": "G"}[x] for x in s)
        w = {s.replace("T", "U"), m.replace("U", "T"), m[::-1], s} - {m}
        return it("¿Qué ARNm se transcribe a partir de la cadena molde de ADN 3′-%s-5′?" % s, "5′-%s-3′" % m, ["5′-%s-3′" % x for x in sorted(w)][:3],
                  "En el ARN la A del molde da U, la T da A, la G da C y la C da G: <b>5′-%s-3′</b>." % m)
    if k == "anti":
        c = R.choice(sorted(COD))
        a = "".join({"A": "U", "U": "A", "G": "C", "C": "G"}[x] for x in c)
        w = sorted({c, c[::-1], a[::-1], "".join({"A": "T", "U": "A", "G": "C", "C": "G"}[x] for x in c)} - {a})
        return it("¿Qué anticodón del ARNt reconoce el codón %s del ARNm?" % c, a, sorted(w)[:3], "El anticodón es complementario del codón (A–U, G–C): <b>%s</b>." % a)
    if k == "aa":
        n = R.choice([9, 12, 15, 18, 30, 60, 90, 150, 300, 600])
        return nq("Un ARNm tiene una región codificante de %s nucleótidos, sin contar el codón de terminación. ¿Cuántos aminoácidos tendrá la proteína?" % num(n), n // 3,
                  [n, n // 2, n * 3, n // 3 + 1], "", "Cada codón son tres nucleótidos: %s / 3 = <b>%s</b> aminoácidos." % (num(n), num(n // 3)))
    if k == "aa2":
        n = R.choice([10, 20, 50, 100, 150, 200, 300])
        return nq("¿Cuántos nucleótidos del ARNm hacen falta, como mínimo, para codificar una proteína de %s aminoácidos, incluido el codón de terminación?" % num(n), 3 * n + 3,
                  [3 * n, n, 2 * n, 3 * n + 1], "", "3 nucleótidos por aminoácido más 3 del codón de terminación: <b>%s</b>." % num(3 * n + 3))
    if k == "cod":
        cods = R.sample(sorted(COD), 3)
        m = "AUG" + "".join(cods) + R.choice(STOP)
        aa = "-".join(["Met"] + [COD[c] for c in cods])
        w = {"-".join([COD[c] for c in cods]), "-".join(["Met"] + [COD[c] for c in cods[::-1]]), aa + "-Stop", "-".join(["Met"] + [COD[c] for c in cods[:2]])} - {aa}
        tabl = "<table class='sn-table'><tr><th>Codón</th><th>Aminoácido</th></tr>%s</table>" % "".join("<tr><td>%s</td><td>%s</td></tr>" % (c, COD[c]) for c in ["AUG"] + cods)
        return it("Con esta parte del código genético, ¿qué péptido se forma al traducir el ARNm 5′-%s-3′? (%s es un codón de terminación)%s" % (m, m[-3:], tabl), aa, sorted(w)[:3],
                  "Se lee de tres en tres desde AUG hasta el codón de terminación, que no codifica ningún aminoácido: <b>%s</b>." % aa)
    if k == "mut":
        return tab(R, [("cambio de una base por otra", "mutación puntual por sustitución"), ("pérdida de un nucleótido", "deleción que cambia la pauta de lectura"),
                       ("inserción de un nucleótido", "mutación que cambia la pauta de lectura"), ("cambio en el número de cromosomas", "mutación genómica"),
                       ("inversión de un fragmento de cromosoma", "mutación cromosómica"), ("trisomía del par 21", "síndrome de Down"),
                       ("cambio de base que no altera el aminoácido", "mutación silenciosa")],
                   "¿Qué tipo de mutación es un %s?", "¿A qué cambio corresponde esto: %s?", "%s: %s.")
    if k == "tab":
        return tab(R, [("la ADN polimerasa", "alarga la cadena de ADN en la replicación"), ("la helicasa", "separa las dos cadenas del ADN"),
                       ("la ARN polimerasa", "sintetiza ARN en la transcripción"), ("la ligasa", "une los fragmentos de Okazaki"), ("la primasa", "fabrica el cebador de ARN"),
                       ("el ARNm", "lleva la información del ADN al ribosoma"), ("el ARNt", "transporta aminoácidos al ribosoma"), ("el ARNr", "forma parte de los ribosomas"),
                       ("la topoisomerasa", "evita el superenrollamiento del ADN")],
                   "¿Qué función tiene %s?", "¿Qué molécula tiene esta función: %s?", "%s: %s.")
    return tf(R, ["La replicación del ADN es semiconservativa.", "El código genético es degenerado: varios codones dan el mismo aminoácido.",
                  "La traducción ocurre en los ribosomas.", "El ADN se sintetiza siempre en sentido 5′ → 3′.", "En eucariotas la transcripción ocurre en el núcleo."],
              [("Cada codón tiene dos nucleótidos.", "cada codón tiene tres nucleótidos."),
               ("En el ARN hay timina.", "en el ARN hay uracilo en lugar de timina."),
               ("Todas las mutaciones son perjudiciales.", "muchas son neutras y algunas son beneficiosas."),
               ("La replicación es conservativa.", "es semiconservativa (Meselson y Stahl)."),
               ("Los codones de terminación codifican un aminoácido especial.", "no codifican ningún aminoácido.")],
              "la genética molecular")


@mk("b_mendel")
def b_mendel(R, lv):
    k = R.choice(["mono", "mono", "fen", "test", "di", "di", "sangre", "sexo", "sexo", "inter"])
    if k == "mono":
        g1, g2 = R.choice([("Aa", "Aa"), ("Aa", "aa"), ("AA", "Aa"), ("AA", "aa")])
        crosses = {("Aa", "Aa"): ("aa", "1/4"), ("Aa", "aa"): ("aa", "1/2"), ("AA", "Aa"): ("Aa", "1/2"), ("AA", "aa"): ("Aa", "1")}
        tgt, p = crosses[(g1, g2)]
        return it("Al cruzar %s × %s, ¿qué probabilidad hay de que un descendiente sea %s?" % (g1, g2, tgt), p,
                  [x for x in ["1/4", "1/2", "3/4", "1", "0"] if x != p][:3], "Haz el cuadro de Punnett de %s × %s: la proporción de %s es <b>%s</b>." % (g1, g2, tgt, p))
    if k == "fen":
        return it("En el cruce Aa × Aa (A dominante), ¿qué proporción fenotípica se espera?", "3 dominantes : 1 recesivo",
                  ["1 dominante : 1 recesivo", "1 : 2 : 1", "todos dominantes"], "1 AA : 2 Aa : 1 aa; AA y Aa muestran el carácter dominante: <b>3 : 1</b>.")
    if k == "test":
        r = R.choice(["todos dominantes", "mitad dominantes y mitad recesivos"])
        g = "AA" if r == "todos dominantes" else "Aa"
        opts = {"AA": "AA (homocigoto dominante)", "Aa": "Aa (heterocigoto)", "aa": "aa (homocigoto recesivo)", "?": "No se puede saber con este cruce"}
        return it("En un cruzamiento prueba (individuo de fenotipo dominante × aa) los descendientes son %s. ¿Cuál era el genotipo del individuo?" % r, opts[g],
                  [v for x, v in opts.items() if x != g], "Si fuera AA, todos serían Aa; si fuera Aa, saldrían mitad Aa y mitad aa. Por tanto: <b>%s</b>." % g)
    if k == "di":
        q = R.choice([("A_B_", "9/16", "dominantes en los dos caracteres"), ("aabb", "1/16", "recesivos en los dos caracteres"), ("A_bb", "3/16", "dominantes en el primero y recesivos en el segundo"),
                      ("aaB_", "3/16", "recesivos en el primero y dominantes en el segundo")])
        return it("En el cruce AaBb × AaBb (genes independientes), ¿qué proporción de descendientes serán %s?" % q[2], q[1],
                  [x for x in ["9/16", "3/16", "1/16", "1/4", "1/2"] if x != q[1]][:3], "Proporción 9 : 3 : 3 : 1. Fenotipo %s: <b>%s</b>." % (q[0], q[1]))
    if k == "sangre":
        p1, p2, ask, ans = R.choice([("IᴬIᴮ", "ii", "O", "0"), ("Iᴬi", "Iᴮi", "O", "1/4"), ("Iᴬi", "Iᴮi", "AB", "1/4"), ("IᴬIᴬ", "IᴮIᴮ", "AB", "1"),
                                     ("Iᴬi", "ii", "A", "1/2"), ("IᴬIᴮ", "IᴬIᴮ", "AB", "1/2"), ("Iᴮi", "Iᴮi", "O", "1/4")])
        return it("Un padre de genotipo %s y una madre %s tienen un hijo. ¿Qué probabilidad hay de que sea del grupo %s?" % (p1, p2, ask), ans,
                  [x for x in ["0", "1/4", "1/2", "3/4", "1"] if x != ans][:3], "Iᴬ e Iᴮ son codominantes y dominan sobre i. Con el cuadro de Punnett: <b>%s</b>." % ans)
    if k == "sexo":
        q = R.choice([("XᴰXᵈ (portadora)", "XᴰY", "un hijo varón daltónico", "1/2", "la mitad de los hijos varones reciben Xᵈ de la madre"),
                      ("XᴰXᵈ (portadora)", "XᴰY", "una hija daltónica", "0", "las hijas reciben Xᴰ del padre"),
                      ("XᴰXᴰ", "XᵈY", "una hija portadora", "1", "todas las hijas reciben Xᵈ del padre"),
                      ("XᴰXᵈ (portadora)", "XᵈY", "una hija daltónica", "1/2", "las hijas reciben Xᵈ del padre y la mitad Xᵈ de la madre"),
                      ("XᵈXᵈ", "XᴰY", "un hijo varón daltónico", "1", "todos los hijos varones reciben Xᵈ de la madre")])
        return it("El daltonismo es recesivo y ligado al cromosoma X. Una mujer %s y un hombre %s tienen descendencia. ¿Qué probabilidad hay de tener %s?" % (q[0], q[1], q[2]), q[3],
                  [x for x in ["0", "1/4", "1/2", "1"] if x != q[3]], "Herencia ligada al X: %s. Probabilidad: <b>%s</b>." % (q[4], q[3]))
    return it("En el dondiego de noche (herencia intermedia) se cruzan dos plantas rosas (RB × RB). ¿Qué proporción de la descendencia es rosa?", "1/2",
              ["1/4", "3/4", "0"], "1 RR (roja) : 2 RB (rosa) : 1 BB (blanca): la mitad son rosas.")


@mk("b_biot")
def b_biot(R, lv):
    k = R.choice(["tec", "tec", "pcr", "mo", "apl", "tf", "virus"])
    if k == "tec":
        return tab(R, [("la PCR", "multiplica millones de veces un fragmento de ADN"), ("las enzimas de restricción", "cortan el ADN en secuencias concretas"),
                       ("la ADN ligasa", "une fragmentos de ADN"), ("un plásmido", "vector que introduce genes en bacterias"), ("la electroforesis", "separa fragmentos de ADN por tamaño"),
                       ("CRISPR-Cas9", "edita el genoma en un punto concreto"), ("la transcriptasa inversa", "fabrica ADN a partir de ARN"), ("la clonación por transferencia nuclear", "obtiene un individuo genéticamente idéntico a otro")],
                   "¿Para qué sirve %s?", "¿Qué técnica o herramienta sirve para esto: %s?", "%s: %s.")
    if k == "pcr":
        n = R.choice([5, 10, 15, 20, 25, 30])
        c = R.choice([1, 2, 5, 10])
        return nq("Se parte de %s copias de un fragmento de ADN y se hacen %d ciclos de PCR. ¿Cuántas copias se obtienen idealmente?" % (num(c), n), c * 2 ** n, [c * 2 * n, c * n * n, c * 2 ** (n - 1), 2 ** n], "",
                  "Cada ciclo duplica las copias: %s · 2<sup>%d</sup> = <b>%s</b>." % (num(c), n, num(c * 2 ** n)))
    if k == "mo":
        return tab(R, [("Escherichia coli", "bacteria"), ("Saccharomyces cerevisiae", "hongo levadura"), ("Penicillium", "hongo filamentoso"),
                       ("el virus de la gripe", "virus"), ("Plasmodium", "protozoo"), ("Lactobacillus", "bacteria"), ("el VIH", "virus (retrovirus)"), ("el prion", "proteína infecciosa")],
                   "¿Qué tipo de agente es %s?", "¿Qué agente es de este tipo: %s?", "%s: %s.")
    if k == "apl":
        return tab(R, [("la insulina humana", "se produce con bacterias transgénicas"), ("el maíz Bt", "es resistente a insectos"), ("la biorremediación", "usa microorganismos para limpiar contaminantes"),
                       ("la terapia génica", "introduce genes para curar enfermedades"), ("los antibióticos", "se obtienen de hongos y bacterias"), ("el arroz dorado", "contiene precursores de la vitamina A")],
                   "¿Qué caracteriza a %s?", "¿A qué se refiere esto: %s?", "%s: %s.")
    if k == "virus":
        return tab(R, [("el ciclo lítico", "el virus se multiplica y destruye la célula"), ("el ciclo lisogénico", "el ADN del virus se integra en el de la célula"),
                       ("la cápsida", "envoltura de proteínas del virus"), ("un bacteriófago", "virus que infecta bacterias"), ("un retrovirus", "copia su ARN en ADN"),
                       ("un viroide", "ARN circular sin cápsida que infecta plantas")],
                   "¿Qué es %s?", "¿Cómo se llama esto: %s?", "%s: %s.")
    return tf(R, ["Los virus solo se reproducen dentro de células vivas.", "Las bacterias son células procariotas.", "Los antibióticos no sirven contra los virus.",
                  "Un organismo transgénico tiene genes de otra especie.", "En la PCR se usa una ADN polimerasa resistente al calor."],
              [("Los antibióticos curan la gripe.", "la gripe es un virus; los antibióticos actúan contra bacterias."),
               ("Los virus son células muy pequeñas.", "no son células: son acelulares."),
               ("Todos los microorganismos causan enfermedades.", "muchos son beneficiosos (fermentaciones, microbiota)."),
               ("La PCR necesita una célula viva.", "se hace en un tubo, in vitro.")],
              "los microorganismos y la biotecnología")


@mk("b_inm")
def b_inm(R, lv):
    k = R.choice(["cel", "cel", "tipo", "tipo", "ig", "resp", "tf", "alt"])
    if k == "cel":
        return tab(R, [("los linfocitos B", "producen anticuerpos"), ("los linfocitos T colaboradores", "activan a otras células inmunitarias"),
                       ("los linfocitos T citotóxicos", "destruyen células infectadas"), ("los macrófagos", "fagocitan y presentan antígenos"),
                       ("las células plasmáticas", "linfocitos B que secretan anticuerpos"), ("las células de memoria", "permiten una respuesta secundaria rápida"),
                       ("los neutrófilos", "fagocitan bacterias en la inflamación"), ("los mastocitos", "liberan histamina")],
                   "¿Qué función tienen %s?", "¿Qué células tienen esta función: %s?", "%s: %s.")
    if k == "tipo":
        return tab(R, [("una vacuna", "inmunidad activa artificial"), ("un suero", "inmunidad pasiva artificial"), ("pasar una enfermedad", "inmunidad activa natural"),
                       ("los anticuerpos de la leche materna", "inmunidad pasiva natural"), ("los anticuerpos que pasan por la placenta", "inmunidad pasiva natural"),
                       ("una dosis de recuerdo de una vacuna", "inmunidad activa artificial")],
                   "¿Qué tipo de inmunidad proporciona %s?", "¿Qué proporciona %s?", "%s: %s.")
    if k == "ig":
        return tab(R, [("la IgG", "la más abundante y atraviesa la placenta"), ("la IgM", "la primera que se produce en la respuesta primaria"), ("la IgA", "está en las secreciones y la leche"),
                       ("la IgE", "interviene en las alergias"), ("la IgD", "receptor en la membrana de los linfocitos B")],
                   "¿Qué caracteriza a %s?", "¿Qué inmunoglobulina tiene esta característica: %s?", "%s: %s.")
    if k == "resp":
        return tab(R, [("la respuesta primaria", "es lenta y predomina la IgM"), ("la respuesta secundaria", "es rápida, intensa y predomina la IgG"),
                       ("la inmunidad innata", "es inespecífica y no tiene memoria"), ("la inmunidad adaptativa", "es específica y tiene memoria"),
                       ("la inflamación", "aumenta el riego y atrae fagocitos"), ("la fiebre", "dificulta la multiplicación de los patógenos")],
                   "¿Qué caracteriza a %s?", "¿A qué se refiere esto: %s?", "%s: %s.")
    if k == "alt":
        return tab(R, [("la alergia", "respuesta exagerada a un antígeno inofensivo"), ("una enfermedad autoinmune", "el sistema inmunitario ataca al propio organismo"),
                       ("el sida", "inmunodeficiencia causada por el VIH"), ("el rechazo de un trasplante", "respuesta contra los antígenos del órgano donado"),
                       ("la diabetes de tipo 1", "enfermedad autoinmune contra las células del páncreas")],
                   "¿Qué es %s?", "¿Cómo se llama esto: %s?", "%s: %s.")
    return tf(R, ["Las vacunas generan células de memoria.", "Los anticuerpos son proteínas.", "Los sueros dan una protección inmediata pero breve.",
                  "El VIH destruye los linfocitos T colaboradores.", "La piel y las mucosas son barreras de la inmunidad innata."],
              [("Las vacunas contienen anticuerpos ya fabricados.", "contienen antígenos; los anticuerpos los fabrica el organismo."),
               ("Un suero genera memoria inmunitaria.", "es inmunidad pasiva y no genera memoria."),
               ("La respuesta secundaria es más lenta que la primaria.", "es más rápida e intensa."),
               ("Los linfocitos T producen anticuerpos.", "los producen los linfocitos B (células plasmáticas)."),
               ("Las alergias son respuestas contra microorganismos peligrosos.", "son respuestas exageradas contra antígenos inofensivos.")],
              "el sistema inmunitario")


# ============================================================ clasificar: ¿cuál de estos pertenece / no pertenece a …? (la lista va en la pregunta)
def member(R, groups):
    names = sorted(groups)
    g = R.choice(names)
    mine = groups[g]
    other = sorted({x for h in names if h != g for x in groups[h] if x not in mine})
    if len(other) < 3:
        return None
    sent = any(x.rstrip()[-1:] in ".?!…" for v in groups.values() for x in v)
    lst = (lambda xs: "?<ol type='a'>%s</ol>" % "".join("<li>%s</li>" % x for x in xs)) if sent else (lambda xs: ": %s?" % ", ".join(xs))
    if R.random() < 0.5:
        a = R.choice(mine)
        xs = [a] + R.sample(other, 3)
        R.shuffle(xs)
        return it("¿Cuál de estos %s pertenece a %s%s" % ("ejemplos" if sent else "elementos", g, lst(xs)) if sent else "¿Cuál de estos pertenece a %s%s" % (g, lst(xs)), a, [x for x in xs if x != a],
                  "%s pertenece a %s." % ("«%s»" % a if sent else cap(a), g))
    if len(mine) < 3:
        return None
    a = R.choice(other)
    ins = R.sample(mine, 3)
    xs = ins + [a]
    R.shuffle(xs)
    h = [k for k in names if a in groups[k]][0]
    q = ("¿Cuál de estos ejemplos no pertenece a %s%s" % (g, lst(xs))) if sent else "¿Cuál de estos no pertenece a %s%s" % (g, lst(xs))
    return it(q, a, ins, "%s pertenece a %s, no a %s." % ("«%s»" % a if sent else cap(a), h, g))


def grouper(name, *sets):
    """cada conjunto de grupos es excluyente: un elemento de fuera nunca pertenece al grupo"""
    MAKERS[name] = lambda R, lv: member(R, R.choice(sets))


grouper("g_biom", {
    "los monosacáridos": ["la glucosa", "la fructosa", "la galactosa", "la ribosa", "la desoxirribosa", "el gliceraldehído"],
    "los disacáridos": ["la sacarosa", "la lactosa", "la maltosa", "la celobiosa"],
    "los polisacáridos": ["el almidón", "el glucógeno", "la celulosa", "la quitina", "la amilopectina", "la amilosa"],
    "los lípidos saponificables": ["los triglicéridos", "los fosfoglicéridos", "las ceras", "los esfingolípidos"],
    "los lípidos insaponificables": ["el colesterol", "la testosterona", "los carotenos", "el estradiol", "el cortisol"],
    "las proteínas": ["la hemoglobina", "la insulina", "el colágeno", "la queratina", "la albúmina", "la miosina", "la actina"],
    "las bases púricas": ["la adenina", "la guanina"],
    "las bases pirimidínicas": ["la citosina", "la timina", "el uracilo"]},
    {"los oligoelementos": ["el hierro", "el yodo", "el cinc", "el cobre", "el flúor", "el manganeso"],
     "los bioelementos primarios": ["el carbono", "el hidrógeno", "el oxígeno", "el nitrógeno", "el fósforo", "el azufre"]},
    {"las vitaminas liposolubles": ["la vitamina A", "la vitamina D", "la vitamina E", "la vitamina K"],
     "las vitaminas hidrosolubles": ["la vitamina C", "la vitamina B12", "el ácido fólico", "la vitamina B1"]})
grouper("g_cel", {
    "los orgánulos con doble membrana": ["la mitocondria", "el cloroplasto", "el núcleo"],
    "los orgánulos con una sola membrana": ["el lisosoma", "el aparato de Golgi", "el retículo endoplasmático", "la vacuola", "el peroxisoma"],
    "las estructuras sin membrana": ["el ribosoma", "el centrosoma", "el citoesqueleto", "el nucleolo", "los centriolos"]},
    {"los transportes pasivos": ["la difusión simple", "la difusión facilitada", "la ósmosis"],
    "los transportes activos o en masa": ["la bomba de sodio y potasio", "la endocitosis", "la exocitosis", "la fagocitosis", "la pinocitosis"],
    "las fases de la mitosis": ["la profase", "la metafase", "la anafase", "la telofase"],
    "las etapas de la interfase": ["la fase G1", "la fase S", "la fase G2"]})
grouper("g_met", {
    "las rutas catabólicas": ["la glucólisis", "el ciclo de Krebs", "la β-oxidación", "la fermentación láctica", "la cadena respiratoria", "la fermentación alcohólica"],
    "las rutas anabólicas": ["el ciclo de Calvin", "la gluconeogénesis", "la síntesis de proteínas", "la síntesis de ácidos grasos", "la replicación del ADN"]},
    {"los transportadores de electrones": ["el NAD⁺", "el FAD", "el NADP⁺", "la ubiquinona", "el citocromo c"],
     "las moléculas de reserva energética": ["el glucógeno", "el almidón", "los triglicéridos"],
     "los organismos que hacen la fotosíntesis": ["las plantas", "las algas", "las cianobacterias"]})
grouper("g_gen", {
    "las enzimas de la replicación": ["la helicasa", "la primasa", "la ADN polimerasa", "la ADN ligasa", "la topoisomerasa"],
    "las moléculas que intervienen en la traducción": ["el ARNm", "el ARNt", "el ribosoma", "la aminoacil-ARNt sintetasa"],
    "las enfermedades ligadas al cromosoma X": ["la hemofilia", "el daltonismo", "la distrofia muscular de Duchenne"],
    "las enfermedades autosómicas recesivas": ["la fibrosis quística", "la fenilcetonuria", "el albinismo", "la anemia falciforme"],
    "las enfermedades autosómicas dominantes": ["la enfermedad de Huntington", "la acondroplasia", "la polidactilia"],
    "las aneuploidías": ["el síndrome de Down", "el síndrome de Turner", "el síndrome de Klinefelter", "el síndrome de Edwards"],
    "los agentes mutágenos": ["los rayos X", "la radiación ultravioleta", "el benzopireno del tabaco", "el gas mostaza"],
    "los codones de terminación": ["UAA", "UAG", "UGA"],
    "las mutaciones cromosómicas estructurales": ["la deleción de un fragmento", "la duplicación de un fragmento", "la inversión de un fragmento", "la translocación"]})
grouper("g_micro", {
    "las bacterias": ["Escherichia coli", "Lactobacillus", "Salmonella", "Mycobacterium tuberculosis", "Streptococcus", "Clostridium"],
    "los virus": ["el VIH", "el virus de la gripe", "el virus del sarampión", "el SARS-CoV-2", "el virus de la hepatitis B", "el bacteriófago T4"],
    "los hongos": ["Penicillium", "Saccharomyces cerevisiae", "Candida albicans", "Aspergillus"],
    "los protozoos": ["Plasmodium", "Trypanosoma", "Paramecium", "Giardia"],
    "las enfermedades causadas por bacterias": ["la tuberculosis", "el tétanos", "el cólera", "la salmonelosis", "la neumonía bacteriana"],
    "las enfermedades causadas por virus": ["la gripe", "el sida", "el sarampión", "la varicela", "la COVID-19"],
    "los alimentos obtenidos por fermentación": ["el yogur", "el pan", "el vino", "la cerveza", "el queso", "el vinagre"],
    "las herramientas de la ingeniería genética": ["las enzimas de restricción", "la ADN ligasa", "los plásmidos", "la PCR", "CRISPR-Cas9"]})
grouper("g_inm", {
    "las células de la inmunidad innata": ["los macrófagos", "los neutrófilos", "las células NK", "los mastocitos", "los eosinófilos"],
    "las células de la inmunidad adaptativa": ["los linfocitos B", "los linfocitos T colaboradores", "los linfocitos T citotóxicos", "las células plasmáticas", "las células de memoria"],
    "los órganos linfoides primarios": ["la médula ósea", "el timo"],
    "los órganos linfoides secundarios": ["los ganglios linfáticos", "el bazo", "las amígdalas", "las placas de Peyer"],
    "las enfermedades autoinmunes": ["la diabetes de tipo 1", "la artritis reumatoide", "el lupus", "la esclerosis múltiple", "la celiaquía"],
    "las barreras de la primera línea de defensa": ["la piel", "las mucosas", "la lisozima de las lágrimas", "el ácido del estómago"]})
grouper("g_quim", {
    "los ácidos fuertes": ["HCl", "HNO₃", "H₂SO₄", "HBr", "HI", "HClO₄"],
    "los ácidos débiles": ["CH₃COOH", "HF", "HCN", "H₂CO₃", "HCOOH", "HNO₂"],
    "las bases fuertes": ["NaOH", "KOH", "Ca(OH)₂", "Ba(OH)₂", "LiOH"],
    "las bases débiles": ["NH₃", "CH₃NH₂", "la piridina", "la anilina"]},
    {"los metales alcalinos": ["el litio", "el sodio", "el potasio", "el rubidio", "el cesio"],
    "los halógenos": ["el flúor", "el cloro", "el bromo", "el yodo"],
    "los gases nobles": ["el helio", "el neón", "el argón", "el kriptón", "el xenón"],
    "los metales de transición": ["el hierro", "el cobre", "el cinc", "el níquel", "el manganeso", "el cromo"]})
grouper("g_enl", {
    "las sustancias iónicas": ["NaCl", "KBr", "MgO", "CaF₂", "Na₂O", "LiF"],
    "las sustancias moleculares": ["H₂O", "CH₄", "Cl₂", "CO₂", "NH₃", "O₂"],
    "las redes covalentes": ["el diamante", "el grafito", "el cuarzo (SiO₂)", "el carburo de silicio"],
    "las sustancias metálicas": ["el cobre", "el hierro", "el aluminio", "la plata"]},
    {"las moléculas polares": ["H₂O", "NH₃", "HCl", "SO₂", "CHCl₃", "H₂S"],
     "las moléculas apolares": ["CO₂", "CH₄", "BF₃", "CCl₄", "N₂", "BeCl₂"]},
    {"las moléculas con geometría tetraédrica": ["CH₄", "CCl₄", "SiH₄", "CF₄"],
     "las moléculas lineales": ["CO₂", "BeCl₂", "HCN", "C₂H₂"],
     "las moléculas angulares": ["H₂O", "H₂S", "SO₂", "OF₂"],
     "las moléculas piramidales trigonales": ["NH₃", "PH₃", "NF₃", "PCl₃"]})
grouper("g_org", {
    "los alcoholes": ["el etanol", "el metanol", "el propan-2-ol", "el butan-1-ol", "el glicerol"],
    "los aldehídos": ["el metanal", "el etanal", "el propanal", "el benzaldehído"],
    "las cetonas": ["la propanona", "la butanona", "la pentan-3-ona"],
    "los ácidos carboxílicos": ["el ácido etanoico", "el ácido metanoico", "el ácido propanoico", "el ácido benzoico"],
    "las aminas": ["la metilamina", "la etilamina", "la anilina", "la trimetilamina"],
    "los ésteres": ["el etanoato de etilo", "el metanoato de metilo", "el etanoato de metilo"],
    "los hidrocarburos insaturados": ["el eteno", "el propeno", "el etino", "el but-2-eno", "el benceno"],
    "los polímeros": ["el polietileno", "el PVC", "el nailon", "el poliéster", "el teflón"]})
grouper("g_ondas", {
    "las ondas electromagnéticas": ["la luz visible", "los rayos X", "las microondas", "las ondas de radio", "los rayos gamma", "la radiación infrarroja"],
    "las ondas mecánicas": ["el sonido", "las olas del mar", "una onda en una cuerda", "las ondas sísmicas", "una onda en un muelle"]},
    {"las ondas transversales": ["la luz", "una onda en una cuerda tensa", "las ondas S de un terremoto", "las ondas de radio"],
    "las ondas longitudinales": ["el sonido en el aire", "las ondas P de un terremoto", "una compresión en un muelle"]},
    {"las lentes convergentes": ["la lupa", "la lente que corrige la hipermetropía", "la lente que corrige la presbicia", "el cristalino del ojo"],
     "las lentes divergentes": ["la lente que corrige la miopía", "la lente bicóncava", "la lente de la mirilla de una puerta"]})
grouper("g_mod", {
    "las partículas elementales": ["el electrón", "el quark up", "el neutrino", "el fotón", "el muon"],
    "los hadrones": ["el protón", "el neutrón", "el pion"]},
    {"los fenómenos que muestran el carácter corpuscular de la luz": ["el efecto fotoeléctrico", "el efecto Compton", "los espectros de emisión"],
    "los fenómenos que muestran el carácter ondulatorio": ["la difracción de electrones", "las interferencias", "la polarización de la luz"],
    "los isótopos radiactivos usados en medicina": ["el yodo-131", "el tecnecio-99m", "el cobalto-60", "el flúor-18"]},
    {"las emisiones alfa": ["dos protones y dos neutrones", "un núcleo de helio"], "las emisiones beta menos": ["un electrón del núcleo", "un neutrón que pasa a protón"],
     "las emisiones gamma": ["un fotón de alta energía", "una onda electromagnética sin carga"]})


# ============================================================ lengua: valores de «se» y de «que»
SE = {
    "pronombre personal (equivale a le o les)": ["Se lo dije a mi madre ayer.", "Se la regalé a mi abuela por su cumpleaños.", "Se los presté a mis primos.",
                                                 "Se lo explicó el profesor dos veces.", "Ya se lo he contado todo a mis padres.", "Se las devolví a los vecinos.",
                                                 "Se lo enviaremos a los clientes mañana.", "Se la entregué al director en mano."],
    "reflexivo": ["Mi hermano se ducha cada mañana.", "La niña se mira en el espejo.", "El gato se lame las patas.", "Me peino y ella se peina después.",
                  "El atleta se lesionó al caer.", "Mi padre se afeita antes del desayuno.", "Los niños se lavan las manos antes de comer.", "La actriz se maquilla sola."],
    "recíproco": ["Los dos amigos se escriben cartas.", "Mis primos se abrazaron en el aeropuerto.", "Los novios se miraron en silencio.",
                  "Los jugadores se saludaron al acabar el partido.", "Mis padres se conocieron en la universidad.", "Los vecinos se ayudan mucho.",
                  "Las dos empresas se demandaron.", "Los hermanos se pelean por el mando."],
    "parte de un verbo pronominal": ["Mi abuela se queja del frío.", "El ladrón se arrepintió de lo que hizo.", "El alumno se atrevió a preguntar.",
                                      "Mi tío se jacta de sus viajes.", "La gata se escapó por la ventana.", "El público se dio cuenta del error.",
                                      "Mi hermana se acuerda de todo.", "El perro se asustó con los petardos."],
    "marca de pasiva refleja": ["Se venden pisos en el centro.", "Se alquilan bicicletas junto a la playa.", "Se buscan camareros con experiencia.",
                                "En esta tienda se arreglan relojes.", "Se publicaron los resultados ayer.", "Se construirán dos colegios nuevos.",
                                "Se necesitan voluntarios para la campaña.", "Se firmó el acuerdo por la tarde."],
    "marca de oración impersonal": ["Se vive bien en este pueblo.", "En esta empresa se trabaja mucho.", "Se ayudó a los heridos enseguida.",
                                    "Aquí se come muy bien.", "Se está muy a gusto en la terraza.", "Se habló de política durante la cena.",
                                    "Se castigó a los culpables.", "En verano se duerme mal con este calor."],
}
QUE = {
    "pronombre relativo": ["El libro que me prestaste es genial.", "La casa que compraron tiene jardín.", "Los alumnos que aprobaron irán de viaje.",
                           "Esta es la película que vimos ayer.", "El tren que sale a las ocho va lleno.", "Perdí el reloj que me regalaste.",
                           "Los árboles que plantamos ya han crecido.", "La canción que cantaste me emocionó."],
    "conjunción completiva": ["Dice que vendrá mañana.", "Creo que tienes razón.", "Me alegra que hayas aprobado.", "Es necesario que estudies más.",
                              "Sabemos que el examen es difícil.", "Espero que llegues a tiempo.", "Nos contaron que el museo estaba cerrado.", "Parece que va a llover."],
    "conjunción consecutiva": ["Corrió tanto que se cansó.", "Hacía tanto frío que no salimos.", "Estaba tan cansado que se durmió en el sofá.",
                               "Habló tan deprisa que nadie le entendió.", "Comió tanto que le dolía la tripa.", "Llovió tanto que se inundó la calle."],
    "conjunción comparativa": ["Es más alto que su hermano.", "Este examen es más fácil que el anterior.", "Corre menos que antes.",
                               "Prefiere leer más que ver la televisión.", "Mi casa es más antigua que la tuya.", "Hoy hace más calor que ayer."],
    "conjunción causal": ["Abrígate, que hace frío.", "Date prisa, que perdemos el tren.", "Cierra la ventana, que entra aire.", "No grites, que el bebé duerme.",
                          "Vámonos, que es tarde.", "Coge el paraguas, que va a llover."],
}


def _valor(R, data, word):
    names = sorted(data)
    v = R.choice(names)
    if R.random() < 0.6:
        f = R.choice(data[v])
        return it("¿Qué valor tiene «%s» en la oración «%s»?" % (word, f), v, R.sample([x for x in names if x != v], 3),
                  "En «%s», «%s» es %s." % (f, word, v))
    f = R.choice(data[v])
    w = [R.choice(data[x]) for x in R.sample([x for x in names if x != v], 3)]
    return it("¿En qué oración «%s» es %s?" % (word, v), f, w, "En «%s», «%s» es %s." % (f, word, v))


MAKERS["l_se"] = lambda R, lv: _valor(R, SE, "se")
MAKERS["l_que"] = lambda R, lv: _valor(R, QUE, "que")


# ============================================================ lengua: literatura española e hispanoamericana
# (obra, autor, movimiento o época, género, año aproximado)
OBRAS = [
    ("Niebla", "Miguel de Unamuno", "la generación del 98", "novela", 1914), ("San Manuel Bueno, mártir", "Miguel de Unamuno", "la generación del 98", "novela", 1931),
    ("Campos de Castilla", "Antonio Machado", "la generación del 98", "poesía", 1912), ("Soledades", "Antonio Machado", "el Modernismo", "poesía", 1903),
    ("El árbol de la ciencia", "Pío Baroja", "la generación del 98", "novela", 1911), ("La voluntad", "Azorín", "la generación del 98", "novela", 1902),
    ("Luces de bohemia", "Ramón María del Valle-Inclán", "el esperpento", "teatro", 1924), ("Sonatas", "Ramón María del Valle-Inclán", "el Modernismo", "novela", 1905),
    ("Platero y yo", "Juan Ramón Jiménez", "el novecentismo", "prosa poética", 1914), ("Diario de un poeta recién casado", "Juan Ramón Jiménez", "el novecentismo", "poesía", 1917),
    ("Azul", "Rubén Darío", "el Modernismo", "poesía", 1888), ("Prosas profanas", "Rubén Darío", "el Modernismo", "poesía", 1896),
    ("Romancero gitano", "Federico García Lorca", "la generación del 27", "poesía", 1928), ("Poeta en Nueva York", "Federico García Lorca", "la generación del 27", "poesía", 1930),
    ("La casa de Bernarda Alba", "Federico García Lorca", "la generación del 27", "teatro", 1936), ("Bodas de sangre", "Federico García Lorca", "la generación del 27", "teatro", 1933),
    ("Yerma", "Federico García Lorca", "la generación del 27", "teatro", 1934), ("Cántico", "Jorge Guillén", "la generación del 27", "poesía", 1928),
    ("La voz a ti debida", "Pedro Salinas", "la generación del 27", "poesía", 1933), ("Sobre los ángeles", "Rafael Alberti", "la generación del 27", "poesía", 1929),
    ("Marinero en tierra", "Rafael Alberti", "la generación del 27", "poesía", 1924), ("La destrucción o el amor", "Vicente Aleixandre", "la generación del 27", "poesía", 1935),
    ("Hijos de la ira", "Dámaso Alonso", "la poesía de posguerra", "poesía", 1944), ("El rayo que no cesa", "Miguel Hernández", "la generación del 36", "poesía", 1936),
    ("La familia de Pascual Duarte", "Camilo José Cela", "el tremendismo", "novela", 1942), ("La colmena", "Camilo José Cela", "el realismo social", "novela", 1951),
    ("Nada", "Carmen Laforet", "la novela existencial de posguerra", "novela", 1945), ("El camino", "Miguel Delibes", "la novela de posguerra", "novela", 1950),
    ("Los santos inocentes", "Miguel Delibes", "la novela desde 1975", "novela", 1981), ("Cinco horas con Mario", "Miguel Delibes", "la novela experimental", "novela", 1966),
    ("El Jarama", "Rafael Sánchez Ferlosio", "el realismo social", "novela", 1955), ("Tiempo de silencio", "Luis Martín-Santos", "la novela experimental", "novela", 1962),
    ("Señas de identidad", "Juan Goytisolo", "la novela experimental", "novela", 1966), ("La verdad sobre el caso Savolta", "Eduardo Mendoza", "la novela desde 1975", "novela", 1975),
    ("Historia de una escalera", "Antonio Buero Vallejo", "el teatro de posguerra", "teatro", 1949), ("El tragaluz", "Antonio Buero Vallejo", "el teatro de posguerra", "teatro", 1967),
    ("Tres sombreros de copa", "Miguel Mihura", "el teatro del humor", "teatro", 1952), ("Escuadra hacia la muerte", "Alfonso Sastre", "el teatro de posguerra", "teatro", 1953),
    ("¡Ay, Carmela!", "José Sanchis Sinisterra", "el teatro desde 1975", "teatro", 1986), ("Los intereses creados", "Jacinto Benavente", "el teatro de comienzos del siglo XX", "teatro", 1907),
    ("Veinte poemas de amor y una canción desesperada", "Pablo Neruda", "la poesía hispanoamericana", "poesía", 1924), ("Canto general", "Pablo Neruda", "la poesía hispanoamericana", "poesía", 1950),
    ("Trilce", "César Vallejo", "las vanguardias", "poesía", 1922), ("Ficciones", "Jorge Luis Borges", "la narrativa hispanoamericana", "cuento", 1944),
    ("El Aleph", "Jorge Luis Borges", "la narrativa hispanoamericana", "cuento", 1949), ("Pedro Páramo", "Juan Rulfo", "la nueva narrativa hispanoamericana", "novela", 1955),
    ("Cien años de soledad", "Gabriel García Márquez", "el realismo mágico", "novela", 1967), ("Crónica de una muerte anunciada", "Gabriel García Márquez", "el realismo mágico", "novela", 1981),
    ("La ciudad y los perros", "Mario Vargas Llosa", "el boom", "novela", 1963), ("Rayuela", "Julio Cortázar", "el boom", "novela", 1963),
    ("La muerte de Artemio Cruz", "Carlos Fuentes", "el boom", "novela", 1962), ("La casa de los espíritus", "Isabel Allende", "el posboom", "novela", 1982),
    ("Desolación", "Gabriela Mistral", "la poesía hispanoamericana", "poesía", 1922), ("Altazor", "Vicente Huidobro", "el creacionismo", "poesía", 1931),
    ("Greguerías", "Ramón Gómez de la Serna", "las vanguardias", "prosa", 1917),
    ("Pido la paz y la palabra", "Blas de Otero", "la poesía social", "poesía", 1955), ("Arde el mar", "Pere Gimferrer", "los novísimos", "poesía", 1966),
    ("Poemas de la consumación", "Vicente Aleixandre", "la generación del 27", "poesía", 1968), ("Un mundo para Julius", "Alfredo Bryce Echenique", "el posboom", "novela", 1970),
]
GEN27 = sorted({a for _, a, m, _, _ in OBRAS if m == "la generación del 27"})


def _lit(R, rows, focus):
    o, a, mv, g, y = R.choice(rows)
    k = R.choice(focus)
    if k == "autor":
        w = sorted({x[1] for x in OBRAS if x[1] != a})
        return it("¿Quién escribió «%s»?" % o, a, R.sample(w, 3), "«%s» (%d) es una obra de %s (%s)." % (o, y, a, mv))
    if k == "obra":
        w = sorted({x[0] for x in OBRAS if x[1] != a})
        return it("¿Cuál de estas obras escribió %s?" % a, "«%s»" % o, ["«%s»" % x for x in R.sample(w, 3)], "%s escribió «%s» (%d)." % (a, o, y))
    if k == "mov":
        w = sorted({x[2] for x in OBRAS if x[2] != mv})
        return it("¿A qué movimiento o época pertenece «%s», de %s?" % (o, a), mv, R.sample(w, 3), "«%s» (%d), de %s, pertenece a %s." % (o, y, a, mv))
    if k == "gen":
        w = sorted({x[3] for x in OBRAS if x[3] != g})
        return it("¿A qué género pertenece «%s», de %s?" % (o, a), g, R.sample(w, 3), "«%s» es %s." % (o, {"poesía": "un libro de poesía", "teatro": "una obra de teatro", "novela": "una novela", "cuento": "un libro de cuentos", "prosa poética": "una obra en prosa poética", "prosa": "una obra en prosa"}[g]))
    if k == "orden":
        xs = R.sample(rows, 4)
        if len({x[4] for x in xs}) < 4:
            return None
        a_ = min(xs, key=lambda x: x[4])
        return it("¿Cuál de estas obras se publicó antes?", "«%s»" % a_[0], ["«%s»" % x[0] for x in xs if x is not a_],
                  "Orden: %s." % "; ".join("«%s» (%d)" % (x[0], x[4]) for x in sorted(xs, key=lambda x: x[4])))
    ws = sorted({x[1] for x in OBRAS if x[2] != "la generación del 27" and x[1] not in GEN27 and x[4] > 1900})
    g27 = R.choice(GEN27)
    return it("¿Cuál de estos autores pertenece a la generación del 27?", g27, R.sample(ws, 3), "%s es un autor de la generación del 27." % g27)


def lit_maker(pred, focus=("autor", "obra", "mov", "gen", "orden")):
    rows = [x for x in OBRAS if pred(x)]
    return lambda R, lv: _lit(R, rows, focus)


MAKERS["l_poesia"] = lit_maker(lambda x: x[3] == "poesía", ("autor", "obra", "mov", "orden", "g27"))
MAKERS["l_novela"] = lit_maker(lambda x: x[3] == "novela" and "hispanoamericana" not in x[2] and x[2] not in ("el boom", "el posboom", "el realismo mágico"))
MAKERS["l_teatro"] = lit_maker(lambda x: x[3] == "teatro")
MAKERS["l_hispano"] = lit_maker(lambda x: x[1] in ("Pablo Neruda", "César Vallejo", "Jorge Luis Borges", "Juan Rulfo", "Gabriel García Márquez", "Mario Vargas Llosa", "Julio Cortázar",
                                                   "Carlos Fuentes", "Isabel Allende", "Gabriela Mistral", "Vicente Huidobro", "Rubén Darío", "Alfredo Bryce Echenique"))
MAKERS["l_todo"] = lit_maker(lambda x: True)


# ============================================================ lengua: léxico, ortografía y comentario
def _len_wrap(fn):
    def f(R, lv):
        import es_len_gen
        return getattr(es_len_gen, fn)(R)
    return f


for _n in ("classify", "tonic_syl", "why_tilde", "needs_tilde"):
    MAKERS["l_" + _n] = _len_wrap(_n)

grouper("l_lex", {
    "las palabras compuestas": ["sacacorchos", "paraguas", "bocacalle", "agridulce", "pelirrojo", "hispanoamericano", "rompeolas", "sordomudo", "parabrisas", "altavoz"],
    "las palabras derivadas": ["panadería", "deshacer", "florero", "releer", "librería", "inmoral", "zapatero", "prehistoria", "arbolito", "felicidad"],
    "las palabras parasintéticas": ["entristecer", "aterrizar", "embarcar", "enrojecer", "picapedrero", "quinceañero", "endulzar", "aterrorizar"],
    "las palabras simples": ["mar", "sol", "casa", "árbol", "libro", "verde", "reloj", "camino"]},
    {"los sinónimos de «rápido»": ["veloz", "raudo", "ligero", "presto"], "los sinónimos de «bonito»": ["hermoso", "bello", "precioso", "lindo"],
     "los sinónimos de «antiguo»": ["viejo", "arcaico", "vetusto", "añejo"], "los sinónimos de «enfado»": ["enojo", "irritación", "cólera", "ira"]},
    {"los hipónimos de «flor»": ["la rosa", "el clavel", "la margarita", "el tulipán", "la amapola"], "los hipónimos de «mueble»": ["la silla", "la mesa", "el armario", "la estantería"],
     "los hipónimos de «instrumento musical»": ["el violín", "la guitarra", "el piano", "la flauta"], "los hipónimos de «ave»": ["el gorrión", "el águila", "la paloma", "la cigüeña"]},
    {"los préstamos del árabe": ["almohada", "aceite", "azúcar", "alcalde", "ojalá", "aldea"], "los préstamos del inglés": ["fútbol", "líder", "bistec", "sándwich", "chárter"],
     "los préstamos del francés": ["chaqueta", "jardín", "hotel", "garaje", "bulevar"], "los cultismos del latín": ["currículum", "ultimátum", "déficit", "quórum"]})
grouper("l_texto", {
    "los conectores de adición": ["además", "asimismo", "también", "por otra parte", "encima"],
    "los conectores de oposición": ["sin embargo", "no obstante", "en cambio", "por el contrario", "aun así"],
    "los conectores de causa": ["porque", "ya que", "puesto que", "dado que"],
    "los conectores de consecuencia": ["por tanto", "por consiguiente", "así pues", "en consecuencia", "de ahí que"],
    "los conectores de reformulación": ["es decir", "o sea", "en otras palabras", "esto es"],
    "los conectores de conclusión": ["en conclusión", "en resumen", "en definitiva", "en suma"]},
    {"los argumentos de autoridad": ["Según la OMS, dormir poco perjudica la salud.", "Como afirmó Einstein, la imaginación es más importante que el conocimiento.",
                                     "Los expertos de la UNESCO recomiendan leer a diario."],
     "los argumentos de datos o estadísticos": ["El 70 % de los jóvenes usa el móvil antes de dormir.", "Las ventas de libros subieron un 12 % el último año.",
                                                "Tres de cada cuatro españoles reciclan el vidrio."],
     "los argumentos por ejemplificación": ["Por ejemplo, en Finlandia los alumnos tienen pocos deberes.", "Pensemos en el caso de Japón, que recicla casi todo.",
                                            "Un ejemplo claro es el tranvía de mi ciudad."],
     "los argumentos por analogía": ["Igual que un coche necesita gasolina, el cerebro necesita descanso.", "Como una planta sin agua, una lengua sin hablantes se marchita.",
                                     "Leer es al pensamiento lo que el ejercicio es al cuerpo."],
     "los argumentos ad hominem": ["No le hagáis caso: ni siquiera terminó la carrera.", "¿Qué va a saber de economía alguien que viste así?"]},
    {"los mecanismos de cohesión léxica": ["la repetición de una palabra", "la sinonimia", "la hiperonimia", "los campos semánticos"],
     "los mecanismos de cohesión gramatical": ["la anáfora con pronombres", "la catáfora", "la elipsis", "la deixis"]},
    {"los textos con función apelativa": ["Compra ya tu entrada.", "Por favor, cierra la puerta.", "¿Vienes al cine esta tarde?", "No pises el césped."],
     "los textos con función expresiva": ["¡Qué alegría verte!", "Estoy agotado.", "¡Ay, cuánto te echo de menos!", "Me encanta este lugar."],
     "los textos con función referencial": ["El agua hierve a 100 °C.", "Madrid es la capital de España.", "El tren sale a las nueve.", "La reunión será en el aula 3."],
     "los textos con función metalingüística": ["«Casa» es un sustantivo.", "«Lápiz» lleva tilde por ser llana.", "La palabra «sol» tiene una sílaba."],
     "los textos con función fática": ["¿Me oyes bien?", "Hola, ¿qué tal?", "Bueno, pues nada…", "¿Sigues ahí?"]})

grouper("l_aut", {
    "la generación del 98": ["Miguel de Unamuno", "Pío Baroja", "Azorín", "Ramiro de Maeztu", "Ángel Ganivet"],
    "la generación del 27": ["Federico García Lorca", "Rafael Alberti", "Jorge Guillén", "Pedro Salinas", "Luis Cernuda", "Vicente Aleixandre", "Gerardo Diego", "Emilio Prados"],
    "la poesía de los años 50": ["Jaime Gil de Biedma", "Ángel González", "José Agustín Goytisolo", "Claudio Rodríguez", "José Ángel Valente"],
    "los novísimos": ["Pere Gimferrer", "Félix de Azúa", "Guillermo Carnero", "Leopoldo María Panero", "Manuel Vázquez Montalbán"],
    "el boom hispanoamericano": ["Gabriel García Márquez", "Mario Vargas Llosa", "Julio Cortázar", "Carlos Fuentes"],
    "el novecentismo": ["Juan Ramón Jiménez", "José Ortega y Gasset", "Gabriel Miró", "Ramón Pérez de Ayala"]},
    {"los novelistas del realismo social": ["Ignacio Aldecoa", "Rafael Sánchez Ferlosio", "Carmen Martín Gaite", "Jesús Fernández Santos", "Juan García Hortelano"],
     "los dramaturgos de la posguerra": ["Antonio Buero Vallejo", "Alfonso Sastre", "Miguel Mihura", "Enrique Jardiel Poncela"],
     "los poetas del Modernismo": ["Rubén Darío", "Manuel Machado", "Salvador Rueda", "Francisco Villaespesa"],
     "los poetas sociales": ["Blas de Otero", "Gabriel Celaya", "José Hierro"]})
grouper("l_obr", {
    "las obras de teatro de Lorca": ["«La casa de Bernarda Alba»", "«Bodas de sangre»", "«Yerma»", "«Doña Rosita la soltera»", "«Mariana Pineda»"],
    "los libros de poemas de Lorca": ["«Romancero gitano»", "«Poeta en Nueva York»", "«Poema del cante jondo»", "«Diván del Tamarit»"],
    "las novelas de Unamuno": ["«Niebla»", "«San Manuel Bueno, mártir»", "«Abel Sánchez»", "«La tía Tula»"],
    "las novelas de Delibes": ["«El camino»", "«Cinco horas con Mario»", "«Los santos inocentes»", "«La sombra del ciprés es alargada»", "«Las ratas»"],
    "las novelas de Cela": ["«La familia de Pascual Duarte»", "«La colmena»", "«Viaje a la Alcarria»", "«San Camilo, 1936»"],
    "las obras de Buero Vallejo": ["«Historia de una escalera»", "«El tragaluz»", "«En la ardiente oscuridad»", "«La fundación»"]},
    {"las novelas de García Márquez": ["«Cien años de soledad»", "«Crónica de una muerte anunciada»", "«El amor en los tiempos del cólera»", "«El coronel no tiene quien le escriba»"],
     "las novelas de Vargas Llosa": ["«La ciudad y los perros»", "«La casa verde»", "«Conversación en La Catedral»", "«La fiesta del Chivo»"],
     "los libros de Borges": ["«Ficciones»", "«El Aleph»", "«El hacedor»", "«Historia universal de la infamia»"],
     "los libros de Neruda": ["«Veinte poemas de amor y una canción desesperada»", "«Canto general»", "«Residencia en la tierra»", "«Odas elementales»"]},
    {"las obras de Antonio Machado": ["«Campos de Castilla»", "«Soledades»", "«Nuevas canciones»"],
     "las obras de Valle-Inclán": ["«Luces de bohemia»", "«Sonatas»", "«Divinas palabras»", "«Tirano Banderas»"],
     "las obras de Juan Ramón Jiménez": ["«Platero y yo»", "«Diario de un poeta recién casado»", "«Eternidades»", "«Piedra y cielo»"],
     "las obras de Rafael Alberti": ["«Marinero en tierra»", "«Sobre los ángeles»", "«Cal y canto»"]})


# ============================================================ ecología
@mk("b_eco_calc")
def b_eco_calc(R, lv):
    return b_eco(R, lv, "calc")


@mk("b_eco")
def b_eco(R, lv, k=None):
    k = k or R.choice(["rel", "rel", "niv", "ciclo", "imp", "tf"])
    if k == "rel":
        return tab(R, [("el mutualismo", "las dos especies se benefician"), ("el comensalismo", "una especie se beneficia y la otra no se ve afectada"),
                       ("el parasitismo", "una especie vive a costa de otra y la perjudica"), ("la depredación", "una especie caza y se come a otra"),
                       ("la competencia", "dos especies usan el mismo recurso escaso"), ("la simbiosis", "relación íntima y duradera con beneficio mutuo")],
                   "¿Qué ocurre en %s?", "¿Cómo se llama la relación en la que %s?", "%s: %s.")
    if k == "niv":
        return tab(R, [("los productores", "fabrican materia orgánica mediante fotosíntesis"), ("los consumidores primarios", "se alimentan de productores"),
                       ("los consumidores secundarios", "se alimentan de herbívoros"), ("los descomponedores", "transforman la materia orgánica muerta en inorgánica"),
                       ("los consumidores terciarios", "se alimentan de carnívoros")],
                   "¿Qué hacen %s?", "¿Qué nivel trófico %s?", "%s: %s.")
    if k == "ciclo":
        return tab(R, [("la fotosíntesis", "retira CO₂ de la atmósfera"), ("la respiración", "devuelve CO₂ a la atmósfera"), ("la fijación del nitrógeno", "convierte el N₂ en compuestos que usan las plantas"),
                       ("la desnitrificación", "devuelve N₂ a la atmósfera"), ("la combustión de combustibles fósiles", "libera CO₂ que estaba almacenado"),
                       ("la evapotranspiración", "devuelve vapor de agua a la atmósfera")],
                   "¿Qué papel tiene %s en los ciclos de la materia?", "¿Qué proceso %s?", "%s: %s.")
    if k == "imp":
        return tab(R, [("el efecto invernadero intensificado", "aumento de la temperatura media del planeta"), ("la lluvia ácida", "daña bosques y acidifica lagos"),
                       ("la eutrofización", "exceso de nutrientes que agota el oxígeno del agua"), ("la deforestación", "pérdida de hábitat y de biodiversidad"),
                       ("las especies invasoras", "desplazan a las especies nativas"), ("la destrucción de la capa de ozono", "más radiación ultravioleta llega a la superficie")],
                   "¿Qué consecuencia tiene %s?", "¿Qué problema ambiental produce esta consecuencia: %s?", "%s: %s.")
    if k == "calc":
        t = R.choice(("diez", "diez", "dens", "crec", "crec"))
        if t == "diez":
            e0 = R.choice([1000, 5000, 10000, 20000, 50000, 80000])
            n = R.randint(2, 3)
            v = e0 / 10 ** n
            nivel = {2: "los consumidores secundarios", 3: "los consumidores terciarios"}[n]
            return nq("Los productores de un ecosistema fijan %s kJ. Si a cada nivel trófico pasa el 10 %%, ¿cuánta energía llega a %s?" % (_mil(e0), nivel), v,
                      [e0 / 10 ** (n - 1), e0 / 10 ** (n + 1), e0 * 0.9 ** n], "kJ",
                      "Cada paso conserva el 10 %%: %s · 0,1^%d = %s kJ." % (_mil(e0), n, _mil(v)))
        if t == "dens":
            a, ha = R.randint(20, 900), R.choice([2, 4, 5, 10, 20])
            return nq("En %d ha de bosque se han contado %d árboles de una especie. ¿Cuál es su densidad de población?" % (ha, a), a / ha, [a * ha, ha / a, a / ha * 10], "árboles/ha",
                      "Densidad = individuos / superficie = %d / %d = %s árboles/ha." % (a, ha, _mil(a / ha)))
        n0, r, t2 = R.choice([100, 200, 500, 1000]), R.choice([2, 3]), R.randint(2, 4)
        return nq("Una población de bacterias de %d individuos se multiplica por %d cada hora. ¿Cuántos individuos habrá después de %d horas?" % (n0, r, t2), n0 * r ** t2,
                  [n0 * r * t2, n0 * r ** (t2 - 1), n0 + r * t2], "", "N = %d · %d^%d = %s." % (n0, r, t2, _mil(n0 * r ** t2)))
    return tf(R, ["En una cadena trófica la energía se pierde en cada nivel.", "Los descomponedores cierran el ciclo de la materia.",
                  "La materia se recicla en el ecosistema y la energía no.", "Una red trófica está formada por varias cadenas tróficas relacionadas."],
              [("La energía se recicla en el ecosistema.", "la energía fluye y se pierde como calor; lo que se recicla es la materia."),
               ("Los herbívoros son productores.", "son consumidores primarios."),
               ("En cada nivel trófico pasa a nivel siguiente el 90 % de la energía.", "pasa aproximadamente el 10 %."),
               ("El comensalismo perjudica a las dos especies.", "una se beneficia y la otra no se ve afectada.")],
              "los ecosistemas")


def _mil(x):
    if abs(x - round(x)) < 1e-9:
        x = int(round(x))
        s = "{:,}".format(x).replace(",", " ")
        return s if x >= 10000 else str(x)
    return ("%g" % x).replace(".", ",")


grouper("g_eco", {
    "los productores": ["el fitoplancton", "las algas", "el pino", "la hierba", "las cianobacterias"],
    "los consumidores primarios": ["el conejo", "el saltamontes", "la vaca", "el zooplancton", "el ciervo"],
    "los consumidores secundarios": ["el zorro", "la rana", "la araña", "el pez que come zooplancton"],
    "los descomponedores": ["los hongos del suelo", "las bacterias del suelo", "las lombrices de tierra"]},
    {"los gases de efecto invernadero": ["el dióxido de carbono", "el metano", "el óxido nitroso", "el vapor de agua"],
     "las fuentes de energía renovables": ["la energía solar", "la energía eólica", "la energía hidráulica", "la energía geotérmica"],
     "los combustibles fósiles": ["el carbón", "el petróleo", "el gas natural"]},
    {"los biomas terrestres": ["la selva tropical", "el desierto", "la tundra", "la sabana", "el bosque templado"],
     "los ecosistemas acuáticos": ["el arrecife de coral", "el manglar", "el estuario", "el lago", "el humedal"]})
