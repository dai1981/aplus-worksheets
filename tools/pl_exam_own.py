# -*- coding: utf-8 -*-
"""Własne zadania do egzaminu ósmoklasisty i matury (pl_exam): zadania obliczeniowe z fizyki, chemii, biologii i geografii,
pytania o grupy, prawda czy fałsz oraz język polski (epoki, lektury, teoria literatury, kultura języka, retoryka, pisownia).
MAKERS[nazwa] = f(R, lv) → zadanie. Liczby: pl_sci.num (przecinek), g = 9,81 m/s²."""
import math
from pl_sci import it, num, nq
from pl_common import pl as plw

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


# ------------------------------------------------------------------ grupy, prawda czy fałsz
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
        return it("Które z podanych pojęć należy do grupy „%s”: %s?" % (g, ", ".join(xs)), a, [x for x in xs if x != a],
                  "„%s” należy do grupy „%s”." % (a, g))
    a = R.choice(other)
    xs = [a] + R.sample(mine, 3)
    R.shuffle(xs)
    return it("Które z podanych pojęć NIE należy do grupy „%s”: %s?" % (g, ", ".join(xs)), a, [x for x in xs if x != a],
              "„%s” nie należy do grupy „%s”; pozostałe trzy należą." % (a, g))


def grouper(name, *sets):
    MAKERS[name] = lambda R, lv: member(R, R.choice(sets))


def tf(R, true, false, topic):
    if R.random() < 0.5:
        a = R.choice(true)
        return it("Które zdanie o %s jest prawdziwe?" % topic, a, [f for f, _ in R.sample(false, 3)], a)
    f, c = R.choice(false)
    return it("Które zdanie o %s jest fałszywe?" % topic, f, R.sample(true, 3), "„%s” – to nieprawda: %s" % (f.rstrip("."), c))


def tfm(name, true, false, topic):
    MAKERS[name] = lambda R, lv: tf(R, true, false, topic)


def pairq(R, rows, ask, back=None, why="{k} – {v}."):
    """rows: [(k, v)]，pytanie o v do k (ask) lub o k do v (back); błędne odpowiedzi z innych wierszy z inną wartością"""
    k, v = R.choice(rows)
    if back and R.random() < 0.45:
        ws = sorted({a for a, b in rows if b != v and a != k})
        if len(ws) < 3:
            return None
        return it(back.format(v=v), k, R.sample(ws, 3), why.format(k=k, v=v))
    ws = sorted({b for a, b in rows if b != v})
    if len(ws) < 3:
        return None
    return it(ask.format(k=k), v, R.sample(ws, 3), why.format(k=k, v=v))


def pairm(name, rows, ask, back=None, why="{k} – {v}."):
    MAKERS[name] = lambda R, lv: pairq(R, rows, ask, back, why)


def order4(R, seq, what, key=None):
    """seq: lista w poprawnej kolejności; pytanie o poprawny porządek 4 elementów"""
    xs = R.sample(range(len(seq)), 4)
    good = sorted(xs)
    a = " → ".join(seq[i] for i in good)
    ws = set()
    for _ in range(40):
        y = good[:]
        R.shuffle(y)
        if y != good:
            ws.add(" → ".join(seq[i] for i in y))
    ws = sorted(ws)
    if len(ws) < 3:
        return None
    return it("Które uporządkowanie %s jest poprawne?" % what, a, R.sample(ws, 3), "Poprawna kolejność: %s." % a)


def pick(R, *fs):
    return R.choice(fs)()


def rr(R, a, b, step=1):
    return R.randrange(a, b + 1, step)


def mola(n):
    if float(n).is_integer():
        n = int(n)
        return "%d %s" % (n, plw(n, "mol", "mole", "moli"))
    return "%s mola" % num(n)


SUPT = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


# ================================================================== fizyka
@reg("f_ruch")
def f_ruch(R, lv):
    def srednia():
        s, t = rr(R, 6, 60), R.choice([15, 20, 24, 30, 40, 45, 48, 50, 60, 75, 80, 90])
        v = s / (t / 60)
        return nq("Rowerzysta przejechał %s km w ciągu %d minut. Jaka była jego średnia prędkość?" % (num(s), t), v, [s / t, s * t / 60, v / 3.6], "km/h",
                  "v = s : t = %s km : %s h = %s km/h." % (num(s), num(t / 60), num(v)))

    def zamiana():
        v = R.choice([18, 36, 54, 72, 90, 108, 126, 144, 27, 45, 63, 81, 99, 117])
        return nq("Samochód jedzie z prędkością %d km/h. Ile to metrów na sekundę?" % v, v / 3.6, [v * 3.6, v / 60, v / 36], "m/s",
                  "%d km/h : 3,6 = %s m/s." % (v, num(v / 3.6)))

    def przysp():
        v, t = rr(R, 8, 40), rr(R, 2, 16)
        a = v / t
        return nq("Samochód ruszył z miejsca i po %d s osiągnął prędkość %d m/s. Jakie było jego średnie przyspieszenie?" % (t, v), a,
                  [v * t, t / v, v / (2 * t)], "m/s²", "a = Δv : Δt = %d : %d = %s m/s²." % (v, t, num(a)))

    def droga():
        a, t = R.choice([0.5, 1.5, 2, 2.5, 3, 4, 5, 6]), rr(R, 2, 12)
        s = 0.5 * a * t * t
        return nq("Ciało rusza z miejsca ruchem jednostajnie przyspieszonym z przyspieszeniem %s m/s². Jaką drogę przebędzie w ciągu %d s?" % (num(a), t), s,
                  [a * t * t, a * t, 0.5 * a * t], "m", "s = ½ · a · t² = ½ · %s · %d² = %s m." % (num(a), t, num(s)))

    def spadek():
        t = R.choice([0.5, 1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4])
        v = G * t
        return nq("Kamień spada swobodnie (bez oporu powietrza) przez %s s, zaczynając od spoczynku. Jaką ma wtedy prędkość? (przyjmij g = 9,81 m/s²)" % num(t), v,
                  [G * t * t, 0.5 * G * t * t, G / t], "m/s", "v = g · t = 9,81 · %s = %s m/s." % (num(t), num(v)))

    def hamowanie():
        v, t = rr(R, 10, 35), rr(R, 2, 8)
        s = v * t / 2
        return nq("Samochód hamuje jednostajnie od prędkości %d m/s do zatrzymania w ciągu %d s. Jaka jest droga hamowania?" % (v, t), s, [v * t, v / t, v * t / 4], "m",
                  "s = v_śr · t = (%d : 2) · %d = %s m." % (v, t, num(s)))

    def jednostajny():
        v, t = R.choice([2, 3, 4, 5, 8, 12, 15, 20, 25]), rr(R, 6, 90)
        return nq("Ciało porusza się ruchem jednostajnym prostoliniowym z prędkością %d m/s. Jaką drogę przebędzie w ciągu %d s?" % (v, t), v * t,
                  [v / t if v != t else v + t, t / v, v * t / 2], "m", "s = v · t = %d · %d = %s m." % (v, t, num(v * t)))
    return pick(R, srednia, zamiana, przysp, droga, spadek, hamowanie, jednostajny)


@reg("f_sila")
def f_sila(R, lv):
    def newton():
        m, a = R.choice([2, 5, 8, 12, 25, 40, 60, 75, 900, 1200, 1500]), R.choice([0.5, 1.5, 2, 2.5, 3, 4, 6])
        return nq("Ciało o masie %s kg porusza się z przyspieszeniem %s m/s². Jaka siła wypadkowa na nie działa?" % (num(m), num(a)), m * a,
                  [m / a, a / m, m + a], "N", "F = m · a = %s · %s = %s N." % (num(m), num(a), num(m * a)))

    def ciezar():
        m = R.choice([0.25, 0.5, 2, 4, 5, 12, 35, 50, 62, 75, 80])
        return nq("Jaki jest ciężar ciała o masie %s kg? (przyjmij g = 9,81 m/s²)" % num(m), m * G, [m, m / G, m * G * 10], "N",
                  "F_g = m · g = %s · 9,81 = %s N." % (num(m), num(m * G)))

    def wypadkowa():
        a, b = rr(R, 120, 900, 10), rr(R, 20, 110, 10)
        return nq("Na wózek działa siła %d N skierowana do przodu i siła oporu %d N skierowana do tyłu. Ile wynosi siła wypadkowa?" % (a, b),
                  a - b, [a + b, (a + b) / 2, a], "N", "Siły mają przeciwne zwroty: %d − %d = %d N do przodu." % (a, b, a - b))

    def sprezyna():
        k, x = R.choice([20, 40, 50, 80, 120, 200, 250, 400]), R.choice([2, 3, 4, 5, 6, 8, 10, 12, 15])
        return nq("Sprężynę o współczynniku sprężystości %d N/m rozciągnięto o %d cm. Jaka jest wartość siły sprężystości?" % (k, x), k * x / 100,
                  [k * x, k / x, k * x / 10], "N", "F = k · x = %d · %s = %s N." % (k, num(x / 100), num(k * x / 100)))

    def cisnienie():
        f, a = R.choice([200, 400, 600, 750, 900, 1200, 2400]), R.choice([0.02, 0.05, 0.1, 0.2, 0.25, 0.4, 0.5])
        return nq("Siła %d N działa prostopadle na powierzchnię %s m². Jakie jest ciśnienie?" % (f, num(a)), f / a, [f * a, a / f, f / (a * 100)], "Pa",
                  "p = F : S = %d : %s = %s Pa." % (f, num(a), num(f / a)))

    def hydro():
        h = R.choice([0.5, 1, 2, 3, 5, 8, 10, 15, 20])
        p = 1000 * G * h
        return nq("Jakie ciśnienie hydrostatyczne panuje w wodzie na głębokości %s m? (gęstość wody 1000 kg/m³, g = 9,81 m/s²)" % num(h), p,
                  [1000 * h, G * h, p / 1000], "Pa", "p = ρ · g · h = 1000 · 9,81 · %s = %s Pa." % (num(h), num(p)))

    def wypor():
        V = R.choice([0.001, 0.002, 0.005, 0.01, 0.02, 0.05])
        f = 1000 * G * V
        return nq("Ciało o objętości %s m³ jest całkowicie zanurzone w wodzie. Jaka siła wyporu na nie działa? (ρ_wody = 1000 kg/m³, g = 9,81 m/s²)" % num(V), f,
                  [1000 * V, G * V, f * 10], "N", "F_w = ρ · g · V = 1000 · 9,81 · %s = %s N." % (num(V), num(f)))
    return pick(R, newton, ciezar, wypadkowa, sprezyna, cisnienie, hydro, wypor)


@reg("f_energia")
def f_energia(R, lv):
    def kin():
        m, v = R.choice([2, 5, 10, 60, 70, 80, 800, 1000, 1200]), R.choice([2, 3, 4, 5, 8, 10, 12, 15, 20, 25])
        e = 0.5 * m * v * v
        return nq("Ciało o masie %s kg porusza się z prędkością %d m/s. Jaka jest jego energia kinetyczna?" % (num(m), v), e,
                  [m * v * v, 0.5 * m * v, m * v], "J", "E_k = ½ · m · v² = ½ · %s · %d² = %s J." % (num(m), v, num(e)))

    def pot():
        m, h = R.choice([0.5, 2, 5, 10, 45, 60, 75, 250]), R.choice([2, 3, 5, 8, 10, 12, 20, 25, 40])
        e = m * G * h
        return nq("Ciało o masie %s kg podniesiono na wysokość %d m. O ile wzrosła jego energia potencjalna grawitacji? (g = 9,81 m/s²)" % (num(m), h), e,
                  [m * h, 0.5 * m * G * h, G * h], "J", "E_p = m · g · h = %s · 9,81 · %d = %s J." % (num(m), h, num(e)))

    def praca():
        f, s = rr(R, 20, 600, 10), R.choice([2, 3, 4, 5, 8, 12, 15, 20, 30])
        return nq("Siła %d N przesunęła ciało o %d m w kierunku działania siły. Jaką pracę wykonała?" % (f, s), f * s,
                  [f / s, s / f, f + s], "J", "W = F · s = %d · %d = %s J." % (f, s, num(f * s)))

    def moc():
        w, t = rr(R, 600, 9000, 300), R.choice([3, 4, 5, 6, 10, 12, 15, 20, 30])
        return nq("Silnik wykonał pracę %s J w czasie %d s. Jaka jest jego moc?" % (num(w), t), w / t, [w * t, t / w, w / (t * 60)], "W",
                  "P = W : t = %s : %d = %s W." % (num(w), t, num(w / t)))

    def sprawnosc():
        ein, frac = rr(R, 200, 2000, 50), R.choice([0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.6, 0.75, 0.8, 0.9])
        nut = ein * frac
        return nq("Urządzenie pobiera %s J energii i oddaje %s J energii użytecznej. Jaka jest jego sprawność?" % (num(ein), num(nut)), frac * 100,
                  [ein / nut * 100, (1 - frac) * 100, frac], "%", "η = E_użyteczna : E_pobrana · 100%% = %s : %s · 100%% = %s%%." % (num(nut), num(ein), num(frac * 100)))

    def spadek():
        h = R.choice([1.25, 2, 5, 10, 15, 20, 30, 45, 80])
        v = math.sqrt(2 * G * h)
        return nq("Piłka spada swobodnie z wysokości %s m (bez oporu powietrza). Z jaką prędkością uderzy w ziemię? (g = 9,81 m/s²)" % num(h), v,
                  [math.sqrt(G * h), 2 * G * h, G * h], "m/s", "E_p = E_k: m · g · h = ½ · m · v², więc v = √(2 · 9,81 · %s) = %s m/s." % (num(h), num(v)))

    def ped():
        m, v = R.choice([0.2, 0.5, 2, 5, 60, 80, 1000, 1500]), R.choice([2, 3, 4, 5, 10, 15, 20, 30])
        return nq("Jaki pęd ma ciało o masie %s kg poruszające się z prędkością %d m/s?" % (num(m), v), m * v,
                  [m / v, 0.5 * m * v * v, m * v * v], "kg · m/s", "p = m · v = %s · %d = %s kg · m/s." % (num(m), v, num(m * v)))
    return pick(R, kin, pot, praca, moc, sprawnosc, spadek, ped)


@reg("f_grawitacja")
def f_grawitacja(R, lv):
    def okrag():
        r, T = R.choice([0.5, 0.8, 1.2, 2, 3, 5, 10, 25]), R.choice([0.5, 1, 1.5, 2, 4, 5, 8, 12])
        v = 2 * math.pi * r / T
        return nq("Ciało porusza się ruchem jednostajnym po okręgu o promieniu %s m z okresem %s s. Jaka jest jego prędkość liniowa?" % (num(r), num(T)), v,
                  [math.pi * r / T, 2 * math.pi * T / r, r / T], "m/s", "v = 2πr : T = 2π · %s : %s = %s m/s." % (num(r), num(T), num(v)))

    def dosr():
        m, v, r = R.choice([0.2, 0.5, 2, 60, 75, 800, 1000]), R.choice([2, 3, 4, 5, 8, 10, 15, 20]), R.choice([0.5, 1, 2, 4, 5, 10, 25, 50])
        f = m * v * v / r
        return nq("Ciało o masie %s kg porusza się z prędkością %d m/s po okręgu o promieniu %s m. Jaka siła dośrodkowa na nie działa?" % (num(m), v, num(r)), f,
                  [m * v / r, m * v * v * r, m * v * v / (2 * r)], "N", "F_d = m · v² : r = %s · %d² : %s = %s N." % (num(m), v, num(r), num(f)))

    def odl():
        k = R.choice([2, 3, 4, 5, 10])
        return it("Odległość między dwoma ciałami zwiększono %d razy. Jak zmieniła się siła grawitacji?" % k, "zmalała %d razy" % (k * k),
                  ["zmalała %d razy" % k, "wzrosła %d razy" % (k * k), "zmalała %d razy" % (2 * k) if 2 * k != k * k else "zmalała %d razy" % (k * k * k)],
                  "F = G · m · M : r². Gdy r rośnie %d razy, r² rośnie %d razy, a siła maleje %d razy." % (k, k * k, k * k))

    def masa():
        k = R.choice([2, 3, 4, 5])
        return it("Masę jednego z dwóch przyciągających się ciał zwiększono %d razy (odległość bez zmian). Jak zmieniła się siła grawitacji?" % k, "wzrosła %d razy" % k,
                  ["wzrosła %d razy" % (k * k), "zmalała %d razy" % k, "nie zmieniła się"], "Siła grawitacji jest wprost proporcjonalna do masy: wzrosła %d razy." % k)

    def ksiezyc():
        m = R.choice([2, 5, 10, 12, 30, 60, 70, 80, 90])
        return nq("Jaki ciężar ma na Księżycu ciało o masie %d kg? (przyspieszenie grawitacyjne na Księżycu 1,62 m/s²)" % m, m * 1.62,
                  [m * G, m / 1.62, m], "N", "F = m · g_K = %d · 1,62 = %s N." % (m, num(m * 1.62)))
    return pick(R, okrag, dosr, odl, masa, ksiezyc)


@reg("f_prad")
def f_prad(R, lv):
    def ohm():
        U, I = R.choice([1.5, 3, 4.5, 6, 9, 12, 24, 230]), R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 1.5, 2, 3])
        return nq("Na oporniku jest napięcie %s V, a natężenie prądu wynosi %s A. Jaki jest opór opornika?" % (num(U), num(I)), U / I,
                  [U * I, I / U, U + I], "Ω", "R = U : I = %s : %s = %s Ω." % (num(U), num(I), num(U / I)))

    def natezenie():
        U, Rw = R.choice([6, 9, 12, 24, 230]), R.choice([2, 4, 5, 8, 10, 20, 40, 50, 100])
        return nq("Opornik o oporze %d Ω podłączono do napięcia %d V. Jakie jest natężenie prądu?" % (Rw, U), U / Rw, [U * Rw, Rw / U, U - Rw if U > Rw else U + Rw], "A",
                  "I = U : R = %d : %d = %s A." % (U, Rw, num(U / Rw)))

    def moc():
        U, I = R.choice([6, 12, 24, 230]), R.choice([0.5, 1, 1.5, 2, 4, 5, 8, 10])
        return nq("Urządzenie pracuje przy napięciu %d V, a natężenie prądu wynosi %s A. Jaka jest jego moc?" % (U, num(I)), U * I, [U / I, I / U, U + I], "W",
                  "P = U · I = %d · %s = %s W." % (U, num(I), num(U * I)))

    def kwh():
        P, t = R.choice([60, 100, 500, 800, 1200, 1500, 2000, 2500]), R.choice([0.5, 1.5, 2, 3, 4, 5, 6, 8, 10])
        e = P * t / 1000
        return nq("Urządzenie o mocy %d W pracowało przez %s h. Ile energii elektrycznej zużyło?" % (P, num(t)), e, [P * t, P * t / 100, P / t], "kWh",
                  "E = P · t = %s kW · %s h = %s kWh." % (num(P / 1000), num(t), num(e)))

    def laczenie():
        a, b = R.choice([2, 3, 4, 5, 6, 10, 12, 20, 30]), R.choice([4, 6, 8, 15, 20, 24, 40, 60])
        if a == b:
            return None
        par = a * b / (a + b)
        if R.random() < 0.5:
            return nq("Dwa oporniki o oporach %d Ω i %d Ω połączono szeregowo. Jaki jest opór zastępczy?" % (a, b), a + b, [par, a * b, abs(a - b)], "Ω",
                      "Szeregowo: R_z = R₁ + R₂ = %d + %d = %d Ω." % (a, b, a + b))
        return nq("Dwa oporniki o oporach %d Ω i %d Ω połączono równolegle. Jaki jest opór zastępczy?" % (a, b), par, [a + b, a * b, (a + b) / 2], "Ω",
                  "Równolegle: 1/R_z = 1/%d + 1/%d, więc R_z = %s Ω (mniej niż najmniejszy opór)." % (a, b, num(par)))

    def ladunek():
        I, t = R.choice([0.2, 0.5, 1.5, 2, 3, 4]), R.choice([5, 10, 20, 30, 60, 120])
        return nq("Przez przewodnik płynie prąd o natężeniu %s A przez %d s. Jaki ładunek przepłynął?" % (num(I), t), I * t, [I / t, t / I, I + t], "C",
                  "q = I · t = %s · %d = %s C." % (num(I), t, num(I * t)))

    def koszt():
        P, t, c = R.choice([100, 500, 1000, 1500, 2000]), R.choice([2, 3, 4, 5, 6, 10]), R.choice([0.8, 0.9, 1.1, 1.2])
        e = P * t / 1000
        return nq("Czajnik o mocy %d W pracował łącznie %d h. Ile kosztowała zużyta energia, jeśli 1 kWh kosztuje %s zł?" % (P, t, num(c)), e * c,
                  [P * t * c, e / c, e], "zł", "E = %s kW · %d h = %s kWh; koszt = %s · %s zł = %s zł." % (num(P / 1000), t, num(e), num(e), num(c), num(e * c)))
    return pick(R, ohm, natezenie, moc, kwh, laczenie, ladunek, koszt)


@reg("f_fale")
def f_fale(R, lv):
    def dlugosc():
        f = R.choice([85, 100, 136, 170, 200, 250, 340, 425, 500, 680, 850, 1000, 1360, 1700, 2000, 3400, 4000])
        return nq("Fala dźwiękowa ma częstotliwość %d Hz. Prędkość dźwięku w powietrzu wynosi 340 m/s. Jaka jest długość fali?" % f, 340 / f,
                  [f / 340, 340 * f, 340 / (2 * f)], "m", "λ = v : f = 340 : %d = %s m." % (f, num(340 / f)))

    def czest():
        T = R.choice([0.2, 0.25, 0.4, 0.5, 0.8, 1, 1.25, 2, 2.5, 4, 5, 8, 10, 12.5, 16, 20, 25, 40, 50])
        return nq("Okres drgań wynosi %s ms. Jaka jest częstotliwość drgań?" % num(T), 1000 / T, [1 / T, T, 1000 * T], "Hz",
                  "f = 1 : T = 1 : %s s = %s Hz." % (num(T / 1000), num(1000 / T)))

    def predkosc():
        f, l = R.choice([2, 3, 4, 5, 6, 8, 10, 12, 25, 50]), R.choice([0.2, 0.4, 0.5, 0.75, 1.2, 1.5, 2, 2.5, 3, 4])
        return nq("Fala na sznurze ma częstotliwość %d Hz i długość %s m. Z jaką prędkością się rozchodzi?" % (f, num(l)), f * l,
                  [f / l, l / f, f + l], "m/s", "v = λ · f = %s · %d = %s m/s." % (num(l), f, num(f * l)))

    def echo():
        t = R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.4, 1.5, 1.6, 1.8, 2, 2.4, 2.5, 3])
        return nq("Krzyknąłeś w stronę skalnej ściany i usłyszałeś echo po %s s. Jak daleko jest ściana? (prędkość dźwięku 340 m/s)" % num(t), 340 * t / 2,
                  [340 * t, 340 / t, 340 * t / 4], "m", "Dźwięk biegnie tam i z powrotem: s = v · t : 2 = 340 · %s : 2 = %s m." % (num(t), num(340 * t / 2)))

    def wahadlo():
        n, t = R.choice([10, 20, 25, 30, 40, 50]), R.choice([8, 10, 12, 15, 16, 20, 24, 30, 40])
        return nq("Wahadło wykonało %d pełnych drgań w czasie %d s. Jaki jest okres drgań?" % (n, t), t / n, [n / t, n * t, t / (2 * n)], "s",
                  "T = t : n = %d : %d = %s s." % (t, n, num(t / n)))

    def soczewka():
        f = R.choice([0.1, 0.2, 0.25, 0.4, 0.5, 1, 2])
        return nq("Ogniskowa soczewki skupiającej wynosi %s m. Jaka jest jej zdolność skupiająca?" % num(f), 1 / f, [f, 1 / (2 * f), 2 / f], "D",
                  "Z = 1 : f = 1 : %s m = %s D." % (num(f), num(1 / f)))
    return pick(R, dlugosc, czest, predkosc, echo, wahadlo, soczewka)


@reg("f_jadro")
def f_jadro(R, lv):
    def zostalo():
        th, k, n0 = R.choice([2, 5, 8, 6, 12, 15, 30]), R.choice([1, 2, 3, 4, 5]), R.choice([800, 1600, 3200, 6400, 12800])
        n = n0 / 2 ** k
        return nq("Czas połowicznego rozpadu izotopu wynosi %d dni. Początkowo jest %s jąder. Ile jąder pozostanie po %d dniach?" % (th, num(n0), th * k), n,
                  [n0 / (2 * k), n0 - n, n0 / 2 ** (k - 1) if k > 1 else n0 / 4], "",
                  "%d dni = %d czasy połowicznego rozpadu: %s · (½)^%d = %s." % (th * k, k, num(n0), k, num(n)))

    def ile():
        th, k = R.choice([3, 4, 5, 6, 8, 10, 12, 24]), R.choice([2, 3, 4, 5, 6])
        return nq("Ile czasów połowicznego rozpadu minęło po %d godzinach, jeśli czas połowicznego rozpadu wynosi %d h?" % (th * k, th), k,
                  [th * k, k + 1, 2 ** k], "", "%d : %d = %d." % (th * k, th, k))

    def czesc():
        k = R.choice([2, 3, 4, 5, 6])
        a = "1/%d" % (2 ** k)
        w = sorted({"1/%d" % (2 * k), "1/%d" % (2 ** (k + 1)), "1/%d" % (2 ** (k - 1)) if k > 1 else "1", "%d/%d" % (2 ** k - 1, 2 ** k), "1/%d" % (k + 1)} - {a})
        return it("Jaka część początkowej liczby jąder pozostanie po %d czasach połowicznego rozpadu?" % k, a, R.sample(w, 3),
                  "Po każdym czasie połowicznego rozpadu zostaje połowa: (½)^%d = %s." % (k, a))

    def masa():
        th, k, m0 = R.choice([2, 5, 8, 12, 30]), R.choice([1, 2, 3, 4]), R.choice([16, 32, 64, 80, 120, 200])
        return nq("Próbka zawiera %d mg izotopu o czasie połowicznego rozpadu %d lat. Ile miligramów tego izotopu pozostanie po %d latach?" % (m0, th, th * k), m0 / 2 ** k,
                  [m0 / (2 * k), m0 - m0 / 2 ** k, m0 / 2 ** (k + 1)], "mg", "Po %d czasach połowicznego rozpadu: %d · (½)^%d = %s mg." % (k, m0, k, num(m0 / 2 ** k)))

    def nukleony():
        Z, A = R.choice([(6, 14), (8, 16), (11, 23), (19, 40), (26, 56), (53, 131), (55, 137), (82, 206), (88, 226), (90, 232), (92, 235), (92, 238), (94, 239), (27, 60)])
        k = R.choice(["protonów", "neutronów", "nukleonów"])
        a = {"protonów": Z, "neutronów": A - Z, "nukleonów": A}[k]
        w = sorted({Z, A, A - Z, A + Z, Z + 2, A - Z + 1} - {a})
        return it("Jądro ma liczbę atomową Z = %d i liczbę masową A = %d. Ile ma %s?" % (Z, A, k), str(a), [str(x) for x in R.sample(w, 3)],
                  "Protony: Z = %d, nukleony: A = %d, neutrony: A − Z = %d." % (Z, A, A - Z))

    def alfa():
        Z, A = R.choice([(92, 238), (88, 226), (86, 222), (84, 210), (90, 232), (94, 239), (95, 241)])
        if R.random() < 0.5:
            a = "Z = %d, A = %d" % (Z - 2, A - 4)
            w = ["Z = %d, A = %d" % (Z - 4, A - 2), "Z = %d, A = %d" % (Z + 1, A), "Z = %d, A = %d" % (Z - 2, A - 2)]
            return it("Jądro o Z = %d i A = %d uległo rozpadowi α. Jakie są liczby Z i A jądra pochodnego?" % (Z, A), a, w, "Rozpad α: Z maleje o 2, A maleje o 4.")
        a = "Z = %d, A = %d" % (Z + 1, A)
        w = ["Z = %d, A = %d" % (Z - 1, A), "Z = %d, A = %d" % (Z + 1, A + 1), "Z = %d, A = %d" % (Z - 2, A - 4)]
        return it("Jądro o Z = %d i A = %d uległo rozpadowi β⁻. Jakie są liczby Z i A jądra pochodnego?" % (Z, A), a, w, "Rozpad β⁻: Z rośnie o 1, A się nie zmienia.")
    return pick(R, zostalo, ile, czesc, masa, nukleony, alfa)


@reg("f_cieplo")
def f_cieplo(R, lv):
    def wlasciwe():
        m, dT = R.choice([0.2, 0.5, 1, 1.5, 2, 2.5, 3, 4]), R.choice([5, 10, 15, 20, 30, 40, 50, 60, 80])
        q = 4.2 * m * dT
        return nq("Ile ciepła trzeba dostarczyć, aby ogrzać %s kg wody o %d °C? (ciepło właściwe wody 4200 J/(kg · °C))" % (num(m), dT), q, [m * dT, 4.2 * dT, 42 * m * dT],
                  "kJ", "Q = c · m · ΔT = 4200 · %s · %d = %s kJ." % (num(m), dT, num(q)))

    def gestosc():
        m, V = R.choice([27, 54, 79, 89, 113, 135, 158, 178, 270]), R.choice([10, 20, 25, 30, 50])
        return nq("Klocek ma masę %d g i objętość %d cm³. Jaka jest jego gęstość?" % (m, V), m / V, [V / m, m * V, m / (V * 10)], "g/cm³",
                  "ρ = m : V = %d : %d = %s g/cm³." % (m, V, num(m / V)))

    def kelwin():
        t = R.choice([-40, -20, -10, 0, 15, 20, 25, 37, 50, 100, 120])
        T = t + 273
        return it("Ile to kelwinów: %s °C?" % (("−%d" % -t) if t < 0 else str(t)), "%d K" % T,
                  ["%d K" % (T - 546) if T - 546 > 0 else "%d K" % (T + 100), "%d K" % (t + 100) if t + 100 > 0 else "%d K" % (T + 27), "%d K" % (T + 1)],
                  "T = t + 273 = %d K." % T)

    def izoterma():
        p1, V1, k = R.choice([100, 120, 150, 200, 250]), R.choice([2, 3, 4, 6, 8, 12]), R.choice([2, 3, 4])
        p2 = p1 * k
        return nq("Gaz o ciśnieniu %d kPa zajmuje objętość %d l. W stałej temperaturze sprężono go do ciśnienia %d kPa. Jaka jest teraz jego objętość?" % (p1, V1, p2),
                  V1 / k, [V1 * k, V1 * p2 / 100, V1 + k], "l", "p · V = const: V₂ = %d · %d : %d = %s l." % (p1, V1, p2, num(V1 / k)))

    def topnienie():
        m = R.choice([0.1, 0.2, 0.5, 1, 1.5, 2, 3])
        q = 334 * m
        return nq("Ile ciepła trzeba dostarczyć, aby stopić %s kg lodu o temperaturze 0 °C? (ciepło topnienia lodu 334 kJ/kg)" % num(m), q, [334 / m, 4.2 * m, 334 * m * 10], "kJ",
                  "Q = c_t · m = 334 · %s = %s kJ." % (num(m), num(q)))
    return pick(R, wlasciwe, gestosc, kelwin, izoterma, topnienie)


grouper("g_fizyka", {
    "wielkości skalarne": ["masa", "czas", "temperatura", "energia", "objętość", "gęstość", "praca"],
    "wielkości wektorowe": ["siła", "prędkość", "przyspieszenie", "przemieszczenie", "pęd"]},
    {"jednostki energii": ["dżul", "kilowatogodzina", "elektronowolt", "kilodżul"],
     "jednostki mocy": ["wat", "kilowat", "megawat"],
     "jednostki ciśnienia": ["paskal", "hektopaskal", "bar"],
     "jednostki siły": ["niuton", "kiloniuton", "meganiuton"]},
    {"promieniowanie jonizujące": ["promieniowanie α", "promieniowanie β", "promieniowanie γ", "promieniowanie rentgenowskie"],
     "promieniowanie niejonizujące": ["fale radiowe", "mikrofale", "podczerwień", "światło widzialne"]},
    {"fale poprzeczne": ["światło", "fale radiowe", "fala na napiętej linie", "promieniowanie rentgenowskie"],
     "fale podłużne": ["dźwięk w powietrzu", "ultradźwięki", "fala zagęszczeń w sprężynie"]},
    {"przewodniki prądu": ["miedź", "aluminium", "srebro", "grafit", "woda z solą"],
     "izolatory": ["szkło", "porcelana", "guma", "suche drewno", "plastik"]})

tfm("f_tf", ["W ruchu jednostajnym prostoliniowym prędkość jest stała.", "Ciało, na które nie działa siła wypadkowa, może poruszać się ze stałą prędkością.",
             "W spadku swobodnym bez oporu powietrza przyspieszenie wynosi około 9,81 m/s².", "W połączeniu szeregowym natężenie prądu jest wszędzie takie samo.",
             "W połączeniu równoległym na każdej gałęzi jest takie samo napięcie.", "Dźwięk nie rozchodzi się w próżni.",
             "Promieniowanie α ma najmniejszą przenikliwość.", "W ruchu jednostajnym po okręgu siła wypadkowa jest skierowana do środka okręgu.",
             "Energia nie znika, lecz zamienia się w inne postacie.", "Siły akcji i reakcji działają na różne ciała."],
    [("Cięższe ciało spada bez oporu powietrza szybciej.", "bez oporu powietrza wszystkie ciała spadają z takim samym przyspieszeniem."),
     ("Do ruchu ze stałą prędkością zawsze potrzebna jest siła wypadkowa.", "przy stałej prędkości siła wypadkowa wynosi zero (I zasada dynamiki)."),
     ("W połączeniu szeregowym na każdym oporniku jest takie samo napięcie.", "w połączeniu szeregowym napięcie się dzieli; jednakowe jest natężenie."),
     ("Promieniowanie γ zatrzymuje kartka papieru.", "kartka zatrzymuje promieniowanie α; promieniowanie γ przenika nawet przez beton."),
     ("Światło potrzebuje ośrodka, aby się rozchodzić.", "światło rozchodzi się także w próżni."),
     ("Im większa częstotliwość, tym większa długość fali.", "przy tej samej prędkości większa częstotliwość oznacza krótszą falę."),
     ("Po dwóch czasach połowicznego rozpadu cały izotop się rozpada.", "po dwóch czasach połowicznego rozpadu zostaje jeszcze ćwierć jąder."),
     ("Sprawność urządzenia może być większa niż 100%.", "urządzenie nie może oddać więcej energii użytecznej, niż pobiera.")], "fizyce")


# ================================================================== chemia
EL = [("H", "wodór", 1, 1), ("Li", "lit", 3, 7), ("C", "węgiel", 6, 12), ("N", "azot", 7, 14), ("O", "tlen", 8, 16), ("F", "fluor", 9, 19),
      ("Ne", "neon", 10, 20), ("Na", "sód", 11, 23), ("Mg", "magnez", 12, 24), ("Al", "glin", 13, 27), ("P", "fosfor", 15, 31),
      ("S", "siarka", 16, 32), ("Cl", "chlor", 17, 35), ("K", "potas", 19, 39), ("Ca", "wapń", 20, 40), ("Fe", "żelazo", 26, 56),
      ("Cu", "miedź", 29, 64), ("Zn", "cynk", 30, 65), ("Br", "brom", 35, 80), ("Ag", "srebro", 47, 108), ("I", "jod", 53, 127)]
ION = [("Na⁺", 11, 10), ("K⁺", 19, 18), ("Li⁺", 3, 2), ("Mg²⁺", 12, 10), ("Ca²⁺", 20, 18), ("Al³⁺", 13, 10), ("Cl⁻", 17, 18), ("F⁻", 9, 10),
       ("O²⁻", 8, 10), ("S²⁻", 16, 18), ("Br⁻", 35, 36), ("Fe³⁺", 26, 23), ("Fe²⁺", 26, 24), ("Cu²⁺", 29, 27), ("Zn²⁺", 30, 28)]
AM = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 64, "P": 31}
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
COMP = [("H2O", "woda"), ("CO2", "tlenek węgla(IV)"), ("NaCl", "chlorek sodu"), ("CH4", "metan"), ("C6H12O6", "glukoza"), ("NH3", "amoniak"),
        ("H2SO4", "kwas siarkowy(VI)"), ("CaCO3", "węglan wapnia"), ("NaOH", "wodorotlenek sodu"), ("HCl", "chlorowodór"), ("C2H5OH", "etanol"),
        ("O2", "tlen"), ("N2", "azot"), ("MgO", "tlenek magnezu"), ("Fe2O3", "tlenek żelaza(III)"), ("CuSO4", "siarczan(VI) miedzi(II)"), ("KCl", "chlorek potasu"),
        ("C3H8", "propan"), ("Al2O3", "tlenek glinu"), ("NaHCO3", "wodorowęglan sodu"), ("H3PO4", "kwas fosforowy(V)"), ("SO2", "tlenek siarki(IV)"),
        ("C12H22O11", "sacharoza"), ("CaO", "tlenek wapnia"), ("HNO3", "kwas azotowy(V)"), ("Ca(OH)2", "wodorotlenek wapnia"), ("KOH", "wodorotlenek potasu")]


def parse(f):
    import re
    out = {}

    def add(el, n):
        out[el] = out.get(el, 0) + n
    m = re.match(r"^(.*)\(([A-Za-z0-9]+)\)(\d+)$", f)
    if m:
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", m.group(1)):
            add(el, int(n or 1))
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", m.group(2)):
            add(el, int(n or 1) * int(m.group(3)))
        return out
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        add(el, int(n or 1))
    return out


def molar(f):
    return sum(AM[e] * n for e, n in parse(f).items())


def fm(f):
    return f.translate(SUB)


@reg("c_atom")
def c_atom(R, lv):
    def czastki():
        s, nazwa, Z, A = R.choice(EL[1:])
        k = R.choice(["protonów", "neutronów", "elektronów"])
        a = {"protonów": Z, "neutronów": A - Z, "elektronów": Z}[k]
        w = sorted({Z, A, A - Z, A + Z, Z + 1, abs(A - 2 * Z) + 1} - {a})
        return it("Ile %s ma atom pierwiastka o symbolu %s (%s), jeśli liczba atomowa wynosi %d, a liczba masowa %d?" % (k, s, nazwa, Z, A), str(a), [str(x) for x in R.sample(w, 3)],
                  "%s: %d protonów, %d elektronów i %d − %d = %d neutronów." % (cap(nazwa), Z, Z, A, Z, A - Z))

    def jon():
        s, Z, e = R.choice(ION)
        w = sorted({Z, Z + (Z - e), e + 1, e - 1, Z + 1} - {e})
        return it("Ile elektronów ma jon %s (liczba atomowa %d)?" % (s, Z), str(e), [str(x) for x in R.sample(w, 3)],
                  "Jon %s ma %d protonów i %d elektronów; różnica to ładunek jonu." % (s, Z, e))

    def ktory():
        s, nazwa, Z, A = R.choice(EL[1:])
        others = [x for x in EL if x[1] != nazwa]
        return it("Atom ma %d protonów i %d neutronów. Który to pierwiastek?" % (Z, A - Z), "%s (%s)" % (nazwa, s),
                  ["%s (%s)" % (x[1], x[0]) for x in R.sample(others, 3)], "Liczba atomowa %d to %s; liczba masowa = %d + %d = %d." % (Z, nazwa, Z, A - Z, A))

    def powloki():
        s, nazwa, Z, A = R.choice([x for x in EL if 3 <= x[2] <= 20])
        conf = [min(Z, 2)]
        r = Z - 2
        while r > 0:
            conf.append(min(r, 8))
            r -= 8
        a = ", ".join(map(str, conf))
        w = set()
        if len(conf) > 1:
            w.add(", ".join(map(str, conf[:-1] + [conf[-1] - 1, 1])))
            w.add(", ".join(map(str, [1] + conf[1:-1] + [conf[-1] + 1])))
        w.add(", ".join(map(str, conf + [1])))
        w.add(", ".join(map(str, [2, Z - 2])) if Z > 3 else "3")
        w.discard(a)
        if len(w) < 3:
            return None
        return it("Jaki jest rozkład elektronów na powłokach w atomie %s (Z = %d)?" % (nazwa, Z), a, R.sample(sorted(w), 3),
                  "Na powłoce K mieszczą się 2 elektrony, na powłoce L – 8; Z = %d daje %s." % (Z, a))
    return pick(R, czastki, jon, ktory, powloki)


@reg("c_mol")
def c_mol(R, lv):
    f, nazwa = R.choice(COMP)
    M = molar(f)

    def masa_molowa():
        return nq("Jaka jest masa molowa związku %s (%s)?" % (fm(f), nazwa), M, [M / 2, M + 16, sum(AM[e] for e in parse(f))], "g/mol",
                  "Dodajemy masy atomowe: %s = %s g/mol." % (fm(f), num(M, 4)), d=4)

    def mole():
        m = R.choice([4.5, 9, 12, 18, 25, 36, 50, 75, 100, 150, 250])
        n = m / M
        return nq("Ile moli stanowi %s g %s? (M = %s g/mol)" % (num(m), fm(f), num(M, 4)), n, [m * M, M / m, n * 10], "mol",
                  "n = m : M = %s : %s = %s mol." % (num(m), num(M, 4), num(n)))

    def gramy():
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1.5, 2, 2.5, 3, 4])
        return nq("Ile gramów waży %s %s? (M = %s g/mol)" % (mola(n), fm(f), num(M, 4)), n * M, [M / n, n / M, n * M / 10], "g",
                  "m = n · M = %s · %s = %s g." % (num(n), num(M, 4), num(n * M)))

    def czasteczki():
        n = R.choice([0.5, 1.5, 2, 3, 0.25, 0.1, 4])
        return nq("Ile cząsteczek (drobin) zawiera %s %s? (N_A = 6,02 · 10²³)" % (mola(n), fm(f)), n * NA, [NA / n, n * NA * 10, NA], "",
                  "N = n · N_A = %s · 6,02 · 10²³ = %s." % (num(n), num(n * NA)))

    def molowe():
        n, V = R.choice([0.05, 0.1, 0.2, 0.25, 0.5, 1, 1.5]), R.choice([0.25, 0.5, 1, 2, 2.5])
        return nq("W %s dm³ roztworu rozpuszczono %s %s. Jakie jest stężenie molowe roztworu?" % (num(V), mola(n), fm(f)), n / V, [n * V, V / n, n / (V * 1000)], "mol/dm³",
                  "c_m = n : V = %s : %s = %s mol/dm³." % (num(n), num(V), num(n / V)))

    def procent():
        p = parse(f)
        if len(p) < 2:
            return None
        e = R.choice(sorted(p))
        pc = AM[e] * p[e] / M * 100
        return nq("Jaka jest zawartość procentowa (procent masowy) %s w związku %s (%s)?" % (e, fm(f), nazwa), pc,
                  [AM[e] / M * 100 if p[e] > 1 else 100 - pc, 100 / len(p), p[e] / sum(p.values()) * 100], "%",
                  "%d · %s : %s · 100%% = %s%%." % (p[e], num(AM[e], 4), num(M, 4), num(pc)))

    def gaz():
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1.5, 2, 3, 4])
        return nq("Jaką objętość w warunkach normalnych zajmuje %s gazu? (objętość molowa 22,4 dm³/mol)" % mola(n), n * 22.4, [22.4 / n, n * 24.0 * 10, n + 22.4], "dm³",
                  "V = n · 22,4 = %s · 22,4 = %s dm³." % (num(n), num(n * 22.4)))
    return pick(R, masa_molowa, mole, gramy, czasteczki, molowe, procent, gaz)


@reg("c_stezenie")
def c_stezenie(R, lv):
    def cp():
        ms, mw = R.choice([5, 10, 15, 20, 25, 30, 40, 50]), R.choice([45, 60, 75, 80, 95, 120, 150, 170, 200])
        c = ms / (ms + mw) * 100
        return nq("W %d g wody rozpuszczono %d g soli. Jakie jest stężenie procentowe roztworu?" % (mw, ms), c, [ms / mw * 100, mw / (ms + mw) * 100, ms], "%",
                  "c_p = m_s : m_r · 100%% = %d : %d · 100%% = %s%%." % (ms, ms + mw, num(c)))

    def substancja():
        mr, c = R.choice([50, 80, 100, 120, 150, 200, 250, 300, 400, 500]), R.choice([2, 4, 5, 8, 10, 12, 15, 20, 25])
        return nq("Ile gramów substancji zawiera %d g roztworu o stężeniu %d%%?" % (mr, c), mr * c / 100, [mr / c, mr * c, mr - mr * c / 100], "g",
                  "m_s = c_p · m_r : 100%% = %d%% · %d g : 100%% = %s g." % (c, mr, num(mr * c / 100)))

    def rozcienczenie():
        m, c, dw = R.choice([100, 200, 250, 400, 500]), R.choice([10, 20, 25, 30, 40]), R.choice([100, 150, 200, 300, 500])
        c2 = m * c / (m + dw)
        return nq("Do %d g roztworu o stężeniu %d%% dolano %d g wody. Jakie jest nowe stężenie procentowe?" % (m, c, dw), c2, [c / 2, c - dw / 100, m * c / dw], "%",
                  "m_s = %s g; c_p = %s : %d · 100%% = %s%%." % (num(m * c / 100), num(m * c / 100), m + dw, num(c2)))

    def rozp():
        r, mw = R.choice([20, 31, 36, 40, 50, 64, 88]), R.choice([50, 200, 250, 300, 500])
        return nq("Rozpuszczalność soli w danej temperaturze wynosi %d g na 100 g wody. Ile gramów tej soli można rozpuścić w %d g wody?" % (r, mw), r * mw / 100,
                  [r, r * 100 / mw, r + mw], "g", "%d g na 100 g wody, więc w %d g wody: %d · %d : 100 = %s g." % (r, mw, r, mw, num(r * mw / 100)))
    return pick(R, cp, substancja, rozcienczenie, rozp)


@reg("c_ph")
def c_ph(R, lv):
    sup = lambda k: str(k).translate(SUPT)

    def kwas():
        k = R.choice([1, 2, 3, 4, 5])
        return it("Stężenie jonów H⁺ w roztworze mocnego kwasu wynosi 10⁻%s mol/dm³. Jakie jest pH?" % sup(k), str(k),
                  ["−%d" % k, str(14 - k), str(k + 1)], "pH = −log [H⁺] = %d." % k)

    def zasada():
        k = R.choice([1, 2, 3, 4, 5])
        return it("Stężenie jonów OH⁻ w roztworze mocnej zasady wynosi 10⁻%s mol/dm³ (25 °C). Jakie jest pH?" % sup(k),
                  str(14 - k), [str(k), str(14 + k), str(13 - k)], "pOH = %d, więc pH = 14 − %d = %d." % (k, k, 14 - k))

    def rozc():
        p, f = R.choice([1, 2, 3, 4]), R.choice([10, 100, 1000])
        d = {10: 1, 100: 2, 1000: 3}[f]
        return it("Roztwór mocnego kwasu o pH = %d rozcieńczono wodą %d razy. Jakie jest teraz pH?" % (p, f), str(p + d),
                  [str(p + f // 10) if p + f // 10 != p + d else str(p + d + 1), str(max(p - d, 0)) if p - d != p + d else "7", str(p)],
                  "Stężenie H⁺ zmalało %d razy, więc pH wzrosło o %d." % (f, d))

    def odczyn():
        p = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
        a = "kwasowy" if p < 7 else ("obojętny" if p == 7 else "zasadowy")
        return it("Roztwór ma pH = %d (25 °C). Jaki ma odczyn?" % p, a, sorted({"kwasowy", "obojętny", "zasadowy", "amfoteryczny"} - {a}),
                  "pH < 7 – odczyn kwasowy, pH = 7 – obojętny, pH > 7 – zasadowy.")

    def wskaznik():
        rows = [("fenoloftaleina w roztworze zasadowym", "malinowa"), ("fenoloftaleina w roztworze kwasowym", "bezbarwna"),
                ("oranż metylowy w roztworze kwasowym", "czerwona"), ("oranż metylowy w roztworze zasadowym", "żółta"),
                ("uniwersalny papierek wskaźnikowy w roztworze silnie kwasowym", "czerwona"), ("uniwersalny papierek wskaźnikowy w roztworze silnie zasadowym", "granatowa"),
                ("wywar z czerwonej kapusty w roztworze zasadowym", "zielona")]
        k, v = R.choice(rows)
        ws = sorted({b for a, b in rows if b != v} | {"niebieska", "fioletowa"} - {v})
        return it("Jaką barwę ma %s?" % k, v, R.sample(ws, 3), "%s – barwa %s." % (cap(k), v))
    return pick(R, kwas, zasada, rozc, odczyn, wskaznik)


OX = [("S", "H₂SO₄", 6), ("N", "HNO₃", 5), ("Mn", "KMnO₄", 7), ("C", "CO₂", 4), ("Fe", "Fe₂O₃", 3), ("Cr", "K₂Cr₂O₇", 6), ("N", "NH₃", -3),
      ("S", "H₂S", -2), ("Cl", "HCl", -1), ("Cl", "NaClO", 1), ("C", "CH₄", -4), ("Cu", "CuO", 2), ("O", "H₂O₂", -1), ("N", "NO₂", 4),
      ("P", "H₃PO₄", 5), ("S", "SO₂", 4), ("Mn", "MnO₂", 4), ("Fe", "FeCl₂", 2), ("N", "N₂", 0), ("O", "O₂", 0), ("S", "SO₃", 6), ("C", "CO", 2)]
ROM = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII"}


def sg(x):
    return "0" if x == 0 else ("+%d" % x if x > 0 else "−%d" % -x)


@reg("c_ox")
def c_ox(R, lv):
    def stopien():
        e, f, o = R.choice(OX)
        w = sorted({sg(x) for x in (-o, o + 1, o - 1, o + 2, o - 2) if x != o})
        return it("Jaki jest stopień utlenienia %s w %s?" % (e, f), sg(o), R.sample(w, 3),
                  "Suma stopni utlenienia w cząsteczce wynosi 0 (H: +I, O: −II, z wyjątkami); %s ma więc %s." % (e, sg(o)))

    def wartosciowosc():
        rows = [("Fe₂O₃", "Fe", 3), ("FeO", "Fe", 2), ("CuO", "Cu", 2), ("Cu₂O", "Cu", 1), ("SO₂", "S", 4), ("SO₃", "S", 6), ("CO₂", "C", 4),
                ("CO", "C", 2), ("N₂O₅", "N", 5), ("NO₂", "N", 4), ("P₂O₅", "P", 5), ("Al₂O₃", "Al", 3), ("MnO₂", "Mn", 4), ("Cl₂O₇", "Cl", 7), ("PbO₂", "Pb", 4)]
        f, e, v = R.choice(rows)
        w = sorted({ROM[x] for x in (v - 1, v + 1, v + 2, v - 2, v + 3, 2 * v if 2 * v <= 7 else 1) if 1 <= x <= 7 and x != v})
        return it("Jaka jest wartościowość %s w tlenku %s?" % (e, f), ROM[v], R.sample(w, 3), "Tlen jest dwuwartościowy; w %s %s jest %s-wartościowy." % (f, e, ROM[v]))
    return pick(R, stopien, wartosciowosc)


ALK = ["metan", "etan", "propan", "butan", "pentan", "heksan", "heptan", "oktan", "nonan", "dekan"]


@reg("c_organiczna")
def c_organiczna(R, lv):
    n = R.randint(1, 10)
    stem = ALK[n - 1][:-2]
    atomy = "%d %s węgla" % (n, plw(n, "atomie", "atomach", "atomach"))

    def alkan():
        f = "C%sH%d" % (n if n > 1 else "", 2 * n + 2)
        w = sorted({"C%sH%d" % (n if n > 1 else "", x) for x in (2 * n, 2 * n + 1, 2 * n - 2, 2 * n + 4) if x > 0})
        return it("Jaki jest wzór sumaryczny alkanu o nazwie %s?" % ALK[n - 1], fm(f), [fm(x) for x in R.sample(w, 3)], "Alkany: CₙH₂ₙ₊₂, więc %s." % fm(f))

    def nazwa():
        w = R.sample([x for x in ALK if x != ALK[n - 1]], 3)
        return it("Jak nazywa się alkan o %s w cząsteczce?" % atomy, ALK[n - 1], w, "%d C: %s." % (n, ALK[n - 1]))

    def alken():
        if n < 2:
            return None
        f = "C%dH%d" % (n, 2 * n)
        return it("Jaki jest wzór sumaryczny alkenu o nazwie %sen?" % stem, fm(f), [fm("C%dH%d" % (n, 2 * n + 2)), fm("C%dH%d" % (n, 2 * n - 2)), fm("C%dH%d" % (n, 2 * n + 4))],
                  "Alkeny: CₙH₂ₙ (jedno wiązanie podwójne), więc %s." % fm(f))

    def alkin():
        if n < 2:
            return None
        f = "C%dH%d" % (n, 2 * n - 2)
        return it("Jaki jest wzór sumaryczny alkinu o nazwie %syn?" % stem, fm(f), [fm("C%dH%d" % (n, 2 * n + 2)), fm("C%dH%d" % (n, 2 * n)), fm("C%dH%d" % (n, 2 * n - 4)) if n > 2 else fm("C%dH%d" % (n, 2 * n + 4))],
                  "Alkiny: CₙH₂ₙ₋₂ (jedno wiązanie potrójne), więc %s." % fm(f))

    def alkohol():
        if n > 4:
            return None
        names = ["metanol", "etanol", "propan-1-ol", "butan-1-ol"]
        f = "C%sH%dOH" % (n if n > 1 else "", 2 * n + 1)
        c = n if n > 1 else ""
        return it("Jaki wzór ma alkohol %s?" % names[n - 1], fm(f), [fm("C%sH%dOH" % (c, 2 * n + 2)), fm("C%sH%dOH" % (c, 2 * n - 1)), fm("C%sH%dO" % (c, 2 * n))],
                  "Alkohole jednowodorotlenowe: CₙH₂ₙ₊₁OH, więc %s." % fm(f))

    def masa():
        f = "C%sH%d" % (n if n > 1 else "", 2 * n + 2)
        M = 12 * n + (2 * n + 2)
        return nq("Jaka jest masa cząsteczkowa %su (%s)? (C = 12 u, H = 1 u)" % (ALK[n - 1], fm(f)), M, [12 * n + n, 12 * n, M + 2], "u",
                  "%d · 12 u + %d · 1 u = %d u." % (n, 2 * n + 2, M))
    return pick(R, alkan, nazwa, alken, alkin, alkohol, masa)


@reg("c_wydajnosc")
def c_wydajnosc(R, lv):
    th = R.choice([20, 40, 50, 64, 80, 120, 150, 200, 250])
    p = R.choice([0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95])
    act = th * p
    return nq("W reakcji teoretycznie może powstać %d g produktu. Otrzymano %s g. Jaka jest wydajność reakcji?" % (th, num(act)), p * 100,
              [th / act * 100, (1 - p) * 100, p], "%", "Wydajność = %s : %d · 100%% = %s%%." % (num(act), th, num(p * 100)))


grouper("g_chemia", {
    "sole": ["chlorek sodu", "azotan(V) potasu", "węglan wapnia", "siarczan(VI) miedzi(II)", "fosforan(V) wapnia"],
    "tlenki": ["tlenek magnezu", "tlenek węgla(IV)", "tlenek wapnia", "tlenek glinu", "tlenek siarki(IV)"],
    "wodorotlenki": ["wodorotlenek sodu", "wodorotlenek wapnia", "wodorotlenek potasu", "wodorotlenek magnezu"],
    "kwasy": ["kwas solny", "kwas siarkowy(VI)", "kwas azotowy(V)", "kwas węglowy", "kwas fosforowy(V)"]},
    {"gazy szlachetne": ["hel", "neon", "argon", "krypton"],
     "metale alkaliczne": ["lit", "sód", "potas", "rubid"],
     "fluorowce": ["fluor", "chlor", "brom", "jod"],
     "metale ziem alkalicznych": ["magnez", "wapń", "stront", "bar"]},
    {"metody rozdzielania mieszanin": ["sączenie", "destylacja", "ekstrakcja", "odparowanie", "chromatografia", "dekantacja"],
     "sposoby przyspieszenia reakcji": ["podwyższenie temperatury", "dodanie katalizatora", "zwiększenie stężenia", "rozdrobnienie substancji"]},
    {"związki organiczne": ["metan", "etanol", "glukoza", "kwas octowy", "sacharoza", "glicerol"],
     "związki nieorganiczne": ["chlorek sodu", "woda", "amoniak", "tlenek węgla(IV)", "kwas siarkowy(VI)"]},
    {"pierwiastki metaliczne": ["żelazo", "miedź", "cynk", "glin", "sód"],
     "pierwiastki niemetaliczne": ["tlen", "siarka", "węgiel", "chlor", "fosfor"]})

tfm("c_tf", ["Katalizator obniża energię aktywacji reakcji.", "W reakcji chemicznej łączna masa substratów jest równa masie produktów.",
             "Kwas w roztworze wodnym dysocjuje z wytworzeniem kationów wodoru.", "Reduktor oddaje elektrony.",
             "W stanie równowagi reakcja w prawo i w lewo zachodzi z jednakową szybkością.", "Sole zbudowane są z jonów.",
             "Izotopy mają tę samą liczbę protonów, ale różną liczbę neutronów.", "Roztwór o pH 3 jest bardziej kwasowy niż roztwór o pH 5.",
             "Polimery to duże cząsteczki zbudowane z wielu powtarzających się merów.", "Alkeny mają co najmniej jedno wiązanie podwójne C=C."],
    [("Katalizator zużywa się w czasie reakcji.", "katalizator po reakcji zostaje w niezmienionej ilości."),
     ("W stanie równowagi reakcja się zatrzymuje.", "to równowaga dynamiczna: obie reakcje wciąż zachodzą."),
     ("Utleniacz oddaje elektrony.", "utleniacz przyjmuje elektrony."),
     ("Roztwór o pH 9 ma odczyn kwasowy.", "pH 9 oznacza odczyn zasadowy; kwasowy jest poniżej 7."),
     ("Izotopy różnią się liczbą protonów.", "izotopy różnią się tylko liczbą neutronów."),
     ("Związki kowalencyjne w stanie stałym dobrze przewodzą prąd.", "nie mają swobodnych nośników ładunku."),
     ("Wyższa temperatura zawsze spowalnia reakcję.", "w wyższej temperaturze cząstki zderzają się częściej i z większą energią."),
     ("Rozcieńczanie kwasu wodą obniża pH.", "po rozcieńczeniu pH rośnie, zbliżając się do 7.")], "chemii")


# ================================================================== biologia
PAIRB = {"A": "T", "T": "A", "G": "C", "C": "G"}
PAIRR = {"A": "U", "T": "A", "G": "C", "C": "G"}


@reg("b_dna")
def b_dna(R, lv):
    s = "".join(R.choice("ACGT") for _ in range(R.choice([6, 8, 9, 10, 12])))

    def kompl():
        a = "".join(PAIRB[c] for c in s)
        w = {"".join(PAIRR[c] for c in s), s, a[::-1], "".join({"A": "G", "G": "A", "C": "T", "T": "C"}[c] for c in s)} - {a}
        if len(w) < 3:
            return None
        return it("Jaka sekwencja jest komplementarna do nici DNA %s?" % s, a, R.sample(sorted(w), 3), "A łączy się z T, a G z C: %s." % a)

    def mrna():
        a = "".join(PAIRR[c] for c in s)
        w = {"".join(PAIRB[c] for c in s), s.replace("T", "U"), a[::-1]} - {a}
        if len(w) < 3:
            return None
        return it("Jaki mRNA powstanie w wyniku transkrypcji nici matrycowej DNA %s?" % s, a, sorted(w), "W transkrypcji A łączy się z U, T z A, G z C i C z G: %s." % a)

    def aminokwasy():
        n = R.choice([9, 12, 15, 18, 21, 30, 60, 90, 120, 150, 300])
        k = n // 3 - 1
        return nq("Fragment mRNA od kodonu start do kodonu stop (włącznie) ma %d nukleotydów. Ile aminokwasów będzie miało białko?" % n, k, [n, n // 3, n // 3 + 1], "",
                  "%d nukleotydów = %d kodonów; kodon stop nie koduje aminokwasu: %d aminokwasów." % (n, n // 3, k))

    def chargaff():
        p = R.choice([12, 15, 18, 20, 22, 26, 28, 30, 32, 35])
        g = (100 - 2 * p) / 2
        return nq("W cząsteczce DNA %d%% nukleotydów zawiera adeninę. Jaki procent zawiera guaninę?" % p, g, [p, 100 - p, 100 - 2 * p], "%",
                  "A = T = %d%%, razem %d%%. G + C = %d%%, więc G = %s%%." % (p, 2 * p, 100 - 2 * p, num(g)))
    return pick(R, kompl, mrna, aminokwasy, chargaff)


@reg("b_krzyzowka")
def b_krzyzowka(R, lv):
    cecha = R.choice([("żółte nasiona", "zielone nasiona", "A", "a"), ("gładkie nasiona", "pomarszczone nasiona", "B", "b"),
                      ("czarna sierść", "biała sierść", "C", "c"), ("wysoka łodyga", "niska łodyga", "D", "d"), ("czerwone kwiaty", "białe kwiaty", "R", "r")])
    dom, rec, A, a = cecha

    def hetero():
        return it("Allel warunkujący cechę „%s” dominuje nad allelem warunkującym cechę „%s”. Skrzyżowano dwie heterozygoty (%s%s × %s%s). Jakiego stosunku fenotypów można oczekiwać?" % (
            dom, rec, A, a, A, a), "3 %s : 1 %s" % (dom, rec), ["1 %s : 1 %s" % (dom, rec), "1 %s : 3 %s" % (dom, rec), "tylko %s" % dom],
            "%s%s × %s%s daje %s%s : %s%s : %s%s = 1 : 2 : 1; fenotypy 3 : 1." % (A, a, A, a, A, A, A, a, a, a))

    def testowa():
        return it("Heterozygotę (%s%s) skrzyżowano z homozygotą recesywną (%s%s), która ma cechę „%s”. Jaka część potomstwa będzie miała tę cechę?" % (A, a, a, a, rec),
                  "1/2", ["1/4", "3/4", "0"], "%s%s × %s%s daje 1/2 %s%s i 1/2 %s%s." % (A, a, a, a, A, a, a, a))

    def prawd():
        k = R.choice(["%s%s" % (a, a), "%s%s" % (A, a), "%s%s" % (A, A)])
        p = {"%s%s" % (a, a): "1/4", "%s%s" % (A, a): "1/2", "%s%s" % (A, A): "1/4"}[k]
        return it("Jakie jest prawdopodobieństwo uzyskania genotypu %s w krzyżówce %s%s × %s%s?" % (k, A, a, A, a), p, sorted({"1/4", "1/2", "3/4", "1/8", "1"} - {p})[:3],
                  "Szachownica Punnetta: %s%s – 1/4, %s%s – 1/2, %s%s – 1/4." % (A, A, A, a, a, a))

    def dwie():
        q = R.choice([("obie cechy dominujące", "9/16"), ("obie cechy recesywne", "1/16"), ("dokładnie jedną cechę recesywną", "6/16")])
        w = sorted({"9/16", "3/16", "1/16", "6/16", "1/4", "3/4"} - {q[1]})
        return it("W krzyżówce dwugenowej AaBb × AaBb (geny niesprzężone) jaka część potomstwa będzie miała %s?" % q[0], q[1],
                  R.sample(w, 3), "Stosunek fenotypów 9 : 3 : 3 : 1 na 16, więc %s." % q[1])

    def plec():
        return it("Kobieta jest nosicielką daltonizmu (XᴰXᵈ), a mężczyzna rozróżnia barwy prawidłowo (XᴰY). Jakie jest prawdopodobieństwo, że ich syn będzie daltonistą?", "1/2",
                  ["1/4", "0", "1"], "Syn otrzymuje chromosom X od matki: Xᴰ albo Xᵈ, każdy z prawdopodobieństwem 1/2.")

    def krew():
        rows = [("IᴬIᴬ × ii", "tylko grupa A"), ("IᴮIᴮ × ii", "tylko grupa B"), ("IᴬIᴮ × ii", "grupy A i B"), ("ii × ii", "tylko grupa 0"),
                ("IᴬIᴬ × IᴮIᴮ", "tylko grupa AB"), ("Iᴬi × Iᴮi", "grupy A, B, AB i 0")]
        k, v = R.choice(rows)
        return it("Jakie grupy krwi (układ AB0) mogą mieć dzieci rodziców o genotypach %s?" % k, v, R.sample([b for x, b in rows if b != v], 3),
                  "%s: %s." % (k, v))
    return pick(R, hetero, testowa, prawd, dwie, plec, krew)


@reg("b_ekologia")
def b_ekologia(R, lv):
    def hw():
        q2 = R.choice([1, 4, 9, 16, 25, 36, 49, 64])
        q = math.sqrt(q2 / 100)
        p = 1 - q
        return nq("W populacji %d%% osobników ma fenotyp recesywny (aa). Jaki procent stanowią heterozygoty? (prawo Hardy’ego–Weinberga)" % q2, 2 * p * q * 100,
                  [q * 100, p * 100, 100 - q2], "%", "q² = %s, q = %s, p = %s; 2pq = %s%%." % (num(q2 / 100), num(q), num(p), num(2 * p * q * 100)))

    def piramida():
        e, k = R.choice([10000, 20000, 50000, 80000, 100000]), R.choice([1, 2, 3])
        names = ["konsumentów I rzędu", "konsumentów II rzędu", "konsumentów III rzędu"]
        return nq("Producenci zgromadzili %s kJ energii. Na kolejny poziom troficzny przechodzi około 10%%. Ile energii dociera do %s?" % (num(e), names[k - 1]), e / 10 ** k,
                  [e / 10 ** (k + 1), e * 0.9 ** k, e / (10 * k)], "kJ", "Na każdym poziomie 10%%: %s · 0,1^%d = %s kJ." % (num(e), k, num(e / 10 ** k)))

    def bakterie():
        n0, k = R.choice([50, 100, 200, 500, 1000]), R.choice([2, 3, 4, 5, 6])
        t = R.choice([20, 30])
        return nq("Populacja %d bakterii podwaja się co %d minut. Ile bakterii będzie po %d minutach?" % (n0, t, t * k), n0 * 2 ** k,
                  [n0 * 2 * k, n0 * k, n0 * 2 ** (k - 1)], "", "%d podwojeń: %d · 2^%d = %s." % (k, n0, k, num(n0 * 2 ** k)))

    def zageszczenie():
        n, a = R.choice([24, 36, 48, 60, 75, 90, 120, 150, 240]), R.choice([2, 3, 4, 5, 6, 12])
        return nq("Na powierzchni %d ha naliczono %d osobników. Jakie jest zagęszczenie populacji?" % (a, n), n / a, [n * a, a / n, n - a], "osobników/ha",
                  "Zagęszczenie = liczebność : powierzchnia = %d : %d = %s osobników/ha." % (n, a, num(n / a)))

    def lincoln():
        m1, c2, m2 = R.choice([20, 30, 40, 50, 60]), R.choice([30, 40, 50, 60, 80]), R.choice([5, 8, 10, 12, 15, 20])
        if m2 >= c2 or m2 > m1:
            return None
        n = m1 * c2 / m2
        return nq("Złowiono i oznakowano %d osobników. Przy drugim odłowie złapano %d osobników, w tym %d oznakowanych. Jaka jest szacowana liczebność populacji?" % (m1, c2, m2), n,
                  [m1 + c2, m1 * m2 / c2, c2 * m2 / m1], "", "N = M · C : R = %d · %d : %d = %s." % (m1, c2, m2, num(n)))
    return pick(R, hw, piramida, bakterie, zageszczenie, lincoln)


@reg("b_czlowiek")
def b_czlowiek(R, lv):
    def bmi():
        m, h = R.choice([45, 50, 55, 60, 65, 70, 75, 80, 90, 100]), R.choice([1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9])
        v = m / (h * h)
        return nq("Osoba waży %d kg i ma %s m wzrostu. Jaki jest jej wskaźnik BMI?" % (m, num(h)), v, [m / h, m * h * h, m / (2 * h)], "kg/m²",
                  "BMI = masa : wzrost² = %d : %s² = %s kg/m²." % (m, num(h), num(v)))

    def tetno():
        b, s = R.choice([15, 18, 20, 22, 25, 30, 35]), R.choice([10, 15, 20, 30])
        return nq("W ciągu %d s naliczono %d uderzeń serca. Jakie jest tętno (liczba uderzeń na minutę)?" % (s, b), b * 60 / s, [b * s, b, b * 60 * s / 100], "",
                  "%d uderzeń · 60 : %d = %s uderzeń na minutę." % (b, s, num(b * 60 / s)))

    def objetosc():
        sv, hr = R.choice([60, 65, 70, 75, 80]), R.choice([60, 65, 70, 72, 75, 80, 90])
        return nq("Objętość wyrzutowa serca wynosi %d ml, a tętno %d uderzeń na minutę. Ile litrów krwi serce pompuje w ciągu minuty?" % (sv, hr), sv * hr / 1000,
                  [sv * hr, sv / hr, (sv + hr) / 10], "l", "Pojemność minutowa = %d ml · %d = %s ml = %s l." % (sv, hr, num(sv * hr), num(sv * hr / 1000)))

    def energia():
        rows = [("białka", 4), ("węglowodany", 4), ("tłuszcze", 9)]
        k, v = R.choice(rows)
        g = R.choice([10, 15, 20, 25, 30, 40, 50, 60])
        return nq("Ile kilokalorii dostarcza %d g, jeśli są to %s? (1 g białek lub węglowodanów – 4 kcal, 1 g tłuszczów – 9 kcal)" % (g, k), g * v,
                  [g * (13 - v), g, g * v * 10], "kcal", "%d g · %d kcal = %d kcal." % (g, v, g * v))

    def wentylacja():
        vt, f = R.choice([0.4, 0.5, 0.6]), R.choice([12, 14, 15, 16, 18, 20])
        return nq("Objętość oddechowa wynosi %s l, a częstość oddechów %d na minutę. Jaka jest wentylacja minutowa płuc?" % (num(vt), f), vt * f,
                  [vt / f, f, vt * f * 60], "l/min", "%s l · %d = %s l/min." % (num(vt), f, num(vt * f)))
    return pick(R, bmi, tetno, objetosc, energia, wentylacja)


@reg("b_mikroskop")
def b_mikroskop(R, lv):
    o, b = R.choice([5, 10, 15]), R.choice([4, 10, 40, 100])
    s = R.choice([2, 3, 4, 6, 8, 12, 15, 20])
    v = o * b
    if R.random() < 0.4:
        return nq("Okular ma powiększenie %d×, a obiektyw %d×. Jakie jest całkowite powiększenie mikroskopu?" % (o, b), v, [o + b, b / o, v * 10], "×",
                  "Powiększenie = okular · obiektyw = %d · %d = %d×." % (o, b, v))
    return nq("Przy okularze %d× i obiektywie %d× obraz komórki ma %d mm. Jaka jest jej rzeczywista wielkość?" % (o, b, s), s * 1000 / v,
              [s * v / 1000, s * 1000 / (o + b), s / v], "µm", "Powiększenie %d · %d = %d×. %d mm = %d µm; %d : %d = %s µm." % (o, b, v, s, s * 1000, s * 1000, v, num(s * 1000 / v)))


grouper("g_komorka", {
    "struktury tylko w komórce roślinnej": ["ściana komórkowa z celulozy", "chloroplast", "duża wakuola"],
    "struktury w komórce roślinnej i zwierzęcej": ["jądro komórkowe", "mitochondrium", "rybosom", "błona komórkowa", "siateczka śródplazmatyczna", "aparat Golgiego"]},
    {"procesy w mitochondrium": ["cykl Krebsa", "łańcuch oddechowy", "reakcja pomostowa"],
     "procesy w chloroplaście": ["faza zależna od światła", "cykl Calvina", "fotoliza wody"],
     "procesy w cytozolu": ["glikoliza", "fermentacja mleczanowa", "fermentacja alkoholowa"]},
    {"cukry proste": ["glukoza", "fruktoza", "galaktoza", "ryboza", "deoksyryboza"],
     "dwucukry": ["sacharoza", "laktoza", "maltoza"],
     "wielocukry": ["skrobia", "glikogen", "celuloza", "chityna"]},
    {"zasady azotowe DNA": ["adenina", "guanina", "cytozyna", "tymina"],
     "składniki tylko RNA": ["uracyl", "ryboza"]},
    {"makroelementy": ["węgiel", "azot", "fosfor", "potas", "wapń", "magnez", "siarka"],
     "mikroelementy": ["żelazo", "jod", "cynk", "miedź", "fluor", "mangan"]})

grouper("g_czlowiek", {
    "hormony trzustki": ["insulina", "glukagon"],
    "hormony tarczycy": ["tyroksyna", "kalcytonina", "trijodotyronina"],
    "hormony nadnerczy": ["adrenalina", "kortyzol", "aldosteron"],
    "hormony przysadki": ["hormon wzrostu", "prolaktyna", "TSH", "FSH", "LH"],
    "hormony płciowe": ["estrogeny", "progesteron", "testosteron"]},
    {"części ośrodkowego układu nerwowego": ["kresomózgowie", "móżdżek", "rdzeń przedłużony", "rdzeń kręgowy", "międzymózgowie"],
     "części obwodowego układu nerwowego": ["nerwy czaszkowe", "nerwy rdzeniowe", "zwoje nerwowe", "zakończenia nerwowe"]},
    {"odporność nieswoista": ["skóra", "kwas solny w żołądku", "śluz w drogach oddechowych", "fagocyty", "stan zapalny", "lizozym"],
     "odporność swoista": ["limfocyty B", "limfocyty T", "przeciwciała", "komórki pamięci"]},
    {"narządy układu pokarmowego": ["żołądek", "wątroba", "jelito cienkie", "jelito grube", "przełyk", "trzustka"],
     "narządy układu oddechowego": ["płuca", "tchawica", "oskrzela", "pęcherzyki płucne", "krtań"],
     "elementy układu krwionośnego": ["serce", "aorta", "naczynia włosowate", "żyła główna", "tętnica płucna"]},
    {"witaminy rozpuszczalne w tłuszczach": ["witamina A", "witamina D", "witamina E", "witamina K"],
     "witaminy rozpuszczalne w wodzie": ["witamina C", "witamina B₁", "witamina B₁₂", "kwas foliowy"]})

grouper("g_ekologia", {
    "producenci": ["trawa", "glony", "dąb", "fitoplankton", "mech"],
    "konsumenci": ["zając", "lis", "gąsienica", "zooplankton", "sowa"],
    "destruenci": ["grzyby saprotroficzne", "bakterie glebowe", "dżdżownica"]},
    {"czynniki abiotyczne": ["temperatura", "światło", "pH gleby", "opady", "zasolenie"],
     "czynniki biotyczne": ["drapieżnictwo", "konkurencja", "pasożytnictwo", "dostępność pokarmu roślinnego", "patogeny"]},
    {"zależności nieantagonistyczne": ["mutualizm", "komensalizm", "protokooperacja"],
     "zależności antagonistyczne": ["drapieżnictwo", "pasożytnictwo", "konkurencja", "roślinożerność"]},
    {"formy ochrony przyrody w Polsce": ["park narodowy", "rezerwat przyrody", "park krajobrazowy", "pomnik przyrody", "użytek ekologiczny", "obszar Natura 2000"],
     "dowody ewolucji": ["skamieniałości", "narządy szczątkowe", "narządy homologiczne", "podobieństwo DNA", "atawizmy"]})

tfm("b_tf", ["Enzymy obniżają energię aktywacji reakcji.", "W fotosyntezie energia świetlna zamieniana jest na energię chemiczną.",
             "W wyniku mejozy powstają cztery komórki haploidalne.", "Allel to jedna z wersji genu.", "Przeciwciała wytwarzają limfocyty B (komórki plazmatyczne).",
             "Insulina obniża stężenie glukozy we krwi.", "Odruch bezwarunkowy przebiega bez udziału kory mózgowej.",
             "W łańcuchu pokarmowym na każdym poziomie część energii jest tracona jako ciepło.", "W wyniku mitozy powstają dwie komórki o takiej samej informacji genetycznej.",
             "Homozygota ma dwa jednakowe allele danego genu."],
    [("Enzymy zużywają się w czasie reakcji.", "enzym wychodzi z reakcji niezmieniony i może działać ponownie."),
     ("W wyniku mejozy powstają dwie komórki diploidalne.", "mejoza daje cztery komórki haploidalne."),
     ("Glukagon obniża stężenie glukozy we krwi.", "glukagon podwyższa stężenie glukozy; obniża je insulina."),
     ("Antybiotyki skutecznie zwalczają wirusy.", "antybiotyki działają na bakterie, nie na wirusy."),
     ("Allel recesywny zawsze ujawnia się w fenotypie.", "ujawnia się tylko u homozygoty recesywnej (aa)."),
     ("Rośliny przeprowadzają fotosyntezę, ale nie oddychają.", "rośliny oddychają przez całą dobę."),
     ("W piramidzie ekologicznej energia rośnie na wyższych poziomach.", "na każdym poziomie traci się około 90% energii."),
     ("Mitochondria występują tylko w komórkach zwierzęcych.", "mitochondria mają także komórki roślin i grzybów.")], "biologii")


# ================================================================== geografia
def stopnie(x):
    """kąt w stopniach (float) → 37°26′"""
    d = int(math.floor(x + 1e-9))
    m = int(round((x - d) * 60))
    if m == 60:
        d, m = d + 1, 0
    return "%d°%02d′" % (d, m) if m else "%d°" % d


MIASTA = [("Gdańsk", 54 + 21 / 60, 18 + 39 / 60), ("Szczecin", 53 + 26 / 60, 14 + 33 / 60), ("Białystok", 53 + 8 / 60, 23 + 9 / 60),
          ("Poznań", 52 + 25 / 60, 16 + 56 / 60), ("Warszawa", 52 + 14 / 60, 21 + 1 / 60), ("Łódź", 51 + 46 / 60, 19 + 28 / 60),
          ("Wrocław", 51 + 7 / 60, 17 + 2 / 60), ("Lublin", 51 + 15 / 60, 22 + 34 / 60), ("Kraków", 50 + 4 / 60, 19 + 57 / 60),
          ("Rzeszów", 50 + 3 / 60, 22 + 0 / 60), ("Zakopane", 49 + 18 / 60, 19 + 57 / 60), ("Olsztyn", 53 + 47 / 60, 20 + 29 / 60)]
DATY = [("21 marca", 0), ("23 września", 0), ("22 czerwca", 1), ("22 grudnia", -1)]
EPS = 23 + 26 / 60


@reg("g_skala")
def g_skala(R, lv):
    sk = R.choice([10000, 20000, 25000, 50000, 100000, 200000, 250000, 500000, 1000000, 2000000, 5000000])
    km = sk / 100000

    def mian():
        a = "1 cm – %s km" % num(km) if km >= 1 else "1 cm – %s m" % num(sk / 100)
        w = ["1 cm – %s km" % num(km * 10), "1 cm – %s km" % num(km / 10) if km / 10 >= 0.01 else "1 cm – %s m" % num(sk / 10), "1 cm – %s m" % num(sk / 1000)]
        w = [x for x in w if x != a]
        if len(set(w)) < 3:
            w.append("1 cm – %s km" % num(km * 100))
        return it("Zamień skalę liczbową 1 : %s na skalę mianowaną." % num(sk), a, sorted(set(w))[:3],
                  "1 : %s oznacza, że 1 cm na mapie to %s cm w terenie, czyli %s." % (num(sk), num(sk), a.split("– ")[1]))

    def teren():
        d = R.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7.5, 8, 12])
        return nq("Na mapie w skali 1 : %s odległość między dwoma miastami wynosi %s cm. Jaka jest odległość w terenie?" % (num(sk), num(d)), d * km,
                  [d * km * 10, d * km / 10, d / km], "km", "%s cm · %s km = %s km." % (num(d), num(km), num(d * km)))

    def mapa():
        d = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50]) * km
        return nq("Odległość w terenie wynosi %s km. Ile centymetrów to na mapie w skali 1 : %s?" % (num(d), num(sk)), d / km,
                  [d * km, d / km * 10, d / km / 10], "cm", "%s km : %s km/cm = %s cm." % (num(d), num(km), num(d / km)))

    def wieksza():
        xs = R.sample([10000, 25000, 50000, 100000, 200000, 500000, 1000000, 5000000], 4)
        a = "1 : %s" % num(min(xs))
        return it("Która skala jest największa (pozwala pokazać najwięcej szczegółów)?", a, ["1 : %s" % num(x) for x in xs if x != min(xs)],
                  "Im mniejszy mianownik, tym większa skala: %s." % a)
    return pick(R, mian, teren, mapa, wieksza)


@reg("g_czas")
def g_czas(R, lv):
    def sloneczny():
        a, b = R.sample(range(-170, 181, 5), 2)
        d = (b - a) * 4
        h0 = R.choice([6, 8, 9, 10, 12, 14, 15, 18])
        t = h0 * 60 + d
        if not 0 <= t < 24 * 60:
            return None
        lon = lambda x: "%d°%s" % (abs(x), "E" if x > 0 else "W") if x else "0°"
        ans = "%d:%02d" % (t // 60, t % 60)
        w = sorted({"%d:%02d" % (((h0 * 60 - d) % 1440) // 60, ((h0 * 60 - d) % 1440) % 60), "%d:%02d" % (((h0 * 60 + d // 4) % 1440) // 60, ((h0 * 60 + d // 4) % 1440) % 60),
                    "%d:%02d" % (((h0 * 60 + d * 15 // 60) % 1440) // 60, ((h0 * 60 + d * 15 // 60) % 1440) % 60), "%d:%02d" % (((t + 60) % 1440) // 60, ((t + 60) % 1440) % 60)} - {ans})
        if len(w) < 3:
            return None
        return it("Na południku %s jest godzina %d:00 czasu słonecznego. Która godzina czasu słonecznego jest wtedy na południku %s?" % (lon(a), h0, lon(b)), ans, R.sample(w, 3),
                  "Różnica długości %d° · 4 min = %d min; na wschodzie jest później. %d:00 %s %d min = %s." % (abs(b - a), abs(d), h0, "+" if d > 0 else "−", abs(d), ans))

    def roznica():
        x = R.choice([1, 2, 3, 5, 7, 10, 12, 15, 20, 25, 30, 45, 60, 75, 90])
        return nq("Dwa miejsca leżą na tym samym równoleżniku i różnią się długością geograficzną o %d°. Jaka jest różnica czasu słonecznego?" % x, x * 4,
                  [x * 15, x, x * 60], "min", "Ziemia obraca się o 1° w 4 minuty: %d° · 4 min = %d min." % (x, x * 4))

    def miasta():
        (a, _, la), (b, _, lb) = R.sample(MIASTA, 2)
        d = round(abs(la - lb) * 4)
        if d < 3:
            return None
        e = a if la > lb else b
        return it("O ile minut czas słoneczny w miejscowości %s różni się od czasu w miejscowości %s?" % (a, b), "o %d min; później jest w miejscowości %s" % (d, e),
                  ["o %d min; później jest w miejscowości %s" % (d, b if e == a else a), "o %d min; później jest w miejscowości %s" % (d * 4, e),
                   "o %d min; później jest w miejscowości %s" % (max(d // 4, 1) if d // 4 != d else d + 4, e)],
                  "Różnica długości około %s · 4 min ≈ %d min; później jest na wschodzie (%s)." % (stopnie(abs(la - lb)), d, e))

    def strefa():
        h, k = R.choice([8, 9, 10, 12, 14, 16, 18, 20]), R.choice([-5, -4, -3, 2, 3, 4, 5, 8, 9])
        t = (h - 1 + k) % 24
        ans = "%d:00" % t
        w = sorted({"%d:00" % ((h - k) % 24), "%d:00" % ((h + k) % 24), "%d:00" % ((h - 1 - k) % 24), "%d:00" % ((t + 1) % 24)} - {ans})
        return it("W Warszawie (czas zimowy, UTC+1) jest godzina %d:00. Która godzina jest wtedy w strefie UTC%s%d?" % (h, "+" if k > 0 else "−", abs(k)), ans, R.sample(w, 3),
                  "Najpierw czas UTC: %d:00 − 1 h = %d:00; potem %s%d h = %s." % (h, (h - 1) % 24, "+" if k > 0 else "−", abs(k), ans))
    return pick(R, sloneczny, roznica, miasta, strefa)


@reg("g_slonce")
def g_slonce(R, lv):
    if R.random() < 0.6:
        m, phi, _ = R.choice(MIASTA)
        nm = "w miejscowości %s (%s N)" % (m, stopnie(phi))
    else:
        phi = R.choice([10, 15, 20, 30, 35, 40, 45, 50, 60, 66])
        nm = "na równoleżniku %d°N" % phi
    d, k = R.choice(DATY)
    h = 90 - phi + k * EPS
    a = stopnie(h)
    w = sorted({stopnie(90 - phi + x * EPS) for x in (-1, 0, 1) if x != k} | {stopnie(phi + k * EPS) if 0 < phi + k * EPS < 90 else stopnie(90 - phi + 2 * EPS)} - {a})
    if len(w) < 3:
        w.append(stopnie(h + 10))
    return it("Jaka jest wysokość Słońca w górowaniu %s w dniu %s?" % (nm, d), a, R.sample(w, 3),
              "h = 90° − φ %s: 90° − %s %s = %s." % ({0: "", 1: "+ 23°26′", -1: "− 23°26′"}[k], stopnie(phi), {0: "", 1: "+ 23°26′", -1: "− 23°26′"}[k], a))


@reg("g_klimat")
def g_klimat(R, lv):
    def gradient():
        t0, dh = R.choice([10, 12, 15, 18, 20, 22, 25]), R.choice([500, 800, 1000, 1200, 1500, 2000, 2500])
        t = t0 - 0.6 * dh / 100
        return nq("U podnóża góry temperatura powietrza wynosi %d °C. Jaka jest temperatura %d m wyżej? (spadek 0,6 °C na 100 m)" % (t0, dh), t,
                  [t0 - dh / 100, t0 - 0.6 * dh / 10, t0 + 0.6 * dh / 100], "°C", "%d − 0,6 · %d = %s °C." % (t0, dh // 100, num(t)))

    def amplituda():
        mx, mn = R.choice([16, 18, 19, 20, 22, 24, 27, 30]), R.choice([-15, -10, -8, -5, -3, -1, 2, 5])
        a = mx - mn
        return nq("Średnia temperatura najcieplejszego miesiąca wynosi %d °C, a najzimniejszego %s °C. Jaka jest roczna amplituda temperatury?" % (mx, num(mn)), a,
                  [mx + mn if mx + mn > 0 else mx + 1, (mx + mn) / 2 if mx + mn > 0 else mx - 2, a + 10], "°C", "A = t_max − t_min = %d − (%s) = %d °C." % (mx, num(mn), a))

    def srednia():
        ts = [R.choice(range(-6, 25)) for _ in range(4)]
        if sum(ts) % 4:
            return None
        a = sum(ts) / 4
        if a <= 0:
            return None
        return nq("Średnie temperatury czterech pór dnia wynosiły: %s °C. Jaka jest średnia dobowa temperatura?" % "; ".join(num(x) for x in ts), a,
                  [max(ts) - min(ts), sum(ts) / 3, (max(ts) + min(ts)) / 2 + 1], "°C", "(%s) : 4 = %s °C." % (" + ".join(num(x) for x in ts), num(a)))
    return pick(R, gradient, amplituda, srednia)


@reg("g_ludnosc")
def g_ludnosc(R, lv):
    def przyrost():
        L = R.choice([20000, 40000, 50000, 80000, 100000, 120000, 250000])
        u, z = R.choice(range(8, 16)), R.choice(range(7, 15))
        if u == z:
            return None
        pn = u - z
        ws = sorted({num(x) + "‰" for x in (u + z, u, z * 10, -pn, pn * 10) if x != pn})
        return it("W gminie liczącej %s mieszkańców urodziło się w ciągu roku %s dzieci, a zmarło %s osób. Jaki jest współczynnik przyrostu naturalnego?" % (
            num(L), num(L * u // 1000), num(L * z // 1000)), num(pn) + "‰", R.sample(ws, 3),
            "(%s − %s) : %s · 1000‰ = %s‰." % (num(L * u // 1000), num(L * z // 1000), num(L), num(pn)))

    def saldo():
        nap, odp = R.choice(range(200, 2000, 50)), R.choice(range(100, 1800, 50))
        if nap == odp:
            return None
        s = nap - odp
        ans = num(s)
        return it("Do miasta napłynęło %s osób, a wyjechało %s. Jakie jest saldo migracji?" % (num(nap), num(odp)), ans,
                  sorted({num(nap + odp), num(-s), num(abs(s) * 2), num(s + 100)} - {ans})[:3], "Saldo migracji = napływ − odpływ = %s − %s = %s." % (num(nap), num(odp), ans))

    def rzeczywisty():
        pn, sm = R.choice([-400, -250, -120, 150, 300, 450, 600]), R.choice([-500, -300, -150, 100, 250, 400, 700])
        a = pn + sm
        if a == 0 or abs(pn) == abs(sm):
            return None
        return it("Przyrost naturalny w powiecie wyniósł %s osób, a saldo migracji %s osób. Jaki był przyrost rzeczywisty?" % (num(pn), num(sm)), num(a),
                  sorted({num(pn - sm), num(sm - pn), num(abs(pn) + abs(sm)), num(-a)} - {num(a)})[:3], "Przyrost rzeczywisty = przyrost naturalny + saldo migracji = %s." % num(a))

    def gestosc():
        L, P = R.choice([12000, 25000, 38000, 60000, 90000, 150000, 400000]), R.choice([50, 80, 120, 150, 200, 250, 400, 600])
        return nq("Gmina ma %s mieszkańców i powierzchnię %d km². Jaka jest gęstość zaludnienia?" % (num(L), P), L / P, [P / L * 1000, L / P / 10, L * P / 1000], "os./km²",
                  "%s : %d = %s os./km²." % (num(L), P, num(L / P)))

    def wiek():
        a, b = R.choice([14, 15, 16, 18, 20, 22]), R.choice([12, 15, 18, 20, 22, 25, 28])
        c = 100 - a - b
        return nq("W kraju %d%% ludności to osoby w wieku przedprodukcyjnym, a %d%% w wieku poprodukcyjnym. Jaki procent stanowi ludność w wieku produkcyjnym?" % (a, b), c,
                  [a + b, 100 - a, 100 - b], "%", "100%% − %d%% − %d%% = %d%%." % (a, b, c))
    return pick(R, przyrost, saldo, rzeczywisty, gestosc, wiek)


grouper("g_skaly", {
    "skały magmowe": ["granit", "bazalt", "sjenit", "gabro", "andezyt", "porfir"],
    "skały osadowe": ["piaskowiec", "wapień", "zlepieniec", "less", "sól kamienna", "węgiel kamienny", "glina zwałowa"],
    "skały metamorficzne": ["gnejs", "marmur", "łupek łyszczykowy", "kwarcyt"]},
    {"formy rzeźby lodowcowej": ["morena czołowa", "oz", "kem", "sandr", "jezioro rynnowe", "kocioł lodowcowy", "głaz narzutowy"],
     "formy rzeźby krasowej": ["jaskinia", "stalaktyt", "stalagmit", "lej krasowy", "ponor", "uwał"],
     "formy rzeźby eolicznej": ["wydma paraboliczna", "barchan", "grzyb skalny", "deflacyjne zagłębienie"],
     "formy rzeźby rzecznej": ["meander", "starorzecze", "delta", "terasa rzeczna", "przełom"]},
    {"procesy endogeniczne": ["ruchy górotwórcze", "wulkanizm", "trzęsienia ziemi", "plutonizm", "ruchy epejrogeniczne"],
     "procesy egzogeniczne": ["wietrzenie", "erozja", "akumulacja", "denudacja", "ruchy masowe"]},
    {"wiatry stałe": ["pasaty", "wiatry zachodnie", "wiatry wschodnie okołobiegunowe"],
     "wiatry okresowe": ["monsun", "bryza", "wiatr górski i dolinny"],
     "wiatry lokalne": ["halny", "fen", "bora", "sirocco", "mistral"]})

grouper("g_polska", {
    "pasma Karpat w Polsce": ["Tatry", "Beskid Śląski", "Beskid Żywiecki", "Gorce", "Pieniny", "Bieszczady"],
    "pasma Sudetów": ["Karkonosze", "Góry Izerskie", "Góry Stołowe", "Góry Sowie", "Masyw Śnieżnika", "Góry Bystrzyckie"],
    "pojezierza": ["Pojezierze Mazurskie", "Pojezierze Pomorskie", "Pojezierze Wielkopolskie", "Pojezierze Kaszubskie", "Pojezierze Lubuskie"]},
    {"rzeki dorzecza Wisły": ["Bug", "Narew", "San", "Pilica", "Dunajec", "Wieprz"],
     "rzeki dorzecza Odry": ["Warta", "Noteć", "Nysa Łużycka", "Bóbr", "Nysa Kłodzka", "Kwisa"]},
    {"parki narodowe w górach": ["Tatrzański PN", "Karkonoski PN", "Babiogórski PN", "Bieszczadzki PN", "Pieniński PN", "Gorczański PN"],
     "parki narodowe na nizinach i nad morzem": ["Słowiński PN", "Woliński PN", "Biebrzański PN", "Kampinoski PN", "Białowieski PN", "Narwiański PN"]},
    {"surowce energetyczne wydobywane w Polsce": ["węgiel kamienny", "węgiel brunatny", "gaz ziemny", "ropa naftowa"],
     "surowce chemiczne i metaliczne": ["sól kamienna", "siarka", "rudy miedzi", "rudy cynku i ołowiu"]})

pairm("g_surowce", [("Bełchatów", "węgiel brunatny"), ("Turoszów", "węgiel brunatny"), ("Górnośląskie Zagłębie Węglowe", "węgiel kamienny"),
                    ("Lubelskie Zagłębie Węglowe", "węgiel kamienny"), ("Legnicko-Głogowski Okręg Miedziowy", "rudy miedzi"), ("Kłodawa", "sól kamienna"),
                    ("Wieliczka", "sól kamienna"), ("Olkusz", "rudy cynku i ołowiu"), ("Tarnobrzeg", "siarka"), ("Karlino", "ropa naftowa")],
      "Jaki surowiec mineralny wydobywa się lub wydobywano w miejscu: {k}?", "Gdzie wydobywa się lub wydobywano {v}?", "{k} – {v}.")

pairm("g_strefy", [("las równikowy wilgotny", "klimat równikowy wilgotny"), ("sawanna", "klimat podrównikowy"), ("pustynia gorąca", "klimat zwrotnikowy suchy"),
                   ("roślinność śródziemnomorska", "klimat podzwrotnikowy suchy (śródziemnomorski)"), ("las liściasty", "klimat umiarkowany ciepły"),
                   ("tajga", "klimat umiarkowany chłodny"), ("tundra", "klimat subpolarny"), ("pustynia lodowa", "klimat polarny")],
      "W jakiej strefie klimatycznej występuje formacja roślinna: {k}?", "Jaka formacja roślinna jest typowa dla strefy, w której panuje {v}?", "{k} – {v}.")

tfm("g_tf", ["W dniu przesilenia letniego na półkuli północnej dzień jest najdłuższy.", "Ruch obrotowy Ziemi powoduje następstwo dnia i nocy.",
             "Na równiku w dniach równonocy Słońce w południe góruje w zenicie.", "Temperatura powietrza zwykle spada wraz z wysokością.",
             "Skala 1 : 10 000 jest większa niż skala 1 : 100 000.", "Najwyższym szczytem Polski są Rysy.", "Najdłuższą rzeką Polski jest Wisła.",
             "Granit jest skałą magmową głębinową.", "Przyrost naturalny to różnica między liczbą urodzeń a liczbą zgonów.", "Polska leży w strefie klimatu umiarkowanego."],
    [("Pory roku powstają dlatego, że Ziemia latem jest bliżej Słońca.", "pory roku wynikają z nachylenia osi Ziemi do płaszczyzny orbity."),
     ("Na wschodzie czas słoneczny jest wcześniejszy niż na zachodzie.", "na wschodzie Słońce góruje wcześniej, więc godzina jest późniejsza."),
     ("Mapa w skali 1 : 1 000 000 jest bardziej szczegółowa niż w skali 1 : 25 000.", "im mniejszy mianownik, tym większa skala i więcej szczegółów."),
     ("Wapień jest skałą magmową.", "wapień to skała osadowa pochodzenia organicznego lub chemicznego."),
     ("Najwyższym szczytem Sudetów jest Babia Góra.", "najwyższym szczytem Sudetów jest Śnieżka; Babia Góra leży w Beskidach."),
     ("Ujemne saldo migracji oznacza, że więcej osób przyjechało, niż wyjechało.", "ujemne saldo oznacza przewagę odpływu nad napływem."),
     ("Tajga jest typowa dla klimatu równikowego.", "tajga to formacja klimatu umiarkowanego chłodnego."),
     ("Rzeźba Pojezierza Mazurskiego powstała głównie dzięki wiatrowi.", "pojezierza zostały ukształtowane przez lądolód.")], "geografii")


# ================================================================== język polski: wspólne
def inq(R, stem, ans, others, e):
    """pytanie z wypisanymi opcjami w treści: „… : a, b, c, d?”"""
    others = sorted(set(others) - {ans})
    if len(others) < 3:
        return None
    ws = R.sample(others, 3)
    xs = [ans] + ws
    R.shuffle(xs)
    return it("%s?<ol type='a'>%s</ol>" % (stem, "".join("<li>%s</li>" % x for x in xs)), ans, ws, e)


def q(s):
    return "„%s”" % s


# ------------------------------------------------------------------ epoki
EPOKI = ["antyk", "średniowiecze", "renesans", "barok", "oświecenie", "romantyzm", "pozytywizm", "Młoda Polska", "dwudziestolecie międzywojenne",
         "literatura wojenna i okupacyjna", "literatura współczesna"]
EPOKA_LATA = {"antyk": "od VIII w. p.n.e. do V w. n.e.", "średniowiecze": "od V do XV wieku", "renesans": "w Polsce XVI wiek",
              "barok": "od końca XVI do początku XVIII wieku", "oświecenie": "w Polsce lata 1764–1822", "romantyzm": "w Polsce lata 1822–1863",
              "pozytywizm": "w Polsce lata 1864–1890", "Młoda Polska": "lata 1890–1918", "dwudziestolecie międzywojenne": "lata 1918–1939",
              "literatura wojenna i okupacyjna": "lata 1939–1945", "literatura współczesna": "po 1945 roku"}
EPOKA_POJ = {
    "antyk": ["mimesis", "katharsis", "fatum", "stoicyzm", "epikureizm", "hybris", "tragizm", "kalokagatia"],
    "średniowiecze": ["teocentryzm", "uniwersalizm", "asceza", "memento mori", "danse macabre", "hagiografia", "etos rycerski", "styl gotycki"],
    "renesans": ["humanizm", "antropocentryzm", "reformacja", "carpe diem", "złoty środek", "odrodzenie kultury antycznej", "fraszka jako gatunek Kochanowskiego"],
    "barok": ["konceptyzm", "marinizm", "vanitas", "sarmatyzm", "kontrreformacja", "kontrast i niepokój", "poezja metafizyczna"],
    "oświecenie": ["racjonalizm", "empiryzm", "klasycyzm", "sentymentalizm", "deizm", "umowa społeczna", "Encyklopedia francuska", "obiady czwartkowe"],
    "romantyzm": ["irracjonalizm", "mesjanizm", "prometeizm", "ludowość", "bajronizm", "wallenrodyzm", "indywidualizm", "„Czucie i wiara silniej mówi do mnie”"],
    "pozytywizm": ["scjentyzm", "praca organiczna", "praca u podstaw", "utylitaryzm", "emancypacja kobiet", "asymilacja Żydów", "realizm", "ewolucjonizm"],
    "Młoda Polska": ["dekadentyzm", "symbolizm", "impresjonizm", "ekspresjonizm", "chłopomania", "sztuka dla sztuki", "secesja", "filozofia Schopenhauera"],
    "dwudziestolecie międzywojenne": ["awangarda", "katastrofizm", "futuryzm", "grupa Skamander", "Awangarda Krakowska", "groteska", "żagaryści"],
    "literatura wojenna i okupacyjna": ["Pokolenie Kolumbów", "literatura obozowa", "literatura łagrowa", "człowiek zlagrowany", "literatura faktu o Zagładzie"],
    "literatura współczesna": ["socrealizm", "Nowa Fala", "postmodernizm", "teatr absurdu", "poezja lingwistyczna", "literatura emigracyjna"]}

# (tytuł, autor, epoka, gatunek, rok lub None, [bohaterowie])
MATURA = [
    ("Antygona", "Sofokles", "antyk", "tragedia antyczna", None, ["Antygona", "Kreon", "Ismena", "Hajmon", "Tejrezjasz"]),
    ("Iliada", "Homer", "antyk", "epos", None, ["Achilles", "Hektor", "Agamemnon", "Patroklos"]),
    ("Bogurodzica", "autor nieznany", "średniowiecze", "pieśń religijna", None, []),
    ("Lament świętokrzyski", "autor nieznany", "średniowiecze", "lament (planctus)", None, []),
    ("Legenda o świętym Aleksym", "autor nieznany", "średniowiecze", "legenda hagiograficzna", None, ["Aleksy"]),
    ("Rozmowa Mistrza Polikarpa ze Śmiercią", "autor nieznany", "średniowiecze", "dialog", None, ["Mistrz Polikarp", "Śmierć"]),
    ("Pieśń o Rolandzie", "autor nieznany", "średniowiecze", "epos rycerski", None, ["Roland", "Karol Wielki", "Ganelon"]),
    ("Treny", "Jan Kochanowski", "renesans", "tren", 1580, ["Urszulka"]),
    ("Odprawa posłów greckich", "Jan Kochanowski", "renesans", "tragedia", 1578, ["Antenor", "Aleksander (Parys)", "Kasandra", "Priam"]),
    ("Romeo i Julia", "William Szekspir", "renesans", "dramat", 1597, ["Romeo", "Julia", "Merkucjo", "ojciec Laurenty"]),
    ("Makbet", "William Szekspir", "renesans", "tragedia", 1606, ["Makbet", "Lady Makbet", "Banko", "Makduf"]),
    ("Skąpiec", "Molier", "barok", "komedia", 1668, ["Harpagon", "Kleant", "Eliza", "Walery"]),
    ("Monachomachia", "Ignacy Krasicki", "oświecenie", "poemat heroikomiczny", 1778, []),
    ("Powrót posła", "Julian Ursyn Niemcewicz", "oświecenie", "komedia polityczna", 1790, ["Walery", "Starosta Gadulski", "Szarmancki"]),
    ("Cierpienia młodego Wertera", "Johann Wolfgang Goethe", "oświecenie", "powieść epistolarna", 1774, ["Werter", "Lotta", "Albert"]),
    ("Ballady i romanse", "Adam Mickiewicz", "romantyzm", "ballada", 1822, ["Karusia"]),
    ("Konrad Wallenrod", "Adam Mickiewicz", "romantyzm", "powieść poetycka", 1828, ["Konrad Wallenrod", "Halban", "Aldona"]),
    ("Dziady cz. III", "Adam Mickiewicz", "romantyzm", "dramat romantyczny", 1832, ["Konrad", "ksiądz Piotr", "Senator Nowosilcow", "pani Rollison"]),
    ("Pan Tadeusz", "Adam Mickiewicz", "romantyzm", "epopeja", 1834, ["Jacek Soplica (ksiądz Robak)", "Tadeusz", "Zosia", "Hrabia", "Gerwazy", "Sędzia"]),
    ("Kordian", "Juliusz Słowacki", "romantyzm", "dramat romantyczny", 1834, ["Kordian", "Grzegorz", "Laura", "Prezes"]),
    ("Nie-Boska komedia", "Zygmunt Krasiński", "romantyzm", "dramat romantyczny", 1835, ["hrabia Henryk", "Pankracy", "Orcio"]),
    ("Lalka", "Bolesław Prus", "pozytywizm", "powieść realistyczna", 1890, ["Stanisław Wokulski", "Izabela Łęcka", "Ignacy Rzecki", "Julian Ochocki"]),
    ("Nad Niemnem", "Eliza Orzeszkowa", "pozytywizm", "powieść realistyczna", 1888, ["Justyna Orzelska", "Jan Bohatyrowicz", "Benedykt Korczyński", "Zygmunt Korczyński"]),
    ("Potop", "Henryk Sienkiewicz", "pozytywizm", "powieść historyczna", 1886, ["Andrzej Kmicic", "Oleńka Billewiczówna", "Janusz Radziwiłł", "Kiemlicze"]),
    ("Zbrodnia i kara", "Fiodor Dostojewski", "pozytywizm", "powieść psychologiczna", 1866, ["Rodion Raskolnikow", "Sonia Marmieładowa", "Porfiry Pietrowicz", "Swidrygajłow"]),
    ("Ludzie bezdomni", "Stefan Żeromski", "Młoda Polska", "powieść", 1900, ["Tomasz Judym", "Joanna Podborska", "Wiktor Judym"]),
    ("Wesele", "Stanisław Wyspiański", "Młoda Polska", "dramat symboliczny", 1901, ["Pan Młody", "Panna Młoda", "Gospodarz", "Jasiek", "Chochoł"]),
    ("Chłopi", "Władysław Stanisław Reymont", "Młoda Polska", "powieść", 1909, ["Maciej Boryna", "Jagna", "Antek Boryna", "Hanka"]),
    ("Przedwiośnie", "Stefan Żeromski", "dwudziestolecie międzywojenne", "powieść", 1924, ["Cezary Baryka", "Seweryn Baryka", "Szymon Gajowiec", "Hipolit Wielosławski"]),
    ("Ferdydurke", "Witold Gombrowicz", "dwudziestolecie międzywojenne", "powieść groteskowa", 1937, ["Józio", "profesor Pimko", "Zuta Młodziakówna", "Miętus"]),
    ("Sklepy cynamonowe", "Bruno Schulz", "dwudziestolecie międzywojenne", "opowiadanie", 1934, ["Józef", "ojciec Jakub", "Adela"]),
    ("Granica", "Zofia Nałkowska", "dwudziestolecie międzywojenne", "powieść psychologiczna", 1935, ["Zenon Ziembiewicz", "Justyna Bogutówna", "Elżbieta Biecka"]),
    ("Mistrz i Małgorzata", "Michaił Bułhakow", "dwudziestolecie międzywojenne", "powieść", None, ["Woland", "Mistrz", "Małgorzata", "Poncjusz Piłat", "Behemot"]),
    ("Proszę państwa do gazu", "Tadeusz Borowski", "literatura wojenna i okupacyjna", "opowiadanie", None, ["Tadek"]),
    ("Medaliony", "Zofia Nałkowska", "literatura wojenna i okupacyjna", "opowiadanie", 1946, []),
    ("Inny świat", "Gustaw Herling-Grudziński", "literatura współczesna", "powieść autobiograficzna", 1951, ["Gustaw Herling-Grudziński", "Kostylew", "Gorcew"]),
    ("Zdążyć przed Panem Bogiem", "Hanna Krall", "literatura współczesna", "reportaż", 1977, ["Marek Edelman"]),
    ("Dżuma", "Albert Camus", "literatura współczesna", "powieść paraboliczna", 1947, ["doktor Bernard Rieux", "Jean Tarrou", "Raymond Rambert", "ojciec Paneloux"]),
    ("Rok 1984", "George Orwell", "literatura współczesna", "antyutopia", 1949, ["Winston Smith", "Julia", "O’Brien", "Wielki Brat"]),
    ("Tango", "Sławomir Mrożek", "literatura współczesna", "dramat groteskowy", 1964, ["Artur", "Edek", "Stomil", "Eugeniusz"]),
    ("Solaris", "Stanisław Lem", "literatura współczesna", "powieść fantastycznonaukowa", 1961, ["Kris Kelvin", "Harey", "Snaut"]),
]
SZKOLA = [
    ("Pan Tadeusz", "Adam Mickiewicz", "epopeja", 1834, ["Tadeusz", "Zosia", "Jacek Soplica", "Gerwazy", "Sędzia", "Hrabia"]),
    ("Dziady cz. II", "Adam Mickiewicz", "dramat romantyczny", 1823, ["Guślarz", "Józio i Rózia", "Widmo Złego Pana", "pasterka Zosia"]),
    ("Zemsta", "Aleksander Fredro", "komedia", 1834, ["Cześnik Raptusiewicz", "Rejent Milczek", "Papkin", "Klara", "Wacław"]),
    ("Balladyna", "Juliusz Słowacki", "dramat romantyczny", 1839, ["Balladyna", "Alina", "Kirkor", "Goplana", "Grabiec"]),
    ("Opowieść wigilijna", "Charles Dickens", "opowiadanie", 1843, ["Ebenezer Scrooge", "Jacob Marley", "Bob Cratchit", "Fred"]),
    ("Latarnik", "Henryk Sienkiewicz", "nowela", 1881, ["Skawiński"]),
    ("Kamizelka", "Bolesław Prus", "nowela", 1882, ["pan i pani (małżeństwo)"]),
    ("Quo vadis", "Henryk Sienkiewicz", "powieść historyczna", 1896, ["Marek Winicjusz", "Ligia", "Petroniusz", "Neron", "Ursus"]),
    ("Krzyżacy", "Henryk Sienkiewicz", "powieść historyczna", 1900, ["Zbyszko z Bogdańca", "Danusia Jurandówna", "Maćko z Bogdańca", "Jagienka"]),
    ("W pustyni i w puszczy", "Henryk Sienkiewicz", "powieść przygodowa", 1911, ["Staś Tarkowski", "Nel Rawlison", "Kali", "Mea"]),
    ("Syzyfowe prace", "Stefan Żeromski", "powieść", 1897, ["Marcin Borowicz", "Andrzej Radek", "Bernard Zygier"]),
    ("Kamienie na szaniec", "Aleksander Kamiński", "powieść (literatura faktu)", 1943, ["Rudy (Jan Bytnar)", "Alek (Aleksy Dawidowski)", "Zośka (Tadeusz Zawadzki)"]),
    ("Mały Książę", "Antoine de Saint-Exupéry", "baśń filozoficzna", 1943, ["Mały Książę", "Lis", "Róża", "pilot"]),
    ("Hobbit, czyli tam i z powrotem", "John Ronald Reuel Tolkien", "powieść fantasy", 1937, ["Bilbo Baggins", "Gandalf", "Thorin", "Gollum"]),
    ("Chłopcy z Placu Broni", "Ferenc Molnár", "powieść", 1907, ["Nemeczek", "Boka", "Feri Acz", "Gereb"]),
    ("Akademia pana Kleksa", "Jan Brzechwa", "powieść fantastyczna", 1946, ["pan Kleks", "Adaś Niezgódka", "Mateusz"]),
    ("Opowieści z Narnii. Lew, czarownica i stara szafa", "Clive Staples Lewis", "powieść fantasy", 1950, ["Łucja", "Edmund", "Piotr", "Zuzanna", "Aslan"]),
    ("Tajemniczy ogród", "Frances Hodgson Burnett", "powieść", 1911, ["Mary Lennox", "Colin", "Dickon"]),
    ("Ten obcy", "Irena Jurgielewiczowa", "powieść", 1961, ["Zenek", "Ula", "Pestka", "Julek", "Marian"]),
    ("Mitologia", "Jan Parandowski", "mit", 1924, ["Prometeusz", "Dedal i Ikar", "Demeter i Persefona", "Syzyf"]),
]


def _works(R, data):
    return data


@reg("p_epoka_dzielo")
def p_epoka_dzielo(R, lv):
    t, a, ep, g, y, h = R.choice(MATURA)
    if R.random() < 0.5:
        return inq(R, "Z której epoki pochodzi utwór %s (%s)" % (q(t), a), ep, EPOKI, "%s – %s: %s." % (a, q(t), ep))
    other = [x[0] for x in MATURA if x[2] != ep]
    return inq(R, "Który utwór powstał w epoce %s" % q(ep), q(t), [q(x) for x in other], "%s (%s) to utwór z epoki: %s." % (q(t), a, ep))


@reg("p_epoka_autor")
def p_epoka_autor(R, lv):
    t, a, ep, g, y, h = R.choice([x for x in MATURA if x[1] != "autor nieznany"])
    if R.random() < 0.5:
        return inq(R, "W której epoce tworzył(a) %s" % a, ep, EPOKI, "%s to twórca epoki: %s (np. %s)." % (a, ep, q(t)))
    other = sorted({x[1] for x in MATURA if x[2] != ep and x[1] != "autor nieznany"})
    return inq(R, "Który z twórców należy do epoki %s" % q(ep), a, other, "%s – %s (%s)." % (a, ep, q(t)))


@reg("p_epoka_cecha")
def p_epoka_cecha(R, lv):
    ep = R.choice(EPOKI)
    c = R.choice(EPOKA_POJ[ep])
    if R.random() < 0.55:
        return inq(R, "Z którą epoką wiąże się pojęcie %s" % (c if c.startswith("„") else q(c)), ep, EPOKI, "%s – %s." % (cap(c) if not c.startswith("„") else c, ep))
    other = [x for e2, xs in EPOKA_POJ.items() if e2 != ep for x in xs]
    return inq(R, "Które pojęcie jest charakterystyczne dla epoki %s" % q(ep), c, other, "%s – pojęcie charakterystyczne dla epoki: %s." % (cap(c) if not c.startswith("„") else c, ep))


@reg("p_epoka_rok")
def p_epoka_rok(R, lv):
    if R.random() < 0.5:
        ep = R.choice(EPOKI)
        return inq(R, "Jakie ramy czasowe ma epoka %s" % q(ep), EPOKA_LATA[ep], list(EPOKA_LATA.values()), "%s – %s." % (cap(ep), EPOKA_LATA[ep]))
    if R.random() < 0.5:
        return order4(R, EPOKI, "epok literackich od najdawniejszej")
    dated = sorted([x for x in MATURA if x[4]], key=lambda x: x[4])
    return order4(R, ["%s (%s)" % (q(x[0]), x[1]) for x in dated], "utworów od najwcześniejszego")


tfm("p_epoka_tf", ["Teocentryzm to postawa typowa dla średniowiecza.", "Hasło carpe diem pochodzi z poezji Horacego.", "Mesjanizm to idea ważna dla polskiego romantyzmu.",
                   "Praca u podstaw była hasłem polskiego pozytywizmu.", "Dekadentyzm to postawa typowa dla Młodej Polski.", "Pokolenie Kolumbów to pokolenie urodzone około 1920 roku.",
                   "Katastrofizm pojawił się w poezji dwudziestolecia międzywojennego.", "Konceptyzm to cecha poezji barokowej.", "Racjonalizm był podstawą myśli oświecenia.",
                   "Humanizm stawiał w centrum zainteresowania człowieka."],
    [("Antropocentryzm to postawa typowa dla średniowiecza.", "średniowiecze było teocentryczne; antropocentryzm to cecha renesansu."),
     ("Praca organiczna to hasło romantyków.", "pracę organiczną propagowali pozytywiści."),
     ("Sarmatyzm to ideologia polskiego oświecenia.", "sarmatyzm to ideologia szlachty w epoce baroku; oświecenie go krytykowało."),
     ("Grupa Skamander działała w okresie Młodej Polski.", "Skamander to grupa poetycka dwudziestolecia międzywojennego."),
     ("Scjentyzm to wiara w siłę uczuć i intuicji.", "scjentyzm to wiara w naukę; uczucia i intuicję cenili romantycy."),
     ("Socrealizm był prądem w literaturze renesansu.", "socrealizm narzucono w Polsce w latach 1949–1955."),
     ("Katharsis to pojęcie z epoki baroku.", "katharsis to pojęcie z poetyki Arystotelesa (antyk)."),
     ("Danse macabre to motyw typowy dla oświecenia.", "taniec śmierci to motyw średniowieczny.")], "epokach literackich")


# ------------------------------------------------------------------ lektury
@reg("p_dzielo_autor")
def p_dzielo_autor(R, lv):
    t, a, ep, g, y, h = R.choice([x for x in MATURA if x[1] != "autor nieznany"])
    if R.random() < 0.5:
        return inq(R, "Kto jest autorem utworu %s" % q(t), a, [x[1] for x in MATURA if x[1] not in (a, "autor nieznany")], "%s – %s." % (q(t), a))
    return inq(R, "Który utwór napisał(a) %s" % a, q(t), [q(x[0]) for x in MATURA if x[1] != a], "%s jest autorem utworu %s." % (a, q(t)))


@reg("p_dzielo_gatunek")
def p_dzielo_gatunek(R, lv):
    t, a, ep, g, y, h = R.choice(MATURA)
    if R.random() < 0.6:
        return inq(R, "Jakim gatunkiem literackim jest %s (%s)" % (q(t), a), g, sorted({x[3] for x in MATURA}), "%s – %s." % (q(t), g))
    return inq(R, "Który utwór jest przykładem gatunku %s" % q(g), q(t), [q(x[0]) for x in MATURA if x[3] != g], "%s to %s." % (q(t), g))


@reg("p_bohater")
def p_bohater(R, lv):
    t, a, ep, g, y, h = R.choice([x for x in MATURA if x[5]])
    b = R.choice(h)
    if R.random() < 0.5:
        return inq(R, "W którym utworze występuje postać %s" % q(b), q(t), [q(x[0]) for x in MATURA if b not in x[5]], "%s to postać z utworu %s (%s)." % (b, q(t), a))
    return inq(R, "Która postać występuje w utworze %s" % q(t), b, [y_ for x in MATURA if x[0] != t for y_ in x[5] if y_ not in h], "%s – postać z utworu %s." % (b, q(t)))


@reg("p_chrono")
def p_chrono(R, lv):
    dated = sorted([x for x in MATURA if x[4]], key=lambda x: x[4])
    if R.random() < 0.5:
        return order4(R, ["%s (%s)" % (q(x[0]), x[1]) for x in dated], "utworów od najwcześniejszego")
    xs = R.sample(dated, 4)
    a = min(xs, key=lambda x: x[4])
    return it("Który z utworów powstał najwcześniej: %s?" % ", ".join(q(x[0]) for x in xs), q(a[0]), [q(x[0]) for x in xs if x != a],
              "; ".join("%s – %d" % (q(x[0]), x[4]) for x in sorted(xs, key=lambda x: x[4])) + ".")


@reg("e_lektura")
def e_lektura(R, lv):
    t, a, g, y, h = R.choice(SZKOLA)

    def autor():
        return inq(R, "Kto jest autorem utworu %s" % q(t), a, [x[1] for x in SZKOLA if x[1] != a], "%s – %s." % (q(t), a))

    def dzielo():
        return inq(R, "Który utwór napisał(a) %s" % a, q(t), [q(x[0]) for x in SZKOLA if x[1] != a], "%s jest autorem utworu %s." % (a, q(t)))

    def postac():
        b = R.choice(h)
        if R.random() < 0.5:
            return inq(R, "W którym utworze występuje postać %s" % q(b), q(t), [q(x[0]) for x in SZKOLA if b not in x[4]], "%s – %s (%s)." % (b, q(t), a))
        return inq(R, "Która postać występuje w utworze %s" % q(t), b, [y_ for x in SZKOLA if x[0] != t for y_ in x[4] if y_ not in h], "%s – postać z utworu %s." % (b, q(t)))

    def gatunek():
        return inq(R, "Jakim gatunkiem jest %s (%s)" % (q(t), a), g, sorted({x[2] for x in SZKOLA}), "%s – %s." % (q(t), g))

    def kolejnosc():
        xs = R.sample(SZKOLA, 4)
        a_ = min(xs, key=lambda x: x[3])
        if sum(1 for x in xs if x[3] == a_[3]) > 1:
            return None
        return it("Który z utworów powstał najwcześniej: %s?" % ", ".join(q(x[0]) for x in xs), q(a_[0]), [q(x[0]) for x in xs if x != a_],
                  "; ".join("%s – %d" % (q(x[0]), x[3]) for x in sorted(xs, key=lambda x: x[3])) + ".")
    return pick(R, autor, dzielo, postac, gatunek, kolejnosc)


tfm("p_lektury_tf", ["Akcja „Lalki” toczy się głównie w Warszawie.", "Narratorem części „Lalki” jest Ignacy Rzecki, który pisze pamiętnik.",
                     "Głównym bohaterem „Przedwiośnia” jest Cezary Baryka.", "Akcja „Dżumy” toczy się w algierskim mieście Oran.",
                     "„Wesele” Wyspiańskiego ma swoje źródło w prawdziwym weselu w Bronowicach.", "W „Potopie” Andrzej Kmicic walczy pod przybranym nazwiskiem Babinicz.",
                     "Raskolnikow jest studentem, który popełnia zbrodnię.", "Winston Smith pracuje w Ministerstwie Prawdy.",
                     "„Tango” przedstawia konflikt pokoleń w rodzinie Stomila.", "„Zdążyć przed Panem Bogiem” to rozmowa Hanny Krall z Markiem Edelmanem."],
    [("Akcja „Lalki” toczy się w czasie powstania listopadowego.", "akcja toczy się w latach 1878–1879, po powstaniu styczniowym."),
     ("Cezary Baryka wychowuje się w Krakowie.", "Cezary dorasta w Baku, a do Polski przyjeżdża po rewolucji."),
     ("Akcja „Dżumy” toczy się w Paryżu.", "akcja toczy się w Oranie, w Algierii."),
     ("Kordian jest bohaterem „Dziadów” Mickiewicza.", "Kordian to bohater dramatu Słowackiego pod tym samym tytułem."),
     ("„Pan Tadeusz” jest dramatem.", "„Pan Tadeusz” to epopeja (poemat epicki)."),
     ("Antygona pochowała brata zgodnie z rozkazem Kreona.", "Antygona złamała zakaz Kreona, kierując się prawem boskim."),
     ("Wokulski jest arystokratą z urodzenia.", "Wokulski pochodzi ze zubożałej szlachty i dorobił się majątku jako kupiec."),
     ("Wielki Brat to przyjaciel Winstona Smitha.", "Wielki Brat to symbol totalitarnej władzy Partii.")], "lekturach obowiązkowych")


# ------------------------------------------------------------------ teoria literatury
SRODKI_DEF = [
    ("epitet", "określenie rzeczownika, zwykle przymiotnik, podkreślające cechę"), ("porównanie", "zestawienie dwóch zjawisk za pomocą słów „jak”, „niby”, „jakby”"),
    ("przenośnia (metafora)", "połączenie wyrazów, które razem zyskują nowe, nieoczywiste znaczenie"), ("uosobienie (personifikacja)", "nadanie przedmiotom, zwierzętom lub zjawiskom cech ludzkich"),
    ("ożywienie (animizacja)", "nadanie przedmiotom lub zjawiskom cech istot żywych"), ("wyraz dźwiękonaśladowczy (onomatopeja)", "wyraz naśladujący dźwięki"),
    ("apostrofa", "bezpośredni, uroczysty zwrot do osoby, przedmiotu lub pojęcia"), ("pytanie retoryczne", "pytanie, na które nie oczekuje się odpowiedzi"),
    ("anafora", "powtórzenie tego samego wyrazu na początku kolejnych wersów lub zdań"), ("epifora", "powtórzenie tego samego wyrazu na końcu kolejnych wersów lub zdań"),
    ("wyliczenie", "wymienienie po kolei wielu elementów"), ("inwersja (szyk przestawny)", "zmiana naturalnego szyku wyrazów w zdaniu"),
    ("oksymoron", "zestawienie wyrazów o przeciwstawnych znaczeniach"), ("hiperbola", "celowe wyolbrzymienie"),
    ("peryfraza (omówienie)", "zastąpienie nazwy opisem"), ("eufemizm", "złagodzenie wyrażenia nieprzyjemnego lub drastycznego"),
    ("ironia", "wypowiedź, której prawdziwy sens jest przeciwny do dosłownego"), ("antyteza", "zestawienie przeciwstawnych pojęć lub obrazów"),
    ("synestezja", "połączenie wrażeń odbieranych różnymi zmysłami"), ("neologizm", "wyraz nowo utworzony"), ("archaizm", "wyraz lub forma dawna, wychodząca z użycia"),
    ("symbol", "znak o wielu znaczeniach, których nie da się jednoznacznie odczytać"), ("alegoria", "znak o jednym, ustalonym znaczeniu przenośnym"),
    ("puenta", "zaskakujące, błyskotliwe zakończenie utworu"), ("wykrzyknienie", "zdanie lub wyrażenie wyrażające silne emocje, zakończone wykrzyknikiem"),
    ("zdrobnienie", "wyraz nazywający coś małego lub wyrażający czułość"), ("paralelizm", "powtórzenie podobnej budowy w kolejnych wersach lub zdaniach")]
SRODKI_PRZ = [
    ("Wiatr szeptał tajemnice drzewom.", "uosobienie"), ("Las śpiewał głosem tysięcy ptaków.", "uosobienie"), ("Miasto obudziło się i przeciągnęło ulicami.", "uosobienie"),
    ("Strumień biegł wesoło przez łąkę.", "ożywienie"), ("Burza ryczała nad doliną jak ranny zwierz.", "porównanie"), ("Jej oczy były jak dwa jeziora.", "porównanie"),
    ("Był silny niby dąb.", "porównanie"), ("Złote pola falowały w słońcu.", "epitet"), ("Wysoka, srebrna wieża błyszczała nad miastem.", "epitet"),
    ("Morze łez spłynęło po jej policzkach.", "przenośnia"), ("Złote serce ma nasza sąsiadka.", "przenośnia"), ("Szum, szum, szumi sosna nad strumieniem.", "wyraz dźwiękonaśladowczy"),
    ("Kukułka kuka: ku-ku, ku-ku.", "wyraz dźwiękonaśladowczy"), ("Brzęczy pszczoła, szeleszczą liście.", "wyraz dźwiękonaśladowczy"),
    ("O, ojczyzno moja, ty jesteś jak zdrowie!", "apostrofa"), ("Muzo, podaj mi swe natchnienie!", "apostrofa"), ("Któż z nas nie marzył o wakacjach?", "pytanie retoryczne"),
    ("Czy można żyć bez przyjaźni?", "pytanie retoryczne"), ("Gorący lód paraliżował mu palce.", "oksymoron"), ("Słyszał głośną ciszę pustego domu.", "oksymoron"),
    ("Czekam na ciebie już tysiąc lat!", "hiperbola"), ("Mówiłam ci to milion razy!", "hiperbola"), ("Król zwierząt ryknął w zaroślach.", "peryfraza"),
    ("Odszedł do lepszego świata.", "eufemizm"), ("Ależ piękna pogoda – leje od tygodnia!", "ironia"), ("Kocham i nienawidzę.", "antyteza"),
    ("Szeleszczące zielenie i kolory pachnące wiosną.", "synestezja"), ("Kupiliśmy chleb, mleko, masło, ser, jajka i miód.", "wyliczenie"),
    ("Smutny był dzień, smutny wieczór, smutna noc.", "anafora"), ("Ojczyzny pragnął i wiary pragnął.", "epifora"), ("Domek, kotek i stołeczek stały przy oknie.", "zdrobnienie"),
    ("Oj, jak tu pięknie!", "wykrzyknienie"), ("Zielonych łąk szukała dusza strudzona.", "inwersja")]
GATUNKI = [
    ("tren", "liryka", "utwór żałobny wyrażający żal po śmierci bliskiej osoby"), ("fraszka", "liryka", "krótki, żartobliwy lub refleksyjny utwór zakończony puentą"),
    ("pieśń", "liryka", "utwór o budowie stroficznej, często z refrenem, przeznaczony do śpiewu"), ("sonet", "liryka", "utwór z 14 wersów: dwóch czterowierszy i dwóch trójwierszy"),
    ("hymn", "liryka", "uroczysty utwór wysławiający Boga, ojczyznę lub ważną ideę"), ("oda", "liryka", "podniosły utwór wychwalający wybitną osobę, wydarzenie lub ideę"),
    ("elegia", "liryka", "utwór o smutnym, refleksyjnym nastroju, często o przemijaniu"), ("sielanka", "liryka", "utwór przedstawiający szczęśliwe życie wiejskie"),
    ("epopeja", "epika", "rozbudowany utwór ukazujący dzieje społeczności na tle przełomowych wydarzeń"), ("powieść", "epika", "obszerny utwór prozatorski o wielowątkowej akcji"),
    ("nowela", "epika", "krótki utwór prozą o zwartej akcji i wyraźnym punkcie kulminacyjnym"), ("opowiadanie", "epika", "krótki utwór prozatorski o swobodniejszej budowie niż nowela"),
    ("baśń", "epika", "utwór, w którym występują elementy fantastyczne, a dobro zwycięża zło"), ("legenda", "epika", "utwór o życiu świętych lub o niezwykłych wydarzeniach związanych z miejscem"),
    ("mit", "epika", "opowieść o bogach i herosach wyjaśniająca powstanie świata i zjawisk"), ("bajka", "epika", "krótki utwór, zwykle z bohaterami zwierzęcymi, zawierający morał"),
    ("tragedia", "dramat", "utwór sceniczny o konflikcie tragicznym, kończący się klęską bohatera"), ("komedia", "dramat", "utwór sceniczny o pogodnym charakterze i szczęśliwym zakończeniu"),
    ("dramat romantyczny", "dramat", "utwór sceniczny łamiący zasadę trzech jedności, z elementami fantastycznymi"), ("farsa", "dramat", "komedia oparta na przesadnym komizmie sytuacyjnym")]
RODZAJ_CECHY = {"liryka": ["podmiot liryczny", "wyrażanie uczuć i przeżyć", "monolog liryczny", "budowa wierszowana", "brak rozbudowanej fabuły"],
                "epika": ["narrator", "fabuła i akcja", "opis i dialog wpleciony w narrację", "czas przeszły opowiadania", "świat przedstawiony z perspektywy narratora"],
                "dramat": ["tekst główny i tekst poboczny", "didaskalia", "podział na akty i sceny", "dialog postaci", "przeznaczenie do wystawienia na scenie"]}
WERS = [("dwuwiersz (dystych)", 2), ("trójwiersz (tercyna)", 3), ("czterowiersz", 4), ("pięciowiersz", 5), ("sześciowiersz (sekstyna)", 6), ("ośmiowiersz (oktawa)", 8),
        ("sonet", 14)]
RYMY = [("aabb", "rymy parzyste"), ("abab", "rymy krzyżowe"), ("abba", "rymy okalające"), ("aaaa", "rymy jednakowe (monorym)")]
WIERSZ = [("wiersz sylabiczny", "jednakowa liczba sylab w wersach i średniówka"), ("wiersz sylabotoniczny", "stała liczba sylab i powtarzający się układ akcentów (stopa)"),
          ("wiersz toniczny", "jednakowa liczba akcentów w wersach przy różnej liczbie sylab"), ("wiersz wolny", "brak stałej liczby sylab, akcentów i rymów"),
          ("wiersz biały", "regularny układ sylab lub akcentów, ale bez rymów"), ("średniówka", "stała przerwa w wersie dzieląca go na dwie części"),
          ("strofa (zwrotka)", "grupa wersów wydzielona w utworze"), ("przerzutnia", "przeniesienie części zdania do następnego wersu"),
          ("refren", "powtarzający się wers lub zwrotka w utworze")]
LIRYKA = [("liryka bezpośrednia (wyznania)", "podmiot liryczny wprost mówi o swoich uczuciach"), ("liryka pośrednia opisowa", "podmiot opisuje krajobraz lub przedmiot"),
          ("liryka zwrotu do adresata (apelu)", "podmiot zwraca się bezpośrednio do odbiorcy"), ("liryka maski (roli)", "podmiot przyjmuje rolę innej postaci"),
          ("narrator pierwszoosobowy", "narrator jest uczestnikiem wydarzeń i mówi o sobie „ja”"), ("narrator trzecioosobowy wszechwiedzący", "narrator zna myśli i uczucia wszystkich bohaterów")]


@reg("p_srodek")
def p_srodek(R, lv):
    s, a = R.choice(SRODKI_PRZ)
    if R.random() < 0.5:
        return inq(R, "W którym zdaniu zastosowano środek %s" % q(a), q(s), [q(x) for x, b in SRODKI_PRZ if b != a], "%s – %s." % (q(s), a))
    names = sorted({b for _, b in SRODKI_PRZ})
    ws = [x for x in names if x != a]
    return it("Jaki środek stylistyczny zastosowano w zdaniu: %s" % q(s), a, R.sample(ws, 3), "%s – %s." % (q(s), a))


@reg("p_srodek_def")
def p_srodek_def(R, lv):
    k, v = R.choice(SRODKI_DEF)
    if R.random() < 0.5:
        return inq(R, "Który środek stylistyczny to %s" % v, k, [a for a, _ in SRODKI_DEF], "%s – %s." % (cap(k), v))
    return inq(R, "Czym jest %s" % k, v, [b for _, b in SRODKI_DEF], "%s – %s." % (cap(k), v))


@reg("p_gatunek")
def p_gatunek(R, lv):
    g, r, d = R.choice(GATUNKI)

    def rodzaj():
        others = [x for x, r2, _ in GATUNKI if r2 != r]
        return inq(R, "Który gatunek należy do rodzaju %s" % q(r), g, others, "%s należy do rodzaju: %s." % (cap(g), r))

    def definicja():
        if R.random() < 0.5:
            return inq(R, "Który gatunek to %s" % d, g, [x for x, _, _ in GATUNKI], "%s – %s." % (cap(g), d))
        return inq(R, "Czym jest %s" % g, d, [x for _, _, x in GATUNKI], "%s – %s." % (cap(g), d))

    def cecha():
        r2 = R.choice(sorted(RODZAJ_CECHY))
        c = R.choice(RODZAJ_CECHY[r2])
        return inq(R, "Która cecha jest typowa dla rodzaju literackiego %s" % q(r2), c, [x for k_, xs in RODZAJ_CECHY.items() if k_ != r2 for x in xs],
                   "%s – cecha rodzaju: %s." % (cap(c), r2))
    return pick(R, rodzaj, definicja, cecha)


@reg("p_wers")
def p_wers(R, lv):
    def strofa():
        n, k = R.choice(WERS)
        return inq(R, "Ile wersów ma %s" % n, str(k), [str(x) for x in range(2, 17)], "%s ma %d %s." % (cap(n), k, plw(k, "wers", "wersy", "wersów")))

    def rym():
        p, n = R.choice(RYMY)
        return it("Jak nazywa się układ rymów %s?" % "–".join(p), n, [b for a, b in RYMY if b != n], "Układ %s to %s." % ("–".join(p), n))

    def wiersz():
        k, v = R.choice(WIERSZ)
        if R.random() < 0.5:
            return inq(R, "Który termin opisuje cechę %s" % q(v), k, [a for a, _ in WIERSZ], "%s – %s." % (cap(k), v))
        return inq(R, "Czym jest %s" % k, v, [b for _, b in WIERSZ], "%s – %s." % (cap(k), v))

    def podmiot():
        k, v = R.choice(LIRYKA)
        return inq(R, "Jak nazywamy sytuację, w której %s" % v, k, [a for a, _ in LIRYKA], "%s – %s." % (cap(k), v))
    return pick(R, strofa, rym, wiersz, podmiot)


@reg("p_termin")
def p_termin(R, lv):
    return pick(R, lambda: p_srodek_def(R, lv), lambda: p_gatunek(R, lv), lambda: p_wers(R, lv))


tfm("p_teoria_tf", ["Sonet składa się z czternastu wersów.", "W bajce zwykle występuje morał.", "Didaskalia to wskazówki autora dramatu dotyczące gry aktorów i scenografii.",
                    "Tren to gatunek liryki żałobnej.", "Epopeja należy do epiki.", "Wiersz wolny nie ma stałej liczby sylab ani rymów.",
                    "Oksymoron łączy wyrazy o przeciwstawnych znaczeniach.", "Puenta to zaskakujące zakończenie utworu.", "Dramat romantyczny łamie zasadę trzech jedności.",
                    "Apostrofa to uroczysty zwrot do adresata."],
    [("Fraszka należy do epiki.", "fraszka to gatunek liryczny."), ("Narrator to osoba mówiąca w wierszu.", "w liryce mówi podmiot liryczny; narrator występuje w epice."),
     ("Rymy okalające mają układ abab.", "układ abab to rymy krzyżowe; okalające to abba."), ("Nowela ma wielowątkową, rozbudowaną fabułę.", "nowela ma zwartą, jednowątkową akcję."),
     ("Porównanie nie zawiera słów „jak”, „niby”, „jakby”.", "porównanie zwykle łączy zjawiska właśnie tymi słowami."),
     ("Komedia kończy się klęską głównego bohatera.", "komedia ma zwykle szczęśliwe zakończenie; klęską kończy się tragedia."),
     ("Alegoria ma wiele niejednoznacznych znaczeń.", "alegoria ma jedno, ustalone znaczenie; wiele znaczeń ma symbol."),
     ("Hiperbola to celowe pomniejszenie.", "hiperbola to celowe wyolbrzymienie.")], "teorii literatury")


# ------------------------------------------------------------------ kultura języka
FUNKCJE = [("Zamknij, proszę, okno.", "impresywna (konatywna)"), ("Podaj mi sól.", "impresywna (konatywna)"), ("Głosuj na naszą listę!", "impresywna (konatywna)"),
           ("Kup teraz, a zapłacisz mniej!", "impresywna (konatywna)"), ("Ach, jak tu pięknie!", "ekspresywna"), ("Ojej, ale się przestraszyłem!", "ekspresywna"),
           ("Brr, jak zimno!", "ekspresywna"), ("Woda wrze w temperaturze 100 °C.", "informatywna (poznawcza)"), ("Pociąg odjeżdża o 8:15 z peronu drugiego.", "informatywna (poznawcza)"),
           ("Warszawa jest stolicą Polski.", "informatywna (poznawcza)"), ("Dzień dobry, co słychać?", "fatyczna"), ("Halo, słyszysz mnie?", "fatyczna"),
           ("No to do zobaczenia jutro!", "fatyczna"), ("Słowo „dom” jest rzeczownikiem.", "metajęzykowa"), ("„Pies” to wyraz jednosylabowy.", "metajęzykowa"),
           ("Wyraz „spółka” piszemy przez „ó”.", "metajęzykowa"), ("Ogłaszam zebranie za otwarte.", "performatywna (stanowiąca)"), ("Nadaję temu statkowi imię „Dar Pomorza”.", "performatywna (stanowiąca)"),
           ("Uznaję oskarżonego za winnego.", "performatywna (stanowiąca)")]
STYLE = [("Uprzejmie informuję, że wniosek został rozpatrzony pozytywnie.", "urzędowy"), ("Na podstawie art. 5 ustawy wydaje się decyzję.", "urzędowy"),
         ("Zwracam się z prośbą o wydanie zaświadczenia.", "urzędowy"), ("Fotosynteza zachodzi w chloroplastach komórek roślinnych.", "naukowy"),
         ("Badania wykazały istotną statystycznie zależność między zmiennymi.", "naukowy"), ("Hipotezę zweryfikowano na próbie stu osób.", "naukowy"),
         ("Radni znów nie dogadali się w sprawie budżetu miasta.", "publicystyczny"), ("Czy nasze miasto stać na kolejną inwestycję?", "publicystyczny"),
         ("Rząd zapowiada zmiany, ale czy dotrzyma słowa?", "publicystyczny"), ("Siema, wpadniesz po lekcjach?", "potoczny"), ("Ale super, że jesteś!", "potoczny"),
         ("Daj spokój, nie gadaj głupot.", "potoczny"), ("Mgła osiadła na łąkach jak srebrny welon.", "artystyczny"), ("Szumiały sosny, a księżyc płynął nad jeziorem.", "artystyczny"),
         ("Szanowni Państwo, drodzy goście, witam was serdecznie w tym wyjątkowym dniu!", "retoryczny (oratorski)"),
         ("Rodacy! Dziś decyduje się nasza przyszłość!", "retoryczny (oratorski)")]
BLEDY = [("cofnąć się do tyłu", "cofnąć się", "pleonazm"), ("akwen wodny", "akwen", "pleonazm"), ("kontynuować dalej", "kontynuować", "pleonazm"),
         ("wzajemna współpraca", "współpraca", "pleonazm"), ("fakt autentyczny", "fakt", "pleonazm"), ("w dniu dzisiejszym", "dziś", "pleonazm"),
         ("masło maślane", "masło", "tautologia"), ("wziąść", "wziąć", "błąd fleksyjny"), ("poszłem", "poszedłem", "błąd fleksyjny"), ("tą książkę", "tę książkę", "błąd fleksyjny"),
         ("włanczać", "włączać", "błąd fleksyjny"), ("dwóch koleżanek przyszło", "dwie koleżanki przyszły", "błąd składniowy"),
         ("Idąc ulicą, zaczął padać deszcz.", "Gdy szedłem ulicą, zaczął padać deszcz.", "błąd składniowy (niepoprawny imiesłowowy równoważnik zdania)"),
         ("ubrać płaszcz", "włożyć płaszcz", "błąd leksykalny"), ("w każdym bądź razie", "w każdym razie", "błąd frazeologiczny"),
         ("odnieść porażkę", "ponieść porażkę", "błąd frazeologiczny"), ("wyciągnąć konsekwencje", "wyciągnąć wnioski / ponieść konsekwencje", "błąd frazeologiczny"),
         ("Ubrałem kurtkę i wyszedłem.", "Włożyłem kurtkę i wyszedłem.", "błąd leksykalny"), ("bynajmniej (w znaczeniu „przynajmniej”)", "przynajmniej", "błąd leksykalny"),
         ("Spotkam się z tobą w przeciągu tygodnia.", "Spotkam się z tobą w ciągu tygodnia.", "błąd leksykalny"), ("poprawiać błędy w tym temacie", "poprawiać błędy w tej sprawie", "błąd leksykalny"),
         ("Dzwoniłem się do ciebie.", "Dzwoniłem do ciebie.", "błąd składniowy"), ("Wyszłem z domu wcześniej.", "Wyszedłem z domu wcześniej.", "błąd fleksyjny"),
         ("Swetr był za duży.", "Sweter był za duży.", "błąd fleksyjny"), ("Zaczęli grać w piłkę od samego początku.", "Zaczęli grać w piłkę od początku.", "pleonazm")]
FRAZ = [("syzyfowa praca", "praca ciężka i bezowocna", "mitologia"), ("puszka Pandory", "źródło wszelkich nieszczęść", "mitologia"),
        ("pięta achillesowa", "czyjś słaby punkt", "mitologia"), ("nić Ariadny", "sposób wyjścia z trudnej sytuacji", "mitologia"),
        ("koń trojański", "podstęp ukryty w czymś, co wygląda na dar", "mitologia"), ("stajnia Augiasza", "miejsce wielkiego bałaganu i zaniedbań", "mitologia"),
        ("męki Tantala", "cierpienie z powodu niemożności osiągnięcia czegoś bardzo bliskiego", "mitologia"), ("róg obfitości", "niewyczerpane źródło dóbr", "mitologia"),
        ("paniczny strach", "silny, niekontrolowany lęk", "mitologia"), ("węzeł gordyjski", "bardzo trudny, zawiły problem", "historia starożytna"),
        ("wieża Babel", "zamieszanie wynikające z wielu języków lub poglądów", "Biblia"), ("hiobowa wieść", "bardzo zła wiadomość", "Biblia"),
        ("salomonowy wyrok", "mądre, sprawiedliwe rozstrzygnięcie", "Biblia"), ("manna z nieba", "coś, co przychodzi niespodziewanie i bez wysiłku", "Biblia"),
        ("zakazany owoc", "coś pociągającego, ale niedozwolonego", "Biblia"), ("judaszowe srebrniki", "zapłata za zdradę", "Biblia"),
        ("kamień węgielny", "podstawa, fundament czegoś", "Biblia"), ("syn marnotrawny", "ktoś, kto po latach błędów wraca do domu", "Biblia"),
        ("krokodyle łzy", "udawany żal", "inne"), ("owijać w bawełnę", "mówić nie wprost, ukrywać sedno sprawy", "inne"),
        ("mieć muchy w nosie", "być w złym humorze, kaprysić", "inne"), ("obiecywać gruszki na wierzbie", "obiecywać coś niemożliwego", "inne"),
        ("zbijać bąki", "próżnować, nic nie robić", "inne"), ("wylać dziecko z kąpielą", "pozbyć się czegoś wartościowego razem z niepotrzebnym", "inne"),
        ("nosić głowę w chmurach", "marzyć, być oderwanym od rzeczywistości", "inne"), ("mieć węża w kieszeni", "być skąpym", "inne"),
        ("trzymać kciuki", "życzyć komuś powodzenia", "inne"), ("pleść trzy po trzy", "mówić bez sensu", "inne"), ("wziąć nogi za pas", "uciec", "inne"),
        ("dmuchać na zimne", "być przesadnie ostrożnym", "inne")]
ZAPOZ = {"latynizmy": ["fakt", "dyrektor", "kurs", "republika", "biblioteka", "ekspert"], "galicyzmy (z francuskiego)": ["żurnal", "bagaż", "fryzjer", "makijaż", "rendez-vous", "parasol"],
         "germanizmy (z niemieckiego)": ["dach", "szlafrok", "kelner", "handel", "ratusz", "malarz"], "anglicyzmy (z angielskiego)": ["komputer", "weekend", "biznes", "lider", "trener", "smartfon"],
         "italianizmy (z włoskiego)": ["pomidor", "kalafior", "opera", "bank", "tenor", "makaron"]}


@reg("p_funkcja")
def p_funkcja(R, lv):
    s, a = R.choice(FUNKCJE)
    if R.random() < 0.5:
        return inq(R, "Która wypowiedź pełni przede wszystkim funkcję %s" % q(a), q(s), [q(x) for x, b in FUNKCJE if b != a], "%s – funkcja %s." % (q(s), a))
    return it("Jaką funkcję pełni przede wszystkim wypowiedź: %s" % q(s), a, R.sample(sorted({b for _, b in FUNKCJE} - {a}), 3), "%s – funkcja %s." % (q(s), a))


@reg("p_styl")
def p_styl(R, lv):
    s, a = R.choice(STYLE)
    if R.random() < 0.6:
        return it("W jakim stylu napisano zdanie: %s" % q(s), a, R.sample(sorted({b for _, b in STYLE} - {a}), 3), "%s – styl %s." % (q(s), a))
    return inq(R, "Które zdanie jest typowe dla stylu %s" % q(a), q(s), [q(x) for x, b in STYLE if b != a], "%s – styl %s." % (q(s), a))


@reg("p_blad")
def p_blad(R, lv):
    w, g, t = R.choice(BLEDY)

    def typ():
        return it("Jaki błąd językowy popełniono w wyrażeniu %s?" % q(w), t if "(" not in t else t.split(" (")[0],
                  R.sample(sorted({b.split(" (")[0] for _, _, b in BLEDY} - {t.split(" (")[0]}), 3), "%s – %s; poprawnie: %s." % (q(w), t, q(g)))

    def poprawne():
        others = [x for x, _, _ in BLEDY if x != w]
        return inq(R, "Które wyrażenie jest poprawne", q(g), [q(x) for x in others], "Poprawnie: %s (zamiast %s – %s)." % (q(g), q(w), t))

    def bledne():
        goods = [x for _, x, _ in BLEDY if x != g]
        return inq(R, "Które wyrażenie zawiera błąd językowy", q(w), [q(x) for x in goods], "%s – %s; poprawnie: %s." % (q(w), t, q(g)))
    return pick(R, typ, poprawne, bledne)


@reg("p_fraz")
def p_fraz(R, lv):
    f, m, src = R.choice(FRAZ)

    def znaczenie():
        if R.random() < 0.5:
            return inq(R, "Co oznacza związek frazeologiczny %s" % q(f), m, [b for _, b, _ in FRAZ], "%s – %s." % (q(f), m))
        return inq(R, "Który związek frazeologiczny oznacza %s" % q(m), q(f), [q(a) for a, _, _ in FRAZ], "%s – %s." % (q(f), m))

    def zrodlo():
        if src == "inne":
            return None
        other = [a for a, _, s2 in FRAZ if s2 != src]
        return inq(R, "Który związek frazeologiczny ma źródło w tradycji %s" % q(src), q(f), [q(a) for a in other], "%s ma źródło w tradycji: %s." % (q(f), src))

    def zapoz():
        return member(R, ZAPOZ)
    return pick(R, znaczenie, znaczenie, zrodlo, zapoz)


tfm("p_jezyk_tf", ["Pleonazm to wyrażenie, w którym jeden wyraz powtarza znaczenie drugiego.", "Norma wzorcowa obowiązuje w tekstach oficjalnych i naukowych.",
                   "Funkcja fatyczna służy podtrzymaniu kontaktu z rozmówcą.", "Wyraz „wziąć” ma poprawną formę bezokolicznika.", "Archaizm to wyraz dawny, wychodzący z użycia.",
                   "Neologizm to wyraz nowo utworzony.", "Styl urzędowy jest bezosobowy i schematyczny.", "Związek frazeologiczny ma znaczenie przenośne, niewynikające z sumy znaczeń wyrazów.",
                   "Zapożyczenie to wyraz przejęty z innego języka.", "Funkcja impresywna polega na wpływaniu na zachowanie odbiorcy."],
    [("Forma „poszłem” jest poprawna w normie wzorcowej.", "poprawnie: poszedłem."),
     ("Wyrażenie „cofnąć się do tyłu” jest poprawne.", "to pleonazm: cofać się można tylko do tyłu."),
     ("Funkcja metajęzykowa służy wyrażaniu emocji.", "funkcja metajęzykowa dotyczy mówienia o języku; emocje wyraża funkcja ekspresywna."),
     ("Styl naukowy jest pełen wyrażeń potocznych i emocjonalnych.", "styl naukowy jest precyzyjny, rzeczowy i używa terminologii."),
     ("„Bynajmniej” znaczy to samo co „przynajmniej”.", "„bynajmniej” wzmacnia przeczenie („bynajmniej nie”)."),
     ("Syzyfowa praca to praca szybka i skuteczna.", "to praca ciężka i bezowocna."),
     ("Wyrażenie „ubrać płaszcz” jest zgodne z normą wzorcową.", "płaszcz się wkłada; ubiera się kogoś."),
     ("Neologizm to wyraz dawny.", "wyraz dawny to archaizm; neologizm to wyraz nowy.")], "języku i jego normie")


# ------------------------------------------------------------------ retoryka i formy wypowiedzi
ARG = [("Według badań WHO aktywność fizyczna zmniejsza ryzyko chorób serca.", "argument rzeczowy (odwołanie do faktów i badań)"),
       ("Statystyki pokazują, że w miastach z rowerami miejskimi spada liczba samochodów.", "argument rzeczowy (odwołanie do faktów i badań)"),
       ("Już Arystoteles pisał, że człowiek jest istotą społeczną.", "argument z autorytetu"), ("Wybitny lekarz zaleca codzienny spacer.", "argument z autorytetu"),
       ("Pomyśl, jak smutno będzie twojej babci, gdy nie przyjdziesz.", "argument odwołujący się do emocji"), ("Czy pozwolisz, by zwierzęta cierpiały z zimna?", "argument odwołujący się do emocji"),
       ("Kiedy sam zacząłem czytać codziennie, poprawiłem oceny.", "argument z doświadczenia"), ("Wiem z własnych wakacji, że góry uczą cierpliwości.", "argument z doświadczenia"),
       ("Skoro wszyscy ludzie są śmiertelni, a Sokrates jest człowiekiem, to Sokrates jest śmiertelny.", "argument logiczny"),
       ("Jeśli będziemy oszczędzać wodę, zmniejszymy rachunki i ochronimy środowisko.", "argument logiczny"),
       ("Bohater „Lalki” pokazuje, że marzenia mogą prowadzić do klęski.", "przykład literacki"), ("Antygona dowodzi, że sumienie bywa ważniejsze od rozkazu władcy.", "przykład literacki")]
ERYSTYKA = [("Nie słuchajcie go, przecież ma dwóję z fizyki.", "argumentum ad personam"), ("Kto by słuchał osoby w takiej kurtce?", "argumentum ad personam"),
            ("Wszyscy tak robią, więc to musi być dobre.", "argumentum ad populum"), ("Miliony ludzi kupiły ten telefon, więc jest najlepszy.", "argumentum ad populum"),
            ("Proszę mi postawić piątkę, bo inaczej rodzice będą bardzo smutni.", "argumentum ad misericordiam"), ("Zgódź się, bo pożałujesz.", "argumentum ad baculum"),
            ("Znany piłkarz twierdzi, że ta szczepionka jest zła, więc to prawda.", "argumentum ad verecundiam (fałszywy autorytet)"),
            ("Nikt nie udowodnił, że duchów nie ma, więc istnieją.", "argumentum ad ignorantiam"),
            ("Albo jesteś z nami, albo przeciwko nam.", "fałszywa alternatywa"), ("Albo kupisz ten kurs, albo nigdy nie znajdziesz pracy.", "fałszywa alternatywa"),
            ("Jeden polityk skłamał, więc wszyscy politycy kłamią.", "pochopne uogólnienie"), ("Ten kierowca jechał za szybko, czyli wszyscy młodzi kierowcy są piratami.", "pochopne uogólnienie"),
            ("Jak pozwolimy na telefony na przerwie, to zaraz uczniowie będą grać na lekcjach, a potem przestaną się uczyć.", "równia pochyła"),
            ("A ty sam nie spóźniasz się do pracy?", "tu quoque (odbicie zarzutu)")]
FORMY = {"elementy zaproszenia": ["kto zaprasza", "kogo zaprasza", "na jakie wydarzenie", "miejsce i termin"],
         "elementy listu oficjalnego": ["miejscowość i data w prawym górnym rogu", "zwrot grzecznościowy do adresata", "formuła pożegnalna „Z poważaniem”", "odręczny podpis nadawcy"],
         "elementy rozprawki": ["teza lub hipoteza", "argumenty", "przykłady ilustrujące argumenty", "podsumowanie z wnioskiem"],
         "elementy charakterystyki postaci": ["przedstawienie postaci", "wygląd zewnętrzny", "cechy charakteru", "ocena postaci"],
         "elementy recenzji": ["informacja o dziele i jego twórcy", "krótkie streszczenie bez zakończenia", "ocena z uzasadnieniem", "rekomendacja dla odbiorców"],
         "elementy przemówienia": ["zwrot do słuchaczy", "środki retoryczne (pytania, wykrzyknienia)", "podziękowanie za uwagę", "apel do odbiorców"]}
TAP = [("Uważam, że czytanie książek rozwija wyobraźnię.", "teza"), ("Sport jest ważny dla zdrowia młodzieży.", "teza"), ("Szkoła powinna uczyć samodzielnego myślenia.", "teza"),
       ("Czy przyjaźń może przetrwać każdą próbę?", "hipoteza (pytanie)"), ("Czy warto mieć marzenia?", "hipoteza (pytanie)"),
       ("Czytając, wyobrażamy sobie miejsca i postaci, których nigdy nie widzieliśmy.", "argument"), ("Ruch wzmacnia serce i poprawia samopoczucie.", "argument"),
       ("Na przykład Staś Tarkowski wykazał się odwagą, ratując Nel.", "przykład"), ("Dowodem jest postać Skawińskiego z „Latarnika”.", "przykład"),
       ("Podsumowując, czytanie książek przynosi wiele korzyści.", "zakończenie (wniosek)"), ("Z powyższych argumentów wynika, że warto uprawiać sport.", "zakończenie (wniosek)")]


@reg("p_argument")
def p_argument(R, lv):
    s, a = R.choice(ARG)
    if R.random() < 0.6:
        return it("Jaki rodzaj argumentu zawiera wypowiedź: %s" % q(s), a, R.sample(sorted({b for _, b in ARG} - {a}), 3), "%s – %s." % (q(s), a))
    return inq(R, "Która wypowiedź to %s" % a, q(s), [q(x) for x, b in ARG if b != a], "%s – %s." % (q(s), a))


@reg("p_erystyka")
def p_erystyka(R, lv):
    s, a = R.choice(ERYSTYKA)
    if R.random() < 0.65:
        return it("Jaki chwyt erystyczny lub błąd w rozumowaniu zawiera wypowiedź: %s" % q(s), a, R.sample(sorted({b for _, b in ERYSTYKA} - {a}), 3), "%s – %s." % (q(s), a))
    return inq(R, "W której wypowiedzi zastosowano chwyt %s" % q(a), q(s), [q(x) for x, b in ERYSTYKA if b != a], "%s – %s." % (q(s), a))


@reg("p_forma")
def p_forma(R, lv):
    return member(R, FORMY)


@reg("e_teza")
def e_teza(R, lv):
    s, a = R.choice(TAP)
    if R.random() < 0.5:
        return inq(R, "Które zdanie w rozprawce pełni funkcję %s" % q(a), q(s), [q(x) for x, b in TAP if b != a], "%s – %s." % (q(s), a))
    return it("Czym jest w rozprawce zdanie: %s" % q(s), a, R.sample(sorted({b for _, b in TAP} - {a}), 3), "%s – %s." % (q(s), a))


tfm("p_retoryka_tf", ["Argument ma uzasadniać tezę.", "Przykład ilustruje argument.", "Argumentum ad personam atakuje osobę zamiast jej poglądów.",
                      "Hipoteza w rozprawce ma często postać pytania.", "W liście oficjalnym stosuje się zwroty grzecznościowe.", "Perswazja to przekonywanie odbiorcy za pomocą argumentów.",
                      "Pochopne uogólnienie to wniosek wyciągnięty z jednego lub kilku przypadków.", "Recenzja zawiera ocenę dzieła."],
    [("Teza to przykład z lektury.", "teza to stanowisko autora; przykład je ilustruje."), ("Argumentum ad populum odwołuje się do autorytetu naukowca.", "odwołuje się do opinii większości."),
     ("W rozprawce argumenty umieszcza się dopiero w zakończeniu.", "argumenty tworzą rozwinięcie; zakończenie zawiera wniosek."),
     ("Manipulacja polega na rzetelnym przedstawieniu wszystkich faktów.", "manipulacja ukrywa prawdziwe cele i wpływa na odbiorcę nieuczciwie."),
     ("Recenzja powinna zdradzać zakończenie filmu.", "recenzja nie powinna zdradzać zakończenia."), ("Fałszywa alternatywa pokazuje wszystkie możliwe rozwiązania.", "zawęża wybór do dwóch możliwości, choć jest ich więcej.")],
    "argumentacji i formach wypowiedzi")


# ------------------------------------------------------------------ pisownia i interpunkcja (egzamin ósmoklasisty)
_SW = [("ó", "u"), ("u", "ó"), ("rz", "ż"), ("ż", "rz"), ("ch", "h"), ("h", "ch")]


def zle(w):
    out = set()
    for a, b in _SW:
        i = w.find(a)
        while i >= 0:
            if not (a == "h" and w[max(0, i - 1):i + 1] == "ch"):
                out.add(w[:i] + b + w[i + len(a):])
            i = w.find(a, i + 1)
    out.discard(w)
    return sorted(out)


def rows3(R, goods, flip, stem, why):
    """szeregi po trzy wyrazy: jeden szereg w całości poprawny, w pozostałych po jednym błędzie"""
    xs = R.sample(goods, 12)
    good = xs[:3]
    wrong = []
    for k in range(3):
        trio = xs[3 + 3 * k:6 + 3 * k]
        j = R.randrange(3)
        f = flip(R, trio[j])
        if not f:
            return None
        trio = trio[:j] + [f] + trio[j + 1:]
        wrong.append((trio, j, xs[3 + 3 * k + j]))
    a = ", ".join(good)
    ws = [", ".join(t) for t, _, _ in wrong]
    e = "Poprawny jest szereg: %s. Błędy: %s." % (a, "; ".join("%s (poprawnie: %s)" % (t[j], g) for t, j, g in wrong))
    if why:
        e += " " + why
    return it(stem, a, ws, e)


def _flip_orto(R, w):
    v = zle(w)
    return R.choice(v) if v else None


@reg("e_pis")
def e_pis(R, lv):
    import pl_exam_words as WW
    words = WW.WORDS

    def szereg():
        return rows3(R, words, _flip_orto, "W którym szeregu wszystkie wyrazy zapisano poprawnie?",
                     "Pisownię ó, u, rz, ż, ch i h sprawdzisz, szukając wymiany w wyrazach pokrewnych (np. ó → o, rz → r).")

    def blad():
        xs = R.sample(words, 4)
        bad = zle(xs[0])
        if not bad:
            return None
        b = R.choice(bad)
        shown = [b] + xs[1:]
        R.shuffle(shown)
        return it("Który wyraz zapisano błędnie: %s?" % ", ".join(shown), b, [x for x in shown if x != b], "Błędnie: %s; poprawnie: %s." % (b, xs[0]))

    def wybor():
        w = R.choice(words)
        bad = zle(w)
        if len(bad) < 3:
            return None
        return it("Który zapis jest poprawny: %s?" % " czy ".join(sorted([w] + bad[:3])), w, R.sample(bad, 3), "Poprawnie: %s." % w)
    return pick(R, szereg, szereg, blad, wybor)


NIE_RAZEM = [("nieduży", "przymiotnik"), ("niewysoki", "przymiotnik"), ("niemiły", "przymiotnik"), ("nieładny", "przymiotnik"), ("nieprawdziwy", "przymiotnik"),
             ("niezwykły", "przymiotnik"), ("nieciekawy", "przymiotnik"), ("niegrzeczny", "przymiotnik"), ("nieuważny", "przymiotnik"), ("niezdrowy", "przymiotnik"),
             ("niedaleko", "przysłówek"), ("niechętnie", "przysłówek"), ("niewiele", "przysłówek"), ("nieźle", "przysłówek"), ("niewyraźnie", "przysłówek"), ("niedobrze", "przysłówek"),
             ("nieprawda", "rzeczownik"), ("niepokój", "rzeczownik"), ("nieporządek", "rzeczownik"), ("nieszczęście", "rzeczownik"), ("niepowodzenie", "rzeczownik"),
             ("nieuwaga", "rzeczownik"), ("niepalący", "imiesłów przymiotnikowy"), ("nieprzeczytany", "imiesłów przymiotnikowy"), ("nieumyty", "imiesłów przymiotnikowy"),
             ("niezrobiony", "imiesłów przymiotnikowy"), ("niewidzący", "imiesłów przymiotnikowy"), ("nienawidzić", "czasownik (wyjątek)"), ("niepokoić", "czasownik (wyjątek)"),
             ("niedomagać", "czasownik (wyjątek)"),
             ("nielepszy", "przymiotnik"), ("niegorszy", "przymiotnik"), ("niewiększy", "przymiotnik"), ("niewyższy", "przymiotnik"),      # od 1.01.2026 razem w każdym stopniu (RJP)
             ("nielepiej", "przysłówek"), ("nieszybciej", "przysłówek"), ("nienajgorszy", "przymiotnik")]
NIE_OSOBNO = [("nie wiem", "czasownik"), ("nie lubię", "czasownik"), ("nie mogę", "czasownik"), ("nie chcę", "czasownik"), ("nie rozumiem", "czasownik"),
              ("nie czytał", "czasownik"), ("nie widział", "czasownik"), ("nie było", "czasownik"), ("nie śpię", "czasownik"), 
              
              
              ("nie dwa", "liczebnik"), ("nie pięć", "liczebnik"), ("nie trzeci", "liczebnik"), ("nie wiedząc", "imiesłów przysłówkowy"), ("nie patrząc", "imiesłów przysłówkowy"),
              ("nie czekając", "imiesłów przysłówkowy"), ("nie zawsze", "przysłówek niepochodzący od przymiotnika"), ("nie bardzo", "przysłówek niepochodzący od przymiotnika"),
              ("nie tu", "zaimek przysłówkowy"), ("nie ja", "zaimek"), ("nie ten", "zaimek"), ("nie warto", "wyraz typu warto, można, trzeba"), ("nie można", "wyraz typu warto, można, trzeba"),
              ("nie trzeba", "wyraz typu warto, można, trzeba")]


def _flip_nie(R, w):
    return w.replace("nie ", "nie", 1) if w.startswith("nie ") else "nie " + w[3:]


@reg("e_nie")
def e_nie(R, lv):
    allw = [w for w, _ in NIE_RAZEM + NIE_OSOBNO]
    kind = dict(NIE_RAZEM + NIE_OSOBNO)

    def szereg():
        return rows3(R, allw, _flip_nie, "W którym szeregu wszystkie wyrażenia z „nie” zapisano poprawnie?",
                     "„Nie” piszemy razem z przymiotnikami, przysłówkami od przymiotników, rzeczownikami i imiesłowami przymiotnikowymi, także w stopniu wyższym i najwyższym (od 2026 roku), a osobno z czasownikami, liczebnikami i imiesłowami przysłówkowymi.")

    def zasada():
        w = R.choice(allw)
        k = kind[w]
        if "wyjątek" in k:
            return None
        razem = not w.startswith("nie ")
        k2 = R.choice(sorted({x for x in kind.values() if x != k}))
        tak, nie = ("razem", "osobno") if razem else ("osobno", "razem")
        a = "%s, bo to %s" % (tak, k)
        ws = ["%s, bo to %s" % (nie, k), "%s, bo to %s" % (tak, k2), "%s, bo to %s" % (nie, k2)]
        base = w[3:].strip()
        return it("Jak należy zapisać połączenie „nie” + %s i dlaczego?" % q(base), a, ws, "Poprawnie: %s – %s." % (q(w), a))

    def blad():
        xs = R.sample(allw, 4)
        b = _flip_nie(R, xs[0])
        shown = [b] + xs[1:]
        R.shuffle(shown)
        return it("Które wyrażenie zapisano błędnie: %s?" % ", ".join(shown), b, [x for x in shown if x != b], "Błędnie: %s; poprawnie: %s (%s)." % (b, xs[0], kind[xs[0]]))
    return pick(R, szereg, zasada, blad)


WIELKA = [("Polak", "mała: polski"), ("Niemka", ""), ("Francuz", ""), ("Boże Narodzenie", ""), ("Wielkanoc", ""), ("Nowy Rok", ""), ("Dzień Matki", ""),
          ("Warszawa", ""), ("Wisła", ""), ("Tatry", ""), ("Morze Bałtyckie", ""), ("Europa", ""), ("Ziemia (planeta)", ""), ("Ewa", ""), ("Marcin", ""),
          ("Pan Tadeusz (tytuł)", ""), ("Szanowny Panie (w liście)", ""), ("Kraków", ""), ("Mazury", ""), ("Japończyk", ""), ("Warszawiak", ""), ("Krakowianin", "")]      # mieszkańcy miast wielką literą od 2026
MALA = [("poniedziałek", ""), ("styczeń", ""), ("polski", ""), ("wtorek", ""), ("marzec", ""), ("francuski", ""), ("wiosna", ""), ("katolik", ""),
        ("japońska herbata", ""), ("dzień dobry", ""), ("polonista", ""), ("sierpień", ""), ("niedziela", ""), ("góral", ""), ("chrzest", ""), ("matematyka", ""),
        ("wigilijny", ""), ("niemiecki samochód", ""), ("lato", ""), ("europejski", "")]


def _flip_case(R, w):
    head = w.split(" (")[0]
    tail = w[len(head):]
    f = (head[0].lower() + head[1:]) if head[0].isupper() else (head[0].upper() + head[1:])
    return f + tail


@reg("e_wielka")
def e_wielka(R, lv):
    allw = [w for w, _ in WIELKA + MALA]

    def szereg():
        return rows3(R, allw, _flip_case, "W którym szeregu wszystkie wyrazy zapisano poprawnie?",
                     "Wielką literą piszemy nazwy własne, mieszkańców państw, a od 2026 roku także miast i wsi, nazwy świąt i tytuły; małą – dni, miesiące i przymiotniki od nazw własnych.")

    def blad():
        xs = R.sample(allw, 4)
        b = _flip_case(R, xs[0])
        shown = [b] + xs[1:]
        R.shuffle(shown)
        return it("Który wyraz zapisano błędnie: %s?" % ", ".join(shown), b, [x for x in shown if x != b], "Błędnie: %s; poprawnie: %s." % (b, xs[0]))
    return pick(R, szereg, blad)


ZE_M = ["Mama powiedziała", "Wiem", "Myślę", "Ola napisała", "Trener uważa", "Nauczycielka przypomniała", "Słyszałem", "Babcia twierdzi", "Wszyscy wiedzą", "Kuba zauważył"]
ZE_S = ["jutro będzie padać", "autobus się spóźni", "wycieczka się uda", "mecz zacznie się o piątej", "sklep jest już zamknięty", "kot schował się pod łóżkiem",
        "lekcje skończą się wcześniej", "w lesie rosną grzyby", "pociąg odjeżdża o ósmej", "biblioteka jest dziś czynna"]
BO = [("Zostaliśmy w domu", "padał deszcz"), ("Odwołano trening", "boisko było zalane"), ("Zamknęliśmy okno", "wiał silny wiatr"), ("Włożyłam ciepłą kurtkę", "było bardzo zimno"),
      ("Szybko wróciliśmy", "zaczęła się burza"), ("Nie poszedłem do kina", "bolała mnie głowa"), ("Zapaliliśmy lampę", "zrobiło się ciemno")]
ALE = [("Chciałem iść na spacer", "zaczęło padać"), ("Długo szukaliśmy klucza", "nie udało się go znaleźć"), ("Pociąg miał przyjechać o ósmej", "spóźnił się godzinę"),
       ("Ania lubi pływać", "dziś woli jeździć na rowerze"), ("Wstałem wcześnie", "i tak spóźniłem się do szkoły"), ("Zupa była gorąca", "szybko ją zjedliśmy")]
KTORY = [("To jest książka", "którą dostałem od babci"), ("Poznałem chłopca", "który mieszka obok"), ("Odwiedziliśmy miasto", "w którym urodził się dziadek"),
         ("Kupiłam rower", "który jest czerwony"), ("To jest pies", "którego znalazła Ola"), ("Widziałam film", "o którym wszyscy mówią")]
GDY = [("Kiedy wróciłem do domu", "wszyscy już spali"), ("Gdy zadzwonił dzwonek", "uczniowie wybiegli z klasy"), ("Jeśli będzie ładna pogoda", "pojedziemy nad jezioro"),
       ("Zanim wyjdziesz", "zamknij okno"), ("Kiedy skończysz lekcje", "pójdziemy na rower")]
I_ = [("Kupiłem chleb", "mleko"), ("Na stole leżały jabłka", "gruszki"), ("Ola czyta książkę", "słucha muzyki"), ("Wieczorem zjedliśmy kolację", "obejrzeliśmy film"),
      ("Mama upiekła ciasto", "zrobiła kompot")]


def _zdanie(R):
    k = R.choice(["ze", "bo", "ale", "ktory", "gdy", "i"])
    if k == "ze":
        m, s = R.choice(ZE_M), R.choice(ZE_S)
        return "%s, że %s." % (m, s), ["%s że %s." % (m, s), "%s że, %s." % (m, s)], "Przecinek stawiamy przed „że”, które rozpoczyna zdanie podrzędne."
    if k == "bo":
        m, s = R.choice(BO)
        c = R.choice(["bo", "ponieważ"])
        return "%s, %s %s." % (m, c, s), ["%s %s %s." % (m, c, s), "%s %s, %s." % (m, c, s)], "Przecinek stawiamy przed „%s”." % c
    if k == "ale":
        m, s = R.choice(ALE)
        c = R.choice(["ale", "lecz"]) if not s.startswith("i ") else "ale"
        return "%s, %s %s." % (m, c, s), ["%s %s %s." % (m, c, s), "%s %s, %s." % (m, c, s)], "Przed spójnikami przeciwstawnymi „ale”, „lecz” stawiamy przecinek."
    if k == "ktory":
        m, s = R.choice(KTORY)
        return "%s, %s." % (m, s), ["%s %s." % (m, s), "%s %s, %s." % (m.split(" ", 1)[0] + ",", m.split(" ", 1)[1], s)], "Zdanie podrzędne z „który” oddzielamy przecinkiem."
    if k == "gdy":
        m, s = R.choice(GDY)
        return "%s, %s." % (m, s), ["%s %s." % (m, s), "%s, %s." % (m.replace(" ", ", ", 1), s)], "Zdanie podrzędne stojące na początku oddzielamy przecinkiem od nadrzędnego."
    m, s = R.choice(I_)
    return "%s i %s." % (m, s), ["%s, i %s." % (m, s), "%s i, %s." % (m, s)], "Przed pojedynczym spójnikiem „i” łączącym części zdania nie stawiamy przecinka."


@reg("e_przecinek")
def e_przecinek(R, lv):
    def jedno():
        good, bads, why = _zdanie(R)
        g2, b2, _ = _zdanie(R)
        ws = list(dict.fromkeys(bads + [R.choice(b2)]))
        if len(ws) < 3 or good in ws or g2 == good:
            return None
        return it("Które zdanie zapisano poprawnie?", good, ws[:3], "Poprawnie: %s %s" % (good, why))

    def lista():
        xs = []
        for _ in range(4):
            g, b, why = _zdanie(R)
            xs.append((g, b, why))
        if len({x[0] for x in xs}) < 4:
            return None
        bad, why = R.choice(xs[0][1]), xs[0][2]
        shown = [bad] + [x[0] for x in xs[1:]]
        R.shuffle(shown)
        return it("W którym zdaniu jest błąd interpunkcyjny?<ol type='a'>%s</ol>" % "".join("<li>%s</li>" % s for s in shown), bad, [s for s in shown if s != bad],
                  "Błędnie: %s Poprawnie: %s %s" % (bad, xs[0][0], why))
    return pick(R, jedno, lista)


tfm("e_pisownia_tf", ["„Nie” z czasownikami piszemy osobno.", "„Nie” z przymiotnikami piszemy razem w każdym stopniu.", "Nazwy dni tygodnia piszemy małą literą.",
                      "Nazwy mieszkańców państw piszemy wielką literą.", "Przed „że” rozpoczynającym zdanie podrzędne stawiamy przecinek.",
                      "Przed pojedynczym „i” łączącym części zdania zwykle nie stawiamy przecinka.", "Ó wymienia się często na o w innych formach wyrazu.",
                      "Rz wymienia się często na r w innych formach wyrazu."],
    [("„Nie” z liczebnikami piszemy razem.", "z liczebnikami „nie” piszemy osobno."), ("Nazwy miesięcy piszemy wielką literą.", "nazwy miesięcy piszemy małą literą."),
     ("Przymiotnik „polski” piszemy wielką literą.", "przymiotniki od nazw państw piszemy małą literą."), ("Przed „ale” nie stawiamy przecinka.", "przed „ale” zawsze stawiamy przecinek."),
     ("„Nie” z imiesłowami przysłówkowymi piszemy razem.", "z imiesłowami przysłówkowymi (nie wiedząc) piszemy osobno."),
     ("Nazwy mieszkańców miast piszemy małą literą.", "od 2026 roku mieszkańców miast piszemy wielką literą (Warszawiak).")], "pisowni i interpunkcji")
