# -*- coding: utf-8 -*-
"""Eigen oefenvragen voor het eindexamen (nl_exam): rekenvragen natuurkunde, scheikunde en biologie en groepsvragen.
MAKERS[naam] = f(R, lv) → vraag. Getallen met nl_sci.num (komma), g = 9,81 m/s² (BINAS)."""
import math
from fractions import Fraction as F
from nl_sci import it, num, nq

MAKERS = {}
G = 9.81
NA = 6.02e23


def reg(name):
    def d(f):
        MAKERS[name] = f
        return f
    return d


def cap(s):
    return s[0].upper() + s[1:]


# ------------------------------------------------------------------ groepen, tabellen, waar of niet waar
def member(R, groups):
    names = sorted(groups)
    g = R.choice(names)
    mine = groups[g]
    other = sorted({x for h in names if h != g for x in groups[h] if x not in mine})
    if len(other) < 3 or len(mine) < 3:
        return None
    if R.random() < 0.55:
        a = R.choice(mine)
        xs = [a] + R.sample(other, 3)
        R.shuffle(xs)
        return it("Welk begrip hoort in de groep ‘%s’: %s?" % (g, ", ".join(xs)), a, [x for x in xs if x != a], "%s hoort in de groep ‘%s’." % (cap(a), g))
    a = R.choice(other)
    xs = [a] + R.sample(mine, 3)
    R.shuffle(xs)
    return it("Welk begrip hoort NIET in de groep ‘%s’: %s?" % (g, ", ".join(xs)), a, [x for x in xs if x != a],
              "%s hoort niet in de groep ‘%s’; de andere drie wel." % (cap(a), g))


def grouper(name, *sets):
    MAKERS[name] = lambda R, lv: member(R, R.choice(sets))


def tf(R, true, false, topic):
    if R.random() < 0.5:
        a = R.choice(true)
        return it("Welke uitspraak over %s is juist?" % topic, a, [f for f, _ in R.sample(false, 3)], a)
    f, c = R.choice(false)
    return it("Welke uitspraak over %s is onjuist?" % topic, f, R.sample(true, 3), "‘%s’ is onjuist: %s" % (f.rstrip("."), c))


def tfm(name, true, false, topic):
    MAKERS[name] = lambda R, lv: tf(R, true, false, topic)


def pick(R, *fs):
    return R.choice(fs)()


def rr(R, a, b, step=1):
    return R.randrange(a, b + 1, step)


# ================================================================== natuurkunde
@reg("n_beweging")
def n_beweging(R, lv):
    def gem():
        s, t = rr(R, 6, 60), R.choice([15, 20, 24, 30, 40, 45, 48, 50, 60, 75, 80, 90])
        v = s / (t / 60)
        return nq("Een fietser legt %s km af in %d minuten. Wat is de gemiddelde snelheid?" % (num(s), t), v, [s / t, s * t / 60, v / 3.6], "km/h",
                  "v = s : t = %s km : %s h = %s km/h." % (num(s), num(t / 60), num(v)))

    def omreken():
        v = R.choice([18, 36, 54, 72, 90, 108, 126, 144, 27, 45, 63, 81, 99, 117])
        return nq("Een auto rijdt %d km/h. Hoeveel m/s is dat?" % v, v / 3.6, [v * 3.6, v / 60, v / 36], "m/s", "%d km/h : 3,6 = %s m/s." % (v, num(v / 3.6)))

    def versnel():
        v, t = rr(R, 8, 40), rr(R, 2, 16)
        a = v / t
        return nq("Een auto trekt vanuit stilstand op en heeft na %d s een snelheid van %d m/s. Hoe groot is de gemiddelde versnelling?" % (t, v), a,
                  [v * t, t / v, v / (2 * t)], "m/s²", "a = Δv : Δt = %d : %d = %s m/s²." % (v, t, num(a)))

    def afstand():
        a, t = R.choice([0.5, 1.5, 2, 2.5, 3, 4, 5, 6]), rr(R, 2, 12)
        s = 0.5 * a * t * t
        return nq("Een voorwerp versnelt vanuit stilstand eenparig met %s m/s². Welke afstand legt het af in %d s?" % (num(a), t), s,
                  [a * t * t, a * t, 0.5 * a * t], "m", "s = ½ · a · t² = ½ · %s · %d² = %s m." % (num(a), t, num(s)))

    def val():
        t = R.choice([0.5, 1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4])
        v = G * t
        return nq("Een steen valt vanuit stilstand %s s vrij (zonder luchtweerstand). Hoe groot is de snelheid dan? (g = 9,81 m/s²)" % num(t), v,
                  [G * t * t, 0.5 * G * t * t, G / t], "m/s", "v = g · t = 9,81 · %s = %s m/s." % (num(t), num(v)))

    def remweg():
        v, t = rr(R, 10, 35), rr(R, 2, 8)
        s = v * t / 2
        return nq("Een auto remt eenparig af van %d m/s tot stilstand in %d s. Hoe lang is de remweg?" % (v, t), s, [v * t, v / t, v * t / 4], "m",
                  "s = v_gem · t = (%d : 2) · %d = %s m." % (v, t, num(s)))
    return pick(R, gem, omreken, versnel, afstand, val, remweg)


@reg("n_kracht")
def n_kracht(R, lv):
    def newton():
        m, a = R.choice([2, 5, 8, 12, 25, 40, 60, 75, 900, 1200, 1500]), R.choice([0.5, 1.5, 2, 2.5, 3, 4, 6])
        return nq("Een voorwerp met een massa van %s kg krijgt een versnelling van %s m/s². Hoe groot is de resulterende kracht?" % (num(m), num(a)), m * a,
                  [m / a, a / m, m + a], "N", "F_res = m · a = %s · %s = %s N." % (num(m), num(a), num(m * a)))

    def zwaarte():
        m = R.choice([0.25, 0.5, 2, 4, 5, 12, 35, 50, 62, 75, 80])
        return nq("Hoe groot is de zwaartekracht op een voorwerp van %s kg? (g = 9,81 m/s²)" % num(m), m * G, [m, m / G, m * G * 10], "N",
                  "F_z = m · g = %s · 9,81 = %s N." % (num(m), num(m * G)))

    def netto():
        a, b = rr(R, 120, 900, 10), rr(R, 20, 110, 10)
        return nq("Op een kar werkt een kracht van %d N naar voren en een wrijvingskracht van %d N naar achteren. Hoe groot is de resulterende kracht?" % (a, b),
                  a - b, [a + b, (a + b) / 2, a], "N", "Tegengesteld gericht: %d − %d = %d N naar voren." % (a, b, a - b))

    def veer():
        C, u = R.choice([20, 40, 50, 80, 120, 200, 250, 400]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15])
        return nq("Een veer met een veerconstante van %d N/m wordt %d cm uitgerekt. Hoe groot is de veerkracht?" % (C, u), C * u / 100,
                  [C * u, C / u, C * u / 10], "N", "F_v = C · u = %d · %s = %s N." % (C, num(u / 100), num(C * u / 100)))

    def druk():
        f, a = R.choice([200, 400, 600, 750, 900, 1200, 2400]), R.choice([0.02, 0.05, 0.1, 0.2, 0.25, 0.4, 0.5])
        return nq("Een kracht van %d N werkt op een oppervlak van %s m². Hoe groot is de druk?" % (f, num(a)), f / a, [f * a, a / f, f / (a * 100)], "Pa",
                  "p = F : A = %d : %s = %s Pa." % (f, num(a), num(f / a)))
    return pick(R, newton, zwaarte, netto, veer, druk)


@reg("n_energie")
def n_energie(R, lv):
    def kin():
        m, v = R.choice([2, 5, 10, 60, 70, 80, 800, 1000, 1200]), R.choice([2, 3, 4, 5, 8, 10, 12, 15, 20, 25])
        e = 0.5 * m * v * v
        return nq("Een voorwerp met een massa van %s kg heeft een snelheid van %d m/s. Hoe groot is de kinetische energie?" % (num(m), v), e,
                  [m * v * v, 0.5 * m * v, m * v], "J", "E_k = ½ · m · v² = ½ · %s · %d² = %s J." % (num(m), v, num(e)))

    def zwaarte():
        m, h = R.choice([0.5, 2, 5, 10, 45, 60, 75, 250]), R.choice([2, 3, 5, 8, 10, 12, 20, 25, 40])
        e = m * G * h
        return nq("Een voorwerp van %s kg wordt %d m omhoog getild. Hoeveel neemt de zwaarte-energie toe? (g = 9,81 m/s²)" % (num(m), h), e,
                  [m * h, 0.5 * m * G * h, G * h], "J", "E_z = m · g · h = %s · 9,81 · %d = %s J." % (num(m), h, num(e)))

    def arbeid():
        f, s = rr(R, 20, 600, 10), R.choice([2, 3, 4, 5, 8, 12, 15, 20, 30])
        return nq("Een kracht van %d N verplaatst een voorwerp %d m in de richting van de kracht. Hoeveel arbeid verricht de kracht?" % (f, s), f * s,
                  [f / s, s / f, f + s], "J", "W = F · s = %d · %d = %s J." % (f, s, num(f * s)))

    def vermogen():
        w, t = rr(R, 600, 9000, 300), R.choice([3, 4, 5, 6, 10, 12, 15, 20, 30])
        return nq("Een motor verricht %s J arbeid in %d s. Hoe groot is het vermogen?" % (num(w), t), w / t, [w * t, t / w, w / (t * 60)], "W",
                  "P = W : t = %s : %d = %s W." % (num(w), t, num(w / t)))

    def rendement():
        ein, frac = rr(R, 200, 2000, 50), R.choice([0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.6, 0.75, 0.8, 0.9])
        nut = ein * frac
        return nq("Een apparaat krijgt %s J energie en levert %s J nuttige energie. Hoe groot is het rendement?" % (num(ein), num(nut)), frac * 100,
                  [ein / nut * 100, (1 - frac) * 100, frac], "%", "η = E_nuttig : E_in × 100%% = %s : %s × 100%% = %s%%." % (num(nut), num(ein), num(frac * 100)))

    def valsnelheid():
        h = R.choice([1.25, 2, 5, 10, 15, 20, 30, 45, 80])
        v = math.sqrt(2 * G * h)
        return nq("Een bal valt %s m naar beneden zonder luchtweerstand. Met welke snelheid komt hij beneden? (g = 9,81 m/s²)" % num(h), v,
                  [math.sqrt(G * h), 2 * G * h, G * h], "m/s", "E_z = E_k: m · g · h = ½ · m · v², dus v = √(2 · 9,81 · %s) = %s m/s." % (num(h), num(v)))
    return pick(R, kin, zwaarte, arbeid, vermogen, rendement, valsnelheid)


@reg("n_cirkel")
def n_cirkel(R, lv):
    def baan():
        r, T = R.choice([0.5, 0.8, 1.2, 2, 3, 5, 10, 25]), R.choice([0.5, 1, 1.5, 2, 4, 5, 8, 12])
        v = 2 * math.pi * r / T
        return nq("Een voorwerp beweegt eenparig in een cirkel met een straal van %s m en een omlooptijd van %s s. Hoe groot is de baansnelheid?" % (num(r), num(T)), v,
                  [math.pi * r / T, 2 * math.pi * T / r, r / T], "m/s", "v = 2πr : T = 2π · %s : %s = %s m/s." % (num(r), num(T), num(v)))

    def mpz():
        m, v, r = R.choice([0.2, 0.5, 2, 60, 75, 800, 1000]), R.choice([2, 3, 4, 5, 8, 10, 15, 20]), R.choice([0.5, 1, 2, 4, 5, 10, 25, 50])
        f = m * v * v / r
        return nq("Een voorwerp van %s kg beweegt met %d m/s in een cirkel met een straal van %s m. Hoe groot is de middelpuntzoekende kracht?" % (num(m), v, num(r)), f,
                  [m * v / r, m * v * v * r, m * v * v / (2 * r)], "N", "F_mpz = m · v² : r = %s · %d² : %s = %s N." % (num(m), v, num(r), num(f)))

    def gravitatie():
        k = R.choice([2, 3, 4, 5, 10])
        return it("De afstand tussen twee massa’s wordt %d keer zo groot. Wat gebeurt er met de gravitatiekracht?" % k, "%d keer zo klein" % (k * k),
                  ["%d keer zo klein" % k, "%d keer zo groot" % (k * k), "%d keer zo klein" % (2 * k) if 2 * k != k * k else "%d keer zo klein" % (k * k * k)],
                  "F_g = G · m · M : r². Als r %d keer zo groot wordt, wordt r² %d keer zo groot en F_g %d keer zo klein." % (k, k * k, k * k))
    return pick(R, baan, mpz, gravitatie)


@reg("n_elek")
def n_elek(R, lv):
    def ohm():
        U, I = R.choice([1.5, 3, 4.5, 6, 9, 12, 24, 230]), R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 1.5, 2, 3])
        return nq("Over een weerstand staat een spanning van %s V; de stroomsterkte is %s A. Hoe groot is de weerstand?" % (num(U), num(I)), U / I,
                  [U * I, I / U, U + I], "Ω", "R = U : I = %s : %s = %s Ω." % (num(U), num(I), num(U / I)))

    def stroom():
        U, Rw = R.choice([6, 9, 12, 24, 230]), R.choice([2, 4, 5, 8, 10, 20, 40, 50, 100])
        return nq("Een weerstand van %d Ω is aangesloten op %d V. Hoe groot is de stroomsterkte?" % (Rw, U), U / Rw, [U * Rw, Rw / U, U - Rw if U > Rw else U + Rw], "A",
                  "I = U : R = %d : %d = %s A." % (U, Rw, num(U / Rw)))

    def verm():
        U, I = R.choice([6, 12, 24, 230]), R.choice([0.5, 1, 1.5, 2, 4, 5, 8, 10])
        return nq("Een apparaat werkt op %d V en de stroomsterkte is %s A. Hoe groot is het vermogen?" % (U, num(I)), U * I, [U / I, I / U, U + I], "W",
                  "P = U · I = %d · %s = %s W." % (U, num(I), num(U * I)))

    def kwh():
        P, t = R.choice([60, 100, 500, 800, 1200, 1500, 2000, 2500]), R.choice([0.5, 1.5, 2, 3, 4, 5, 6, 8, 10])
        e = P * t / 1000
        return nq("Een apparaat van %d W staat %s uur aan. Hoeveel elektrische energie gebruikt het?" % (P, num(t)), e, [P * t, P * t / 100, P / t], "kWh",
                  "E = P · t = %s kW · %s h = %s kWh." % (num(P / 1000), num(t), num(e)))

    def serie():
        a, b = R.choice([2, 3, 4, 5, 6, 10, 12, 20, 30]), R.choice([4, 6, 8, 15, 20, 24, 40, 60])
        if a == b:
            return None
        par = a * b / (a + b)
        if R.random() < 0.5:
            return nq("Twee weerstanden van %d Ω en %d Ω staan in serie. Hoe groot is de vervangingsweerstand?" % (a, b), a + b, [par, a * b, abs(a - b)], "Ω",
                      "In serie: R_v = R₁ + R₂ = %d + %d = %d Ω." % (a, b, a + b))
        return nq("Twee weerstanden van %d Ω en %d Ω staan parallel. Hoe groot is de vervangingsweerstand?" % (a, b), par, [a + b, a * b, (a + b) / 2], "Ω",
                  "Parallel: 1/R_v = 1/%d + 1/%d, dus R_v = %s Ω (kleiner dan de kleinste weerstand)." % (a, b, num(par)))

    def lading():
        I, t = R.choice([0.2, 0.5, 1.5, 2, 3, 4]), R.choice([5, 10, 20, 30, 60, 120])
        return nq("Door een draad loopt %s A gedurende %d s. Hoeveel lading gaat er door de draad?" % (num(I), t), I * t, [I / t, t / I, I + t], "C",
                  "Q = I · t = %s · %d = %s C." % (num(I), t, num(I * t)))
    return pick(R, ohm, stroom, verm, kwh, serie, lading)


@reg("n_golf")
def n_golf(R, lv):
    def golflengte():
        f = R.choice([110, 125, 196, 220, 250, 262, 294, 330, 343, 392, 440, 500, 523, 686, 700, 880, 1000, 1372, 1715, 2000, 3430, 4000])
        return nq("Een geluidsgolf heeft een frequentie van %d Hz. De geluidssnelheid is 343 m/s. Hoe groot is de golflengte?" % f, 343 / f,
                  [f / 343, 343 * f, 343 / (2 * f)], "m", "λ = v : f = 343 : %d = %s m." % (f, num(343 / f)))

    def freq():
        T = R.choice([0.2, 0.25, 0.4, 0.5, 0.8, 1, 1.25, 2, 2.5, 4, 5, 8, 10, 12.5, 16, 20, 25, 40, 50])
        return nq("Een trilling heeft een trillingstijd van %s ms. Hoe groot is de frequentie?" % num(T), 1000 / T, [1 / T, T, 1000 * T], "Hz",
                  "f = 1 : T = 1 : %s s = %s Hz." % (num(T / 1000), num(1000 / T)))

    def snelheid():
        f, l = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 25, 50]), R.choice([0.2, 0.4, 0.5, 0.75, 1.2, 1.5, 2, 2.5, 3, 4])
        return nq("Een golf in een touw heeft een frequentie van %d Hz en een golflengte van %s m. Hoe groot is de golfsnelheid?" % (f, num(l)), f * l,
                  [f / l, l / f, f + l], "m/s", "v = f · λ = %d · %s = %s m/s." % (f, num(l), num(f * l)))

    def echo():
        t = R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.4, 1.5, 1.6, 1.8, 2, 2.4, 2.5, 3])
        return nq("Je roept tegen een rotswand en hoort na %s s de echo. Hoe ver is de wand weg? (v_geluid = 343 m/s)" % num(t), 343 * t / 2,
                  [343 * t, 343 / t, 343 * t / 4], "m", "Het geluid gaat heen en terug: s = v · t : 2 = 343 · %s : 2 = %s m." % (num(t), num(343 * t / 2)))
    return pick(R, golflengte, freq, snelheid, echo)


@reg("n_straling")
def n_straling(R, lv):
    def rest():
        th, k, n0 = R.choice([2, 5, 8, 6, 12, 15, 30]), R.choice([1, 2, 3, 4, 5]), R.choice([800, 1600, 3200, 6400, 12800])
        n = n0 / 2 ** k
        return nq("Een radioactieve stof heeft een halveringstijd van %d dagen. Er zijn %s kernen. Hoeveel kernen zijn er na %d dagen nog over?" % (th, num(n0), th * k), n,
                  [n0 / (2 * k), n0 - n, n0 / 2 ** (k - 1) if k > 1 else n0 / 4], "", "%d dagen = %d halveringstijden: %s · (½)^%d = %s." % (th * k, k, num(n0), k, num(n)))

    def aantal():
        th, k = R.choice([3, 4, 5, 6, 8, 10, 12, 24]), R.choice([2, 3, 4, 5, 6])
        return nq("Hoeveel halveringstijden zijn verstreken als de activiteit van een bron met een halveringstijd van %d uur na %d uur is gemeten?" % (th, th * k), k,
                  [th * k, k + 1, 2 ** k], "", "%d : %d = %d halveringstijden." % (th * k, th, k))

    def fractie():
        k = R.choice([2, 3, 4, 5, 6])
        a = "1/%d" % (2 ** k)
        w = sorted({"1/%d" % (2 * k), "1/%d" % (2 ** (k + 1)), "1/%d" % (2 ** (k - 1)) if k > 1 else "1", "%d/%d" % (2 ** k - 1, 2 ** k), "1/%d" % (k + 1)} - {a})
        return it("Welk deel van de oorspronkelijke kernen is na %d halveringstijden nog over?" % k, a, R.sample(w, 3),
                  "Elke halveringstijd halveert het aantal: (½)^%d = %s." % (k, a))

    def massa():
        th, k, m0 = R.choice([2, 5, 8, 12, 30]), R.choice([1, 2, 3, 4]), R.choice([16, 32, 64, 80, 120, 200])
        return nq("Van een radioactieve isotoop is %d mg aanwezig; de halveringstijd is %d jaar. Hoeveel mg is na %d jaar nog niet vervallen?" % (m0, th, th * k), m0 / 2 ** k,
                  [m0 / (2 * k), m0 - m0 / 2 ** k, m0 / 2 ** (k + 1)], "mg", "Na %d halveringstijden: %d · (½)^%d = %s mg." % (k, m0, k, num(m0 / 2 ** k)))
    return pick(R, rest, aantal, fractie, massa)


@reg("n_warmte")
def n_warmte(R, lv):
    def soortelijk():
        m, dT = R.choice([0.2, 0.5, 1, 1.5, 2, 2.5, 3, 4]), R.choice([5, 10, 15, 20, 30, 40, 50, 60, 80])
        q = 4.18 * m * dT
        return nq("Hoeveel warmte is nodig om %s kg water %d °C op te warmen? (c_water = 4,18 · 10³ J/(kg · K))" % (num(m), dT), q, [m * dT, 4.18 * dT, 41.8 * m * dT],
                  "kJ", "Q = c · m · ΔT = 4,18 · 10³ · %s · %d = %s kJ." % (num(m), dT, num(q)))

    def dichtheid():
        m, V = R.choice([27, 54, 79, 89, 113, 135, 158, 178, 270]), R.choice([10, 20, 25, 30, 50])
        return nq("Een blokje heeft een massa van %d g en een volume van %d cm³. Hoe groot is de dichtheid?" % (m, V), m / V, [V / m, m * V, m / (V * 10)], "g/cm³",
                  "ρ = m : V = %d : %d = %s g/cm³." % (m, V, num(m / V)))

    def kelvin():
        t = R.choice([-40, -20, -10, 0, 15, 20, 25, 37, 50, 100, 120])
        T = t + 273
        return it("Hoeveel kelvin is %s °C?" % (("−%d" % -t) if t < 0 else str(t)), "%d K" % T, ["%d K" % (T - 546) if T - 546 > 0 else "%d K" % (T + 100), "%d K" % (t + 100) if t + 100 > 0 else "%d K" % (T + 27), "%d K" % (T + 1)],
                     "T = t + 273 = %d K." % T)

    def boyle():
        p1, V1, k = R.choice([100, 120, 150, 200, 250]), R.choice([2, 3, 4, 6, 8, 12]), R.choice([2, 3, 4])
        p2 = p1 * k
        return nq("Een gas met een druk van %d kPa en een volume van %d L wordt bij gelijke temperatuur samengeperst tot een druk van %d kPa. Hoe groot is het volume dan?" % (p1, V1, p2),
                  V1 / k, [V1 * k, V1 * p2 / 100, V1 + k], "L", "p · V = constant: V₂ = %d · %d : %d = %s L." % (p1, V1, p2, num(V1 / k)))

    def smelt():
        m = R.choice([0.1, 0.2, 0.5, 1, 1.5, 2, 3])
        q = 334 * m
        return nq("Hoeveel warmte is nodig om %s kg ijs van 0 °C te laten smelten? (smeltwarmte ijs = 334 kJ/kg)" % num(m), q, [334 / m, 4.18 * m, 334 * m * 10], "kJ",
                  "Q = r_s · m = 334 · %s = %s kJ." % (num(m), num(q)))
    return pick(R, soortelijk, dichtheid, kelvin, boyle, smelt)


grouper("g_natuurkunde", {
    "scalaire grootheden": ["massa", "tijd", "temperatuur", "energie", "volume", "dichtheid"],
    "vectoriële grootheden": ["kracht", "snelheid", "versnelling", "verplaatsing", "impuls"]},
    {"eenheden van energie": ["joule", "kilowattuur", "elektronvolt"],
     "eenheden van vermogen": ["watt", "kilowatt", "megawatt"],
     "eenheden van druk": ["pascal", "bar", "hectopascal"],
     "eenheden van kracht": ["newton", "kilonewton", "meganewton"]},
    {"soorten ioniserende straling": ["alfastraling", "bètastraling", "gammastraling", "röntgenstraling"],
     "soorten niet-ioniserende straling": ["radiogolven", "microgolven", "infrarode straling", "zichtbaar licht"]},
    {"transversale golven": ["licht", "radiogolven", "een golf in een gespannen touw", "röntgenstraling"],
     "longitudinale golven": ["geluid in lucht", "ultrageluid", "een drukgolf in een veer"]})

tfm("n_tf", ["Bij een eenparige beweging is de snelheid constant.", "Een voorwerp zonder resulterende kracht kan met constante snelheid bewegen.",
             "Bij een vrije val zonder luchtweerstand is de versnelling 9,81 m/s².", "In een serieschakeling is de stroomsterkte overal even groot.",
             "In een parallelschakeling staat over elke tak dezelfde spanning.", "Geluid kan zich niet in vacuüm voortplanten.",
             "Alfastraling heeft het kleinste doordringend vermogen.", "Bij een eenparige cirkelbeweging is de kracht naar het middelpunt gericht.",
             "Energie gaat niet verloren, maar wordt omgezet in andere vormen.", "Bij dezelfde temperatuur bewegen moleculen van een gas sneller dan die van een vaste stof."],
    [("Een groter voorwerp valt zonder luchtweerstand sneller.", "zonder luchtweerstand vallen alle voorwerpen even snel."),
     ("Voor een constante snelheid is altijd een resulterende kracht nodig.", "bij constante snelheid is de resulterende kracht nul (eerste wet van Newton)."),
     ("In een serieschakeling staat over elke weerstand dezelfde spanning.", "in serie wordt de spanning verdeeld; de stroom is overal gelijk."),
     ("Gammastraling wordt al door een vel papier tegengehouden.", "alfastraling wordt door papier tegengehouden; gammastraling gaat zelfs door beton."),
     ("Licht heeft een tussenstof nodig om zich voort te planten.", "licht kan zich ook in vacuüm voortplanten."),
     ("Hoe hoger de frequentie, hoe groter de golflengte.", "bij dezelfde golfsnelheid geldt: hoe hoger de frequentie, hoe kleiner de golflengte."),
     ("Na twee halveringstijden is alle radioactieve stof vervallen.", "na twee halveringstijden is nog een kwart over."),
     ("Het rendement van een apparaat kan groter zijn dan 100%.", "er kan niet meer nuttige energie uit komen dan erin gaat.")], "natuurkunde")


# ================================================================== scheikunde
EL = [("H", "waterstof", 1, 1), ("Li", "lithium", 3, 7), ("C", "koolstof", 6, 12), ("N", "stikstof", 7, 14), ("O", "zuurstof", 8, 16), ("F", "fluor", 9, 19),
      ("Ne", "neon", 10, 20), ("Na", "natrium", 11, 23), ("Mg", "magnesium", 12, 24), ("Al", "aluminium", 13, 27), ("P", "fosfor", 15, 31),
      ("S", "zwavel", 16, 32), ("Cl", "chloor", 17, 35), ("K", "kalium", 19, 39), ("Ca", "calcium", 20, 40), ("Fe", "ijzer", 26, 56),
      ("Cu", "koper", 29, 63), ("Zn", "zink", 30, 65), ("Br", "broom", 35, 79), ("Ag", "zilver", 47, 108), ("I", "jood", 53, 127)]
ION = [("Na⁺", 11, 10), ("K⁺", 19, 18), ("Li⁺", 3, 2), ("Mg²⁺", 12, 10), ("Ca²⁺", 20, 18), ("Al³⁺", 13, 10), ("Cl⁻", 17, 18), ("F⁻", 9, 10),
       ("O²⁻", 8, 10), ("S²⁻", 16, 18), ("Br⁻", 35, 36), ("Fe³⁺", 26, 23), ("Fe²⁺", 26, 24), ("Cu²⁺", 29, 27), ("Zn²⁺", 30, 28)]
AM = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Mg": 24.31, "Al": 26.98, "S": 32.06, "Cl": 35.45, "K": 39.10, "Ca": 40.08, "Fe": 55.85, "Cu": 63.55, "P": 30.97}
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
COMP = [("H2O", "water"), ("CO2", "koolstofdioxide"), ("NaCl", "natriumchloride"), ("CH4", "methaan"), ("C6H12O6", "glucose"), ("NH3", "ammoniak"),
        ("H2SO4", "zwavelzuur"), ("CaCO3", "calciumcarbonaat"), ("NaOH", "natriumhydroxide"), ("HCl", "waterstofchloride"), ("C2H6O", "ethanol"),
        ("O2", "zuurstof"), ("N2", "stikstof"), ("MgO", "magnesiumoxide"), ("Fe2O3", "ijzer(III)oxide"), ("CuSO4", "kopersulfaat"), ("KCl", "kaliumchloride"),
        ("C3H8", "propaan"), ("Al2O3", "aluminiumoxide"), ("NaHCO3", "natriumwaterstofcarbonaat"), ("H3PO4", "fosforzuur"), ("SO2", "zwaveldioxide"),
        ("C12H22O11", "sacharose"), ("CaO", "calciumoxide"), ("KNO3", "kaliumnitraat")]


def parse(f):
    import re
    out = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def molar(f):
    return sum(AM[e] * n for e, n in parse(f).items())


def fm(f):
    return f.translate(SUB)


@reg("c_atoom")
def c_atoom(R, lv):
    def deeltjes():
        s, naam, Z, A = R.choice(EL[1:])
        k = R.choice(["protonen", "neutronen", "elektronen"])
        a = {"protonen": Z, "neutronen": A - Z, "elektronen": Z}[k]
        w = sorted({Z, A, A - Z, A + Z, Z + 1, abs(A - 2 * Z) + 1} - {a})
        return it("Hoeveel %s heeft een atoom %s-%d (atoomnummer %d)?" % (k, naam, A, Z), str(a), [str(x) for x in R.sample(w, 3)],
                  "%s-%d: %d protonen, %d elektronen en %d − %d = %d neutronen." % (cap(naam), A, Z, Z, A, Z, A - Z))

    def ion():
        s, Z, e = R.choice(ION)
        w = sorted({Z, Z + (Z - e), e + 1, e - 1, Z + 1} - {e})
        return it("Hoeveel elektronen heeft het ion %s (atoomnummer %d)?" % (s, Z), str(e), [str(x) for x in R.sample(w, 3)],
                  "Het ion %s heeft %d protonen en %d elektronen; het verschil geeft de lading van het ion." % (s, Z, e))

    def massagetal():
        s, naam, Z, A = R.choice(EL[1:])
        return it("Een atoom heeft %d protonen en %d neutronen. Welk element en welk massagetal zijn dit?" % (Z, A - Z), "%s-%d" % (naam, A),
                  ["%s-%d" % (naam, Z), "%s-%d" % (naam, A - Z) if A - Z != Z else "%s-%d" % (naam, A + Z), "%s-%d" % (R.choice([x[1] for x in EL if x[1] != naam]), A)],
                  "Het atoomnummer %d hoort bij %s; massagetal = %d + %d = %d." % (Z, naam, Z, A - Z, A))
    return pick(R, deeltjes, ion, massagetal)


@reg("c_mol")
def c_mol(R, lv):
    f, naam = R.choice(COMP)
    M = molar(f)

    def massa_mol():
        return nq("Wat is de molaire massa van %s (%s)?" % (naam, fm(f)), M, [M / 2, M + 16, sum(AM[e] for e in parse(f))], "g/mol",
                  "Tel de atoommassa’s op: %s = %s g/mol." % (fm(f), num(M, 4)), d=4)

    def mol():
        m = R.choice([4.5, 9, 12, 18, 25, 36, 50, 75, 100, 150, 250])
        n = m / M
        return nq("Hoeveel mol is %s g %s? (M = %s g/mol)" % (num(m), fm(f), num(M, 4)), n, [m * M, M / m, n * 10], "mol",
                  "n = m : M = %s : %s = %s mol." % (num(m), num(M, 4), num(n)))

    def gram():
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1.5, 2, 2.5, 3, 4])
        return nq("Hoeveel gram is %s mol %s? (M = %s g/mol)" % (num(n), fm(f), num(M, 4)), n * M, [M / n, n / M, n * M / 10], "g",
                  "m = n · M = %s · %s = %s g." % (num(n), num(M, 4), num(n * M)))

    def deeltjes():
        n = R.choice([0.5, 1.5, 2, 3, 0.25, 0.1, 4])
        return nq("Hoeveel moleculen zitten in %s mol %s? (N_A = 6,02 · 10²³)" % (num(n), fm(f)), n * NA, [NA / n, n * NA * 10, NA], "",
                  "N = n · N_A = %s · 6,02 · 10²³ = %s." % (num(n), num(n * NA)))

    def molariteit():
        n, V = R.choice([0.05, 0.1, 0.2, 0.25, 0.5, 1, 1.5]), R.choice([0.25, 0.5, 1, 2, 2.5])
        return nq("In %s L oplossing is %s mol %s opgelost. Wat is de molariteit?" % (num(V), num(n), fm(f)), n / V, [n * V, V / n, n / (V * 1000)], "mol/L",
                  "c = n : V = %s : %s = %s mol/L." % (num(n), num(V), num(n / V)))

    def percentage():
        p = parse(f)
        if len(p) < 2:
            return None
        e = R.choice(sorted(p))
        pc = AM[e] * p[e] / M * 100
        return nq("Hoeveel massaprocent %s zit er in %s (%s)?" % (e, naam, fm(f)), pc, [AM[e] / M * 100 if p[e] > 1 else 100 - pc, 100 / len(p), p[e] / sum(p.values()) * 100], "%",
                  "%d · %s : %s × 100%% = %s%%." % (p[e], num(AM[e], 4), num(M, 4), num(pc)))
    return pick(R, massa_mol, mol, gram, deeltjes, molariteit, percentage)


@reg("c_ph")
def c_ph(R, lv):
    def zuur():
        k = R.choice([1, 2, 3, 4, 5])
        return it("Een oplossing van een sterk zuur heeft [H₃O⁺] = 1,0 · 10⁻%s mol/L. Wat is de pH?" % str(k).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), "%d,00" % k,
                  ["−%d,00" % k, "%d,00" % (14 - k), "%d,00" % (k + 1)], "pH = −log [H₃O⁺] = %d,00." % k)

    def base():
        k = R.choice([1, 2, 3, 4, 5])
        return it("Een oplossing van een sterke base heeft [OH⁻] = 1,0 · 10⁻%s mol/L (25 °C). Wat is de pH?" % str(k).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")),
                  "%d,00" % (14 - k), ["%d,00" % k, "%d,00" % (14 + k), "%d,00" % (13 - k)], "pOH = %d,00, dus pH = 14,00 − %d,00 = %d,00." % (k, k, 14 - k))

    def verdun():
        p, f = R.choice([1, 2, 3, 4]), R.choice([10, 100, 1000])
        d = {10: 1, 100: 2, 1000: 3}[f]
        return it("Een oplossing van een sterk zuur met pH = %d,0 wordt %d keer verdund met water. Wat wordt de pH?" % (p, f), "%d,0" % (p + d),
                  ["%d,0" % (p + f // 10) if p + f // 10 != p + d else "%d,0" % (p + d + 1), "%d,0" % max(p - d, 0) if p - d != p + d else "7,0", "%d,0" % p],
                  "[H₃O⁺] wordt %d keer zo klein, dus de pH stijgt met %d." % (f, d))

    def ph_conc():
        k = R.choice([2, 3, 4, 5, 6])
        sup = str(k).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
        return it("Een oplossing heeft pH = %d,00. Hoe groot is [H₃O⁺]?" % k, "1,0 · 10⁻%s mol/L" % sup,
                  ["%d mol/L" % k, "1,0 · 10⁻%s mol/L" % str(14 - k).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), "1,0 · 10%s mol/L" % sup],
                  "[H₃O⁺] = 10^−pH = 1,0 · 10⁻%s mol/L." % sup)
    return pick(R, zuur, base, verdun, ph_conc)


OX = [("S", "H₂SO₄", 6), ("N", "HNO₃", 5), ("Mn", "KMnO₄", 7), ("C", "CO₂", 4), ("Fe", "Fe₂O₃", 3), ("Cr", "K₂Cr₂O₇", 6), ("N", "NH₃", -3),
      ("S", "H₂S", -2), ("Cl", "HCl", -1), ("Cl", "NaClO", 1), ("C", "CH₄", -4), ("Cu", "CuO", 2), ("O", "H₂O₂", -1), ("N", "NO₂", 4),
      ("P", "H₃PO₄", 5), ("S", "SO₂", 4), ("Mn", "MnO₂", 4), ("Fe", "FeCl₂", 2), ("N", "N₂", 0), ("O", "O₂", 0)]


def sg(x):
    return "0" if x == 0 else ("+%d" % x if x > 0 else "−%d" % -x)


@reg("c_ox")
def c_ox(R, lv):
    e, f, o = R.choice(OX)
    w = sorted({sg(x) for x in (-o, o + 1, o - 1, o + 2, o - 2) if x != o})
    return it("Wat is het oxidatiegetal van %s in %s?" % (e, f), sg(o), R.sample(w, 3),
              "De som van de oxidatiegetallen in %s is 0 (H = +1, O = −2, behalve in uitzonderingen); %s krijgt dan %s." % (f, e, sg(o)))


ALK = ["methaan", "ethaan", "propaan", "butaan", "pentaan", "hexaan", "heptaan", "octaan", "nonaan", "decaan"]


@reg("c_organisch")
def c_organisch(R, lv):
    n = R.randint(1, 10)
    stam = ALK[n - 1][:-3]

    def alkaan():
        f = "C%sH%d" % (n if n > 1 else "", 2 * n + 2)
        w = sorted({"C%sH%d" % (n if n > 1 else "", x) for x in (2 * n, 2 * n + 1, 2 * n - 2, 2 * n + 4) if x > 0})
        return it("Wat is de molecuulformule van %s?" % ALK[n - 1], fm(f), [fm(x) for x in R.sample(w, 3)], "Alkanen: C_nH₂ₙ₊₂, dus %s." % fm(f))

    def naam():
        w = R.sample([x for x in ALK if x != ALK[n - 1]], 3)
        return it("Hoe heet het alkaan met %d %s?" % (n, "koolstofatoom" if n == 1 else "koolstofatomen"), ALK[n - 1], w, "%d C-atomen: %s." % (n, ALK[n - 1]))

    def alkeen():
        if n < 2:
            return None
        f = "C%dH%d" % (n, 2 * n)
        return it("Wat is de molecuulformule van %seen?" % stam, fm(f), [fm("C%dH%d" % (n, 2 * n + 2)), fm("C%dH%d" % (n, 2 * n - 2)), fm("C%dH%d" % (n, 2 * n + 4))],
                  "Alkenen: C_nH₂ₙ (één dubbele binding), dus %s." % fm(f))

    def alcohol():
        f = "C%sH%dO" % (n if n > 1 else "", 2 * n + 2)
        names = [ALK[i][:-3] + "anol" for i in range(10)]
        return it("Welke naam hoort bij het alkanol met %d %s?" % (n, "koolstofatoom" if n == 1 else "koolstofatomen"), names[n - 1], R.sample([x for x in names if x != names[n - 1]], 3),
                  "Stam %s + uitgang -ol: %s (%s)." % (ALK[n - 1][:-3] + "an", names[n - 1], fm(f)))
    return pick(R, alkaan, naam, alkeen, alcohol)


@reg("c_rend")
def c_rend(R, lv):
    th = R.choice([20, 40, 50, 64, 80, 120, 150, 200, 250])
    p = R.choice([0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95])
    act = th * p
    return nq("Bij een reactie kan theoretisch %d g product ontstaan. Er wordt %s g gevormd. Wat is het rendement?" % (th, num(act)), p * 100,
              [th / act * 100, (1 - p) * 100, p], "%", "Rendement = %s : %d × 100%% = %s%%." % (num(act), th, num(p * 100)))


grouper("g_scheikunde", {
    "zouten": ["natriumchloride", "kaliumnitraat", "calciumcarbonaat", "kopersulfaat", "magnesiumoxide"],
    "moleculaire stoffen": ["water", "suiker", "ethanol", "koolstofdioxide", "ammoniak", "methaan"],
    "metalen": ["ijzer", "koper", "zink", "aluminium", "natrium"]},
    {"sterke zuren": ["zoutzuur", "salpeterzuur", "zwavelzuur"],
     "zwakke zuren": ["azijnzuur", "koolzuur", "citroenzuur", "fosforzuur"],
     "sterke basen": ["natronloog", "kaliloog", "kalkwater"],
     "zwakke basen": ["ammoniak", "het carbonaation", "het acetaation"]},
    {"edelgassen": ["helium", "neon", "argon", "krypton"],
     "alkalimetalen": ["lithium", "natrium", "kalium", "rubidium"],
     "halogenen": ["fluor", "chloor", "broom", "jood"],
     "aardalkalimetalen": ["magnesium", "calcium", "strontium", "barium"]},
    {"scheidingsmethoden": ["filtreren", "destilleren", "extraheren", "indampen", "chromatografie", "adsorberen"],
     "manieren om een reactie te versnellen": ["de temperatuur verhogen", "een katalysator toevoegen", "de concentratie verhogen", "de verdelingsgraad vergroten"]})

tfm("c_tf", ["Een katalysator verlaagt de activeringsenergie van een reactie.", "Bij een chemische reactie blijft de totale massa gelijk.",
             "Een zuur staat H⁺-ionen af aan een base.", "Een reductor staat elektronen af.", "In een evenwicht verlopen de heen- en de teruggaande reactie even snel.",
             "Zouten zijn opgebouwd uit ionen.", "Isotopen hebben hetzelfde aantal protonen maar een verschillend aantal neutronen.",
             "Een oplossing met pH 3 is zuurder dan een oplossing met pH 5.", "Polymeren zijn grote moleculen uit veel herhalende eenheden.",
             "Alkenen hebben ten minste één dubbele C=C-binding."],
    [("Een katalysator wordt bij de reactie verbruikt.", "een katalysator komt na de reactie onveranderd terug."),
     ("Bij een evenwicht staat de reactie stil.", "het is een dynamisch evenwicht: beide reacties blijven doorgaan."),
     ("Een oxidator staat elektronen af.", "een oxidator neemt elektronen op."),
     ("Een oplossing met pH 9 is zuur.", "pH 9 is basisch; zuur is pH lager dan 7 (bij 25 °C)."),
     ("Isotopen hebben een verschillend aantal protonen.", "isotopen verschillen alleen in het aantal neutronen."),
     ("Moleculaire stoffen geleiden stroom in vaste toestand.", "moleculaire stoffen hebben geen vrije geladen deeltjes."),
     ("Een hogere temperatuur maakt een reactie altijd langzamer.", "bij een hogere temperatuur botsen deeltjes vaker en harder, dus sneller."),
     ("Bij verdunnen van een zure oplossing daalt de pH.", "bij verdunnen stijgt de pH richting 7.")], "scheikunde")


# ================================================================== biologie
PAIRB = {"A": "T", "T": "A", "G": "C", "C": "G"}
PAIRR = {"A": "U", "T": "A", "G": "C", "C": "G"}


@reg("b_dna")
def b_dna(R, lv):
    s = "".join(R.choice("ACGT") for _ in range(R.choice([6, 8, 9, 10, 12])))

    def comp():
        a = "".join(PAIRB[c] for c in s)
        w = {"".join(PAIRR[c] for c in s), s, a[::-1], "".join({"A": "G", "G": "A", "C": "T", "T": "C"}[c] for c in s)} - {a}
        if len(w) < 3:
            return None
        return it("Welke basenvolgorde is complementair aan de DNA-streng %s?" % s, a, R.sample(sorted(w), 3), "A paart met T en G met C: %s." % a)

    def mrna():
        a = "".join(PAIRR[c] for c in s)
        w = {"".join(PAIRB[c] for c in s), s.replace("T", "U"), a[::-1]} - {a}
        if len(w) < 3:
            return None
        return it("Welk mRNA wordt afgeschreven van de matrijsstreng %s?" % s, a, sorted(w), "Bij transcriptie paart A met U, T met A, G met C en C met G: %s." % a)

    def aminozuren():
        n = R.choice([9, 12, 15, 18, 21, 30, 60, 90, 120, 150, 300])
        k = n // 3 - 1
        return nq("Een mRNA-stuk heeft %d basen van het startcodon tot en met het stopcodon. Hoeveel aminozuren telt het eiwit dat ontstaat?" % n, k, [n, n // 3, n // 3 + 1], "",
                  "%d basen = %d codons; het stopcodon levert geen aminozuur: %d aminozuren." % (n, n // 3, k))

    def chargaff():
        p = R.choice([12, 15, 18, 20, 22, 26, 28, 30, 32, 35])
        g = (100 - 2 * p) / 2
        return nq("In een DNA-molecuul is %d%% van de basen adenine. Hoeveel procent is guanine?" % p, g, [p, 100 - p, 100 - 2 * p], "%",
                  "A = T = %d%%, samen %d%%. G + C = %d%%, dus G = %s%%." % (p, 2 * p, 100 - 2 * p, num(g)))
    return pick(R, comp, mrna, aminozuren, chargaff)


@reg("b_kruising")
def b_kruising(R, lv):
    eig = R.choice([("bruine ogen", "blauwe ogen", "B", "b"), ("gele erwten", "groene erwten", "G", "g"), ("ronde zaden", "gerimpelde zaden", "R", "r"),
                    ("zwarte vacht", "witte vacht", "Z", "z"), ("lange stengel", "korte stengel", "L", "l")])
    dom, rec, A, a = eig

    def heterozygoot():
        return it("Bij %s is het allel voor %s dominant over dat voor %s. Twee heterozygote ouders (%s%s × %s%s) krijgen nakomelingen. Welke fenotypeverhouding verwacht je?" % (
            "deze soort", dom, rec, A, a, A, a), "3 %s : 1 %s" % (dom, rec), ["1 %s : 1 %s" % (dom, rec), "1 %s : 3 %s" % (dom, rec), "alle %s" % dom],
            "%s%s × %s%s geeft %s%s : %s%s : %s%s = 1 : 2 : 1; fenotype 3 dominant : 1 recessief." % (A, a, A, a, A, A, A, a, a, a))

    def terug():
        return it("Een %s plant (%s%s) wordt gekruist met een plant met %s (%s%s). Welk deel van de nakomelingen heeft %s?" % (
            "heterozygote", A, a, rec, a, a, rec), "1/2", ["1/4", "3/4", "0"], "%s%s × %s%s geeft 1/2 %s%s en 1/2 %s%s." % (A, a, a, a, A, a, a, a))

    def kans():
        k = R.choice(["%s%s" % (a, a), "%s%s" % (A, a), "%s%s" % (A, A)])
        p = {"%s%s" % (a, a): "1/4", "%s%s" % (A, a): "1/2", "%s%s" % (A, A): "1/4"}[k]
        return it("Wat is bij de kruising %s%s × %s%s de kans op genotype %s?" % (A, a, A, a, k), p, sorted({"1/4", "1/2", "3/4", "1/8", "1"} - {p})[:3],
                  "Kruisingsschema: %s%s 1/4, %s%s 1/2, %s%s 1/4." % (A, A, A, a, a, a))

    def dihybride():
        q = R.choice([("beide dominante kenmerken", "9/16"), ("beide recessieve kenmerken", "1/16"), ("precies één recessief kenmerk", "6/16")])
        w = sorted({"9/16", "3/16", "1/16", "6/16", "1/4", "3/4"} - {q[1]})
        return it("Bij de dihybride kruising AaBb × AaBb (twee genen op verschillende chromosomen): welk deel van de nakomelingen heeft %s?" % q[0], q[1],
                  R.sample(w, 3), "Verhouding 9 : 3 : 3 : 1 op 16, dus %s." % q[1])

    def xgebonden():
        return it("Een vrouw is draagster van kleurenblindheid (XᴬXᵃ); de man ziet kleuren normaal (XᴬY). Welke kans heeft een zoon op kleurenblindheid?", "1/2",
                  ["1/4", "0", "1"], "Een zoon krijgt een X van de moeder: Xᴬ of Xᵃ, elk 1/2.")
    return pick(R, heterozygoot, terug, kans, dihybride, xgebonden)


@reg("b_populatie")
def b_populatie(R, lv):
    def hw():
        q2 = R.choice([1, 4, 9, 16, 25, 36, 49, 64])
        q = math.sqrt(q2 / 100)
        p = 1 - q
        return nq("In een populatie heeft %d%% van de individuen het recessieve fenotype (aa). Hoeveel procent is heterozygoot? (Hardy-Weinberg)" % q2, 2 * p * q * 100,
                  [q * 100, p * 100, 100 - q2], "%", "q² = %s, q = %s, p = %s; 2pq = %s%%." % (num(q2 / 100), num(q), num(p), num(2 * p * q * 100)))

    def piramide():
        e, k = R.choice([10000, 20000, 50000, 80000, 100000]), R.choice([1, 2, 3])
        names = ["consumenten van de eerste orde", "consumenten van de tweede orde", "consumenten van de derde orde"]
        return nq("Producenten leggen %s kJ energie vast. Ongeveer 10%% gaat naar het volgende niveau. Hoeveel energie bereikt de %s?" % (num(e), names[k - 1]), e / 10 ** k,
                  [e / 10 ** (k + 1), e * 0.9 ** k, e / (10 * k)], "kJ", "Per stap 10%%: %s · 0,1^%d = %s kJ." % (num(e), k, num(e / 10 ** k)))

    def verdubbel():
        n0, k = R.choice([50, 100, 200, 500, 1000]), R.choice([2, 3, 4, 5, 6])
        t = R.choice([20, 30])
        return nq("Een bacteriepopulatie van %d cellen verdubbelt elke %d minuten. Hoeveel cellen zijn er na %d minuten?" % (n0, t, t * k), n0 * 2 ** k,
                  [n0 * 2 * k, n0 * k, n0 * 2 ** (k - 1)], "", "%d verdubbelingen: %d · 2^%d = %s." % (k, n0, k, num(n0 * 2 ** k)))

    def vergroting():
        o, b = R.choice([5, 10, 15]), R.choice([4, 10, 40, 100])
        s = R.choice([2, 3, 4, 6, 8, 12, 15, 20])
        v = o * b
        return nq("Met een oculair van %d× en een objectief van %d× zie je een cel van %d mm groot. Hoe groot is de cel in werkelijkheid?" % (o, b, s), s * 1000 / v,
                  [s * v / 1000, s * 1000 / (o + b), s / v], "µm", "Vergroting %d × %d = %d×. %d mm = %d µm; %d : %d = %s µm." % (o, b, v, s, s * 1000, s * 1000, v, num(s * 1000 / v)))
    return pick(R, hw, piramide, verdubbel, vergroting)


grouper("g_cel", {
    "organellen alleen in plantencellen": ["de celwand", "de bladgroenkorrel", "de grote centrale vacuole"],
    "organellen in plantencellen én dierlijke cellen": ["de celkern", "het mitochondrium", "het ribosoom", "het celmembraan", "het endoplasmatisch reticulum", "het golgisysteem"]},
    {"processen in het mitochondrium": ["de citroenzuurcyclus", "de elektronentransportketen", "de aerobe dissimilatie"],
     "processen in de bladgroenkorrel": ["de lichtreactie", "de calvincyclus", "de fotosynthese"],
     "processen in het cytoplasma": ["de glycolyse", "de melkzuurgisting", "de alcoholgisting"]})
grouper("g_mens", {
    "hormonen van de alvleesklier": ["insuline", "glucagon"],
    "hormonen van de schildklier": ["thyroxine"],
    "hormonen van de bijnieren": ["adrenaline", "cortisol", "aldosteron"],
    "hormonen van de hypofyse": ["groeihormoon", "FSH", "LH", "ADH", "TSH"],
    "geslachtshormonen": ["oestrogeen", "progesteron", "testosteron"]},
    {"onderdelen van het centrale zenuwstelsel": ["de grote hersenen", "de kleine hersenen", "de hersenstam", "het ruggenmerg"],
     "onderdelen van het perifere zenuwstelsel": ["de sensorische zenuwen", "de motorische zenuwen", "de zenuwknopen", "de zintuigzenuwen"]},
    {"aspecifieke afweer": ["de huid", "maagzuur", "slijm in de luchtwegen", "fagocyten", "een ontstekingsreactie"],
     "specifieke afweer": ["B-lymfocyten", "T-lymfocyten", "antistoffen", "geheugencellen"]},
    {"organen van het verteringsstelsel": ["de maag", "de lever", "de dunne darm", "de dikke darm", "de slokdarm", "de alvleesklier"],
     "organen van het ademhalingsstelsel": ["de longen", "de luchtpijp", "de bronchiën", "de longblaasjes", "het strottenhoofd"],
     "onderdelen van de bloedsomloop": ["het hart", "de aorta", "de haarvaten", "de holle ader", "de longslagader"]})
grouper("g_eco", {
    "producenten": ["gras", "algen", "een eik", "fytoplankton", "mos"],
    "consumenten": ["een konijn", "een vos", "een rups", "zoöplankton", "een uil"],
    "reducenten": ["schimmels", "bacteriën in de bodem", "een regenworm"]},
    {"abiotische factoren": ["temperatuur", "licht", "de pH van de bodem", "neerslag", "zoutgehalte"],
     "biotische factoren": ["predatie", "concurrentie", "parasieten", "voedselaanbod door planten", "ziekteverwekkers"]})

tfm("b_tf", ["Enzymen verlagen de activeringsenergie van een reactie.", "Bij fotosynthese wordt lichtenergie omgezet in chemische energie.",
             "Bij meiose ontstaan vier haploïde cellen.", "Een allel is een variant van een gen.", "Antistoffen worden gemaakt door B-lymfocyten (plasmacellen).",
             "Insuline verlaagt de glucoseconcentratie in het bloed.", "Een reflex verloopt zonder tussenkomst van de grote hersenen.",
             "In een voedselketen gaat bij elke stap energie verloren als warmte.", "Mitose levert twee genetisch gelijke dochtercellen op.",
             "Een homozygoot individu heeft twee dezelfde allelen voor een gen."],
    [("Enzymen worden bij de reactie verbruikt.", "een enzym komt onveranderd uit de reactie en kan opnieuw werken."),
     ("Bij meiose ontstaan twee diploïde cellen.", "meiose levert vier haploïde cellen op."),
     ("Glucagon verlaagt de glucoseconcentratie in het bloed.", "glucagon verhoogt de glucoseconcentratie; insuline verlaagt die."),
     ("Antibiotica werken goed tegen virussen.", "antibiotica werken tegen bacteriën, niet tegen virussen."),
     ("Een recessief allel komt altijd tot uiting in het fenotype.", "alleen als het homozygoot aanwezig is (aa)."),
     ("Planten doen alleen aan fotosynthese en niet aan dissimilatie.", "planten dissimileren dag en nacht."),
     ("In een voedselpiramide neemt de energie per niveau toe.", "per niveau gaat ongeveer 90% van de energie verloren."),
     ("Mitochondriën komen alleen in dierlijke cellen voor.", "ook plantencellen hebben mitochondriën.")], "biologie")


# ================================================================== Nederlands: spelling en taal
WW = [("werken", "werk", "werkte", "gewerkt"), ("fietsen", "fiets", "fietste", "gefietst"), ("praten", "praat", "praatte", "gepraat"),
      ("zetten", "zet", "zette", "gezet"), ("landen", "land", "landde", "geland"), ("antwoorden", "antwoord", "antwoordde", "geantwoord"),
      ("verhuizen", "verhuis", "verhuisde", "verhuisd"), ("leven", "leef", "leefde", "geleefd"), ("wachten", "wacht", "wachtte", "gewacht"),
      ("branden", "brand", "brandde", "gebrand"), ("missen", "mis", "miste", "gemist"), ("bouwen", "bouw", "bouwde", "gebouwd"),
      ("verbranden", "verbrand", "verbrandde", "verbrand"), ("schatten", "schat", "schatte", "geschat"), ("redden", "red", "redde", "gered"),
      ("haten", "haat", "haatte", "gehaat"), ("raden", "raad", "raadde", "geraden"), ("kloppen", "klop", "klopte", "geklopt"),
      ("verwachten", "verwacht", "verwachtte", "verwacht"), ("beantwoorden", "beantwoord", "beantwoordde", "beantwoord")]


@reg("l_ww")
def l_ww(R, lv):
    inf, stam, vt, vd = R.choice(WW)
    t = R.choice(["vt", "vd", "hij"])
    if t == "vt":
        if vt.endswith(("dde", "tte")):
            one = vt[:-3] + vt[-2:]
        else:
            one = vt[:-2] + vt[-2] + vt[-2:]
        w = sorted({vt[:-2] + ("de" if vt.endswith("te") else "te"), vt + "n", one, stam + "t" if not stam.endswith("t") else stam + "te"} - {vt})
        return it("Welke vorm is goed? Gisteren ___ hij dat nog. (%s)" % inf, vt, R.sample(w, 3),
                  "Stam ‘%s’; ’t kofschip bepaalt -te of -de: %s." % (stam, vt))
    if t == "vd":
        sw = vd[:-1] + ("t" if vd.endswith("d") else "d")
        extra = "ge" + vd if inf.startswith(("be", "ver", "ge")) else "ge" + inf
        w = sorted({sw, extra, vt} - {vd})
        if len(w) < 3:
            return None
        return it("Welk voltooid deelwoord is goed gespeld? Wij hebben het ___. (%s)" % inf, vd, w,
                  "Verleden tijd ‘%s’ → voltooid deelwoord: %s." % (vt, vd))
    hij = stam if stam.endswith("t") else stam + "t"
    w = sorted({stam, stam + "dt" if stam.endswith("d") else stam + "d", hij + "e", hij + "t" if not hij.endswith("tt") else stam} - {hij})
    if len(w) < 3:
        return None
    return it("Welke vorm is goed? Hij ___ elke dag. (%s)" % inf, hij, R.sample(w, 3), "Tegenwoordige tijd, hij: stam + t = %s." % hij)


grouper("g_taal", {
    "zelfstandige naamwoorden": ["vrijheid", "tafel", "geluk", "wandeling", "gemeente"],
    "bijvoeglijke naamwoorden": ["snel", "rustig", "groen", "eerlijk", "moeilijk"],
    "werkwoorden": ["lopen", "denken", "beloven", "vergeten", "beginnen"],
    "voegwoorden": ["omdat", "hoewel", "maar", "want", "terwijl"],
    "voorzetsels": ["onder", "naast", "tijdens", "zonder", "tegen"]},
    {"signaalwoorden van tegenstelling": ["maar", "echter", "daarentegen", "toch", "desondanks"],
     "signaalwoorden van oorzaak of reden": ["omdat", "doordat", "want", "aangezien"],
     "signaalwoorden van gevolg of conclusie": ["dus", "daardoor", "zodat", "kortom", "concluderend"],
     "signaalwoorden van opsomming": ["ten eerste", "bovendien", "daarnaast", "ook", "verder"],
     "signaalwoorden van voorbeeld": ["bijvoorbeeld", "zoals", "zo", "ter illustratie"]},
    {"stijlfiguren": ["metafoor", "vergelijking", "personificatie", "hyperbool", "alliteratie", "eufemisme"],
     "argumentatiefouten": ["cirkelredenering", "persoonlijke aanval", "vals dilemma", "overhaaste generalisatie", "beroep op autoriteit"]},
    {"tekstdoelen": ["informeren", "overtuigen", "activeren", "amuseren"],
     "tekstverbanden": ["chronologisch verband", "oorzaak-gevolgverband", "tegenstellend verband", "vergelijkend verband"]})


# ------------------------------------------------------------------ wiskunde B: integreren
def _poly(cs):
    """cs = {macht: coëfficiënt} → '3x² − 2x + 5'"""
    out = []
    for p in sorted(cs, reverse=True):
        c = cs[p]
        if not c:
            continue
        a = abs(c)
        t = ("" if a == 1 and p else str(a)) + ("x" if p else "") + ({0: "", 1: ""}.get(p, "<sup>%d</sup>" % p))
        out.append(("− " if c < 0 else "+ ") + t)
    s = " ".join(out)
    return s[2:] if s.startswith("+ ") else "−" + s[2:]


def _int(cs, a, b):
    return sum(F(c, p + 1) * (F(b) ** (p + 1) - F(a) ** (p + 1)) for p, c in cs.items())


def _fs(x):
    x = F(x)
    return num(float(x)) if x.denominator in (1, 2, 4, 5, 8, 10) else "%d/%d" % (x.numerator, x.denominator)


@reg("w_int")
def w_int(R, lv):
    k = R.choice(["bep", "opp", "gem", "omw", "prim", "prim"])
    if k == "bep":
        cs = {2: R.choice([1, 2, 3, -1]), 1: R.randint(-4, 4), 0: R.randint(-5, 6)}
        a, b = sorted(R.sample(range(0, 5), 2))
        v = _int(cs, a, b)
        f = _poly(cs)
        wr = [_int({p + 1: c for p, c in cs.items()}, a, b) if False else v + 1, v * 2, sum(F(c) * (F(b) ** p - F(a) ** p) for p, c in cs.items())]
        return it("Bereken ∫ van %d tot %d van (%s) dx." % (a, b, f), _fs(v), [_fs(w) for w in wr if F(w) != v] + [_fs(v - 2)],
                  "Een primitieve is F(x); F(%d) − F(%d) = %s." % (b, a, _fs(v)))
    if k == "opp":
        p = R.randint(1, 9)
        q = R.randint(1, 4)
        cs = {2: -q, 1: p * q, 0: 0}
        v = _int(cs, 0, p)
        return it("De grafiek van f(x) = %s sluit met de x-as een vlakdeel in. Hoe groot is de oppervlakte daarvan?" % _poly(cs), _fs(v),
                  [_fs(v * 2), _fs(F(q * p ** 2, 2)), _fs(v + F(1, 2))], "Snijpunten x = 0 en x = %d; ∫ van 0 tot %d van f(x) dx = %s." % (p, p, _fs(v)))
    if k == "gem":
        c = R.randint(1, 9)
        b = R.randint(2, 9)
        cs = {2: c, 1: R.randint(0, 6), 0: 0}
        v = _int(cs, 0, b) / b
        return it("Wat is de gemiddelde waarde van f(x) = %s op het interval [0, %d]?" % (_poly(cs), b), _fs(v),
                  [_fs(_int(cs, 0, b)), _fs(F(c * b * b, 2)), _fs(v * 2)], "Gemiddelde = (1/%d) · ∫ van 0 tot %d van f(x) dx = %s." % (b, b, _fs(v)))
    if k == "omw":
        m, b = R.randint(1, 7), R.randint(2, 9)
        v = F(m * m * b ** 3, 3)
        return it("Het vlakdeel onder y = %sx op [0, %d] wentelt om de x-as. Wat is de inhoud van het omwentelingslichaam?" % ("" if m == 1 else m, b),
                  "%sπ" % _fs(v), ["%sπ" % _fs(v * 3), "%sπ" % _fs(F(m * b * b, 2)), "%sπ" % _fs(v * 2)],
                  "I = π ∫ van 0 tot %d van (%sx)² dx = π · %d · %d³/3 = %sπ." % (b, "" if m == 1 else m, m * m, b, _fs(v)))
    n = R.randint(2, 9)
    c = R.randint(1, 9) * (n + 1)
    good = "%sx<sup>%d</sup>" % ("" if c // (n + 1) == 1 else c // (n + 1), n + 1)
    return it("Welke functie is een primitieve van f(x) = %sx<sup>%d</sup>?" % (c, n), "F(x) = " + good,
              ["F(x) = %dx<sup>%d</sup>" % (c * n, n - 1), "F(x) = %dx<sup>%d</sup>" % (c, n + 1), "F(x) = %sx<sup>%d</sup>" % ("" if c // n == 1 else c // n if c % n == 0 else "%d/%d" % (c, n), n)],
              "Verhoog de exponent met 1 en deel door de nieuwe exponent: %d : %d = %d, dus F(x) = %s (+ c)." % (c, n + 1, c // (n + 1), good))
