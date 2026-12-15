# -*- coding: utf-8 -*-
"""Eigene Aufgaben für das Abitur (de_abitur.py, Art „x“): MAKERS[name] = fn(R, lv) → Aufgabe oder None.
Rechenaufgaben mit vielen Zahlen (Physik, Chemie, Biologie) und Aufgaben aus größeren Wissenstabellen (Biologie, Deutsch).
Zahlen mit Dezimalkomma (de_sci.num), Antwort an erster Stelle (de_abitur mischt mit balance)."""
import math
from de_sci import nq as _nq, num, it


def _r(x, d):
    try:
        return float("%.*g" % (d, x)) if x else x
    except TypeError:
        return x


def nq(q, ans, wrongs, unit, e, d=3):
    """wie de_sci.nq, aber alle Zahlen vorher auf d gültige Ziffern gerundet (keine 1066,667)"""
    return _nq(q, _r(ans, d), [_r(w, d) for w in wrongs if w is not None], unit, e, d)

NB = " "
MAKERS = {}


def mk(name):
    def deco(f):
        MAKERS[name] = f
        return f
    return deco


def u(x, unit, d=3):
    return num(x, d) + NB + unit


def pick(R, xs, n):
    return R.sample(xs, n)


G = 9.81
E0 = 8.854e-12
MU0 = 1.2566e-6
QE = 1.602e-19
ME = 9.109e-31
H = 6.626e-34
C0 = 2.998e8
GRAV = 6.674e-11

# ============================================================ Physik


@mk("p_wurf")
def p_wurf(R, lv):
    k = R.choice(["weite", "zeit", "hoch"])
    if k == "hoch":
        v = R.randint(5, 30)
        h = v * v / (2 * G)
        return nq("Ein Ball wird mit %d m/s senkrecht nach oben geworfen. Welche maximale Höhe erreicht er? (g = 9,81 m/s², ohne Luftwiderstand)" % v,
                  h, [v * v / G, v / (2 * G), v * v / 2, v * G / 2], "m", "h = v₀² : (2g) = %d² : (2 · 9,81) ≈ <b>%s m</b>." % (v, num(h)))
    h = R.choice([1.25, 1.8, 2.45, 3.2, 5, 7.2, 11.25, 20, 31.25, 45])
    v = R.randint(3, 25)
    t = math.sqrt(2 * h / G)
    if k == "zeit":
        return nq("Ein Körper fällt aus %s m Höhe frei herunter. Wie lange dauert der Fall? (g = 9,81 m/s²)" % num(h),
                  t, [2 * h / G, h / G, math.sqrt(h / G), math.sqrt(2 * h * G)], "s", "t = √(2h : g) = √(2 · %s : 9,81) ≈ <b>%s s</b>." % (num(h), num(t)))
    x = v * t
    return nq("Ein Stein wird aus %s m Höhe mit %d m/s waagerecht geworfen. Wie weit fliegt er? (g = 9,81 m/s²)" % (num(h), v),
              x, [v * 2 * h / G, v * math.sqrt(h / G), h * v / G, v * t * 2], "m",
              "Fallzeit t = √(2h : g) ≈ %s s. Weite x = v₀ · t = %d · %s ≈ <b>%s m</b>." % (num(t), v, num(t), num(x)))


@mk("p_kreis")
def p_kreis(R, lv):
    m = R.choice([0.2, 0.5, 1, 2, 5, 60, 80, 900, 1200])
    v = R.randint(2, 30)
    r = R.choice([0.5, 1, 2, 5, 10, 20, 50, 100])
    f = m * v * v / r
    ask = R.random() < 0.5
    if ask:
        return nq("Ein Körper (m = %s kg) bewegt sich mit %d m/s auf einer Kreisbahn mit r = %s m. Wie groß ist die Zentripetalkraft?" % (num(m), v, num(r)),
                  f, [m * v / r, m * v * v * r, m * v * v / (r * r), m * v * v / (2 * r)], "N", "F = m · v² : r = %s · %d² : %s ≈ <b>%s N</b>." % (num(m), v, num(r), num(f)))
    T = R.choice([0.5, 1, 2, 4, 5, 10])
    om = 2 * math.pi / T
    vv = om * r
    return nq("Ein Punkt läuft mit der Umlaufdauer T = %s s auf einem Kreis mit r = %s m. Wie groß ist seine Bahngeschwindigkeit?" % (num(T), num(r)),
              vv, [r / T, 2 * math.pi * T / r, math.pi * r / T, 2 * math.pi * r * T], "m/s", "v = 2π · r : T = 2π · %s : %s ≈ <b>%s m/s</b>." % (num(r), num(T), num(vv)))


@mk("p_gravitation")
def p_gravitation(R, lv):
    M, Rp, name = R.choice([(5.97e24, 6.37e6, "der Erde"), (6.42e23, 3.39e6, "des Mars"), (7.35e22, 1.74e6, "des Mondes")])
    hh = R.choice([200, 250, 300, 350, 400, 500, 600, 700, 800, 1000, 1200, 1500, 2000, 3000, 5000, 8000, 10000, 20000]) * 1e3
    r = Rp + hh
    v = math.sqrt(GRAV * M / r)
    return nq("Ein Satellit kreist %s km über der Oberfläche %s (Radius %s km, Masse %s kg). Wie groß ist seine Bahngeschwindigkeit? (G = 6,674 · 10⁻¹¹ m³/(kg · s²))"
              % (num(hh / 1000), name, num(Rp / 1000), num(M)), v / 1000,
              [math.sqrt(GRAV * M / Rp) / 1000 if hh > 900e3 else math.sqrt(GRAV * M / (2 * r)) / 1000, GRAV * M / r / 1e6, math.sqrt(GRAV * M / hh) / 1000,
               math.sqrt(2 * GRAV * M / r) / 1000], "km/s",
              "Gravitationskraft = Zentripetalkraft: v = √(G · M : r) mit r = R + h = %s km. v ≈ <b>%s km/s</b>." % (num(r / 1000), num(v / 1000)))


@mk("p_schwingung")
def p_schwingung(R, lv):
    if R.random() < 0.5:
        l = R.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 9, 12, 16, 20, 25])
        T = 2 * math.pi * math.sqrt(l / G)
        return nq("Wie groß ist die Periodendauer eines Fadenpendels mit der Länge %s m? (g = 9,81 m/s²)" % num(l),
                  T, [2 * math.pi * l / G, math.sqrt(l / G), 2 * math.pi * math.sqrt(G / l), math.pi * math.sqrt(l / G)], "s",
                  "T = 2π · √(l : g) = 2π · √(%s : 9,81) ≈ <b>%s s</b>. Die Masse spielt keine Rolle." % (num(l), num(T)))
    m = R.choice([0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.8, 1, 1.5, 2])
    D = R.choice([5, 10, 15, 20, 25, 30, 40, 50, 80, 100, 150, 200, 400])
    T = 2 * math.pi * math.sqrt(m / D)
    return nq("Ein Federpendel hat die Masse %s kg und die Federkonstante %d N/m. Wie groß ist die Periodendauer?" % (num(m), D),
              T, [2 * math.pi * math.sqrt(D / m), 2 * math.pi * m / D, math.sqrt(m / D), math.pi * math.sqrt(m / D)], "s",
              "T = 2π · √(m : D) = 2π · √(%s : %d) ≈ <b>%s s</b>." % (num(m), D, num(T)))


@mk("p_welle")
def p_welle(R, lv):
    k = R.choice(["lam", "spalt", "gitter"])
    if k == "lam":
        c, what = R.choice([(343, "Schall in Luft (c = 343 m/s)"), (1480, "Schall in Wasser (c = 1480 m/s)"), (3e8, "eine Radiowelle (c = 3,00 · 10⁸ m/s)")])
        f = R.choice([50, 100, 200, 440, 500, 1000, 2000, 5000]) * (10 ** 5 if c > 1e5 else 1)
        lam = c / f
        return nq("Welche Wellenlänge hat %s bei der Frequenz %s Hz?" % (what, num(f)), lam, [f / c, c * f, c / (2 * f), 2 * c / f], "m",
                  "λ = c : f = %s : %s ≈ <b>%s m</b>." % (num(c), num(f), num(lam)))
    lam_nm = R.choice([405, 450, 532, 589, 633, 650, 700])
    lam = lam_nm * 1e-9
    if k == "spalt":
        d = R.choice([0.1, 0.2, 0.25, 0.4, 0.5]) * 1e-3
        L = R.choice([1, 1.5, 2, 2.5, 3, 4])
        a = lam * L / d
        return nq("Laserlicht (λ = %d nm) fällt auf einen Doppelspalt mit dem Spaltabstand %s mm. Der Schirm ist %s m entfernt. Wie weit liegen benachbarte Maxima auseinander?"
                  % (lam_nm, num(d * 1000), num(L)), a * 1000, [lam * d / L * 1000, d * L / lam / 1e6, lam * L / d * 500, lam / (d * L) * 1000], "mm",
                  "a = λ · L : d = %s · 10⁻⁹ m · %s m : (%s · 10⁻³ m) ≈ <b>%s mm</b> (Kleinwinkelnäherung)." % (lam_nm, num(L), num(d * 1000), num(a * 1000)))
    n = R.choice([100, 200, 300, 500, 600])
    g = 1e-3 / n
    k_ = 1
    s = k_ * lam / g
    ang = math.degrees(math.asin(s))
    return nq("Licht der Wellenlänge %d nm fällt auf ein Gitter mit %d Strichen pro mm. Unter welchem Winkel erscheint das Maximum 1. Ordnung?" % (lam_nm, n),
              ang, [math.degrees(math.atan(s)) + 0.6, s * 57.3 * 2, math.degrees(math.asin(s / 2)), 90 - ang], "°",
              "Gitterkonstante g = 1 mm : %d = %s µm. sin α = λ : g = %s, also α ≈ <b>%s°</b>." % (n, num(g * 1e6), num(s), num(ang)))


@mk("p_kondensator")
def p_kondensator(R, lv):
    A = R.choice([0.01, 0.02, 0.04, 0.05, 0.1, 0.2])
    d = R.choice([0.5, 1, 2, 4, 5]) * 1e-3
    U = R.choice([10, 12, 50, 100, 200, 230, 500])
    C = E0 * A / d
    k = R.choice(["C", "Q", "E", "W"])
    if k == "C":
        return nq("Ein Plattenkondensator (Luft) hat die Plattenfläche %s m² und den Plattenabstand %s mm. Wie groß ist seine Kapazität? (ε₀ = 8,854 · 10⁻¹² F/m)"
                  % (num(A), num(d * 1000)), C * 1e12, [E0 * d / A * 1e12 * 1e6, E0 * A / (d * 1000) * 1e12, E0 * A * d * 1e15, E0 * A / d * 1e9], "pF",
                  "C = ε₀ · A : d = 8,854 · 10⁻¹² · %s : (%s · 10⁻³) ≈ <b>%s pF</b>." % (num(A), num(d * 1000), num(C * 1e12)))
    if k == "Q":
        return nq("Ein Kondensator mit C = %s pF liegt an %d V. Welche Ladung trägt er?" % (num(C * 1e12), U), C * U * 1e9,
                  [C / U * 1e9 * 1e4, C * U * 1e6, U / C * 1e-12, C * U * U * 1e9 / 2], "nC", "Q = C · U = %s pF · %d V ≈ <b>%s nC</b>." % (num(C * 1e12), U, num(C * U * 1e9)))
    if k == "E":
        E = U / d
        return nq("Zwischen zwei Platten im Abstand %s mm liegt die Spannung %d V. Wie groß ist die Feldstärke?" % (num(d * 1000), U), E,
                  [U * d, U / (d * 1000), d / U * 1e6, U / d / 2], "V/m", "E = U : d = %d V : %s m ≈ <b>%s V/m</b>." % (U, num(d), num(E)))
    W = 0.5 * C * U * U
    return nq("Welche Energie speichert ein Kondensator mit C = %s pF bei %d V?" % (num(C * 1e12), U), W * 1e9,
              [C * U * U * 1e9, 0.5 * C * U * 1e9, C * U * 1e9, 0.25 * C * U * U * 1e9], "nJ", "W = ½ · C · U² = ½ · %s pF · (%d V)² ≈ <b>%s nJ</b>." % (num(C * 1e12), U, num(W * 1e9)))


@mk("p_magnet")
def p_magnet(R, lv):
    k = R.choice(["lorentz", "radius", "induktion", "spule"])
    if k == "lorentz":
        v = R.choice([1, 2, 3, 5, 8]) * 10 ** R.choice([5, 6])
        B = R.choice([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        F = QE * v * B
        return nq("Ein Elektron fliegt mit %s m/s senkrecht durch ein Magnetfeld mit B = %s T. Wie groß ist die Lorentzkraft? (e = 1,602 · 10⁻¹⁹ C)" % (num(v), num(B)),
                  F, [QE * v / B, QE * B / v, v * B, QE * v * B * 2], "N", "F = e · v · B = 1,602 · 10⁻¹⁹ · %s · %s ≈ <b>%s N</b>." % (num(v), num(B), num(F)))
    if k == "radius":
        v = R.choice([1, 2, 3, 4, 5]) * 1e6
        B = R.choice([0.5, 1, 2, 5, 10]) * 1e-3
        r = ME * v / (QE * B)
        return nq("Ein Elektron (m = 9,109 · 10⁻³¹ kg) fliegt mit %s m/s senkrecht in ein Magnetfeld mit B = %s mT. Welchen Radius hat seine Kreisbahn?" % (num(v), num(B * 1000)),
                  r * 100, [QE * B / (ME * v) / 100, ME * v * v / (QE * B) * 100, ME / (QE * B * v) * 1e10, ME * v / (QE * B) * 200], "cm",
                  "Lorentzkraft = Zentripetalkraft: r = m · v : (e · B) ≈ <b>%s cm</b>." % num(r * 100))
    if k == "induktion":
        B = R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 0.8])
        l = R.choice([0.1, 0.2, 0.25, 0.4, 0.5])
        v = R.choice([1, 2, 3, 4, 5, 10])
        U = B * l * v
        return nq("Ein Leiterstab (Länge %s m) bewegt sich mit %d m/s senkrecht durch ein Magnetfeld mit B = %s T. Welche Spannung wird induziert?" % (num(l), v, num(B)),
                  U, [B * v / l, B * l / v, l * v / B, B * l * v * 2], "V", "U = B · l · v = %s · %s · %d = <b>%s V</b>." % (num(B), num(l), v, num(U)))
    n = R.choice([100, 200, 300, 400, 500, 1000])
    l = R.choice([0.1, 0.2, 0.25, 0.4, 0.5])
    I = R.choice([0.5, 1, 1.5, 2, 3, 5])
    B = MU0 * n * I / l
    return nq("Eine lange Spule hat %d Windungen, die Länge %s m und führt %s A. Wie groß ist die magnetische Flussdichte im Inneren? (μ₀ = 1,257 · 10⁻⁶ T · m/A)"
              % (n, num(l), num(I)), B * 1000, [MU0 * n * l / I * 1000, MU0 * I / l * 1000, MU0 * n * I * l * 1000, MU0 * n * I / l * 2000], "mT",
              "B = μ₀ · n · I : l = 1,257 · 10⁻⁶ · %d · %s : %s ≈ <b>%s mT</b>." % (n, num(I), num(l), num(B * 1000)))


@mk("p_quanten")
def p_quanten(R, lv):
    k = R.choice(["photo", "photon", "broglie", "wasserstoff"])
    if k == "photo":
        lam = R.choice([180, 200, 220, 230, 250, 260, 280, 300, 320, 350, 380, 400, 420, 450])
        W, met = R.choice([(2.28, "Natrium"), (2.25, "Kalium"), (4.33, "Zink"), (2.14, "Cäsium"), (4.7, "Kupfer")])
        Eph = H * C0 / (lam * 1e-9) / QE
        Ek = Eph - W
        if Ek <= 0.05:
            return None
        return nq("Licht der Wellenlänge %d nm fällt auf %s (Austrittsarbeit %s eV). Welche maximale kinetische Energie haben die Elektronen?" % (lam, met, num(W)),
                  Ek, [Eph, Eph + W, W, Ek * 2], "eV", "E = h · c : λ ≈ %s eV. E_kin = E − W = %s − %s ≈ <b>%s eV</b>." % (num(Eph), num(Eph), num(W), num(Ek)))
    if k == "photon":
        lam = R.choice([380, 400, 420, 450, 480, 500, 520, 550, 580, 600, 620, 650, 680, 700, 750])
        E = H * C0 / (lam * 1e-9) / QE
        return nq("Welche Energie hat ein Photon mit der Wellenlänge %d nm? (h = 6,626 · 10⁻³⁴ J · s, c = 3,00 · 10⁸ m/s)" % lam, E,
                  [H * lam * 1e-9 / C0 / QE * 1e33, H * C0 / lam / QE * 1e-9, E * 2, C0 / (lam * 1e-9) / 1e15], "eV",
                  "E = h · c : λ ≈ %s J ≈ <b>%s eV</b>." % (num(E * QE), num(E)))
    if k == "broglie":
        v = R.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8]) * 10 ** R.choice([5, 6])
        lam = H / (ME * v)
        return nq("Welche De-Broglie-Wellenlänge hat ein Elektron mit der Geschwindigkeit %s m/s?" % num(v), lam * 1e9,
                  [ME * v / H * 1e-9, H * ME * v * 1e40, H / (ME * v * v) * 1e15, lam * 2e9], "nm", "λ = h : (m · v) = 6,626 · 10⁻³⁴ : (9,109 · 10⁻³¹ · %s) ≈ <b>%s nm</b>." % (num(v), num(lam * 1e9)))
    n2 = R.randint(1, 3)
    n1 = R.randint(n2 + 1, n2 + 4)
    dE = 13.6 * (1 / n2 ** 2 - 1 / n1 ** 2)
    lam = H * C0 / (dE * QE) * 1e9
    if R.random() < 0.5:
        return nq("Im Wasserstoffatom (Eₙ = −13,6 eV : n²) springt ein Elektron von n = %d nach n = %d. Welche Energie hat das ausgesandte Photon?" % (n1, n2), dE,
                  [13.6 / n1 ** 2, 13.6 / (n1 - n2) ** 2, 13.6 * (1 / n2 - 1 / n1), 13.6 * (1 / n2 ** 2 + 1 / n1 ** 2)], "eV",
                  "ΔE = 13,6 eV · (1 : %d² − 1 : %d²) ≈ <b>%s eV</b>." % (n2, n1, num(dE)))
    return nq("Ein Elektron im Wasserstoffatom springt von n = %d nach n = %d (ΔE = %s eV). Welche Wellenlänge hat das Licht?" % (n1, n2, num(dE)), lam,
              [lam / 2, lam * 2, dE * 100, C0 / (dE * QE / H) * 1e6], "nm", "λ = h · c : ΔE ≈ <b>%s nm</b>." % num(lam))


@mk("p_zerfall")
def p_zerfall(R, lv):
    nuk, T, unit = R.choice([("Iod-131", 8.0, "Tage"), ("Cobalt-60", 5.27, "Jahre"), ("Kohlenstoff-14", 5730, "Jahre"), ("Radon-222", 3.8, "Tage"),
                             ("Caesium-137", 30.2, "Jahre"), ("Technetium-99m", 6.0, "Stunden"), ("Strontium-90", 28.8, "Jahre")])
    if R.random() < 0.5:
        n = R.randint(1, 5)
        N0 = R.choice([800, 1000, 1600, 2000, 3200, 6400, 10000])
        t = n * T
        N = N0 / 2 ** n
        dat = {"Tage": "Tagen", "Jahre": "Jahren", "Stunden": "Stunden"}[unit]
        return nq("Eine Probe %s (Halbwertszeit %s %s) enthält %s Kerne. Wie viele sind nach %s %s noch nicht zerfallen?" % (nuk, num(T), unit, num(N0), num(t), dat),
                  N, [N0 - N, N0 / (2 * n) if n > 1 else N0 * 0.75, N0 / 2 ** (n + 1), N0 / 2 ** (n - 1) if n > 1 else N0 / 3], "",
                  "%s : %s = %d Halbwertszeiten. N = %s · (½)^%d = <b>%s</b>." % (num(t), num(T), n, num(N0), n, num(N)))
    frac = R.choice([0.5, 0.25, 0.125, 0.0625])
    n = round(-math.log2(frac))
    return nq("Von einer Probe %s (Halbwertszeit %s %s) ist noch %s %% vorhanden. Wie alt ist sie?" % (nuk, num(T), unit, num(frac * 100)), n * T,
              [T / frac if n > 1 else 3 * T, (n + 1) * T, (n - 1) * T if n > 1 else T / 2, T * n * 2], unit, "%s %% = (½)^%d, also %d Halbwertszeiten: %d · %s = <b>%s %s</b>." % (num(frac * 100), n, n, n, num(T), num(n * T), unit))


@mk("p_mechanik")
def p_mechanik(R, lv):
    k = R.choice(["stoss", "energie", "kraft", "beschl"])
    if k == "stoss":
        m1, m2 = R.choice([1, 2, 3, 4, 5]), R.choice([1, 2, 3, 4, 6])
        v1 = R.choice([2, 3, 4, 6, 8, 10, 12])
        v = m1 * v1 / (m1 + m2)
        return nq("Ein Wagen (%d kg, %d m/s) stößt unelastisch auf einen ruhenden Wagen (%d kg). Mit welcher Geschwindigkeit fahren beide weiter?" % (m1, v1, m2),
                  v, [v1 / 2, m2 * v1 / (m1 + m2), m1 * v1 / m2, v1 * (m1 - m2) / (m1 + m2) if m1 != m2 else v1 / 3], "m/s",
                  "Impulserhaltung: %d · %d = (%d + %d) · v, also v = <b>%s m/s</b>." % (m1, v1, m1, m2, num(v)))
    if k == "energie":
        h = R.choice([1, 2, 5, 10, 15, 20, 30, 45])
        v = math.sqrt(2 * G * h)
        return nq("Ein Körper fällt reibungsfrei aus %d m Höhe. Wie schnell ist er unten? (g = 9,81 m/s²)" % h, v, [2 * G * h, G * h, math.sqrt(G * h), math.sqrt(2 * h)], "m/s",
                  "m · g · h = ½ · m · v², also v = √(2 · g · h) ≈ <b>%s m/s</b>." % num(v))
    if k == "kraft":
        m = R.choice([2, 5, 10, 50, 800, 1200, 1500])
        a = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
        return nq("Welche Kraft beschleunigt einen Körper mit %d kg gleichmäßig mit %s m/s²?" % (m, num(a)), m * a, [m / a, m + a, m * a * G, m * a / 2], "N",
                  "F = m · a = %d · %s = <b>%s N</b>." % (m, num(a), num(m * a)))
    v = R.choice([10, 15, 20, 25, 30])
    t = R.choice([2, 4, 5, 8, 10])
    s = v * t / 2
    return nq("Ein Auto beschleunigt aus dem Stand in %d s gleichmäßig auf %d m/s. Welche Strecke legt es dabei zurück?" % (t, v), s, [v * t, v / t, v * t * t / 2, v * v / t], "m",
              "a = v : t, s = ½ · a · t² = ½ · v · t = ½ · %d · %d = <b>%s m</b>." % (v, t, num(s)))


# ============================================================ Chemie
MM = {"HCl": 36.46, "NaOH": 40.00, "H₂SO₄": 98.08, "NaCl": 58.44, "CaCO₃": 100.09, "H₂O": 18.02, "CO₂": 44.01, "C₆H₁₂O₆": 180.16,
      "NH₃": 17.03, "KOH": 56.11, "CH₃COOH": 60.05, "C₂H₅OH": 46.07, "O₂": 32.00, "CH₄": 16.04, "MgO": 40.30}


@mk("c_stoffmenge")
def c_stoffmenge(R, lv):
    s, M = R.choice(sorted(MM.items()))
    k = R.choice(["n", "m", "c"])
    if k == "n":
        m = R.choice([1, 2, 5, 10, 20, 25, 50, 100, 200])
        n = m / M
        return nq("Welche Stoffmenge sind %d g %s (M = %s g/mol)?" % (m, s, num(M, 4)), n, [m * M, M / m, n * 10, n / 2], "mol", "n = m : M = %d : %s ≈ <b>%s mol</b>." % (m, num(M, 4), num(n)))
    if k == "m":
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1.5, 2, 3])
        return nq("Welche Masse haben %s mol %s (M = %s g/mol)?" % (num(n), s, num(M, 4)), n * M, [M / n, n / M * 1000, n * M / 2, n * M * 10], "g",
                  "m = n · M = %s · %s ≈ <b>%s g</b>." % (num(n), num(M, 4), num(n * M)))
    m = R.choice([1, 2, 4, 5, 10, 20])
    V = R.choice([100, 250, 500, 1000])
    c = m / M / (V / 1000)
    return nq("%d g %s werden in Wasser zu %d mL Lösung gelöst (M = %s g/mol). Wie groß ist die Stoffmengenkonzentration?" % (m, s, V, num(M, 4)), c,
              [m / M / V, m / (V / 1000), m * M / V, c * 2], "mol/L", "n = %d : %s ≈ %s mol; c = n : V = %s mol : %s L ≈ <b>%s mol/L</b>." % (m, num(M, 4), num(m / M), num(m / M), num(V / 1000), num(c)))


@mk("c_ph")
def c_ph(R, lv):
    k = R.choice(["stark", "base", "schwach", "puffer", "titration"])
    if k == "stark":
        e = R.randint(1, 5)
        f = R.choice([1, 2, 5])
        c = f * 10 ** -e
        ph = -math.log10(c)
        return nq("Welchen pH-Wert hat Salzsäure mit c(HCl) = %s mol/L?" % num(c), ph, [e, 14 - ph, ph + 1, -math.log(c)], "", "HCl protolysiert vollständig: pH = −lg %s ≈ <b>%s</b>." % (num(c), num(ph)), d=3)
    if k == "base":
        e = R.randint(1, 4)
        c = 10 ** -e
        return nq("Welchen pH-Wert hat Natronlauge mit c(NaOH) = %s mol/L?" % num(c), 14 - e, [e, 7 + e, 14 + e, 7 - e if e < 7 else 6], "",
                  "pOH = −lg %s = %d, pH = 14 − pOH = <b>%d</b>." % (num(c), e, 14 - e))
    if k == "schwach":
        name, pks = R.choice([("Essigsäure", 4.75), ("Ameisensäure", 3.75), ("Benzoesäure", 4.20), ("Milchsäure", 3.86), ("Propansäure", 4.87)])
        c = R.choice([0.01, 0.05, 0.1, 0.2, 0.5, 1])
        ph = 0.5 * (pks - math.log10(c))
        return nq("Welchen pH-Wert hat eine %s-Lösung mit c = %s mol/L (pKs = %s)?" % (name, num(c), num(pks)), ph,
                  [-math.log10(c), pks - math.log10(c), pks, 0.5 * pks], "", "Schwache Säure: pH = ½ · (pKs − lg c) = ½ · (%s − lg %s) ≈ <b>%s</b>." % (num(pks), num(c), num(ph)))
    if k == "puffer":
        name, pks = R.choice([("Essigsäure/Acetat", 4.75), ("Ammonium/Ammoniak", 9.25), ("Dihydrogenphosphat/Hydrogenphosphat", 7.20), ("Kohlensäure/Hydrogencarbonat", 6.35)])
        ra = R.choice([0.1, 0.2, 0.5, 2, 5, 10])
        ph = pks + math.log10(ra)
        return nq("Ein Puffer (%s, pKs = %s) enthält Base und Säure im Verhältnis c(A⁻) : c(HA) = %s. Welchen pH-Wert hat er?" % (name, num(pks), num(ra)), ph,
                  [pks - math.log10(ra), pks, pks * ra, pks + ra], "", "Henderson-Hasselbalch: pH = pKs + lg(c(A⁻) : c(HA)) = %s + lg %s ≈ <b>%s</b>." % (num(pks), num(ra), num(ph)))
    cb = R.choice([0.1, 0.2, 0.5, 1])
    Vb = R.choice([8, 10, 12.5, 15, 18, 20, 24])
    Va = R.choice([10, 20, 25])
    z = R.choice([1, 2])
    ca = cb * Vb / Va / z
    acid = "Salzsäure" if z == 1 else "Schwefelsäure"
    return nq("%d mL %s werden mit Natronlauge (c = %s mol/L) titriert. Bis zum Äquivalenzpunkt werden %s mL verbraucht. Welche Konzentration hat die Säure?" % (Va, acid, num(cb), num(Vb)),
              ca, [cb * Va / Vb, cb * Vb / Va * (2 if z == 1 else 1), cb * Vb / Va / (2 if z == 1 else 1) / 2 if z == 2 else cb, cb * Vb], "mol/L",
              "n(OH⁻) = %s · %s mL = %s mmol. %s gibt %d H⁺ ab: c = <b>%s mol/L</b>." % (num(cb), num(Vb), num(cb * Vb), acid, z, num(ca)))


POT = [("Li⁺/Li", -3.04), ("K⁺/K", -2.93), ("Mg²⁺/Mg", -2.37), ("Al³⁺/Al", -1.66), ("Zn²⁺/Zn", -0.76), ("Fe²⁺/Fe", -0.44), ("Ni²⁺/Ni", -0.23),
       ("Pb²⁺/Pb", -0.13), ("Cu²⁺/Cu", 0.34), ("Ag⁺/Ag", 0.80), ("Au³⁺/Au", 1.50)]


@mk("c_elektro")
def c_elektro(R, lv):
    if R.random() < 0.6:
        (a, ea), (b, eb) = sorted(R.sample(POT, 2), key=lambda x: x[1])
        U = eb - ea
        if R.random() < 0.5:
            return nq("Eine galvanische Zelle besteht aus den Halbzellen %s (E° = %s V) und %s (E° = %s V). Welche Spannung liefert sie unter Standardbedingungen?" % (a, num(ea), b, num(eb)),
                      U, [abs(ea + eb), abs(ea), eb, U / 2], "V", "U = E°(Kathode) − E°(Anode) = %s − (%s) = <b>%s V</b>." % (num(eb), num(ea), num(U)))
        ka = b.split("/")[1]
        an = a.split("/")[1]
        return it("Zelle aus %s (E° = %s V) und %s (E° = %s V): Welches Metall ist der Minuspol (Anode, wird oxidiert)?" % (a, num(ea), b, num(eb)),
                  an, [ka, "beide Metalle", "keines der Metalle"], "Das unedlere Metall %s (kleineres E°) gibt Elektronen ab und ist der Minuspol." % an)
    M, z, met = R.choice([(63.55, 2, "Kupfer aus Cu²⁺"), (107.87, 1, "Silber aus Ag⁺"), (65.38, 2, "Zink aus Zn²⁺"), (58.69, 2, "Nickel aus Ni²⁺")])
    I = R.choice([0.5, 1, 2, 2.5, 5])
    t = R.choice([10, 20, 30, 60, 90]) * 60
    m = M * I * t / (z * 96485)
    return nq("Bei einer Elektrolyse wird %s abgeschieden. Welche Masse entsteht bei %s A in %d min? (F = 96 485 C/mol)" % (met, num(I), t // 60), m,
              [M * I * t / 96485 if z == 2 else m * 2, M * I * (t / 60) / (z * 96485), m * z * z, M * I / (z * 96485)], "g",
              "n = I · t : (z · F) = %s · %d : (%d · 96 485) mol; m = n · M ≈ <b>%s g</b>." % (num(I), t, z, num(m)))


@mk("c_gleichgewicht")
def c_gleichgewicht(R, lv):
    k = R.choice(["kc", "rgt", "rate"])
    if k == "kc":
        a, b, c, d = (R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 0.8, 1, 2]) for _ in range(4))
        K = c * d / (a * b)
        return nq("Für A + B ⇌ C + D liegen im Gleichgewicht vor: c(A) = %s, c(B) = %s, c(C) = %s, c(D) = %s (jeweils mol/L). Wie groß ist Kc?" % (num(a), num(b), num(c), num(d)),
                  K, [a * b / (c * d), (c + d) / (a + b), c * d, K * 2], "", "Kc = c(C) · c(D) : (c(A) · c(B)) = <b>%s</b>." % num(K))
    if k == "rgt":
        dT = R.choice([10, 20, 30, 40])
        f = 2 ** (dT // 10)
        return nq("Nach der RGT-Regel verdoppelt sich die Reaktionsgeschwindigkeit pro 10 K Temperaturerhöhung. Um welchen Faktor steigt sie bei %d K mehr?" % dT, f,
                  [2 * dT // 10, dT / 10, f * 2, f / 2 if f > 2 else 3], "", "%d K = %d · 10 K: Faktor 2^%d = <b>%d</b>." % (dT, dT // 10, dT // 10, f))
    c1 = R.choice([1, 0.8, 0.6, 0.5, 2, 1.5])
    c2 = round(c1 * R.choice([0.2, 0.25, 0.4, 0.5, 0.6, 0.75]), 3)
    t = R.choice([10, 20, 30, 40, 50, 60])
    v = (c1 - c2) / t
    return nq("Die Konzentration eines Edukts sinkt in %d s von %s mol/L auf %s mol/L. Wie groß ist die mittlere Reaktionsgeschwindigkeit?" % (t, num(c1), num(c2)), v,
              [c2 / t, c1 / t, (c1 - c2) * t, (c1 + c2) / t], "mol/(L · s)", "v = Δc : Δt = (%s − %s) : %d ≈ <b>%s mol/(L · s)</b>." % (num(c1), num(c2), t, num(v)))


ALK = ["Meth", "Eth", "Prop", "But", "Pent", "Hex", "Hept", "Oct", "Non", "Dec"]


def _sub(n):
    return "" if n == 1 else str(n).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


@mk("c_organik")
def c_organik(R, lv):
    cls = R.choice(["an", "en", "in", "ol", "säure"])
    n = R.randint(1 if cls in ("an", "ol", "säure") else 2, 10)
    name = {"an": ALK[n - 1] + "an", "en": ALK[n - 1] + "en", "in": ALK[n - 1] + "in", "ol": ALK[n - 1] + "anol", "säure": ALK[n - 1] + "ansäure"}[cls]
    h = {"an": 2 * n + 2, "en": 2 * n, "in": 2 * n - 2, "ol": 2 * n + 2, "säure": 2 * n}[cls]
    o = {"ol": 1, "säure": 2}.get(cls, 0)
    f = "C%sH%s%s" % (_sub(n), _sub(h), "" if not o else "O" + _sub(o))
    if cls == "säure" and n == 1:
        name = "Methansäure"
    M = 12.01 * n + 1.008 * h + 16.00 * o
    if R.random() < 0.5:
        w = ["C%sH%s%s" % (_sub(n), _sub(hh), "" if not o else "O" + _sub(o)) for hh in (h + 2, h - 2, h + 4, 2 * n) if hh > 0 and hh != h]
        w += ["C%sH%s" % (_sub(n + 1), _sub(h))]
        out = []
        for x in w:
            if x != f and x not in out:
                out.append(x)
        return it("Welche Summenformel hat %s?" % name, f, out[:3], "%s: %d C-Atome, allgemeine Formel der Reihe ergibt <b>%s</b>." % (name, n, f))
    return nq("Wie groß ist die molare Masse von %s (%s)? (M(C) = 12,01, M(H) = 1,008, M(O) = 16,00 g/mol)" % (name, f), M,
              [12.01 * n + 1.008 * (h - 2) + 16 * o, 12.01 * n + 16 * o, 12 * n + h, M + 16], "g/mol", "%d · 12,01 + %d · 1,008%s ≈ <b>%s g/mol</b>." % (n, h, " + %d · 16,00" % o if o else "", num(M, 4)), d=4)


# ============================================================ Biologie
CODE = {}
_AA = {"Phe": ["UUU", "UUC"], "Leu": ["UUA", "UUG", "CUU", "CUC", "CUA", "CUG"], "Ile": ["AUU", "AUC", "AUA"], "Met": ["AUG"], "Val": ["GUU", "GUC", "GUA", "GUG"],
       "Ser": ["UCU", "UCC", "UCA", "UCG", "AGU", "AGC"], "Pro": ["CCU", "CCC", "CCA", "CCG"], "Thr": ["ACU", "ACC", "ACA", "ACG"], "Ala": ["GCU", "GCC", "GCA", "GCG"],
       "Tyr": ["UAU", "UAC"], "Stopp": ["UAA", "UAG", "UGA"], "His": ["CAU", "CAC"], "Gln": ["CAA", "CAG"], "Asn": ["AAU", "AAC"], "Lys": ["AAA", "AAG"],
       "Asp": ["GAU", "GAC"], "Glu": ["GAA", "GAG"], "Cys": ["UGU", "UGC"], "Trp": ["UGG"], "Arg": ["CGU", "CGC", "CGA", "CGG", "AGA", "AGG"],
       "Gly": ["GGU", "GGC", "GGA", "GGG"]}
for _a, _cs in _AA.items():
    for _c in _cs:
        CODE[_c] = _a
SENSE = sorted(c for c in CODE if CODE[c] != "Stopp")
DNAC = {"A": "T", "T": "A", "G": "C", "C": "G"}


@mk("b_dna")
def b_dna(R, lv):
    k = R.choice(["komp", "mrna", "trans"])
    if k == "trans":
        cod = ["AUG"] + [R.choice(SENSE) for _ in range(R.randint(2, 3))]
        m = "".join(cod)
        aa = "-".join(CODE[c] for c in cod)
        w = set()
        for _ in range(20):
            alt = list(cod)
            j = R.randrange(1, len(alt))
            alt[j] = R.choice(SENSE)
            x = "-".join(CODE[c] for c in alt)
            if x != aa:
                w.add(x)
        w = sorted(w)
        if len(w) < 3:
            return None
        return it("Welche Aminosäuresequenz codiert die mRNA 5′-%s-3′? (Codesonne)" % m, aa, R.sample(w, 3), "Codons in Dreiergruppen lesen: %s → <b>%s</b>." % (" ".join(cod), aa))
    s = "".join(R.choice("ATGC") for _ in range(R.randint(6, 9)))
    if k == "komp":
        a = "".join(DNAC[x] for x in s)
        w = [a[::-1], s, a.replace("T", "U")]
        if len(set(w + [a])) < 4:
            return None
        return it("Welcher DNA-Strang ist komplementär zu 3′-%s-5′?" % s, "5′-%s-3′" % a, ["5′-%s-3′" % x for x in w],
                  "A paart mit T, G mit C, die Stränge laufen antiparallel: <b>5′-%s-3′</b>." % a)
    a = "".join(DNAC[x] for x in s).replace("T", "U")
    w = ["".join(DNAC[x] for x in s), s.replace("T", "U"), a[::-1]]
    if len(set(w + [a])) < 4:
        return None
    return it("Der codogene DNA-Strang lautet 3′-%s-5′. Welche mRNA entsteht bei der Transkription?" % s, "5′-%s-3′" % a, ["5′-%s-3′" % x for x in w],
              "Komplementär zum codogenen Strang, mit U statt T: <b>5′-%s-3′</b>." % a)


@mk("b_mutation")
def b_mutation(R, lv):
    c = R.choice(SENSE)
    j = R.randrange(3)
    b = R.choice([x for x in "ACGU" if x != c[j]])
    n = c[:j] + b + c[j + 1:]
    a1, a2 = CODE[c], CODE[n]
    art = "stumme Mutation" if a1 == a2 else ("Nonsense-Mutation" if a2 == "Stopp" else "Missense-Mutation")
    return it("Durch eine Punktmutation wird aus dem Codon %s (%s) das Codon %s. Um welche Mutation handelt es sich?" % (c, a1, n), art,
              [x for x in ("stumme Mutation", "Missense-Mutation", "Nonsense-Mutation", "Rasterschubmutation") if x != art],
              "%s codiert %s. %s." % (n, "ebenfalls " + a1 if a1 == a2 else ("ein Stoppsignal" if a2 == "Stopp" else a2), art[0].upper() + art[1:]))


TRAITS = [("Erbse", "gelbe", "grüne", "Samen"), ("Erbse", "runde", "runzelige", "Samen"), ("Meerschweinchen", "schwarzes", "weißes", "Fell"),
          ("Maus", "graues", "weißes", "Fell"), ("Tomate", "rote", "gelbe", "Früchte"), ("Taufliege", "rote", "weiße", "Augen")]


@mk("b_mendel")
def b_mendel(R, lv):
    org, dom, rez, ms = R.choice(TRAITS)
    k = R.choice(["f2", "rueck", "anteil", "di"])
    if k == "f2":
        pl = {"Erbse": "Erbsenpflanzen", "Meerschweinchen": "Meerschweinchen", "Maus": "Mäuse", "Tomate": "Tomatenpflanzen", "Taufliege": "Taufliegen"}[org]
        return it("Zwei mischerbige %s (Aa) mit dominantem Merkmal (%s %s) werden gekreuzt. In welchem Verhältnis treten die Phänotypen auf?" % (pl, dom, ms),
                  "3 : 1 (%s : %s)" % (dom, rez), ["1 : 1 (%s : %s)" % (dom, rez), "1 : 2 : 1 (%s : %s)" % (dom, rez), "1 : 3 (%s : %s)" % (dom, rez)],
                  "Aa × Aa → AA, Aa, Aa, aa. Drei zeigen das dominante Merkmal: <b>3 : 1</b>.")
    if k == "rueck":
        return it("%s: Ein Individuum mit dem dominanten Merkmal (%s %s) wird mit einem reinerbig rezessiven Partner (aa) gekreuzt. Die Hälfte der Nachkommen hat %s %s. Welchen Genotyp hatte das Individuum?" % (org, dom, ms, rez, ms),
                  "Aa (mischerbig)", ["AA (reinerbig dominant)", "aa (reinerbig rezessiv)", "nicht bestimmbar"], "Testkreuzung: Treten 50 % rezessive Nachkommen auf, war der Elternteil mischerbig: <b>Aa</b>.")
    if k == "anteil":
        n = R.choice([400, 800, 1200, 1600, 2000])
        return nq("Aus der Kreuzung Aa × Aa (%s) gehen %d Nachkommen hervor. Wie viele zeigen erwartungsgemäß das rezessive Merkmal (%s %s)?" % (org, n, rez, ms), n / 4,
                  [n / 2, 3 * n / 4, n / 3, n / 8], "", "Anteil aa = ¼: %d : 4 = <b>%d</b>." % (n, n // 4))
    n = R.choice([160, 320, 480, 640, 800, 1600])
    want = R.choice([(9, "beide dominanten Merkmale"), (1, "beide rezessiven Merkmale"), (3, "nur das erste dominante Merkmal")])
    return nq("Zwei für beide Gene mischerbige Erbsenpflanzen (AaBb × AaBb, unabhängige Vererbung) haben %d Nachkommen. Wie viele zeigen erwartungsgemäß %s?" % (n, want[1]),
              n * want[0] / 16, [n * (want[0] + 1) / 16, n / 4, n * 3 / 16 if want[0] != 3 else n * 9 / 16, n * want[0] / 8], "",
              "Dihybrider Erbgang: 9 : 3 : 3 : 1. Anteil %d/16 von %d = <b>%s</b>." % (want[0], n, num(n * want[0] / 16)))


@mk("b_population")
def b_population(R, lv):
    k = R.choice(["hardy", "fang", "wachstum", "energie"])
    if k == "hardy":
        q = R.choice([0.1, 0.2, 0.3, 0.4, 0.05, 0.02])
        p = 1 - q
        ask = R.choice(["het", "dom"])
        if ask == "het":
            return nq("In einer Population tritt ein rezessives Merkmal mit der Häufigkeit q² = %s auf. Wie groß ist nach Hardy-Weinberg der Anteil der Heterozygoten?" % num(q * q, 4),
                      2 * p * q * 100, [q * 100, p * p * 100, p * q * 100, q * q * 200], "%", "q = √%s = %s, p = %s. 2pq = <b>%s %%</b>." % (num(q * q, 4), num(q), num(p), num(2 * p * q * 100)))
        return nq("Das rezessive Allel hat in einer Population die Frequenz q = %s. Wie viel Prozent sind homozygot dominant?" % num(q), p * p * 100,
                  [p * 100, 2 * p * q * 100, (1 - q * q) * 100, q * q * 100], "%", "p = 1 − q = %s, p² = <b>%s %%</b>." % (num(p), num(p * p * 100)))
    if k == "fang":
        M = R.choice([40, 50, 60, 80, 100, 120])
        n = R.choice([50, 60, 80, 100, 150])
        m = R.choice([5, 8, 10, 12, 15, 20, 25])
        if m >= n or m >= M:
            return None
        N = M * n / m
        return nq("Bei einer Fang-Wiederfang-Methode werden %d Tiere markiert. Später werden %d Tiere gefangen, davon %d markiert. Wie groß ist die Population geschätzt?" % (M, n, m),
                  N, [M * m / n, M + n, n * m / M, M * n], "Tiere", "N = M · n : m = %d · %d : %d ≈ <b>%s Tiere</b>." % (M, n, m, num(N)))
    if k == "wachstum":
        N0 = R.choice([100, 200, 500, 1000])
        T = R.choice([20, 30, 40, 60])
        t = T * R.randint(2, 6)
        N = N0 * 2 ** (t // T)
        return nq("Eine Bakterienkultur mit %d Zellen verdoppelt sich alle %d Minuten. Wie viele Zellen sind es nach %d Minuten (exponentielles Wachstum)?" % (N0, T, t), N,
                  [N0 * 2 * t / T, N0 * (t // T), N / 2, N0 * 2 ** (t // T + 1)], "", "%d : %d = %d Verdopplungen: %d · 2^%d = <b>%s</b>." % (t, T, t // T, N0, t // T, num(N)))
    E = R.choice([10000, 20000, 50000, 100000, 1000000])
    st = R.randint(2, 4)
    res = E * 0.1 ** (st - 1)
    names = ["Produzenten", "Primärkonsumenten", "Sekundärkonsumenten", "Tertiärkonsumenten"]
    return nq("Die Produzenten binden %s kJ. Etwa 10 %% der Energie gehen auf die nächste Trophiestufe über. Wie viel Energie erreicht die Stufe der %s?" % (num(E), names[st - 1]),
              res, [E * 0.1 ** st, E * 0.9 ** (st - 1), E / (st * 10), res * 2], "kJ", "%d Übergänge mit je 10 %%: %s · 0,1^%d = <b>%s kJ</b>." % (st - 1, num(E), st - 1, num(res)))


@mk("b_neuro")
def b_neuro(R, lv):
    k = R.choice(["v", "zeit", "nernst"])
    if k == "v":
        s = R.choice([0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5])
        t = R.choice([4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40])
        v = s / (t / 1000)
        faser = "markhaltige" if v > 20 else "marklose"
        return nq("Ein Aktionspotenzial legt auf einem Axon %s m in %d ms zurück. Wie groß ist die Leitungsgeschwindigkeit?" % (num(s), t), v,
                  [s / t, s * t, v / 10, t / s], "m/s", "v = s : t = %s m : %s s = <b>%s m/s</b> (typisch für %s Fasern)." % (num(s), num(t / 1000), num(v), faser))
    if k == "zeit":
        v = R.choice([1, 2, 50, 80, 100, 120])
        s = R.choice([0.5, 1, 1.5])
        t = s / v * 1000
        return nq("Wie lange braucht ein Aktionspotenzial für %s m bei einer Leitungsgeschwindigkeit von %d m/s?" % (num(s), v), t, [v / s, s * v, t / 1000 if t / 1000 > 0.001 else t * 10, t * 2], "ms",
                  "t = s : v = %s : %d s = <b>%s ms</b>." % (num(s), v, num(t)))
    ci, co, ion = R.choice([(140, 5, "K⁺"), (150, 4, "K⁺"), (12, 145, "Na⁺"), (15, 150, "Na⁺"), (130, 4, "K⁺")])
    E = 61.5 * math.log10(co / ci)
    sg = "−" if E < 0 else "+"
    av = abs(E)
    q = "Berechne das Gleichgewichtspotenzial für %s mit c(innen) = %d mmol/L und c(außen) = %d mmol/L (E = 61,5 mV · lg(c außen : c innen))." % (ion, ci, co)
    return it(q, "%s%s mV" % (sg, num(av)), ["%s%s mV" % ("+" if sg == "−" else "−", num(av)), "%s%s mV" % (sg, num(av / 2)), "%s%s mV" % (sg, num(av * 2))],
              "E = 61,5 mV · lg(%d : %d) ≈ <b>%s%s mV</b>." % (co, ci, sg, num(av)))


# ============================================================ Deutsch
WERKE = [  # (Werk, Autor, Epoche, Gattung, Jahr)
    ("Simplicissimus", "Hans Jakob Christoffel von Grimmelshausen", "Barock", "Roman", 1668),
    ("Nathan der Weise", "Gotthold Ephraim Lessing", "Aufklärung", "Drama", 1779),
    ("Emilia Galotti", "Gotthold Ephraim Lessing", "Aufklärung", "Drama", 1772),
    ("Minna von Barnhelm", "Gotthold Ephraim Lessing", "Aufklärung", "Drama", 1767),
    ("Die Leiden des jungen Werthers", "Johann Wolfgang von Goethe", "Sturm und Drang", "Roman", 1774),
    ("Die Räuber", "Friedrich Schiller", "Sturm und Drang", "Drama", 1781),
    ("Kabale und Liebe", "Friedrich Schiller", "Sturm und Drang", "Drama", 1784),
    ("Iphigenie auf Tauris", "Johann Wolfgang von Goethe", "Klassik", "Drama", 1787),
    ("Faust. Der Tragödie erster Teil", "Johann Wolfgang von Goethe", "Klassik", "Drama", 1808),
    ("Wilhelm Tell", "Friedrich Schiller", "Klassik", "Drama", 1804),
    ("Maria Stuart", "Friedrich Schiller", "Klassik", "Drama", 1800),
    ("Der Sandmann", "E. T. A. Hoffmann", "Romantik", "Erzählung", 1816),
    ("Aus dem Leben eines Taugenichts", "Joseph von Eichendorff", "Romantik", "Novelle", 1826),
    ("Heinrich von Ofterdingen", "Novalis", "Romantik", "Roman", 1802),
    ("Woyzeck", "Georg Büchner", "Vormärz", "Drama", 1836),
    ("Dantons Tod", "Georg Büchner", "Vormärz", "Drama", 1835),
    ("Deutschland. Ein Wintermärchen", "Heinrich Heine", "Vormärz", "Versepos", 1844),
    ("Effi Briest", "Theodor Fontane", "Realismus", "Roman", 1896),
    ("Der Schimmelreiter", "Theodor Storm", "Realismus", "Novelle", 1888),
    ("Die Judenbuche", "Annette von Droste-Hülshoff", "Realismus", "Novelle", 1842),
    ("Die Weber", "Gerhart Hauptmann", "Naturalismus", "Drama", 1892),
    ("Bahnwärter Thiel", "Gerhart Hauptmann", "Naturalismus", "Novelle", 1888),
    ("Der Tod in Venedig", "Thomas Mann", "Moderne", "Novelle", 1912),
    ("Buddenbrooks", "Thomas Mann", "Moderne", "Roman", 1901),
    ("Die Verwandlung", "Franz Kafka", "Moderne", "Erzählung", 1915),
    ("Der Process", "Franz Kafka", "Moderne", "Roman", 1925),
    ("Berlin Alexanderplatz", "Alfred Döblin", "Moderne", "Roman", 1929),
    ("Fräulein Else", "Arthur Schnitzler", "Moderne", "Novelle", 1924),
    ("Die Dreigroschenoper", "Bertolt Brecht", "Moderne", "Drama", 1928),
    ("Mutter Courage und ihre Kinder", "Bertolt Brecht", "Exilliteratur", "Drama", 1941),
    ("Das siebte Kreuz", "Anna Seghers", "Exilliteratur", "Roman", 1942),
    ("Draußen vor der Tür", "Wolfgang Borchert", "Nachkriegsliteratur", "Drama", 1947),
    ("Andorra", "Max Frisch", "Nachkriegsliteratur", "Drama", 1961),
    ("Homo faber", "Max Frisch", "Nachkriegsliteratur", "Roman", 1957),
    ("Der Besuch der alten Dame", "Friedrich Dürrenmatt", "Nachkriegsliteratur", "Drama", 1956),
    ("Die Physiker", "Friedrich Dürrenmatt", "Nachkriegsliteratur", "Drama", 1962),
    ("Die Blechtrommel", "Günter Grass", "Nachkriegsliteratur", "Roman", 1959),
    ("Die verlorene Ehre der Katharina Blum", "Heinrich Böll", "Nachkriegsliteratur", "Erzählung", 1974),
    ("Der geteilte Himmel", "Christa Wolf", "Nachkriegsliteratur", "Erzählung", 1963),
    ("Der Vorleser", "Bernhard Schlink", "Gegenwartsliteratur", "Roman", 1995),
    ("Tschick", "Wolfgang Herrndorf", "Gegenwartsliteratur", "Roman", 2010),
    ("Corpus Delicti", "Juli Zeh", "Gegenwartsliteratur", "Roman", 2009),
]
EPOCHEN = ["Barock", "Aufklärung", "Sturm und Drang", "Klassik", "Romantik", "Vormärz", "Realismus", "Naturalismus", "Moderne", "Exilliteratur",
           "Nachkriegsliteratur", "Gegenwartsliteratur"]


@mk("d_werke")
def d_werke(R, lv):
    w, a, ep, ga, j = R.choice(WERKE)
    k = R.choice(["autor", "epoche", "werk", "gattung", "frueh"])
    if k == "autor":
        others = sorted({x[1] for x in WERKE if x[1] != a})
        return it("Wer schrieb „%s“?" % w, a, R.sample(others, 3), "„%s“ (%d) stammt von %s." % (w, j, a))
    if k == "epoche":
        i = EPOCHEN.index(ep)
        near = [e for e in EPOCHEN[max(0, i - 2):i + 3] if e != ep]
        return it("Welcher Epoche wird „%s“ von %s zugeordnet?" % (w, a), ep, R.sample(near, 3) if len(near) >= 3 else R.sample([e for e in EPOCHEN if e != ep], 3),
                  "„%s“ (%d) gehört zur Epoche %s." % (w, j, ep))
    if k == "werk":
        others = sorted({x[0] for x in WERKE if x[1] != a})
        return it("Welches Werk stammt von %s?" % a, w, R.sample(others, 3), "„%s“ ist ein Werk von %s." % (w, a))
    if k == "gattung":
        g = ["Drama", "Roman", "Novelle", "Erzählung"]
        if ga not in g:
            return None
        return it("Zu welcher Gattung gehört „%s“ von %s?" % (w, a), ga, [x for x in g if x != ga], "„%s“ ist ein%s %s." % (w, "e" if ga in ("Novelle", "Erzählung") else "", ga))
    xs = R.sample(WERKE, 4)
    if len({x[4] for x in xs}) < 4:
        return None
    first = min(xs, key=lambda x: x[4])
    return it("Welches dieser Werke erschien zuerst?", "„%s“" % first[0], ["„%s“" % x[0] for x in xs if x is not first],
              "; ".join("%s: %d" % (x[0], x[4]) for x in sorted(xs, key=lambda x: x[4])) + ".")


REIM = [["Haus", "Maus", "raus", "Strauß", "aus"], ["Baum", "Traum", "Raum", "kaum", "Schaum"], ["Licht", "nicht", "Gedicht", "Pflicht", "Sicht"],
        ["Herz", "Schmerz", "Scherz", "Erz", "März"], ["Nacht", "Macht", "lacht", "sacht", "Pracht"], ["Wind", "Kind", "geschwind", "sind", "blind"],
        ["Meer", "schwer", "leer", "her", "sehr"], ["Zeit", "weit", "Leid", "bereit", "Kleid"], ["Land", "Hand", "Sand", "Band", "Wand"],
        ["Mond", "wohnt", "lohnt", "verschont", "thront"], ["Feld", "Welt", "Geld", "Held", "fällt"], ["Glück", "zurück", "Stück", "Brück", "entrückt"],
        ["Tag", "mag", "lag", "Schlag", "vermag"], ["Stern", "fern", "gern", "Kern", "Herrn"], ["Wald", "bald", "kalt", "alt", "Halt"]]
SCHEMA = [("aabb", "Paarreim"), ("abab", "Kreuzreim"), ("abba", "umarmender Reim"), ("aabccb", "Schweifreim")]


@mk("d_reim")
def d_reim(R, lv):
    pat, name = R.choice(SCHEMA)
    fams = R.sample(REIM, len(set(pat)))
    used = {}
    words = []
    for ch in pat:
        f = fams[ord(ch) - 97]
        pool = [x for x in f if x not in words]
        w = R.choice(pool)
        words.append(w)
    ask = R.choice(["name", "schema"])
    if ask == "name":
        return it("Die Verse einer Strophe enden auf: %s. Welches Reimschema liegt vor?" % " – ".join(words), name, [n for p, n in SCHEMA if n != name],
                  "Reimschema %s: <b>%s</b>." % (pat, name))
    wrong = sorted({p for p, n in SCHEMA if len(p) == len(pat) and p != pat} | ({"abcd", "aaaa", "abcb"} if len(pat) == 4 else {"abcabc", "aabbcc", "ababcc"}))
    return it("Die Verse einer Strophe enden auf: %s. Wie lautet das Reimschema?" % " – ".join(words), pat, R.sample([w for w in wrong if w != pat], 3),
              "Gleiche Buchstaben für Verse, die sich reimen: <b>%s</b> (%s)." % (pat, name))


KONJ = {"haben": "habe", "sein": "sei", "können": "könne", "müssen": "müsse", "wollen": "wolle", "kommen": "komme", "gehen": "gehe", "wissen": "wisse",
        "sehen": "sehe", "geben": "gebe", "nehmen": "nehme", "werden": "werde", "dürfen": "dürfe", "sollen": "solle", "arbeiten": "arbeite", "lesen": "lese"}
IND = {"haben": "hat", "sein": "ist", "können": "kann", "müssen": "muss", "wollen": "will", "kommen": "kommt", "gehen": "geht", "wissen": "weiß",
       "sehen": "sieht", "geben": "gibt", "nehmen": "nimmt", "werden": "wird", "dürfen": "darf", "sollen": "soll", "arbeiten": "arbeitet", "lesen": "liest"}
KII = {"haben": "hätte", "sein": "wäre", "können": "könnte", "müssen": "müsste", "wollen": "wollte", "kommen": "käme", "gehen": "ginge", "wissen": "wüsste",
       "sehen": "sähe", "geben": "gäbe", "nehmen": "nähme", "werden": "würde", "dürfen": "dürfte", "sollen": "sollte", "arbeiten": "arbeitete", "lesen": "läse"}
SPRECH = ["Die Ministerin", "Der Trainer", "Die Autorin", "Der Bürgermeister", "Die Sprecherin", "Der Zeuge", "Die Forscherin", "Der Schulleiter"]
ERG = {"haben": "keine Zeit", "sein": "zufrieden", "können": "das Problem lösen", "müssen": "früher aufstehen", "wollen": "mehr Geld investieren",
       "kommen": "morgen pünktlich", "gehen": "nach Hause", "wissen": "nichts davon", "sehen": "keine Gefahr", "geben": "nicht auf", "nehmen": "die Kritik ernst",
       "werden": "bald entscheiden", "dürfen": "nicht teilnehmen", "sollen": "mehr üben", "arbeiten": "an einem neuen Projekt", "lesen": "jeden Tag Zeitung"}


@mk("d_konjunktiv")
def d_konjunktiv(R, lv):
    v = R.choice(sorted(KONJ))
    sp = R.choice(SPRECH)
    rest = ERG[v]
    if v in ("können", "müssen", "wollen", "dürfen", "sollen", "werden"):
        sent = "Sie sagte, man ____ %s." % rest
        e_ = "Konjunktiv I von „%s“: man %s." % (v, KONJ[v])
    else:
        pr = "sie" if sp.startswith("Die ") else "er"
        sent = "%s sagt, %s ____ %s." % (sp, pr, rest)
        e_ = "Indirekte Rede im Konjunktiv I: %s %s." % (pr, KONJ[v])
    return it("Indirekte Rede: Welche Form passt? %s" % sent, KONJ[v], [IND[v], KII[v], v], e_ + " Der Indikativ (%s) gibt die Rede nicht als fremd wieder; der Konjunktiv II (%s) steht nur als Ersatzform." % (IND[v], KII[v]))


SUBJ = [("weil", "kausal"), ("obwohl", "konzessiv"), ("damit", "final"), ("wenn", "konditional"), ("nachdem", "temporal"), ("sodass", "konsekutiv"),
        ("während", "temporal"), ("falls", "konditional"), ("da", "kausal"), ("bevor", "temporal")]
HS = ["Lena bleibt zu Hause", "Der Zug hatte Verspätung", "Wir übten jeden Tag", "Tom las den Roman", "Die Klasse fuhr nach Weimar",
      "Mia schrieb die Erörterung", "Das Theater war ausverkauft", "Der Autor überarbeitete das Drama"]
NS = {"weil": "es stark regnet", "obwohl": "das Wetter schön war", "damit": "die Prüfung gelingt", "wenn": "die Zeit reicht", "nachdem": "der Unterricht endete",
      "sodass": "alle zufrieden waren", "während": "die anderen schliefen", "falls": "noch Fragen bestehen", "da": "die Bibliothek geschlossen war",
      "bevor": "die Ferien begannen"}


@mk("d_satz")
def d_satz(R, lv):
    c, art = R.choice(SUBJ)
    hs = R.choice(HS)
    s = "%s, %s %s." % (hs, c, NS[c])
    if R.random() < 0.5:
        return it("Welches semantische Verhältnis drückt der Nebensatz aus? „%s“" % s, art,
                  R.sample(sorted({a for _, a in SUBJ if a != art}), 3), "„%s“ leitet einen %sen Nebensatz ein." % (c, art))
    wrong = ["%s %s %s." % (hs, c, NS[c]), "%s %s, %s." % (hs, c, NS[c]), "%s, %s, %s." % (hs, c, NS[c])]
    return it("Welcher Satz ist richtig gesetzt?", s, wrong, "Vor der Konjunktion „%s“ steht ein Komma, weil sie einen Nebensatz einleitet." % c)


@mk("b_zelle")
def b_zelle(R, lv):
    k = R.choice(["mm", "km", "mikro", "real"])
    if k == "mm":
        vmax = R.choice([10, 20, 40, 50, 60, 80, 100])
        Km = R.choice([0.5, 1, 2, 2.5, 4, 5])
        S = R.choice([0.5, 1, 2, 3, 4, 5, 8, 10, 20])
        v = vmax * S / (Km + S)
        return nq("Ein Enzym hat v<sub>max</sub> = %d µmol/min und K<sub>M</sub> = %s mmol/L. Wie groß ist die Reaktionsgeschwindigkeit bei c(S) = %s mmol/L? (v = v<sub>max</sub> · c(S) : (K<sub>M</sub> + c(S)))"
                  % (vmax, num(Km), num(S)), v, [vmax * S / Km, vmax / 2, vmax * Km / (Km + S), vmax * S / (Km * S + 1) + 1], "µmol/min",
                  "v = %d · %s : (%s + %s) ≈ <b>%s µmol/min</b>." % (vmax, num(S), num(Km), num(S), num(v)))
    if k == "km":
        vmax = R.choice([12, 20, 30, 40, 50, 60, 90])
        Km = R.choice([0.2, 0.5, 1, 1.5, 2, 3, 5])
        if vmax / 2 in (Km * 2, Km / 2, Km):
            return None
        return it("Bei welcher Substratkonzentration erreicht ein Enzym (v<sub>max</sub> = %d µmol/min, K<sub>M</sub> = %s mmol/L) die Hälfte seiner Maximalgeschwindigkeit?" % (vmax, num(Km)),
                  "%s mmol/L" % num(Km), ["%s mmol/L" % num(Km * 2), "%s mmol/L" % num(vmax / 2), "%s mmol/L" % num(Km / 2)],
                  "K<sub>M</sub> ist definiert als die Substratkonzentration bei v = ½ v<sub>max</sub>: <b>%s mmol/L</b>." % num(Km))
    ok = R.choice([5, 10, 12, 15])
    ob = R.choice([4, 10, 20, 40, 60, 100])
    V = ok * ob
    if k == "mikro":
        return nq("Ein Mikroskop hat ein %d×-Okular und ein %d×-Objektiv. Wie groß ist die Gesamtvergrößerung?" % (ok, ob), V, [ok + ob, ob / ok if ob > ok else ok / ob, V * 10, V / 2], "fach",
                  "Gesamtvergrößerung = Okular · Objektiv = %d · %d = <b>%d-fach</b>." % (ok, ob, V))
    bild = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20])
    real = bild / V * 1000
    return nq("Im Mikroskop (Gesamtvergrößerung %d-fach) erscheint eine Zelle %d mm groß. Wie groß ist sie wirklich?" % (V, bild), real,
              [bild * V, bild / V, real * 10, real / 10], "µm", "Wirkliche Größe = Bildgröße : Vergrößerung = %d mm : %d = %s mm = <b>%s µm</b>." % (bild, V, num(bild / V), num(real)))

import de_abitur_own2  # noqa: E402,F401  (weitere Wissensaufgaben)
