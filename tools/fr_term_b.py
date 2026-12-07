# -*- coding: utf-8 -*-
"""
France Maths Terminale (spécialité) : unités 8–14
primitives et équations différentielles, calcul intégral, dénombrement, espace (droites et plans), orthogonalité et distances,
loi binomiale, sommes de variables aléatoires et concentration.
"""
import math
from fractions import Fraction as Fr
from fr_ly1 import *  # noqa: F401,F403
from fr_ly1 import d, fq, E, nz, M, L, U, FR, MINUS, dk, sq, pif, loi
from fr_term_a import S, ssub, pw, poly, par


def cc(k):
    return d(k) if k not in (1, -1) else ("" if k == 1 else MINUS)


def ecoef(a, body):
    """a × body où a est une Fraction (1/3 e^x …)"""
    a = Fr(a)
    if a == 1:
        return body
    if a == -1:
        return MINUS + body
    return fq(a) + (" " if a.denominator != 1 else "") + body


# ============================================================ 8. primitives et équations différentielles
def u_primitives(R):
    def s1():
        n1, n2 = R.sample(range(0, 5), 2)
        a, b, c = nz(R, -6, 6) * (n1 + 1), nz(R, -6, 6) * (n2 + 1), R.randint(-9, 9)
        f = poly({n1: a, n2: b} if n1 != n2 else {n1: a})
        if c and 0 not in (n1, n2):
            f = poly({n1: a, n2: b, 0: c})
            F = poly({n1 + 1: Fr(a, n1 + 1), n2 + 1: Fr(b, n2 + 1), 1: c})
        else:
            F = poly({n1 + 1: Fr(a, n1 + 1), n2 + 1: Fr(b, n2 + 1)})
        w = [poly({n1 - 1: a * n1, n2 - 1: b * n2}) if n1 and n2 else poly({max(n1, n2): 1, 0: 1}), poly({n1 + 1: a, n2 + 1: b}), poly({n1 + 1: Fr(a, n1 + 2), n2 + 1: Fr(b, n2 + 2)})]
        return M("Quelle est une primitive de f(x) = %s sur ℝ ?" % f, "F(x) = " + F, ["F(x) = " + x for x in w],
                 "Une primitive de xⁿ est xⁿ⁺¹ ÷ (n + 1) : <b>F(x) = %s</b> (à une constante près)." % F)

    def s2():
        k = R.choice(["exp", "inv", "cos", "sin", "uexp"])
        a, b = nz(R, -6, 6), R.randint(-9, 9)
        u = E((a, "x"), (b, ""))
        if k == "exp":
            ans = ecoef(Fr(1, a), "e" + S(u))
            return M("Quelle est une primitive de f(x) = e%s ?" % S(u), "F(x) = " + ans, ["F(x) = " + x for x in [ecoef(a, "e" + S(u)), "e" + S(u), ecoef(Fr(1, a), "e" + S(E((a, "x"), (b + 1, ""))))]],
                     "Une primitive de e%s est (1 ÷ a)e%s : <b>F(x) = %s</b>." % (S("ax + b"), S("ax + b"), ans))
        if k == "inv":
            if a < 0:
                a = -a
            u = E((a, "x"), (b, ""))
            ans = ecoef(Fr(1, a), "ln(%s)" % u)
            return M("Quelle est une primitive de f(x) = 1 ÷ (%s) sur l’intervalle où %s &gt; 0 ?" % (u, u), "F(x) = " + ans,
                     ["F(x) = " + x for x in [ecoef(a, "ln(%s)" % u), "ln(%s)" % u, "%s ÷ (%s)²" % (MINUS + d(a), u)]],
                     "u′ ÷ u a pour primitive ln u ; ici u′ = %s : <b>F(x) = %s</b>." % (d(a), ans))
        if k in ("cos", "sin"):
            a = R.randint(2, 7) * R.choice([1, -1])
            if k == "cos":
                ans = ecoef(Fr(1, a), "sin(%s)" % E((a, "x")))
                w = [ecoef(a, "sin(%s)" % E((a, "x"))), ecoef(Fr(-1, a), "sin(%s)" % E((a, "x"))), ecoef(Fr(1, a), "cos(%s)" % E((a, "x")))]
            else:
                ans = ecoef(Fr(-1, a), "cos(%s)" % E((a, "x")))
                w = [ecoef(Fr(1, a), "cos(%s)" % E((a, "x"))), ecoef(-a, "cos(%s)" % E((a, "x"))), ecoef(Fr(-1, a), "sin(%s)" % E((a, "x")))]
            return M("Quelle est une primitive de f(x) = %s(%s) ?" % (k, E((a, "x"))), "F(x) = " + ans, ["F(x) = " + x for x in w],
                     "On vérifie en dérivant F : on doit retrouver %s(%s). <b>F(x) = %s</b>." % (k, E((a, "x")), ans))
        c = nz(R, -4, 4)
        ans = ecoef(Fr(1, 1) if c > 0 else Fr(-1, 1), "e" + S(E((c, "x²"))))
        f = "%s e%s" % (E((2 * c, "x")) if c > 0 else E((-2 * c, "x")), S(E((c, "x²"))))
        if c < 0:
            f = MINUS + f
        return M("Quelle est une primitive de f(x) = %s ?" % f, "F(x) = " + ans,
                 ["F(x) = " + x for x in ["e" + S(E((2 * c, "x"))), ecoef(Fr(2 * c), "e" + S(E((c, "x²")))) if c != 1 else "2e" + S("x²"), "x²e" + S(E((c, "x²")))]],
                 "f est de la forme ±u′eᵘ avec u = %s : <b>F(x) = %s</b>." % (E((c, "x²")), ans))

    def s3():
        a, b = nz(R, -6, 6), R.randint(-9, 9)
        x0 = R.randint(-2, 3)
        y0 = R.randint(-9, 9)
        F0 = a * x0 * x0 + b * x0
        C = y0 - F0
        ans = "F(x) = " + E((a, "x²"), (b, "x"), (C, ""))
        return M("Quelle est la primitive F de f(x) = %s telle que F(%s) = %s ?" % (E((2 * a, "x"), (b, "")), d(x0), d(y0)), ans,
                 ["F(x) = " + E((a, "x²"), (b, "x"), (y0, "")), "F(x) = " + E((2 * a, "x²"), (b, "x"), (C, "")), "F(x) = " + E((a, "x²"), (b, "x"), (C + 1, "")), "F(x) = " + E((a, "x²"), (b, "x"), (-C, ""))],
                 "F(x) = %s + C et F(%s) = %s + C = %s, donc C = %s : <b>%s</b>." % (E((a, "x²"), (b, "x")), d(x0), d(F0), d(y0), d(C), ans))

    def s4():
        a = R.choice([n for n in range(-6, 7) if n] + [Fr(1, 2), Fr(-1, 2), Fr(1, 3)])
        k = nz(R, -9, 9)
        ea = "e" + S(E((a, "x")))
        x0 = R.choice([0, 0, 1])
        if x0 == 0:
            ans = "y = " + ecoef(k, ea)
            return M("Quelle est la solution de y′ = %sy telle que y(0) = %s ?" % (cc(a) if Fr(a).denominator == 1 else fq(a), d(k)), ans,
                     ["y = " + x for x in [ecoef(a, "e" + S(E((k, "x")))) if k != a else ecoef(a + 1, ea), ecoef(k, "e" + S(E((-a, "x")))), "%s + e%s" % (d(k), S(E((a, "x")))), ecoef(k, "e" + S("x"))]],
                     "Les solutions sont y = Ce%s ; y(0) = C = %s : <b>%s</b>." % (S(E((a, "x"))), d(k), ans))
        ans = "y = C e" + S(E((a, "x")))
        return M("Quelles sont les solutions sur ℝ de l’équation différentielle y′ = %sy ?" % (cc(a) if Fr(a).denominator == 1 else fq(a)), ans,
                 ["y = C e" + S(E((-a, "x"))), "y = e" + S(E((a, "x"))) + " + C", "y = C x" + S(ssub(a)) if Fr(a).denominator == 1 and a not in (0, 1) else "y = Cx + %s" % fq(a), "y = %s x + C" % fq(a)],
                 "y′ = ay a pour solutions les fonctions x ↦ Ce%s, C réel : <b>%s</b>." % (S("ax"), ans))

    def s5():
        a, b = nz(R, -5, 5), nz(R, -12, 12)
        if Fr(b, a).denominator != 1 and R.random() < 0.5:
            return None
        p = Fr(-b, a)
        k = R.choice(["eq", "gen", "y0"])
        ea = "e" + S(E((a, "x")))
        if k == "eq":
            return M("Quelle est la solution constante de y′ = %s ?" % E((a, "y"), (b, "")), "y = %s" % fq(p), ["y = %s" % fq(-p), "y = %s" % fq(Fr(b, 1)), "y = %s" % fq(Fr(a, b)), "y = 0"],
                     "Constante : y′ = 0, donc %s = 0 et <b>y = %s</b>." % (E((a, "y"), (b, "")), fq(p)))
        if k == "gen":
            ans = "y = C%s %s" % (ea, ("+ " + fq(p)) if p > 0 else ("− " + fq(-p)))
            return M("Quelles sont les solutions de y′ = %s ?" % E((a, "y"), (b, "")), ans,
                     ["y = C%s %s" % (ea, ("+ " + fq(-p)) if -p > 0 else ("− " + fq(p))), "y = C%s %s" % ("e" + S(E((-a, "x"))), ("+ " + fq(p)) if p > 0 else ("− " + fq(-p))), "y = C%s + %s" % (ea, fq(Fr(b, 1)) if b > 0 else "(" + fq(Fr(b, 1)) + ")")],
                     "Solutions : y = Ce%s − b ÷ a avec −b ÷ a = %s : <b>%s</b>." % (S("ax"), fq(p), ans))
        y0 = R.randint(-6, 9)
        C = y0 - p
        if C == 0:
            return None
        ans = "y = %s %s" % (ecoef(C, ea), ("+ " + fq(p)) if p > 0 else ("− " + fq(-p)) if p < 0 else "")
        return M("Quelle est la solution de y′ = %s telle que y(0) = %s ?" % (E((a, "y"), (b, "")), d(y0)), ans.strip(),
                 [("y = %s %s" % (ecoef(y0, ea), ("+ " + fq(p)) if p > 0 else ("− " + fq(-p)) if p < 0 else "")).strip(), ("y = %s %s" % (ecoef(y0 + p, ea), ("+ " + fq(p)) if p > 0 else ("− " + fq(-p)) if p < 0 else "")).strip(),
                  ("y = %s %s" % (ecoef(C, "e" + S(E((-a, "x")))), ("+ " + fq(p)) if p > 0 else ("− " + fq(-p)) if p < 0 else "")).strip()],
                 "y = Ce%s + %s et y(0) = C + %s = %s, donc C = %s : <b>%s</b>." % (S(E((a, "x"))), fq(p), fq(p), d(y0), fq(C), ans.strip()))

    body = L(["F est une <b>primitive</b> de f sur I si F′ = f. Deux primitives diffèrent d’une constante ; une condition F(x₀) = y₀ fixe la constante.",
              "Primitives usuelles : xⁿ → xⁿ⁺¹ ÷ (n + 1) ; e%s → (1 ÷ a)e%s ; u′ ÷ u → ln u (u &gt; 0) ; u′eᵘ → eᵘ ; cos(ax) → (1 ÷ a)sin(ax) ; sin(ax) → −(1 ÷ a)cos(ax)." % (S("ax+b"), S("ax+b")),
              "Les solutions de y′ = ay sont x ↦ Ce%s ; celles de y′ = ay + b sont x ↦ Ce%s − b ÷ a." % (S("ax"), S("ax"))],
             [("y′ = −2y + 6, y(0) = 1", ["solution constante : y = 3", "y = Ce⁻²ˣ + 3", "y(0) = C + 3 = 1"], "y = −2e⁻²ˣ + 3"),
              ("primitive de 1 ÷ (2x + 1) sur ]−1 ÷ 2 ; +∞[", ["u = 2x + 1, u′ = 2", "f = (1 ÷ 2) × u′ ÷ u"], "F(x) = (1 ÷ 2)ln(2x + 1)")],
             [["Primitive de e³ˣ : 3e³ˣ", "C’est (1 ÷ 3)e³ˣ (on vérifie en dérivant)."],
              ["Solution de y′ = 2y + 4 : Ce²ˣ + 2", "La constante est −b ÷ a = −2."],
              ["Oublier la constante C.", "Il y a une infinité de primitives."]])
    faq = [("Comment vérifier une primitive ?", "On la dérive : on doit retrouver exactement f."),
           ("Pourquoi les solutions de y′ = ay sont-elles des exponentielles ?", "Si y = Ceᵃˣ, alors y′ = aCeᵃˣ = ay ; et on montre que ce sont les seules solutions.")]
    return dict(slug="primitives-et-equations-differentielles", dom="F",
                std="Primitives : définition, primitives des fonctions usuelles et de u′eᵘ, u′ ÷ u ; équations différentielles y′ = ay et y′ = ay + b, solution vérifiant une condition initiale",
                title="Primitives et équations différentielles", short="Primitives et équations différentielles",
                meta="Fiches de maths terminale sur les primitives et les équations différentielles : primitives usuelles, constante, y′ = ay et y′ = ay + b. 100 exercices corrigés.",
                kb="F′ = f ; y′ = ay ⇔ y = Ce^(ax)", ks="y′ = ay + b : y = Ce^(ax) − b ÷ a", body=body, faq=faq,
                sets=[("Primitives de polynômes", [(s1, 20)]), ("Primitives usuelles", [(s2, 20)]), ("Condition initiale", [(s3, 20)]),
                      ("Équation y′ = ay", [(s4, 20)]), ("Équation y′ = ay + b", [(s5, 20)])])


# ============================================================ 9. calcul intégral
def integ(cs, a, b):
    F = lambda x: sum(Fr(c) * Fr(x) ** (k + 1) / (k + 1) for k, c in cs.items())
    return F(b) - F(a)


def u_integrale(R):
    def s1():
        cs = {2: R.randint(-3, 3), 1: R.randint(-6, 6), 0: R.randint(-6, 6)}
        if all(v == 0 for v in cs.values()):
            return None
        a = R.randint(-2, 1)
        b = a + R.randint(1, 3)
        v = integ(cs, a, b)
        w = [integ(cs, b, a), integ({k + 1: c * (k + 1) for k, c in cs.items() if k}, a, b) if any(cs[k] for k in (1, 2)) else v + 1, v + cs[0] if cs[0] else v - 1, integ(cs, 0, b)]
        return M("Calcule ∫ de %s à %s de (%s) dx." % (d(a), d(b), poly(cs)), fq(v), [fq(x) for x in w],
                 "Une primitive est F(x) = %s ; F(%s) − F(%s) = <b>%s</b>." % (poly({k + 1: Fr(c, k + 1) for k, c in cs.items()}), d(b), d(a), fq(v)))

    def s2():
        k = R.choice(["exp", "exp", "inv", "inv", "cos"])
        if k == "exp":
            a, b = R.randint(1, 4), R.randint(1, 3)
            ans = ecoef(Fr(1, a), "(e%s − 1)" % S(a * b)) if a != 1 else "e%s − 1" % S(b) if b != 1 else "e − 1"
            return M("Calcule ∫ de 0 à %d de e%s dx." % (b, S(cc(a) + "x")), ans, [ "e%s − 1" % S(a * b) if a != 1 else "e%s" % S(b), ecoef(a, "(e%s − 1)" % S(a * b)) if a != 1 else "e%s + 1" % S(b), ecoef(Fr(1, a), "e" + S(a * b))],
                     "Une primitive est %s ; on calcule entre 0 et %d : <b>%s</b>." % (ecoef(Fr(1, a), "e" + S(cc(a) + "x")), b, ans))
        if k == "inv":
            m = R.randint(2, 12)
            c = R.randint(1, 6)
            ans = "%sln %d" % (cc(c), m)
            return M("Calcule ∫ de 1 à %d de %s dx." % (m, FR(str(c), "x")), ans, ["%s ÷ %d" % (d(c), m) if c != 1 else "1 ÷ %d" % m, "%sln %d" % (cc(c), m - 1), "ln %d" % (c * m) if c != 1 else "ln %d" % (m + 1)],
                     "Une primitive de 1 ÷ x est ln x, et ln 1 = 0 : <b>%s</b>." % ans)
        n = R.choice([1, 2, 3, 6])
        t = Fr(1, n)
        v = math.sin(math.pi * float(t))
        ans = {1: "0", 2: "1", 3: FR("√3", 2), 6: FR(1, 2)}[n]
        return M("Calcule ∫ de 0 à %s de cos x dx." % pif(t), ans, [x for x in ["0", "1", FR("√3", 2), FR(1, 2), FR("√2", 2), MINUS + "1"] if x != ans][:4],
                 "Une primitive de cos est sin : sin(%s) − sin 0 = <b>%s</b>." % (pif(t), ans))

    def s3():
        k = R.choice(["para", "para", "lin"])
        if k == "para":
            r = R.randint(1, 4)
            c = R.randint(1, 3)
            v = Fr(4 * c * r ** 3, 3)
            return M("Calcule l’aire (en unités d’aire) du domaine compris entre l’axe des abscisses et la courbe de f(x) = %s, entre ses deux racines." % E((-c, "x²"), (c * r * r, "")),
                     fq(v), [fq(v / 2), fq(2 * c * r ** 3), fq(Fr(2 * c * r ** 3, 3))], "f ⩾ 0 sur [−%d ; %d] : aire = ∫ de −%d à %d de f(x) dx = <b>%s</b>." % (r, r, r, r, fq(v)))
        a, b = R.randint(1, 5), R.randint(1, 6)
        x1 = R.randint(1, 4)
        v = integ({1: a, 0: b}, 0, x1)
        return M("Calcule l’aire sous la droite y = %s entre x = 0 et x = %d." % (E((a, "x"), (b, "")), x1), fq(v), [fq(v + b), fq(a * x1 + b), fq(Fr(a * x1 * x1, 2))],
                 "C’est un trapèze, ou ∫ de 0 à %d : <b>%s</b>." % (x1, fq(v)))

    def s4():
        cs = {2: R.randint(-3, 3), 1: R.randint(-5, 5), 0: R.randint(-5, 5)}
        a = R.randint(-2, 2)
        b = a + R.randint(1, 4)
        I = integ(cs, a, b)
        m = I / (b - a)
        return M("Quelle est la valeur moyenne de f(x) = %s sur [%s ; %s] ?" % (poly(cs), d(a), d(b)), fq(m), [fq(I), fq(I * (b - a)) if b - a != 1 else fq(I + 1), fq((sum(cs[k] * Fr(a) ** k for k in cs) + sum(cs[k] * Fr(b) ** k for k in cs)) / 2)],
                 "μ = (1 ÷ (%s − %s)) × ∫ f = %s ÷ %d = <b>%s</b>." % (d(b), par(a), fq(I), b - a, fq(m)))

    def s5():
        k = R.choice(["lin", "lin", "chasles", "pos"])
        p, q = R.randint(-9, 9), R.randint(-9, 9)
        if k == "lin":
            al, be = nz(R, -4, 4), nz(R, -4, 4)
            v = al * p + be * q
            return M("On sait que ∫ de 0 à 2 de f = %s et ∫ de 0 à 2 de g = %s. Calcule ∫ de 0 à 2 de (%s) dx." % (d(p), d(q), E((al, "f(x)"), (be, "g(x)"))), d(v),
                     [d(p + q), d(al * p - be * q) if be * q else d(v + 1), d(al * be * p * q) if al * be * p * q != v else d(v - 1)], "Linéarité : %s × %s + %s × %s = <b>%s</b>." % (d(al), par(p), d(be), par(q), d(v)))
        if k == "chasles":
            a, b, c = sorted(R.sample(range(-5, 9), 3))
            return M("∫ de %s à %s de f = %s et ∫ de %s à %s de f = %s. Calcule ∫ de %s à %s de f." % (d(a), d(c), d(p), d(a), d(b), d(q), d(b), d(c)), d(p - q), [d(p + q), d(q - p), d(p)],
                     "Chasles : ∫ de %s à %s = ∫ de %s à %s + ∫ de %s à %s, donc <b>%s</b>." % (d(a), d(c), d(a), d(b), d(b), d(c), d(p - q)))
        a = R.randint(1, 5)
        return M("f est continue et f(x) ⩾ %d sur [0 ; 3]. Que peut-on dire de ∫ de 0 à 3 de f ?" % a, "∫ ⩾ %d" % (3 * a), ["∫ ⩾ %d" % a, "∫ ⩽ %d" % (3 * a), "∫ = %d" % (3 * a)],
                 "Positivité et ordre : ∫ de 0 à 3 de f ⩾ ∫ de 0 à 3 de %d = <b>%d</b>." % (a, 3 * a))

    body = L(["Si f est continue sur [a ; b] et F est une primitive de f, ∫ de a à b de f(x) dx = F(b) − F(a).",
              "Si f ⩾ 0 sur [a ; b], cette intégrale est l’aire (en unités d’aire) sous la courbe. Linéarité : ∫(αf + βg) = α∫f + β∫g ; Chasles : ∫ de a à c = ∫ de a à b + ∫ de b à c.",
              "La valeur moyenne de f sur [a ; b] est μ = (1 ÷ (b − a)) ∫ de a à b de f(x) dx."],
             [("∫ de 0 à 2 de (3x² − 1) dx", ["F(x) = x³ − x", "F(2) − F(0) = 6 − 0"], "6"),
              ("∫ de 1 à e de 1 ÷ x dx", ["F(x) = ln x", "ln e − ln 1 = 1"], "1")],
             [["Calculer F(a) − F(b).", "C’est F(b) − F(a)."],
              ["Aire = intégrale même si f est négative.", "Si f ⩽ 0, l’aire est −∫ f."],
              ["Valeur moyenne = (f(a) + f(b)) ÷ 2", "On divise l’intégrale par la longueur b − a."]])
    faq = [("Pourquoi une intégrale peut-elle être négative ?", "Parce que les parties sous l’axe des abscisses comptent négativement."),
           ("Une intégrale dépend-elle de la primitive choisie ?", "Non : la constante disparaît dans F(b) − F(a).")]
    return dict(slug="calcul-integral", dom="F",
                std="Calcul intégral : intégrale d’une fonction continue positive et aire, intégrale et primitive, linéarité, relation de Chasles, positivité, valeur moyenne",
                title="Calcul intégral : intégrales, aires et valeur moyenne", short="Calcul intégral",
                meta="Fiches de maths terminale sur le calcul intégral : intégrales de polynômes, d’exponentielles et de 1 ÷ x, aires, valeur moyenne, linéarité et Chasles. 100 exercices corrigés.",
                kb="∫ de a à b de f = F(b) − F(a)", ks="Valeur moyenne : (1 ÷ (b − a)) × ∫ f", body=body, faq=faq,
                sets=[("Intégrales de polynômes", [(s1, 20)]), ("Exponentielle, inverse et cosinus", [(s2, 20)]), ("Aires", [(s3, 20)]),
                      ("Valeur moyenne", [(s4, 20)]), ("Linéarité, Chasles et positivité", [(s5, 20)])])


# ============================================================ 10. dénombrement
def C(n, k):
    return math.comb(n, k)


def u_denombrement(R):
    def s1():
        k = R.choice(["code", "code", "menu", "plaque"])
        if k == "code":
            n, p = R.choice([(10, "chiffres"), (26, "lettres"), (2, "bits"), (6, "faces d’un dé")]), R.randint(2, 6)
            v = n[0] ** p
            if v > 10 ** 9:
                return None
            return M("Combien de listes de %d éléments peut-on former avec %d %s (répétitions permises) ?" % (p, n[0], n[1]), d(v), [d(n[0] * p), d(C(n[0], p)) if n[0] >= p else d(v - 1), d(p ** n[0]) if p ** n[0] < 10 ** 9 else d(v * 2)],
                     "Principe multiplicatif : %d%s = <b>%s</b> (p-uplets)." % (n[0], S(p), d(v)))
        if k == "menu":
            a, b, c = R.randint(2, 6), R.randint(2, 8), R.randint(2, 5)
            return M("Un menu comprend une entrée parmi %d, un plat parmi %d et un dessert parmi %d. Combien de menus différents ?" % (a, b, c), d(a * b * c), [d(a + b + c), d(a * b + c), d(a * b * c * 2)],
                     "Principe multiplicatif : %d × %d × %d = <b>%d</b>." % (a, b, c, a * b * c))
        a, b = R.randint(1, 3), R.randint(2, 4)
        v = 26 ** a * 10 ** b
        return M("Un code est formé de %d lettre%s suivie%s de %d chiffres. Combien de codes possibles ?" % (a, "s" if a > 1 else "", "s" if a > 1 else "", b), d(v), [d(26 * a + 10 * b), d(26 ** a + 10 ** b), d(36 ** (a + b)) if 36 ** (a + b) < 10 ** 12 else d(v * 10)],
                 "26%s × 10%s = <b>%s</b>." % (S(a), S(b), d(v)))

    def s2():
        k = R.choice(["arr", "arr", "perm", "ana"])
        if k == "arr":
            n = R.randint(5, 20)
            p = R.randint(2, 4)
            v = math.perm(n, p)
            return M("Une course compte %d participants. Combien de podiums (or, argent, bronze%s) sont possibles ?" % (n, ", 4e place" if p == 4 else "") if p >= 3 else
                     "On choisit un président et un trésorier parmi %d personnes. Combien de choix ?" % n, d(v), [d(C(n, p)), d(n ** p), d(n * p)],
                     "Les rangs comptent et on ne répète pas : %s = <b>%s</b> (arrangements)." % (" × ".join(str(n - i) for i in range(p)), d(v)))
        if k == "perm":
            n = R.randint(3, 10)
            return M("De combien de façons peut-on ranger %d livres différents sur une étagère ?" % n, d(math.factorial(n)), [d(n * n), d(math.factorial(n - 1)), d(2 ** n)],
                     "%d! = <b>%s</b> permutations." % (n, d(math.factorial(n))))
        w = R.choice(["MATHS", "ROUGE", "PIANO", "TIGRE", "LIVRE", "CHAISE", "BLANC", "CRAYON", "PLUME", "NUAGE"])
        n = len(w)
        return M("Combien d’anagrammes (avec ou sans sens) du mot %s peut-on former ? Les lettres sont toutes différentes." % w, d(math.factorial(n)), [d(n * n), d(math.factorial(n - 1)), d(2 ** n)],
                 "%d lettres distinctes : %d! = <b>%s</b>." % (n, n, d(math.factorial(n))))

    def s3():
        n, k = R.randint(5, 30), R.randint(2, 5)
        if k >= n:
            return None
        v = C(n, k)
        ctx = R.choice(["On choisit %d élèves parmi %d pour former un groupe." % (k, n), "On tire simultanément %d boules dans une urne de %d boules." % (k, n), "On choisit %d livres parmi %d pour un voyage." % (k, n)])
        return M("%s Combien de choix possibles ?" % ctx, d(v), [d(math.perm(n, k)), d(n ** k) if n ** k < 10 ** 9 else d(v * 2), d(C(n, k - 1))],
                 "L’ordre ne compte pas : (%d parmi %d) = %d! ÷ (%d! × %d!) = <b>%s</b>." % (k, n, n, k, n - k, d(v)))

    def s4():
        k = R.choice(["parties", "pascal", "sym"])
        if k == "parties":
            n = R.randint(3, 20)
            return M("Combien de parties (sous-ensembles) possède un ensemble à %d éléments ?" % n, d(2 ** n), [d(n * n), d(math.factorial(n)) if n < 11 else d(2 ** n - 1), d(2 * n)],
                     "Chaque élément est dans la partie ou non : 2%s = <b>%s</b>." % (S(n), d(2 ** n)))
        n, p = R.randint(5, 15), R.randint(1, 4)
        if k == "pascal":
            return M("(%d parmi %d) = %s et (%d parmi %d) = %s. Combien vaut (%d parmi %d) ?" % (p, n, d(C(n, p)), p + 1, n, d(C(n, p + 1)), p + 1, n + 1), d(C(n + 1, p + 1)),
                     [d(C(n, p) * C(n, p + 1)) if C(n, p) * C(n, p + 1) < 10 ** 9 else d(C(n + 1, p)), d(C(n, p + 1) - C(n, p)) if C(n, p + 1) != C(n, p) else d(1), d(C(n + 1, p))],
                     "Relation de Pascal : (k parmi n) + (k + 1 parmi n) = (k + 1 parmi n + 1) : <b>%s</b>." % d(C(n + 1, p + 1)))
        return M("Sachant que (%d parmi %d) = %s, combien vaut (%d parmi %d) ?" % (p, n, d(C(n, p)), n - p, n), d(C(n, p)), [d(C(n, p + 1)), d(C(n, p) * 2), d(C(n - 1, p))],
                 "Symétrie : (n − k parmi n) = (k parmi n) : <b>%s</b>." % d(C(n, p)))

    def s5():
        k = R.choice(["mixte", "mixte", "aumoins", "cartes"])
        if k == "mixte":
            f, g, a, b = R.randint(4, 12), R.randint(4, 12), R.randint(1, 3), R.randint(1, 3)
            v = C(f, a) * C(g, b)
            return M("Une classe compte %d filles et %d garçons. Combien de délégations de %d fille%s et %d garçon%s ?" % (f, g, a, "s" if a > 1 else "", b, "s" if b > 1 else ""), d(v), [d(C(f + g, a + b)), d(C(f, a) + C(g, b)), d(math.perm(f, a) * math.perm(g, b))],
                     "(%d parmi %d) × (%d parmi %d) = %d × %d = <b>%s</b>." % (a, f, b, g, C(f, a), C(g, b), d(v)))
        if k == "aumoins":
            n, p, r = R.randint(8, 15), R.randint(3, 5), R.randint(2, 5)
            if r >= n - p:
                return None
            v = C(n, p) - C(n - r, p)
            return M("Dans un groupe de %d personnes, %d sont gauchères. Combien de comités de %d personnes comptent au moins un gaucher ?" % (n, r, p), d(v), [d(C(n, p)), d(C(r, 1) * C(n - r, p - 1)), d(C(n - r, p))],
                     "Complémentaire : (%d parmi %d) − (%d parmi %d) = %s − %s = <b>%s</b>." % (p, n, p, n - r, d(C(n, p)), d(C(n - r, p)), d(v)))
        p = R.randint(2, 5)
        return M("Combien de mains de %d cartes peut-on tirer dans un jeu de 32 cartes ?" % p, d(C(32, p)), [d(math.perm(32, p)), d(32 ** p), d(C(32, p - 1))],
                 "(%d parmi 32) = <b>%s</b>." % (p, d(C(32, p))))

    body = L(["<b>Principe multiplicatif</b> : si un choix se fait en étapes indépendantes, on multiplie les nombres de possibilités. Il y a nᵏ k-uplets d’un ensemble à n éléments.",
              "Ordre et sans répétition : n × (n − 1) × … × (n − k + 1) arrangements ; n! permutations de n éléments.",
              "Sans ordre : (k parmi n) = n! ÷ (k!(n − k)!) combinaisons. Un ensemble à n éléments a 2ⁿ parties. Relation de Pascal : (k parmi n) + (k + 1 parmi n) = (k + 1 parmi n + 1)."],
             [("Codes de 4 chiffres", ["10 × 10 × 10 × 10"], "10 000"),
              ("Choisir 3 élèves parmi 10", ["(3 parmi 10) = 10 × 9 × 8 ÷ 6"], "120")],
             [["Utiliser une combinaison quand l’ordre compte.", "Podium : arrangement, pas combinaison."],
              ["Additionner au lieu de multiplier.", "Entrée ET plat : on multiplie."],
              ["« Au moins un » : compter cas par cas et oublier des cas.", "On passe par le complémentaire."]])
    faq = [("Comment savoir si l’ordre compte ?", "Si échanger deux éléments donne un résultat différent (podium, code), l’ordre compte."),
           ("Que vaut 0! ?", "0! = 1, ce qui donne (0 parmi n) = (n parmi n) = 1.")]
    return dict(slug="denombrement", dom="A",
                std="Combinatoire et dénombrement : principe additif et multiplicatif, k-uplets, arrangements, permutations, combinaisons, nombre de parties d’un ensemble, triangle et relation de Pascal",
                title="Dénombrement : listes, arrangements et combinaisons", short="Dénombrement",
                meta="Fiches de maths terminale sur le dénombrement : principe multiplicatif, k-uplets, arrangements, permutations, combinaisons, parties et Pascal. 100 exercices corrigés.",
                kb="Sans ordre : (k parmi n) = n! ÷ (k!(n − k)!)", ks="Avec ordre et sans répétition : arrangements", body=body, faq=faq,
                sets=[("Principe multiplicatif", [(s1, 20)]), ("Arrangements et permutations", [(s2, 20)]), ("Combinaisons", [(s3, 20)]),
                      ("Parties et triangle de Pascal", [(s4, 20)]), ("Problèmes de dénombrement", [(s5, 20)])])


# ============================================================ 11. droites et plans de l’espace
def V(*k):
    return "(%s)" % " ; ".join(d(x) for x in k)


def vadd(u, v, a=1, b=1):
    return tuple(a * x + b * y for x, y in zip(u, v))


def rv(R, lo=-5, hi=5):
    while True:
        v = tuple(R.randint(lo, hi) for _ in range(3))
        if any(v):
            return v


def u_espace(R):
    def s1():
        k = R.choice(["ab", "ab", "mil", "col"])
        A, B = rv(R, -6, 6), rv(R, -6, 6)
        if k == "ab":
            v = vadd(B, A, 1, -1)
            return M("A%s et B%s. Quelles sont les coordonnées de AB→ ?" % (V(*A), V(*B)), V(*v), [V(*vadd(A, B, 1, -1)), V(*vadd(A, B)), V(*[x * 2 for x in v])],
                     "AB→ = (x_B − x_A ; y_B − y_A ; z_B − z_A) = <b>%s</b>." % V(*v))
        if k == "mil":
            m = tuple(Fr(a + b, 2) for a, b in zip(A, B))
            return M("A%s et B%s. Quelles sont les coordonnées du milieu de [AB] ?" % (V(*A), V(*B)), V(*m), [V(*vadd(B, A, 1, -1)), V(*vadd(A, B)), V(*tuple(Fr(b - a, 2) for a, b in zip(A, B)))],
                     "Milieu : demi-somme des coordonnées : <b>%s</b>." % V(*m))
        u = rv(R, -4, 4)
        t = R.choice([2, 3, -2, -1, Fr(1, 2)])
        if R.random() < 0.5:
            w = tuple(t * x for x in u)
            ans = "oui, v→ = %s u→" % fq(t)
        else:
            w = tuple(t * x for x in u)
            w = (w[0], w[1] + 1, w[2])
            ans = "non"
        if any(Fr(x).denominator != 1 for x in w):
            return None
        return M("u→%s et v→%s sont-ils colinéaires ?" % (V(*u), V(*w)), ans, [x for x in ["non", "oui, v→ = %s u→" % fq(t), "oui, v→ = %s u→" % fq(-t), "oui, v→ = %s u→" % fq(t + 1)] if x != ans],
                 "On cherche k tel que v→ = k u→ pour les trois coordonnées : <b>%s</b>." % ans)

    def s2():
        A, u = rv(R, -6, 6), rv(R, -4, 4)
        t = nz(R, -3, 3)
        P = vadd(A, u, 1, t)
        rep = "x = %s ; y = %s ; z = %s" % tuple(E((1, ""), ) if False else E((a, ""), (b, "t")) for a, b in zip(A, u))
        return M("La droite d a pour représentation paramétrique %s (t ∈ ℝ). Quel point de d obtient-on pour t = %s ?" % (rep, d(t)), V(*P),
                 [V(*vadd(u, A, 1, t)), V(*vadd(A, u, 1, -t)), V(*vadd(A, u, t, 1))], "On remplace t par %s : <b>%s</b>." % (d(t), V(*P)))

    def s3():
        A, u = rv(R, -5, 5), rv(R, -3, 3)
        rep = "x = %s ; y = %s ; z = %s" % tuple(E((a, ""), (b, "t")) for a, b in zip(A, u))
        t = nz(R, -3, 3)
        P = vadd(A, u, 1, t)
        if R.random() < 0.5:
            ans = "oui, pour t = %s" % d(t)
        else:
            P = (P[0], P[1], P[2] + R.choice([1, -1, 2]))
            ans = "non"
        return M("d : %s. Le point M%s appartient-il à d ?" % (rep, V(*P)), ans, [x for x in ["non", "oui, pour t = %s" % d(t), "oui, pour t = %s" % d(-t), "oui, pour t = %s" % d(t + 1)] if x != ans],
                 "On cherche t vérifiant les trois équations à la fois : <b>%s</b>." % ans)

    def s4():
        u, v = rv(R, -3, 3), rv(R, -3, 3)
        if all(Fr(a) * v[0] == Fr(b) * u[0] for a, b in zip(u, v)) or (u[0] * v[1] - u[1] * v[0] == 0):
            return None
        a, b = nz(R, -3, 3), nz(R, -3, 3)
        w = vadd(u, v, a, b)
        return M("u→%s, v→%s et w→%s. Trouve a et b tels que w→ = a u→ + b v→." % (V(*u), V(*v), V(*w)), "a = %s et b = %s" % (d(a), d(b)),
                 ["a = %s et b = %s" % (d(b), d(a)), "a = %s et b = %s" % (d(-a), d(b)), "a = %s et b = %s" % (d(a), d(-b)), "ils ne sont pas coplanaires"],
                 "On résout le système sur deux coordonnées et on vérifie la troisième : <b>a = %s et b = %s</b> ; les trois vecteurs sont coplanaires." % (d(a), d(b)))

    def s5():
        A, u = rv(R, -4, 4), rv(R, -3, 3)
        k = R.choice(["par", "sec", "nc", "conf"])
        if k == "par":
            v = tuple(2 * x for x in u)
            B = (A[0] + 1, A[1], A[2] + 2)
            if all(Fr(B[i] - A[i]) * u[0] == Fr(B[0] - A[0]) * u[i] for i in range(3)):
                return None
            ans = "parallèles (strictement)"
        elif k == "conf":
            v = tuple(-x for x in u)
            B = vadd(A, u, 1, 2)
            ans = "confondues"
        elif k == "sec":
            v = rv(R, -3, 3)
            if v[0] * u[1] - v[1] * u[0] == 0:
                return None
            P = vadd(A, u, 1, nz(R, -2, 2))
            B = vadd(P, v, 1, nz(R, -2, 2))
            ans = "sécantes"
        else:
            v = rv(R, -3, 3)
            B = rv(R, -4, 4)
            w = vadd(B, A, 1, -1)
            det = (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0]))
            cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            if det == 0 or not any(cross):
                return None
            ans = "non coplanaires"
        d1 = "x = %s ; y = %s ; z = %s" % tuple(E((a, ""), (b, "t")) for a, b in zip(A, u))
        d2 = "x = %s ; y = %s ; z = %s" % tuple(E((a, ""), (b, "s")) for a, b in zip(B, v))
        return M("Position relative de d₁ : %s et d₂ : %s ?" % (d1, d2), ans, [x for x in ["parallèles (strictement)", "confondues", "sécantes", "non coplanaires"] if x != ans],
                 "On compare les vecteurs directeurs, puis on cherche un point commun : <b>%s</b>." % ans)

    body = L(["Dans un repère de l’espace, AB→ = (x_B − x_A ; y_B − y_A ; z_B − z_A). Deux vecteurs sont colinéaires si l’un est un multiple de l’autre.",
              "La droite passant par A et dirigée par u→ a pour représentation paramétrique x = x_A + at, y = y_A + bt, z = z_A + ct (t ∈ ℝ).",
              "Trois vecteurs sont coplanaires si l’un s’écrit a u→ + b v→. Deux droites de l’espace sont parallèles, sécantes ou non coplanaires."],
             [("A(1 ; 0 ; 2), u→(2 ; −1 ; 3)", ["x = 1 + 2t", "y = −t", "z = 2 + 3t"], "représentation paramétrique de (A, u→)"),
              ("M(5 ; −2 ; 8) est-il sur cette droite ?", ["1 + 2t = 5 donne t = 2", "y = −2 et z = 8 : oui"], "M ∈ d")],
             [["Calculer AB→ avec A − B.", "C’est B − A."],
              ["« Deux droites non parallèles sont sécantes »", "Dans l’espace, elles peuvent être non coplanaires."],
              ["Vérifier seulement deux équations pour un point.", "Il faut le même t dans les trois."]])
    faq = [("Une droite a-t-elle une seule représentation paramétrique ?", "Non : on peut changer le point et le vecteur directeur (multiplié par un réel non nul)."),
           ("Comment montrer que deux droites sont non coplanaires ?", "Les vecteurs directeurs ne sont pas colinéaires et le système n’a pas de solution.")]
    return dict(slug="droites-et-plans-de-l-espace", dom="G",
                std="Vecteurs, droites et plans de l’espace : combinaisons linéaires, colinéarité, coplanarité, bases et repères, représentation paramétrique d’une droite, positions relatives",
                title="Vecteurs, droites et plans de l’espace", short="Droites et plans de l’espace",
                meta="Fiches de maths terminale sur la géométrie dans l’espace : coordonnées, colinéarité, représentations paramétriques, coplanarité et positions relatives. 100 exercices corrigés.",
                kb="M(t) = A + t u→", ks="Colinéaires, coplanaires, sécantes ou non coplanaires", body=body, faq=faq,
                sets=[("Coordonnées et colinéarité", [(s1, 20)]), ("Représentation paramétrique", [(s2, 20)]), ("Point sur une droite", [(s3, 20)]),
                      ("Coplanarité", [(s4, 20)]), ("Positions relatives de droites", [(s5, 20)])])


# ============================================================ 12. orthogonalité et distances
NORMS = [((1, 2, 2), 3), ((2, 1, 2), 3), ((2, 3, 6), 7), ((1, 4, 8), 9), ((2, 6, 9), 11), ((4, 4, 7), 9), ((0, 3, 4), 5), ((6, 2, 3), 7), ((1, 0, 0), 1), ((0, 0, 1), 1)]


def u_orthogonalite(R):
    def s1():
        u, v = rv(R, -5, 5), rv(R, -5, 5)
        p = sum(a * b for a, b in zip(u, v))
        return M("u→%s et v→%s. Calcule u→ · v→." % (V(*u), V(*v)), d(p), [d(sum(a + b for a, b in zip(u, v))), d(u[0] * v[0] + u[1] * v[1]), d(-p) if p else "1", d(p + u[2])],
                 "u→ · v→ = xx′ + yy′ + zz′ = <b>%s</b>." % d(p))

    def s2():
        A = rv(R, -5, 5)
        (n, L_) = R.choice(NORMS)
        sgn = [R.choice([1, -1]) for _ in range(3)]
        m = R.randint(1, 3)
        B = tuple(a + s * m * x for a, s, x in zip(A, sgn, n))
        return M("A%s et B%s. Calcule la distance AB." % (V(*A), V(*B)), d(m * L_), [d(sum(abs(b - a) for a, b in zip(A, B))), d((m * L_) ** 2), sq(sum(b * b for b in B)) if sum(b * b for b in B) else "1"],
                 "AB = √((Δx)² + (Δy)² + (Δz)²) = √%s = <b>%s</b>." % (d((m * L_) ** 2), d(m * L_)))

    def s3():
        u = rv(R, -5, 5)
        if u[2] == 0:
            return None
        a, b = R.randint(-6, 6), R.randint(-6, 6)
        s_ = u[0] * a + u[1] * b
        k = Fr(-s_, u[2])
        return M("u→%s et v→(%s ; %s ; k). Pour quelle valeur de k sont-ils orthogonaux ?" % (V(*u), d(a), d(b)), "k = %s" % fq(k),
                 ["k = %s" % fq(-k), "k = %s" % fq(Fr(s_, 1)), "k = %s" % fq(Fr(u[2], 1)), "k = 0" if k else "k = 1"],
                 "u→ · v→ = %s + %sk = 0 ⇔ <b>k = %s</b>." % (d(s_), d(u[2]), fq(k)))

    def s4():
        n = rv(R, -4, 4)
        A = rv(R, -5, 5)
        dd = -sum(a * b for a, b in zip(n, A))
        eq = E((n[0], "x"), (n[1], "y"), (n[2], "z"), (dd, "")) + " = 0"
        return M("Quelle est une équation cartésienne du plan passant par A%s et de vecteur normal n→%s ?" % (V(*A), V(*n)), eq,
                 [E((n[0], "x"), (n[1], "y"), (n[2], "z"), (-dd, "")) + " = 0", E((A[0], "x"), (A[1], "y"), (A[2], "z"), (dd, "")) + " = 0", E((n[0], "x"), (n[1], "y"), (n[2], "z")) + " = 0" if dd else E((n[0], "x"), (n[1], "y"), (n[2], "z"), (1, "")) + " = 0"],
                 "ax + by + cz + d = 0 avec (a ; b ; c) = n→ ; A dans le plan donne d = %s : <b>%s</b>." % (d(dd), eq))

    def s5():
        (n, L_) = R.choice(NORMS)
        n = tuple(R.choice([1, -1]) * x for x in n)
        dd = R.randint(-9, 9)
        P = rv(R, -5, 5)
        v = sum(a * b for a, b in zip(n, P)) + dd
        dist = Fr(abs(v), L_)
        eq = E((n[0], "x"), (n[1], "y"), (n[2], "z"), (dd, "")) + " = 0"
        return M("Calcule la distance du point M%s au plan P : %s." % (V(*P), eq), fq(dist), [d(abs(v)), fq(Fr(abs(v), L_ * L_)), fq(Fr(abs(v - dd), L_)) if v != dd else fq(dist + 1)],
                 "d = |ax₀ + by₀ + cz₀ + d| ÷ √(a² + b² + c²) = %s ÷ %d = <b>%s</b>." % (d(abs(v)), L_, fq(dist)))

    body = L(["Dans un repère orthonormé, u→ · v→ = xx′ + yy′ + zz′ et ‖u→‖ = √(x² + y² + z²). u→ ⊥ v→ ⇔ u→ · v→ = 0.",
              "Un plan de vecteur normal n→(a ; b ; c) a une équation cartésienne ax + by + cz + d = 0.",
              "Distance d’un point M(x₀ ; y₀ ; z₀) au plan ax + by + cz + d = 0 : |ax₀ + by₀ + cz₀ + d| ÷ √(a² + b² + c²) ; c’est la distance de M à son projeté orthogonal."],
             [("Plan passant par A(1 ; 2 ; −1), n→(2 ; −1 ; 3)", ["2x − y + 3z + d = 0", "2 − 2 − 3 + d = 0, d = 3"], "2x − y + 3z + 3 = 0"),
              ("Distance de O au plan x + 2y + 2z − 6 = 0", ["|−6| ÷ √9"], "2")],
             [["Oublier la troisième coordonnée dans le produit scalaire.", "xx′ + yy′ + zz′."],
              ["Distance sans valeur absolue.", "Une distance est positive."],
              ["Prendre le point A comme vecteur normal.", "Le vecteur normal est donné par les coefficients a, b, c."]])
    faq = [("Pourquoi les coefficients de l’équation donnent-ils le vecteur normal ?", "Pour M dans le plan, AM→ · n→ = 0 s’écrit a(x − x_A) + b(y − y_A) + c(z − z_A) = 0."),
           ("Comment trouver le projeté orthogonal d’un point sur un plan ?", "On écrit la droite passant par le point et dirigée par n→, puis on cherche son intersection avec le plan.")]
    return dict(slug="orthogonalite-et-distances-dans-l-espace", dom="G",
                std="Orthogonalité et distances dans l’espace : produit scalaire, norme, orthogonalité de vecteurs, vecteur normal et équation cartésienne d’un plan, projeté orthogonal et distance d’un point à un plan",
                title="Produit scalaire, plans et distances dans l’espace", short="Orthogonalité et distances",
                meta="Fiches de maths terminale sur l’orthogonalité dans l’espace : produit scalaire, distances, vecteurs orthogonaux, équation cartésienne de plan et distance à un plan. 100 exercices corrigés.",
                kb="u→ ⊥ v→ ⇔ u→ · v→ = 0", ks="Plan de vecteur normal (a ; b ; c) : ax + by + cz + d = 0", body=body, faq=faq,
                sets=[("Produit scalaire", [(s1, 20)]), ("Distances", [(s2, 20)]), ("Vecteurs orthogonaux", [(s3, 20)]),
                      ("Équation cartésienne d’un plan", [(s4, 20)]), ("Distance d’un point à un plan", [(s5, 20)])])


# ============================================================ 13. loi binomiale
def u_binomiale(R):
    def s1():
        n = R.randint(5, 60)
        ctx = R.choice([("On lance %d fois un dé équilibré. X compte le nombre de 6.", Fr(1, 6)), ("On lance %d fois une pièce équilibrée. X compte le nombre de piles.", Fr(1, 2)),
                        ("Un QCM a %d questions à 4 choix ; on répond au hasard. X compte les bonnes réponses.", Fr(1, 4)),
                        ("On tire %d fois avec remise une boule dans une urne contenant 3 rouges et 7 noires. X compte les rouges.", Fr(3, 10)),
                        ("%d graines germent chacune avec la probabilité 0,8, indépendamment. X compte les graines qui germent.", Fr(4, 5))])
        p = ctx[1]
        ans = "ℬ(%d ; %s)" % (n, d(p) if p.denominator in (2, 4, 5, 10) else fq(p))
        ps = lambda x: d(x) if x.denominator in (2, 4, 5, 10) else fq(x)
        return M((ctx[0] % n) + " Quelle est la loi de X ?", ans, ["ℬ(%d ; %s)" % (n, ps(1 - p)), "ℬ(%s ; %d)" % (ps(p), n), "ℬ(%d ; %s)" % (n + 1, ps(p))],
                 "%d répétitions indépendantes d’une épreuve de Bernoulli de succès p = %s : <b>%s</b>." % (n, ps(p), ans))

    def s2():
        n = R.randint(3, 8)
        p = R.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(2, 3), Fr(1, 5)])
        k = R.randint(0, n)
        v = C(n, k) * p ** k * (1 - p) ** (n - k)
        return M("X suit la loi ℬ(%d ; %s). Calcule P(X = %d) (valeur exacte)." % (n, fq(p), k), fq(v),
                 [fq(p ** k * (1 - p) ** (n - k)), fq(C(n, k) * p ** k), fq(C(n, k) * (1 - p) ** k * p ** (n - k)) if p != Fr(1, 2) else fq(v * 2 if v < Fr(1, 2) else v / 2)],
                 "P(X = k) = (k parmi n) pᵏ(1 − p)ⁿ⁻ᵏ = %d × (%s)%s × (%s)%s = <b>%s</b>." % (C(n, k), fq(p), S(k), fq(1 - p), S(n - k), fq(v)))

    def s3():
        n = R.randint(10, 400)
        p = R.choice([Fr(1, 2), Fr(1, 4), Fr(1, 5), Fr(1, 10), Fr(3, 10), Fr(2, 5), Fr(3, 4), Fr(4, 5)])
        k = R.choice(["E", "V", "E"])
        E_, V_ = n * p, n * p * (1 - p)
        if k == "E":
            return M("X suit la loi ℬ(%d ; %s). Calcule E(X)." % (n, d(p)), d(E_) if E_.denominator in (1, 2, 4, 5, 10) else fq(E_), [d(V_) if V_.denominator in (1, 2, 4, 5, 10, 20, 25, 50, 100) else fq(V_), d(n * (1 - p)) if (n * (1 - p)).denominator in (1, 2, 4, 5, 10) else fq(n * (1 - p)), d(p)],
                     "E(X) = np = %d × %s = <b>%s</b>." % (n, d(p), d(E_) if E_.denominator in (1, 2, 4, 5, 10) else fq(E_)))
        return M("X suit la loi ℬ(%d ; %s). Calcule V(X)." % (n, d(p)), d(V_), [d(E_), d(n * p * p), d(V_ * 2)],
                 "V(X) = np(1 − p) = %d × %s × %s = <b>%s</b>." % (n, d(p), d(1 - p), d(V_)))

    def s4():
        n = R.randint(2, 30)
        p = R.choice([Fr(1, 10), Fr(1, 20), Fr(1, 4), Fr(1, 5), Fr(3, 100), Fr(2, 100), Fr(15, 100)])
        v = 1 - (1 - p) ** n
        return M("X suit la loi ℬ(%d ; %s). Calcule P(X ⩾ 1), arrondie au millième." % (n, d(p)), dk(v, 3), [dk((1 - p) ** n, 3), dk(n * p, 3) if n * p < 1 else dk(1 - p ** n, 3), dk(1 - (1 - p) ** (n - 1), 3)],
                 "P(X ⩾ 1) = 1 − P(X = 0) = 1 − %s%s ≈ <b>%s</b>." % (d(1 - p), S(n), dk(v, 3)))

    def s5():
        p = R.choice([Fr(1, 10), Fr(1, 20), Fr(1, 5), Fr(1, 4), Fr(3, 100), Fr(5, 100), Fr(2, 100)])
        s = R.choice([Fr(9, 10), Fr(95, 100), Fr(99, 100), Fr(8, 10)])
        n = 1
        while 1 - (1 - p) ** n < s:
            n += 1
        return M("Un tireur atteint sa cible avec la probabilité %s à chaque tir, indépendamment. Combien de tirs au minimum pour l’atteindre au moins une fois avec une probabilité d’au moins %s ?" % (d(p), d(s)),
                 d(n), [d(n - 1), d(n + 1), d(math.ceil(float(s / p)))], "1 − %s%s ⩾ %s ⇔ n ⩾ ln(%s) ÷ ln(%s) : <b>n = %d</b>." % (d(1 - p), S("n"), d(s), d(1 - s), d(1 - p), n))

    body = L(["Une <b>épreuve de Bernoulli</b> a deux issues : succès (probabilité p) et échec. On la répète n fois de façon indépendante.",
              "Le nombre X de succès suit la <b>loi binomiale ℬ(n ; p)</b> : P(X = k) = (k parmi n) pᵏ(1 − p)ⁿ⁻ᵏ.",
              "E(X) = np et V(X) = np(1 − p). P(X ⩾ 1) = 1 − (1 − p)ⁿ."],
             [("X ∼ ℬ(4 ; 1 ÷ 2), P(X = 2)", ["(2 parmi 4) = 6", "6 × (1 ÷ 2)⁴"], "3 ÷ 8"),
              ("X ∼ ℬ(100 ; 0,3)", ["E(X) = 30", "V(X) = 100 × 0,3 × 0,7"], "V(X) = 21")],
             [["Oublier le coefficient (k parmi n).", "Il compte les chemins avec k succès."],
              ["Utiliser la loi binomiale pour des tirages sans remise.", "Les épreuves doivent être indépendantes."],
              ["V(X) = np", "V(X) = np(1 − p)."]])
    faq = [("Quand peut-on utiliser la loi binomiale ?", "Quand on répète n fois, de façon indépendante, une même épreuve à deux issues."),
           ("Comment calculer P(X ⩽ k) ?", "On additionne les P(X = i) pour i de 0 à k, ou on utilise la calculatrice (loi binomiale cumulée).")]
    return dict(slug="loi-binomiale", dom="S",
                std="Succession d’épreuves indépendantes, schéma de Bernoulli, loi binomiale : calcul de probabilités, espérance, variance, problèmes de seuil",
                title="Schéma de Bernoulli et loi binomiale", short="Loi binomiale",
                meta="Fiches de maths terminale sur la loi binomiale : reconnaître ℬ(n ; p), calculer P(X = k), espérance, variance, P(X ⩾ 1) et seuils. 100 exercices corrigés.",
                kb="P(X = k) = (k parmi n) p^k (1 − p)^(n − k)", ks="E(X) = np ; V(X) = np(1 − p)", body=body, faq=faq,
                sets=[("Reconnaître une loi binomiale", [(s1, 20)]), ("Calculer P(X = k)", [(s2, 20)]), ("Espérance et variance", [(s3, 20)]),
                      ("Au moins un succès", [(s4, 20)]), ("Problèmes de seuil", [(s5, 20)])])


# ============================================================ 14. sommes de variables aléatoires et concentration
def u_concentration(R):
    def s1():
        k = R.choice(["sum", "aff", "aff"])
        ex, ey = R.randint(-20, 40), R.randint(-20, 40)
        if k == "sum":
            a, b = nz(R, -4, 4), nz(R, -4, 4)
            v = a * ex + b * ey
            return M("E(X) = %s et E(Y) = %s. Calcule E(%s)." % (d(ex), d(ey), E((a, "X"), (b, "Y"))), d(v), [d(ex + ey), d(a * ex - b * ey) if b * ey else d(v + 1), d(a * b * ex * ey) if a * b * ex * ey != v else d(v - 2)],
                     "Linéarité de l’espérance : %s × %s + %s × %s = <b>%s</b>." % (d(a), par(ex), d(b), par(ey), d(v)))
        a, b = nz(R, -5, 5), R.randint(-20, 20)
        v = a * ex + b
        return M("E(X) = %s. Calcule E(%s)." % (d(ex), E((a, "X"), (b, ""))), d(v), [d(a * ex), d(ex + b), d(a * (ex + b)) if a * (ex + b) != v else d(v + 1)],
                 "E(aX + b) = aE(X) + b = <b>%s</b>." % d(v))

    def s2():
        k = R.choice(["aff", "aff", "sum"])
        vx, vy = R.randint(1, 30), R.randint(1, 30)
        if k == "aff":
            a, b = nz(R, -5, 5), R.randint(-20, 20)
            v = a * a * vx
            return M("V(X) = %s. Calcule V(%s)." % (d(vx), E((a, "X"), (b, ""))), d(v), [d(a * vx), d(a * a * vx + b) if b else d(v + 1), d(abs(a) * vx + b * b) if abs(a) * vx + b * b != v else d(v * 2)],
                     "V(aX + b) = a²V(X) = %s × %s = <b>%s</b>." % (d(a * a), d(vx), d(v)))
        return M("X et Y sont indépendantes, V(X) = %s et V(Y) = %s. Calcule V(X − Y)." % (d(vx), d(vy)), d(vx + vy), [d(vx - vy) if vx != vy else "0", d(abs(vx - vy) + 1), d(vx * vy) if vx * vy != vx + vy else d(vx + vy + 1)],
                 "Indépendantes : V(X − Y) = V(X) + (−1)²V(Y) = <b>%s</b>." % d(vx + vy))

    def s3():
        mu, var = R.randint(-10, 60), R.choice([4, 9, 16, 25, 36, 2, 3, 5, 10, 12])
        n = R.choice([4, 9, 10, 16, 25, 36, 50, 100])
        k = R.choice(["E", "V", "S"])
        if k == "E":
            return M("X₁, …, X%s sont indépendantes, de même loi, d’espérance %s et de variance %s. Quelle est l’espérance de la moyenne M%s ?" % ("<sub>%d</sub>" % n, d(mu), d(var), "<sub>%d</sub>" % n), d(mu),
                     [d(n * mu), fq(Fr(mu, n)), d(mu + var)], "E(Mₙ) = μ = <b>%s</b>." % d(mu))
        if k == "V":
            return M("X₁, …, X%s sont indépendantes, de même loi, de variance %s. Quelle est la variance de la moyenne M%s ?" % ("<sub>%d</sub>" % n, d(var), "<sub>%d</sub>" % n), fq(Fr(var, n)),
                     [d(var), d(n * var), fq(Fr(var, n * n))], "V(Mₙ) = V(X) ÷ n = %s ÷ %d = <b>%s</b>." % (d(var), n, fq(Fr(var, n))))
        return M("X₁, …, X%s sont indépendantes, de même loi, de variance %s. Quelle est la variance de la somme S%s = X₁ + … + X%s ?" % ("<sub>%d</sub>" % n, d(var), "<sub>%d</sub>" % n, "<sub>%d</sub>" % n), d(n * var),
                 [d(var), fq(Fr(var, n)), d(n * n * var)], "V(Sₙ) = nV(X) = <b>%s</b>." % d(n * var))

    def s4():
        mu, var = R.randint(10, 100), R.randint(1, 50)
        delta = R.choice([2, 3, 4, 5, 10, 8])
        if var >= delta * delta:
            return None
        b = Fr(var, delta * delta)
        return M("E(X) = %s et V(X) = %s. Quelle majoration de P(|X − %s| ⩾ %s) donne l’inégalité de Bienaymé-Tchebychev ?" % (d(mu), d(var), d(mu), d(delta)), fq(b),
                 [fq(Fr(var, delta)), fq(Fr(delta * delta, var)) if delta * delta > var else fq(b * 2), fq(1 - b)], "P(|X − μ| ⩾ δ) ⩽ V(X) ÷ δ² = %s ÷ %d = <b>%s</b>." % (d(var), delta * delta, fq(b)))

    def s5():
        var = R.choice([Fr(1, 4), Fr(21, 100), Fr(16, 100), Fr(9, 100), 1, 4, 2])
        delta = R.choice([Fr(1, 10), Fr(1, 20), Fr(1, 2), Fr(1, 5)])
        alpha = R.choice([Fr(1, 20), Fr(1, 10), Fr(1, 100)])
        n = math.ceil(var / (alpha * delta * delta))
        return M("Les Xᵢ sont indépendantes, de même loi, de variance %s. À partir de quelle taille n l’inégalité de concentration garantit-elle P(|Mₙ − μ| ⩾ %s) ⩽ %s ?" % (d(var), d(delta), d(alpha)),
                 "n ⩾ %s" % d(n), ["n ⩾ %s" % d(math.ceil(var / (alpha * delta))), "n ⩾ %s" % d(math.ceil(var / (delta * delta))), "n ⩾ %s" % d(math.ceil(n * alpha)) if math.ceil(n * alpha) != n else "n ⩾ %s" % d(n * 2)],
                 "V ÷ (nδ²) ⩽ α ⇔ n ⩾ V ÷ (αδ²) = %s ÷ (%s × %s) : <b>n ⩾ %s</b>." % (d(var), d(alpha), d(delta * delta), d(n)))

    body = L(["Linéarité de l’espérance : E(X + Y) = E(X) + E(Y) et E(aX + b) = aE(X) + b. Variance : V(aX + b) = a²V(X) ; si X et Y sont indépendantes, V(X + Y) = V(X) + V(Y).",
              "Pour un échantillon de n variables indépendantes de même loi (espérance μ, variance V) : E(Sₙ) = nμ, V(Sₙ) = nV, E(Mₙ) = μ, V(Mₙ) = V ÷ n.",
              "Bienaymé-Tchebychev : P(|X − E(X)| ⩾ δ) ⩽ V(X) ÷ δ². Inégalité de concentration : P(|Mₙ − μ| ⩾ δ) ⩽ V ÷ (nδ²) ; d’où la loi faible des grands nombres."],
             [("E(X) = 5, V(X) = 4 : majorer P(|X − 5| ⩾ 4)", ["V ÷ δ² = 4 ÷ 16"], "1 ÷ 4"),
              ("V = 0,25, δ = 0,1, α = 0,05", ["n ⩾ 0,25 ÷ (0,05 × 0,01)"], "n ⩾ 500")],
             [["V(2X) = 2V(X)", "V(2X) = 4V(X)."],
              ["V(X − Y) = V(X) − V(Y)", "Pour X, Y indépendantes, V(X − Y) = V(X) + V(Y)."],
              ["Diviser la variance de la moyenne par n².", "V(Mₙ) = V ÷ n."]])
    faq = [("Que dit la loi faible des grands nombres ?", "Pour tout δ &gt; 0, la probabilité que la moyenne Mₙ s’écarte de μ d’au moins δ tend vers 0 quand n → +∞."),
           ("L’inégalité de Bienaymé-Tchebychev est-elle précise ?", "Elle est souvent grossière, mais elle est valable pour toute loi ayant une variance.")]
    return dict(slug="sommes-de-variables-aleatoires-et-concentration", dom="S",
                std="Sommes de variables aléatoires : linéarité de l’espérance, variance d’une somme de variables indépendantes, échantillon ; inégalité de Bienaymé-Tchebychev, inégalité de concentration et loi des grands nombres",
                title="Sommes de variables aléatoires et concentration", short="Concentration et grands nombres",
                meta="Fiches de maths terminale sur les sommes de variables aléatoires : espérance et variance, moyenne d’un échantillon, Bienaymé-Tchebychev et inégalité de concentration. 100 exercices corrigés.",
                kb="V(Mₙ) = V ÷ n", ks="P(|X − μ| ≥ δ) ≤ V(X) ÷ δ²", body=body, faq=faq,
                sets=[("Espérance d’une somme", [(s1, 20)]), ("Variance", [(s2, 20)]), ("Échantillon : somme et moyenne", [(s3, 20)]),
                      ("Bienaymé-Tchebychev", [(s4, 20)]), ("Inégalité de concentration", [(s5, 20)])])


UNITS_B = [u_primitives, u_integrale, u_denombrement, u_espace, u_orthogonalite, u_binomiale, u_concentration]
