# -*- coding: utf-8 -*-
"""Esercizi propri per it_exam.py (tipo x): MAKERS[nome] = f(R, lv) → item.
p_* fisica (seconda prova della maturità), l_* letteratura italiana (prima prova), g_* grammatica (wrapper di it_ita_gen, INVALSI)."""
import math
from it_sci import it, num as _num, nq as _nq, NB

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


def nq(q, ans, wrongs, unit, e, d=3):
    return _nq(q, _r(ans, d), [_r(w, d) for w in wrongs if w is not None], unit, e, d)


def u(x, unit, d=3):
    return num(x, d) + NB + unit


def tab(R, rows, fwd, back, efmt):
    """rows = [(termine, descrizione)]: nei due sensi"""
    k, v = R.choice(rows)
    efmt_ = efmt
    efmt = lambda a: (efmt_ % a)[0].upper() + (efmt_ % a)[1:]
    if R.random() < 0.5:
        w = sorted({b for a, b in rows if b != v})
        return it(fwd % k, v, R.sample(w, 3), efmt((k, v))) if len(w) >= 3 else None
    w = sorted({a for a, b in rows if a != k})
    return it(back % v, k, R.sample(w, 3), efmt((k, v))) if len(w) >= 3 else None


G = 9.8
GT = "(g = 9,8 m/s²)"


# ============================================================ fisica: meccanica
@mk("p_cin")
def p_cin(R, lv):
    k = R.choice(["vm", "conv", "acc", "unif", "spazio", "caduta", "vcaduta", "circ", "orizz"])
    if k == "vm":
        s = R.choice([120, 150, 180, 240, 300, 360, 450, 600, 720, 900, 1200, 1500])
        t = R.choice([10, 12, 15, 20, 25, 30, 40, 50, 60])
        v = s / t
        return nq("Un ciclista percorre %s m in %s s. Qual è la sua velocità media?" % (num(s), num(t)), v, [s * t, t / s, v * 3.6], "m/s",
                  "v = Δs / Δt = %s / %s = <b>%s m/s</b>." % (num(s), num(t), num(v)))
    if k == "conv":
        v = R.choice([18, 27, 36, 45, 54, 72, 90, 108, 126, 144])
        a = v / 3.6
        return nq("Un’auto viaggia a %s km/h. Quanto vale la sua velocità in m/s?" % num(v), a, [v * 3.6, v / 60, v / 1000], "m/s",
                  "Per passare da km/h a m/s si divide per 3,6: %s / 3,6 = <b>%s m/s</b>." % (num(v), num(a)))
    if k == "acc":
        v0 = R.choice([0, 2, 4, 5, 6, 10])
        v1 = v0 + R.choice([6, 8, 10, 12, 15, 18, 20, 24])
        t = R.choice([2, 3, 4, 5, 6, 8])
        a = (v1 - v0) / t
        return nq("Un corpo passa da %s m/s a %s m/s in %s s con accelerazione costante. Quanto vale l’accelerazione?" % (num(v0), num(v1), num(t)), a,
                  [v1 / t if v0 else None, (v1 + v0) / t, (v1 - v0) * t, t / (v1 - v0), (v1 - v0) / t ** 2], "m/s²",
                  "a = Δv / Δt = (%s − %s) / %s = <b>%s m/s²</b>." % (num(v1), num(v0), num(t), num(a)))
    if k == "unif":
        v0, a, t = R.choice([0, 2, 3, 5, 8, 10]), R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4]), R.choice([2, 3, 4, 5, 6, 8, 10])
        v = v0 + a * t
        return nq("Un carrello parte con velocità %s m/s e accelera di %s m/s² per %s s. Che velocità raggiunge?" % (num(v0), num(a), num(t)), v,
                  [a * t if v0 else None, v0 + a * t * t, v0 + a / t, v0 + 0.5 * a * t * t, v0 * a * t], "m/s",
                  "v = v₀ + a t = %s + %s · %s = <b>%s m/s</b>." % (num(v0), num(a), num(t), num(v)))
    if k == "spazio":
        v0, a, t = R.choice([0, 2, 4, 5]), R.choice([1, 2, 3, 4, 5]), R.choice([2, 3, 4, 5, 6, 8, 10])
        s = v0 * t + 0.5 * a * t * t
        return nq("Un corpo parte con velocità %s m/s e ha accelerazione costante %s m/s². Quanta strada percorre in %s s?" % (num(v0), num(a), num(t)), s,
                  [v0 * t + a * t * t, v0 * t + 0.5 * a * t, (v0 + a * t) * t, 0.5 * a * t * t if v0 else v0 + a * t], "m",
                  "s = v₀ t + ½ a t² = %s · %s + ½ · %s · %s² = <b>%s m</b>." % (num(v0), num(t), num(a), num(t), num(s)))
    if k == "caduta":
        h = R.choice([5, 10, 20, 30, 45, 50, 80, 100, 125, 180])
        t = math.sqrt(2 * h / G)
        return nq("Un sasso cade da fermo da un’altezza di %s m. Quanto tempo impiega a toccare terra? %s" % (num(h), GT), t,
                  [2 * h / G, math.sqrt(h / G), h / G, math.sqrt(2 * h * G)], "s",
                  "h = ½ g t² → t = √(2h / g) = √(2 · %s / 9,8) = <b>%s s</b>." % (num(h), num(t)))
    if k == "vcaduta":
        h = R.choice([2, 5, 10, 15, 20, 30, 45, 60, 80, 100])
        v = math.sqrt(2 * G * h)
        return nq("Con quale velocità arriva a terra un oggetto lasciato cadere da %s m di altezza? (attrito trascurabile, g = 9,8 m/s²)" % num(h), v,
                  [2 * G * h, G * h, math.sqrt(G * h), math.sqrt(2 * h / G)], "m/s",
                  "v = √(2 g h) = √(2 · 9,8 · %s) = <b>%s m/s</b>." % (num(h), num(v)))
    if k == "circ":
        r, T = R.choice([0.5, 1, 2, 3, 5, 10, 20]), R.choice([0.5, 1, 2, 4, 5, 10])
        v = 2 * math.pi * r / T
        if R.random() < 0.5:
            return nq("Un punto percorre una circonferenza di raggio %s m in moto circolare uniforme con periodo %s s. Qual è la sua velocità?" % (num(r), num(T)), v,
                      [math.pi * r / T, 2 * math.pi * r * T, r / T, 2 * math.pi / T], "m/s",
                      "v = 2πr / T = 2π · %s / %s = <b>%s m/s</b>." % (num(r), num(T), num(v)))
        ac = v * v / r
        return nq("Un corpo si muove su una circonferenza di raggio %s m alla velocità costante di %s m/s. Quanto vale l’accelerazione centripeta?" % (num(r), num(v)), ac,
                  [v / r, v * r, v * v * r, 2 * v / r], "m/s²", "a = v² / r = %s² / %s = <b>%s m/s²</b>." % (num(v), num(r), num(ac)))
    v0, h = R.choice([2, 3, 4, 5, 6, 8, 10, 12]), R.choice([5, 10, 20, 45, 80])
    t = math.sqrt(2 * h / G)
    x = v0 * t
    return nq("Una pallina rotola giù da un tavolo alto %s m con velocità orizzontale %s m/s. A che distanza dal tavolo tocca terra? %s" % (num(h), num(v0), GT), x,
              [v0 * 2 * h / G, v0 * math.sqrt(h / G), v0 * h, t], "m",
              "Il tempo di caduta è t = √(2h/g) = %s s; in orizzontale x = v₀ t = %s · %s = <b>%s m</b>." % (num(t), num(v0), num(t), num(x)))


@mk("p_din")
def p_din(R, lv):
    k = R.choice(["F", "a", "P", "att", "molla", "x", "incl", "cent", "mom", "ris"])
    if k == "F":
        m, a = R.choice([2, 4, 5, 8, 10, 12, 15, 20, 25, 50]), R.choice([0.5, 1.5, 2, 2.5, 3, 4, 6])
        return nq("Quale forza risultante serve per dare a un corpo di %s kg un’accelerazione di %s m/s²?" % (num(m), num(a)), m * a, [m / a, a / m, m * a * G, m + a], "N",
                  "Secondo principio: F = m a = %s · %s = <b>%s N</b>." % (num(m), num(a), num(m * a)))
    if k == "a":
        m, F = R.choice([2, 4, 5, 8, 10, 20, 25, 40]), R.choice([10, 12, 20, 30, 40, 50, 60, 80, 100])
        return nq("Una forza risultante di %s N agisce su un corpo di %s kg. Quanto vale l’accelerazione?" % (num(F), num(m)), F / m, [F * m, m / F, F / (m * G), F - m], "m/s²",
                  "a = F / m = %s / %s = <b>%s m/s²</b>." % (num(F), num(m), num(F / m)))
    if k == "P":
        m = R.choice([0.5, 1.2, 2, 3.5, 5, 12, 25, 40, 55, 70])
        return nq("Quanto pesa sulla Terra un corpo di massa %s kg? %s" % (num(m), GT), m * G, [m, m / G, m * 10 * G, G / m], "N",
                  "Il peso è una forza: P = m g = %s · 9,8 = <b>%s N</b>. La massa resta %s kg." % (num(m), num(m * G), num(m)))
    if k == "att":
        m, mu = R.choice([2, 5, 10, 20, 30, 50]), R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
        F = mu * m * G
        return nq("Un baule di %s kg è trascinato su un pavimento orizzontale con coefficiente di attrito dinamico %s. Quanto vale la forza di attrito? %s" % (num(m), num(mu), GT), F,
                  [mu * m, m * G, m * G / mu, mu * G], "N",
                  "F<sub>a</sub> = μ m g = %s · %s · 9,8 = <b>%s N</b>." % (num(mu), num(m), num(F)))
    if k == "molla":
        kk, x = R.choice([50, 100, 150, 200, 250, 400, 500]), R.choice([0.02, 0.04, 0.05, 0.08, 0.1, 0.12, 0.2])
        return nq("Una molla di costante elastica %s N/m è allungata di %s m. Quanto vale la forza elastica?" % (num(kk), num(x)), kk * x, [kk / x, x / kk, kk * x * x, 0.5 * kk * x * x], "N",
                  "Legge di Hooke: F = k x = %s · %s = <b>%s N</b>." % (num(kk), num(x), num(kk * x)))
    if k == "x":
        kk, F = R.choice([50, 100, 200, 250, 400, 500]), R.choice([2, 5, 8, 10, 20, 25, 40])
        return nq("Di quanto si allunga una molla di costante %s N/m tirata da una forza di %s N?" % (num(kk), num(F)), F / kk, [F * kk, kk / F, F / kk * 100], "m",
                  "x = F / k = %s / %s = <b>%s m</b>." % (num(F), num(kk), num(F / kk)))
    if k == "incl":
        ang, s = R.choice([(30, 0.5), (45, math.sqrt(2) / 2), (60, math.sqrt(3) / 2)])
        a = G * s
        return nq("Un blocco scivola senza attrito lungo un piano inclinato di %d°. Qual è la sua accelerazione? %s" % (ang, GT), a,
                  [G * math.cos(math.radians(ang)) if ang != 45 else G * 0.5, G, G / s, G * math.tan(math.radians(ang)) if ang != 45 else 2 * G], "m/s²",
                  "Lungo il piano agisce la componente del peso m g sen α: a = g sen %d° = <b>%s m/s²</b>." % (ang, num(a)))
    if k == "cent":
        m, v, r = R.choice([0.2, 0.5, 1, 2, 5, 800, 1000, 1200]), R.choice([2, 4, 5, 10, 15, 20]), R.choice([0.5, 1, 2, 5, 20, 50, 100])
        F = m * v * v / r
        return nq("Un corpo di %s kg percorre una curva di raggio %s m a %s m/s. Quale forza centripeta agisce su di esso?" % (num(m), num(r), num(v)), F,
                  [m * v / r, m * v * v * r, v * v / r, m * v * v], "N", "F = m v² / r = %s · %s² / %s = <b>%s N</b>." % (num(m), num(v), num(r), num(F)))
    if k == "mom":
        F, b = R.choice([10, 20, 25, 40, 50, 80, 120]), R.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 1.5])
        return nq("Una forza di %s N agisce perpendicolarmente a un braccio di %s m. Quanto vale il momento della forza?" % (num(F), num(b)), F * b, [F / b, b / F, F + b], "N·m",
                  "M = F · b = %s · %s = <b>%s N·m</b>." % (num(F), num(b), num(F * b)))
    a, b = R.choice([3, 5, 6, 8, 9, 12, 15]), R.choice([4, 12, 8, 6, 12, 16, 20])
    r = math.hypot(a, b)
    return nq("Su un corpo agiscono due forze perpendicolari di %s N e %s N. Quanto vale la forza risultante?" % (num(a), num(b)), r, [a + b, abs(b - a), a * b, (a + b) / 2], "N",
              "Forze perpendicolari: R = √(F₁² + F₂²) = √(%s² + %s²) = <b>%s N</b>." % (num(a), num(b), num(r)))


@mk("p_energia")
def p_energia(R, lv):
    k = R.choice(["L", "Lang", "Ec", "Ep", "cons", "P", "el", "rend"])
    if k == "L":
        F, s = R.choice([10, 20, 25, 40, 50, 80, 100, 150]), R.choice([2, 3, 4, 5, 8, 10, 12, 20])
        return nq("Una forza costante di %s N sposta un carrello di %s m nella sua stessa direzione. Quanto lavoro compie?" % (num(F), num(s)), F * s, [F / s, s / F, F + s, 0.5 * F * s], "J",
                  "L = F · s = %s · %s = <b>%s J</b>." % (num(F), num(s), num(F * s)))
    if k == "Lang":
        F, s = R.choice([20, 40, 50, 80, 100]), R.choice([2, 4, 5, 10])
        return nq("Una forza di %s N tira una slitta per %s m formando un angolo di 60° con lo spostamento. Quanto lavoro compie?" % (num(F), num(s)), F * s * 0.5,
                  [F * s, F * s * math.sqrt(3) / 2, F * s * 2, F / s], "J", "L = F s cos 60° = %s · %s · 0,5 = <b>%s J</b>." % (num(F), num(s), num(F * s * 0.5)))
    if k == "Ec":
        m, v = R.choice([0.5, 1, 2, 4, 5, 10, 60, 80, 1000]), R.choice([2, 3, 4, 5, 6, 10, 20])
        E = 0.5 * m * v * v
        return nq("Quanta energia cinetica ha un corpo di %s kg che si muove a %s m/s?" % (num(m), num(v)), E, [m * v * v, 0.5 * m * v, m * v, 0.25 * m * v * v], "J",
                  "E<sub>c</sub> = ½ m v² = ½ · %s · %s² = <b>%s J</b>." % (num(m), num(v), num(E)))
    if k == "Ep":
        m, h = R.choice([0.5, 1, 2, 5, 10, 20, 50, 70]), R.choice([1.5, 2, 3, 5, 8, 10, 20, 30])
        E = m * G * h
        return nq("Di quanto aumenta l’energia potenziale gravitazionale di un corpo di %s kg sollevato di %s m? %s" % (num(m), num(h), GT), E, [m * h, 0.5 * m * G * h, m * G / h, G * h], "J",
                  "ΔU = m g h = %s · 9,8 · %s = <b>%s J</b>." % (num(m), num(h), num(E)))
    if k == "cons":
        h = R.choice([1.25, 2.5, 5, 10, 20, 31.25, 45])
        v = math.sqrt(2 * G * h)
        return nq("Un carrello parte da fermo dalla cima di una rampa alta %s m e scende senza attriti. Con che velocità arriva in fondo? %s" % (num(h), GT), v,
                  [G * h, 2 * G * h, math.sqrt(G * h), math.sqrt(h)], "m/s",
                  "Conservazione dell’energia: m g h = ½ m v² → v = √(2 g h) = <b>%s m/s</b>. La massa non conta." % num(v))
    if k == "P":
        L, t = R.choice([600, 1200, 1500, 2400, 3000, 6000, 9000, 12000]), R.choice([2, 3, 4, 5, 6, 10, 12, 20, 30, 60])
        return nq("Un motore compie un lavoro di %s J in %s s. Qual è la sua potenza media?" % (num(L), num(t)), L / t, [L * t, t / L, L / (t * 60)], "W",
                  "P = L / t = %s / %s = <b>%s W</b>." % (num(L), num(t), num(L / t)))
    if k == "el":
        kk, x = R.choice([100, 200, 400, 500, 800, 1000]), R.choice([0.05, 0.1, 0.15, 0.2, 0.3])
        E = 0.5 * kk * x * x
        return nq("Quanta energia potenziale elastica ha una molla di costante %s N/m compressa di %s m?" % (num(kk), num(x)), E, [kk * x * x, kk * x, 0.5 * kk * x], "J",
                  "U = ½ k x² = ½ · %s · %s² = <b>%s J</b>." % (num(kk), num(x), num(E)))
    Ei, Eu = R.choice([(200, 150), (500, 300), (1000, 250), (800, 600), (400, 100), (2000, 700), (1200, 900)])
    e = Eu / Ei * 100
    return nq("Un dispositivo assorbe %s J e restituisce %s J di energia utile. Qual è il suo rendimento?" % (num(Ei), num(Eu)), e, [Ei / Eu * 100, (Ei - Eu) / Ei * 100, Eu / Ei], "%",
              "η = E<sub>utile</sub> / E<sub>assorbita</sub> = %s / %s = <b>%s %%</b>." % (num(Eu), num(Ei), num(e)))


@mk("p_urti")
def p_urti(R, lv):
    k = R.choice(["p", "anel", "imp", "F", "rinc", "el"])
    if k == "p":
        m, v = R.choice([0.15, 0.4, 2, 5, 60, 75, 1200]), R.choice([2, 3, 4, 5, 8, 10, 20, 25])
        return nq("Qual è il modulo della quantità di moto di un corpo di %s kg che si muove a %s m/s?" % (num(m), num(v)), m * v, [m / v, 0.5 * m * v * v, m * v * v, m + v], "kg·m/s",
                  "p = m v = %s · %s = <b>%s kg·m/s</b>." % (num(m), num(v), num(m * v)))
    if k == "anel":
        m1, m2, v1 = R.choice([1, 2, 3, 4, 5, 1000, 1500]), R.choice([1, 2, 3, 4, 6, 500, 1000]), R.choice([2, 4, 6, 8, 10, 12, 15])
        v = m1 * v1 / (m1 + m2)
        return nq("Un carrello di %s kg a %s m/s urta un carrello fermo di %s kg e i due restano attaccati. Con che velocità si muovono insieme?" % (num(m1), num(v1), num(m2)), v,
                  [v1 / 2, m2 * v1 / (m1 + m2), v1, m1 * v1 / m2], "m/s",
                  "Si conserva la quantità di moto: m₁ v₁ = (m₁ + m₂) v → v = %s · %s / %s = <b>%s m/s</b>." % (num(m1), num(v1), num(m1 + m2), num(v)))
    if k == "imp":
        F, t = R.choice([50, 100, 200, 300, 500, 1000, 2000]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        return nq("Una forza media di %s N agisce su una palla per %s s. Quanto vale l’impulso?" % (num(F), num(t)), F * t, [F / t, t / F, F * t * t], "N·s",
                  "I = F Δt = %s · %s = <b>%s N·s</b>, uguale alla variazione della quantità di moto." % (num(F), num(t), num(F * t)))
    if k == "F":
        m, v, t = R.choice([0.05, 0.1, 0.15, 0.4, 0.45]), R.choice([10, 20, 25, 30, 40]), R.choice([0.01, 0.02, 0.05, 0.1])
        F = m * v / t
        return nq("Una palla di %s kg, inizialmente ferma, viene calciata e parte a %s m/s; il contatto dura %s s. Qual è la forza media?" % (num(m), num(v), num(t)), F,
                  [m * v * t, m * v, v / t, 0.5 * m * v * v / t], "N", "F = Δp / Δt = %s · %s / %s = <b>%s N</b>." % (num(m), num(v), num(t), num(F)))
    if k == "rinc":
        mf, mp, vp = R.choice([2, 3, 4, 5, 6]), R.choice([0.01, 0.02, 0.05]), R.choice([200, 300, 400, 500])
        v = mp * vp / mf
        return nq("Un fucile di %s kg spara un proiettile di %s kg a %s m/s. Con quale velocità rincula il fucile?" % (num(mf), num(mp), num(vp)), v,
                  [vp, mf * vp / mp, mp * vp, vp / mf], "m/s",
                  "Prima dello sparo p = 0, quindi m<sub>f</sub> v<sub>f</sub> = m<sub>p</sub> v<sub>p</sub> → v<sub>f</sub> = %s · %s / %s = <b>%s m/s</b>." % (num(mp), num(vp), num(mf), num(v)))
    v = R.choice([2, 3, 4, 5, 6, 8])
    return it("Due palle da biliardo di uguale massa: la prima a %s m/s urta frontalmente e in modo elastico la seconda, ferma. Che cosa succede?" % num(v),
              "La prima si ferma e la seconda parte a %s m/s" % num(v),
              ["Entrambe proseguono a %s m/s" % num(v / 2), "La prima rimbalza indietro a %s m/s" % num(v), "Restano attaccate e proseguono a %s m/s" % num(v / 2)],
              "Nell’urto elastico tra masse uguali si conservano quantità di moto ed energia cinetica: le velocità si scambiano.")


@mk("p_grav")
def p_grav(R, lv):
    k = R.choice(["F", "dist", "kep", "g", "v"])
    if k == "F":
        m1, m2, r = R.choice([50, 60, 70, 80, 100, 1000]), R.choice([50, 60, 70, 80, 100, 1000]), R.choice([0.5, 1, 2, 5, 10])
        F = 6.67e-11 * m1 * m2 / r ** 2
        return nq("Quanto vale la forza gravitazionale tra due corpi di %s kg e %s kg posti a %s m di distanza? (G = 6,67 × 10⁻¹¹ N·m²/kg²)" % (num(m1), num(m2), num(r)), F,
                  [6.67e-11 * m1 * m2 / r, 6.67e-11 * m1 * m2 * r ** 2, 6.67e-11 * (m1 + m2) / r ** 2], "N",
                  "F = G m₁ m₂ / r² = <b>%s N</b>: una forza piccolissima." % num(F))
    if k == "dist":
        n = R.choice([2, 3, 4, 5, 10])
        a = "1/%d" % (n * n)
        return it("Se la distanza tra due masse diventa %d volte più grande, la forza gravitazionale diventa…" % n, a + " di quella iniziale",
                  ["1/%d di quella iniziale" % n, "%d volte più grande" % n, "%d volte più grande" % (n * n)],
                  "F è inversamente proporzionale al quadrato della distanza: (1/%d)² = %s." % (n, a))
    if k == "kep":
        n, t = R.choice([(4, 8), (9, 27), (16, 64), (25, 125)])
        return it("Secondo la terza legge di Keplero, se il semiasse maggiore dell’orbita di un pianeta è %d volte quello di un altro, il periodo è…" % n, "%d volte" % t,
                  ["%d volte" % n, "%d volte" % (n * n), "%d volte" % int(math.sqrt(n))], "T² ∝ a³: T ∝ a<sup>3/2</sup> = %d<sup>3/2</sup> = %d." % (n, t))
    if k == "g":
        n = R.choice([2, 3, 4])
        P = R.choice([600, 700, 800, 900])
        return nq("Un astronauta pesa %s N sulla superficie terrestre. Quanto peserebbe a una distanza dal centro della Terra pari a %d raggi terrestri?" % (num(P), n), P / (n * n),
                  [P / n, P, P * n * n, P - P / n], "N", "Il peso varia come 1/r²: %s / %d² = <b>%s N</b>." % (num(P), n, num(P / (n * n))))
    r = R.choice([6.6e6, 7.0e6, 8.0e6, 1.0e7, 2.0e7, 4.2e7])
    v = math.sqrt(6.67e-11 * 5.97e24 / r)
    return nq("Con quale velocità si muove un satellite su un’orbita circolare di raggio %s m intorno alla Terra? (G M<sub>T</sub> = 3,98 × 10¹⁴ m³/s²)" % num(r), v,
              [6.67e-11 * 5.97e24 / r, math.sqrt(6.67e-11 * 5.97e24 / r ** 2), 2 * v], "m/s", "v = √(G M / r) = <b>%s m/s</b>." % num(v))


# ============================================================ fisica: fluidi e termodinamica
@mk("p_fluidi")
def p_fluidi(R, lv):
    k = R.choice(["p", "stev", "arch", "dens", "tot", "pascal"])
    if k == "p":
        F, S = R.choice([50, 100, 120, 200, 300, 500, 600, 800, 1000, 1500, 2000]), R.choice([0.01, 0.02, 0.04, 0.05, 0.1, 0.2, 0.25, 0.5, 0.8])
        return nq("Una forza di %s N agisce perpendicolarmente su una superficie di %s m². Quanto vale la pressione?" % (num(F), num(S)), F / S, [F * S, S / F, F / S / 1000], "Pa",
                  "p = F / S = %s / %s = <b>%s Pa</b>." % (num(F), num(S), num(F / S)))
    if k == "stev":
        h = R.choice([0.5, 1, 1.5, 2, 3, 4, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50, 100])
        p = 1000 * G * h
        return nq("Di quanto aumenta la pressione scendendo di %s m sott’acqua? (ρ = 1000 kg/m³, g = 9,8 m/s²)" % num(h), p, [1000 * h, G * h, 1000 * G / h], "Pa",
                  "Legge di Stevino: Δp = ρ g h = 1000 · 9,8 · %s = <b>%s Pa</b>." % (num(h), num(p)))
    if k == "arch":
        V = R.choice([0.0005, 0.001, 0.0015, 0.002, 0.003, 0.004, 0.005, 0.008, 0.01, 0.02, 0.05, 0.1])
        F = 1000 * G * V
        return nq("Quale spinta di Archimede riceve un oggetto di volume %s m³ completamente immerso in acqua? (ρ = 1000 kg/m³, g = 9,8 m/s²)" % num(V), F, [1000 * V, G * V, F * 1000], "N",
                  "S = ρ g V = 1000 · 9,8 · %s = <b>%s N</b>: il peso dell’acqua spostata." % (num(V), num(F)))
    if k == "dens":
        m, V = R.choice([(540, 200), (790, 100), (1130, 100), (2700, 1000), (19.3, 1), (890, 1000), (920, 1000), (7.8, 1)])
        return nq("Un oggetto ha massa %s g e volume %s cm³. Qual è la sua densità?" % (num(m), num(V)), m / V, [V / m, m * V, m / V * 10], "g/cm³",
                  "ρ = m / V = %s / %s = <b>%s g/cm³</b>." % (num(m), num(V), num(m / V)))
    if k == "tot":
        h = R.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100])
        p = 101300 + 1000 * G * h
        return nq("Qual è la pressione totale a %s m di profondità in acqua, sapendo che la pressione atmosferica è 101 300 Pa? (ρ = 1000 kg/m³, g = 9,8 m/s²)" % num(h), p,
                  [1000 * G * h, 101300, 101300 * h], "Pa", "p = p<sub>0</sub> + ρ g h = 101 300 + %s = <b>%s Pa</b>." % (num(1000 * G * h), num(p)))
    S1, S2, F1 = R.choice([(0.01, 0.5), (0.02, 1), (0.05, 2), (0.01, 0.2), (0.004, 0.2), (0.02, 0.4), (0.01, 1), (0.05, 1)]) + (R.choice([20, 50, 80, 100, 150, 200, 300]),)
    F2 = F1 * S2 / S1
    return nq("In un torchio idraulico si spinge con %s N su un pistone di %s m². Quale forza si ottiene sul pistone di %s m²?" % (num(F1), num(S1), num(S2)), F2,
              [F1 * S1 / S2, F1, F1 * S2], "N", "Principio di Pascal: F₂ = F₁ · S₂ / S₁ = <b>%s N</b>." % num(F2))


@mk("p_calore")
def p_calore(R, lv):
    k = R.choice(["Q", "dT", "K", "dil", "lat", "eq"])
    if k == "Q":
        m, dT = R.choice([0.2, 0.5, 1, 1.5, 2, 3, 5]), R.choice([5, 10, 15, 20, 25, 40, 50, 80])
        Q = m * 4186 * dT
        return nq("Quanto calore serve per scaldare %s kg di acqua di %s °C? (c = 4186 J/(kg·°C))" % (num(m), num(dT)), Q, [m * dT, 4186 * dT, m * 4186 / dT, Q / 1000], "J",
                  "Q = m c ΔT = %s · 4186 · %s = <b>%s J</b>." % (num(m), num(dT), num(Q)))
    if k == "dT":
        m, Q, c = R.choice([1, 2, 5]), R.choice([9000, 18000, 45000, 90000]), R.choice([(900, "alluminio"), (450, "ferro"), (385, "rame")])
        dT = Q / (m * c[0])
        return nq("A %s kg di %s (c = %s J/(kg·°C)) si forniscono %s J. Di quanto aumenta la temperatura?" % (num(m), c[1], num(c[0]), num(Q)), dT,
                  [Q * m * c[0], Q / c[0], Q * m / c[0], m * c[0] / Q], "°C", "ΔT = Q / (m c) = <b>%s °C</b>." % num(dT))
    if k == "K":
        t = R.choice([-50, -40, -20, -10, 0, 10, 15, 20, 25, 30, 37, 50, 80, 100, 127, 150, 227, 300])
        return nq("Quanto vale in kelvin la temperatura di %s °C?" % num(t), t + 273, [t - 273, t + 373, t + 173, 273 - t], "K",
                  "T = t + 273 = <b>%s K</b>." % num(t + 273))
    if k == "dil":
        L0, dT = R.choice([10, 20, 50, 100, 200]), R.choice([20, 30, 40, 50])
        lam = 1.2e-5
        dL = lam * L0 * dT
        return nq("Una sbarra d’acciaio lunga %s m (λ = 1,2 × 10⁻⁵ °C⁻¹) si scalda di %s °C. Di quanto si allunga?" % (num(L0), num(dT)), dL,
                  [lam * L0, lam * dT, dL * 1000, L0 + dL], "m", "ΔL = λ L₀ ΔT = 1,2 × 10⁻⁵ · %s · %s = <b>%s m</b>." % (num(L0), num(dT), num(dL)))
    if k == "lat":
        m = R.choice([0.1, 0.2, 0.5, 1, 2])
        Q = m * 334000
        return nq("Quanto calore serve per fondere %s kg di ghiaccio a 0 °C? (calore latente di fusione 3,34 × 10⁵ J/kg)" % num(m), Q, [334000 / m, m * 4186, 334000], "J",
                  "Q = m L<sub>f</sub> = %s · 3,34 × 10⁵ = <b>%s J</b>; la temperatura resta 0 °C." % (num(m), num(Q)))
    m1, t1, m2, t2 = R.choice([1, 2, 3]), R.choice([80, 70, 60, 90]), R.choice([1, 2, 3]), R.choice([10, 20, 30])
    te = (m1 * t1 + m2 * t2) / (m1 + m2)
    return nq("Si mescolano %s kg di acqua a %s °C e %s kg di acqua a %s °C. Qual è la temperatura di equilibrio (nessuna dispersione)?" % (num(m1), num(t1), num(m2), num(t2)), te,
              [(t1 + t2) / 2 if m1 != m2 else None, t1 - t2, (m1 * t2 + m2 * t1) / (m1 + m2), t1 + t2], "°C",
              "t<sub>e</sub> = (m₁ t₁ + m₂ t₂) / (m₁ + m₂) = <b>%s °C</b>." % num(te))


@mk("p_gas")
def p_gas(R, lv):
    k = R.choice(["iso", "bar", "cor", "pv", "n"])
    if k == "iso":
        p1, V1, f = R.choice([100, 150, 200, 300]), R.choice([2, 3, 4, 6, 10]), R.choice([2, 3, 4, 0.5])
        V2 = V1 * f
        p2 = p1 * V1 / V2
        return nq("Un gas a temperatura costante occupa %s L a %s kPa. Quale pressione ha se il volume diventa %s L?" % (num(V1), num(p1), num(V2)), p2,
                  [p1 * V2 / V1, p1, p1 * V1 * V2], "kPa", "Legge di Boyle: p₁ V₁ = p₂ V₂ → p₂ = %s · %s / %s = <b>%s kPa</b>." % (num(p1), num(V1), num(V2), num(p2)))
    if k == "bar":
        t1, t2, V1 = R.choice([(27, 127), (27, 327), (0, 273), (127, 327), (-73, 127), (27, 177)]) + (R.choice([2, 3, 4, 6, 9]),)
        V2 = V1 * (t2 + 273) / (t1 + 273)
        return nq("Un gas a pressione costante occupa %s L a %s °C. Che volume occupa a %s °C?" % (num(V1), num(t1), num(t2)), V2,
                  [V1 * t2 / t1 if t1 else V1 * 2, V1, V1 * (t1 + 273) / (t2 + 273)], "L",
                  "Legge di Gay-Lussac con le temperature in kelvin: V₂ = V₁ · T₂ / T₁ = %s · %s / %s = <b>%s L</b>." % (num(V1), num(t2 + 273), num(t1 + 273), num(V2)))
    if k == "cor":
        p1, T1, T2 = R.choice([100, 200, 300]), R.choice([300, 250, 400]), R.choice([600, 450, 500, 750, 900])
        p2 = p1 * T2 / T1
        return nq("Un gas in un recipiente rigido è a %s kPa e %s K. Quale pressione raggiunge a %s K?" % (num(p1), num(T1), num(T2)), p2, [p1 * T1 / T2, p1, p1 * (T2 - T1)], "kPa",
                  "Volume costante: p/T costante → p₂ = %s · %s / %s = <b>%s kPa</b>." % (num(p1), num(T2), num(T1), num(p2)))
    if k == "pv":
        n, T, V = R.choice([0.5, 1, 2, 3]), R.choice([273, 300, 350, 400]), R.choice([0.01, 0.02, 0.025, 0.05])
        p = n * 8.31 * T / V
        return nq("Quanta pressione esercitano %s mol di gas perfetto a %s K in un volume di %s m³? (R = 8,31 J/(mol·K))" % (num(n), num(T), num(V)), p,
                  [n * 8.31 * T * V, n * T / V, 8.31 * T / V], "Pa", "p = n R T / V = <b>%s Pa</b>." % num(p))
    p, V, T = R.choice([100000, 200000, 101300]), R.choice([0.01, 0.02, 0.0224, 0.05]), R.choice([273, 300])
    n = p * V / (8.31 * T)
    return nq("Quante moli di gas ci sono in %s m³ alla pressione di %s Pa e alla temperatura di %s K? (R = 8,31 J/(mol·K))" % (num(V), num(p), num(T)), n,
              [p * V * 8.31 * T, p * V / T, 8.31 * T / (p * V)], "mol", "n = p V / (R T) = <b>%s mol</b>." % num(n))


@mk("p_termo")
def p_termo(R, lv):
    k = R.choice(["dU", "eta", "carnot", "Qc", "Lp"])
    if k == "dU":
        Q, L = R.choice([300, 500, 800, 1000, 1200, 1500, 2000, 2500, 3000, 4000]), R.choice([100, 150, 200, 250, 300, 400, 600, 900])
        return nq("Un gas assorbe %s J di calore e compie un lavoro di %s J. Di quanto varia la sua energia interna?" % (num(Q), num(L)), Q - L, [Q + L, L - Q, Q, Q * L], "J",
                  "Primo principio: ΔU = Q − L = %s − %s = <b>%s J</b>." % (num(Q), num(L), num(Q - L)))
    if k == "eta":
        Qa, L = R.choice([(1000, 250), (2000, 600), (5000, 1500), (800, 200), (1200, 480), (3000, 900)])
        return nq("Una macchina termica assorbe %s J dalla sorgente calda e produce %s J di lavoro. Qual è il suo rendimento?" % (num(Qa), num(L)), L / Qa * 100,
                  [Qa / L * 100, (Qa - L) / Qa * 100, L / (Qa - L) * 100], "%", "η = L / Q<sub>a</sub> = %s / %s = <b>%s %%</b>." % (num(L), num(Qa), num(L / Qa * 100)))
    if k == "carnot":
        tc, tf = R.choice([(327, 27), (227, 27), (527, 127), (127, 27), (427, 127), (227, -23)])
        e = (1 - (tf + 273) / (tc + 273)) * 100
        return nq("Qual è il rendimento massimo di una macchina termica che lavora tra %s °C e %s °C?" % (num(tc), num(tf)), e,
                  [(1 - tf / tc) * 100 if tf > 0 else 150, (tf + 273) / (tc + 273) * 100, (tc - tf) / 100 * 100 if tc - tf < 100 else 90], "%",
                  "Carnot, con le temperature in kelvin: η = 1 − T<sub>f</sub>/T<sub>c</sub> = 1 − %s/%s = <b>%s %%</b>." % (num(tf + 273), num(tc + 273), num(e)))
    if k == "Qc":
        Qa, L = R.choice([(1000, 300), (2500, 1000), (4000, 1500), (600, 150), (1500, 600), (2000, 500), (3000, 1200), (5000, 1000), (800, 360), (1200, 300)])
        return nq("Una macchina termica assorbe %s J e compie %s J di lavoro. Quanto calore cede alla sorgente fredda?" % (num(Qa), num(L)), Qa - L, [Qa + L, L, Qa], "J",
                  "Q<sub>c</sub> = Q<sub>a</sub> − L = <b>%s J</b>." % num(Qa - L))
    p, V1, V2 = R.choice([100000, 120000, 150000, 200000, 250000, 300000]), R.choice([0.01, 0.015, 0.02, 0.03]), R.choice([0.04, 0.05, 0.06, 0.08, 0.1])
    L = p * (V2 - V1)
    return nq("Un gas si espande a pressione costante di %s Pa da %s m³ a %s m³. Quanto lavoro compie?" % (num(p), num(V1), num(V2)), L, [p * V2, p * V1, p / (V2 - V1)], "J",
              "Isobara: L = p ΔV = %s · (%s − %s) = <b>%s J</b>." % (num(p), num(V2), num(V1), num(L)))


# ============================================================ fisica: onde e ottica
@mk("p_onde")
def p_onde(R, lv):
    k = R.choice(["v", "lam", "T", "n", "lente", "ingr", "doppler", "snell"])
    if k == "v":
        lam, f = R.choice([0.2, 0.25, 0.5, 0.8, 1.2, 1.5, 2, 2.5, 3, 4, 6]), R.choice([2, 4, 5, 8, 10, 20, 25, 50, 100, 200])
        return nq("Un’onda ha lunghezza d’onda %s m e frequenza %s Hz. Qual è la sua velocità?" % (num(lam), num(f)), lam * f, [lam / f, f / lam, lam * f * 2], "m/s",
                  "v = λ f = %s · %s = <b>%s m/s</b>." % (num(lam), num(f), num(lam * f)))
    if k == "lam":
        f = R.choice([20, 50, 85, 100, 170, 200, 250, 340, 400, 440, 500, 680, 800, 1000, 1360, 1700, 2000, 3400, 5000])
        return nq("Qual è la lunghezza d’onda di un suono di %s Hz nell’aria? (v = 340 m/s)" % num(f), 340 / f, [340 * f, f / 340, 340 / f * 2], "m",
                  "λ = v / f = 340 / %s = <b>%s m</b>." % (num(f), num(340 / f)))
    if k == "T":
        f = R.choice([2, 4, 5, 10, 20, 25, 50, 100, 200, 500])
        return nq("Qual è il periodo di un’onda di frequenza %s Hz?" % num(f), 1 / f, [f, 2 * math.pi / f, f / 60], "s", "T = 1 / f = 1 / %s = <b>%s s</b>." % (num(f), num(1 / f)))
    if k == "n":
        n = R.choice([1.2, 1.25, 1.31, 1.33, 1.36, 1.44, 1.5, 1.52, 1.6, 1.65, 1.8, 2.42])
        v = 3e8 / n
        return nq("Un mezzo ha indice di rifrazione %s. Quanto vale la velocità della luce in quel mezzo? (c = 3,00 × 10⁸ m/s)" % num(n), v, [3e8 * n, 3e8, n / 3e8], "m/s",
                  "v = c / n = 3,00 × 10⁸ / %s = <b>%s m/s</b>." % (num(n), num(v)))
    if k in ("lente", "ingr"):
        f, p = R.choice([(10, 15), (10, 20), (10, 30), (20, 30), (20, 60), (15, 20), (15, 30), (12, 24), (5, 10), (20, 40)])
        q = 1 / (1 / f - 1 / p)
        if k == "lente":
            return nq("Un oggetto è posto a %s cm da una lente convergente di distanza focale %s cm. A che distanza dalla lente si forma l’immagine?" % (num(p), num(f)), q,
                      [1 / (1 / f + 1 / p), p - f, p + f, f * p], "cm", "1/f = 1/p + 1/q → 1/q = 1/%s − 1/%s → q = <b>%s cm</b>." % (num(f), num(p), num(q)))
        G_ = q / p
        return nq("Una lente convergente di focale %s cm forma l’immagine di un oggetto posto a %s cm alla distanza di %s cm. Qual è l’ingrandimento?" % (num(f), num(p), num(q)), G_,
                  [p / q, q * p, q / f], "", "G = q / p = %s / %s = <b>%s</b>." % (num(q), num(p), num(G_)))
    if k == "doppler":
        f, vs = R.choice([300, 400, 440, 500, 600, 680, 800, 900, 1000, 1200]), R.choice([10, 15, 17, 20, 25, 30, 34, 40])
        fp = f * 340 / (340 - vs)
        return nq("Un’ambulanza con sirena di %s Hz si avvicina a %s m/s a un osservatore fermo. Che frequenza sente l’osservatore? (v<sub>suono</sub> = 340 m/s)" % (num(f), num(vs)), fp,
                  [f * 340 / (340 + vs), f, f * (340 + vs) / 340], "Hz", "Sorgente in avvicinamento: f′ = f · v / (v − v<sub>s</sub>) = <b>%s Hz</b>, più acuta." % num(fp))
    n2, s1 = R.choice([1.25, 1.33, 1.5, 1.6, 2, 2.42]), R.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
    s2 = s1 / n2
    return nq("Un raggio passa dall’aria (n = 1) a un mezzo con n = %s; il seno dell’angolo di incidenza è %s. Quanto vale il seno dell’angolo di rifrazione?" % (num(n2), num(s1)), s2,
              [s1 * n2, n2 / s1, s1], "", "Snell: n₁ sen i = n₂ sen r → sen r = %s / %s = <b>%s</b>." % (num(s1), num(n2), num(s2)))


# ============================================================ fisica: elettromagnetismo
@mk("p_elet")
def p_elet(R, lv):
    k = R.choice(["coul", "E", "ohm", "I", "P", "serie", "par", "cond", "UC", "lav", "kwh"])
    if k == "coul":
        q1, q2, r = R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4, 6]), R.choice([0.1, 0.2, 0.3, 0.5, 1])
        F = 8.99e9 * q1 * 1e-6 * q2 * 1e-6 / r ** 2
        return nq("Quanto vale la forza tra due cariche di %s μC e %s μC poste a %s m nel vuoto? (k = 8,99 × 10⁹ N·m²/C²)" % (num(q1), num(q2), num(r)), F,
                  [8.99e9 * q1 * q2 * 1e-12 / r, F * 1e6, 8.99e9 * q1 * q2 / r ** 2], "N", "F = k q₁ q₂ / r² = <b>%s N</b>." % num(F))
    if k == "E":
        F, q = R.choice([0.02, 0.05, 0.1, 0.4, 0.6]), R.choice([2e-6, 4e-6, 5e-6, 1e-5])
        return nq("Su una carica di prova di %s C agisce una forza di %s N. Quanto vale l’intensità del campo elettrico?" % (num(q), num(F)), F / q, [F * q, q / F, F / q / 1000], "N/C",
                  "E = F / q = <b>%s N/C</b>." % num(F / q))
    if k == "ohm":
        Rr, I = R.choice([4, 10, 12, 20, 47, 100, 220]), R.choice([0.1, 0.2, 0.5, 1, 1.5, 2])
        return nq("In un resistore di %s Ω scorre una corrente di %s A. Quanto vale la differenza di potenziale ai suoi capi?" % (num(Rr), num(I)), Rr * I, [Rr / I, I / Rr, Rr * I * I], "V",
                  "Prima legge di Ohm: V = R I = %s · %s = <b>%s V</b>." % (num(Rr), num(I), num(Rr * I)))
    if k == "I":
        V, Rr = R.choice([4.5, 6, 9, 12, 24, 230]), R.choice([2, 3, 4, 6, 10, 20, 46])
        return nq("Un generatore di %s V alimenta un resistore di %s Ω. Che corrente scorre?" % (num(V), num(Rr)), V / Rr, [V * Rr, Rr / V, V / Rr / 1000], "A",
                  "I = V / R = %s / %s = <b>%s A</b>." % (num(V), num(Rr), num(V / Rr)))
    if k == "P":
        V, I = R.choice([6, 12, 24, 230]), R.choice([0.5, 1, 2, 3, 4, 5, 10])
        return nq("Un apparecchio funziona a %s V e assorbe %s A. Qual è la sua potenza?" % (num(V), num(I)), V * I, [V / I, I / V, V * I * I], "W",
                  "P = V I = %s · %s = <b>%s W</b>." % (num(V), num(I), num(V * I)))
    if k == "serie":
        rs = R.sample([2, 3, 4, 5, 6, 8, 10, 12, 15, 20], R.choice([2, 3]))
        t = sum(rs)
        return nq("Quanto vale la resistenza equivalente di %s collegati in serie?" % " e ".join(u(x, "Ω") for x in rs), t,
                  [1 / sum(1 / x for x in rs), t / len(rs), max(rs)], "Ω", "In serie le resistenze si sommano: <b>%s Ω</b>." % num(t))
    if k == "par":
        a, b = R.choice([(6, 3), (4, 4), (12, 6), (10, 10), (20, 5), (6, 12), (8, 8), (30, 15), (12, 4)])
        p = a * b / (a + b)
        return nq("Quanto vale la resistenza equivalente di %s e %s collegati in parallelo?" % (u(a, "Ω"), u(b, "Ω")), p, [a + b, (a + b) / 2, a * b], "Ω",
                  "In parallelo: 1/R = 1/%s + 1/%s → R = %s · %s / (%s + %s) = <b>%s Ω</b>, minore della più piccola." % (num(a), num(b), num(a), num(b), num(a), num(b), num(p)))
    if k == "cond":
        C, V = R.choice([1e-6, 2e-6, 4.7e-6, 1e-5, 2.2e-5, 1e-4]), R.choice([5, 6, 9, 12, 24, 100])
        return nq("Un condensatore di capacità %s F è collegato a %s V. Quanta carica accumula?" % (num(C), num(V)), C * V, [C / V, V / C, 0.5 * C * V * V], "C",
                  "Q = C V = <b>%s C</b>." % num(C * V))
    if k == "UC":
        C, V = R.choice([1e-6, 2e-6, 1e-5, 1e-4, 1e-3]), R.choice([10, 12, 20, 50, 100])
        E = 0.5 * C * V * V
        return nq("Quanta energia è immagazzinata in un condensatore di %s F carico a %s V?" % (num(C), num(V)), E, [C * V * V, C * V, 0.5 * C * V], "J",
                  "U = ½ C V² = <b>%s J</b>." % num(E))
    if k == "lav":
        q, dV = R.choice([1e-6, 2e-6, 5e-6, 1e-5, 1.6e-19]), R.choice([10, 50, 100, 220, 1000])
        return nq("Quanto lavoro compie il campo elettrico su una carica di %s C che attraversa una differenza di potenziale di %s V?" % (num(q), num(dV)), q * dV, [q / dV, dV / q, q * dV * dV], "J",
                  "L = q ΔV = <b>%s J</b>." % num(q * dV))
    P, h, c = R.choice([60, 100, 500, 1000, 1500, 2000, 2500]), R.choice([2, 3, 4, 5, 10]), R.choice([0.25, 0.3, 0.2])
    E = P * h / 1000
    return nq("Un apparecchio da %s W resta acceso %s ore. Quanta energia consuma in kWh?" % (num(P), num(h)), E, [P * h, P / h / 1000, P * h * 3600], "kWh",
              "E = P t = %s kW · %s h = <b>%s kWh</b>." % (num(P / 1000), num(h), num(E)))


@mk("p_magn")
def p_magn(R, lv):
    k = R.choice(["lor", "filo", "BIL", "flusso", "fem", "trasf", "raggio"])
    if k == "lor":
        q, v, B = 1.6e-19, R.choice([1e5, 2e5, 5e5, 1e6, 3e6]), R.choice([0.1, 0.2, 0.5, 1, 2])
        return nq("Un protone (q = 1,6 × 10⁻¹⁹ C) entra con velocità %s m/s perpendicolare a un campo magnetico di %s T. Quanto vale la forza di Lorentz?" % (num(v), num(B)), q * v * B,
                  [q * v / B, v * B, q * B], "N", "F = q v B = <b>%s N</b>." % num(q * v * B))
    if k == "filo":
        I, r = R.choice([1, 2, 5, 10, 20, 50]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2])
        B = 2e-7 * I / r
        return nq("Quanto vale il campo magnetico a %s m da un filo rettilineo percorso da %s A? (μ₀ = 4π × 10⁻⁷ T·m/A)" % (num(r), num(I)), B, [2e-7 * I * r, 4e-7 * math.pi * I, 2e-7 * I / r ** 2], "T",
                  "Biot-Savart: B = μ₀ I / (2π r) = <b>%s T</b>." % num(B))
    if k == "BIL":
        B, I, L = R.choice([0.1, 0.2, 0.5, 0.8]), R.choice([2, 3, 5, 10]), R.choice([0.1, 0.2, 0.25, 0.5])
        return nq("Un filo lungo %s m, percorso da %s A, è perpendicolare a un campo di %s T. Quale forza agisce sul filo?" % (num(L), num(I), num(B)), B * I * L,
                  [B * I / L, B * L / I, I * L], "N", "F = B I L = %s · %s · %s = <b>%s N</b>." % (num(B), num(I), num(L), num(B * I * L)))
    if k == "flusso":
        B, S = R.choice([0.1, 0.2, 0.4, 0.5, 1.2]), R.choice([0.01, 0.02, 0.05, 0.1, 0.25])
        return nq("Una spira di area %s m² è perpendicolare a un campo magnetico uniforme di %s T. Quanto vale il flusso magnetico?" % (num(S), num(B)), B * S, [B / S, S / B, 0.5 * B * S], "Wb",
                  "Φ = B S cos 0° = <b>%s Wb</b>." % num(B * S))
    if k == "fem":
        dPhi, dt = R.choice([0.02, 0.05, 0.1, 0.2, 0.5]), R.choice([0.01, 0.02, 0.05, 0.1, 0.2])
        N = R.choice([1, 10, 50, 100])
        e = N * dPhi / dt
        return nq("Il flusso attraverso una bobina di %d spire varia di %s Wb in %s s. Quanto vale la f.e.m. indotta media?" % (N, num(dPhi), num(dt)), e,
                  [dPhi / dt if N > 1 else dPhi * dt, N * dPhi * dt, dt / dPhi * N], "V", "Faraday-Neumann: |ε| = N ΔΦ / Δt = <b>%s V</b>." % num(e))
    if k == "trasf":
        V1, N1, N2 = R.choice([230, 120, 12]), R.choice([100, 200, 500, 1000]), R.choice([50, 100, 2000, 4000, 20])
        V2 = V1 * N2 / N1
        return nq("Un trasformatore ha %d spire al primario e %d al secondario. Se al primario ci sono %s V, quanti volt ci sono al secondario?" % (N1, N2, num(V1)), V2,
                  [V1 * N1 / N2, V1, V1 * N2], "V", "V₂ / V₁ = N₂ / N₁ → V₂ = %s · %d / %d = <b>%s V</b>." % (num(V1), N2, N1, num(V2)))
    v, B = R.choice([1e5, 2e5, 5e5, 1e6]), R.choice([0.1, 0.2, 0.5, 1])
    r = 1.67e-27 * v / (1.6e-19 * B)
    return nq("Un protone (m = 1,67 × 10⁻²⁷ kg, q = 1,6 × 10⁻¹⁹ C) entra a %s m/s perpendicolarmente a un campo di %s T. Qual è il raggio della traiettoria?" % (num(v), num(B)), r,
              [1.6e-19 * B / (1.67e-27 * v), 1.67e-27 * v * v / (1.6e-19 * B), r * 1000], "m", "r = m v / (q B) = <b>%s m</b>." % num(r))


# ============================================================ fisica moderna
@mk("p_mod")
def p_mod(R, lv):
    k = R.choice(["gam", "dil", "contr", "Ef", "lam", "foto", "mc2", "dim", "bohr"])
    pairs = [(0.6, 1.25), (0.8, 5 / 3), (0.28, 25 / 24), (0.96, 25 / 7), (0.866, 2)]
    if k == "gam":
        b, g = R.choice(pairs)
        return nq("Quanto vale il fattore di Lorentz γ per un corpo che si muove a %s c?" % num(b), g, [1 / g, 1 + b, 1 / (1 - b)], "",
                  "γ = 1 / √(1 − β²) = 1 / √(1 − %s²) = <b>%s</b>." % (num(b), num(g)))
    if k == "dil":
        b, g = R.choice(pairs)
        t0 = R.choice([2, 3, 4, 6, 8, 10, 12])
        return nq("Un orologio su un’astronave a %s c misura un intervallo di %s s. Quanto dura l’intervallo per un osservatore a terra?" % (num(b), num(t0)), t0 * g,
                  [t0 / g, t0, t0 * b], "s", "Dilatazione dei tempi: Δt = γ Δt₀ = %s · %s = <b>%s s</b>." % (num(g), num(t0), num(t0 * g)))
    if k == "contr":
        b, g = R.choice(pairs)
        L0 = R.choice([10, 20, 50, 100, 150])
        return nq("Un’astronave lunga %s m a riposo viaggia a %s c. Quanto è lunga per un osservatore a terra?" % (num(L0), num(b)), L0 / g, [L0 * g, L0, L0 * b], "m",
                  "Contrazione delle lunghezze: L = L₀ / γ = %s / %s = <b>%s m</b>." % (num(L0), num(g), num(L0 / g)))
    if k == "Ef":
        f = R.choice([4e14, 5e14, 6e14, 7.5e14, 1e15, 3e15])
        E = 6.63e-34 * f
        return nq("Quanta energia trasporta un fotone di frequenza %s Hz? (h = 6,63 × 10⁻³⁴ J·s)" % num(f), E, [6.63e-34 / f, f / 6.63e-34, E * 1e3], "J", "E = h f = <b>%s J</b>." % num(E))
    if k == "lam":
        lam = R.choice([400e-9, 500e-9, 600e-9, 700e-9, 300e-9])
        E = 6.63e-34 * 3e8 / lam
        return nq("Quanta energia ha un fotone di lunghezza d’onda %s m? (h = 6,63 × 10⁻³⁴ J·s, c = 3,00 × 10⁸ m/s)" % num(lam), E, [6.63e-34 * lam / 3e8, 6.63e-34 / lam, E * 1000], "J",
                  "E = h c / λ = <b>%s J</b>: più corta la λ, più energia." % num(E))
    if k == "foto":
        hf, W = R.choice([(3.5, 2.3), (4.1, 2.3), (5.0, 4.3), (6.2, 4.7), (3.1, 2.1), (4.9, 2.9)])
        return nq("Una luce con fotoni da %s eV illumina un metallo con lavoro di estrazione %s eV. Qual è l’energia cinetica massima degli elettroni emessi?" % (num(hf), num(W)), hf - W,
                  [hf + W, W, hf], "eV", "Effetto fotoelettrico: K<sub>max</sub> = h f − W = %s − %s = <b>%s eV</b>." % (num(hf), num(W), num(hf - W)))
    if k == "mc2":
        m = R.choice([1e-3, 1e-6, 2e-3, 0.5e-3, 1e-9])
        E = m * 9e16
        return nq("Quanta energia corrisponde a una massa di %s kg? (c = 3,00 × 10⁸ m/s)" % num(m), E, [m * 3e8, m * 9e8, E / 2], "J", "E = m c² = %s · 9,00 × 10¹⁶ = <b>%s J</b>." % (num(m), num(E)))
    if k == "dim":
        N0, n = R.choice([800, 1000, 1600, 6400, 3200, 2000]), R.choice([2, 3, 4, 5])
        T = R.choice([2, 5, 8, 10, 30])
        return nq("Un campione contiene %s nuclei radioattivi con tempo di dimezzamento %s giorni. Quanti nuclei restano dopo %s giorni?" % (num(N0), num(T), num(n * T)), N0 / 2 ** n,
                  [N0 / (2 * n), N0 - N0 / 2 ** n, N0 / 2 ** (n - 1), N0 / n], "", "Dopo %d tempi di dimezzamento: N = N₀ / 2<sup>%d</sup> = <b>%s</b>." % (n, n, num(N0 / 2 ** n)))
    a, b = R.choice([(3, 2), (2, 1), (4, 2), (3, 1), (4, 1), (5, 2)])
    E = 13.6 * (1 / b ** 2 - 1 / a ** 2)
    return nq("Nell’atomo di idrogeno di Bohr (E<sub>n</sub> = −13,6 eV / n²), quanta energia ha il fotone emesso quando l’elettrone passa da n = %d a n = %d?" % (a, b), E,
              [13.6 / a ** 2, 13.6 / b ** 2, 13.6 * (1 / b - 1 / a)], "eV", "E = 13,6 (1/%d² − 1/%d²) = <b>%s eV</b>." % (b, a, num(E)))


UNITA = [("forza", "newton (N)"), ("energia", "joule (J)"), ("potenza", "watt (W)"), ("pressione", "pascal (Pa)"), ("carica elettrica", "coulomb (C)"),
         ("differenza di potenziale", "volt (V)"), ("resistenza elettrica", "ohm (Ω)"), ("intensità di corrente", "ampere (A)"), ("frequenza", "hertz (Hz)"),
         ("campo magnetico", "tesla (T)"), ("flusso magnetico", "weber (Wb)"), ("capacità elettrica", "farad (F)"), ("temperatura assoluta", "kelvin (K)"),
         ("quantità di sostanza", "mole (mol)"), ("massa", "chilogrammo (kg)"), ("tempo", "secondo (s)"), ("induttanza", "henry (H)"), ("lunghezza", "metro (m)")]
LEGGI = [("Legge di Hooke", "F = k x"), ("Secondo principio della dinamica", "F = m a"), ("Legge di Ohm", "V = R I"), ("Legge di Coulomb", "F = k q₁ q₂ / r²"),
         ("Legge di Stevino", "p = p₀ + ρ g h"), ("Legge di Boyle", "p V = costante"), ("Equazione di stato dei gas perfetti", "p V = n R T"),
         ("Primo principio della termodinamica", "ΔU = Q − L"), ("Legge di Faraday-Neumann", "ε = −ΔΦ / Δt"), ("Relazione di Einstein massa-energia", "E = m c²"),
         ("Energia del fotone (Planck)", "E = h f"), ("Legge di Snell", "n₁ sen i = n₂ sen r"), ("Gravitazione universale", "F = G m₁ m₂ / r²"),
         ("Spinta di Archimede", "S = ρ g V"), ("Equazione delle lenti sottili", "1/f = 1/p + 1/q"), ("Forza di Lorentz", "F = q v B")]
SCIENZIATI = [("Galileo Galilei", "il principio di relatività classica e lo studio della caduta dei gravi"), ("Isaac Newton", "i tre principi della dinamica e la gravitazione universale"),
              ("Johannes Kepler", "le tre leggi del moto dei pianeti"), ("Michael Faraday", "l’induzione elettromagnetica"), ("James Clerk Maxwell", "le equazioni dell’elettromagnetismo"),
              ("Albert Einstein", "la relatività ristretta e la spiegazione dell’effetto fotoelettrico"), ("Max Planck", "la quantizzazione dell’energia (costante h)"),
              ("Niels Bohr", "il modello atomico con orbite quantizzate"), ("Ernest Rutherford", "la scoperta del nucleo atomico"), ("Enrico Fermi", "la prima pila atomica e la teoria del decadimento beta"),
              ("Alessandro Volta", "la pila elettrica"), ("Evangelista Torricelli", "la misura della pressione atmosferica"), ("Hans Christian Ørsted", "l’effetto magnetico della corrente"),
              ("Heinrich Hertz", "la produzione e la rivelazione delle onde elettromagnetiche"), ("Blaise Pascal", "la trasmissione della pressione nei fluidi"),
              ("Sadi Carnot", "il rendimento massimo delle macchine termiche")]


@mk("p_teoria")
def p_teoria(R, lv):
    k = R.choice(["u", "l", "s"])
    if k == "u":
        return tab(R, UNITA, "Qual è l’unità di misura nel Sistema Internazionale di %s?", "Quale grandezza si misura in %s?", "La grandezza %s si misura in %s.")
    if k == "l":
        return tab(R, LEGGI, "Quale formula corrisponde a questa legge: %s?", "A quale legge corrisponde la formula %s?", "%s: %s.")
    return tab(R, SCIENZIATI, "Per quale contributo è ricordato %s?", "Quale scienziato è legato a %s?", "%s: %s.")


# ============================================================ letteratura italiana
# (opera, autore, secolo)
OPERE = [
    ("Cantico delle creature", "Francesco d’Assisi", "XIII"), ("Laudi", "Jacopone da Todi", "XIII"), ("Al cor gentil rempaira sempre amore", "Guido Guinizzelli", "XIII"),
    ("Chi è questa che vèn, ch’ogn’om la mira", "Guido Cavalcanti", "XIII"), ("Vita nova", "Dante Alighieri", "XIII"), ("Divina Commedia", "Dante Alighieri", "XIV"),
    ("De vulgari eloquentia", "Dante Alighieri", "XIV"), ("Convivio", "Dante Alighieri", "XIV"), ("Monarchia", "Dante Alighieri", "XIV"),
    ("Canzoniere (Rerum vulgarium fragmenta)", "Francesco Petrarca", "XIV"), ("Trionfi", "Francesco Petrarca", "XIV"), ("Secretum", "Francesco Petrarca", "XIV"),
    ("Decameron", "Giovanni Boccaccio", "XIV"), ("Elegia di madonna Fiammetta", "Giovanni Boccaccio", "XIV"), ("Trattatello in laude di Dante", "Giovanni Boccaccio", "XIV"),
    ("Stanze per la giostra", "Angelo Poliziano", "XV"), ("Morgante", "Luigi Pulci", "XV"), ("Orlando innamorato", "Matteo Maria Boiardo", "XV"),
    ("Trionfo di Bacco e Arianna", "Lorenzo de’ Medici", "XV"), ("Orlando furioso", "Ludovico Ariosto", "XVI"), ("Il Principe", "Niccolò Machiavelli", "XVI"),
    ("La mandragola", "Niccolò Machiavelli", "XVI"), ("Discorsi sopra la prima deca di Tito Livio", "Niccolò Machiavelli", "XVI"), ("Gerusalemme liberata", "Torquato Tasso", "XVI"),
    ("Aminta", "Torquato Tasso", "XVI"), ("Il libro del Cortegiano", "Baldassarre Castiglione", "XVI"), ("Prose della volgar lingua", "Pietro Bembo", "XVI"),
    ("Storia d’Italia", "Francesco Guicciardini", "XVI"), ("Ricordi", "Francesco Guicciardini", "XVI"), ("Adone", "Giambattista Marino", "XVII"),
    ("Sidereus Nuncius", "Galileo Galilei", "XVII"), ("Dialogo sopra i due massimi sistemi del mondo", "Galileo Galilei", "XVII"), ("La locandiera", "Carlo Goldoni", "XVIII"),
    ("Il servitore di due padroni", "Carlo Goldoni", "XVIII"), ("Il Giorno", "Giuseppe Parini", "XVIII"), ("Dei delitti e delle pene", "Cesare Beccaria", "XVIII"),
    ("Saul", "Vittorio Alfieri", "XVIII"), ("Ultime lettere di Jacopo Ortis", "Ugo Foscolo", "XIX"), ("Dei Sepolcri", "Ugo Foscolo", "XIX"), ("A Zacinto", "Ugo Foscolo", "XIX"),
    ("I promessi sposi", "Alessandro Manzoni", "XIX"), ("Adelchi", "Alessandro Manzoni", "XIX"), ("Il cinque maggio", "Alessandro Manzoni", "XIX"),
    ("L’infinito", "Giacomo Leopardi", "XIX"), ("Operette morali", "Giacomo Leopardi", "XIX"), ("A Silvia", "Giacomo Leopardi", "XIX"), ("La ginestra", "Giacomo Leopardi", "XIX"),
    ("Le confessioni d’un italiano", "Ippolito Nievo", "XIX"), ("Odi barbare", "Giosuè Carducci", "XIX"), ("I Malavoglia", "Giovanni Verga", "XIX"),
    ("Mastro-don Gesualdo", "Giovanni Verga", "XIX"), ("Rosso Malpelo", "Giovanni Verga", "XIX"), ("Le avventure di Pinocchio", "Carlo Collodi", "XIX"),
    ("Myricae", "Giovanni Pascoli", "XIX"), ("Il piacere", "Gabriele D’Annunzio", "XIX"), ("Alcyone", "Gabriele D’Annunzio", "XX"), ("Canti di Castelvecchio", "Giovanni Pascoli", "XX"),
    ("Il fu Mattia Pascal", "Luigi Pirandello", "XX"), ("Uno, nessuno e centomila", "Luigi Pirandello", "XX"), ("Sei personaggi in cerca d’autore", "Luigi Pirandello", "XX"),
    ("La coscienza di Zeno", "Italo Svevo", "XX"), ("Senilità", "Italo Svevo", "XIX"), ("L’allegria", "Giuseppe Ungaretti", "XX"), ("Sentimento del tempo", "Giuseppe Ungaretti", "XX"),
    ("Ossi di seppia", "Eugenio Montale", "XX"), ("Le occasioni", "Eugenio Montale", "XX"), ("Satura", "Eugenio Montale", "XX"), ("Ed è subito sera", "Salvatore Quasimodo", "XX"),
    ("Manifesto del futurismo", "Filippo Tommaso Marinetti", "XX"), ("Canti orfici", "Dino Campana", "XX"), ("Gli indifferenti", "Alberto Moravia", "XX"),
    ("La luna e i falò", "Cesare Pavese", "XX"), ("Il partigiano Johnny", "Beppe Fenoglio", "XX"), ("Se questo è un uomo", "Primo Levi", "XX"),
    ("Il sentiero dei nidi di ragno", "Italo Calvino", "XX"), ("Il barone rampante", "Italo Calvino", "XX"), ("Le città invisibili", "Italo Calvino", "XX"),
    ("Il Gattopardo", "Giuseppe Tomasi di Lampedusa", "XX"), ("Il deserto dei Tartari", "Dino Buzzati", "XX"), ("Il giardino dei Finzi-Contini", "Giorgio Bassani", "XX"),
    ("Cristo si è fermato a Eboli", "Carlo Levi", "XX"), ("Il nome della rosa", "Umberto Eco", "XX"), ("La Storia", "Elsa Morante", "XX")]
NATO = {"Francesco d’Assisi": 1182, "Jacopone da Todi": 1236, "Guido Guinizzelli": 1235, "Guido Cavalcanti": 1258, "Dante Alighieri": 1265, "Francesco Petrarca": 1304,
        "Giovanni Boccaccio": 1313, "Luigi Pulci": 1432, "Matteo Maria Boiardo": 1441, "Lorenzo de’ Medici": 1449, "Angelo Poliziano": 1454, "Niccolò Machiavelli": 1469,
        "Pietro Bembo": 1470, "Ludovico Ariosto": 1474, "Baldassarre Castiglione": 1478, "Francesco Guicciardini": 1483, "Torquato Tasso": 1544, "Galileo Galilei": 1564,
        "Giambattista Marino": 1569, "Carlo Goldoni": 1707, "Giuseppe Parini": 1729, "Cesare Beccaria": 1738, "Vittorio Alfieri": 1749, "Ugo Foscolo": 1778,
        "Alessandro Manzoni": 1785, "Giacomo Leopardi": 1798, "Carlo Collodi": 1826, "Ippolito Nievo": 1831, "Giosuè Carducci": 1835, "Giovanni Verga": 1840,
        "Giovanni Pascoli": 1855, "Italo Svevo": 1861, "Gabriele D’Annunzio": 1863, "Luigi Pirandello": 1867, "Filippo Tommaso Marinetti": 1876, "Dino Campana": 1885,
        "Giuseppe Ungaretti": 1888, "Eugenio Montale": 1896, "Giuseppe Tomasi di Lampedusa": 1896, "Salvatore Quasimodo": 1901, "Carlo Levi": 1902, "Dino Buzzati": 1906,
        "Alberto Moravia": 1907, "Cesare Pavese": 1908, "Elsa Morante": 1912, "Giorgio Bassani": 1916, "Primo Levi": 1919, "Beppe Fenoglio": 1922, "Italo Calvino": 1923,
        "Umberto Eco": 1932}
CORRENTE = {"Guido Guinizzelli": "Dolce stil novo", "Guido Cavalcanti": "Dolce stil novo", "Angelo Poliziano": "Umanesimo", "Lorenzo de’ Medici": "Umanesimo",
            "Giambattista Marino": "Barocco", "Cesare Beccaria": "Illuminismo", "Giuseppe Parini": "Illuminismo", "Alessandro Manzoni": "Romanticismo",
            "Giovanni Verga": "Verismo", "Giovanni Pascoli": "Decadentismo", "Gabriele D’Annunzio": "Decadentismo", "Filippo Tommaso Marinetti": "Futurismo",
            "Salvatore Quasimodo": "Ermetismo", "Beppe Fenoglio": "Neorealismo", "Ugo Foscolo": "Neoclassicismo e preromanticismo"}
SEC = ["XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]


def _sec(s):
    return "%s secolo" % s


def _opere(lo, hi):
    return [o for o in OPERE if lo <= SEC.index(o[2]) <= hi]


def _lett(R, lo, hi):
    ops = _opere(lo, hi)
    auth = sorted({a for _, a, _ in ops})
    near = lambda a: sorted({b for _, b, s in OPERE if b != a and abs(NATO[b] - NATO[a]) <= 150}) or sorted({b for _, b, _ in OPERE if b != a})
    k = R.choice(["autore", "opera", "secolo", "non", "corrente", "prima", "ordine"])
    if k == "autore":
        o, a, s = R.choice(ops)
        w = [b for b in near(a)]
        return it("Chi è l’autore di «%s»?" % o, a, R.sample(w, 3), "«%s» è di %s (%s)." % (o, a, _sec(s))) if len(w) >= 3 else None
    if k == "opera":
        o, a, s = R.choice(ops)
        w = sorted({p for p, b, _ in OPERE if b != a and abs(NATO[b] - NATO[a]) <= 150})
        return it("Quale di queste opere è di %s?" % a, "«%s»" % o, ["«%s»" % x for x in R.sample(w, 3)], "«%s» è di %s." % (o, a)) if len(w) >= 3 else None
    if k == "secolo":
        o, a, s = R.choice(ops)
        i = SEC.index(s)
        w = [_sec(SEC[j]) for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(SEC)]
        return it("In quale secolo è stata scritta l’opera «%s» di %s?" % (o, a), _sec(s), R.sample(w, 3), "%s scrisse «%s» nel %s." % (a, o, _sec(s))) if len(w) >= 3 else None
    if k == "non":
        many = [a for a in auth if sum(1 for _, b, _ in OPERE if b == a) >= 3]
        if not many:
            return None
        a = R.choice(many)
        mine = [o for o, b, _ in OPERE if b == a]
        o2, b2, _ = R.choice([x for x in OPERE if x[1] != a and abs(NATO[x[1]] - NATO[a]) <= 150])
        return it("Quale di queste opere NON è di %s?" % a, "«%s»" % o2, ["«%s»" % x for x in R.sample(mine, 3)], "«%s» è di %s." % (o2, b2))
    if k == "corrente":
        cs = [a for a in auth if a in CORRENTE]
        if not cs:
            return None
        a = R.choice(cs)
        w = sorted({c for c in CORRENTE.values() if c != CORRENTE[a]})
        return it("A quale corrente letteraria si collega %s?" % a, CORRENTE[a], R.sample(w, 3), "%s: %s." % (a, CORRENTE[a]))
    pool = sorted(set(auth) | {a for _, a, s in OPERE if lo - 1 <= SEC.index(s) <= hi + 1})
    for _ in range(30):
        xs = R.sample(pool, 4 if k == "prima" else 3)
        ys = sorted(NATO[x] for x in xs)
        if all(b - a >= 20 for a, b in zip(ys, ys[1:])):
            break
    else:
        return None
    if k == "prima":
        a = min(xs, key=lambda x: NATO[x])
        return it("Quale di questi autori nacque prima?", a, [x for x in xs if x != a], "; ".join("%s (%d)" % (x, NATO[x]) for x in sorted(xs, key=lambda x: NATO[x])) + ".")
    right = sorted(xs, key=lambda x: NATO[x])
    perms = [[right[i] for i in p] for p in ((1, 0, 2), (2, 1, 0), (0, 2, 1), (1, 2, 0), (2, 0, 1))]
    w = [" → ".join(p) for p in R.sample(perms, 3)]
    return it("Quale sequenza mette gli autori in ordine cronologico (dal più antico)?", " → ".join(right), w,
              "; ".join("%s (%d)" % (x, NATO[x]) for x in right) + ".")


def _lett2(R, lo, hi):
    ops = _opere(lo, hi)
    k = R.choice(["antica", "recente", "nato", "intruso", "intruso"])
    if k in ("antica", "recente"):
        for _ in range(30):
            xs = R.sample(OPERE, 4)
            secs = [SEC.index(x[2]) for x in xs]
            if len(set(secs)) == 4 and any(lo <= c <= hi for c in secs):
                break
        else:
            return None
        f = min if k == "antica" else max
        a = f(xs, key=lambda x: SEC.index(x[2]))
        return it("Quale di queste opere è la più %s?" % ("antica" if k == "antica" else "recente"), "«%s»" % a[0], ["«%s»" % x[0] for x in xs if x is not a],
                  "; ".join("«%s» (%s, %s)" % (o, b, _sec(c)) for o, b, c in sorted(xs, key=lambda x: SEC.index(x[2]))) + ".")
    if k == "nato":
        a = R.choice(sorted({b for _, b, _ in ops}))
        c = (NATO[a] - 1) // 100 + 1
        rom = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"][c]
        if rom not in SEC:
            return None
        i = SEC.index(rom)
        w = [_sec(SEC[j]) for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(SEC)]
        return it("In quale secolo nacque %s?" % a, _sec(rom), R.sample(w, 3), "%s nacque nel %d, cioè nel %s." % (a, NATO[a], _sec(rom))) if len(w) >= 3 else None
    s_ = R.choice([SEC[j] for j in range(lo, hi + 1)])
    ins = sorted({b for _, b, c in OPERE if c == s_ and NATO[b] // 100 + 1 == SEC.index(s_) + 13})
    out = sorted({b for _, b, c in OPERE if abs(NATO[b] // 100 + 1 - (SEC.index(s_) + 13)) >= 2})
    if len(ins) < 3 or not out:
        return None
    a = R.choice(out)
    return it("Quale di questi autori NON nacque nel %s?" % _sec(s_), a, R.sample(ins, 3), "%s nacque nel %d." % (a, NATO[a]))


@mk("l_lett2")
def l_lett2(R, lv):
    return _lett2(R, 0, 7)


@mk("l_lett2a")
def l_lett2a(R, lv):
    return _lett2(R, 0, 3)


@mk("l_lett2b")
def l_lett2b(R, lv):
    return _lett2(R, 3, 7)


TIPI_RAD = [("radiazione alfa", "nuclei di elio (2 protoni e 2 neutroni)"), ("radiazione beta meno", "elettroni emessi dal nucleo"), ("radiazione gamma", "fotoni di alta energia"),
            ("fissione nucleare", "un nucleo pesante si divide in nuclei più leggeri"), ("fusione nucleare", "nuclei leggeri si uniscono in un nucleo più pesante"),
            ("difetto di massa", "differenza tra la massa dei nucleoni separati e quella del nucleo"), ("isotopi", "nuclei con lo stesso numero di protoni e diverso numero di neutroni"),
            ("effetto fotoelettrico", "emissione di elettroni da un metallo colpito dalla luce"), ("dualismo onda-particella", "la materia e la luce mostrano sia proprietà ondulatorie sia corpuscolari"),
            ("principio di indeterminazione", "non si possono conoscere insieme con precisione arbitraria posizione e quantità di moto")]


@mk("p_mod2")
def p_mod2(R, lv):
    k = R.choice(["db", "pfot", "nfot", "eV", "dec", "tab", "tab"])
    if k == "db":
        m, v = R.choice([(9.11e-31, "un elettrone"), (1.67e-27, "un protone")]), R.choice([1e5, 2e5, 5e5, 1e6, 2e6, 3e6])
        lam = 6.63e-34 / (m[0] * v)
        return nq("Qual è la lunghezza d’onda di de Broglie di %s (m = %s kg) che si muove a %s m/s? (h = 6,63 × 10⁻³⁴ J·s)" % (m[1], num(m[0]), num(v)), lam,
                  [m[0] * v / 6.63e-34, 6.63e-34 * m[0] * v, lam * 1000], "m", "λ = h / (m v) = <b>%s m</b>." % num(lam))
    if k == "pfot":
        lam = R.choice([1e-10, 2e-10, 5e-10, 4e-7, 5e-7, 6e-7, 7e-7])
        p = 6.63e-34 / lam
        return nq("Quanto vale la quantità di moto di un fotone di lunghezza d’onda %s m? (h = 6,63 × 10⁻³⁴ J·s)" % num(lam), p, [6.63e-34 * lam, lam / 6.63e-34, p * 3e8], "kg·m/s",
                  "p = h / λ = <b>%s kg·m/s</b>." % num(p))
    if k == "nfot":
        P, lam = R.choice([1e-3, 5e-3, 0.01, 1, 5]), R.choice([5e-7, 6e-7, 6.63e-7, 4e-7])
        E = 6.63e-34 * 3e8 / lam
        N = P / E
        return nq("Un laser di potenza %s W emette luce di lunghezza d’onda %s m. Quanti fotoni emette ogni secondo? (h = 6,63 × 10⁻³⁴ J·s)" % (num(P), num(lam)), N,
                  [P * E, E / P, N / 1000], "", "Energia di un fotone E = h c / λ = %s J; N = P / E = <b>%s</b>." % (num(E), num(N)))
    if k == "eV":
        E = R.choice([1.5, 2, 2.5, 3.2, 4, 10, 13.6, 100, 1000])
        J = E * 1.6e-19
        return nq("Quanto vale in joule un’energia di %s eV? (1 eV = 1,6 × 10⁻¹⁹ J)" % num(E), J, [E / 1.6e-19, J * 1000, 1.6e-19 / E], "J", "E = %s · 1,6 × 10⁻¹⁹ = <b>%s J</b>." % (num(E), num(J)))
    if k == "dec":
        A, Z, t = R.choice([(238, 92, "alfa"), (226, 88, "alfa"), (210, 84, "alfa"), (14, 6, "beta"), (131, 53, "beta"), (90, 38, "beta"), (60, 27, "beta"), (222, 86, "alfa")])
        if t == "alfa":
            a, z = A - 4, Z - 2
            w = [(A - 4, Z), (A, Z + 1), (A - 2, Z - 4)]
        else:
            a, z = A, Z + 1
            w = [(A, Z - 1), (A - 4, Z - 2), (A + 1, Z + 1)]
        fmt = lambda x: "A = %d, Z = %d" % x
        return it("Un nucleo con numero di massa A = %d e numero atomico Z = %d subisce un decadimento %s. Che nucleo si ottiene?" % (A, Z, t), fmt((a, z)), [fmt(x) for x in w],
                  "Decadimento alfa: A − 4, Z − 2. Decadimento beta meno: A uguale, Z + 1." )
    return tab(R, TIPI_RAD, "Che cosa indica l’espressione %s?", "Quale fenomeno o concetto è descritto così: %s?", "%s: %s.")


@mk("p_mod3")
def p_mod3(R, lv):
    k = R.choice(["Erel", "Ek", "u", "att", "rB", "lamT"])
    pairs = [(0.6, 1.25), (0.8, 5 / 3), (0.866, 2), (0.96, 25 / 7)]
    if k == "Erel":
        b, g = R.choice(pairs)
        m = R.choice([(9.11e-31, "un elettrone"), (1.67e-27, "un protone")])
        E = g * m[0] * 9e16
        return nq("Quanto vale l’energia totale relativistica di %s (m = %s kg) che viaggia a %s c? (c = 3,00 × 10⁸ m/s)" % (m[1], num(m[0]), num(b)), E,
                  [m[0] * 9e16, (g - 1) * m[0] * 9e16, 0.5 * m[0] * (b * 3e8) ** 2], "J", "E = γ m c² = %s · m c² = <b>%s J</b>." % (num(g), num(E)))
    if k == "Ek":
        b, g = R.choice(pairs)
        m = R.choice([(9.11e-31, "un elettrone"), (1.67e-27, "un protone")])
        K = (g - 1) * m[0] * 9e16
        return nq("Quanto vale l’energia cinetica relativistica di %s (m = %s kg) che viaggia a %s c? (c = 3,00 × 10⁸ m/s)" % (m[1], num(m[0]), num(b)), K,
                  [0.5 * m[0] * (b * 3e8) ** 2, g * m[0] * 9e16, m[0] * 9e16], "J", "K = (γ − 1) m c² = <b>%s J</b>: a queste velocità ½ m v² non basta più." % num(K))
    if k == "u":
        dm = R.choice([0.001, 0.002, 0.005, 0.01, 0.03, 0.1, 0.2])
        E = dm * 931.5
        return nq("A quanta energia corrisponde un difetto di massa di %s u? (1 u = 931,5 MeV/c²)" % num(dm), E, [dm / 931.5, E * 1000, dm * 9e16], "MeV", "E = %s · 931,5 = <b>%s MeV</b>." % (num(dm), num(E)))
    if k == "att":
        N, T = R.choice([1e10, 2e10, 5e12, 1e15, 3e20]), R.choice([10, 60, 3600, 86400])
        A = math.log(2) / T * N
        return nq("Un campione contiene %s nuclei con tempo di dimezzamento %s s. Qual è la sua attività? (λ = ln 2 / T)" % (num(N), num(T)), A, [N / T, N * T, A * 2], "Bq",
                  "A = λ N = (0,693 / %s) · %s = <b>%s Bq</b>." % (num(T), num(N), num(A)))
    if k == "rB":
        n = R.choice([2, 3, 4, 5])
        r = 5.29e-11 * n * n
        return nq("Nel modello di Bohr il raggio della prima orbita dell’idrogeno è 5,29 × 10⁻¹¹ m. Quanto vale il raggio dell’orbita n = %d?" % n, r, [5.29e-11 * n, 5.29e-11 / n, 5.29e-11 * n ** 3], "m",
                  "r<sub>n</sub> = n² r₁ = %d · 5,29 × 10⁻¹¹ = <b>%s m</b>." % (n * n, num(r)))
    E = R.choice([1.89, 2.55, 3.4, 10.2, 12.1, 1.5, 2])
    lam = 1240 / E
    return nq("Qual è la lunghezza d’onda di un fotone di %s eV? (h c = 1240 eV·nm)" % num(E), lam, [E / 1240, 1240 * E, lam / 10], "nm", "λ = h c / E = 1240 / %s = <b>%s nm</b>." % (num(E), num(lam)))


@mk("p_magn2")
def p_magn2(R, lv):
    k = R.choice(["sol", "mot", "eff", "L", "ciclo", "T"])
    if k == "sol":
        N, L, I = R.choice([100, 200, 500, 1000, 2000]), R.choice([0.1, 0.2, 0.25, 0.5, 1]), R.choice([0.5, 1, 2, 3, 5])
        B = 4e-7 * math.pi * N / L * I
        return nq("Un solenoide lungo %s m ha %d spire ed è percorso da %s A. Quanto vale il campo magnetico al suo interno? (μ₀ = 4π × 10⁻⁷ T·m/A)" % (num(L), N, num(I)), B,
                  [4e-7 * math.pi * N * I, 4e-7 * math.pi * I / L, 2e-7 * N * I / L], "T", "B = μ₀ (N / L) I = <b>%s T</b>." % num(B))
    if k == "mot":
        B, l, v = R.choice([0.1, 0.2, 0.5, 0.8, 1]), R.choice([0.1, 0.2, 0.3, 0.5, 1]), R.choice([2, 4, 5, 10, 20])
        return nq("Una sbarretta lunga %s m si muove a %s m/s perpendicolarmente a un campo di %s T. Quanto vale la f.e.m. indotta ai suoi capi?" % (num(l), num(v), num(B)), B * l * v,
                  [B * l / v, B * v, l * v], "V", "ε = B l v = %s · %s · %s = <b>%s V</b>." % (num(B), num(l), num(v), num(B * l * v)))
    if k == "eff":
        V0 = R.choice([10, 50, 100, 141, 311, 325, 400])
        return nq("Una tensione alternata sinusoidale ha valore massimo %s V. Quanto vale il suo valore efficace?" % num(V0), V0 / math.sqrt(2), [V0 * math.sqrt(2), V0 / 2, V0], "V",
                  "V<sub>eff</sub> = V₀ / √2 = <b>%s V</b>." % num(V0 / math.sqrt(2)))
    if k == "L":
        L, I = R.choice([0.01, 0.05, 0.1, 0.2, 0.5, 1]), R.choice([1, 2, 3, 4, 5, 10])
        return nq("Quanta energia è immagazzinata in un induttore di %s H percorso da %s A?" % (num(L), num(I)), 0.5 * L * I * I, [L * I * I, L * I, 0.5 * L * I], "J",
                  "U = ½ L I² = <b>%s J</b>." % num(0.5 * L * I * I))
    if k == "ciclo":
        B = R.choice([0.1, 0.2, 0.5, 1, 1.5, 2])
        f = 1.6e-19 * B / (2 * math.pi * 1.67e-27)
        return nq("Con quale frequenza gira un protone in un campo magnetico uniforme di %s T? (q = 1,6 × 10⁻¹⁹ C, m = 1,67 × 10⁻²⁷ kg)" % num(B), f,
                  [1.6e-19 * B / 1.67e-27, 2 * math.pi * 1.67e-27 / (1.6e-19 * B), f / 1000], "Hz", "f = q B / (2π m) = <b>%s Hz</b>: non dipende dalla velocità." % num(f))
    f = R.choice([50, 60, 100, 400, 1000])
    return nq("Qual è il periodo di una corrente alternata di frequenza %s Hz?" % num(f), 1 / f, [f, 2 * math.pi * f, 1 / (2 * f)], "s", "T = 1 / f = <b>%s s</b>." % num(1 / f))


@mk("l_origini")
def l_origini(R, lv):
    return _lett(R, 0, 1)


@mk("l_rinasc")
def l_rinasc(R, lv):
    return _lett(R, 2, 5)


@mk("l_ottocento")
def l_ottocento(R, lv):
    return _lett(R, 5, 6)


@mk("l_novecento")
def l_novecento(R, lv):
    return _lett(R, 6, 7)


@mk("l_tutti")
def l_tutti(R, lv):
    return _lett(R, 0, 7)


# Divina Commedia
INF = [("i non battezzati e gli spiriti magni", "stanno nel Limbo, senza pena ma senza speranza", 1), ("i lussuriosi", "sono trascinate da una bufera incessante", 2),
       ("i golosi", "giacciono sotto una pioggia fredda e sporca, sorvegliate da Cerbero", 3), ("gli avari e i prodighi", "spingono enormi massi con il petto", 4),
       ("gli iracondi e gli accidiosi", "sono immerse nella palude dello Stige", 5), ("gli eretici", "giacciono in tombe infuocate", 6),
       ("i violenti", "sono punite nel Flegetonte, nella selva dei suicidi e nel sabbione infuocato", 7), ("i fraudolenti", "sono punite nelle dieci bolge di Malebolge", 8),
       ("i traditori", "sono imprigionate nel ghiaccio del Cocito", 9)]
ORD = {1: "primo", 2: "secondo", 3: "terzo", 4: "quarto", 5: "quinto", 6: "sesto", 7: "settimo", 8: "ottavo", 9: "nono"}
PERS = [("Paolo e Francesca", "Inferno", "canto V, tra i lussuriosi"), ("Ciacco", "Inferno", "canto VI, tra i golosi"), ("Farinata degli Uberti", "Inferno", "canto X, tra gli eretici"),
        ("Pier delle Vigne", "Inferno", "canto XIII, tra i suicidi"), ("Brunetto Latini", "Inferno", "canto XV, tra i violenti contro natura"),
        ("Ulisse", "Inferno", "canto XXVI, tra i consiglieri fraudolenti"), ("il conte Ugolino", "Inferno", "canto XXXIII, tra i traditori"),
        ("Catone Uticense", "Purgatorio", "canto I, custode della spiaggia del Purgatorio"), ("Manfredi", "Purgatorio", "canto III, tra gli scomunicati dell’Antipurgatorio"),
        ("Sordello da Goito", "Purgatorio", "canto VI, nell’Antipurgatorio"), ("Pia de’ Tolomei", "Purgatorio", "canto V, tra i morti per violenza"),
        ("Matelda", "Purgatorio", "nel Paradiso terrestre"), ("Piccarda Donati", "Paradiso", "canto III, nel cielo della Luna"),
        ("l’imperatore Giustiniano", "Paradiso", "canto VI, nel cielo di Mercurio"), ("san Tommaso d’Aquino", "Paradiso", "canto XI, nel cielo del Sole (elogio di san Francesco)"),
        ("Cacciaguida", "Paradiso", "canti XV–XVII, nel cielo di Marte"), ("san Bernardo", "Paradiso", "canto XXXIII, preghiera alla Vergine")]
CORNICI = ["superbi", "invidiosi", "iracondi", "accidiosi", "avari e prodighi", "golosi", "lussuriosi"]
COMM_TF = [("La Commedia ha tre cantiche e cento canti.", True), ("Ogni cantica ha esattamente 33 canti.", False), ("La Commedia è scritta in terzine di endecasillabi.", True),
           ("Il viaggio di Dante si svolge nel 1300.", True), ("Beatrice guida Dante attraverso l’Inferno.", False), ("Virgilio accompagna Dante nell’Inferno e nel Purgatorio.", True),
           ("Il contrappasso lega la pena al peccato commesso.", True), ("Lucifero si trova al centro della Terra, nel Cocito.", True), ("Dante scrisse la Commedia in latino.", False),
           ("Il Purgatorio è una montagna nell’emisfero australe.", True), ("San Bernardo guida Dante all’inizio dell’Inferno.", False), ("La rima della Commedia è baciata (AABB).", False),
           ("Il Paradiso è diviso in nove cieli più l’Empireo.", True), ("Nell’Inferno i cerchi sono sette.", False)]


@mk("l_dante")
def l_dante(R, lv):
    k = R.choice(["cerchio", "chi", "cantica", "dove", "cornice", "tf", "guida"])
    if k == "cerchio":
        a, p, n = R.choice(INF)
        w = ["nel %s cerchio" % ORD[j] for j in R.sample([j for j in range(1, 10) if j != n], 3)]
        return it("In quale cerchio dell’Inferno si trovano %s?" % a, "nel %s cerchio" % ORD[n], w, "%s: %s cerchio; le anime %s." % (a[0].upper() + a[1:], ORD[n], p))
    if k == "chi":
        a, p, n = R.choice(INF)
        w = [b for b, _, _ in R.sample([x for x in INF if x[0] != a], 3)]
        return it("Nell’Inferno, quali anime %s?" % p, a, w, "%s: %s cerchio." % (a[0].upper() + a[1:], ORD[n]))
    if k == "cantica":
        p, c, d = R.choice(PERS)
        w = [x for x in ("Inferno", "Purgatorio", "Paradiso") if x != c] + ["in nessuna cantica"]
        return it("In quale cantica Dante incontra %s?" % p, c, w, "%s: %s, %s." % (p[0].upper() + p[1:], c, d))
    if k == "dove":
        p, c, d = R.choice(PERS)
        w = [x[2] for x in R.sample([x for x in PERS if x[0] != p], 3)]
        return it("Dove si trova %s nella Commedia (%s)?" % (p, c), d, w, "%s: %s, %s." % (p[0].upper() + p[1:], c, d))
    if k == "cornice":
        i = R.randrange(7)
        w = R.sample([c for c in CORNICI if c != CORNICI[i]], 3)
        return it("Quali peccatori espiano nella %s cornice del Purgatorio?" % (ORD[i + 1][:-1] + "a"), CORNICI[i], w,
                  "Dal basso in alto: " + ", ".join(CORNICI) + ".")
    if k == "guida":
        g_ = R.choice([("nell’Inferno", "Virgilio"), ("in Paradiso fino all’Empireo", "Beatrice"), ("negli ultimi canti del Paradiso", "san Bernardo")])
        w = [x for x in ("Virgilio", "Beatrice", "san Bernardo", "Catone", "Matelda") if x != g_[1]]
        return it("Chi guida Dante %s?" % g_[0], g_[1], R.sample(w, 3), "Virgilio guida Dante nell’Inferno e nel Purgatorio, Beatrice nel Paradiso, san Bernardo nella visione finale.")
    t = [s for s, v in COMM_TF if v]
    f = [s for s, v in COMM_TF if not v]
    if R.random() < 0.5:
        a = R.choice(t)
        return it("Quale affermazione sulla Divina Commedia è vera?", a, R.sample(f, 3), a)
    a = R.choice(f)
    return it("Quale affermazione sulla Divina Commedia è falsa?", a, R.sample(t, 3), "È falsa: «%s»" % a.rstrip("."))


# metrica
VERSI = [("quinario", 5), ("senario", 6), ("settenario", 7), ("ottonario", 8), ("novenario", 9), ("decasillabo", 10), ("endecasillabo", 11)]
STROFE = [("sonetto", "14 versi: due quartine e due terzine di endecasillabi"), ("ottava", "8 endecasillabi con schema ABABABCC"),
          ("terzina", "3 versi; nella Commedia ha rima incatenata ABA BCB"), ("canzone", "più stanze uguali e un congedo"), ("distico", "2 versi"),
          ("quartina", "4 versi"), ("verso libero", "versi senza misura né rima fissa"), ("madrigale", "breve componimento di endecasillabi e settenari")]


@mk("l_metrica")
def l_metrica(R, lv):
    k = R.choice(["rima", "rima", "verso", "strofa"])
    if k == "rima":
        import it_ita_gen
        return it_ita_gen.rima(R, incat=True)
    if k == "verso":
        n, s = R.choice(VERSI)
        if R.random() < 0.5:
            w = [str(x) for _, x in VERSI if x != s]
            return it("Quante sillabe metriche ha un %s?" % n, str(s), R.sample(w, 3), "Il %s ha %d sillabe metriche (con l’ultimo accento sulla %da)." % (n, s, s - 1))
        w = [a for a, x in VERSI if x != s]
        return it("Come si chiama un verso di %d sillabe metriche?" % s, n, R.sample(w, 3), "Un verso di %d sillabe è un %s." % (s, n))
    return tab(R, STROFE, "Qual è la struttura di questa forma metrica: %s?", "Quale forma metrica ha questa struttura: %s?", "%s: %s.")


# ============================================================ grammatica (wrapper di it_ita_gen)
def _g(name, *a):
    def f(R, lv):
        import it_ita_gen
        return getattr(it_ita_gen, name)(R, *a)
    f.__name__ = name
    return f


TUTTI = ["pres", "imp", "rem", "fut", "pp", "tp", "cong", "congimp", "cond"]
for _n, _f in [("g_coniuga", _g("coniuga", TUTTI)), ("g_tempo", _g("tempo_di", TUTTI)), ("g_persona", _g("persona_di", ["imp", "rem", "fut", "cond", "congimp"])),
               ("g_infinito", _g("infinito_di", ["imp", "rem", "fut", "cond"])), ("g_participio", _g("participio")), ("g_ausiliare", _g("ausiliare")),
               ("g_pos", _g("pos", None, True)), ("g_pos2", _g("pos", None, False)), ("g_spe", _g("spe")), ("g_ipotetico", _g("ipotetico")), ("g_rima", _g("rima", True)),
               ("g_rima_con", _g("rima_con")), ("g_plurale", _g("plurale")), ("g_articolo", _g("articolo", "det")), ("g_sillabe", _g("sillabe", "div"))]:
    MAKERS[_n] = _f


def _late():
    import it_ita_bank as B
    MAKERS["g_logica"] = _g("logica", B.LOG_ALL, True)
    MAKERS["g_logica2"] = _g("logica", B.LOG_ALL, False)
    MAKERS["g_periodo"] = _g("periodo", None, True)
    MAKERS["g_periodo2"] = _g("periodo", None, False)


_late()
