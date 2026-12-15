# -*- coding: utf-8 -*-
"""Exercices propres pour le brevet et le bac (fr_exam.py, sorte « x ») : MAKERS[nom] = fn(R, lv) → question ou None.
Calculs avec beaucoup de valeurs (physique-chimie, SVT) et questions tirées de grands tableaux (SVT, français).
Nombres à la française (fr_sci.num : virgule, espace insécable)."""
import math
from fr_sci import nq as _nq, num, it

NB = " "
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


def nq(q, ans, wrongs, unit, e, d=3):
    return _nq(q, _r(ans, d), [_r(w, d) for w in wrongs if w is not None], unit, e, d)


def u(x, unit, d=3):
    return num(x, d) + NB + unit


def tab(R, rows, fwd, back, efmt):
    """rows = [(terme, description)] ; dans les deux sens"""
    k, v = R.choice(rows)
    if R.random() < 0.5:
        w = sorted({b for a, b in rows if b != v})
        return it(fwd % k, v, R.sample(w, 3), efmt % (k, v)) if len(w) >= 3 else None
    w = sorted({a for a, b in rows if a != k})
    return it(back % v, k, R.sample(w, 3), efmt % (k, v)) if len(w) >= 3 else None


def vf(R, topic, true, false):
    if R.random() < 0.5:
        a = R.choice(true)
        return it("Quelle affirmation sur %s est exacte ?" % topic, a, R.sample(false, 3), "Exact : %s" % a)
    a = R.choice(false)
    return it("Quelle affirmation sur %s est fausse ?" % topic, a, R.sample(true, 3), "Faux : %s" % a)


G = 9.8


# ============================================================ brevet : physique-chimie
@mk("b_vitesse")
def b_vitesse(R, lv):
    k = R.choice(["v", "d", "t", "conv", "conv2"])
    if k == "v":
        d = R.choice([120, 150, 180, 240, 300, 360, 450, 540, 600, 720, 900])
        t = R.choice([1.5, 2, 2.5, 3, 4, 5, 6])
        v = d / t
        return nq("Un train parcourt %s km en %s h. Quelle est sa vitesse moyenne ?" % (num(d), num(t)), v, [d * t, t / d * 1000, v / 3.6], "km/h",
                  "v = d ÷ t = %s ÷ %s = <b>%s km/h</b>." % (num(d), num(t), num(v)))
    if k == "d":
        v = R.choice([4, 5, 12, 15, 18, 20, 25, 30, 45, 50, 60, 80, 90, 110, 130])
        t = R.choice([0.25, 0.5, 0.75, 1.5, 2, 2.5, 3])
        d = v * t
        return nq("Un véhicule roule à %s km/h pendant %s h. Quelle distance parcourt-il ?" % (num(v), num(t)), d, [v / t, d * 60, v + t], "km",
                  "d = v × t = %s × %s = <b>%s km</b>." % (num(v), num(t), num(d)))
    if k == "t":
        v = R.choice([2, 3, 5, 8, 10, 12, 20, 25, 40])
        d = R.choice([100, 200, 400, 600, 800, 1000, 1500, 3000, 5000])
        t = d / v
        return nq("Un coureur parcourt %s m à %s m/s. Combien de temps met-il ?" % (num(d), num(v)), t, [d * v, v / d, t / 60], "s",
                  "t = d ÷ v = %s ÷ %s = <b>%s s</b>." % (num(d), num(v), num(t)))
    if k == "conv":
        v = R.choice([18, 36, 54, 72, 90, 108, 126, 144, 180, 7.2, 3.6, 10.8, 28.8, 43.2])
        return nq("Convertis %s km/h en m/s." % num(v), v / 3.6, [v * 3.6, v / 60, v * 1000 / 60], "m/s",
                  "On divise par 3,6 : %s ÷ 3,6 = <b>%s m/s</b>." % (num(v), num(v / 3.6)))
    v = R.choice([2, 5, 10, 12, 15, 20, 25, 30, 40, 50, 1.5, 0.5, 7, 8])
    return nq("Convertis %s m/s en km/h." % num(v), v * 3.6, [v / 3.6, v * 60, v * 1000], "km/h",
              "On multiplie par 3,6 : %s × 3,6 = <b>%s km/h</b>." % (num(v), num(v * 3.6)))


ASTRES = [("la Terre", 9.8), ("la Lune", 1.6), ("Mars", 3.7), ("Jupiter", 24.8), ("Vénus", 8.9)]


@mk("b_poids")
def b_poids(R, lv):
    a, g = R.choice(ASTRES)
    m = R.choice([0.5, 2, 5, 12, 25, 40, 55, 60, 65, 70, 80, 90, 120, 150, 250, 1000])
    if R.random() < 0.6:
        P = m * g
        return nq("Quel est le poids d’un objet de masse %s kg sur %s (g = %s N/kg) ?" % (num(m), a, num(g)), P, [m, m / g, P * 10 if g < 5 else P / 10], "N",
                  "P = m × g = %s × %s = <b>%s N</b>. La masse ne change pas, le poids dépend de l’astre." % (num(m), num(g), num(P)))
    P = m * g
    return nq("Sur %s (g = %s N/kg), un objet pèse %s N. Quelle est sa masse ?" % (a, num(g), num(P)), m, [P * g, P, m * 10 if m < 100 else m / 10], "kg",
              "m = P ÷ g = %s ÷ %s = <b>%s kg</b>." % (num(P), num(g), num(m)))


MAT = [("eau", 1.0), ("huile", 0.92), ("glace", 0.92), ("aluminium", 2.7), ("fer", 7.87), ("cuivre", 8.96), ("or", 19.3), ("éthanol", 0.79), ("plomb", 11.3)]


@mk("b_masse_vol")
def b_masse_vol(R, lv):
    k = R.choice(["rho", "m", "flotte"])
    if k == "rho":
        mat, r = R.choice(MAT)
        V = R.choice([10, 20, 25, 40, 50, 80, 100, 150, 200, 250, 500])
        m = r * V
        return nq("Un échantillon a une masse de %s g pour un volume de %s cm³. Quelle est sa masse volumique ?" % (num(m), num(V)), r, [V / m, m * V, m - V], "g/cm³",
                  "ρ = m ÷ V = %s ÷ %s = <b>%s g/cm³</b> (c’est la masse volumique du matériau : %s)." % (num(m), num(V), num(r), mat))
    if k == "m":
        mat, r = R.choice(MAT)
        V = R.choice([2, 5, 10, 20, 30, 50, 75, 100, 250])
        m = r * V
        return nq("Quelle est la masse de %s cm³ de %s (ρ = %s g/cm³) ?" % (num(V), mat, num(r)), m, [V / r, r / V, V + r], "g",
                  "m = ρ × V = %s × %s = <b>%s g</b>." % (num(r), num(V), num(m)))
    mat, r = R.choice([x for x in MAT if x[0] != "eau"])
    ans = "il flotte" if r < 1 else "il coule"
    return it("Un objet en %s (ρ = %s g/cm³) est posé sur l’eau (ρ = 1 g/cm³). Que se passe-t-il ?" % (mat, num(r)), ans,
              ["il coule" if r < 1 else "il flotte", "il se dissout", "il reste à mi-hauteur"],
              "%s : ρ %s 1 g/cm³, donc <b>%s</b>." % (mat.capitalize(), "&lt;" if r < 1 else "&gt;", ans))


@mk("b_elec")
def b_elec(R, lv):
    k = R.choice(["U", "I", "R", "P", "E", "cout", "serie", "deriv"])
    if k in ("U", "I", "R"):
        Rr = R.choice([10, 20, 22, 47, 50, 68, 100, 150, 220, 330, 470, 1000])
        I = R.choice([0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.5])
        U = Rr * I
        if k == "U":
            return nq("Une résistance de %s Ω est traversée par un courant de %s A. Quelle est la tension à ses bornes ?" % (num(Rr), num(I)), U, [Rr / I, I / Rr, Rr + I], "V",
                      "Loi d’Ohm : U = R × I = %s × %s = <b>%s V</b>." % (num(Rr), num(I), num(U)))
        if k == "I":
            return nq("Une tension de %s V est appliquée à une résistance de %s Ω. Quelle est l’intensité du courant ?" % (num(U), num(Rr)), I, [U * Rr, Rr / U, U - Rr], "A",
                      "I = U ÷ R = %s ÷ %s = <b>%s A</b>." % (num(U), num(Rr), num(I)))
        return nq("Une tension de %s V fait circuler un courant de %s A dans un dipôle ohmique. Quelle est sa résistance ?" % (num(U), num(I)), Rr, [U * I, I / U, U + I], "Ω",
                  "R = U ÷ I = %s ÷ %s = <b>%s Ω</b>." % (num(U), num(I), num(Rr)))
    if k == "P":
        U = R.choice([4.5, 6, 12, 24, 230])
        I = R.choice([0.2, 0.5, 1, 1.5, 2, 3, 5, 8, 10])
        P = U * I
        return nq("Un appareil alimenté sous %s V est traversé par un courant de %s A. Quelle est sa puissance ?" % (num(U), num(I)), P, [U / I, I / U, U + I], "W",
                  "P = U × I = %s × %s = <b>%s W</b>." % (num(U), num(I), num(P)))
    if k == "E":
        P = R.choice([60, 100, 500, 800, 1000, 1200, 1500, 2000, 2500, 3000])
        t = R.choice([0.5, 1, 1.5, 2, 3, 4, 5])
        E = P * t / 1000
        return nq("Un appareil de %s W fonctionne pendant %s h. Quelle énergie consomme-t-il ?" % (num(P), num(t)), E, [P * t, P / t / 1000, E * 3600], "kWh",
                  "E = P × t = %s kW × %s h = <b>%s kWh</b>." % (num(P / 1000), num(t), num(E)))
    if k == "cout":
        P = R.choice([1000, 1500, 2000, 2500, 3000])
        t = R.choice([1, 2, 3, 4, 5])
        pr = R.choice([0.2, 0.25])
        c = P / 1000 * t * pr
        return nq("Un radiateur de %s W fonctionne %s h. Le kWh coûte %s €. Quel est le coût ?" % (num(P), num(t), num(pr)), c, [P * t * pr, P / 1000 * pr, c * 10], "€",
                  "E = %s kW × %s h = %s kWh ; coût = %s × %s = <b>%s €</b>." % (num(P / 1000), num(t), num(P / 1000 * t), num(P / 1000 * t), num(pr), num(c)))
    if k == "serie":
        U1, U2 = R.choice([1.5, 2, 2.5, 3, 4, 4.5]), R.choice([1, 1.5, 2, 3, 3.5, 5])
        return nq("Deux lampes sont en série. U₁ = %s V et U₂ = %s V. Quelle est la tension aux bornes du générateur ?" % (num(U1), num(U2)), U1 + U2, [abs(U1 - U2), U1 * U2, max(U1, U2)], "V",
                  "Loi d’additivité des tensions en série : U = U₁ + U₂ = <b>%s V</b>." % num(U1 + U2))
    I1, I2 = R.choice([0.1, 0.15, 0.2, 0.25, 0.3]), R.choice([0.05, 0.1, 0.2, 0.35, 0.4])
    return nq("Deux lampes sont en dérivation. I₁ = %s A et I₂ = %s A. Quelle est l’intensité dans la branche principale ?" % (num(I1), num(I2)), I1 + I2, [abs(I1 - I2), I1 * I2, max(I1, I2)], "A",
              "Loi des nœuds : I = I₁ + I₂ = <b>%s A</b>." % num(I1 + I2))


@mk("b_energie")
def b_energie(R, lv):
    k = R.choice(["ec", "ec2", "ep", "double"])
    if k == "ec":
        m = R.choice([0.5, 1, 2, 5, 50, 60, 70, 80, 1000, 1200, 1500])
        v = R.choice([2, 3, 4, 5, 10, 12, 15, 20, 25, 30])
        E = 0.5 * m * v * v
        return nq("Quelle est l’énergie cinétique d’un objet de %s kg qui se déplace à %s m/s ?" % (num(m), num(v)), E, [m * v, m * v * v, 0.5 * m * v], "J",
                  "Ec = ½ × m × v² = 0,5 × %s × %s² = <b>%s J</b>." % (num(m), num(v), num(E)))
    if k == "ec2":
        m = R.choice([2, 8, 50, 100, 1000])
        E = R.choice([100, 400, 900, 1600, 2500, 3600, 10000])
        v = math.sqrt(2 * E / m)
        if abs(v - round(v, 1)) > 1e-9:
            return None
        return nq("Un objet de %s kg possède une énergie cinétique de %s J. Quelle est sa vitesse ?" % (num(m), num(E)), v, [2 * E / m, E / m, math.sqrt(E / m)], "m/s",
                  "v = √(2 Ec ÷ m) = √(2 × %s ÷ %s) = <b>%s m/s</b>." % (num(E), num(m), num(v)))
    if k == "ep":
        m = R.choice([0.2, 0.5, 1, 2, 5, 10, 50, 60])
        h = R.choice([1, 2, 3, 5, 10, 15, 20, 30])
        Ep = m * G * h
        return nq("Quelle est l’énergie de position d’un objet de %s kg placé à %s m de hauteur (g = 9,8 N/kg) ?" % (num(m), num(h)), Ep, [m * h, m * G, Ep / 2], "J",
                  "Ep = m × g × h = %s × 9,8 × %s = <b>%s J</b>." % (num(m), num(h), num(Ep)))
    f = R.choice([2, 3, 4])
    return it("La vitesse d’une voiture est multipliée par %d. Par combien est multipliée son énergie cinétique ?" % f, "par %d" % (f * f),
              ["par %d" % f, "par %d" % (2 * f), "par %d" % (f * f * f)], "Ec dépend de v² : %d² = <b>%d</b>." % (f, f * f))


ATOMES = [("hydrogène", "H", 1, 1), ("carbone", "C", 6, 12), ("azote", "N", 7, 14), ("oxygène", "O", 8, 16), ("sodium", "Na", 11, 23),
          ("magnésium", "Mg", 12, 24), ("aluminium", "Al", 13, 27), ("soufre", "S", 16, 32), ("chlore", "Cl", 17, 35), ("calcium", "Ca", 20, 40),
          ("fer", "Fe", 26, 56), ("cuivre", "Cu", 29, 63), ("zinc", "Zn", 30, 65), ("fluor", "F", 9, 19), ("potassium", "K", 19, 39)]
IONS = [("Na⁺", 11, 1), ("Mg²⁺", 12, 2), ("Al³⁺", 13, 3), ("Ca²⁺", 20, 2), ("K⁺", 19, 1), ("Cl⁻", 17, -1), ("F⁻", 9, -1), ("O²⁻", 8, -2),
        ("S²⁻", 16, -2), ("Cu²⁺", 29, 2), ("Fe²⁺", 26, 2), ("Fe³⁺", 26, 3), ("Zn²⁺", 30, 2)]


@mk("b_atome")
def b_atome(R, lv):
    k = R.choice(["p", "n", "e", "ion", "ion2"])
    nom, s, Z, A = R.choice(ATOMES)
    if k == "p":
        return nq("Le noyau de l’atome de %s (%s) contient %d nucléons et %d neutrons. Combien de protons contient-il ?" % (nom, s, A, A - Z), Z, [A, A - Z, A + Z], "",
                  "Protons = nucléons − neutrons = %d − %d = <b>%d</b>." % (A, A - Z, Z))
    if k == "n":
        return nq("L’atome de %s possède %d protons et %d nucléons. Combien de neutrons contient son noyau ?" % (nom, Z, A), A - Z, [A, Z, A + Z], "",
                  "Neutrons = A − Z = %d − %d = <b>%d</b>." % (A, Z, A - Z))
    if k == "e":
        return nq("L’atome de %s a pour numéro atomique Z = %d. Combien d’électrons possède-t-il ?" % (nom, Z), Z, [A, A - Z, Z + 1], "",
                  "Un atome est électriquement neutre : autant d’électrons que de protons, soit <b>%d</b>." % Z)
    ion, Zi, q = R.choice(IONS)
    e = Zi - q
    if k == "ion":
        return nq("L’ion %s provient d’un atome de numéro atomique %d. Combien d’électrons possède-t-il ?" % (ion, Zi), e, [Zi, Zi + q, Zi + abs(q) if q > 0 else Zi - abs(q)], "",
                  "%s : %s %d électron%s, donc %d − (%+d) = <b>%d électrons</b>." % (ion, "l’atome a perdu" if q > 0 else "l’atome a gagné", abs(q), "s" if abs(q) > 1 else "", Zi, q, e))
    ans = "un cation (ion positif)" if q > 0 else "un anion (ion négatif)"
    return it("L’ion %s est-il un cation ou un anion, et pourquoi ?" % ion, ans + ", car l’atome a %s des électrons" % ("perdu" if q > 0 else "gagné"),
              [("un anion (ion négatif)" if q > 0 else "un cation (ion positif)") + ", car l’atome a %s des électrons" % ("perdu" if q > 0 else "gagné"),
               ans + ", car l’atome a %s des électrons" % ("gagné" if q > 0 else "perdu"), ans + ", car l’atome a %s des protons" % ("perdu" if q > 0 else "gagné")],
              "%s porte une charge %s : <b>%s</b>." % (ion, "positive" if q > 0 else "négative", ans))


SOL = [("le jus de citron", 2), ("le vinaigre", 3), ("le soda", 3), ("le jus d’orange", 4), ("le café", 5), ("l’eau de pluie", 5.6), ("le lait", 6.5),
       ("l’eau pure", 7), ("le sang", 7.4), ("l’eau de mer", 8), ("le bicarbonate de soude dissous", 8.5), ("le savon", 10), ("l’ammoniaque", 11),
       ("l’eau de Javel", 12), ("le déboucheur", 13), ("l’acide chlorhydrique dilué", 1)]


@mk("b_ph")
def b_ph(R, lv):
    k = R.choice(["nature", "nature", "dil", "ions"])
    if k == "nature":
        s, p = R.choice(SOL)
        ans = "acide" if p < 7 else "neutre" if p == 7 else "basique"
        return it("Le pH de %s vaut environ %s. Cette solution est :" % (s, num(p)), ans, [x for x in ["acide", "neutre", "basique", "salée"] if x != ans],
                  "pH %s 7 : solution <b>%s</b>." % ("&lt;" if p < 7 else "=" if p == 7 else "&gt;", ans))
    if k == "dil":
        s, p = R.choice([x for x in SOL if x[1] != 7])
        ans = "il augmente et se rapproche de 7" if p < 7 else "il diminue et se rapproche de 7"
        return it("On dilue %s avec beaucoup d’eau. Comment évolue son pH ?" % s, ans,
                  ["il diminue et se rapproche de 0" if p < 7 else "il augmente et se rapproche de 14", "il reste identique", "il devient égal à 0"],
                  "Diluer rapproche le pH de 7 : <b>%s</b>." % ans)
    p = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13])
    ans = "plus d’ions H⁺ que d’ions HO⁻" if p < 7 else "plus d’ions HO⁻ que d’ions H⁺"
    return it("Une solution a un pH de %d. Que contient-elle ?" % p, ans,
              ["plus d’ions HO⁻ que d’ions H⁺" if p < 7 else "plus d’ions H⁺ que d’ions HO⁻", "autant d’ions H⁺ que d’ions HO⁻", "aucun ion"],
              "pH %s 7 : <b>%s</b>." % ("&lt;" if p < 7 else "&gt;", ans))


@mk("b_ondes")
def b_ondes(R, lv):
    k = R.choice(["echo", "orage", "lum", "lum2", "audible"])
    if k == "echo":
        t = R.choice([0.2, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 2])
        d = 340 * t / 2
        return nq("Un son revient en écho après %s s (vitesse du son : 340 m/s). À quelle distance se trouve la paroi ?" % num(t), d, [340 * t, 340 / t, d / 2], "m",
                  "Le son fait l’aller-retour : d = 340 × %s ÷ 2 = <b>%s m</b>." % (num(t), num(d)))
    if k == "orage":
        t = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
        d = 340 * t
        return nq("On entend le tonnerre %d s après avoir vu l’éclair (son : 340 m/s). À quelle distance est l’orage ?" % t, d, [340 / t, d / 2, 300000 * t], "m",
                  "La lumière arrive presque instantanément : d = 340 × %d = <b>%s m</b>." % (t, num(d)))
    if k == "lum":
        d, astre = R.choice([(150e6, "le Soleil"), (384000, "la Lune"), (228e6, "Mars"), (778e6, "Jupiter")])
        t = d / 300000
        return nq("La distance de la Terre à %s est d’environ %s km. Combien de temps met la lumière (300 000 km/s) pour la parcourir ?" % (astre, num(d)), t, [d * 300000, 300000 / d, t / 60], "s",
                  "t = d ÷ c = %s ÷ 300 000 = <b>%s s</b>." % (num(d), num(t)))
    if k == "lum2":
        n = R.choice([1, 2, 4, 8, 10, 25])
        d = n * 9.46e12
        return nq("Une étoile est à %d année%s-lumière. Quelle est sa distance en km (1 al ≈ 9,46 × 10¹² km) ?" % (n, "s" if n > 1 else ""), d, [9.46e12 / n, n * 3e5, d * 365], "km",
                  "%d × 9,46 × 10¹² = <b>%s km</b>. L’année-lumière est une distance, pas une durée." % (n, num(d)))
    f = R.choice([5, 10, 15, 25000, 30000, 40000, 50, 440, 1000, 5000, 15000])
    ans = "un infrason" if f < 20 else "un ultrason" if f > 20000 else "un son audible par l’oreille humaine"
    return it("Un son a une fréquence de %s Hz. Il s’agit de :" % num(f), ans,
              [x for x in ["un infrason", "un ultrason", "un son audible par l’oreille humaine", "une onde lumineuse"] if x != ans],
              "L’oreille humaine entend de 20 Hz à 20 000 Hz : %s Hz → <b>%s</b>." % (num(f), ans))


# ============================================================ SVT (brevet)
ORG = [("estomac", "brasse les aliments et commence la digestion des protéines"), ("intestin grêle", "absorbe les nutriments vers le sang"),
       ("gros intestin", "réabsorbe l’eau et forme les selles"), ("foie", "produit la bile et stocke le glycogène"),
       ("pancréas", "produit des enzymes digestives et l’insuline"), ("poumons", "assurent les échanges de dioxygène et de dioxyde de carbone"),
       ("cœur", "propulse le sang dans les vaisseaux"), ("reins", "filtrent le sang et produisent l’urine"),
       ("globules rouges", "transportent le dioxygène"), ("globules blancs", "défendent l’organisme contre les microbes"),
       ("plaquettes", "participent à la coagulation du sang"), ("artères", "transportent le sang du cœur vers les organes"),
       ("veines", "ramènent le sang des organes vers le cœur"), ("capillaires", "permettent les échanges entre le sang et les cellules"),
       ("moelle épinière", "transmet les messages nerveux et commande les réflexes"), ("cerveau", "reçoit les messages sensitifs et élabore les messages moteurs"),
       ("anticorps", "se fixent sur les antigènes et neutralisent les microbes"), ("phagocytes", "ingèrent et digèrent les microbes"),
       ("lymphocytes T", "détruisent les cellules infectées"), ("lymphocytes B", "produisent les anticorps"),
       ("ovaires", "produisent les ovules et des hormones"), ("testicules", "produisent les spermatozoïdes et la testostérone"),
       ("utérus", "accueille et nourrit l’embryon"), ("placenta", "assure les échanges entre la mère et le fœtus")]
SVT_T = ["Un vaccin permet à l’organisme de fabriquer des lymphocytes mémoire.", "Les antibiotiques agissent sur les bactéries mais pas sur les virus.",
         "Chaque cellule humaine contient 23 paires de chromosomes.", "Les gamètes ne contiennent qu’un chromosome de chaque paire.",
         "Un gène peut exister sous plusieurs versions appelées allèles.", "La fécondation rétablit le nombre de chromosomes de l’espèce.",
         "Le sang circule dans un circuit fermé de vaisseaux.", "La digestion transforme les aliments en nutriments.",
         "Les séismes se produisent surtout aux limites des plaques.", "La sélection naturelle favorise les individus les mieux adaptés à leur milieu.",
         "L’effet de serre est renforcé par l’augmentation du CO₂ dans l’atmosphère.", "Un réflexe met en jeu la moelle épinière sans passer par le cerveau.",
         "Les plantes chlorophylliennes produisent de la matière organique à partir de la lumière.", "La puberté est déclenchée par des hormones."]
SVT_F = ["Un vaccin contient des anticorps déjà fabriqués.", "Les antibiotiques détruisent les virus.", "Chaque cellule humaine contient 23 chromosomes.",
         "Les gamètes contiennent deux chromosomes de chaque paire.", "Un allèle est un chromosome entier.", "La fécondation divise par deux le nombre de chromosomes.",
         "Le sang sort des vaisseaux pour circuler entre les organes.", "Les nutriments sont produits dans les poumons.",
         "Les séismes se produisent seulement au centre des plaques.", "Un individu se transforme volontairement pour s’adapter à son milieu.",
         "Le CO₂ diminue l’effet de serre.", "Tout réflexe est une action volontaire décidée par le cerveau.",
         "Les plantes fabriquent leur matière organique à partir du sol uniquement.", "La puberté est déclenchée par la digestion."]


@mk("b_svt")
def b_svt(R, lv):
    if R.random() < 0.6:
        return tab(R, ORG, "Quel est le rôle de cet élément du corps humain : %s ?", "Quel élément du corps humain %s ?", "%s : %s.")
    return vf(R, "le corps humain et le vivant", SVT_T, SVT_F)


@mk("b_genetique")
def b_genetique(R, lv):
    k = R.choice(["chrom", "chrom", "allele", "sexe"])
    if k == "chrom":
        esp, n = R.choice([("l’être humain", 46), ("le chien", 78), ("le chat", 38), ("le cheval", 64), ("le chimpanzé", 48), ("le maïs", 20),
                           ("la drosophile", 8), ("le blé tendre", 42), ("la souris", 40), ("le poulet", 78), ("la tomate", 24), ("le riz", 24)])
        if R.random() < 0.5:
            return nq("Une cellule de %s contient %d chromosomes. Combien en contient un gamète ?" % (esp, n), n // 2, [n, n * 2, n // 4 if n % 4 == 0 else n - 1], "",
                      "Un gamète contient un chromosome de chaque paire : %d ÷ 2 = <b>%d</b>." % (n, n // 2))
        return nq("Un gamète de %s contient %d chromosomes. Combien en contient la cellule-œuf après la fécondation ?" % (esp, n // 2), n, [n // 2, n * 2, n + 1], "",
                  "La fécondation réunit deux gamètes : %d + %d = <b>%d</b>." % (n // 2, n // 2, n))
    if k == "sexe":
        a = R.choice(["XX", "XY"])
        return it("Quelle est la paire de chromosomes sexuels d’%s ?" % ("une femme" if a == "XX" else "un homme"), a, ["XY" if a == "XX" else "XX", "YY", "X seul"],
                  "%s : <b>%s</b>. L’ovule porte toujours X, le spermatozoïde porte X ou Y." % ("Femme" if a == "XX" else "Homme", a))
    car, dom, rec = R.choice([("la couleur des yeux", "marron", "bleu"), ("la forme du lobe de l’oreille", "décollé", "attaché"),
                              ("le groupe sanguin", "A", "O"), ("la couleur des pois", "jaune", "vert"), ("la couleur du pelage", "noir", "blanc")])
    return it("Un individu possède un allèle « %s » et un allèle « %s » pour %s. L’allèle %s est dominant. Quel caractère présente-t-il ?" % (dom, rec, car, dom),
              dom, [rec, "un mélange des deux", "aucun des deux"], "Avec un allèle dominant, c’est le caractère <b>%s</b> qui s’exprime." % dom)


# ============================================================ bac : physique-chimie
MOL = [("eau H₂O", 18), ("dioxyde de carbone CO₂", 44), ("glucose C₆H₁₂O₆", 180), ("éthanol C₂H₆O", 46), ("chlorure de sodium NaCl", 58.5),
       ("méthane CH₄", 16), ("acide éthanoïque C₂H₄O₂", 60), ("saccharose C₁₂H₂₂O₁₁", 342), ("dioxygène O₂", 32), ("ammoniac NH₃", 17)]


@mk("p_quantite")
def p_quantite(R, lv):
    k = R.choice(["n", "m", "c", "cm", "dil", "dilV"])
    nom, M = R.choice(MOL)
    if k == "n":
        m = R.choice([1.8, 3.6, 4.4, 9, 18, 36, 46, 90, 117, 180, 342, 5, 10, 25, 50])
        n = m / M
        return nq("Quelle quantité de matière contient %s g de %s (M = %s g/mol) ?" % (num(m), nom, num(M)), n, [m * M, M / m, n * 1000], "mol",
                  "n = m ÷ M = %s ÷ %s = <b>%s mol</b>." % (num(m), num(M), num(n)))
    if k == "m":
        n = R.choice([0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1.5, 2, 3])
        m = n * M
        return nq("Quelle masse de %s (M = %s g/mol) faut-il peser pour obtenir %s mol ?" % (nom, num(M), num(n)), m, [n / M, M / n, m / 10], "g",
                  "m = n × M = %s × %s = <b>%s g</b>." % (num(n), num(M), num(m)))
    if k == "c":
        n = R.choice([0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1])
        V = R.choice([0.05, 0.1, 0.2, 0.25, 0.5, 1])
        c = n / V
        return nq("On dissout %s mol de soluté dans %s L de solution. Quelle est la concentration en quantité de matière ?" % (num(n), num(V)), c, [n * V, V / n, c / 1000], "mol/L",
                  "c = n ÷ V = %s ÷ %s = <b>%s mol/L</b>." % (num(n), num(V), num(c)))
    if k == "cm":
        m = R.choice([0.5, 1, 2, 2.5, 5, 10, 15, 20])
        V = R.choice([0.05, 0.1, 0.2, 0.25, 0.5])
        cm = m / V
        return nq("On dissout %s g de sucre dans de l’eau pour obtenir %s L de solution. Quelle est la concentration en masse ?" % (num(m), num(V)), cm, [m * V, V / m, cm / 1000], "g/L",
                  "Cm = m ÷ V = %s ÷ %s = <b>%s g/L</b>." % (num(m), num(V), num(cm)))
    c0 = R.choice([0.1, 0.2, 0.5, 1, 2])
    f = R.choice([2, 4, 5, 10, 20, 50])
    V1 = R.choice([50, 100, 200, 250, 500])
    if k == "dil":
        return nq("On dilue %d fois une solution de concentration %s mol/L. Quelle est la concentration de la solution fille ?" % (f, num(c0)), c0 / f, [c0 * f, c0 - f / 100, c0 / f / 10], "mol/L",
                  "c = c₀ ÷ F = %s ÷ %d = <b>%s mol/L</b>." % (num(c0), f, num(c0 / f)))
    return nq("On veut préparer %d mL de solution diluée %d fois. Quel volume de solution mère faut-il prélever ?" % (V1, f), V1 / f, [V1 * f, V1 - f, f], "mL",
              "V₀ = V ÷ F = %d ÷ %d = <b>%s mL</b>." % (V1, f, num(V1 / f)))


@mk("p_acide")
def p_acide(R, lv):
    k = R.choice(["ph", "h", "pka", "pka2"])
    if k == "ph":
        a = R.choice([1, 2, 5])
        e = R.randint(1, 5)
        c = a * 10 ** -e
        ph = -math.log10(c)
        return nq("[H₃O⁺] = %s mol/L. Quel est le pH de la solution (arrondi au dixième) ?" % num(c), round(ph, 1), [round(-ph, 1), e, round(14 - ph, 1)], "",
                  "pH = −log[H₃O⁺] = −log(%s) ≈ <b>%s</b>." % (num(c), num(round(ph, 1))), d=3)
    if k == "h":
        ph = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12])
        return it("Une solution a un pH de %d. Que vaut [H₃O⁺] ?" % ph, "10⁻%s mol/L" % str(ph).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")),
                  ["10%s mol/L" % str(ph).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), "%d mol/L" % ph,
                   "10⁻%s mol/L" % str(14 - ph).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))],
                  "[H₃O⁺] = 10^(−pH) = <b>10⁻%d mol/L</b>." % ph)
    acide, pka = R.choice([("acide éthanoïque / ion éthanoate", 4.8), ("ion ammonium / ammoniac", 9.2), ("acide méthanoïque / ion méthanoate", 3.8),
                           ("acide benzoïque / ion benzoate", 4.2), ("acide hypochloreux / ion hypochlorite", 7.5), ("dioxyde de carbone dissous / ion hydrogénocarbonate", 6.4)])
    ph = R.choice([pka - 2, pka - 1, pka + 1, pka + 2, pka - 1.5, pka + 1.5])
    ans = "la forme acide" if ph < pka else "la forme basique"
    if k == "pka":
        return it("Couple %s (pKa = %s). À pH = %s, quelle espèce prédomine ?" % (acide, num(pka), num(ph)), ans,
                  ["la forme basique" if ph < pka else "la forme acide", "les deux à parts égales", "aucune des deux"],
                  "pH %s pKa : <b>%s</b> prédomine." % ("&lt;" if ph < pka else "&gt;", ans))
    return it("Couple %s (pKa = %s). À quel pH les formes acide et basique sont-elles en quantités égales ?" % (acide, num(pka)), "pH = %s" % num(pka),
              ["pH = 7", "pH = %s" % num(14 - pka), "pH = %s" % num(pka + 1)], "À pH = pKa, [A⁻] = [AH] : <b>pH = %s</b>." % num(pka))


@mk("p_meca")
def p_meca(R, lv):
    k = R.choice(["a", "F", "chute", "chute_v", "W", "kepler", "travail0"])
    if k == "a":
        m = R.choice([2, 5, 10, 50, 80, 500, 1000, 1200, 1500])
        F = R.choice([10, 20, 50, 100, 400, 1000, 2000, 3000, 6000])
        a = F / m
        return nq("Une force résultante de %s N s’exerce sur un corps de %s kg. Quelle est son accélération ?" % (num(F), num(m)), a, [F * m, m / F, a * G], "m/s²",
                  "Deuxième loi de Newton : a = ΣF ÷ m = %s ÷ %s = <b>%s m/s²</b>." % (num(F), num(m), num(a)))
    if k == "F":
        m = R.choice([0.5, 2, 5, 60, 80, 1000, 1500])
        a = R.choice([0.5, 1, 1.5, 2, 3, 4, 5])
        return nq("Quelle force résultante faut-il pour donner à un corps de %s kg une accélération de %s m/s² ?" % (num(m), num(a)), m * a, [m / a, a / m, m * a * G], "N",
                  "ΣF = m × a = %s × %s = <b>%s N</b>." % (num(m), num(a), num(m * a)))
    if k == "chute":
        t = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
        h = 0.5 * G * t * t
        return nq("Un objet est lâché sans vitesse initiale. Quelle hauteur a-t-il parcourue après %s s de chute libre (g = 9,8 m/s²) ?" % num(t), h, [G * t, G * t * t, 0.5 * G * t], "m",
                  "z = ½ g t² = 0,5 × 9,8 × %s² = <b>%s m</b>." % (num(t), num(h)))
    if k == "chute_v":
        t = R.choice([0.5, 1, 1.5, 2, 2.5, 3, 4])
        return nq("Un objet est lâché sans vitesse initiale. Quelle est sa vitesse après %s s de chute libre (g = 9,8 m/s²) ?" % num(t), G * t, [0.5 * G * t * t, G / t, 0.5 * G * t], "m/s",
                  "v = g × t = 9,8 × %s = <b>%s m/s</b>." % (num(t), num(G * t)))
    if k in ("W", "travail0"):
        F = R.choice([10, 20, 50, 100, 200, 500])
        d = R.choice([2, 5, 10, 20, 50])
        a = R.choice([0, 30, 45, 60]) if k == "W" else 90
        W = F * d * math.cos(math.radians(a))
        if k == "travail0":
            return it("Une force de %d N est perpendiculaire au déplacement de %d m. Que vaut son travail ?" % (F, d), "0 J", ["%d J" % (F * d), "%d J" % (F + d), "%s J" % num(F * d / 2)],
                      "W = F × d × cos 90° = <b>0 J</b> : une force perpendiculaire au déplacement ne travaille pas.")
        return nq("Une force de %d N fait un angle de %d° avec un déplacement de %d m. Quel est son travail ?" % (F, a, d), W, [F * d * math.sin(math.radians(a)) if a else F + d, F * d / math.cos(math.radians(a)) if a else F * d * 2, F / d], "J",
                  "W = F × d × cos α = %d × %d × cos %d° = <b>%s J</b>." % (F, d, a, num(W)))
    T1 = R.choice([8, 27, 64, 125])
    a1 = round(T1 ** (2 / 3))
    return nq("D’après la troisième loi de Kepler (T² ÷ a³ constant ; Terre : 1 an, 1 ua), à quelle distance du Soleil tourne une planète de période %d ans ?" % T1,
              a1, [T1, T1 ** 2, T1 / 2], "ua", "a³ = T² = %d, donc a = <b>%d ua</b>." % (T1 * T1, a1))


@mk("p_energie")
def p_energie(R, lv):
    k = R.choice(["Q", "Q", "rend", "rc", "demivie", "demivie2", "em"])
    if k == "Q":
        m = R.choice([0.2, 0.5, 1, 1.5, 2, 5, 10])
        dT = R.choice([5, 10, 20, 25, 30, 50, 60, 80])
        c = 4180
        Q = m * c * dT
        return nq("Quelle énergie faut-il pour élever de %d °C la température de %s kg d’eau (c = 4 180 J·kg⁻¹·°C⁻¹) ?" % (dT, num(m)), Q, [m * dT, c * dT, Q / 1000], "J",
                  "Q = m × c × ΔT = %s × 4 180 × %d = <b>%s J</b>." % (num(m), dT, num(Q)))
    if k == "rend":
        Pa = R.choice([100, 200, 500, 800, 1000, 1500, 2000])
        r = R.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.75, 0.8, 0.9])
        Pu = Pa * r
        return nq("Un moteur reçoit %s W et fournit %s W de puissance utile. Quel est son rendement (en %%) ?" % (num(Pa), num(Pu)), r * 100, [Pa / Pu * 100, (1 - r) * 100, r], "%",
                  "η = Pu ÷ Pa = %s ÷ %s = %s, soit <b>%s %%</b>." % (num(Pu), num(Pa), num(r), num(r * 100)))
    if k == "rc":
        Rr = R.choice([100, 220, 470, 1000, 2200, 4700, 10000])
        C = R.choice([1e-6, 2.2e-6, 4.7e-6, 10e-6, 100e-6, 470e-6])
        tau = Rr * C
        return nq("Un circuit RC a R = %s Ω et C = %s F. Que vaut la constante de temps τ ?" % (num(Rr), num(C)), tau, [Rr / C, C / Rr, 5 * tau], "s",
                  "τ = R × C = %s × %s = <b>%s s</b>. Le condensateur est chargé à 63 %% au bout de τ." % (num(Rr), num(C), num(tau)))
    if k in ("demivie", "demivie2"):
        T = R.choice([2, 5, 8, 12, 30, 5730])
        n = R.choice([1, 2, 3, 4, 5])
        N0 = R.choice([800, 1000, 1600, 3200, 6400, 10000, 2000])
        unit = "jours" if T < 100 else "ans"
        if k == "demivie":
            N = N0 / 2 ** n
            return nq("Un échantillon contient %s noyaux radioactifs de demi-vie %d %s. Combien en reste-t-il après %d %s ?" % (num(N0), T, unit, n * T, unit), N, [N0 - n * N0 / 10, N0 / (2 * n), N0 / 2], "noyaux",
                      "%d %s = %d demi-vie%s : N = %s ÷ 2^%d = <b>%s</b>." % (n * T, unit, n, "s" if n > 1 else "", num(N0), n, num(N)))
        frac = R.choice([2, 4, 8, 16, 32])
        nn = int(math.log2(frac))
        return nq("Au bout de combien de temps l’activité d’un échantillon (demi-vie %d %s) est-elle divisée par %d ?" % (T, unit, frac), nn * T, [frac * T, T * frac / 2, T + frac], unit,
                  "Divisée par %d = %d demi-vie%s : %d × %d = <b>%s %s</b>." % (frac, nn, "s" if nn > 1 else "", nn, T, num(nn * T), unit))
    h = R.choice([1, 2, 5, 10, 20, 30, 45])
    v = math.sqrt(2 * G * h)
    return nq("Sans frottements, un objet lâché de %d m de haut arrive au sol avec quelle vitesse (g = 9,8 m/s²) ?" % h, v, [2 * G * h, G * h, math.sqrt(G * h)], "m/s",
              "L’énergie mécanique se conserve : m g h = ½ m v², donc v = √(2 g h) = √(2 × 9,8 × %d) = <b>%s m/s</b> (la masse n’intervient pas)." % (h, num(v)))


H, CC = 6.63e-34, 3.0e8


@mk("p_ondes")
def p_ondes(R, lv):
    k = R.choice(["v", "lam", "f", "photon", "frange", "lentille", "period"])
    if k in ("v", "lam", "f"):
        v = R.choice([340, 1500, 3e8])
        f = R.choice([50, 100, 200, 440, 500, 1000, 2000]) if v < 1e8 else R.choice([4e14, 5e14, 6e14, 7e14])
        lam = v / f
        if k == "v":
            return nq("Une onde a une longueur d’onde de %s m et une fréquence de %s Hz. Quelle est sa célérité ?" % (num(lam), num(f)), v, [lam / f, f / lam, lam * f * 10], "m/s",
                      "v = λ × f = %s × %s = <b>%s m/s</b>." % (num(lam), num(f), num(v)))
        if k == "lam":
            return nq("Une onde de fréquence %s Hz se propage à %s m/s. Quelle est sa longueur d’onde ?" % (num(f), num(v)), lam, [v * f, f / v, lam * 10], "m",
                      "λ = v ÷ f = %s ÷ %s = <b>%s m</b>." % (num(v), num(f), num(lam)))
        return nq("Une onde de longueur d’onde %s m se propage à %s m/s. Quelle est sa fréquence ?" % (num(lam), num(v)), f, [v * lam, lam / v, f / 10], "Hz",
                  "f = v ÷ λ = %s ÷ %s = <b>%s Hz</b>." % (num(v), num(lam), num(f)))
    if k == "period":
        T = R.choice([0.001, 0.002, 0.005, 0.01, 0.02, 0.04, 0.5])
        return nq("Un signal périodique a une période de %s s. Quelle est sa fréquence ?" % num(T), 1 / T, [T, T * 1000, 1 / T / 10], "Hz",
                  "f = 1 ÷ T = 1 ÷ %s = <b>%s Hz</b>." % (num(T), num(1 / T)))
    if k == "photon":
        lam = R.choice([400, 450, 500, 550, 600, 650, 700]) * 1e-9
        E = H * CC / lam
        return nq("Quelle est l’énergie d’un photon de longueur d’onde %s nm (h = 6,63 × 10⁻³⁴ J·s ; c = 3,0 × 10⁸ m/s) ?" % num(lam * 1e9), E, [H * lam / CC, H * CC * lam, H / lam], "J",
                  "E = h c ÷ λ = 6,63 × 10⁻³⁴ × 3,0 × 10⁸ ÷ %s = <b>%s J</b>." % (num(lam), num(E)))
    if k == "frange":
        lam = R.choice([500, 532, 600, 633, 650]) * 1e-9
        D = R.choice([1, 1.5, 2, 2.5, 3])
        b = R.choice([0.1, 0.2, 0.25, 0.5]) * 1e-3
        i = lam * D / b
        return nq("Fentes d’Young : λ = %s nm, D = %s m, b = %s mm. Que vaut l’interfrange i ?" % (num(lam * 1e9), num(D), num(b * 1e3)), i, [lam * b / D, i / 1000, i * 2], "m",
                  "i = λ D ÷ b = %s × %s ÷ %s = <b>%s m</b>." % (num(lam), num(D), num(b), num(i)))
    f = R.choice([5, 10, 20, 25, 50])
    OA = -R.choice([15, 20, 25, 30, 40, 50, 60, 100])
    if -OA <= f:
        return None
    OAp = 1 / (1 / f + 1 / OA)
    return nq("Lentille convergente de distance focale %d cm ; objet placé à %d cm avant la lentille (OA = %s cm). Où se forme l’image (OA′) ?" % (f, -OA, num(OA)), OAp, [1 / (1 / f - 1 / OA), OAp - f, f - OA], "cm",
              "1/OA′ = 1/f′ + 1/OA = 1/%d + 1/(%s), donc OA′ = <b>%s cm</b>." % (f, num(OA), num(OAp)))


# ============================================================ bac : SVT
CODE = {"UUU": "Phe", "UUC": "Phe", "UUA": "Leu", "UUG": "Leu", "CUU": "Leu", "AUU": "Ile", "AUG": "Met", "GUU": "Val", "GUC": "Val",
        "UCU": "Ser", "CCU": "Pro", "ACU": "Thr", "GCU": "Ala", "UAU": "Tyr", "CAU": "His", "CAA": "Gln", "AAU": "Asn", "AAA": "Lys",
        "GAU": "Asp", "GAA": "Glu", "UGU": "Cys", "UGG": "Trp", "CGU": "Arg", "AGU": "Ser", "GGU": "Gly", "GGC": "Gly"}
COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}
TRANS = {"A": "U", "T": "A", "G": "C", "C": "G"}


@mk("s_adn")
def s_adn(R, lv):
    k = R.choice(["comp", "arn", "trad", "mut", "cod"])
    if k in ("comp", "arn"):
        s = "".join(R.choice("ATGC") for _ in range(R.choice([6, 9, 12])))
        if k == "comp":
            a = "".join(COMP[x] for x in s)
            w = ["".join(TRANS[x] for x in s), s[::-1], "".join(COMP[x] for x in s[::-1]) if s != s[::-1] else s.replace("A", "U")]
            return it("Quel est le brin complémentaire du brin d’ADN %s ?" % s, a, w, "A s’apparie avec T et G avec C : <b>%s</b>." % a)
        a = "".join(TRANS[x] for x in s)
        w = ["".join(COMP[x] for x in s), s.replace("T", "U"), a[::-1]]
        return it("Le brin transcrit de l’ADN est %s. Quel est l’ARN messager produit ?" % s, a, w,
                  "L’ARNm est complémentaire du brin transcrit, avec U à la place de T : <b>%s</b>." % a)
    if k == "trad":
        cs = R.sample(sorted(CODE), 3)
        arn = "".join(cs)
        a = "-".join(CODE[c] for c in cs)
        others = sorted(set(CODE.values()))
        w = set()
        while len(w) < 3:
            x = list(cs)
            i = R.randrange(3)
            ww = [CODE[c] for c in x]
            ww[i] = R.choice([o for o in others if o != ww[i]])
            w.add("-".join(ww))
        tb = "<div class='sn-tw'><table class='sn-table'><tr>%s</tr><tr>%s</tr></table></div>" % (
            "".join("<td>%s</td>" % c for c in sorted(cs)), "".join("<td>%s</td>" % CODE[c] for c in sorted(cs)))
        return it("Quelle séquence d’acides aminés code l’ARNm %s ? Extrait du code génétique :%s" % (arn, tb), a, sorted(w),
                  "On lit l’ARNm par codons de trois nucléotides : %s → <b>%s</b>." % (" ".join(cs), a))
    if k == "mut":
        n = R.choice([3, 6, 9, 12])
        kind = R.choice(["subst", "ins", "del"])
        txt = {"subst": "remplacement d’un nucléotide par un autre", "ins": "ajout d’un nucléotide", "del": "perte d’un nucléotide"}[kind]
        nom = {"subst": "une substitution", "ins": "une insertion", "del": "une délétion"}[kind]
        return it("Une mutation consiste en un %s dans une séquence de %d nucléotides. De quel type de mutation s’agit-il ?" % (txt, n), nom,
                  [x for x in ["une substitution", "une insertion", "une délétion", "une duplication de chromosome"] if x != nom],
                  "%s : <b>%s</b>%s" % (txt.capitalize(), nom, " ; elle décale le cadre de lecture." if kind != "subst" else "."))
    n = R.choice([150, 300, 450, 600, 900, 1200, 1500, 1800])
    return nq("Un ARNm compte %d nucléotides codants (sans le codon stop). Combien d’acides aminés comporte la protéine ?" % n, n // 3, [n, n * 3, n // 2], "",
              "Un codon = 3 nucléotides = 1 acide aminé : %d ÷ 3 = <b>%d</b>." % (n, n // 3))


@mk("s_genet")
def s_genet(R, lv):
    k = R.choice(["gam", "gam", "test", "f2", "hw", "datation"])
    if k == "gam":
        n = R.choice([1, 2, 3, 4, 5, 10, 23])
        return nq("Un individu hétérozygote pour %d gène%s indépendant%s. Combien de types de gamètes différents peut-il produire ?" % (n, "s" if n > 1 else "", "s" if n > 1 else ""), 2 ** n,
                  [2 * n, n * n, 2 ** (n - 1) if n > 1 else 4], "", "Brassage interchromosomique : 2^%d = <b>%s</b>." % (n, num(2 ** n, 9)), d=9)
    if k == "test":
        lie = R.random() < 0.5
        tot = R.choice([200, 400, 500, 800, 1000])
        if not lie:
            return it("Croisement test d’un double hétérozygote : on obtient 4 phénotypes en proportions égales (25 %% chacun, sur %d descendants). Que peut-on conclure ?" % tot,
                      "les deux gènes sont indépendants (sur des chromosomes différents)",
                      ["les deux gènes sont liés, sans crossing-over", "un seul gène est en jeu", "les allèles sont codominants"],
                      "4 phénotypes équiprobables : <b>gènes indépendants</b>, brassage interchromosomique.")
        p = R.choice([5, 10, 15, 20])
        return it("Croisement test d’un double hétérozygote : deux phénotypes parentaux majoritaires (%d %% chacun) et deux recombinés (%d %% chacun). Que peut-on conclure ?" % (50 - p, p),
                  "les gènes sont liés et des crossing-over ont eu lieu",
                  ["les gènes sont indépendants", "les gènes sont liés sans aucun crossing-over", "il y a eu une mutation chez tous les descendants"],
                  "Phénotypes recombinés minoritaires : <b>gènes liés</b>, brassage intrachromosomique par crossing-over.")
    if k == "f2":
        tot = R.choice([160, 200, 400, 800, 1200, 1600])
        return nq("On croise deux hétérozygotes Aa (A dominant). Sur %d descendants, combien présentent le phénotype récessif ?" % tot, tot // 4, [tot // 2, tot * 3 // 4, tot // 3], "",
                  "Proportions 3/4 – 1/4 : %d ÷ 4 = <b>%d</b>." % (tot, tot // 4))
    if k == "hw":
        q2 = R.choice([0.01, 0.04, 0.09, 0.16, 0.25, 0.36])
        q = math.sqrt(q2)
        return nq("Dans une population à l’équilibre de Hardy-Weinberg, %s %% des individus sont homozygotes récessifs. Quelle est la fréquence de l’allèle récessif ?" % num(q2 * 100), q, [q2, 1 - q, q2 * 2], "",
                  "q² = %s, donc q = √%s = <b>%s</b>." % (num(q2), num(q2), num(q)))
    T = R.choice([(5730, "carbone 14"), (5730, "carbone 14"), (1.25e9, "potassium 40")])
    n = R.choice([1, 2, 3]) if T[0] < 1e4 else R.choice([1, 2])
    return nq("Il reste 1/%d de %s (demi-vie %s ans) dans un échantillon. Quel est son âge ?" % (2 ** n, T[1], num(T[0])), n * T[0], [T[0] / n, 2 ** n * T[0], (n + 1) * T[0]], "ans",
              "1/%d = %d demi-vie%s : âge = %d × %s = <b>%s ans</b>." % (2 ** n, n, "s" if n > 1 else "", n, num(T[0]), num(n * T[0])))


BAC_SVT = [("ADN polymérase", "enzyme qui réplique l’ADN de façon semi-conservative"), ("ARN polymérase", "enzyme qui transcrit l’ADN en ARN"),
           ("ribosome", "lit l’ARNm et assemble les acides aminés"), ("épissage", "élimination des introns de l’ARN pré-messager"),
           ("méiose", "deux divisions qui produisent quatre cellules haploïdes"), ("crossing-over", "échange de fragments entre chromatides homologues"),
           ("mitose", "division qui donne deux cellules identiques à la cellule mère"), ("dérive génétique", "variation aléatoire des fréquences alléliques"),
           ("sélection naturelle", "augmentation des allèles qui favorisent la survie et la reproduction"), ("enzyme", "protéine qui catalyse une réaction en fixant un substrat"),
           ("site actif", "zone de l’enzyme où se fixe le substrat"), ("lymphocyte T CD8", "cellule qui détruit les cellules infectées"),
           ("lymphocyte B", "cellule qui se différencie en plasmocyte sécréteur d’anticorps"), ("réaction inflammatoire", "réponse innée rapide : rougeur, chaleur, gonflement, douleur"),
           ("cortisol", "hormone du stress qui augmente la glycémie"), ("synapse", "zone de communication entre deux neurones"),
           ("lithosphère", "enveloppe rigide formée de la croûte et du manteau supérieur"), ("subduction", "plongée d’une lithosphère océanique sous une autre plaque"),
           ("dorsale", "zone où se forme la lithosphère océanique"), ("radiochronologie", "datation absolue par la désintégration d’isotopes radioactifs"),
           ("photosynthèse", "production de matière organique à partir de CO₂, d’eau et de lumière"), ("stomate", "ouverture de la feuille qui permet les échanges gazeux"),
           ("domestication", "sélection par l’humain de plantes ou d’animaux selon des caractères recherchés"), ("forçage radiatif", "modification du bilan d’énergie reçu par la Terre")]
BAC_T = ["La réplication de l’ADN est semi-conservative.", "Un ARNm est lu par codons de trois nucléotides.", "Le crossing-over a lieu pendant la prophase de la première division de méiose.",
         "Une enzyme est spécifique de son substrat.", "Les anticorps sont produits par les plasmocytes.", "La vaccination repose sur la mémoire immunitaire.",
         "La lithosphère océanique est plus ancienne loin de la dorsale.", "Les gaz à effet de serre absorbent une partie du rayonnement infrarouge émis par la Terre.",
         "La dérive génétique a plus d’effet dans les petites populations.", "Les plantes absorbent l’eau et les ions minéraux par les racines."]
BAC_F = ["La réplication de l’ADN produit une molécule entièrement nouvelle et une ancienne.", "Un ARNm est lu nucléotide par nucléotide, un acide aminé par nucléotide.",
         "Le crossing-over a lieu pendant la mitose.", "Une enzyme catalyse n’importe quelle réaction.", "Les anticorps sont produits par les lymphocytes T CD8.",
         "La vaccination apporte des anticorps tout faits.", "La lithosphère océanique est plus jeune loin de la dorsale.",
         "Les gaz à effet de serre absorbent le rayonnement visible du Soleil sans effet sur l’infrarouge.", "La dérive génétique n’agit que dans les grandes populations.",
         "Les plantes absorbent l’eau surtout par les feuilles."]


@mk("s_notions")
def s_notions(R, lv):
    if R.random() < 0.6:
        return tab(R, BAC_SVT, "Que désigne le terme « %s » ?", "Quel terme correspond à cette définition : %s ?", "%s : %s.")
    return vf(R, "le vivant et la Terre", BAC_T, BAC_F)


# ============================================================ français
OEUVRES = [  # (œuvre, auteur, siècle, genre, mouvement)
    ("Les Essais", "Montaigne", "XVIe siècle", "essai", "humanisme"), ("Gargantua", "Rabelais", "XVIe siècle", "roman", "humanisme"),
    ("Les Regrets", "Joachim du Bellay", "XVIe siècle", "poésie", "humanisme"), ("Le Cid", "Corneille", "XVIIe siècle", "théâtre", "classicisme"),
    ("Phèdre", "Racine", "XVIIe siècle", "théâtre", "classicisme"), ("Andromaque", "Racine", "XVIIe siècle", "théâtre", "classicisme"),
    ("Le Misanthrope", "Molière", "XVIIe siècle", "théâtre", "classicisme"), ("Tartuffe", "Molière", "XVIIe siècle", "théâtre", "classicisme"),
    ("Les Fables", "La Fontaine", "XVIIe siècle", "poésie", "classicisme"), ("La Princesse de Clèves", "Madame de La Fayette", "XVIIe siècle", "roman", "classicisme"),
    ("Candide", "Voltaire", "XVIIIe siècle", "conte philosophique", "Lumières"), ("Lettres persanes", "Montesquieu", "XVIIIe siècle", "roman épistolaire", "Lumières"),
    ("Le Mariage de Figaro", "Beaumarchais", "XVIIIe siècle", "théâtre", "Lumières"), ("Les Fausses Confidences", "Marivaux", "XVIIIe siècle", "théâtre", "Lumières"),
    ("Déclaration des droits de la femme et de la citoyenne", "Olympe de Gouges", "XVIIIe siècle", "texte argumentatif", "Lumières"),
    ("Les Contemplations", "Victor Hugo", "XIXe siècle", "poésie", "romantisme"), ("Les Misérables", "Victor Hugo", "XIXe siècle", "roman", "romantisme"),
    ("Hernani", "Victor Hugo", "XIXe siècle", "théâtre", "romantisme"), ("Lorenzaccio", "Alfred de Musset", "XIXe siècle", "théâtre", "romantisme"),
    ("Le Rouge et le Noir", "Stendhal", "XIXe siècle", "roman", "réalisme"), ("Le Père Goriot", "Balzac", "XIXe siècle", "roman", "réalisme"),
    ("Madame Bovary", "Flaubert", "XIXe siècle", "roman", "réalisme"), ("Germinal", "Zola", "XIXe siècle", "roman", "naturalisme"),
    ("L’Assommoir", "Zola", "XIXe siècle", "roman", "naturalisme"), ("Bel-Ami", "Maupassant", "XIXe siècle", "roman", "réalisme"),
    ("Les Fleurs du mal", "Baudelaire", "XIXe siècle", "poésie", "symbolisme"), ("Poésies", "Rimbaud", "XIXe siècle", "poésie", "symbolisme"),
    ("Alcools", "Apollinaire", "XXe siècle", "poésie", "modernité poétique"), ("Capitale de la douleur", "Paul Éluard", "XXe siècle", "poésie", "surréalisme"),
    ("Nadja", "André Breton", "XXe siècle", "récit", "surréalisme"), ("L’Étranger", "Albert Camus", "XXe siècle", "roman", "littérature de l’absurde"),
    ("La Peste", "Albert Camus", "XXe siècle", "roman", "littérature de l’absurde"), ("En attendant Godot", "Samuel Beckett", "XXe siècle", "théâtre", "théâtre de l’absurde"),
    ("Rhinocéros", "Eugène Ionesco", "XXe siècle", "théâtre", "théâtre de l’absurde"), ("Antigone", "Jean Anouilh", "XXe siècle", "théâtre", "réécriture du mythe"),
    ("Les Mains sales", "Jean-Paul Sartre", "XXe siècle", "théâtre", "existentialisme"), ("Le Deuxième Sexe", "Simone de Beauvoir", "XXe siècle", "essai", "existentialisme"),
    ("Juste la fin du monde", "Jean-Luc Lagarce", "XXe siècle", "théâtre", "théâtre contemporain"),
    ("W ou le souvenir d’enfance", "Georges Perec", "XXe siècle", "autobiographie", "Oulipo"), ("Si c’est un homme", "Primo Levi", "XXe siècle", "témoignage", "littérature des camps"),
    ("Les Années", "Annie Ernaux", "XXIe siècle", "récit autobiographique", "littérature contemporaine"),
]
FIGURES = [  # (exemple, figure)
    ("Cette obscure clarté qui tombe des étoiles", "oxymore"), ("Un silence assourdissant", "oxymore"), ("Une douce violence", "oxymore"),
    ("Ses yeux sont des étoiles", "métaphore"), ("La vie est un long fleuve", "métaphore"), ("La Nature est un temple", "métaphore"),
    ("Il est fort comme un lion", "comparaison"), ("Ses joues sont rouges comme des tomates", "comparaison"), ("La terre est bleue comme une orange", "comparaison"),
    ("Je meurs de faim", "hyperbole"), ("Je te l’ai dit mille fois", "hyperbole"), ("Un bruit à réveiller les morts", "hyperbole"),
    ("Il n’est pas bête", "litote"), ("Va, je ne te hais point", "litote"), ("Ce n’est pas mauvais", "litote"),
    ("Il nous a quittés", "euphémisme"), ("Les personnes à mobilité réduite", "euphémisme"),
    ("Le vent hurle dans la nuit", "personnification"), ("La ville s’éveille", "personnification"), ("Les arbres pleurent leurs feuilles", "personnification"),
    ("Boire un verre", "métonymie"), ("Lire un Zola", "métonymie"), ("Paris a voté", "métonymie"),
    ("Pour qui sont ces serpents qui sifflent sur vos têtes ?", "allitération"), ("Le vent violent valse vers la vallée", "allitération"),
    ("Rome, l’unique objet de mon ressentiment ! Rome à qui vient ton bras d’immoler mon amant !", "anaphore"), ("Mon bras, qu’avec respect toute l’Espagne admire, mon bras…", "anaphore"),
    ("Va, cours, vole, et nous venge", "gradation"), ("C’est un roc ! c’est un pic ! c’est un cap !", "gradation"),
    ("Il faut manger pour vivre et non pas vivre pour manger", "chiasme"), ("Bonnet blanc et blanc bonnet", "chiasme"),
    ("Le jour et la nuit, le rire et les larmes", "antithèse"), ("Je vis, je meurs ; je me brûle et me noie", "antithèse"),
]
FIG_DEF = {"oxymore": "deux termes contradictoires accolés", "métaphore": "rapprochement sans outil de comparaison", "comparaison": "rapprochement avec un outil (comme, tel…)",
           "hyperbole": "exagération", "litote": "dire moins pour suggérer plus", "euphémisme": "atténuer une réalité pénible", "personnification": "attribuer des traits humains à une chose",
           "métonymie": "désigner une chose par une autre qui lui est liée", "allitération": "répétition d’un son consonne", "assonance": "répétition d’un son voyelle",
           "anaphore": "répétition d’un mot en début de phrase ou de vers", "gradation": "termes d’intensité croissante", "chiasme": "structure croisée ABBA",
           "antithèse": "opposition de deux idées"}


@mk("f_oeuvres")
def f_oeuvres(R, lv):
    o, a, s, g, mv = R.choice(OEUVRES)
    k = R.choice(["auteur", "oeuvre", "siecle", "mouv", "genre"])
    if k == "auteur":
        w = sorted({x[1] for x in OEUVRES if x[1] != a})
        return it("Qui a écrit %s ?" % o, a, R.sample(w, 3), "%s est une œuvre de %s (%s, %s)." % (o, a, s, mv))
    if k == "oeuvre":
        w = sorted({x[0] for x in OEUVRES if x[1] != a})
        return it("Quelle œuvre a été écrite par %s ?" % a, o, R.sample(w, 3), "%s a écrit %s." % (a, o))
    if k == "siecle":
        w = [x for x in ["XVIe siècle", "XVIIe siècle", "XVIIIe siècle", "XIXe siècle", "XXe siècle", "XXIe siècle"] if x != s]
        return it("À quel siècle appartient %s de %s ?" % (o, a), s, R.sample(w, 3), "%s de %s date du %s." % (o, a, s))
    if k == "mouv":
        w = sorted({x[4] for x in OEUVRES if x[4] != mv})
        return it("À quel mouvement ou courant rattache-t-on %s de %s ?" % (o, a), mv, R.sample(w, 3), "%s (%s) : <b>%s</b>." % (o, a, mv))
    w = sorted({x[3] for x in OEUVRES if x[3] != g})
    return it("À quel genre appartient %s de %s ?" % (o, a), g, R.sample(w, 3), "%s de %s : <b>%s</b>." % (o, a, g))


@mk("f_figures")
def f_figures(R, lv):
    ex, fig = R.choice(FIGURES)
    if R.random() < 0.75:
        w = sorted({f for _, f in FIGURES if f != fig})
        return it("Quelle figure de style reconnais-tu dans « %s » ?" % ex, fig, R.sample(w, 3), "« %s » : <b>%s</b> (%s)." % (ex, fig, FIG_DEF[fig]))
    w = sorted({v for f, v in FIG_DEF.items() if f != fig})
    return it("Que définit la figure de style appelée %s ?" % fig, FIG_DEF[fig], R.sample(w, 3), "%s : %s. Exemple : « %s »." % (fig.capitalize(), FIG_DEF[fig], ex))


HOMO = [  # (phrase à trou, réponse, [faux], règle)
    ("Il ____ parti tôt.", "est", ["et", "ait", "es"], "« est » = verbe être (on peut dire « était »)."),
    ("Lucas ____ Emma jouent.", "et", ["est", "ai", "es"], "« et » relie deux éléments (on peut dire « et puis »)."),
    ("Elle ____ faim.", "a", ["à", "as", "ah"], "« a » = verbe avoir (on peut dire « avait »)."),
    ("Nous allons ____ Lyon.", "à", ["a", "as", "ah"], "« à » est une préposition (on ne peut pas dire « avait »)."),
    ("____ livres sont sur la table.", "Ces", ["Ses", "C’est", "S’est"], "« ces » = ceux-là (démonstratif)."),
    ("Il range ____ affaires.", "ses", ["ces", "c’est", "s’est"], "« ses » = les siennes (possessif)."),
    ("Ils ____ partis.", "sont", ["son", "sont-ils", "sons"], "« sont » = verbe être (on peut dire « étaient »)."),
    ("Il a perdu ____ chien.", "son", ["sont", "sons", "s’ont"], "« son » = le sien (possessif)."),
    ("Je ne sais pas ____ aller.", "où", ["ou", "houx", "août"], "« où » indique le lieu."),
    ("Tu veux du thé ____ du café ?", "ou", ["où", "houx", "oû"], "« ou » = ou bien."),
    ("____ maison est grande.", "Leur", ["Leurs", "L’heure", "Leure"], "« leur » devant un nom singulier."),
    ("Je ____ ai parlé hier.", "leur", ["leurs", "l’heure", "leure"], "Pronom personnel devant un verbe : « leur » est invariable."),
    ("Il faut ____ réfléchir.", "y", ["i", "il", "hi"], "« y » remplace un complément de lieu ou de chose."),
    ("____ jour-là, il pleuvait.", "Ce", ["Se", "Ceux", "Ceu"], "« ce » est un déterminant démonstratif."),
    ("Il ____ lave les mains.", "se", ["ce", "ceux", "sa"], "« se » est un pronom réfléchi devant un verbe."),
    ("Elle ____ fait mal.", "s’est", ["c’est", "ses", "ces"], "« s’est » = se + est, verbe pronominal."),
    ("____ une bonne idée.", "C’est", ["S’est", "Ses", "Ces"], "« c’est » = cela est."),
    ("Je n’ai ____ de chance.", "plus", ["plu", "plut", "plût"], "Négation « ne… plus »."),
    ("____, nous allons à la mer le dimanche.", "Quelquefois", ["Quelque fois", "Quelques fois", "Quelle que fois"], "« quelquefois » = parfois."),
    ("Il fait ____ chaud aujourd’hui !", "si", ["s’y", "ci", "scie"], "« si » adverbe d’intensité."),
    ("Il a ____ de mal.", "peu", ["peut", "peux", "peut-être"], "« peu » = pas beaucoup."),
    ("Elle ____ venir demain.", "peut", ["peu", "peux", "pût"], "« peut » = verbe pouvoir, 3e personne."),
    ("Je ____ le faire seul.", "peux", ["peut", "peu", "pue"], "« peux » = verbe pouvoir, 1re personne."),
    ("Il ____ pleuvoir ce soir.", "va", ["vas", "va-t-il", "vat"], "« va » = verbe aller, 3e personne."),
    ("Quoi qu’il ____, je reste.", "arrive", ["arrives", "arrivent", "arriva"], "Subjonctif après « quoi que »."),
]
PP = [  # (phrase, réponse, faux)
    ("Les lettres que j’ai ____ sont arrivées.", "écrites", ["écrit", "écrits", "écrite"], "Avec avoir, accord avec le COD placé avant (« que » = les lettres) : écrites."),
    ("Elles sont ____ hier soir.", "parties", ["parti", "partis", "partie"], "Avec être, accord avec le sujet (elles) : parties."),
    ("Nous avons ____ une pomme.", "mangé", ["mangés", "mangée", "mangées"], "Avec avoir et COD après le verbe : pas d’accord."),
    ("La chanson qu’ils ont ____ était belle.", "chantée", ["chanté", "chantés", "chantées"], "COD « qu’ » = la chanson, placé avant : chantée."),
    ("Ils se sont ____ les mains.", "lavé", ["lavés", "lavées", "lavée"], "COD « les mains » après le verbe : pas d’accord."),
    ("Les filles se sont ____ tôt.", "levées", ["levé", "levés", "levée"], "Verbe pronominal, « se » COD : accord avec le sujet (les filles)."),
    ("Ma sœur est ____ en vacances.", "allée", ["allé", "allés", "allées"], "Avec être : accord avec « ma sœur »."),
    ("Les fleurs que tu m’as ____ sont fanées.", "offertes", ["offert", "offerts", "offerte"], "COD « que » = les fleurs, placé avant : offertes."),
    ("Ils ont ____ toute la nuit.", "dormi", ["dormis", "dormie", "dormies"], "Pas de COD : pas d’accord avec avoir."),
    ("Les enfants sont ____ de l’école.", "rentrés", ["rentré", "rentrée", "rentrées"], "Avec être : accord avec « les enfants »."),
    ("La maison a été ____ en 1900.", "construite", ["construit", "construits", "construites"], "Voix passive : accord avec le sujet « la maison »."),
    ("Ces livres, je les ai ____.", "lus", ["lu", "lue", "lues"], "COD « les » = ces livres, avant le verbe : lus."),
    ("Elles se sont ____ des cadeaux.", "offert", ["offertes", "offerts", "offerte"], "COD « des cadeaux » après le verbe : pas d’accord."),
]


@mk("f_langue")
def f_langue(R, lv):
    if R.random() < 0.6:
        p, a, w, rg = R.choice(HOMO)
        return it("Quel mot complète la phrase : « %s »" % p, a, w, rg)
    p, a, w, rg = R.choice(PP)
    return it("Quelle forme du participe passé complète la phrase : « %s »" % p, a, w, rg)


MOUV = [("humanisme", "XVIe siècle : confiance en l’homme, retour aux textes antiques, éducation"), ("classicisme", "XVIIe siècle : raison, mesure, règle des trois unités"),
        ("Lumières", "XVIIIe siècle : raison critique contre l’intolérance et l’arbitraire"), ("romantisme", "début du XIXe siècle : expression des sentiments, du moi et de la nature"),
        ("réalisme", "XIXe siècle : représenter fidèlement la société de son temps"), ("naturalisme", "fin du XIXe siècle : méthode scientifique, hérédité et milieu"),
        ("symbolisme", "fin du XIXe siècle : suggérer par des symboles et la musicalité"), ("surréalisme", "XXe siècle : rêve, inconscient, écriture automatique"),
        ("théâtre de l’absurde", "milieu du XXe siècle : dialogues vides et personnages perdus face au non-sens"), ("baroque", "fin du XVIe et début du XVIIe siècle : mouvement, illusion, instabilité")]
REG = [("tragique", "un héros écrasé par un destin auquel il ne peut échapper"), ("comique", "faire rire par des situations, des mots ou des caractères"),
       ("lyrique", "expression des sentiments personnels"), ("épique", "exploits héroïques amplifiés"), ("pathétique", "susciter la pitié du lecteur"),
       ("polémique", "attaquer violemment une cible"), ("satirique", "se moquer pour critiquer la société"), ("fantastique", "hésitation entre explication rationnelle et surnaturelle"),
       ("ironique", "dire le contraire de ce que l’on pense pour critiquer"), ("didactique", "transmettre un savoir")]
VERS = [("alexandrin", "vers de douze syllabes"), ("décasyllabe", "vers de dix syllabes"), ("octosyllabe", "vers de huit syllabes"),
        ("quatrain", "strophe de quatre vers"), ("tercet", "strophe de trois vers"), ("distique", "strophe de deux vers"),
        ("sonnet", "deux quatrains et deux tercets"), ("rimes croisées", "disposition ABAB"), ("rimes embrassées", "disposition ABBA"), ("rimes plates", "disposition AABB"),
        ("enjambement", "la phrase déborde sur le vers suivant"), ("césure", "pause au milieu de l’alexandrin"), ("diérèse", "prononcer en deux syllabes deux voyelles voisines"),
        ("vers libre", "vers sans mètre régulier ni rime obligatoire")]


@mk("f_notions")
def f_notions(R, lv):
    k = R.choice(["mouv", "reg", "vers"])
    if k == "mouv":
        return tab(R, MOUV, "Qu’est-ce qui caractérise le mouvement appelé %s ?", "Quel mouvement littéraire correspond à cette description : %s ?", "%s : %s.")
    if k == "reg":
        return tab(R, REG, "Que vise le registre %s ?", "Quel registre littéraire correspond à cette visée : %s ?", "Registre %s : %s.")
    return tab(R, VERS, "Que désigne le terme de versification « %s » ?", "Quel terme de versification correspond à cette définition : %s ?", "%s : %s.")


# ============================================================ compléments (unités riches en connaissances)
GG = 6.67e-11


@mk("p_meca2")
def p_meca2(R, lv):
    k = R.choice(["circ", "circ2", "grav", "gsurf", "vx", "proj"])
    if k in ("circ", "circ2"):
        v = R.choice([2, 5, 10, 15, 20, 25, 30])
        r = R.choice([0.5, 1, 2, 5, 10, 20, 50, 100])
        a = v * v / r
        if k == "circ":
            return nq("Un mobile décrit un cercle de rayon %s m à la vitesse constante de %s m/s. Que vaut son accélération ?" % (num(r), num(v)), a, [v / r, v * r, v * v * r], "m/s²",
                      "Mouvement circulaire uniforme : a = v² ÷ r = %s² ÷ %s = <b>%s m/s²</b>, dirigée vers le centre." % (num(v), num(r), num(a)))
        T = 2 * math.pi * r / v
        return nq("Un mobile parcourt un cercle de rayon %s m à %s m/s. Quelle est la durée d’un tour ?" % (num(r), num(v)), T, [r / v, 2 * math.pi * v / r, math.pi * r / v], "s",
                  "T = 2πr ÷ v = 2π × %s ÷ %s = <b>%s s</b>." % (num(r), num(v), num(T)))
    if k == "grav":
        m1 = R.choice([10, 50, 100, 1000])
        m2 = R.choice([10, 50, 100, 1000])
        d = R.choice([0.5, 1, 2, 5, 10])
        F = GG * m1 * m2 / d ** 2
        return nq("Quelle est la force d’attraction gravitationnelle entre deux masses de %s kg et %s kg distantes de %s m (G = 6,67 × 10⁻¹¹ N·m²·kg⁻²) ?" % (num(m1), num(m2), num(d)), F,
                  [GG * m1 * m2 / d, GG * m1 * m2 * d * d, F * 1e11], "N", "F = G m₁ m₂ ÷ d² = <b>%s N</b>." % num(F))
    if k == "gsurf":
        f = R.choice([2, 3, 4, 10])
        return it("Si la distance entre deux corps est multipliée par %d, la force d’attraction gravitationnelle est :" % f, "divisée par %d" % (f * f),
                  ["divisée par %d" % f, "multipliée par %d" % f, "multipliée par %d" % (f * f)], "F est proportionnelle à 1/d² : divisée par %d² = <b>%d</b>." % (f, f * f))
    v0 = R.choice([5, 10, 15, 20, 25])
    t = R.choice([0.5, 1, 1.5, 2, 3])
    if k == "vx":
        return nq("Un projectile est lancé horizontalement à %s m/s. Quelle distance horizontale a-t-il parcourue après %s s (frottements négligés) ?" % (num(v0), num(t)), v0 * t,
                  [0.5 * G * t * t, v0 * t * t, v0 / t], "m", "Horizontalement, le mouvement est uniforme : x = v₀ t = %s × %s = <b>%s m</b>." % (num(v0), num(t), num(v0 * t)))
    return nq("Une balle est lancée verticalement vers le haut à %s m/s. Quelle hauteur maximale atteint-elle (g = 9,8 m/s²) ?" % num(v0), v0 * v0 / (2 * G),
              [v0 * v0 / G, v0 / (2 * G), v0 * G], "m", "Au sommet v = 0 : h = v₀² ÷ (2g) = %s² ÷ 19,6 = <b>%s m</b>." % (num(v0), num(v0 * v0 / (2 * G))))


@mk("p_ondes2")
def p_ondes2(R, lv):
    k = R.choice(["diff", "doppler", "dB", "spectre", "dB2"])
    if k == "diff":
        lam = R.choice([450, 532, 600, 633, 650]) * 1e-9
        a = R.choice([0.05, 0.1, 0.2, 0.25, 0.5]) * 1e-3
        th = lam / a
        return nq("Un laser (λ = %s nm) éclaire une fente de largeur %s mm. Que vaut l’écart angulaire θ = λ ÷ a ?" % (num(lam * 1e9), num(a * 1e3)), th, [a / lam * 1e-12, lam * a, th * 1000], "rad",
                  "θ = λ ÷ a = %s ÷ %s = <b>%s rad</b>. Plus la fente est fine, plus la diffraction est marquée." % (num(lam), num(a), num(th)))
    if k == "doppler":
        ap = R.random() < 0.5
        return it("Une ambulance %s d’un observateur immobile. Comment l’observateur perçoit-il la fréquence de la sirène ?" % ("se rapproche" if ap else "s’éloigne"),
                  "plus aiguë (fréquence plus grande)" if ap else "plus grave (fréquence plus petite)",
                  ["plus grave (fréquence plus petite)" if ap else "plus aiguë (fréquence plus grande)", "identique à celle émise", "de plus en plus forte sans changer de fréquence"],
                  "Effet Doppler : la fréquence perçue %s quand la source %s." % ("augmente" if ap else "diminue", "se rapproche" if ap else "s’éloigne"))
    if k in ("dB", "dB2"):
        L = R.choice([40, 50, 60, 70, 80, 90])
        n = R.choice([2, 10, 100]) if k == "dB" else 10
        add = {2: 3, 10: 10, 100: 20}[n]
        return nq("Le niveau d’intensité sonore d’une source est %d dB. Quel est le niveau quand %d sources identiques fonctionnent ensemble ?" % (L, n), L + add, [L * n, L + n, L * 2], "dB",
                  "Multiplier l’intensité par %d ajoute 10 × log(%d) ≈ %d dB : <b>%d dB</b>." % (n, n, add, L + add))
    col = R.choice([("violet", 400), ("bleu", 470), ("vert", 530), ("jaune", 580), ("orange", 610), ("rouge", 700)])
    return it("À quelle couleur correspond une radiation de longueur d’onde %d nm environ ?" % col[1], col[0],
              R.sample([c for c in ["violet", "bleu", "vert", "jaune", "orange", "rouge"] if c != col[0]], 3), "Spectre visible de 400 nm (violet) à 800 nm (rouge) : %d nm → <b>%s</b>." % (col[1], col[0]))


IMMU = [("réaction inflammatoire", "réponse innée locale : rougeur, chaleur, gonflement, douleur"), ("phagocytose", "ingestion et digestion d’un élément étranger par une cellule"),
        ("macrophage", "cellule phagocytaire qui présente les antigènes"), ("cellule dendritique", "cellule qui capture l’antigène et active les lymphocytes T"),
        ("lymphocyte T CD4", "lymphocyte auxiliaire qui stimule les autres lymphocytes"), ("lymphocyte T CD8", "lymphocyte qui devient cytotoxique et tue les cellules infectées"),
        ("plasmocyte", "cellule issue d’un lymphocyte B qui sécrète des anticorps"), ("anticorps", "protéine en Y qui se lie spécifiquement à un antigène"),
        ("complexe immun", "association antigène-anticorps éliminée par phagocytose"), ("mémoire immunitaire", "réponse plus rapide et plus forte lors d’un second contact"),
        ("sélection clonale", "multiplication des seuls lymphocytes spécifiques de l’antigène"), ("adjuvant", "substance d’un vaccin qui déclenche une réaction inflammatoire"),
        ("cortisol", "hormone du stress chronique qui augmente la glycémie"), ("adrénaline", "hormone du stress aigu qui accélère le cœur"),
        ("axe hypothalamo-hypophysaire", "voie de commande hormonale de la sécrétion de cortisol"), ("motoneurone", "neurone qui commande la contraction d’un muscle"),
        ("plasticité cérébrale", "capacité du cerveau à remodeler ses connexions"), ("réflexe myotatique", "contraction d’un muscle en réponse à son propre étirement"),
        ("enzyme", "catalyseur biologique de nature protéique"), ("site actif", "zone de l’enzyme qui fixe le substrat"),
        ("métabolisme", "ensemble des réactions chimiques d’une cellule"), ("respiration cellulaire", "oxydation du glucose avec O₂ qui produit de l’ATP")]
IMM_T = ["La réponse innée est rapide et peu spécifique.", "Les lymphocytes B se différencient en plasmocytes qui sécrètent des anticorps.",
         "Un vaccin déclenche une réponse adaptative et la formation de cellules mémoire.", "Les lymphocytes T CD8 détruisent les cellules infectées par un virus.",
         "Le VIH infecte les lymphocytes T CD4.", "Le cortisol est sécrété par les glandes surrénales.", "L’activité d’une enzyme dépend de la température et du pH.",
         "Le stress chronique peut affaiblir les défenses immunitaires.", "Un réflexe myotatique passe par la moelle épinière.", "Les anti-inflammatoires atténuent la réaction inflammatoire."]
IMM_F = ["La réponse innée est lente et très spécifique.", "Les anticorps sont sécrétés par les lymphocytes T CD8.", "Un vaccin apporte des anticorps déjà fabriqués.",
         "Les lymphocytes T CD8 sécrètent des anticorps.", "Le VIH infecte les globules rouges.", "Le cortisol est sécrété par le pancréas.",
         "Une enzyme agit de la même façon à toutes les températures.", "Le stress chronique renforce toujours les défenses immunitaires.",
         "Un réflexe myotatique est une action volontaire du cortex.", "Les anti-inflammatoires détruisent les bactéries."]


@mk("s_immun")
def s_immun(R, lv):
    if R.random() < 0.6:
        return tab(R, IMMU, "Que désigne le terme « %s » ?", "Quel terme correspond à cette définition : %s ?", "%s : %s.")
    return vf(R, "l’immunité, le stress et le métabolisme", IMM_T, IMM_F)


GEOL = [("principe de superposition", "une couche est plus récente que celle qu’elle recouvre"), ("principe de recoupement", "une faille est plus récente que les couches qu’elle coupe"),
        ("principe d’inclusion", "un élément inclus est plus ancien que la roche qui le contient"), ("principe de continuité", "une couche a le même âge sur toute son étendue"),
        ("fossile stratigraphique", "fossile d’une espèce répandue ayant vécu peu de temps"), ("datation relative", "classer des événements dans l’ordre chronologique"),
        ("datation absolue", "donner un âge chiffré grâce à la radioactivité"), ("demi-vie", "durée au bout de laquelle la moitié des noyaux radioactifs s’est désintégrée"),
        ("discontinuité de Moho", "limite entre la croûte et le manteau"), ("asthénosphère", "partie ductile du manteau sous la lithosphère"),
        ("lithosphère", "couche rigide formée de la croûte et du manteau supérieur"), ("dorsale océanique", "relief sous-marin où se crée la lithosphère océanique"),
        ("subduction", "plongée d’une plaque océanique dans le manteau"), ("point chaud", "remontée de magma indépendante des limites de plaques"),
        ("ophiolite", "fragment de lithosphère océanique observé dans une chaîne de montagnes"), ("métamorphisme", "transformation d’une roche à l’état solide sous l’effet de P et T"),
        ("anomalie magnétique", "bande de roches d’aimantation normale ou inverse parallèle à la dorsale"), ("géotherme", "variation de la température avec la profondeur")]
GEO_T = ["La lithosphère océanique est d’autant plus vieille qu’on s’éloigne de la dorsale.", "Le manteau est solide mais peut se déformer lentement.",
         "Le carbone 14 sert à dater des restes de moins de 50 000 ans environ.", "Les séismes profonds jalonnent les zones de subduction.",
         "La croûte continentale est moins dense que la croûte océanique.", "Une faille est postérieure aux couches qu’elle recoupe."]
GEO_F = ["La lithosphère océanique est d’autant plus jeune qu’on s’éloigne de la dorsale.", "Le manteau est entièrement liquide.",
         "Le carbone 14 sert à dater des roches de plusieurs milliards d’années.", "Les séismes profonds se produisent au niveau des dorsales.",
         "La croûte continentale est plus dense que la croûte océanique.", "Une faille est toujours plus ancienne que les couches qu’elle recoupe."]


@mk("s_geol")
def s_geol(R, lv):
    k = R.random()
    if k < 0.5:
        return tab(R, GEOL, "Que désigne l’expression « %s » ?", "Quelle notion correspond à cette définition : %s ?", "%s : %s.")
    if k < 0.75:
        return vf(R, "la géologie", GEO_T, GEO_F)
    d = R.choice([100, 200, 300, 400, 500, 600, 800, 1000, 1200])
    age = R.choice([5, 10, 20, 25, 40, 50])
    v = d * 1e5 / (age * 1e6)
    return nq("Une roche de la croûte océanique datée de %d millions d’années se trouve à %d km de l’axe de la dorsale. Quelle est la vitesse moyenne d’expansion de ce côté ?" % (age, d), v,
              [d / age, v * 2, d * age / 1000], "cm/an", "v = %d km ÷ %d Ma = %d × 10⁵ cm ÷ %d × 10⁶ ans = <b>%s cm/an</b>." % (d, age, d, age, num(v)))


ECO = [("producteur primaire", "organisme chlorophyllien qui fabrique sa matière organique"), ("consommateur", "organisme qui se nourrit d’autres êtres vivants"),
       ("décomposeur", "organisme qui recycle la matière organique morte en matière minérale"), ("réseau trophique", "ensemble des chaînes alimentaires d’un écosystème"),
       ("biocénose", "ensemble des êtres vivants d’un écosystème"), ("biotope", "milieu physique et chimique d’un écosystème"),
       ("service écosystémique", "bénéfice que l’humain retire des écosystèmes"), ("pollinisation", "transport du pollen d’une fleur à une autre"),
       ("mycorhize", "association entre une racine et un champignon"), ("stomate", "orifice des feuilles qui permet les échanges gazeux"),
       ("sève brute", "eau et ions minéraux montant des racines aux feuilles"), ("sève élaborée", "solution de sucres produite par les feuilles"),
       ("domestication", "sélection par l’humain de caractères chez une espèce sauvage"), ("albédo", "fraction de l’énergie solaire réfléchie par une surface"),
       ("effet de serre", "absorption du rayonnement infrarouge terrestre par certains gaz"), ("puits de carbone", "réservoir qui absorbe plus de CO₂ qu’il n’en rejette"),
       ("glaciation", "période froide avec extension des calottes glaciaires"), ("rapport isotopique de l’oxygène", "indicateur des températures passées dans les glaces")]
ECO_T = ["Les forêts et les océans sont des puits de carbone.", "La neige fraîche a un albédo élevé.", "La photosynthèse consomme du CO₂ et rejette du O₂.",
         "Les décomposeurs restituent des ions minéraux au sol.", "La combustion des énergies fossiles augmente la teneur en CO₂ de l’atmosphère.",
         "Une plante cultivée est le résultat d’une sélection par l’humain.", "La fonte des glaces diminue l’albédo de la Terre.", "La sève brute circule dans le xylème."]
ECO_F = ["Les forêts rejettent plus de CO₂ qu’elles n’en absorbent.", "La neige fraîche a un albédo faible.", "La photosynthèse consomme du O₂ et rejette du CO₂.",
         "Les décomposeurs fabriquent de la matière organique à partir de la lumière.", "La combustion des énergies fossiles diminue le CO₂ atmosphérique.",
         "Une plante cultivée est identique à son ancêtre sauvage.", "La fonte des glaces augmente l’albédo de la Terre.", "La sève brute circule dans le phloème."]


@mk("s_eco")
def s_eco(R, lv):
    k = R.random()
    if k < 0.55:
        return tab(R, ECO, "Que désigne le terme « %s » ?", "Quel terme correspond à cette définition : %s ?", "%s : %s.")
    if k < 0.8:
        return vf(R, "les écosystèmes et le climat", ECO_T, ECO_F)
    E = R.choice([1000, 2000, 5000, 10000, 20000, 50000])
    r = R.choice([0.1, 0.1, 0.2])
    n = R.choice([1, 2, 3])
    out = E * r ** n
    return nq("Dans une chaîne alimentaire, environ %d %% de l’énergie passe d’un niveau au suivant. Les producteurs contiennent %s kJ. Combien en reste-t-il %d niveau%s plus haut ?" % (r * 100, num(E), n, "x" if n > 1 else ""),
              out, [E * r, E * (1 - r) ** n, E / (n + 1)], "kJ", "%s × %s^%d = <b>%s kJ</b> : à chaque niveau, l’essentiel de l’énergie est perdu (respiration, chaleur)." % (num(E), num(r), n, num(out)))


TERRE = [("épicentre", "point de la surface situé à la verticale du foyer d’un séisme"), ("foyer", "lieu en profondeur où la rupture d’un séisme se produit"),
         ("magnitude", "mesure de l’énergie libérée par un séisme"), ("intensité", "mesure des effets d’un séisme en un lieu donné"),
         ("sismographe", "appareil qui enregistre les ondes sismiques"), ("plaque lithosphérique", "morceau rigide de la surface terrestre qui se déplace"),
         ("volcan effusif", "volcan qui émet des coulées de lave fluide"), ("volcan explosif", "volcan qui projette des cendres et des nuées ardentes"),
         ("érosion", "usure des roches par l’eau, le vent ou la glace"), ("sédimentation", "dépôt de particules qui forment des couches"),
         ("climat", "conditions météorologiques moyennes sur au moins trente ans"), ("météo", "temps qu’il fait à un endroit et à un moment donnés"),
         ("aléa", "probabilité qu’un phénomène naturel se produise"), ("risque", "croisement d’un aléa et des enjeux humains exposés")]
TERRE_T = ["La magnitude d’un séisme ne dépend pas de la distance à l’épicentre.", "Les volcans explosifs ont une lave visqueuse.",
           "Le climat se décrit sur plusieurs décennies.", "Les plaques se déplacent de quelques centimètres par an.", "Un risque n’existe que si des personnes ou des biens sont exposés."]
TERRE_F = ["La magnitude d’un séisme diminue quand on s’éloigne de l’épicentre.", "Les volcans explosifs ont une lave très fluide.",
           "Le climat se décrit sur une seule journée.", "Les plaques se déplacent de plusieurs kilomètres par an.", "Un aléa et un risque désignent exactement la même chose."]


@mk("b_terre")
def b_terre(R, lv):
    k = R.random()
    if k < 0.5:
        return tab(R, TERRE, "Que désigne le terme « %s » ?", "Quel terme correspond à cette définition : %s ?", "%s : %s.")
    if k < 0.75:
        return vf(R, "la planète Terre", TERRE_T, TERRE_F)
    v = R.choice([1, 2, 2.5, 3, 4, 5, 6, 8, 10])
    t = R.choice([1000, 10000, 100000, 1000000])
    d = v * t / 100000
    return nq("Une plaque se déplace de %s cm par an. Quelle distance parcourt-elle en %s ans ?" % (num(v), num(t, 7)), d, [v * t, v * t / 1000, d * 10], "km",
              "%s cm × %s = %s cm = <b>%s km</b>." % (num(v), num(t, 7), num(v * t, 9), num(d)))


CORPS = [("FC", "fréquence cardiaque, en battements par minute"), ("VES", "volume de sang éjecté par le ventricule à chaque battement"),
         ("débit cardiaque", "volume de sang éjecté par le cœur en une minute"), ("ventilation", "renouvellement de l’air dans les poumons"),
         ("alvéoles pulmonaires", "lieu des échanges gazeux entre l’air et le sang"), ("enzymes digestives", "protéines qui découpent les aliments en nutriments"),
         ("villosités intestinales", "replis de l’intestin qui augmentent la surface d’absorption"), ("microbiote", "ensemble des micro-organismes vivant dans l’intestin"),
         ("neurone", "cellule qui transmet les messages nerveux"), ("synapse", "zone de communication entre deux neurones"),
         ("récepteur sensoriel", "structure qui capte une stimulation"), ("antigène", "molécule reconnue comme étrangère par l’organisme")]


@mk("b_corps")
def b_corps(R, lv):
    k = R.random()
    if k < 0.5:
        return tab(R, CORPS, "Que désigne « %s » ?", "Quel terme correspond à cette définition : %s ?", "%s : %s.")
    fc = R.choice([60, 70, 75, 80, 100, 120, 150, 180])
    ves = R.choice([60, 70, 80, 90, 100])
    q = fc * ves / 1000
    return nq("Au repos ou à l’effort, le cœur bat %d fois par minute et éjecte %d mL par battement. Quel est le débit cardiaque ?" % (fc, ves), q, [fc * ves, fc / ves, fc + ves / 10], "L/min",
              "Débit = FC × VES = %d × %d mL = %s mL/min = <b>%s L/min</b>." % (fc, ves, num(fc * ves, 6), num(q)))


GRAM = [  # (phrase, catégorie, groupe)
    ("Viendras-tu demain ?", "interrogation totale", "I"), ("Est-ce que tu viendras demain ?", "interrogation totale", "I"), ("Tu viens demain ?", "interrogation totale", "I"),
    ("Où vas-tu ?", "interrogation partielle", "I"), ("Quand partirez-vous ?", "interrogation partielle", "I"), ("Qui a frappé ?", "interrogation partielle", "I"),
    ("Pourquoi riez-vous ?", "interrogation partielle", "I"), ("Je me demande s’il viendra.", "interrogation indirecte", "I"), ("Dis-moi où tu vas.", "interrogation indirecte", "I"),
    ("Il ignore pourquoi elle est partie.", "interrogation indirecte", "I"),
    ("Il ne mange pas.", "négation totale", "N"), ("Je ne l’ai point vu.", "négation totale", "N"), ("Il ne vient jamais.", "négation partielle", "N"),
    ("Je ne vois personne.", "négation partielle", "N"), ("Rien ne bouge.", "négation partielle", "N"), ("Il ne reste plus de pain.", "négation partielle", "N"),
    ("Il ne mange que des fruits.", "négation restrictive", "N"), ("Je n’ai que dix euros.", "négation restrictive", "N"), ("Elle ne lit que des romans.", "négation restrictive", "N"),
    ("Je crains qu’il ne pleuve.", "ne explétif", "N"), ("Il est plus grand que je ne le pensais.", "ne explétif", "N"),
    ("Le livre que je lis est passionnant.", "subordonnée relative", "S"), ("L’homme qui parle est mon oncle.", "subordonnée relative", "S"),
    ("La ville où je suis né est petite.", "subordonnée relative", "S"), ("Je pense qu’il a raison.", "subordonnée complétive", "S"),
    ("Elle souhaite que tu viennes.", "subordonnée complétive", "S"), ("Il dit qu’il est fatigué.", "subordonnée complétive", "S"),
    ("Quand il pleut, je lis.", "subordonnée circonstancielle", "S"), ("Je reste parce qu’il pleut.", "subordonnée circonstancielle", "S"),
    ("Bien qu’il soit tard, il travaille.", "subordonnée circonstancielle", "S"), ("Si tu veux, nous partirons.", "subordonnée circonstancielle", "S"),
    ("Je l’ai vu partir.", "subordonnée infinitive", "S"), ("J’entends les oiseaux chanter.", "subordonnée infinitive", "S"),
    ("Le soleil s’étant levé, nous partîmes.", "subordonnée participiale", "S"), ("La pluie cessant, ils sortirent.", "subordonnée participiale", "S"),
]


@mk("f_gram")
def f_gram(R, lv):
    p, c, g = R.choice(GRAM)
    opts = sorted({x[1] for x in GRAM if x[2] == g and x[1] != c})
    if len(opts) < 3:
        opts += sorted({x[1] for x in GRAM if x[2] != g})
    w = R.sample(opts[:max(3, len(opts))], 3) if len([o for o in opts if o]) >= 3 else None
    lab = {"I": "Quel type d’interrogation", "N": "Quel type de négation", "S": "Quel type de proposition subordonnée"}[g]
    return w and it("%s trouve-t-on dans la phrase « %s » ?" % (lab, p), c, w, "« %s » : <b>%s</b>." % (p, c))


# ============================================================ générateurs supplémentaires
@mk("s_strati")
def s_strati(R, lv):
    """ordre chronologique : couches superposées, faille et intrusion"""
    n = R.choice([3, 4, 4, 5])
    lay = R.sample("ABCDEGHK", n)              # de bas en haut
    cut = R.randint(1, n - 1)                  # la faille F coupe les couches 0..cut-1, recouverte par lay[cut:]
    order = lay[:cut] + ["F"] + lay[cut:]
    desc = "De bas en haut : %s. Une faille F coupe les couches %s mais pas %s." % (", ".join(lay), ", ".join(lay[:cut]), ", ".join(lay[cut:]))
    ans = ", ".join(order)
    w = set()
    tries = 0
    while len(w) < 3 and tries < 50:
        tries += 1
        o = list(order)
        if R.random() < 0.5:
            i = R.randrange(len(o) - 1)
            o[i], o[i + 1] = o[i + 1], o[i]
        else:
            o = o[::-1]
        if o != order:
            w.add(", ".join(o))
    if len(w) < 3:
        return None
    return it("%s Dans quel ordre (du plus ancien au plus récent) se sont formés ces éléments ?" % desc, ans, sorted(w),
              "Superposition : les couches du bas sont les plus anciennes. Recoupement : F est plus récente que %s et plus ancienne que %s. Ordre : <b>%s</b>." % (", ".join(lay[:cut]), ", ".join(lay[cut:]), ans))


@mk("s_climat")
def s_climat(R, lv):
    k = R.choice(["co2", "co2", "temp"])
    if k == "co2":
        y1 = R.choice([1960, 1970, 1980, 1990, 2000])
        y2 = R.choice([2010, 2015, 2020, 2024])
        c1 = {1960: 317, 1970: 326, 1980: 339, 1990: 354, 2000: 370}[y1]
        c2 = {2010: 390, 2015: 401, 2020: 414, 2024: 424}[y2]
        v = (c2 - c1) / (y2 - y1)
        return nq("La teneur en CO₂ de l’atmosphère est passée d’environ %d ppm en %d à %d ppm en %d. Quelle est l’augmentation moyenne par an ?" % (c1, y1, c2, y2), v,
                  [c2 - c1, (c2 - c1) / 10, c2 / y2], "ppm/an", "(%d − %d) ÷ (%d − %d) = <b>%s ppm/an</b>." % (c2, c1, y2, y1, num(v)))
    a = R.choice([0.2, 0.3, 0.5, 0.6, 0.8, 0.9, 1.1, 1.2])
    n = R.choice([20, 30, 40, 50, 100])
    return nq("La température moyenne a augmenté de %s °C en %d ans. Quelle est la hausse moyenne par décennie ?" % (num(a), n), a / n * 10, [a / n, a * 10, a / 10], "°C",
              "%s °C ÷ %d décennies = <b>%s °C par décennie</b>." % (num(a), n // 10, num(a / n * 10)))


@mk("b_seisme")
def b_seisme(R, lv):
    k = R.choice(["dist", "dist", "temps"])
    vp, vs = 6, 3.5
    if k == "dist":
        dt = R.choice([5, 7, 10, 12, 14, 20, 25, 30, 35, 40, 50, 60])
        d = dt * vp * vs / (vp - vs)
        return nq("Une station enregistre les ondes S %d s après les ondes P (vP = 6 km/s ; vS = 3,5 km/s). À quelle distance est l’épicentre ?" % dt, d, [dt * vp, dt * vs, dt * (vp - vs)], "km",
                  "d = Δt × vP × vS ÷ (vP − vS) = %d × 6 × 3,5 ÷ 2,5 = <b>%s km</b>." % (dt, num(d)))
    d = R.choice([30, 60, 90, 120, 180, 240, 300, 360, 600])
    t = d / vp
    return nq("Les ondes P se propagent à 6 km/s. Combien de temps mettent-elles pour parcourir %d km ?" % d, t, [d * vp, d / 3.5, vp / d], "s",
              "t = d ÷ v = %d ÷ 6 = <b>%s s</b>." % (d, num(t)))


@mk("b_ventil")
def b_ventil(R, lv):
    fr = R.choice([12, 14, 15, 16, 18, 20, 25, 30, 35, 40])
    vc = R.choice([0.4, 0.5, 0.6, 0.8, 1, 1.5, 2])
    v = fr * vc
    return nq("Une personne respire %d fois par minute et inspire %s L d’air à chaque mouvement. Quel volume d’air est ventilé par minute ?" % (fr, num(vc)), v, [fr / vc, fr + vc, v / 60], "L/min",
              "Débit ventilatoire = fréquence × volume courant = %d × %s = <b>%s L/min</b>." % (fr, num(vc), num(v)))


@mk("p_son")
def p_son(R, lv):
    e = R.choice([-11, -10, -9, -8, -7, -6, -5, -4, -3, -2])
    m = R.choice([1, 2, 5])
    I = m * 10 ** e
    L = 10 * math.log10(I / 1e-12)
    return nq("L’intensité sonore vaut %s W/m² (I₀ = 10⁻¹² W/m²). Quel est le niveau d’intensité sonore, arrondi à l’unité ?" % num(I), round(L), [round(L) + 10, round(L / 10), -e * 10], "dB",
              "L = 10 log(I ÷ I₀) = 10 log(%s ÷ 10⁻¹²) ≈ <b>%d dB</b>." % (num(I), round(L)), d=4)


FONC = [("Le chat boit <u>du lait</u>.", "complément d’objet direct"), ("Elle lit <u>un roman</u>.", "complément d’objet direct"), ("Je regarde <u>la mer</u>.", "complément d’objet direct"),
        ("Il pense <u>à ses vacances</u>.", "complément d’objet indirect"), ("Nous parlons <u>de ce film</u>.", "complément d’objet indirect"), ("Elle obéit <u>à ses parents</u>.", "complément d’objet indirect"),
        ("Le ciel est <u>bleu</u>.", "attribut du sujet"), ("Ils semblent <u>fatigués</u>.", "attribut du sujet"), ("Elle deviendra <u>médecin</u>.", "attribut du sujet"),
        ("Il travaille <u>le soir</u>.", "complément circonstanciel"), ("Nous partirons <u>en train</u>.", "complément circonstanciel"), ("Elle chante <u>dans le jardin</u>.", "complément circonstanciel"),
        ("<u>Le vent</u> souffle fort.", "sujet"), ("Hier, <u>mes amis</u> sont venus.", "sujet"), ("Dans la cour jouent <u>les enfants</u>.", "sujet"),
        ("La maison <u>de mon voisin</u> est grande.", "complément du nom"), ("Un verre <u>d’eau</u> suffira.", "complément du nom"),
        ("Paris, <u>capitale de la France</u>, attire les touristes.", "apposition"), ("Victor Hugo, <u>poète engagé</u>, s’exila.", "apposition"),
        ("Le roman a été écrit <u>par Flaubert</u>.", "complément d’agent"), ("La ville est entourée <u>de remparts</u>.", "complément d’agent")]


@mk("f_fonctions")
def f_fonctions(R, lv):
    p, f = R.choice(FONC)
    w = sorted({x[1] for x in FONC if x[1] != f})
    return it("Quelle est la fonction du groupe souligné : %s" % p, f, R.sample(w, 3), "%s → <b>%s</b>." % (p, f))


@mk("s_enzyme")
def s_enzyme(R, lv):
    k = R.choice(["v", "opt", "opt"])
    if k == "v":
        p = R.choice([12, 18, 24, 30, 36, 45, 60, 90, 120])
        t = R.choice([2, 3, 4, 5, 6, 10])
        return nq("En %d min, une enzyme produit %d µmol de produit (au début de la réaction). Quelle est la vitesse initiale ?" % (t, p), p / t, [p * t, t / p, p / t / 60], "µmol/min",
                  "v₀ = %d ÷ %d = <b>%s µmol/min</b>." % (p, t, num(p / t)))
    kind = R.choice(["température", "pH"])
    if kind == "température":
        xs = [10, 20, 30, 37, 45, 55, 65]
        best = R.choice([30, 37, 45])
        unit = "°C"
    else:
        xs = [2, 3, 4, 5, 6, 7, 8, 9, 10]
        best = R.choice([2, 5, 7, 8])
        unit = ""
    act = [max(0, 100 - abs(x - best) * (3 if kind == "température" else 22) - R.randint(0, 4)) if x != best else 100 for x in xs]
    tb = "<div class='sn-tw'><table class='sn-table'><tr><th>%s</th>%s</tr><tr><th>Activité (%%)</th>%s</tr></table></div>" % (
        kind.capitalize(), "".join("<td>%s</td>" % num(x) for x in xs), "".join("<td>%d</td>" % a for a in act))
    ws = [x for x in xs if x != best]
    w = R.sample(ws, 3)
    fm = lambda x: num(x) + ((NB + unit) if unit else "")
    return it("D’après le tableau, quel est l’optimum de %s de cette enzyme ?%s" % (kind, tb), fm(best), [fm(x) for x in w],
              "L’activité est maximale (100 %%) pour %s = <b>%s</b>." % (kind, fm(best)))


@mk("s_photo")
def s_photo(R, lv):
    k = R.choice(["o2", "mois"])
    if k == "o2":
        v = R.choice([2, 3, 4, 5, 6, 8, 10, 12])
        t = R.choice([5, 10, 15, 20, 30])
        return nq("Une plante aquatique éclairée dégage %s mL de dioxygène en %d min. Quel volume dégage-t-elle en 1 h à ce rythme ?" % (num(v), t), v * 60 / t, [v * t, v * 60, v / t], "mL",
                  "%s mL × (60 ÷ %d) = <b>%s mL</b> : la photosynthèse rejette du dioxygène." % (num(v), t, num(v * 60 / t)))
    mois = ["janv.", "mars", "mai", "juil.", "sept.", "nov."]
    base = R.choice([410, 415, 420])
    vals = [base + 3, base + 5, base + 6, base + 1, base - 2, base + 1]
    tb = "<div class='sn-tw'><table class='sn-table'><tr><th>Mois</th>%s</tr><tr><th>CO₂ (ppm)</th>%s</tr></table></div>" % (
        "".join("<td>%s</td>" % m for m in mois), "".join("<td>%d</td>" % v for v in vals))
    return it("Ces mesures de CO₂ ont été faites dans l’hémisphère Nord. En quelle saison la teneur est-elle la plus basse, et pourquoi ?%s" % tb,
              "fin d’été : la photosynthèse des végétaux a absorbé beaucoup de CO₂",
              ["fin d’été : la respiration des végétaux a rejeté beaucoup de CO₂", "printemps : les volcans sont moins actifs", "hiver : la photosynthèse est maximale"],
              "Le minimum (%d ppm en septembre) suit la saison de croissance des végétaux, qui absorbent le CO₂ par photosynthèse." % min(vals))


VERBES = {"parler": ["parle", "parles", "parle", "parlons", "parlez", "parlent"], "finir": ["finis", "finis", "finit", "finissons", "finissez", "finissent"],
          "venir": ["viens", "viens", "vient", "venons", "venez", "viennent"], "aller": ["vais", "vas", "va", "allons", "allez", "vont"],
          "prendre": ["prends", "prends", "prend", "prenons", "prenez", "prennent"], "vouloir": ["veux", "veux", "veut", "voulons", "voulez", "veulent"],
          "chanter": ["chante", "chantes", "chante", "chantons", "chantez", "chantent"], "lire": ["lis", "lis", "lit", "lisons", "lisez", "lisent"],
          "partir": ["pars", "pars", "part", "partons", "partez", "partent"], "écouter": ["écoute", "écoutes", "écoute", "écoutons", "écoutez", "écoutent"],
          "répondre": ["réponds", "réponds", "répond", "répondons", "répondez", "répondent"], "jouer": ["joue", "joues", "joue", "jouons", "jouez", "jouent"]}
PRO = ["je", "tu", "il", "nous", "vous", "ils"]


@mk("f_transfo")
def f_transfo(R, lv):
    v = R.choice(sorted(VERBES))
    i = R.choice([1, 2, 3, 4, 5])
    f = VERBES[v][i]
    p = PRO[i]
    k = R.choice(["inv", "neg", "neg2"])
    if k == "inv":
        t = "-t-" if p == "il" and f[-1] in "ae" else "-"
        a = "%s%s%s ?" % (f.capitalize(), t, p)
        w = ["%s-%s ?" % (f.capitalize(), p) if t == "-t-" else "%s-t-%s ?" % (f.capitalize(), p), "%s %s ?" % (p.capitalize(), f), "Est-ce que %s %s ?" % (p, f)]
        if a in w:
            return None
        return it("Quelle est l’interrogation totale par inversion du sujet de « %s %s. » ?" % (p.capitalize(), f), a, w,
                  "Inversion : verbe-pronom%s → <b>%s</b>." % (" avec un -t- euphonique entre deux voyelles" if t == "-t-" else "", a))
    neg = R.choice(["ne… pas", "ne… jamais", "ne… plus"]) if k == "neg" else "ne… que"
    w2 = neg.split("… ")[1]
    ne = "n’" if f[0] in "aeiouéè" else "ne "
    if neg == "ne… que":
        return None
    a = "%s %s%s %s." % (p.capitalize(), ne, f, w2)
    wr = ["%s %s %s." % (p.capitalize(), f, w2), "%s %s%s." % (p.capitalize(), ne, f), "%s ne %s %s." % (p.capitalize(), w2, f)]
    return it("Mets la phrase « %s %s. » à la forme négative avec « %s »." % (p.capitalize(), f, neg), a, wr,
              "La négation encadre le verbe conjugué : <b>%s</b>%s." % (a, " (élision : n’)" if ne == "n’" else ""))


# ============================================================ générateurs pour les unités encore riches en associations
@mk("p_ondes3")
def p_ondes3(R, lv):
    k = R.choice(["verg", "verg2", "gamma", "doppler", "retard"])
    if k == "verg":
        f = R.choice([0.05, 0.1, 0.125, 0.2, 0.25, 0.4, 0.5, 1])
        return nq("Une lentille convergente a une distance focale de %s cm. Quelle est sa vergence ?" % num(f * 100), 1 / f, [f, f * 100, 1 / (f * 100)], "δ",
                  "C = 1 ÷ f′ (en m) = 1 ÷ %s = <b>%s δ</b>." % (num(f), num(1 / f)))
    if k == "verg2":
        C = R.choice([2, 4, 5, 8, 10, 20, 25, 40])
        return nq("Une lentille a une vergence de %d δ. Quelle est sa distance focale ?" % C, 100 / C, [C, C / 100, 1000 / C], "cm",
                  "f′ = 1 ÷ C = 1 ÷ %d = %s m = <b>%s cm</b>." % (C, num(1 / C), num(100 / C)))
    if k == "gamma":
        ab = R.choice([1, 2, 3, 4, 5])
        g = R.choice([-0.5, -2, -3, -4, 2, 3, 0.25, -0.25])
        return nq("Un objet de %d cm donne une image de grandissement γ = %s. Quelle est la taille de l’image (en valeur absolue) ?" % (ab, num(g)), abs(g) * ab, [ab / abs(g), ab + abs(g), abs(g)], "cm",
                  "A′B′ = |γ| × AB = %s × %d = <b>%s cm</b>%s." % (num(abs(g)), ab, num(abs(g) * ab), " ; γ négatif : image renversée" if g < 0 else ""))
    if k == "doppler":
        f = R.choice([400, 500, 600, 800, 1000])
        vs = R.choice([10, 17, 20, 34, 40])
        ap = R.random() < 0.5
        fr = f * 340 / (340 - vs) if ap else f * 340 / (340 + vs)
        return nq("Une source émet un son de %d Hz et %s d’un observateur immobile à %d m/s (son : 340 m/s). Quelle fréquence perçoit-il (f′ = f × v ÷ (v %s vs)) ?" % (f, "se rapproche" if ap else "s’éloigne", vs, "−" if ap else "+"),
                  fr, [f * 340 / (340 + vs) if ap else f * 340 / (340 - vs), f, f * vs / 340], "Hz", "f′ = %d × 340 ÷ %d = <b>%s Hz</b>." % (f, 340 - vs if ap else 340 + vs, num(fr)))
    v = R.choice([340, 1500])
    d = R.choice([17, 34, 68, 102, 150, 300, 750, 1500])
    return nq("Une onde se propage à %d m/s. Quel est le retard entre deux points distants de %d m ?" % (v, d), d / v, [d * v, v / d, d / v * 1000], "s",
              "τ = d ÷ v = %d ÷ %d = <b>%s s</b>." % (d, v, num(d / v)))


@mk("s_eco2")
def s_eco2(R, lv):
    k = R.choice(["rend", "albedo", "albedo2", "rdt"])
    if k == "rend":
        b1 = R.choice([2000, 5000, 8000, 10000, 20000, 40000])
        r = R.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2])
        b2 = b1 * r
        return nq("Les végétaux d’une prairie produisent %s kg de biomasse par an et les herbivores %s kg. Quel est le rendement écologique de ce transfert ?" % (num(b1, 6), num(b2, 6)), r * 100,
                  [b1 / b2, (1 - r) * 100, r], "%", "Rendement = %s ÷ %s = %s, soit <b>%s %%</b>." % (num(b2, 6), num(b1, 6), num(r), num(r * 100)))
    if k in ("albedo", "albedo2"):
        E = R.choice([340, 342, 1000, 500, 800])
        a, surf = R.choice([(0.85, "de la neige fraîche"), (0.6, "d’un glacier"), (0.3, "d’une prairie"), (0.15, "d’une forêt"), (0.06, "de l’océan"), (0.35, "d’un désert de sable")])
        if k == "albedo":
            return nq("Une surface %s (albédo %s) reçoit %d W/m². Quelle puissance réfléchit-elle par m² ?" % (surf, num(a), E), a * E, [(1 - a) * E, E / a, a], "W/m²",
                      "Puissance réfléchie = albédo × puissance reçue = %s × %d = <b>%s W/m²</b>." % (num(a), E, num(a * E)))
        return nq("Une surface %s (albédo %s) reçoit %d W/m². Quelle puissance absorbe-t-elle par m² ?" % (surf, num(a), E), (1 - a) * E, [a * E, E, E * (1 + a)], "W/m²",
                  "Absorbée = (1 − albédo) × reçue = %s × %d = <b>%s W/m²</b>." % (num(1 - a), E, num((1 - a) * E)))
    s = R.choice([10, 20, 25, 50, 100, 150])
    y = R.choice([5, 6, 7, 8, 9, 10])
    return nq("Un agriculteur récolte %s tonnes de blé sur %d hectares. Quel est le rendement ?" % (num(s * y), s), y, [s * y * s, s / (s * y), s * y], "t/ha",
              "Rendement = %s t ÷ %d ha = <b>%s t/ha</b>." % (num(s * y), s, num(y)))


@mk("b_vivant2")
def b_vivant2(R, lv):
    k = R.choice(["bact", "bact", "punnett", "o2"])
    if k == "bact":
        t = R.choice([20, 30])
        n0 = R.choice([1, 10, 100, 1000])
        h = R.choice([1, 2, 3])
        n = h * 60 // t
        N = n0 * 2 ** n
        return nq("Une population de %s bactéries se divise toutes les %d min. Combien y a-t-il de bactéries au bout de %d h (si rien ne limite la croissance) ?" % (num(n0, 6), t, h), N,
                  [n0 * 2 * n, n0 * n * n, n0 * 2 ** (n - 1)], "bactéries", "%d h = %d divisions : %s × 2^%d = <b>%s</b>." % (h, n, num(n0, 6), n, num(N, 9)), d=9)
    if k == "punnett":
        cas = R.choice([("Aa", "Aa", 25, "aa"), ("Aa", "aa", 50, "aa"), ("AA", "aa", 0, "aa"), ("Aa", "AA", 0, "aa")])
        p1, p2, pc, g = cas
        return it("Un parent %s et un parent %s ont un enfant (a : allèle récessif d’une maladie). Quelle est la probabilité que l’enfant soit %s, donc malade ?" % (p1, p2, g),
                  "%d %%" % pc, ["%d %%" % x for x in [0, 25, 50, 75, 100] if x != pc][:3],
                  "Tableau de croisement : %s × %s → probabilité d’avoir %s = <b>%d %%</b>." % (p1, p2, g, pc))
    v = R.choice([0.2, 0.25, 0.3, 0.5, 1, 1.5, 2])
    t = R.choice([5, 10, 15, 20, 30, 60])
    return nq("Un animal consomme %s mL de dioxygène par minute. Combien en consomme-t-il en %d min ?" % (num(v), t), v * t, [v / t, v + t, v * t * 60], "mL",
              "%s × %d = <b>%s mL</b> : la respiration consomme du dioxygène en continu." % (num(v), t, num(v * t)))


@mk("b_corps2")
def b_corps2(R, lv):
    k = R.choice(["kj", "kj", "part"])
    if k == "kj":
        g, l, p = R.choice([10, 20, 30, 40, 50, 60]), R.choice([2, 5, 8, 10, 15, 20]), R.choice([3, 5, 8, 10, 12])
        E = 17 * g + 38 * l + 17 * p
        return nq("Un repas apporte %d g de glucides, %d g de lipides et %d g de protéines (glucides et protéines : 17 kJ/g ; lipides : 38 kJ/g). Quelle énergie apporte-t-il ?" % (g, l, p), E,
                  [17 * (g + l + p), 38 * (g + l + p), g + l + p], "kJ", "17 × %d + 38 × %d + 17 × %d = <b>%s kJ</b>." % (g, l, p, num(E, 6)), d=6)
    besoin = R.choice([8000, 9000, 10000, 11000, 12000])
    e = R.choice([2000, 2500, 3000, 3600, 4000])
    return nq("Un adolescent a besoin d’environ %s kJ par jour. Quel pourcentage de ce besoin couvre un repas de %s kJ ?" % (num(besoin, 6), num(e, 6)), e / besoin * 100,
              [besoin / e, e / besoin, (besoin - e) / besoin * 100], "%", "%s ÷ %s = <b>%s %%</b>." % (num(e, 6), num(besoin, 6), num(e / besoin * 100)))


@mk("p_ondes4")
def p_ondes4(R, lv):
    k = R.choice(["radio", "ev", "T"])
    if k == "radio":
        f = R.choice([88, 90, 95.5, 100, 104, 107.5, 2400, 5000, 900, 1800]) * 1e6
        lam = 3e8 / f
        return nq("Une antenne émet une onde électromagnétique de fréquence %s MHz. Quelle est sa longueur d’onde (c = 3,0 × 10⁸ m/s) ?" % num(f / 1e6), lam, [f / 3e8, 3e8 * f, lam * 1000], "m",
                  "λ = c ÷ f = 3,0 × 10⁸ ÷ %s = <b>%s m</b>." % (num(f), num(lam)))
    if k == "ev":
        lam = R.choice([380, 400, 420, 450, 480, 500, 520, 550, 580, 600, 620, 650, 680, 700, 750]) * 1e-9
        E = 6.63e-34 * 3e8 / lam / 1.6e-19
        return nq("Quelle est l’énergie, en électronvolts, d’un photon de longueur d’onde %s nm (h c = 1,99 × 10⁻²⁵ J·m ; 1 eV = 1,6 × 10⁻¹⁹ J) ?" % num(lam * 1e9), E,
                  [E * 1.6e-19, 1 / E, E * 2], "eV", "E = h c ÷ λ = %s J, soit <b>%s eV</b>." % (num(E * 1.6e-19), num(E)))
    f = R.choice([50, 100, 250, 440, 500, 1000, 2000, 5000, 10000, 20000])
    return nq("Quelle est la période d’un signal de fréquence %s Hz ?" % num(f, 6), 1 / f, [f, 1000 / f, 1 / f * 1000], "s", "T = 1 ÷ f = 1 ÷ %s = <b>%s s</b>." % (num(f, 6), num(1 / f)))


@mk("s_eco3")
def s_eco3(R, lv):
    k = R.choice(["flux", "flux", "co2"])
    if k == "flux":
        a = R.choice([1, 1.5, 2, 2.5, 3, 4, 5])
        s = R.choice([50, 100, 200, 500, 1000, 2000, 5000])
        return nq("Une forêt stocke environ %s tonnes de carbone par hectare et par an. Combien en stocke-t-elle chaque année sur %s ha ?" % (num(a), num(s, 6)), a * s,
                  [a + s, s / a, a * s * 10], "t", "%s × %s = <b>%s t de carbone</b> par an." % (num(a), num(s, 6), num(a * s, 6)), d=6)
    c = R.choice([1, 2, 5, 10, 12, 20, 50, 100])
    return nq("La combustion de %s t de carbone produit combien de tonnes de CO₂ (M(C) = 12 g/mol, M(CO₂) = 44 g/mol) ?" % num(c), c * 44 / 12, [c * 12 / 44, c, c * 44], "t",
              "Chaque C donne un CO₂ : %s × 44 ÷ 12 = <b>%s t</b>." % (num(c), num(c * 44 / 12)))


@mk("b_vivant3")
def b_vivant3(R, lv):
    k = R.choice(["micro", "micro", "taille", "o2air"])
    if k == "micro":
        ob = R.choice([4, 10, 40, 100])
        oc = R.choice([5, 10, 15, 20])
        return nq("Un microscope a un objectif ×%d et un oculaire ×%d. Quel est le grossissement total ?" % (ob, oc), ob * oc, [ob + oc, ob * oc * 10, abs(ob - oc) or ob + oc + 1], "fois",
                  "Grossissement = objectif × oculaire = %d × %d = <b>%d</b>." % (ob, oc, ob * oc))
    if k == "taille":
        g = R.choice([40, 100, 400, 1000])
        im = R.choice([2, 4, 5, 8, 10, 20, 40])
        real = im / g * 1000
        return nq("Au grossissement ×%d, une cellule mesure %d mm sur l’image. Quelle est sa taille réelle ?" % (g, im), real, [im * g, real * 10, im / g], "µm",
                  "Taille réelle = %d mm ÷ %d = %s mm = <b>%s µm</b>." % (im, g, num(im / g), num(real)))
    v = R.choice([0.5, 1, 2, 5, 6, 8, 10, 12, 15])
    return nq("L’air contient environ 21 %% de dioxygène. Quel volume de dioxygène y a-t-il dans %s L d’air ?" % num(v), v * 0.21, [v * 0.79, v / 0.21, v * 21], "L",
              "%s × 0,21 = <b>%s L</b>." % (num(v), num(v * 0.21)))
